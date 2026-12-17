"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). Boxing-week theme. SILENT. Twist: the last purple one."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT
BED = 1
SONG = 'Found My Forever - Jonny Houlihan'
TAGS = "#soulmate #loveyou #lovestory #relationshiptips #boxingday"
TIN = "ctx.save();ctx.translate(%s,%s);ctx.scale(%s,%s);ctx.fillStyle='#7a2a6a';ctx.beginPath();ctx.ellipse(0,0,120,40,0,0,7);ctx.fill();ctx.fillStyle='#9a3a8a';ctx.fillRect(-120,-70,240,70);ctx.beginPath();ctx.ellipse(0,-70,120,40,0,0,7);ctx.fill();ctx.restore();"
PURPLE = "ctx.save();ctx.translate(%s,%s);ctx.fillStyle='#7a3ab0';ctx.beginPath();ctx.ellipse(0,0,34,22,0,0,7);ctx.fill();ctx.fillStyle='#b07ad8';ctx.beginPath();ctx.moveTo(-34,0);ctx.lineTo(-58,-16);ctx.lineTo(-58,16);ctx.fill();ctx.beginPath();ctx.moveTo(34,0);ctx.lineTo(58,-16);ctx.lineTo(58,16);ctx.fill();ctx.restore();"
PANELS = [
 dict(bg='#f3dcc0', left_label='LEFTOVERS', right_label='LEFTOVERS WITH YOU',
      left="table(0,0,320,'#c9a27c');plate(60,-150,.8,'#e9d8b0');" + meh(-40, .64).replace("y:0", "y:-60"),
      right="table(0,0,440,'#c9a27c');" + happy2(-110, 110, .6).replace("y:0", "y:-60") + "plate(0,-152,.9,'#e8b04a');"),
 dict(bg='#d9d3f6', left_label='BOXING DAY', right_label='BOXING DAY WITH YOU',
      left="lsofa(440,'#8f86c0','#a39ad0');" + meh(0, .6).replace("y:0", "y:-130"),
      right="lsofa(440,'#8f86c0','#a39ad0');" + happy2(-70, 70, .6).replace("y:0", "y:-130") + "ctx.save();ctx.translate(0,-20);lblanket(380,-120,'#f3ead9');ctx.restore();"),
 dict(bg='#d0e2d6', left_label='DOING NOTHING', right_label='DOING NOTHING WITH YOU',
      left=meh(0, .7),
      right=happy2(-80, 80, .66) + "floatHearts(0,-380,0,u,3,80);"),
 dict(bg='#f6d3d3', left_label='THE LAST PURPLE ONE', right_label='THE LAST PURPLE ONE WITH YOU',
      left=(TIN % (110, -10, .7, .7)) + meh(-70, .66),
      right=(TIN % (0, -10, .6, .6)) + "pup({kind:'boy',x:-130,y:0,s:.6,eyes:'happy',mouth:'smile',blush:.7,paw:{k:1,x:120,y:-120}});" + (PURPLE % (-20, -200)) + "pup({kind:'girl',x:120,y:0,s:.6,flip:-1,eyes:'happy',mouth:'open',blush:1});heart(70,-330,16,'#ec7489');"),
]
