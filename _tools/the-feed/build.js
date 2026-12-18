const fs=require('fs');const L=require('./lib.js');const {P,bubble,C,floor,phone,T}=L;
const cover=L.panel(`<rect x="8" y="8" width="784" height="584" fill="#fff"/><path d="M8 548H792" stroke="#111" stroke-width="4"/>
<text x="60" y="140" font-family="Patrick Hand SC,cursive" font-size="96" fill="#111">THE FEED</text>
<text x="64" y="196" font-family="Patrick Hand SC,cursive" font-size="28" fill="#555">CHOSEN</text><text x="64" y="232" font-family="Patrick Hand SC,cursive" font-size="22" fill="#555">A GRAPHIC NOVEL FROM 15 YEARS OF TWEETS</text>
${L.door(560,'',{w:120,y:230,h:318})}
<rect x="540" y="260" width="160" height="40" fill="#fff" stroke="#111" stroke-width="3" stroke-dasharray="8 6"/>
${P(330,548,0.78,{e:'think',arm:'phone',top:phone})}
${bubble(470,330,"What's happening?",C.feed,385,380,{n:12})}
<text x="60" y="580" font-family="Patrick Hand SC,cursive" font-size="18" fill="#111">PRAKHAR, 2009 TO 2025</text>`,'Cover: Prakhar with his phone, a blank door beside him',800);
const chs=[1,2,3,4,5,6,7].map(n=>require(`./ch${n}.js`));
const row=r=>`<div class="row">${r.map(p=>`<div class="pn" style="--w:${p.w/400}">${p.svg}</div>`).join('')}</div>`;
const html=`<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Feed: Chosen</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Patrick+Hand+SC&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light}
*{box-sizing:border-box}body{margin:0;background:#f6f4ef;color:#111;font-family:'Patrick Hand SC',cursive}
main{max-width:1180px;margin:0 auto;padding:24px 16px 80px}
.row{display:flex;gap:10px;margin:0 0 10px}
.pn{flex:var(--w) 1 0;min-width:0}.pn svg{display:block;width:100%;height:auto}
.cover .pn{flex:1}
h2{font-size:40px;margin:56px 0 4px;letter-spacing:.02em}.yrs{font-size:20px;color:#666;margin:0 0 18px}
nav{display:flex;flex-wrap:wrap;gap:8px 16px;margin:18px 0 0;font-size:20px}nav a{color:#111}
.hint{display:none;color:#777;font-size:16px;margin:8px 0}
footer{margin-top:60px;color:#777;font-size:18px}
@media (max-width:720px){
 main{padding:16px 0 60px}h2,.yrs,nav,.hint,footer{padding:0 16px}.hint{display:block}
 .row{overflow-x:auto;scroll-snap-type:x mandatory;padding:0 16px;gap:8px;-webkit-overflow-scrolling:touch}
 .pn{flex:0 0 calc(78vw * var(--w));scroll-snap-align:center}
 .pn[style*="--w:2"]{flex-basis:calc(92vw)}
 .cover{padding:0 16px}.cover .pn{flex:1 1 auto}
}
</style></head><body><main>
<div class="row cover">${'<div class="pn">'+cover.svg+'</div>'}</div>
<nav>${chs.map((c,i)=>`<a href="#ch${i+1}">${i+1}. ${c.title}</a>`).join('')}</nav>
<p class="hint">Swipe each row sideways to read on.</p>
${chs.map((c,i)=>`<section id="ch${i+1}"><h2>Chapter ${i+1}. ${c.title}</h2><p class="yrs">${c.years}</p>${c.rows.map(row).join('')}</section>`).join('\n')}
<footer>Drawn from Prakhar's tweets. Some scenes and lines are imagined. Not for sharing yet.</footer>
</main></body></html>`;
fs.writeFileSync('out/index.html',html);
fs.writeFileSync('out/cover.svg',cover.svg);
console.log(html.length, /undefined|NaN/.test(html));
