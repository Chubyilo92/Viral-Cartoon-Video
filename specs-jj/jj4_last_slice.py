"""ORIGINAL (comic-strip framework of dk_show_up). SPOKEN: pup dialogue voices."""
from _comic import make
TARGET = 15.0
BED = 2
SONG = None
TAGS = "#couples #loveadvice #relationshipgoals #loveyou #couplegoals"
P = [
 (r'''room('#f7e0d6','#e7d0c6','rgba(255,255,255,.1)');table(540,G+60,420,'#c9a27c');plate(540,G-90,.9,'#e8b04a');
pup({kind:'girl',x:320,y:G+40,s:.95,eyes:'open',look:[1,.5],mouth:'o',blush:.6});pup({kind:'boy',x:770,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "That's the last slice.", "It's yours."),
 (r'''room('#e0d9f6','#d0c9e6','rgba(255,255,255,.1)');friesBag(540,G-60,.8);
pup({kind:'girl',x:320,y:G+40,s:.95,eyes:'open',look:[1,.5],mouth:'o',blush:.6});pup({kind:'boy',x:770,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "That's the last chip.", "It's yours."),
 (r'''room('#d6e6d0','#c6d6c0','rgba(255,255,255,.1)');table(540,G+60,380,'#c9a27c');cookie(540,G-90,.9);
pup({kind:'girl',x:320,y:G+40,s:.95,eyes:'open',look:[1,.5],mouth:'o',blush:.6});pup({kind:'boy',x:770,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.6});''',
  "That's the last biscuit.", "It's yours."),
]
PRELUDE, BEATS, VO = make(P, "Don't you want anything?", "I've already got it.")
