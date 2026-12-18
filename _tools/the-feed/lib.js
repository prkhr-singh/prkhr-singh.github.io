const K='#111',SK='#c68d63',SKD='#a8744e',HAIR='#141414',TEE='#7fcfc4',WT='#ffffff',PANTS='#a3a6ab',BAG='#9fb4c8';
const FONT="'Patrick Hand SC','Patrick Hand','Comic Neue','Comic Sans MS',cursive";
const SANS="system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif";
const C={me:'#f0c08a',feed:'#b7cdf0',feedDim:'#d9e4f5',narr:'#f3e8bf',raghu:'#c4e3b6',grey:'#e3e3e3',boss:'#dccbf0',pink:'#f5c9cf'};
const esc=t=>t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function wrap(t,n){const w=t.split(' ');const o=[];let c='';for(const x of w){if((c+' '+x).trim().length>n&&c.trim()){o.push(c.trim());c=x}else c+=' '+x}if(c.trim())o.push(c.trim());return o}
// bubble: centre, text, fill, tail tip
function bubble(cx,cy,txt,fill,tx,ty,o={}){const size=o.size||20;const n=o.n||16;const ls=wrap(txt.toUpperCase(),n);
 const w=Math.max(...ls.map(l=>l.length))*size*0.58+40;const h=ls.length*(size+4)+28;const x=cx-w/2,y=cy-h/2;
 let tail='';if(tx!=null){const below=ty>cy;const by=below?y+h-4:y+4;const bx=Math.max(x+22,Math.min(x+w-22,tx+(cx-tx)*0.25));tail=`<path d="M${bx-9} ${by} L${tx} ${ty} L${bx+8} ${by}Z" fill="${fill}"/>`;}
 return `<g>${tail}<path d="M${x+14} ${y+3} C${x+w*0.3} ${y-4} ${x+w*0.7} ${y-3} ${x+w-12} ${y+4} C${x+w+4} ${y+h*0.35} ${x+w+3} ${y+h*0.7} ${x+w-10} ${y+h-2} C${x+w*0.6} ${y+h+4} ${x+w*0.3} ${y+h+3} ${x+12} ${y+h-3} C${x-4} ${y+h*0.65} ${x-3} ${y+h*0.3} ${x+14} ${y+3}Z" fill="${fill}"/>
 ${ls.map((l,i)=>`<text x="${cx}" y="${y+22+i*(size+4)+(size-18)/2}" text-anchor="middle" font-family="${FONT}" font-size="${size}" fill="${K}" letter-spacing=".4">${esc(l)}</text>`).join('')}</g>`}
function narr(x,y,w,txt,o={}){const size=o.size||18;const ls=wrap(txt.toUpperCase(),Math.floor((w-20)/(size*0.64)));const h=ls.length*(size+4)+16;if(o.bottom)y=o.bottom-h;
 return `<g><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="${C.narr}"/>${ls.map((l,i)=>`<text x="${x+11}" y="${y+size+5+i*(size+4)}" font-family="${FONT}" font-size="${size}" fill="${K}" letter-spacing=".4">${esc(l)}</text>`).join('')}</g>`}
// tweet card
function tweet(x,y,w,date,txt,o={}){const size=o.size||16;const ls=[];txt.split(' / ').forEach(p=>ls.push(...wrap(p,Math.floor((w-28)/(size*0.5)))));const h=56+ls.length*(size+5)+8;if(o.bottom)y=o.bottom-h;
 return `<g><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="#fff" stroke="${K}" stroke-width="2.5"/>
 <circle cx="${x+26}" cy="${y+26}" r="13" fill="${TEE}" stroke="${K}" stroke-width="2"/><path d="M${x+15} ${y+24} C${x+14} ${y+10} ${x+36} ${y+8} ${x+38} ${y+22} C${x+30} ${y+18} ${x+22} ${y+19} ${x+15} ${y+24}Z" fill="${HAIR}"/>
 <text x="${x+48}" y="${y+23}" font-family="${SANS}" font-size="14" font-weight="700" fill="${K}">Prakhar</text>
 <text x="${x+48}" y="${y+40}" font-family="${SANS}" font-size="12.5" fill="#666">${date}</text>
 ${ls.map((l,i)=>`<text x="${x+14}" y="${y+62+i*(size+5)}" font-family="${SANS}" font-size="${size}" fill="${K}">${esc(l)}</text>`).join('')}</g>`}
