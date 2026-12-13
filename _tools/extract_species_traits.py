#!/usr/bin/env python3
"""High-precision clause-subject structured species morphological trait extractor.

Scans curated Chinese species descriptions in:
  - _data/morphology_species/<genus>/<slug>.json
  - _data/fauna_species/<genus>/<slug>.json

Key precision safeguards:
  1. Splits soldier / worker descriptions into subcastes (major / medium / minor)
     so dimorphic/trimorphic traits are kept in separate buckets as well as merged.
  2. Uses a sentence-scoped, clause-level anatomical subject state machine so traits
     for one organ (e.g. ovoid eye, serrate pronotum, parallel postmentum) NEVER
     contaminate another organ (e.g. head shape, mandible teeth, head sides).
  3. Applies negative lookbehinds for Chinese negations (不/无/非/未/缺) and
     longest-match guards (e.g. 长方形 never triggers 方形).
  4. Tracks verbatim matched clause evidence for auditing (`--audit-sample`).

Produces:
  - _data/id_key/species_characters.json  (trilingual species-level character schema)
  - _data/id_key/species_traits.json      (slug -> {caste_bucket: {trait_id: [states...]}})

Usage:
  python _tools/extract_species_traits.py --stats
  python _tools/extract_species_traits.py --audit-sample 30
  python _tools/extract_species_traits.py --write
  python _tools/extract_species_traits.py --check
"""
from __future__ import annotations

import argparse
import json
import random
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


def sp_char(
    cid: str,
    caste: str,
    group: str,
    zh: str,
    en: str,
    es: str,
    states: list[dict],
) -> dict:
    return {
        "id": cid,
        "caste": caste,
        "group": group,
        "type": "categorical",
        "label": {"zh-CN": zh, "en": en, "es": es},
        "states": states,
    }


