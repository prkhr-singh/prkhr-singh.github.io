"""What changes with the month and the hour. Day colours are picked by hand for each season; dusk and night are graded from them."""
import numpy as np
def _h(s): return np.array([int(s[i:i+2],16) for i in (1,3,5)],float)
def _s(c): return '#%02x%02x%02x'%tuple(int(round(v)) for v in np.clip(c,0,255))
def night(c,k=1.): c=_h(c)/255; return _s((c**1.22*np.array([.66,.74,.98])*k)*255*.88+np.array([14,30,52])*.42)
def dusk(c): c=_h(c); return _s(c*np.array([1.02,.86,.80])*.90+np.array([214,116,104])*.10)
def grade(P,f,skip=()):
    g=lambda v: f(v) if isinstance(v,str) and v.startswith('#') else [g(x) for x in v] if isinstance(v,list) else tuple(g(x) for x in v) if isinstance(v,tuple) else v
    return {k:(v if k in skip else g(v)) for k,v in P.items()}
# ---- the painting: a mango tree and its field, on the calendar of north India
O=dict(bg='#f3f8f8',sun='#ffc148',mist=0,fruitn=0.,bloom=None,water=0,fleckn=1.,
 cloud='#f2efe9',hills=[('#a9b6d6','#bac3dd'),('#8a9dcb','#a2b2d6'),('#7291b4','#8fb0b9')],woods=['#5d8a6c','#7ba36f','#4a7560','#93b27a'],
 trunk=['#5a3d33','#7b5642','#93705a','#41302f'],leaf=[(0,'#143c2c'),(.3,'#1f5a37'),(.55,'#3c7f3c'),(.8,'#7fae45'),(1,'#c2cf5b')],fruit=[(0,'#c24a10'),(.5,'#ef7c14'),(1,'#ffb52e')],
 wall='#fbf6ea',wallsh='#c9d0e2',roof='#d2492f',roof2='#a93427',win='#4a5f7f',bank='#b79b6b',train='#b8322a',coach=['#2f6fae']*3,line='#5b5350',smoke='#ffffff')
ORCHARD=dict(
 summer=dict(O,fruitn=1.,sky=[(0,'#7fb0d2'),(.35,'#a5c8dc'),(.62,'#cfdadb'),(.82,'#efdcc6'),(1,'#f7dcae')],far=['#e6bd55','#d9b45e','#c7ab5c','#efd07a'],field=['#efb73a','#e39d2c','#f6cd5c','#d98f35'],green=['#9aa345','#7f8f3c','#b7a94a','#6f8338'],fleck=['#ffffff','#f6a6b8','#e2483a','#f7f0cf','#ef5f8a','#e2483a','#f28c1f'],shade='#8a7a34'),
 rains=dict(O,sun=None,water=1,fleckn=.25,sky=[(0,'#6f8496'),(.35,'#8a9ca9'),(.62,'#a9b6ba'),(.82,'#c4cdc9'),(1,'#d5dccd')],cloud='#dfe4e4',hills=[('#93a7b8','#a5b7c3'),('#738fa0','#89a3ae'),('#5b8280','#739a90')],woods=['#3f7a58','#5a9465','#2f6350','#74a86c'],
   leaf=[(0,'#0d3a2c'),(.3,'#175a3a'),(.55,'#2f8545'),(.8,'#62ad4c'),(1,'#a3d15f')],far=['#8fc160','#74b058','#5b9f55','#a7cf6c'],field=['#6fb84a','#54a544','#8fcb55','#3f9143'],green=['#2f7d42','#256b3c','#479a48','#1f5c38'],fleck=['#ffffff','#f7f0cf','#ffffff','#f6a6b8','#ffffff','#f7f0cf','#ffffff'],shade='#22603c'),
 autumn=dict(O,fleckn=.35,sky=[(0,'#5f9fd0'),(.35,'#86b9dc'),(.62,'#b4d3e2'),(.82,'#dbe3dc'),(1,'#f0e2c2')],cloud='#ffffff',far=['#c9c460','#b2ba5c','#98ac58','#dccd72'],field=['#c6bd4c','#a9ad45','#dbc85e','#8fa244'],green=['#5f9447','#4a8040','#7fa84c','#3a6d3a'],fleck=['#ffffff','#f7f0cf','#ffffff','#f7f0cf','#f6a6b8','#ffffff','#f3c51d'],shade='#4d7a3a'),
 winter=dict(O,sun='#ffd070',mist=1,bloom=['#f4e3b0','#e9c98e','#f7d9c0','#dba877'],fleckn=.4,sky=[(0,'#a9bfd0'),(.35,'#c0d0da'),(.62,'#d6dedf'),(.82,'#ecdfd2'),(1,'#f6dfc0')],cloud='#f6f3ec',hills=[('#c3cbdc','#cfd6e2'),('#acb9d2','#bcc8da'),('#98adbf','#acc0c6')],woods=['#86a68e','#9ab694','#769a86','#aec09a'],
   far=['#f0d548','#e8cf4a','#cfc858','#f7e06a'],field=['#fbd31c','#f4c40a','#ffe14a','#eab80e'],green=['#6fa03c','#55893a','#97b441','#437a38'],fleck=['#fff3a0','#ffffff','#fff3a0','#ffe14a','#ffffff','#fff3a0','#ffe14a'],shade='#7c9434'))
