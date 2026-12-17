"""Remake of @dinklygame DgafMz3AocE (183K, 23.333s, Mia & Sebastian's Theme). White caps on night scenes. SPOKEN (narrator).
Source ends on product card (19.4-23.333) -> we hold the last scene."""
from _jj2 import two
TARGET = 23.333
BED = 2
SONG = None
TAGS = "#couplegoals #loveyou #cartoons #lovestory #soulmate"
B = {'style': 'bold', 'size': 80, 'y': 290, 'w': 860, 'col': '#fffdf7'}
NR = r'''room('#2f3a55','#26304a','rgba(255,255,255,.04)');lamp(120,G,1);'''
BEATS = [
 ("if we argue,\ni still love you.", NR + two('open', 'open', 'flat', 'flat', gx=330, bx=750, gbrows='sad', glook='[-1,0]', blook='[-1,0]', blush=.3), 3.8, B),
 ("if we disagree,\ni still love you.", r'''sky('#1f2d4a','#2d4066');stars(40);moon(820,560,48);hill('#26344e',1160);
''' + two('open', 'open', 'flat', 'smile', gx=400, bx=680, glook='[0,-1]', blook='[-1,0]', blush=.4), 3.8, B),
 ("if we have a bad day,\ni still love you.", NR + "sofa('#4a5a8a','#5a6a9a');" + r'''pup({kind:'girl',x:440,y:G-150,s:.95,eyes:'closed',mouth:'flat',blush:.5,tilt:.12,shadow:false});pup({kind:'boy',x:640,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.12,shadow:false});''', 3.8, B),
 ("there's nothing in this world that will ever change my feelings for you.\n\nno matter the struggle, at the end of the day i will always love you.", r'''room('#2a3550','#222c44','rgba(255,255,255,.04)');ctx.save();ctx.fillStyle='#3d4d70';ctx.fillRect(700,860,260,300);ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.arc(830,980,48,0,7);ctx.fill();ctx.restore();
''' + two('closed', 'closed', 'smile', 'smile', gx=360, bx=560, tilt=.14, blush=.8) + "heart(460,G-420,20,'#ec7489');", 0, dict(B, size=58, y=300)),
]
starts = [0, 3.8, 7.6, 11.4]
VO = [(0.15, 3.6, 'n', "if we argue, i still love you."), (3.95, 7.4, 'n', "if we disagree, i still love you."),
      (7.75, 11.2, 'n', "if we have a bad day, i still love you."),
      (11.6, 19.2, 'n', "there's nothing in this world that will ever change my feelings for you. no matter the struggle, at the end of the day, i will always love you.")]
