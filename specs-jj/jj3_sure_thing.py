"""Remake of @dinklygame DfIkbq3gc91 (184K, 17.042s, A Thousand Years piano). Bold caps. SPOKEN (narrator).
Source ends on product card (13.1-17.042) -> we hold the last scene."""
from _jj2 import two
TARGET = 17.042
BED = 2
SONG = None
TAGS = "#soulmate #loveyou #relationshiptips #couplegoals #lovestory"
B = {'style': 'bold', 'size': 80, 'y': 260, 'w': 900}
BEATS = [
 ("i'm 100 percent sure about you.", r'''room('#3d4a6a','#33405e','rgba(255,255,255,.04)');sofa('#5a6a9a','#6a7aaa');lamp(960,G,1);
pup({kind:'boy',x:440,y:G-150,s:.95,eyes:'open',look:[1,0],mouth:'smile',blush:.6,shadow:false});pup({kind:'girl',x:640,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.1,shadow:false});''', 2.6, dict(B, col='#fffdf7')),
 ("i was sure about you yesterday.", r'''sunset('#8fa8c8','#f2c49a');ctx.fillStyle='#fff0c0';ctx.beginPath();ctx.arc(760,1080,70,Math.PI,0);ctx.fill();seaLine('#7f9fc0',1080);ctx.fillStyle='#6a8a5a';ctx.fillRect(-400,1170,2000,900);
''' + two('open', 'open', 'smile', 'smile', gx=420, bx=660, glook='[1,-.3]', blook='[-1,-.3]', blush=.6), 2.8, B),
 ("i'll be sure about you tomorrow.", r'''sky('#a8c8c0','#d0e6dc');hill('#7fa88a',1140);hill('#6a9878',1210);
''' + two('happy', 'open', 'smile', 'smile', gx=420, bx=660, blook='[-1,0]', blush=.7) + "heart(540,G-400,18,'#ec7489');", 2.5, B),
 ("and every day after that.", r'''sky('#1f2d4a','#34507a');stars(40);hill('#2f4a3a',1150);ctx.save();ctx.strokeStyle='#5a6a6a';ctx.lineWidth=50;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(540,1950);ctx.quadraticCurveTo(760,1300,560,1120);ctx.stroke();ctx.restore();
''' + two('open', 'open', 'smile', 'smile', gx=400, bx=680, glook='[0,-1]', blook='[0,-1]', blush=.5), 2.6, dict(B, col='#fffdf7')),
 ("you are my sure thing.", r'''sky('#1f2d4a','#2d4066');stars(50);ctx.save();ctx.fillStyle='#ffe28a';ctx.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?18:42;ctx.lineTo(540+Math.cos(a)*r,820+Math.sin(a)*r);}ctx.fill();ctx.restore();hill('#4a5a7a',1170);
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.9), 0, dict(B, col='#fffdf7')),
]
starts = [0, 2.6, 5.4, 7.9, 10.5]
ends = starts[1:] + [13.4]
VO = [(round(s + .12, 2), round(e - .1, 2), 'n', b[0]) for s, e, b in zip(starts, ends, BEATS)]
