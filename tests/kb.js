const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:1366,height:800}});
await p.goto('http://127.0.0.1:8124/#/landed',{waitUntil:'networkidle'});await p.waitForTimeout(900);
const out=[];for(let i=0;i<30;i++){await p.keyboard.press('Tab');out.push(await p.evaluate(()=>{const e=document.activeElement;const s=getComputedStyle(e);return e.tagName+' '+((e.getAttribute('aria-label')||e.textContent||e.id||'').trim().slice(0,28))+' | outline '+s.outlineStyle+' '+s.outlineWidth+' shadow '+(s.boxShadow!=='none'?'y':'n')}));}
console.log(out.join('\n'));
// keyboard-only: operate menu on mobile
const m=await b.newPage({viewport:{width:390,height:800}});await m.goto('http://127.0.0.1:8124/#/home',{waitUntil:'networkidle'});await m.waitForTimeout(600);
await m.focus('#menuBtn');await m.keyboard.press('Enter');console.log('menu open via Enter:',await m.evaluate(()=>document.getElementById('topLinks').classList.contains('open')));
// small targets on mobile
const sm=await m.evaluate(()=>[...document.querySelectorAll('a,button,input,select')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.width<24||r.height<24)&&getComputedStyle(e).visibility!=='hidden'}).length);console.log('targets<24px mobile home:',sm);
// skip link?
console.log('skip link:',await p.evaluate(()=>!!document.querySelector('a[href="#mainc"],.skip')));
await b.close();})();