def orchard(season,hour):
    D=ORCHARD[season]
    if hour=='day': return D
    if hour=='dusk':
        P=grade(D,dusk,('bg',)); wet=season=='rains'
        P.update(sky=[(0,'#6f86ab'),(.35,'#a39fbd'),(.6,'#dba8a6'),(.82,'#f4b183'),(1,'#ffd58d')] if not wet else [(0,'#5f6f8c'),(.35,'#857f9b'),(.62,'#b0909b'),(.82,'#d29d90'),(1,'#e9b58c')],cloud='#f7c7ae' if not wet else '#b9a3ad',sun='#fb9a4a' if not wet else None,win='#ffd98a',smoke='#fbe3d6'); return P
    P=grade(D,night,('bg',)); wet=season=='rains'
    P.update(bg='#0f1b22',sky=[(0,'#13243f'),(.35,'#1b3560'),(.65,'#2c5480'),(.85,'#4a7a97'),(1,'#7fa3a0')] if not wet else [(0,'#13202f'),(.35,'#1c3044'),(.65,'#2c475a'),(.85,'#436271'),(1,'#5d7d82')],cloud='#3d6590' if not wet else '#33495a',
      hills=[('#38597f','#436a90'),('#2a466f','#34557f'),('#1f3a5a','#294b64')],leaf=[(0,'#0a1f27'),(.3,'#113238'),(.55,'#1f5048'),(.8,'#4a7a62'),(1,'#9ab98a')],trunk=['#231f30','#3a3145','#57496a','#17151f'],
      fruit=[(0,'#a8430f'),(.5,'#e87a18'),(1,'#ffc04a')],sun='#fff2c2' if not wet else None,win='#ffd36b',smoke='#a9bdd2',line='#1a1f2b',wall='#93a7c4',wallsh='#4d638a'); return P
# ---- ink and wash: a gum tree, on the calendar of south-east Australia
W=dict(bg='#f3f8f8',ink='#14252c',twig='#14252c',star=False,win='#f7dfa0',gr=['#2f5b5d','#7b9a92'],fg='grass',fgn=1.,mist=0)
WASH=dict(
 summer=dict(W,a='#1f6fae',b='#4a9ad0',c='#185489',far='#f3dfc4',sun='#ee5f3a',sun2='#f9a04c',blossom=['#d8372f','#ee5a45','#b8262b','#5f8f5a'],shade='#2f5f45',stem=['#c98a2a','#e2ad4a','#a86f22'],dot=['#7a4a1e','#c98a2a','#e2ad4a','#d8572f','#14252c']),
 autumn=dict(W,a='#3f6f80',b='#7ea3a6',c='#2f5566',far='#f2cfa6',sun='#e98a3a',sun2='#f7bd66',blossom=['#c9c39a','#e9e2c0','#a9ad84','#dcd0a0'],shade='#5f6b4a',stem=['#a5562c','#c9793a','#7f3f24'],dot=['#5a3a2a','#a5562c','#14252c','#d99a1b','#c9793a']),
 winter=dict(W,mist=1,a='#6a8798',b='#a3b8c0',c='#547284',far='#eef2f0',sun='#f3d98a',sun2='#fbeec0',blossom=['#e9efee','#cfdcda','#f7faf9','#b4c6c4'],shade='#6f8886',fg='wattle',fgn=.5,wattle=['#ecc65a','#f6dc86','#c99f3a'],stem=['#8a9a86','#a9b5a0','#6f8070'],dot=['#5f7a80','#14252c','#8fa5a8','#5f7a80','#d9b85a']),
 spring=dict(W,a='#1f5f9c',b='#3f86bd',c='#174a80',far='#e6eef4',sun='#f07a4c',sun2='#f7a55a',blossom=['#fbfdfc','#e9f0ee','#ffffff','#cfdcd6'],shade='#4d6b66',fg='wattle',wattle=['#f4b81f','#ffd24a','#dd9410'],stem=['#6f9a5b','#8fae6b','#4f8a63'],dot=['#2f6b58','#14252c','#6f9a5b','#ea86a0','#d99a1b']))
