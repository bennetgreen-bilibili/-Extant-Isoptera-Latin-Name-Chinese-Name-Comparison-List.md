# `_tools/locallm/` —— 本地小模型的训练数据、回放评测与每日写稿

本目录只服务本地模型，不写站点数据：`_data/`、`.sources/`、`_species/` 一律不碰；
所有产物落在 `_tmp/locallm/`（已 gitignore）。

| 文件 | 作用 |
| --- | --- |
| `common.py` | 读 `.sources`/文库/页面，按锚点定位原文窗口，拼写作/翻译提示 |
| `build_sft.py` | 从已采纳段落造 SFT 数据（写作 + 中译英西） |
| `replay_eval.py` | 拿历史 `draft.json` 当金标准，回放评测任意 OpenAI 兼容端点 |
| `train_lora.py` | QLoRA 训练脚本（需要 CUDA GPU，本机跑不了，见 §4） |
| `daily_reading.py` | 吃草稿骨架，让本地模型逐段写、跑 checker、失败重试，只出草稿 |

## 1. 造数据

```bash
python _tools/locallm/build_sft.py --out _tmp/locallm/data --min-grounding 0.5
```

实测（2026-12-02，630 页 / 1810 段）：

| 文件 | 条数 |
| --- | --- |
| `train_writing.jsonl` / `val_writing.jsonl` | 988 / 352 |
| `train_translation.jsonl` / `val_translation.jsonl` | 1357 / 453 |
| 丢弃：窗口覆盖率 <0.5 | 470 段 |

- 输入 = 页面分类 + 小节标题 + 来源文献 + 原文窗口（中位约 800 token），输出 = 站点现用段落。
- 窗口从 `.sources` 指向的文库全文按锚点定位（拉丁学名 6 分 > 中文术语 2 分 > 数字 1 分，
  在出现点附近取 3 个偏移窗口取最优），不是 `evidence` 引文；只有摘要型来源退回引文。
- 留出集 = `_tmp/review/` 最近 3 个**单轮 ≤60 页**的稿子，按页隔离；整本书批量稿
  （如 `2026-11-26-baiyixue` 378 页）会被跳过。`manifest.json` 记每条的覆盖率与窗口来源。
- `--limit N` 冒烟；`--format sharegpt` 给 LLaMA-Factory；`--max-total` 控制窗口字符预算。

## 2. 回放评测

`--review` 给**草稿目录**，`--only-page` 给**页面 key**（别传 `draft.json` 文件路径）：

```bash
# 只看规模，不调模型
python _tools/locallm/replay_eval.py --dry-run --review _tmp/review/2026-12-01

# 任意 OpenAI 兼容端点；Ollama 要关思考，否则 700 token 全被思考吃掉
python _tools/locallm/replay_eval.py --review _tmp/review/2026-12-01 \
  --endpoint http://127.0.0.1:11434/v1 --model qwen3.5:9b --no-think

# 本地 transformer 模型（4-bit 加载，可挂 LoRA）；不走 --endpoint
python _tools/locallm/replay_eval.py --review _tmp/review/2026-12-01 \
  --local-model E:\\locallm\\models\\Qwen3.5-4B \
  --adapter E:\\locallm\\adapters\\writer-4b

# 指标口径自检：用金标准代替生成，F1 应为 1.0
python _tools/locallm/replay_eval.py --baseline copy --review _tmp/review/2026-12-01
```

产物：`_tmp/locallm/eval/<tag>/draft.json`、`metrics.json`、`report.md`。指标：

- 数字/学名**召回**与**无依据率**（事实保真与幻觉）；
- 3-gram F1、长度比（文风）；
- checker 写作错误数；缺 `text_en`/`text_es` 的错误单列为 `errors_zh_only`，不算写作错误。

实测基线（2026-12-01，29 段，Ollama `qwen3.5:9b` Q4_K_M，思考关，约 12 s/段）：

| 方案 | 数字召回 | 学名召回 | 学名幻觉 | F1 |
| --- | --- | --- | --- | --- |
| copy 自检 | 1.00 | 1.00 | 0% | 1.00 |
| 旧提示词 | 0.42 | 0.44 | 18% | 0.25 |
| 加严提示词（作者只许照抄/保留定位符/`<i>`） | 0.53 | 0.50 | 15% | 0.28 |
| 4B 基座（同提示词，11.9–27 s/段） | 0.51 | 0.44 | 15% | 0.26 |
| **4B + writer LoRA（988 条，1 epoch）** | 0.32 | 0.36 | 24% | 0.27 |

