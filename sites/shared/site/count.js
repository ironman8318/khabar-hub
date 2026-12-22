// Counts visits with GoatCounter: no cookies, no names, and never what a reader picked.
// Put your code here: the first part of https://CODE.goatcounter.com. Empty means nothing is counted.
{
const CODE='tejendra';
const site=document.currentScript.dataset.site,code=window.COUNT_CODE||CODE;
if(/^[a-z0-9-]+$/.test(code)){
 const wait=[],tally=(path,title,event=true)=>{const c={path,title,event};window.goatcounter?.count?window.goatcounter.count(c):wait.push(c)};
 window.goatcounter={no_onload:true,endpoint:`https://${code}.goatcounter.com/count`};
 const s=document.createElement('script');s.async=true;s.src='https://gc.zgo.at/count.js';s.onload=()=>wait.splice(0).forEach(c=>window.goatcounter.count(c));document.head.append(s);
 tally('/'+site,document.title,false);
 // Did this browser open the site on an earlier day? Only the yes is sent, once a day.
 try{const k='visit-'+site,d=new Date(),day=d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate(),last=localStorage.getItem(k);
  if(last!=day){if(last)tally('back-'+site,'Came back on another day: '+site);localStorage.setItem(k,day)}}catch(e){}
 const section=()=>{const h=location.hash.slice(1);if(/^[a-z]+$/.test(h))tally(`section-${site}-${h}`,`Section opened: ${site}, ${h}`)};
 addEventListener('hashchange',section);section();
 document.addEventListener('click',e=>{const a=e.target.closest?.('a[target=_blank]');if(a)tally('read-'+site,'Story or source opened: '+site)});
 const p=document.createElement('p');p.className='note';p.textContent='We count visits and taps without cookies, using GoatCounter.';
 (document.querySelector('footer .in')||document.querySelector('main')).append(p);
}
}
