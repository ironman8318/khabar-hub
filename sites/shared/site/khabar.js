// The page shared by the news sites. Each site's index.html sets window.SITE; see engine/README.md.
{
const C=window.SITE,S={...C.sections},$=i=>document.getElementById(i),esc=t=>String(t??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';');
const link=u=>/^https?:\/\//.test(u)?esc(u):'#';
if(C.places)S.place=[C.placeName||'My state',C.placeText,'#33415c',C.placeArt||'<path d="M50 8c18 0 31 13 31 31 0 22-31 53-31 53S19 61 19 39C19 21 32 8 50 8z" fill="#fff"/><circle cx="50" cy="39" r="13" fill="#ffb61e"/>'];
const first=$('static')?.innerHTML||''; // made by pages.mjs; stays on screen until the news loads
document.body.innerHTML='<p class="late band" id="late" role="status" hidden></p><div id="app"></div><footer class="band"><div class="in"><p>'+C.foot+'</p><p id="upd"></p><p>Your choices stay in this browser. <a href="https://github.com/ironman8318/khabar-hub/issues/new">Report a mistake or ask for a removal</a></p></div></footer>';
let own=[...C.example],picks=[],seen={},mine=0,pick=0,shown=0,news=null,all='',view='',fail=0;
try{const s=JSON.parse(localStorage.getItem(C.key)||'{}');if(Array.isArray(s.own)&&(s.own.length||s.place?.length)){own=s.own.filter(k=>C.sections[k]);mine=1}picks=[].concat(s.place||[]).filter(k=>C.places?.some(p=>p[0]==k));seen=s.seen||{}}catch(e){}
const save=()=>{try{localStorage.setItem(C.key,JSON.stringify({own:mine?own:[],place:C.many?picks:picks[0]||'',seen}))}catch(e){}};
const ago=t=>{const m=Math.max(0,Date.now()/1000-t)/60;return m<60?Math.max(1,Math.round(m))+' min ago':m<1410?Math.round(m/60)+' hr ago':m<2880?'yesterday':Math.round(m/1440)+' days ago'};
const here=s=>(s.place||'').split(' ').some(p=>picks.includes(p)),label=k=>(C.places.find(p=>p[0]==k)||[])[1];
const of=k=>k=='place'?news.stories.filter(here).sort((a,b)=>b.time-a.time):news.stories.filter(s=>s.own==k&&s.top!==0);
const name=k=>k=='place'&&picks.length&&!C.many?label(picks[0]):S[k][0];
const mineSecs=()=>{const l=own.length?Object.keys(C.sections).filter(k=>own.includes(k)):[];return !picks.length?l:C.many?['place',...l]:[...l,'place']};
const ico=k=>`<svg viewBox="0 0 100 100" aria-hidden="true">${S[k][3]}</svg>`;
const day=()=>new Date(Date.now()+198e5).toISOString().slice(0,10),left=s=>s.end?Math.round((Date.parse(s.end)-Date.parse(day()))/864e5):NaN; // days to the last date, in India
const end=s=>{const n=left(s);return n>=0?`<b class="end">${n>1?'Last date '+new Date(s.end).toLocaleDateString('en-IN',{day:'numeric',month:'long',timeZone:'UTC'}):n?'Last day tomorrow':'Last day today'}</b>`:''};
const meta=s=>{const k=C.kinds[s.kind]||['News','#5a5a66'];return `<div class="meta">${s.kind=='news'?'':`<span class="k" style="--k:${k[1]}">${k[0]}</span>`}<span>${esc(s.source)}${s.also.length?` and ${s.also.length} more`:''}, ${ago(s.time)}</span>${end(s)}</div>`};
const row=s=>`<a class="row" href="${link(s.url)}" target="_blank" rel="noopener"><h3>${esc(s.title)}</h3>${meta(s)}</a>`;
const top=()=>`<div class="in top"><a class="logo" href="#">${C.name}</a><a href="../">All sites</a></div>`;
function home(){
 const secs=mineSecs(),open=pick||!secs.length,pool=news.stories.filter(s=>s.top!==0&&own.includes(s.own)||here(s)),now=Date.now()/1000;
 const sc=s=>(left(s)>=0&&left(s)<2?8:0)+3*s.also.length+((C.kinds[s.kind]||[])[2]||0)-(now-s.time)/(C.fade||36000),lead=[...pool].sort((a,b)=>sc(b)-sc(a))[0];
 return `<header class="ground band">${top()}<div class="in hero"><div><h1>${C.h1}</h1><p>${C.sub(news)}</p></div><div class="bin">${C.art}</div></div></header>
 <div class="own band"><div class="in"><div class="say"><p>${mine&&secs.length?secs.map(name).join(', '):mine?'Nothing chosen yet':"You're seeing an example"}</p><button type="button" data-pick aria-expanded="${!!open}">${open?'Done':mine?'Change':'Make it mine'}</button></div>
 ${open?`<h2>${C.ask}</h2><div class="ch">${Object.keys(C.sections).map(k=>`<button type="button" data-own="${k}" aria-pressed="${own.includes(k)}">${S[k][0]}</button>`).join('')}</div>${C.places?`<label for="place">${S.place[0]} <select id="place"><option value="">${C.placeAsk||'Choose your state'}</option>${C.places.filter(p=>!C.many||!picks.includes(p[0])).map(p=>`<option value="${p[0]}" ${p[0]==picks[0]?'selected':''}>${p[1]}</option>`).join('')}</select></label>${C.many&&picks.length?`<div class="ch">${picks.map(k=>`<button type="button" data-drop="${k}" aria-pressed="true" aria-label="Remove ${label(k)}">${label(k)} ×</button>`).join('')}</div>`:''}`:''}<p class="sub">${C.sub(news)}${mine?' Your choices from all our sites are together in <a href="../my/">My feed</a>.':''}</p>`:''}</div></div>
 <main class="band"><div class="in">${C.help||''}${lead?`<a class="lead" href="${link(lead.url)}" target="_blank" rel="noopener"><b>${C.lead}</b><h3>${esc(lead.title)}</h3><p>${esc(lead.text)}</p>${meta(lead)}</a>`:''}
 ${secs.length?`<div class="boxes">${[...secs].sort((a,b)=>!of(a).length-!of(b).length).map(k=>{const l=of(k),n=seen[k]?l.filter(s=>s.time>seen[k]).length:0,rows=l.filter(s=>s!=lead).slice(0,C.guide?.[k]?2:3);return `<section class="box"><a class="bar" href="#${k}">${ico(k)}<h2>${name(k)}</h2>${n?`<span class="new">${n} new</span>`:''}<span>${C.guide?.[k]?'Learn the trick':l.length>rows.length?`See all ${l.length}`:'Open'}</span></a>${rows.map(row).join('')||`<p>${l.length?'The only story is at the top of this page.':C.guide?.[k]?S[k][1]:'Nothing new right now.'}</p>`}</section>`}).join('')}</div>`:''}${C.more?`<h2 class="handy">${C.more[0]}</h2><ul class="links">${C.more[1].map(m=>`<li><a href="./${m[1]}/">${esc(m[0])}</a></li>`).join('')}</ul>`:''}</div></main>`;
}
const card=s=>`<details><summary><h3>${esc(s.title)}</h3>${meta(s)}</summary><div class="more"><p>${esc(s.text)||'The publisher gave no summary.'}</p><a class="go" href="${link(s.url)}" target="_blank" rel="noopener">Read it on ${esc(s.source)}</a>${s.also.length?`<p class="also">Also on ${s.also.map(a=>`<a href="${link(a.url)}" target="_blank" rel="noopener">${esc(a.source)}</a>`).join(', ')}</p>`:''}</div></details>`;
const guide=g=>`<div class="guide"><h2>How the trick works</h2><p>${g.trick}</p><h3>Remember</h3><ul>${g.tips.map(t=>`<li>${t}</li>`).join('')}</ul><p class="from">Source: ${g.src.map(s=>`<a href="${s[1]}" target="_blank" rel="noopener">${s[0]}</a>`).join(', ')}</p>${g.u?`<p><a href="./${g.u}/">Open this guide as a page you can share</a></p>`:''}</div>`;
function sect(k){
 const l=of(k),tabs=[...new Set([...mineSecs(),k])],n=all==k?l.length:4,g=C.guide?.[k];
 return `<header class="sec band">${top()}<nav class="in tabs" aria-label="Sections">${tabs.map(x=>`<a href="#${x}" ${x==k?'aria-current="page"':''}>${name(x)}</a>`).join('')}</nav><div class="in sech"><div><h1>${name(k)}</h1><p>${S[k][1]}</p></div>${ico(k)}</div></header>
 <main class="band"><div class="in">${g?guide(g)+(l.length?'<h2 class="sub">In the news</h2>':''):''}${l.length?l.slice(0,n).map(card).join(''):g?'':`<p class="wait">${k=='place'&&!picks.length?'Choose one on the home page first.':'Nothing worth your time here right now.'}</p>`}${l.length>n?`<button type="button" class="rest" data-all="${k}">Show ${l.length-n} more</button>`:''}</div></main>`;
}
function draw(){
 if(!news&&!fail&&first&&!location.hash){$('app').innerHTML=first;return}
 if(!news){$('app').innerHTML=`<header class="ground band">${top()}<div class="in"><p class="wait">${fail?"The news didn't load. Check your connection and try again.":'Fetching the latest news'}</p>${fail?'<p style="padding-bottom:28px"><button type="button" data-retry>Try again</button></p>':''}</div></header>`;return}
 const h=location.hash.slice(1),v=S[h]?h:'';
 $('app').innerHTML=v?sect(v):home();$('app').className=shown?'still':'';shown=1; // the drawing moves only once
 if(v!=view){scrollTo(0,0);view=v}
 if(v){seen[v]=Math.max(seen[v]||0,...of(v).map(s=>s.time));save()}
}
async function load(){
 try{const r=await fetch('./data/news.json',{cache:'no-cache'});if(!r.ok)throw 0;news=await r.json();news.stories=news.stories.filter(s=>s.kind!='apply'||!(left(s)<0)); // too late to apply
  $('upd').textContent='Last updated '+new Date(news.updated*1000).toLocaleString('en-IN',{day:'numeric',month:'long',hour:'numeric',minute:'2-digit'})+'.';
  const h=(Date.now()/1000-news.updated)/3600;$('late').hidden=h<8;$('late').textContent=`This news is ${Math.round(h)} hours old. The automatic update may be delayed.`}
 catch(e){fail=1}
 draw();
}
$('app').addEventListener('click',e=>{const t=e.target.closest('[data-pick],[data-own],[data-drop],[data-all],[data-retry]');if(!t)return;const d=t.dataset;
 if('pick' in d){pick=!t.ariaExpanded||t.ariaExpanded=='false';draw();document.querySelector('[data-pick]').focus({preventScroll:true})}
 else if(d.own){own=own.includes(d.own)?own.filter(x=>x!=d.own):[...own,d.own];mine=1;save();draw();document.querySelector(`[data-own=${d.own}]`).focus({preventScroll:true})}
 else if(d.drop){picks=picks.filter(x=>x!=d.drop);save();draw();$('place').focus({preventScroll:true})}
 else if(d.all){all=d.all;draw();document.querySelectorAll('summary')[4]?.focus({preventScroll:true})}
 else{fail=0;load()}});
$('app').addEventListener('change',e=>{if(e.target.id=='place'){const v=e.target.value;picks=C.many?[...picks,v]:v?[v]:[];mine=1;save();draw();$('place').focus({preventScroll:true})}});
addEventListener('hashchange',()=>{all='';draw()});
draw();load();
}
