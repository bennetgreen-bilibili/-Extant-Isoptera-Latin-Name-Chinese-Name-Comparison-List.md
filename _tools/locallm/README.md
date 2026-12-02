# `_tools/locallm/` —— 本地小模型的训练数据与回放评测

本目录只做两件事，都不写站点数据：

1. **从已采纳的中文段落造 SFT 数据**（写作 + 中译英西）；
2. **把历史轮次的 `draft.json` 当金标准做回放评测**，比较不同基座/微调/提示词方案。

> 生成数据只进 `_tmp/locallm/`（已 gitignore）。本目录的脚本不上传、不联网、
> 不改 `_data/`、`.sources/`、`_species/`。

## 依赖

- Python 3.10+，标准库即可（不需要 `transformers`）。
- 训练另需 GPU 环境，见下文「训练」。

## 1. 造数据

```bash
python _tools/locallm/build_sft.py --out _tmp/locallm/data
```

输出：

| 文件 | 内容 |
| --- | --- |
| `train_writing.jsonl` / `val_writing.jsonl` | `messages` 格式；输入 = 页面分类 + 小节标题 + 来源文献 + 原文窗口，输出 = 站点现用中文段落 |
| `train_translation.jsonl` / `val_translation.jsonl` | 中文段 → `{"en": ..., "es": ...}` |
| `manifest.json` | 每条的锚点覆盖率、窗口来源（`library` 全文 / `evidence` 摘录）、来源 id |

要点：

- **来源窗口**从 `.sources` 记录指向的文库全文里按锚点定位（拉丁学名 > 中文术语 > 数字），
  不是 `evidence` 引文——引文经常比段落短，且与段落不是逐字对应。只有摘要型来源
  （`S0010`/`S0011` 等）退回到 `evidence` 引文。
- **留出集**取 `_tmp/review/` 最近 3 轮、且单轮 ≤60 页的稿子（整本书批量稿会挖空训练集）。
  评测只用这些页；训练不碰。
- `--limit N` 冒烟；`--format sharegpt` 给 LLaMA-Factory；`--max-total` 控制窗口字符预算
  （约 3.2 字符/token）。
- 窗口覆盖率低的样本（`manifest.json` 里 `grounding` 分子/分母 < 0.5）是「原文没定位到」的
  情况，训练价值低、易教模型编造。按需过滤：

  ```bash
  python _tools/locallm/build_sft.py --out _tmp/locallm/data --min-grounding 0.5
  ```

## 2. 回放评测

先看规模（不调模型）；注意 `--review` 给的是**草稿目录**，`--only-page` 给的是**页面 key**
（如 `/genus/pericapritermes/`），两者都别传 `draft.json` 文件路径：

```bash
python _tools/locallm/replay_eval.py --dry-run --only-page _tmp/review/2026-12-01/draft.json
```

对任意 OpenAI 兼容端点跑：

```bash
python _tools/locallm/replay_eval.py \
  --endpoint http://127.0.0.1:8000/v1 --model qwen3.5-9b \
  --only-page _tmp/review/2026-12-01/draft.json
```

产物在 `_tmp/locallm/eval/<tag>-<时间>/`：生成的 `draft.json`、`metrics.json`、`report.md`。
指标：

- **数字/拉丁学名召回**（段落里的数字、学名是否出现在生成文本里）——事实保真；
- **无依据率**（生成的数字组合在原文窗口里找不到）——幻觉；
- **3-gram F1 / 长度比**——文风相似度；
- `check_taxon_literature.py` 的写作错误/提示数；缺 `text_en`/`text_es` 的条目在报告里单列
  （生成阶段只写中文，这类错误不算写作错误）。

> 评测是**oracle 检索**的：窗口由金标准段落定位，不是让模型自己检索。它衡量「给对材料时
> 写得像不像」，不能替代端到端轮次评估。

## 3. 训练（QLoRA）

数据按任务拆三个适配器，别混训：

| 任务 | 数据 | 建议 |
| --- | --- | --- |
| 写作 | `*_writing.jsonl` | r=32, alpha=64, lr=1e-4, 2–3 epoch |
| 翻译 | `*_translation.jsonl` | r=16, alpha=32, lr=1e-4, 1–2 epoch |

参考配置（24 GB 显存，8k 上下文；16k 需 40 GB 级或 `--load-in-4bit` + 梯度检查点）：

```bash
# LLaMA-Factory 的 dataset_info 指向上面的 jsonl（sharegpt 格式）
llamafactory-cli train \
  --model_name_or_path Qwen/Qwen3.5-9B-Instruct \
  --stage sft --finetuning_type lora \
  --lora_rank 32 --lora_alpha 64 --lora_dropout 0.05 \
  --dataset termite_writing --template qwen \
  --cutoff_len 8192 --per_device_train_batch_size 1 \
  --gradient_accumulation_steps 8 --learning_rate 1e-4 \
  --num_train_epochs 3 --lr_scheduler_type cosine \
  --output_dir _tmp/locallm/ckpt-writing
```

（另一种写法是 `peft` + `trl` 的 `SFTTrainer`，参数等价。）

## 4. 推理服务

vLLM 起 OpenAI 兼容端点，并**用 JSON schema 约束翻译输出**：

```bash
vllm serve _tmp/locallm/ckpt-writing --served-model-name termite-writer \
  --max-model-len 16384 --gpu-memory-utilization 0.90
```

写作不需要严格 JSON；翻译用 guided decoding（`response_format: {"type": "json_object"}` +
xgrammar/outlines schema `{"en": str, "es": str}`）保证字段齐全。

## 5. 接进每日任务的做法

不要把 37 KB 的 SOP 塞给 9B 让它自己走 9 个阶段。脚本负责流程，模型只负责「一段中文」：

1. `_tools/daily_reading.py`（待写）读 `facts/*.json` + 文库分块，按小节循环；
2. 每段调 `termite-writer`，拿到中文后立刻跑 `python _tools/check_taxon_literature.py --file`；
3. 错误回灌重试 ≤2 次，仍失败则把该段留给强模型；
4. 三语由 `termite-translator` 补，再整体跑 checker；
5. 产物仍是 `_tmp/review/YYYY-MM-DD/draft.json`，等人工审阅，**不自动提交**。

## 6. 边界与注意

- **版权**：训练数据是站点已发布的中文段落（其来源多为论文/专著）。自用微调可以，但
  不要把含原文摘录的数据集或权重对外分发；数据集不入库。
- **OCR 噪声**：`S0001`《白蚁学》全文有「颚/顎」「蚊/蚁」混排，窗口可能定位偏；这类页
  的 `grounding` 偏低，`--min-grounding` 会优先剔除。
- **三语**：生成数据只有中文参考；英/西文训练集是「中文→英西」的翻译任务，不是独立创作。
- **评测泄漏**：留出轮次不能出现在训练里；`build_sft.py` 已按页隔离，但改 `--holdout-runs`
  前先确认没有把 `2026-11-26-baiyixue` 这类 378 页的整书稿算进去。
