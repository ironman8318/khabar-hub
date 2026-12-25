// Adds the pages search engines and shared links need to _site. Run it after assemble.py.
//  - a page for every money rule, scam guide and exam, and the market holiday list
//  - the latest headlines inside each news page, so it can be read before (or without) its script
//  - link previews, sitemap.xml, robots.txt and 404.html
// The web address and brand name come from site.json. See "Pages for search engines" in README.md.
import {readFileSync as read,writeFileSync,mkdirSync,existsSync,readdirSync,statSync} from 'node:fs';
import {join,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';

const ROOT=dirname(fileURLToPath(import.meta.url)),OUT=join(ROOT,process.argv[2]||'_site');
const json=p=>JSON.parse(read(join(ROOT,p),'utf8')),text=p=>read(join(ROOT,p),'utf8');
const HUB=json('site.json');
const TODAY=new Date(Date.now()+19800e3).toISOString().slice(0,10); // India
const esc=t=>String(t??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';');
const link=u=>/^https?:\/\//.test(u)?esc(u):'#';
const D=d=>new Date(d+'T00:00:00Z'),fmt=(d,o)=>D(d).toLocaleDateString('en-IN',{timeZone:'UTC',...o});
const day=d=>fmt(d,{day:'numeric',month:'long',year:'numeric'}),short=d=>fmt(d,{day:'numeric',month:'short'}),week=d=>fmt(d,{weekday:'long'});
const ld=o=>`<script type="application/ld+json">${JSON.stringify({'@context':'https://schema.org',...o}).replace(/</g,'\\u003c')}</script>`;
const map=[]; // [path, last changed]

// Tags for search results and link previews. `site` picks the preview picture.
const tags=(path,title,desc,site,type='website')=>`<link rel="canonical" href="${esc(HUB.url+path)}">
<link rel="icon" href="${'../'.repeat(path.split('/').length-1)||'./'}shared/icon.png">
<meta property="og:type" content="${type}"><meta property="og:site_name" content="${esc(HUB.name)}"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:url" content="${esc(HUB.url+path)}">
<meta property="og:image" content="${esc(HUB.url)}shared/share/${site}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
`;

const share=(title,path)=>`<a class="wa" href="https://wa.me/?text=${encodeURIComponent(title+' '+HUB.url+path)}" target="_blank" rel="noopener">Share on WhatsApp</a>`;
const sources=l=>`<p class="src">Source: ${l.map(s=>`<a href="${link(s[1])}" target="_blank" rel="noopener">${esc(s[0])}</a>`).join(', ')}</p>`;
const heads=l=>`<ul class="heads">${l.map(s=>`<li><a href="${link(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a> <span>${esc(s.source)}</span></li>`).join('')}</ul>`;
const table=(head,rows)=>`<div class="tab"><table><thead><tr>${head.map(h=>`<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map((c,i)=>i?`<td>${esc(c)}</td>`:`<th scope="row">${esc(c)}</th>`).join('')}</tr>`).join('')}</tbody></table></div>`;

// One page, one folder below its site.
function page(p){
 const path=`${p.site}/${p.u}/`,dir=join(OUT,path);
 if(existsSync(dir))throw Error(`/${path} already exists`);
 mkdirSync(dir,{recursive:true});
 writeFileSync(join(dir,'index.html'),`<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${esc(p.title)}</title>
<meta name="description" content="${esc(p.desc)}">
${tags(path,p.title,p.desc,p.site,'article')}<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anek+Latin:wght@700&family=Baloo+2:wght@800&family=Mukta:wght@400;700&display=swap">
<style>:root{--ground:${p.ground};--deep:${p.deep}}</style>
<link rel="stylesheet" href="../../shared/khabar.css">
<link rel="stylesheet" href="../../shared/page.css">
${ld({'@type':'BreadcrumbList',itemListElement:[[HUB.name,''],[p.name,p.site+'/'],[p.title,path]].map(([name,u],i)=>({'@type':'ListItem',position:i+1,name,item:HUB.url+u}))})}
${ld({'@type':'Article',headline:p.title,description:p.desc,dateModified:p.checked,inLanguage:'en-IN',mainEntityOfPage:HUB.url+path,image:`${HUB.url}shared/share/${p.site}.png`,author:{'@type':'Organization',name:HUB.name,url:HUB.url},publisher:{'@type':'Organization',name:HUB.name}})}
</head>
<body class="alone">
<header class="sec band"><div class="in top"><a class="logo" href="../">${esc(p.name)}</a><a href="../../">All sites</a></div>
<div class="in sech"><div><h1>${esc(p.title)}</h1><p>${esc(p.lead)}</p></div><svg viewBox="0 0 100 100" aria-hidden="true">${p.icon}</svg></div></header>
<main class="band"><article class="in read">
${p.body}
<div class="next"><a class="btn" href="${p.cta[1]}">${esc(p.cta[0])}</a>${share(p.title,path)}</div>
${p.more.length?`<h2>${esc(p.moreName||'Read next')}</h2><ul class="links">${p.more.map(m=>`<li><a href="../${m[1]}/">${esc(m[0])}</a></li>`).join('')}</ul>`:''}
</article></main>
<footer class="band"><div class="in"><p>${p.foot}</p><p>Checked on ${day(p.checked)}. <a href="https://github.com/ironman8318/khabar-hub/issues/new">Report a mistake</a></p></div></footer>
<script src="../../shared/count.js" data-site="${p.site}"></script>
</body>
</html>
`);
 map.push([path,p.checked]);
}

