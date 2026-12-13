"""拉丁学名 → 中文正名查询核心。

数据来自站点 ``api/v1/names.json``（由仓库 ``_tools/build_api.py`` 生成），打包时由
``_tools/sync_termite_names_pkg.py`` 同步进 ``termite_names/data/``，因此本包离线可用。

归一化口径与站点文档完全一致::

    unicodedata.normalize("NFKC", text) → re.sub(r"\\s+", " ", text).strip().lower()

在此基础上再容忍几类常见的输入噪声（作者与年份、亚属括号、``sp.`` 之类限定词、
属名缩写 ``C. formosanus``），并把命中方式如实记在 ``matched_via`` 里。
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import asdict, dataclass, field
from difflib import get_close_matches
from pathlib import Path
from typing import Any, Iterable

DATA_DIR = Path(__file__).resolve().parent / "data"
NAMES_PATH = DATA_DIR / "names.json"
META_PATH = DATA_DIR / "_meta.json"

_WS = re.compile(r"\s+")
_PARENS = re.compile(r"\s*\([^()]*\)")
_QUALIFIER = re.compile(r"^(?:sp\.?|spp\.?|cf\.?|aff\.?|nr\.?|\?)$", re.IGNORECASE)

#: 视为「权威条目」的 match 值（其余是 synonym / ambiguous）
_ACCEPTED_MATCHES = ("accepted", "genus", "subfamily", "family", "zh")

_RANK_ORDER = {
    "family": 0,
    "subfamily": 1,
    "genus": 2,
    "species": 3,
    "subspecies": 4,
    None: 5,
}


def normalize_name(name: str) -> str:
    """把任意写法压成查表用的键（与站点 API 文档同一口径）。"""
    text = unicodedata.normalize("NFKC", str(name or ""))
    return _WS.sub(" ", text).strip().lower()


def _strip_parentheticals(text: str) -> str:
    previous = None
    current = text
    while previous != current:  # 处理嵌套括号
        previous = current
        current = _PARENS.sub("", current)
    return _WS.sub(" ", current).strip()


def _trim_qualifiers(tokens: list[str]) -> list[str]:
    while tokens and _QUALIFIER.match(tokens[-1]):
        tokens = tokens[:-1]
    while tokens and _QUALIFIER.match(tokens[0]):
        tokens = tokens[1:]
    return tokens


@dataclass
class Match:
    """一条查询结果。``found`` 为假时 ``error`` / ``suggestions`` 说明原因。"""

    query: str
    found: bool
    match: str | None = None
    latin: str | None = None
    zh: str | None = None
    rank: str | None = None
    slug: str | None = None
    page: str | None = None
    authorship: str | None = None
    accepted: str | None = None
    accepted_zh: str | None = None
    accepted_slug: str | None = None
    matched_via: str | None = None
    candidates: list[dict[str, Any]] = field(default_factory=list)
    suggestions: list[str] = field(default_factory=list)
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class TermiteNames:
    """查表对象。默认实例读包内数据；也可传入自己的 names.json 路径。"""

    def __init__(self, path: str | Path | None = None):
        self.path = Path(path) if path else NAMES_PATH
        if not self.path.is_file():
            raise FileNotFoundError(
                f"找不到名称对照表：{self.path}（运行 _tools/sync_termite_names_pkg.py 生成）"
            )
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        table: dict[str, dict[str, Any]] = {}
        slugs: dict[str, dict[str, Any]] = {}
        for key, value in raw.items():
            table[normalize_name(key)] = value
            slug = value.get("slug")
            if slug and value.get("match") in _ACCEPTED_MATCHES:
                slugs.setdefault(slug, value)
        self._table = table
        self._slug_index = slugs
        self._meta: dict[str, Any] = {}
        if META_PATH.is_file():
            try:
                self._meta = json.loads(META_PATH.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                self._meta = {}

    # ------------------------------------------------------------------ 基本属性

    def __len__(self) -> int:
        return len(self._table)

    def __contains__(self, name: object) -> bool:
        return normalize_name(str(name)) in self._table

    @property
    def meta(self) -> dict[str, Any]:
        """数据集元信息（版本、DOI、许可、条目数），随包发布。"""
        return dict(self._meta)

    def info(self) -> dict[str, Any]:
        info = dict(self._meta)
        info.setdefault("entries", len(self._table))
        info["path"] = str(self.path)
        return info

    # ------------------------------------------------------------------ 查询

    def _variants(self, query: str) -> Iterable[tuple[str, str]]:
        seen: set[str] = set()

        def emit(text: str, via: str):
            text = text.strip()
            if text and text not in seen:
                seen.add(text)
                return text, via
            return None

        for item in (emit(query, "exact"),):
            if item:
                yield item

        without_parens = _strip_parentheticals(query)
        item = emit(without_parens, "parenthetical-stripped")
        if item:
            yield item

        tokens = _trim_qualifiers(without_parens.split())
        base = " ".join(tokens)
        item = emit(base, "qualifier-stripped")
        if item:
            yield item

        for end in range(len(tokens) - 1, 1, -1):
            item = emit(" ".join(tokens[:end]), "authority-stripped")
            if item:
                yield item

    def _from_entry(self, entry: dict[str, Any], query: str, via: str) -> Match:
        m = Match(
            query=query,
            found=True,
            match=entry.get("match"),
            latin=entry.get("latin"),
            zh=entry.get("zh"),
            rank=entry.get("rank"),
            slug=entry.get("slug"),
            page=entry.get("page"),
            authorship=entry.get("authorship"),
            matched_via=via,
        )
        if m.match == "synonym":
            m.accepted = entry.get("accepted")
            m.accepted_slug = entry.get("acceptedSlug")
            if m.accepted_slug:
                target = self._slug_index.get(m.accepted_slug)
                m.accepted_zh = target.get("zh") if target else None
        if m.match == "ambiguous":
            m.candidates = list(entry.get("candidates") or [])
        return m

    def _abbreviated(self, query: str) -> dict[str, Any] | None:
        tokens = query.split()
        if len(tokens) < 2:
            return None
        head = tokens[0]
        letter = head[:-1] if head.endswith(".") else head
        if len(letter) != 1 or not letter.isalpha():
            return None
        rest = tokens[1:]
        hits: dict[str, dict[str, Any]] = {}
        for key, value in self._table.items():
            plain = _strip_parentheticals(key) if "(" in key else key
            parts = plain.split()
            if len(parts) < 2 or not parts[0].startswith(letter):
                continue
            if parts[1:] != rest:
                continue
            if value.get("match") == "ambiguous":
                continue
            ident = normalize_name(value.get("latin") or key)
            previous = hits.get(ident)
            if previous is None or (
                previous.get("match") not in _ACCEPTED_MATCHES
                and value.get("match") in _ACCEPTED_MATCHES
            ):
                hits[ident] = value
        if len(hits) == 1:
            return next(iter(hits.values()))
        if len(hits) > 1:
            return {
                "match": "ambiguous",
                "candidates": [
                    {
                        "latin": v.get("latin"),
                        "acceptedSlug": v.get("slug"),
                        "match": v.get("match"),
                    }
                    for v in hits.values()
                ],
            }
        return None

    def lookup(self, name: str, suggestions: bool = True) -> Match:
        """查一个学名（或中文名）。找不到时返回 ``found=False`` 并附候选。"""
        query = str(name or "").strip()
        if not query:
            return Match(query=query, found=False, error="empty query")
        q = normalize_name(query)
        for variant, via in self._variants(q):
            entry = self._table.get(variant)
            if entry is not None:
                return self._from_entry(entry, query, via)

        abbreviated = self._abbreviated(q)
        if abbreviated is not None:
            return self._from_entry(abbreviated, query, "genus-abbreviated")

        result = Match(query=query, found=False, error="not found")
        if suggestions:
            result.suggestions = self._suggest(q)
        return result

    def _suggest(self, q: str, limit: int = 5) -> list[str]:
        keys = get_close_matches(q, self._table.keys(), n=limit * 4, cutoff=0.6)
        out: list[str] = []
        for key in keys:
            value = self._table[key]
            label = value.get("latin") or key
            if value.get("match") == "synonym" and value.get("accepted"):
                label = f"{label}（= {value['accepted']}）"
            if label not in out:
                out.append(label)
            if len(out) >= limit:
                break
        return out

    def convert(self, names: Iterable[str]) -> list[Match]:
        """批量查询，顺序与输入一致；单条失败不影响其余条目。"""
        return [self.lookup(name) for name in names]

    def search(
        self,
        query: str,
        limit: int = 20,
        ranks: Iterable[str] | None = None,
    ) -> list[Match]:
        """子串检索（拉丁名或中文名），按分类阶元、学名排序。"""
        needle = normalize_name(query)
        if not needle:
            return []
        allowed = set(ranks) if ranks else None
        hits: dict[tuple[str, str], Match] = {}
        for key, value in self._table.items():
            if value.get("match") not in _ACCEPTED_MATCHES:
                continue
            if allowed and value.get("rank") not in allowed:
                continue
            latin = normalize_name(value.get("latin") or "")
            zh = str(value.get("zh") or "")
            if needle in key or needle in latin or needle in zh:
                ident = (value.get("latin") or key, value.get("rank") or "")
                hits.setdefault(ident, self._from_entry(value, query, "search"))
        ordered = sorted(
            hits.values(),
            key=lambda m: (_RANK_ORDER.get(m.rank, 9), (m.latin or "").lower()),
        )
        return ordered[:limit]


# ---------------------------------------------------------------- 默认单例与便捷函数

_default: TermiteNames | None = None


def table(path: str | Path | None = None) -> TermiteNames:
    """取默认查表对象（首次调用时加载，之后复用）。"""
    global _default
    if path is not None:
        return TermiteNames(path)
    if _default is None:
        _default = TermiteNames()
    return _default


def lookup(name: str) -> Match:
    """一行查询：``lookup("Coptotermes formosanus")`` → Match(latin=..., zh='台湾乳白蚁')。"""
    return table().lookup(name)


def convert(names: Iterable[str]) -> list[Match]:
    """一行批量：``[m.zh for m in convert(names)]``。"""
    return table().convert(names)


def search(query: str, limit: int = 20) -> list[Match]:
    return table().search(query, limit=limit)


def dataset_info() -> dict[str, Any]:
    return table().info()
