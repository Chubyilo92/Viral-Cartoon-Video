"""Remake of @dinklygame Df0bPOuAAvv (175K, 23.01s, Goo Goo Dolls - Iris). Source stacks a question panel over an answer panel;
we play them as question beat -> answer beat. Bold caps. SILENT. Source ends on product card (19.0-23.01) -> we hold the last scene."""
from _jj2 import two
TARGET = 23.01
BED = 1
SONG = 'Goo Goo Dolls - Iris'
TAGS = "#loveyou #couplegoals #soulmate #relationshiptips #couples"
B = {'style': 'bold', 'size': 96, 'y': 280, 'w': 900}
W_ = dict(B, col='#fffdf7')
def young(g='open', b='open', gm='smile', bm='smile', **k): return two(g, b, gm, bm, **k)
def old(g='happy', b='happy', tilt=.12):
    return ("pup({kind:'girl',x:430,y:G+40,s:1,eyes:'%s',mouth:'smile',blush:.8,tilt:%s,old:1});"
            "pup({kind:'boy',x:650,y:G+40,s:1,flip:-1,eyes:'%s',mouth:'smile',blush:.8,tilt:%s,old:1});") % (g, tilt, b, tilt)
TRAIN = r'''room('#e8d6b0','#7a4a3a','rgba(0,0,0,.03)');ctx.save();ctx.fillStyle='#8a3a3a';ctx.fillRect(120,G-200,840,200);ctx.restore();'''
SOFA = r'''room('#f2d9c9','#e2c4b0','rgba(255,255,255,.06)');sofa('#c9806b','#d99480');'''
ON_SOFA = r'''pup({kind:'girl',x:440,y:G-150,s:.95,eyes:'happy',mouth:'smile',blush:.8,tilt:.12,shadow:false});pup({kind:'boy',x:640,y:G-150,s:.95,flip:-1,eyes:'closed',mouth:'smile',blush:.8,tilt:.12,shadow:false});'''
BEATS = [
 ("first date.", TRAIN + young('open', 'open', 'smile', 'o', gx=420, bx=660, glook='[1,0]', blook='[-1,0]', blush=.8), 1.6, B),
 ("still dating.", SOFA + ON_SOFA, 1.6, B),
 ("what if?", r'''room('#cfd9c0','#b9c4a8','rgba(0,0,0,.03)');''' + young('open', 'open', 'o', 'flat', gx=380, bx=700, gbrows='sad', bbrows='sad', glook='[1,0]', blook='[-1,0]', blush=.4), 1.6, B),
 ("we did it.", r'''room('#cfd9c0','#b9c4a8','rgba(0,0,0,.03)');''' + young('happy', 'happy', 'open', 'open', gx=430, bx=650, tilt=.1, blush=.9) + "floatHearts(540,G-380,0,u,4,110);", 1.6, B),
 ("one day.", r'''room('#f0e2c8','#d9c4a0','rgba(0,0,0,.03)');ctx.save();ctx.fillStyle='#8a6a4a';ctx.fillRect(60,880,220,300);ctx.fillRect(800,880,220,300);ctx.restore();''' + young('open', 'open', 'smile', 'smile', gx=420, bx=660, glook='[0,-1]', blook='[0,-1]', blush=.5), 1.6, B),
 ("every day with you.", SOFA + "plant(900,G,.9);" + ON_SOFA, 1.6, B),
 ("i do.", r'''sky('#cfe6dc','#e8f3ec');hill('#9cc28a',1190);ctx.save();ctx.strokeStyle='#8a6a4a';ctx.lineWidth=16;ctx.beginPath();ctx.arc(540,G+20,330,Math.PI*1.08,Math.PI*1.92);ctx.stroke();for(let i=0;i<9;i++){const a=Math.PI*(1.08+i*.105);flower(540+Math.cos(a)*330,G+20+Math.sin(a)*330,.6);}ctx.restore();''' + young('happy', 'happy', 'smile', 'smile', gx=430, bx=650, blush=.9), 1.6, B),
 ("still do.", r'''sky('#cfe6dc','#e8f3ec');hill('#9cc28a',1190);bench(540,G+40,520,'#8a6a52');''' + old(), 1.6, B),
 ("forever?", r'''sky('#2d3a66','#e8a07a');skyline('#3a3a5a');ctx.fillStyle='#5a4a5a';ctx.fillRect(-400,1170,2000,900);''' + young('open', 'open', 'o', 'smile', gx=420, bx=660, glook='[1,0]', blook='[-1,0]', blush=.6), 1.6, W_),
 ("forever and ever.", r'''sky('#2d3a66','#e8a07a');skyline('#3a3a5a');ctx.fillStyle='#5a4a5a';ctx.fillRect(-400,1170,2000,900);''' + old() + "heart(540,G-420,22,'#ec7489');", 1.6, W_),
 ("was it worth it?", r'''sky('#1f2d4a','#2d4066');stars(40);moon(820,560,44);hill('#2f3f55',1170);''' + old('open', 'open', 0), 1.6, W_),
 ("every second.", r'''sky('#1f2d4a','#2d4066');stars(40);moon(820,560,44);hill('#2f3f55',1170);''' + old('closed', 'closed', .14) + "heart(540,G-420,24,'#ec7489');floatHearts(540,G-380,0,u,4,110);", 0, W_),
]
