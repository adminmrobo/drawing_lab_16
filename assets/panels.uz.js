/* 구조 먼저 그리기 연구실 16 · 실사 이미지 특강 — 실험 패널 모음 (외부 라이브러리 없음) */
(function(){
'use strict';
var NS='http://www.w3.org/2000/svg';
var C={teal:'#0f8f84',orange:'#e8731a',navy:'#1e2f6e',blue:'#2458d6',green:'#13733a',red:'#c9302c',purple:'#6b4fb0',grid:'#e3e8ee',muted:'#5b6874',ink:'#16212b'};
var KFONT='"IBM Plex Sans KR","Malgun Gothic","Noto Sans KR",sans-serif';
var RM=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var P={};

/* ---------- 공용 도구 ---------- */
function el(tag,a,parent){var e=document.createElementNS(NS,tag);for(var k in a){if(a[k]!=null)e.setAttribute(k,a[k]);}if(parent)parent.appendChild(e);return e;}
function ktxt(p,x,y,s,a){a=a||{};var t=el('text',{x:x,y:y,'font-size':a.size||13,fill:a.fill||C.muted,'font-family':KFONT,'text-anchor':a.anchor||'start','font-weight':a.weight||'normal'},p);t.textContent=s;return t;}
function svgOf(h,W,H,label){h.innerHTML='';return el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'Tajriba rasmi: '+(label||noteOf(h))},h);}
function noteOf(h){var n=h.parentNode&&h.parentNode.querySelector('.ph small');return n?n.textContent:'';}
function canvasOf(h,W,H,mw){h.innerHTML='';var c=document.createElement('canvas');c.width=W;c.height=H;c.style.width='100%';c.style.maxWidth=(mw||W*1.2)+'px';c.style.margin='0 auto';c.style.height='auto';c.style.display='block';c.style.borderRadius='10px';c.setAttribute('role','img');c.setAttribute('aria-label','Tajriba rasmi: '+noteOf(h));h.appendChild(c);return c;}
function out(h){return h.parentNode.querySelector('.readout');}
function ctl(h){return h.parentNode.querySelector('.ctrl');}
function f2(v,d){d=d==null?2:d;if(d===0)return String(Math.round(v));var m=Math.pow(10,d);var s=(Math.round(v*m)/m).toFixed(d);s=s.replace(/\.?0+$/,'');if(s==='-0')s='0';return s;}
function num(v,d){return v<0?'−'+f2(-v,d):f2(v,d);}
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){c=c.replace('#','');return[parseInt(c.substr(0,2),16),parseInt(c.substr(2,2),16),parseInt(c.substr(4,2),16)];}
function rgb(a){return 'rgb('+a.map(function(v){return Math.round(clamp(v,0,255));}).join(',')+')';}
function mix(c1,c2,t){var a=hex(c1),b=hex(c2);return rgb([lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)]);}
function shade(c,k){var a=hex(c);return rgb([a[0]*k,a[1]*k,a[2]*k]);}
function rad(d){return d*Math.PI/180;}
function seg(h,sel,cb){var bs=ctl(h).querySelectorAll(sel);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b);});});}
function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
function onIn(inp,f){inp.addEventListener('input',f);}
function svgPt(s,e){var m=s.getScreenCTM().inverse();var q=s.createSVGPoint();q.x=e.clientX;q.y=e.clientY;return q.matrixTransform(m);}

