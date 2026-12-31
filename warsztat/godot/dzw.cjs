const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs'),{execFileSync}=require('child_process');
const src=fs.readFileSync('/root/w/mod/siodmy-stopien/dzwiek/muzyka.js','utf8'),D='/root/w/gra/dzwiek/',T='/tmp/wav/';
const J=[];const BPM={komisariat:60,sadowa:54,willa:70,cmentarz:50},RA={komisariat:.04,sadowa:.045,willa:.025,cmentarz:.12};
for(const r in BPM){const L=24*4*60/BPM[r];J.push(['muzyka/muzyka_'+r,'',L+5,{room:r,mus:L-.01,loop:L}]);J.push(['muzyka/tlo_'+r,'',12,{room:r,rain:RA[r],hum:.006,loop:10}])}
for(let i=1;i<3;i++)J.push(['odglosy/glos_P'+i,`snd.talk('P')`,.8,{}]);
J.push(['odglosy/fortepian','[62,65,69,72].forEach((m,i)=>{const o=window.OO;snd.nuta(m)})',3.5,{nut:1}]);
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file:///root/w/narz/dzw.html');
for(const [k,js0,l,o] of J){let js=js0,s2=src;if(o.nut){s2=src.replace("tone(mtf(m), { t: c.currentTime, v: 0.16","tone(mtf(m), { t: c.currentTime + window.NN, v: 0.16");if(s2==src)throw 1;js='[62,65,69,72].forEach((m,i)=>{window.NN=i*.26;snd.nuta(m)})'}
const s=Buffer.from(await p.evaluate(([a,b,c,d])=>mk(a,b,c,d),[s2,js,l,o]),'base64');let x=new Int16Array(s.buffer,s.byteOffset,s.length/2);
if(o.loop){const N=Math.round(o.loop*44100)*2,y=Int16Array.from(x.subarray(0,N));if(k.includes('muzyka_'))for(let j=N;j<x.length;j++)y[j-N]=Math.max(-32768,Math.min(32767,y[j-N]+x[j]));else{const F=44100*2;for(let j=0;j<F;j++){const t=j/F;y[j]=x[j]*Math.sqrt(t)+x[N+j]*Math.sqrt(1-t)}}x=y}
let pk=0;for(const v of x)pk=Math.max(pk,Math.abs(v));const w=T+k.replace('/','_')+'.raw';fs.writeFileSync(w,Buffer.from(x.buffer,x.byteOffset,x.byteLength));execFileSync('ffmpeg',['-y','-loglevel','error','-f','s16le','-ar','44100','-ac','2','-i',w,'-c:a','libvorbis','-q:a',o.loop?'5':'4',D+k+'.ogg']);console.log(k,(pk/32767).toFixed(2))}await b.close()})();
