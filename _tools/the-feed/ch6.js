const {pchair,phone,board,X,C,bubble,narr,tweet,P,floor,door,windowNight,desk,seated,screen,panel,T,L,WT,K}=require('./lib.js');
const table=(x,y,w)=>`<rect x="${x}" y="${y}" width="${w}" height="14" fill="#c9a77c" stroke="#111" stroke-width="3"/><path d="M${x+14} ${y+14} V548 M${x+w-14} ${y+14} V548" stroke="#111" stroke-width="5"/>`;
const ochair=(x)=>`<rect x="${x}" y="300" width="70" height="110" rx="14" fill="#555" stroke="#111" stroke-width="3"/><rect x="${x-6}" y="400" width="96" height="20" rx="6" fill="#555" stroke="#111" stroke-width="3"/><path d="M${x+42} 420 V520 M${x+10} 540 L${x+42} 520 L${x+74} 540" stroke="#111" stroke-width="5" fill="none"/>`;
const ticket='<rect x="76" y="-226" width="26" height="34" fill="#fff" stroke="#111" stroke-width="2"/><text x="89" y="-203" text-anchor="middle" font-size="13" font-family="Patrick Hand SC,cursive" fill="#111">47</text>';
const rows=[
[
 panel(`${floor()}${board(170,120,210,170,'<rect x="200" y="156" width="150" height="90" fill="none" stroke="#d4513e" stroke-width="4" stroke-dasharray="14 12"/><text x="275" y="210" text-anchor="middle" font-family="Patrick Hand SC,cursive" font-size="26" fill="#bbb">PRAK</text>')}${ochair(260)}${P(100,560,0.9,{e:'sad'})}${narr(24,24,352,'Early 2024. The manager left. New ones came and went. Nobody said what came next.')}`,'The manager chair is empty, his name half rubbed out'),
 panel(`${floor()}${P(200,560,0.9,{e:'think',arm:'chin'})}${narr(24,24,352,"I could have just taken on more. That's how people get promoted. But nobody said it would count, so I waited for someone to say it.")}`,'He waits for someone to say it'),
],
[
 panel(`${floor()}${door(640,'',{w:120,open:1})}${pchair(100,548,1)}${pchair(220,548,1)}${pchair(340,548,1)}${P(220,548,0.95,{sit:1,e:'neutral',arm:'hold',top:ticket})}${X(520,560,0.85,0,{walk:1,e:'smile'})}${X(610,560,0.75,4,{walk:1,e:'smile'})}${bubble(430,110,"What's happening?",C.feed,330,240,{n:12})}${bubble(140,170,'Waiting for it to be clear.',C.me,200,230,{n:12})}${narr(560,546,210,'A waiting room',{bottom:584})}`,'He waits in a plastic chair while others walk through',800),
],
[
 panel(`${floor()}${table(150,430,220)}<g transform="rotate(-6 260 410)"><rect x="210" y="380" width="110" height="50" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="265" y="412" text-anchor="middle" font-family="Patrick Hand SC,cursive" font-size="20" fill="#111">15 | 15</text></g>${P(110,560,0.9,{e:'sad',arm:'rest'})}${tweet(24,24,352,'20 Feb 2024','I left home at the age of 15 to pursue my studies and work. Now, at 30, I realize that I’ve spent as much time away from my family as I have with them.',{size:14})}`,'He does the maths on a napkin'),
 panel(`${floor()}${['KOTA','IIT','GURGAON','MELB'].map((t,i)=>door(20+i*94,t,{w:80,y:300,h:248,rot:0,fs:Math.min(18,Math.floor(80*1.25/t.length))})).join('')}${narr(24,24,352,"Every door I went through had taken me a little further away. I'd never chosen the distance either.")}`,'A row of doors, each further away'),
],
[
 panel(`${floor()}<g><rect x="240" y="300" width="16" height="70" fill="#555" stroke="#111" stroke-width="2"/><rect x="226" y="290" width="44" height="22" rx="4" fill="#333"/><rect x="226" y="360" width="44" height="22" rx="4" fill="#333"/></g>${P(140,560,0.9,{e:'laugh',arm:'up',sweat:1})}${narr(24,24,352,"The energy didn't disappear. It just went wherever the return was clear.")}${narr(24,546,120,'5:30 am',{bottom:584})}`,'Early mornings at the gym'),
 panel(`<rect x="40" y="150" width="320" height="220" rx="10" fill="#eef4f8" stroke="#111" stroke-width="3"/><path d="M70 300 C110 210 160 280 200 230 S300 270 330 190" stroke="#d4513e" stroke-width="4" stroke-dasharray="10 8" fill="none"/>${[[70,300],[200,230],[330,190]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="9" fill="#d4513e" stroke="#111" stroke-width="2"/>`).join('')}${T(200,400,'FIVE WEEKS ACROSS THE US',20)}${narr(24,24,220,'Route plans')}`,'A route plan for five weeks across the US'),
 panel(`${screen(30,150,340,250,['HOUSE A','HOUSE B','HOUSE C','HOUSE D'].map((h,i)=>`<text x="60" y="${206+i*44}" font-family="Patrick Hand SC,cursive" font-size="19" fill="#111">${h}</text><rect x="170" y="${190+i*44}" width="${60+i*30}" height="18" fill="${i==2?'#7fcfc4':'#ddd'}"/>`).join(''))}${narr(24,24,220,'House spreadsheets')}`,'Spreadsheets of houses'),
],
[
 panel(`<rect x="230" y="10" width="120" height="540" fill="#cfe6f5"/><path d="M250 20 V540 M280 20 V540 M310 20 V540 M335 20 V540" stroke="#fff" stroke-width="5"/><path d="M60 330 A170 170 0 0 1 392 300" stroke="#e66" stroke-width="7" fill="none" opacity=".6"/><path d="M70 340 A160 160 0 0 1 392 312" stroke="#f2c14e" stroke-width="7" fill="none" opacity=".6"/><path d="M80 350 A150 150 0 0 1 392 324" stroke="#7fcfc4" stroke-width="7" fill="none" opacity=".6"/><path d="M8 520 Q100 480 200 500 T392 490 V600 H8Z" fill="#b9b2a5" stroke="#111" stroke-width="3"/>${P(140,560,0.85,{e:'content',sweat:1})}${narr(24,24,220,'Yosemite, August 2024')}${narr(24,546,352,'I learn nothing from reading about a place. I have to stand in it.',{bottom:584})}`,'Soaked on the Mist Trail under a rainbow'),
 panel(`${P(200,560,0.85,{e:'smile',arm:'phone',top:phone})}${tweet(24,40,352,'4 Aug 2024','Prior to the trip, I got feedback on my itinerary that it is city heavy and doesn’t have enough nature. I argued I’m going to many national parks. They said you are not spending enough time there. And I agree with the sentiment now.',{size:14})}`,'He tweets that the feedback was right'),
],
[
 panel(`${seated({e:'wide',arm:'type'},{laptop:1})}${tweet(24,24,352,'19 Aug 2024','Unintended effect of AI - you delegate less and own more just because you feel you’ll be able to do it on your own',{size:15})}`,'AI does a week of work in an afternoon'),
 panel(`${seated({e:'laugh'},{laptop:1})}${bubble(270,110,'You sound excited.',C.feed,300,350,{n:11})}${bubble(140,210,"I don't have to wait for anyone to say yes.",C.me,150,262,{n:13,size:18})}`,'He is excited'),
 panel(`${seated({e:'closed'},{laptop:1})}${narr(24,24,352,"He doesn't act on it yet. He lets it sit.")}`,'He lets it sit'),
],
[
 panel(`${P(200,560,0.85,{e:'neutral',arm:'phone',top:phone})}${tweet(24,40,352,'20 Oct 2024','My changed beliefs: / Passion-driven career with a never-settle attitude -> job stability / work as primary identity -> work-life balance',{size:15})}${narr(24,546,180,'October 2024',{bottom:584})}`,'He writes down his changed beliefs'),
 panel(`${floor()}${door(520,'',{w:120})}${pchair(100,548,1)}${pchair(220,548,1)}<path d="M84 430 L130 330 L170 330 L150 436Z" fill="#7f8b9c" stroke="#111" stroke-width="3"/>${P(220,548,0.95,{sit:1,e:'content',arm:'rest',back:'down'})}${narr(380,24,390,'Some of those changes were wisdom. Some of them were me making peace with a room I had never chosen to sit in.')}`,'Settled in the waiting room, jacket on the chair',800),
]];
module.exports={title:'Waiting room',years:'2024',rows};
