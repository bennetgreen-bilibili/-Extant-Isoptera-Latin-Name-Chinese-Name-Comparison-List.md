#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""部署后线上抽检：校验核心 URL 状态码 200、关键内容与旧域名 301 重定向。

站点前缀（base_url）与当前版本号分别直接读取自 `_config.yml` 和 `dataset/metadata.json`，
不再在 CI 工作流 YAML 中硬编码版本号，避免发版后抽检断言漂移。

用法：
    python _tools/verify_deployed.py            # 联网校验线上站点
    python _tools/verify_deployed.py --dry-run  # 仅打印解析到的目标与检查清单（离线自检）
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "_config.yml"
METADATA = ROOT / "dataset" / "metadata.json"

UA = {"User-Agent": "isoptera-site-verify/1.0 (GitHub Actions deploy check)"}

# 域名迁移护栏（2026-11-12 换域名的核心承诺）：旧 github.io 项目子路径必须
# 301 到新域名的同一路径。GitHub Pages 在 Settings → Pages 里填了 Custom domain
# 之后才会这样回 301；哪天这条变红，就是 GitHub 侧行为变了或自定义域名被清掉了。
OLD_BASE = (
    "https://bennetgreen-bilibili.github.io"
    "/-Extant-Isoptera-Latin-Name-Chinese-Name-Comparison-List.md"
)
REDIRECT_PATHS = [
    "/",
    "/list/",
    "/species/mastotermes-darwiniensis/",
    "/en/list/",
]


def load_base_url() -> str:
    text = CONFIG.read_text(encoding="utf-8").lstrip("\ufeff")
    m = re.search(r"^base_url:\s*(.+?)\s*$", text, re.MULTILINE)
    if m:
        return m.group(1).strip().strip("'\"").rstrip("/")
    url_m = re.search(r"^url:\s*(.+?)\s*$", text, re.MULTILINE)
    base_m = re.search(r"^baseurl:\s*(.+?)\s*$", text, re.MULTILINE)
    if not url_m:
        raise RuntimeError("_config.yml 缺少 base_url / url")
    url = url_m.group(1).strip().strip("'\"").rstrip("/")
    baseurl = base_m.group(1).strip().strip("'\"").rstrip("/") if base_m else ""
    return url + baseurl


def load_dataset_version() -> str:
    data = json.loads(METADATA.read_text(encoding="utf-8").lstrip("\ufeff"))
    version = str(data.get("version") or "").strip()
    if not version:
        raise RuntimeError("dataset/metadata.json 缺少 version")
    return version


def build_checks(version: str) -> list[tuple[str, str | None]]:
    """返回 (路径, 必须出现的片段)；片段为 None 表示只校验状态码。"""
    return [
        # 首页顺带断言 favicon 声明还在：没有它 Google 结果里就退回灰色地球
        ("/", 'rel="icon"'),
        ("/favicon.ico", None),
        ("/assets/icons/favicon-96.png", None),
        ("/assets/icons/apple-touch-icon.png", None),
        ("/list/", None),
        ("/species/mastotermes-darwiniensis/", "Mastotermes darwiniensis"),
        ("/search/", None),
        ("/sitemap.xml", None),
        ("/sitemap-core.xml", "<urlset"),
        ("/search-index.json", None),
        ("/data/index.json", None),
        ("/pagefind/pagefind.js", None),
        ("/feed.xml", None),
        ("/feed.json", None),
        ("/opensearch.xml", None),
        ("/changelog.atom", None),
        ("/changelog/", version),
        ("/list/name-issues/", "ni-row"),
        ("/family/termitidae/", "Termitidae"),
        ("/subfamily/macrotermitinae/", "Macrotermitinae"),
        ("/genus/mastotermes/", "Mastotermes darwiniensis"),
    ]


def fetch(url: str, attempts: int = 6, delay: int = 15) -> tuple[int | None, str]:
    """CDN 传播有延迟：非 200 时重试；最终仍失败返回 (None, 原因)，
    不抛异常——否则第一个坏 URL 会遮住后面所有检查结果。"""
    last = ""
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            last = "HTTP %s" % exc.code
        except Exception as exc:  # noqa: BLE001 - 网络抖动 / 超时
            last = "%s: %s" % (type(exc).__name__, exc)
        if i + 1 < attempts:
            time.sleep(delay)
    return None, last


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """不让 urllib 自己跟 301，否则看不到 Location。"""

    def redirect_request(self, *args, **kwargs):
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description="部署后线上 URL 与旧域名重定向抽检")
    parser.add_argument("--dry-run", action="store_true", help="仅解析配置并打印检查清单，不联网")
    args = parser.parse_args()

    base = load_base_url()
    version = load_dataset_version()
    checks = build_checks(version)

    if args.dry_run:
        print("BASE    = %s" % base)
        print("VERSION = %s" % version)
        print("CHECKS  = %d URLs, REDIRECTS = %d URLs" % (len(checks), len(REDIRECT_PATHS)))
        for path, needle in checks:
            print("  CHECK %s%s%s" % (base, path, "  expect=%r" % (needle,) if needle else ""))
        for path in REDIRECT_PATHS:
            print("  301   %s%s  ->  %s%s" % (OLD_BASE, path, base, path))
        return 0

    failed: list[str] = []
    for path, needle in checks:
        url = base + path
        status, body = fetch(url)
        ok = status == 200 and (needle is None or needle in body)
        note = ""
        if not ok:
            note = "  <- " + (body if status is None else "缺少关键内容 %r" % (needle,))
        print(("OK   " if ok else "FAIL ") + ("%s " % status if status else "") + url + note)
        if not ok:
            failed.append(url)

    plain = urllib.request.build_opener(_NoRedirect)
    for path in REDIRECT_PATHS:
        src = OLD_BASE + path
        want = base + path
        code = None
        where = ""
        try:
            plain.open(urllib.request.Request(src, headers=UA), timeout=60)
        except urllib.error.HTTPError as exc:
            code = exc.code
            where = (exc.headers.get("Location") or "").strip()
        except Exception as exc:  # noqa: BLE001 - 网络抖动当作失败，但别炸掉整个 job
            where = "%s: %s" % (type(exc).__name__, exc)
        ok = code in (301, 308) and where.rstrip("/") == want.rstrip("/")
        print(("OK   " if ok else "FAIL ") + ("%s " % code if code else "") + src + "  ->  " + where)
        if not ok:
            failed.append(src)

    if failed:
        print("::error::%d 个线上 URL 未通过校验：%s" % (len(failed), " ".join(failed)))
        return 1
    print("线上校验通过：%d 个 URL（状态码 200 + 关键内容）+ %d 条旧域名 301"
          % (len(checks), len(REDIRECT_PATHS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
