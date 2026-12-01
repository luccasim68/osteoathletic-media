// node rend.js DIR stills t1,t2 | node rend.js DIR cover | node rend.js DIR video
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{const D=path.resolve(process.argv[2]),mode=process.argv[3];const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(D,'oa.html'));for(let i=0;i<100;i++){if(await p.evaluate(()=>window.READY&&window.READY()))break;await p.waitForTimeout(200);}await p.waitForTimeout(300);
const c=await p.$('#c');
if(mode==='cover'){await p.evaluate(()=>drawCover());await c.screenshot({path:path.join(D,'cover.png')});}
else if(mode==='stills'){const ts=process.argv[4].split(',').map(Number);let i=0;for(const t of ts){await p.evaluate(t=>drawAt(t),t);await c.screenshot({path:path.join(D,`st_${String(i++).padStart(2,'0')}.jpg`),type:'jpeg',quality:80});}}
else{const dur=await p.evaluate(()=>DUR);const n=Math.round(dur*30);
 const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',path.join(D,'_v.mp4')]);
 for(let i=0;i<n;i++){await p.evaluate(t=>drawAt(t),i/30);const b=await c.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await br.close();})();
