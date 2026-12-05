'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const {createHandler}=require('../lib/contact.cjs');
const env={NODE_ENV:'production',CONTACT_FORM_ENABLED:'true',RESEND_API_KEY:'test-secret',TURNSTILE_SECRET_KEY:'test-secret'};
const data={name:'Synthetic Tester',email:'synthetic@example.com',company:'Local QA',teamSize:'1–10 people',issues:[],message:'Synthetic inquiry for unit tests only.',website:'',turnstileToken:'test-token',submissionId:'123e4567-e89b-42d3-a456-426614174000'};
async function run({payload=data,headers={},body,method='POST',environment=env,challenge={success:true,hostname:'www.bpnyconsulting.tech',action:'contact'},delivery={id:'test-only'},failDelivery=false,throws=false}={}){
 const calls=[];
 const fetch=async(url,opts)=>{calls.push({url,opts});if(throws)throw new Error('Synthetic network failure');return {ok:url.includes('siteverify')||!failDelivery,json:async()=>url.includes('siteverify')?challenge:delivery};};
 const req={method,headers:{'content-type':'application/json',origin:'https://www.bpnyconsulting.tech',...headers},body:body===undefined?JSON.stringify(payload):body};
 const res={headers:{},setHeader(k,v){this.headers[k]=v;},status(n){this.statusCode=n;return this;},json(v){this.body=v;}};
 await createHandler({env:environment,fetch})(req,res);
 return {...res,calls};
}
for(const [label,changes] of [
 ['wrong action',{action:'login'}],['expired token',{success:false,'error-codes':['timeout-or-duplicate']}],['wrong hostname',{hostname:'localhost'}]
])test('rejects Turnstile '+label+' before email send',async()=>{
 const r=await run({challenge:{success:true,hostname:'www.bpnyconsulting.tech',action:'contact',...changes}});
 assert.equal(r.statusCode,400);assert.equal(r.body.code,'challenge_failed');assert.equal(r.calls.length,1);
});
for(const [label,options,expected] of [
 ['foreign origin',{headers:{origin:'https://evil.example'}},403],
 ['missing origin and referer',{headers:{origin:undefined}},403],
 ['untrusted origin despite trusted referer',{headers:{origin:'https://evil.example',referer:'https://www.bpnyconsulting.tech/'}},403],
 ['localhost in production',{headers:{origin:'http://127.0.0.1:4318'}},403],
 ['wrong media type',{headers:{'content-type':'text/plain'}},415],
 ['malformed JSON',{body:'{'},400],
 ['oversize body',{body:'x'.repeat(16385)},413],
 ['empty name',{payload:{...data,name:''}},400],
 ['header injection',{payload:{...data,email:'a@example.com\r\nBcc: x@example.com'}},400],
 ['duplicate issues',{payload:{...data,issues:['AI readiness','AI readiness']}},400],
 ['unknown issue',{payload:{...data,issues:['anything']}},400],
 ['unknown team size',{payload:{...data,teamSize:'many'}},400],
 ['long message',{payload:{...data,message:'a'.repeat(5001)}},400],
 ['missing credential',{environment:{...env,RESEND_API_KEY:''}},503],
 ['unset enable flag',{environment:{...env,CONTACT_FORM_ENABLED:undefined}},503]
])test('rejects '+label+' without contacting a provider',async()=>{const r=await run(options);assert.equal(r.statusCode,expected);assert.equal(r.calls.length,0);assert.equal(r.body.ok,false);});
test('provider error and timeout never become acceptance',async()=>{for(const options of [{failDelivery:true},{delivery:{}},{delivery:{id:' '}},{throws:true}]){const r=await run(options);assert.equal(r.statusCode,502);assert.equal(r.body.ok,false);}});
test('retry keeps idempotency key when Turnstile token changes',async()=>{
 const a=await run();const b=await run({payload:{...data,turnstileToken:'refreshed-token'}});const c=await run({payload:{...data,message:'Changed synthetic inquiry.'}});
 assert.equal(a.calls[1].opts.headers['Idempotency-Key'],b.calls[1].opts.headers['Idempotency-Key']);assert.notEqual(a.calls[1].opts.headers['Idempotency-Key'],c.calls[1].opts.headers['Idempotency-Key']);
 const outgoing=JSON.parse(a.calls[1].opts.body);assert.deepEqual(outgoing.to,['info@bpnyitai.com']);assert.equal(outgoing.reply_to,data.email);assert.equal(outgoing.from,'BPNY Website <inquiries@notify.bpnyconsulting.tech>');
 assert.equal(a.headers['Cache-Control'],'no-store');assert.equal(a.headers['X-Content-Type-Options'],'nosniff');
});
test('rejects tokens over the documented Turnstile maximum',async()=>{const r=await run({payload:{...data,turnstileToken:'x'.repeat(2049)}});assert.equal(r.statusCode,400);assert.equal(r.calls.length,0);});
