'use strict';
const crypto = require('node:crypto');
const TEAM_SIZES = ['1–10 people','11–50 people','51–200 people','201–500 people','500+ people'];
const ISSUES = ['AI readiness','Workflow automation','SaaS cleanup','Access and security','Documentation and SOPs','Fractional IT guidance'];
const ORIGINS = new Set(['https://www.bpnyconsulting.tech','https://bpnyconsulting.tech']);
const SITEVERIFY = 'https://challenges.cloudflare.com/turnstile/v0/siteverify';
const EMAILS = 'https://api.resend.com/emails';
const own = (x,k)=>Object.prototype.hasOwnProperty.call(x,k);
function normalize(body) {
 if (!body || typeof body !== 'object' || Array.isArray(body)) return {error:'validation_error'};
 const fields=['name','email','company','teamSize','message','website','turnstileToken','submissionId'];
 for(const k of fields) if(body[k]!==undefined && typeof body[k]!=='string') return {error:'validation_error'};
 const clean={name:(body.name||'').trim(),email:(body.email||'').trim(),company:(body.company||'').trim(),teamSize:(body.teamSize||'').trim(),message:(body.message||'').trim(),website:body.website||'',turnstileToken:(body.turnstileToken||'').trim(),submissionId:(body.submissionId||'').trim(),issues:body.issues};
 if(!clean.name||clean.name.length>100||/[\r\n]/.test(clean.name)||!clean.email||clean.email.length>254||/[\r\n]/.test(clean.email)||! /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(clean.email)||clean.company.length>200||/[\r\n]/.test(clean.company)||!TEAM_SIZES.includes(clean.teamSize)||clean.message.length<10||clean.message.length>5000||Array.from(clean.message).some(c=>c==='\r')||!Array.isArray(clean.issues)||clean.issues.length>6||new Set(clean.issues).size!==clean.issues.length||clean.issues.some(x=>!ISSUES.includes(x))||!clean.turnstileToken||clean.turnstileToken.length>2048||!/^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(clean.submissionId)) return {error:'validation_error'};
 return {value:clean};
}
function json(res,status,body){res.setHeader('Cache-Control','no-store');res.setHeader('X-Content-Type-Options','nosniff');res.status(status).json(body)}
function createHandler({env=process.env,fetch:fetchFn=globalThis.fetch}={}) { return async function handler(req,res){
 if(req.method!=='POST'){res.setHeader('Allow','POST');return json(res,405,{ok:false,code:'method_not_allowed'})}
 const ct=String(req.headers?.['content-type']||'').split(';')[0].trim().toLowerCase();if(ct!=='application/json')return json(res,415,{ok:false,code:'unsupported_media_type'});
 let raw=req.body;if(typeof raw==='string'){if(Buffer.byteLength(raw,'utf8')>16384)return json(res,413,{ok:false,code:'payload_too_large'});try{raw=JSON.parse(raw)}catch{return json(res,400,{ok:false,code:'malformed_json'})}}else if(raw===undefined||raw===null)return json(res,400,{ok:false,code:'malformed_json'});else if(Buffer.byteLength(JSON.stringify(raw),'utf8')>16384)return json(res,413,{ok:false,code:'payload_too_large'});
 const origin=req.headers?.origin;const referer=req.headers?.referer;const allowed=(s)=>{try{let u=new URL(s);return ORIGINS.has(u.origin)||(env.NODE_ENV!=='production'&&['localhost','127.0.0.1','[::1]'].includes(u.hostname))}catch{return false}};
 if(origin?!allowed(origin):referer?!allowed(referer):true)return json(res,403,{ok:false,code:'origin_rejected'});
 const parsed=normalize(raw);if(parsed.error)return json(res,400,{ok:false,code:parsed.error});const d=parsed.value;if(d.website)return json(res,400,{ok:false,code:'validation_error'});
 if(env.CONTACT_FORM_ENABLED!=='true'||!env.RESEND_API_KEY||!env.TURNSTILE_SECRET_KEY)return json(res,503,{ok:false,code:'service_unavailable'});
 try {
 const verify=await fetchFn(SITEVERIFY,{method:'POST',headers:{'content-type':'application/x-www-form-urlencoded'},body:new URLSearchParams({secret:env.TURNSTILE_SECRET_KEY,response:d.turnstileToken}),signal:AbortSignal.timeout(10000)});
 if(!verify.ok)return json(res,400,{ok:false,code:'challenge_failed'});const challenge=await verify.json();const hosts=env.NODE_ENV==='production'?['www.bpnyconsulting.tech','bpnyconsulting.tech']:['www.bpnyconsulting.tech','bpnyconsulting.tech'];if(challenge?.success!==true||!hosts.includes(challenge.hostname)||challenge.action!=='contact'||challenge['error-codes']?.length)return json(res,400,{ok:false,code:'challenge_failed'});
 const payload={from:'BPNY Website <inquiries@notify.bpnyconsulting.tech>',to:['info@bpnyitai.com'],reply_to:d.email,subject:'New BPNY website inquiry',text:`Name: ${d.name}\nEmail: ${d.email}\nOrganization: ${d.company}\nTeam size: ${d.teamSize}\nIssues: ${d.issues.join(', ')}\n\n${d.message}`};
 const key=crypto.createHash('sha256').update(d.submissionId+'\n'+JSON.stringify({...d,turnstileToken:undefined,website:undefined})).digest('hex');
 const sent=await fetchFn(EMAILS,{method:'POST',headers:{Authorization:`Bearer ${env.RESEND_API_KEY}`,'Content-Type':'application/json','Idempotency-Key':key},body:JSON.stringify(payload),signal:AbortSignal.timeout(10000)});
 if(!sent.ok)return json(res,502,{ok:false,code:'delivery_unavailable'});let result;try{result=await sent.json()}catch{return json(res,502,{ok:false,code:'delivery_unavailable'})}if(typeof result?.id!=='string'||!result.id.trim())return json(res,502,{ok:false,code:'delivery_unavailable'});return json(res,202,{ok:true,reference:result.id});
 }catch{return json(res,502,{ok:false,code:'delivery_unavailable'})}
 }; }
module.exports={createHandler,normalize,TEAM_SIZES,ISSUES};
