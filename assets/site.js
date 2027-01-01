(function () {
  var TOC_TITLES = { zh: '目录', en: 'Contents', es: 'Índice' };
  var TOC_TOGGLE_LABELS = { zh: '展开/收起', en: 'Expand/collapse', es: 'Expandir/contraer' };

  function pageLang() {
    var lang = (document.documentElement.getAttribute('lang') || '').toLowerCase();
    if (lang.indexOf('en') === 0) return 'en';
    if (lang.indexOf('es') === 0) return 'es';
    return 'zh';
  }

  function ensureHeadingId(heading) {
    if (heading.id) return heading.id;
    var text = (heading.textContent || '').replace(/\s+/g, ' ').trim().toLowerCase();
    var id = text.replace(/[^0-9a-z\u00c0-\uffff\-]+/g, '-').replace(/^-+|-+$/g, '');
    if (!id) id = 'section';
    var base = id, n = 2;
    while (document.getElementById(id)) { id = base + '-' + n; n++; }
    heading.id = id;
    return id;
  }

  function buildTocTree(headings) {
    var root = document.createElement('ul');
    var stack = [{ level: 1, ul: root }];
    for (var i = 0; i < headings.length; i++) {
      var heading = headings[i];
      var level = parseInt(heading.tagName.charAt(1), 10);
      while (stack.length > 1 && stack[stack.length - 1].level >= level) stack.pop();
      var top = stack[stack.length - 1];
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + ensureHeadingId(heading);
      a.textContent = (heading.textContent || '').replace(/\s+/g, ' ').trim();
      var sub = document.createElement('ul');
      li.appendChild(a);
      li.appendChild(sub);
      top.ul.appendChild(li);
      stack.push({ level: level, ul: sub });
    }
    var empty = root.querySelectorAll('ul');
    for (var k = empty.length - 1; k >= 0; k--) {
      if (!empty[k].children.length) empty[k].parentNode.removeChild(empty[k]);
    }
    return root;
  }

  var tocAside = null;

  function syncTocTop() {
    if (!tocAside) return;
    if (window.matchMedia && window.matchMedia('(max-width:1080px)').matches) {
      tocAside.style.top = '';
      tocAside.style.maxHeight = '';
      return;
    }
    var nav = document.querySelector('.site-nav');
    var bottom = nav ? nav.getBoundingClientRect().bottom : 0;
    var top = Math.max(0, Math.round(bottom)) + 16;
    tocAside.style.top = top + 'px';
    tocAside.style.maxHeight = 'calc(100vh - ' + (top + 16) + 'px)';
  }

  function setupToc() {
    if (!document.body.classList.contains('is-list-page')) return;
    var content = document.querySelector('.content');
    if (!content) return;
    var lang = pageLang();
    var source = document.getElementById('toc');
    var title = TOC_TITLES[lang];
    var tree = null;
    if (source) {
      var titleNode = source.querySelector('.toc-title');
      if (titleNode && titleNode.textContent.replace(/\s+/g, ' ').trim()) {
        title = titleNode.textContent.replace(/\s+/g, ' ').trim();
      }
      var list = source.querySelector('ul');
      if (list && list.children.length) tree = list.cloneNode(true);
    }
    if (!tree) {
      var headings = content.querySelectorAll('h2, h3, h4, h5, h6');
      if (headings.length < 3) return;
      tree = buildTocTree(headings);
    }
    var aside = document.createElement('aside');
    aside.className = 'toc-side';
    aside.setAttribute('aria-label', title);
    aside.setAttribute('data-pagefind-ignore', '');
    var h = document.createElement('div');
    h.className = 'toc-heading';
    h.textContent = title;
    aside.appendChild(h);
    aside.appendChild(tree);
    enhanceToc(tree, lang);
    var wrap = content.parentNode;
    wrap.classList.add('has-toc');
    wrap.insertBefore(aside, content);
    if (source && source.parentNode) source.parentNode.removeChild(source);
    tocAside = aside;
    setupTocCollapse(aside);
    syncTocTop();
    var pending = false;
    function onShift() {
      if (pending) return;
      pending = true;
      window.requestAnimationFrame(function () { pending = false; syncTocTop(); });
    }
    window.addEventListener('scroll', onShift, { passive: true });
    window.addEventListener('resize', onShift);
  }

  function enhanceToc(tree, lang) {
    var items = tree.querySelectorAll('li');
    for (var i = 0; i < items.length; i++) {
      var li = items[i];
      var childUl = null, childA = null;
      for (var j = 0; j < li.children.length; j++) {
        var c = li.children[j];
        if (c.tagName === 'UL' && !childUl) childUl = c;
        else if (c.tagName === 'A' && !childA) childA = c;
      }
      if (!childA) continue;
      var kind = li.getAttribute('data-kind');
      var collapsed = !!childUl && (kind === 'family' || kind === 'subfamily');
      if (collapsed) li.classList.add('collapsed');
      var row = document.createElement('div');
      row.className = 'toc-row';
      if (childUl) {
        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'toc-toggle';
        btn.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
        btn.setAttribute('aria-label', TOC_TOGGLE_LABELS[lang] || TOC_TOGGLE_LABELS.zh);
        btn.textContent = collapsed ? '▸' : '▾';
        btn.addEventListener('click', (function (li, btn) {
          return function (ev) {
            ev.preventDefault();
            ev.stopPropagation();
            var isCollapsed = li.classList.toggle('collapsed');
            btn.setAttribute('aria-expanded', isCollapsed ? 'false' : 'true');
            btn.textContent = isCollapsed ? '▸' : '▾';
          };
        })(li, btn));
        row.appendChild(btn);
      } else {
        var sp = document.createElement('span');
        sp.className = 'toc-spacer';
        sp.setAttribute('aria-hidden', 'true');
        row.appendChild(sp);
      }
      li.insertBefore(row, childA);
      row.appendChild(childA);
    }
  }

  function setupTocCollapse(aside) {
    var head = aside.querySelector('.toc-heading');
    if (!head) return;
    var mq = window.matchMedia ? window.matchMedia('(max-width:720px)') : null;
    var userToggled = false;
    function setCollapsed(collapsed) {
      aside.classList.toggle('is-collapsed', collapsed);
      head.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
    }
    function sync() {
      var narrow = !!(mq && mq.matches);
      head.classList.toggle('is-toggleable', narrow);
      if (!narrow) {
        setCollapsed(false);
        head.removeAttribute('role');
        head.removeAttribute('tabindex');
        return;
      }
      head.setAttribute('role', 'button');
      head.setAttribute('tabindex', '0');
      setCollapsed(userToggled ? aside.classList.contains('is-collapsed') : true);
    }
    function toggle() {
      if (!mq || !mq.matches) return;
      userToggled = true;
      setCollapsed(!aside.classList.contains('is-collapsed'));
    }
    head.addEventListener('click', toggle);
    head.addEventListener('keydown', function (ev) {
      if (ev.key === 'Enter' || ev.key === ' ' || ev.key === 'Spacebar') {
        ev.preventDefault();
        toggle();
      }
    });
    sync();
    if (mq && mq.addEventListener) mq.addEventListener('change', sync);
    else if (mq && mq.addListener) mq.addListener(sync);
  }

  function wrapTables() {
    var tables = document.querySelectorAll('.content table');
    for (var i = 0; i < tables.length; i++) {
      var t = tables[i];
      var parent = t.parentNode;
      if (!parent || parent.nodeType !== 1) continue;
      if (parent.classList.contains('table-wrap')) continue;
      if (parent.classList.contains('ni-table-wrap')) continue;
      var box = document.createElement('div');
      box.className = 'table-wrap';
      parent.insertBefore(box, t);
      box.appendChild(t);
    }
    var wraps = document.querySelectorAll('.table-wrap');
    if (!wraps.length) return;
    for (var k = 0; k < wraps.length; k++) {
      wraps[k].addEventListener('scroll', syncTableHints, { passive: true });
    }
    window.addEventListener('resize', syncTableHints);
    syncTableHints();
  }

  function syncTableHints() {
    var wraps = document.querySelectorAll('.table-wrap');
    for (var i = 0; i < wraps.length; i++) {
      var w = wraps[i];
      var more = w.scrollWidth - w.clientWidth - w.scrollLeft > 2;
      if (w.classList.contains('is-scrollable') !== more) w.classList.toggle('is-scrollable', more);
    }
  }

  function italicizeTaxa() {
    if (!document.body.classList.contains('is-list-page')) return;
    var content = document.querySelector('.content');
    if (!content) return;
    var ps = content.querySelectorAll('p');
    var re = /^(\*?)([A-Z][a-z]+(?:\s[a-z][a-z\-]+)?)(\s[\u4e00-\u9fff])/;
    for (var i = 0; i < ps.length; i++) {
      var p = ps[i];
      if (p.querySelector('a')) continue;
      var t = p.textContent;
      var m = t.match(re);
      if (!m) continue;
      p.classList.add('taxa-item');
      var node = p.firstChild;
      while (node && node.nodeType !== 3) node = node.nextSibling;
      if (!node) continue;
      var full = node.textContent;
      var idx = m[1].length + m[2].length;
      node.textContent = full.slice(idx);
      if (m[1] === '*') {
        var star = document.createElement('span');
        star.className = 'type-mark';
        star.textContent = '*';
        p.insertBefore(star, node);
      }
      var em = document.createElement('i');
      em.className = 'latin';
      em.textContent = m[2];
      p.insertBefore(em, node);
    }
  }

  function setupBackTop() {
    var btn = document.getElementById('back-top');
    if (!btn) return;
    btn.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
    window.addEventListener('scroll', function () {
      var on = window.scrollY > 400;
      btn.style.opacity = on ? '1' : '0';
      btn.style.pointerEvents = on ? 'auto' : 'none';
    });
  }

  function copyText(text, done) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
        return;
      }
    } catch (e) { done(false); return; }
    var previous = document.activeElement;
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    document.body.appendChild(ta);
    var copied = false;
    try { ta.select(); copied = document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
    if (previous && previous.focus) previous.focus();
    done(copied);
  }

  function setCitationDates() {
    var fields = document.querySelectorAll('[data-cite-date]');
    if (!fields.length) return;
    // Access dates follow the reader's calendar, not the build date or UTC.
    var now = new Date();
    var date = now.getFullYear() + '-' + ('0' + (now.getMonth() + 1)).slice(-2) + '-' + ('0' + now.getDate()).slice(-2);
    var formats = {
      gbt: ' [' + date + ']',
      bibtex: '\n  urldate      = {' + date + '},',
      ris: '\nY2  - ' + date.replace(/-/g, '/')
    };
    for (var i = 0; i < fields.length; i++) {
      fields[i].textContent = formats[fields[i].getAttribute('data-cite-date')];
    }
  }

  function bindCitation(btn, pre) {
    if (!btn || !pre) return;
    var label = btn.getAttribute('data-label') || btn.textContent;
    var copied = btn.getAttribute('data-copied-label') || label;
    var manual = btn.parentNode.querySelector('.cite-manual');
    var timer;
    btn.hidden = false;
    btn.addEventListener('click', function () {
      copyText(pre.textContent, function (ok) {
        clearTimeout(timer);
        btn.classList.toggle('is-copied', ok);
        btn.textContent = ok ? copied : label;
        if (manual) manual.hidden = ok;
        if (!ok) {
          if (manual) {
            var input = manual.querySelector('textarea');
            input.value = pre.textContent;
            input.focus();
            input.select();
          } else {
            window.getSelection().selectAllChildren(pre);
          }
          return;
        }
        timer = setTimeout(function () { btn.textContent = label; btn.classList.remove('is-copied'); }, 1600);
      });
    });
  }

  function setupCitations() {
    setCitationDates();
    var blocks = document.querySelectorAll('.cite-block');
    for (var i = 0; i < blocks.length; i++) {
      bindCitation(blocks[i].querySelector('.cite-copy'), blocks[i].querySelector('.cite-text'));
    }
    var shortcut = document.querySelector('[data-cite-target]');
    if (shortcut) bindCitation(shortcut, document.getElementById(shortcut.getAttribute('data-cite-target')));
  }

  var THEME_KEY = 'theme';
  var THEME_COLORS = { light: '#1f4d38', dark: '#111915' };
  var themeBtn = null;

  function themeNow() {
    var t = document.documentElement.getAttribute('data-theme');
    if (t === 'light' || t === 'dark') return t;
    return (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
  }

  function savedTheme() {
    try {
      var v = localStorage.getItem(THEME_KEY);
      return (v === 'light' || v === 'dark') ? v : null;
    } catch (e) { return null; }
  }

  function syncThemeButton() {
    if (!themeBtn) return;
    var label = themeBtn.getAttribute(themeNow() === 'dark' ? 'data-to-light' : 'data-to-dark') || themeBtn.getAttribute('aria-label');
    themeBtn.setAttribute('aria-label', label);
    themeBtn.setAttribute('title', label);
    var meta = document.getElementById('theme-color-meta');
    if (meta) meta.setAttribute('content', THEME_COLORS[themeNow()]);
  }

  function applyTheme(t) {
    document.documentElement.setAttribute('data-theme', t);
    syncThemeButton();
  }

  function setupTheme() {
    themeBtn = document.getElementById('theme-toggle');
    if (!themeBtn) return;
    syncThemeButton();
    themeBtn.addEventListener('click', function () {
      var next = themeNow() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(THEME_KEY, next); } catch (e) {}
      applyTheme(next);
    });
    var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
    if (mq) {
      var onSystem = function (ev) { if (!savedTheme()) applyTheme(ev.matches ? 'dark' : 'light'); };
      if (mq.addEventListener) mq.addEventListener('change', onSystem);
      else if (mq.addListener) mq.addListener(onSystem);
    }
    window.addEventListener('storage', function (ev) {
      if (ev.key === THEME_KEY && (ev.newValue === 'light' || ev.newValue === 'dark')) applyTheme(ev.newValue);
    });
  }

  var NAV_SCROLL_LABELS = {
    zh: { prev: '向左滚动导航', next: '向右滚动导航' },
    en: { prev: 'Scroll navigation left', next: 'Scroll navigation right' },
    es: { prev: 'Desplazar la navegación a la izquierda', next: 'Desplazar la navegación a la derecha' }
  };

  function setupNavScrollHint() {
    var links = document.querySelector('.nav-links');
    if (!links) return;
    var wrap = links.parentNode;
    if (!wrap) return;
    var labels = NAV_SCROLL_LABELS[pageLang()] || NAV_SCROLL_LABELS.zh;

    function makeBtn(cls, label) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'nav-scroll ' + cls;
      btn.setAttribute('aria-label', label);
      btn.setAttribute('title', label);
      var glyph = document.createElement('span');
      glyph.setAttribute('aria-hidden', 'true');
      btn.appendChild(glyph);
      wrap.appendChild(btn);
      return btn;
    }
    var btnPrev = makeBtn('nav-scroll-prev', labels.prev);
    var btnNext = makeBtn('nav-scroll-next', labels.next);

    function setShown(btn, shown) {
      if (shown === btn.classList.contains('is-shown')) return;
      if (shown) btn.classList.add('is-shown'); else btn.classList.remove('is-shown');
    }

    function maxScroll() { return links.scrollWidth - links.clientWidth; }
    var nudged = false;

    function nudge() {
      btnNext.classList.add('is-nudging');
      btnNext.addEventListener('animationend', function () {
        btnNext.classList.remove('is-nudging');
      }, { once: true });
    }

    function update() {
      var max = maxScroll();
      var x = links.scrollLeft;
      var overflow = max > 4;
      setShown(btnPrev, overflow && x > 2);
      setShown(btnNext, overflow && x < max - 2);
      if (overflow) wrap.classList.add('nav-scrollable'); else wrap.classList.remove('nav-scrollable');
      if (!nudged && btnNext.classList.contains('is-shown')) { nudged = true; nudge(); }
    }

    function step(dir) {
      var delta = dir * Math.max(120, Math.round(links.clientWidth * 0.7));
      if (links.scrollTo) links.scrollTo({ left: links.scrollLeft + delta, behavior: 'smooth' });
      else links.scrollLeft += delta;
    }

    btnPrev.addEventListener('click', function () { step(-1); });
    btnNext.addEventListener('click', function () { step(1); });
    links.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);

    var searchBtn = document.getElementById('nav-search-btn');
    function syncGutter() {
      var w = searchBtn ? searchBtn.getBoundingClientRect().width : 0;
      wrap.style.setProperty('--nav-search-w', Math.round(w) + 'px');
    }
    syncGutter();
    window.addEventListener('resize', syncGutter);

    if (window.ResizeObserver) {
      try { new ResizeObserver(update).observe(links); } catch (e) {}
    }
    update();
  }

  function openCiteDetailsForPrint() {
    var details = document.querySelectorAll('details.species-cite');
    for (var i = 0; i < details.length; i++) details[i].open = true;
  }

  function setupParamLinks() {
    document.addEventListener('click', function (ev) {
      if (ev.defaultPrevented || ev.button !== 0 || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
      var el = ev.target;
      while (el && el.nodeType !== 1) el = el.parentNode;
      var link = el && el.closest ? el.closest('a[data-qparam]') : null;
      if (!link) return;
      var param = link.getAttribute('data-qparam');
      var value = link.getAttribute('data-qvalue') || '';
      var extra = link.getAttribute('data-qextra') || '';
      var href = link.getAttribute('href') || '';
      if (!param || !value || !href) return;
      var sep = href.indexOf('?') === -1 ? '?' : '&';
      ev.preventDefault();
      window.location.href = href + sep + param + '=' + value + (extra ? '&' + extra : '');
    });
  }

  function ready(fn) { if (document.readyState !== 'loading') fn(); else document.addEventListener('DOMContentLoaded', fn); }
  ready(function () {
    setupToc(); italicizeTaxa(); wrapTables(); setupBackTop(); setupCitations(); setupTheme(); setupNavScrollHint(); setupParamLinks();
    window.addEventListener('beforeprint', openCiteDetailsForPrint);
  });
})();
