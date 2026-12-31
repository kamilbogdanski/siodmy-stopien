import re
def R(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
g='/tmp/mh/game/'
s=open(g+'head.html').read(); i=s.index('<div id="title">'); j=s.index('<div id="fade">',i)
s=s[:i]+'''<div id="title" class="gate"><canvas id="film"></canvas><div id="shade"></div><p id="gate">Kliknij, aby zacząć</p><h1 id="logo" aria-label="Siódmy stopień"></h1><p id="cap" aria-live="polite"></p><button id="skip">Pomiń</button><nav id="menu"><button id="cont" style="display:none">Kontynuuj<small></small></button><button id="start" disabled><span>Nowe śledztwo</span></button><button id="mE">Zakończenia<small></small></button><button id="mH">Jak grać</button><button id="mF">Obejrzyj czołówkę</button><button id="mS">Dźwięk<small></small></button></nav></div><div class="scr" id="mk"><header><h2></h2><button class="x" data-m>Zamknij</button></header><div class="body"></div></div>'''+s[j:]
s=s.replace('<title>Akta ECHO-4</title>','<title>Siódmy stopień</title>').replace('noir detective game akta echo-4 kroki na mokrym asfalcie śledztwo','siódmy stopień noir detective game śledztwo detektyw akta echo-4')
open(g+'head.html','w').write(s)
s=open(g+'story.js').read(); i=s.index("$('#title').style.backgroundImage"); j=s.index("window.addEventListener('contextmenu'",i)
s=s[:i]+"""$('#fade').style.opacity=0;$('#start').disabled=false;
const begin=async(g)=>{snd.init();snd.cine('end');G=g;$('#fade').style.opacity=1;await wait(500);film.stop();$('#title').remove();await go(G.room,{quiet:1})};$('#start').onclick=()=>{const b=$('#start');if(load()&&!b.classList.contains('ask')){b.classList.add('ask');b.firstChild.textContent='Zacząć od nowa? Zapis zniknie';snd.click();setTimeout(bezZapisu,4000);return}begin(fresh())};$('#cont').onclick=()=>begin(load());"""+s[j:]
s=s.replace("window.GAME={","window.GAME={menu,czolowka,film,"); open(g+'story.js','w').write(s)
R(g+'engine.js',[("const k=e.key.toLowerCase();keys[k]=1;","const k=e.key.toLowerCase();if(!G)return;keys[k]=1;")])
R(g+'film.js',[("„Miał pan przyjść sam.”","„Spóźnił się pan.”")])
R(g+'build.py',[("open('engine.js').read()+open('story.js').read()","open('engine.js').read()+open('film.js').read()+open('story.js').read()"),("A=dict(rooms={},ch={},por={},clue={},th={})","A=dict(rooms={},ch={},por={},clue={},th={},film={})"),("h=open('head.html').read();","""for k in 'budka klatka ciemno kreda biuro'.split():
    A['film'][k]=w(Image.open(P+f'film/{k}.png').convert('RGB').resize((1360,765)),80)
    if k!='ciemno': A['film'][k+'_z']=w(Image.open(P+f'film/{k}_z.png').convert('L').resize((680,383)),70)
for k in('t_cien','t_swiatlo'): A['film'][k]=w(Image.open(P+f'film/{k}.png').resize((1360,765)),84)
h=open('head.html').read();""")])
R(g+'audio.js',[("function sched(){if(!c)return;","let kino=0;function sched(){if(!c)return;if(kino){tn=c.currentTime+.4;return}"),("ending(){if(c)","""cine(k){if(!c)return;const t=c.currentTime,pad=(ms,d,v)=>ms.forEach(m=>{tone(mtf(m),{t,ty:'sawtooth',v:v*.5,a:d*.45,d:d*.55,w:.9});tone(mtf(m)*1.004,{t,ty:'triangle',v,a:d*.4,d:d*.6,w:.9})});
if(k=='start'){kino=1;mus.gain.setTargetAtTime(.0001,t,.3);rf.frequency.setTargetAtTime(2400,t,.3);rg.gain.setTargetAtTime(.10,t,.8);pad([38,45,57,60,65],11,.035)}
if(k=='end'){kino=0;bar=0;tn=t+.5;room='biuro';mus.gain.cancelScheduledValues(t);mus.gain.setTargetAtTime(.95,t,1.2);rf.frequency.setTargetAtTime(900,t,.8);rg.gain.setTargetAtTime(.045,t,.8)}
if(k=='dial'){[0,.62,1.05].forEach((q,i)=>{for(let j=0;j<5-i;j++)noise({t:t+q+j*.055,f:2600,q:3,v:.05,d:.03,w:.3})});horn(69,t+3,2.2,.07);pad([34,53,58,62],8,.035)}
if(k=='thunder'){noise({f:160,to:60,q:.5,v:.5,a:.05,d:2.6,ty:'lowpass',w:.6});noise({f:900,to:200,v:.12,a:.01,d:.9,w:.6})}
if(k=='creak'){const o=c.createOscillator(),f=c.createBiquadFilter(),g=c.createGain();o.type='sawtooth';o.frequency.setValueAtTime(74,t);[96,82,118,101,140,120].forEach((q,i)=>o.frequency.linearRampToValueAtTime(q,t+.07*(i+1)));f.type='bandpass';f.Q.value=7;f.frequency.setValueAtTime(900,t);f.frequency.linearRampToValueAtTime(1700,t+.45);env(g,t,.04,.34,.5);o.connect(f);f.connect(g);con(g,.6);o.start(t);o.stop(t+.7)}
if(k=='photo'){noise({f:4200,q:.6,v:.16,d:.05,w:.4});tone(5200,{t:t+.05,v:.02,a:.02,d:1.1,to:9000,w:.3});noise({t:t+.12,f:1800,v:.08,d:.06,w:.4})}
if(k=='lighter'){noise({f:3800,q:.8,v:.16,d:.04,w:.3});noise({t:t+.14,f:5200,q:.7,v:.2,d:.09,w:.3});noise({t:t+.2,f:900,q:.6,v:.07,a:.05,d:.9,w:.3})}
if(k=='sting'){tone(mtf(26),{ty:'sawtooth',v:.2,a:.01,d:3.4,w:.6});noise({f:200,v:.35,d:.4});pad([50,57,60,65,69],5,.05);horn(74,t+.15,1.1,.13);horn(77,t+1.5,.5,.11);horn(76,t+2.1,2.2,.13)}},
ending(){if(c)""")])
s=open(g+'style.css').read()
s='\n'.join(l for l in s.split('\n') if not l.startswith('#title')); s=re.sub(r"#title img\{[^}]*\}","",s)
s+='''
#title{position:fixed;inset:0;z-index:50;background:#030203;overflow:hidden}#film{position:absolute;left:0;right:0;width:100%;top:9vh;height:82vh;display:block}#title.menu #film{top:0;height:100%}#title.gate #film{visibility:hidden}#title.gate{cursor:pointer}
#shade{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity 1.2s;background:linear-gradient(90deg,#030203f0 8%,#030203b3 34%,#03020300 62%),linear-gradient(#03020300 70%,#030203cc)}#title.menu #shade{opacity:1}
#gate{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;font:400 20px/1.4 var(--type);color:var(--ink);animation:gt 2.4s ease-in-out infinite alternate}@keyframes gt{from{opacity:.45}}#title:not(.gate) #gate{display:none}
#cap{position:absolute;left:24px;right:24px;bottom:calc(9vh + 22px);text-align:center;font:italic 400 clamp(19px,2.1vw,27px)/1.45 var(--film);color:#f3ead6;text-shadow:0 2px 10px #000,0 0 3px #000;opacity:0;transition:opacity .25s}#cap.on{opacity:1}#cap.big{bottom:auto;top:50%;transform:translateY(-50%);font:700 clamp(28px,3.6vw,48px)/1.2 var(--big)}#cap.type{font:400 clamp(18px,1.8vw,23px)/1.4 var(--type)}
#skip{position:absolute;right:calc(16px + env(safe-area-inset-right,0px));bottom:max(calc(4.5vh - 24px),calc(4px + var(--sb)));min-height:48px;padding:0 10px;font:400 16px/48px var(--type);color:var(--dim);display:none}#title.film #skip{display:block}
#logo{position:absolute;font:700 clamp(54px,9.6vw,148px)/.86 var(--big);letter-spacing:-.012em;color:var(--ink);opacity:0;pointer-events:none;text-shadow:0 4px 30px #000a}#logo.on{opacity:1}#logo .n1{display:block}#logo .n2{display:block;padding-left:.32em;white-space:nowrap}#logo i{font-style:normal;display:inline-block;position:relative;top:calc(var(--i)*.085em);opacity:0}
#logo.s1 i:nth-child(-n+1),#logo.s2 i:nth-child(-n+2),#logo.s3 i:nth-child(-n+3),#logo.s4 i:nth-child(-n+4),#logo.s5 i:nth-child(-n+5),#logo.s6 i:nth-child(-n+6),#logo.s7 i{opacity:1}#logo i:last-child{color:var(--red);transform-origin:12% 92%;transform:translateY(.13em) rotate(17deg)}#logo.s7:not(.st) i:last-child{animation:spad .62s cubic-bezier(.5,0,.9,.6) both}@keyframes spad{0%,38%{transform:none}62%{transform:rotate(5deg)}100%{transform:translateY(.13em) rotate(17deg)}}
#title.film #logo{right:6vw;top:26vh}#title.menu #logo{left:max(28px,6vw);top:8vh;font-size:clamp(50px,min(8.4vw,15vh),124px)}
#menu{position:absolute;left:max(28px,6vw);bottom:max(6vh,calc(16px + var(--sb)));width:min(400px,calc(100vw - 56px));display:none;flex-direction:column}#title.menu #menu{display:flex}
#menu button{position:relative;display:flex;align-items:baseline;justify-content:space-between;gap:16px;min-height:50px;padding:9px 14px 9px 0;text-align:left;font:700 clamp(21px,2vw,26px)/1.25 var(--big);color:#d8ccb2;transition:color .18s,padding .22s;text-shadow:0 1px 8px #000}#menu small{font:400 15px/1.3 var(--type);color:var(--dim)}
#menu button:before{content:"";position:absolute;inset:3px 0;background:linear-gradient(90deg,#ffb76838,#ffb76800);transform:skewY(-1deg) scaleX(0);transform-origin:0 50%;transition:transform .28s;z-index:-1}#menu button:focus-visible{outline:0}#menu button:focus-visible,#menu button.ask{color:var(--lamp);padding-left:16px}#menu button:focus-visible:before{transform:skewY(-1deg)}
@media(hover:hover){#menu button:hover{color:var(--lamp);padding-left:16px}#menu button:hover:before{transform:skewY(-1deg)}#skip:hover{color:var(--ink)}}
#mk{z-index:55}#mk .note b{color:#9c211b}#mk .note div p{margin-top:2px}
@media(max-aspect-ratio:1/1){#film{top:15vh;height:56vh}#title.menu #film{top:0;height:60vh}#shade{background:linear-gradient(#030203a6,#03020300 22%,#03020300 34%,#030203 60%)}#cap{bottom:13vh}#title.film #logo{right:auto;left:0;width:100%;top:73vh;text-align:center;font-size:clamp(50px,16.5vw,110px)}#title.film #logo .n2{padding-left:0}#title.menu #logo{top:auto;bottom:calc(max(3vh,12px + var(--sb)) + 324px);left:24px;font-size:clamp(48px,min(16.5vw,10vh),104px)}#menu{left:24px;bottom:calc(max(3vh,12px + var(--sb)));width:calc(100vw - 48px)}#menu button{min-height:46px;padding-top:7px;padding-bottom:7px}}
@media(max-height:520px) and (min-aspect-ratio:1/1){#title.menu #logo{top:5vh;left:auto;right:6vw;font-size:13vh}#menu{bottom:8px}#menu button{min-height:44px;padding:5px 12px 5px 0;font-size:19px}}
@media(prefers-reduced-motion:reduce){#gate,#logo i{animation:none!important}}
'''
open(g+'style.css','w').write(s)
t=open('/tmp/mh/t.cjs').read()
if 'GAME.menu' not in t: t=t.replace("{timeout:30000});try{","{timeout:30000});if(!o.intro)await p.evaluate(()=>GAME.menu());try{"); open('/tmp/mh/t.cjs','w').write(t)