var PC={ink:'#3a3f47',soft:'#9aa5b1',guide:'#e0337f',paper:'#ffffff',hot:'#e8731a',fill:'#dfe6ee'};
function pth(s,d,a){a=a||{};return el('path',{d:d,fill:a.fill||'none',stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-linejoin':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function ln(s,x1,y1,x2,y2,a){a=a||{};return el('line',{x1:x1,y1:y1,x2:x2,y2:y2,stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function P2(x,y){return x.toFixed(1)+','+y.toFixed(1);}
function wrapT(t,n){var out=[],cur='';t.split(' ').forEach(function(w){if((cur+' '+w).trim().length>n&&cur){out.push(cur);cur=w;}else cur=(cur?cur+' ':'')+w;});if(cur)out.push(cur);var o2=[];out.forEach(function(l){while(l.length>n+2){o2.push(l.slice(0,n));l=l.slice(n);}o2.push(l);});return o2;}
function wtxt(s,x,y,t,n,lh,a){wrapT(t,n).forEach(function(l,i){ktxt(s,x,y+i*lh,l,a);});}
function pick(h,sel){return ctl(h).querySelector(sel);}
function rv(h,name){var e=pick(h,'[name='+name+']');return e?(e.type==='checkbox'?e.checked:(e.tagName==='SELECT'?e.value:+e.value)):null;}
function allIn(h,f){ctl(h).querySelectorAll('input,select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function bg(s,W,H){el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);}
function seg2(h,cb){var bs=ctl(h).querySelectorAll('button[data-v]');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b.dataset.v);});});}
function verdict(ok,txt){return '<span style="color:'+(ok?C.green:C.red)+';font-weight:700">'+(ok?'✔ ':'⚠ ')+txt+'</span>';}
function frame(s,x,y,w,h,a){a=a||{};return el('rect',{x:x,y:y,width:w,height:h,fill:a.fill||PC.paper,stroke:a.stroke||PC.ink,'stroke-width':a.w||1.6,rx:a.rx||0},s);}
var CLIPN=0;
function clipTo(s,x,y,w,h){var id='cl'+(++CLIPN)+'_'+Math.floor(Math.random()*1e6);var d=el('defs',{},s);var c=el('clipPath',{id:id},d);el('rect',{x:x,y:y,width:w,height:h},c);return el('g',{'clip-path':'url(#'+id+')'},s);}
function arrow(s,x1,y1,x2,y2,a){a=a||{};var col=a.stroke||PC.ink,w=a.w||2.4,ang=Math.atan2(y2-y1,x2-x1),L=a.head||10;
  if(a.hollow){var nx=-Math.sin(ang)*w*1.6,ny=Math.cos(ang)*w*1.6;var bx=x2-Math.cos(ang)*L,by=y2-Math.sin(ang)*L;
    el('path',{d:'M'+P2(x1+nx,y1+ny)+' L'+P2(bx+nx,by+ny)+' L'+P2(bx+nx*2.6,by+ny*2.6)+' L'+P2(x2,y2)+' L'+P2(bx-nx*2.6,by-ny*2.6)+' L'+P2(bx-nx,by-ny)+' L'+P2(x1-nx,y1-ny)+'Z',fill:'#fff',stroke:col,'stroke-width':1.8,'stroke-linejoin':'round'},s);return;}
  ln(s,x1,y1,x2-Math.cos(ang)*L*0.6,y2-Math.sin(ang)*L*0.6,{stroke:col,w:w,dash:a.dash});
  el('path',{d:'M'+P2(x2,y2)+' L'+P2(x2-Math.cos(ang-0.45)*L,y2-Math.sin(ang-0.45)*L)+' L'+P2(x2-Math.cos(ang+0.45)*L,y2-Math.sin(ang+0.45)*L)+'Z',fill:col},s);}
/* ===================== 16 실사 특강 — 공용 렌더러 ===================== */
/* 같은 공(얼굴 대신 쓰는 둥근 모델)을 픽셀·애니(셀)·반실사·실사로 그린다. 모든 값은 설명용 예시값. */
var RD_W=320,RD_H=240;
var STY={
 pixel:{res:8,levels:3,outline:1.6,post:0,sss:0,bounce:0,contact:0.3,rim:0,pores:0,rough:0.5,light:0.1,dof:0,spec:1,line:1},
 cel:{res:1,levels:2,outline:2.2,post:0,sss:0,bounce:0.1,contact:0.4,rim:0,pores:0,rough:0.3,light:0.15,dof:0,spec:1,line:1},
 rich:{res:1,levels:0,outline:1.8,lc:'#6e4038',post:0,sss:0.5,bounce:0.45,contact:0.75,rim:0.35,pores:0,rough:0.3,light:0.5,dof:0.45,spec:0.9,line:1},
 semi:{res:1,levels:6,outline:0.8,post:0,sss:0.3,bounce:0.35,contact:0.6,rim:0.2,pores:0.15,rough:0.45,light:0.4,dof:0.25,spec:0.8,line:0.5},
 photo:{res:1,levels:0,outline:0,post:0,sss:0.6,bounce:0.55,contact:0.85,rim:0.3,pores:0.55,rough:0.55,light:0.55,dof:0.5,spec:0.6,line:0}
};
function rdP(o){var b={style:'photo',lx:-0.55,ly:-0.6,mat:'skin',hair:0,weave:0,noise:0,seed:7,col:'#efc3a2',floor:'#c9d4e6',wall:'#f4f1ec'};var s=STY[(o&&o.style)||'photo'];for(var k in s)b[k]=s[k];for(var j in o)b[j]=o[j];return b;}
function h2(x,y,s){var n=Math.sin(x*127.1+y*311.7+s*74.7)*43758.5453;return n-Math.floor(n);}
function vnoise(x,y,s){var xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi;var u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf);
  var a=h2(xi,yi,s),b=h2(xi+1,yi,s),c=h2(xi,yi+1,s),d=h2(xi+1,yi+1,s);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v;}
