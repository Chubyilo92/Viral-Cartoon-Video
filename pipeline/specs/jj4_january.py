"""ORIGINAL split for early January (framework: dk_lazy_days/mondays/sundays). SPOKEN (narrator). Twist: the resolutions."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT, vo
BED = 2
SONG = None
TAGS = "#january #loveyou #soulmate #couplegoals #relationshiptips"
CAKE = "ctx.save();ctx.translate(%s,%s);blob(rectPts(-70,-60,140,60,12),'#f6d6b8');blob(rectPts(-70,-100,140,40,12),'#f29bb3');ctx.fillStyle='#e8484f';ctx.beginPath();ctx.arc(0,-112,11,0,7);ctx.fill();ctx.restore();"
PANELS = [
 dict(bg='#cfe0f2', left_label='JANUARY', right_label='JANUARY WITH YOU',
      left="for(let i=0;i<8;i++)snowflake(-250+i*70,-500+((i*53)%300),12,.9);" + meh(0, .7),
      right="for(let i=0;i<8;i++)snowflake(-250+i*70,-500+((i*53)%300),12,.9);" + happy2(-80, 80, .68) + "floatHearts(0,-380,0,u,3,80);"),
 dict(bg='#f3e2c0', left_label='WAITING FOR PAYDAY', right_label='WAITING FOR PAYDAY WITH YOU',
      left="table(0,0,320,'#c9a27c');plate(60,-150,.7,'#e9d8b0');" + meh(-40, .64).replace("y:0", "y:-60"),
      right="table(0,0,440,'#c9a27c');" + happy2(-110, 110, .6).replace("y:0", "y:-60") + "plate(0,-152,.9,'#e8b04a');"),
 dict(bg='#e6c9cf', left_label='COLD MORNINGS', right_label='COLD MORNINGS WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'boy',x:-10,y:-150,s:.6,eyes:'open',look:[0,-.5],brows:'sad',mouth:'flat',shadow:false});quilt(0,70,420,'#9fa8d8');",
      right="bed(0,0,460);pillow(-80,-140);pillow(80,-140);pup({kind:'boy',x:-70,y:-150,s:.58,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});pup({kind:'girl',x:70,y:-150,s:.58,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});quilt(0,70,460,'#f2c0cf');"),
 dict(bg='#d6e6d0', left_label='NEW YEAR RESOLUTIONS', right_label='NEW YEAR RESOLUTIONS WITH YOU',
      left=meh(-40, .7) + "ctx.save();ctx.fillStyle='#5a5a6a';ctx.fillRect(80,-60,120,20);ctx.fillRect(70,-80,20,60);ctx.fillRect(190,-80,20,60);ctx.restore();",
      right=happy2(-100, 100, .62) + (CAKE % (0, -10)) + "floatHearts(0,-380,0,u,3,80);"),
]
VO = vo(PANELS)