加严提示词只涨了一点，且**没有修掉** markdown 斜体 `*...*` 与作者张冠李戴
（Bourguignon 2008 被写成 Thomas 等）——这正是要监督信号去学的地方。

**2026-12-03 本机 4B 训练实测**：格式学到位了（草稿里 `<i>` 74 处、`*` 0 处、正文不再出现
Thomas 张冠李戴），但数字/学名召回从 0.51/0.44 掉到 0.32/0.36，长度比 1.31→0.66（写得过短）。
说明 4B 的容量在「学风格」和「保知识」之间只能二选一：**LoRA 修格式有效，但不能拿来替代
9B 写稿**。要同时做到，得在 ≥24GB 上训 9B，或把 4B 只当「格式改写器」二次加工 9B 的稿子。

> 评测是 **oracle 检索**：窗口由金标准段落定位，不是让模型自己检索；它衡量「给对材料时
> 写得像不像」，不等于端到端轮次效果。

## 3. 每日写稿（`daily_reading.py`）

流程：强模型先产出**骨架**（页面、三语小节标题、每段 `src`，`text` 留空，可加 `brief`
写要点），脚本逐段调用本地模型、拼回 `draft.json`、跑 checker、把报错页回灌重写一次，
最后只把草稿放进 `--out` 目录，等人审。

```bash
python _tools/locallm/daily_reading.py \
  --skeleton _tmp/review/2026-12-03/plan.json \
  --out _tmp/review/2026-12-03/local \
  --endpoint http://127.0.0.1:11434/v1 --model qwen3.5:9b --no-think

# 冒烟：只写一个类群的一段
python _tools/locallm/daily_reading.py --skeleton ... --only-page /genus/cubitermes/ --limit 1
```

骨架示例（一个页面）：

```json
{
  "/genus/cubitermes/": {
    "updated": "2026-12-03",
    "sections": [{
      "heading": "分类历史与肠瓣特征",
      "heading_en": "Taxonomic history and enteric valve characters",
      "heading_es": "Historia taxonómica y caracteres de la válvula entérica",
      "paragraphs": [{"src": ["S0329"], "text": "",
                      "brief": "2013 年统计的分类单元数；Emerson 1928 指出鉴定困难的原因"}]
    }]
  }
}
```

- 每段输出后打印窗口数与耗时；结束时跑 `check_taxon_literature.py`，把 ERROR 行回灌重试
  `--retries` 次（缺 `text_en`/`text_es` 的错误不触发重试，单列在报告里）。
- `--translate` 用同一个模型补 en/es（JSON 输出，失败则该段留空）；三语没齐时 checker
  仍会报错，这是预期的——本阶段只交中文草稿给人审。
- 不写 `_data`、不写 `.sources`、不 commit；产物目录含 `draft.json`、`report.md`、`checker.log`。

## 4. 训练（本机跑不了，给出可执行方案）

**本机实测**：RTX 3070 Ti Laptop **8 GB**；`torch 2.15.0+cpu`（无 CUDA）；C: 剩 7.7 GB；
HuggingFace 不可达。9B 的 bf16 权重约 18 GB，4-bit 也要 7–8 GB，再加载 LoRA/优化器/8k
激活必然 OOM——**本地训练 9B 不可行**，不要在 8 GB 卡上硬试。需要 ≥16 GB（推荐 24 GB）
显存、约 25 GB 磁盘、能访问 HF/ModelScope 的机器。

**4B 可以在 8 GB 上训**（2026-12-03 实测）：权重放 `E:\locallm`（C 盘不够），装 CUDA 版
torch，模型走 ModelScope。4-bit 加载 3.1 GB；512 token 1.4 s/步、576 token 1.5 s/步、
768 token 3.65 s/步；988 条 1 epoch 约 25 分钟。注意：
`PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` + 每 20 步 `empty_cache()`，否则训到
~60% 会碎片化 OOM；`USE_HUB_KERNELS=NO` 绕过 kernels-community 联网校验；`--drop-vision`
省 0.2 GB；不要用 `prepare_model_for_kbit_training`（会把 2 GB 的 embed/lm_head 转 fp32，直接 OOM）。

