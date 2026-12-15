"""ORIGINAL split (framework: dk_lazy_days/mondays/sundays). SILENT. Twist: she steals the whole blanket."""
from _dkhalf import meh, happy2
from _split4 import TARGET, CUTS, GRID_AT
BED = 3
SONG = 'I Like Sundays - Adam Selzer'
TAGS = "#couplegoals #loveyou #soulmate #relationshiptips #relatable"
PANELS = [
 dict(bg='#d8c6dc', left_label='BEDTIME', right_label='BEDTIME WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'boy',x:-10,y:-150,s:.6,eyes:'open',look:[0,-.5],brows:'sad',mouth:'flat',shadow:false});quilt(0,70,420,'#9fa8d8');phoneS(90,-150,.8);",
      right="bed(0,0,460);pillow(-80,-140);pillow(80,-140);pup({kind:'boy',x:-70,y:-150,s:.58,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});pup({kind:'girl',x:70,y:-150,s:.58,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});quilt(0,70,460,'#f2c0cf');zzz(80,-330,u);"),
 dict(bg='#cfe0f2', left_label='3AM THOUGHTS', right_label='3AM TALKS WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'girl',x:-10,y:-150,s:.6,eyes:'open',look:[0,-1],brows:'sad',mouth:'flat',shadow:false});quilt(0,70,420,'#9fa8d8');",
      right="bed(0,0,460);pillow(-80,-140);pillow(80,-140);pup({kind:'boy',x:-70,y:-150,s:.58,eyes:'open',look:[1,0],mouth:'open',blush:.7,shadow:false});pup({kind:'girl',x:70,y:-150,s:.58,flip:-1,eyes:'happy',mouth:'open',blush:.7,shadow:false});quilt(0,70,460,'#f2c0cf');"),
 dict(bg='#f6e3c0', left_label='THE ALARM', right_label='THE ALARM WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'boy',x:-10,y:-150,s:.6,eyes:'open',brows:'sad',mouth:'o',shadow:false});quilt(0,70,420,'#9fa8d8');",
      right="bed(0,0,460);pillow(-80,-140);pillow(80,-140);pup({kind:'boy',x:-70,y:-150,s:.58,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});pup({kind:'girl',x:70,y:-150,s:.58,flip:-1,eyes:'closed',mouth:'smile',blush:.7,tilt:.15,shadow:false});quilt(0,70,460,'#f2c0cf');zzz(80,-330,u);"),
 dict(bg='#c9cde6', left_label='THE BLANKET', right_label='THE BLANKET WITH YOU',
      left="bed(0,0,420);pillow(-60,-140);pup({kind:'boy',x:-10,y:-150,s:.6,eyes:'closed',mouth:'smile',blush:.6,shadow:false});quilt(0,70,420,'#9fa8d8');",
      right="bed(0,0,460);pillow(-80,-140);pillow(80,-140);pup({kind:'boy',x:-80,y:-150,s:.58,eyes:'open',look:[1,0],brows:'sad',mouth:'flat',blush:.3,shadow:false});pup({kind:'girl',x:80,y:-150,s:.58,flip:-1,eyes:'closed',mouth:'smile',blush:.9,tilt:.1,shadow:false});ctx.save();ctx.translate(80,0);quilt(0,70,280,'#f2c0cf');ctx.restore();ctx.save();ctx.strokeStyle='#5a8ad0';ctx.lineWidth=5;for(const sx of[-1,1])for(let k=0;k<3;k++){ctx.beginPath();ctx.moveTo(-80+sx*(85+k*14),-230+k*30);ctx.lineTo(-80+sx*(100+k*14),-215+k*30);ctx.stroke();}ctx.restore();for(let i=0;i<4;i++)snowflake(-160+i*30,-330-((i*29)%60),8,.9);"),
]
