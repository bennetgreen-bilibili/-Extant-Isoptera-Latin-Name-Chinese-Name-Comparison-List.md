(function () {
  "use strict";

  const root = document.getElementById("identify-app");
  if (!root) return;

  const BASE = (root.dataset.base || "").replace(/\/$/, "");
  const LANG = root.dataset.lang || "zh-CN";
  const LANGP = LANG === "en" ? "/en" : LANG === "es" ? "/es" : "";

  const UI = {
    "zh-CN": {
      scopeLabel: "范围",
      scopeTitle: "选择起始分类单元（按科 → 亚科展开）",
      scopePending: "待录入",
      scopeSubfamilies: "亚科",
      casteSoldier: "兵蚁",
      casteAlate: "有翅成虫",
      casteWorker: "工蚁/拟工蚁",
      casteNoData: "本属暂无该品级形态或量度记录",
      diagTitle: "鉴别要点",
      speciesNoTraits: "本属该品级暂无可区分的结构化性状，可用上方搜索框或切换品级核验。",
      morphLabel: "兵蚁子型",
      morphAll: "全部子型（任一匹配）",
      morphMajor: "大兵蚁",
      morphMedium: "中兵蚁",
      morphMinor: "小兵蚁",
      morphBadge2: "兵蚁二型",
      morphBadge3: "兵蚁三型",
      noCasteTraits: "本模块属级矩阵暂未收录该品级性状；可切换品级定位到属，或直接进入种级使用工蚁/拟工蚁筛选。",
      geoLabel: "采集地",
      geoAny: "不限",
      geoTitle: "采集地与权重策略",
      geoRealm: "动物地理界",
      geoRealmAny: "不限地理界",
      geoProv: "中国省级（可选）",
      geoProvAny: "不限省份",
      geoPolicy: "地理权重策略",
      geoSoft: "轻加权（默认 · 绝不排除新纪录）",
      geoPure: "纯形态排序（地理权重 = 0）",
      geoStrict: "仅显示已知分布区类群",
      tolLabel: "容错",
      tol0: "0 冲突",
      tol1: "≤ 1 冲突",
      tol2: "≤ 2 冲突",
      btnReset: "重置",
      btnShare: "分享链接",
      copied: "已复制",
      recTitle: "推荐下一步（区分度最高）",
      recDone: "剩余候选已高度收敛，可展开右侧鉴别要点或进入种级核验。",
      groupsTitle: "按解剖部位展开",
      groupSelected: "已选",
      groupActive: "项可区分",
      mutedDrawer: "已收敛 / 当前无区分力",
      inputPlaceholder: "实测值",
      clear: "清除",
      candidates: "候选属",
      candidatesHigher: "候选科 / 亚科",
      higherKeyLabel: "全目顶层检索（13 科 / 18 亚科）",
      generaUnit: "属",
      enterGenusKey: "进入分属检索",
      strictMatch: "严格吻合",
      btnCompare: "并排对比",
      compareDiffOnly: "仅看差异项",
      compareAll: "查看全部性状",
      close: "关闭",
      geoIn: "本区已记录",
      geoNear: "邻近区 / 具扩散纪录",
      geoOut: "超出已知分布 · 留意新纪录",
      statusUnencoded: "形态未收录",
      diagMatch: "吻合",
      diagUnknown: "未收录",
      diagConflict: "冲突",
      speciesUnit: "种",
      btnSpecies: "种级",
      btnGenusPage: "属页",
      btnFamilyPage: "科页",
      btnSubfamilyPage: "亚科页",
      backToGenera: "返回属级候选",
      speciesSearch: "按学名 / 中文名 / 分布 / 形态关键词过滤…",
      speciesLoading: "正在加载物种与实测量度…",
      speciesMeasMore: "展开更多量度",
      speciesMeasLess: "收起次要量度",
      speciesMeasHint: "输入实测值自动按 ±5% 变异容差匹配（未录入该量度的物种保留）",
      speciesTraitsTitle: "种级形态性状筛选（仅显示本属有区分度性状；未录入物种保留）",
      speciesTraitsClear: "清空性状",
      speciesGeoFilter: "仅显示所选地区记录种",
      speciesMatched: "命中",
      descPartial: "局部简述",
      descNone: "无种级记述",
      unrecordedKept: "缺项保留",
      unmeasuredKept: "缺量度保留",
      bioLabel: "生物学与巢穴",
      loadErr: "数据加载失败，请刷新重试。"
    },
    en: {
      scopeLabel: "Scope",
      scopeTitle: "Select starting taxon (Family → Subfamily)",
      scopePending: "Pending",
      scopeSubfamilies: "subfamilies",
      casteSoldier: "Soldier",
      casteAlate: "Alate",
      casteWorker: "Worker / Pseudergate",
      casteNoData: "No morphology or morphometric records for this caste in this genus",
      diagTitle: "Diagnosis",
      speciesNoTraits: "No discriminating structured traits for this caste; use the search box above or switch caste.",
      morphLabel: "Soldier subcaste",
      morphAll: "All morphs (any match)",
      morphMajor: "Major",
      morphMedium: "Medium",
      morphMinor: "Minor",
      morphBadge2: "Dimorphic soldier",
      morphBadge3: "Trimorphic soldier",
      noCasteTraits: "No genus-level traits encoded for this caste in this module; switch caste to narrow genera, or open Species view for worker/pseudergate filtering.",
      geoLabel: "Locality",
      geoAny: "Any",
      geoTitle: "Locality & Geographic Weighting",
      geoRealm: "Zoogeographic realm",
      geoRealmAny: "Any realm",
      geoProv: "China province (optional)",
      geoProvAny: "Any province",
      geoPolicy: "Weighting strategy",
      geoSoft: "Soft prior (default · keeps new records)",
      geoPure: "Morphology only (geo weight = 0)",
      geoStrict: "Known range only",
      tolLabel: "Tolerance",
      tol0: "0 conflicts",
      tol1: "≤ 1 conflict",
      tol2: "≤ 2 conflicts",
      btnReset: "Reset",
      btnShare: "Share link",
      copied: "Copied",
      recTitle: "Recommended next step",
      recDone: "Candidates converged; inspect diagnoses or drill down to species.",
      groupsTitle: "Browse by anatomy",
      groupSelected: "sel",
      groupActive: "active",
      mutedDrawer: "Converged / non-discriminating",
      inputPlaceholder: "Value",
      clear: "Clear",
      candidates: "Candidate genera",
      candidatesHigher: "Candidate families / subfamilies",
      higherKeyLabel: "Higher-Taxon Key (13 Families / 18 Subfamilies)",
      generaUnit: "gen.",
      enterGenusKey: "Open genus key",
      strictMatch: "Exact",
      btnCompare: "Compare",
      compareDiffOnly: "Differences only",
      compareAll: "All characters",
      close: "Close",
      geoIn: "Recorded in area",
      geoNear: "Adjacent / tramp dispersal",
      geoOut: "Outside known range · possible new record",
      statusUnencoded: "Unencoded",
      diagMatch: "match",
      diagUnknown: "unrecorded",
      diagConflict: "conflict",
      speciesUnit: "spp.",
      btnSpecies: "Species",
      btnGenusPage: "Genus page",
      btnFamilyPage: "Family page",
      btnSubfamilyPage: "Subfamily page",
      backToGenera: "Back to genera",
      speciesSearch: "Filter by name, distribution, or morphology…",
      speciesLoading: "Loading species & morphometrics…",
      speciesMeasMore: "More measurements",
      speciesMeasLess: "Fewer measurements",
      speciesMeasHint: "Measured values match with ±5% tolerance (unmeasured species retained)",
      speciesTraitsTitle: "Species-level morphological traits (discriminating in this genus; unrecorded species retained)",
      speciesTraitsClear: "Clear traits",
      speciesGeoFilter: "Selected region only",
      speciesMatched: "matched",
      descPartial: "Partial excerpt",
      descNone: "No species desc.",
      unrecordedKept: "missing trait kept",
      unmeasuredKept: "unmeasured kept",
      bioLabel: "Biology & nesting",
      loadErr: "Failed to load identification data."
    },
    es: {
      scopeLabel: "Ámbito",
      scopeTitle: "Seleccionar taxón inicial (Familia → Subfamilia)",
      scopePending: "Pendiente",
      scopeSubfamilies: "subfamilias",
      casteSoldier: "Soldado",
      casteAlate: "Alado",
      casteWorker: "Obrera / Pseudergado",
      casteNoData: "Sin registros morfológicos ni morfométricos para esta casta en este género",
      diagTitle: "Diagnóstico",
      speciesNoTraits: "Sin caracteres estructurados discriminantes para esta casta; use la búsqueda o cambie de casta.",
      morphLabel: "Subcasta de soldado",
      morphAll: "Todas (cualquier morfo)",
      morphMajor: "Mayor",
      morphMedium: "Mediano",
      morphMinor: "Menor",
      morphBadge2: "Soldado dimórfico",
      morphBadge3: "Soldado trimórfico",
      noCasteTraits: "Sin caracteres de género para esta casta en este módulo; cambie de casta o abra la vista de Especies para filtrar obreras/pseudergados.",
      geoLabel: "Localidad",
      geoAny: "Cualquiera",
      geoTitle: "Localidad y ponderación geográfica",
      geoRealm: "Región zoogeográfica",
      geoRealmAny: "Cualquier región",
      geoProv: "Provincia de China (opcional)",
      geoProvAny: "Cualquier provincia",
      geoPolicy: "Estrategia geográfica",
      geoSoft: "Prior suave (no excluye nuevos registros)",
      geoPure: "Solo morfología (peso = 0)",
      geoStrict: "Solo distribución conocida",
      tolLabel: "Tolerancia",
      tol0: "0 conflictos",
      tol1: "≤ 1 conflicto",
      tol2: "≤ 2 conflictos",
      btnReset: "Reiniciar",
      btnShare: "Compartir",
      copied: "Copiado",
      recTitle: "Siguiente paso recomendado",
      recDone: "Candidatos convergidos; revise diagnósticos o baje a especies.",
      groupsTitle: "Explorar por anatomía",
      groupSelected: "sel.",
      groupActive: "activos",
      mutedDrawer: "Convergidos / sin poder discriminante",
      inputPlaceholder: "Valor",
      clear: "Limpiar",
      candidates: "Géneros candidatos",
      candidatesHigher: "Familias / subfamilias candidatas",
      higherKeyLabel: "Clave superior (13 familias / 18 subfamilias)",
      generaUnit: "gén.",
      enterGenusKey: "Abrir clave de géneros",
      strictMatch: "Exactos",
      btnCompare: "Comparar",
      compareDiffOnly: "Solo diferencias",
      compareAll: "Todos los caracteres",
      close: "Cerrar",
      geoIn: "Registrado en el área",
      geoNear: "Adyacente / dispersión antrópica",
      geoOut: "Fuera del rango conocido · posible nuevo registro",
      statusUnencoded: "Sin codificar",
      diagMatch: "coinciden",
      diagUnknown: "sin datos",
      diagConflict: "conflicto",
      speciesUnit: "spp.",
      btnSpecies: "Especies",
      btnGenusPage: "Género",
      btnFamilyPage: "Familia",
      btnSubfamilyPage: "Subfamilia",
      backToGenera: "Volver a géneros",
      speciesSearch: "Filtrar por nombre, distribución o morfología…",
      speciesLoading: "Cargando especies y morfometría…",
      speciesMeasMore: "Más medidas",
      speciesMeasLess: "Menos medidas",
      speciesMeasHint: "Los valores medidos usan tolerancia ±5% (especies sin datos se conservan)",
      speciesTraitsTitle: "Caracteres morfológicos de especie (discriminantes en este género; sin datos se conservan)",
      speciesTraitsClear: "Limpiar caracteres",
      speciesGeoFilter: "Solo región seleccionada",
      speciesMatched: "coinciden",
      descPartial: "Extracto parcial",
      descNone: "Sin desc. específica",
      unrecordedKept: "sin datos (conservada)",
      unmeasuredKept: "sin medidas (conservada)",
      bioLabel: "Biología y nido",
      loadErr: "No se pudieron cargar los datos."
    }
  };
  const T = UI[LANG] || UI["zh-CN"];

  function tr(obj) {
    if (!obj) return "";
    if (typeof obj === "string") return obj;
    return obj[LANG] || obj["zh-CN"] || obj.en || obj.es || "";
  }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function truncateClean(text, limit) {
    const s = String(text || "").trim();
    if (s.length <= limit) return s;
    const head = s.slice(0, limit);
    const minCut = Math.floor(limit * 0.55);
    for (const sep of ["。", "；", ". ", "; "]) {
      const pos = head.lastIndexOf(sep);
      if (pos >= minCut) return head.slice(0, pos + sep.length).trim() + "…";
    }
    for (const sep of ["，", "、", ", "]) {
      const pos = head.lastIndexOf(sep);
      if (pos >= minCut) return head.slice(0, pos).trim() + "…";
    }
    return head.trim() + "…";
  }

  const state = {
    moduleId: "higher_taxa",
    caste: "soldier",
    realm: "",
    province: "",
    geoMode: "soft",
    tolerance: 0,
    selected: {},
    openPopover: null,
    expandedFamilies: { termitidae: true },
    openGroups: {},
    mutedOpen: false,
    expandedGenera: {},
    compareIds: [],
    compareOpen: false,
    compareDiffOnly: true,
    speciesGenusId: null,
    speciesQuery: "",
    speciesMeas: {},
    speciesMeasExpanded: false,
    speciesTraits: {},
    speciesGeoOnly: false,
    speciesCompareIds: [],
    speciesCompareOpen: false,
    soldierMorph: "all"
  };

  let CORE = null;
  const MODULES_CACHE = {};
  const SPECIES_CACHE = {};

  function parseHash() {
    const h = (location.hash || "").replace(/^#/, "");
    if (!h) return;
    const p = new URLSearchParams(h);
    if (p.get("mod")) state.moduleId = p.get("mod");
    if (["soldier", "alate", "worker"].includes(p.get("caste"))) state.caste = p.get("caste");
    if (p.get("realm")) state.realm = p.get("realm");
    if (p.get("prov")) state.province = p.get("prov");
    if (["soft", "pure", "strict"].includes(p.get("geo"))) state.geoMode = p.get("geo");
    if (p.get("tol") !== null && ["0", "1", "2"].includes(p.get("tol"))) state.tolerance = Number(p.get("tol"));
    if (p.get("sp")) state.speciesGenusId = p.get("sp");
    const sel = p.get("sel");
    if (sel) {
      try { state.selected = JSON.parse(sel); } catch (_) {}
    }
  }

  function writeHash() {
    const p = new URLSearchParams();
    p.set("mod", state.moduleId);
    p.set("caste", state.caste);
    if (state.realm) p.set("realm", state.realm);
    if (state.province) p.set("prov", state.province);
    if (state.geoMode !== "soft") p.set("geo", state.geoMode);
    if (state.tolerance !== 0) p.set("tol", String(state.tolerance));
    if (state.speciesGenusId) p.set("sp", state.speciesGenusId);
    if (Object.keys(state.selected).length) p.set("sel", JSON.stringify(state.selected));
    const next = "#" + p.toString();
    if (location.hash !== next) history.replaceState(null, "", next);
  }

  function evalGeo(genus) {
    if (!state.realm && !state.province) return { status: "none", score: 0 };
    const realms = genus.realms || [];
    const provs = genus.provinces || [];
    const geo = CORE.geo || {};
    const realmMap = {};
    (geo.realms || []).forEach(r => { realmMap[r.id] = r; });
    const provMap = {};
    (geo.china_provinces || []).forEach(pr => { provMap[pr.id] = pr; });

    if (state.province) {
      if (provs.includes(state.province)) return { status: "in", score: 0.15 };
      const pInfo = provMap[state.province];
      const adjProvs = (pInfo && pInfo.adjacent) || [];
      if (adjProvs.some(ap => provs.includes(ap))) return { status: "near", score: 0.08 };
      if (pInfo && pInfo.realm && realms.includes(pInfo.realm)) return { status: "near", score: 0.06 };
      if (genus.tramp) return { status: "near", score: 0.04 };
      return { status: "out", score: 0 };
    }
    if (state.realm) {
      if (realms.includes(state.realm)) return { status: "in", score: 0.15 };
      const rInfo = realmMap[state.realm];
      const adj = (rInfo && rInfo.adjacent) || [];
      if (adj.some(ar => realms.includes(ar))) return { status: "near", score: 0.06 };
      if (genus.tramp) return { status: "near", score: 0.04 };
      return { status: "out", score: 0 };
    }
    return { status: "none", score: 0 };
  }

  function selList(val) {
    if (val === undefined || val === null || val === "") return [];
    return Array.isArray(val) ? val : [val];
  }

  function toggleSelValue(curVal, stId) {
    const cur = selList(curVal);
    return cur.includes(stId) ? cur.filter(x => x !== stId) : cur.concat(stId);
  }

  function testTrait(charDef, genusVal, selectedVal) {
    if (genusVal === undefined || genusVal === null) return "unknown";
    if (charDef.type === "numeric") {
      const v = Number(selectedVal);
      if (Number.isNaN(v)) return "unknown";
      const tol = charDef.tolerance || 0;
      const [lo, hi] = genusVal;
      return (v >= lo - tol && v <= hi + tol) ? "match" : "conflict";
    }
    return Array.isArray(genusVal) && selList(selectedVal).some(s => genusVal.includes(s)) ? "match" : "conflict";
  }

  function evaluateGenera(mod) {
    const charById = {};
    mod.characters.forEach(c => { charById[c.id] = c; });
    const activeSel = Object.entries(state.selected).filter(([cid, val]) => {
      const c = charById[cid];
      if (!c) return false;
      return c.type === "numeric"
        ? val !== "" && val !== null && val !== undefined
        : selList(val).length > 0;
    });

    const out = [];
    for (const g of mod.genera) {
      const geo = evalGeo(g);
      if (state.geoMode === "strict" && geo.status === "out") continue;

      let matched = 0;
      let unknowns = 0;
      const conflicts = [];
      for (const [cid, val] of activeSel) {
        const c = charById[cid];
        const res = testTrait(c, (g.traits || {})[cid], val);
        if (res === "match") matched++;
        else if (res === "unknown") unknowns++;
        else conflicts.push({ charDef: c, selected: val, recorded: (g.traits || {})[cid] });
      }
      if (conflicts.length > state.tolerance) continue;

      out.push({
        genus: g,
        matched,
        unknowns,
        conflicts,
        geo,
        geoScore: state.geoMode === "soft" ? geo.score : 0
      });
    }

    out.sort((a, b) => {
      if (a.conflicts.length !== b.conflicts.length) return a.conflicts.length - b.conflicts.length;
      if (b.matched !== a.matched) return b.matched - a.matched;
      if (b.geoScore !== a.geoScore) return b.geoScore - a.geoScore;
      if (a.unknowns !== b.unknowns) return a.unknowns - b.unknowns;
      return a.genus.latin.localeCompare(b.genus.latin);
    });
    return out;
  }

  function computeGain(charDef, strictGenera) {
    if (strictGenera.length <= 1) return 0;
    if (charDef.type === "numeric") {
      const vals = strictGenera.map(x => (x.genus.traits || {})[charDef.id]).filter(Boolean);
      if (vals.length < 2) return 0;
      const uniq = new Set(vals.map(v => v.join("-")));
      return uniq.size > 1 ? Math.log2(uniq.size) * (vals.length / strictGenera.length) : 0;
    }
    const counts = {};
    let known = 0;
    for (const item of strictGenera) {
      const arr = (item.genus.traits || {})[charDef.id];
      if (!arr || !arr.length) continue;
      known++;
      for (const st of arr) counts[st] = (counts[st] || 0) + 1;
    }
    if (known < 2) return 0;
    const vals = Object.values(counts);
    if (vals.length <= 1) return 0;
    if (vals.every(v => v === known)) return 0;
    const total = vals.reduce((s, v) => s + v, 0);
    let entropy = 0;
    for (const v of vals) {
      const p = v / total;
      entropy -= p * Math.log2(p);
    }
    return entropy * (known / strictGenera.length);
  }

  function formatTraitValue(charDef, val) {
    if (val === undefined || val === null) return "—";
    if (charDef.type === "numeric") {
      const unit = tr(charDef.unit);
      return val[0] === val[1] ? `${val[0]} ${unit}` : `${val[0]}–${val[1]} ${unit}`;
    }
    const map = {};
    (charDef.states || []).forEach(s => { map[s.id] = tr(s); });
    return (Array.isArray(val) ? val : [val]).map(id => map[id] || id).join(" / ");
  }

  function geoSummaryText() {
    const geo = CORE.geo || {};
    if (state.province) {
      const pr = (geo.china_provinces || []).find(x => x.id === state.province);
      return pr ? tr(pr) : state.province;
    }
    if (state.realm) {
      const r = (geo.realms || []).find(x => x.id === state.realm);
      return r ? tr(r).split("（")[0] : state.realm;
    }
    return T.geoAny;
  }

  function renderScopePopover() {
    const tree = CORE.taxonomy_tree || [];
    const htMod = (CORE.modules || []).find(m => m.id === "higher_taxa");
    return `
      <div class="id-popover" data-popover="scope">
        <div class="id-popover-title">${esc(T.scopeTitle)}</div>
        <ul class="id-tree-list">
          ${htMod ? `
            <li style="margin-bottom:0.35rem;padding-bottom:0.35rem;border-bottom:1px solid var(--border, #e5e7eb);">
              <div class="id-tree-row is-clickable${state.moduleId === "higher_taxa" ? " is-active" : ""}" data-pick-module="higher_taxa">
                <span><strong>★ ${esc(T.higherKeyLabel)}</strong></span>
                <span class="id-tree-meta">${htMod.genera_count}</span>
              </div>
            </li>` : ""}
          ${tree.map(fam => {
            const hasSub = fam.subfamilies && fam.subfamilies.length > 0;
            const exp = !!state.expandedFamilies[fam.id];
            const isAct = fam.module_id && fam.module_id === state.moduleId;
            const clickable = !!fam.module_id;
            const groupOnly = hasSub && !clickable;
            const label = LANG === "zh-CN" ? `${fam.zh} <i>${fam.latin}</i>` : `<i>${fam.latin}</i>`;
            const rowAttr = clickable ? `data-pick-module="${esc(fam.module_id)}"` : (hasSub ? `data-toggle-fam="${esc(fam.id)}"` : "");
            return `
              <li>
                <div class="id-tree-row${clickable || hasSub ? " is-clickable" : " is-disabled"}${groupOnly ? " is-group" : ""}${isAct ? " is-active" : ""}" ${rowAttr}>
                  <span>
                    ${hasSub ? `<button type="button" class="id-tree-toggle" aria-hidden="true">${exp ? "▾" : "▸"}</button>` : `<span style="display:inline-block;width:1rem;"></span>`}
                    ${label}
                  </span>
                  <span class="id-tree-meta">${fam.genera_count}${groupOnly ? ` · ${fam.subfamilies.length} ${esc(T.scopeSubfamilies)}` : (clickable ? "" : ` · ${esc(T.scopePending)}`)}</span>
                </div>
                ${hasSub && exp ? `
                  <ul class="id-tree-sub">
                    ${fam.subfamilies.map(sf => {
                      const sfClick = !!sf.module_id;
                      const sfAct = sf.module_id && sf.module_id === state.moduleId;
                      const sfLbl = LANG === "zh-CN" ? `${sf.zh} <i>${sf.latin}</i>` : `<i>${sf.latin}</i>`;
                      return `
                        <li class="id-tree-row${sfClick ? " is-clickable" : " is-disabled"}${sfAct ? " is-active" : ""}" ${sfClick ? `data-pick-module="${esc(sf.module_id)}"` : ""}>
                          <span>${sfLbl}</span>
                          <span class="id-tree-meta">${sf.genera_count} ${sfClick ? "" : `· ${esc(T.scopePending)}`}</span>
                        </li>`;
                    }).join("")}
                  </ul>` : ""}
              </li>`;
          }).join("")}
        </ul>
      </div>`;
  }

  function renderGeoPopover() {
    const realms = (CORE.geo && CORE.geo.realms) || [];
    const provs = (CORE.geo && CORE.geo.china_provinces) || [];
    return `
      <div class="id-popover" data-popover="geo">
        <div class="id-popover-title">${esc(T.geoTitle)}</div>
        <div class="id-geo-section">
          <div class="id-popover-title" style="margin-bottom:0.25rem;">${esc(T.geoRealm)}</div>
          <select id="id-pop-realm">
            <option value="">${esc(T.geoRealmAny)}</option>
            ${realms.map(r => `<option value="${esc(r.id)}"${state.realm === r.id ? " selected" : ""}>${esc(tr(r))}</option>`).join("")}
          </select>
        </div>
        <div class="id-geo-section">
          <div class="id-popover-title" style="margin-bottom:0.25rem;">${esc(T.geoProv)}</div>
          <select id="id-pop-prov">
            <option value="">${esc(T.geoProvAny)}</option>
            ${provs.map(p => `<option value="${esc(p.id)}"${state.province === p.id ? " selected" : ""}>${esc(tr(p))}</option>`).join("")}
          </select>
        </div>
        <div class="id-geo-section">
          <div class="id-popover-title" style="margin-bottom:0.25rem;">${esc(T.geoPolicy)}</div>
          <div class="id-radio-stack">
            <label class="id-radio-item"><input type="radio" name="id-geomode" value="soft"${state.geoMode === "soft" ? " checked" : ""}><span>${esc(T.geoSoft)}</span></label>
            <label class="id-radio-item"><input type="radio" name="id-geomode" value="pure"${state.geoMode === "pure" ? " checked" : ""}><span>${esc(T.geoPure)}</span></label>
            <label class="id-radio-item"><input type="radio" name="id-geomode" value="strict"${state.geoMode === "strict" ? " checked" : ""}><span>${esc(T.geoStrict)}</span></label>
          </div>
        </div>
      </div>`;
  }

  function renderTolPopover() {
    return `
      <div class="id-popover" data-popover="tol" style="min-width:200px;">
        <div class="id-popover-title">${esc(T.tolLabel)}</div>
        <div class="id-radio-stack">
          <label class="id-radio-item"><input type="radio" name="id-tol" value="0"${state.tolerance === 0 ? " checked" : ""}><span>${esc(T.tol0)}</span></label>
          <label class="id-radio-item"><input type="radio" name="id-tol" value="1"${state.tolerance === 1 ? " checked" : ""}><span>${esc(T.tol1)}</span></label>
          <label class="id-radio-item"><input type="radio" name="id-tol" value="2"${state.tolerance === 2 ? " checked" : ""}><span>${esc(T.tol2)}</span></label>
        </div>
      </div>`;
  }

  function renderTopBar(mod, sv) {
    const tolText = state.tolerance === 0 ? T.tol0 : state.tolerance === 1 ? T.tol1 : T.tol2;
    const modShort = tr(mod.title).split("—")[0].split("分属")[0].trim();
    let soldierSelCnt = 0;
    let alateSelCnt = 0;
    let workerSelCnt = 0;
    if (state.speciesGenusId) {
      for (const tid of Object.keys(state.speciesTraits)) {
        if (tid.startsWith("sp_a_")) alateSelCnt++;
        else if (tid.startsWith("sp_w_")) workerSelCnt++;
        else soldierSelCnt++;
      }
      for (const [k, v] of Object.entries(state.speciesMeas)) {
        if (v === "" || v === undefined) continue;
        if (k.startsWith("alate:")) alateSelCnt++;
        else if (k.startsWith("worker:")) workerSelCnt++;
        else soldierSelCnt++;
      }
    } else {
      const cMap = {};
      (mod.characters || []).forEach(c => { cMap[c.id] = c; });
      for (const [cid, val] of Object.entries(state.selected)) {
        const c = cMap[cid];
        if (!c || val === "" || val === undefined || val === null) continue;
        if (c.caste === "alate") alateSelCnt++;
        else if (c.caste === "worker") workerSelCnt++;
        else if (c.caste === "soldier") soldierSelCnt++;
      }
    }

    const modPageUrl = mod.subfamily_id
      ? `${BASE + LANGP}/subfamily/${mod.subfamily_id}/`
      : (mod.family_id ? `${BASE + LANGP}/family/${mod.family_id}/` : "");
    const modPageLabel = mod.subfamily_id ? T.btnSubfamilyPage : T.btnFamilyPage;

    return `
      <header class="id-bar">
        <div class="id-bar-left">
          <div class="id-pop-wrap">
            <button type="button" class="id-trigger${state.openPopover === "scope" ? " is-open" : ""}" data-open-pop="scope">
              <span class="id-trigger-label">${esc(T.scopeLabel)}</span>
              <span class="id-trigger-val">${esc(modShort)} (${mod.genera_count})</span>
              <span class="id-caret">▾</span>
            </button>
            ${state.openPopover === "scope" ? renderScopePopover() : ""}
          </div>
          ${modPageUrl ? `<a class="id-ghost-btn id-taxon-ext" href="${esc(modPageUrl)}">${esc(modPageLabel)} ↗</a>` : ""}

          <div class="id-seg" role="group" aria-label="Caste">
            ${[
              { id: "soldier", label: T.casteSoldier, cnt: soldierSelCnt },
              { id: "alate", label: T.casteAlate, cnt: alateSelCnt },
              { id: "worker", label: T.casteWorker, cnt: workerSelCnt }
            ].map(c => {
              const noData = sv && sv.casteAvail && !sv.casteAvail[c.id] && !c.cnt;
              return `<button type="button" class="id-seg-btn${state.caste === c.id ? " is-active" : ""}${noData ? " is-disabled" : ""}" data-caste="${c.id}"${noData ? ` disabled title="${esc(T.casteNoData)}"` : ""}>${esc(c.label)}${c.cnt ? ` (${c.cnt})` : ""}</button>`;
            }).join("")}
          </div>

          <div class="id-pop-wrap">
            <button type="button" class="id-trigger${state.openPopover === "geo" ? " is-open" : ""}" data-open-pop="geo">
              <span class="id-trigger-label">${esc(T.geoLabel)}</span>
              <span class="id-trigger-val">${esc(geoSummaryText())}</span>
              <span class="id-caret">▾</span>
            </button>
            ${state.openPopover === "geo" ? renderGeoPopover() : ""}
          </div>

          <div class="id-pop-wrap">
            <button type="button" class="id-trigger${state.openPopover === "tol" ? " is-open" : ""}" data-open-pop="tol">
              <span class="id-trigger-label">${esc(T.tolLabel)}</span>
              <span class="id-trigger-val">${esc(tolText)}</span>
              <span class="id-caret">▾</span>
            </button>
            ${state.openPopover === "tol" ? renderTolPopover() : ""}
          </div>
        </div>

        <div class="id-bar-right">
          <button type="button" class="id-ghost-btn" id="id-btn-reset">${esc(T.btnReset)}</button>
          <button type="button" class="id-outline-btn" id="id-btn-share">${esc(T.btnShare)}</button>
        </div>
      </header>`;
  }

  function renderActiveChips(mod) {
    const charById = {};
    mod.characters.forEach(c => { charById[c.id] = c; });
    const entries = Object.entries(state.selected).filter(([cid, val]) => {
      const c = charById[cid];
      return c && val !== "" && val !== undefined && val !== null;
    });
    if (!entries.length) return "";
    return `
      <div class="id-active-bar">
        ${entries.map(([cid, val]) => {
          const c = charById[cid];
          const casteTag = c.caste === "alate" ? T.casteAlate : (c.caste === "worker" ? T.casteWorker : T.casteSoldier);
          const vText = c.type === "numeric" ? `${val} ${tr(c.unit)}` : formatTraitValue(c, selList(val));
          return `<span class="id-chip">[${esc(casteTag)}] ${esc(tr(c.label))}：<strong>${esc(vText)}</strong><button type="button" data-clear-char="${esc(cid)}" aria-label="${esc(T.clear)}">×</button></span>`;
        }).join("")}
      </div>`;
  }

  function renderTraitControl(c, strictGenera) {
    const curVals = selList(state.selected[c.id]);
    const isSel = c.type === "numeric"
      ? (state.selected[c.id] !== undefined && state.selected[c.id] !== "")
      : curVals.length > 0;
    let ctrl = "";
    if (c.type === "numeric") {
      ctrl = `
        <div class="id-num-wrap">
          <input type="number" data-num-char="${esc(c.id)}" min="${c.min ?? ""}" max="${c.max ?? ""}" step="${c.step ?? "any"}" value="${isSel && c.type === "numeric" ? esc(state.selected[c.id]) : ""}" placeholder="${esc(T.inputPlaceholder)}">
          <span class="id-unit">${esc(tr(c.unit))}</span>
          ${isSel ? `<button type="button" class="id-ghost-btn" data-clear-char="${esc(c.id)}">${esc(T.clear)}</button>` : ""}
        </div>`;
    } else {
      ctrl = `<div class="id-opts">` + (c.states || []).map(st => {
        const active = curVals.includes(st.id);
        let cnt = 0;
        for (const item of strictGenera) {
          if (testTrait(c, (item.genus.traits || {})[c.id], st.id) === "match") cnt++;
        }
        return `
          <button type="button" class="id-opt${active ? " is-active" : ""}${cnt === 0 ? " is-zero" : ""}" data-char="${esc(c.id)}" data-state="${esc(st.id)}">
            <span>${esc(tr(st))}</span>
            <span class="id-opt-cnt">${cnt}</span>
          </button>`;
      }).join("") + `</div>`;
    }
    return `
      <div class="id-trait">
        <div class="id-trait-head">
          <span class="id-trait-name">${esc(tr(c.label))}</span>
        </div>
        ${c.help ? `<p class="id-trait-help">${esc(tr(c.help))}</p>` : ""}
        ${ctrl}
      </div>`;
  }

  function renderSidebar(mod, strictGenera) {
    const visibleChars = mod.characters.filter(c => c.caste === state.caste);
    if (!visibleChars.length) {
      return `
        <aside class="id-side">
          <div class="id-rec-box">
            <p class="id-rec-done">${esc(T.noCasteTraits)}</p>
          </div>
        </aside>`;
    }
    const gains = {};
    visibleChars.forEach(c => { gains[c.id] = computeGain(c, strictGenera); });

    const recChars = visibleChars
      .filter(c => selList(state.selected[c.id]).length === 0 && gains[c.id] >= 0.15)
      .sort((a, b) => {
        const bonusA = a.layer === "L1" ? 0.25 : 0;
        const bonusB = b.layer === "L1" ? 0.25 : 0;
        return (gains[b.id] + bonusB) - (gains[a.id] + bonusA);
      })
      .slice(0, 2);

    const recIds = new Set(recChars.map(c => c.id));

    const activeChars = [];
    const mutedChars = [];
    for (const c of visibleChars) {
      const isSel = selList(state.selected[c.id]).length > 0;
      if (!isSel && strictGenera.length > 0 && gains[c.id] < 0.05) {
        mutedChars.push(c);
      } else {
        activeChars.push(c);
      }
    }

    const groups = (mod.groups || []).filter(g => state.caste === "both" || g.caste === state.caste);
    const byGroup = {};
    for (const c of activeChars) {
      if (recIds.has(c.id)) continue;
      const gid = c.group || "_other";
      (byGroup[gid] = byGroup[gid] || []).push(c);
    }

    const accordionHtml = groups.map(grp => {
      const list = byGroup[grp.id] || [];
      if (!list.length) return "";
      const selCnt = list.filter(c => selList(state.selected[c.id]).length > 0).length;
      const isOpen = !!state.openGroups[grp.id];
      return `
        <div class="id-group${isOpen ? " is-open" : ""}">
          <button type="button" class="id-group-btn" data-toggle-group="${esc(grp.id)}">
            <span class="id-group-title">
              <span class="id-group-arrow">▸</span>
              <span>${esc(tr(grp))}</span>
            </span>
            <span class="id-group-meta">
              ${selCnt ? `<strong>${esc(T.groupSelected)} ${selCnt}</strong> · ` : ""}${list.length} ${esc(T.groupActive)}
            </span>
          </button>
          ${isOpen ? `<div class="id-group-body">${list.map(c => renderTraitControl(c, strictGenera)).join("")}</div>` : ""}
        </div>`;
    }).join("");

    return `
      <aside class="id-sidebar">
        <div class="id-recommend">
          <div class="id-section-kicker"><span>★ ${esc(T.recTitle)}</span></div>
          ${recChars.length
            ? recChars.map(c => renderTraitControl(c, strictGenera)).join("")
            : `<p class="id-trait-help">${esc(T.recDone)}</p>`}
        </div>

        ${accordionHtml ? `
        <div>
          <div class="id-section-kicker" style="margin-bottom:0.45rem;color:var(--muted);">
            <span>${esc(T.groupsTitle)}</span>
          </div>
          <div class="id-accordion">${accordionHtml}</div>
        </div>` : ""}

        ${mutedChars.length ? `
          <div class="id-muted-drawer">
            <button type="button" class="id-muted-toggle" id="id-toggle-muted">
              <span>${state.mutedOpen ? "▾" : "▸"}</span>
              <span>${esc(T.mutedDrawer)} (${mutedChars.length})</span>
            </button>
            ${state.mutedOpen ? `<div class="id-muted-list">${mutedChars.map(c => renderTraitControl(c, strictGenera)).join("")}</div>` : ""}
          </div>` : ""}
      </aside>`;
  }

  function renderCompareBox(mod) {
    const gMap = {};
    mod.genera.forEach(g => { gMap[g.id] = g; });
    const cols = state.compareIds.map(id => gMap[id]).filter(Boolean);
    if (cols.length < 2) return "";
    const chars = mod.characters.filter(c => state.caste === "both" || c.caste === state.caste);
    const rows = chars.map(c => {
      const vals = cols.map(g => formatTraitValue(c, (g.traits || {})[c.id]));
      const nonEmpty = vals.filter(v => v !== "—");
      return { c, vals, isDiff: new Set(nonEmpty).size > 1 };
    }).filter(r => !state.compareDiffOnly || r.isDiff);

    return `
      <section class="id-diff-box">
        <div class="id-diff-head">
          <h3>${cols.map(g => `<i>${esc(g.latin)}</i>`).join(" · ")}</h3>
          <div class="id-bar-right">
            <button type="button" class="id-outline-btn" id="id-btn-toggle-diff">${esc(state.compareDiffOnly ? T.compareAll : T.compareDiffOnly)}</button>
            <button type="button" class="id-ghost-btn" id="id-btn-close-compare">${esc(T.close)}</button>
          </div>
        </div>
        <div class="id-diff-wrap">
          <table class="id-diff-table">
            <thead>
              <tr>
                <th></th>
                ${cols.map(g => `<th><i>${esc(g.latin)}</i><br><small style="color:var(--muted);font-weight:400;">${esc(g.zh)}</small></th>`).join("")}
              </tr>
            </thead>
            <tbody>
              ${rows.map(r => `
                <tr class="${r.isDiff ? "is-diff" : ""}">
                  <td><strong>${esc(tr(r.c.label))}</strong></td>
                  ${r.vals.map(v => `<td>${esc(v)}</td>`).join("")}
                </tr>`).join("")}
            </tbody>
          </table>
        </div>
      </section>`;
  }

  function getSpeciesTraitVals(sp, caste, charId) {
    const trObj = sp.traits || {};
    if (caste === "soldier" && state.soldierMorph !== "all") {
      const sub = (trObj[`soldier_${state.soldierMorph}`] || {})[charId];
      if (sub && sub.length) return sub;
    }
    return (trObj[caste] || {})[charId];
  }

  function computeSpeciesGain(charDef, speciesList, caste) {
    if (speciesList.length <= 1) return 0;
    const counts = {};
    let known = 0;
    for (const sp of speciesList) {
      const vals = getSpeciesTraitVals(sp, caste, charDef.id);
      if (!vals || !vals.length) continue;
      known++;
      for (const v of vals) counts[v] = (counts[v] || 0) + 1;
    }
    if (known < 2) return 0;
    const vs = Object.values(counts);
    if (vs.length <= 1 || vs.every(v => v === known)) return 0;
    const total = vs.reduce((s, v) => s + v, 0);
    let entropy = 0;
    for (const v of vs) {
      const p = v / total;
      entropy -= p * Math.log2(p);
    }
    return entropy * (known / speciesList.length);
  }

  function spSnippets(sp) {
    const zh = (sp && sp.snippets) || {};
    if (LANG !== "es") return zh;
    const es = (sp && sp.snippets_es) || {};
    const out = Object.assign({}, zh);
    Object.keys(es).forEach(k => { out[k] = es[k]; });
    return out;
  }

  function computeSpeciesCasteAvail(bundle) {
    const avail = { soldier: false, alate: false, worker: false };
    if (!bundle || !bundle.species) return avail;
    for (const sp of bundle.species) {
      const m = sp.measurements || {};
      const sn = spSnippets(sp);
      const trs = sp.traits || {};
      if (m.soldier || m.soldier_major || m.soldier_minor || m.soldier_medium || sn.soldier || sn.soldier_major || sn.soldier_minor || trs.soldier || trs.soldier_major || trs.soldier_minor) avail.soldier = true;
      if (m.alate || sn.alate || trs.alate) avail.alate = true;
      if (m.worker || m.worker_major || m.worker_minor || sn.worker || trs.worker || trs.worker_major || trs.worker_minor) avail.worker = true;
    }
    return avail;
  }

  function computeSpeciesView(mod) {
    const gid = state.speciesGenusId;
    const bundle = SPECIES_CACHE[gid];
    const modShort = tr(mod.title).split("—")[0].split("分属")[0].trim();
    if (!bundle) return { gid, bundle: null, modShort };

    const casteAvail = computeSpeciesCasteAvail(bundle);
    let activeCaste = state.caste === "alate" ? "alate" : (state.caste === "worker" ? "worker" : "soldier");
    if (!casteAvail[activeCaste]) {
      const fallback = ["worker", "alate", "soldier"].find(c => casteAvail[c]);
      if (fallback) {
        activeCaste = fallback;
        state.caste = fallback;
      }
    }
    const genusMorphsSet = new Set();
    for (const sp of bundle.species) {
      for (const m of (sp.soldier_morphs || [])) genusMorphsSet.add(m);
    }
    const hasSoldierMorphs = activeCaste === "soldier" && genusMorphsSet.size > 0;
    const measBucketKey = (activeCaste === "soldier" && state.soldierMorph !== "all")
      ? `soldier_${state.soldierMorph}` : activeCaste;

    const measCounts = {};
    for (const sp of bundle.species) {
      const m = (sp.measurements || {})[measBucketKey] || (sp.measurements || {})[activeCaste] || {};
      for (const k of Object.keys(m)) measCounts[k] = (measCounts[k] || 0) + 1;
    }
    const allMeasKeys = Object.entries(measCounts).sort((a, b) => b[1] - a[1]).map(x => x[0]);
    const shownMeasKeys = state.speciesMeasExpanded ? allMeasKeys.slice(0, 10) : allMeasKeys.slice(0, 4);

    const spCharById = {};
    (CORE.species_characters || []).forEach(c => { spCharById[c.id] = c; });

    const hasGeoSel = Boolean(state.province || state.realm);
    const selectedSpTraitEntries = Object.entries(state.speciesTraits).filter(([, v]) => selList(v).length > 0);
    const q = (state.speciesQuery || "").trim().toLowerCase();

    const scored = [];
    for (const sp of bundle.species) {
      const inGeo = state.province
        ? (sp.provinces || []).includes(state.province)
        : (state.realm ? (sp.realms || []).includes(state.realm) : false);
      if (hasGeoSel && state.speciesGeoOnly && !inGeo) continue;

      if (q) {
        const hs = spSnippets(sp);
        const hay = [sp.latin, sp.zh, sp.dist_zh, sp.dist_en, sp.type_locality,
          hs.soldier, hs.alate, hs.worker, hs.diagnosis, hs.biology
        ].join(" ").toLowerCase();
        if (!hay.includes(q)) continue;
      }

      let measOk = true;
      let measMatched = 0;
      let measMissing = 0;
      for (const [mKey, rawVal] of Object.entries(state.speciesMeas)) {
        if (rawVal === "" || rawVal === undefined) continue;
        const v = Number(rawVal);
        if (Number.isNaN(v)) continue;
        const parts = mKey.split(":");
        const mCaste = parts.length === 2 ? parts[0] : activeCaste;
        const mk = parts.length === 2 ? parts[1] : mKey;
        const spM = sp.measurements || {};

        const inRange = (rng) => {
          const tol = Math.max(0.05 * rng[1], 0.05);
          return v >= rng[0] - tol && v <= rng[1] + tol;
        };
        if (mCaste === "soldier") {
          const subBuckets = ["soldier_major", "soldier_medium", "soldier_minor"]
            .map(bk => (spM[bk] || {})[mk])
            .filter(Boolean);
          if (state.soldierMorph !== "all") {
            const specific = (spM[`soldier_${state.soldierMorph}`] || {})[mk] || (spM.soldier || {})[mk];
            if (!specific) { measMissing += 1; }
            else if (!inRange(specific)) { measOk = false; break; }
            else { measMatched += 1; }
          } else if (subBuckets.length >= 2) {
            if (!subBuckets.some(inRange)) { measOk = false; break; }
            measMatched += 1;
          } else {
            const rng = (spM.soldier || {})[mk];
            if (!rng) { measMissing += 1; }
            else if (!inRange(rng)) { measOk = false; break; }
            else { measMatched += 1; }
          }
        } else {
          const rng = (spM[mCaste] || {})[mk];
          if (!rng) { measMissing += 1; }
          else if (!inRange(rng)) { measOk = false; break; }
          else { measMatched += 1; }
        }
      }
      if (!measOk) continue;

      let matchedTraits = 0;
      let missingTraits = 0;
      const conflicts = [];
      for (const [tid, chosenState] of selectedSpTraitEntries) {
        const tCaste = tid.startsWith("sp_a_") ? "alate" : (tid.startsWith("sp_w_") ? "worker" : "soldier");
        const rec = getSpeciesTraitVals(sp, tCaste, tid);
        if (!rec || !rec.length) { missingTraits += 1; continue; }
        const chosen = selList(chosenState);
        if (chosen.some(s => rec.includes(s))) matchedTraits += 1;
        else conflicts.push({ charDef: spCharById[tid], selected: chosenState, recorded: rec });
      }
      if (conflicts.length > state.tolerance) continue;

      scored.push({ sp, inGeo, matchedTraits, missingTraits, measMatched, measMissing, conflicts });
    }

    const tierRank = (sp) => sp.desc_tier === "full" ? 2 : (sp.desc_tier === "partial" ? 1 : 0);
    scored.sort((a, b) => {
      if (a.conflicts.length !== b.conflicts.length) return a.conflicts.length - b.conflicts.length;
      if (b.matchedTraits !== a.matchedTraits) return b.matchedTraits - a.matchedTraits;
      if (b.measMatched !== a.measMatched) return b.measMatched - a.measMatched;
      if (hasGeoSel && a.inGeo !== b.inGeo) return a.inGeo ? -1 : 1;
      const ta = tierRank(a.sp), tb = tierRank(b.sp);
      if (tb !== ta) return tb - ta;
      return a.sp.latin.localeCompare(b.sp.latin);
    });

    const strictSp = scored.filter(x => x.conflicts.length === 0).map(x => x.sp);
    const poolForGain = strictSp.length >= 2 ? strictSp : bundle.species;

    const allSpChars = (CORE.species_characters || []).filter(c => c.caste === activeCaste);
    const activeSpChars = [];
    for (const c of allSpChars) {
      const stCounts = {};
      for (const sp of poolForGain) {
        const vals = getSpeciesTraitVals(sp, activeCaste, c.id);
        if (!vals) continue;
        for (const v of vals) stCounts[v] = (stCounts[v] || 0) + 1;
      }
      const presentStates = Object.keys(stCounts);
      if (presentStates.length >= 2 || state.speciesTraits[c.id]) {
        const gain = computeSpeciesGain(c, poolForGain, activeCaste);
        activeSpChars.push({ charDef: c, stCounts, distinctCount: presentStates.length, gain });
      }
    }
    activeSpChars.sort((a, b) => {
      const sa = state.speciesTraits[a.charDef.id] ? 1 : 0;
      const sb = state.speciesTraits[b.charDef.id] ? 1 : 0;
      if (sa !== sb) return sb - sa;
      if (Math.abs(b.gain - a.gain) > 0.01) return b.gain - a.gain;
      return b.distinctCount - a.distinctCount;
    });

    return {
      gid, bundle, modShort, activeCaste, casteAvail, genusMorphsSet, hasSoldierMorphs,
      measBucketKey, allMeasKeys, shownMeasKeys, activeSpChars,
      hasGeoSel, selectedSpTraitEntries, scored
    };
  }

  function renderSpeciesActiveChips() {
    const spCharById = {};
    (CORE.species_characters || []).forEach(c => { spCharById[c.id] = c; });
    const termMap = CORE.measure_terms || {};
    const chips = [];

    for (const [cid, stId] of Object.entries(state.speciesTraits)) {
      const c = spCharById[cid];
      if (!c) continue;
      const casteTag = c.caste === "alate" ? T.casteAlate : (c.caste === "worker" ? T.casteWorker : T.casteSoldier);
      const vText = formatTraitValue(c, selList(stId));
      chips.push(`<span class="id-chip">[${esc(casteTag)}] ${esc(tr(c.label))}：<strong>${esc(vText)}</strong><button type="button" data-clear-sp-char="${esc(cid)}" aria-label="${esc(T.clear)}">×</button></span>`);
    }
    for (const [mKey, rawVal] of Object.entries(state.speciesMeas)) {
      if (rawVal === "" || rawVal === undefined) continue;
      const [mCaste, mk] = mKey.includes(":") ? mKey.split(":") : ["soldier", mKey];
      const casteTag = mCaste === "alate" ? T.casteAlate : (mCaste === "worker" ? T.casteWorker : T.casteSoldier);
      const tm = termMap[mk] || {};
      const lbl = (LANG === "en" ? tm.en : LANG === "es" ? tm.es : tm.zh) || mk;
      const unit = tm.kind === "mm" ? " mm" : "";
      chips.push(`<span class="id-chip">[${esc(casteTag)}] ${esc(lbl)}：<strong>${esc(rawVal)}${unit}</strong><button type="button" data-clear-sp-meas="${esc(mKey)}" aria-label="${esc(T.clear)}">×</button></span>`);
    }
    if (!chips.length) return "";
    return `<div class="id-active-bar">${chips.join("")}</div>`;
  }

  const SP_GROUPS = [
    { id: "head", "zh-CN": "头部 · 额部 · 眼与触角", en: "Head · frons · eyes & antennae", es: "Cabeza · frente · ojos y antenas" },
    { id: "mouthparts", "zh-CN": "上颚 · 上唇 · 后颏", en: "Mandibles · labrum · postmentum", es: "Mandíbulas · labro · postmentón" },
    { id: "thorax", "zh-CN": "前胸背板 · 足与多型性", en: "Pronotum · legs & polymorphism", es: "Pronoto · patas y polimorfismo" },
    { id: "wings", "zh-CN": "翅膜 · 翅鳞与端距", en: "Wings · scales & spurs", es: "Alas · escamas y espolones" },
    { id: "gut", "zh-CN": "消化道与肠瓣", en: "Gut & enteric valve", es: "Intestino y válvula entérica" }
  ];

  function renderSpeciesTraitControl(item) {
    const { charDef, stCounts } = item;
    const curVals = selList(state.speciesTraits[charDef.id]);
    return `
      <div class="id-trait">
        <div class="id-trait-head"><span class="id-trait-name">${esc(tr(charDef.label))}</span></div>
        <div class="id-opts">
          ${charDef.states.filter(s => stCounts[s.id] || curVals.includes(s.id)).map(s => `
            <button type="button" class="id-opt${curVals.includes(s.id) ? " is-active" : ""}" data-sp-char="${esc(charDef.id)}" data-sp-state="${esc(s.id)}">
              <span>${esc(tr(s))}</span>
              <span class="id-opt-cnt">${stCounts[s.id] || 0}</span>
            </button>`).join("")}
        </div>
      </div>`;
  }

  function renderSpeciesSidebar(sv) {
    if (!sv.bundle) {
      return `
        <aside class="id-side">
          <div class="id-rec-box">
            <button type="button" class="id-ghost-btn" id="id-back-genera-side">← ${esc(T.backToGenera)}</button>
            <p class="id-rec-done" style="margin-top:0.5rem;">${esc(T.speciesLoading)}</p>
          </div>
        </aside>`;
    }
    const { activeCaste, genusMorphsSet, hasSoldierMorphs, allMeasKeys, shownMeasKeys, activeSpChars, hasGeoSel, selectedSpTraitEntries } = sv;
    const termMap = CORE.measure_terms || {};

    const recSpChars = activeSpChars
      .filter(x => selList(state.speciesTraits[x.charDef.id]).length === 0 && x.gain >= 0.15)
      .slice(0, 2);
    const recSpIds = new Set(recSpChars.map(x => x.charDef.id));

    const byGrp = {};
    for (const item of activeSpChars) {
      if (recSpIds.has(item.charDef.id)) continue;
      const g = item.charDef.group || "head";
      (byGrp[g] = byGrp[g] || []).push(item);
    }
    const nonEmptyGrps = SP_GROUPS.filter(g => (byGrp[g.id] || []).length > 0);
    const spAccordionHtml = nonEmptyGrps.map((grp, idx) => {
      const list = byGrp[grp.id];
      const gk = "sp_" + grp.id;
      const selCnt = list.filter(x => selList(state.speciesTraits[x.charDef.id]).length > 0).length;
      const isOpen = state.openGroups[gk] !== undefined ? !!state.openGroups[gk] : (idx === 0 || selCnt > 0);
      return `
        <div class="id-group${isOpen ? " is-open" : ""}">
          <button type="button" class="id-group-btn" data-toggle-group="${esc(gk)}">
            <span class="id-group-title">
              <span class="id-group-arrow">▸</span>
              <span>${esc(tr(grp))}</span>
            </span>
            <span class="id-group-meta">
              ${selCnt ? `<strong>${esc(T.groupSelected)} ${selCnt}</strong> · ` : ""}${list.length} ${esc(T.groupActive)}
            </span>
          </button>
          ${isOpen ? `<div class="id-group-body">${list.map(renderSpeciesTraitControl).join("")}</div>` : ""}
        </div>`;
    }).join("");

    return `
      <aside class="id-side">
        <div class="id-rec-box">
          ${selectedSpTraitEntries.length ? `
          <div style="display:flex;justify-content:flex-end;align-items:center;margin-bottom:0.5rem;">
            <button type="button" class="id-ghost-btn" id="id-clear-sp-traits">${esc(T.speciesTraitsClear)} (${selectedSpTraitEntries.length})</button>
          </div>` : ""}
          <input type="search" class="id-sp-search" style="width:100%;" id="id-sp-query" value="${esc(state.speciesQuery)}" placeholder="${esc(T.speciesSearch)}">
          ${hasGeoSel ? `<label class="id-cmp-label" style="margin-top:0.5rem;display:flex;"><input type="checkbox" id="id-sp-geo-only"${state.speciesGeoOnly ? " checked" : ""}> ${esc(T.speciesGeoFilter)}</label>` : ""}
        </div>

        ${recSpChars.length ? `
          <div class="id-recommend">
            <div class="id-section-kicker"><span>★ ${esc(T.recTitle)}</span></div>
            ${recSpChars.map(renderSpeciesTraitControl).join("")}
          </div>` : ""}

        ${hasSoldierMorphs ? `
          <div class="id-group is-open">
            <div class="id-group-head" style="cursor:default;"><span class="id-group-title">${esc(T.morphLabel)}</span></div>
            <div class="id-group-body">
              <div class="id-opts">
                <button type="button" class="id-opt${state.soldierMorph === "all" ? " is-active" : ""}" data-soldier-morph="all"><span>${esc(T.morphAll)}</span></button>
                ${genusMorphsSet.has("major") ? `<button type="button" class="id-opt${state.soldierMorph === "major" ? " is-active" : ""}" data-soldier-morph="major"><span>${esc(T.morphMajor)}</span></button>` : ""}
                ${genusMorphsSet.has("medium") ? `<button type="button" class="id-opt${state.soldierMorph === "medium" ? " is-active" : ""}" data-soldier-morph="medium"><span>${esc(T.morphMedium)}</span></button>` : ""}
                ${genusMorphsSet.has("minor") ? `<button type="button" class="id-opt${state.soldierMorph === "minor" ? " is-active" : ""}" data-soldier-morph="minor"><span>${esc(T.morphMinor)}</span></button>` : ""}
              </div>
            </div>
          </div>` : ""}

        ${shownMeasKeys.length ? `
          <div class="id-group is-open">
            <div class="id-group-head" style="cursor:default;">
              <span class="id-group-title">${LANG === "en" ? "Morphometrics & indices" : (LANG === "es" ? "Morfometría e índices" : "实测量度与指数")}</span>
              ${allMeasKeys.length > 4 ? `<button type="button" class="id-ghost-btn" id="id-toggle-sp-meas">${esc(state.speciesMeasExpanded ? T.speciesMeasLess : T.speciesMeasMore)} (${allMeasKeys.length})</button>` : ""}
            </div>
            <div class="id-group-body">
              <p class="id-trait-help" style="margin-bottom:0.45rem;">${esc(T.speciesMeasHint)}</p>
              <div class="id-sp-meas-stack">
                ${shownMeasKeys.map(k => {
                  const tm = termMap[k] || {};
                  const label = (LANG === "en" ? tm.en : LANG === "es" ? tm.es : tm.zh) || k;
                  const unit = tm.kind === "mm" ? "mm" : "";
                  return `
                    <div class="id-sp-meas-field">
                      <label>${esc(label)} ${unit ? `(${unit})` : ""}</label>
                      <input type="number" step="0.01" data-sp-meas="${esc(activeCaste + ":" + k)}" value="${esc(state.speciesMeas[activeCaste + ":" + k] ?? "")}" placeholder="${esc(T.inputPlaceholder)}">
                    </div>`;
                }).join("")}
              </div>
            </div>
          </div>` : ""}

        ${spAccordionHtml ? `
          <div>
            <div class="id-section-kicker" style="margin-bottom:0.45rem;color:var(--muted);">
              <span>${esc(T.groupsTitle)}</span>
            </div>
            <div class="id-accordion">${spAccordionHtml}</div>
          </div>` : ""}
        ${(!recSpChars.length && !shownMeasKeys.length && !spAccordionHtml) ? `
          <div class="id-rec-box">
            <p class="id-trait-help">${esc(T.speciesNoTraits)}</p>
          </div>` : ""}
      </aside>`;
  }

  function renderSpeciesCompareBox(sv) {
    const { bundle, activeCaste, measBucketKey, allMeasKeys } = sv;
    const spMap = {};
    bundle.species.forEach(s => { spMap[s.slug] = s; });
    const cols = state.speciesCompareIds.map(id => spMap[id]).filter(Boolean);
    if (cols.length < 2) return "";
    const termMap = CORE.measure_terms || {};
    const chars = (CORE.species_characters || []).filter(c => c.caste === activeCaste);

    const rows = [];
    for (const mk of allMeasKeys.slice(0, 12)) {
      const tm = termMap[mk] || {};
      const lbl = (LANG === "en" ? tm.en : LANG === "es" ? tm.es : tm.zh) || mk;
      const vals = cols.map(sp => {
        const spM = sp.measurements || {};
        const rng = (spM[measBucketKey] || {})[mk] || (spM[activeCaste] || {})[mk];
        return rng ? (rng[0] === rng[1] ? `${rng[0]}` : `${rng[0]}–${rng[1]}`) : "—";
      });
      const nonEmpty = vals.filter(v => v !== "—");
      if (!nonEmpty.length) continue;
      rows.push({ label: lbl, vals, isDiff: new Set(nonEmpty).size > 1 });
    }
    for (const c of chars) {
      const vals = cols.map(sp => {
        const arr = getSpeciesTraitVals(sp, activeCaste, c.id);
        return arr && arr.length ? formatTraitValue(c, arr) : "—";
      });
      const nonEmpty = vals.filter(v => v !== "—");
      if (!nonEmpty.length) continue;
      rows.push({ label: tr(c.label), vals, isDiff: new Set(nonEmpty).size > 1 });
    }
    const filteredRows = rows.filter(r => !state.compareDiffOnly || r.isDiff);

    return `
      <section class="id-diff-box">
        <div class="id-diff-head">
          <h3>${cols.map(s => `<i>${esc(s.latin)}</i>`).join(" · ")}</h3>
          <div class="id-bar-right">
            <button type="button" class="id-outline-btn" id="id-btn-toggle-sp-diff">${esc(state.compareDiffOnly ? T.compareAll : T.compareDiffOnly)}</button>
            <button type="button" class="id-ghost-btn" id="id-btn-close-sp-compare">${esc(T.close)}</button>
          </div>
        </div>
        <div class="id-diff-wrap">
          <table class="id-diff-table">
            <thead>
              <tr>
                <th></th>
                ${cols.map(s => `<th><i>${esc(s.latin)}</i><br><small style="color:var(--muted);font-weight:400;">${esc(s.zh)}</small></th>`).join("")}
              </tr>
            </thead>
            <tbody>
              ${filteredRows.map(r => `
                <tr class="${r.isDiff ? "is-diff" : ""}">
                  <td><strong>${esc(r.label)}</strong></td>
                  ${r.vals.map(v => `<td>${esc(v)}</td>`).join("")}
                </tr>`).join("")}
            </tbody>
          </table>
        </div>
      </section>`;
  }

  function renderSpeciesMain(sv) {
    if (!sv.bundle) {
      return `
        <section class="id-main">
          <div class="id-breadcrumb">
            <button type="button" id="id-back-genera">← ${esc(sv.modShort)}</button>
            <span>›</span>
            <span><i>${esc(sv.gid)}</i></span>
          </div>
          <div class="id-loading">${esc(T.speciesLoading)}</div>
        </section>`;
    }
    const { bundle, modShort, activeCaste, measBucketKey, allMeasKeys, hasGeoSel, scored } = sv;
    const termMap = CORE.measure_terms || {};
    const spDiffHtml = state.speciesCompareOpen && state.speciesCompareIds.length >= 2 ? renderSpeciesCompareBox(sv) : "";

    return `
      <section class="id-main">
        <div class="id-main-head">
          <div class="id-breadcrumb" style="margin:0;">
            <button type="button" id="id-back-genera">← ${esc(modShort)}</button>
            <span>›</span>
            <span><strong><i>${esc(bundle.latin)}</i> ${esc(bundle.zh)}</strong> (${scored.length} / ${bundle.species_count} ${esc(T.speciesUnit)})</span>
          </div>
          <div class="id-bar-right">
            <button type="button" class="id-outline-btn${state.speciesCompareIds.length >= 2 ? " is-primary" : ""}" id="id-btn-open-sp-compare"${state.speciesCompareIds.length < 2 ? " disabled" : ""}>
              ${esc(T.btnCompare)} (${state.speciesCompareIds.length})
            </button>
            <a class="id-outline-btn" href="${esc(BASE + LANGP)}/genus/${esc(bundle.genus_id)}/">${esc(T.btnGenusPage)} ↗</a>
          </div>
        </div>

        ${spDiffHtml}

        <div class="id-sp-rows">
          ${scored.slice(0, 120).map(({ sp, inGeo, matchedTraits, missingTraits, measMatched, measMissing, conflicts }) => {
            const spM = sp.measurements || {};
            const fmtMeas = (obj) => allMeasKeys.filter(k => obj && obj[k]).slice(0, 5).map(k => {
              const tm = termMap[k] || {};
              const lbl = (LANG === "en" ? tm.en : LANG === "es" ? tm.es : tm.zh) || k;
              return obj[k][0] === obj[k][1] ? `${lbl} ${obj[k][0]}` : `${lbl} ${obj[k][0]}–${obj[k][1]}`;
            }).join(" · ");

            let mStr = "";
            if (activeCaste === "soldier" && state.soldierMorph === "all" && (spM.soldier_major || spM.soldier_minor)) {
              const parts = [];
              if (spM.soldier_major) {
                const s = fmtMeas(spM.soldier_major);
                if (s) parts.push(`${T.morphMajor}：${s}`);
              }
              if (spM.soldier_medium) {
                const s = fmtMeas(spM.soldier_medium);
                if (s) parts.push(`${T.morphMedium}：${s}`);
              }
              if (spM.soldier_minor) {
                const s = fmtMeas(spM.soldier_minor);
                if (s) parts.push(`${T.morphMinor}：${s}`);
              }
              mStr = parts.join(" ｜ ") || fmtMeas(spM.soldier);
            } else {
              mStr = fmtMeas(spM[measBucketKey] || spM[activeCaste]);
            }

            const snips = spSnippets(sp);
            const snip = (activeCaste === "soldier" && state.soldierMorph !== "all" && snips[`soldier_${state.soldierMorph}`])
              || snips[activeCaste] || snips.diagnosis || snips.soldier || snips.alate || snips.worker || snips.biology || "";
            const dist = LANG === "zh-CN" ? (sp.dist_zh || sp.dist_en) : (sp.dist_en || sp.dist_zh);
            const checked = state.speciesCompareIds.includes(sp.slug);
            const spDots = [];
            if ((sp.soldier_morphs || []).length >= 3) spDots.push(`<span class="id-dot id-dot-warn">${esc(T.morphBadge3)}</span>`);
            else if ((sp.soldier_morphs || []).length === 2) spDots.push(`<span class="id-dot id-dot-warn">${esc(T.morphBadge2)}</span>`);
            if (sp.desc_tier === "partial") spDots.push(`<span class="id-dot id-dot-warn">${esc(T.descPartial)}</span>`);
            else if (sp.desc_tier === "none") spDots.push(`<span class="id-dot">${esc(T.descNone)}</span>`);
            if (matchedTraits > 0) spDots.push(`<span class="id-dot id-dot-ok">${matchedTraits} ${esc(T.speciesMatched)}</span>`);
            if (missingTraits > 0) spDots.push(`<span class="id-dot">${missingTraits} ${esc(T.unrecordedKept)}</span>`);
            if (measMatched > 0) spDots.push(`<span class="id-dot id-dot-ok">${measMatched} ${esc(T.diagMatch)}</span>`);
            if (measMissing > 0) spDots.push(`<span class="id-dot">${measMissing} ${esc(T.unmeasuredKept)}</span>`);
            if (conflicts && conflicts.length > 0) spDots.push(`<span class="id-dot id-dot-danger">${conflicts.length} ${esc(T.diagConflict)}</span>`);
            if (hasGeoSel && inGeo) spDots.push(`<span class="id-dot id-dot-ok">${esc(T.geoIn)}</span>`);
            const traitTags = [];
            const tagSource = sv.activeSpChars.length
              ? sv.activeSpChars
              : (CORE.species_characters || []).filter(c => c.caste === activeCaste).map(c => ({ charDef: c }));
            for (const item of tagSource) {
              if (traitTags.length >= 3) break;
              const vals = getSpeciesTraitVals(sp, activeCaste, item.charDef.id);
              if (!vals || !vals.length) continue;
              const vStr = formatTraitValue(item.charDef, vals);
              traitTags.push(`<span class="id-dot">${esc(tr(item.charDef.label))}：${esc(vStr)}</span>`);
            }
            const diagText = snips.diagnosis && snips.diagnosis !== snip ? truncateClean(snips.diagnosis, 260) : "";
            const bioText = snips.biology && snips.biology !== snip ? truncateClean(snips.biology, 220) : "";
            const conflictHtml = conflicts && conflicts.length ? `
              <ul class="id-conflict-note">
                ${conflicts.map(cf => `<li>${esc(tr(cf.charDef.label))}：${esc(formatTraitValue(cf.charDef, cf.recorded))}</li>`).join("")}
              </ul>` : "";
            return `
              <article class="id-sp-row${conflicts && conflicts.length ? " has-conflict" : ""}">
                <div class="id-entry-top">
                  <div>
                    <a class="id-latin" style="font-size:1rem;" href="${esc(BASE + LANGP)}/species/${esc(sp.slug)}/">${esc(sp.latin)}</a>
                    <span class="id-zh">${esc(sp.zh)}</span>
                  </div>
                  <div class="id-entry-actions">
                    <label class="id-cmp-label"><input type="checkbox" data-sp-compare="${esc(sp.slug)}"${checked ? " checked" : ""}> ${esc(T.btnCompare)}</label>
                  </div>
                </div>
                ${(spDots.length || traitTags.length) ? `<div class="id-diag-line">${spDots.join("")}${traitTags.join("")}</div>` : ""}
                ${dist ? `<div class="id-trait-help">${esc(truncateClean(dist, 150))}</div>` : ""}
                ${mStr ? `<div class="id-sp-meas-line">${esc(mStr)}</div>` : ""}
                ${snip ? `<p class="id-entry-note">${esc(truncateClean(snip, 260))}</p>` : ""}
                ${diagText ? `<div class="id-diag-block"><span class="id-diag-tag">${esc(T.diagTitle)}</span>${esc(diagText)}</div>` : ""}
                ${bioText ? `<div class="id-diag-block"><span class="id-diag-tag">${esc(T.bioLabel)}</span>${esc(bioText)}</div>` : ""}
                ${conflictHtml}
              </article>`;
          }).join("")}
        </div>
      </section>`;
  }

  function renderMain(mod, evaluated, strictGenera) {
    const isHigher = mod.rank === "higher";
    const compactMode = evaluated.length > 8;
    const diffHtml = state.compareOpen && state.compareIds.length >= 2 ? renderCompareBox(mod) : "";

    const rowsHtml = evaluated.map(item => {
      const g = item.genus;
      const checked = state.compareIds.includes(g.id);
      const showDetail = isHigher || !compactMode || !!state.expandedGenera[g.id] || item.conflicts.length > 0;
      const noteText = tr(g.notes) || tr(g.summary);

      const dots = [];
      if (g.status === "unencoded") dots.push(`<span class="id-dot id-dot-warn">${esc(T.statusUnencoded)}</span>`);
      if (item.matched > 0) dots.push(`<span class="id-dot id-dot-ok">${item.matched} ${esc(T.diagMatch)}</span>`);
      if (item.unknowns > 0) dots.push(`<span class="id-dot">${item.unknowns} ${esc(T.diagUnknown)}</span>`);
      if (item.conflicts.length > 0) dots.push(`<span class="id-dot id-dot-danger">${item.conflicts.length} ${esc(T.diagConflict)}</span>`);
      if (item.geo.status === "in") dots.push(`<span class="id-dot id-dot-ok">${esc(T.geoIn)}</span>`);
      else if (item.geo.status === "near") dots.push(`<span class="id-dot id-dot-warn">${esc(T.geoNear)}</span>`);
      else if (item.geo.status === "out") dots.push(`<span class="id-dot id-dot-danger">${esc(T.geoOut)}</span>`);

      const conflictHtml = item.conflicts.length ? `
        <ul class="id-conflict-note">
          ${item.conflicts.map(cf => `<li>${esc(tr(cf.charDef.label))}：${esc(formatTraitValue(cf.charDef, cf.recorded))}</li>`).join("")}
        </ul>` : "";

      let nameBlock = "";
      let extBtn = "";
      if (isHigher) {
        const hasMod = Boolean(g.target_module_id);
        const pageHref = g.rank === "subfamily"
          ? `${BASE + LANGP}/subfamily/${g.id}/`
          : `${BASE + LANGP}/family/${g.id}/`;
        const pageLbl = g.rank === "subfamily" ? T.btnSubfamilyPage : T.btnFamilyPage;
        nameBlock = `
          <div class="id-entry-name"${hasMod ? ` data-pick-module="${esc(g.target_module_id)}" title="${esc(T.enterGenusKey)}"` : ""}>
            ${hasMod
              ? `<button type="button" class="id-latin id-latin-btn">${esc(g.latin)}</button>`
              : `<span class="id-latin">${esc(g.latin)}</span>`}
            <span class="id-zh">${esc(g.zh)}</span>
            <span class="id-sp-cnt">${g.genera_count} ${esc(T.generaUnit)} · ${g.species_count} ${esc(T.speciesUnit)}${hasMod ? " ›" : ""}</span>
          </div>`;
        extBtn = `<a class="id-outline-btn" href="${esc(pageHref)}">${esc(pageLbl)} ↗</a>`;
      } else {
        nameBlock = `
          <div class="id-entry-name" data-open-species="${esc(g.id)}" title="${esc(T.btnSpecies)}">
            <button type="button" class="id-latin id-latin-btn">${esc(g.latin)}</button>
            <span class="id-zh">${esc(g.zh)}</span>
            <span class="id-sp-cnt">${g.species_count} ${esc(T.speciesUnit)} ›</span>
          </div>`;
        extBtn = `<a class="id-outline-btn" href="${esc(BASE + LANGP)}/genus/${esc(g.id)}/">${esc(T.btnGenusPage)} ↗</a>`;
      }

      return `
        <article class="id-entry${item.conflicts.length ? " has-conflict" : ""}">
          <div class="id-entry-top">
            ${nameBlock}
            <div class="id-entry-actions">
              <label class="id-cmp-label"><input type="checkbox" data-compare="${esc(g.id)}"${checked ? " checked" : ""}> ${esc(T.btnCompare)}</label>
              ${extBtn}
            </div>
          </div>
          ${dots.length ? `<div class="id-diag-line">${dots.join("")}</div>` : ""}
          ${showDetail && noteText ? `<p class="id-entry-note">${esc(noteText)}</p>` : ""}
          ${conflictHtml}
        </article>`;
    }).join("");

    return `
      <section class="id-main">
        <div class="id-main-head">
          <div class="id-main-count">
            ${esc(isHigher ? T.candidatesHigher : T.candidates)} <strong>${evaluated.length}</strong> / ${mod.genera_count}
            <span class="id-main-sub">${esc(T.strictMatch)} ${strictGenera.length}</span>
          </div>
          <button type="button" class="id-outline-btn${state.compareIds.length >= 2 ? " is-primary" : ""}" id="id-btn-open-compare"${state.compareIds.length < 2 ? " disabled" : ""}>
            ${esc(T.btnCompare)} (${state.compareIds.length})
          </button>
        </div>
        ${diffHtml}
        <div class="id-list">${rowsHtml}</div>
      </section>`;
  }

  function render() {
    const mod = MODULES_CACHE[state.moduleId];
    if (!CORE || !mod) return;
    writeHash();

    if (state.speciesGenusId) {
      const sv = computeSpeciesView(mod);
      root.innerHTML =
        renderTopBar(mod, sv) +
        renderSpeciesActiveChips() +
        `<div class="id-split">${renderSpeciesSidebar(sv)}${renderSpeciesMain(sv)}</div>`;
      bindEvents();
      return;
    }

    const evaluated = evaluateGenera(mod);
    const strictGenera = evaluated.filter(e => e.conflicts.length === 0);

    root.innerHTML =
      renderTopBar(mod) +
      renderActiveChips(mod) +
      `<div class="id-split">${renderSidebar(mod, strictGenera)}${renderMain(mod, evaluated, strictGenera)}</div>`;
    bindEvents();
  }

  function bindEvents() {
    root.querySelectorAll("[data-open-pop]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const k = btn.dataset.openPop;
        state.openPopover = state.openPopover === k ? null : k;
        render();
      });
    });

    root.querySelectorAll(".id-popover").forEach(pop => {
      pop.addEventListener("click", e => e.stopPropagation());
    });

    root.querySelectorAll("[data-toggle-fam]").forEach(btn => {
      btn.addEventListener("click", e => {
        e.stopPropagation();
        const fid = btn.dataset.toggleFam;
        state.expandedFamilies[fid] = !state.expandedFamilies[fid];
        render();
      });
    });

    root.querySelectorAll("[data-pick-module]").forEach(el => {
      el.addEventListener("click", () => {
        const mid = el.dataset.pickModule;
        state.openPopover = null;
        if (mid && mid !== state.moduleId) {
          state.moduleId = mid;
          state.selected = {};
          state.speciesGenusId = null;
          state.compareIds = [];
          state.compareOpen = false;
          loadModule(mid);
        } else {
          render();
        }
      });
    });

    root.querySelectorAll("[data-caste]").forEach(btn => {
      btn.addEventListener("click", () => {
        state.caste = btn.dataset.caste;
        render();
      });
    });

    const realmSel = document.getElementById("id-pop-realm");
    if (realmSel) realmSel.addEventListener("change", () => { state.realm = realmSel.value; state.province = ""; render(); });
    const provSel = document.getElementById("id-pop-prov");
    if (provSel) provSel.addEventListener("change", () => { state.province = provSel.value; if (provSel.value) state.realm = ""; render(); });
    root.querySelectorAll('input[name="id-geomode"]').forEach(r => {
      r.addEventListener("change", () => { state.geoMode = r.value; render(); });
    });
    root.querySelectorAll('input[name="id-tol"]').forEach(r => {
      r.addEventListener("change", () => { state.tolerance = Number(r.value); state.openPopover = null; render(); });
    });

    const resetBtn = document.getElementById("id-btn-reset");
    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        state.selected = {};
        state.compareIds = [];
        state.compareOpen = false;
        state.speciesGenusId = null;
        state.openPopover = null;
        render();
      });
    }
    const shareBtn = document.getElementById("id-btn-share");
    if (shareBtn) {
      shareBtn.addEventListener("click", () => {
        writeHash();
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(location.href).then(() => {
            shareBtn.textContent = T.copied;
            setTimeout(() => { shareBtn.textContent = T.btnShare; }, 1500);
          }).catch(() => {});
        }
      });
    }

    root.querySelectorAll("[data-toggle-group]").forEach(btn => {
      btn.addEventListener("click", () => {
        const gid = btn.dataset.toggleGroup;
        state.openGroups[gid] = !state.openGroups[gid];
        render();
      });
    });
    const mutedBtn = document.getElementById("id-toggle-muted");
    if (mutedBtn) mutedBtn.addEventListener("click", () => { state.mutedOpen = !state.mutedOpen; render(); });

    root.querySelectorAll("[data-char][data-state]").forEach(btn => {
      btn.addEventListener("click", () => {
        const cid = btn.dataset.char;
        const st = btn.dataset.state;
        const next = toggleSelValue(state.selected[cid], st);
        if (!next.length) delete state.selected[cid];
        else state.selected[cid] = next.length === 1 ? next[0] : next;
        render();
      });
    });
    root.querySelectorAll("[data-num-char]").forEach(inp => {
      inp.addEventListener("change", () => {
        const cid = inp.dataset.numChar;
        if (inp.value === "") delete state.selected[cid];
        else state.selected[cid] = Number(inp.value);
        render();
      });
    });
    root.querySelectorAll("[data-clear-char]").forEach(btn => {
      btn.addEventListener("click", () => {
        delete state.selected[btn.dataset.clearChar];
        render();
      });
    });

    root.querySelectorAll("[data-toggle-genus]").forEach(el => {
      el.addEventListener("click", () => {
        const gid = el.dataset.toggleGenus;
        state.expandedGenera[gid] = !state.expandedGenera[gid];
        render();
      });
    });
    root.querySelectorAll("[data-compare]").forEach(chk => {
      chk.addEventListener("change", () => {
        const gid = chk.dataset.compare;
        if (chk.checked) {
          if (!state.compareIds.includes(gid) && state.compareIds.length < 6) state.compareIds.push(gid);
        } else {
          state.compareIds = state.compareIds.filter(x => x !== gid);
          if (state.compareIds.length < 2) state.compareOpen = false;
        }
        render();
      });
    });
    const openCmp = document.getElementById("id-btn-open-compare");
    if (openCmp) openCmp.addEventListener("click", () => { state.compareOpen = !state.compareOpen; render(); });
    const closeCmp = document.getElementById("id-btn-close-compare");
    if (closeCmp) closeCmp.addEventListener("click", () => { state.compareOpen = false; render(); });
    const togDiff = document.getElementById("id-btn-toggle-diff");
    if (togDiff) togDiff.addEventListener("click", () => { state.compareDiffOnly = !state.compareDiffOnly; render(); });

    root.querySelectorAll("[data-open-species]").forEach(btn => {
      btn.addEventListener("click", () => {
        const gid = btn.dataset.openSpecies;
        state.speciesGenusId = gid;
        state.speciesQuery = "";
        state.speciesMeas = {};
        state.speciesTraits = {};
        state.speciesMeasExpanded = false;
        state.speciesCompareIds = [];
        state.speciesCompareOpen = false;
        state.soldierMorph = "all";
        render();
        loadSpecies(gid);
      });
    });
    root.querySelectorAll("[data-sp-compare]").forEach(chk => {
      chk.addEventListener("change", () => {
        const sid = chk.dataset.spCompare;
        if (chk.checked) {
          if (!state.speciesCompareIds.includes(sid) && state.speciesCompareIds.length < 6) state.speciesCompareIds.push(sid);
        } else {
          state.speciesCompareIds = state.speciesCompareIds.filter(x => x !== sid);
          if (state.speciesCompareIds.length < 2) state.speciesCompareOpen = false;
        }
        render();
      });
    });
    const openSpCmp = document.getElementById("id-btn-open-sp-compare");
    if (openSpCmp) openSpCmp.addEventListener("click", () => { state.speciesCompareOpen = !state.speciesCompareOpen; render(); });
    const closeSpCmp = document.getElementById("id-btn-close-sp-compare");
    if (closeSpCmp) closeSpCmp.addEventListener("click", () => { state.speciesCompareOpen = false; render(); });
    const togSpDiff = document.getElementById("id-btn-toggle-sp-diff");
    if (togSpDiff) togSpDiff.addEventListener("click", () => { state.compareDiffOnly = !state.compareDiffOnly; render(); });
    const backBtn = document.getElementById("id-back-genera");
    if (backBtn) backBtn.addEventListener("click", () => { state.speciesGenusId = null; render(); });
    const backSideBtn = document.getElementById("id-back-genera-side");
    if (backSideBtn) backSideBtn.addEventListener("click", () => { state.speciesGenusId = null; render(); });
    root.querySelectorAll("[data-clear-sp-char]").forEach(btn => {
      btn.addEventListener("click", () => {
        delete state.speciesTraits[btn.dataset.clearSpChar];
        render();
      });
    });
    root.querySelectorAll("[data-clear-sp-meas]").forEach(btn => {
      btn.addEventListener("click", () => {
        delete state.speciesMeas[btn.dataset.clearSpMeas];
        render();
      });
    });
    const togSpMeas = document.getElementById("id-toggle-sp-meas");
    if (togSpMeas) togSpMeas.addEventListener("click", () => { state.speciesMeasExpanded = !state.speciesMeasExpanded; render(); });
    const spGeoOnly = document.getElementById("id-sp-geo-only");
    if (spGeoOnly) spGeoOnly.addEventListener("change", () => { state.speciesGeoOnly = spGeoOnly.checked; render(); });
    const clrSpTraits = document.getElementById("id-clear-sp-traits");
    if (clrSpTraits) clrSpTraits.addEventListener("click", () => { state.speciesTraits = {}; render(); });
    root.querySelectorAll("[data-soldier-morph]").forEach(btn => {
      btn.addEventListener("click", () => {
        state.soldierMorph = btn.dataset.soldierMorph;
        render();
      });
    });
    root.querySelectorAll("[data-sp-char][data-sp-state]").forEach(btn => {
      btn.addEventListener("click", () => {
        const cid = btn.dataset.spChar;
        const st = btn.dataset.spState;
        const next = toggleSelValue(state.speciesTraits[cid], st);
        if (!next.length) delete state.speciesTraits[cid];
        else state.speciesTraits[cid] = next.length === 1 ? next[0] : next;
        render();
      });
    });

    const spQ = document.getElementById("id-sp-query");
    if (spQ) {
      spQ.addEventListener("input", () => {
        state.speciesQuery = spQ.value;
        const pos = spQ.selectionStart;
        render();
        const nextEl = document.getElementById("id-sp-query");
        if (nextEl) { nextEl.focus(); nextEl.setSelectionRange(pos, pos); }
      });
    }
    root.querySelectorAll("[data-sp-meas]").forEach(inp => {
      inp.addEventListener("change", () => {
        const mk = inp.dataset.spMeas;
        if (inp.value === "") delete state.speciesMeas[mk];
        else state.speciesMeas[mk] = inp.value;
        render();
      });
    });
  }

  document.addEventListener("click", () => {
    if (state.openPopover) {
      state.openPopover = null;
      render();
    }
  });

  async function loadModule(modId) {
    if (MODULES_CACHE[modId]) {
      render();
      return;
    }
    const meta = (CORE.modules || []).find(m => m.id === modId) || CORE.modules[0];
    if (!meta) return;
    state.moduleId = meta.id;
    const res = await fetch(`${BASE}/${meta.file}`);
    MODULES_CACHE[meta.id] = await res.json();
    render();
    if (state.speciesGenusId) loadSpecies(state.speciesGenusId);
  }

  async function loadSpecies(genusId) {
    if (SPECIES_CACHE[genusId]) {
      render();
      return;
    }
    try {
      const res = await fetch(`${BASE}/data/id-species/${genusId}.json`);
      SPECIES_CACHE[genusId] = await res.json();
      render();
    } catch (_) {}
  }

  async function init() {
    parseHash();
    try {
      const res = await fetch(`${BASE}/data/id-core.json`);
      CORE = await res.json();
      await loadModule(state.moduleId);
    } catch (_) {
      root.innerHTML = `<div class="id-loading">${esc(T.loadErr)}</div>`;
    }
  }

  init();
})();
