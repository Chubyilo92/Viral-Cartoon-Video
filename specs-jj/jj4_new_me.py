"""ORIGINAL New Year comic (framework of dk_show_up). SPOKEN: pup dialogue voices. Twist: he doesn't want a new her."""
from _comic import make
TARGET = 15.0
BED = 1
SONG = None
TAGS = "#newyear #couples #relationshipgoals #loveyou #soulmate"
P = [
 (r'''bedNight();stars(20);ctx.save();ctx.fillStyle='#ffd34a';ctx.font='900 80px Nunito';ctx.textAlign='center';ctx.fillText('2027',540,960);ctx.restore();
pup({kind:'girl',x:330,y:G+40,s:.95,eyes:'happy',mouth:'open',blush:.9});pup({kind:'boy',x:760,y:G+40,s:.95,flip:-1,eyes:'open',look:[-1,0],mouth:'flat',blush:.4});''',
  "New year, new me!", "Please don't."),
 (r'''room('#d9cdf0','#c9bce4','rgba(255,255,255,.08)');
pup({kind:'girl',x:330,y:G+40,s:.95,eyes:'happy',mouth:'smile',blush:.7});pup({kind:'boy',x:760,y:G+40,s:.95,flip:-1,eyes:'open',look:[-1,0],mouth:'o',blush:.4});''',
  "I'm going to the gym every day.", "Every day?"),
 (r'''room('#f6e3c0','#e6d3b0','rgba(255,255,255,.1)');table(540,G+60,380,'#c9a27c');cakeS(540,G-90,.6);
pup({kind:'girl',x:330,y:G+40,s:.95,eyes:'closed',mouth:'flat',blush:.6});pup({kind:'boy',x:760,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'open',blush:.6});''',
  "And no more cake.", "We'll see."),
]
PRELUDE, BEATS, VO = make(P, "Why don't you want a new me?", "Because I fell for this one.")
