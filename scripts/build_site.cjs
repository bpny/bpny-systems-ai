'use strict';
// Static output allowlist: never expose backend code, credentials or project docs.
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const output = path.join(root, 'public');
if (path.dirname(output) !== root || path.basename(output) !== 'public') throw new Error('Unexpected build path');
fs.rmSync(output, {recursive:true,force:true});
fs.mkdirSync(output);
const files = ['index.html', 'styles.css', 'robots.txt', 'sitemap.xml', 'assets', 'services', 'privacy', 'case-studies'];
for (const file of files) fs.cpSync(path.join(root,file),path.join(output,file),{recursive:true});
console.log('Built public website from', files.length, 'allowed paths');
