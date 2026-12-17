"""Remake of @dinklygame DeZj40xgEt7 (1.3M, 18.969s, Stuff We Did (Up) piano). Notes, dark text on pastels. SILENT (song on IG, JJ bed on TT/FB).
Source ended on their product card (15.0-18.969); we hold the last scene instead (no product in video)."""
from _jj2 import two
TARGET = 18.969
BED = 2
SONG = "your movie soundtrack - Stuff We Did (from 'Up') (Piano Version)"
TAGS = "#couplesgoals #relationshiptips #soulmate #cartoons #loveyou"
D = {'style': 'dark', 'size': 100, 'y': 330}
BEATS = [
 ("we may not have everything we want yet.", r'''room('#e9eef7','#dfe6f2','rgba(0,0,0,.03)');gift(150,G+40,.8,'#c9b08a');gift(930,G+40,.7,'#b89a74');
pup({kind:'girl',x:400,y:G+40,s:.98,eyes:'happy',mouth:'smile',blush:.6});pup({kind:'boy',x:680,y:G+40,s:.98,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.6});''', 2.9, D),
 ("we may not have all the money in the world.", r'''sky('#2d4a78','#4a6a9c');stars(40);moon(820,520,46);hill('#6b8f5e',1220);
pup({kind:'girl',x:410,y:G+40,s:.9,eyes:'open',look:[.5,-1],mouth:'smile',blush:.4});pup({kind:'boy',x:670,y:G+40,s:.9,flip:-1,eyes:'open',look:[-.5,-1],mouth:'smile',blush:.4});''', 2.7, dict(D, col='#fffdf7')),
 ("there are still things we're working towards.", r'''sky('#f7eccf','#f3e2bf');hill('#a9c79a',1230);tree(180,G+60,.9,'#8fb486');tree(930,G+60,.8,'#8fb486');ctx.save();ctx.strokeStyle='#e8d6a8';ctx.lineWidth=60;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(540,G+200);ctx.quadraticCurveTo(700,G-40,560,G-160);ctx.stroke();ctx.restore();
''' + two('happy', 'open', 'smile', 'smile', gx=390, bx=690), 3.0, D),
 ("but we have the kind of relationship where people look and think, \"i want what they have.\"", r'''room('#cfe0f2','#bcd2ea','rgba(255,255,255,.08)');sofa('#7f9cc4','#8fadd4');
pup({kind:'girl',x:420,y:G-150,s:.95,eyes:'happy',mouth:'smile',blush:.8,tilt:.1,shadow:false});pup({kind:'boy',x:660,y:G-150,s:.95,flip:-1,eyes:'open',look:[-1,.2],mouth:'smile',blush:.8,tilt:.1,shadow:false});heart(540,G-470,22,'#ec7489');''', 4.0, dict(D, size=82, y=310)),
 ("and that's everything to me.", r'''sky('#f7d9e0','#f3c9d4');
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.9) + r'''heart(540,G-420,28,'#ec7489');floatHearts(540,G-360,0,u,4,120);''', 0, D),
]
