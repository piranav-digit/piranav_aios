import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const W = parseInt(process.argv[2]); const OUT = process.argv[3]; const EXPR = process.argv[4]; const CSS = process.argv[5] || '';
const port = 9300 + Math.floor(Math.random()*500);
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new',`--remote-debugging-port=${port}`,`--window-size=${W},900`,'--user-data-dir='+process.env.TEMP+'/hovprof'+port,'about:blank'],{stdio:'ignore'});
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws; for (let i=0;i<40;i++){try{const j=await (await fetch(`http://127.0.0.1:${port}/json`)).json();const p=j.find(t=>t.type==='page');if(p){ws=new WebSocket(p.webSocketDebuggerUrl);break}}catch{}await sleep(250)}
await new Promise(r=>ws.onopen=r); let id=0; const pend={};
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m.result);delete pend[m.id]}};
const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
await send('Page.enable'); await send('Emulation.setDeviceMetricsOverride',{width:W,height:900,deviceScaleFactor:1,mobile:false});
await send('Page.navigate',{url:'https://homingmbh.de/?nc='+Date.now()}); await sleep(9000);
if (CSS) await send('Runtime.evaluate',{expression:`(()=>{const s=document.createElement('style');s.textContent=${JSON.stringify(CSS)};document.head.appendChild(s)})()`});
await sleep(300);
const r=await send('Runtime.evaluate',{expression:EXPR,returnByValue:true,awaitPromise:true}); console.log(W, JSON.stringify(r.result.value ?? r));
if (OUT) { const rc=r.result.value; const shot=await send('Page.captureScreenshot',{format:'png',clip:{x:0,y:rc.y,width:W,height:rc.h,scale:1}}); writeFileSync(OUT,Buffer.from(shot.data,'base64')); }
ws.close(); chrome.kill(); process.exit(0);
