(function () {
  'use strict';

  var box = document.querySelector('.photo-search');
  if (!box) return;

  var input = box.querySelector('.photo-search-input');
  var clearBtn = box.querySelector('.photo-search-clear');
  var status = box.querySelector('.photo-search-status');
  var empty = box.querySelector('.photo-search-empty');
  var countEl = box.querySelector('.photo-search-count');
  if (!input) return;

  var pageEl = box.closest ? (box.closest('.photo-page') || document) : document;
  var cards = Array.prototype.slice.call(pageEl.querySelectorAll('.gallery-card'));
  if (!cards.length) return;

  if (countEl) {
    countEl.textContent = cards.length + ' 张 / ' + cards.length + ' photos / ' + cards.length + ' fotos';
    countEl.hidden = false;
  }
  var groups = Array.prototype.slice.call(pageEl.querySelectorAll('.species-gallery'));
  var total = cards.length;
  var searchPage = box.getAttribute('data-search-page') || '/search/';

  function fold(s) {
    s = String(s == null ? '' : s).toLowerCase();
    if (s.normalize) s = s.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    return s;
  }

  function compact(s) { return s.replace(/[^a-z0-9\u3400-\u9fff]+/g, ''); }

  for (var i = 0; i < cards.length; i++) {
    var card = cards[i];
    var hay = fold(card.getAttribute('data-label')) + ' ' + fold(card.getAttribute('data-credit'));
    card.__psHay = hay;
    card.__psHayCompact = compact(hay);
    card.__psLabel = card.getAttribute('data-label') || '';
  }

  for (var j = 0; j < groups.length; j++) {
    var badge = groups[j].querySelector('.gallery-count');
    if (!badge) continue;
    groups[j].__psBadge = badge;
    groups[j].__psBadgeText = badge.textContent;
  }

  function matchTokens(card, tokens) {
    var hay = card.__psHay;
    var chay = card.__psHayCompact;
    for (var i = 0; i < tokens.length; i++) {
      var t = tokens[i];
      if (hay.indexOf(t) !== -1) continue;
      var c = compact(t);
      if (c.length >= 3 && chay.indexOf(c) !== -1) continue;
      return false;
    }
    return true;
  }

  function syncUrl(q) {
    if (!window.history || !window.history.replaceState) return;
    var params = null;
    try { params = new URLSearchParams(window.location.search); } catch (e) { params = null; }
    if (!params) return;
    if (q) params.set('q', q); else params.delete('q');
    var query = params.toString();
    window.history.replaceState(null, '',
      window.location.pathname + (query ? '?' + query : '') + window.location.hash);
  }

  function apply(raw) {
    var q = String(raw == null ? '' : raw).trim();
    var tokens = fold(q).split(/\s+/).filter(function (t) { return t.length > 0; });
    var active = tokens.length > 0;
    var shown = 0;
    var species = Object.create(null);
    var speciesCount = 0;

    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      var hit = !active || matchTokens(card, tokens);
      card.hidden = !hit;
      if (!hit) continue;
      shown++;
      if (card.__psLabel && !species[card.__psLabel]) {
        species[card.__psLabel] = 1;
        speciesCount++;
      }
    }

    for (var j = 0; j < groups.length; j++) {
      var group = groups[j];
      var visible = group.querySelectorAll('.gallery-card:not([hidden])').length;
      group.hidden = active && visible === 0;
      if (group.__psBadge) {
        var groupTotal = group.querySelectorAll('.gallery-card').length;
        group.__psBadge.textContent = active
          ? (visible + ' / ' + groupTotal + ' 张 / photos / fotos')
          : group.__psBadgeText;
      }
    }

    if (status) {
      status.hidden = !active;
      status.textContent = !active ? ''
        : shown === 0 ? '没有匹配的照片（共 ' + total + ' 张）· No matching photos (' + total + ' in total) · No hay fotos coincidentes (' + total + ' en total)'
        : '匹配 ' + shown + ' / ' + total + ' 张 · ' + shown + ' / ' + total + ' photos · ' + shown + ' / ' + total + ' fotos' + (speciesCount > 1 ? ' · ' + speciesCount + ' 种 · ' + speciesCount + ' species · ' + speciesCount + ' especies' : '');
    }
    if (empty) {
      empty.hidden = !(active && shown === 0);
      var link = empty.querySelector('a');
      if (link) link.href = searchPage + (q ? '?q=' + encodeURIComponent(q) : '');
    }
    if (clearBtn) clearBtn.hidden = !active;
    box.classList.toggle('is-filtering', active);
    syncUrl(q);
  }

  var timer = null;
  function schedule() {
    clearTimeout(timer);
    var value = input.value;
    timer = setTimeout(function () { apply(value); }, 140);
  }

  input.addEventListener('input', schedule);
  input.addEventListener('search', schedule);
  input.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && input.value) {
      ev.preventDefault();
      input.value = '';
      apply('');
    }
  });

  if (clearBtn) {
    clearBtn.addEventListener('click', function () {
      input.value = '';
      apply('');
      input.focus();
    });
  }

  var initial = '';
  try { initial = new URLSearchParams(window.location.search).get('q') || ''; } catch (e) { initial = ''; }
  if (initial) {
    input.value = initial;
    apply(initial);
  }
})();
