'use strict';
// LOCAL QA ONLY: synthetic acceptance is not an actual provider or email delivery.
const http=require('node:http');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'../public');
let mode='disabled', requests=[];
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.png':'image/png','.xml':'application/xml','.txt':'text/plain'};
http.createServer(async(req,res)=>{
  const url=new URL(req.url,'http://127.0.0.1:4318');
  if(url.pathname==='/__qa/mode') {mode=url.searchParams.get('value')||'disabled';res.end('LOCAL QA MODE: '+mode);return;}
  if(url.pathname==='/__qa/requests') {res.setHeader('Content-Type','application/json');res.end(JSON.stringify(requests));return;}
  if(url.pathname==='/api/contact-config/') {res.setHeader('Content-Type','application/json');res.end(JSON.stringify(mode==='disabled'?{available:false}:{available:true,siteKey:'qa-local-only'}));return;}
  if(url.pathname==='/__qa/turnstile.js') {res.setHeader('Content-Type','text/javascript');res.end('window.turnstile={render:function(el,opts){window.qaChallenge=opts;setTimeout(function(){opts.callback("qa-test-token")},0);return 0;},reset:function(){setTimeout(function(){window.qaChallenge.callback("qa-retry-token")},0);}};window.bpnyContactReady();');return;}
  if(url.pathname==='/api/contact/' && req.method==='POST') {
    let body='';for await(const chunk of req) body+=chunk;
    requests.push(JSON.parse(body));
    res.setHeader('Content-Type','application/json');
    res.statusCode=mode==='accepted'?202:502;
    res.end(JSON.stringify(mode==='accepted'?{ok:true,reference:'LOCAL-QA-NOT-AN-EMAIL'}:{ok:false,code:'delivery_unavailable'}));return;
  }
  let relative=decodeURIComponent(url.pathname).replace(/^\/+/, '');
  if(!relative||relative.endsWith('/'))relative+='index.html';
  const target=path.resolve(root,relative);
  if(!target.startsWith(root+path.sep)){res.statusCode=403;res.end();return;}
  try {
    let data=fs.readFileSync(target);
    if(relative==='assets/contact.js')data=Buffer.from(data.toString().replace('https://challenges.cloudflare.com/turnstile/v0/api.js?onload=bpnyContactReady&render=explicit','/__qa/turnstile.js'));
    res.setHeader('Content-Type',types[path.extname(target)]||'application/octet-stream');res.end(data);
  } catch {res.statusCode=404;res.end('Not found');}
}).listen(4318,'127.0.0.1',()=>console.log('LOCAL QA fixture http://127.0.0.1:4318 — no real email sends'));
