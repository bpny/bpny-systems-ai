'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const { createHandler } = require('../lib/contact.cjs');

const valid = {name:'Ada', email:'ada@example.com', company:'Example', teamSize:'1–10 people', issues:['AI readiness'], message:'Please help our team.', website:'', turnstileToken:'token', submissionId:'123e4567-e89b-42d3-a456-426614174000'};
function request(body=valid, headers={}) { return {method:'POST',headers:{'content-type':'application/json',origin:'https://www.bpnyconsulting.tech',...headers},body:JSON.stringify(body)}; }
async function invoke(req=request(), env={RESEND_API_KEY:'resend',TURNSTILE_SECRET_KEY:'secret',NODE_ENV:'production',CONTACT_FORM_ENABLED:'true'}, fetchImpl) {
 const res={headers:{},setHeader(k,v){this.headers[k]=v},status(n){this.statusCode=n;return this},json(x){this.body=x;return this}};
 await createHandler({env,fetch:fetchImpl||(async (url)=> url.includes('siteverify') ? {ok:true,json:async()=>({success:true,hostname:'www.bpnyconsulting.tech',action:'contact'})} : {ok:true,json:async()=>({id:'email_123'})})})(req,res);
 return res;
}
test('explicit feature flag must be enabled before any provider call',async()=>{
 let calls=0;
 const res=await invoke(request(),{RESEND_API_KEY:'resend',TURNSTILE_SECRET_KEY:'secret',NODE_ENV:'production',CONTACT_FORM_ENABLED:'false'},async()=>{calls++;throw new Error('Must not call');});
 assert.equal(res.statusCode,503);
 assert.equal(res.body.code,'service_unavailable');
 assert.equal(calls,0);
});

test('accepts verified contact and sends stable idempotency key', async()=>{
 let call;
 const fetch=async(url,opts)=>{if(url.includes('siteverify')) return {ok:true,json:async()=>({success:true,hostname:'www.bpnyconsulting.tech',action:'contact'})};call=opts;return {ok:true,json:async()=>({id:'email_123'})};};
 const res=await invoke(request(),undefined,fetch);
 assert.equal(res.statusCode,202); assert.deepEqual(res.body,{ok:true,reference:'email_123'}); assert.ok(call.headers['Idempotency-Key']);
});
test('Turnstile success must be the boolean true',async()=>{
 const res=await invoke(request(),undefined,async(url)=>url.includes('siteverify')?{ok:true,json:async()=>({success:'yes',hostname:'www.bpnyconsulting.tech',action:'contact'})}:{ok:true,json:async()=>({id:'should-not-send'})});
 assert.equal(res.statusCode,400);assert.equal(res.body.code,'challenge_failed');
});

test('rejects a spoofed successful Turnstile hostname',async()=>{
 const res=await invoke(request(),undefined,async()=>({ok:true,json:async()=>({success:true,hostname:'evil.example',action:'contact'})}));
 assert.equal(res.statusCode,400); assert.equal(res.body.code,'challenge_failed');
});
test('requires message with at least ten characters',async()=>{const res=await invoke(request({...valid,message:'short'}));assert.equal(res.statusCode,400);assert.equal(res.body.code,'validation_error')});
test('honeypot is rejected',async()=>{const res=await invoke(request({...valid,website:'bot'}));assert.equal(res.statusCode,400)});
test('provider response must contain an id',async()=>{const res=await invoke(request(),undefined,async(url)=>url.includes('siteverify')?{ok:true,json:async()=>({success:true,hostname:'www.bpnyconsulting.tech',action:'contact'})}:{ok:true,json:async()=>({})});assert.equal(res.statusCode,502)});
test('malformed content and methods are rejected',async()=>{let r=await invoke({method:'GET',headers:{},body:''});assert.equal(r.statusCode,405);r=await invoke(request(),undefined);});
