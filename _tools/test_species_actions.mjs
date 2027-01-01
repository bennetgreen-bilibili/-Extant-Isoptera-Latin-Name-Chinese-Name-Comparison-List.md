// Run with node _tools/test_species_actions.mjs. No real clipboard or mail client.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const site = readFileSync(new URL('../assets/site.js', import.meta.url), 'utf8');
const layout = readFileSync(new URL('../_layouts/species.html', import.meta.url), 'utf8');
const target = layout.match(/data-cite-target="([^"]+)"/)[1];
assert.match(layout, /assign species_url = site\.base_url \| append: page\.url/);
assert.match(layout, /assign correction_subject = .*append: page\.latin \| url_encode/);
assert.match(layout, /assign correction_taxon = page\.latin .*url_encode/);
assert.match(layout, /href="mailto:[^"]+\?subject={{ correction_subject }}&amp;body={{ correction_taxon }}%0D%0A{{ species_url \| url_encode }}/);

// Substitute only the date spans in the real templates. This checks line breaks
// in exported records as well as the position of the access date.
const fields = [];
const texts = new Map();
function button(parentNode, attrs = {}) {
  return {
    parentNode, textContent: 'Copy', hidden: true, classList: { toggle() {}, remove() {} },
    getAttribute: key => key === 'data-copied-label' ? 'Copied' : attrs[key],
    addEventListener(event, listener) { this[event] = listener; }
  };
}
const blocks = Array.from(layout.matchAll(/<pre class="cite-text"([^>]*)>([\s\S]*?)<\/pre>/g), ([, attrs, body]) => {
  const [before, format, after] = body.split(/<span data-cite-date="([^"]+)"><\/span>/);
  const field = { getAttribute: key => key === 'data-cite-date' ? format : null };
  fields.push(field);
  const pre = { get textContent() { return before + field.textContent + after; } };
  if (attrs.includes('id="' + target + '"')) texts.set(target, pre);
  const block = { querySelector: key => ({ '.cite-text': pre, '.cite-copy': block.btn })[key] };
  block.btn = button(block);
  return block;
});
const input = { focus() {}, select() { this.selected = true; } };
const manual = { hidden: true, querySelector: key => key === 'textarea' ? input : null };
const shortcut = button({ querySelector: key => key === '.cite-manual' ? manual : null }, { 'data-cite-target': target });
const document = {
  body: { classList: { contains: () => false }, appendChild() {}, removeChild() {} },
  addEventListener() {},
  querySelectorAll: key => ({ '.cite-block': blocks, '[data-cite-date]': fields })[key] || [],
  querySelector: key => key === '[data-cite-target]' ? shortcut : null,
  getElementById: id => texts.get(id),
  createElement: () => ({ setAttribute() {}, style: {}, select() {} }),
  execCommand: () => false
};
class LocalDate {
  getFullYear() { return 2027; }
  getMonth() { return 0; }
  getDate() { return 2; }
  toISOString() { return '2027-01-01T18:00:00.000Z'; }
}
const copied = [];
const navigator = { clipboard: { writeText: async text => copied.push(text) } };
let reset;
runInNewContext(site, {
  document, navigator, Date: LocalDate, window: { addEventListener() {} },
  setTimeout: fn => { reset = fn; }, clearTimeout() {}
});
assert.equal(shortcut.hidden, false);
for (const block of blocks) await block.btn.click();
await shortcut.click();
assert.equal(copied.length, 4);
assert.match(copied[0], /\[2027-01-02\]\. {{ species_url }}/);
assert.match(copied[1], /howpublished[^\n]+,\n\s*urldate\s*=\s*{2027-01-02},\r?\n\s*note/);
assert.match(copied[2], /UR  - {{ species_url }}\nY2  - 2027\/01\/02\r?\nDO  -/);
assert.equal(copied[3], copied[0]);
assert.equal(shortcut.textContent, 'Copied');
reset();
assert.equal(shortcut.textContent, 'Copy');

// Both denied permission and a failed legacy copy must show a manual fallback.
for (const api of [{ writeText: async () => { throw Error('denied'); } }, null]) {
  navigator.clipboard = api;
  manual.hidden = true;
  input.selected = false;
  await shortcut.click();
  assert.equal(shortcut.textContent, 'Copy');
  assert.equal(manual.hidden, false);
  assert.equal(input.selected, true);
  assert.equal(input.value, copied[0]);
}
console.log('Species actions OK: email, local access dates, all citation formats and copy fallback');
