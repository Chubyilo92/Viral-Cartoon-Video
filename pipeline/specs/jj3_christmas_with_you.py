"""Remake of @dinklygame DgdQGZ-g6wu (204K, 17.019s, Mariah Carey - All I Want for Christmas Is You). 4 alone/with-you splits + grid. SILENT.
Source ends on a product card (13.2-17.019) -> we hold the grid."""
from _dkhalf import meh, happy2
TARGET = 17.019
CUTS = [0, 2.8, 5.1, 7.7]
GRID_AT = 10.1
BED = 1
SONG = 'Mariah Carey - All I Want for Christmas Is You'
TAGS = "#loveyou #christmas #soulmate #couplegoals #relationshiptips"
PANELS = [
 dict(bg='#cfe0f2', left_label='DECEMBER', right_label='DECEMBER WITH YOU',
      left="ctx.save();ctx.translate(160,0);ctx.scale(0.5,0.5);ctx.fillStyle='#7a4a2a';ctx.fillRect(-20,-45,40,45);[[0,-40,170,150],[0,-150,140,140],[0,-250,105,130]].forEach(([cx,cy,w,h])=>{ctx.beginPath();ctx.moveTo(cx-w,cy);ctx.lineTo(cx+w,cy);ctx.lineTo(cx,cy-h);ctx.closePath();ctx.fillStyle='#3f8a5a';ctx.fill();ctx.strokeStyle='#2b2b2b';ctx.lineWidth=5;ctx.stroke();});[[-80,-70,'#e8484f'],[60,-90,'#f2c94c'],[-30,-180,'#7fb0e0'],[50,-200,'#e8484f'],[-10,-290,'#f2c94c']].forEach(([a,b,c])=>{ctx.beginPath();ctx.arc(a,b,13,0,7);ctx.fillStyle=c;ctx.fill();});ctx.fillStyle='#ffd34a';ctx.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?14:34;ctx.lineTo(Math.cos(a)*r,-385+Math.sin(a)*r);}ctx.closePath();ctx.fill();ctx.restore();" + meh(-60, .66),
      right="ctx.save();ctx.translate(180,0);ctx.scale(0.5,0.5);ctx.fillStyle='#7a4a2a';ctx.fillRect(-20,-45,40,45);[[0,-40,170,150],[0,-150,140,140],[0,-250,105,130]].forEach(([cx,cy,w,h])=>{ctx.beginPath();ctx.moveTo(cx-w,cy);ctx.lineTo(cx+w,cy);ctx.lineTo(cx,cy-h);ctx.closePath();ctx.fillStyle='#3f8a5a';ctx.fill();ctx.strokeStyle='#2b2b2b';ctx.lineWidth=5;ctx.stroke();});[[-80,-70,'#e8484f'],[60,-90,'#f2c94c'],[-30,-180,'#7fb0e0'],[50,-200,'#e8484f'],[-10,-290,'#f2c94c']].forEach(([a,b,c])=>{ctx.beginPath();ctx.arc(a,b,13,0,7);ctx.fillStyle=c;ctx.fill();});ctx.fillStyle='#ffd34a';ctx.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?14:34;ctx.lineTo(Math.cos(a)*r,-385+Math.sin(a)*r);}ctx.closePath();ctx.fill();ctx.restore();gift(120,0,.35,'#e8484f');" + happy2(-110, 20, .6)),
 dict(bg='#f6d9c4', left_label='CHRISTMAS MOVIES', right_label='CHRISTMAS MOVIES WITH YOU',
      left="lsofa(440,'#c9806b','#d99480');" + meh(0, .6).replace("y:0", "y:-130") + "popcorn(110,-120,.5);",
      right="lsofa(440,'#c9806b','#d99480');" + happy2(-70, 70, .6).replace("y:0", "y:-130") + "ctx.save();ctx.translate(0,-20);lblanket(380,-120,'#e8484f');ctx.restore();popcorn(0,-150,.5);"),
 dict(bg='#dcd6f2', left_label='HOT COCOA', right_label='HOT COCOA WITH YOU',
      left=meh(0, .7) + "cupS(80,-120,'#8a5a3a');ctx.save();ctx.strokeStyle='rgba(255,255,255,.8)';ctx.lineWidth=6;ctx.lineCap='round';for(let k=-1;k<=1;k++){ctx.beginPath();ctx.moveTo(80+k*16,-170);ctx.bezierCurveTo(80+k*16+14,-170-30,80+k*16-14,-170-50,80+k*16,-170-80);ctx.stroke();}ctx.restore();",
      right=happy2(-80, 80, .66) + "cupS(-40,-120,'#8a5a3a');cupS(40,-120,'#8a5a3a');ctx.save();ctx.strokeStyle='rgba(255,255,255,.8)';ctx.lineWidth=6;ctx.lineCap='round';for(let k=-1;k<=1;k++){ctx.beginPath();ctx.moveTo(0+k*16,-180);ctx.bezierCurveTo(0+k*16+14,-180-30,0+k*16-14,-180-50,0+k*16,-180-80);ctx.stroke();}ctx.restore();floatHearts(0,-380,0,u,3,80);"),
 dict(bg='#f3e2b0', left_label='THE HOLIDAYS', right_label='THE HOLIDAYS WITH YOU',
      left=meh(0, .66) + "gift(-150,0,.4,'#c9a77c');gift(150,0,.35,'#b8946a');",
      right=happy2(-90, 90, .62) + "gift(-200,0,.42,'#e8484f');gift(200,0,.4,'#5f9a6a');gift(0,0,.3,'#f2c94c');floatHearts(0,-380,0,u,3,80);"),
]
