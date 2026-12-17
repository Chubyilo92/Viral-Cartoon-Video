"""Remake of @dinklygame DaqsP8xBE86 (1.1M, 10.355s, Ruby Amanfu - Beautiful, You Are (Instrumental)). Side-by-side, no grid. SILENT."""
from _dkhalf import happy2
TARGET = 10.355
CUTS = [0, 2.3, 4.2, 5.9, 8.0]
GRID = False
SIDE = True
BED = 1
SONG = 'Ruby Amanfu - Beautiful, You Are (Instrumental)'
TAGS = "#couplegoals #relationshiptips #cartoons #soulmate #loveisland"
def two_apart(xb=-110, xg=110, s=.62):
    return ("pup({kind:'girl',x:%s,y:0,s:%s,eyes:'open',look:[1,0],mouth:'flat',blush:.3});"
            "pup({kind:'boy',x:%s,y:0,s:%s,flip:-1,eyes:'open',look:[-1,0],mouth:'flat',blush:.3});") % (xb, s, xg, s)
PANELS = [
 dict(bg='#f6d3d3', bg2='#f9e0e0', ink='#2b2b2b', left_label='FROM STRANGERS', right_label='TO FOREVER',
      left="lsofa(440,'#fbf5ec','#fffaf0');" + two_apart(-120, 120, .6).replace("y:0", "y:-130"),
      right="ctx.save();ctx.strokeStyle='#e8a0b0';ctx.lineWidth=8;ctx.beginPath();ctx.arc(0,-260,230,Math.PI*1.05,Math.PI*1.95);ctx.stroke();for(let i=0;i<9;i++){const a=Math.PI*(1.05+i*.1);flower(Math.cos(a)*230,-260+Math.sin(a)*230,.5);}ctx.restore();lsofa(440,'#fbf5ec','#fffaf0');" + happy2(-70, 70, .6).replace("y:0", "y:-130")),
 dict(bg='#d9d3f6', bg2='#e6e0fa', ink='#2b2b2b', left_label='FROM ONE TEXT', right_label='TO EVERYDAY',
      left="pup({kind:'girl',x:0,y:0,s:.72,eyes:'happy',mouth:'o',blush:.8});phoneS(80,-120,.9);heart(90,-330,18,'#ec7489');",
      right=happy2(-80, 80, .64) + "cupS(-60,-90,'#f29bb3',.9);cupS(60,-90,'#fbf5ec',.9);floatHearts(0,-360,0,u,3,80);"),
 dict(bg='#f7ecc9', bg2='#faf2d8', ink='#2b2b2b', left_label='FROM FIRST DAY', right_label='TO ALWAYS',
      left="pup({kind:'boy',x:-80,y:0,s:.64,eyes:'open',look:[1,0],mouth:'smile',blush:.6,paw:{k:1,x:130,y:-110}});bouquet(30,-120,.5);pup({kind:'girl',x:90,y:0,s:.64,flip:-1,eyes:'happy',mouth:'o',blush:.9});",
      right="pup({kind:'boy',x:-80,y:0,s:.64,eyes:'happy',mouth:'smile',blush:.6,old:1});pup({kind:'girl',x:90,y:0,s:.64,flip:-1,eyes:'happy',mouth:'smile',blush:.7,old:1});bouquet(5,-110,.45);"),
 dict(bg='#d9d3f6', bg2='#e6e0fa', ink='#2b2b2b', left_label='FROM A DREAM', right_label='TO REALITY',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'girl',x:-10,y:-150,s:.6,eyes:'closed',mouth:'smile',blush:.6,shadow:false});quilt(0,70,420,'#f3ead9');ctx.save();ell(80,-470,90,70,'#ffffff',{lw:4});ell(30,-370,16,12,'#ffffff',{lw:3});pup({kind:'boy',x:80,y:-410,s:.28,eyes:'happy',mouth:'smile',blush:.6,shadow:false});ctx.restore();",
      right="bed(0,0,440);pillow(-80,-140);pillow(80,-140);pup({kind:'girl',x:-70,y:-150,s:.58,eyes:'closed',mouth:'smile',blush:.7,shadow:false,tilt:.1});pup({kind:'boy',x:70,y:-150,s:.58,flip:-1,eyes:'closed',mouth:'smile',blush:.7,shadow:false,tilt:.1});quilt(0,70,440,'#f3ead9');heart(0,-430,16,'#ec7489');"),
 dict(bg='#f7ecc9', bg2='#faf2d8', ink='#2b2b2b', left_label='FROM HELLO', right_label='TO FOREVER',
      left="pup({kind:'girl',x:-100,y:0,s:.62,eyes:'open',look:[1,0],mouth:'smile',blush:.4});flower(0,-20,.6);pup({kind:'boy',x:100,y:0,s:.62,flip:-1,eyes:'open',look:[-1,0],mouth:'o',blush:.6});",
      right="lsofa(440,'#e8b04a','#f0c060');" + happy2(-70, 70, .6).replace("y:0", "y:-130") + "ctx.save();ctx.translate(0,-20);lblanket(380,-120,'#e8c8a8');ctx.restore();"),
]