```bash
# 写作适配器（数据已在 _tmp/locallm/data）
python _tools/locallm/train_lora.py \
  --model Qwen/Qwen3.5-9B-Instruct \
  --train _tmp/locallm/data/train_writing.jsonl \
  --val   _tmp/locallm/data/val_writing.jsonl \
  --out   _tmp/locallm/adapters/writing-v1 \
  --tasks writing --r 32 --alpha 64 --epochs 2 --max-len 2048

# 翻译适配器
python _tools/locallm/train_lora.py --model Qwen/Qwen3.5-9B-Instruct \
  --train _tmp/locallm/data/train_translation.jsonl \
  --val   _tmp/locallm/data/val_translation.jsonl \
  --out   _tmp/locallm/adapters/translation-v1 \
  --tasks translation --r 16 --alpha 32 --epochs 3 --max-len 1024

# 只验证数据与截断，不加载模型（CPU 也能跑）
python _tools/locallm/train_lora.py --model x --train ... --out /tmp/x --dry-run
```

- 4-bit QLoRA（默认 `--no-4bit` 关掉则需 ≥24 GB），`paged_adamw_8bit` + 梯度检查点，
  batch 1 × 梯度累积 16；写作 2048 token 足够（提示中位 800），翻译 1024 足够。
- 合并导出：`peft` 的 `merge_and_unload()` 存 bf16，再用 llama.cpp
  `convert_hf_to_gguf.py` 转 GGUF；或直接用 `convert_lora_to_gguf.py` 转适配器 + Ollama
  `Modelfile` 的 `ADAPTER` 行加载。vLLM 则 `--enable-lora --lora-modules writer=/path/adapter`。
- 训练曲线与最终指标对齐 `replay_eval.py` 的同一批留出页面，训练前后用同一条命令比较。

## 5. 接每日任务

不要把 37 KB 的 SOP 塞给 9B 让它走 9 个阶段。分工：

1. 强模型（或脚本）负责**规划**：读 facts/文库，产出带 `src` 的骨架；
2. `daily_reading.py` 负责**写**：逐段调本地模型，checker 回灌重试，失败段落留给强模型；
3. 三语：先用 `--translate` 或强模型补齐，再整体过 checker；
4. 产物仍是 `_tmp/review/YYYY-MM-DD/` 里的草稿，人工审阅后走原有 Phase B，**不自动提交**。

**已接入（2026-12-03）**：定时任务提示词末尾追加了「附加试验：本地 9B 对照」一节，主流程不动，只是多跑一次对照：

> **附加试验：本地 9B 对照（不阻塞主流程）**：主流程 `draft.json` 通过 `check_taxon_literature.py` 之后，另跑
> `python _tools/locallm/daily_reading.py --skeleton _tmp/review/YYYY-MM-DD/draft.json --overwrite --out _tmp/review/YYYY-MM-DD/local9b`，
> 把 `local9b/report.md` 的写作错误数、提示数、作者告警条数抄进 `notes.md` 的「本地 9B 对照」小节。
> 脚本失败或超过 20 分钟就跳过并记一行原因；不得用本地草稿覆盖 `draft.json`，不得因此阻塞交付或提交。

对照产物只在 `_tmp/review/YYYY-MM-DD/local9b/`（`draft.json`、`report.md`、`checker.log`），晚上整轮约 6 分钟（29 段 × 约 12 s，Ollama 9B、`--no-think`）。
要停掉：从任务提示词里删掉这一节即可，其他条款不用动。

## 6. 边界与注意

- **版权**：训练数据是站点已发布中文（来源多为论文/专著）。自用微调可以，但不要把含原文
  摘录的数据集或权重对外分发；数据集与适配器都不入库。
- **OCR 噪声**：`S0001`《白蚁学》有「颚/顎」「蚊/蚁」混排；脚本已做 `顎→颚` 归一化，
  少数窗口仍可能偏，`--min-grounding` 会剔除低覆盖样本。
- **三语**：训练数据里英/西文是「中文→英西」的翻译任务，不是独立创作；翻译适配器只保
  事实与术语，不保证文风。
- **Ollama 并发**：同一模型同时挂两个客户端会排队，看起来像卡死（实测 80 s/段）；
  跑评测/写稿前先确认没有残留的 `replay_eval.py`/`daily_reading.py` 进程。
- **泄漏**：留出轮次不能进训练；改 `--holdout-runs` 前先确认没把整书批量稿算进去。
