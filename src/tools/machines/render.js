/* Renders the FAIR PLAY machine concept models (scene.js) as transparent PNG cut-outs.

     npm i three@0.128.0 playwright          # once, anywhere on NODE_PATH
     mkdir dr out                            # dr/ holds the dragons as PNG: convert media/dragons-2027/*.webp
     node src/tools/machines/render.js       # all seven, or: node render.js photobooth,arcade
     python3 src/tools/optimize_media.py out/photobooth.png fp/mod-photobooth.png

   Env: THREE_JS (path to three.min.js), DRAGONS_DIR, OUT_DIR. Needs the Anton font from Google Fonts.
   To change a sign, a colour or the words on a side panel, edit scene.js, render again, then rebuild the site. */
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
const DR=process.env.DRAGONS_DIR||path.join(__dirname,'dr'), OUT=process.env.OUT_DIR||path.join(__dirname,'out');
(async()=>{
  const three=fs.readFileSync(process.env.THREE_JS||require.resolve('three/build/three.min.js'),'utf8');
  const scene=fs.readFileSync(path.join(__dirname,'scene.js'),'utf8');
  const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const p=await b.newPage({viewport:{width:800,height:600}});
  p.on('pageerror',e=>console.log('PAGEERR',e.message)); p.on('console',m=>{ if(m.type()==='error') console.log('ERR',m.text()); });
  const PAGE='<!doctype html><html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&display=swap"></head><body><p style="font-family:Anton">x</p></body></html>';
  await p.route('http://assets.local/**',r=>{ const name=path.basename(new URL(r.request().url()).pathname); if(name==='blank.html') return r.fulfill({body:PAGE,contentType:'text/html'}); r.fulfill({body:fs.readFileSync(path.join(DR,name)),contentType:'image/png',headers:{'access-control-allow-origin':'*'}}); });
  await p.goto('http://assets.local/blank.html');
  await p.addScriptTag({content:three}); await p.addScriptTag({content:scene});
  const fontOk=await p.evaluate(async()=>{ try{ await document.fonts.load("400 100px Anton"); }catch(e){} return document.fonts.check("400 100px Anton"); });
  console.log('Anton loaded:',fontOk);
  await p.evaluate(()=>loadDragons(['dragon-art-fun-fair','dragon-hackathon-ai-day','dragon-kawaii-summit','dragon-ringmaster-hero']));
  for(const n of (process.argv[2]?process.argv[2].split(','):['photobooth','arcade','claw','oracle','newsarcade','blast','ghost'])){
    const url=await p.evaluate(n=>renderMachine(n,1500),n);
    fs.writeFileSync(path.join(OUT,n+'.png'),Buffer.from(url.split(',')[1],'base64')); console.log('ok',n);
  }
  await b.close();
})();
