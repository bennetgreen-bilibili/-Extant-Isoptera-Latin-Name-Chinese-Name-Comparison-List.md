/* ===== 标本鉴定检索器 · assets/identify.js ===== */
(function () {
  "use strict";

  const root = document.getElementById("identify-app");
  if (!root) return;

  const BASE = (root.dataset.base || "").replace(/\/$/, "");
  const LANG = root.dataset.lang || "zh-CN";
  const LANGP = LANG === "en" ? "/en" : LANG === "es" ? "/es" : "";

  const UI = {
    "zh-CN": {
      tabMatrix: "多入口矩阵（属 → 种）",
      tabDkey: "交互式二叉检索表",
      moduleLabel: "起始类群模块",
      casteLabel: "标本品级",
      casteSoldier: "兵蚁（Soldier）",
      casteAlate: "有翅成虫（Alate）",
      casteBoth: "兵蚁 + 有翅成虫联合",
      realmLabel: "采集地 · 动物地理界",
      realmAny: "不限地理界",
      provinceLabel: "采集地 · 中国省级（可选）",
      provinceAny: "不限省份",
      geoModeLabel: "地理权重策略",
      geoSoft: "轻加权（默认，不排除新纪录）",
      geoPure: "纯形态（地理权重 = 0）",
      geoStrict: "仅限已知分布区",
      tolLabel: "形态容错上限",
      tol0: "严格（0 冲突）",
      tol1: "允许 ≤ 1 处冲突",
      tol2: "允许 ≤ 2 处冲突",
      btnReset: "重置条件",
      btnShare: "复制鉴定链接",
      copied: "已复制链接",
      charsTitle: "诊断性状",
      sortLayer: "分层（L1→L2）",
      sortGain: "区分度优先",
      layer1: "L1 · 科内大类初筛",
      layer2: "L2 · 属级精细诊断",
      highPower: "高区分",
      clear: "清除",
      inputPlaceholder: "输入实测值",
      matchedGenera: "候选属",
      strictMatch: "严格吻合",
      btnCompare: "并排对比",
      compareHint: "勾选 2–6 个属可并排对比差异",
      compareDiffOnly: "仅显示差异性状",
      compareAll: "显示全部性状",
      close: "关闭",
      geoIn: "本区已记录",
      geoNear: "邻近区 / 具扩散纪录",
      geoOut: "超出已知分布 · 留意新纪录",
      statusUnencoded: "形态未收录",
      diagMatch: "吻合",
      diagUnknown: "未收录",
      diagConflict: "冲突",
      btnSpecies: "种级核验（L3）",
      btnGenusPage: "属页",
      speciesCount: "种",
      speciesSearch: "按学名 / 中文名 / 分布 / 形态词过滤",
      speciesLoading: "正在加载该属物种与量度数据…",
      speciesShowing: "显示物种",
      speciesMeasTol: "量度容差 ±5%（区间命中）",
      dkeySelect: "选择检索表",
      dkeyReset: "从第 1 对重来",
      dkeyCouplet: "第 {n} 对",
      dkeyTrail: "已选路径",
      dkeyJumpBack: "退回此处",
      dkeyReached: "抵达分类单元",
      dkeyToMatrix: "在多入口矩阵中核验",
      dkeyKaloNote: "注：木白蚁科世界分属二叉表依据较早体系（未含 Longicaputermes、Roisinitermes 等新立属）；完整 23 属请配合多入口矩阵使用。",
      loadErr: "数据加载失败，请刷新重试。"
    },
    en: {
      tabMatrix: "Multi-access Matrix (Genus → Species)",
      tabDkey: "Interactive Dichotomous Keys",
      moduleLabel: "Starting Taxon Module",
      casteLabel: "Specimen Caste",
      casteSoldier: "Soldier",
      casteAlate: "Alate (Imago)",
      casteBoth: "Soldier + Alate combined",
      realmLabel: "Locality · Zoogeographic Realm",
      realmAny: "Any realm",
      provinceLabel: "Locality · China Province (opt.)",
      provinceAny: "Any province",
      geoModeLabel: "Geographic Weighting",
      geoSoft: "Soft prior (default, keeps new records)",
      geoPure: "Morphology only (geo weight = 0)",
      geoStrict: "Known range only",
      tolLabel: "Mismatch Tolerance",
      tol0: "Strict (0 conflicts)",
      tol1: "Allow ≤ 1 conflict",
      tol2: "Allow ≤ 2 conflicts",
      btnReset: "Reset",
      btnShare: "Copy link",
      copied: "Copied",
      charsTitle: "Diagnostic Characters",
      sortLayer: "By Layer (L1→L2)",
      sortGain: "Best Split First",
      layer1: "L1 · Macro-grouping",
      layer2: "L2 · Fine Generic Separation",
      highPower: "Top split",
      clear: "Clear",
      inputPlaceholder: "Measured value",
      matchedGenera: "Candidate genera",
      strictMatch: "Exact match",
      btnCompare: "Side-by-side Diff",
      compareHint: "Select 2–6 genera to compare differences",
      compareDiffOnly: "Differences only",
      compareAll: "All characters",
      close: "Close",
      geoIn: "Recorded in area",
      geoNear: "Adjacent / tramp dispersal",
      geoOut: "Outside known range · check new record",
      statusUnencoded: "Unencoded",
      diagMatch: "Match",
      diagUnknown: "Unrecorded",
      diagConflict: "Conflict",
      btnSpecies: "Species (L3)",
      btnGenusPage: "Genus page",
      speciesCount: "spp.",
      speciesSearch: "Filter by name, distribution, or morphology",
      speciesLoading: "Loading species & morphometrics…",
      speciesShowing: "Showing species",
      speciesMeasTol: "Morphometric tolerance ±5%",
      dkeySelect: "Select dichotomous key",
      dkeyReset: "Restart from couplet 1",
      dkeyCouplet: "Couplet {n}",
      dkeyTrail: "Decision path",
      dkeyJumpBack: "Back here",
      dkeyReached: "Reached taxon",
      dkeyToMatrix: "Verify in matrix",
      dkeyKaloNote: "Note: The world Kalotermitidae dichotomous key follows an older treatment (excluding newer genera such as Longicaputermes and Roisinitermes); use the matrix for all 23 extant genera.",
      loadErr: "Failed to load identification data."
    },
    es: {
      tabMatrix: "Matriz multiacceso (Género → Especie)",
      tabDkey: "Claves dicotómicas interactivas",
      moduleLabel: "Módulo taxonómico inicial",
      casteLabel: "Casta del espécimen",
      casteSoldier: "Soldado",
      casteAlate: "Alado (Imago)",
      casteBoth: "Soldado + Alado",
      realmLabel: "Localidad · Región zoogeográfica",
      realmAny: "Cualquier región",
      provinceLabel: "Localidad · Provincia de China (opc.)",
      provinceAny: "Cualquier provincia",
      geoModeLabel: "Ponderación geográfica",
      geoSoft: "Prior suave (no excluye nuevos registros)",
      geoPure: "Solo morfología (peso = 0)",
      geoStrict: "Solo distribución conocida",
      tolLabel: "Tolerancia a discrepancias",
      tol0: "Estricto (0 conflictos)",
      tol1: "Permitir ≤ 1 conflicto",
      tol2: "Permitir ≤ 2 conflictos",
      btnReset: "Reiniciar",
      btnShare: "Copiar enlace",
      copied: "Copiado",
      charsTitle: "Caracteres diagnósticos",
      sortLayer: "Por nivel (L1→L2)",
      sortGain: "Mayor separación",
      layer1: "L1 · Agrupación inicial",
      layer2: "L2 · Separación fina de géneros",
      highPower: "Clave",
      clear: "Limpiar",
      inputPlaceholder: "Valor medido",
      matchedGenera: "Géneros candidatos",
      strictMatch: "Coincidencia exacta",
      btnCompare: "Comparar",
      compareHint: "Seleccione 2–6 géneros para comparar",
      compareDiffOnly: "Solo diferencias",
      compareAll: "Todos los caracteres",
      close: "Cerrar",
      geoIn: "Registrado en el área",
      geoNear: "Adyacente / dispersión antrópica",
      geoOut: "Fuera del rango conocido · posible nuevo registro",
      statusUnencoded: "Sin codificar",
      diagMatch: "Coincide",
      diagUnknown: "Sin datos",
      diagConflict: "Conflicto",
      btnSpecies: "Especies (L3)",
      btnGenusPage: "Página del género",
      speciesCount: "spp.",
      speciesSearch: "Filtrar por nombre, distribución o morfología",
      speciesLoading: "Cargando especies y morfometría…",
      speciesShowing: "Especies mostradas",
      speciesMeasTol: "Tolerancia morfométrica ±5%",
      dkeySelect: "Seleccionar clave dicotómica",
      dkeyReset: "Reiniciar desde dilema 1",
      dkeyCouplet: "Dilema {n}",
      dkeyTrail: "Ruta seguida",
      dkeyJumpBack: "Volver aquí",
      dkeyReached: "Taxón alcanzado",
      dkeyToMatrix: "Verificar en matriz",
      dkeyKaloNote: "Nota: La clave dicotómica mundial de Kalotermitidae sigue un tratamiento previo (sin géneros recientes como Longicaputermes o Roisinitermes); use la matriz para los 23 géneros actuales.",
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

  const state = {
    tab: "matrix", // matrix | dkey
    moduleId: "kalotermitidae",
    caste: "soldier", // soldier | alate | both
    realm: "",
    province: "",
    geoMode: "soft", // soft | pure | strict
    tolerance: 0,
    charSort: "layer", // layer | gain
    selected: {}, // { charId: stateId | number }
    compareIds: [],
    compareOpen: false,
    compareDiffOnly: true,
    speciesGenusId: null,
    speciesQuery: "",
    speciesMeas: {}, // { measureKey: number }
    dkeyId: null,
    dkeyCouplet: 1,
    dkeyTrail: [],
    dkeyLeaf: null
  };

  let CORE = null;
  let MODULES_CACHE = {};
  let SPECIES_CACHE = {};

  function parseHash() {
    const h = (location.hash || "").replace(/^#/, "");
    if (!h) return;
    const p = new URLSearchParams(h);
    if (p.get("tab") === "dkey" || p.get("tab") === "matrix") state.tab = p.get("tab");
    if (p.get("mod")) state.moduleId = p.get("mod");
    if (["soldier", "alate", "both"].includes(p.get("caste"))) state.caste = p.get("caste");
    if (p.get("realm")) state.realm = p.get("realm");
    if (p.get("prov")) state.province = p.get("prov");
    if (["soft", "pure", "strict"].includes(p.get("geo"))) state.geoMode = p.get("geo");
    if (p.get("tol") !== null && ["0", "1", "2"].includes(p.get("tol"))) state.tolerance = Number(p.get("tol"));
    if (p.get("dkey")) state.dkeyId = p.get("dkey");
    const sel = p.get("sel");
    if (sel) {
      try {
        state.selected = JSON.parse(sel);
      } catch (_) {}
    }
  }

  function writeHash() {
    const p = new URLSearchParams();
    p.set("tab", state.tab);
    p.set("mod", state.moduleId);
    p.set("caste", state.caste);
    if (state.realm) p.set("realm", state.realm);
    if (state.province) p.set("prov", state.province);
    if (state.geoMode !== "soft") p.set("geo", state.geoMode);
    if (state.tolerance !== 0) p.set("tol", String(state.tolerance));
    if (state.dkeyId && state.tab === "dkey") p.set("dkey", state.dkeyId);
    if (Object.keys(state.selected).length) p.set("sel", JSON.stringify(state.selected));
    const next = "#" + p.toString();
    if (location.hash !== next) {
      history.replaceState(null, "", next);
    }
  }

  function evalGeo(genus) {
    if (!state.realm && !state.province) {
      return { status: "none", score: 0 };
    }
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
      const pRealm = pInfo && pInfo.realm;
      if (pRealm && realms.includes(pRealm)) return { status: "near", score: 0.06 };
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

  function testTrait(charDef, genusVal, selectedVal) {
    if (genusVal === undefined || genusVal === null) return "unknown";
    if (charDef.type === "numeric") {
      const v = Number(selectedVal);
      if (Number.isNaN(v)) return "unknown";
      const tol = charDef.tolerance || 0;
      const [lo, hi] = genusVal;
      return (v >= lo - tol && v <= hi + tol) ? "match" : "conflict";
    }
    return Array.isArray(genusVal) && genusVal.includes(selectedVal) ? "match" : "conflict";
  }

  function evaluateGenera(mod) {
    const charById = {};
    mod.characters.forEach(c => { charById[c.id] = c; });
    const activeSel = Object.entries(state.selected).filter(([cid, val]) => {
      const c = charById[cid];
      if (!c) return false;
      if (state.caste !== "both" && c.caste !== state.caste) return false;
      return val !== "" && val !== null && val !== undefined;
    });

    const evaluated = [];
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

      const geoScore = state.geoMode === "soft" ? geo.score : 0;
      evaluated.push({
        genus: g,
        matched,
        unknowns,
        conflicts,
        geo,
        geoScore
      });
    }

    evaluated.sort((a, b) => {
      if (a.conflicts.length !== b.conflicts.length) return a.conflicts.length - b.conflicts.length;
      if (b.matched !== a.matched) return b.matched - a.matched;
      if (b.geoScore !== a.geoScore) return b.geoScore - a.geoScore;
      if (a.unknowns !== b.unknowns) return a.unknowns - b.unknowns;
      return a.genus.latin.localeCompare(b.genus.latin);
    });
    return evaluated;
  }

  // 计算对当前严格吻合候选集的信息增益（香农熵）
  function computeGain(charDef, strictGenera) {
    if (strictGenera.length <= 1) return 0;
    if (charDef.type === "numeric") {
      const vals = strictGenera
        .map(x => (x.genus.traits || {})[charDef.id])
        .filter(Boolean);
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
      for (const st of arr) {
        counts[st] = (counts[st] || 0) + 1;
      }
    }
    if (known < 2) return 0;
    const vals = Object.values(counts);
    if (vals.length <= 1) return 0;
    // 若所有已知属都有同一个状态，则无区分度
    if (vals.some(v => v === known) && vals.length === 1) return 0;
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

  function renderTopbar(mod) {
    const realms = (CORE.geo && CORE.geo.realms) || [];
    const provs = (CORE.geo && CORE.geo.china_provinces) || [];
    const modOpts = CORE.modules.map(m =>
      `<option value="${esc(m.id)}"${m.id === state.moduleId ? " selected" : ""}>${esc(tr(m.title))} (${m.encoded_count}/${m.genera_count})</option>`
    ).join("");

    return `
      <section class="id-topbar">
        <div class="id-mode-row">
          <div class="id-tabs" role="tablist">
            <button type="button" class="id-tab${state.tab === "matrix" ? " is-active" : ""}" data-tab="matrix">${esc(T.tabMatrix)}</button>
            <button type="button" class="id-tab${state.tab === "dkey" ? " is-active" : ""}" data-tab="dkey">${esc(T.tabDkey)}</button>
          </div>
          <div class="id-actions">
            <button type="button" class="id-btn" id="id-btn-reset">${esc(T.btnReset)}</button>
            <button type="button" class="id-btn" id="id-btn-share">${esc(T.btnShare)}</button>
          </div>
        </div>
        ${state.tab === "matrix" ? `
        <div class="id-controls-grid">
          <div class="id-field">
            <label for="id-sel-module">${esc(T.moduleLabel)}</label>
            <select id="id-sel-module">${modOpts}</select>
          </div>
          <div class="id-field">
            <label for="id-sel-caste">${esc(T.casteLabel)}</label>
            <select id="id-sel-caste">
              <option value="soldier"${state.caste === "soldier" ? " selected" : ""}>${esc(T.casteSoldier)}</option>
              <option value="alate"${state.caste === "alate" ? " selected" : ""}>${esc(T.casteAlate)}</option>
              <option value="both"${state.caste === "both" ? " selected" : ""}>${esc(T.casteBoth)}</option>
            </select>
          </div>
          <div class="id-field">
            <label for="id-sel-realm">${esc(T.realmLabel)}</label>
            <select id="id-sel-realm">
              <option value="">${esc(T.realmAny)}</option>
              ${realms.map(r => `<option value="${esc(r.id)}"${state.realm === r.id ? " selected" : ""}>${esc(tr(r))}</option>`).join("")}
            </select>
          </div>
          <div class="id-field">
            <label for="id-sel-prov">${esc(T.provinceLabel)}</label>
            <select id="id-sel-prov">
              <option value="">${esc(T.provinceAny)}</option>
              ${provs.map(p => `<option value="${esc(p.id)}"${state.province === p.id ? " selected" : ""}>${esc(tr(p))}</option>`).join("")}
            </select>
          </div>
          <div class="id-field">
            <label for="id-sel-geomode">${esc(T.geoModeLabel)}</label>
            <select id="id-sel-geomode">
              <option value="soft"${state.geoMode === "soft" ? " selected" : ""}>${esc(T.geoSoft)}</option>
              <option value="pure"${state.geoMode === "pure" ? " selected" : ""}>${esc(T.geoPure)}</option>
              <option value="strict"${state.geoMode === "strict" ? " selected" : ""}>${esc(T.geoStrict)}</option>
            </select>
          </div>
          <div class="id-field">
            <label for="id-sel-tol">${esc(T.tolLabel)}</label>
            <select id="id-sel-tol">
              <option value="0"${state.tolerance === 0 ? " selected" : ""}>${esc(T.tol0)}</option>
              <option value="1"${state.tolerance === 1 ? " selected" : ""}>${esc(T.tol1)}</option>
              <option value="2"${state.tolerance === 2 ? " selected" : ""}>${esc(T.tol2)}</option>
            </select>
          </div>
        </div>` : ""}
      </section>
    `;
  }

  function renderCharCard(c, strictGenera, gain) {
    const curVal = state.selected[c.id];
    const isSel = curVal !== undefined && curVal !== "";
    const lowPower = !isSel && strictGenera.length > 1 && gain < 0.05;

    let bodyHtml = "";
    if (c.type === "numeric") {
      bodyHtml = `
        <div class="id-num-row">
          <input type="number" data-num-char="${esc(c.id)}" min="${c.min ?? ""}" max="${c.max ?? ""}" step="${c.step ?? "any"}" value="${isSel ? esc(curVal) : ""}" placeholder="${esc(T.inputPlaceholder)}">
          <span class="id-badge">${esc(tr(c.unit))}</span>
          ${isSel ? `<button type="button" class="id-clear-mini" data-clear-char="${esc(c.id)}">${esc(T.clear)}</button>` : ""}
        </div>`;
    } else {
      bodyHtml = `<div class="id-states">` + (c.states || []).map(st => {
        const active = curVal === st.id;
        // 计算在当前严格吻合集中，若选该状态将保留多少属（含未收录）
        let cnt = 0;
        for (const item of strictGenera) {
          const r = testTrait(c, (item.genus.traits || {})[c.id], st.id);
          if (r === "match") cnt++;
        }
        return `
          <button type="button" class="id-state-btn${active ? " is-active" : ""}" data-char="${esc(c.id)}" data-state="${esc(st.id)}">
            <span>${esc(tr(st))}</span>
            <span class="id-state-count">${cnt}</span>
          </button>`;
      }).join("") + `</div>`;
    }

    return `
      <div class="id-char-card${isSel ? " is-selected" : ""}${lowPower ? " is-low-power" : ""}">
        <div class="id-char-head">
          <span class="id-char-name">${esc(tr(c.label))}</span>
          <span class="id-char-meta">
            ${gain >= 0.7 && !isSel ? `<span class="id-badge id-badge-accent">${esc(T.highPower)}</span>` : ""}
            <span class="id-badge">${esc(c.layer || "L2")}</span>
          </span>
        </div>
        ${c.help ? `<p class="id-char-help">${esc(tr(c.help))}</p>` : ""}
        ${bodyHtml}
      </div>`;
  }

  function renderMatrixView(mod) {
    const evaluated = evaluateGenera(mod);
    const strictGenera = evaluated.filter(e => e.conflicts.length === 0);

    const visibleChars = mod.characters.filter(c => state.caste === "both" || c.caste === state.caste);
    const gains = {};
    visibleChars.forEach(c => { gains[c.id] = computeGain(c, strictGenera); });

    let charsHtml = "";
    if (state.charSort === "gain") {
      const sorted = [...visibleChars].sort((a, b) => {
        const sa = state.selected[a.id] !== undefined ? 1 : 0;
        const sb = state.selected[b.id] !== undefined ? 1 : 0;
        if (sa !== sb) return sb - sa;
        return (gains[b.id] || 0) - (gains[a.id] || 0);
      });
      charsHtml = sorted.map(c => renderCharCard(c, strictGenera, gains[c.id])).join("");
    } else {
      const l1 = visibleChars.filter(c => c.layer === "L1");
      const l2 = visibleChars.filter(c => c.layer !== "L1");
      if (l1.length) {
        charsHtml += `<div class="id-layer-title">${esc(T.layer1)}</div>` +
          l1.map(c => renderCharCard(c, strictGenera, gains[c.id])).join("");
      }
      if (l2.length) {
        charsHtml += `<div class="id-layer-title">${esc(T.layer2)}</div>` +
          l2.map(c => renderCharCard(c, strictGenera, gains[c.id])).join("");
      }
    }

    // 已选条件 chips
    const charById = {};
    mod.characters.forEach(c => { charById[c.id] = c; });
    const chipsHtml = Object.entries(state.selected)
      .filter(([cid, val]) => charById[cid] && val !== "" && val !== undefined)
      .map(([cid, val]) => {
        const c = charById[cid];
        const vText = c.type === "numeric" ? `${val} ${tr(c.unit)}` : formatTraitValue(c, [val]);
        return `<span class="id-chip">${esc(tr(c.label))}: ${esc(vText)} <button type="button" data-clear-char="${esc(cid)}" aria-label="${esc(T.clear)}">×</button></span>`;
      }).join("");

    // 候选卡片
    const cardsHtml = evaluated.map(item => {
      const g = item.genus;
      const checked = state.compareIds.includes(g.id);
      let geoBadge = "";
      if (item.geo.status === "in") geoBadge = `<span class="id-badge id-badge-accent">${esc(T.geoIn)}</span>`;
      else if (item.geo.status === "near") geoBadge = `<span class="id-badge id-badge-warn">${esc(T.geoNear)}</span>`;
      else if (item.geo.status === "out") geoBadge = `<span class="id-badge id-badge-danger">${esc(T.geoOut)}</span>`;

      const conflictHtml = item.conflicts.length ? `
        <ul class="id-conflict-list">
          ${item.conflicts.map(cf =>
            `<li>${esc(tr(cf.charDef.label))}: ${esc(formatTraitValue(cf.charDef, cf.recorded))}</li>`
          ).join("")}
        </ul>` : "";

      const noteText = tr(g.notes) || tr(g.summary);
      return `
        <article class="id-taxon-card${item.conflicts.length ? " has-conflict" : ""}">
          <div class="id-taxon-head">
            <h3 class="id-taxon-title">
              <a href="${esc(BASE + LANGP)}/genus/${esc(g.id)}/"><span class="id-taxon-latin">${esc(g.latin)}</span></a>
              <span class="id-taxon-zh">${esc(g.zh)}</span>
            </h3>
            <label class="id-compare-check">
              <input type="checkbox" data-compare="${esc(g.id)}"${checked ? " checked" : ""}> ${esc(T.btnCompare)}
            </label>
          </div>
          <div class="id-diag-row">
            <span class="id-badge">${g.species_count} ${esc(T.speciesCount)}</span>
            ${g.status === "unencoded" ? `<span class="id-badge id-badge-warn">${esc(T.statusUnencoded)}</span>` : ""}
            ${item.matched > 0 ? `<span class="id-badge id-badge-accent">✓ ${esc(T.diagMatch)} ${item.matched}</span>` : ""}
            ${item.unknowns > 0 ? `<span class="id-badge">? ${esc(T.diagUnknown)} ${item.unknowns}</span>` : ""}
            ${item.conflicts.length > 0 ? `<span class="id-badge id-badge-danger">✗ ${esc(T.diagConflict)} ${item.conflicts.length}</span>` : ""}
            ${geoBadge}
          </div>
          ${noteText ? `<p class="id-taxon-note">${esc(noteText)}</p>` : ""}
          ${conflictHtml}
          <div class="id-taxon-foot">
            <button type="button" class="id-btn" data-open-species="${esc(g.id)}">${esc(T.btnSpecies)} (${g.species_count})</button>
            <a class="id-btn" href="${esc(BASE + LANGP)}/genus/${esc(g.id)}/">${esc(T.btnGenusPage)} →</a>
          </div>
        </article>`;
    }).join("");

    const diffHtml = state.compareOpen && state.compareIds.length >= 2 ? renderCompareWorkbench(mod) : "";
    const spHtml = state.speciesGenusId ? renderSpeciesWorkbench(state.speciesGenusId) : "";

    return `
      <div class="id-workspace">
        <aside class="id-chars-panel">
          <div class="id-panel-head">
            <h2>${esc(T.charsTitle)}</h2>
            <div class="id-sort-pills">
              <button type="button" class="id-pill${state.charSort === "layer" ? " is-active" : ""}" data-char-sort="layer">${esc(T.sortLayer)}</button>
              <button type="button" class="id-pill${state.charSort === "gain" ? " is-active" : ""}" data-char-sort="gain">${esc(T.sortGain)}</button>
            </div>
          </div>
          ${charsHtml}
        </aside>
        <section class="id-results-panel">
          <div class="id-status-bar">
            <div>
              <strong>${esc(T.matchedGenera)}: ${evaluated.length} / ${mod.genera_count}</strong>
              <span class="id-badge id-badge-accent">${esc(T.strictMatch)}: ${strictGenera.length}</span>
            </div>
            <div>
              <button type="button" class="id-btn${state.compareIds.length >= 2 ? " id-btn-primary" : ""}" id="id-btn-open-compare"${state.compareIds.length < 2 ? " disabled" : ""}>
                ${esc(T.btnCompare)} (${state.compareIds.length})
              </button>
            </div>
          </div>
          ${chipsHtml ? `<div class="id-selected-chips">${chipsHtml}</div>` : ""}
          ${diffHtml}
          ${spHtml}
          <div class="id-cards">${cardsHtml}</div>
        </section>
      </div>`;
  }

  function renderCompareWorkbench(mod) {
    const gMap = {};
    mod.genera.forEach(g => { gMap[g.id] = g; });
    const cols = state.compareIds.map(id => gMap[id]).filter(Boolean);
    if (cols.length < 2) return "";

    const chars = mod.characters.filter(c => state.caste === "both" || c.caste === state.caste);
    const rows = chars.map(c => {
      const vals = cols.map(g => formatTraitValue(c, (g.traits || {})[c.id]));
      const nonEmpty = vals.filter(v => v !== "—");
      const isDiff = new Set(nonEmpty).size > 1;
      return { c, vals, isDiff };
    }).filter(r => !state.compareDiffOnly || r.isDiff);

    return `
      <section class="id-workbench">
        <div class="id-workbench-head">
          <h3>${esc(T.btnCompare)} (${cols.map(g => g.latin).join(" vs ")})</h3>
          <div class="id-actions">
            <button type="button" class="id-btn" id="id-btn-toggle-diff">${esc(state.compareDiffOnly ? T.compareAll : T.compareDiffOnly)}</button>
            <button type="button" class="id-btn" id="id-btn-close-compare">${esc(T.close)}</button>
          </div>
        </div>
        <div class="id-diff-wrap">
          <table class="id-diff-table">
            <thead>
              <tr>
                <th>${esc(T.charsTitle)}</th>
                ${cols.map(g => `<th><i>${esc(g.latin)}</i><br><small>${esc(g.zh)}</small></th>`).join("")}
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

  function renderSpeciesWorkbench(genusId) {
    const bundle = SPECIES_CACHE[genusId];
    if (!bundle) {
      return `
        <section class="id-workbench">
          <div class="id-workbench-head">
            <h3>${esc(T.btnSpecies)}: ${esc(genusId)}</h3>
            <button type="button" class="id-btn" id="id-btn-close-species">${esc(T.close)}</button>
          </div>
          <p>${esc(T.speciesLoading)}</p>
        </section>`;
    }

    const activeCaste = state.caste === "alate" ? "alate" : "soldier";
    // 收集该属在该品级下实际存在的常见测量项
    const measCounts = {};
    for (const sp of bundle.species) {
      const m = (sp.measurements || {})[activeCaste] || {};
      for (const k of Object.keys(m)) {
        measCounts[k] = (measCounts[k] || 0) + 1;
      }
    }
    const topMeasKeys = Object.entries(measCounts)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 6)
      .map(x => x[0]);

    const q = (state.speciesQuery || "").trim().toLowerCase();
    const filtered = bundle.species.filter(sp => {
      if (q) {
        const hay = [sp.latin, sp.zh, sp.dist_zh, sp.dist_en, sp.type_locality,
          (sp.snippets || {}).soldier, (sp.snippets || {}).alate, (sp.snippets || {}).diagnosis
        ].join(" ").toLowerCase();
        if (!hay.includes(q)) return false;
      }
      // 数值量度容差 ±5% 过滤（缺该量度数据的物种保留，不误杀）
      for (const [mk, rawVal] of Object.entries(state.speciesMeas)) {
        if (rawVal === "" || rawVal === undefined) continue;
        const v = Number(rawVal);
        if (Number.isNaN(v)) continue;
        const rng = ((sp.measurements || {})[activeCaste] || {})[mk];
        if (!rng) continue;
        const tol = Math.max(0.05 * rng[1], 0.05);
        if (v < rng[0] - tol || v > rng[1] + tol) return false;
      }
      return true;
    });

    const termMap = CORE.measure_terms || {};
    const measInputs = topMeasKeys.map(k => {
      const tm = termMap[k] || {};
      const label = (LANG === "en" ? tm.en : LANG === "es" ? tm.es : tm.zh) || k;
      const unit = tm.kind === "mm" ? "mm" : "";
      const val = state.speciesMeas[k] ?? "";
      return `
        <div class="id-field">
          <label>${esc(label)} ${unit ? `(${unit})` : ""}</label>
          <input type="number" step="0.01" data-sp-meas="${esc(k)}" value="${esc(val)}" placeholder="${esc(T.inputPlaceholder)}">
        </div>`;
    }).join("");

    return `
      <section class="id-workbench">
        <div class="id-workbench-head">
          <h3><i>${esc(bundle.latin)}</i> ${esc(bundle.zh)} — ${esc(T.speciesShowing)} ${filtered.length} / ${bundle.species_count}</h3>
          <button type="button" class="id-btn" id="id-btn-close-species">${esc(T.close)}</button>
        </div>
        <div class="id-sp-filters">
          <div class="id-field" style="grid-column: 1 / -1;">
            <label>${esc(T.speciesSearch)}</label>
            <input type="search" id="id-sp-query" value="${esc(state.speciesQuery)}" placeholder="${esc(T.speciesSearch)}">
          </div>
          ${measInputs}
        </div>
        ${topMeasKeys.length ? `<p class="id-char-help">${esc(T.speciesMeasTol)}</p>` : ""}
        <div class="id-sp-list">
          ${filtered.slice(0, 80).map(sp => {
            const m = (sp.measurements || {})[activeCaste] || {};
            const mSummary = topMeasKeys.filter(k => m[k]).slice(0, 4).map(k => {
              const tm = termMap[k] || {};
              const lbl = (LANG === "en" ? tm.en : LANG === "es" ? tm.es : tm.zh) || k;
              return `${lbl}: ${m[k][0]}–${m[k][1]}`;
            }).join(" · ");
            const snip = (sp.snippets || {})[activeCaste] || (sp.snippets || {}).diagnosis || "";
            const dist = LANG === "zh-CN" ? (sp.dist_zh || sp.dist_en) : (sp.dist_en || sp.dist_zh);
            return `
              <div class="id-sp-card">
                <a href="${esc(BASE + LANGP)}/species/${esc(sp.slug)}/"><i>${esc(sp.latin)}</i> ${esc(sp.zh)}</a>
                ${dist ? `<div class="id-char-help" style="margin:0;">${esc(dist.slice(0, 120))}</div>` : ""}
                ${mSummary ? `<div class="id-sp-meas">${esc(mSummary)}</div>` : ""}
                ${snip ? `<div class="id-taxon-note">${esc(snip.slice(0, 160))}</div>` : ""}
              </div>`;
          }).join("")}
        </div>
      </section>`;
  }

  function renderDkeyView() {
    const keys = CORE.dichotomous_keys || [];
    if (!state.dkeyId && keys.length) {
      const kalo = keys.find(k => k.scope === "kalotermitidae") || keys[0];
      state.dkeyId = kalo.id;
    }
    const activeKey = keys.find(k => k.id === state.dkeyId) || keys[0];
    if (!activeKey) return "";

    const coupletMap = {};
    (activeKey.couplets || []).forEach(c => { coupletMap[c.n] = c; });
    const cur = coupletMap[state.dkeyCouplet];

    const selectorHtml = keys.map(k =>
      `<button type="button" class="id-btn${k.id === activeKey.id ? " id-btn-primary" : ""}" data-select-dkey="${esc(k.id)}">${esc(k.title)}（${esc(k.caste)}）</button>`
    ).join("");

    const trailHtml = state.dkeyTrail.length ? `
      <div class="id-dkey-trail">
        <strong>${esc(T.dkeyTrail)}</strong>
        ${state.dkeyTrail.map((step, i) => `
          <div class="id-dkey-step">
            <span>${i + 1}. [${esc(T.dkeyCouplet.replace("{n}", step.n))}] ${esc(step.text)}</span>
            <button type="button" class="id-clear-mini" data-dkey-back="${i}">${esc(T.dkeyJumpBack)}</button>
          </div>`).join("")}
      </div>` : "";

    let bodyHtml = "";
    if (state.dkeyLeaf) {
      const lf = state.dkeyLeaf;
      bodyHtml = `
        <div class="id-dkey-leaf">
          <strong>${esc(T.dkeyReached)}</strong>
          <div><i>${esc(lf.latin)}</i> ${esc(lf.zh || "")}</div>
          <div class="id-actions">
            ${lf.url ? `<a class="id-btn id-btn-primary" href="${esc(BASE + LANGP + lf.url)}">${esc(lf.latin)} →</a>` : ""}
            <button type="button" class="id-btn" id="id-dkey-to-matrix">${esc(T.dkeyToMatrix)}</button>
            <button type="button" class="id-btn" id="id-dkey-restart">${esc(T.dkeyReset)}</button>
          </div>
        </div>`;
    } else if (cur) {
      bodyHtml = `
        <div><strong>${esc(T.dkeyCouplet.replace("{n}", cur.n))}</strong></div>
        <div class="id-dkey-leads">
          ${(cur.leads || []).map((ld, idx) => `
            <button type="button" class="id-dkey-lead" data-dkey-lead="${idx}">
              <span>${esc(ld.t)}</span>
              <span class="id-badge">${ld.leaf ? `→ ${esc(ld.leaf.latin)} ${esc(ld.leaf.zh || "")}` : `→ ${esc(T.dkeyCouplet.replace("{n}", ld.to))}`}</span>
            </button>`).join("")}
        </div>`;
    }

    return `
      <section class="id-dkey-panel">
        <div>
          <label class="id-layer-title" style="display:block;margin-top:0;">${esc(T.dkeySelect)}</label>
          <div class="id-dkey-selector">${selectorHtml}</div>
        </div>
        ${activeKey.scope === "kalotermitidae" ? `<div class="id-dkey-notice">${esc(T.dkeyKaloNote)}</div>` : ""}
        ${trailHtml}
        ${bodyHtml}
      </section>`;
  }

  function render() {
    const mod = MODULES_CACHE[state.moduleId];
    if (!CORE || !mod) return;
    writeHash();
    root.innerHTML = renderTopbar(mod) + (state.tab === "matrix" ? renderMatrixView(mod) : renderDkeyView());
    bindEvents(mod);
  }

  function bindEvents(mod) {
    root.querySelectorAll("[data-tab]").forEach(btn => {
      btn.addEventListener("click", () => {
        state.tab = btn.dataset.tab;
        render();
      });
    });

    const resetBtn = document.getElementById("id-btn-reset");
    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        state.selected = {};
        state.compareIds = [];
        state.compareOpen = false;
        state.speciesGenusId = null;
        state.dkeyCouplet = 1;
        state.dkeyTrail = [];
        state.dkeyLeaf = null;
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
            setTimeout(() => { shareBtn.textContent = T.btnShare; }, 1600);
          }).catch(() => {});
        }
      });
    }

    const bindSel = (id, fn) => {
      const el = document.getElementById(id);
      if (el) el.addEventListener("change", () => { fn(el.value); render(); });
    };
    bindSel("id-sel-module", v => { state.moduleId = v; state.selected = {}; loadModule(v); });
    bindSel("id-sel-caste", v => { state.caste = v; });
    bindSel("id-sel-realm", v => { state.realm = v; state.province = ""; });
    bindSel("id-sel-prov", v => { state.province = v; if (v) state.realm = ""; });
    bindSel("id-sel-geomode", v => { state.geoMode = v; });
    bindSel("id-sel-tol", v => { state.tolerance = Number(v); });

    root.querySelectorAll("[data-char-sort]").forEach(btn => {
      btn.addEventListener("click", () => {
        state.charSort = btn.dataset.charSort;
        render();
      });
    });

    root.querySelectorAll("[data-char][data-state]").forEach(btn => {
      btn.addEventListener("click", () => {
        const cid = btn.dataset.char;
        const st = btn.dataset.state;
        if (state.selected[cid] === st) delete state.selected[cid];
        else state.selected[cid] = st;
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
        render();
        loadSpecies(gid);
      });
    });

    const closeSp = document.getElementById("id-btn-close-species");
    if (closeSp) closeSp.addEventListener("click", () => { state.speciesGenusId = null; render(); });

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

    // 二叉检索表事件
    root.querySelectorAll("[data-select-dkey]").forEach(btn => {
      btn.addEventListener("click", () => {
        state.dkeyId = btn.dataset.selectDkey;
        state.dkeyCouplet = 1;
        state.dkeyTrail = [];
        state.dkeyLeaf = null;
        render();
      });
    });

    root.querySelectorAll("[data-dkey-lead]").forEach(btn => {
      btn.addEventListener("click", () => {
        const activeKey = (CORE.dichotomous_keys || []).find(k => k.id === state.dkeyId);
        if (!activeKey) return;
        const cur = (activeKey.couplets || []).find(c => c.n === state.dkeyCouplet);
        if (!cur) return;
        const ld = cur.leads[Number(btn.dataset.dkeyLead)];
        if (!ld) return;
        state.dkeyTrail.push({ n: cur.n, text: ld.t });
        if (ld.leaf) {
          state.dkeyLeaf = ld.leaf;
        } else if (ld.to) {
          state.dkeyCouplet = ld.to;
        }
        render();
      });
    });

    root.querySelectorAll("[data-dkey-back]").forEach(btn => {
      btn.addEventListener("click", () => {
        const idx = Number(btn.dataset.dkeyBack);
        const step = state.dkeyTrail[idx];
        state.dkeyTrail = state.dkeyTrail.slice(0, idx);
        state.dkeyCouplet = step ? step.n : 1;
        state.dkeyLeaf = null;
        render();
      });
    });

    const dkeyRestart = document.getElementById("id-dkey-restart");
    if (dkeyRestart) {
      dkeyRestart.addEventListener("click", () => {
        state.dkeyCouplet = 1;
        state.dkeyTrail = [];
        state.dkeyLeaf = null;
        render();
      });
    }

    const dkeyToMat = document.getElementById("id-dkey-to-matrix");
    if (dkeyToMat) {
      dkeyToMat.addEventListener("click", () => {
        state.tab = "matrix";
        render();
      });
    }
  }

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
    } catch (e) {
      root.innerHTML = `<div class="id-loading">${esc(T.loadErr)}</div>`;
    }
  }

  init();
})();
