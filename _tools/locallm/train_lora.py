#!/usr/bin/env python3
"""在 GPU 上跑 QLoRA（写作 / 翻译适配器）。

数据由 build_sft.py 产出（messages 格式 jsonl）。本机没有 CUDA 版 PyTorch 时
不要在 3070 这类 8GB 卡上硬跑 9B：见 README「训练」一节的显存与磁盘要求。

    python _tools/locallm/train_lora.py \
        --model Qwen/Qwen3.5-9B-Instruct \
        --train _tmp/locallm/data/train_writing.jsonl \
        --val   _tmp/locallm/data/val_writing.jsonl \
        --out   _tmp/locallm/adapters/writing-v1 \
        --epochs 2 --max-len 2048

    # 翻译适配器只换数据与 out
    python _tools/locallm/train_lora.py --model ... \
        --train _tmp/locallm/data/train_translation.jsonl \
        --val   _tmp/locallm/data/val_translation.jsonl \
        --out   _tmp/locallm/adapters/translation-v1 --r 16 --epochs 3

跑完得到 PEFT 适配器目录；合并成 GGUF 供 Ollama 加载的步骤见 README。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, help="HF 权重目录或仓库名（不是 GGUF）")
    ap.add_argument("--train", required=True, type=Path)
    ap.add_argument("--val", default=None, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--tasks", default="writing", choices=["writing", "translation"],
                    help="只影响 target modules 与 batch 默认值")
    ap.add_argument("--epochs", type=float, default=2)
    ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--r", type=int, default=32)
    ap.add_argument("--alpha", type=int, default=64)
    ap.add_argument("--dropout", type=float, default=0.05)
    ap.add_argument("--max-len", type=int, default=2048)
    ap.add_argument("--batch", type=int, default=1)
    ap.add_argument("--grad-acc", type=int, default=16)
    ap.add_argument("--no-4bit", action="store_true", help="关量化（需要 ≥24GB 显存）")
    ap.add_argument("--limit", type=int, default=0, help="只用前 N 条训练（冒烟用）")
    ap.add_argument("--prepare", action="store_true",
                    help="走 PEFT 标准 prepare（会把 lm_head 等转 fp32，8GB 卡会 OOM）")
    ap.add_argument("--drop-vision", action="store_true", help="删掉视觉塔省 ~0.2GB（纯文本训练）")
    ap.add_argument("--resume", default=None, help="从某个 checkpoint 目录续训")
    ap.add_argument("--dry-run", action="store_true", help="只统计数据和截断，不加载模型")
    return ap.parse_args()


def load_rows(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    if not rows:
        raise SystemExit(f"{path} 是空的")
    return rows


def answer_text(row: dict) -> str:
    msgs = row["messages"]
    if len(msgs) < 2 or msgs[-1].get("role") != "assistant":
        raise SystemExit(f"样本缺少 assistant 尾块：{row.get('meta')}")
    return str(msgs[-1]["content"])


def build_example(row, tokenizer, max_len):
    """返回 input_ids / labels（prompt 部分 -100）。超长时先丢提示词中段，保留系统提示。"""
    import torch  # noqa: F401  (仅确保运行环境可用)

    msgs = row["messages"]
    text = tokenizer.apply_chat_template(msgs, tokenize=False,
                                         add_generation_prompt=False)
    marker = "<|im_start|>assistant\n"
    cut = text.rfind(marker)
    if cut < 0:
        raise SystemExit(f"chat template 找不到 assistant 标记：{row.get('meta')}")
    p_ids = tokenizer(text[: cut + len(marker)], add_special_tokens=False).input_ids
    f_ids = tokenizer(text, add_special_tokens=False).input_ids
    if f_ids[: len(p_ids)] != p_ids:
        raise SystemExit(f"chat template 前缀不一致：{row.get('meta')}")
    labels = [-100] * len(p_ids) + f_ids[len(p_ids):]
    ids = list(f_ids)
    if len(ids) > max_len:
        # 丢提示词中段：保留系统提示前 128 token + 末尾若干提示 + 全部答案
        sys_keep = min(128, len(p_ids))
        keep_tail = max(0, max_len - sys_keep - (len(f_ids) - len(p_ids)))
        p_cut = list(p_ids[:sys_keep]) + list(p_ids[-keep_tail:]) if keep_tail else list(p_ids[:sys_keep])
        ids = p_cut + f_ids[len(p_ids):]
        labels = [-100] * len(p_cut) + labels[len(p_ids):]
    return {"input_ids": ids[:max_len], "labels": labels[:max_len]}


def collate(batch, pad_id):
    import torch

    maxlen = max(len(b["input_ids"]) for b in batch)
    B = len(batch)
    inp = torch.full((B, maxlen), pad_id, dtype=torch.long)
    lab = torch.full((B, maxlen), -100, dtype=torch.long)
    att = torch.zeros((B, maxlen), dtype=torch.long)
    for i, b in enumerate(batch):
        n = len(b["input_ids"])
        inp[i, :n] = torch.tensor(b["input_ids"], dtype=torch.long)
        lab[i, :n] = torch.tensor(b["labels"], dtype=torch.long)
        att[i, :n] = 1
    return {"input_ids": inp, "labels": lab, "attention_mask": att}


def main() -> int:
    args = parse_args()
    rows = load_rows(args.train)
    rows_val = load_rows(args.val) if args.val else []
    if args.limit:
        rows = rows[: args.limit]

    if args.dry_run:
        ans = [len(answer_text(r)) for r in rows]
        ans.sort()
        print(f"train {len(rows)} 条；答案字符 中位 {ans[len(ans)//2]}，最长 {ans[-1]}")
        print(f"val {len(rows_val)} 条")
        print(f"max-len {args.max_len}（以 token 计，写作样本提示约 800–900 token）")
        return 0

    import torch
    from datasets import Dataset
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    from transformers import (AutoTokenizer, BitsAndBytesConfig, Trainer,
                              TrainingArguments, AutoModelForImageTextToText)

    if not torch.cuda.is_available():
        raise SystemExit(
            "没有可用的 CUDA。9B QLoRA 不能在 CPU 上训练："
            "先装 CUDA 版 PyTorch（见 README），或换一台带 ≥16GB 显存的机器。")

    tok = AutoTokenizer.from_pretrained(args.model, trust_remote_code=True)
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token

    train_ex = [build_example(r, tok, args.max_len) for r in rows]
    val_ex = [build_example(r, tok, args.max_len) for r in rows_val]

    qcfg = None
    if not args.no_4bit:
        qcfg = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.bfloat16,
        )
    # Qwen3.5-9B 是 image-text-to-text 架构（Qwen3_5ForConditionalGeneration）；
    # 纯文本训练时只看 input_ids/labels，视觉塔照常加载但不参与前向。
    model = AutoModelForImageTextToText.from_pretrained(
        args.model, quantization_config=qcfg, torch_dtype=torch.bfloat16,
        device_map={"": 0}, trust_remote_code=True)
    if args.drop_vision and hasattr(getattr(model, "model", None), "visual"):
        del model.model.visual
        torch.cuda.empty_cache()
    if args.prepare:
        from peft import prepare_model_for_kbit_training
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    else:
        # 8GB 卡省内存：不把未量化参数转 fp32（lm_head/embed 太大会 OOM）
        model.config.use_cache = False
        model.enable_input_require_grads()
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})

    lora = LoraConfig(
        r=args.r, lora_alpha=args.alpha, lora_dropout=args.dropout,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                        "gate_proj", "up_proj", "down_proj"],
        bias="none", task_type="CAUSAL_LM",
    )
    model = get_peft_model(model, lora)
    model.print_trainable_parameters()

    import inspect as _inspect
    from transformers import TrainerCallback

    class Cleanup(TrainerCallback):
        def on_step_end(self, args_, state, control, **kw):
            if state.global_step % 20 == 0:
                torch.cuda.empty_cache()

    steps = max(1, len(rows) * args.epochs // max(1, args.batch * args.grad_acc))
    kw = dict(
        output_dir=str(args.out), per_device_train_batch_size=args.batch,
        gradient_accumulation_steps=args.grad_acc, learning_rate=args.lr,
        num_train_epochs=args.epochs, lr_scheduler_type="cosine",
        warmup_steps=max(1, int(steps * 0.03)), logging_steps=5,
        save_strategy="steps", save_steps=250, save_total_limit=2,
        bf16=torch.cuda.is_bf16_supported(),
        optim="paged_adamw_8bit", gradient_checkpointing=True,
        max_grad_norm=0.3, report_to="none", remove_unused_columns=False,
        dataloader_num_workers=0, logging_first_step=True,
    )
    _sig = set(_inspect.signature(TrainingArguments.__init__).parameters)
    dropped = [k for k in kw if k not in _sig]
    if dropped:
        print("TrainingArguments 忽略该版本不支持的参数：", dropped)
    targs = TrainingArguments(**{k: v for k, v in kw.items() if k in _sig})

    class Tiny(Trainer):
        def __init__(self, *a, pad_id=0, **kw):
            super().__init__(*a, **kw)
            self.pad_id = pad_id

        def compute_loss(self, model, inputs, return_outputs=False, **kw):
            out = model(**inputs)
            loss = out.loss
            return (loss, out) if return_outputs else loss

    trainer = Tiny(
        model=model, args=targs, train_dataset=train_ex,
        eval_dataset=val_ex or None,
        data_collator=lambda b: collate(b, tok.pad_token_id),
        processing_class=tok,
    )
    trainer.train(resume_from_checkpoint=args.resume)
    trainer.save_model(str(args.out))
    tok.save_pretrained(str(args.out))
    print(f"适配器已保存：{args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