function sstep(a,b,x){var t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t);}
function boxBlur(buf,W,H,r){if(r<1)return buf;r=Math.round(r);var tmp=new Float32Array(buf.length),out=new Float32Array(buf.length);
  for(var pass=0;pass<2;pass++){var src=pass?tmp:buf,dst=pass?out:tmp;for(var y=0;y<H;y++)for(var x=0;x<W;x++){var s0=0,s1=0,s2=0,n=0;
    for(var k=-r;k<=r;k++){var xx=pass?x:clamp(x+k,0,W-1),yy=pass?clamp(y+k,0,H-1):y;var i=(yy*W+xx)*3;s0+=src[i];s1+=src[i+1];s2+=src[i+2];n++;}
    var j=(y*W+x)*3;dst[j]=s0/n;dst[j+1]=s1/n;dst[j+2]=s2/n;}}return out;}
/* p: 매개변수. 반환: {img:ImageData, stats} */
function rdRender(cv,o){var p=rdP(o);var res=Math.max(1,Math.round(p.res));var W=Math.round(RD_W/res),H=Math.round(RD_H/res);var sc=1/res;
  var cx=160*sc,cy=108*sc,R=68*sc,fy=176*sc;var L=[p.lx,p.ly,0.62];var ll=Math.hypot(L[0],L[1],L[2]);L=[L[0]/ll,L[1]/ll,L[2]/ll];
  var base=hex(p.col),fl=hex(p.floor),wl=hex(p.wall);var bg=new Float32Array(W*H*3);
  /* 배경(벽+바닥) — 흐림(dof) 대상 */
  for(var y=0;y<H;y++)for(var x=0;x<W;x++){var i=(y*W+x)*3,c;if(y<fy){var st=(Math.floor((x/sc)/22)%2)?0.94:1;var lamp=1-0.25*Math.abs(x/W-0.3);c=[wl[0]*st*lamp,wl[1]*st*lamp,wl[2]*st*lamp];
      var pl=Math.hypot(x/sc-262,y/sc-70);if(pl<20){c=[120,160,110];}else if(pl<24&&y/sc>70){c=[150,120,90];}}
    else{var d=(y-fy)/(H-fy);c=[fl[0]*(0.92+0.08*d),fl[1]*(0.92+0.08*d),fl[2]*(0.92+0.08*d)];
      /* 바닥 그림자: 빛 반대쪽으로 늘어난 타원, 광원 크기만큼 가장자리가 퍼짐 */
      var sx=cx-L[0]*R*0.9,sy=fy+(H-fy)*0.28;var dx=(x-sx)/(R*1.15),dy=(y-sy)/(R*0.3);var dd=Math.sqrt(dx*dx+dy*dy);
      var pen=0.05+p.light*0.9;var sh=1-sstep(1-pen,1+pen,dd);var ct=p.contact*(1-sstep(0,0.55,Math.hypot((x-cx)/(R*0.62),(y-fy-R*0.02)/(R*0.12))));
      var k=1-0.45*sh-0.55*ct;if(p.levels&&p.levels<=3){k=sh>0.5||ct>0.5?0.62:1;}c=[c[0]*k,c[1]*k,c[2]*k];}
    bg[i]=c[0];bg[i+1]=c[1];bg[i+2]=c[2];}
  if(p.dof>0)bg=boxBlur(bg,W,H,p.dof*7*sc);
  var img=new Float32Array(bg);var mask=new Uint8Array(W*H);var spN=0,lvN={};
  for(var y2=0;y2<H;y2++)for(var x2=0;x2<W;x2++){var X=(x2+0.5-cx)/R,Y=(y2+0.5-cy)/R;var rr=X*X+Y*Y;if(rr>1)continue;var Z=Math.sqrt(1-rr);var j=(y2*W+x2)*3;mask[y2*W+x2]=1;
    var N=[X,Y,Z];
    /* 표면 결: 모공(피부)·뜨개(니트) — 법선을 조금 흔든다 */
    var u=Math.atan2(X,Z),v=Math.asin(clamp(Y,-1,1));
    if(p.mat==='knit'&&p.weave>0){var f=18;var a=Math.abs(Math.sin(u*f+Math.abs(Math.sin(v*f*1.6))*1.2));N[0]+=p.weave*0.35*(a-0.5);N[1]+=p.weave*0.25*Math.cos(v*f*3.2);}
    if(p.pores>0&&p.mat==='skin'){var pn=vnoise(x2/sc*0.9,y2/sc*0.9,p.seed)-0.5;N[0]+=p.pores*0.32*pn;N[1]+=p.pores*0.32*(vnoise(x2/sc*0.9+9,y2/sc*0.9,p.seed)-0.5);}
    var nl=Math.hypot(N[0],N[1],N[2]);N=[N[0]/nl,N[1]/nl,N[2]/nl];
    var ndl=N[0]*L[0]+N[1]*L[1]+N[2]*L[2];var wrap=p.sss*0.45;var d0=clamp((ndl+wrap)/(1+wrap),0,1);
    var sh;if(p.levels===2){sh=d0>0.32?1:0.58;}else if(p.levels>2){sh=0.45+0.55*Math.round(d0*(p.levels-1))/(p.levels-1);}else sh=0.36+0.64*d0;
    lvN[Math.round(sh*100)]=1;
    var col=[base[0]*sh,base[1]*sh,base[2]*sh];
    /* 피부 속 빛: 밝음과 어둠의 경계가 붉게 물든다 */
    if(p.sss>0&&!p.levels){/* 실사풍 애니·사진 */var t=Math.exp(-Math.pow((ndl-0.02)/0.28,2))*p.sss;col[0]+=38*t;col[1]-=6*t;col[2]-=12*t;}
    /* 반사광: 바닥 쪽을 향한 아랫면에 바닥 색 */
    if(p.bounce>0&&N[1]>0){var b=p.bounce*N[1]*(p.levels===2?0.5:1)*0.55;col[0]+=fl[0]*b*0.8;col[1]+=fl[1]*b*0.8;col[2]+=fl[2]*b*0.9;}
    /* 하이라이트: 거칠기가 클수록 넓고 약하다 */
    var Hh=[L[0],L[1],L[2]+1];var hl=Math.hypot(Hh[0],Hh[1],Hh[2]);var ndh=Math.max(0,(N[0]*Hh[0]+N[1]*Hh[1]+N[2]*Hh[2])/hl);
    var ex=lerp(220,10,p.rough),sp=Math.pow(ndh,ex)*p.spec*lerp(0.9,0.25,p.rough);if(p.levels&&p.levels<=3)sp=sp>0.35?0.85:0;if(sp>0.2)spN++;
    if(p.pores>0&&!p.levels){sp*=1-p.pores+p.pores*1.6*vnoise(x2/sc*2.3,y2/sc*2.3,p.seed+3);}
    col=[col[0]+255*sp,col[1]+255*sp,col[2]+255*sp];
    /* 가장자리 빛(뒤에서 오는 빛) */
    if(p.rim>0){var rmv=Math.pow(1-Z,3)*p.rim*(X>0?1:0.35);col=[col[0]+200*rmv,col[1]+210*rmv,col[2]+230*rmv];}
    /* 머리카락: 공 윗부분을 덮는다. 1=덩어리(띠 두 개), 2=가닥 */
    if(p.hair&&Y<-0.18+0.12*Math.sin(u*5)){var hb=[70,52,46];var hs;
      if(p.hair===1){hs=d0>0.4?1:0.6;var band=Math.abs(Y+0.62)<0.05?0.18:0;col=[hb[0]*hs+255*band,hb[1]*hs+255*band,hb[2]*hs+255*band];}
      else{var strand=vnoise(u*46,0.5,p.seed)*0.55+vnoise(u*130,Y*3,p.seed+1)*0.45;hs=(0.4+0.6*d0)*(0.65+0.6*strand);var an=Math.exp(-Math.pow((Y+0.62+0.08*Math.sin(u*9))/0.07,2))*0.5*(0.5+strand);
        col=[hb[0]*hs+230*an,hb[1]*hs+215*an,hb[2]*hs+200*an];}}
    var a2=1;var e=1-Math.sqrt(rr);var edgePx=e*R;if(edgePx<0.9)a2=edgePx/0.9; /* 부드러운 가장자리(안티에일리어싱) */
    if(res>1)a2=1;
    img[j]=img[j]*(1-a2)+col[0]*a2;img[j+1]=img[j+1]*(1-a2)+col[1]*a2;img[j+2]=img[j+2]*(1-a2)+col[2]*a2;}
  /* 윤곽선: 공 가장자리에서 안쪽으로 outline 두께만큼 */
  if(p.outline>0){var ow=p.outline*sc*(res>1?res*0.25:1);var oc=hex(p.lc||'#342c3a');for(var y3=0;y3<H;y3++)for(var x3=0;x3<W;x3++){var X3=(x3+0.5-cx)/R,Y3=(y3+0.5-cy)/R;var dr=(1-Math.sqrt(X3*X3+Y3*Y3))*R;
      if(dr>-ow*0.5&&dr<ow){var j3=(y3*W+x3)*3;var al=res>1?1:clamp(Math.min(dr+ow*0.5,ow-dr)/1,0,1)*p.line;img[j3]=img[j3]*(1-al)+oc[0]*al;img[j3+1]=img[j3+1]*(1-al)+oc[1]*al;img[j3+2]=img[j3+2]*(1-al)+oc[2]*al;}}}
  /* 잡음 섞기(확산 모델의 출발점) */
  if(p.noise>0){var rg=rng(p.seed*99+1);for(var q=0;q<img.length;q+=3){var g=[rg()*255,rg()*255,rg()*255];for(var c2=0;c2<3;c2++)img[q+c2]=img[q+c2]*(1-p.noise)+g[c2]*p.noise;}}
  if(p.post>0){var st2=255/(p.post-1);for(var q2=0;q2<img.length;q2++)img[q2]=Math.round(clamp(img[q2],0,255)/st2)*st2;}
  var ctx=cv.getContext('2d');var id=ctx.createImageData(RD_W,RD_H);
  for(var yy=0;yy<RD_H;yy++)for(var xx=0;xx<RD_W;xx++){var s2=((Math.min(H-1,Math.floor(yy/res)))*W+Math.min(W-1,Math.floor(xx/res)))*3,d2=(yy*RD_W+xx)*4;id.data[d2]=clamp(img[s2],0,255);id.data[d2+1]=clamp(img[s2+1],0,255);id.data[d2+2]=clamp(img[s2+2],0,255);id.data[d2+3]=255;}
  ctx.putImageData(id,0,0);
  return {levels:p.levels?p.levels:'Uzilishsiz',tones:Object.keys(lvN).length,px:W*H,res:res,spec:spN};}
