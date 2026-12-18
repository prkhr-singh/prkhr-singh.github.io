const {phone,board,X,C,bubble,narr,tweet,P,floor,door,windowNight,desk,seated,panel,T,L,WT,K}=require('./lib.js');
const R={hair:'curly',tee:'#c4e3b6',glasses:1}; // Raghu
const rows=[
[
 panel(`${floor()}${door(14,'',{w:70})}${door(316,'',{w:70,open:1})}${X(60,560,0.62,0,{e:'laugh',flip:1})}${X(330,560,0.62,2,{e:'laugh'})}${P(200,560,0.9,{e:'laugh',bag:1})}${narr(24,24,352,'IIT Bombay, 2011. The hostel, first night.')}${bubble(280,170,'Freshie! Mess closes at 9.',C.grey,330,330,{n:14})}`,'A loud hostel corridor on the first night'),
 panel(`${floor()}${board(200,180,180,150,`<text x="290" y="216" text-anchor="middle" font-family="Patrick Hand SC,cursive" font-size="20" fill="#111">MESS TIMINGS</text>`+['7:30 TO 9:30','12:30 TO 2:00','7:30 TO 9:00'].map((t,i)=>`<text x="290" y="${248+i*26}" text-anchor="middle" font-family="Patrick Hand SC,cursive" font-size="18" fill="#111">${t}</text>`).join(''))}${P(110,560,0.9,{e:'think',arm:'chin'})}${narr(24,24,352,"I'd planned to figure out life here. Mostly I figured out the mess timings.")}`,'He studies the mess timings'),
],
[
 panel(`${floor(520)}${windowNight(0,0,0,0,false)}${X(40,520,0.6,1,{e:'smile',arm:'point'})}${X(150,520,0.6,0,{e:'laugh',arm:'wave'})}${X(330,520,0.6,6,{flip:1,e:'smile',arm:'point'})}${P(250,520,0.6,{e:'wide'})}
 ${bubble(110,120,'Startups. Obviously.',C.grey,70,320,{n:12,size:17})}${bubble(290,90,'No. Policy is where the scale is.',C.grey,330,320,{n:14,size:17})}${bubble(150,230,'Markets decide. Next question.',C.grey,170,330,{n:13,size:17})}${narr(24,546,352,'A hostel roof. The clear ones.',{bottom:584})}`,'Friends argue fast on a hostel roof while he listens'),
 panel(`${floor(520)}${X(40,520,0.6,1,{e:'laugh'})}${X(150,520,0.6,0,{e:'laugh'})}${X(330,520,0.6,6,{flip:1,e:'laugh'})}${P(250,520,0.6,{e:'think',arm:'wave'})}${bubble(130,120,'Anyway. Cricket?',C.grey,120,320,{n:12,size:17})}${bubble(280,240,'About startups, I think...',C.me,270,330,{n:13,size:17})}`,'His answer comes too late'),
 panel(`${P(150,560,0.9,{e:'think',arm:'phone',top:phone})}${tweet(24,120,352,'16 Apr 2012','You make decisions and decision choose the course of your life.')}${bubble(300,330,'Did you make one?',C.feed,215,330,{n:10})}${narr(24,24,352,'I wanted to be near people who knew what they thought. Maybe some of it would rub off.')}`,'He tweets about decisions'),
 panel(`${P(160,560,0.9,{e:'smile',arm:'phone',top:phone})}${bubble(250,170,"I wrote one down. That's a start.",C.me,200,300,{n:14})}`,'He says he wrote one down'),
],
[
 panel(`${floor()}${board(20,110,150,170,[0,1,2,3,4].map(i=>`<path d="M34 ${140+i*28} H156" stroke="#111" stroke-width="2"/><path d="M${40+i*20} ${150+i*24} l6 6 l12 -14" stroke="#3a9a5b" stroke-width="3.5" fill="none"/>`).join(''))}${door(270,'',{w:110})}${X(318,560,0.9,0,{flip:1,e:'closed',arm:'down'})}${P(180,560,0.9,{e:'smile',arm:'knock'})}${bubble(250,130,'One more rehearsal. Ten minutes.',C.me,230,250,{n:13})}${narr(24,24,200,'Cultural week')}`,'He knocks on doors to get people to rehearsal'),
 panel(`${floor(500)}<rect x="8" y="500" width="384" height="96" fill="#e9d8b0"/>${X(50,500,0.6,0,{e:'laugh',arm:'wave'})}${X(120,500,0.6,4,{e:'laugh'})}${X(190,500,0.6,2,{e:'laugh',arm:'wave'})}${X(260,500,0.6,6,{e:'smile'})}${P(350,500,0.6,{e:'content',flip:1,arm:'hold',top:'<rect x="70" y="-250" width="34" height="46" fill="#fff" stroke="#111" stroke-width="2.5"/>'})}
 ${narr(24,24,352,"I wasn't the best singer or the best writer. I was the one who got everyone to turn up.")}`,'The team on stage, him at the side with a clipboard'),
],
[
 panel(`${P(110,560,0.9,{...R,e:'smile',arm:'hold',top:'<g transform="rotate(-8 90 -230)"><rect x="70" y="-270" width="120" height="70" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="130" y="-245" text-anchor="middle" font-family="Patrick Hand SC,cursive" font-size="20" fill="#111" text-decoration="line-through">PRAKHAR</text><text x="130" y="-214" text-anchor="middle" font-family="Patrick Hand SC,cursive" font-size="22" fill="#d4513e">PARHKAR</text></g>'})}
 ${bubble(220,120,"Parhkar. Reads everything before he has an opinion. It's literally your name.",C.raghu,150,250,{n:16,size:18})}${narr(24,546,200,'Raghu',{bottom:582})}`,'Raghu rearranges the letters of his name'),
 panel(`${P(90,560,0.9,{...R,e:'laugh'})}${X(330,560,0.9,0,{flip:1,e:'laugh'})}${P(210,560,0.9,{e:'neutral'})}${T(100,160,'HA HA',28)}${T(320,190,'HAHA',28)}`,'Everyone laughs, he does not yet'),
 panel(`${P(200,560,0.9,{e:'laugh'})}${T(300,200,'HA!',32)}${tweet(24,40,352,'29 Dec 2013','(Parhkar)* = Prakhar.')}`,'He laughs a beat later'),
],
[
 panel(`<circle cx="320" cy="110" r="34" fill="#f6d58b" stroke="#111" stroke-width="3"/><path d="M8 470 Q120 440 200 462 T392 452 V600 H8Z" fill="#ead6ad" stroke="#111" stroke-width="3"/>
 <g transform="translate(300,470)"><rect x="-8" y="-110" width="16" height="110" fill="#9fb4c8" stroke="#111" stroke-width="3"/><path d="M8 -96 L40 -92 L40 -80 L8 -84Z M-8 -104 L-44 -130" fill="#9fb4c8" stroke="#111" stroke-width="5"/></g>
 ${P(130,560,0.9,{e:'smile',arm:'hold',top:'<rect x="70" y="-246" width="40" height="52" fill="#fff" stroke="#111" stroke-width="2.5"/>'})}${tweet(24,24,352,'26 Jul 2013','On a CTARA project; I just hope that I’ll be able to help the bottom 80. Hopes are high, and so is the spirit.',{size:15})}`,'A village with a hand pump, notebook in hand',),
],
[
 panel(`${floor()}${['CORE','FMCG','FINANCE','CONSULT'].map((t,i)=>door(14+i*96,'',{w:84,plate:t})).join('')}${P(200,560,0.78,{e:'smile',arm:'knock'})}${tweet(24,24,352,'18 Jul 2014','Core ✓ / FMCG ✓ / Finance ✓ / Univ intern ✓ / Unconventional (GSoC) ✓ / And with this, consult ✓',{size:15})}`,'He knocks on every company door'),
 panel(`${floor()}${door(290,'',{w:90,h:220,y:328,plate:'startup'})}${P(220,560,0.9,{...R,e:'smile',walk:1})}${P(70,560,0.9,{e:'wide'})}${bubble(120,160,"You're not even sitting for placements?",C.me,110,250,{n:13})}${bubble(290,240,'I picked.',C.raghu,250,250)}`,'Raghu walks to a small startup door'),
 panel(`${floor()}${door(240,'',{w:120,open:1,plate:''})}<rect x="222" y="180" width="160" height="40" rx="4" fill="#fff" stroke="#111" stroke-width="2.5"/>${T(302,206,'ANALYTICS, GURGAON',15)}${P(120,560,0.9,{e:'content',bag:1})}${tweet(24,24,352,'13 Dec 2014','When I felt being indecisive, I took hard decisions. Now that I have took hard decisions, I feel it was better being indecisive. :P',{size:15})}`,'One door opens: an analytics firm'),
],
[
 panel(`${floor()}${X(60,560,0.55,0,{gown:1,gradcap:1,e:'laugh'})}${X(340,560,0.55,4,{gown:1,gradcap:1,flip:1,e:'smile'})}${P(200,560,0.9,{gown:1,gradcap:1,e:'content',flip:1})}${tweet(24,24,352,'28 Apr 2015','Thank God, IITB happened.')}`,'Convocation, he looks back at campus'),
 panel(`${floor()}${door(140,'IIT BOMBAY',{w:120,sub:'CHEMICAL ENGINEERING'})}${narr(24,24,352,'IIT happened to me. That was the kind thing about it, and the problem.')}`,'The IIT door, closed behind him'),
]];
module.exports={title:'Parhkar',years:'2011 to 2015',rows};
