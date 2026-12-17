"""Remake of @dinklygame Dcw6DeoxNoN (891K, 11.5s, rhianne - Somewhere Only We Know). One sunset scene, lines appear one by one. SPOKEN (pup voices)."""
TARGET = 11.5
BED = 2
SONG = None
TAGS = "#couples #relationshiptips #soulmate #loveyou #couplegoals"
SCENE = r'''sunset('#f2a57a','#ffd9b0');ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.arc(540,1060,110,Math.PI,0);ctx.fill();seaLine('#6fa3b0',1060);skyline('#3d5a7a');ctx.fillStyle='#8a9a4a';ctx.beginPath();ctx.ellipse(540,1400,900,260,0,0,7);ctx.fill();tree(-30,G+20,1.1,'#d9874a');
pup({kind:'boy',x:410,y:G+40,s:.98,eyes:'open',look:[1,-.2],mouth:'smile',blush:.7});pup({kind:'girl',x:670,y:G+40,s:.98,flip:-1,eyes:'open',look:[-1,-.2],mouth:'smile',blush:.7});'''
W_ = '#fffdf7'
def S(*lines): return {'say': [list(l) for l in lines]}
L1 = (300, 760, "you know what\ni'd do if\ni lost you?", W_, 0.0, 86)
R1 = (780, 760, "really?", W_, 0.0, 86)
R2 = (780, 760, "i know exactly\nwhat i'd do", W_, 0.0, 86)
L2 = (300, 760, "what?", W_, 0.0, 86)
R3 = (780, 760, "find you.", W_, 0.0, 96)
BEATS = [
 ("", SCENE, 2.6, S(L1)),
 ("", SCENE, 1.6, S(L1, R1)),
 ("", SCENE, 2.6, S(R2)),
 ("", SCENE, 1.5, S(L2)),
 ("", SCENE + "heart(540,G-380,24,'#ec7489');floatHearts(540,G-340,0,u,4,110);", 0, S(R3)),
]
VO = [(0.15, 2.55, 'boy', "you know what i'd do if i lost you?"), (2.65, 4.15, 'girl', "really?"),
      (4.25, 6.75, 'girl', "i know exactly what i'd do."), (6.85, 8.25, 'boy', "what?"), (8.35, 10.4, 'girl', "find you.")]