function rdCanvas(parent,label){var w=document.createElement('div');w.style.cssText='flex:1 1 240px;max-width:400px;text-align:center';var c=document.createElement('canvas');c.width=RD_W;c.height=RD_H;
  c.style.cssText='width:100%;height:auto;border-radius:10px;border:1px solid #dfe6ee;image-rendering:auto';c.setAttribute('role','img');c.setAttribute('aria-label','Tajriba rasmi: '+label);w.appendChild(c);
  var t=document.createElement('div');t.style.cssText='font-size:13px;font-weight:700;color:#16212b;margin-top:4px';t.textContent=label;w.appendChild(t);parent.appendChild(w);return c;}
function vals(h){var v={};ctl(h).querySelectorAll('input,select').forEach(function(i){v[i.name]=i.type==='checkbox'?i.checked:(i.tagName==='SELECT'?i.value:+i.value);});return v;}

/* ---------- 공용 렌더 패널: data-spec(JSON) ----------
 base: 기본 매개변수 · sel{이름:{값:{매개변수}}} · on{이름:{매개변수}} · rng{이름:[매개변수,배율,더할값]}
 cmp: [이름, 매개변수] 왼쪽 비교 그림 · multi: [[이름,매개변수],…] 여러 장 나란히 · fx: 읽음 식 · pr: 프롬프트 조립 {head, sel{이름:{값:문장}}, on{이름:문장}, tail} */
