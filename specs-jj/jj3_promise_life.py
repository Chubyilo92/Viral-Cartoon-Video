"""Remake of @dinklygame Dg5HansxZ8X (161K, 22.29s, Goo Goo Dolls - Iris). Dark bold notes. SPOKEN (narrator).
Source ends on an app card (18.3-22.29) -> we hold the last scene."""
from _jj2 import two
TARGET = 22.29
BED = 1
SONG = None
TAGS = "#loveyou #relationshiptips #soulmate #couplegoals #cartoons"
B = {'style': 'bold', 'size': 78, 'y': 270, 'w': 900}
BEATS = [
 ("i can't promise life will always be easy.", r'''sky('#8a96a8','#aab4c4');rain(60);ctx.fillStyle='#7a8494';ctx.fillRect(-400,1170,2000,900);puddle(540,G+90,420);
''' + two('open', 'open', 'flat', 'flat', gx=400, bx=680, gbrows='sad', glook='[0,-1]', blook='[-1,0]', blush=.3), 3.2, B),
 ("there will be days we feel lost.", r'''sky('#c9dcc0','#e2ecd8');hill('#a9c79a',1180);ctx.save();ctx.strokeStyle='#e8d6a8';ctx.lineWidth=60;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(540,1950);ctx.lineTo(540,1200);ctx.moveTo(540,1200);ctx.lineTo(200,1120);ctx.moveTo(540,1200);ctx.lineTo(900,1120);ctx.stroke();ctx.restore();
''' + two('open', 'open', 'o', 'flat', gx=420, bx=660, glook='[-1,0]', blook='[1,0]', blush=.3), 2.5, B),
 ("days when nothing goes right.", r'''sky('#a8b4c8','#c4ccdc');rain(50);bench(540,G+40,520,'#8a6a52');
pup({kind:'girl',x:440,y:G-20,s:.95,eyes:'closed',mouth:'flat',brows:'sad',blush:.3,shadow:false});pup({kind:'boy',x:640,y:G-20,s:.95,flip:-1,eyes:'open',look:[-1,0],mouth:'flat',brows:'sad',blush:.3,shadow:false});''', 3.2, B),
 ("and moments when we don't have the answers.", r'''sky('#b9a9d0','#f2c9b0');hill('#7f9a78',1170);
''' + two('open', 'open', 'flat', 'flat', gx=420, bx=660, glook='[0,-1]', blook='[0,-1]', blush=.3), 3.1, B),
 ("but there's one thing i can promise.", r'''sky('#c4cce0','#dfe4f0');rain(40);ctx.fillStyle='#e8b8a8';ctx.fillRect(-400,1170,2000,900);umbrella(540,G-470,1.05,'#ffffff');
''' + two('open', 'open', 'smile', 'smile', gx=440, bx=640, glook='[1,-.3]', blook='[-1,-.3]', blush=.7), 3.2, B),
 ("whatever life brings, you won't have to face it alone.", r'''sunset('#b9a0d0','#ffd0a0');hill('#9aaa78',1160);hill('#7f9a68',1230);
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.9) + "heart(540,G-420,24,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, B),
]
starts = [0, 3.2, 5.7, 8.9, 12.0, 15.2]
ends = starts[1:] + [19.0]
VO = [(round(s + .12, 2), round(e - .1, 2), 'n', b[0]) for s, e, b in zip(starts, ends, BEATS)]