SPECIES_CHARACTERS: list[dict] = [
    # ===================== SOLDIER (22 traits) =====================
    sp_char("sp_s_head_color", "soldier", "head", "头壳颜色", "Head capsule color", "Color de la cabeza", [
        st("pale_yellow", "淡黄 / 黄色 / 黄褐", "Pale yellow / yellow-brown", "Amarillo pálido / pardo amarillento"),
        st("red_brown", "红褐 / 橙褐 / 棕褐 / 锈褐", "Reddish / orange / ferruginous brown", "Pardo rojizo / anaranjado"),
        st("dark_black", "深褐 / 栗褐 / 黑褐 / 黑色", "Dark brown / chestnut / blackish", "Pardo oscuro / castaño / negruzco"),
    ]),
    sp_char("sp_s_head_shape", "soldier", "head", "头壳轮廓", "Head capsule shape", "Forma de la cabeza", [
        st("rectangular_cylindrical", "长方形 / 圆筒形", "Rectangular / cylindrical", "Rectangular / cilíndrica"),
        st("ovoid_pear", "卵形 / 梨形 / 椭圆形", "Ovoid / pear-shaped / elliptical", "Ovoide / piriforme / elíptica"),
        st("subquadrate_short", "近方形 / 短厚 / 截断形", "Subquadrate / short thick / truncated", "Subcuadrada / corta / truncada"),
        st("rounded_globose", "圆形 / 近圆形 / 球形", "Circular / subcircular / globose", "Circular / subcircular / globosa"),
        st("cordate_trapezoid", "心形 / 梯形 / 扁平", "Cordate / trapezoidal / flattened", "Cordiforme / trapezoidal / aplanada"),
    ]),
    sp_char("sp_s_head_sides", "soldier", "head", "头两侧缘", "Lateral margins of head", "Márgenes laterales cefálicos", [
        st("parallel", "平行或近平行", "Parallel or subparallel", "Paralelos o subparalelos"),
        st("narrowed_front", "向前收窄", "Narrowing anteriorly", "Estrechados hacia adelante"),
        st("convex_rounded", "圆弧 / 外凸", "Convex / rounded", "Convexos / redondeados"),
        st("constricted", "中部缢缩 / 凹入", "Constricted / concave medially", "Constreñidos medialmente"),
    ]),
    sp_char("sp_s_head_pilosity", "soldier", "head", "头壳毛被", "Head pilosity", "Pilosidad cefálica", [
        st("glabrous_sparse", "光裸 / 极稀毛 / 疏毛", "Glabrous / sparsely setose", "Glabra / escasamente pilosa"),
        st("dense", "密毛 / 多毛", "Densely setose / hairy", "Densamente pilosa"),
    ]),
    sp_char("sp_s_frons_profile", "soldier", "head", "额部与额峰", "Frons profile & ridges", "Perfil frontal y crestas", [
        st("flat_sloping", "平坦或缓倾", "Flat or gently sloping", "Plana o suavemente inclinada"),
        st("raised_ridged", "隆起 / 具额峰、额脊或双叶", "Raised / with frontal ridge, lobes or bilobed", "Elevada / con cresta o lóbulos frontales"),
        st("steep_truncated", "陡立 / 垂直平截 / 凹入（堵口型）", "Steep / vertically truncated / concave (phragmotic)", "Abrupta / truncada verticalmente (fragmótica)"),
    ]),
    sp_char("sp_s_head_horns", "soldier", "head", "额角与颊角突起", "Frontal & genal horns", "Cuernos frontales y genales", [
        st("two_pairs", "触角窝上下各一（具额角与颊角）", "Two pairs (frontal & genal horns)", "Dos pares (cuernos frontales y genales)"),
        st("one_pair", "仅具一对角状突（额角或颊角）", "Single pair of horn-like projections", "Un solo par de proyecciones"),
        st("absent", "无额角与颊角突起", "Absent", "Ausentes"),
    ]),
    sp_char("sp_s_head_sculpture", "soldier", "head", "头表刻纹与皱纹", "Head surface sculpture", "Escultura cefálica", [
        st("rugose_wrinkled", "粗糙 / 具皱纹、刻点或颗粒", "Rugose / wrinkled / punctate / granulose", "Rugosa / arrugada / punteada"),
        st("smooth", "光滑无皱纹", "Smooth", "Lisa"),
    ]),
    sp_char("sp_s_epicranial_suture", "soldier", "head", "头盖缝（Y 形缝）", "Epicranial (Y) suture", "Sutura epicraneal (en Y)", [
        st("visible", "明显 / 可见", "Distinct / visible", "Visible / distinta"),
        st("indistinct", "不显 / 缺如", "Indistinct or absent", "Indistinta o ausente"),
    ]),
    sp_char("sp_s_head_profile", "soldier", "head", "头顶侧视轮廓", "Vertex profile (side view)", "Perfil del vértice (vista lateral)", [
        st("flat", "平直 / 平坦", "Straight / flat", "Recto / plano"),
        st("concave", "凹入", "Concave", "Cóncavo"),
        st("convex", "凸出", "Convex", "Convexo"),
    ]),
    sp_char("sp_s_nasus_tube", "soldier", "head", "象鼻 / 额管", "Nasus / frontal tube", "Naso / tubo frontal", [
        st("absent", "无象鼻与额管", "Absent", "Ausente"),
        st("conical_short", "圆锥形 / 短粗象鼻或短额管", "Conical / short stout nasus or tube", "Cónico / corto y robusto"),
        st("cylindrical_long", "细长圆柱形象鼻 / 长额管", "Slender cylindrical nasus / long tube", "Cilíndrico delgado / tubo largo"),
    ]),
    sp_char("sp_s_fontanelle", "soldier", "head", "囟（额腺孔）", "Fontanelle", "Fontanela", [
        st("large_tubular", "大型孔口 / 短管状前伸", "Large pore / tubular projecting", "Poro grande / tubular proyectado"),
        st("small_dot", "小圆 / 点状 / 沟状", "Small circular / dot-like / grooved", "Pequeña / puntiforme / acanalada"),
        st("absent", "缺 / 不显", "Absent or indistinct", "Ausente o indistinta"),
    ]),
    sp_char("sp_s_antennal_seg3", "soldier", "head", "触角第 3 节", "3rd antennal segment", "3.er segmento antenal", [
        st("enlarged_long", "膨大 / 棒状 / 明显长于第 2 节", "Enlarged / clavate / longer than 2nd", "Engrosado / más largo que el 2.º"),
        st("subequal", "与第 2 节近等长", "Subequal to 2nd", "Subigual al 2.º"),
        st("short", "短于第 2 节（最小）", "Shorter than 2nd", "Más corto que el 2.º"),
    ]),
    sp_char("sp_s_eyes", "soldier", "head", "复眼 / 眼点", "Eyes / eyespots", "Ojos / manchas oculares", [
        st("pigmented_black", "具黑色或深色色素", "Pigmented (black or dark)", "Pigmentados (negros u oscuros)"),
        st("pale_spot", "淡色 / 白色 / 点状退化", "Pale / unpigmented / spot-like", "Pálidos / puntiformes"),
        st("absent", "无复眼", "Absent", "Ausentes"),
    ]),
    sp_char("sp_s_labrum_apex", "soldier", "mouthparts", "上唇端部", "Labrum apex", "Ápice del labro", [
        st("pointed_triangular", "尖锐 / 三角形 / 尖舌形", "Pointed / triangular", "Agudo / triangular"),
        st("rounded_tongue", "半圆 / 宽圆 / 舌形", "Rounded / semicircular / tongue-shaped", "Redondeado / semicircular"),
        st("truncate_bilobed", "截平 / 微凹 / 双叶 / 双叉", "Truncate / emarginate / bilobed / forked", "Truncado / escotado / bilobulado"),
    ]),
    sp_char("sp_s_labrum_hyaline", "soldier", "mouthparts", "上唇透明端突", "Labrum hyaline tip", "Ápice hialino del labro", [
        st("present", "具透明端 / 透明尖突", "Hyaline tip present", "Con ápice hialino"),
        st("absent", "无透明端突", "Hyaline tip absent", "Sin ápice hialino"),
    ]),
    sp_char("sp_s_mandible_sym", "soldier", "mouthparts", "上颚对称性与类型", "Mandible symmetry & type", "Simetría y tipo mandibular", [
        st("symmetric", "左右对称（啃咬/剪刀型）", "Symmetric (biting/crushing)", "Simétricas"),
        st("asymmetric_snapping", "强烈不对称 / 扭颚（弹击型）", "Strongly asymmetric / twisted (snapping)", "Fuertemente asimétricas (chasqueo)"),
        st("vestigial", "退化极小（象鼻兵型）", "Vestigial / reduced (nasute)", "Vestigiales (nasute)"),
    ]),
    sp_char("sp_s_mandible_shape", "soldier", "mouthparts", "上颚弯曲度", "Mandible curvature", "Curvatura mandibular", [
        st("straight_slight", "直 / 剑形 / 仅端部微弯", "Straight / sword-like / slightly curved tip", "Rectas / ligeramente curvadas en el ápice"),
        st("saber_curved", "军刀状 / 镰刀状 / 明显弯曲", "Saber-like / distinctly curved", "En sable / claramente curvadas"),
        st("short_hooked", "短粗强弯 / 钩状", "Short stout / strongly hooked", "Cortas, robustas o ganchudas"),
    ]),
    sp_char("sp_s_mandible_teeth", "soldier", "mouthparts", "上颚缘齿", "Mandibular marginal teeth", "Dientes marginales mandibulares", [
        st("smooth_basal_only", "光滑无齿（或仅基部缺刻/微齿）", "Smooth (or minute basal crenulations only)", "Lisas (o solo muescas basales)"),
        st("1_2_teeth", "具 1–2 枚明显缘齿", "1–2 distinct marginal teeth", "1–2 dientes marginales"),
        st("3_plus_or_serrate", "3 枚以上缘齿或锯齿状", "3+ teeth or serrate", "3+ dientes o aserradas"),
    ]),
    sp_char("sp_s_mandible_hump", "soldier", "mouthparts", "上颚基瘤", "Mandible basal hump", "Protuberancia basal mandibular", [
        st("prominent", "基瘤明显 / 基部膨大突出", "Prominent basal hump / swollen base", "Protuberancia basal prominente"),
        st("weak_absent", "基瘤弱 / 平坦或无基瘤", "Weak, flat or absent", "Débil o ausente"),
    ]),
    sp_char("sp_s_left_tooth_pos", "soldier", "mouthparts", "左上颚主齿位置", "Left mandible main tooth position", "Posición del diente principal izquierdo", [
        st("apical_half", "位于端半 / 近端部", "In apical half", "En la mitad apical"),
        st("middle", "位于中部", "Medial / at middle", "Medial"),
        st("basal_half", "位于基半 / 近基部", "In basal half", "En la mitad basal"),
    ]),
    sp_char("sp_s_right_mandible_teeth", "soldier", "mouthparts", "右上颚缘齿", "Right mandible marginal teeth", "Dientes de la mandíbula derecha", [
        st("toothless", "无明显缘齿 / 光滑", "Toothless / smooth", "Sin dientes / lisa"),
        st("toothed", "具 1 枚或以上缘齿", "With 1 or more marginal teeth", "Con 1 o más dientes"),
    ]),
    sp_char("sp_s_postmentum_waist", "soldier", "mouthparts", "后颏腰区", "Postmentum waist", "Cintura del postmentón", [
        st("narrow_waisted", "腰区明显狭缩 / 棒状", "Distinctly constricted waist / club-shaped", "Cintura claramente estrechada"),
        st("broad_parallel", "两侧近平行 / 弱收窄", "Subparallel / weakly narrowed", "Subparalelo / poco estrechado"),
    ]),
    sp_char("sp_s_pronotum_shape", "soldier", "thorax", "前胸背板形态", "Pronotum shape", "Forma del pronoto", [
        st("flat", "扁平 / 浅弧形", "Flat / weakly arched", "Plano"),
        st("saddle", "马鞍形（前叶翘起）", "Saddle-shaped (anterior lobe raised)", "En silla de montar"),
    ]),
    sp_char("sp_s_pronotum_vs_head", "soldier", "thorax", "前胸背板宽与头宽比", "Pronotum vs head width", "Ancho del pronoto vs cabeza", [
        st("wider", "宽于头壳", "Wider than head", "Más ancho que la cabeza"),
        st("subequal", "与头壳近等宽", "Subequal to head width", "Subigual a la cabeza"),
        st("narrower", "窄于头壳", "Narrower than head", "Más estrecho que la cabeza"),
    ]),
    sp_char("sp_s_femora", "soldier", "thorax", "腿节膨大程度", "Femora inflation", "Engrosamiento femoral", [
        st("swollen", "肥厚 / 膨大 / 粗壮", "Swollen / stout / enlarged", "Engrosados / robustos"),
        st("slender", "细长 / 不膨大", "Slender / not swollen", "Delgados / no engrosados"),
    ]),
    sp_char("sp_s_pronotum_ant", "soldier", "thorax", "前胸背板前缘", "Pronotum anterior margin", "Margen anterior del pronoto", [
        st("smooth_shallow", "平直或宽浅凹", "Straight or shallowly concave", "Recto o levemente cóncavo"),
        st("deep_notched", "深凹 / V 形或角状缺刻", "Deeply emarginate / V-notched", "Profundamente escotado / en V"),
        st("serrate_or_lobed", "具锯齿 / 棘刺 / 波状前突", "Serrate / spined / median projection", "Aserrado / espinoso / proyectado"),
    ]),
    sp_char("sp_s_pronotum_post", "soldier", "thorax", "前胸背板后缘", "Pronotum posterior margin", "Margen posterior del pronoto", [
        st("straight_convex", "平直或圆弧", "Straight or convex", "Recto o convexo"),
        st("concave_notched", "微凹或明显凹缺", "Emarginate / concave", "Escotado / cóncavo"),
    ]),
    sp_char("sp_s_tibial_spurs", "soldier", "thorax", "胫节距式", "Tibial spur formula", "Fórmula de espolones tibiales", [
        st("3_3_3", "3:3:3", "3:3:3", "3:3:3"),
        st("3_2_2", "3:2:2", "3:2:2", "3:2:2"),
        st("2_2_2", "2:2:2", "2:2:2", "2:2:2"),
        st("other", "其他（如 3:3:2 / 4:3:3 等）", "Other (e.g. 3:3:2 / 4:3:3)", "Otra (p. ej. 3:3:2 / 4:3:3)"),
    ]),
    sp_char("sp_s_polymorphism", "soldier", "thorax", "兵蚁多型性", "Soldier polymorphism", "Polimorfismo de soldados", [
        st("monomorphic", "单型", "Monomorphic", "Monomórfico"),
        st("dimorphic", "二型（大/小兵蚁）", "Dimorphic (major/minor)", "Dimórfico (mayor/menor)"),
        st("trimorphic", "三型（大/中/小兵蚁）", "Trimorphic (major/medium/minor)", "Trimórfico"),
    ]),

    # ===================== ALATE (16 traits) =====================
    sp_char("sp_a_head_color", "alate", "head", "头壳颜色", "Head color", "Color de la cabeza", [
        st("pale_yellow", "淡黄 / 黄色 / 黄褐", "Pale yellow / yellow-brown", "Amarillo / pardo amarillento"),
        st("red_brown", "红褐 / 棕褐 / 橙褐", "Reddish / chestnut brown", "Pardo rojizo / castaño"),
        st("dark_black", "深褐 / 黑褐 / 黑色", "Dark brown / blackish", "Pardo oscuro / negro"),
    ]),
    sp_char("sp_a_head_shape", "alate", "head", "头壳轮廓", "Head shape", "Forma de la cabeza", [
        st("rounded", "圆形 / 近圆形", "Circular / subcircular", "Circular / subcircular"),
        st("ovoid", "卵形 / 椭圆形", "Ovoid / elliptical", "Ovoide / elíptica"),
        st("quadrate_rect", "近方形 / 长方形", "Subquadrate / rectangular", "Subcuadrada / rectangular"),
    ]),
    sp_char("sp_a_head_post", "alate", "head", "头后缘轮廓", "Posterior head margin", "Margen posterior cefálico", [
        st("evenly_rounded", "均匀圆弧 / 半圆形", "Evenly rounded / semicircular", "Uniformemente redondeado"),
        st("wavy_straight", "平直 / 波状 / 不均匀", "Straight / wavy / uneven", "Recto / ondulado"),
    ]),
    sp_char("sp_a_epicranial_suture", "alate", "head", "头盖缝（Y 形缝）", "Epicranial (Y) suture", "Sutura epicraneal (en Y)", [
        st("visible", "明显 / 可见", "Distinct / visible", "Visible / distinta"),
        st("indistinct", "不显 / 缺如", "Indistinct or absent", "Indistinta o ausente"),
    ]),
    sp_char("sp_a_fontanelle", "alate", "head", "囟（额腺点）", "Fontanelle", "Fontanela", [
        st("distinct_large", "大而明显 / 裂隙 / 凹陷 / 斑状", "Large / distinct / slit or pale spot", "Grande / distinta / hendidura"),
        st("small_dot", "小点状 / 不显", "Small dot / indistinct", "Pequeña / puntiforme"),
        st("absent", "无囟", "Absent", "Ausente"),
    ]),
    sp_char("sp_a_eye_prominence", "alate", "head", "复眼大小与突出度", "Eye size & prominence", "Tamaño y prominencia ocular", [
        st("large_prominent", "大而明显突出", "Large and prominent", "Grandes y prominentes"),
        st("small_flat", "小或中等 / 不突出", "Small to medium / weakly protruding", "Pequeños o poco prominentes"),
    ]),
    sp_char("sp_a_eye_size", "alate", "head", "复眼相对大小", "Eye size relative to head", "Tamaño ocular relativo", [
        st("small", "小（小于头宽 1/4）", "Small (< 1/4 head width)", "Pequeños (< 1/4 ancho cefálico)"),
        st("medium", "中等（约头宽 1/4–1/3）", "Medium (1/4–1/3 head width)", "Medianos (1/4–1/3 ancho cefálico)"),
        st("large", "大（大于头宽 1/3）", "Large (> 1/3 head width)", "Grandes (> 1/3 ancho cefálico)"),
    ]),
    sp_char("sp_a_ocellus_eye", "alate", "head", "单眼与复眼位置", "Ocellus–eye distance", "Posición ocelo–ojo", [
        st("touching", "与复眼相接或紧贴", "Touching or almost touching eye", "Tocando o casi tocando el ojo"),
        st("close", "近复眼（间距小于单眼宽）", "Close (distance < ocellus width)", "Cercano (distancia < ancho del ocelo)"),
        st("separated", "明显分离（间距 ≥ 单眼宽）", "Well separated (distance ≥ ocellus width)", "Separado (distancia ≥ ancho del ocelo)"),
        st("absent", "无单眼", "Ocelli absent", "Sin ocelos"),
    ]),
    sp_char("sp_a_ocellus_shape", "alate", "head", "单眼形状", "Ocellus shape", "Forma del ocelo", [
        st("round", "圆形 / 近圆形", "Circular / subcircular", "Circular / subcircular"),
        st("oval", "卵形 / 椭圆形", "Oval / elliptical", "Oval / elíptico"),
    ]),
    sp_char("sp_a_antennal_seg3", "alate", "head", "触角第 3 节", "3rd antennal segment", "3.er segmento antenal", [
        st("longer", "长于第 2 节", "Longer than 2nd", "Más largo que el 2.º"),
        st("subequal", "与第 2 节近等长", "Subequal to 2nd", "Subigual al 2.º"),
        st("shorter", "短于第 2 节（最小）", "Shorter than 2nd", "Más corto que el 2.º"),
    ]),
    sp_char("sp_a_postclypeus", "alate", "head", "后唇基隆起", "Postclypeus convexity", "Convexidad del postclípeo", [
        st("flat", "平坦 / 不隆起", "Flat / not inflated", "Plano / no inflado"),
        st("inflated", "隆起 / 拱起 / 膨大", "Inflated / arched / convex", "Inflado / arqueado"),
    ]),
    sp_char("sp_a_postclypeus_color", "alate", "head", "后唇基色泽", "Postclypeus vs head color", "Color del postclípeo vs cabeza", [
        st("paler", "较头色浅", "Paler than head", "Más pálido que la cabeza"),
        st("concolorous", "与头同色或更深", "Concolorous or darker", "Del mismo color o más oscuro"),
    ]),
    sp_char("sp_a_pronotum_vs_head", "alate", "thorax", "前胸背板色泽与斑纹", "Pronotum color & markings", "Color y manchas del pronoto", [
        st("concolorous", "与头同色", "Concolorous with head", "Del mismo color que la cabeza"),
        st("paler", "明显浅于头（如黄色）", "Distinctly paler than head", "Más pálido que la cabeza"),
        st("t_mark", "具 T 形 / 十字形淡斑", "With pale T- or cross-shaped mark", "Con marca pálida en T o cruz"),
    ]),
    sp_char("sp_a_pronotum_shape", "alate", "thorax", "前胸背板轮廓", "Pronotum shape", "Forma del pronoto", [
        st("semicircular", "半圆形 / 新月形", "Semicircular / crescent-shaped", "Semicircular / semilunar"),
        st("trapezoidal", "梯形 / 亚梯形", "Trapezoidal / subtrapezoidal", "Trapezoidal"),
        st("quadrate_reniform", "近方形 / 肾形 / 扁平矩形", "Subquadrate / reniform / flat rectangular", "Subcuadrado / reniforme"),
    ]),
    sp_char("sp_a_pronotum_vs_head_w", "alate", "thorax", "前胸背板宽与头宽比", "Pronotum vs head width", "Ancho del pronoto vs cabeza", [
        st("wider", "宽于头", "Wider than head", "Más ancho que la cabeza"),
        st("subequal", "与头近等宽", "Subequal to head width", "Subigual a la cabeza"),
        st("narrower", "窄于头", "Narrower than head", "Más estrecho que la cabeza"),
    ]),
    sp_char("sp_a_leg_color", "alate", "thorax", "足色（股节与胫节）", "Leg coloration (femora & tibiae)", "Coloración de patas", [
        st("all_pale_yellow", "全淡黄 / 黄色", "Uniformly pale yellow", "Uniformemente amarillo pálido"),
        st("bicolored_femur_dark", "双色（股节褐色/深色，胫节淡黄）", "Bicolored (dark femora, pale tibiae)", "Bicolor (fémures oscuros, tibias pálidas)"),
        st("all_dark_brown", "全褐色 / 深褐 / 黑褐", "Uniformly brown to dark brown", "Uniformemente pardo a oscuro"),
    ]),
    sp_char("sp_a_pronotum_post", "alate", "thorax", "前胸背板后缘", "Pronotum posterior margin", "Margen posterior del pronoto", [
        st("straight_convex", "平直或圆弧", "Straight or convex", "Recto o convexo"),
        st("concave_notched", "微凹或明显凹缺", "Emarginate / concave", "Escotado / cóncavo"),
    ]),
    sp_char("sp_a_wing_color", "alate", "wings", "翅膜色泽", "Wing membrane color", "Color de la membrana alar", [
        st("hyaline_pale", "透明 / 淡黄 / 浅色", "Hyaline / pale yellowish", "Hialina / amarillenta pálida"),
        st("brownish_smoky", "浅褐 / 烟褐 / 褐色", "Light brown / smoky / brown", "Pardo claro / ahumada"),
        st("dark_brown", "深褐 / 暗褐 / 黑褐", "Dark brown / fuscous", "Pardo oscuro / negruzca"),
    ]),
    sp_char("sp_a_wing_length", "alate", "wings", "翅相对长度", "Wing length relative to body", "Longitud relativa del ala", [
        st("short", "短（不达腹端 / 短于体长）", "Short (not reaching abdominal apex)", "Cortas (no alcanzan el ápice abdominal)"),
        st("long", "长（超过腹端 / 长于体长）", "Long (extending beyond abdominal apex)", "Largas (superan el ápice abdominal)"),
    ]),
    sp_char("sp_a_wing_surface", "alate", "wings", "翅面毛被与微饰", "Wing pilosity & microsculpture", "Pilosidad y microescultura alar", [
        st("glabrous", "光裸无毛", "Glabrous / bare", "Glabra / sin pelos"),
        st("hairy", "翅面具毛 / 密毛 / 针刺状", "Hairy / setose", "Pilosa / con setas"),
        st("papillose", "具瘤突 / 颗粒 / 点斑", "Papillose / nodulose / punctate", "Papilosa / nodulosa"),
    ]),
    sp_char("sp_a_wing_scale", "alate", "wings", "前翅鳞相对大小", "Forewing scale vs hindwing scale", "Escama del ala anterior", [
        st("large_overlapping", "明显大于后翅鳞（常盖过中胸）", "Distinctly larger than hindwing scale", "Claramente mayor que la posterior"),
        st("subequal_small", "与后翅鳞近等或较小", "Subequal to hindwing scale / small", "Subigual o pequeña"),
    ]),
    sp_char("sp_a_tibial_spurs", "alate", "wings", "胫节距式", "Tibial spur formula", "Fórmula de espolones tibiales", [
        st("3_3_3", "3:3:3", "3:3:3", "3:3:3"),
        st("3_2_2", "3:2:2", "3:2:2", "3:2:2"),
        st("2_2_2", "2:2:2", "2:2:2", "2:2:2"),
        st("other", "其他", "Other", "Otra"),
    ]),
    sp_char("sp_a_arolium", "alate", "wings", "爪间突（中垫）", "Arolium", "Arolio", [
        st("present", "具爪间突", "Present", "Presente"),
        st("absent", "无爪间突", "Absent", "Ausente"),
    ]),

    # ===================== WORKER / PSEUDERGATE (14 traits) =====================
    sp_char("sp_w_head_color", "worker", "head", "头壳颜色", "Head color", "Color de la cabeza", [
        st("pale_yellow", "乳白 / 淡黄 / 黄色 / 浅黄褐", "Whitish / pale yellow / yellow-brown", "Blanquecina / amarillo pálido"),
        st("brown_red", "黄褐 / 红褐 / 棕褐", "Yellow-brown / reddish brown", "Pardo amarillento / rojizo"),
        st("dark_black", "深褐 / 黑褐 / 黑色", "Dark brown / blackish", "Pardo oscuro / negruzca"),
    ]),
    sp_char("sp_w_head_shape", "worker", "head", "头壳轮廓", "Head shape", "Forma de la cabeza", [
        st("rounded", "圆形 / 近圆形", "Circular / subcircular", "Circular / subcircular"),
        st("ovoid", "卵形 / 椭圆形", "Ovoid / elliptical", "Ovoide / elíptica"),
        st("subquadrate", "近方形 / 五边形", "Subquadrate / pentagonal", "Subcuadrada / pentagonal"),
    ]),
    sp_char("sp_w_fontanelle", "worker", "head", "囟 / 额腺斑", "Fontanelle", "Fontanela", [
        st("distinct", "明显（斑点 / 凹陷 / 裂隙）", "Distinct (spot / depression)", "Distinta (mancha / depresión)"),
        st("indistinct_absent", "不显 / 无囟", "Indistinct or absent", "Indistinta o ausente"),
    ]),
    sp_char("sp_w_antennal_seg3", "worker", "head", "触角第 3 节", "3rd antennal segment", "3.er segmento antenal", [
        st("longer", "长于第 2 节", "Longer than 2nd", "Más largo que el 2.º"),
        st("subequal", "与第 2 节近等长", "Subequal to 2nd", "Subigual al 2.º"),
        st("shorter", "短于第 2 节（最小）", "Shorter than 2nd", "Más corto que el 2.º"),
    ]),
    sp_char("sp_w_postclypeus", "worker", "head", "后唇基隆起", "Postclypeus inflation", "Convexidad del postclípeo", [
        st("inflated", "隆起 / 膨大 / 拱起", "Inflated / arched", "Inflado / arqueado"),
        st("flat", "平坦 / 不隆起", "Flat / not inflated", "Plano / no inflado"),
    ]),
    sp_char("sp_w_postclypeus_ratio", "worker", "head", "后唇基长宽比", "Postclypeus length/width ratio", "Proporción largo/ancho del postclípeo", [
        st("short_lt_half", "短于半宽（L < W/2）", "Shorter than half width", "Más corto que la mitad del ancho"),
        st("about_half", "约等于半宽（L ≈ W/2）", "About half width", "Aproximadamente la mitad del ancho"),
        st("long_gt_half", "长于半宽（L > W/2）", "Longer than half width", "Más largo que la mitad del ancho"),
    ]),
    sp_char("sp_w_mandible_apical", "worker", "mouthparts", "上颚端齿比例", "Mandible apical tooth length", "Proporción del diente apical mandibular", [
        st("short_subequal", "端齿短于或近等于第一缘齿", "Apical tooth shorter than or subequal to M1+2", "Diente apical más corto o subigual a M1+2"),
        st("long_prominent", "端齿明显长于第一缘齿", "Apical tooth distinctly longer than M1+2", "Diente apical claramente más largo que M1+2"),
    ]),
    sp_char("sp_w_mandible_molar", "worker", "mouthparts", "臼齿板脊纹", "Molar plate ridges", "Crestas de la placa molar", [
        st("ridged", "具明显横脊（咀嚼木材/枯落物）", "With distinct transverse ridges", "Con crestas transversales"),
        st("smooth_concave", "凹陷 / 光滑无脊（食土型）", "Concave / smooth without ridges (soil-feeding)", "Cóncava / lisa sin crestas"),
    ]),
    sp_char("sp_w_left_m3_molar", "worker", "mouthparts", "左颚副缘齿与磨突", "Left subsidiary tooth vs molar", "Diente subsidiario izq. vs molar", [
        st("separated_notch", "与磨突分离 / 具明显凹缺", "Separated from molar prominence by notch", "Separado de la prominencia molar"),
        st("just_clear", "恰好离开磨突 / 与磨突缘平齐", "Just clear of / flush with molar prominence", "Justo libre o al ras de la prominencia molar"),
        st("touching_hidden", "紧贴或隐于磨突之后", "Touching or obscured by molar prominence", "Tocando u oculto tras la prominencia molar"),
    ]),
    sp_char("sp_w_pronotum_shape", "worker", "thorax", "前胸背板形态", "Pronotum shape", "Forma del pronoto", [
        st("flat", "扁平", "Flat", "Plano"),
        st("saddle", "马鞍形", "Saddle-shaped", "En silla de montar"),
    ]),
    sp_char("sp_w_pronotum_ant", "worker", "thorax", "前胸背板前缘", "Pronotum anterior margin", "Margen anterior del pronoto", [
        st("smooth", "平直 / 无缺刻", "Straight / entire", "Recto / sin escotadura"),
        st("notched", "微凹 / 具缺刻", "Emarginate / notched", "Escotado / con muesca"),
    ]),
    sp_char("sp_w_fore_tibia", "worker", "thorax", "前足胫节形态", "Fore tibia shape", "Forma de la tibia anterior", [
        st("inflated", "膨大 / 粗壮（掘土型）", "Inflated / stout", "Engrosada / robusta"),
        st("slender", "细长 / 不膨大", "Slender / not inflated", "Delgada / no engrosada"),
        st("scooped", "具勺状凹槽", "With spoon-shaped excavation", "Con excavación en forma de cuchara"),
    ]),
    sp_char("sp_w_fore_tibia_spur3", "worker", "thorax", "前足胫节第三端距", "Fore tibia 3rd apical spur", "3.er espolón tibial anterior", [
        st("distinct", "发达 / 明显", "Well-developed / distinct", "Desarrollado / distinto"),
        st("reduced_absent", "退化极小 / 缺失", "Vestigial / minute / absent", "Vestigial / ausente"),
    ]),
    sp_char("sp_w_tibial_spurs", "worker", "thorax", "胫节距式", "Tibial spur formula", "Fórmula de espolones tibiales", [
        st("3_3_3", "3:3:3", "3:3:3", "3:3:3"),
        st("3_2_2", "3:2:2", "3:2:2", "3:2:2"),
        st("2_2_2", "2:2:2", "2:2:2", "2:2:2"),
        st("other", "其他", "Other", "Otra"),
    ]),
    sp_char("sp_w_enteric_valve", "worker", "gut", "肠瓣（P2）骨化与刺", "Enteric valve armature", "Armadura de la válvula entérica", [
        st("spiny_armed", "具刺 / 鳞片强骨化", "Spiny / strongly sclerotized scales", "Con espinas / escamas esclerotizadas"),
        st("unarmed_simple", "无刺 / 简单膜质", "Unarmed / simple", "Sin espinas / simple"),
    ]),
    sp_char("sp_w_ev_position", "worker", "gut", "肠瓣基座位置", "Enteric valve seating position", "Posición de la válvula entérica", [
        st("ventral_ventrolateral", "腹位 / 腹侧位", "Ventral / ventrolateral", "Ventral / ventrolateral"),
        st("lateral_left", "左侧位 / 侧位", "Lateral / left side", "Lateral / lado izquierdo"),
        st("dorsal_dorsolateral", "背位 / 背侧位", "Dorsal / dorsolateral", "Dorsal / dorsolateral"),
    ]),
    sp_char("sp_w_ev_seating", "worker", "gut", "肠瓣基座形态", "Enteric valve seating lobes", "Lóbulos de la válvula entérica", [
        st("trilobed", "三叶状（弱或强三叶）", "Trilobed", "Trilobulada"),
        st("bilobed_simple", "二叶状 / 简单环状或唇缘", "Bilobed / simple ring or rim", "Bilobulada / simple"),
    ]),
    sp_char("sp_w_ev_neck", "worker", "gut", "肠瓣基座柄/颈", "Enteric valve seating stalk", "Pedúnculo de la válvula entérica", [
        st("sessile", "无柄 / 直接着生", "Sessile / without neck", "Sésil / sin cuello"),
        st("necked", "具短颈或长颈", "With short or long neck", "Con cuello corto o largo"),
    ]),
    sp_char("sp_w_ev_cushions", "worker", "gut", "肠瓣内垫纹饰", "Enteric valve cushion sculpture", "Escultura de los cojinetes entéricos", [
        st("smooth", "光滑无纹", "Smooth", "Lisos"),
        st("scaly", "呈鳞状 / 弱鳞状", "Scaly / weakly scaly", "Escamosos"),
        st("reticulate", "具网纹", "Reticulate", "Reticulados"),
    ]),
    sp_char("sp_w_midgut_junction", "worker", "gut", "中肠—后肠交界", "Midgut–hindgut junction", "Unión intestino medio–posterior", [
        st("overlapping_mixed", "重叠 / 具混合段", "Overlapping / with mixed segment", "Superpuesta / con segmento mixto"),
        st("transverse_oblique", "横向或斜向（无明显重叠）", "Transverse or oblique (no overlap)", "Transversal u oblicua (sin solapamiento)"),
    ]),
    sp_char("sp_w_dehiscence", "worker", "gut", "工蚁腹部开裂（自爆）", "Abdominal dehiscence", "Dehiscencia abdominal", [
        st("present", "具腹部开裂 / 弱开裂", "Dehiscent (present)", "Dehiscente (presente)"),
        st("absent", "未见开裂 / 不开裂", "Non-dehiscent (absent)", "No dehiscente (ausente)"),
    ]),
    sp_char("sp_w_polymorphism", "worker", "thorax", "工蚁多型性", "Worker polymorphism", "Polimorfismo de obreras", [
        st("monomorphic", "单型", "Monomorphic", "Monomórfica"),
        st("dimorphic", "二型（大/小工蚁）", "Dimorphic (major/minor)", "Dimórfica (mayor/menor)"),
    ]),
]

