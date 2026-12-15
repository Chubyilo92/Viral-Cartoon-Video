"""Comic-strip JJ format (benchmark: dk_show_up, our top IG video). 3 panels: girl line / boy line, then a two-row close-up Q&A, then a 2x2 recap.
make(panels, q, a) -> PRELUDE, BEATS, VO.  panels = [(scene_js, girl_line, boy_line), x3]"""
import json
PW, PH, PX, PY = 1040, 680, 20, 620
P_DUR, C_DUR = 3.0, 3.6
def make(panels, q, a, girl_face='open', boy_face='happy'):
    scenes = ''.join("if(i==%d){%s}\n" % (i, p[0]) for i, p in enumerate(panels))
    bub = json.dumps([[[p[1], .27, .28, min(.5, .16 + len(p[1]) * .0105), 1], [p[2], .76, .28, min(.42, .14 + len(p[2]) * .0105), -1]] for p in panels])
    prelude = r'''
function cakeS(x,y,s){ctx.save();ctx.translate(x,y);ctx.scale(s,s);blob(rectPts(-110,-90,220,90,16),'#f6d6b8');blob(rectPts(-110,-150,220,60,16),'#f29bb3');ctx.fillStyle='#e8484f';ctx.beginPath();ctx.arc(0,-165,16,0,7);ctx.fill();ctx.restore();}
function picFrame(x,y,w,h){blob(rectPts(x-w/2,y-h/2,w,h,8),'#a07a5a');blob(rectPts(x-w/2+14,y-h/2+14,w-28,h-28,6),'#f6efe6');}
function cscene(i,u){
%s}
function closeup(kind,x,y,w,h,bg){ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();ctx.fillStyle=bg;ctx.fillRect(x,y,w,h);ctx.translate(x+w*.74,y+h+110*(w/1000));ctx.scale(w/640,w/640);
  pup({kind,x:0,y:0,s:1,eyes:kind=='girl'?'%s':'%s',mouth:'smile',blush:.8,shadow:false});ctx.restore();ctx.save();ctx.strokeStyle=INK;ctx.lineWidth=5;ctx.strokeRect(x,y,w,h);ctx.restore();}
const BUB=%s;
function comic(i,x,y,w,h,u){const k=w/1000;
  if(i<3){panelRect(x,y,w,h,cscene.bind(null,i),u,540,940,w/1080*1.0);
    BUB[i].forEach(b=>{ctx.save();ctx.translate(x+w*b[1],y+h*b[2]);ctx.scale(k,k);bubble(0,0,b[0],1000*b[3]*1.15,b[4],52);ctx.restore();});}
  else{const hh=h/2;closeup('girl',x,y,w,hh,'#f6e3c0');closeup('boy',x,y+hh,w,hh,'#f6d6c0');
    ctx.save();ctx.translate(x+w*.3,y+hh*.5);ctx.scale(k,k);bubble(0,0,%s,480,1,54);ctx.restore();
    ctx.save();ctx.translate(x+w*.3,y+hh+hh*.5);ctx.scale(k,k);bubble(0,0,%s,460,1,54);ctx.restore();}}
''' % (scenes, girl_face, boy_face, bub, json.dumps(q), json.dumps(a))
    one = lambda i: "ctx.fillStyle='#ffffff';ctx.fillRect(0,0,W,H);comic(%d,%d,%d,%d,%d,u);" % (i, PX, PY, PW, PH)
    grid = ("ctx.fillStyle='#ffffff';ctx.fillRect(0,0,W,H);"
            "for(let i=0;i<4;i++)comic(i,30+(i%2)*525,560+Math.floor(i/2)*345,495,307,u+i);")
    beats = [("", one(0), P_DUR, {'raw': True}), ("", one(1), P_DUR, {'raw': True}), ("", one(2), P_DUR, {'raw': True}),
             ("", one(3), C_DUR, {'raw': True}), ("", grid, 0, {'raw': True})]
    vo = []
    for i, p in enumerate(panels):
        s = i * P_DUR
        vo += [(round(s + .15, 2), round(s + 1.85, 2), 'girl', p[1]), (round(s + 1.95, 2), round(s + P_DUR - .1, 2), 'boy', p[2])]
    s = 3 * P_DUR
    vo += [(round(s + .15, 2), round(s + 1.9, 2), 'girl', q), (round(s + 2.0, 2), round(s + C_DUR + 1.2, 2), 'boy', a)]
    return prelude, beats, vo
