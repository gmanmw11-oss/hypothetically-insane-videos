const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{const a=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/a.html');await p.evaluate(()=>{draw(3);return Promise.all([PB.decode(),PN.decode(),document.fonts.ready]).then(()=>1)});
const f=async t=>Buffer.from((await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.95)},t)).split(',')[1],'base64');
fs.writeFileSync('cues.json',JSON.stringify(await p.evaluate(()=>CUES)));if(a[0]=='s'){for(const t of a.slice(1))fs.writeFileSync(`s_${String(t).padStart(5,'0')}.jpg`,await f(+t))}
else{const [i,s,e]=[a[1],+a[2],+a[3]];const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','17','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`p${i}.mp4`],{stdio:['pipe',1,2]});
for(let n=s;n<e;n++){if(!ff.stdin.write(await f(n/30)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close()})()
