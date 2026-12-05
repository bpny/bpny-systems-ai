const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const root=path.resolve(__dirname,'..');
test('build copies only public website files, not backend or project data',()=>{
  const script=path.join(root,'scripts/build_site.cjs');
  assert.ok(fs.existsSync(script), 'static build script exists');
  execFileSync(process.execPath,[script]);
  for (const file of ['index.html','assets/contact.js','styles.css','robots.txt','sitemap.xml','privacy/index.html','services/fractional-it-consulting/index.html','case-studies/index.html','case-studies/saas-consolidation/index.html','case-studies/access-automation/index.html','case-studies/ai-documentation/index.html','assets/case-studies.css']) assert.ok(fs.existsSync(path.join(root,'public',file)),file);
  for (const privatePath of ['lib','api','scripts','tests','docs','.git','.claude','README.md']) assert.equal(fs.existsSync(path.join(root,'public',privatePath)),false,privatePath);
});
