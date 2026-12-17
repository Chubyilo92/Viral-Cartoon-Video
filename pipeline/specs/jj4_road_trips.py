"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). SILENT. Twist: she navigates."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT
BED = 1
SONG = 'Beautiful, You Are (Instrumental) - Ruby Amanfu'
TAGS = "#roadtrip #couplegoals #loveyou #soulmate #relationshiptips"
CAR = "ctx.save();ctx.translate(0,%s);blob(rectPts(-230,-240,460,200,60),'%s');blob(rectPts(-180,-380,360,160,50),'%s');blob(rectPts(-160,-360,320,120,30),'#cfe6f2');ctx.fillStyle='#2b2b2b';ctx.beginPath();ctx.arc(-140,-40,44,0,7);ctx.arc(140,-40,44,0,7);ctx.fill();ctx.restore();"
MAP = "ctx.save();ctx.translate(%s,%s);ctx.rotate(Math.PI);ctx.fillStyle='#f3ead9';ctx.fillRect(-70,-50,140,100);ctx.strokeStyle='#5a8a5a';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-60,30);ctx.lineTo(-10,-20);ctx.lineTo(50,10);ctx.stroke();ctx.fillStyle='#e8484f';ctx.beginPath();ctx.arc(50,10,9,0,7);ctx.fill();ctx.restore();"
def incar(both, extra=''):
    p = ("pup({kind:'boy',x:-70,y:-170,s:.42,eyes:'happy',mouth:'open',blush:.7,shadow:false});pup({kind:'girl',x:70,y:-170,s:.42,flip:-1,eyes:'happy',mouth:'open',blush:.7,shadow:false});" if both else
         "pup({kind:'boy',x:0,y:-170,s:.42,eyes:'open',brows:'sad',mouth:'flat',shadow:false});")
    return (CAR % (0, '#7fb0e0', '#8fc0f0')).replace("blob(rectPts(-160,-360,320,120,30),'#cfe6f2');", "blob(rectPts(-160,-360,320,120,30),'#cfe6f2');" + p) + extra
PANELS = [
 dict(bg='#f6e3c0', left_label='ROAD TRIPS', right_label='ROAD TRIPS WITH YOU',
      left=incar(False), right=incar(True, "note(-170,-470,1,.4+.6*Math.abs(Math.sin(T*2)));note(150,-500,1,.4+.6*Math.abs(Math.cos(T*2)));")),
 dict(bg='#d0e2d6', left_label='SERVICE STATION SNACKS', right_label='SERVICE STATION SNACKS WITH YOU',
      left=meh(0, .7) + "friesBag(100,-60,.4);",
      right=happy2(-85, 85, .66) + "friesBag(0,-70,.5);popcorn(160,-20,.35);"),
 dict(bg='#e6c9cf', left_label='TRAFFIC', right_label='TRAFFIC WITH YOU',
      left=incar(False), right=incar(True, "floatHearts(0,-480,0,u,3,80);")),
 dict(bg='#cfe0f2', left_label='NAVIGATING', right_label='NAVIGATING WITH YOU',
      left=meh(-40, .7) + "phoneS(90,-120,.8);",
      right="pup({kind:'boy',x:-100,y:0,s:.62,eyes:'open',look:[1,-.3],brows:'sad',mouth:'o',blush:.4});pup({kind:'girl',x:100,y:0,s:.62,flip:-1,eyes:'happy',mouth:'smile',blush:.8});" + (MAP % (20, -240))),
]