CASTE_MAP = {
    "兵蚁": "soldier",
    "大型兵蚁": "soldier_major",
    "小型兵蚁": "soldier_minor",
    "中型兵蚁": "soldier_medium",
    "大兵蚁": "soldier_major",
    "小兵蚁": "soldier_minor",
    "中兵蚁": "soldier_medium",
    "soldier": "soldier",
    "有翅成虫": "alate",
    "成虫": "alate",
    "alate": "alate",
    "工蚁": "worker",
    "大型工蚁": "worker_major",
    "小型工蚁": "worker_minor",
    "大工蚁": "worker_major",
    "小工蚁": "worker_minor",
    "拟工蚁": "worker",
    "假工蚁": "worker",
    "若虫": "worker",
    "worker": "worker",
    "pseudergate": "worker",
}

SOLDIER_SUBCASTE_RE = re.compile(r"(大(?:型)?兵(?:蚁)?|中(?:型)?兵(?:蚁)?|小(?:型)?兵(?:蚁)?)\s*[:：]")
WORKER_SUBCASTE_RE = re.compile(r"(大(?:型)?工(?:蚁)?|小(?:型)?工(?:蚁)?)\s*[:：]")

COMPARISON_SENT_RE = re.compile(
    r"区别于|不同于|与本属其他|与\s*[A-Z][a-z]+|较\s*[A-Z][a-z]+|相比|近似于|近缘于"
)

