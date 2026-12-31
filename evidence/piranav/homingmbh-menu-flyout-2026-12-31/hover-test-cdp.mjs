// usage: node hover.mjs <width> <outPng>
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const [W, OUT] = [parseInt(process.argv[2]), process.argv[3]];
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
const rect = sel => ev(`(()=>{const a=[...document.querySelectorAll('.horizontal-list a')].find(x=>x.textContent.trim().startsWith(${JSON.stringify(sel)}));if(!a)return null;a.scrollIntoViewIfNeeded&&0;const r=a.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2,w:r.width,h:r.height}})()`);
const move = async p => { for (let k = 0; k < 6; k++) { await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: p.x + k, y: p.y }); await sleep(80); } };
const res = {};
for (const [top, sub] of [['Transformatoren', 'Normale Transformatoren'], ['Leuchten', 'Pendelleuchten']]) {
  const t = await rect(top); if (!t) { res[top] = 'top link not found'; continue; }
  await move(t); await sleep(700);
  const s = await rect(sub); res[top + '>submenu'] = s;
  if (!s || !s.w) continue;
  await move(s); await sleep(700);
  res[sub + '>flyout'] = await ev(`(()=>{const a=[...document.querySelectorAll('.horizontal-list a.level-1')].find(x=>x.textContent.trim().startsWith(${JSON.stringify(sub)}));const u=a&&a.parentElement.querySelector(':scope>.subLinks');if(!u)return 'no ul';const c=getComputedStyle(u);const r=u.getBoundingClientRect();return {opacity:c.opacity,visibility:c.visibility,display:c.display,x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height),hoverMatches:a.parentElement.matches(':hover')}})()`);
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  writeFileSync(OUT.replace('.png', '-' + top + '.png'), Buffer.from(shot.data, 'base64'));
  await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: 5, y: 880 }); await sleep(800);
}
console.log(W, JSON.stringify(res));
ws.close(); chrome.kill();
process.exit(0);
