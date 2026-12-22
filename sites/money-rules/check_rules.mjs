// Stops a broken or badly sourced rule from being published.
import {readFileSync} from 'node:fs';
const src=readFileSync(new URL('./site/rules.js',import.meta.url),'utf8');
const {R,SMS,CHECKED}=new Function(src+';return {R,SMS,CHECKED}')();
const bad=[],say=(r,m)=>bad.push(`${r.id||'?'}: ${m}`);
const real=d=>/^\d{4}-\d\d-\d\d$/.test(d||'')&&new Date(d+'T00:00:00Z').toISOString().slice(0,10)==d;
const OFFICIAL=/(^|\.)(gov\.in|nic\.in|rbi\.org\.in|npci\.org\.in|bank\.in|bobcard\.co\.in)$/;
const profiles=[];
for(const work of ['sal','free'])for(const itr of ['yes','no','na'])for(const reg of ['new','old','ns'])for(const loan of ['y','n'])
 for(const bank of [[],Object.keys(SMS)])for(const card of [[],['atlas','magnus','burg','hdfcupi','kotak','bob','canara','sbidc']])profiles.push({work,itr,reg,loan,bank,card});
if(!real(CHECKED))bad.push('CHECKED is not a real date');
for(const [k,v] of Object.entries(SMS))if(!real(v[1]))bad.push(`SMS ${k}: not a real date`);
const ids=new Set(),us=new Set();
for(const r of R){
 if(ids.has(r.id))say(r,'id used twice');ids.add(r.id);
 if(!['tax','bank','cards','pf','loans'].includes(r.g))say(r,'unknown section');
 if(!['due','chg','live','wait'].includes(r.k))say(r,'unknown kind');
 if(r.id!='sms'){
  if(r.k=='wait'?r.d:!real(r.d))say(r,'needs a real date, or none if only announced');
  if(!r.x)say(r,'x is empty');
  if(!r.s?.length)say(r,'has no source');
  if(![0,1].includes(r.o))say(r,'o must be 0 or 1');
  if(r.o&&!r.s.some(s=>OFFICIAL.test(new URL(s[1]).hostname)))say(r,'marked official without an official link');
 }
 for(const k of ['t','b','f','a','u','q','w',...(['due','chg'].includes(r.k)?['h']:[])])if(!r[k])say(r,k+' is empty');
 if(!/^[a-z0-9-]+$/.test(r.u||''))say(r,'u must be small letters, numbers and dashes');
 if(us.has(r.u)||r.u=='all')say(r,'u is already used');us.add(r.u);
 if((r.q||'').length>75)say(r,'q is too long for a search result');
 for(const x of r.m||[])if(x.length!=2||!x[0].endsWith('?')||!x[1])say(r,'each m needs a question and an answer');
 if((r.b||'').length>70)say(r,'b is too long for the card');
 if((r.f||'').length>22)say(r,'f is too long for the card');
 for(const s of r.s||[])if(!s[1].startsWith('https://'))say(r,'source is not https');
 if(/[<>]/.test([r.t,r.b,r.f,r.x,r.a,r.h,r.q,r.w,...(r.m||[]).flat()].join('')))say(r,'contains HTML');
 if(!profiles.some(p=>r.on(p)))say(r,'no reader would ever see it');
}
if(bad.length){console.error(bad.join('\n'));process.exit(1)}
console.log(`${R.length} rules OK`);