# Ordered anatomical subject detectors for clause-level binding.
# Earlier rules are more specific; we look for the FIRST subject mentioned near the start
# or anywhere as an explicit organ cue in the clause.
SUBJECT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("enteric_valve", re.compile(r"肠瓣|P2(?:\b|位|具|无|呈)|消化道|中肠|后肠|内垫|垫之外|混合(?:肠)?段")),
    ("fore_tibia", re.compile(r"前(?:足)?胫节")),
    ("femur", re.compile(r"(?:后足?|前足?|中足?)?(?:腿节|股节)")),
    ("tibia_spur", re.compile(r"胫节?距式|胫距式|端距式|爪间突|中垫")),
    ("pronotum", re.compile(r"前胸背板")),
    ("postmentum", re.compile(r"后颏")),
    ("postclypeus", re.compile(r"后唇基|(?<![前])唇基")),
    ("labrum", re.compile(r"(?<![连至])上唇(?!端长)")),
    ("left_mandible", re.compile(r"左内颚|左上颚|左大颚|左颚")),
    ("right_mandible", re.compile(r"右内颚|右上颚|右大颚|右颚")),
    ("mandible", re.compile(r"(?<![连无至])(?<!不连)(?:上颚|大颚|颚齿)")),
    ("nasus", re.compile(r"(?<![连无至去])(?<!不连)(?:象鼻|鼻突|鼻区|鼻端|额管|(?<!前胸背板)(?<!去)喙)")),
    ("fontanelle", re.compile(r"囟|额腺(?:孔|点)?")),
    ("antenna", re.compile(r"触角")),
    ("ocellus", re.compile(r"单眼")),
    ("eye", re.compile(r"复眼|眼点")),
    ("wing_scale", re.compile(r"前?翅鳞")),
    ("wing", re.compile(r"(?:前|后)?翅(?:膜|面|片|脉|色|长)?")),
    ("frons", re.compile(r"额(?:部|峰|脊|面|突|盾|坡|角)|头前部|颊角|触角窝上下")),
    ("suture", re.compile(r"头盖缝|颅(?:中)?缝|Y\s*形?缝")),
    ("head", re.compile(
        r"头壳|头部|头顶|(?<![前后中复单])头(?:呈|近|亚|略|较|为|大|小|长|短|宽|狭|窄|扁|圆|卵|方|矩|心|梯|梨|黄|淡|深|暗|红|棕|黑|栗|橙|锈|草|稻|乳|疏|密|被|具|无|光|侧|两|表|后缘|多少|颇|稍)|头(?:壳|部)?(?=[与和及、]\s*(?:触角|体))"
    )),
    ("other_organ", re.compile(r"前唇基|中胸|后胸|中、后胸|腹部|腹板|背板|尾须|针突|刺突|转节|跗节|体长|体色|体(?:密|疏|被|呈|与|稻|淡|黄|褐)")),
]


def split_subcastes(text: str, base_caste: str) -> list[tuple[str, str]]:
    pat = SOLDIER_SUBCASTE_RE if base_caste == "soldier" else (WORKER_SUBCASTE_RE if base_caste == "worker" else None)
    if not pat:
        return [(base_caste, text)]
    matches = list(pat.finditer(text))
    if not matches:
        return [(base_caste, text)]
    chunks: list[tuple[str, str]] = []
    if matches[0].start() > 0:
        prefix = text[:matches[0].start()].strip()
        if prefix:
            chunks.append((base_caste, prefix))
    for i, m in enumerate(matches):
        hdr = m.group(1)
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if not body:
            continue
        if hdr.startswith("大"):
            sc = f"{base_caste}_major"
        elif hdr.startswith("中"):
            sc = f"{base_caste}_medium"
        else:
            sc = f"{base_caste}_minor"
        chunks.append((sc, body))
    return chunks


def detect_clause_subject(clause: str, prev_subj: str | None) -> str | None:
    """Detect the primary anatomical subject of a clause; inherit prev_subj if none."""
    # 剥离「头（图 281）多少呈方形」这类图号括注，否则主语认不出来
    clause = re.sub(r"[（(][^）)]{0,30}[）)]", "", clause)
    # "头与体毛中等多" 这类毛被句不构成头壳颜色的主语，避免下一分句「黄褐色」被继承成头色
    if re.search(r"头[与和及、](?:触角|体)[^，；。]{0,4}毛", clause):
        return None
    best_subj = None
    best_pos = 10**9
    for sname, pat in SUBJECT_PATTERNS:
        m = pat.search(clause)
        if m and m.start() < best_pos:
            # Prefer subjects appearing early (first 12 chars), unless no early subject exists
            best_pos = m.start()
            best_subj = sname
    if best_subj is not None and best_pos <= 10:
        return best_subj
    # If a subject appears later in the clause and prev_subj is None, adopt it
    if best_subj is not None and prev_subj is None:
        return best_subj
    return prev_subj


def iter_subject_clauses(text: str) -> list[tuple[str | None, str]]:
    """Split text into (subject, clause) pairs, skipping comparison sentences."""
    out: list[tuple[str | None, str]] = []
    for sent in re.split(r"[。！？\n]+", text):
        sent = sent.strip()
        if not sent or COMPARISON_SENT_RE.search(sent):
            continue
        subj: str | None = None
        for raw_cl in re.split(r"[；;，,]+", sent):
            cl = raw_cl.strip()
            if not cl:
                continue
            subj = detect_clause_subject(cl, subj)
            out.append((subj, cl))
    return out


def parse_spur_formula(clause: str) -> str | None:
    m = re.search(r"([1-4])\s*[:：\-–—]\s*([1-4])\s*[:：\-–—]\s*([1-4])", clause)
    if not m:
        return None
    f = f"{m.group(1)}_{m.group(2)}_{m.group(3)}"
    if f in ("3_3_3", "3_2_2", "2_2_2"):
        return f
    return "other"


def record(
    bucket: dict[str, list[str]],
    ev: dict[str, list[tuple[str, str]]] | None,
    tid: str,
    state: str,
    clause: str,
    single_valued: bool = False,
) -> None:
    vals = bucket.setdefault(tid, [])
    if single_valued and vals:
        return
    if state not in vals:
        vals.append(state)
        if ev is not None:
            ev.setdefault(tid, []).append((state, clause))


def match_head_color(cl: str, caste: str) -> str | None:
    # Restrict to head-color phrase, excluding hairs/mandibles/antennae/nasus colors
    if re.search(r"毛被|刚毛|短毛|细毛|鼻区|鼻端", cl):
        return None
    m = re.search(r"头(?:壳|部)?\s*[与和及、]\s*(?:触角|体)\s*(?:为|呈|均|皆)?\s*", cl)
    if m:
        seg = cl[m.end():]
        if re.match(r"(?:毛|被毛|疏被|密被|具毛|毛被)", seg):
            return None
    else:
        seg = re.split(r"上颚|触角|前胸|腹部|足|翅", cl)[0]
    if not re.search(r"色|黄|褐|棕|黑|栗|橙|锈|白", seg):
        return None
    if re.search(r"深褐|暗褐|深棕褐|暗棕褐|栗褐|黑褐|黑色|沥青黑|暗红褐|黑棕|暗栗", seg):
        return "dark_black"
    if caste == "worker":
        if re.search(r"红褐|棕褐|橙褐|黄褐|锈褐|褐色", seg):
            return "brown_red"
        if re.search(r"乳白|淡白|白色|淡黄|浅黄|黄色|草黄|稻草黄|淡褐", seg):
            return "pale_yellow"
    else:
        if re.search(r"红褐|棕褐|橙褐|锈褐|红黄|赤褐|暗橙|栗色|红木色|暗红木", seg):
            return "red_brown"
        if re.search(r"淡黄|草黄|浅黄|乳黄|黄色|黄褐|淡褐|稻草黄|淡橙", seg):
            return "pale_yellow"
    return None


def match_antennal_seg3(cl: str) -> str | None:
    if not re.search(r"第\s*[3三]\s*节", cl):
        return None
    if re.search(r"第\s*[3三]\s*节[^，；。]{0,10}(?:膨大|粗大|棒状|(?:明显|显著|略|远|稍)?(?:长于|大于)第\s*[2二])", cl):
        return "longer"
    if re.search(r"第\s*[3三]\s*节[^，；。]{0,10}(?:(?:略|稍|远|明显)?(?:短于|小于)第\s*[2二]|最短|最小)", cl):
        return "shorter"
    if re.search(r"第\s*[3三]\s*节[^，；。]{0,10}(?:等于第\s*[2二]|(?:近|几)?等长|与第\s*[2二]节(?:几|近)?等长)", cl):
        return "subequal"
    if re.search(r"第\s*[2二]\s*节[^，；。]{0,8}(?:长于|大于)第\s*[3三]", cl):
        return "shorter"
    if re.search(r"第\s*[2二]\s*节[^，；。]{0,8}(?:短于|小于)第\s*[3三]", cl):
        return "longer"
    return None