// ---- Money rules
function money(){
 const {R,SMS,CHECKED}=new Function(text('sites/money-rules/site/rules.js')+';return {R,SMS,CHECKED}')();
 const src=text('sites/money-rules/site/index.html'),S=new Function(src.slice(src.indexOf('const S={'),src.indexOf('\n};',src.indexOf('const S={'))+3)+';return S')();
 const base={site:'money',name:'My money rules',ground:'#ffb61e',deep:'#2a0f2e',checked:CHECKED,cta:['See every rule that affects me','../'],
  foot:'General information, not tax, legal or financial advice. "Official" means we read the regulator\'s, the government\'s or the bank\'s own page.'};
 const banks=Object.values(SMS).sort((a,b)=>a[1].localeCompare(b[1])),news=['Business Standard','https://www.business-standard.com/amp/finance/personal-finance/3-banks-to-stop-sms-alerts-for-transactions-up-to-500-how-to-stay-updated-126120900682_1.html'];
 const rules=R.map(r=>r.id!='sms'?r:{...r,d:banks[0][1],o:0,x:'These banks will stop sending an SMS for small payments. Payments above ₹500 must still trigger an SMS at every bank.',s:[news,['ICICI Bank notice board','https://www.icici.bank.in/about-us/notice-board']],extra:table(['Bank','From','No SMS for'],banks.map(b=>[b[0],day(b[1]),b[2]]))});
 const when=r=>r.k=='wait'?['When','No date yet']:r.k=='due'?[r.d<TODAY?'Deadline passed':'Last date',day(r.d)]:[r.d<=TODAY?'In force since':'Starts',day(r.d)];
 for(const r of rules){
  const [w,d]=when(r);
  page({...base,u:r.u,title:r.q,desc:`${r.b} ${r.k=='wait'?'':`${w}: ${d}. `}What changes, who it affects and what to do.`,lead:r.b,icon:S[r.g][3],
   body:`<dl class="facts"><div><dt>${w}</dt><dd>${d}</dd></div><div><dt>The number to know</dt><dd>${esc(r.f)}</dd></div></dl>
${r.k=='due'&&r.d<TODAY?'<p class="old">This date has passed. The page stays here for reference.</p>':''}
<h2>What changes</h2><p>${esc(r.x)}</p>${r.extra||''}
<h2>Who it is for</h2><p>${esc(r.w)}</p>
<div class="do"><h2>What to do</h2><p>${esc(r.a)}</p></div>
${r.m?'<h2>Questions people ask</h2>'+r.m.map(([a,b])=>`<h3>${esc(a)}</h3><p>${esc(b)}</p>`).join(''):''}
<p class="src"><span class="tag ${r.o?'':'r'}">${r.o?'Official':'News reports'}</span>${r.o?'':' We could not confirm all of this on an official page, so check with the bank or department first.'}</p>${sources(r.s)}`,
   more:[...rules.filter(o=>o.g==r.g&&o!=r).slice(0,5).map(o=>[o.q,o.u]),['All money rule changes','all']]});
 }
 page({...base,u:'all',title:'New money rules in India: tax, PF, UPI, cards and loans',desc:`All ${rules.length} money rule changes we track, with dates, amounts and what to do. Checked against official notices where we could.`,
  lead:'Every change we track, with its date.',icon:S.tax[3],more:[],cta:['Show only what affects me','../'],
  body:Object.keys(S).map(g=>`<h2>${S[g][0]}</h2><ul class="links">${rules.filter(r=>r.g==g).sort((a,b)=>(a.d||'9').localeCompare(b.d||'9')).map(r=>`<li><a href="../${r.u}/">${esc(r.q)}</a><span>${when(r).join(': ')}</span></li>`).join('')}</ul>`).join('')});
 return {links:[['All money rules, with dates','all']]};
}

