const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const modulePath = path.resolve(__dirname, '../assets/contact.js');

test('contact client module exists and exports its acceptance contract', () => {
  assert.ok(require('node:fs').existsSync(modulePath), 'contact client must exist');
  const ui = require(modulePath);
  assert.equal(ui.accepted(202, {ok:true, reference:'email-123'}), true);
  assert.equal(ui.accepted(200, {ok:true, reference:'email-123'}), false);
  assert.equal(ui.accepted(202, {ok:true}), false);
  assert.equal(ui.accepted(502, {ok:true, reference:'email-123'}), false);
  assert.equal(ui.accepted(202, {ok:false, reference:'email-123'}), false);
});