const arm=(d,sk)=>`<path d="${d}" fill="none" stroke="${K}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${sk}" stroke-width="9.5" stroke-linecap="round" stroke-linejoin="round"/>`;
const L=(d,w=2.4)=>`<path d="${d}" stroke="${K}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
function face(e){const dot=(x,y)=>`<circle cx="${x}" cy="${y}" r="3" fill="${K}"/>`;
 const browN=L('M9 -334 Q16 -338 23 -335 M29 -336 Q35 -339 40 -335');
 switch(e){
 case 'wide':case 'shock':return `<ellipse cx="17" cy="-321" rx="8" ry="10" fill="#fff" stroke="${K}" stroke-width="2.2"/><ellipse cx="33" cy="-323" rx="7" ry="9" fill="#fff" stroke="${K}" stroke-width="2.2"/><circle cx="20" cy="-319" r="3.2" fill="${K}"/><circle cx="35" cy="-321" r="3" fill="${K}"/>`+L('M8 -338 Q16 -344 24 -340 M28 -342 Q35 -346 41 -340')+(e==='shock'?`<ellipse cx="20" cy="-283" rx="6" ry="7" fill="#6b2b2b" stroke="${K}" stroke-width="2.2"/>`:L('M12 -282 q4 -3 8 0 q4 3 8 0'));
 case 'up':return dot(18,-326)+dot(33,-328)+L('M9 -338 Q16 -342 23 -339 M29 -340 Q35 -343 40 -339')+L('M13 -284 L27 -285');
 case 'upset':return dot(17,-322)+dot(32,-324)+L('M9 -335 L23 -331 M29 -333 L40 -337',2.6)+L('M12 -281 Q20 -287 28 -281');
 case 'sad':return dot(17,-321)+dot(32,-323)+L('M9 -331 L23 -336 M29 -337 L40 -333')+L('M12 -281 Q20 -287 28 -281');
 case 'smile':return dot(17,-322)+dot(32,-324)+browN+L('M12 -288 Q20 -279 29 -287');
 case 'laugh':return L('M11 -322 Q17 -328 23 -322 M27 -324 Q33 -330 39 -324')+browN+`<path d="M10 -291 Q20 -291 30 -292 Q28 -277 19 -277 Q11 -278 10 -291Z" fill="#6b2b2b" stroke="${K}" stroke-width="2.2"/>`;
 case 'content':return L('M11 -321 Q17 -316 23 -321 M27 -323 Q33 -318 39 -323')+browN+L('M12 -288 Q20 -281 29 -287');
 case 'think':return dot(19,-327)+dot(34,-329)+L('M9 -338 Q16 -340 23 -337 M29 -342 Q35 -344 40 -341')+L('M15 -285 Q21 -288 27 -284');
 case 'closed':return L('M11 -321 L23 -321 M27 -323 L39 -323')+browN+L('M13 -284 L27 -285');
 default:return dot(17,-322)+dot(32,-324)+browN+L('M13 -284 L27 -285');}}
const HAIRS={
 p:'M-36 -322 C-44 -352 -22 -372 2 -366 C10 -378 30 -372 32 -360 C44 -362 48 -348 40 -338 C34 -344 22 -346 10 -344 C0 -340 -8 -334 -14 -324 C-16 -314 -18 -306 -24 -298 C-34 -302 -38 -312 -36 -322Z',
 curly:'M-38 -320 C-50 -330 -44 -350 -32 -352 C-34 -370 -12 -378 -2 -368 C6 -382 30 -378 30 -364 C44 -366 50 -350 42 -340 C34 -346 20 -348 8 -344 C-2 -340 -10 -332 -14 -322 C-16 -312 -20 -302 -26 -296 C-38 -298 -44 -310 -38 -320Z',
 short:'M-32 -320 C-36 -352 -10 -366 10 -362 C30 -360 42 -346 38 -332 C30 -338 10 -342 -6 -338 C-14 -334 -20 -326 -24 -314 C-28 -316 -31 -318 -32 -320Z',
 bun:'M-34 -316 C-40 -354 -6 -370 16 -360 C32 -354 40 -344 38 -334 C28 -342 10 -344 -4 -338 C-12 -332 -18 -320 -20 -300 C-22 -284 -26 -268 -34 -262 C-44 -280 -40 -300 -34 -316Z M-42 -352 C-54 -358 -54 -376 -40 -378 C-28 -380 -24 -366 -30 -356Z',
 long:'M-34 -316 C-40 -354 -6 -370 16 -360 C32 -354 40 -344 38 -334 C28 -342 10 -344 -4 -338 C-12 -332 -18 -320 -20 -300 C-20 -280 -24 -256 -36 -246 C-50 -270 -42 -296 -34 -316Z',
 bald:'M-30 -318 C-32 -332 -28 -340 -22 -344 C-20 -332 -20 -316 -24 -300 C-30 -304 -31 -312 -30 -318Z',
 side:'M-34 -320 C-40 -356 -6 -370 14 -362 C34 -356 44 -340 38 -326 C32 -340 14 -346 -2 -342 C-10 -336 -18 -324 -22 -310 C-28 -312 -33 -316 -34 -320Z'};
function head(o){const sk=o.skin||SK;const hc=o.hairColor||HAIR;const hs=HAIRS[o.hair||'p'];
 return `<rect x="-9" y="-276" width="18" height="30" fill="${sk}" stroke="${K}" stroke-width="3"/>
 <path d="M-30 -318 C-32 -350 -12 -362 6 -360 C28 -358 38 -342 38 -318 C38 -296 32 -278 16 -270 C2 -264 -16 -268 -24 -284 C-30 -294 -30 -306 -30 -318Z" fill="${sk}" stroke="${K}" stroke-width="3"/>
 <path d="M-26 -290 C-20 -276 -6 -268 8 -268 C-6 -274 -18 -284 -22 -298Z" fill="#000" opacity=".12"/>
 <path d="${hs}" fill="${hc}" stroke="${K}" stroke-width="2"/>
 <ellipse cx="-17" cy="-312" rx="8.5" ry="12" fill="${sk}" stroke="${K}" stroke-width="3"/><path d="M-19 -318 q5 6 0 12" stroke="${K}" stroke-width="2" fill="none"/>
 <path d="M30 -318 C${o.nose==='small'?'40 -314 50 -304 48 -298 C46 -292 38 -294 32 -296':'46 -314 62 -300 60 -292 C58 -284 44 -288 32 -294'}" fill="${sk}" stroke="${K}" stroke-width="3" stroke-linejoin="round"/>
 ${face(o.e)}
 ${o.glasses?`<circle cx="18" cy="-322" r="9" fill="none" stroke="${K}" stroke-width="2.4"/><circle cx="35" cy="-324" r="8" fill="none" stroke="${K}" stroke-width="2.4"/>`+L('M27 -323 L27 -323 M9 -322 L-12 -318'):''}
 ${o.mus?`<path d="M14 -292 Q24 -298 36 -292 Q26 -288 14 -292Z" fill="${o.musColor||HAIR}" stroke="${K}" stroke-width="1.5"/>`:''}
 ${o.gradcap?`<path d="M-40 -356 L6 -372 L52 -356 L6 -340Z" fill="${K}"/><rect x="-16" y="-360" width="40" height="18" fill="${K}"/>`+L('M48 -356 L52 -330',2):''}
 ${o.cap?`<path d="M-32 -336 C-30 -362 30 -366 38 -340 L66 -336 L38 -332 Z" fill="${o.cap}" stroke="${K}" stroke-width="2.5"/>`:''}
 ${o.sweat?`<path d="M-4 -340 q-5 8 0 11 q5 -3 0 -11Z" fill="#9fd0f0" stroke="${K}" stroke-width="1.5"/>`:''}`}
const ARMS={up:'M40 -228 L64 -300 L60 -380',down:'M40 -228 L50 -176 L56 -140',rest:'M40 -228 L56 -178 L92 -170',type:'M40 -228 L64 -184 L104 -196',knock:'M40 -228 L66 -200 L84 -236',
 hold:'M40 -228 L56 -184 L86 -206',point:'M40 -228 L76 -228 L104 -244',wave:'M40 -228 L62 -262 L70 -300',shrug:'M40 -228 L66 -196 L84 -214',chin:'M40 -228 L60 -196 L40 -278',
 phone:'M40 -228 L52 -186 L70 -230',pen:'M40 -228 L74 -238 L96 -276'};
const BACK={up:'M-38 -228 L-62 -300 L-44 -380',down:'M-38 -228 L-46 -176 L-40 -142',shrug:'M-38 -228 L-64 -196 L-82 -212',hip:'M-38 -228 L-58 -190 L-34 -160'};
// person facing right, feet at 0
function person(o={}){const sk=o.skin||SK;const tee=o.tee||TEE;
 const legs=o.sit?'M-27 -150 L74 -150 L74 -4 L50 -4 L50 -112 L-27 -112Z':o.walk?'M-27 -150 L-46 -4 L-22 -4 L-2 -104 L4 -104 L30 -4 L54 -4 L27 -150Z':'M-27 -150 L-30 -4 L-6 -4 L-2 -108 L4 -108 L9 -4 L32 -4 L27 -150Z';
 const shoes=o.sit?`<ellipse cx="68" cy="-3" rx="18" ry="6" fill="${K}"/>`:o.walk?`<ellipse cx="-32" cy="-3" rx="16" ry="6" fill="${K}"/><ellipse cx="44" cy="-3" rx="16" ry="6" fill="${K}"/>`:`<ellipse cx="-17" cy="-3" rx="16" ry="6" fill="${K}"/><ellipse cx="23" cy="-3" rx="16" ry="6" fill="${K}"/>`;
 const fa=ARMS[o.arm||'down']||o.arm;const ba=BACK[o.back||'down'];
 const body=o.gown?`<path d="M-34 -252 C-16 -258 18 -258 32 -252 C50 -240 56 -120 52 -6 L-50 -6 C-54 -120 -50 -240 -34 -252Z" fill="#26262b" stroke="${K}" stroke-width="3"/>`
  :o.dress?`<path d="M-30 -252 C-16 -258 18 -258 32 -252 C44 -246 50 -232 54 -206 L40 -200 L36 -214 L44 -80 L-44 -80 L-34 -214 L-40 -200 L-52 -206 C-48 -232 -42 -246 -30 -252Z" fill="${tee}" stroke="${K}" stroke-width="3" stroke-linejoin="round"/>`
  :`<path d="M-30 -252 C-16 -258 18 -258 32 -252 C44 -246 50 -232 54 -206 L40 -200 L36 -214 L30 -146 L-30 -146 L-34 -214 L-40 -200 L-52 -206 C-48 -232 -42 -246 -30 -252Z" fill="${tee}" stroke="${K}" stroke-width="3" stroke-linejoin="round"/>`;
 const legsSvg=o.gown?'':o.dress?`<path d="M-20 -82 L-22 -4 L-6 -4 L-4 -82Z M6 -82 L8 -4 L24 -4 L22 -82Z" fill="${sk}" stroke="${K}" stroke-width="3"/>`+shoes:`<path d="${legs}" fill="${o.pants||PANTS}" stroke="${K}" stroke-width="3" stroke-linejoin="round"/>`+shoes;
 return `<g>${legsSvg}${arm(ba,sk)}${body}
 ${o.bag?`<path d="M30 -250 L-36 -166" stroke="${K}" stroke-width="5"/><rect x="-60" y="-178" width="36" height="42" rx="7" fill="${BAG}" stroke="${K}" stroke-width="3"/>`:''}
 ${o.prop||''}${arm(fa,sk)}${o.propFront||''}${head({...o,skin:sk})}${o.top||''}</g>`}
const P=(x,y,s,o={})=>`<g transform="translate(${x},${y}) scale(${o.flip?-s:s},${s})">${person(o)}</g>`;
// props
const floor=(y=548)=>`<path d="M8 ${y} H392" stroke="${K}" stroke-width="3"/>`;
function door(x,sign,o={}){const y=o.y||230,w=o.w||104,h=o.h||318;const col=o.color||'#d4513e';const fs=o.fs||Math.min(32,Math.floor(w*1.7/Math.max(4,sign.length)));
 let s=`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${o.open?'#3b3b40':(o.fill||'#f4efe4')}" stroke="${K}" stroke-width="4"/>`;
 if(o.open){s+=`<path d="M${x} ${y} L${x-w*0.45} ${y+18} L${x-w*0.45} ${y+h-6} L${x} ${y+h}Z" fill="${o.fill||'#f4efe4'}" stroke="${K}" stroke-width="4"/>`;return s}
 s+=`<circle cx="${x+w-18}" cy="${y+h*0.53}" r="5" fill="${K}"/>`;
 if(sign) s+=`<g transform="rotate(${o.rot??-4} ${x+w/2} ${y+70})"><text x="${x+w/2}" y="${y+82}" text-anchor="middle" font-family="Patrick Hand SC,cursive" font-size="${fs}" fill="${col}" letter-spacing="1">${esc(sign)}</text></g>`;
 if(o.sub){const sl=wrap(o.sub,11);s+=`<rect x="${x+8}" y="${y+100}" width="${w-16}" height="${12+sl.length*19}" fill="#fff" stroke="${K}" stroke-width="2.5"/>`+sl.map((l,i)=>`<text x="${x+w/2}" y="${y+119+i*19}" text-anchor="middle" font-family="${FONT}" font-size="16" fill="${K}">${esc(l)}</text>`).join('')}
 if(o.plate) s+=`<rect x="${x+10}" y="${y+24}" width="${w-20}" height="34" rx="4" fill="#fff" stroke="${K}" stroke-width="2.5"/><text x="${x+w/2}" y="${y+46}" text-anchor="middle" font-family="${FONT}" font-size="${Math.max(13,Math.min(18,Math.floor((w-24)*1.9/o.plate.length)))}" fill="${K}">${esc(o.plate.toUpperCase())}</text>`;
 return s}
