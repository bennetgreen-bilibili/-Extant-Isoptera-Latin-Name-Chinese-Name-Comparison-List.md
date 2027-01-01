(function(){
  var BASE = "https://termite-extant-isoptera.org";
  var input = document.getElementById('search-input');
  var results = document.getElementById('search-results');
  if (!input || !results) return;
  var data = null, loading = false, waiting = false, timer;
  var script = document.currentScript;
  function attr(name, fallback){ return (script && script.getAttribute(name)) || fallback; }
  var LIST = input.getAttribute('data-list-url') || (BASE + '/list/');
  var LANG = input.getAttribute('data-lang') || 'zh';
  var RANK = { '支系':'Clade','科':'Family','亚科':'Subfamily','属':'Genus','种':'Species','亚种':'Subspecies' };
  var RANK_ES = { '支系':'Clado','科':'Familia','亚科':'Subfamilia','属':'Género','种':'Especie','亚种':'Subespecie' };
  var TEXT = {
    zh: { syn:'次异名', pinyin:'拼音', trad:'繁体', empty:'无匹配结果', hint:'在全文搜索中查找' },
    en: { syn:'junior synonym', pinyin:'pinyin', trad:'traditional', empty:'No matches', hint:'Search the whole site' },
    es: { syn:'sinónimo junior', pinyin:'pinyin', trad:'tradicional', empty:'Sin resultados', hint:'Buscar en todo el sitio' }
  };
  var T = TEXT[LANG] || TEXT.zh;
  var LANG_PREFIX = (LANG === 'en' ? '/en' : LANG === 'es' ? '/es' : '');
  var SEARCH_PAGE = attr('data-search-page', BASE + LANG_PREFIX + '/search/');
  var loadingText = attr('data-text-loading', '…');
  var errorText = attr('data-text-error', 'Search unavailable. Please try again.');
  var fullSearch = attr('data-text-all', T.hint);

  function rank(r){ return (LANG==='en') ? (RANK[r]||r) : (LANG==='es' ? (RANK_ES[r]||r) : r); }
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function norm(s){ return String(s==null?'':s).toLowerCase(); }
  function compact(s){ return String(s||'').replace(/[^a-z0-9]/g, ''); }

  // Only the current, still-open query should be resumed after a slow request.
  function indexReady(rows){
    loading = false;
    data = rows;
    if (!waiting) return;
    waiting = false;
    clearTimeout(timer);
    if (data) search();
    else status(errorText, input.value.trim());
  }

  function loadIndex(){
    if (loading || data) return;
    loading = true;
    fetch(BASE + '/search-index.json').then(function(r){
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function(arr){
      if (!Array.isArray(arr) || !arr.length || arr.some(function(e){ return !e || typeof e !== 'object'; })){
        throw new Error('Invalid search index');
      }
      return arr;
    }).then(indexReady, function(){
      indexReady(null); // Allow another attempt on input or focus.
    });
  }

  function hint(via){
    if (!via) return '';
    var label = via === 'syn' ? T.syn : via === 'pinyin' ? T.pinyin : via === 'trad' ? T.trad : '';
    return label ? ' <span class="syn-hint">· ' + esc(label) + '</span>' : '';
  }

  function status(message, query){
    var link = query ? ' · <a href="' + esc(SEARCH_PAGE + '#q=' + encodeURIComponent(query)) +
      '">' + esc(fullSearch) + '</a>' : '';
    results.innerHTML = '<li class="search-empty">' + esc(message) + link + '</li>';
    results.style.display = 'block';
  }

  function render(list, query){
    if (!list.length){
      status(T.empty, query);
      return;
    }
    var html = '';
    for (var i=0;i<list.length;i++){
      var r = list[i], e = r.e;
      var href = (e.p && (e.r === '种' || e.r === '亚种')) ? (BASE + LANG_PREFIX + '/species/' + encodeURIComponent(e.p) + '/')
        : (e.u ? BASE + LANG_PREFIX + e.u : (LIST + '#' + e.h));
      html += '<li><a href="'+href+'"><span class="rank">'+esc(rank(e.r))+'</span>'+esc(e.z)+' <span class="latin">'+esc(e.l)+'</span>'+(e.f ? ' <span class="fam">· '+esc(e.f)+'</span>' : '')+hint(r.via)+'</a></li>';
    }
    results.innerHTML = html;
    results.style.display = 'block';
  }

  function search(){
    clearTimeout(timer);
    var raw = input.value.trim();
    if (!raw){ dismiss(); return; }
    if (!data){
      waiting = true;
      status(loadingText);
      loadIndex();
      return;
    }
    var qn = norm(raw);
    var qc = compact(qn);
    var asciiQuery = /^[a-z0-9][a-z0-9\s.\-'’]*$/.test(qn);
    var scored = [];
    for (var i=0;i<data.length;i++){
      var e = data[i];
      var l = norm(e.l), z = norm(e.z), s = norm(e.s || ''), zt = norm(e.zt || '');
      var li = l.indexOf(qn), zi = z.indexOf(qn), si = s.indexOf(qn), ti = zt.indexOf(qn);
      var score = -1, via = null;
      if (li >= 0 || zi >= 0 || si >= 0 || ti >= 0){
        if (l === qn || z === qn || zt === qn || s === qn) score = 0;
        else if (li === 0 || zi === 0 || ti === 0) score = 1;
        else score = 2;
        if (li < 0 && zi < 0 && ti < 0) via = 'syn';
        else if (ti >= 0 && li < 0 && zi < 0) via = 'trad';
      } else if (asciiQuery && qc.length >= 2){
        var py = e.py || '', pi = e.pi || '';
        if (py && (py === qc || pi === qc)) { score = 3; via = 'pinyin'; }
        else if (py && py.indexOf(qc) >= 0) { score = 4; via = 'pinyin'; }
        else if (pi && qc.length >= 3 && pi.indexOf(qc) === 0) { score = 5; via = 'pinyin'; }
      }
      if (score < 0) continue;
      scored.push({ score: score, len: (l.length + z.length), e: e, via: via });
    }
    scored.sort(function(a,b){ return a.score-b.score || a.len-b.len; });
    render(scored.slice(0, 60), raw);
  }

  function dismiss(){
    clearTimeout(timer);
    waiting = false;
    results.style.display = 'none';
    results.innerHTML = '';
  }

  input.addEventListener('input', function(){
    clearTimeout(timer);
    if (!input.value.trim()) dismiss();
    else if (loading) search();
    else timer = setTimeout(search, 140);
  });
  input.addEventListener('focus', search);
  document.addEventListener('click', function(ev){ if (!ev.target.closest('.search-wrap')) dismiss(); });
  input.addEventListener('keydown', function(ev){ if (ev.key === 'Escape') dismiss(); });
  loadIndex();
})();
