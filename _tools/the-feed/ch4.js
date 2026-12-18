const {phone,board,X,C,bubble,narr,tweet,P,floor,door,windowNight,desk,seated,screen,panel,T,L,WT,K}=require('./lib.js');
const table=(x,y,w)=>`<rect x="${x}" y="${y}" width="${w}" height="14" fill="#c9a77c" stroke="#111" stroke-width="3"/><path d="M${x+14} ${y+14} V548 M${x+w-14} ${y+14} V548" stroke="#111" stroke-width="5"/>`;
const chairR=(x)=>`<path d="M${x} 400 V548 M${x} 480 H${x+40} V548" stroke="#111" stroke-width="5" fill="none"/>`;
const wife={hair:'bun',tee:'#e9a3b0',nose:'small',dress:1};
const rows=[
[
 panel(`${floor()}${board(150,110,230,230,[['P.S.','#7fcfc4'],['K.M.','#eee'],['A.R.','#eee'],['S.T.','#eee'],['D.V.','#eee']].map(([n,c],i)=>`<rect x="165" y="${130+i*40}" width="${170-i*24}" height="28" fill="${c}" stroke="#111" stroke-width="2"/><text x="172" y="${150+i*40}" font-family="Patrick Hand SC,cursive" font-size="18" fill="#111">${i+1}. ${n}</text>`).join('')+'<path d="M350 300 V150 M340 162 L350 148 L360 162" stroke="#3a9a5b" stroke-width="4" fill="none"/>')}${P(90,560,0.9,{e:'laugh',arm:'point'})}${narr(24,24,352,'2018. Clear scoreboard, a few peers to beat. I went all in.')}${narr(24,546,352,'A new title every spring.',{bottom:584})}`,'His name climbs the scoreboard'),
],
[
 panel(`${floor()}${table(130,420,140)}${X(330,560,0.9,6,{flip:1,e:'smile',arm:'hold',top:'<rect x="66" y="-256" width="70" height="44" fill="#fff" stroke="#111" stroke-width="2.5"/><text x="101" y="-226" text-anchor="middle" font-size="18" fill="#111">プラカル</text>'})}${P(80,560,0.9,{e:'wide'})}${bubble(250,140,'In English this reads... Mr. Placard.',C.grey,300,250,{n:13})}${narr(24,24,220,'Tokyo, December 2018')}`,'A colleague writes his name in Japanese'),
 panel(`${floor()}${P(400,560,0.95,{e:'laugh',arm:'up',back:'up',top:'<g transform="translate(-115,-476)"><rect x="0" y="0" width="230" height="96" fill="#fff" stroke="#111" stroke-width="4"/><text x="115" y="62" text-anchor="middle" font-family="Impact,Arial Black,sans-serif" font-size="34" fill="#111">MR. PLACARD</text></g>'})}${tweet(24,24,330,'12 Dec 2018','My name when written in Japanese and then translated into English reads “Mr. Placard”',{size:15})}${narr(460,546,316,'A man holding a sign someone else wrote.',{bottom:584})}`,'He holds up a sign that says Mr. Placard',800),
],
[
 panel(`${floor()}${table(20,440,150)}${chairR(30)}${chairR(120)}${P(260,560,0.9,{flip:1,e:'wide',sweat:1,arm:'point'})}${tweet(24,24,352,'21 Jan 2019','Never realised how much psychological security it provided until I went to present as being the senior-most person. No safety net. Anxiety shooting through',{size:14})}`,'Presenting alone, empty seats behind him'),
 panel(`${floor()}${table(200,440,180)}${X(330,520,0.7,1,{flip:1,e:'neutral'})}${X(240,520,0.7,5,{flip:1,e:'neutral'})}${P(100,560,0.9,{e:'think',arm:'chin'})}${bubble(290,140,'...',C.grey,280,260,{n:6})}${narr(24,24,200,'He pauses. They wait.')}`,'The client waits while he thinks'),
 panel(`${floor()}${table(200,440,180)}${X(330,520,0.7,1,{flip:1,e:'smile'})}${X(240,520,0.7,5,{flip:1,e:'smile'})}${P(100,560,0.9,{e:'smile',arm:'point'})}${bubble(150,150,"Here's what I think, and why.",C.me,120,250,{n:12})}${narr(24,546,352,'A little late. Right.',{bottom:584})}`,'He answers and gets it right'),
],
[
 panel(`${floor()}${table(150,420,150)}${chairR(260)}<rect x="290" y="378" width="16" height="42" fill="#e9b36f" stroke="#111" stroke-width="2"/>${P(130,560,0.9,{e:'neutral',arm:'rest'})}${X(360,560,0.55,0,{e:'closed'})}${tweet(24,24,352,'2 Mar 2019','This trip is so solo that I’m sitting at this restaurant for 10 minutes now and nobody has come to take my order because they think I’m waiting for someone.',{size:14})}${narr(24,546,240,'A trip on his own, 2019',{bottom:584})}`,'Alone at a table for two'),
],
[
 panel(`${floor()}${table(100,430,200)}<path d="M180 427 H250 L262 362" stroke="#111" stroke-width="6" fill="none"/>${P(160,560,0.9,{e:'neutral',arm:'rest'})}${P(370,560,0.8,{flip:1,hair:'short',hairColor:'#8d8d8d',mus:1,musColor:'#8d8d8d',tee:'#e9d8b0',e:'laugh',arm:'point'})}${bubble(270,140,'He makes plans for very big companies.',C.grey,340,270,{n:14})}${narr(24,24,200,'Home, 2020')}`,'At home, his father explains his job to a neighbour'),
 panel(`${P(160,560,0.9,{e:'wide',arm:'phone',top:phone})}${bubble(110,110,'Congratulations!!',C.grey,200,320,{n:10,size:17})}${bubble(300,90,'Proud of you!',C.grey,230,320,{n:10,size:17})}${bubble(300,210,'AIR 242!',C.grey,230,330,{n:10,size:17})}`,'Congratulations pour in'),
 panel(`${tweet(24,90,352,'4 Aug 2020','Certain Prakhar Singh has secured AIR 242 in UPSC Civil Services Examination today. And I have been congratulated by friends and acquaintances.',{size:15})}${P(200,560,0.75,{e:'think',arm:'chin'})}`,'His namesake has the rank'),
],
[
 panel(`${floor()}<rect x="60" y="110" width="200" height="60" fill="#fff" stroke="#111" stroke-width="3"/>${T(160,152,'AIR 242',30,{f:'Impact,Arial Black,sans-serif'})}${P(160,560,0.95,{e:'smile',tee:'#ffffff',hair:'side',arm:'wave'})}${table(470,430,240)}${P(560,560,0.95,{e:'neutral',arm:'rest'})}<path d="M400 40 V560" stroke="#111" stroke-width="3" stroke-dasharray="10 10"/>${bubble(560,110,'Which one are you?',C.feed,600,200,{n:12})}${bubble(640,240,"The one who didn't sit for it.",C.me,600,270,{n:14})}`,'Two Prakhars, one with the rank, one at the dining table',800),
 panel(`${floor()}${table(100,430,200)}<path d="M180 427 H250 L262 362" stroke="#111" stroke-width="6" fill="none"/>${P(160,560,0.9,{e:'sad',arm:'chin'})}${tweet(24,40,352,'24 Nov 2020','I miss the office.')}`,'He misses the office'),
],
[
 panel(`${floor()}${P(140,560,0.9,{e:'content',top:'<path d="M-30 -250 Q0 -200 30 -250" stroke="#f2a13b" stroke-width="10" fill="none" stroke-dasharray="2 8" stroke-linecap="round"/>'})}${P(260,560,0.85,{...wife,flip:1,e:'content'})}${narr(24,24,120,'2021')}`,'He marries, one quiet happy panel'),
 panel(`${floor()}${['KICKOFF','DECK','FINAL','KICKOFF'].map((t,i)=>door(14+i*96,'',{w:84,plate:t})).join('')}${P(200,560,0.78,{e:'closed',arm:'knock'})}${narr(24,24,352,'Same kickoff, same deck, same final meeting.')}`,'Identical doors, the projects repeat'),
 panel(`${floor()}<rect x="240" y="420" width="70" height="100" rx="10" fill="#9fb4c8" stroke="#111" stroke-width="3"/><path d="M262 420 V400 H288 V420" stroke="#111" stroke-width="4" fill="none"/><circle cx="255" cy="530" r="8" fill="#111"/><circle cx="295" cy="530" r="8" fill="#111"/>${P(150,560,0.9,{e:'closed',arm:'rest'})}${tweet(24,24,352,'16 Dec 2022','I used to travel because I liked it. Folks around me noticed it and I got branded as a traveller. Now I don’t like travel as much. But I do travel to maintain the brand',{size:14})}`,'Travelling to maintain the brand'),
 panel(`${floor()}${door(150,'',{w:100,plate:'jobs'})}${door(280,'',{w:100,plate:'MBA abroad'})}${P(80,560,0.9,{e:'sad',arm:'knock'})}${narr(24,24,352,'Promoted every year, and bored. I knocked on other doors. None of them opened.')}`,'He knocks on other doors, none open'),
]];
module.exports={title:'Mr. Placard',years:'2018 to 2022',rows};
