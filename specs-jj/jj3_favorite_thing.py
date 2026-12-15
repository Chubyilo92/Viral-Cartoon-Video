"""Remake of @dinklygame DeuR7EZAEF8 (413K, 17.1s, Goo Goo Dolls - Iris). Dark bold caps on pastel home scenes. SPOKEN (narrator).
Source ends on product card (14.0-17.1) -> we hold the last scene."""
from _jj2 import two
TARGET = 17.1
BED = 3
SONG = None
TAGS = "#relationshiptips #soulmate #lovestory #cartoons #goodvibes"
B = {'style': 'bold', 'size': 74, 'y': 270, 'w': 900}
BEATS = [
 ("i'll never get tired of telling you i love you.", r'''room('#f3e6cf','#e8d6b8','rgba(0,0,0,.03)');sofa('#a9c4a0','#b9d4b0');
pup({kind:'boy',x:440,y:G-150,s:.95,eyes:'closed',mouth:'smile',blush:.8,tilt:.12,shadow:false});pup({kind:'girl',x:640,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.12,shadow:false});''', 2.9, B),
 ("whether i'm shouting it up the stairs...", r'''room('#e9e2f2','#d9d0e6','rgba(0,0,0,.03)');ctx.save();ctx.fillStyle='#c9a27c';for(let i=0;i<6;i++)ctx.fillRect(560+i*80,G-i*70-60,400,70);ctx.restore();
pup({kind:'girl',x:800,y:G-420,s:.7,flip:-1,eyes:'happy',mouth:'smile',blush:.7});pup({kind:'boy',x:330,y:G+40,s:.95,eyes:'happy',mouth:'open',look:[1,-1],blush:.7});''', 2.9, B),
 ("or leaving it on a note on the fridge...", r'''room('#fbefd9','#efdcc0','rgba(0,0,0,.03)');blob(rectPts(680,G-560,260,560,30),'#f4f7fa');line([[690,G-330],[930,G-330]],{c:'#2b2b2b',lw:5});line([[900,G-480],[900,G-400]],{c:'#2b2b2b',lw:6});ctx.save();ctx.fillStyle='#f29bb3';ctx.fillRect(740,880,110,90);ctx.restore();heart(795,925,14,'#e8484f');
pup({kind:'girl',x:400,y:G+40,s:.98,eyes:'happy',mouth:'o',look:[1,-.4],blush:.9});''', 2.5, B),
 ("or whispering it in your ear as we drift off to sleep...", r'''room('#b9b6dc','#a9a6cc','rgba(255,255,255,.05)');sofa('#8a86c0','#9a96d0');lamp(960,G,1);
pup({kind:'girl',x:440,y:G-150,s:.95,eyes:'closed',mouth:'smile',blush:.8,tilt:.15,shadow:false});pup({kind:'boy',x:620,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.2,shadow:false});zzz(760,G-470,u);''', 3.3, B),
 ("it's my favorite thing to say.", r'''sky('#f6d6c4','#fbe6d6');hill('#b9d4a0',1150);hill('#9cc28a',1220);
''' + two('happy', 'happy', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.9) + "heart(540,G-420,24,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, B),
]
starts = [0, 2.9, 5.8, 8.3, 11.6]
ends = starts[1:] + [14.6]
VO = [(round(s + .12, 2), round(e - .1, 2), 'n', b[0]) for s, e, b in zip(starts, ends, BEATS)]
