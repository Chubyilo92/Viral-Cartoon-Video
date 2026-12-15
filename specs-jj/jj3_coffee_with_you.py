"""Remake of @dinklygame DfXlEGOAYVX (285K, 16.367s, Mike Lesirge - La Vie En Rose). 4 alone/with-you splits + grid. SILENT.
Source ends on product card (13.7-16.367) -> we hold the grid."""
from _dkhalf import meh, happy2
TARGET = 16.367
CUTS = [0, 2.7, 5.5, 8.3]
GRID_AT = 11.0
BED = 2
SONG = 'La Vie En Rose'
TAGS = "#couplegoal #soulmates #relationshipgoals #lovestory #cartoons"
PANELS = [
 dict(bg='#f7e0d6', left_label='COFFEE', right_label='COFFEE WITH YOU',
      left="table(0,0,320,'#e8c8b0');cupS(90,-150);" + meh(-30, .66).replace("y:0", "y:-60"),
      right="table(0,0,440,'#e8c8b0');" + happy2(-100, 100, .62).replace("y:0", "y:-60") + "cupS(-30,-150);cupS(50,-150,'#f29bb3');ctx.save();ctx.strokeStyle='rgba(255,255,255,.8)';ctx.lineWidth=6;ctx.lineCap='round';for(let k=-1;k<=1;k++){ctx.beginPath();ctx.moveTo(10+k*16,-190);ctx.bezierCurveTo(10+k*16+14,-190-30,10+k*16-14,-190-50,10+k*16,-190-80);ctx.stroke();}ctx.restore();"),
 dict(bg='#e0d9f6', left_label='BREAKFAST', right_label='BREAKFAST WITH YOU',
      left="table(0,0,340,'#f3e6d6');plate(40,-150,.8,'#e9d8b0');" + meh(-40, .66).replace("y:0", "y:-60"),
      right="table(0,0,440,'#f3e6d6');" + happy2(-115, 115, .62).replace("y:0", "y:-60") + "pancakes(0,-152,6,.8);"),
 dict(bg='#d6e6d0', left_label='FALL WALKS', right_label='FALL WALKS WITH YOU',
      left="tree(-150,0,.6,'#e8905a');" + meh(30, .7),
      right="tree(170,0,.6,'#e8905a');" + happy2(-80, 80, .68, ",paw:{k:1,x:150,y:-70}") + "for(let i=0;i<8;i++)ell(-180+i*50,8,22,10,['#e8905a','#d9764a','#f0b060'][i%3],{stroke:false});"),
 dict(bg='#c9cde6', left_label='NIGHTTIME', right_label='NIGHTTIME WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'boy',x:-10,y:-150,s:.6,eyes:'open',look:[0,-.5],brows:'sad',mouth:'flat',shadow:false});quilt(0,70,420,'#9fa8d8');",
      right="bed(0,0,460);pillow(-80,-140);pillow(80,-140);pup({kind:'boy',x:-70,y:-150,s:.58,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});pup({kind:'girl',x:70,y:-150,s:.58,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});quilt(0,70,460,'#f2c0cf');zzz(80,-330,u);"),
]
