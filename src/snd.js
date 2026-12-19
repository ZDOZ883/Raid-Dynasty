/* ---------- sound: everything here is synthesized, so there is nothing to download ---------- */
const SND=(()=>{let ac=null,fx,mu,nz,pref={fx:1,mu:1,vib:1},last={},song=null,tm=0;try{pref={...pref,...JSON.parse(localStorage.getItem('raid_dynasty_snd')||'{}')}}catch(e){}
const keep=()=>{try{localStorage.setItem('raid_dynasty_snd',JSON.stringify(pref))}catch(e){}};
function start(){if(ac){if(ac.state==='suspended')ac.resume();return}const C=window.AudioContext||window.webkitAudioContext;if(!C)return;try{ac=new C()}catch(e){return}
 const cp=ac.createDynamicsCompressor();cp.threshold.value=-16;cp.ratio.value=5;cp.connect(ac.destination);fx=ac.createGain();mu=ac.createGain();fx.gain.value=pref.fx?.8:0;mu.gain.value=pref.mu?.2:0;fx.connect(cp);
 /* a little room around the music */
 const d=ac.createDelay(.6),g=ac.createGain(),lp=ac.createBiquadFilter();d.delayTime.value=.27;g.gain.value=.32;lp.frequency.value=1700;mu.connect(cp);mu.connect(d);d.connect(lp);lp.connect(g);g.connect(d);g.connect(cp);
 const n=ac.sampleRate,b=ac.createBuffer(1,n,n),x=b.getChannelData(0);for(let i=0;i<n;i++)x[i]=Math.random()*2-1;nz=b;tick()}
const env=(g,t,a,d,v)=>{g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(Math.max(.0002,v),t+a);g.gain.exponentialRampToValueAtTime(.0001,t+a+d)};
/* a pitched voice that can slide, and a filtered burst of noise: every effect is built from these two */
function tone(f0,f1,d,v,type='sine',at=0,o={}){const t=ac.currentTime+at,s=ac.createOscillator(),g=ac.createGain();s.type=type;s.frequency.setValueAtTime(Math.max(20,f0),t);if(f1!==f0)s.frequency.exponentialRampToValueAtTime(Math.max(20,f1),t+d);if(o.det)s.detune.value=o.det;env(g,t,o.a||.004,d,v);let n=s;if(o.lp){const q=ac.createBiquadFilter();q.type='lowpass';q.frequency.value=o.lp;q.Q.value=o.q||.7;s.connect(q);n=q}n.connect(g);g.connect(o.to||fx);s.start(t);s.stop(t+d+.1)}
function noise(f0,f1,d,v,type='bandpass',at=0,o={}){const t=ac.currentTime+at,s=ac.createBufferSource(),q=ac.createBiquadFilter(),g=ac.createGain();s.buffer=nz;s.loop=true;q.type=type;q.Q.value=o.q||1;q.frequency.setValueAtTime(f0,t);if(f1!==f0)q.frequency.exponentialRampToValueAtTime(Math.max(30,f1),t+d);env(g,t,o.a||.003,d,v);s.connect(q);q.connect(g);g.connect(o.to||fx);s.start(t,Math.random());s.stop(t+d+.1)}
const j=(x,k=.1)=>x*(1+(Math.random()*2-1)*k);
const F={
 blade:k=>{noise(j(5200),j(2400),.09,.3*k);tone(j(1900),j(1500),.12,.06*k,'triangle');tone(j(170),80,.09,.35*k)},
 blunt:k=>{tone(j(150),45,.17,.7*k);noise(j(900),300,.08,.4*k,'lowpass')},
 pierce:k=>{noise(j(3400),j(1800),.05,.35*k);tone(j(260),110,.07,.3*k)},
 magic:k=>{tone(j(720),j(320),.15,.16*k,'triangle');noise(j(2600),900,.12,.18*k)},
 crit:()=>{noise(6500,2500,.16,.4);tone(220,50,.22,.7);tone(1320,1760,.2,.1,'triangle')},
 hurt:k=>{tone(j(190),70,.13,.5*k);noise(700,260,.09,.35*k,'lowpass')},miss:()=>noise(j(1500),j(3200),.1,.07),
 bow:()=>{tone(j(310),j(120),.07,.2,'triangle');noise(j(2400),j(5200),.16,.14)},
 fire:k=>{noise(j(500),j(1600),.34,.8*k,'lowpass',0,{a:.05});noise(2600,900,.22,.3*k)},ice:k=>{for(let i=0;i<4;i++)tone(j(1900+i*420,.03),j(1700+i*400,.03),.2,.05*k,'sine',i*.025);noise(6500,4200,.18,.1*k,'highpass')},
 spark:k=>{for(let i=0;i<4;i++)noise(j(4200,.4),j(1600,.4),.035,.34*k,'bandpass',i*.03+Math.random()*.02,{q:3});tone(j(900),140,.12,.12*k,'sawtooth',0,{lp:2600})},water:k=>{noise(j(700),j(1500),.28,.3*k,'bandpass',0,{a:.04,q:2});tone(j(300),j(520),.16,.1*k)},
 dark:k=>{tone(j(210),j(90),.34,.2*k,'sawtooth',0,{lp:800,a:.03});tone(j(316),j(150),.3,.1*k,'triangle')},holy:k=>{tone(880,880,.3,.07*k,'sine',0,{a:.02});tone(1318,1318,.34,.06*k,'sine',.04,{a:.02})},
 boom:k=>{tone(95,28,.55,.9*k);noise(1100,90,.5,.6*k,'lowpass');noise(3200,600,.16,.25*k)},quake:()=>{tone(60,30,.5,.8);noise(240,90,.5,.6,'lowpass',0,{a:.05})},
 heal:()=>{[659,784,988].forEach((f,i)=>tone(f,f*1.01,.26,.06,'sine',i*.06,{a:.02}))},ult:()=>{noise(400,4200,.28,.2,'bandpass',0,{a:.12});[392,587,784].forEach((f,i)=>tone(f,f,.4,.1,'sawtooth',.14+i*.012,{lp:2200}))},
 warn:()=>{[0,.17].forEach(t=>tone(233,220,.14,.26,'sawtooth',t,{lp:1500}))},warncast:()=>{tone(520,780,.3,.14,'triangle',0,{a:.05});tone(526,790,.3,.12,'triangle',.02,{a:.05})},open:()=>{[523,659,784].forEach((f,i)=>tone(f,f,.16,.14,'triangle',i*.07))},
 mech:()=>{tone(98,98,.8,.42,'sawtooth',0,{lp:700,a:.03});tone(147,147,.8,.26,'sawtooth',.02,{lp:900,a:.03});tone(58,40,.8,.5);noise(3000,800,.3,.14)},roar:()=>{for(const d of[-18,0,21])tone(120,62,.85,.26,'sawtooth',0,{lp:900,a:.09,det:d*4});noise(700,260,.8,.36,'bandpass',0,{a:.1})},
 crack:()=>{for(let i=0;i<5;i++)noise(j(3000,.4),j(1200,.4),.04,.3,'bandpass',i*.035,{q:2});tone(900,300,.16,.12,'triangle')},good:()=>{[587,740,880].forEach((f,i)=>tone(f,f,.2,.13,'triangle',i*.08))},bad:()=>{[311,277,233].forEach((f,i)=>tone(f,f*.97,.24,.15,'sawtooth',i*.11,{lp:1100}))},
 kill:()=>{tone(j(230),50,.2,.35);noise(1500,300,.16,.22,'lowpass')},down:()=>{tone(330,110,.5,.3,'triangle');noise(500,160,.3,.3,'lowpass')},dead:()=>{[220,207.600,196,146.800].forEach((f,i)=>tone(f,f,.9,.2,'triangle',i*.32,{a:.04}));tone(73.400,73.400,2.2,.3,'sine',0,{a:.1})},die:()=>noise(j(3800),2600,.04,.2,'bandpass',0,{q:4}),
 win:()=>{[[392,0],[523,.13],[659,.26],[784,.39],[1046,.62]].forEach(([f,t],i)=>{tone(f,f,i===4?1.1:.26,.2,'sawtooth',t,{lp:2400});tone(f/2,f/2,i===4?1.1:.26,.16,'triangle',t)})},room:()=>{[523,659,784].forEach((f,i)=>tone(f,f,.3,.14,'triangle',i*.1))},lose:()=>{[294,277,247,185].forEach((f,i)=>tone(f,f,.55,.18,'sawtooth',i*.3,{lp:800}))},
 tap:()=>{tone(j(540,.03),410,.045,.1,'triangle')},call:()=>{tone(330,392,.1,.16,'triangle');noise(2400,1200,.05,.1)},coin:()=>{tone(1480,1480,.07,.1,'square',0,{lp:4000});tone(1975,1975,.2,.1,'square',.06,{lp:4000})},gear:()=>{noise(4200,2200,.09,.2);tone(880,990,.12,.07,'triangle')},forge:()=>{[0,.19].forEach(t=>{tone(1240,1180,.26,.13,'triangle',t);noise(5200,2600,.05,.28,'bandpass',t)})},level:()=>{[523,659,784,1046].forEach((f,i)=>tone(f,f,.3,.12,'triangle',i*.09))},curse:()=>{tone(220,104,.9,.26,'sawtooth',0,{lp:700});tone(233,110,.9,.2,'sawtooth',.02,{lp:700})},door:()=>{noise(260,120,.5,.5,'lowpass',0,{a:.08});tone(70,48,.5,.5)},page:()=>noise(1800,3600,.14,.1,'bandpass',0,{a:.04})};
const GAP={miss:.12,hurt:.06,kill:.07,die:.2,tap:.04,heal:.12,warn:.5,quake:.3};
function play(n,k=1){if(!ac||!pref.fx||!F[n]||document.hidden||ac.state!=='running')return;const t=ac.currentTime;if(t-(last[n]||-9)<(GAP[n]||.045))return;last[n]=t;try{F[n](k)}catch(e){}}
const buzz=p=>{if(pref.vib&&navigator.vibrate&&!document.hidden)try{navigator.vibrate(p)}catch(e){}};
/* ---------- music: three moods, improvised from a few rules ---------- */
const M=(n,o=0)=>440*Math.pow(2,(n-69)/12+o),DOR=[0,2,3,5,7,9,10],MIN=[0,2,3,5,7,8,10];
const SONG={hall:{bpm:74,root:50,sc:DOR,ch:[0,5,3,4],kind:'hall'},map:{bpm:66,root:45,sc:MIN,ch:[0,0,5,3],kind:'map'},raid:{bpm:104,root:45,sc:MIN,ch:[0,5,3,4],kind:'raid'},boss:{bpm:132,root:43,sc:MIN,ch:[0,0,5,4],kind:'boss'}};
let st=0,nx=0;
const pl=(n,t,v,d=.5)=>{tone(M(n),M(n),d,v,'triangle',t,{to:mu,lp:2600});tone(M(n)*2,M(n)*2,d*.4,v*.25,'sine',t,{to:mu})},pad=(n,t,v,d)=>{for(const x of[-7,6])tone(M(n),M(n),d,v,'sawtooth',t,{to:mu,lp:620,a:d*.3,det:x})},drum=(t,v)=>{tone(120,42,.22,v,'sine',t,{to:mu});noise(300,90,.12,v*.4,'lowpass',t,{to:mu})},tik=(t,v)=>noise(5200,3800,.04,v,'highpass',t,{to:mu});
const deg=(S,i)=>S.root+S.sc[((i%7)+7)%7]+12*Math.floor(i/7);let mel=4;
function beat(S,s,t){const bar=Math.floor(s/16)%4,c=S.ch[bar],q=s%16,b=60/S.bpm;
 if(S.kind==='hall'||S.kind==='map'){const soft=S.kind==='map';if(q===0){pad(deg(S,c),t,soft?.2:.13,b*3.8);pad(deg(S,c+4),t,.1,b*3.8)}if(q%2===0&&(!soft||q%4===0)){const A=[0,4,7,9,11,9,7,4];pl(deg(S,c+A[q/2%8]),t,soft?.1:.17,.7)}if(!soft&&q%4===0&&Math.random()<.5&&Math.floor(s/64)%2){mel=Math.max(7,Math.min(15,mel+Math.floor(Math.random()*5)-2));pl(deg(S,mel+(mel+c)%2),t,.2,.9)}return}
 const bs=S.kind==='boss';if(q===0||q===6||q===10||bs&&(q===3||q===13))drum(t,bs?.95:.75);if(q%4===2)tik(t,bs?.16:.1);if(bs&&q%2===1)tik(t,.06);if(q%2===0){const A=[0,0,4,0,7,0,4,2];tone(M(deg(S,c+A[q/2])-12),M(deg(S,c+A[q/2])-12),.16,bs?.36:.26,'sawtooth',t,{to:mu,lp:bs?900:640})}
 if(q===0){pad(deg(S,c),t,bs?.17:.13,b*3.8);pad(deg(S,c+2),t,.09,b*3.8);if(bs)pad(deg(S,c+4)+12,t,.07,b*3.8)}if((bs?q%4===0:q%8===0)&&Math.floor(s/64)%2){mel=Math.max(7,Math.min(14,mel+Math.floor(Math.random()*5)-2));pl(deg(S,mel),t,.2,.5)}}
function tick(){clearInterval(tm);tm=setInterval(()=>{if(!ac||ac.state!=='running'||!song||!pref.mu||document.hidden){if(ac)nx=Math.max(nx,ac.currentTime+.1);return}const S=SONG[song],d=60/S.bpm/4;if(nx<ac.currentTime)nx=ac.currentTime+.08;while(nx<ac.currentTime+.34){beat(S,st,nx-ac.currentTime);st++;nx+=d}},110)}
const music=n=>{if(song===n)return;song=n;st=0;if(ac)nx=ac.currentTime+.35};
function set(k){pref[k]=pref[k]?0:1;keep();if(ac){const t=ac.currentTime;fx.gain.setTargetAtTime(pref.fx?.8:0,t,.03);mu.gain.setTargetAtTime(pref.mu?.2:0,t,.12)}}
const all=()=>{const on=pref.fx||pref.mu;pref.fx=pref.mu=on?1:0;set('fx');set('mu')};
for(const e of['pointerdown','keydown'])addEventListener(e,start,{passive:true});
document.addEventListener('visibilitychange',()=>{if(!ac)return;if(document.hidden)ac.suspend();else ac.resume()});
return{play,buzz,music,set,all,pref,get on(){return!!(pref.fx||pref.mu)},get state(){return ac?ac.state:'off'},get song(){return song},F}})();
