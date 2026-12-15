"""Remake of @dinklygame DfspWPvSTzW (336K, 23.733s, Jartisto - Bundle of Joy). Bold caps. SPOKEN (narrator).
Source ends on product card (19.7-23.733) -> we hold the last scene."""
from _jj2 import two
TARGET = 23.733
BED = 2
SONG = None
TAGS = "#loveyou #couplegoals #soulmate #relationshiptips #couples"
B = {'style': 'bold', 'size': 78, 'y': 260, 'w': 900}
BEATS = [
 ("when i say i want to do life with you, i mean...", r'''sunset('#7f7fb0','#f2b48a');seaLine('#6f8fb8',1080);ctx.fillStyle='#8aa070';ctx.fillRect(-400,1160,2000,900);
''' + two('open', 'open', 'smile', 'smile', gx=420, bx=660, glook='[1,-.3]', blook='[-1,-.3]', blush=.5), 2.9, B),
 ("i want my mornings to start with you.", r'''room('#b9d4d0','#a8c4c0','rgba(255,255,255,.06)');table(540,G+60,420,'#c9a27c');cupS(470,G-95);cupS(610,G-95,'#f29bb3');
''' + two('happy', 'open', 'smile', 'smile', gx=360, bx=720, blook='[-1,0]', blush=.6), 2.4, B),
 ("i want to buy groceries with you.", r'''room('#f3e2c0','#e2cfa8','rgba(0,0,0,.03)');trolley(560,G+40,.9,1);
''' + two('happy', 'happy', 'smile', 'open', gx=330, bx=780, blush=.6), 2.6, B),
 ("i want to make a home with you.", r'''room('#dfe8f0','#cbb89c','rgba(0,0,0,.03)');gift(150,G+40,1.0,'#c9a77c');gift(260,G+40,.7,'#b8946a');gift(940,G+40,.9,'#c9a77c');plant(830,G,.8);
''' + two('happy', 'open', 'smile', 'smile', gx=420, bx=660, blook='[-1,0]', blush=.6), 2.9, B),
 ("i want to go on long drives with you.", r'''sky('#1f2d4a','#34507a');stars(30);moon(820,600,40);hill('#2f4a3a',1160);ctx.save();ctx.fillStyle='#4a4a55';ctx.beginPath();ctx.moveTo(380,1180);ctx.lineTo(700,1180);ctx.lineTo(1100,1950);ctx.lineTo(-20,1950);ctx.fill();ctx.restore();
''' + two('happy', 'open', 'smile', 'smile', gx=380, bx=700, blook='[-1,0]', blush=.6), 3.2, dict(B, col='#fffdf7')),
 ("i want to read books with you.", r'''room('#cfe0c9','#bfd2b8','rgba(255,255,255,.06)');sofa('#9aa8c8','#aab8d8');lamp(960,G,1);
pup({kind:'girl',x:420,y:G-150,s:.95,eyes:'closed',mouth:'smile',blush:.7,tilt:.1,shadow:false});pup({kind:'boy',x:660,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.1,shadow:false});''', 2.8, B),
 ("i want to cherish every moment with you.", r'''sunset('#e8805a','#ffc890');ctx.fillStyle='#fff0c0';ctx.beginPath();ctx.arc(540,1090,120,Math.PI,0);ctx.fill();seaLine('#d98a6a',1090);ctx.fillStyle='#7a9a5a';ctx.fillRect(-400,1170,2000,900);
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.9) + "heart(540,G-420,24,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, B),
]
starts = [0, 2.9, 5.3, 7.9, 10.8, 14.0, 16.8]
ends = starts[1:] + [19.6]
VO = [(round(s + .12, 2), round(e - .1, 2), 'n', b[0]) for s, e, b in zip(starts, ends, BEATS)]
