"""Remake of @dinklygame DeKUREoAtWZ (1.2M, 19.828s, Goo Goo Dolls - Iris). Dialogue beats. SPOKEN (pup voices).
Source ended on its product card (15.9-19.828): we hold the last scene."""
from _jj2 import dialogue, two
TARGET = 19.828
BED = 3
SONG = None
TAGS = "#couplegoals #loveyou #cartoons #soulmate #relationshiptips"
W_, D_ = '#fffdf7', '#2b2b2b'
ROWS = [
 (r'''room('#8fa6a0','#7f968f','rgba(255,255,255,.05)');gift(200,G+50,.9,'#c9a27c');gift(880,G+50,.8,'#b8926c');plant(950,G-60,.8);
''' + two('open', 'happy', 'flat', 'smile', glook='[1,0]', blush=.5), 2.6, "what if\nwe change?", "we change\ntogether.", 1.25, W_),
 (r'''room('#4f6a52','#435c46','rgba(255,255,255,.05)');ctx.save();for(const x of[430,650]){ctx.fillStyle='#c9805a';ctx.strokeStyle=INK;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(x-60,G-40);ctx.lineTo(x+60,G-40);ctx.lineTo(x+45,G+60);ctx.lineTo(x-45,G+60);ctx.closePath();ctx.fill();ctx.stroke();}ctx.restore();flower(430,G-90,.9);flower(650,G-90,.9);
pup({kind:'girl',x:300,y:G+40,s:.92,eyes:'open',look:[1,.3],mouth:'flat',brows:'sad',blush:.4});pup({kind:'boy',x:780,y:G+40,s:.92,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''', 2.7, "what if we\ngrow apart?", "we grow\nside by side.", 1.3, W_),
 (r'''sky('#1f3a3a','#2a4a48');stars(30);ctx.save();ctx.fillStyle='rgba(255,180,80,.25)';ctx.beginPath();ctx.arc(540,G+20,240,0,7);ctx.fill();ctx.restore();ctx.save();ctx.fillStyle='#8a5a3a';ctx.fillRect(470,G+30,140,24);ctx.fillStyle='#ff9a3a';ctx.beginPath();ctx.moveTo(500,G+30);ctx.quadraticCurveTo(540,G-80,580,G+30);ctx.fill();ctx.fillStyle='#ffd25a';ctx.beginPath();ctx.moveTo(515,G+30);ctx.quadraticCurveTo(540,G-30,565,G+30);ctx.fill();ctx.restore();
pup({kind:'girl',x:330,y:G+40,s:.92,eyes:'open',look:[1,.4],mouth:'flat',brows:'sad',blush:.4});pup({kind:'boy',x:750,y:G+40,s:.92,flip:-1,eyes:'open',look:[-1,.2],mouth:'smile',blush:.6});''', 2.6, "what if the\nspark fades?", "we'll light\nanother.", 1.45, W_),
 (r'''sky('#3d4f63','#4f6278');rain(80);puddle(540,G+90,460);
''' + two('open', 'happy', 'flat', 'smile', gx=430, bx=650, glook='[1,-.3]', tilt=.08, blush=.6) + "umbrella(540,G-440,1.1,'#c0283c');", 2.4, "through\nit all?", "through\nit all.", 1.2, W_),
 (r'''sky('#7a8f9f','#9fb0bd');tree(960,G-10,1.1,'#d9874a');for(let i=0;i<14;i++){ctx.save();ctx.translate(100+hash(i*3.1)*880,1100+hash(i*5.7)*300);ctx.rotate(hash(i)*3);blob([[0,0],[-14,-30],[0,-40],[14,-30]],i%2?'#e89a4a':'#c9602a',{lw:3});ctx.restore();}bench(540,G+40,520,'#5a3f2f');
pup({kind:'girl',x:420,y:G-60,s:.88,eyes:'open',look:[1,-.2],mouth:'flat',blush:.4,shadow:false});pup({kind:'boy',x:660,y:G-60,s:.88,flip:-1,eyes:'happy',mouth:'smile',blush:.6,shadow:false});''', 3.0, "and if time\ntakes everything?", "it won't take\nour love.", 1.72, W_),
 (r'''sky('#1f2d4a','#2d4066');stars(40);ctx.fillStyle='#2f4a6a';ctx.fillRect(-400,1150,2000,900);bench(540,G+40,520,'#3a2a22');ctx.save();for(const x of[360,700]){ctx.fillStyle='#fbf5ec';ctx.beginPath();ctx.moveTo(x-50,G+120);ctx.lineTo(x+50,G+120);ctx.lineTo(x+30,G+150);ctx.lineTo(x-30,G+150);ctx.fill();ctx.beginPath();ctx.moveTo(x,G+60);ctx.lineTo(x+40,G+120);ctx.lineTo(x-40,G+120);ctx.fill();}ctx.restore();
pup({kind:'girl',x:430,y:G-60,s:.9,eyes:'open',look:[1,0],mouth:'smile',blush:.8,shadow:false});pup({kind:'boy',x:650,y:G-60,s:.9,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.8,shadow:false});heart(540,G-400,22,'#ec7489');''', 0, "promise?", "promise.", 1.3, W_),
]
BEATS, VO = dialogue(ROWS, TARGET, y=740)
