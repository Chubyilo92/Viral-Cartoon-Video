"""Remake of @dinklygame DeAT9GSgDLM (824K, 27.654s, Bad Meets Evil - Lighters ft. Bruno Mars). Notes, white text on muted scenes.
SPOKEN (warm narrator, Kokoro am_michael). Source ended on its product card (23.7-27.654): we hold the last scene."""
from _jj2 import two
TARGET = 27.654
BED = 1
SONG = None
TAGS = "#couplesgoals #relationshiptips #soulmate #brunomars #loveyou"
T_ = {'size': 64, 'y': 330}
BEATS = [
 ("i care about your problems.", r'''room('#2f2a3a','#25202f','rgba(255,255,255,.03)');ctx.save();ctx.fillStyle='#2f4a3f';ctx.fillRect(150,G-240,780,260);ctx.fillStyle='#3a5a4c';ctx.fillRect(150,G-300,780,80);ctx.restore();
pup({kind:'boy',x:380,y:G-40,s:.95,eyes:'open',look:[1,0],mouth:'smile',blush:.5,shadow:false});pup({kind:'girl',x:700,y:G-40,s:.95,flip:-1,eyes:'open',look:[-1,.3],mouth:'flat',brows:'sad',blush:.4,shadow:false});''', 2.6, T_),
 ("i care about your health.", r'''sky('#5f7a6a','#7a9585');ctx.fillStyle='#dfe8d8';ctx.fillRect(-400,1060,2000,120);ctx.fillStyle='#5a4a4a';ctx.fillRect(-400,1180,2000,900);tree(100,G-60,1.1,'#3f5a4a');
''' + two('happy', 'open', 'smile', 'smile', gx=380, bx=700, blook='[-1,0]', blush=.6), 3.1, T_),
 ("i care about your goals.", r'''sky('#c9603a','#e89a5a');hill('#3a4a3a',1200);ctx.save();ctx.strokeStyle='#5a6a4a';ctx.lineWidth=50;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(540,1900);ctx.quadraticCurveTo(700,1300,560,1080);ctx.stroke();ctx.restore();
pup({kind:'boy',x:440,y:G+40,s:.95,eyes:'open',look:[0,-1],mouth:'smile',blush:.5});pup({kind:'girl',x:640,y:G+40,s:.95,flip:-1,eyes:'open',look:[0,-1],mouth:'smile',blush:.5});''', 2.4, T_),
 ("i care about how you feel.", r'''sky('#1f2d4a','#2d4066');stars(30);for(let i=0;i<9;i++){ctx.save();ctx.globalAlpha=.9;ell(60+i*120,820+Math.sin(i)*30,9,9,'#ffd98a',{stroke:false});ctx.restore();}ctx.fillStyle='#3a5a4a';ctx.fillRect(-400,1150,2000,900);
''' + two('happy', 'open', 'smile', 'smile', gx=410, bx=670, blook='[-1,0]', blush=.8) + "heart(540,G-380,20,'#ec7489');", 2.5, T_),
 ("i care about how your day went.", r'''sky('#3a4a3a','#4a5a48');for(let i=0;i<6;i++){tree(40+i*200,G-60-((i%2)*60),1.1,'#2f4a3a');}ctx.fillStyle='#2a3a2a';ctx.fillRect(-400,1180,2000,900);
''' + two('open', 'happy', 'flat', 'open', gx=380, bx=700, glook='[1,0]', blush=.6), 3.2, T_),
 ("i care about your calls and messages.", r'''sky('#a8b8a0','#c8d4c0');hill('#7a9a70',1180);hill('#5f7f58',1260);
pup({kind:'girl',x:420,y:G+40,s:.95,eyes:'open',look:[0,.6],mouth:'smile',blush:.6});phoneS(500,G-110,.9);pup({kind:'boy',x:680,y:G+40,s:.95,flip:-1,eyes:'open',look:[-1,.4],mouth:'smile',blush:.6});''', 2.9, T_),
 ("i care about the things you tell me, the things that make you excited.", r'''sky('#7a6a6a','#a08a80');ctx.save();ctx.fillStyle='#4a4a5a';ctx.beginPath();ctx.moveTo(-300,1250);ctx.lineTo(200,950);ctx.lineTo(560,1200);ctx.lineTo(900,980);ctx.lineTo(1400,1250);ctx.fill();ctx.restore();hill('#5a6a50',1240);
''' + two('happy', 'open', 'open', 'smile', gx=380, bx=700, blook='[-1,0]', blush=.7), 4.0, dict(T_, size=56)),
 ("i care about you.", r'''sky('#8aa0a8','#a8bcc0');hill('#6a8a78',1220);
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.14, blush=.9) + "heart(540,G-420,26,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, dict(T_, size=72)),
]
starts = [0, 2.6, 5.7, 8.1, 10.6, 13.8, 16.7, 20.7]
ends = starts[1:] + [27.6]
VO = [(round(s + .15, 2), round(e - .1, 2), 'n', b[0]) for s, e, b in zip(starts, ends, BEATS)]
VO[-1] = (20.85, 23.6, 'n', "I care about you.")
