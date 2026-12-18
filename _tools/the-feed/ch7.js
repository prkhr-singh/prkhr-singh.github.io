const {pchair,phone,board,X,C,bubble,narr,tweet,P,floor,door,windowNight,desk,seated,screen,panel,T,L,K}=require('./lib.js');
const FF='font-family="Patrick Hand SC,cursive"';
const tram=(x,y)=>`<g transform="translate(${x},${y})"><rect x="0" y="0" width="300" height="150" rx="16" fill="#9bc45a" stroke="#111" stroke-width="4"/><rect x="0" y="92" width="300" height="24" fill="#f2d04a" stroke="#111" stroke-width="3"/>${[0,1,2,3].map(i=>`<rect x="${18+i*70}" y="18" width="56" height="58" rx="6" fill="#e4f3ef" stroke="#111" stroke-width="3"/>`).join('')}</g>`;
const rows=[
[
 panel(`${floor()}<rect x="230" y="250" width="140" height="90" fill="#222" stroke="#111" stroke-width="3"/>${[0,1,2,3,4].map(i=>`<circle cx="${250+i*25}" cy="${280+(i%2)*20}" r="6" fill="${['#f2d04a','#e66','#7fcfc4','#b7cdf0','#f0c08a'][i]}"/>`).join('')}${T(300,366,'EVERYONE ELSE',14)}<path d="M40 560 V420 H190 V560" fill="#e9dfcf" stroke="#111" stroke-width="3"/>${P(110,548,0.8,{sit:1,e:'content',arm:'rest'})}${tweet(24,24,352,'26 Jan 2025',"Had such a JOMO when I chose not to attend Coldplay concerts nearby. / I had never been a fan. The only thing driving my interest was FOMO. I'm glad I sat out.",{size:14})}`,'He stays home on concert night'),
 panel(`${seated({e:'wide',arm:'type'},{laptop:1})}${tweet(24,24,352,'27 Jan 2025','My takeaway from this 10-second analysis from Deepseek. AI allows us to dive deep, really really deep.',{size:15})}${narr(24,546,352,'For the first time in years, going deep felt like a choice.',{bottom:584})}`,'He goes deep with AI'),
],
[
 panel(`${seated({e:'think',arm:'chin'},{laptop:1,books:1})}${screen(200,250,176,96,['PLAN A','PLAN B','PLAN C'].map((t,i)=>`<text x="214" y="${280+i*24}" ${FF} font-size="15" fill="#111">${t}</text><rect x="290" y="${268+i*24}" width="${40+i*18}" height="12" fill="${i==1?'#7fcfc4':'#ddd'}"/>`).join(''))}${narr(24,24,352,'March 2025. I spent ten hours choosing health insurance. Nobody asked me to. I wanted to understand it.')}`,'Ten hours on health insurance'),
 panel(`${P(200,560,0.85,{e:'content',arm:'phone',top:phone})}${tweet(24,40,352,'11 Mar 2025','There is no growth without learning and there is no learning without failure and there is no failure without trying and there is no trying without letting go of your ego. / So, you will grow the most in the areas where you have the least ego.',{size:14})}`,'He writes about ego'),
],
[
 panel(`${seated({e:'smile',arm:'type'},{laptop:1})}${bubble(270,110,"You've been quiet.",C.feedDim||'#d6dfee',290,340,{n:11})}${bubble(130,215,"I've been talking to someone else.",C.me,140,262,{n:12,size:18})}`,'The Feed is dimmer now'),
 panel(`${P(200,560,0.85,{e:'neutral',arm:'phone',top:phone})}${tweet(24,40,352,'23 Apr 2025','I have only a limited number of output tokens a day in me. The reason my frequency of X posts has decreased, because a lot more of these output tokens are being channelised into LLMs',{size:14})}`,'Output tokens'),
],
[
 panel(`${seated({e:'neutral',arm:'type'},{laptop:1})}${screen(170,210,206,120,`<text x="186" y="250" ${FF} font-size="17" fill="#111">WHAT SHOULD I DO</text><text x="186" y="276" ${FF} font-size="17" fill="#111">WITH MY LIFE?|</text>`)}${narr(24,24,240,'18 May 2025, late')}`,'He types a big question'),
 panel(`${seated({e:'think',arm:'rest'},{laptop:1})}${tweet(24,24,352,'18 May 2025','For every question in my mind, I’ve started to feel uncomfortable not having an answer and instantly want to reach out to an AI assistant for the answer. It’s beginning to feel like a crutch for the mind',{size:14})}`,'A crutch for the mind'),
 panel(`${seated({e:'closed',arm:'type'},{laptop:1})}${screen(170,210,206,120,`<text x="186" y="250" ${FF} font-size="17" fill="#111">WHAT SHOULD I|</text>`)}${narr(24,24,352,"Some questions shouldn't have an answer in ten seconds. I deleted it.")}`,'He deletes the question'),
],
[
 panel(`${floor()}<path d="M0 470 Q200 440 400 470" stroke="#9bc45a" stroke-width="6" fill="none"/>${P(200,560,0.85,{walk:1,e:'content',sweat:1})}`,'A run'),
 panel(`${floor()}${tram(130,320)}${P(70,560,0.75,{e:'content',arm:'rest'})}`,'A tram'),
 panel(`${floor()}<rect x="200" y="360" width="190" height="200" fill="#e9e2d6" stroke="#111" stroke-width="3"/><rect x="220" y="340" width="150" height="26" rx="6" fill="#cfe6f5" stroke="#111" stroke-width="3"/><circle cx="260" cy="330" r="14" fill="#fff" stroke="#111" stroke-width="2"/><circle cx="290" cy="326" r="10" fill="#fff" stroke="#111" stroke-width="2"/>${P(140,560,0.85,{e:'content',arm:'hold'})}`,'The dishes'),
 panel(`${floor()}<circle cx="320" cy="140" r="40" fill="#f2d04a" stroke="#111" stroke-width="3"/>${P(140,560,0.85,{walk:1,e:'closed'})}`,'A walk'),
],
[
 panel(`${seated({e:'smile',arm:'type'},{laptop:1})}${tweet(24,24,352,'18 May 2025','going to export data from my google account and feed it to locally-hosted LLM and ask it to write an autobiography based on that',{size:15})}${narr(24,546,352,'For once, I picked the what. The machine could do the how.',{bottom:584})}`,'He decides to export everything'),
],
[
 panel(`${floor()}${['KOTA','IIT BOMBAY','GURGAON','TOKYO','AUSTRALIA',''].map((t,i)=>door(20+i*94,t,{w:84,y:250,h:298,fs:t?Math.max(11,Math.min(20,Math.floor(84*1.1/t.length))):0})).join('')}<rect x="604" y="250" width="100" height="298" fill="#fff" stroke="#111" stroke-width="4" stroke-dasharray="12 8"/><circle cx="690" cy="410" r="5" fill="#111"/><path d="M620 296 q10 -14 20 0 t20 0 t20 0" stroke="#d4513e" stroke-width="4" fill="none"/>${P(752,560,0.85,{flip:1,e:'smile',arm:'point'})}${narr(24,24,420,'Every door so far had a sign someone else wrote.')}${bubble(540,110,"What's happening?",C.feed,560,240,{n:12})}${bubble(700,150,'I picked one.',C.me,745,262,{n:10})}`,'He draws his own door at the end of the corridor',800),
],
[
 panel(`<rect x="8" y="8" width="784" height="584" fill="#fff"/><text x="400" y="290" text-anchor="middle" ${FF} font-size="46" fill="#111">YOU MAKE DECISIONS.</text><text x="400" y="340" text-anchor="middle" ${FF} font-size="20" fill="#777">THE END, FOR NOW</text>`,'You make decisions.',800),
]];
module.exports={title:'Output tokens',years:'2025',rows};
