"""ORIGINAL (comic-strip framework of dk_show_up, our top IG video). SPOKEN: pup dialogue voices."""
from _comic import make
TARGET = 15.0
BED = 2
SONG = None
TAGS = "#couples #loveadvice #relationshipgoals #soulmate #loveyou"
P = [
 (r'''room('#c9d6e6','#b9c6d6','rgba(255,255,255,.12)');table(540,G+60,420,'#c9a27c');cupS(470,G-95,'#f29bb3');
pup({kind:'girl',x:330,y:G+40,s:.95,eyes:'open',mouth:'o',blush:.9});pup({kind:'boy',x:760,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "You remembered my coffee order?", "Always."),
 (r'''room('#f2d9c9','#e2c4b0','rgba(255,255,255,.1)');cakeS(540,G-60,.8);
pup({kind:'girl',x:320,y:G+40,s:.95,eyes:'open',mouth:'o',blush:.9});pup({kind:'boy',x:770,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "You remembered my mum's birthday?", "Of course."),
 (r'''room('#d6e6d0','#c6d6c0','rgba(255,255,255,.1)');picFrame(540,760,220,180);pup({kind:'boy',x:540,y:820,s:.28,eyes:'happy',mouth:'smile',shadow:false});
pup({kind:'girl',x:320,y:G+40,s:.95,eyes:'open',mouth:'o',brows:'sad',blush:1});pup({kind:'boy',x:770,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "You remember my old dog's name?", "Biscuit."),
]
PRELUDE, BEATS, VO = make(P, "How do you remember everything?", "I listen when you talk.")
