"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). SPOKEN (narrator). Twist: he cries at the film too."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT, vo
BED = 2
SONG = None
TAGS = "#soulmate #loveyou #relationshiptips #couplegoals #healing"
TEAR = "ctx.save();ctx.fillStyle='#7fc0f0';ctx.beginPath();ctx.arc(%s,%s,9,0,7);ctx.fill();ctx.beginPath();ctx.arc(%s,%s,7,0,7);ctx.fill();ctx.restore();"
PANELS = [
 dict(bg='#c9d6e6', left_label='BAD DAYS', right_label='BAD DAYS WITH YOU',
      left=meh(0, .7),
      right="pup({kind:'girl',x:-55,y:0,s:.68,eyes:'closed',mouth:'flat',blush:.5,tilt:.15});pup({kind:'boy',x:55,y:0,s:.68,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.15});heart(0,-360,18,'#ec7489');"),
 dict(bg='#d9cdf0', left_label='LONG WEEKS', right_label='LONG WEEKS WITH YOU',
      left="lsofa(440,'#8f86c0','#a39ad0');" + meh(0, .6).replace("y:0", "y:-130"),
      right="lsofa(440,'#8f86c0','#a39ad0');" + happy2(-70, 70, .6).replace("y:0", "y:-130") + "ctx.save();ctx.translate(0,-20);lblanket(380,-120,'#f3ead9');ctx.restore();"),
 dict(bg='#f3e2c0', left_label='OVERTHINKING', right_label='OVERTHINKING WITH YOU',
      left="pup({kind:'girl',x:0,y:0,s:.7,eyes:'open',look:[0,-1],brows:'sad',mouth:'flat',blush:.3});ctx.save();ctx.strokeStyle='#2b2b2b';ctx.lineWidth=4;ctx.beginPath();for(let i=0;i<40;i++){const a=i*.5,r=10+i*1.6;ctx.lineTo(60+Math.cos(a)*r,-400+Math.sin(a)*r);}ctx.stroke();ctx.restore();",
      right="pup({kind:'girl',x:-80,y:0,s:.64,eyes:'happy',mouth:'smile',blush:.7,paw:{k:1,x:120,y:-60}});pup({kind:'boy',x:80,y:0,s:.64,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.7});heart(0,-330,16,'#ec7489');"),
 dict(bg='#26304a', ink='#ffffff', left_label='SAD MOVIES', right_label='SAD MOVIES WITH YOU',
      left="tv(0,-380,.7);pup({kind:'girl',x:0,y:0,s:.68,eyes:'closed',mouth:'flat',brows:'sad',blush:.4});" + (TEAR % (-40, -120, -30, -90)),
      right="tv(0,-380,.7);pup({kind:'girl',x:-85,y:0,s:.64,eyes:'happy',mouth:'open',blush:.7});pup({kind:'boy',x:85,y:0,s:.64,flip:-1,eyes:'closed',brows:'sad',mouth:'o',blush:.8});" + (TEAR % (60, -110, 70, -80)) + (TEAR % (110, -110, 100, -80))),
]
VO = vo(PANELS, "every day's better with you.")
