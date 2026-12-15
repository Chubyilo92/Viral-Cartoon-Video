"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). SILENT. Twist: sharing dessert = she eats it all."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT
BED = 3
SONG = 'Found My Forever - Jonny Houlihan'
TAGS = "#datenight #couplegoals #loveyou #soulmate #relatable"
CANDLE = "ctx.save();ctx.fillStyle='#fbf5ec';ctx.fillRect(%s-10,%s-60,20,60);ctx.fillStyle='#ffd34a';ctx.beginPath();ctx.ellipse(%s,%s-72,9,15,0,0,7);ctx.fill();ctx.restore();"
PANELS = [
 dict(bg='#3a2a4a', ink='#ffffff', left_label='DATE NIGHT', right_label='DATE NIGHT WITH YOU',
      left="table(0,0,320,'#8a5a5a');" + meh(-40, .64).replace("y:0", "y:-60") + (CANDLE % (80, -140, 80, -140)),
      right="table(0,0,440,'#8a5a5a');" + happy2(-110, 110, .6).replace("y:0", "y:-60") + (CANDLE % (0, -140, 0, -140)) + "heart(0,-420,18,'#ec7489');"),
 dict(bg='#f6d3d3', left_label='GETTING READY', right_label='GETTING READY WITH YOU',
      left=meh(0, .7),
      right="pup({kind:'girl',x:-90,y:0,s:.64,eyes:'happy',mouth:'smile',blush:.8});pup({kind:'boy',x:90,y:0,s:.64,flip:-1,eyes:'open',look:[-1,0],mouth:'o',blush:1});heart(60,-330,16,'#ec7489');"),
 dict(bg='#d9cdf0', left_label='THE WALK HOME', right_label='THE WALK HOME WITH YOU',
      left="ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.arc(150,-620,40,0,7);ctx.fill();" + meh(0, .7),
      right="ctx.fillStyle='#fff3c4';ctx.beginPath();ctx.arc(150,-620,40,0,7);ctx.fill();" + happy2(-80, 80, .66, ",paw:{k:1,x:150,y:-70}")),
 dict(bg='#f3e2c0', left_label='SHARING DESSERT', right_label='SHARING DESSERT WITH YOU',
      left="table(0,0,320,'#c9a27c');plate(60,-150,.8,'#7a4b2a');" + meh(-40, .64).replace("y:0", "y:-60"),
      right="table(0,0,440,'#c9a27c');plate(0,-150,.9,'#ffffff');pup({kind:'boy',x:-110,y:-60,s:.6,eyes:'open',look:[1,.4],brows:'sad',mouth:'o',blush:.3});pup({kind:'girl',x:110,y:-60,s:.6,flip:-1,eyes:'happy',mouth:'smile',blush:.9});ctx.save();ctx.fillStyle='#7a4b2a';ctx.beginPath();ctx.arc(130,-150,8,0,7);ctx.arc(95,-145,6,0,7);ctx.fill();ctx.restore();ctx.save();ctx.strokeStyle='#7a4b2a';ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(40,-170);ctx.lineTo(70,-215);ctx.stroke();ctx.restore();"),
]
