"""Remake of @dinklygame DbtO3QBgW0J (2.7M, 25.967s, their own voiceover). White bold caps captions with one red-boxed word.
SPOKEN (warm narrator, free Kokoro am_michael) - Dinkly's original was a voiceover too."""
from _jj2 import two
TARGET = 25.967
BED = 3
SONG = None
TAGS = "#loveyou #soulmate #cartoons #couplegoals #relationshiptips"
H = lambda w, **k: dict({'style': 'hl', 'hl': w, 'y': 300, 'size': 92}, **k)
S1 = r'''room('#e0a640','#d4962f','rgba(255,255,255,.08)');ctx.save();ctx.fillStyle='#3a2f45';ctx.fillRect(-400,1180,2000,900);ctx.fillStyle='#c98a4a';ctx.beginPath();ctx.ellipse(540,G+60,460,70,0,0,7);ctx.fill();ctx.restore();
pup({kind:'girl',x:380,y:G+30,s:.98,eyes:'happy',mouth:'smile',blush:.8,paw:{k:1,x:150,y:-90}});flower(500,G-90,.9);pup({kind:'boy',x:700,y:G+30,s:.98,flip:-1,eyes:'open',look:[-1,0],mouth:'o',blush:.8});heart(540,G-400,20,'#ec7489');'''
S2 = r'''room('#c97a6a','#a8644f','rgba(255,255,255,.05)');ctx.save();ctx.fillStyle='#7a5a6a';ctx.strokeStyle=INK;ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(360,G+40);ctx.lineTo(360,G-330);ctx.arc(540,G-330,180,Math.PI,0);ctx.lineTo(720,G+40);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();
pup({kind:'girl',x:470,y:G+40,s:.95,eyes:'closed',mouth:'smile',blush:.8,tilt:.12});pup({kind:'boy',x:610,y:G+40,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.12});'''
S3 = r'''sunset('#f2a57a','#ffd9b0');ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.arc(540,1060,110,Math.PI,0);ctx.fill();seaLine('#6fa3b0',1060);skyline('#3d5a7a');hill('#c9a24a',1240);tree(110,G-40,1.2,'#d9874a');
''' + two('closed', 'closed', 'smile', 'smile', gx=440, bx=640, tilt=.1, blush=.7)
S4 = r'''room('#9a3f4a','#7a2f3a','rgba(255,255,255,.05)');sofa('#4a6a4f','#5a7a5f');''' + "pup({kind:'girl',x:440,y:G-150,s:.95,eyes:'closed',mouth:'smile',blush:.8,tilt:.12,shadow:false});pup({kind:'boy',x:640,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.12,shadow:false});"
S5 = r'''room('#4f6a4a','#435c40','rgba(255,255,255,.05)');''' + "pup({kind:'girl',x:430,y:G+40,s:1.0,eyes:'closed',mouth:'smile',blush:.9,tilt:.16});pup({kind:'boy',x:650,y:G+40,s:1.0,flip:-1,eyes:'happy',mouth:'smile',blush:.9,tilt:.16});floatHearts(540,G-380,0,u,4,120);"
S6 = r'''room('#c9805a','#b06a48','rgba(255,255,255,.05)');ctx.save();ctx.fillStyle='#fbf5ec';ctx.strokeStyle=INK;ctx.lineWidth=6;ctx.fillRect(600,G-470,260,300);ctx.strokeRect(600,G-470,260,300);ctx.restore();flower(690,G-330,1.0);flower(770,G-300,.8);
pup({kind:'girl',x:360,y:G+40,s:.95,eyes:'open',look:[1,-.4],mouth:'o',blush:.8});pup({kind:'boy',x:740,y:G+40,s:.95,flip:-1,eyes:'happy',mouth:'smile',blush:.7});'''
S7 = r'''sky('#2b3a33','#3a4a40');tree(120,G+40,1.1,'#2f4a3a');tree(970,G+40,1.0,'#2f4a3a');rain(70);puddle(540,G+90,420);
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.8) + "umbrella(540,G-430,1.05,'#e8484f');"
S8 = r'''room('#3a3550','#2f2a44','rgba(255,255,255,.03)');sofa('#d9806b','#e3907c');table(540,G+70,280,'#3b2f2a');
pup({kind:'girl',x:340,y:G-150,s:.92,eyes:'open',look:[1,0],mouth:'flat',brows:'sad',blush:.4,shadow:false});pup({kind:'boy',x:740,y:G-150,s:.92,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.6,shadow:false});'''
S9 = r'''room('#4f7fb0','#3f6a98','rgba(255,255,255,.05)');table(800,G+50,240,'#8a6a52');cupS(800,G-80,'#f29bb3');
''' + two('happy', 'open', 'open', 'smile', gx=340, bx=620, blook='[-1,0]', blush=.7)
S10 = r'''room('#6a5a98','#584a84','rgba(255,255,255,.05)');sofa('#c9a27c','#d9b28c');pup({kind:'girl',x:440,y:G-150,s:.92,eyes:'happy',mouth:'smile',blush:.8,tilt:.12,shadow:false});pup({kind:'boy',x:640,y:G-150,s:.92,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.8,tilt:.12,shadow:false});'''
S11 = r'''room('#4f8a6a','#407a5c','rgba(255,255,255,.05)');ctx.save();ctx.strokeStyle='#8a6a52';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(60,G-380);ctx.lineTo(320,G-380);ctx.stroke();for(let i=0;i<4;i++){blob([[80+i*60,G-380],[50+i*60,G-200],[110+i*60,G-200]],['#f29bb3','#9fd0e8','#c9b8e6','#e8484f'][i]);}ctx.restore();
''' + two('happy', 'happy', 'smile', 'open', gx=440, bx=720, blush=.7)
S12 = r'''sky('#e8803a','#f7b05a');for(let i=0;i<40;i++){ctx.save();ctx.translate(hash(i*2.1)*W,950+hash(i*4.3)*800);ctx.rotate(hash(i)*3);blob([[0,0],[-12,-30],[0,-38],[12,-30]],i%2?'#f0b060':'#c96a2a',{lw:3});ctx.restore();}
pup({kind:'girl',x:440,y:G+60,s:1.05,eyes:'closed',mouth:'smile',blush:1,tilt:.16});pup({kind:'boy',x:640,y:G+60,s:1.05,flip:-1,eyes:'closed',mouth:'smile',blush:1,tilt:.16});blob([[300,G+10],[780,G+10],[830,G+120],[250,G+120]],'#e8a06a');heart(540,G-420,26,'#ec7489');'''
BEATS = [
 ("i hope you know you're my", S1, 1.1, H("YOU'RE")),
 ("favorite person.", S1, 1.2, H("PERSON")),
 ("", S2, 1.0, {}),
 ("you always give me something to", S2, 1.4, H("SOMETHING")),
 ("look forward to in life.", S3, 1.9, H("FORWARD")),
 ("you're always loved.", S4, 1.9, H("LOVED")),
 ("and as long as i'm alive,", S5, 2.1, H("ALIVE")),
 ("you always will be loved.", S5, 2.1, H("LOVED")),
 ("you'll always have a special place", S6, 1.8, H("SPECIAL")),
 ("in my heart.", S7, 1.8, H("HEART")),
 ("just know i'll love you at", S8, 1.7, H("LOVE")),
 ("your worst,", S8, 1.0, H("WORST")),
 ("not just your best.", S9, 1.6, H("BEST")),
 ("you're not too hard to handle", S10, 1.9, H("HANDLE")),
 ("and you'll never be.", S11, 1.4, H("NEVER")),
 ("i love you.", S12, 0, H("LOVE")),
]
VO = [(0.15, 2.3, 'n', "I hope you know you're my favorite person."),
      (3.35, 6.5, 'n', "You always give me something to look forward to in life."),
      (6.6, 8.45, 'n', "You're always loved."),
      (8.55, 12.65, 'n', "And as long as I'm alive, you always will be loved."),
      (12.75, 16.25, 'n', "You'll always have a special place in my heart."),
      (16.35, 20.55, 'n', "Just know I'll love you at your worst, not just your best."),
      (20.65, 23.85, 'n', "You're not too hard to handle, and you'll never be."),
      (24.0, 25.9, 'n', "I love you.")]
