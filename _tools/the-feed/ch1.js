const {phone,C,bubble,narr,tweet,P,floor,door,windowNight,desk,chair,seated,screen,panel,T,L,WT}=require('./lib.js');
const teen={bag:1};
const rows=[
[
 panel(`${windowNight(30,120)}${seated({e:'neutral',arm:'type'},{laptop:1})}${narr(24,24,250,'Melbourne, May 2025. Night.')}
 ${screen(206,150,174,118,`<text x="293" y="196" text-anchor="middle" font-family="system-ui,Arial" font-size="13" fill="#111">Exporting your data</text><rect x="232" y="210" width="122" height="14" rx="7" fill="#e6e6e6" stroke="#111" stroke-width="2"/><rect x="232" y="210" width="88" height="14" rx="7" fill="#7fcfc4"/>`)}`,'He exports his data on a laptop at night'),
 panel(`${windowNight(30,120)}${seated({e:'smile'},{laptop:1})}${bubble(280,100,'4,992 posts. Where do we start?',C.feed,300,350)}${bubble(130,200,'At the start, I guess.',C.me,150,262,{n:12})}`,'The Feed asks where to start'),
 panel(`${windowNight(30,120)}${seated({e:'sweat',sweat:1},{laptop:1})}${bubble(230,150,"Then you'll need to explain 2009.",C.feed,300,350,{n:15})}`,'The Feed asks about 2009'),
],
[
 panel(`${floor()}${door(268,'KOTA')}${P(120,560,0.9,teen)}${narr(24,26,230,"I didn't pick Kota.")}`,'A boy with a bag stands near a door painted KOTA'),
 panel(`${floor()}${door(268,'KOTA')}${P(170,560,0.9,{...teen,e:'up'})}${narr(24,26,230,'Nobody really did.')}`,'He looks up at the door'),
 panel(`${floor()}${door(280,'KOTA')}${P(48,560,0.6,{...teen,tee:WT,hair:'short'})}${P(116,560,0.6,{...teen,tee:WT,hair:'side'})}${P(184,560,0.6,teen)}${P(252,560,0.6,{...teen,tee:WT,hair:'curly'})}${narr(24,26,352,'It was simply where boys like me went next.')}`,'A line of boys with bags waits at the Kota door'),
],
[
 panel(`${seated({e:'neutral'},{monitor:1})}${bubble(276,170,"What's happening?",C.feed,250,316)}${narr(24,26,180,'14 April 2009')}`,'The computer asks what is happening'),
 panel(`${seated({e:'wide'},{monitor:1})}`,'He stares at the screen'),
 panel(`${seated({e:'upset',arm:'type'},{monitor:1})}${bubble(200,150,'Am upset about goin 2 KOTA.',C.me,170,262)}`,'He types his first tweet'),
 panel(`${windowNight(36,110)}${seated({e:'think',arm:'type'},{monitor:1})}${bubble(250,110,'I am wandering that why I am an internet addict.',C.me,190,262,{n:17})}${narr(24,24,0+352,'I told it more than I told anyone at home.',{bottom:578})}`,'Later he types again'),
],
[
 panel(`${seated({e:'laugh',arm:'wave'},{monitor:1,books:0})}${tweet(24,90,352,'25 May 2011','funtastic. secured 763rd rank in All India.')}${narr(24,24,150,'Kota, 2011')}`,'He celebrates his rank'),
 panel(`${floor()}${door(150,'IIT BOMBAY',{w:120})}
  <path d="M410 200 L300 300" stroke="#111" stroke-width="15" stroke-linecap="round"/><path d="M410 200 L300 300" stroke="#c68d63" stroke-width="9.5" stroke-linecap="round"/><path d="M302 298 L262 316" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/><path d="M262 316 L250 322" stroke="#d4513e" stroke-width="9" stroke-linecap="round"/>
  ${P(70,560,0.9,{e:'up',bag:1})}${narr(24,24,352,'Top rankers took Bombay or Delhi. So I took Bombay.')}`,'A hand paints IIT BOMBAY on a door'),
 panel(`${floor()}${door(150,'IIT BOMBAY',{w:120,sub:'CHEMICAL ENGINEERING'})}${P(70,560,0.9,{e:'neutral',bag:1})}${narr(24,24,352,'My rank picked the branch. I had no strong feelings about chemistry, so I let it.')}`,'A smaller sign slides on: Chemical Engineering'),
],
[
 panel(`${floor()}${P(110,560,0.9,{e:'neutral',arm:'shrug',back:'shrug'})}${P(320,560,1,{flip:1,hair:'short',hairColor:'#8d8d8d',mus:1,musColor:'#8d8d8d',tee:'#e9d8b0',e:'smile'})}${bubble(240,130,'Chemical engineering! So what will you do with it?',C.grey,300,250,{n:15})}${narr(24,24,200,'Summer 2011')}`,'A relative asks what he will do with chemical engineering'),
 panel(`${floor()}${P(150,560,0.9,{e:'smile',arm:'phone',top:phone})}${bubble(210,110,"You'll figure it out there?",C.feed,212,320)}${bubble(296,300,"That's how it works. You get through the door. Then you figure it out.",C.me,196,262,{n:14,size:17})}`,'The Feed asks and he answers'),
 panel(`${floor()}${door(230,'IIT BOMBAY',{w:120,open:1})}${P(250,560,0.78,{bag:1,walk:1})}`,'He walks through the IIT Bombay door'),
]];
module.exports={title:'The door marked Kota',years:'2009 to 2011',rows};