const siteData=folder=>{ // the window.SITE settings inside a news page, and its colours
 const s=text(`sites/${folder}/site/index.html`),w={};
 new Function('window',s.slice(s.indexOf('window.SITE='),s.indexOf('</script>',s.indexOf('window.SITE='))))(w);
 return {...w.SITE,ground:s.match(/--ground:(#\w+)/)[1],deep:s.match(/--deep:(#\w+)/)[1]};
};
const newsOf=folder=>{try{const n=json(`sites/${folder}/site/data/news.json`);return {...n,stories:n.stories.filter(s=>s.kind!='apply'||!s.end||s.end>=TODAY)}}catch{return {updated:0,binned:0,stories:[]}}};

// ---- Scam guides
function scams(){
 const C=siteData('scams'),news=newsOf('scams').stories,G=Object.entries(C.guide),checked=C.checked;
 for(const [k,g] of G)page({site:'scams',name:C.name,ground:C.ground,deep:C.deep,icon:C.sections[k][3],u:g.u,title:g.q,desc:`${C.sections[k][1]} How the trick works, the signs to look for, and what to do if you lost money.`,lead:C.sections[k][1],checked,
  body:`<h2>How the trick works</h2><p>${g.trick}</p><h2>Remember</h2><ul class="tips">${g.tips.map(t=>`<li>${t}</li>`).join('')}</ul>${sources(g.src)}
${C.help.replaceAll('href="../','href="../../')}${(l=>l.length?`<h2>In the news</h2>${heads(l)}`:'')(news.filter(s=>s.own==k).sort((a,b)=>b.time-a.time).slice(0,4))}`,
  cta:['See scams going around now','../'],moreName:'Other tricks to know',more:G.filter(([o])=>o!=k).map(([,o])=>[o.q,o.u]),foot:'General information, not legal advice. Based on official advice, linked above.'});
 return {title:'Guides to share with family',links:G.map(([,g])=>[g.q,g.u])};
}

// ---- Exam dates
const span=c=>{ // '2027-01-13 to 2027-02-02' becomes '13 Jan to 2 Feb 2027'
 const [x,y]=c.split(' to ');
 return !/^\d{4}-/.test(c)?c[0].toUpperCase()+c.slice(1):y?`${short(x)}${x.slice(0,4)==y.slice(0,4)?'':' '+x.slice(0,4)} to ${short(y)} ${y.slice(0,4)}`:`${short(x)} ${x.slice(0,4)}`;
};
function exams(){
 const C=siteData('exams'),{checked,exams:E}=json('sites/exams/dates.json'),news=newsOf('exams').stories;
 for(const e of E){
  const seen=new RegExp(`\\b(?:${e.match})\\b`,'i');
  page({site:'exams',name:C.name,ground:C.ground,deep:C.deep,icon:C.sections[e.sec][3],u:e.u,title:e.q,desc:e.b,lead:e.b,checked,
   body:`${table(e.head,e.rows.map(r=>[r[0],...r.slice(1).map(span)]))}${e.note.map(n=>`<p>${esc(n)}</p>`).join('')}
<p class="src"><span class="tag ${e.official?'':'r'}">${e.official?'Official':'News reports'}</span></p>${sources(e.src)}${(l=>l.length?`<h2>Latest on ${esc(e.name)}</h2>${heads(l)}`:'')(news.filter(s=>seen.test(s.title)).sort((a,b)=>b.time-a.time).slice(0,5))}`,
   cta:['Follow my exams','../'],moreName:'Other exam dates',more:E.filter(o=>o!=e).map(o=>[o.q,o.u]),foot:'Always confirm a date on the exam body\'s own website before you act on it.'});
 }
 return {title:'Exam dates for 2027',links:E.map(e=>[e.q,e.u])};
}

// ---- Market holidays
function holidays(){
 const C=siteData('market'),H=json('sites/market/holidays.json'),weekend=d=>['Saturday','Sunday'].includes(week(d)),next=H.closed.find(h=>h[0]>=TODAY),long=H.closed.filter(h=>['Monday','Friday'].includes(week(h[0])));
 for(const [d,n] of H.closed)if(weekend(d))throw Error(`${n} is on a weekend`);
 for(const [d,n] of H.weekend)if(!weekend(d))throw Error(`${n} is not on a weekend`);
 page({site:'market',name:C.name,ground:C.ground,deep:C.deep,icon:C.sections.rules[3],u:H.u,title:H.q,desc:`NSE and BSE are shut on ${H.closed.length} weekdays in 2027, from ${H.closed[0][1]} to ${H.closed.at(-1)[1]}. Full list with days, long weekends and Muhurat trading.`,
  lead:`The share market is shut on ${H.closed.length} weekdays in 2027, besides Saturdays and Sundays.`,checked:H.checked,
  body:`${next?`<dl class="facts"><div><dt>Next holiday</dt><dd>${next[1]}</dd></div><div><dt>Date</dt><dd>${week(next[0])}, ${short(next[0])}</dd></div></dl>`:''}
<h2>Days the market is shut</h2>${table(['Holiday','Date','Day'],H.closed.map(h=>[h[1],day(h[0]),week(h[0])]))}
<h2>Long weekends</h2><p>${long.length} of these fall on a Monday or a Friday, so you get three days off in a row: ${long.map(h=>`${h[1]} (${short(h[0])})`).join(', ')}.</p>
<h2>Muhurat trading</h2><p>There is a short Muhurat trading session on Diwali, ${day(H.closed.at(-1)[0])}. NSE will announce the time later.</p>
<h2>Holidays that fall on a weekend</h2><p>The market is shut on these days anyway.</p>${table(['Holiday','Date','Day'],H.weekend.map(h=>[h[1],day(h[0]),week(h[0])]))}
<p>This list is for shares and share derivatives (futures and options). Banks and commodity markets have their own holiday lists.</p>${sources(H.src)}`,
  cta:['See what moved the market today','../'],more:[],foot:'General information, not investment advice. The exchanges can change a holiday with a circular.'});
 return {title:'Keep this handy',links:[[H.q,H.u]]};
}

// ---- What "My feed" needs to know about each site. A site without a key is My money rules, which keeps its answers in its own way.
function feeds(){
 const home=text('sites/home/site/index.html');
 return json('sites.json').filter(s=>s.path&&!s.assets&&!s.private).map(s=>{
  const [,g,d,icon,name]=home.match(new RegExp(`--g:(#\\w+);--d:(#\\w+)" href="\\./${s.path}/">(<svg.*?</svg>)<h2>(.*?)</h2>`)),f={p:s.path,name,g,d,icon};
  if(s.path=='money')return f;
  const C=siteData(s.folder);
  return {...f,key:C.key,fade:C.fade||36000,kinds:C.kinds,sections:Object.fromEntries(Object.entries(C.sections).map(([k,v])=>[k,v[0]]))};
 });
}

// ---- The site pages themselves
function sites(extra){
 for(const s of json('sites.json').filter(s=>!s.assets)){
  const file=join(OUT,s.path,'index.html'),path=s.path&&s.path+'/';let h=read(file,'utf8');
  const title=h.match(/<title>(.*?)<\/title>/)[1],desc=h.match(/name="description" content="(.*?)"/)[1],more=extra[s.path];
  const put=(a,b)=>{if(h.split(a).length!=2)throw Error(`${s.folder}: expected one ${a}`);h=h.replace(a,()=>b)};
  put('</title>','</title>\n'+tags(path,title,desc,s.path||'home')+(s.path?'':ld({'@type':'WebSite',name:HUB.name,url:HUB.url})));
  const nav=more?`<h2 class="handy">${esc(more.title||'More')}</h2><ul class="links">${more.links.map(m=>`<li><a href="./${m[1]}/">${esc(m[0])}</a></li>`).join('')}</ul>`:'';
  let changed=null;
  if(h.includes('window.SITE=')){
   const C=siteData(s.folder),news=newsOf(s.folder);changed=news.updated&&new Date(news.updated*1e3).toISOString();
   // khabar.js keeps this on screen until the news has loaded, then replaces it.
   const secs=Object.keys(C.sections).map(k=>[k,news.stories.filter(x=>x.own==k&&x.top!==0).slice(0,3)]).filter(x=>x[1].length);
   put('<noscript>This page needs JavaScript to show the news.</noscript>',`<div id="static"><header class="ground band"><div class="in top"><a class="logo" href="./">${C.name}</a><a href="../">All sites</a></div><div class="in hero"><div><h1>${C.h1}</h1><p>${C.sub(news)}</p></div><div class="bin">${C.art}</div></div></header><div class="own band"><div class="in"><div class="say"><p>Getting the latest news</p><button type="button" disabled>Make it mine</button></div></div></div>
<main class="band"><div class="in"><div class="boxes">${secs.map(([k,l])=>`<section class="box"><div class="bar"><svg viewBox="0 0 100 100" aria-hidden="true">${C.sections[k][3]}</svg><h2>${C.sections[k][0]}</h2></div>${l.map(x=>`<a class="row" href="${link(x.url)}" target="_blank" rel="noopener"><h3>${esc(x.title)}</h3><div class="meta">${esc(x.source)}</div></a>`).join('')}</section>`).join('')}</div>${nav}</div></main></div>
<noscript><p class="band">Turn on JavaScript to choose your sections.</p></noscript>`);
   if(more)put('window.SITE={',`window.SITE={more:${JSON.stringify([more.title,more.links]).replace(/</g,'\\u003c')},`);
   put('khabar.css">','khabar.css">\n<link rel="stylesheet" href="../shared/page.css">');
  }
  if(s.private)put('window.FEEDS=[]',`window.FEEDS=${JSON.stringify(feeds()).replace(/</g,'\\u003c')}`);
  writeFileSync(file,h);if(!s.private)map.push([path,changed]); // a reader's own page is not for search engines
 }
}

const extra={money:money(),scams:scams(),exams:exams(),market:holidays()};
sites(extra);
map.sort((a,b)=>a[0].localeCompare(b[0]));
writeFileSync(join(OUT,'sitemap.xml'),`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${map.map(([p,d])=>`<url><loc>${esc(HUB.url+p)}</loc>${d?`<lastmod>${d}</lastmod>`:''}</url>`).join('\n')}\n</urlset>\n`);
writeFileSync(join(OUT,'robots.txt'),`User-agent: *\nAllow: /\nSitemap: ${HUB.url}sitemap.xml\n`);
writeFileSync(join(OUT,'404.html'),`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found</title><style>:root{--ground:#ffb61e;--deep:#2a0f2e}</style><link rel="stylesheet" href="${esc(HUB.url)}shared/khabar.css"><body class="ground"><main class="band"><div class="in"><h1>That page is not here</h1><p style="margin:14px 0 22px">It may have moved. All the sites are on the front page.</p><p><a style="color:inherit;font-weight:700" href="${esc(HUB.url)}">Go to ${esc(HUB.name)}</a></p></div></main></body></html>\n`);

// A broken link or picture stops the publish.
const files=d=>readdirSync(d).flatMap(f=>statSync(join(d,f)).isDirectory()?files(join(d,f)):[join(d,f)]),bad=[];
for(const f of files(OUT).filter(f=>f.endsWith('index.html'))){
 const h=read(f,'utf8').replace(/<script>[\s\S]*?<\/script>/g,'');
 for(const [,u] of h.matchAll(/(?:href|src)="(\.[^"#?]*)/g)){const t=join(dirname(f),u);if(!existsSync(u.endsWith('/')?join(t,'index.html'):t))bad.push(`${f}: ${u}`)}
 for(const [,u] of h.matchAll(/og:image" content="([^"]*)/g))if(!existsSync(join(OUT,u.slice(HUB.url.length))))bad.push(`${f}: ${u}`);
 if((h.match(/<h1/g)||[]).length>1)bad.push(`${f}: more than one h1`);
}
if(bad.length){console.error(bad.join('\n'));process.exit(1)}
console.log(`${map.length} addresses in the sitemap`);
