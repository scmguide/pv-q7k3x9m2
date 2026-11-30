const { chromium } = require('playwright'); const fs=require('fs');
const axe=fs.readFileSync(require.resolve('axe-core/axe.min.js'),'utf8');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const pages=(process.argv[2]||'home,knowledge,trade,alltools,cbm,landed,imglib,country,incoterms,demurrage,hs').split(',');
const theme=process.argv[3]||'light';
const agg={};
for(const pg of pages){const p=await b.newPage({viewport:{width:1366,height:900}});
await p.goto('http://127.0.0.1:8124/#/'+pg,{waitUntil:'networkidle'});await p.waitForTimeout(900);
if(theme==='dark'){await p.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(x=>/Dark/.test(x.textContent));b&&b.click()});await p.waitForTimeout(400);}
await p.evaluate(axe);const r=await p.evaluate(()=>axe.run());
for(const v of r.violations){agg[v.id]=agg[v.id]||{n:0,pages:{},ex:''};agg[v.id].n+=v.nodes.length;agg[v.id].pages[pg]=v.nodes.length;if(!agg[v.id].ex)agg[v.id].ex=v.nodes[0].target.join(' ')+' | '+(v.nodes[0].any[0]&&v.nodes[0].any[0].message||v.nodes[0].failureSummary||'').slice(0,160);}
await p.close();}
console.log(JSON.stringify(agg,null,1));await b.close();})();