P.rd=function(h){var S=JSON.parse(h.getAttribute('data-spec'));var FX=S.fx?new Function('v','p','st','f2','num',S.fx.indexOf('var ')===0?S.fx:'return '+S.fx):null;
  h.innerHTML='';var row=document.createElement('div');row.style.cssText='display:flex;gap:12px;flex-wrap:wrap;justify-content:center';h.appendChild(row);
  var cvs=[];if(S.multi)S.multi.forEach(function(m){cvs.push([rdCanvas(row,m[0]),m[1]]);});else{if(S.cmp)cvs.push([rdCanvas(row,S.cmp[0]),S.cmp[1]]);cvs.push([rdCanvas(row,S.label||'Hozirgi rasm'),null]);}
  var pre=null;if(S.pr){var bx=document.createElement('div');bx.className='promptbox';bx.style.marginTop='10px';bx.innerHTML='<b>Yigʻilgan prompt</b><pre aria-live="polite"></pre><button type="button" class="btn copy">Nusxalash</button>';h.appendChild(bx);pre=bx.querySelector('pre');}
  function build(v){var p={};for(var k in (S.base||{}))p[k]=S.base[k];for(var s in (S.sel||{})){var o=S.sel[s][v[s]];if(o)for(var j in o)p[j]=o[j];}
    for(var c in (S.on||{}))if(v[c]){var q=S.on[c];for(var j2 in q)p[j2]=q[j2];}
    for(var r in (S.rng||{})){var a=S.rng[r];p[a[0]]=v[r]*(a[1]==null?1:a[1])+(a[2]||0);}return p;}
  function draw(){var v=vals(h),p=build(v),st=null;cvs.forEach(function(c){var q=c[1];if(q){var m={};for(var k in q)m[k]=q[k];if(S.multi&&S.share)for(var k2 in p)if(S.share.indexOf(k2)>=0)m[k2]=p[k2];st=rdRender(c[0],m)||st;}else st=rdRender(c[0],p);});
    if(pre){var L=[S.pr.head];for(var s in (S.pr.sel||{})){var t=S.pr.sel[s][v[s]];if(t)L.push(t);}for(var c in (S.pr.on||{}))if(v[c])L.push(S.pr.on[c]);if(S.pr.tail)L=L.concat(S.pr.tail);pre.textContent=L.join('\n');}
    if(FX)out(h).innerHTML=FX(v,p,st,f2,num);}
  var ctlEl=ctl(h);if(ctlEl)ctlEl.querySelectorAll('input,select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',draw);});draw();};