def extract_soldier(text: str, collect_ev: bool = False) -> tuple[dict[str, list[str]], dict[str, list[tuple[str, str]]]]:
    out: dict[str, list[str]] = {}
    ev: dict[str, list[tuple[str, str]]] | None = {} if collect_ev else None

    # Polymorphism detection at full-section level
    if re.search(r"三型|大、中、小(?:型)?兵|大中小型兵", text):
        record(out, ev, "sp_s_polymorphism", "trimorphic", "三型兵蚁", single_valued=True)
    elif re.search(r"二型|两型|大、小(?:型)?兵|大型兵蚁.*小型兵蚁|大兵蚁.*小兵蚁", text, re.S):
        record(out, ev, "sp_s_polymorphism", "dimorphic", "二型兵蚁", single_valued=True)
    elif re.search(r"单型", text):
        record(out, ev, "sp_s_polymorphism", "monomorphic", "单型", single_valued=True)

    for subj, cl in iter_subject_clauses(text):
        # Tibial spurs can appear in any clause containing 距式
        if subj == "tibia_spur" or re.search(r"胫节?距式|胫距式|端距式", cl):
            sp = parse_spur_formula(cl)
            if sp:
                record(out, ev, "sp_s_tibial_spurs", sp, cl, single_valued=True)

        # ---- HEAD ----
        if subj == "head":
            hc = match_head_color(cl, "soldier")
            if hc:
                record(out, ev, "sp_s_head_color", hc, cl, single_valued=True)

            # Head shape (longest-match priority; negative lookbehind prevents 长方形 -> 方形)
            if re.search(r"长方形|矩方形|矩形|圆筒形|圆柱形|卵长方形", cl):
                record(out, ev, "sp_s_head_shape", "rectangular_cylindrical", cl, single_valued=True)
            elif re.search(r"卵形|卵圆形|梨形|椭圆形|长卵形|宽卵形", cl):
                record(out, ev, "sp_s_head_shape", "ovoid_pear", cl, single_valued=True)
            elif re.search(r"(?<![长矩])(?:近方形|亚方形|方形)|短厚|堵口型|截断形", cl):
                record(out, ev, "sp_s_head_shape", "subquadrate_short", cl, single_valued=True)
            elif re.search(r"心形|梯形|背腹扁平", cl):
                record(out, ev, "sp_s_head_shape", "cordate_trapezoid", cl, single_valued=True)
            elif re.search(r"(?<![卵椭半])(?:近圆形|圆形|球形|近球形)", cl):
                record(out, ev, "sp_s_head_shape", "rounded_globose", cl, single_valued=True)

            # Head sides
            if re.search(r"中部(?:明显|显著|微|略)?(?:缢缩|凹入|收缩)|两侧(?:中部)?(?:缢缩|内凹)", cl):
                record(out, ev, "sp_s_head_sides", "constricted", cl)
            elif re.search(r"两侧(?:近于?|几|直而)?平行|侧缘(?:近于?|几)?平行", cl):
                record(out, ev, "sp_s_head_sides", "parallel", cl)
            elif re.search(r"向前(?:略|微|明显|显著|渐)?(?:收窄|变狭|渐窄|缩小)|前端(?:明显|显著)?(?:收窄|变狭)", cl):
                record(out, ev, "sp_s_head_sides", "narrowed_front", cl)
            elif re.search(r"两侧(?:圆弧|微凸|外凸|圆凸|呈弧形|圆)|侧缘(?:圆弧|弧形|外凸)", cl):
                record(out, ev, "sp_s_head_sides", "convex_rounded", cl)

            # Vertex profile in side view
            if re.search(r"(?:头顶|颅顶|头背缘)", cl) and not re.search(r"连接线|鼻与", cl):
                if re.search(r"(?:头顶|颅顶|头背缘)[^，；。]{0,10}(?:平直|平坦)", cl):
                    record(out, ev, "sp_s_head_profile", "flat", cl, single_valued=True)
                if re.search(r"(?:头顶|颅顶|头背缘)[^，；。]{0,10}凹", cl):
                    record(out, ev, "sp_s_head_profile", "concave", cl, single_valued=True)
                if re.search(r"(?:头顶|颅顶|头背缘)[^，；。]{0,10}凸", cl):
                    record(out, ev, "sp_s_head_profile", "convex", cl, single_valued=True)

            # Head pilosity
            if re.search(r"(?<![不无])(?:密被|被密|密生|多毛|密布).*毛|毛(?:甚|颇|较)密", cl):
                record(out, ev, "sp_s_head_pilosity", "dense", cl, single_valued=True)
            elif re.search(r"光裸|无毛|极稀毛|疏(?:被|生|布).*毛|具少量毛|毛(?:极)?稀", cl):
                record(out, ev, "sp_s_head_pilosity", "glabrous_sparse", cl, single_valued=True)

            # Head surface sculpture
            if re.search(r"粗糙|起皱|皱纹|粗皱|颗粒状|点状刻纹|微刻纹", cl):
                record(out, ev, "sp_s_head_sculpture", "rugose_wrinkled", cl, single_valued=True)
            elif re.search(r"光滑|平滑无皱|无皱纹|无刻纹", cl):
                record(out, ev, "sp_s_head_sculpture", "smooth", cl, single_valued=True)

        # ---- SUTURE ----
        if subj == "suture":
            if re.search(r"不显|不明显|缺如|不可见|无Y|无头盖缝", cl):
                record(out, ev, "sp_s_epicranial_suture", "indistinct", cl, single_valued=True)
            elif re.search(r"明显|可见|清楚|清晰|存在|隐约可见", cl):
                record(out, ev, "sp_s_epicranial_suture", "visible", cl, single_valued=True)

        # ---- FRONS & HORNS ----
        if subj == "frons":
            if re.search(r"(?<![不无非])(?:平截|垂直|陡立|堵口|盾状|强烈凹入)", cl):
                record(out, ev, "sp_s_frons_profile", "steep_truncated", cl, single_valued=True)
            elif re.search(r"(?<![不无非])(?:额峰|额脊|隆起|突脊|双峰|双叶|脊状|额突|侧瘤突)", cl):
                record(out, ev, "sp_s_frons_profile", "raised_ridged", cl, single_valued=True)
            elif re.search(r"平坦|缓倾|倾斜|平滑|不隆起", cl):
                record(out, ev, "sp_s_frons_profile", "flat_sloping", cl, single_valued=True)

            if re.search(r"粗糙|起皱|皱纹|粗皱|颗粒", cl):
                record(out, ev, "sp_s_head_sculpture", "rugose_wrinkled", cl, single_valued=True)
            elif re.search(r"光滑|无刻纹|无皱纹", cl):
                record(out, ev, "sp_s_head_sculpture", "smooth", cl, single_valued=True)

            if re.search(r"两对角突|触角窝上下各有一|额角.*颊角|颊角.*额角", cl):
                record(out, ev, "sp_s_head_horns", "two_pairs", cl, single_valued=True)
            elif re.search(r"无额角|无颊角|无角状突", cl):
                record(out, ev, "sp_s_head_horns", "absent", cl, single_valued=True)
            elif re.search(r"额角|颊角|角状突", cl):
                record(out, ev, "sp_s_head_horns", "one_pair", cl, single_valued=True)

        # ---- NASUS / FRONTAL TUBE ----
        if subj == "nasus":
            if re.search(r"无象鼻|无额管|缺象鼻|不具象鼻", cl):
                record(out, ev, "sp_s_nasus_tube", "absent", cl, single_valued=True)
            elif re.search(r"细长|圆柱形|细圆柱|管状|针状|长而细", cl):
                record(out, ev, "sp_s_nasus_tube", "cylindrical_long", cl, single_valued=True)
            elif re.search(r"圆锥形|锥形|短粗|粗短|基部(?:膨大|粗壮)|短圆锥", cl):
                record(out, ev, "sp_s_nasus_tube", "conical_short", cl, single_valued=True)

        # ---- FONTANELLE ----
        if subj == "fontanelle":
            if re.search(r"无囟|囟缺|缺囟|囟(?:点|孔)?(?:不显|不可见|不明显|缺如)|无额腺", cl):
                record(out, ev, "sp_s_fontanelle", "absent", cl, single_valued=True)
            elif re.search(r"囟(?:孔)?(?:大|大型|宽大)|大型孔口|短管状|管状前伸|大而圆|开口大", cl):
                record(out, ev, "sp_s_fontanelle", "large_tubular", cl, single_valued=True)
            elif re.search(r"囟(?:点|孔)?(?:小|微小|点状|小圆)|浅沟|小孔|额腺孔(?:小|明显)", cl):
                record(out, ev, "sp_s_fontanelle", "small_dot", cl, single_valued=True)

        # ---- ANTENNA ----
        if subj == "antenna":
            s3 = match_antennal_seg3(cl)
            if s3 == "longer":
                record(out, ev, "sp_s_antennal_seg3", "enlarged_long", cl, single_valued=True)
            elif s3 == "shorter":
                record(out, ev, "sp_s_antennal_seg3", "short", cl, single_valued=True)
            elif s3 == "subequal":
                record(out, ev, "sp_s_antennal_seg3", "subequal", cl, single_valued=True)

        # ---- EYES ----
        if subj == "eye":
            if re.search(r"无复眼|复眼缺|复眼退化消失|无眼", cl):
                record(out, ev, "sp_s_eyes", "absent", cl, single_valued=True)
            elif re.search(r"黑色|深色|暗色|(?<![无不])具色素|有色素", cl):
                record(out, ev, "sp_s_eyes", "pigmented_black", cl, single_valued=True)
            elif re.search(r"眼点|退化|淡色|白色|无色素|点状|不明显", cl):
                record(out, ev, "sp_s_eyes", "pale_spot", cl, single_valued=True)

        # ---- LABRUM ----
        if subj == "labrum":
            if re.search(r"双叉|分叉|双叶|两叶|微凹|凹入|截平|平截", cl):
                record(out, ev, "sp_s_labrum_apex", "truncate_bilobed", cl, single_valued=True)
            elif re.search(r"尖舌|三角形|端部(?:尖|窄尖|宽尖|略尖)|尖锐|矛状|披针形|相当尖|较尖|略尖|端尖", cl):
                record(out, ev, "sp_s_labrum_apex", "pointed_triangular", cl, single_valued=True)
            elif re.search(r"半圆|舌状|舌形|宽圆|端部圆|圆钝", cl):
                record(out, ev, "sp_s_labrum_apex", "rounded_tongue", cl, single_valued=True)

            if re.search(r"(?:无|缺|不具|不发达)透明端|透明端不发达", cl):
                record(out, ev, "sp_s_labrum_hyaline", "absent", cl, single_valued=True)
            elif re.search(r"透明(?:端|尖|突|舌|区)", cl):
                record(out, ev, "sp_s_labrum_hyaline", "present", cl, single_valued=True)

        # ---- MANDIBLES ----
        if subj in ("mandible", "left_mandible", "right_mandible"):
            # Symmetry / type
            if re.search(r"极退化|高度退化|退化(?:成|为)?小|退化无齿|微颚|退化成点", cl):
                record(out, ev, "sp_s_mandible_sym", "vestigial", cl, single_valued=True)
            elif re.search(r"(?<![几近])不对称|强烈不对称|扭曲|扭颚|弹击|左颚扭曲", cl):
                record(out, ev, "sp_s_mandible_sym", "asymmetric_snapping", cl, single_valued=True)
            elif re.search(r"(?<![不])对称", cl):
                record(out, ev, "sp_s_mandible_sym", "symmetric", cl, single_valued=True)

            # Curvature (check "仅端部弯曲" before general "端部弯曲"; avoid bare single char "直")
            if re.search(r"短粗|粗短|钩状|强弯|强烈(?:内)?弯|强内弯", cl):
                record(out, ev, "sp_s_mandible_shape", "short_hooked", cl, single_valued=True)
            elif re.search(r"剑形|细直|直形|近直|仅端(?:部)?(?:微)?(?:弯|曲|内曲)|端部微(?:弯|内曲)", cl):
                record(out, ev, "sp_s_mandible_shape", "straight_slight", cl, single_valued=True)
            elif re.search(r"军刀状|镰刀状|细长而弯|细弯|明显弯曲|端部(?:弯曲|强弯|内弯)", cl):
                record(out, ev, "sp_s_mandible_shape", "saber_curved", cl, single_valued=True)

            # Marginal teeth (strictly within mandible clause; skip right-mandible-only "无齿" from overriding whole mandible)
            if re.search(r"(?<![无不])(?:锯齿状|粗锯齿|细锯齿|齿刻|倒刺状齿|具倒刺|[3456三四五六]\s*枚(?:缘)?齿|第\s*[3三]\s*枚?齿|多枚(?:缘)?齿)", cl):
                record(out, ev, "sp_s_mandible_teeth", "3_plus_or_serrate", cl)
            elif re.search(r"(?<![无不])(?:[12一两二]\s*枚(?:大|强|小|钝|尖|缘|三角)?齿|一或两枚|具一(?:大|小|锐|钝)?齿)", cl):
                record(out, ev, "sp_s_mandible_teeth", "1_2_teeth", cl)
            elif subj != "right_mandible" and not re.search(r"右(?:上)?颚", cl) and re.search(r"无齿|光滑无齿|无缘齿|齿列全无|内缘光滑|仅基部[^，；。]{0,6}(?:缺刻|微齿|细齿)", cl):
                record(out, ev, "sp_s_mandible_teeth", "smooth_basal_only", cl)

            # Left mandible main tooth position
            if (subj == "left_mandible" or re.search(r"左(?:上)?颚", cl)) and not re.search(r"不清|不显|无齿", cl):
                if re.search(r"(?:端半|近端部|端部(?:四分之一|三分之一|1/3|1/4)|前\s*(?:1/[34]|三分之一|四分之一)|前部|前半)[^，；。]{0,12}齿", cl):
                    record(out, ev, "sp_s_left_tooth_pos", "apical_half", cl, single_valued=True)
                elif re.search(r"(?:中部|中央|中段)[^，；。]{0,10}齿", cl):
                    record(out, ev, "sp_s_left_tooth_pos", "middle", cl, single_valued=True)
                elif re.search(r"(?:基半|近基部|基部(?:附近|三分之一|1/3)|后半)[^，；。]{0,10}齿", cl):
                    record(out, ev, "sp_s_left_tooth_pos", "basal_half", cl, single_valued=True)

            # Right mandible teeth
            if subj == "right_mandible" or re.search(r"右(?:上)?颚", cl):
                if re.search(r"无(?:缘|明显)?齿|光滑|无齿", cl):
                    record(out, ev, "sp_s_right_mandible_teeth", "toothless", cl, single_valued=True)
                elif re.search(r"(?<![无不])(?:具|有)[一二两123]?枚?(?:大|小|微|钝|锐|缘)?齿", cl):
                    record(out, ev, "sp_s_right_mandible_teeth", "toothed", cl, single_valued=True)

            # Mandible basal hump
            if re.search(r"(?:无|缺|不具)基瘤|基瘤(?:弱|平坦|不明显)", cl):
                record(out, ev, "sp_s_mandible_hump", "weak_absent", cl, single_valued=True)
            elif re.search(r"基瘤(?:明显|显著|发达|突出)|具(?:明显)?基瘤|基部(?:膨大|隆起|外突)", cl):
                record(out, ev, "sp_s_mandible_hump", "prominent", cl, single_valued=True)

        # ---- POSTMENTUM ----
        if subj == "postmentum":
            if re.search(r"(?<![不无])(?:狭缩|收缩|细腰|腰狭|棒状|棍棒状|哑铃状|腰部(?:明显)?收窄)", cl):
                record(out, ev, "sp_s_postmentum_waist", "narrow_waisted", cl, single_valued=True)
            elif re.search(r"两侧(?:近)?平行|不形成.{0,2}腰|宽短|略收窄|无明显腰", cl):
                record(out, ev, "sp_s_postmentum_waist", "broad_parallel", cl, single_valued=True)

        # ---- PRONOTUM ----
        if subj == "pronotum":
            if re.search(r"(?<![不非])(?:马鞍形|鞍形|强鞍形|前叶翘起)", cl):
                record(out, ev, "sp_s_pronotum_shape", "saddle", cl, single_valued=True)
            elif re.search(r"扁平|平坦|非鞍形|浅弧形|盾形", cl):
                record(out, ev, "sp_s_pronotum_shape", "flat", cl, single_valued=True)

            if re.search(r"前缘[^，；。]{0,10}(?<![不无])(?:锯齿|棘刺|具刺|波状|前突|中突|突起)", cl):
                record(out, ev, "sp_s_pronotum_ant", "serrate_or_lobed", cl, single_valued=True)
            elif re.search(r"前缘[^，；。]{0,10}(?:深凹|深切|V\s*形|角状缺刻|明显凹缺|深缺刻)", cl):
                record(out, ev, "sp_s_pronotum_ant", "deep_notched", cl, single_valued=True)
            elif re.search(r"前缘[^，；。]{0,10}(?:平直|微凹|浅凹|平整|无凹缺|不凹|圆弧)", cl):
                record(out, ev, "sp_s_pronotum_ant", "smooth_shallow", cl, single_valued=True)

            if re.search(r"后缘[^，；。]{0,10}(?:微凹|浅凹|深凹|凹入|缺刻|凹缺)", cl) and not re.search(r"不凹|无凹缺", cl):
                record(out, ev, "sp_s_pronotum_post", "concave_notched", cl, single_valued=True)
            elif re.search(r"后缘[^，；。]{0,10}(?:平直|直|圆弧|宽圆|无凹缺|不凹)", cl):
                record(out, ev, "sp_s_pronotum_post", "straight_convex", cl, single_valued=True)

            if re.search(r"宽于头|大于头宽", cl):
                record(out, ev, "sp_s_pronotum_vs_head", "wider", cl, single_valued=True)
            elif re.search(r"窄于头|小于头宽|不及头宽", cl):
                record(out, ev, "sp_s_pronotum_vs_head", "narrower", cl, single_valued=True)
            elif re.search(r"与头(?:壳)?(?:近|几)?等宽", cl):
                record(out, ev, "sp_s_pronotum_vs_head", "subequal", cl, single_valued=True)

        # ---- FEMORA ----
        if subj == "femur":
            if re.search(r"(?:不|并不|未)(?:膨大|肥厚)|细长", cl):
                record(out, ev, "sp_s_femora", "slender", cl, single_valued=True)
            elif re.search(r"(?<![不未])(?:膨大|肥厚|粗壮|增粗)", cl):
                record(out, ev, "sp_s_femora", "swollen", cl, single_valued=True)

    # Normalize mandible teeth: if 3_plus_or_serrate is present, it supersedes 1_2_teeth;
    # if toothed states are present, drop smooth_basal_only (which often came from the toothless right mandible)
    if "sp_s_mandible_teeth" in out and len(out["sp_s_mandible_teeth"]) > 1:
        vals = out["sp_s_mandible_teeth"]
        if "3_plus_or_serrate" in vals:
            out["sp_s_mandible_teeth"] = ["3_plus_or_serrate"]
        elif "1_2_teeth" in vals and "smooth_basal_only" in vals:
            out["sp_s_mandible_teeth"] = ["1_2_teeth"]

    return out, ev or {}


