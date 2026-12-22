#!/usr/bin/env python3
"""把站点的 ``api/v1/names.json`` 同步进 Python 包 ``packages/termite-names``。

包内自带一份名称对照表（离线可用，实验室机器不联网也能查），数据源头始终是站点的
``api/v1/names.json``（由 ``_tools/build_api.py`` 生成）。本脚本负责：

1. 逐字节复制 ``api/v1/names.json`` → ``packages/termite-names/src/termite_names/data/names.json``；
2. 依据 ``dataset/metadata.json`` 写 ``data/_meta.json``（版本、DOI、许可、条目统计、sha256），
   内容是确定性的（不含时间戳），同样的输入产出同样的字节；
3. ``--check`` 只比对不写入，供 CI 拦截「数据更新了但包没同步」。

用法::

    python _tools/sync_termite_names_pkg.py            # 写入
    python _tools/sync_termite_names_pkg.py --check    # 校验（CI 用，漂移则 exit 1）
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo_io import load_json as _load_json  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "api" / "v1" / "names.json"
META_SOURCE = ROOT / "dataset" / "metadata.json"
PKG = ROOT / "packages" / "termite-names"
DATA_DIR = PKG / "src" / "termite_names" / "data"
TARGET = DATA_DIR / "names.json"
META_TARGET = DATA_DIR / "_meta.json"


def _dump(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def build() -> tuple[bytes, str]:
    """返回 (names.json 字节, _meta.json 文本)。"""
    source_bytes = SOURCE.read_bytes()
    names = json.loads(source_bytes.decode("utf-8"))
    meta = _load_json(META_SOURCE)

    counts_by_match: dict[str, int] = {}
    counts_by_rank: dict[str, int] = {}
    for value in names.values():
        match = value.get("match") or "unknown"
        counts_by_match[match] = counts_by_match.get(match, 0) + 1
        rank = value.get("rank") or "none"
        counts_by_rank[rank] = counts_by_rank.get(rank, 0) + 1

    urls = meta.get("urls") if isinstance(meta.get("urls"), dict) else {}
    site_url = meta.get("siteUrl") or urls.get("site") or "https://termite-extant-isoptera.org"
    repository = meta.get("repository") or urls.get("repository") or ""

    doi = (meta.get("doi") or {}).get("version") or ""
    license_info = meta.get("license") or {}

    package_meta = {
        "$comment": (
            "本文件由 _tools/sync_termite_names_pkg.py 生成，请勿手改；"
            "数据源头为站点的 api/v1/names.json（_tools/build_api.py 产物）。"
        ),
        "name": "termite-names",
        "dataset_name": meta.get("name"),
        "dataset_version": meta.get("version"),
        "dataset_doi": doi,
        "dataset_doi_url": ("https://doi.org/" + doi) if doi else "",
        "site_url": site_url,
        "repository": repository,
        "source_url": site_url.rstrip("/") + "/api/v1/names.json",
        "license": license_info.get("name") or "Creative Commons Attribution 4.0 International",
        "license_identifier": license_info.get("identifier") or "CC-BY-4.0",
        "license_url": license_info.get("url") or "https://creativecommons.org/licenses/by/4.0/",
        "entries": len(names),
        "counts_by_match": dict(sorted(counts_by_match.items())),
        "counts_by_rank": dict(sorted(counts_by_rank.items())),
        "normalization": (
            'unicodedata.normalize("NFKC", text) → re.sub(r"\\s+", " ", text).strip().lower()'
        ),
        "citation_zh": (
            f"班奈特格林. {meta.get('title', {}).get('zh') or '现存等翅下目（白蚁）拉丁学名—中文正名对照名录'}. "
            f"{meta.get('version')}. DOI: {doi}. CC BY 4.0."
        ),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "generated_by": "_tools/sync_termite_names_pkg.py",
    }
    return source_bytes, _dump(package_meta)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="只比对，不写入；漂移则 exit 1")
    args = parser.parse_args(argv)

    if not SOURCE.is_file():
        print(f"[sync] 缺少数据源：{SOURCE.relative_to(ROOT)}", file=sys.stderr)
        return 2

    names_bytes, meta_text = build()

    if args.check:
        drift: list[str] = []
        if not TARGET.is_file() or TARGET.read_bytes() != names_bytes:
            drift.append(str(TARGET.relative_to(ROOT)))
        if not META_TARGET.is_file() or META_TARGET.read_text(encoding="utf-8") != meta_text:
            drift.append(str(META_TARGET.relative_to(ROOT)))
        if drift:
            print("FAIL: 包内数据与 api/v1/names.json 不同步：", file=sys.stderr)
            for path in drift:
                print(f"  - {path}", file=sys.stderr)
            print("修法：python _tools/sync_termite_names_pkg.py 后一并提交", file=sys.stderr)
            return 1
        print("OK: 包内数据与 api/v1/names.json 一致")
        return 0

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(names_bytes)
    META_TARGET.write_text(meta_text, encoding="utf-8")
    meta = json.loads(meta_text)
    print(
        "同步完成：%s（%d 条，数据集版本 %s）"
        % (
            TARGET.relative_to(ROOT),
            meta["entries"],
            meta["dataset_version"],
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
