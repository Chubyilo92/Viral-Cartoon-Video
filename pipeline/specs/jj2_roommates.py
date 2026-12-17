"""Remake of @dinklygame Dfh9KkBAxGM (626K, 19.643s, Justin Hurwitz - Mia & Sebastian's Theme). Bold caps. SILENT.
Source ends on product card (15.7-19.643) -> we hold the last scene."""
from _jj2 import two, sofa_scene
TARGET = 19.643
BED = 3
SONG = "Justin Hurwitz - Mia & Sebastian's Theme"
TAGS = "#couplegoals #soulmates #loveyou #relationshiptips #lovestory"
B = {'style': 'bold', 'size': 80, 'y': 270, 'w': 900}
BEATS = [
 ("i hope we don't become roommates.", r'''room('#c99a9a','#b88a8a','rgba(255,255,255,.05)');sofa('#8a4f5f','#9c6070');
pup({kind:'girl',x:300,y:G-150,s:.85,eyes:'open',look:[0,.6],mouth:'flat',blush:.2,shadow:false});pup({kind:'boy',x:780,y:G-150,s:.85,flip:-1,eyes:'open',look:[0,.6],mouth:'flat',blush:.2,shadow:false});phoneS(370,G-120,.7);phoneS(710,G-120,.7);''', 2.4, B),
 ("who just share a house.", r'''room('#9fb6c8','#8fa6b8','rgba(255,255,255,.05)');door(820,G,0,'#5f7a8f');basket(330,G+10,.8,1);
''' + two('open', 'open', 'flat', 'flat', gx=400, bx=660, glook='[0,.5]', blook='[0,.5]', blush=.2), 2.7, B),
 ("and talk about bills and groceries.", r'''room('#b9cfa8','#a9bf98','rgba(255,255,255,.05)');roundTable(540,G+60,240);ctx.save();ctx.fillStyle='#fbf5ec';ctx.fillRect(470,G-110,90,60);ctx.fillRect(560,G-100,80,50);ctx.restore();
''' + two('open', 'open', 'flat', 'flat', gx=330, bx=750, gbrows='sad', bbrows='sad', blush=.2), 2.8, B),
 ("i still want random kisses.", r'''room('#f7d9c4','#f0cbb0','rgba(255,255,255,.08)');plant(130,G+30,1.1);
pup({kind:'boy',x:430,y:G+40,s:1.0,eyes:'happy',mouth:'smile',blush:.9,tilt:.14});pup({kind:'girl',x:650,y:G+40,s:1.0,flip:-1,eyes:'closed',mouth:'smile',blush:.9,tilt:.14});heart(560,G-410,24,'#ec7489');''', 2.5, B),
 ("and dates for no reason.", r'''room('#b5655f','#a4554f','rgba(255,255,255,.04)');roundTable(540,G+60,260,'#f3e6d6');plate(480,G-130,.8,'#e8484f');plate(600,G-130,.8,'#f7c948');ctx.save();ctx.fillStyle='#fff3c4';ell(540,G-210,10,22,'#ffe08a',{lw:3});ctx.restore();
''' + two('happy', 'happy', 'open', 'smile', gx=330, bx=750, blush=.8), 2.6, dict(B, col='#ffffff')),
 ("then let's never stop choosing each other.", sofa_scene('#c99aaa', '#b88a9a', '#8a4f5f', '#9c6070', 'closed', 'closed', 'smile', 'smile',
     extra="").replace("x:345,y:G-150,s:.95", "x:430,y:G-150,s:.95,tilt:.14").replace("x:735,y:G-150,s:.95", "x:650,y:G-150,s:.95,tilt:.14") + "heart(540,G-560,26,'#ec7489');floatHearts(540,G-520,0,u,4,110);", 0, dict(B, col='#ffffff')),
]