/* ---------- 연표 패널 ---------- spec.ev: [[해, 짧은 이름, 설명, 갈래(art|cg|ai)]] — 사건을 같은 간격으로 놓는다 */
P.tl=function(h){var S=JSON.parse(h.getAttribute('data-spec'));var cur=S.start||0;var COLS={art:C.purple,cg:C.blue,ai:C.orange};var n=S.ev.length;
  function draw(){var nar=(h.clientWidth||800)<620;var s;
    if(nar){var W=360,H=40+n*34;s=svgOf(h,W,H,'Realistik uslub xronologiyasi');bg(s,W,H);ln(s,70,20,70,H-20,{stroke:'#c6ced8',w:3});
      S.ev.forEach(function(e,i){var y=30+i*34,g=el('g',{style:'cursor:pointer'},s),on=i===cur;el('rect',{x:4,y:y-14,width:W-8,height:28,rx:6,fill:on?'#fff7ec':'#fff',stroke:on?C.orange:'none'},g);
        ktxt(g,58,y+5,String(e[0]),{size:12,anchor:'end',fill:C.ink,weight:'bold'});el('circle',{cx:70,cy:y,r:on?8:6,fill:COLS[e[3]]||C.teal,stroke:'#fff','stroke-width':2},g);ktxt(g,84,y+5,e[1],{size:12.5,fill:C.ink});
        g.addEventListener('click',function(){cur=i;draw();});});}
    else{var W=760,H=210;s=svgOf(h,W,H,'Realistik uslub xronologiyasi');bg(s,W,H);var x0=70,x1=W-70;ln(s,x0-20,H/2,x1+20,H/2,{stroke:'#c6ced8',w:3});
      S.ev.forEach(function(e,i){var x=x0+(x1-x0)*i/(n-1),up=i%2===0,g=el('g',{style:'cursor:pointer'},s),on=i===cur;
        el('circle',{cx:x,cy:H/2,r:on?11:7,fill:COLS[e[3]]||C.teal,stroke:'#fff','stroke-width':2},g);ln(g,x,up?H/2-12:H/2+12,x,up?H/2-34:H/2+34,{stroke:'#c6ced8',w:1.5});
        var ty=up?H/2-58:H/2+52;ktxt(g,x,ty,String(e[0]),{size:12.5,anchor:'middle',fill:C.ink,weight:'bold'});ktxt(g,x,ty+16,e[1],{size:11.5,anchor:'middle',fill:on?C.orange:C.muted,weight:on?'bold':'normal'});
        g.addEventListener('click',function(){cur=i;draw();});});}
    var e=S.ev[cur];out(h).innerHTML='<b>'+e[0]+' · '+e[1]+'</b> — '+e[2]+' <span class="hint">(nuqtalarni bosib koʻring · binafsha = rasm, koʻk = kompyuter grafikasi, toʻq sariq = generativ AI · oraliqlar yillar farqini emas, tartibni bildiradi)</span>';}
  var t;window.addEventListener('resize',function(){clearTimeout(t);t=setTimeout(draw,150);});draw();};

