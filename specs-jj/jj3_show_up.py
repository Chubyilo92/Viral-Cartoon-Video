"""Remake of @dinklygame Dg8HaEdgLqJ (206K, 20.641s, Coldplay - Yellow). Dark bold notes on lavender home scenes. SPOKEN (narrator).
Source ends on an app card (16.7-20.641) -> we hold the last scene."""
from _jj2 import two
TARGET = 20.641
BED = 1
SONG = None
TAGS = "#couplegoals #relationshiptips #soulmate #couples #loveyou"
D = {'style': 'bold', 'size': 80, 'y': 270, 'w': 900}
R = r'''room('#d9cdf0','#c9bce4','rgba(255,255,255,.08)');'''
BEATS = [
 ("some days, love feels different.", R + two('open', 'open', 'flat', 'flat', gx=330, bx=750, gbrows='sad', bbrows='sad', blush=.2), 2.8, D),
 ("we're tired. we're stressed.", R + "table(540,G+60,360,'#b8a8d8');" + two('closed', 'open', 'flat', 'flat', gx=330, bx=750, bbrows='sad', blush=.2), 2.8, D),
 ("and sometimes, we have nothing left to give.", R + two('open', 'open', 'flat', 'flat', gx=300, bx=780, gbrows='sad', bbrows='sad', glook='[0,1]', blook='[0,1]', blush=.1), 2.8, D),
 ("but love isn't always about big gestures.", R + "table(540,G+60,360,'#b8a8d8');" + two('open', 'open', 'smile', 'o', gx=360, bx=720, glook='[1,0]', blook='[-1,0]', blush=.5), 2.7, D),
 ("sometimes, it's just showing up.", R + "sofa('#8f86c0','#a39ad0');" + r'''pup({kind:'girl',x:440,y:G-150,s:.95,eyes:'closed',mouth:'smile',blush:.7,tilt:.12,shadow:false});pup({kind:'boy',x:640,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.12,shadow:false});''', 2.8, D),
 ("even on the days when we're not at our best.", r'''room('#b8a8d8','#a898c8','rgba(255,255,255,.06)');sofa('#8f86c0','#a39ad0');lamp(960,G,1);
pup({kind:'girl',x:440,y:G-150,s:.95,eyes:'closed',mouth:'smile',blush:.8,tilt:.14,shadow:false});pup({kind:'boy',x:640,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.14,shadow:false});heart(540,G-470,22,'#ec7489');''', 0, D),
]
starts = [0, 2.8, 5.6, 8.4, 11.1, 13.9]
ends = starts[1:] + [17.2]
VO = [(round(s + .12, 2), round(e - .1, 2), 'n', b[0]) for s, e, b in zip(starts, ends, BEATS)]
