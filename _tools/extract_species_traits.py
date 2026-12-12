#!/usr/bin/env python3
"""Zero-token structured species-level morphological trait extractor.

Scans curated Chinese species descriptions in:
  - _data/morphology_species/<genus>/<slug>.json
  - _data/fauna_species/<genus>/<slug>.json

Produces:
  - _data/id_key/species_characters.json  (trilingual species-level character schema)
  - _data/id_key/species_traits.json      (slug -> {caste: {trait_id: [states...]}})

Every state is matched strictly from explicit verbatim morphological wording
in the source text (soldier / alate sections only; comparison clauses skipped).

Usage:
  python _tools/extract_species_traits.py --stats
  python _tools/extract_species_traits.py --write
  python _tools/extract_species_traits.py --check
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MORPH_SP_DIR = ROOT / "_data" / "morphology_species"
FAUNA_SP_DIR = ROOT / "_data" / "fauna_species"
OUT_SCHEMA = ROOT / "_data" / "id_key" / "species_characters.json"
OUT_TRAITS = ROOT / "_data" / "id_key" / "species_traits.json"


def st(sid: str, zh: str, en: str, es: str) -> dict:
    return {"id": sid, "zh-CN": zh, "en": en, "es": es}


def sp_char(cid: str, caste: str, zh: str, en: str, es: str, states: list[dict]) -> dict:
    return {
        "id": cid,
        "caste": caste,
        "type": "categorical",
        "label": {"zh-CN": zh, "en": en, "es": es},
        "states": states,
    }


SPECIES_CHARACTERS: list[dict] = [
    # --- Soldier characters ---
    sp_char("sp_s_head_color", "soldier", "头壳颜色", "Head capsule color", "Color de la cabeza", [
        st("pale_yellow", "淡黄 / 黄色 / 黄褐", "Pale yellow / yellow-brown", "Amarillo pálido / pardo amarillento"),
        st("red_brown", "红褐 / 橙褐 / 棕褐 / 锈褐", "Reddish / orange / ferruginous brown", "Pardo rojizo / anaranjado"),
        st("dark_black", "深褐 / 栗褐 / 黑褐 / 黑色", "Dark brown / chestnut / blackish", "Pardo oscuro / castaño / negruzco"),
    ]),
    sp_char("sp_s_head_shape", "soldier", "头壳轮廓", "Head capsule shape", "Forma de la cabeza", [
        st("rectangular_cylindrical", "长方形 / 圆筒形", "Rectangular / cylindrical", "Rectangular / cilíndrica"),
        st("ovoid_pear", "卵形 / 梨形 / 椭圆形", "Ovoid / pear-shaped / elliptical", "Ovoide / piriforme / elíptica"),
        st("subquadrate_short", "近方形 / 短厚 / 截断形", "Subquadrate / short thick / truncated", "Subcuadrada / corta / truncada"),
        st("cordate_trapezoid", "心形 / 梯形 / 扁平", "Cordate / trapezoidal / flattened", "Cordiforme / trapezoidal / aplanada"),
    ]),
    sp_char("sp_s_head_sides", "soldier", "头两侧缘", "Lateral margins of head", "Márgenes laterales cefálicos", [
        st("parallel", "平行或近平行", "Parallel or subparallel", "Paralelos o subparalelos"),
        st("narrowed_front", "向前收窄", "Narrowing anteriorly", "Estrechados hacia adelante"),
        st("convex_rounded", "圆弧 / 外凸", "Convex / rounded", "Convexos / redondeados"),
    ]),
    sp_char("sp_s_frons_profile", "soldier", "额部与额峰", "Frons profile & ridges", "Perfil frontal y crestas", [
        st("flat_sloping", "平坦或缓倾", "Flat or gently sloping", "Plana o suavemente inclinada"),
        st("raised_ridged", "隆起 / 具额峰、额脊或角突", "Raised / with frontal ridge, lobes or horns", "Elevada / con cresta o lóbulos frontales"),
        st("steep_truncated", "陡立 / 垂直平截 / 凹入（堵口型）", "Steep / vertically truncated / concave (phragmotic)", "Abrupta / truncada verticalmente (fragmótica)"),
    ]),
    sp_char("sp_s_fontanelle", "soldier", "囟（额腺孔）", "Fontanelle", "Fontanela", [
        st("large_tubular", "大型孔口 / 短管状前伸", "Large pore / tubular projecting", "Poro grande / tubular proyectado"),
        st("small_dot", "小圆 / 点状 / 沟状", "Small circular / dot-like / grooved", "Pequeña / puntiforme / acanalada"),
        st("absent", "缺 / 不显", "Absent or indistinct", "Ausente o indistinta"),
    ]),
    sp_char("sp_s_antennal_seg3", "soldier", "触角第 3 节", "3rd antennal segment", "3.er segmento antenal", [
        st("enlarged_long", "膨大 / 棒状 / 明显长于第 2 节", "Enlarged / clavate / longer than 2nd", "Engrosado / más largo que el 2.º"),
        st("subequal", "与第 2 节近等长", "Subequal to 2nd", "Subigual al 2.º"),
        st("short", "短于第 2 节（最小）", "Shorter than 2nd", "Más corto que el 2.º"),
    ]),
    sp_char("sp_s_labrum_apex", "soldier", "上唇端部", "Labrum apex", "Ápice del labro", [
        st("pointed_triangular", "尖锐 / 三角形 / 尖舌形", "Pointed / triangular", "Agudo / triangular"),
        st("rounded_tongue", "半圆 / 宽圆 / 舌形", "Rounded / semicircular / tongue-shaped", "Redondeado / semicircular"),
        st("truncate_bilobed", "截平 / 微凹 / 双叶 / 双叉", "Truncate / emarginate / bilobed / forked", "Truncado / escotado / bilobulado"),
    ]),
    sp_char("sp_s_mandible_shape", "soldier", "上颚弯曲度", "Mandible curvature", "Curvatura mandibular", [
        st("straight_slight", "直 / 剑形 / 仅端部微弯", "Straight / sword-like / slightly curved tip", "Rectas / ligeramente curvadas en el ápice"),
        st("saber_curved", "军刀状 / 明显弯曲", "Saber-like / distinctly curved", "En sable / claramente curvadas"),
        st("short_hooked", "短粗强弯 / 钩状", "Short stout / strongly hooked", "Cortas, robustas o ganchudas"),
    ]),
    sp_char("sp_s_mandible_teeth", "soldier", "上颚缘齿", "Mandibular marginal teeth", "Dientes marginales mandibulares", [
        st("smooth_basal_only", "光滑无齿（或仅基部缺刻/微齿）", "Smooth (or minute basal crenulations only)", "Lisas (o solo muescas basales)"),
        st("1_2_teeth", "具 1–2 枚明显缘齿", "1–2 distinct marginal teeth", "1–2 dientes marginales"),
        st("3_plus_or_serrate", "3 枚以上缘齿或密锯齿", "3+ teeth or finely/coarsely serrate", "3+ dientes o aserradas"),
    ]),
    sp_char("sp_s_postmentum_waist", "soldier", "后颏腰区", "Postmentum waist", "Cintura del postmentón", [
        st("narrow_waisted", "腰区明显狭缩 / 棒状", "Distinctly constricted waist / club-shaped", "Cintura claramente estrechada"),
        st("broad_parallel", "两侧近平行 / 弱收窄", "Subparallel / weakly narrowed", "Subparalelo / poco estrechado"),
    ]),
    sp_char("sp_s_pronotum_ant", "soldier", "前胸背板前缘", "Pronotum anterior margin", "Margen anterior del pronoto", [
        st("smooth_shallow", "平直或宽浅凹", "Straight or shallowly concave", "Recto o levemente cóncavo"),
        st("deep_notched", "深凹 / V 形或角状缺刻", "Deeply emarginate / V-notched", "Profundamente escotado / en V"),
        st("serrate_or_lobed", "具锯齿 / 波状 / 中部前突", "Serrate / wavy / median projection", "Aserrado / ondulado / proyectado"),
    ]),
    sp_char("sp_s_eyes", "soldier", "复眼 / 眼点", "Eyes / eyespots", "Ojos / manchas oculares", [
        st("pigmented_black", "具黑色或深色色素", "Pigmented (black or dark)", "Pigmentados (negros u oscuros)"),
        st("pale_spot", "淡色 / 白色 / 点状退化", "Pale / unpigmented / spot-like", "Pálidos / puntiformes"),
        st("absent", "无复眼", "Absent", "Ausentes"),
    ]),

    # --- Alate characters ---
    sp_char("sp_a_head_color", "alate", "头壳颜色", "Head color", "Color de la cabeza", [
        st("pale_yellow", "淡黄 / 黄色 / 黄褐", "Pale yellow / yellow-brown", "Amarillo / pardo amarillento"),
        st("red_brown", "红褐 / 棕褐 / 橙褐", "Reddish / chestnut brown", "Pardo rojizo / castaño"),
        st("dark_black", "深褐 / 黑褐 / 黑色", "Dark brown / blackish", "Pardo oscuro / negro"),
    ]),
    sp_char("sp_a_ocellus_eye", "alate", "单眼与复眼位置", "Ocellus–eye distance", "Posición ocelo–ojo", [
        st("touching", "与复眼相接或紧贴", "Touching or almost touching eye", "Tocando o casi tocando el ojo"),
        st("separated", "与复眼分离（有明显间距）", "Separated from eye", "Separado del ojo"),
        st("absent", "无单眼", "Ocelli absent", "Sin ocelos"),
    ]),
    sp_char("sp_a_wing_color", "alate", "翅膜色泽", "Wing membrane color", "Color de la membrana alar", [
        st("hyaline_pale", "透明 / 淡黄 / 浅色", "Hyaline / pale yellowish", "Hialina / amarillenta pálida"),
        st("brownish_smoky", "浅褐 / 烟褐 / 灰褐", "Light brown / smoky", "Pardo claro / ahumada"),
        st("dark_brown", "深褐 / 暗褐 / 黑褐", "Dark brown / fuscous", "Pardo oscuro / negruzca"),
    ]),
    sp_char("sp_a_wing_surface", "alate", "翅面毛被与微饰", "Wing pilosity & microsculpture", "Pilosidad y microescultura alar", [
        st("glabrous", "光裸无毛", "Glabrous / bare", "Glabra / sin pelos"),
        st("hairy", "翅面具毛 / 密毛 / 针刺状", "Hairy / setose", "Pilosa / con setas"),
        st("papillose", "具瘤突 / 颗粒 / 点斑", "Papillose / nodulose / punctate", "Papilosa / nodulosa"),
    ]),
    sp_char("sp_a_pronotum_vs_head", "alate", "前胸背板色泽", "Pronotum vs head color", "Color del pronoto vs cabeza", [
        st("concolorous", "与头同色", "Concolorous with head", "Del mismo color que la cabeza"),
        st("paler", "明显浅于头（如黄色）", "Distinctly paler than head", "Claramente más pálido que la cabeza"),
    ]),
    sp_char("sp_a_postclypeus", "alate", "后唇基隆起", "Postclypeus convexity", "Convexidad del postclípeo", [
        st("flat", "平坦 / 不隆起", "Flat / not inflated", "Plano / no inflado"),
        st("inflated", "隆起 / 拱起 / 膨大", "Inflated / arched / convex", "Inflado / arqueado"),
    ]),

    # --- Worker / Pseudergate characters ---
    sp_char("sp_w_head_color", "worker", "头壳颜色", "Head color", "Color de la cabeza", [
        st("pale_yellow", "乳白 / 淡黄 / 黄色 / 浅黄褐", "Whitish / pale yellow / yellow-brown", "Blanquecina / amarillo pálido"),
        st("brown_red", "黄褐 / 红褐 / 棕褐", "Yellow-brown / reddish brown", "Pardo amarillento / rojizo"),
        st("dark_black", "深褐 / 黑褐 / 黑色", "Dark brown / blackish", "Pardo oscuro / negruzca"),
    ]),
    sp_char("sp_w_head_shape", "worker", "头壳轮廓", "Head shape", "Forma de la cabeza", [
        st("rounded", "圆形 / 近圆形", "Circular / subcircular", "Circular / subcircular"),
        st("ovoid", "卵形 / 椭圆形", "Ovoid / elliptical", "Ovoide / elíptica"),
        st("subquadrate", "近方形 / 五边形", "Subquadrate / pentagonal", "Subcuadrada / pentagonal"),
    ]),
    sp_char("sp_w_mandible_apical", "worker", "上颚端齿比例", "Mandible apical tooth length", "Proporción del diente apical mandibular", [
        st("short_subequal", "端齿短于或近等于第一缘齿", "Apical tooth shorter than or subequal to M1+2", "Diente apical más corto o subigual a M1+2"),
        st("long_prominent", "端齿明显长于第一缘齿", "Apical tooth distinctly longer than M1+2", "Diente apical claramente más largo que M1+2"),
    ]),
    sp_char("sp_w_fore_tibia", "worker", "前足胫节膨大", "Fore tibia inflation", "Engrosamiento de la tibia anterior", [
        st("inflated", "膨大 / 粗壮（掘土型）", "Inflated / stout", "Engrosada / robusta"),
        st("slender", "细长 / 不膨大", "Slender / not inflated", "Delgada / no engrosada"),
    ]),
    sp_char("sp_w_postclypeus", "worker", "后唇基隆起", "Postclypeus inflation", "Convexidad del postclípeo", [
        st("inflated", "隆起 / 膨大 / 拱起", "Inflated / arched", "Inflado / arqueado"),
        st("flat", "平坦 / 较短", "Flat / short", "Plano / corto"),
    ]),
    sp_char("sp_w_enteric_valve", "worker", "肠瓣骨化与刺", "Enteric valve armature", "Armadura de la válvula entérica", [
        st("spiny_armed", "具刺 / 鳞片强骨化", "Spiny / strongly sclerotized scales", "Con espinas / escamas esclerotizadas"),
        st("unarmed_simple", "无刺 / 简单膜质", "Unarmed / simple", "Sin espinas / simple"),
    ]),
]

CASTE_MAP = {
    "兵蚁": "soldier", "大型兵蚁": "soldier", "小型兵蚁": "soldier", "中型兵蚁": "soldier",
    "大兵蚁": "soldier", "小兵蚁": "soldier", "中兵蚁": "soldier", "soldier": "soldier",
    "有翅成虫": "alate", "成虫": "alate", "alate": "alate",
    "工蚁": "worker", "大型工蚁": "worker", "小型工蚁": "worker", "大工蚁": "worker", "小工蚁": "worker",
    "拟工蚁": "worker", "假工蚁": "worker", "若虫": "worker", "worker": "worker", "pseudergate": "worker",
}


def add(bucket: dict[str, list[str]], key: str, state: str) -> None:
    vals = bucket.setdefault(key, [])
    if state not in vals:
        vals.append(state)


def extract_soldier(text: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for sent in re.split(r"[。！？\n]+", text):
        sent = sent.strip()
        if not sent or re.search(r"区别于|不同于|与本属其他|较\s*[A-Z][a-z]+", sent):
            continue

        # 1. Head color (only when sentence talks about 头 color)
        if re.search(r"头(?:壳|部)?[^，；。]{0,12}(?:色|黄|褐|棕|黑|栗|橙|锈)", sent):
            m = re.search(r"头(?:壳|部)?[^，；。]{0,16}", sent)
            seg = m.group(0) if m else sent
            if re.search(r"深褐|暗褐|栗褐|黑褐|黑色|沥青黑|暗红褐", seg):
                add(out, "sp_s_head_color", "dark_black")
            elif re.search(r"红褐|棕褐|橙褐|锈褐|红黄|赤褐|暗橙", seg):
                add(out, "sp_s_head_color", "red_brown")
            elif re.search(r"淡黄|草黄|浅黄|乳黄|黄色|黄褐|淡褐|稻草黄", seg):
                add(out, "sp_s_head_color", "pale_yellow")

        # 2. Head shape
        if re.search(r"头(?:壳|部)?", sent):
            if re.search(r"长方形|矩方形|矩形|圆筒形|圆柱形", sent):
                add(out, "sp_s_head_shape", "rectangular_cylindrical")
            if re.search(r"卵形|卵圆形|梨形|椭圆形", sent):
                add(out, "sp_s_head_shape", "ovoid_pear")
            if re.search(r"近方形|方形|短厚|堵口|平截|截断", sent):
                add(out, "sp_s_head_shape", "subquadrate_short")
            if re.search(r"心形|梯形|背腹扁平", sent):
                add(out, "sp_s_head_shape", "cordate_trapezoid")

        # 3. Head sides
        if re.search(r"头|侧缘|两侧", sent):
            if re.search(r"两侧(?:近)?平行|侧缘(?:近)?平行", sent):
                add(out, "sp_s_head_sides", "parallel")
            if re.search(r"向前(?:略|微|明显|显著)?(?:收窄|变狭|渐窄)|前端(?:明显|显著)?(?:收窄|变狭)", sent):
                add(out, "sp_s_head_sides", "narrowed_front")
            if re.search(r"两侧(?:圆弧|微凸|外凸|圆凸)|侧缘(?:圆弧|弧形|外凸)", sent):
                add(out, "sp_s_head_sides", "convex_rounded")

        # 4. Frons profile
        if re.search(r"额(?:部|峰|脊|面|突|盾)|头前部", sent):
            if re.search(r"平截|垂直|陡立|堵口|盾状|强烈凹入", sent):
                add(out, "sp_s_frons_profile", "steep_truncated")
            elif re.search(r"额峰|额脊|隆起|突脊|角状突|双峰|脊状", sent):
                add(out, "sp_s_frons_profile", "raised_ridged")
            elif re.search(r"平坦|缓倾|倾斜|平滑", sent):
                add(out, "sp_s_frons_profile", "flat_sloping")

        # 5. Fontanelle
        if re.search(r"囟|额腺", sent):
            if re.search(r"无囟|囟缺|缺囟|囟(?:点)?不显|无额腺", sent):
                add(out, "sp_s_fontanelle", "absent")
            elif re.search(r"囟(?:孔)?大型|大型孔口|短管状|管状前伸|大而圆", sent):
                add(out, "sp_s_fontanelle", "large_tubular")
            elif re.search(r"囟小|点状|小圆|囟点|浅沟|额腺孔明显|开口", sent):
                add(out, "sp_s_fontanelle", "small_dot")

        # 6. Antennal seg 3
        if re.search(r"第\s*[3三]\s*节", sent):
            if re.search(r"第\s*[3三]\s*节[^，；。]{0,8}(?:膨大|粗大|棒状|长于第\s*[2二]|明显长于第\s*[2二]|大于第\s*[2二])", sent):
                add(out, "sp_s_antennal_seg3", "enlarged_long")
            elif re.search(r"第\s*[3三]\s*节[^，；。]{0,8}(?:短于第\s*[2二]|小于第\s*[2二]|最短|最小)", sent):
                add(out, "sp_s_antennal_seg3", "short")
            elif re.search(r"第\s*[3三]\s*节[^，；。]{0,8}(?:等于第\s*[2二]|近等长|与第\s*[2二]节(?:几)?等长)", sent):
                add(out, "sp_s_antennal_seg3", "subequal")

        # 7. Labrum apex
        if re.search(r"上唇|唇端", sent):
            if re.search(r"双叉|分叉|双叶|两叶|微凹|截平|平截", sent):
                add(out, "sp_s_labrum_apex", "truncate_bilobed")
            elif re.search(r"尖舌|三角形|端部尖|尖锐|矛状", sent):
                add(out, "sp_s_labrum_apex", "pointed_triangular")
            elif re.search(r"半圆|舌状|舌形|宽圆|端部圆", sent):
                add(out, "sp_s_labrum_apex", "rounded_tongue")

        # 8. Mandible curvature
        if re.search(r"上颚|大颚", sent):
            if re.search(r"短粗|粗短|钩状|强弯|强烈内弯", sent):
                add(out, "sp_s_mandible_shape", "short_hooked")
            elif re.search(r"军刀状|镰刀状|细长而弯|细弯|明显弯曲|端部弯曲", sent):
                add(out, "sp_s_mandible_shape", "saber_curved")
            elif re.search(r"剑形|直|端部微弯|仅端微弯|细直", sent):
                add(out, "sp_s_mandible_shape", "straight_slight")

        # 9. Mandible teeth
        if re.search(r"上颚|大颚|左颚|右颚|缘齿|锯齿", sent):
            if re.search(r"无齿|光滑|无缘齿|齿列全无|仅基部[^，；。]{0,6}(?:缺刻|微齿|细齿痕)", sent):
                add(out, "sp_s_mandible_teeth", "smooth_basal_only")
            if re.search(r"锯齿|[345三四五]\s*枚(?:缘)?齿|多枚(?:缘)?齿|多数粗大锯齿", sent):
                add(out, "sp_s_mandible_teeth", "3_plus_or_serrate")
            elif re.search(r"[12一两二]\s*枚(?:大|强|小|钝|缘)?齿|一或两枚", sent):
                add(out, "sp_s_mandible_teeth", "1_2_teeth")

        # 10. Postmentum waist
        if re.search(r"后颏", sent):
            if re.search(r"狭缩|收缩|细腰|腰狭|棒状|棍棒状|哑铃状", sent):
                add(out, "sp_s_postmentum_waist", "narrow_waisted")
            elif re.search(r"两侧(?:近)?平行|不形成.{0,2}腰|宽短|略收窄", sent):
                add(out, "sp_s_postmentum_waist", "broad_parallel")

        # 11. Pronotum anterior margin
        if re.search(r"前胸背板", sent):
            if re.search(r"前缘[^，；。]{0,8}(?:锯齿|波状|前突|中突|突起)", sent):
                add(out, "sp_s_pronotum_ant", "serrate_or_lobed")
            elif re.search(r"前缘[^，；。]{0,8}(?:深凹|深切|V\s*形|角状缺刻|明显凹缺)", sent):
                add(out, "sp_s_pronotum_ant", "deep_notched")
            elif re.search(r"前缘[^，；。]{0,8}(?:平直|微凹|浅凹|平整|无凹缺)", sent):
                add(out, "sp_s_pronotum_ant", "smooth_shallow")

        # 12. Eyes
        if re.search(r"复眼|眼点|眼", sent):
            if re.search(r"无复眼|复眼缺|无眼", sent):
                add(out, "sp_s_eyes", "absent")
            elif re.search(r"黑色复眼|复眼黑色|深色眼|具色素", sent):
                add(out, "sp_s_eyes", "pigmented_black")
            elif re.search(r"眼点|复眼退化|淡色|白色|无色素|点状", sent):
                add(out, "sp_s_eyes", "pale_spot")

    return out


def extract_alate(text: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for sent in re.split(r"[。！？\n]+", text):
        sent = sent.strip()
        if not sent or re.search(r"区别于|不同于|与本属其他|较\s*[A-Z][a-z]+", sent):
            continue

        if re.search(r"头(?:壳|部)?[^，；。]{0,12}(?:色|黄|褐|棕|黑|栗|红)", sent):
            m = re.search(r"头(?:壳|部)?[^，；。]{0,16}", sent)
            seg = m.group(0) if m else sent
            if re.search(r"深褐|暗褐|黑褐|黑色|黑棕色", seg):
                add(out, "sp_a_head_color", "dark_black")
            elif re.search(r"红褐|棕褐|栗褐|橙褐|红黄", seg):
                add(out, "sp_a_head_color", "red_brown")
            elif re.search(r"淡黄|浅黄|黄色|黄褐|浅褐", seg):
                add(out, "sp_a_head_color", "pale_yellow")

        if re.search(r"单眼", sent):
            if re.search(r"无单眼|单眼缺|单眼完全缺失|单眼退化", sent):
                add(out, "sp_a_ocellus_eye", "absent")
            elif re.search(r"相接|紧贴|接触|紧靠|几相接", sent):
                add(out, "sp_a_ocellus_eye", "touching")
            elif re.search(r"分离|距复眼|不与复眼相接|相距", sent):
                add(out, "sp_a_ocellus_eye", "separated")

        if re.search(r"翅(?:膜|面|色|片)", sent):
            if re.search(r"深褐|暗褐|黑褐|翅色深", sent):
                add(out, "sp_a_wing_color", "dark_brown")
            elif re.search(r"浅褐|烟褐|灰褐|淡褐|褐色", sent):
                add(out, "sp_a_wing_color", "brownish_smoky")
            elif re.search(r"透明|淡黄|无色|浅色", sent):
                add(out, "sp_a_wing_color", "hyaline_pale")

            if re.search(r"瘤状|瘤突|颗粒|点斑|微突", sent):
                add(out, "sp_a_wing_surface", "papillose")
            elif re.search(r"光裸|无毛|毛少", sent):
                add(out, "sp_a_wing_surface", "glabrous")
            elif re.search(r"有毛|具毛|密毛|被毛|针刺状", sent):
                add(out, "sp_a_wing_surface", "hairy")

        if re.search(r"前胸背板", sent):
            if re.search(r"与头同色|色与头同", sent):
                add(out, "sp_a_pronotum_vs_head", "concolorous")
            elif re.search(r"浅于头|淡于头|黄色(?:而头|，头)", sent):
                add(out, "sp_a_pronotum_vs_head", "paler")

        if re.search(r"后唇基", sent):
            if re.search(r"平坦|不隆起|扁平", sent):
                add(out, "sp_a_postclypeus", "flat")
            elif re.search(r"隆起|拱起|膨大|突出", sent):
                add(out, "sp_a_postclypeus", "inflated")

    return out


def extract_worker(text: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for sent in re.split(r"[。！？\n]+", text):
        sent = sent.strip()
        if not sent or re.search(r"区别于|不同于|与本属其他|较\s*[A-Z][a-z]+", sent):
            continue

        if re.search(r"头(?:壳|部)?[^，；。]{0,12}(?:色|白|黄|褐|棕|黑|红)", sent):
            m = re.search(r"头(?:壳|部)?[^，；。]{0,16}", sent)
            seg = m.group(0) if m else sent
            if re.search(r"深褐|暗褐|黑褐|黑色", seg):
                add(out, "sp_w_head_color", "dark_black")
            elif re.search(r"红褐|棕褐|橙褐|黄褐", seg):
                add(out, "sp_w_head_color", "brown_red")
            elif re.search(r"乳白|淡白|淡黄|浅黄|黄色|草黄|稻草黄", seg):
                add(out, "sp_w_head_color", "pale_yellow")

        if re.search(r"头(?:壳|部)?", sent):
            if re.search(r"近圆形|圆形|圆球形", sent):
                add(out, "sp_w_head_shape", "rounded")
            elif re.search(r"卵形|卵圆形|椭圆形", sent):
                add(out, "sp_w_head_shape", "ovoid")
            elif re.search(r"近方形|方形|五边形", sent):
                add(out, "sp_w_head_shape", "subquadrate")

        if re.search(r"端齿", sent):
            if re.search(r"端齿(?:明显)?(?:大于|长于)", sent):
                add(out, "sp_w_mandible_apical", "long_prominent")
            elif re.search(r"端齿(?:短|小于|短于|近等于|与第一缘齿等长)", sent):
                add(out, "sp_w_mandible_apical", "short_subequal")

        if re.search(r"前(?:足)?胫节", sent):
            if re.search(r"不膨大|细长", sent):
                add(out, "sp_w_fore_tibia", "slender")
            elif re.search(r"膨大|粗壮|增粗", sent):
                add(out, "sp_w_fore_tibia", "inflated")

        if re.search(r"后唇基", sent):
            if re.search(r"隆起|膨大|拱起|突出", sent):
                add(out, "sp_w_postclypeus", "inflated")
            elif re.search(r"平坦|不隆起|扁平|极短", sent):
                add(out, "sp_w_postclypeus", "flat")

        if re.search(r"肠瓣", sent):
            if re.search(r"无刺|不具刺|简单", sent):
                add(out, "sp_w_enteric_valve", "unarmed_simple")
            elif re.search(r"具刺|有刺|强刺|刺状|骨化", sent):
                add(out, "sp_w_enteric_valve", "spiny_armed")

    return out


def build_all() -> dict[str, dict[str, dict[str, list[str]]]]:
    result: dict[str, dict[str, dict[str, list[str]]]] = {}

    def merge_caste(slug: str, caste: str, extracted: dict[str, list[str]]) -> None:
        if not extracted:
            return
        sp_entry = result.setdefault(slug, {})
        bucket = sp_entry.setdefault(caste, {})
        for k, vals in extracted.items():
            cur = bucket.setdefault(k, [])
            for v in vals:
                if v not in cur:
                    cur.append(v)

    for p in sorted(MORPH_SP_DIR.rglob("*.json")):
        slug = p.stem
        doc = json.loads(p.read_text(encoding="utf-8"))
        for sec in doc.get("sections", []):
            caste = CASTE_MAP.get(sec.get("label", "").strip())
            if caste == "soldier":
                merge_caste(slug, "soldier", extract_soldier(str(sec.get("text", ""))))
            elif caste == "alate":
                merge_caste(slug, "alate", extract_alate(str(sec.get("text", ""))))
            elif caste == "worker":
                merge_caste(slug, "worker", extract_worker(str(sec.get("text", ""))))

    for p in sorted(FAUNA_SP_DIR.rglob("*.json")):
        slug = p.stem
        doc = json.loads(p.read_text(encoding="utf-8"))
        if doc.get("soldier"):
            merge_caste(slug, "soldier", extract_soldier(str(doc["soldier"])))
        if doc.get("alate"):
            merge_caste(slug, "alate", extract_alate(str(doc["alate"])))
        if doc.get("worker"):
            merge_caste(slug, "worker", extract_worker(str(doc["worker"])))

    return result


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract structured species-level morphological traits.")
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if not (args.stats or args.write or args.check):
        args.stats = True

    data = build_all()

    if args.stats:
        trait_counts = Counter()
        s_cnt = sum(1 for v in data.values() if v.get("soldier"))
        a_cnt = sum(1 for v in data.values() if v.get("alate"))
        w_cnt = sum(1 for v in data.values() if v.get("worker"))
        for sp in data.values():
            for kv in sp.values():
                for k in kv:
                    trait_counts[k] += 1
        print(f"Total species with traits: {len(data)} (soldier={s_cnt}, alate={a_cnt}, worker={w_cnt})")
        for k, c in trait_counts.most_common():
            print(f"  {k:26s}: {c}")

    schema_txt = json.dumps({"version": "1.0", "characters": SPECIES_CHARACTERS}, ensure_ascii=False, indent=2) + "\n"
    traits_txt = json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"

    if args.check:
        ok = True
        if not OUT_SCHEMA.exists() or OUT_SCHEMA.read_text(encoding="utf-8") != schema_txt:
            print(f"Stale: {OUT_SCHEMA.relative_to(ROOT)}", file=sys.stderr)
            ok = False
        if not OUT_TRAITS.exists() or OUT_TRAITS.read_text(encoding="utf-8") != traits_txt:
            print(f"Stale: {OUT_TRAITS.relative_to(ROOT)}", file=sys.stderr)
            ok = False
        if not ok:
            return 1
        print(f"OK: species_characters.json & species_traits.json up to date ({len(data)} species).")
        return 0

    if args.write:
        OUT_SCHEMA.parent.mkdir(parents=True, exist_ok=True)
        OUT_SCHEMA.write_text(schema_txt, encoding="utf-8")
        OUT_TRAITS.write_text(traits_txt, encoding="utf-8")
        print(f"Wrote {OUT_SCHEMA.relative_to(ROOT)} ({len(SPECIES_CHARACTERS)} traits) and {OUT_TRAITS.relative_to(ROOT)} ({len(data)} species, {len(traits_txt.encode('utf-8')) / 1024:.1f} KB).")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
