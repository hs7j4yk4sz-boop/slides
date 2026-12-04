/* Modern FAIR PLAY machine concept models, rendered as transparent cut-outs. Units: metres. */
(function(){
  const Y=0xF6B800, INK=0x1b1b1b, CREAM=0xF4F1EA, BLUE=0x1442B2;
  const lin=c=>new THREE.Color(c).convertSRGBToLinear();
  const std=(c,o)=>new THREE.MeshStandardMaterial(Object.assign({color:lin(c),roughness:.72,metalness:.02},o||{}));
  const M={ y:std(Y), ink:std(INK,{roughness:.6}), cream:std(CREAM), blue:std(BLUE), grey:std(0x9aa0a6,{metalness:.55,roughness:.35}),
            glass:new THREE.MeshStandardMaterial({color:lin(0xcfe6ff),transparent:true,opacity:.13,roughness:.1,metalness:.1,side:THREE.DoubleSide,depthWrite:false}),
            glowY:new THREE.MeshBasicMaterial({color:lin(0xFFD23A)}), glowW:new THREE.MeshBasicMaterial({color:lin(0xFFF7DC)}) };
  const loader=new THREE.TextureLoader();
  const TEX={};
  window.loadDragons=function(names){ return Promise.all(names.map(n=>new Promise(res=>loader.load('http://assets.local/'+n+'.png',t=>{t.encoding=THREE.sRGBEncoding;t.anisotropy=8;TEX[n]=t;res();})))); };

  function rrShape(w,h,r){ const s=new THREE.Shape(); s.moveTo(r,0); s.lineTo(w-r,0); s.quadraticCurveTo(w,0,w,r); s.lineTo(w,h-r); s.quadraticCurveTo(w,h,w-r,h); s.lineTo(r,h); s.quadraticCurveTo(0,h,0,h-r); s.lineTo(0,r); s.quadraticCurveTo(0,0,r,0); return s; }
  /* box with soft vertical edges; x,y,z = min corner */
  function rbox(g,w,h,d,x,y,z,mat,r){ r=Math.min(r==null?0.03:r,w/2-0.001,d/2-0.001); const geo=new THREE.ExtrudeGeometry(rrShape(w,d,r),{depth:h,bevelEnabled:false,curveSegments:6}); geo.rotateX(-Math.PI/2); const m=new THREE.Mesh(geo,mat); m.position.set(x,y,z+d); g.add(m); return m; }
  function box(g,w,h,d,x,y,z,mat){ const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat); m.position.set(x+w/2,y+h/2,z+d/2); g.add(m); return m; }
  function canvasTex(w,h,draw){ const c=document.createElement('canvas'); c.width=w; c.height=h; draw(c.getContext('2d'),w,h); const t=new THREE.CanvasTexture(c); t.encoding=THREE.sRGBEncoding; t.anisotropy=8; return t; }
  function signTex(txt,bg,fg){ return canvasTex(1024,300,(k,w,h)=>{ k.fillStyle=bg||'#FFF7DC'; k.fillRect(0,0,w,h); let fs=210; k.font='400 '+fs+'px Anton'; const tw=k.measureText(txt).width; if(tw>w*.86){ fs*=w*.86/tw; k.font='400 '+fs+'px Anton'; } k.fillStyle=fg||'#0B0B0B'; k.textAlign='center'; k.textBaseline='middle'; k.fillText(txt,w/2,h/2+fs*.05); }); }
  /* lightbox sign facing +z: yellow rim, lit face with text. x,y = bottom-left, z = front of support */
  function sign(g,txt,w,h,x,y,z,opt){ opt=opt||{}; const r=h*.32;
    const rim=new THREE.Mesh(new THREE.ExtrudeGeometry(rrShape(w,h,r),{depth:.1,bevelEnabled:false,curveSegments:10}),opt.rim||M.y); rim.position.set(x,y,z-.02); g.add(rim);
    const face=new THREE.Mesh(new THREE.ShapeGeometry(rrShape(w-.06,h-.06,r*.8),10),new THREE.MeshBasicMaterial({map:signTex(txt,opt.bg,opt.fg)}));
    const uv=face.geometry.attributes.uv; for(let i=0;i<uv.count;i++){ uv.setXY(i,uv.getX(i)/(w-.06),uv.getY(i)/(h-.06)); }
    face.position.set(x+.03,y+.03,z+.081); g.add(face); return rim; }
  /* flat decal (dragon) on a face. plane w x h centred at (cx,cy,cz), rotY */
  function decal(g,name,maxW,maxH,cx,cy,cz,rotY){ const t=TEX[name], a=t.image.width/t.image.height; let w=maxW,h=w/a; if(h>maxH){ h=maxH; w=h*a; }
    const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false})); m.position.set(cx,cy,cz); m.rotation.y=rotY||0; m.renderOrder=3; g.add(m); return m; }
  /* the wrap zone: an ink panel inset on a side wall facing +x. z0,y0 = its lower back corner */
  function wrap(g,w,h,x,y0,z0){ const m=new THREE.Mesh(new THREE.ShapeGeometry(rrShape(w,h,.05),8),M.ink); m.rotation.y=Math.PI/2; m.position.set(x,y0,z0+w); g.add(m); return m; }
  /* highlighted words on a side wall facing +x: ink Anton on a yellow marker band */
  function hl(g,txt,w,x,cy,cz,tilt){ const t=canvasTex(1024,230,(k,W,H)=>{ k.fillStyle='#F6B800'; k.fillRect(0,0,W,H); let fs=176; k.font='400 '+fs+'px Anton'; const tw=k.measureText(txt).width; if(tw>W*.9){ fs*=W*.9/tw; k.font='400 '+fs+'px Anton'; } k.fillStyle='#0B0B0B'; k.textAlign='center'; k.textBaseline='middle'; k.fillText(txt,W/2,H/2+fs*.05); });
    const m=new THREE.Mesh(new THREE.PlaneGeometry(w,w*230/1024),new THREE.MeshBasicMaterial({map:t})); m.position.set(x,cy,cz); m.rotation.y=Math.PI/2; m.rotateZ(tilt==null?.07:tilt); m.renderOrder=6; g.add(m); return m; }
  function curtain(g,w,h,cx,cy,cz,mat,folds){ const geo=new THREE.PlaneGeometry(w,h,72,8), p=geo.attributes.position; for(let i=0;i<p.count;i++){ const u=p.getX(i)/w+.5, v=p.getY(i)/h+.5; p.setZ(i,Math.sin(u*Math.PI*(folds||10))*(.02+.012*(1-v))); } geo.computeVertexNormals(); const m=new THREE.Mesh(geo,mat); m.position.set(cx,cy,cz); g.add(m); return m; }
  function screenTex(kind){ return canvasTex(512,384,(k,w,h)=>{ const gr=k.createLinearGradient(0,0,w,h); gr.addColorStop(0,'#1442B2'); gr.addColorStop(1,'#0B1E5C'); k.fillStyle=gr; k.fillRect(0,0,w,h);
      k.fillStyle='#F6B800'; if(kind==='play'){ for(let i=0;i<9;i++){ k.fillRect(40+i*50,300-((i*37)%140),34,34); } k.font='400 120px Anton'; k.textAlign='center'; k.fillText('PLAY',w/2,170); }
      else { k.beginPath(); k.arc(w/2,150,70,0,7); k.fill(); k.beginPath(); k.ellipse(w/2,330,120,90,0,Math.PI,0); k.fill(); } }); }

  /* ---------- 1. photo booth: rolling totem façade, curtain, wrapped side ---------- */
  function photobooth(){ const g=new THREE.Group(), W=1.2,L=1.8,H=2.0;
    rbox(g,W,.08,L,0,0,0,M.ink,.04);
    box(g,W,H,.03,0,.08,0,M.y);                         // back
    box(g,.03,H,L,0,.08,0,M.y);                         // left side
    box(g,.03,H,L,W-.03,.08,0,M.y);                     // right side, with the wrap zone
    wrap(g,L-.2,H-.2,W+.002,.18,.1); decal(g,'dragon-art-fun-fair',1.36,1.3,W+.005,1.26,L/2,Math.PI/2); hl(g,'YOUR NAME',1.3,W+.008,.5,L/2);
    box(g,W,.04,L,0,H+.08,0,M.y);                       // roof
    box(g,W,.16,.03,0,H-.08,L-.03,M.y);                 // front band
    rbox(g,.6,1.84,.3,.03,.08,L-.3,M.cream,.03);        // totem
    const sc=new THREE.Mesh(new THREE.PlaneGeometry(.34,.34),new THREE.MeshBasicMaterial({map:screenTex('face')})); sc.position.set(.33,1.42,L+.012); g.add(sc);
    rbox(g,.4,.4,.02,.13,1.22,L-.012,M.ink,.008);
    rbox(g,.12,.17,.05,.27,.92,L-.01,M.ink,.01); box(g,.09,.07,.004,.285,1.0,L+.04,M.glowY);
    box(g,.2,.025,.01,.23,.78,L,M.ink); const pr=box(g,.15,.09,.004,.255,.7,L+.012,M.cream); pr.rotation.x=.25;
    curtain(g,.55,1.86,.03+.6+.27,.08+.93,L-.05,M.blue,9);
    sign(g,'YOUR NAME',1.16,.36,.02,H+.14,L-.1);
    box(g,W+.004,.02,.02,-.002,H+.06,L,M.glowW);        // light line under the roof
    return g; }

  /* ---------- 2. arcade cabinet ---------- */
  function arcade(o){ o=o||{}; const g=new THREE.Group(), W=.7;
    const s=new THREE.Shape(); [[0,0],[.62,0],[.62,.8],[.74,.9],[.74,.98],[.5,1.05],[.42,1.5],[.56,1.56],[.56,1.8],[0,1.8]].forEach((p,i)=>i?s.lineTo(p[0],p[1]):s.moveTo(p[0],p[1]));
    const geo=new THREE.ExtrudeGeometry(s,{depth:W,bevelEnabled:false}); geo.rotateY(-Math.PI/2);
    const body=new THREE.Mesh(geo,[M.y,M.y]); body.position.set(W,0,0); g.add(body);
    const si=new THREE.Shape(); [[.05,.06],[.57,.06],[.57,.82],[.66,.9],[.66,.96],[.46,1.02],[.37,1.52],[.5,1.6],[.5,1.74],[.05,1.74]].forEach((p,i)=>i?si.lineTo(p[0],p[1]):si.moveTo(p[0],p[1]));
    const ins=new THREE.Mesh(new THREE.ShapeGeometry(si),M.ink); ins.rotation.y=-Math.PI/2; ins.scale.z=-1; ins.position.set(W+.002,0,0); ins.material=M.ink.clone(); ins.material.side=THREE.DoubleSide; g.add(ins);
    if(!o.plain){ decal(g,'dragon-hackathon-ai-day',.5,1.1,W+.005,.9,.3,Math.PI/2); hl(g,'YOUR GAME',.5,W+.008,.36,.31); }
    const tilt=-Math.atan2(.08,.45);
    const bez=new THREE.Mesh(new THREE.PlaneGeometry(.6,.44),M.ink); bez.position.set(W/2,1.275,.462); bez.rotation.x=tilt; g.add(bez);
    const sc=new THREE.Mesh(new THREE.PlaneGeometry(.52,.37),new THREE.MeshBasicMaterial({map:screenTex('play')})); sc.position.set(W/2,1.275,.466); sc.rotation.x=tilt; g.add(sc);
    const cp=new THREE.Group(); cp.position.set(W/2,1.018,.62); cp.rotation.x=Math.atan2(.07,.24)-Math.PI/2+Math.PI/2; g.add(cp);
    const stick=new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,.09,10),M.grey); stick.position.set(-.15,.05,0); cp.add(stick);
    const ball=new THREE.Mesh(new THREE.SphereGeometry(.03,16,12),M.blue); ball.position.set(-.15,.1,0); cp.add(ball);
    [[.02,M.cream],[.12,M.blue],[.22,M.cream]].forEach(b=>{ const k=new THREE.Mesh(new THREE.CylinderGeometry(.028,.028,.02,16),b[1]); k.position.set(b[0],.012,0); cp.add(k); });
    const mq=new THREE.Mesh(new THREE.PlaneGeometry(W-.06,.19),new THREE.MeshBasicMaterial({map:signTex(o.marquee||'YOUR GAME')})); mq.position.set(W/2,1.68,.562); g.add(mq);
    rbox(g,.3,.36,.012,.2,.2,.612,M.ink,.005); box(g,.1,.03,.004,.3,.42,.626,M.glowY);
    return g; }

  /* ---------- 3. claw machine ---------- */
  function claw(){ const g=new THREE.Group(), W=.9,D=.85;
    rbox(g,W,.86,D,0,0,0,M.y,.04);
    box(g,.03,.7,D-.14,W-.03+.001,.08,.07,M.ink); decal(g,'dragon-kawaii-summit',.5,.46,W+.004,.5,D/2,Math.PI/2); hl(g,'YOUR PRINTS',.62,W+.008,.18,D/2,.05);
    rbox(g,.34,.3,.012,.08,.1,D-.004,M.ink,.005);
    rbox(g,.3,.07,.16,.52,.72,D-.02,M.ink,.02);
    const st=new THREE.Mesh(new THREE.CylinderGeometry(.011,.011,.1,10),M.grey); st.position.set(.6,.84,D+.06); g.add(st);
    const bl=new THREE.Mesh(new THREE.SphereGeometry(.028,16,12),M.blue); bl.position.set(.6,.9,D+.06); g.add(bl);
    const bt=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.02,16),M.cream); bt.position.set(.74,.8,D+.06); g.add(bt);
    [[.0,.0],[W-.05,.0],[.0,D-.05],[W-.05,D-.05]].forEach(p=>box(g,.05,.96,.05,p[0],.86,p[1],M.cream));
    const gl=new THREE.Mesh(new THREE.BoxGeometry(W-.04,.96,D-.04),M.glass); gl.position.set(W/2,1.34,D/2); gl.renderOrder=5; g.add(gl);
    rbox(g,W,.2,D,0,1.82,0,M.ink,.04);
    sign(g,'YOUR PRINTS',W-.08,.3,.04,1.88,D-.08);
    /* prizes: rolled prints and cards */
    const cols=[M.cream,M.cream,M.y,M.blue,M.cream]; let seed=7; const rnd=()=>{ seed=(seed*16807)%2147483647; return seed/2147483647; };
    for(let i=0;i<70;i++){ const c=new THREE.Mesh(new THREE.CylinderGeometry(.022,.022,.2+rnd()*.08,10),cols[i%5]); c.rotation.set(rnd()*.5,rnd()*3.1,Math.PI/2+rnd()*.5-.25); c.position.set(.1+rnd()*(W-.2),.89+rnd()*.2*(1-Math.abs(rnd()-.5)),.1+rnd()*(D-.2)); g.add(c); }
    box(g,.012,.4,.012,W/2-.006,1.42,D/2-.006,M.grey); const hub=new THREE.Mesh(new THREE.CylinderGeometry(.04,.03,.06,12),M.grey); hub.position.set(W/2,1.4,D/2); g.add(hub);
    for(let i=0;i<3;i++){ const a=i*2.094, pg=new THREE.Mesh(new THREE.BoxGeometry(.012,.17,.02),M.grey); pg.position.set(W/2+Math.cos(a)*.055,1.3,D/2+Math.sin(a)*.055); pg.rotation.z=Math.cos(a)*.45; pg.rotation.x=-Math.sin(a)*.45; g.add(pg); }
    return g; }

  /* ---------- 4. the Oracle: a curtained cabin with a lit orb ---------- */
  function star(g,r,x,y,z){ const s=new THREE.Shape(); for(let i=0;i<10;i++){ const a=-Math.PI/2+i*Math.PI/5, rr=i%2?r*.42:r; i?s.lineTo(Math.cos(a)*rr,-Math.sin(a)*rr):s.moveTo(Math.cos(a)*rr,-Math.sin(a)*rr); } const m=new THREE.Mesh(new THREE.ShapeGeometry(s),M.glowY); m.position.set(x,y,z); g.add(m); }
  function oracle(){ const g=new THREE.Group(), W=1.1,L=1.1,H=2.0;
    rbox(g,W,.08,L,0,0,0,M.ink,.04);
    box(g,W,H,.03,0,.08,0,M.blue); box(g,.03,H,L,0,.08,0,M.blue);
    box(g,.03,H,L,W-.03,.08,0,M.blue); wrap(g,L-.2,H-.2,W+.002,.18,.1); decal(g,'dragon-ringmaster-hero',.84,1.1,W+.005,1.22,L/2,Math.PI/2); hl(g,'YOUR VOICE',.8,W+.008,.5,L/2);
    box(g,W,.04,L,0,H+.08,0,M.blue);
    box(g,.16,H,.03,0,.08,L-.03,M.blue); box(g,.16,H,.03,W-.16,.08,L-.03,M.blue); box(g,W,.3,.03,0,H-.22,L-.03,M.blue);
    [[.08,1.5,.045],[.08,1.05,.03],[W-.08,1.6,.03],[W-.08,1.2,.045],[.3,1.93,.035],[W-.3,1.93,.035],[W/2,1.96,.05]].forEach(p=>star(g,p[2],p[0],p[1],L+.002));
    curtain(g,.27,1.72,.16+.135,.08+.86,L-.06,M.y,4); curtain(g,.27,1.72,W-.16-.135,.08+.86,L-.06,M.y,4);
    box(g,W-.36,1.7,.02,.18,.08,.35,M.ink);
    rbox(g,.34,.74,.3,W/2-.17,.08,.66,M.ink,.03);
    const orb=new THREE.Mesh(new THREE.SphereGeometry(.15,28,20),M.glowW); orb.position.set(W/2,1.0,.81); g.add(orb);
    const halo=new THREE.Mesh(new THREE.SphereGeometry(.24,28,20),new THREE.MeshBasicMaterial({color:lin(0xFFD23A),transparent:true,opacity:.3,depthWrite:false})); halo.position.copy(orb.position); g.add(halo);
    sign(g,'THE ORACLE',W-.04,.36,.02,H+.14,L-.1);
    return g; }

  /* ---------- 5-7. three artist rides, in ink stands (they sit on a yellow slide) ---------- */
  function stand(g,W,D,H,txt){ rbox(g,W,.08,D,0,0,0,M.ink,.04); box(g,W,H,.03,0,.08,0,M.ink); box(g,.03,H,D,0,.08,0,M.ink); box(g,.06,H,.06,W-.06,.08,D-.06,M.ink);   /* open on the right: two walls and a post */
    box(g,W,.04,D,0,H+.08,0,M.ink); box(g,W,.2,.03,0,H-.12,D-.03,M.ink); box(g,W+.004,.02,.02,-.002,H-.14,D,M.glowW);
    sign(g,txt,Math.min(W-.2,1.5),.36,(W-Math.min(W-.2,1.5))/2,H+.14,D-.1,{rim:M.ink}); }
  function walls(g,W,D,H,tex){ const mat=new THREE.MeshBasicMaterial({map:tex});
    const b=new THREE.Mesh(new THREE.PlaneGeometry(W-.06,H-.2),mat); b.position.set(W/2,.08+(H-.2)/2,.032); g.add(b);
    const l=new THREE.Mesh(new THREE.PlaneGeometry(D-.03,H-.2),mat); l.rotation.y=Math.PI/2; l.position.set(.032,.08+(H-.2)/2,D/2); g.add(l); }
  function newsTex(){ return canvasTex(1024,1024,(k,W,H)=>{ k.fillStyle='#d9d4c6'; k.fillRect(0,0,W,H); let sd=11; const r=()=>{ sd=(sd*16807)%2147483647; return sd/2147483647; };
      for(let i=0;i<34;i++){ k.save(); k.translate(r()*W,r()*H); k.rotate((r()-.5)*.5); const w=170+r()*120,h=220+r()*120; k.fillStyle=i%7===0?'#F6B800':'#F4F1EA'; k.fillRect(-w/2,-h/2,w,h); k.strokeStyle='rgba(0,0,0,.25)'; k.strokeRect(-w/2,-h/2,w,h);
        k.fillStyle='#0B0B0B'; k.fillRect(-w/2+12,-h/2+12,w-24,26); if(i%3===0){ k.fillStyle='#1442B2'; k.fillRect(-w/2+12,-h/2+50,w*.5,h*.3); }
        k.fillStyle='rgba(11,11,11,.55)'; for(let y=-h/2+(i%3===0?50+h*.3+10:52);y<h/2-12;y+=11){ k.fillRect(-w/2+12,y,(w-24)*(.6+r()*.4),4); } k.restore(); } }); }
  function cityTex(){ return canvasTex(1024,820,(k,W,H)=>{ const gr=k.createLinearGradient(0,0,0,H); gr.addColorStop(0,'#0B1E5C'); gr.addColorStop(.75,'#1442B2'); gr.addColorStop(1,'#4F7BFF'); k.fillStyle=gr; k.fillRect(0,0,W,H);
      let sd=5; const r=()=>{ sd=(sd*16807)%2147483647; return sd/2147483647; };
      for(let x=200;x<830;){ const w=40+r()*70,h=180+r()*330; k.fillStyle='#0B0B0B'; k.fillRect(x,H-140-h,w,h+140); k.fillStyle='#F6B800'; for(let yy=H-150-h+14;yy<H-170;yy+=22){ for(let xx=x+8;xx<x+w-10;xx+=16){ if(r()>.45) k.fillRect(xx,yy,7,10); } } x+=w+6; }
      /* the wall, with a blasted hole */
      k.beginPath(); k.rect(0,0,W,H); const cx=W/2,cy=H/2+10; for(let i=0;i<=22;i++){ const a=i/22*Math.PI*2, rr=(i%2?250:330)+r()*40; const px=cx+Math.cos(a)*rr*1.05, py=cy+Math.sin(a)*rr*.9; i?k.lineTo(px,py):k.moveTo(px,py); } k.closePath();
      k.fillStyle='#8f8b82'; k.fill('evenodd'); k.save(); k.clip('evenodd'); k.strokeStyle='rgba(0,0,0,.22)'; k.lineWidth=3; for(let y=0;y<H;y+=58){ k.beginPath(); k.moveTo(0,y); k.lineTo(W,y); k.stroke(); for(let x=(y/58%2?0:60);x<W;x+=120){ k.beginPath(); k.moveTo(x,y); k.lineTo(x,y+58); k.stroke(); } } k.restore(); }); }
  function tvTex(i){ return canvasTex(256,192,(k,W,H)=>{ const c=['#F4F1EA','#F6B800','#1442B2','#0B0B0B','#4F7BFF','#FFD23A']; if(i%3===0){ for(let j=0;j<6;j++){ k.fillStyle=c[(j+i)%6]; k.fillRect(j*W/6,0,W/6+1,H); } }
      else if(i%3===1){ k.fillStyle='#0B1E5C'; k.fillRect(0,0,W,H); for(let y=0;y<H;y+=12){ k.fillStyle=c[(y/12+i)%6|0]; k.fillRect(((y*37+i*53)%120),y,60+((y*13)%90),7); } }
      else { k.fillStyle='#F6B800'; k.fillRect(0,0,W,H); k.fillStyle='#0B0B0B'; k.beginPath(); k.ellipse(W/2,H/2,74,46,0,0,7); k.fill(); k.fillStyle='#F4F1EA'; k.beginPath(); k.arc(W/2,H/2,22,0,7); k.fill(); } }); }
  function newsarcade(){ const g=new THREE.Group(), W=1.9,D=1.3,H=2.1; stand(g,W,D,H,"TODAY'S LEVEL"); walls(g,W,D,H,newsTex());
    const a=arcade({plain:true,marquee:'PLAY'}); a.scale.setScalar(.92); a.position.set(.62,.08,.3); g.add(a); return g; }
  function blast(){ const g=new THREE.Group(), W=1.9,D=1.3,H=2.1; stand(g,W,D,H,'PUSH TO BLAST');
    const b=new THREE.Mesh(new THREE.PlaneGeometry(W-.06,H-.2),new THREE.MeshBasicMaterial({map:cityTex()})); b.position.set(W/2,.08+(H-.2)/2,.032); g.add(b);
    const l=new THREE.Mesh(new THREE.PlaneGeometry(D-.03,H-.2),std(0x8f8b82)); l.rotation.y=Math.PI/2; l.position.set(.032,.08+(H-.2)/2,D/2); g.add(l);
    rbox(g,.42,.4,.3,.75,.08,.82,M.y,.03); box(g,.42,.05,.3,.75,.3,.82,M.ink);
    const rod=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,.34,12),M.grey); rod.position.set(.96,.65,.97); g.add(rod);
    const bar=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.36,14),M.ink); bar.rotation.z=Math.PI/2; bar.position.set(.96,.83,.97); g.add(bar);
    let sd=3; const r=()=>{ sd=(sd*16807)%2147483647; return sd/2147483647; }; for(let i=0;i<14;i++){ const s=.05+r()*.09, c=box(g,s,s*.7,s,.3+r()*1.2,.08,.08+r()*.4,std(0x8f8b82)); c.rotation.y=r()*3; }
    return g; }
  function ghost(){ const g=new THREE.Group(), W=1.9,D=1.3,H=2.1; stand(g,W,D,H,'GHOST TRAIN');
    for(let j=0;j<3;j++){ for(let i=0;i<3;i++){ const x=.12+i*.57, y=.2+j*.6; rbox(g,.52,.5,.1,x,y,.03,M.ink,.02); const sc=new THREE.Mesh(new THREE.PlaneGeometry(.46,.4),new THREE.MeshBasicMaterial({map:tvTex(i+j*3)})); sc.position.set(x+.26,y+.25,.134); g.add(sc); } }
    for(let j=0;j<3;j++){ for(let i=0;i<2;i++){ const sc=new THREE.Mesh(new THREE.PlaneGeometry(.44,.4),new THREE.MeshBasicMaterial({map:tvTex(i*2+j+4)})); sc.rotation.y=Math.PI/2; sc.position.set(.034,.45+j*.6,.5+i*.5); g.add(sc); } }
    rbox(g,.95,.34,.6,.55,.14,.52,M.y,.12); rbox(g,.5,.3,.5,.62,.4,.57,M.blue,.06); rbox(g,.3,.18,.56,1.16,.4,.54,M.y,.08); box(g,.2,.02,.02,1.2,.5,1.125,M.glowW);
    [[.7,.5],[1.32,.5],[.7,1.14],[1.32,1.14]].forEach(p=>{ const w=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,.06,18),M.ink); w.rotation.x=Math.PI/2; w.position.set(p[0],.17,p[1]); g.add(w); });
    return g; }

  window.MACHINES={photobooth,arcade,claw,oracle,newsarcade,blast,ghost};
  window.renderMachine=function(name,pxH){
    const g=MACHINES[name](); const scene=new THREE.Scene();
    scene.add(new THREE.HemisphereLight(0xffffff,0x9a8c6a,.9));
    const key=new THREE.DirectionalLight(0xffffff,.72); key.position.set(2.5,5,6); scene.add(key);
    const fill=new THREE.DirectionalLight(0xfff0d0,.36); fill.position.set(6,2,1); scene.add(fill);
    scene.add(g);
    const bb=new THREE.Box3().setFromObject(g), c=bb.getCenter(new THREE.Vector3()), sz=bb.getSize(new THREE.Vector3());
    const dir=new THREE.Vector3(.78,.3,1).normalize(), fov=20;
    const cam=new THREE.PerspectiveCamera(fov,1,.1,100); cam.position.copy(c).addScaledVector(dir,14); cam.lookAt(c); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
    /* fit: project the 8 corners, then set a tight orthographic-like crop through aspect and distance */
    let minX=1e9,maxX=-1e9,minY=1e9,maxY=-1e9; for(let i=0;i<8;i++){ const p=new THREE.Vector3(i&1?bb.max.x:bb.min.x,i&2?bb.max.y:bb.min.y,i&4?bb.max.z:bb.min.z).project(cam); minX=Math.min(minX,p.x); maxX=Math.max(maxX,p.x); minY=Math.min(minY,p.y); maxY=Math.max(maxY,p.y); }
    const aspect=(maxX-minX)/(maxY-minY), H=pxH||1600, W=Math.round(H*aspect*1.04);
    const r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true}); r.setPixelRatio(1); r.setSize(W,Math.round(H*1.04)); r.outputEncoding=THREE.sRGBEncoding; r.setClearColor(0x000000,0);
    cam.aspect=W/(H*1.04); const k=(maxY-minY)/2*1.04; cam.fov=2*Math.atan(Math.tan(fov*Math.PI/360)*k)*180/Math.PI;
    const mid=new THREE.Vector3((minX+maxX)/2,(minY+maxY)/2,.5).unproject(cam); cam.lookAt(mid); cam.updateProjectionMatrix();
    r.render(scene,cam); return r.domElement.toDataURL('image/png');
  };
})();