def extract_alate(text: str, collect_ev: bool = False) -> tuple[dict[str, list[str]], dict[str, list[tuple[str, str]]]]:
    out: dict[str, list[str]] = {}
    ev: dict[str, list[tuple[str, str]]] | None = {} if collect_ev else None

    for subj, cl in iter_subject_clauses(text):
        if subj == "tibia_spur" or re.search(r"胫节?距式|胫距式|端距式|爪间突|中垫", cl):
            sp = parse_spur_formula(cl)
            if sp:
                record(out, ev, "sp_a_tibial_spurs", sp, cl, single_valued=True)
            if re.search(r"(?:无|缺|不具)爪间突|爪间突缺", cl):
                record(out, ev, "sp_a_arolium", "absent", cl, single_valued=True)
            elif re.search(r"(?<![无缺不])(?:具|有)?爪间突(?:存在|明显)?", cl):
                record(out, ev, "sp_a_arolium", "present", cl, single_valued=True)

        if subj == "suture":
            if re.search(r"不显|不明显|缺如|不可见|无Y|无头盖缝", cl):
                record(out, ev, "sp_a_epicranial_suture", "indistinct", cl, single_valued=True)
            elif re.search(r"明显|可见|清楚|清晰|存在", cl):
                record(out, ev, "sp_a_epicranial_suture", "visible", cl, single_valued=True)

        if subj == "head":
            hc = match_head_color(cl, "alate")
            if hc:
                record(out, ev, "sp_a_head_color", hc, cl, single_valued=True)

            if re.search(r"(?<![卵椭半非不])(?:近圆形|圆形|宽圆形)", cl) and not re.search(r"非.{0,3}圆形", cl):
                record(out, ev, "sp_a_head_shape", "rounded", cl, single_valued=True)
            elif re.search(r"卵形|卵圆形|椭圆形", cl):
                record(out, ev, "sp_a_head_shape", "ovoid", cl, single_valued=True)
            elif re.search(r"长方形|矩方形|近方形|方形", cl):
                record(out, ev, "sp_a_head_shape", "quadrate_rect", cl, single_valued=True)

            if re.search(r"后缘[^，；。]{0,8}(?:均匀圆|半圆形|圆弧|浑圆|宽圆)", cl):
                record(out, ev, "sp_a_head_post", "evenly_rounded", cl, single_valued=True)
            elif re.search(r"后缘[^，；。]{0,8}(?:波状|微波状|平直|非均匀)", cl):
                record(out, ev, "sp_a_head_post", "wavy_straight", cl, single_valued=True)

        if subj == "fontanelle":
            if re.search(r"无囟|囟缺|缺囟", cl):
                record(out, ev, "sp_a_fontanelle", "absent", cl, single_valued=True)
            elif re.search(r"囟(?:点|区|孔)?(?:大|明显|显著|裂隙|凹陷|长形|椭圆形|卵形|斑)", cl):
                record(out, ev, "sp_a_fontanelle", "distinct_large", cl, single_valued=True)
            elif re.search(r"囟(?:点|孔)?(?:小|微小|点状|不显|不明显)", cl):
                record(out, ev, "sp_a_fontanelle", "small_dot", cl, single_valued=True)

        if subj == "eye":
            # 复眼相对大小（与突出度分开；排除「复眼间距 / 复眼直径」这类距离句）
            if not re.search(r"复眼(?:间距|直径|间|至)", cl):
                if re.search(r"复眼(?:大小)?(?:中等|大小中等)|复眼中等大", cl):
                    record(out, ev, "sp_a_eye_size", "medium", cl, single_valued=True)
                elif re.search(r"复眼(?:甚|极|很|较|颇)?小|复眼[^，；。]{0,8}小于[^，；。]{0,4}头宽", cl):
                    record(out, ev, "sp_a_eye_size", "small", cl, single_valued=True)
                elif re.search(r"复眼(?:甚|极|很|较|颇|较)?大(?!于)|复眼[^，；。]{0,8}(?:大于|超过)[^，；。]{0,4}头宽", cl):
                    record(out, ev, "sp_a_eye_size", "large", cl, single_valued=True)

            if re.search(r"不突出|微突|小(?:而|，)|中等大小", cl):
                record(out, ev, "sp_a_eye_prominence", "small_flat", cl, single_valued=True)
            elif re.search(r"(?<![不微])(?:大而突出|明显突出|甚突出|突出|大型)", cl):
                record(out, ev, "sp_a_eye_prominence", "large_prominent", cl, single_valued=True)

        if subj == "ocellus":
            if re.search(r"无单眼|单眼缺|单眼完全缺失", cl):
                record(out, ev, "sp_a_ocellus_eye", "absent", cl, single_valued=True)
            elif re.search(r"(?<![不])(?:相接|紧贴|接触|紧靠|几相接|几相接触)", cl):
                record(out, ev, "sp_a_ocellus_eye", "touching", cl, single_valued=True)
            elif re.search(r"(?:距离|相距|距复眼)[^，；。]{0,8}(?:小于(?:其自身)?(?:宽|长|短径|长径|直径)|极近|很近)|紧邻复眼|近复眼", cl):
                record(out, ev, "sp_a_ocellus_eye", "close", cl, single_valued=True)
            elif re.search(r"分离|不与复眼相接|相距(?:其自身|约|大于|等于|\s*0\.\d+)|距复眼(?:远|较远|约|\s*0\.\d+|大于|等于)", cl):
                record(out, ev, "sp_a_ocellus_eye", "separated", cl, single_valued=True)

            if re.search(r"卵形|卵圆形|椭圆形|长卵形|肾形", cl):
                record(out, ev, "sp_a_ocellus_shape", "oval", cl, single_valued=True)
            elif re.search(r"(?<![卵椭])(?:近圆形|圆形)", cl):
                record(out, ev, "sp_a_ocellus_shape", "round", cl, single_valued=True)

        if subj == "antenna":
            s3 = match_antennal_seg3(cl)
            if s3:
                record(out, ev, "sp_a_antennal_seg3", s3, cl, single_valued=True)

        if subj == "postclypeus":
            if re.search(r"平坦|不隆起|扁平|微平", cl):
                record(out, ev, "sp_a_postclypeus", "flat", cl, single_valued=True)
            elif re.search(r"(?<![不无])(?:隆起|拱起|膨大|膨起|突出)", cl):
                record(out, ev, "sp_a_postclypeus", "inflated", cl, single_valued=True)

            if re.search(r"较头(?:色)?(?:淡|浅)|浅于头|淡于头|比头(?:色)?浅", cl):
                record(out, ev, "sp_a_postclypeus_color", "paler", cl, single_valued=True)
            elif re.search(r"与头同色|色与头同|深于头", cl):
                record(out, ev, "sp_a_postclypeus_color", "concolorous", cl, single_valued=True)

        if subj == "pronotum":
            if re.search(r"T\s*形|十字形|淡色斑|淡黄斑", cl):
                record(out, ev, "sp_a_pronotum_vs_head", "t_mark", cl)
            if re.search(r"与头同色|色与头同", cl):
                record(out, ev, "sp_a_pronotum_vs_head", "concolorous", cl)
            elif re.search(r"较头(?:色)?(?:淡|浅)|浅于头|淡于头", cl):
                record(out, ev, "sp_a_pronotum_vs_head", "paler", cl)

            if re.search(r"半圆形|新月形", cl):
                record(out, ev, "sp_a_pronotum_shape", "semicircular", cl, single_valued=True)
            elif re.search(r"梯形|亚梯形", cl):
                record(out, ev, "sp_a_pronotum_shape", "trapezoidal", cl, single_valued=True)
            elif re.search(r"近方形|方形|肾形|矩形|长方形", cl):
                record(out, ev, "sp_a_pronotum_shape", "quadrate_reniform", cl, single_valued=True)

            if re.search(r"后缘[^，；。]{0,10}(?:微凹|浅凹|深凹|凹入|缺刻|凹缺|宽凹)", cl):
                record(out, ev, "sp_a_pronotum_post", "concave_notched", cl, single_valued=True)
            elif re.search(r"后缘[^，；。]{0,10}(?:平直|直|圆弧|宽圆|无凹缺|不凹)", cl):
                record(out, ev, "sp_a_pronotum_post", "straight_convex", cl, single_valued=True)

            if re.search(r"宽于头|大于头宽", cl):
                record(out, ev, "sp_a_pronotum_vs_head_w", "wider", cl, single_valued=True)
            elif re.search(r"窄于头|窄于连复眼的头|小于头宽", cl):
                record(out, ev, "sp_a_pronotum_vs_head_w", "narrower", cl, single_valued=True)
            elif re.search(r"与(?:连眼)?头(?:宽)?(?:近|几)?等宽|宽几与.*头宽相等", cl):
                record(out, ev, "sp_a_pronotum_vs_head_w", "subequal", cl, single_valued=True)

        if subj == "femur" or re.search(r"(?:股节|腿节).*(?:胫节)|足(?:淡黄|黄色|深褐|黑褐|褐色)", cl):
            if re.search(r"(?:股节|腿节)[^，；。]{0,6}(?:深褐|黑褐|暗褐|褐色|棕褐|乌贼褐)[^。]{0,12}胫节[^，；。]{0,6}(?:淡黄|黄色|浅黄|淡褐)", cl):
                record(out, ev, "sp_a_leg_color", "bicolored_femur_dark", cl, single_valued=True)
            elif re.search(r"(?:足|股节|腿节)[^，；。]{0,6}(?:深褐|黑褐|暗褐|褐色|乌贼褐|带褐)", cl):
                record(out, ev, "sp_a_leg_color", "all_dark_brown", cl, single_valued=True)
            elif re.search(r"(?:足|股节|腿节)[^，；。]{0,6}(?:淡黄|浅黄|黄色|黄白|乳白)", cl):
                record(out, ev, "sp_a_leg_color", "all_pale_yellow", cl, single_valued=True)

        if subj == "wing_scale":
            if re.search(r"大于后翅鳞|覆盖中胸|盖过中胸|大型|甚大", cl):
                record(out, ev, "sp_a_wing_scale", "large_overlapping", cl, single_valued=True)
            elif re.search(r"与后翅鳞(?:近)?等|不大于后翅鳞|较小|短小", cl):
                record(out, ev, "sp_a_wing_scale", "subequal_small", cl, single_valued=True)

        if subj == "wing":
            # 翅相对长度（排除「翅长 3.2 mm」这类量度）
            if not re.search(r"[0-9]", cl):
                if re.search(r"翅(?:较|甚|很)?短|翅[^，；。]{0,8}(?:不达|仅达)腹端", cl):
                    record(out, ev, "sp_a_wing_length", "short", cl, single_valued=True)
                elif re.search(r"翅(?:较|甚|很)?长|超过腹端|伸过腹端", cl):
                    record(out, ev, "sp_a_wing_length", "long", cl, single_valued=True)

            if re.search(r"深褐|暗褐|黑褐|翅色深|烟黑", cl):
                record(out, ev, "sp_a_wing_color", "dark_brown", cl, single_valued=True)
            elif re.search(r"浅褐|烟褐|灰褐|淡褐|褐色|烟色", cl):
                record(out, ev, "sp_a_wing_color", "brownish_smoky", cl, single_valued=True)
            elif re.search(r"透明|淡黄|无色|浅色|淡色", cl):
                record(out, ev, "sp_a_wing_color", "hyaline_pale", cl, single_valued=True)

            if re.search(r"瘤状|瘤突|颗粒|点斑|微突", cl):
                record(out, ev, "sp_a_wing_surface", "papillose", cl)
            elif re.search(r"光裸|无毛|极稀毛", cl):
                record(out, ev, "sp_a_wing_surface", "glabrous", cl)
            elif re.search(r"(?<![无不])(?:有毛|具毛|密毛|被毛|疏毛|具短毛|针刺状)", cl):
                record(out, ev, "sp_a_wing_surface", "hairy", cl)

    return out, ev or {}


