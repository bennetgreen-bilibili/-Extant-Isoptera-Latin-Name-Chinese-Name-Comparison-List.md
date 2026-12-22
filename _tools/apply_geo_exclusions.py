#!/usr/bin/env python3
"""按 _data/occurrence_exclusions.json 对已提交的分布图产物做减法。

GBIF 的 occurrence key 在 build_occurrence_geojson.py 里被剔除后，重新全量抓取
（属级、数小时、需要联网）才会得到干净的地图。这个脚本用同一张剔除表对仓库里
已经提交的四层产物（species / genus / family / subfamily）就地减 1，并同步
_data/occurrence_summary.json 与 _data/subfamily_maps.json 的 records / cells，
不必重跑网络抓取。

用法：
    python _tools/apply_geo_exclusions.py --check   # 只读：剔除项是否已生效
    python _tools/apply_geo_exclusions.py --write   # 就地改写产物

幂等：某条剔除项的物种格已不存在时视为已应用，跳过；--write 可反复跑。
改图时用生成器自己的 features_from_cells / render_geojson 重建，坐标取整、
特征顺序、序列化格式与生成器完全一致。
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo_io import load_json as read_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EXCLUSIONS = ROOT / "_data" / "occurrence_exclusions.json"
SUMMARY = ROOT / "_data" / "occurrence_summary.json"
SUBFAMILY_MAPS = ROOT / "_data" / "subfamily_maps.json"
TAXONOMY = ROOT / "_data" / "taxonomy.json"
GENERATOR = ROOT / ".github" / "workflows" / "build_occurrence_geojson.py"
SPECIES_DIR = ROOT / "_species"
APPLIED_DATE = "2026-11-30"


def load_generator():
    spec = importlib.util.spec_from_file_location("build_occurrence_geojson", GENERATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write_json(path, payload):
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def read_front_matter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    block = text[3:end] if end != -1 else text[3:]
    out = {}
    for line in block.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        out[key.strip()] = value.strip().strip('"').strip("'")
    return out


def cell_indices(entry):
    """GBIF 1° 网格：格 = floor(纬度/经度)，条目里存的是格中心，所以取 floor。"""
    lon, lat = entry["cell"]
    return int(math.floor(lat)), int(math.floor(lon))


def features_to_cells(features):
    cells = Counter()
    for feature in features:
        lon, lat = feature["geometry"]["coordinates"][:2]
        cells[(int(math.floor(lat)), int(math.floor(lon)))] += int(feature["properties"]["n"])
    return cells


def patch_geojson(gen, path, deltas):
    """从一张地图里减掉指定格的记录数，返回 (是否改动, 减掉的格数, 留下的格数)。"""
    payload = read_json(path)
    cells = features_to_cells(payload["features"])
    removed = 0
    for key, count in deltas.items():
        if key not in cells:
            continue
        cells[key] -= count
        removed += 1
        if cells[key] <= 0:
            del cells[key]
    if not removed:  # 没有任何格命中：可能已经应用过，不做改动
        return False, 0, len(cells)
    properties = payload["properties"]
    properties["records"] = sum(cells.values())
    properties["cells"] = len(cells)
    text = gen.render_geojson(properties, gen.features_from_cells(cells))
    json.loads(text)
    path.write_text(text, encoding="utf-8", newline="\n")
    return True, removed, len(cells)


def build_layers(entries):
    """把每条剔除项解析成它要改的地图文件与索引条目。

    种级记录（有 slug）改 species / genus / family / subfamily 四层；
    属级记录（只有 genus_id，GBIF 只鉴定到属）只改 genus / family / subfamily。
    """
    summary = read_json(SUMMARY)
    subfamily_maps = read_json(SUBFAMILY_MAPS)
    genera = {item["id"]: item for item in summary.get("genera") or []}
    families = {item["id"]: item for item in summary.get("families") or []}
    subfamilies = {item["id"]: item for item in subfamily_maps.get("subfamilies") or []}
    species = summary.get("species") or {}
    taxonomy = read_json(TAXONOMY)
    genus_subfamily = {}
    for subfamily in taxonomy.get("subfamilies") or []:
        for genus_id in subfamily.get("genera") or []:
            genus_subfamily[genus_id] = subfamily["id"]

    layers = []
    for entry in entries:
        slug = entry.get("slug") or ""
        info = species.get(slug) if slug else None
        front = read_front_matter(SPECIES_DIR / ("%s.md" % slug)) if slug else {}
        genus_id = entry.get("genus_id") or (info or {}).get("genus_id") or front.get("genus_id")
        family_id = (info or {}).get("family_id") or front.get("family_id")
        if not family_id and genus_id:
            family_id = (genera.get(genus_id) or {}).get("family_id")
        subfamily_id = front.get("subfamily_id") or genus_subfamily.get(genus_id or "")
        layer_files = []
        if slug:
            layer_files.append(
                ("species", ROOT / "assets" / "geo" / "species" / ("%s.geojson" % slug))
            )
        if genus_id:
            layer_files.append(("genus", ROOT / "assets" / "geo" / "genus" / ("%s.geojson" % genus_id)))
        if family_id:
            layer_files.append(("family", ROOT / "assets" / "geo" / "family" / ("%s.geojson" % family_id)))
        if subfamily_id:
            layer_files.append(
                ("subfamily", ROOT / "assets" / "geo" / "subfamily" / ("%s.geojson" % subfamily_id))
            )
        layers.append(
            {
                "entry": entry,
                "slug": slug,
                "genus_id": genus_id,
                "family_id": family_id,
                "subfamily_id": subfamily_id,
                "files": layer_files,
                "summary": summary,
                "subfamily_maps": subfamily_maps,
                "species_item": info,
                "genus_item": genera.get(genus_id) if genus_id else None,
                "family_item": families.get(family_id) if family_id else None,
                "subfamily_item": subfamilies.get(subfamily_id) if subfamily_id else None,
            }
        )
    return layers


def update_index_items(layer, gen):
    """把索引条目里的 records / cells 按 (或之后的) 地图重新算一遍。"""
    for key, path_key, item in (
        ("species", "species_item", layer["species_item"]),
        ("genus", "genus_item", layer["genus_item"]),
        ("family", "family_item", layer["family_item"]),
        ("subfamily", "subfamily_item", layer["subfamily_item"]),
    ):
        if not item:
            continue
        path = dict(layer["files"]).get(key)
        if not path or not path.is_file():
            continue
        payload = read_json(path)
        item["records"] = int(payload["properties"]["records"])
        item["cells"] = int(payload["properties"]["cells"])


def applied_marker(layer):
    return layer["entry"].get("applied")


def layer_counts(layer):
    """这条剔除项对应的格在各层地图里的当前记录数（0 = 该层已无此格）。"""
    key = cell_indices(layer["entry"])
    counts = {}
    for name, path in layer["files"]:
        if path.is_file():
            counts[name] = features_to_cells(read_json(path)["features"]).get(key, 0)
    return counts


def marker_matches(layer):
    """applied 标记里记的「写入后各层格计数」是否仍与地图一致。"""
    marker = applied_marker(layer) or {}
    recorded = marker.get("cells")
    if not recorded:
        return False
    current = layer_counts(layer)
    return all(current.get(name) == count for name, count in recorded.items())


def finalise_markers(layers):
    """写完之后统一记录各层格计数：同一格有多条剔除项时，各条记的是同一个终值。"""
    for layer in layers:
        marker = applied_marker(layer) or {}
        marker["date"] = APPLIED_DATE
        marker["cells"] = layer_counts(layer)
        layer["entry"]["applied"] = marker


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="就地改写四层地图与索引")
    mode.add_argument("--check", action="store_true", help="只读：剔除项是否已从产物中消失")
    args = parser.parse_args(argv)

    gen = load_generator()
    payload = read_json(EXCLUSIONS)
    entries = payload.get("exclusions") or []
    if not entries:
        print("剔除表为空：%s" % EXCLUSIONS)
        return 0

    layers = build_layers(entries)
    problems = []
    pending = 0

    if args.check:
        for layer in layers:
            entry = layer["entry"]
            slug = layer["slug"] or entry.get("genus_id")
            if layer["slug"] and not dict(layer["files"]).get("species"):
                problems.append("%s: 物种地图路径缺失" % slug)
            marker = applied_marker(layer) or {}
            if not marker.get("cells"):
                pending += 1
                problems.append("%s: 尚未记录 applied 标记（跑 --write）" % slug)
            elif not marker_matches(layer):
                problems.append(
                    "%s: 地图格计数与 applied 标记不符（当前 %s，标记 %s）"
                    % (slug, layer_counts(layer), marker.get("cells"))
                )
            for name, path in layer["files"]:
                if not path.is_file():
                    problems.append("%s: %s 地图缺失 %s" % (slug, name, path))
                    continue
                data = read_json(path)
                total = sum(int(f["properties"]["n"]) for f in data["features"])
                if int(data["properties"]["records"]) != total:
                    problems.append(
                        "%s: %s 地图 properties.records=%s 与特征合计 %d 不符"
                        % (path.name, name, data["properties"]["records"], total)
                    )
                if int(data["properties"]["cells"]) != len(data["features"]):
                    problems.append(
                        "%s: %s 地图 properties.cells=%s 与特征数 %d 不符"
                        % (path.name, name, data["properties"]["cells"], len(data["features"]))
                    )
        for layer in layers:
            slug = layer["slug"] or layer["genus_id"]
            for key in ("species_item", "genus_item", "family_item", "subfamily_item"):
                item = layer[key]
                if not item:
                    continue
                name = key.replace("_item", "")
                path = dict(layer["files"]).get(name)
                if not path or not path.is_file():
                    continue
                data = read_json(path)
                if int(item["records"]) != int(data["properties"]["records"]):
                    problems.append(
                        "%s/%s: occurrence_summary.records=%s 与地图 records=%s 不符"
                        % (slug, name, item["records"], data["properties"]["records"])
                    )
                if int(item["cells"]) != int(data["properties"]["cells"]):
                    problems.append(
                        "%s/%s: occurrence_summary.cells=%s 与地图 cells=%s 不符"
                        % (slug, name, item["cells"], data["properties"]["cells"])
                    )
        if pending:
            print("待应用：%d 条剔除项尚未写入产物（跑 --write）" % pending)
        for line in problems:
            print("  " + line)
        if not problems:
            print("OK：%d 条剔除项均已从四层地图与索引中移除" % len(entries))
        return 1 if problems else 0

    changed = 0
    summary_touched = False
    subfamily_touched = False
    for layer in layers:
        slug = layer["slug"] or layer["genus_id"]
        if applied_marker(layer):
            marker = applied_marker(layer)
            if not marker.get("cells"):
                print("skip  %-34s 旧 applied 标记（补记格计数）" % slug)
                continue
            if marker_matches(layer):
                print("skip  %-34s applied 标记与地图一致" % slug)
                continue
            print("redo  %-34s applied 标记与地图不符，重新写入" % slug)
            layer["entry"].pop("applied", None)
        present = [name for name, count in layer_counts(layer).items() if count > 0]
        if not present:
            print("skip  %-34s 四层地图都没有命中" % slug)
            continue
        deltas = {cell_indices(layer["entry"]): 1}
        touched_names = []
        for name, path in layer["files"]:
            if name not in present:
                continue
            touched, removed, left = patch_geojson(gen, path, deltas)
            if touched:
                touched_names.append(name)
                print("edit  %-34s %-10s 命中 %d 格，剩余 %d 格" % (slug, name, removed, left))
                if name == "subfamily":
                    subfamily_touched = True
        if not touched_names:
            print("skip  %-34s 没有可改的层" % slug)
            continue
        update_index_items(layer, gen)
        summary_touched = True
        changed += 1

    finalise_markers(layers)

    if summary_touched:
        write_json(SUMMARY, layers[0]["summary"])
    if subfamily_touched:
        SUBFAMILY_MAPS.write_text(
            json.dumps(layers[0]["subfamily_maps"], ensure_ascii=False, sort_keys=True,
                       separators=(",", ":")) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    EXCLUSIONS.write_text(
        json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print("完成：%d 条剔除项写入产物" % changed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
