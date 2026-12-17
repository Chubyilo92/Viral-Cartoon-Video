"""Remake of @dinklygame DdZl6XXA3k5 (855K, 14.627s, Ross Lara - Love Is Like The Wind). 4 notes + 2x2 recap grid. SILENT."""
TARGET = 14.627
BED = 3
SONG = 'Ross Lara - Love Is Like The Wind'
TAGS = "#soulmate #relationshiptips #couplegoals #loveyou #lovestory"
LINES = ["from the moment we met,", "i knew something had shifted in my heart.", "you've become such an important part of my life,", "and i can't imagine my world without you in it."]
PRELUDE = r'''
function sc0(){sky('#c9d6ea','#e6ecf5');ctx.fillStyle='#9fbcd6';ctx.fillRect(-400,1120,2000,900);tree(110,G-40,.9,'#8aa8c4');tree(970,G-60,.8,'#8aa8c4');
 ctx.save();ctx.fillStyle='#d9805a';ctx.strokeStyle=INK;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(240,G-60);ctx.lineTo(840,G-60);ctx.quadraticCurveTo(800,G+70,540,G+70);ctx.quadraticCurveTo(280,G+70,240,G-60);ctx.fill();ctx.stroke();ctx.restore();
 pup({kind:'girl',x:410,y:G-80,s:.9,eyes:'open',look:[1,0],mouth:'smile',blush:.7,shadow:false});pup({kind:'boy',x:670,y:G-80,s:.9,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.7,shadow:false});heart(540,G-420,18,'#ec7489');}
function sc1(){sky('#cfc4ee','#f3d9c4');hill('#f0c56a',1210);flowerField(1250);pup({kind:'girl',x:540,y:G+40,s:1.05,eyes:'closed',mouth:'smile',blush:.9});heart(360,G-260,30,'#e8484f');}
function sc2(){sky('#e6c9ea','#f7d9c4');ctx.save();ctx.fillStyle='#c9a9d9';ctx.beginPath();ctx.moveTo(-300,1300);ctx.lineTo(200,1000);ctx.lineTo(600,1250);ctx.lineTo(1000,980);ctx.lineTo(1500,1300);ctx.fill();ctx.restore();hill('#f0b86a',1230);
 pup({kind:'girl',x:410,y:G+40,s:.95,eyes:'happy',mouth:'smile',blush:.7});pup({kind:'boy',x:670,y:G+40,s:.95,flip:-1,eyes:'open',look:[-1,0],mouth:'smile',blush:.7});}
function sc3(){sky('#cfc4ee','#efd9ea');hill('#9fc77a',1220);bouquet(860,G+20,.9);bouquet(200,G+30,.7);
 pup({kind:'girl',x:430,y:G+40,s:1.0,eyes:'closed',mouth:'smile',blush:.9,tilt:.12});pup({kind:'boy',x:650,y:G+40,s:1.0,flip:-1,eyes:'closed',mouth:'smile',blush:.9,tilt:.12});}
const SCN=[sc0,sc1,sc2,sc3];const GLINES=%s;
function gridBeat(u){const k=ease(Math.min(1,u/.6));ctx.fillStyle='#ffffff';ctx.fillRect(0,0,W,1920);
 for(let i=0;i<4;i++){const x=(i%%2)*540,y=Math.floor(i/2)*960;ctx.save();ctx.beginPath();ctx.rect(x+8,y+8,524,944);ctx.clip();ctx.translate(x,y);ctx.scale(.5,.5);
  ctx.save();ctx.translate(540,1500);ctx.scale(1.48,1.48);ctx.translate(-540,-1180);RAWB=false;SCN[i]();ctx.restore();
  ctx.font='58px Neucha';ctx.fillStyle='#2b2b2b';ctx.textAlign='center';ctx.textBaseline='middle';const ls=wrapT(GLINES[i],880);ls.forEach((l,j)=>ctx.fillText(l,540,320+j*64));ctx.restore();}
 ctx.globalAlpha=1-k;ctx.fillStyle='#ffffff';ctx.fillRect(0,0,W,1920);ctx.globalAlpha=1;}
''' 
import json as _j
PRELUDE = PRELUDE % _j.dumps(LINES)
D = {'style': 'dark', 'size': 100, 'y': 330}
BEATS = [
 (LINES[0], "sc0();", 2.5, D),
 (LINES[1], "sc1();", 2.4, D),
 (LINES[2], "sc2();", 2.9, D),
 (LINES[3], "sc3();", 2.9, D),
 ("", "gridBeat(u);", 0, {'raw': True}),
]
