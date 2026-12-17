"""Remake of @dinklygame DezhIhHgEZW (530K, 27.667s, Stuff We Did (Up) piano). Notes, white text. SPOKEN (warm narrator).
Source ended on its product card (23.7-27.667): we hold the last scene."""
from _jj2 import two
TARGET = 27.667
BED = 2
SONG = None
TAGS = "#soulmate #relationshiptips #couplegoals #lovestory #cartoons"
T_ = {'size': 60, 'y': 330}
BEATS = [
 ("i hope we get to\ntry new restaurants\nin every lifetime.", r'''room('#b9785a','#9a5f45','rgba(255,255,255,.05)');roundTable(540,G+60,280,'#f3e6d6');plate(540,G-140,1.0,'#e8484f');
''' + two('happy', 'happy', 'open', 'smile', gx=330, bx=750, blush=.8), 3.1, T_),
 ("i hope we get to\nmake the boring days fun\nin every lifetime.", r'''room('#8a6a4a','#7a5a3a','rgba(255,255,255,.05)');trolley(540,G+20,1.1,1);
''' + two('happy', 'happy', 'open', 'open', gx=300, bx=780, blush=.8), 3.4, T_),
 ("i hope we get to\ntravel together\nin every lifetime.", r'''sky('#4f8ab0','#7fb0cf');seaLine('#6fa8c8',1080);ctx.fillStyle='#f4e2c0';ctx.fillRect(-400,1160,2000,900);umbrella(760,G-300,.9,'#e8484f');picnic(540,G+50,520);
''' + two('closed', 'happy', 'smile', 'smile', gx=420, bx=660, tilt=.08, blush=.7), 2.8, T_),
 ("i hope we get to\ngrow together\nin every lifetime.", r'''sky('#5f8a6a','#7fa088');ctx.fillStyle='#6a5a40';ctx.fillRect(-400,1180,2000,900);sprout(540,G+20,1.3,3);
''' + two('happy', 'open', 'smile', 'smile', gx=340, bx=740, blook='[-1,.4]', blush=.7), 2.9, T_),
 ("i hope we get to\nbe each other's safe place\nin every lifetime.", r'''room('#6a7a8a','#5a6878','rgba(255,255,255,.04)');ctx.save();ctx.fillStyle='#9fb3c8';ctx.fillRect(150,G-470,780,330);ctx.restore();ctx.save();ctx.beginPath();ctx.rect(150,G-470,780,330);ctx.clip();rain(40);ctx.restore();sofa('#c9a27c','#d9b28c');
pup({kind:'girl',x:440,y:G-150,s:.92,eyes:'closed',mouth:'smile',blush:.8,tilt:.14,shadow:false});pup({kind:'boy',x:640,y:G-150,s:.92,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.14,shadow:false});''', 3.5, T_),
 ("and if i had a thousand lifetimes,\ni'd choose you\nin every single one.", r'''sky('#b8705a','#d9906a');hill('#7a9050',1200);ctx.save();ctx.strokeStyle='#e8d6a8';ctx.lineWidth=46;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(540,1900);ctx.quadraticCurveTo(380,1300,560,1120);ctx.stroke();ctx.restore();
pup({kind:'boy',x:540,y:G+40,s:1.0,eyes:'happy',mouth:'smile',blush:.8});heart(700,G-300,22,'#ec7489');''', 4.0, T_),
 ("and if we don't remember each other\nin the next lifetime,\ni hope we somehow find our way back.", r'''sunset('#f2a57a','#ffd9b0');ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.arc(540,1060,110,Math.PI,0);ctx.fill();seaLine('#6fa3b0',1060);hill('#7a8a5a',1240);
''' + two('closed', 'closed', 'smile', 'smile', gx=430, bx=650, tilt=.14, blush=.9) + "heart(540,G-420,24,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, dict(T_, size=54, col='#3a2418')),
]
starts = [0, 3.1, 6.5, 9.3, 12.2, 15.7, 19.7]
ends = starts[1:] + [27.6]
SPOKEN = ["I hope we get to try new restaurants in every lifetime.", "Make the boring days fun, in every lifetime.", "Travel together, in every lifetime.",
          "Grow together, in every lifetime.", "Be each other's safe place, in every lifetime.", "And if I had a thousand lifetimes, I'd choose you in every single one.",
          "And if we don't remember each other in the next lifetime, I hope we somehow find our way back."]
VO = [(round(s + .15, 2), round(e - .1, 2), 'n', t) for s, e, t in zip(starts, ends, SPOKEN)]
