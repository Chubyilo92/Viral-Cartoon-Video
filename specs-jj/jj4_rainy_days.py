"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). SILENT. Twist: getting soaked together."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT
BED = 3
SONG = "Mia and Sebastian's Theme"
TAGS = "#rainydays #loveyou #soulmate #couplegoals #lovestory"
PANELS = [
 dict(bg='#c9d6e6', left_label='RAINY DAYS', right_label='RAINY DAYS WITH YOU',
      left="rain(25);puddle(0,10,260);umbrella(0,-470,.75,'#8a8f99');" + meh(0, .7),
      right="rain(25);puddle(0,10,300);umbrella(0,-480,.85,'#e8484f');" + happy2(-75, 75, .64)),
 dict(bg='#d9cdf0', left_label='STAYING IN', right_label='STAYING IN WITH YOU',
      left="lsofa(440,'#8f86c0','#a39ad0');" + meh(0, .6).replace("y:0", "y:-130"),
      right="lsofa(440,'#8f86c0','#a39ad0');" + happy2(-70, 70, .6).replace("y:0", "y:-130") + "ctx.save();ctx.translate(0,-20);lblanket(380,-120,'#f3ead9');ctx.restore();"),
 dict(bg='#d6e6d0', left_label='PUDDLES', right_label='PUDDLES WITH YOU',
      left="puddle(0,10,300);" + meh(0, .7),
      right="puddle(0,10,360);" + happy2(-80, 80, .66).replace("y:0", "y:-60") + "for(let i=0;i<8;i++){ctx.save();ctx.fillStyle='#8fc0e0';ctx.beginPath();ctx.arc(-160+i*45,-20-((i*31)%60),8,0,7);ctx.fill();ctx.restore();}"),
 dict(bg='#a8b8c8', left_label='GETTING SOAKED', right_label='GETTING SOAKED WITH YOU',
      left="rain(40);" + meh(0, .7),
      right="rain(40);" + happy2(-80, 80, .66).replace("mouth:'smile'", "mouth:'open'") + "floatHearts(0,-380,0,u,3,80);"),
]
