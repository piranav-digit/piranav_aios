// usage: node hover-card.mjs <width> <outPng> <cssSelectorOfTarget>
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const [W, OUT, SEL] = [parseInt(process.argv[2]), process.argv[3], process.argv[4]];
const port = 9300 + Math.floor(Math.random()*500);
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',
  ['--headless=new', `--remote-debugging-port=${port}`, `--window-size=${W},900`, '--user-data-dir=' + process.env.TEMP + '/hovprof' + port, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws;
for (let i = 0; i < 40; i++) { try { const j = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); const p = j.find(t => t.type === 'page'); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); break; } } catch {} await sleep(250); }
await new Promise(r => ws.onopen = r);
let id = 0; const pend = {};
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result); delete pend[m.id]; } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true })).result.value;
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: 900, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: 'https://homingmbh.de/?nc=' + Date.now() });
await sleep(9000);

await ev(`document.querySelectorAll('[id*=cookie],[class*=cookie]').forEach(e=>e.remove())`);
await ev(`document.querySelector(${JSON.stringify(SEL)}).scrollIntoView({block:'center'})`);
await sleep(2500);
const r = await ev(`(()=>{const e=document.querySelector(${JSON.stringify(SEL)});const b=e.getBoundingClientRect();return {x:b.left+b.width/2,y:b.top+b.height/2,l:b.left,t:b.top,w:b.width,h:b.height,sy:scrollY}})()`);
await send('Input.dispatchMouseEvent',{type:'mouseMoved',x:r.x,y:r.y});
await sleep(900);
const st = await ev(`(()=>{const e=document.querySelector(${JSON.stringify(SEL)});const c=getComputedStyle(e);return {shadow:c.boxShadow,transform:c.transform,btn:getComputedStyle(e).getPropertyValue('--hm-glow').trim()}})()`);
console.log(JSON.stringify(st));
const pad=50; const shot=await send('Page.captureScreenshot',{format:'png',clip:{x:Math.max(0,r.l-pad),y:r.t+r.sy-pad,width:r.w+2*pad,height:r.h+2*pad,scale:1}});
writeFileSync(OUT,Buffer.from(shot.data,'base64'));
ws.close(); chrome.kill(); process.exit(0);
