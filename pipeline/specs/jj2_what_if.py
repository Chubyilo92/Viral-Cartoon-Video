"""Remake of @dinklygame DfAlf07gwnk (1.2M, 23.311s, Goo Goo Dolls - Iris). Bold caps Q&A. SILENT.
Source ends on product card (19.3-23.311) -> we hold the last scene. Source caption had NO hashtags."""
from _jj2 import two
TARGET = 23.311
BED = 1
SONG = 'Goo Goo Dolls - Iris'
TAGS = ''
B = {'style': 'bold', 'size': 76, 'y': 260, 'w': 880}
BEATS = [
 ("what if we're not the same people in 10 years?", r'''room('#cfd2ea','#bfc3e0','rgba(255,255,255,.06)');sofa('#8f86c0','#a39ad0');
pup({kind:'girl',x:345,y:G-150,s:.95,eyes:'open',look:[1,0],brows:'sad',mouth:'flat',blush:.4,shadow:false});pup({kind:'boy',x:735,y:G-150,s:.95,flip:-1,eyes:'open',look:[-1,0],mouth:'flat',blush:.4,shadow:false});''', 3.2, B),
 ("then we'll learn each other again.", r'''room('#cfd2ea','#bfc3e0','rgba(255,255,255,.06)');sofa('#8f86c0','#a39ad0');table(540,G+70,260,'#e8dccb');
pup({kind:'girl',x:345,y:G-150,s:.95,eyes:'happy',mouth:'smile',blush:.7,shadow:false});pup({kind:'boy',x:735,y:G-150,s:.95,flip:-1,eyes:'happy',mouth:'open',blush:.7,shadow:false});''', 2.1, B),
 ("what if our dreams change?", r'''room('#c9dcc5','#b8ccb3','rgba(255,255,255,.06)');plant(900,G,1);
''' + two('open', 'open', 'o', 'flat', gx=380, bx=700, gbrows='sad', glook='[1,-.4]'), 2.4, B),
 ("then we'll find new ways to support each other.", r'''sunset('#c9b8e6','#ffd9b0');seaLine('#8fb4cf',1060);ctx.fillStyle='#f4e2c0';ctx.fillRect(0,1150,W,800);picnic(540,G+40,520);
''' + two('happy', 'happy', 'smile', 'smile', gx=420, bx=660, tilt=.1, blush=.8), 3.1, B),
 ("what if we make mistakes?", r'''room('#f3ead9','#e2d3bd','rgba(0,0,0,.03)');table(540,G+60,300,'#c9a27c');plate(540,G-90,.9,'#7a4b2a');
''' + two('open', 'open', 'o', 'flat', gx=330, bx=750, gbrows='sad', bbrows='sad'), 2.3, B),
 ("then we'll learn to forgive and grow.", r'''sky('#7f93a8','#9fb3c8');rain(70);puddle(540,G+90,420);
''' + two('closed', 'happy', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.7) + "umbrella(540,G-430,1.05,'#c98a5a');", 3.1, dict(B, col='#ffffff')),
 ("no matter what changes, i hope it's always you and me.", r'''sky('#1f2d4a','#33476b');stars(50);skyline('#2b3a57');for(let i=0;i<10;i++){ctx.save();ctx.globalAlpha=.7;ell(80+i*105,1260,8,8,'#ffd98a',{stroke:false});ctx.restore();}
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.8) + "heart(540,G-420,26,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, dict(B, col='#ffffff', size=72)),
]
