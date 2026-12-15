"""ORIGINAL split for New Year's Eve (framework: dk_lazy_days/mondays/sundays). SPOKEN (narrator reads the labels). Twist: asleep before midnight."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT, vo
BED = 3
SONG = None
TAGS = "#newyearseve #loveyou #soulmate #couplegoals #relationshiptips"
HAT = "ctx.save();ctx.translate(%s,%s);ctx.fillStyle='%s';ctx.beginPath();ctx.moveTo(-34,0);ctx.lineTo(34,0);ctx.lineTo(0,-90);ctx.closePath();ctx.fill();ctx.strokeStyle='#2b2b2b';ctx.lineWidth=4;ctx.stroke();ctx.fillStyle='#ffd34a';ctx.beginPath();ctx.arc(0,-92,12,0,7);ctx.fill();ctx.restore();"
FW = "for(let k=0;k<3;k++){const cx=[-150,30,170][k],cy=[-620,-720,-600][k],c=['#ffd34a','#f29bb3','#7fd0e8'][k];ctx.save();ctx.strokeStyle=c;ctx.lineWidth=6;for(let i=0;i<10;i++){const a=i*Math.PI/5;ctx.beginPath();ctx.moveTo(cx+Math.cos(a)*20,cy+Math.sin(a)*20);ctx.lineTo(cx+Math.cos(a)*60,cy+Math.sin(a)*60);ctx.stroke();}ctx.restore();}"
PANELS = [
 dict(bg='#2d3a66', ink='#ffffff', left_label="NEW YEAR'S EVE", right_label="NEW YEAR'S EVE WITH YOU",
      left=meh(0, .7) + (HAT % (0, -230, '#7f8fd0')),
      right=happy2(-85, 85, .66) + (HAT % (-85, -215, '#e8484f')) + (HAT % (85, -215, '#f2c94c')) + FW),
 dict(bg='#3a3a6a', ink='#ffffff', left_label='THE COUNTDOWN', right_label='THE COUNTDOWN WITH YOU',
      left=meh(0, .7) + "phoneS(90,-120,.8);",
      right="pup({kind:'boy',x:-55,y:0,s:.68,eyes:'closed',mouth:'smile',blush:1,tilt:.15});pup({kind:'girl',x:55,y:0,s:.68,flip:-1,eyes:'closed',mouth:'smile',blush:1,tilt:.15});heart(0,-360,22,'#ec7489');floatHearts(0,-380,0,u,3,80);"),
 dict(bg='#26304a', ink='#ffffff', left_label='FIREWORKS', right_label='FIREWORKS WITH YOU',
      left=meh(0, .7) + FW,
      right=happy2(-85, 85, .66) + FW),
 dict(bg='#d9cdf0', left_label='STAYING UP TILL MIDNIGHT', right_label='STAYING UP TILL MIDNIGHT WITH YOU',
      left="lsofa(440,'#8f86c0','#a39ad0');" + meh(0, .6).replace("y:0", "y:-130"),
      right="lsofa(440,'#8f86c0','#a39ad0');pup({kind:'boy',x:-70,y:-130,s:.6,eyes:'closed',mouth:'o',blush:.6,tilt:.25});pup({kind:'girl',x:70,y:-130,s:.6,flip:-1,eyes:'closed',mouth:'smile',blush:.6,tilt:.25});zzz(120,-330,u);"),
]
VO = vo(PANELS, "happy new year, from us two.")
