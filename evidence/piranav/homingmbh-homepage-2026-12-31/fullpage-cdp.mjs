import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const W=parseInt(process.argv[2]), OUT=process.argv[3], URL=process.argv[4]||'https://homingmbh.de/';
const port=9300+Math.floor(Math.random()*500);
const chrome=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new',`--remote-debugging-port=${port}`,`--window-size=${W},900`,'--user-data-dir='+process.env.TEMP+'/hovprof'+port,'about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let ws; for(let i=0;i<40;i++){try{const j=await (await fetch(`http://127.0.0.1:${port}/json`)).json();const p=j.find(t=>t.type==='page');if(p){ws=new WebSocket(p.webSocketDebuggerUrl);break}}catch{}await sleep(250)}
await new Promise(r=>ws.onopen=r); let id=0; const pend={};
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m.result);delete pend[m.id]}};
const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
const ev=async e=>(await send('Runtime.evaluate',{expression:e,returnByValue:true})).result.value;
await send('Page.enable'); await send('Emulation.setDeviceMetricsOverride',{width:W,height:900,deviceScaleFactor:1,mobile:W<768});
await send('Page.navigate',{url:URL+(URL.includes('?')?'&':'?')+'nc='+Date.now()}); await sleep(8000);
// scroll through to trigger lazy loading, dismiss cookie banner
await ev(`(()=>{const b=[...document.querySelectorAll('button,a')].find(x=>x.textContent.trim()==='Verstanden');b&&b.click();return 1})()`);
const H=await ev('document.documentElement.scrollHeight');
for(let y=0;y<H;y+=700){await ev(`window.scrollTo(0,${y})`);await sleep(350)}
await ev('window.scrollTo(0,0)'); await sleep(1500);
const H2=await ev('document.documentElement.scrollHeight');
const secs=await ev(`[...document.querySelectorAll('main .shopify-section, #MainContent > .shopify-section, main > div')].map(s=>{const r=s.getBoundingClientRect();return (s.id||s.className).slice(0,60)+' y='+Math.round(r.y+scrollY)+' h='+Math.round(r.height)}).join('\n')`);
const shot=await send('Page.captureScreenshot',{format:'jpeg',quality:70,captureBeyondViewport:true,clip:{x:0,y:0,width:W,height:H2,scale:W<768?1:0.6}});
writeFileSync(OUT,Buffer.from(shot.data,'base64')); console.log('height',H2); console.log(secs);
ws.close(); chrome.kill(); process.exit(0);
