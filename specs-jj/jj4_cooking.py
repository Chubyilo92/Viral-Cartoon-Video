"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). SILENT. Twist: burnt toast."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT
BED = 2
SONG = 'Love Is Like The Wind - Ross Lara'
TAGS = "#couplegoals #soulmate #loveyou #lovestory #relationshiptips"
SMOKE = "ctx.save();ctx.fillStyle='rgba(90,90,100,.45)';for(let i=0;i<5;i++){ctx.beginPath();ctx.arc(%s+Math.sin(i)*30,%s-i*55,28+i*6,0,7);ctx.fill();}ctx.restore();"
PANELS = [
 dict(bg='#f7e0d6', left_label='COOKING', right_label='COOKING WITH YOU',
      left="table(0,0,320,'#e8c8b0');" + meh(-40, .64).replace("y:0", "y:-60") + "plate(80,-150,.7,'#e9d8b0');",
      right="table(0,0,440,'#e8c8b0');" + happy2(-110, 110, .6).replace("y:0", "y:-60") + "plate(0,-152,.9,'#e8b04a');floatHearts(0,-420,0,u,3,70);"),
 dict(bg='#cfe0f2', left_label='WASHING UP', right_label='WASHING UP WITH YOU',
      left=meh(0, .7) + "plate(110,-60,.6,'#ffffff');",
      right=happy2(-85, 85, .66) + "for(let i=0;i<7;i++){ctx.save();ctx.strokeStyle='#ffffff';ctx.lineWidth=4;ctx.beginPath();ctx.arc(-150+i*50,-330-((i*37)%90),12+(i%3)*5,0,7);ctx.stroke();ctx.restore();}"),
 dict(bg='#e0d9f6', left_label='TASTE TESTING', right_label='TASTE TESTING WITH YOU',
      left=meh(0, .7),
      right="pup({kind:'girl',x:-90,y:0,s:.64,eyes:'happy',mouth:'smile',blush:.7,paw:{k:1,x:130,y:-110}});pup({kind:'boy',x:90,y:0,s:.64,flip:-1,eyes:'closed',mouth:'o',blush:.9});heart(0,-330,16,'#ec7489');"),
 dict(bg='#f3e2b0', left_label='BURNT TOAST', right_label='BURNT TOAST WITH YOU',
      left=meh(-30, .68) + "plate(110,-60,.6,'#3a2a20');" + (SMOKE % (110, -100)),
      right=happy2(-90, 90, .64).replace("mouth:'smile'", "mouth:'open'") + "plate(0,-60,.6,'#3a2a20');" + (SMOKE % (0, -120))),
]
