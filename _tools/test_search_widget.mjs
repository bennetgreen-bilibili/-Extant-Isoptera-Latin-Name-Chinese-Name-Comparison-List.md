// Run with node _tools/test_search_widget.mjs from the repository root.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const source = readFileSync('assets/search-widget.js', 'utf8');
const flush = () => new Promise(resolve => setImmediate(resolve));
const hit = { results: [{ data: () => ({ url: '/old', meta: { title: 'Old' } }) }] };

function widget(load) {
  const nodes = {};
  const window = { location: {} };
  let pending;
  function element(id) {
    return nodes[id] ??= {
      innerHTML: '',
      value: '',
      addEventListener(type, callback) { this[type] = callback; },
      querySelector() {
        const href = this.innerHTML.match(/<a href="([^"]+)"/);
        return href && { getAttribute: () => href[1] };
      }
    };
  }
  vm.runInNewContext(source, {
    document: {
      currentScript: { getAttribute: key => key === 'data-text-error' ? 'Unavailable' : null },
      getElementById: element, addEventListener() {},
      body: { classList: { remove() {} } }
    },
    window,
    Function: function () { return load; },
    setTimeout(callback) { pending = callback; },
    clearTimeout() { pending = null; }
  });
  const input = element('search-overlay-input');
  return {
    results: element('search-overlay-results'),
    type(value) { input.value = value; input.input(); },
    async tick() { const callback = pending; pending = null; callback?.(); await flush(); },
    close() { element('search-overlay-close').click(); },
    enter(isComposing = false) {
      input.keydown({ key: 'Enter', isComposing, preventDefault() {} });
      return window.location.href;
    }
  };
}

for (const action of ['clear', 'replace', 'close']) {
  let resolve;
  const w = widget(async () => ({ search: () => new Promise(done => { resolve = done; }) }));
  w.type('old');
  await w.tick();
  if (action === 'close') w.close();
  else w.type(action === 'clear' ? '' : 'new');
  resolve(hit);
  await flush();
  assert.doesNotMatch(w.results.innerHTML, /old/, action);
  if (action !== 'replace') assert.equal(w.results.innerHTML, '');
}

let calls = 0;
const w = widget(async () => ({ search() { calls++; return hit; } }));
w.type('old');
w.close();
await w.tick();
assert.equal(calls, 0);
const active = widget(async () => ({ search: async () => hit }));
active.type('old');
await active.tick();
assert.equal(active.enter(true), undefined);
assert.equal(active.enter(), '/old');
active.type('new');
assert.equal(active.enter(), '/search/?q=new');

for (const failure of ['import', 'init']) {
  const urls = [];
  const retry = widget(async url => {
    urls.push(url);
    if (urls.length === 1) {
      if (failure === 'import') throw Error('offline');
      return { init() { throw Error('offline'); }, search() {} };
    }
    return { search: async () => ({ results: [] }) };
  });
  retry.type('one');
  await retry.tick();
  assert.match(retry.results.innerHTML, /Unavailable/);
  retry.type('two');
  await retry.tick();
  assert.equal(urls.length, 2);
  assert.notEqual(urls[0], urls[1]);
  assert.match(retry.results.innerHTML, /No matching results/);
}
console.log('Search widget regression checks passed');
