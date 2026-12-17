"""Remake of @dinklygame DbHZmLPBOla (1.2M, 19.178s, Daria Novo - Nostalgic Piano Reverie). Dialogue + tangled/untangled thought.
SPOKEN (pup voices). Her line left (tangled scribble), his answer right (calm spiral)."""
from _jj2 import dialogue
TARGET = 19.178
BED = 1
SONG = None
TAGS = "#couples #safespace #relationshipgoals #thedink #loveyou"
D_ = '#2b2b2b'
SCRIB = r'''ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.strokeStyle='#2b2b2b';ctx.lineWidth=4;ctx.beginPath();for(let i=0;i<70;i++){const a=i*2.3,r=20+hash(i*1.7)*38;const x=430+Math.cos(a)*r,y=560+Math.sin(a*1.3)*r*.8;i?ctx.lineTo(x,y):ctx.moveTo(x,y);}ctx.stroke();
ctx.beginPath();ctx.moveTo(480,570);ctx.bezierCurveTo(540,620,560,520,610,570);ctx.stroke();ctx.beginPath();for(let i=0;i<120;i++){const a=i*.32,r=4+i*.42;const x=660+Math.cos(a)*r,y=570+Math.sin(a)*r;i?ctx.lineTo(x,y):ctx.moveTo(x,y);}ctx.stroke();ctx.restore();'''
def P(girl, gm, gb='', boy='happy', bm='smile', y='G+40', sh=''):
    gbr = f",brows:'{gb}'" if gb else ''
    return (f"pup({{kind:'girl',x:400,y:{y},s:.9,eyes:'{girl}',look:[1,0],mouth:'{gm}',blush:.5{gbr}{sh}}});"
            f"pup({{kind:'boy',x:680,y:{y},s:.9,flip:-1,eyes:'{boy}',look:[-1,0],mouth:'{bm}',blush:.6{sh}}});")
ROWS = [
 (r'''sky('#f7d9e0','#e9e6f5');ctx.fillStyle='#bcd6e8';ctx.fillRect(-400,1080,2000,900);tree(120,G-80,.9,'#f2a8c0');tree(960,G-80,.8,'#c9b8e6');bench(540,G+40,520,'#8a6a52');''' + P('open', 'flat', 'sad', 'open', 'smile', 'G-60', ',shadow:false') + SCRIB, 2.8, "i keep\noverthinking\neverything", "i'm\nlistening...", 1.55, D_),
 (r'''sky('#f7e0c4','#f2c9a8');hill('#e8a8a8',1230);ctx.save();ctx.fillStyle='#b98a6a';ctx.fillRect(-400,G-40,2000,26);for(let i=0;i<14;i++)ctx.fillRect(i*90,G-40,16,90);ctx.restore();''' + P('open', 'flat', 'sad') + SCRIB, 2.2, "nothing feels\nright anymore", "i'm here.\ncontinue.", 1.22, D_),
 (r'''sky('#f2c89a','#f7dcb8');tree(40,G-20,.8,'#e89a4a');tree(1040,G-20,.8,'#d9764a');ctx.fillStyle='#e8d6b8';ctx.beginPath();ctx.moveTo(380,2000);ctx.lineTo(500,G-120);ctx.lineTo(580,G-120);ctx.lineTo(700,2000);ctx.fill();''' + P('open', 'flat', 'sad') + SCRIB, 2.3, "i'm afraid\nyou'll judge me", "try me", 1.45, D_),
 (r'''room('#2f3f5a','#26344a','rgba(255,255,255,.03)');ctx.save();ctx.fillStyle='#4f6a8a';ctx.fillRect(720,G-420,420,380);ctx.fillStyle='#9fc0e0';for(let i=0;i<3;i++)ctx.fillRect(750+i*120,G-390,90,120);ctx.restore();''' + P('open', 'flat', 'sad') + SCRIB, 2.0, "you won't\nunderstand", "help me\nunderstand.", 1.05, '#fffdf7'),
 (r'''sky('#f7d9c4','#cfe6f2');hill('#9fc77a',1220);''' + P('open', 'o') + SCRIB, 1.9, "can i be\nhonest?", "always.", 1.05, D_),
 (r'''sunset('#f7c9b8','#ffe6c9');seaLine('#9fbcd6',1080);ctx.fillStyle='#f4e2c0';ctx.fillRect(-400,1160,2000,900);picnic(540,G+40,520);''' + P('closed', 'flat', 'sad') + SCRIB, 2.0, "i've never told\nanyone this", "take your\ntime", 1.1, D_),
 (r'''sky('#1f2d4a','#2d4066');stars(30);ctx.fillStyle='#2a3550';ctx.fillRect(-400,1150,2000,900);for(let i=0;i<6;i++){ctx.save();ctx.globalAlpha=.8;ell(100+i*180,1120,10,10,'#ffd98a',{stroke:false});ctx.restore();}''' + P('open', 'flat') + SCRIB, 2.0, "do you still\nwant to hear it?", "every word", 1.2, '#fffdf7'),
 (r'''sky('#e6e0f2','#f7e6ea');tree(120,G-80,.9,'#f2a8c0');tree(960,G-80,.8,'#c9b8e6');bench(540,G+40,520,'#8a6a52');''' + P('open', 'flat', 'sad', 'open', 'smile', 'G-60', ',shadow:false') + SCRIB, 0, "everyone\nleft me", "i won't", 1.4, D_),
]
BEATS, VO = dialogue(ROWS, TARGET, y=800, voice_q=False)   # her worries stay as text; his calm answers are spoken