/* ---------- 막대 계산 패널 ---------- spec.bars: [[이름, 식(v)]] · fx */
P.calc=function(h){var S=JSON.parse(h.getAttribute('data-spec'));var B=S.bars.map(function(b){return [b[0],new Function('v','return '+b[1])];});var FX=S.fx?new Function('v','f2','num',S.fx.indexOf('var ')===0?S.fx:'return '+S.fx):null;
  function draw(){var v=vals(h);var W=560,H=60+B.length*46;var s=svgOf(h,W,H);bg(s,W,H);var vs=B.map(function(b){return b[1](v);});var mx=Math.max.apply(null,vs.concat([1e-9]));
    B.forEach(function(b,i){var y=30+i*46,w=(W-230)*vs[i]/mx;ktxt(s,12,y+18,b[0],{size:13,fill:C.ink,weight:'bold'});el('rect',{x:150,y:y,width:Math.max(2,w),height:26,rx:5,fill:i===0?C.navy:C.teal},s);ktxt(s,156+w,y+18,(S.unit?S.unit[0]:'')+Math.round(vs[i]).toLocaleString()+(S.unit?S.unit[1]:''),{size:12.5,fill:C.ink});});
    if(FX)out(h).innerHTML=FX(v,f2,num);}
  allIn(h,draw);draw();};
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.promptbox .copy');if(!b)return;var pre=b.parentNode.querySelector('pre');if(!pre)return;var t=pre.textContent;
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){b.textContent='Nusxa olindi';},function(){b.textContent='Oʻzingiz belgilab nusxa oling';});else b.textContent='Oʻzingiz belgilab nusxa oling';});
/* ===================== 퀴즈·지식 색인·꾸러미 ===================== */
function quiz(q){var ans=+q.getAttribute('data-ans');var fb=q.querySelector('.fb');var OK=q.querySelector('.qok'),NO=q.querySelector('.qno');q.querySelectorAll('.opts button').forEach(function(b,i){b.addEventListener('click',function(){q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('ok','no');});b.classList.add(i===ans?'ok':'no');fb.innerHTML=i===ans?'⭕ '+OK.innerHTML:'❌ '+NO.innerHTML;});});}
function kg(){var raw=document.getElementById('kg-raw');var mount=document.getElementById('kg-mount');if(!raw||!mount)return;var K=JSON.parse(raw.textContent);var LG=(document.documentElement.lang||'ko').slice(0,2);function tx(o){o=o||{};return o[LG]||o.en||o.ko||'';}
  mount.innerHTML='<input class="kg-search" type="search"><div class="kg-list"></div>';var list=mount.querySelector('.kg-list'),inp=mount.querySelector('input');inp.placeholder='Tushuncha qidirish (mas.: qosh, qizarish, aralashtirish)';inp.setAttribute('aria-label','Bilimlar indeksida qidirish');
  var TY={Concept:'Tushuncha',Method:'Usul',Analogy:'Oʻxshatish',Application:'Qoʻllanishi',OpenQuestion:'Ochiq savollar'};var pre=document.body.getAttribute('data-root')||'';
  function render(){var qv=inp.value.trim().toLowerCase();list.innerHTML=K.nodes.filter(function(n){return !qv||(n.label.ko+' '+n.label.en+' '+tx(n.label)+' '+tx(n.definition)).toLowerCase().indexOf(qv)>=0;}).map(function(n){
    var nb=K.edges.filter(function(e){return e.s===n.id||e.o===n.id;}).map(function(e){var o=e.s===n.id?e.o:e.s;var m=K.nodes.filter(function(x){return x.id===o;})[0];return m?tx(m.label):'';}).filter(Boolean);
    return '<div class="kg-item"><span class="t">'+(TY[n.type]||n.type)+'</span><b>'+tx(n.label)+'</b><span class="muted">'+(tx(n.label)===n.label.en?'':n.label.en)+'</span><div>'+tx(n.definition)+'</div>'+(nb.length?'<div class="muted" style="font-size:12.5px">Qoʻshni: '+nb.join(', ')+'</div>':'')+'<a href="'+pre+n.page+n.anchor+'">Izohni koʻrish →</a></div>';}).join('');}
  inp.addEventListener('input',render);render();var ex=document.getElementById('export-mount');if(!ex)return;
  ex.innerHTML='<div class="exp-btns"><button class="btn" data-x="json">kg.json</button><button class="btn" data-x="ld">JSON-LD</button><button class="btn" data-x="ttl">Turtle (Protégé)</button><button class="btn" data-x="csv">CSV (Neo4j·Gephi)</button><button class="btn" data-x="bib">BibTeX</button><button class="btn" data-x="ris">RIS</button></div>';
  function dl(name,text,type){var b=new Blob([text],{type:type||'text/plain'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);}
  var base=K.page;var refs=JSON.parse((document.getElementById('refs-csl')||{textContent:'[]'}).textContent);
  ex.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var x=b.getAttribute('data-x');
    if(x==='json')dl(base+'.kg.json',JSON.stringify(K,null,2),'application/json');
    if(x==='ld')dl(base+'.jsonld',document.getElementById('kg-ld').textContent,'application/ld+json');
    if(x==='ttl'){var t='@prefix lab: <urn:lab:> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n\n';K.nodes.forEach(function(n){t+='<urn:'+n.id+'> a lab:'+n.type+' ;\n  skos:prefLabel "'+n.label.ko+'"@ko , "'+n.label.en+'"@en ;\n  rdfs:comment "'+n.definition.ko.replace(/"/g,'\\"')+'"@ko .\n\n';});K.edges.forEach(function(e){t+='<urn:'+e.s+'> lab:'+e.p+' <urn:'+e.o+'> .\n';});dl(base+'.ttl',t,'text/turtle');}
    if(x==='csv'){var c='id,type,label_ko,label_en,anchor\n'+K.nodes.map(function(n){return [n.id,n.type,n.label.ko,n.label.en,n.page+n.anchor].map(function(v){return '"'+String(v).replace(/"/g,'""')+'"';}).join(',');}).join('\n');c+='\n\nsource,relation,target\n'+K.edges.map(function(e){return [e.s,e.p,e.o].join(',');}).join('\n');dl(base+'.csv',c,'text/csv');}
    if(x==='bib')dl(base+'.bib',refs.map(function(r){return '@misc{'+r.id+',\n  title = {'+r.title+'},\n  author = {'+r.author+'},\n  note = {'+(r.note||'')+'},\n  year = {'+r.year+'}\n}';}).join('\n\n'));
    if(x==='ris')dl(base+'.ris',refs.map(function(r){return 'TY  - GEN\nTI  - '+r.title+'\nAU  - '+r.author+'\nPY  - '+r.year+'\nN1  - '+(r.note||'')+'\nER  - ';}).join('\n'));});});}

function boot(){document.querySelectorAll('[data-panel]').forEach(function(h){var k=h.getAttribute('data-panel');if(P[k]){try{P[k](h);}catch(e){h.textContent='Tajribani yuklab boʻlmadi.';if(window.console)console.warn(k,e);}}});
  document.querySelectorAll('.quiz').forEach(quiz);kg();
  var pr=document.getElementById('prog');if(pr)window.addEventListener('scroll',function(){var d=document.documentElement;pr.style.width=(100*d.scrollTop/Math.max(1,d.scrollHeight-d.clientHeight))+'%';},{passive:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})();

/* ---------- 외국어판: 그림 안 글자가 상자·옆 글자·그림 밖으로 넘치면 글자 크기만 줄인다 ---------- */
(function(){
  var T=0;
  function bb(e){try{return e.getBBox();}catch(x){return null;}}
  function shrink(t,k){var b=+t.dataset.fs0||parseFloat(getComputedStyle(t).fontSize)||12;t.dataset.fs0=b;var c=parseFloat(t.style.fontSize)||b;t.style.fontSize=Math.max(b*0.55,c*k).toFixed(2)+'px';}
  function one(svg){
    var vb=svg.viewBox&&svg.viewBox.baseVal;if(!vb||!vb.width||!svg.getClientRects().length)return;
    var ts=[].slice.call(svg.querySelectorAll('text')).filter(function(t){return !t.closest('[transform],defs')&&t.textContent.trim().length>1;});if(!ts.length)return;
    var rs=[].slice.call(svg.querySelectorAll('rect')).filter(function(r){return !r.closest('[transform],defs');}).map(bb).filter(function(r){return r&&r.width>24&&r.height>12&&r.height<90&&r.width<vb.width*0.8;});
    ts.forEach(function(t){t.style.fontSize='';
      var b=bb(t);if(!b||!b.width)return;
      var L=vb.x+2,R=vb.x+vb.width-2,an=getComputedStyle(t).textAnchor,x=an==='middle'?b.x+b.width/2:an==='end'?b.x+b.width:b.x;
      var room=an==='middle'?2*Math.min(x-L,R-x):an==='end'?x-L:R-x;if(room>20&&b.width>room)shrink(t,room/b.width);
      b=bb(t);var cy=b.y+b.height/2;
      rs.forEach(function(r){if(cy<r.y||cy>r.y+r.height||x<r.x-1||x>r.x+r.width+1)return;if(an!=='middle'&&b.width>r.width*2.2)return;
        var w=an==='middle'?2*Math.min(x-r.x,r.x+r.width-x)-4:an==='end'?x-r.x-3:r.x+r.width-x-3;
        if(w>r.width*0.5&&b.width>w){shrink(t,w/b.width);b=bb(t);}});
    });
    for(var n=0;n<3;n++){var B=ts.map(bb),hit=false;
      for(var i=0;i<ts.length;i++)for(var j=i+1;j<ts.length;j++){var p=B[i],q=B[j];if(!p||!q)continue;
        var oy=Math.min(p.y+p.height,q.y+q.height)-Math.max(p.y,q.y),ox=Math.min(p.x+p.width,q.x+q.width)-Math.max(p.x,q.x);
        if(oy>Math.min(p.height,q.height)*0.5&&ox>-4&&ox<Math.min(p.width,q.width)*0.9){var k=Math.max(0.7,1-(ox+6)/(p.width+q.width));shrink(ts[i],k);shrink(ts[j],k);B[i]=bb(ts[i]);B[j]=bb(ts[j]);hit=true;}}
      if(!hit)break;}
  }
  function run(){T=0;document.querySelectorAll('svg[viewBox]').forEach(function(s){if(s.querySelector('text'))one(s);});}
  function ask(){if(!T)T=requestAnimationFrame(run);}
  ['input','change','click'].forEach(function(e){document.addEventListener(e,ask);});
  window.addEventListener('load',function(){ask();setTimeout(ask,400);});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(ask);
  if('IntersectionObserver' in window)document.addEventListener('DOMContentLoaded',function(){var o=new IntersectionObserver(function(es){if(es.some(function(e){return e.isIntersecting;}))ask();});document.querySelectorAll('.panel,.scene').forEach(function(p){o.observe(p);});});
})();