def extract_worker(text: str, collect_ev: bool = False) -> tuple[dict[str, list[str]], dict[str, list[tuple[str, str]]]]:
    out: dict[str, list[str]] = {}
    ev: dict[str, list[tuple[str, str]]] | None = {} if collect_ev else None

    if re.search(r"二型|两型|分两型|大、小(?:型)?工|大型工蚁.*小型工蚁|大工蚁.*小工蚁", text, re.S):
        record(out, ev, "sp_w_polymorphism", "dimorphic", "二型工蚁", single_valued=True)
    elif re.search(r"单型", text):
        record(out, ev, "sp_w_polymorphism", "monomorphic", "单型", single_valued=True)

    for subj, cl in iter_subject_clauses(text):
        if subj == "tibia_spur" or re.search(r"胫节?距式|胫距式|端距式", cl):
            sp = parse_spur_formula(cl)
            if sp:
                record(out, ev, "sp_w_tibial_spurs", sp, cl, single_valued=True)

        if subj == "head":
            hc = match_head_color(cl, "worker")
            if hc:
                record(out, ev, "sp_w_head_color", hc, cl, single_valued=True)

            if re.search(r"(?<![卵椭半])(?:近圆形|圆形|圆球形|头壳圆)", cl):
                record(out, ev, "sp_w_head_shape", "rounded", cl, single_valued=True)
            elif re.search(r"卵形|卵圆形|椭圆形|宽卵形", cl):
                record(out, ev, "sp_w_head_shape", "ovoid", cl, single_valued=True)
            elif re.search(r"近方形|方形|五边形", cl):
                record(out, ev, "sp_w_head_shape", "subquadrate", cl, single_valued=True)

        if subj == "fontanelle":
            if re.search(r"无囟|囟缺|不显|不明显|缺如", cl):
                record(out, ev, "sp_w_fontanelle", "indistinct_absent", cl, single_valued=True)
            elif re.search(r"囟(?:点|孔|区)|额腺孔", cl):
                record(out, ev, "sp_w_fontanelle", "distinct", cl, single_valued=True)

        if subj == "antenna":
            s3 = match_antennal_seg3(cl)
            if s3:
                record(out, ev, "sp_w_antennal_seg3", s3, cl, single_valued=True)

        if subj == "postclypeus":
            if re.search(r"平坦|不隆起|扁平", cl):
                record(out, ev, "sp_w_postclypeus", "flat", cl, single_valued=True)
            elif re.search(r"(?<![不无])(?:隆起|膨大|膨隆|膨起|拱起|突出)", cl):
                record(out, ev, "sp_w_postclypeus", "inflated", cl, single_valued=True)

            if re.search(r"(?:远)?短于(?:其)?半宽|小于宽之半|不及半宽", cl):
                record(out, ev, "sp_w_postclypeus_ratio", "short_lt_half", cl, single_valued=True)
            elif re.search(r"长(?:略)?大于宽之半|大于(?:其)?半宽|长于半宽", cl):
                record(out, ev, "sp_w_postclypeus_ratio", "long_gt_half", cl, single_valued=True)
            elif re.search(r"长为宽之半|约等于半宽|约为宽之半|几为宽之半", cl):
                record(out, ev, "sp_w_postclypeus_ratio", "about_half", cl, single_valued=True)

        if subj in ("mandible", "left_mandible", "right_mandible"):
            if re.search(r"端齿(?:较[^，；。]{0,8}(?:突出|长于|大于)|(?:明显|远|略)?(?:大于|长于))", cl):
                record(out, ev, "sp_w_mandible_apical", "long_prominent", cl, single_valued=True)
            elif re.search(r"端齿(?:短|小于|短于|近等于|与第一缘齿(?:几|近)?等长)", cl):
                record(out, ev, "sp_w_mandible_apical", "short_subequal", cl, single_valued=True)

            if re.search(r"(?:臼齿板|磨板|磨隆突)[^，；。]{0,8}(?:无脊|光滑|凹)", cl):
                record(out, ev, "sp_w_mandible_molar", "smooth_concave", cl, single_valued=True)
            elif re.search(r"(?:臼齿板|磨板)[^，；。]{0,8}(?<![无不])(?:具|有)?(?:\d+|[一二三四五六七八九十]+)?(?:条)?(?:横)?脊", cl):
                record(out, ev, "sp_w_mandible_molar", "ridged", cl, single_valued=True)

            if re.search(r"副缘齿[^。；]{0,24}(?:分离|明显缺刻|凹缺隔开|隔开|远离磨)", cl):
                record(out, ev, "sp_w_left_m3_molar", "separated_notch", cl, single_valued=True)
            elif re.search(r"副缘齿[^。；]{0,24}(?:恰好离开|与[摩磨]突缘平齐)", cl):
                record(out, ev, "sp_w_left_m3_molar", "just_clear", cl, single_valued=True)
            elif re.search(r"副缘齿[^。；]{0,24}(?:相接|触及|紧贴|遮挡|隐藏|隐于[摩磨]突|重叠)", cl):
                record(out, ev, "sp_w_left_m3_molar", "touching_hidden", cl, single_valued=True)

        if subj == "pronotum":
            if re.search(r"(?<![不非])(?:马鞍形|鞍形)", cl):
                record(out, ev, "sp_w_pronotum_shape", "saddle", cl, single_valued=True)
            elif re.search(r"扁平|平坦", cl):
                record(out, ev, "sp_w_pronotum_shape", "flat", cl, single_valued=True)

            if re.search(r"前缘[^，；。]{0,8}(?:缺刻|凹缺|微凹|深凹|凹入)", cl):
                record(out, ev, "sp_w_pronotum_ant", "notched", cl, single_valued=True)
            elif re.search(r"前缘[^，；。]{0,8}(?:平直|无缺刻|不凹|圆弧)", cl):
                record(out, ev, "sp_w_pronotum_ant", "smooth", cl, single_valued=True)

        if subj == "fore_tibia":
            if re.search(r"勺状|勺形|scooped", cl):
                record(out, ev, "sp_w_fore_tibia", "scooped", cl, single_valued=True)
            elif re.search(r"不膨大|几乎不膨大|细长|纤细", cl):
                record(out, ev, "sp_w_fore_tibia", "slender", cl, single_valued=True)
            elif re.search(r"(?<![不无乎])(?:膨大|粗壮|增粗|明显膨大|弱膨大|中度膨大)", cl):
                record(out, ev, "sp_w_fore_tibia", "inflated", cl, single_valued=True)

            if re.search(r"第三端距[^，；。]{0,8}(?:退化|缺失|甚小|极小|不显|缺如)", cl):
                record(out, ev, "sp_w_fore_tibia_spur3", "reduced_absent", cl, single_valued=True)
            elif re.search(r"第三端距[^，；。]{0,8}(?:明显|发达|完整|存在|清晰)", cl):
                record(out, ev, "sp_w_fore_tibia_spur3", "distinct", cl, single_valued=True)

        if subj == "enteric_valve":
            if re.search(r"无刺|不具刺|退化刺|简单膜质|无骨化", cl):
                record(out, ev, "sp_w_enteric_valve", "unarmed_simple", cl, single_valued=True)
            elif re.search(r"(?<![无不])(?<!退化)(?:具刺|有刺|强刺|刺状|骨化鳞|强骨化|棘刺|锥刺|微小刺|小刺|细小的刺|显著的刺|栉状刺束|刺束|(?<![未不])武装|硬化附属物)", cl):
                record(out, ev, "sp_w_enteric_valve", "spiny_armed", cl, single_valued=True)

            if re.search(r"(?:腹侧位|腹位|近腹位|位于腹侧|偏腹侧)", cl):
                record(out, ev, "sp_w_ev_position", "ventral_ventrolateral", cl, single_valued=True)
            elif re.search(r"(?:背侧位|背位|近背位|位于背侧|偏背侧)", cl):
                record(out, ev, "sp_w_ev_position", "dorsal_dorsolateral", cl, single_valued=True)
            elif re.search(r"(?:左侧位|体左侧|侧位|位于侧位)", cl):
                record(out, ev, "sp_w_ev_position", "lateral_left", cl, single_valued=True)

            if re.search(r"三叶|三个[^，；。]{0,8}叶|第三内[叶瓣]", cl):
                record(out, ev, "sp_w_ev_seating", "trilobed", cl, single_valued=True)
            elif re.search(r"二叶|两叶|两个[^，；。]{0,12}(?:叶|瓣)|简单环状|圆形唇缘|无叶", cl):
                record(out, ev, "sp_w_ev_seating", "bilobed_simple", cl, single_valued=True)

            if re.search(r"无柄", cl):
                record(out, ev, "sp_w_ev_neck", "sessile", cl, single_valued=True)
            elif re.search(r"(?:短颈|长颈|明显的颈|适中的颈|一[^，；。]{0,6}颈连)", cl):
                record(out, ev, "sp_w_ev_neck", "necked", cl, single_valued=True)

            if re.search(r"内垫光滑|光滑，无鳞片", cl):
                record(out, ev, "sp_w_ev_cushions", "smooth", cl, single_valued=True)
            else:
                if re.search(r"(?<![无不])(?:呈鳞状|表面鳞状|弱鳞状|具鳞片|鳞状)", cl) and "无鳞片" not in cl:
                    record(out, ev, "sp_w_ev_cushions", "scaly", cl)
                if re.search(r"(?<![无不])(?:具网纹|网纹状|完全具网纹)", cl) and "无鳞片或网纹" not in cl:
                    record(out, ev, "sp_w_ev_cushions", "reticulate", cl)

            if re.search(r"混合(?:肠)?段缺失|无混合(?:肠)?段|交界[^，；。]{0,8}(?:斜向|横向|近横向|无重叠)|中肠之间[^，；。]{0,12}(?:斜向|横向)", cl):
                record(out, ev, "sp_w_midgut_junction", "transverse_oblique", cl, single_valued=True)
            elif re.search(r"中肠.*后肠.*重叠|混合(?:肠)?段|具混合段", cl):
                record(out, ev, "sp_w_midgut_junction", "overlapping_mixed", cl, single_valued=True)

        if re.search(r"腹部.*(?:开裂|自爆)", cl):
            if re.search(r"未见开裂|不开裂|无开裂", cl):
                record(out, ev, "sp_w_dehiscence", "absent", cl, single_valued=True)
            elif re.search(r"(?<![未无不])(?:开裂|自爆)", cl):
                record(out, ev, "sp_w_dehiscence", "present", cl, single_valued=True)

    return out, ev or {}


