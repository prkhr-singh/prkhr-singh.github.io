const {phone,board,X,C,bubble,narr,tweet,P,floor,door,windowNight,desk,seated,screen,panel,T,L,WT,K}=require('./lib.js');
const R={hair:'curly',tee:'#c4e3b6',glasses:1};
const cup=(x,y)=>`<path d="M${x} ${y} h26 l-4 30 h-18Z" fill="#fff" stroke="#111" stroke-width="2.5"/><path d="M${x+6} ${y+8} h14" stroke="#c68d63" stroke-width="6"/><path d="M${x+6} ${y-6} q4 -8 0 -14 M${x+16} ${y-6} q4 -8 0 -14" stroke="#999" stroke-width="2" fill="none"/>`;
const stool=(x)=>`<rect x="${x-30}" y="470" width="60" height="10" fill="#c9a77c" stroke="#111" stroke-width="2.5"/><path d="M${x-22} 480 L${x-28} 548 M${x+22} 480 L${x+28} 548" stroke="#111" stroke-width="4"/>`;
const rows=[
[
 panel(`${floor()}${door(270,'',{w:104})}<rect x="20" y="470" width="150" height="40" fill="#d9e4f5" stroke="#111" stroke-width="3"/><path d="M20 510 v38 M170 510 v38" stroke="#111" stroke-width="4"/>${P(200,560,0.9,{e:'sad'})}${narr(24,24,200,'Gurgaon, 2015')}${tweet(24,80,352,'16 May 2015','Then: Open door, go out. Take left/right. Bang into any room. Talk whatever shit. Leave at your will. Or stay up all night. / Now: Nothingness',{size:14})}`,'An empty flat with one shut door'),
 panel(`${screen(90,150,220,330,`<rect x="116" y="200" width="168" height="70" rx="12" fill="#eef7f5" stroke="#111" stroke-width="2"/><text x="200" y="230" text-anchor="middle" font-family="system-ui,Arial" font-size="15" font-weight="700" fill="#111">Salary credited</text><text x="200" y="252" text-anchor="middle" font-family="system-ui,Arial" font-size="13" fill="#555">to your account</text>`)}${tweet(24,24,352,'31 Jul 2015','The highest balance ever in my bank account! #FirstSalary')}${narr(24,546,180,'Payday',{bottom:582})}`,'A salary notification on his phone'),
 panel(`${P(160,560,0.9,{e:'laugh',arm:'phone',top:phone})}${bubble(250,110,'So this is figuring it out?',C.feed,225,320,{n:14})}${bubble(110,250,'This is step one.',C.me,150,300,{n:10})}`,'The Feed asks, he grins'),
],
[
 panel(`${seated({e:'sweat',sweat:1},{monitor:1})}<g>${[0,1,2,3,4].map(r=>[0,1,2].map(c=>`<rect x="${258+c*28}" y="${310+r*16}" width="28" height="16" fill="${r==3&&c==1?'#f2a29a':'#fff'}" stroke="#999" stroke-width="1"/>`).join('')).join('')}</g>${P(345,600,0.85,{hair:'bald',mus:1,tee:'#e3e3e3',flip:1,arm:'point',e:'upset'})}${bubble(250,120,'This one cell. Check every cell.',C.grey,330,260,{n:13})}`,'A manager points to a red cell'),
 panel(`${seated({e:'smile',arm:'type'},{monitor:1})}${tweet(24,24,352,'6 Nov 2016','Do not overlook tiny mistakes (which I was pro at), they compound with time.')}${narr(24,546,352,"Inside the door, I was good. Give me a target and I'd hit it. I just never asked who set the target.",{bottom:252})}`,'He learns fast'),
],
[
 panel(`${floor()}${X(60,560,0.62,0,{e:'laugh',arm:'wave'})}${X(330,560,0.62,4,{flip:1,e:'laugh'})}${P(200,560,0.9,{e:'think',arm:'chin'})}${tweet(24,70,352,'9 Jan 2016','If you could wish for one thing from God, what would it be? / Ever increasing appetite for risk.')}${narr(24,24,220,"New Year's, 2016")}`,'At a party he makes a wish'),
 panel(`${P(160,560,0.9,{e:'neutral',arm:'phone',top:phone})}${bubble(240,140,'And are you going to do anything with it?',C.feed,225,320,{n:14})}`,'The Feed asks if he will act on it'),
 panel(`${P(160,560,0.9,{e:'closed',arm:'down'})}${T(250,240,'CLICK.',24)}`,'He closes the app'),
],
[
 panel(`${floor()}${stool(110)}${stool(300)}${P(110,590,0.9,{e:'neutral',arm:'hold',top:cup(80,-240)})}${P(300,590,0.9,{...R,flip:1,e:'smile',arm:'hold',top:cup(80,-240)})}${bubble(120,120,'What happened?',C.me,120,250,{n:12})}${bubble(290,170,'It shut. So, something new.',C.raghu,300,250,{n:12})}${narr(24,24,200,'Chai with Raghu')}`,'Chai with Raghu, the startup has shut'),
 panel(`${floor()}${stool(110)}${stool(300)}${P(110,590,0.9,{e:'wide',arm:'hold',top:cup(80,-240)})}${P(300,590,0.9,{...R,flip:1,e:'content',arm:'hold',top:cup(80,-240)})}${bubble(110,110,"You're not scared?",C.me,120,250,{n:10})}${bubble(290,180,'I picked it. I can pick again.',C.raghu,300,250,{n:12})}`,'Raghu says he can pick again'),
 panel(`${P(200,560,0.9,{e:'wide'})}${tweet(24,90,352,'26 Feb 2016','If not us, then who? If not now, then when?')}${narr(24,24,352,'I tweeted the brave lines. Raghu lived them.')}`,'He stares, then tweets the brave line'),
],
[
 panel(`${seated({e:'wide',arm:'type'},{laptop:1})}${screen(150,90,230,160,`<text x="172" y="134" font-family="system-ui,Arial" font-size="13" font-weight="700" fill="#111">A Japanese consulting firm</text><text x="172" y="158" font-family="system-ui,Arial" font-size="13" fill="#333">Clear grades. Clear targets.</text><text x="172" y="178" font-family="system-ui,Arial" font-size="13" fill="#333">Ranked against your peers.</text><rect x="172" y="196" width="80" height="26" rx="6" fill="#7fcfc4"/><text x="212" y="214" text-anchor="middle" font-family="system-ui,Arial" font-size="12" fill="#111">Talk?</text>`)}${narr(24,24,120,'2018')}`,'A recruiter email arrives'),
 panel(`${floor()}${door(230,'',{w:140})}<rect x="242" y="250" width="116" height="110" fill="#fff" stroke="#111" stroke-width="2.5"/>${['1','2','3','4'].map((n,i)=>`<text x="252" y="${276+i*24}" font-family="Patrick Hand SC,cursive" font-size="17" fill="#111">${n}.</text><rect x="272" y="${264+i*24}" width="${70-i*12}" height="12" fill="${i==2?'#7fcfc4':'#ddd'}"/>`).join('')}${P(110,560,0.9,{e:'wide'})}${narr(24,24,352,"I didn't go looking for it. But it had a scoreboard. I can't resist a scoreboard.")}`,'A door with a scoreboard on it'),
 panel(`${floor()}${door(230,'',{w:140,open:1})}${P(250,560,0.78,{walk:1,e:'smile'})}`,'He walks through'),
]];
module.exports={title:'#FirstSalary',years:'2015 to 2018',rows};
