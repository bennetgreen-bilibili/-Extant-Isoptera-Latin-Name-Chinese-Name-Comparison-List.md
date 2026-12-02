"""locallm 公共工具：加载站点数据、定位原文窗口、构造提示词。

`build_sft.py` 与 `replay_eval.py` 共用这里的函数，保证「造训练数据」和
「回放评测」看到的是同一种输入。只读 `_data/` 与 `.sources/`，不写站点数据。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "_data"
LIT_DIR = DATA_DIR / "taxon_literature"
SOURCES_INDEX = ROOT / ".sources" / "index.json"

PAGE_KIND_ZH = {"family": "科页", "subfamily": "亚科页", "genus": "属页", "species": "种页"}

# 这些首词不是属名，避免把英文句首当成检索锚点。
LATIN_STOP = {
    "The", "This", "These", "That", "Those", "From", "With", "According", "However",
    "Although", "When", "Where", "Which", "Their", "There", "During", "After", "Before",
    "Between", "Among", "Using", "Based", "Both", "Each", "Most", "Some", "Other",
    "New", "North", "South", "East", "West", "Upper", "Lower", "Data", "Table", "Figure",
    "Species", "Genus", "Family", "Isoptera", "Termitidae", "Termitinae", "Type",
    "Holotype", "Paratype", "Distribution", "Description", "Diagnosis", "Key",
}


def load_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_sources() -> dict[str, dict]:
    return {r["id"]: r for r in load_json(SOURCES_INDEX)["sources"]}


def load_pages() -> list[tuple[str, dict]]:
    """返回 [(页面 key, 页面条目), ...]，key 形如 `/genus/pericapritermes/`。"""
    pages = []
    for p in sorted(LIT_DIR.rglob("*.json")):
        if p.name == "meta.json":
            continue
        key = "/" + p.relative_to(LIT_DIR).with_suffix("").as_posix() + "/"
        pages.append((key, load_json(p)))
    return pages


def load_taxa() -> dict[str, dict]:
    """页面 key -> {kind, latin, zh, parents:[(latin, zh), ...]}。"""
    tx = load_json(DATA_DIR / "taxonomy.json")
    fams = {f["id"]: f for f in tx["families"]}
    subs = {s["id"]: s for s in tx["subfamilies"]}
    gens = {g["id"]: g for g in tx["genera"]}

    out: dict[str, dict] = {}
    for f in tx["families"]:
        out[f"/family/{f['id']}/"] = {
            "kind": "family", "latin": f["latin"], "zh": f.get("zh", ""), "parents": [],
        }
    for s in tx["subfamilies"]:
        fam = fams.get(s.get("family", "")) or {}
        out[f"/subfamily/{s['id']}/"] = {
            "kind": "subfamily", "latin": s["latin"], "zh": s.get("zh", ""),
            "parents": [(fam.get("latin", ""), fam.get("zh", ""))],
        }
    for g in tx["genera"]:
        fam = fams.get(g.get("family", "")) or {}
        sub = subs.get(g.get("subfamily", "")) or {}
        parents = [(fam.get("latin", ""), fam.get("zh", ""))]
        if sub:
            parents.append((sub.get("latin", ""), sub.get("zh", "")))
        out[f"/genus/{g['id']}/"] = {
            "kind": "genus", "latin": g["latin"], "zh": g.get("zh", ""), "parents": parents,
        }

    for gid, items in load_json(DATA_DIR / "species_by_genus.json").items():
        if gid == "_meta":
            continue
        g = gens.get(gid) or {}
        fam = fams.get(g.get("family", "")) if g else {}
        for sp in items:
            parents = [(fam.get("latin", ""), fam.get("zh", ""))] if fam else []
            parents.append((g.get("latin", ""), g.get("zh", "")))
            out[f"/species/{sp['slug']}/"] = {
                "kind": "species", "latin": sp["latin"], "zh": sp.get("zh", ""),
                "parents": parents,
            }
    return out


# ---------------------------------------------------------------- 原文窗口

def source_text(rec: dict, cache: dict) -> tuple[str, str]:
    """来源全文；返回 (文本, kind)，kind = library / evidence。

    文库文本优先（`.sources` 记录里的 `library.chunks`）；没有文库的仅摘要记录
    退回 `evidence` 的逐字摘录，调用方据此标注「据摘要」。
    """
    sid = rec["id"]
    if sid in cache:
        return cache[sid]
    parts = []
    for ch in (rec.get("library") or {}).get("chunks") or []:
        p = ROOT / ch["txt"]
        try:
            parts.append(p.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            continue
    text = "\n".join(parts)
    kind = "library"
    if len(text.strip()) < 400:
        text = "\n".join(e.get("quote", "") for e in rec.get("evidence") or [])
        kind = "evidence"
    cache[sid] = (text, kind)
    return cache[sid]


HEADING_STOP = {"研究", "分布", "分类", "系统", "特征", "形态", "记述", "记录", "概述",
                "补充", "修订", "建立", "起源", "演化", "生态", "行为", "防治", "名录"}


def heading_terms(heading: str) -> set[str]:
    """从中文小节标题抽检索词（「头部、上颚与尾须」→ 头部/上颚/尾须）。"""
    out: set[str] = set()
    for part in re.split(r"[、，,（）()；;：:\s与和及/]+", heading or ""):
        part = part.strip()
        if 2 <= len(part) <= 8 and re.fullmatch(r"[\u4e00-\u9fff]+", part) \
                and part not in HEADING_STOP:
            out.add(part)
    return out


def anchors(text: str, extra: set[str] | None = None) -> set[str]:
    """可检索锚点：拉丁学名 + 数字（含年代、测量值）+ 标题里的中文术语。"""
    out: set[str] = set(extra or ())
    for m in re.findall(r"[A-Z][a-z]{2,}(?:\s+[a-z]{2,})?", text):
        if m.split()[0] not in LATIN_STOP:
            out.add(m)
    for m in re.findall(r"\d+(?:\.\d+)?", text):
        if len(m) >= 2:
            out.add(m)
    return out


VARIANT = str.maketrans({"顎": "颚"})   # 书里常把「颚」印成「顎」
TERM_STOP = set("的了在有与和或为是及该其此本页各等中上下左右前后内枚第另")
TERM_NUM = re.compile(r"[（(][^）)]*[）)]")


def para_terms(paragraph: str, text: str, limit: int = 6) -> set[str]:
    """从中文段落抽 2–4 字术语，只留来源里出现 3–80 次的（够具体才定位得准）。

    先去引用括号（作者、年份、页码）避免把人名当术语；长词优先，被更长
    候选包含的短词丢弃。
    """
    body = TERM_NUM.sub("", paragraph or "")
    cands: dict[str, int] = {}
    for run in re.findall(r"[\u4e00-\u9fff]+", body):
        for n in (4, 3, 2):
            for i in range(len(run) - n + 1):
                g = run[i:i + n]
                if g[0] in TERM_STOP or g[-1] in TERM_STOP:
                    continue
                c = text.count(g)
                if 3 <= c <= 80:
                    cands[g] = c
    keep = sorted(cands, key=lambda g: (-len(g), cands[g]))
    out: list[str] = []
    for g in keep:
        if any(g in k for k in out):
            continue
        out.append(g)
        if len(out) >= limit:
            break
    return set(out)


def _weight(anchor: str) -> int:
    if re.match(r"^[A-Z]", anchor):
        return 6          # 拉丁学名最可信
    if re.match(r"^[\u4e00-\u9fff]", anchor):
        return 2          # 中文术语，次之
    return 1              # 数字/年代，噪声最大


def _trim(window: str, width: int) -> str:
    """把窗口裁到句界，避免从半句开始。"""
    if len(window) < 200:
        return window.strip()
    head = window[:200]
    cut = max(head.rfind(". "), head.rfind("。"), head.rfind("\n"))
    if cut > 40:
        window = window[cut + 1:]
    tail = window[-200:]
    cut = max(tail.rfind(". "), tail.rfind("。"), tail.rfind("\n"))
    if cut > 0:
        window = window[: len(window) - 200 + cut + 1]
    return window.strip()


def locate(text: str, anch: set[str], width: int = 2600) -> tuple[str, int]:
    """在来源全文中找锚点最密集的窗口；返回 (窗口, 加权命中分)。

    拉丁学名权重最高，中文术语次之，数字/年代最低——原文里一个学名的
    判别力远强于一个碰巧出现的四位数。匹配走 VARIANT 归一化副本，窗口
    仍从原文切（1:1 映射，偏移不变）。
    """
    if not text or not anch:
        return "", 0
    norm = text.translate(VARIANT)
    anch_n = {a.translate(VARIANT) for a in anch}
    pools: dict[str, list[tuple[float, str]]] = {"latin": [], "cjk": [], "num": []}
    for a in anch_n:
        n = norm.count(a)
        cap = 400 if re.match(r"^[\u4e00-\u9fff]", a) else 200
        if not (1 <= n <= cap):  # 太常见的词定位价值低
            continue
        kind = "latin" if a[:1].isupper() else ("cjk" if re.match(r"^[\u4e00-\u9fff]", a) else "num")
        pools[kind].append((n / _weight(a), a))
    if not any(pools.values()):
        return "", 0
    picked: list[str] = []
    for kind, k in (("latin", 2), ("cjk", 3), ("num", 2)):
        picked += [a for _, a in sorted(pools[kind])[:k]]
    centers: list[int] = []
    for a in picked:
        start, found = 0, 0
        while found < 4:
            p = norm.find(a, start)
            if p < 0:
                break
            centers.append(p)
            start, found = p + 1, found + 1
    best_key, best_st = (-1, -1), -1
    for p in centers:
        # 学名/正名常出现在小节标题开头，内容在其后；除居中窗口外，
        # 再看「锚点位于窗口前 1/5」与「后 1/5」两种切法，取分高者。
        for frac in (0.2, 0.5, 0.8):
            st = max(0, p - int(width * frac))
            w = norm[st:st + width]
            score = sum(_weight(a) for a in anch_n if a in w)
            latin = sum(1 for a in anch_n if a[:1].isupper() and a in w)
            key = (score, latin)
            if key > best_key or (key == best_key and abs(st - (p - width // 5)) <
                                  abs(best_st - (p - width // 5))):
                best_key, best_st = key, st
    if best_st < 0:
        return "", 0
    return _trim(text[best_st:best_st + width], width), best_key[0]


def windows_for(src_ids, paragraph: str, sources: dict, cache: dict,
                width: int = 2600, max_total: int = 6500,
                extra: set[str] | None = None) -> list[dict]:
    """为一页/一段取 1–3 个来源窗口；extra = 标题等段落外的检索词。"""
    out: list[dict] = []
    total = 0
    for sid in src_ids or []:
        rec = sources.get(sid)
        if not rec:
            continue
        text, kind = source_text(rec, cache)
        if not text:
            continue
        anch = anchors(paragraph, extra) | para_terms(paragraph, text.translate(VARIANT))
        win, score = locate(text, anch, width)
        if not win:
            continue
        if total + len(win) > max_total:
            win = win[: max(800, max_total - total)]
        out.append({"src": sid, "kind": kind, "text": win, "score": score})
        total += len(win)
    return out


def grounding(paragraph: str, windows: list[dict]) -> tuple[int, int]:
    """段落锚点有多少能在窗口里找到；返回 (命中, 总数)。"""
    anch = anchors(paragraph)
    if not anch:
        return 0, 0
    blob = "\n".join(w["text"] for w in windows)
    return sum(1 for a in anch if a in blob), len(anch)


# ---------------------------------------------------------------- 提示词

def context_lines(key: str, tax: dict) -> str:
    t = tax.get(key) or {}
    lines = [f"页面：{key}（{PAGE_KIND_ZH.get(t.get('kind'), '页面')}）"]
    if t.get("latin"):
        lines.append(f"分类：{t.get('zh') or '（无中文名）'}（{t['latin']}）")
    for latin, zh in t.get("parents") or []:
        if latin:
            lines.append(f"上级：{zh or '（无中文名）'}（{latin}）")
    return "\n".join(lines)


def taxon_terms(key: str, tax: dict) -> set[str]:
    """页面自身的分类名（中文正名 + 拉丁学名 + 上级）——原文里定位该分类的论述最准。"""
    t = tax.get(key) or {}
    out: set[str] = set()
    for v in (t.get("zh"), t.get("latin")):
        if isinstance(v, str) and v.strip():
            out.add(v.strip())
    for latin, zh in t.get("parents") or []:
        for v in (latin, zh):
            if isinstance(v, str) and v.strip():
                out.add(v.strip())
    return out


def citation_short(rec: dict) -> str:
    authors = rec.get("authors") or []
    first = ""
    if authors:
        a0 = authors[0].strip()
        if "," in a0:            # "Sayyari, E." / "程冬保，杨兆芬"
            first = a0.split(",")[0].strip()
        else:
            first = (a0.split() or [""])[0]
    head = f"{first} 等" if first else "佚名"
    year = rec.get("year") or "?"
    title = (rec.get("title") or "").strip()
    if len(title) > 70:
        title = title[:70] + "…"
    rel = rec.get("reliability") or ""
    return f"{head}，{year}。{title}（{rel}）"


SYSTEM_WRITE = """你是白蚁分类学文献的编辑，负责把原始文献改写成中文研究记述。
写作要求：
1. 只写原文/摘录能直接支持的内容；数字、年代、地名、测量值逐一对应，缺证据的不补。
2. 首次出现的类群写「中文正名（<i>拉丁学名</i>）」；属名写全，不缩写；旧组合写明「当时置于…」。
3. 用「根据 X 等（年）研究，……」这类有出处的句式；不写「本文」「本页」「值得注意」等导语。
4. 一段 3–6 句，只讲一个主题；计数用「头/只」，不用「一头」。
5. 作者姓名与年份只能逐字取自「参考来源」列表，不得替换成其他作者；参考来源没有的文献一律不引。
6. 原文的定位信息照抄保留：页码、标本编号、图号、测量值都写进引文，如「（Krishna 等 2013: 1912）」。
7. 学名一律用 <i>拉丁名</i> 包裹；不要用 *、**、# 等 Markdown 符号，不要加粗、不要列表。
8. 只输出这一段中文，不要标题、不要解释、不要列表。"""

SYSTEM_TRANSLATE = """你是白蚁分类学文献的专业译者，把中文研究记述译成英文和西班牙文。
规则：拉丁学名与 <i> 标签原样保留；属名写全；数字、年代、地名、测量值不变；不增删事实；不加解释。
只输出 JSON：{"en": "...", "es": "..."}"""


def build_write_messages(key: str, tax: dict, heading: str, paragraph: str,
                         src_ids, sources: dict, cache: dict,
                         width: int = 2600, max_total: int = 6500,
                         brief: str = "") -> tuple[list[dict], list[dict]]:
    extra = heading_terms(heading) | taxon_terms(key, tax)
    wins = windows_for(src_ids, (paragraph + "\n" + brief).strip(), sources, cache,
                       width, max_total, extra=extra)
    src_lines = []
    for sid in src_ids or []:
        rec = sources.get(sid)
        if rec:
            src_lines.append(f"[{sid}] {citation_short(rec)}")
    win_lines = []
    for w in wins:
        tag = "据摘要" if w["kind"] == "evidence" else "原文"
        win_lines.append(f"--- [{w['src']}]（{tag}）\n{w['text']}")
    user = "\n".join([
        context_lines(key, tax),
        f"小节：{heading}",
        "来源：" + ("\n" + "\n".join(src_lines) if src_lines else "（无）"),
        "原文摘录：",
        "\n".join(win_lines) if win_lines else "（无可用原文，只能据摘要写，句末标「据摘要」）",
        f"写作要点（须由参考原文支撑，不得照抄）：{brief}" if brief else "",
        "请写这一段中文。",
    ])
    return [{"role": "system", "content": SYSTEM_WRITE},
            {"role": "user", "content": user}], wins


def build_translate_messages(paragraph: str) -> list[dict]:
    user = "把下面这段中文研究记述译成英文和西班牙文：\n\n" + paragraph
    return [{"role": "system", "content": SYSTEM_TRANSLATE},
            {"role": "user", "content": user}]


def estimate_tokens(messages: list[dict]) -> int:
    chars = sum(len(m.get("content", "")) for m in messages)
    return max(1, int(chars / 3.2))