def build_all(collect_ev: bool = False) -> tuple[dict[str, dict[str, dict[str, list[str]]]], dict[str, dict[str, dict[str, list[tuple[str, str]]]]]]:
    result: dict[str, dict[str, dict[str, list[str]]]] = {}
    ev_all: dict[str, dict[str, dict[str, list[tuple[str, str]]]]] = {}

    def merge_caste(
        slug: str,
        caste_key: str,
        extracted: dict[str, list[str]],
        ev_map: dict[str, list[tuple[str, str]]],
    ) -> None:
        if not extracted:
            return
        sp_entry = result.setdefault(slug, {})
        bucket = sp_entry.setdefault(caste_key, {})
        for k, vals in extracted.items():
            cur = bucket.setdefault(k, [])
            for v in vals:
                if v not in cur:
                    cur.append(v)
        if collect_ev and ev_map:
            ev_sp = ev_all.setdefault(slug, {})
            ev_b = ev_sp.setdefault(caste_key, {})
            for k, pairs in ev_map.items():
                ev_b.setdefault(k, []).extend(pairs)

        # Also aggregate subcastes into parent caste bucket for backward-compatible overview
        if caste_key.startswith("soldier_"):
            parent = sp_entry.setdefault("soldier", {})
            for k, vals in extracted.items():
                cur = parent.setdefault(k, [])
                for v in vals:
                    if v not in cur:
                        cur.append(v)
        elif caste_key.startswith("worker_"):
            parent = sp_entry.setdefault("worker", {})
            for k, vals in extracted.items():
                cur = parent.setdefault(k, [])
                for v in vals:
                    if v not in cur:
                        cur.append(v)

    def process_section(slug: str, caste: str, txt: str) -> None:
        if not txt:
            return
        if caste == "soldier":
            chunks = split_subcastes(txt, "soldier")
            has_multi = any(ck.startswith("soldier_") for ck, _ in chunks)
            for ck, body in chunks:
                ex, evm = extract_soldier(body, collect_ev)
                if has_multi and ck == "soldier":
                    # Prefix general notes stay in soldier
                    merge_caste(slug, "soldier", ex, evm)
                else:
                    merge_caste(slug, ck, ex, evm)
            if has_multi:
                sp_s = result.setdefault(slug, {}).setdefault("soldier", {})
                morphs = {ck for ck, _ in chunks if ck.startswith("soldier_")}
                poly = "trimorphic" if "soldier_medium" in morphs else "dimorphic"
                sp_s["sp_s_polymorphism"] = [poly]
        elif caste.startswith("soldier_"):
            ex, evm = extract_soldier(txt, collect_ev)
            merge_caste(slug, caste, ex, evm)
        elif caste == "alate":
            ex, evm = extract_alate(txt, collect_ev)
            merge_caste(slug, "alate", ex, evm)
        elif caste == "worker":
            chunks = split_subcastes(txt, "worker")
            has_multi = any(ck.startswith("worker_") for ck, _ in chunks)
            for ck, body in chunks:
                ex, evm = extract_worker(body, collect_ev)
                merge_caste(slug, ck, ex, evm)
            if has_multi:
                sp_w = result.setdefault(slug, {}).setdefault("worker", {})
                sp_w["sp_w_polymorphism"] = ["dimorphic"]
        elif caste.startswith("worker_"):
            ex, evm = extract_worker(txt, collect_ev)
            merge_caste(slug, caste, ex, evm)

    for p in sorted(MORPH_SP_DIR.rglob("*.json")):
        slug = p.stem
        doc = json.loads(p.read_text(encoding="utf-8"))
        for sec in doc.get("sections", []):
            lbl = sec.get("label", "").strip()
            txt = str(sec.get("text", ""))
            caste = CASTE_MAP.get(lbl)
            if caste:
                process_section(slug, caste, txt)
            elif lbl == "鉴别要点" and txt:
                # Safely harvest self-describing dehiscence statements from diagnosis
                for sent in re.split(r"[。！？\n]+", txt):
                    if not sent or COMPARISON_SENT_RE.search(sent):
                        continue
                    if re.search(r"工蚁腹部.*(?:未见开裂|不开裂|无开裂)", sent):
                        merge_caste(slug, "worker", {"sp_w_dehiscence": ["absent"]}, {"sp_w_dehiscence": [("absent", sent.strip())]})
                    elif re.search(r"工蚁腹部.*(?<![未无不])(?:开裂|自爆)", sent):
                        merge_caste(slug, "worker", {"sp_w_dehiscence": ["present"]}, {"sp_w_dehiscence": [("present", sent.strip())]})

    for p in sorted(FAUNA_SP_DIR.rglob("*.json")):
        slug = p.stem
        doc = json.loads(p.read_text(encoding="utf-8"))
        for caste in ("soldier", "alate", "worker"):
            if doc.get(caste):
                process_section(slug, caste, str(doc[caste]))

    return result, ev_all


def main() -> int:
    ap = argparse.ArgumentParser(description="Extract structured species-level morphological traits.")
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--audit-sample", type=int, default=0, help="Print N sampled species with verbatim matched clauses.")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if not (args.stats or args.audit_sample or args.write or args.check):
        args.stats = True

    data, ev_all = build_all(collect_ev=args.audit_sample > 0)

    if args.stats:
        trait_counts = Counter()
        multi_counts = Counter()
        caste_sp = Counter()
        caste_traits = Counter()
        for sp in data.values():
            for ck, kv in sp.items():
                if not kv:
                    continue
                caste_sp[ck] += 1
                caste_traits[ck] += len(kv)
                if ck in ("soldier", "alate", "worker"):
                    for k, vals in kv.items():
                        trait_counts[k] += 1
                        if len(vals) > 1:
                            multi_counts[k] += 1
        print(f"Total species with traits: {len(data)}")
        for ck in ("soldier", "soldier_major", "soldier_minor", "alate", "worker", "worker_major", "worker_minor"):
            if caste_sp[ck]:
                print(f"  {ck:16s}: {caste_sp[ck]:4d} spp., avg {caste_traits[ck]/caste_sp[ck]:.2f} traits/sp")
        print("\nTrait coverage & multi-state rate (parent castes):")
        for k, c in trait_counts.most_common():
            mc = multi_counts[k]
            print(f"  {k:28s}: {c:4d}  (multi={mc:3d}, {mc/c*100:4.1f}%)")

    if args.audit_sample > 0:
        rng = random.Random(args.seed)
        slugs = sorted(ev_all.keys())
        picked = rng.sample(slugs, min(args.audit_sample, len(slugs)))
        for slug in picked:
            print(f"\n=== {slug} ===")
            for ck, kv in ev_all[slug].items():
                print(f"  [{ck}]")
                for tid, pairs in kv.items():
                    for st_id, clause in pairs:
                        print(f"    {tid}={st_id}  <-- 「{clause}」")

    schema_txt = json.dumps({"version": "2.0", "characters": SPECIES_CHARACTERS}, ensure_ascii=False, indent=2) + "\n"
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
