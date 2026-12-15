"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). SILENT. Twist: man flu."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT
BED = 1
SONG = 'Stuff We Did (From Up)'
TAGS = "#manflu #couplegoals #loveyou #relationshiptips #relatable"
THERM = "ctx.save();ctx.translate(%s,%s);ctx.rotate(-.5);ctx.fillStyle='#ffffff';ctx.fillRect(-6,-60,12,60);ctx.fillStyle='#e8484f';ctx.fillRect(-4,-30,8,30);ctx.restore();"
PANELS = [
 dict(bg='#d6e6d0', left_label='SICK DAYS', right_label='SICK DAYS WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'girl',x:-10,y:-150,s:.6,eyes:'closed',brows:'sad',mouth:'flat',shadow:false});quilt(0,70,420,'#9fa8d8');",
      right="bed(0,0,420);pillow(-60,-140);pup({kind:'girl',x:-60,y:-150,s:.58,eyes:'happy',mouth:'smile',blush:.7,shadow:false});quilt(-40,70,340,'#f2c0cf');pup({kind:'boy',x:150,y:0,s:.6,flip:-1,eyes:'happy',mouth:'smile',blush:.6});cupS(100,-100,'#e8b04a',.7);"),
 dict(bg='#f3e2c0', left_label='SOUP', right_label='SOUP WITH YOU',
      left="table(0,0,320,'#c9a27c');cupS(60,-150,'#e8b04a');" + meh(-40, .64).replace("y:0", "y:-60"),
      right="table(0,0,440,'#c9a27c');" + happy2(-110, 110, .6).replace("y:0", "y:-60") + "cupS(-30,-150,'#e8b04a');cupS(40,-150,'#e8b04a');"),
 dict(bg='#cfe0f2', left_label='FEELING ROUGH', right_label='FEELING ROUGH WITH YOU',
      left="lsofa(440,'#8f86c0','#a39ad0');" + meh(0, .6).replace("y:0", "y:-130"),
      right="lsofa(440,'#8f86c0','#a39ad0');pup({kind:'girl',x:-70,y:-130,s:.6,eyes:'closed',mouth:'smile',blush:.6,tilt:.15});pup({kind:'boy',x:70,y:-130,s:.6,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.15});ctx.save();ctx.translate(0,-20);lblanket(380,-120,'#f3ead9');ctx.restore();"),
 dict(bg='#f6d3d3', left_label='MAN FLU', right_label='MAN FLU WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'boy',x:-10,y:-150,s:.6,eyes:'closed',brows:'sad',mouth:'o',shadow:false});quilt(0,70,420,'#9fa8d8');" + (THERM % (40, -150)),
      right="bed(0,0,420);pillow(-60,-140);pup({kind:'boy',x:-60,y:-150,s:.58,eyes:'closed',brows:'sad',mouth:'o',shadow:false});quilt(-40,70,340,'#9fa8d8');" + (THERM % (-10, -150)) + "pup({kind:'girl',x:150,y:0,s:.6,flip:-1,eyes:'closed',mouth:'flat',blush:.5});"),
]
