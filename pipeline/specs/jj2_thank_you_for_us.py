"""Remake of @dinklygame DcEzhlrhZgw (603K, 23.706s, original audio). Notes, dark text on pastel. SILENT."""
from _jj2 import two
TARGET = 23.706
BED = 1
SONG = None   # source used its own original audio
TAGS = "#couplegoals #relationshiptips #lovestory #soulmate #forever"
D = {'style': 'dark', 'size': 100, 'y': 320}
BEATS = [
 ("thank you for us.", r'''room('#f6cfd3','#eebfc5','rgba(255,255,255,.08)');table(540,G+60,420,'#c9a27c');ctx.save();ell(470,G-80,70,40,'#f3ead9',{lw:4});ctx.restore();
pup({kind:'girl',x:420,y:G+40,s:.98,eyes:'happy',mouth:'smile',blush:.7});pup({kind:'boy',x:660,y:G+40,s:.98,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.12});''', 2.4, D),
 ("thank you for taking care of my heart.", r'''room('#f7e3c9','#efd6b6','rgba(255,255,255,.08)');plant(130,G+30,1.1);
pup({kind:'girl',x:400,y:G+40,s:.98,eyes:'closed',mouth:'smile',blush:.8});pup({kind:'boy',x:680,y:G+40,s:.98,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.6,paw:{k:1,x:150,y:-110}});cupS(560,G-60,'#9fd0e8',1.1);''', 3.0, D),
 ("thank you for being my best friend.", r'''room('#f3e2c4','#ead4b0','rgba(255,255,255,.08)');trolley(940,G+20,.7,1);
''' + two('happy', 'happy', 'open', 'open', gx=360, bx=640, tilt=.1, blush=.8) + "floatHearts(500,G-380,0,u,3,90);", 4.0, D),
 ("thank you for letting me be vulnerable.", r'''room('#ddd6f2','#cdc4e8','rgba(255,255,255,.08)');sofa('#8f86c0','#a39ad0');
pup({kind:'girl',x:420,y:G-150,s:.95,eyes:'closed',mouth:'flat',brows:'sad',blush:.6,tilt:.12,shadow:false});pup({kind:'boy',x:660,y:G-150,s:.95,flip:-1,eyes:'open',look:[-1,.3],mouth:'smile',blush:.6,tilt:.12,shadow:false});''', 3.2, D),
 ("thank you for believing in us.", r'''room('#cfe9dc','#bddfcd','rgba(255,255,255,.08)');sprout(540,G+30,1.2,3);
''' + two('happy', 'open', 'smile', 'smile', gx=340, bx=740, blook='[-1,.4]', blush=.7), 3.1, D),
 ("thank you for making me feel safe.", r'''room('#cfe0f2','#bcd2ea','rgba(255,255,255,.08)');sofa('#7f9cc4','#8fadd4');
pup({kind:'girl',x:430,y:G-150,s:.95,eyes:'closed',mouth:'smile',blush:.8,tilt:.14,shadow:false});pup({kind:'boy',x:650,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.14,shadow:false});''', 4.0, D),
 ("thank you for being my forever.", r'''sunset('#f2a57a','#ffd9b0');seaLine('#e8916a',1060);ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.arc(540,1040,90,Math.PI,0);ctx.fill();hill('#8a6a3a',1230);tree(120,G+60,1.1,'#d9874a');
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.8) + "heart(540,G-420,24,'#ec7489');", 0, dict(D, col='#3a2418')),
]
