"""Remake of @dinklygame DeC-o4QAc-q (1.5M, 22.133s, Goo Goo Dolls - Iris). Two-line dialogue beats. SPOKEN (pup voices).
Source ended on its product card (18.2-22.133): we hold the last scene."""
from _jj2 import dialogue, two
TARGET = 22.133
BED = 2
SONG = None
TAGS = "#couplegoals #relationshiptips #loveyou #soulmate #lovestory"
W_, D_ = '#fffdf7', '#2b2b2b'
ROWS = [
 (r'''room('#7a3f4a','#6a3540','rgba(255,255,255,.04)');sofa('#d9806b','#e3907c');table(540,G+70,280,'#3b2f2a');cupS(490,G-70);cupS(590,G-70);
pup({kind:'girl',x:330,y:G-150,s:.9,eyes:'open',look:[1,0],mouth:'flat',brows:'sad',blush:.4,shadow:false});pup({kind:'boy',x:750,y:G-150,s:.9,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.5,shadow:false});''', 2.4, "even when\nit's hard?", "even when\nit's hard.", 1.2, W_),
 (r'''room('#e9b44c','#d9a03c','rgba(255,255,255,.1)');ctx.save();ctx.fillStyle='#b97a3a';ctx.beginPath();ctx.ellipse(540,G+60,420,80,0,0,7);ctx.fill();ctx.restore();
pup({kind:'girl',x:360,y:G+30,s:.98,eyes:'open',look:[1,0],mouth:'pout',blush:.5});pup({kind:'boy',x:720,y:G+30,s:.98,flip:-1,eyes:'happy',mouth:'smile',blush:.8,paw:{k:1,x:150,y:-90}});flower(585,G-70,.9);''', 2.5, "even when\nwe disagree?", "i'll choose\nyou anyway.", 1.38, D_),
 (r'''room('#3d4f6a','#33435c','rgba(255,255,255,.04)');door(1000,G,1,'#1f2a3a');
pup({kind:'girl',x:340,y:G+40,s:.95,eyes:'closed',mouth:'flat',brows:'sad',blush:.3});pup({kind:'boy',x:800,y:G+40,s:.9,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.5});''', 2.9, "some days\ni shut down.", "i'll wait\noutside the door.", 1.52, W_),
 (r'''room('#6a3f3a','#5a3530','rgba(255,255,255,.04)');door(1000,G,0,'#a0665a');
''' + two('open', 'happy', 'flat', 'smile', gbrows='sad', blush=.5), 2.5, "what if i\ncan't explain?", "no need.\ni'll understand.", 1.32, W_),
 (r'''room('#e8e6ee','#d8d4e2','rgba(0,0,0,.03)');ctx.save();ctx.fillStyle='#cfe0f2';ctx.strokeStyle=INK;ctx.lineWidth=6;ctx.beginPath();ctx.ellipse(170,G-190,110,230,0,0,7);ctx.fill();ctx.stroke();ctx.restore();
pup({kind:'girl',x:420,y:G+40,s:.95,eyes:'open',look:[-1,0],mouth:'flat',brows:'sad',blush:.3});pup({kind:'boy',x:680,y:G+40,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.12});''', 2.8, "i don't always\nlike myself.", "but i still\nlove you.", 1.55, D_),
 (r'''room('#f7ead9','#efdcc4','rgba(0,0,0,.03)');ctx.save();ctx.strokeStyle='#8a6a52';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(800,G-330);ctx.lineTo(1040,G-330);ctx.stroke();for(let i=0;i<4;i++){blob([[820+i*60,G-330],[790+i*60,G-160],[850+i*60,G-160]],['#f29bb3','#9fd0e8','#c9b8e6','#f7c948'][i]);}ctx.restore();
pup({kind:'girl',x:380,y:G+40,s:.95,eyes:'open',look:[1,0],mouth:'o',blush:.5});pup({kind:'boy',x:680,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.7});''', 2.9, "what if\ni change?", "then i'll love\nwho you become.", 1.33, D_),
 (r'''sky('#2b3a33','#3a4a40');tree(120,G+40,1.1,'#2f4a3a');tree(970,G+40,1.0,'#2f4a3a');rain(70);puddle(540,G+90,420);
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.8) + "umbrella(540,G-430,1.05,'#e8484f');", 0, "always?", "always.", 1.3, W_),
]
BEATS, VO = dialogue(ROWS, TARGET, y=740)
