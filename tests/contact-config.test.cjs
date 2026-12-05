const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const target = path.resolve(__dirname, '../api/contact-config.js');
test('public contact configuration is disabled by default and never exposes secrets', () => {
  assert.ok(fs.existsSync(target), 'public config endpoint must exist');
  const {makeHandler} = require(target);
  function run(env) {
    const response = {headers:{},setHeader(k,v){this.headers[k]=v;},status(n){this.statusCode=n;return this;},json(v){this.body=v;return this;}};
    makeHandler(env)({method:'GET'},response);
    return response;
  }
  assert.deepEqual(run({}).body, {available:false});
  const configured = {CONTACT_FORM_ENABLED:'true',TURNSTILE_SITE_KEY:'public-key',TURNSTILE_SECRET_KEY:'secret-key',RESEND_API_KEY:'email-secret'};
  const response=run(configured);
  assert.deepEqual(response.body, {available:true,siteKey:'public-key'});
  assert.equal(JSON.stringify(response.body).includes('secret'),false);
  assert.equal(response.headers['Cache-Control'],'no-store');
  assert.deepEqual(run({...configured,CONTACT_FORM_ENABLED:'false'}).body,{available:false});
});
