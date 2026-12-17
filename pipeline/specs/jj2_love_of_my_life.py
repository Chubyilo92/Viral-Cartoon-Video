"""Remake of @dinklygame Df5N6AhTFop (565K, 14.667s, JADE - Angel Of My Dreams). Big words on cream. SILENT.
Source ends on product card (11.7-14.667) -> we hold the last scene."""
TARGET = 14.667
BED = 2
SONG = 'JADE - Angel Of My Dreams'
TAGS = "#loveyou #soulmate #relationshiptips #couplegoals #lovestory"
CREAM = "ctx.fillStyle='#fbf3df';ctx.fillRect(-400,-400,2000,3000);"
D = {'style': 'dark', 'size': 150, 'y': 360}
BEATS = [
 ("you are the love\nof my life!", CREAM + r'''pup({kind:'girl',x:430,y:G+40,s:1.05,eyes:'closed',mouth:'smile',blush:.9,tilt:.14});pup({kind:'boy',x:650,y:G+40,s:1.05,flip:-1,eyes:'closed',mouth:'smile',blush:.9,tilt:.14});''' , 2.9, dict(D, size=128, w=980, say=[[540, 1740, 'but you are also my...', '#2b2b2b', 1.2, 72]])),
 ("best friend", CREAM + r'''pup({kind:'girl',x:380,y:G+40,s:1.0,eyes:'happy',mouth:'open',blush:.7});pup({kind:'boy',x:700,y:G+40,s:1.0,flip:-1,eyes:'open',brows:'angry',mouth:'smile',blush:.5});''', 2.0, D),
 ("safe space", CREAM + r'''pup({kind:'girl',x:440,y:G+40,s:1.0,eyes:'closed',mouth:'smile',blush:.7,tilt:.16});pup({kind:'boy',x:640,y:G+40,s:1.0,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.16});''', 1.9, D),
 ("inspiration", CREAM + r'''pup({kind:'boy',x:380,y:G+40,s:1.0,eyes:'happy',mouth:'open',blush:.6});pup({kind:'girl',x:700,y:G+40,s:1.0,flip:-1,eyes:'happy',mouth:'smile',blush:.6});ctx.save();ctx.translate(560,G-110);ctx.rotate(-.1);ctx.fillStyle='#fffdf7';ctx.strokeStyle=INK;ctx.lineWidth=4;ctx.fillRect(-70,-50,140,100);ctx.strokeRect(-70,-50,140,100);ctx.fillStyle='#e8b04a';ctx.beginPath();ctx.arc(40,30,16,0,7);ctx.fill();ctx.restore();sparkle(470,G-260,26);sparkle(640,G-300,20);''', 2.1, D),
 ("you're my everything", CREAM + r'''pup({kind:'girl',x:430,y:G+40,s:1.05,eyes:'closed',mouth:'smile',blush:1,tilt:.16});pup({kind:'boy',x:650,y:G+40,s:1.05,flip:-1,eyes:'closed',mouth:'smile',blush:1,tilt:.16});heart(540,G-400,28,'#ec7489');floatHearts(540,G-360,0,u,5,130);''', 0, D),
]
