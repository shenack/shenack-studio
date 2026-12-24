// Moteur commun : identité Shenack Consulting + accroche + CTA. Un épisode n'écrit que sa scène.
const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,s,d)=>cl((t-s)/d);
const out=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,back=x=>{const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const mix=(a,b,x)=>a+(b-a)*x,beat=(t,s,d=.5)=>t>s&&t<s+d?Math.sin(Math.PI*(t-s)/d):0;
const BASE=document.currentScript.src.replace(/kit\.js.*/,'');
document.write(`<style>@font-face{font-family:InterK;font-weight:500;src:url(${BASE}Inter-Medium.otf)}@font-face{font-family:InterK;font-weight:700;src:url(${BASE}Inter-Bold.otf)}@font-face{font-family:InterK;font-weight:800;src:url(${BASE}Inter-ExtraBold.otf)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#DAEDFE;color:#02102E;font-family:InterK;font-weight:500;position:relative}
.a{position:absolute;white-space:nowrap}.w{display:inline-block;overflow:hidden;vertical-align:top;padding:0 2px 8px 0;margin-right:.2em}.w i{display:inline-block;font-style:normal}
.band{position:absolute;left:56px;width:884px;background:#1035CB;transform-origin:left}.bt{position:absolute;left:70px;color:#fff;white-space:nowrap}.bt i{display:inline-block;font-style:normal}
.l{font-size:44px;font-weight:500;line-height:1.25}.g{font-size:56px;font-weight:800;line-height:1.2;color:#1035CB}.c{font-size:46px;font-weight:700;line-height:1.25}
.sh{position:absolute;background:radial-gradient(closest-side,rgba(40,110,255,.5),rgba(40,110,255,0))}</style>`);
// Texte mot à mot. « _ » = espace insécable. html dans la scène : <div class="a l" id=x style="left:70px;top:..">
const W=(id,s)=>$(id).innerHTML=s.split(' ').map(w=>`<span class=w><i>${w.replace(/_/g,'&nbsp;')}</i></span>`).join('');
const txt=(id,t,s,sp=.08,fin=999)=>[...$(id).querySelectorAll('i')].forEach((e,n)=>{e.style.transform=`translateY(${(1-out(P(t,s+n*sp,.5)))*118-io(P(t,fin,.3))*118}%)`});
const band=(b,x,t,s)=>{$(b).style.transform=`scaleX(${io(P(t,s,.45))})`;const e=$(x).querySelector('i');e.style.transform=`translateX(${(1-out(P(t,s+.2,.45)))*-60}px)`;e.style.opacity=P(t,s+.22,.2)};
const pop=(id,t,s,fin=999)=>{const k=(t>s?back(P(t,s,.4)):0)*(1-io(P(t,fin,.25)));$(id).style.transform=`scale(${k})`;$(id).style.visibility=k>.01?'':'hidden';return k};
// chute avec rebond : renvoie {y,sx,sy,vu}
const chute=(t,s,h=1100)=>{const u0=t-s;let y=-1500,sx=1,sy=1;if(u0>0){if(u0<.4)y=-h*(1-(u0/.4)**2);else{const u=u0-.4;y=-46*Math.abs(Math.sin(u*8))*Math.exp(-u*5.5);const q=Math.exp(-u*9)*Math.cos(u*24)*.09;sx=1+q;sy=1-q}}return{y,sx,sy,vu:u0>0}};
const euro=n=>(n<0?'− ':'')+Math.abs(Math.round(n)).toString().replace(/\B(?=(\d{3})+$)/g,'\u202f')+' €';
const fit=(id,max)=>{const e=id=='t1'?$(id):$(id).querySelector('i')||$(id);let f=parseFloat(getComputedStyle($(id)).fontSize);while(e.scrollWidth>max&&f>20){f--;$(id).style.fontSize=f+'px'}};
const MAIL='contact@shenack-consulting.fr';
function episode(o){
 document.body.insertAdjacentHTML('beforeend',`<img id=logo class=a src="${BASE}logo.png" style="left:60px;top:150px;width:552px">
<div id=main style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:56px 300px">
<div class=a id=t1 style="left:70px;top:306px;font-size:88px;font-weight:700;line-height:1.2;letter-spacing:-.01em"></div>
<div class=band id=b1 style="top:424px;height:124px"></div><div class=bt id=x1 style="top:424px;font-size:76px;font-weight:700;line-height:124px;letter-spacing:-.01em"><i>${o.bandeau}</i></div>
${o.html}<div class=a id=ex style="left:70px;top:1386px;font-size:28px;font-weight:500;color:#33466E">${o.note||'Exemple simplifié, hors taxes.'}</div></div>
<div class=band id=b2 style="top:1240px;height:236px"></div><div class=bt id=x2 style="top:1266px;font-size:42px;font-weight:700;line-height:1.35"><i>${o.punch}</i></div>
<div id=pill style="position:absolute;left:676px;top:1262px;width:236px;height:68px;border-radius:34px;background:#fff;color:#1035CB;font-size:34px;font-weight:700;line-height:68px;text-align:center;white-space:nowrap"></div>
<div id=ring style="position:absolute;left:734px;top:1236px;width:120px;height:120px;border-radius:50%;border:7px solid #8CC8FF"></div>
<div id=tap style="position:absolute;left:770px;top:1286px"><svg width=74 height=86 viewBox="0 0 74 86"><path d="M28 8c5 0 8 4 8 8v22l22 5c6 1 9 6 8 12l-3 18c-1 6-5 9-11 9H34c-4 0-7-2-9-5L8 55c-4-6 2-13 9-9l4 4V16c0-4 3-8 7-8z" fill="#02102E" stroke="#fff" stroke-width=5 stroke-linejoin=round /></svg></div>
<div class=bt id=x4 style="top:1344px;font-size:34px;font-weight:500;line-height:1.35"><i>${o.question}</i></div><div class=bt id=x3 style="top:1392px;font-size:52px;font-weight:700;line-height:1.35"></div>`);
 W('t1',o.titre);if(o.init)o.init();
 document.fonts.load('700 40px InterK').then(()=>Promise.all([document.fonts.load('500 40px InterK'),document.fonts.load('800 40px InterK')])).then(()=>{fit('t1',870);fit('x1',850);fit('x2',590);fit('x4',850);window.pret=true});
 const T=o.cta||21.25;
 window.seek=t=>{
  $('logo').style.transform=`translateX(${(1-out(P(t,0,.5)))*-700}px)`;txt('t1',t,.15);band('b1','x1',t,.75);$('ex').style.opacity=P(t,2.6,.4);
  o.scene(t);$('main').style.transform=`scale(${1-io(P(t,T,.8))*.185})`;
  band('b2','x2',t,T+.45);const m=T+3.75,n=Math.floor(cl((t-m)/.9)*MAIL.length+1e-6);
  $('x3').innerHTML=t<m?'':MAIL.slice(0,n)+(n<MAIL.length||t%1.25<.62?'<span style="display:inline-block;width:4px;height:48px;background:#fff;margin-left:4px;vertical-align:-8px"></span>':'');
  const e=$('x4').querySelector('i');e.style.transform=`translateX(${(1-out(P(t,T+3.05,.5)))*-50}px)`;e.style.opacity=P(t,T+3.05,.25);
  const ck=T+2.3,r=T+5.55,pp=t>T+1.05?back(P(t,T+1.05,.45)):0,on=t>=ck&&t<r;$('pill').style.visibility=pp>0?'':'hidden';
  $('pill').style.transform=`scale(${pp*(1-beat(t,ck-.12,.26)*.13+beat(t,ck+.12,.4)*.1+beat(t,r,.45)*.12+beat(t,r+1.3,.45)*.07)})`;$('pill').textContent=on?'Abonné ✓':t<ck?'S’abonner':'Abonne-toi';$('pill').style.background=on?'#8CD0FF':'#fff';$('pill').style.color=on?'#02102E':'#1035CB';
  const ti=out(P(t,T+1.7,.5)),to=io(P(t,T+2.75,.4));$('tap').style.opacity=ti*(1-to);$('tap').style.transform=`translate(${(1-ti)*120+to*60}px,${(1-ti)*170+to*90}px) scale(${1-beat(t,ck-.12,.26)*.14})`;
  const g=P(t,ck,.5);$('ring').style.opacity=g>0&&g<1?1-g:0;$('ring').style.transform=`scale(${.4+g*1.7})`;
 };
}
