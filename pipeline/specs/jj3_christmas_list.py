"""Remake of @dinklygame DgqJXAsPAIA (290K, 8.009s, Mariah Carey - All I Want for Christmas Is You). SILENT.
Source's second half was a T-shirt ad -> replaced with the payoff scene (no product)."""
from _jj2 import two
TARGET = 8.009
BED = 1
SONG = 'Mariah Carey - All I Want for Christmas Is You'
TAGS = "#alliwantforchristmas #loveyou #relationshiptips #soulmate #couplegoals"
D = {'style': 'dark', 'size': 104, 'y': 300}
LIST = r'''ctx.save();ctx.translate(260,G-330);ctx.rotate(-.06);ctx.fillStyle='#fffdf4';ctx.strokeStyle='#3a2a20';ctx.lineWidth=6;ctx.beginPath();ctx.roundRect(-110,-200,220,470,14);ctx.fill();ctx.stroke();ctx.fillStyle='#3a2a20';ctx.font='700 44px Nunito, sans-serif';ctx.textAlign='center';for(let i=0;i<7;i++)ctx.fillText('YOU',0,-140+i*62);ctx.restore();'''
BEATS = [
 ("this is my christmas list", r'''room('#f6ecd6','#eadcc0','rgba(0,0,0,.03)');ctx.save();ctx.translate(880,G+40);ctx.scale(.85,.85);ctx.fillStyle='#7a4a2a';ctx.fillRect(-20,-45,40,45);[[0,-40,170,150],[0,-150,140,140],[0,-250,105,130]].forEach(([cx,cy,w,h])=>{ctx.beginPath();ctx.moveTo(cx-w,cy);ctx.lineTo(cx+w,cy);ctx.lineTo(cx,cy-h);ctx.closePath();ctx.fillStyle='#3f8a5a';ctx.fill();ctx.strokeStyle='#2b2b2b';ctx.lineWidth=5;ctx.stroke();});[[-80,-70,'#e8484f'],[60,-90,'#f2c94c'],[-30,-180,'#7fb0e0'],[50,-200,'#e8484f'],[-10,-290,'#f2c94c']].forEach(([a,b,c])=>{ctx.beginPath();ctx.arc(a,b,13,0,7);ctx.fillStyle=c;ctx.fill();});ctx.fillStyle='#ffd34a';ctx.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?14:34;ctx.lineTo(Math.cos(a)*r,-385+Math.sin(a)*r);}ctx.closePath();ctx.fill();ctx.restore();gift(840,G+40,.6,'#e8484f');''' + LIST + r'''
pup({kind:'girl',x:560,y:G+40,s:1,eyes:'happy',mouth:'smile',blush:.8,paw:{k:1,x:-200,y:-150}});''', 4.0, D),
 ("all i want for christmas is you.", r'''room('#f6ecd6','#eadcc0','rgba(0,0,0,.03)');ctx.save();ctx.translate(880,G+40);ctx.scale(.85,.85);ctx.fillStyle='#7a4a2a';ctx.fillRect(-20,-45,40,45);[[0,-40,170,150],[0,-150,140,140],[0,-250,105,130]].forEach(([cx,cy,w,h])=>{ctx.beginPath();ctx.moveTo(cx-w,cy);ctx.lineTo(cx+w,cy);ctx.lineTo(cx,cy-h);ctx.closePath();ctx.fillStyle='#3f8a5a';ctx.fill();ctx.strokeStyle='#2b2b2b';ctx.lineWidth=5;ctx.stroke();});[[-80,-70,'#e8484f'],[60,-90,'#f2c94c'],[-30,-180,'#7fb0e0'],[50,-200,'#e8484f'],[-10,-290,'#f2c94c']].forEach(([a,b,c])=>{ctx.beginPath();ctx.arc(a,b,13,0,7);ctx.fillStyle=c;ctx.fill();});ctx.fillStyle='#ffd34a';ctx.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?14:34;ctx.lineTo(Math.cos(a)*r,-385+Math.sin(a)*r);}ctx.closePath();ctx.fill();ctx.restore();gift(840,G+40,.6,'#e8484f');gift(150,G+40,.7,'#7fb0e0');gift(240,G+40,.5,'#f2c94c');
''' + two('happy', 'happy', 'smile', 'smile', gx=430, bx=650, tilt=.12, blush=.9) + "heart(540,G-420,24,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, D),
]