def wash(season,hour):
    D=WASH[season]
    if hour=='day': return D
    if hour=='dusk':
        P=dict(D); P.update(a='#5a5f8f',b='#a06f8c',c='#434a78',far='#ffc48a',sun='#e8502f',sun2='#fb8a44',low=1.,blossom=[dusk(c) for c in D['blossom']],shade=dusk(D['shade']))
        if D['mist']: P.update(a='#76738f',b='#b08f9c',c='#5f6080',far='#f6d3b0',sun='#f2a05a',sun2='#f9c88a')
        return P
    P=dict(D); f=lambda L,k=1.25: [night(c,k) for c in L]
    P.update(bg='#0f1b22',a='#22566f',b='#3a7d8e',c='#173d58',far='#8fb7c0',sun='#f6ecca',sun2='#fff8e2',ink='#0b151b',twig='#d5e2e2',star=True,win='#ffd36b',gr=['#7fa3a6','#4c6f76'],blossom=f(D['blossom']),shade='#3f6f76',stem=f(D['stem'],1.5),dot=['#d5e2e2','#9fb8bc']+f(D['dot'][2:],1.6))
    if 'wattle' in D: P['wattle']=f(D['wattle'],1.35)
    if season in('spring','winter'): P['blossom']=['#f6fbfb','#dfeaec','#ffffff','#b9cfd3']
    if season=='winter': P.update(a='#2f4f60',b='#4a7080',c='#223d4e')
    if season=='summer': P.update(a='#1c4f7c',b='#2f7196',c='#153a60')
    if season=='autumn': P.update(a='#2a4a58',b='#4a6c70',c='#1f3846')
    return P
# ---- the block print: a windpump and a viaduct, for everywhere else
B=dict(bg='#f3f8f8',blade='#8dbde2',cl2='#d5e5ec',m1='#8aa6c8',m2='#6c8fa8',ink='#1d3440',stone='#f7f3e6',cut='#f7f3e6',pump='#1d3440',vane='#ee7a52',win='#f0bd45',star=False,sun='#ffd46b',coach='#c8452f',snow=0,bare=0)
PRINT=dict(
 spring=dict(B,h1='#b9d282',h2='#8fc06f',h3='#5fa06a',h4='#f3d766',h5='#3a7f62',hedge='#f29ab0',hedge2='#e47f9c',row='#f7f3e6',tree='#f29ab0'),
 summer=dict(B,h1='#9fbf62',h2='#6fa552',h3='#3f8557',h4='#f2b632',h5='#266350',hedge='#3f7f4d',hedge2='#2f6b45',row='#e2932c',tree='#3f7f4d'),
 autumn=dict(B,h1='#c9b765',h2='#a9a558',h3='#7c8a4c',h4='#f0a73a',h5='#5a5f3a',hedge='#ee7a52',hedge2='#d95f3e',row='#d95f3e',tree='#d95f3e',m2='#7f92a8'),
 winter=dict(B,blade='#c3d6e0',cl2='#d8e3ea',m1='#b9c9da',m2='#9bb1c6',h1='#eaf1f4',h2='#d6e3ea',h3='#f5f9fa',h4='#c4d5e0',h5='#a9c0cf',hedge='#6b6f78',hedge2='#565b66',row='#ffffff',cut='#9bb1c6',tree='#3f4a55',stone='#f7f3e6',sun='#ffe3a0',snow=1,bare=1,vane='#d8472f'))
def print_(season,hour):
    D=PRINT[season]
    if hour=='day': return D
    if hour=='dusk':
        P=grade(D,dusk,('bg','ink','pump')); P.update(blade='#f2a98c',cl2='#e79a94',m1='#8f7fae',m2='#6f6a9c',win='#ffe08a',sun='#ff9a52',low=1); return P
    P=grade(D,lambda c: night(c,.6 if season=='winter' else .86)); P.update(bg='#0f1b22',blade='#e8a9bd',cl2='#9a7fbd',m1='#45508f',m2='#35437a',ink='#0c1626',pump='#8093bb',stone='#c9bfd6',vane='#ee8a6a',win='#ffd66e',star=True,sun='#fbeecb',coach='#e07a52')
    if season=='winter': P.update(blade='#c3cbe6',cl2='#8f9ccb')
    return P
# ---- what floats over the whole page: snow, rain, stars at night, otherwise what the season sheds
PETALS=dict(painting=dict(winter=['#e9c98e','#dba877','#efbfa4'],summer=['#ef5f8a','#e2483a','#f28c1f'],autumn=['#c9b545','#a9ad45','#8fa244']),
 ink=dict(summer=['#d8372f','#ee5a45','#5f8f5a'],autumn=['#a5562c','#c9793a','#d99a1b'],winter=['#8fa5a8','#b4c6c4','#ecc65a'],spring=['#f4b81f','#ea86a0','#dd9410']),
 print=dict(spring=['#f29ab0','#e47f9c','#8fc06f'],summer=['#6fa552','#f2b632','#3f8557'],autumn=['#ee7a52','#d95f3e','#f0a73a']))
def drift(scene,season,hour):
    if scene=='print' and season=='winter': return 'snow',['#dfe8f4','#b9c6e6','#ffffff'] if hour=='night' else ['#9dbdd2','#b3cbdb','#8fb0c8']
    if scene=='painting' and season=='rains': return 'rain',['#4d6675','#5f7a8a'] if hour=='night' else ['#9fb6c0','#8aa6b3']
    if hour=='night': return 'stars',['#fbf3d0','#dfe9ee','#ffffff']
    c=PETALS[scene][season]; return 'petals',c if hour=='day' else [dusk(v) for v in c]
# ---- the same names as CALENDAR in _includes/short-view.js
YEARS=dict(painting=list(ORCHARD),ink=list(WASH),print=list(PRINT))
