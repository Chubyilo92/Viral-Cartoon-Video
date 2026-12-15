"""Remake of @dinklygame Df-lmw9zSvb (526K, 21.547s, Coldplay - Fix You). White handwritten notes. SPOKEN (narrator).
Source ends on product card (13.6-21.547) -> we hold the last scene."""
from _jj2 import two
TARGET = 21.547
BED = 3
SONG = None
TAGS = "#couplegoals #loveyou #relationshiptips #soulmate #lovestory"
T_ = {'size': 70, 'y': 330, 'col': '#fffdf7'}
BEATS = [
 ("can we start again?", r'''sky('#a9c9a0','#cfe3c2');hill('#9cc28a',1120);hill('#86b276',1200);flowerField(1250);
''' + two('open', 'open', 'flat', 'flat', gx=400, bx=680, gbrows='sad', glook='[1,0]', blook='[-1,0]', blush=.3), 2.0, T_),
 ("forget the past...", r'''sky('#9fd0e8','#d6eef6');seaLine('#6fb3d0',1080);ctx.fillStyle='#f3dcae';ctx.fillRect(-400,1150,2000,900);
''' + two('open', 'open', 'smile', 'flat', gx=400, bx=680, glook='[1,0]', blook='[-1,0]', blush=.4), 2.3, T_),
 ("fix what we broke...", r'''sky('#a9a6e0','#cfc8f0');seaLine('#7f9fd8',1080);ctx.fillStyle='#f0d6b0';ctx.fillRect(-400,1150,2000,900);
''' + two('open', 'open', 'smile', 'smile', gx=420, bx=660, glook='[1,0]', blook='[-1,0]', blush=.5), 2.7, T_),
 ("try loving more...", r'''room('#f2c9c9','#e8b8b8','rgba(255,255,255,.08)');
pup({kind:'boy',x:400,y:G+40,s:.98,eyes:'open',look:[1,0],mouth:'smile',blush:.7});bouquet(520,G-110,.6);pup({kind:'girl',x:690,y:G+40,s:.98,flip:-1,eyes:'happy',mouth:'o',blush:.9});''', 3.2, T_),
 ("and i still choose you.", r'''room('#d9b98f','#c9a77c','rgba(255,255,255,.05)');ctx.save();for(let i=0;i<2;i++){ctx.fillStyle='#8a6a4a';ctx.fillRect(40+i*800,860,200,320);for(let r=0;r<3;r++)for(let k=0;k<5;k++){ctx.fillStyle=['#c96a6a','#6a8ac9','#e8c86a','#7ab07a','#b08ac9'][(k+r+i)%5];ctx.fillRect(52+i*800+k*38,875+r*100,30,85);}}ctx.restore();
''' + two('happy', 'happy', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.9) + "heart(540,G-420,24,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, dict(T_, size=74)),
]
starts = [0, 2.0, 4.3, 7.0, 10.2]
ends = starts[1:] + [13.4]
VO = [(round(s + .12, 2), round(e - .1, 2), 'n', b[0]) for s, e, b in zip(starts, ends, BEATS)]
