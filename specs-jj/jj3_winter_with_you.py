"""Remake of @dinklygame DcyvDPRAmYA (383K, 14.604s, Maroon 5 - She Will Be Loved). 4 alone/with-you splits + grid. SILENT.
Source was September/fall themed; posting in December, so labels moved to winter and #september swapped for #december (only deviation)."""
from _dkhalf import meh, happy2
TARGET = 14.604
CUTS = [0, 2.6, 5.2, 7.9]
GRID_AT = 10.7
BED = 3
SONG = 'Maroon 5 - She Will Be Loved'
TAGS = "#loveyou #relationshiptips #december #cozyplace #soulmate"
PANELS = [
 dict(bg='#f3c9b0', left_label='WINTER', right_label='WINTER WITH YOU',
      left="lsofa(440,'#cfc4b8','#e0d6cc');" + meh(0, .6).replace("y:0", "y:-130"),
      right="lsofa(440,'#cfc4b8','#e0d6cc');" + happy2(-70, 70, .6).replace("y:0", "y:-130") + "ctx.save();ctx.translate(0,-20);lblanket(380,-120,'#e8905a');ctx.restore();cupS(150,-60,'#fbf5ec',.7);"),
 dict(bg='#f6efe6', left_label='SNOW DAYS', right_label='SNOW DAYS WITH YOU',
      left="for(let i=0;i<8;i++)snowflake(-250+i*70,-500+((i*53)%300),12,.9);" + meh(0, .7),
      right="for(let i=0;i<8;i++)snowflake(-250+i*70,-500+((i*53)%300),12,.9);" + happy2(-80, 80, .68) + "floatHearts(0,-380,0,u,3,80);"),
 dict(bg='#d0e2d6', left_label='SPORTS', right_label='SPORTS WITH YOU',
      left="tv(0,-380,.7);" + meh(0, .64),
      right="tv(0,-380,.7);" + happy2(-90, 90, .62) + "popcorn(0,-60,.45);"),
 dict(bg='#e6c9cf', left_label='NO PLANS', right_label='NO PLANS WITH YOU',
      left=meh(0, .7),
      right=happy2(-90, 90, .64) + "ctx.save();ctx.translate(0,-20);lblanket(380,-40,'#f2c0cf');ctx.restore();cupS(0,-40,'#fbf5ec',.6);floatHearts(0,-380,0,u,3,80);"),
]
