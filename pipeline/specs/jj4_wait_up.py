"""ORIGINAL (comic-strip framework of dk_show_up). SPOKEN: pup dialogue voices."""
from _comic import make
TARGET = 15.0
BED = 3
SONG = None
TAGS = "#couples #relationshipgoals #loveyou #soulmate #lovestory"
P = [
 (r'''bedNight();sofa('#5a6a9a','#6a7aaa');lamp(960,G,1);
pup({kind:'boy',x:700,y:G-150,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6,shadow:false});pup({kind:'girl',x:300,y:G+40,s:.95,eyes:'open',mouth:'o',blush:.8});''',
  "You didn't have to wait up.", "I wanted to."),
 (r'''sky('#7f93a8','#9fb3c8');rain(60);ctx.fillStyle='#5a6474';ctx.fillRect(-400,1170,2000,900);umbrella(700,G-470,1,'#e8484f');
pup({kind:'girl',x:330,y:G+40,s:.95,eyes:'open',mouth:'o',blush:.8});pup({kind:'boy',x:720,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "You didn't have to come in the rain.", "I wanted to."),
 (r'''room('#f6e3c0','#e6d3b0','rgba(255,255,255,.1)');table(540,G+60,420,'#c9a27c');plate(540,G-90,.9,'#e8b04a');
pup({kind:'girl',x:320,y:G+40,s:.95,eyes:'open',mouth:'o',blush:.9});pup({kind:'boy',x:770,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "You didn't have to save me some.", "I wanted to."),
]
PRELUDE, BEATS, VO = make(P, "Why are you like this?", "Because it's you.")