function windowNight(x,y,w=84,h=92,night=true){return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${night?'#3c4a6b':'#d9ecf7'}" stroke="${K}" stroke-width="4"/>${night?`<circle cx="${x+w*0.7}" cy="${y+h*0.3}" r="9" fill="#f4efd0"/>`:''}<path d="M${x+w/2} ${y} V${y+h} M${x} ${y+h/2} H${x+w}" stroke="${K}" stroke-width="3"/>`}
function desk(o={}){const y=o.y||452;let s=`<path d="M8 ${y} H392" stroke="${K}" stroke-width="4"/><rect x="8" y="${y}" width="384" height="${600-y}" fill="#eceae4"/>`;
 if(o.monitor) s+=`<rect x="236" y="${y-140}" width="16" height="140" fill="#e2e2e2" stroke="${K}" stroke-width="3"/><rect x="252" y="${y-152}" width="96" height="110" rx="8" fill="#e8e8e8" stroke="${K}" stroke-width="3.5"/><path d="M298 ${y-42} L292 ${y-12} H330 L324 ${y-42}" fill="#e8e8e8" stroke="${K}" stroke-width="3"/><path d="M236 ${y-140} L252 ${y-152} V${y-42} L236 ${y-32}Z" fill="#dff3ef" stroke="${K}" stroke-width="3"/><rect x="150" y="${y-14}" width="80" height="12" rx="3" fill="#d4d4d4" stroke="${K}" stroke-width="2.5"/>`;
 if(o.laptop){const lx=o.lx||200;s+=`<path d="M${lx} ${y-3} H${lx+92}" stroke="${K}" stroke-width="7" stroke-linecap="round"/><path d="M${lx+92} ${y-3} L${lx+108} ${y-96}" stroke="${K}" stroke-width="9" stroke-linecap="round"/><path d="M${lx+90} ${y-8} L${lx+104} ${y-90}" stroke="${o.glow||'#bfe8e2'}" stroke-width="4" stroke-linecap="round"/>`;}
 if(o.books) s+=[0,1,2,3,4].map(i=>`<rect x="${300-(i%2)*6}" y="${y-22-i*22}" width="80" height="22" fill="${['#e9b36f','#9fb4c8','#c4e3b6','#f5c9cf','#e3e3e3'][i]}" stroke="${K}" stroke-width="2.5"/>`).join('');
 return s}
const chair=(x=44,y=330)=>`<path d="M${x} ${y} V600 M${x} ${y} H${x+36} V470" stroke="${K}" stroke-width="5" fill="none"/>`;
// seated at desk: draw person, then desk on top
const seated=(o,d={})=>`${d.noChair?'':chair()}${P(d.x||126,612,0.95,{arm:'rest',...o})}${desk(d)}`;
function screen(x,y,w,h,inner){return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="#2b2b30" stroke="${K}" stroke-width="4"/><rect x="${x+12}" y="${y+12}" width="${w-24}" height="${h-24}" rx="6" fill="#fff"/>${inner}`}
function panel(inner,label,w=400){return {w,svg:`<svg viewBox="0 0 ${w} 600" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(label)}"><rect width="${w}" height="600" fill="#fff"/><g>${inner}</g><path d="M0 0H${w}V600H0Z M5 5V595H${w-5}V5Z" fill="#fff" fill-rule="evenodd"/><rect x="5" y="5" width="${w-10}" height="590" rx="3" fill="none" stroke="${K}" stroke-width="7"/></svg>`}}
const T=(x,y,txt,size=18,o={})=>`<text x="${x}" y="${y}" text-anchor="${o.a||'middle'}" font-family="${o.f||FONT}" font-size="${size}" fill="${o.c||K}" ${o.extra||''}>${esc(txt)}</text>`;
const phone=`<rect x="58" y="-262" width="20" height="36" rx="4" fill="#333" stroke="#111" stroke-width="2"/><rect x="61" y="-258" width="14" height="26" rx="2" fill="#bfe8e2"/>`;
function board(x,y,w,h,inner=''){return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fff" stroke="${K}" stroke-width="4"/><path d="M${x+10} ${y+h} v20 M${x+w-10} ${y+h} v20" stroke="${K}" stroke-width="4"/>${inner}`}
const VAR=[{hair:'short',tee:'#ffffff'},{hair:'side',tee:'#e9d8b0',glasses:1},{hair:'curly',tee:'#f5c9cf'},{hair:'bun',tee:'#d9cbe9',nose:'small',dress:1},{hair:'long',tee:'#c4e3b6',nose:'small'},{hair:'bald',tee:'#e3e3e3',mus:1},{hair:'short',tee:'#b7cdf0',skin:'#e2b08a'},{hair:'side',tee:'#f0c08a',skin:'#8a5a3c'}];
const X=(x,y,s,i,o={})=>P(x,y,s,{...VAR[i%VAR.length],...o});
const pchair=(x,y,s=1,c='#9fb4c8')=>`<g transform="translate(${x},${y}) scale(${s})"><rect x="-40" y="-120" width="110" height="12" rx="4" fill="${c}" stroke="#111" stroke-width="3"/><path d="M-34 -230 L-40 -116 L-30 -116 L-24 -230Z" fill="${c}" stroke="#111" stroke-width="3"/><path d="M-30 -108 L-34 0 M60 -108 L64 0" stroke="#111" stroke-width="5"/></g>`;
module.exports={pchair,phone,board,VAR,X,K,SK,SKD,HAIR,TEE,WT,PANTS,BAG,FONT,SANS,C,esc,wrap,bubble,narr,tweet,person,P,floor,door,windowNight,desk,chair,seated,screen,panel,T,L,arm};
