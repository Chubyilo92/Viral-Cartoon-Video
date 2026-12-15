#!/usr/bin/env python3
"""DINKLY-STYLE 'note' remakes (19 Nov 2026) - see docs/DINKLY-FORMAT.md
Silent video (the song is added in the Instagram/TikTok app), exact source length.
One line of soft rounded text at the top per beat, the two pups in a flat pastel scene, hard cuts.

Spec specs/<slug>.py defines:
  TARGET = exact source length in seconds (frames = round(TARGET*30))
  BEATS  = list of (text, draw_js, seconds); the LAST beat's seconds is ignored and gets the remainder
  STYLE  = 'soft' (white lowercase rounded font) or 'bold' (black caps)   [default soft]
  PRELUDE optional extra JS
Usage: python3 make_note.py <slug> [preview]
"""
import importlib, json, os, subprocess, sys, base64
sys.path.insert(0, '/home/claude/jj'); sys.path.insert(0, '/home/claude/jj/specs')
import jjlib as J
from _short import SHORT_PROPS

slug = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else 'render'
spec = importlib.import_module(slug)
W = f'{J.ROOT}/work/{slug}'; os.makedirs(W, exist_ok=True)
OUT = f'{J.ROOT}/out'; os.makedirs(OUT, exist_ok=True)
FPS = 30

durs = [b[2] for b in spec.BEATS[:-1]]
assert sum(durs) < spec.TARGET - 0.3, 'beats longer than target'
durs.append(round(spec.TARGET - sum(durs), 4))

from _dk import DK_JS as EXTRA


TAIL = r'''
const DURS=%s;let acc=0;const T0=DURS.map(d=>{const a=acc;acc+=d;return a;});
const TOTAL=TARGET;const ZOOM=%s;let RAWB=false;{const _p=pup;pup=function(o){if(RAWB)return _p(o);o=Object.assign({},o);o.x=540+(o.x-540)*.92;return _p(o);};}
function wrapT(txt,maxw){const out=[];for(const para of txt.split('\n')){const ws=para.split(' ');let c='';for(const w of ws){const t=c?c+' '+w:w;if(ctx.measureText(t).width>maxw&&c){out.push(c);c=w;}else c=t;}out.push(c);}return out;}
function fit(s,sz,face,maxw){if(!s.includes('\n'))return sz;ctx.font=sz+'px '+face;while(sz>70&&Math.max(...s.split('\n').map(l=>ctx.measureText(l).width))>maxw){sz-=4;ctx.font=sz+'px '+face;}return sz;}
function text(s,o){if(!s)return;o=o||{};const st=o.style||STYLE;ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';
  const y=o.y||(st=='bold'?250:400);
  if(st=='bold'||st=='bigcaps'){const sz=o.size||98;ctx.font='900 '+sz+'px Nunito';ctx.fillStyle=o.col||'#1d1d1d';const ls=wrapT(s.toUpperCase(),o.w||900);ls.forEach((l,i)=>ctx.fillText(l,540,y+i*sz*1.16));}
  else if(st=='outline'){const sz=o.size||86;ctx.font='900 '+sz+'px Nunito';ctx.lineJoin='round';const ls=wrapT(s.toUpperCase(),o.w||900);ls.forEach((l,i)=>{ctx.strokeStyle='#2b1d13';ctx.lineWidth=16;ctx.strokeText(l,540,y+i*sz*1.15);ctx.fillStyle='#ffffff';ctx.fillText(l,540,y+i*sz*1.15);});}
  else if(st=='caps'){const sz=o.size||(s.length>45?104:124);ctx.font=sz+'px Neucha';ctx.fillStyle=o.col||'#2b2b2b';const ls=wrapT(s.toUpperCase(),o.w||940);const y0=y-(ls.length-1)*sz*.53;ls.forEach((l,i)=>ctx.fillText(l,540,y0+i*sz*1.06));}
  else if(st=='dark'){const sz=o.size||134;ctx.font=sz+'px Neucha';ctx.fillStyle=o.col||'#2b2b2b';const ls=wrapT(s,o.w||800);const y0=y-(ls.length-1)*sz*.53;ls.forEach((l,i)=>ctx.fillText(l,540,y0+i*sz*1.06));}
  else if(st=='hl'){const sz=o.size||92;ctx.font='900 '+sz+'px Nunito';const ls=wrapT(s.toUpperCase(),o.w||860);const hl=(o.hl||'').toUpperCase();
    ls.forEach((l,i)=>{const yy=y+i*sz*1.18;const tw=ctx.measureText(l).width;let x=540-tw/2;ctx.textAlign='left';
      for(const w of l.split(' ')){const ww=ctx.measureText(w).width;const clean=w.replace(/[^A-Z']/g,'');if(hl&&clean==hl){ctx.fillStyle='#d62828';ctx.fillRect(x-10,yy-sz*.62,ww+20,sz*1.16);}
        ctx.lineJoin='round';ctx.strokeStyle='rgba(0,0,0,.55)';ctx.lineWidth=10;ctx.strokeText(w,x,yy);ctx.fillStyle='#ffffff';ctx.fillText(w,x,yy);x+=ww+ctx.measureText(' ').width;}});}
  else{const sz=fit(s,o.size?o.size*1.6:(s.length>90?100:s.length>50?118:140),'Neucha',890);ctx.font=sz+'px Neucha';ctx.fillStyle=o.col||'#fffdf7';ctx.shadowColor='rgba(0,0,0,.18)';ctx.shadowBlur=8;
    const ls=wrapT(s,o.w||920);const y0=y-(ls.length-1)*sz*.52;ls.forEach((l,i)=>ctx.fillText(l,540,y0+i*sz*1.04));}
  ctx.restore();}

function appIcon(x,y,s){ctx.save();ctx.translate(x,y);ctx.beginPath();ctx.roundRect(0,0,s,s,s*.23);ctx.save();ctx.clip();
  if(typeof ICONIMG!=='undefined'&&ICONIMG.complete&&ICONIMG.naturalWidth){ctx.drawImage(ICONIMG,0,0,s,s);}else{ctx.fillStyle='#ffffff';ctx.fillRect(0,0,s,s);}ctx.restore();
  ctx.strokeStyle='rgba(0,0,0,.12)';ctx.lineWidth=2;ctx.stroke();ctx.restore();}
function wrapF(txt,maxw){const ws=txt.split(' ');const out=[];let c='';for(const w of ws){const t=c?c+' '+w:w;if(ctx.measureText(t).width>maxw&&c){out.push(c);c=w;}else c=t;}out.push(c);return out;}
function notif(n,u){const d=n.at||0.25;if(u<d)return;const k=ease((u-d)/.35);
  const x=40,w=1000,y=lerp(540,600,k);ctx.save();ctx.font='40px Inter';const lines=wrapF(n.body,w-190);const h=100+lines.length*50;
  ctx.globalAlpha=k;ctx.save();ctx.beginPath();ctx.roundRect(x,y,w,h,44);ctx.clip();ctx.filter='blur(22px)';ctx.drawImage(cv,0,0);ctx.filter='none';
  ctx.fillStyle='rgba(40,38,48,.42)';ctx.fillRect(x,y,w,h);ctx.fillStyle='rgba(255,255,255,.10)';ctx.fillRect(x,y,w,h);ctx.restore();
  ctx.strokeStyle='rgba(255,255,255,.18)';ctx.lineWidth=2;ctx.beginPath();ctx.roundRect(x,y,w,h,44);ctx.stroke();
  appIcon(x+32,y+30,92);ctx.fillStyle='#ffffff';ctx.textBaseline='top';ctx.textAlign='left';
  ctx.font='600 40px Inter';ctx.fillText(n.title,x+150,y+28);ctx.font='30px Inter';ctx.fillStyle='rgba(255,255,255,.7)';ctx.textAlign='right';ctx.fillText('now',x+w-36,y+32);
  ctx.textAlign='left';ctx.fillStyle='#ffffff';ctx.font='40px Inter';lines.forEach((l,i)=>ctx.fillText(l,x+150,y+78+i*50));ctx.restore();}
function render(t){
  T=t;BOIL=0;
  let i=T0.findIndex((a,k)=>t<a+DURS[k]);if(i<0)i=DURS.length-1;
  ctx=MAIN;ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;SC=0;
  const B=BEATS[i];RAWB=!!B.o.raw;ctx.save();if(!B.o.raw){const z=B.o.zoom||ZOOM;ctx.translate(540,1500);ctx.scale(z,z);ctx.translate(-540,-1180);}B.draw(t-T0[i]);ctx.restore();
  text(B.text,B.o);
  if(B.o.say){ctx.setTransform(1,0,0,1,0,0);for(const q of B.o.say){if(q[4]!=null&&t-T0[i]<q[4])continue;ctx.save();ctx.font=(q[5]||70)+'px Neucha';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle=q[3]||'#fffdf7';ctx.shadowColor='rgba(0,0,0,.2)';ctx.shadowBlur=6;const ls=q[2].split('\n');ls.forEach((l,k)=>ctx.fillText(l,q[0],q[1]+k*(q[5]||70)*1.08));ctx.restore();}}
  if(B.o.notif){ctx.setTransform(1,0,0,1,0,0);notif(B.o.notif,t-T0[i]);}
}
window.render=render;window.TOTAL=TOTAL;
'''


def build():
    beats = ['{text:%s,o:%s,draw(u){\n%s\n}}' % (json.dumps(b[0], ensure_ascii=False), json.dumps(b[3] if len(b) > 3 else {}), b[1]) for b in spec.BEATS]
    js = (J.HEAD.replace('amp=o.amp??2.4','amp=o.amp??0.7').replace('jit(pts,o.j??1.2)','jit(pts,o.j??0.3)').replace('jit(pts,o.j??1.8)','jit(pts,o.j??0.4)') + '\n' + J.COMMON + '\n' + SHORT_PROPS + '\n' + EXTRA + '\n' + getattr(spec, 'PRELUDE', '') + '\n' +
          'const TARGET=%r, STYLE=%s;\nconst ICONIMG=new Image();ICONIMG.src=%s;\n' % (spec.TARGET, json.dumps(getattr(spec, 'STYLE', 'soft')), json.dumps('data:image/png;base64,'+__import__('base64').b64encode(open('/home/claude/jj/assets/couplein_icon.png','rb').read()).decode())) +
          'const BEATS=[\n' + ',\n'.join(beats) + '];\n' + TAIL % (json.dumps(durs), getattr(spec,'ZOOM',1.48)) + '\n</script></body></html>')
    p = f'{W}/note.html'
    open(p, 'w').write(js)
    return p


def page(p, html):
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + html)
    pg.evaluate("async()=>{await document.fonts.load('bold 80px Poppins');await document.fonts.load('64px Itim');await document.fonts.load('100px \"Patrick Hand\"');await document.fonts.load('100px Neucha');await document.fonts.load('600 36px Inter');await document.fonts.load('34px Inter');await document.fonts.load('900 74px Nunito');}")
    pg.evaluate("async()=>{if(typeof ICONIMG!=='undefined'){await ICONIMG.decode().catch(()=>{});} if(typeof IMGS!=='undefined'){await Promise.all(IMGS.map(i=>i.decode().catch(()=>{})));}}")
    return b, pg, errs


def preview(html):
    from playwright.sync_api import sync_playwright
    files = []
    with sync_playwright() as p:
        b, pg, errs = page(p, html)
        t0 = 0
        for i, d in enumerate(durs):
            pg.evaluate('t=>render(t)', t0 + d * .6)
            f = f'{W}/pv_{i}.png'; pg.locator('#c').screenshot(path=f); files.append(f)
            t0 += d
        b.close()
    if errs: print('PAGE ERRORS', errs[:3])
    n = len(files)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + sum([['-i', f] for f in files], []) +
                   ['-filter_complex', ''.join(f'[{k}:v]scale=360:-1[v{k}];' for k in range(n)) +
                    ''.join(f'[v{k}]' for k in range(n)) + f'xstack=inputs={n}:layout=' +
                    '|'.join(f'{(k % 3) * 360}_{(k // 3) * 640}' for k in range(n)) + '[o]', '-map', '[o]', f'{W}/sheet.png'], check=True)
    print(f'{W}/sheet.png', durs)


def render(html):
    from playwright.sync_api import sync_playwright
    n = round(spec.TARGET * FPS)
    final = f'{OUT}/{slug.replace("_", "-")}.mp4'
    with sync_playwright() as p:
        b, pg, errs = page(p, html)
        f = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                              '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'veryfast', '-movflags', '+faststart', final],
                             stdin=subprocess.PIPE)
        for i in range(n):
            u = pg.evaluate("t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',.93)}", i / FPS)
            f.stdin.write(base64.b64decode(u.split(',', 1)[1]))
        f.stdin.close(); f.wait(); b.close()
        if errs: print('PAGE ERRORS', errs[:3])
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final],
                               capture_output=True, text=True).stdout)
    qa = {'target_s': spec.TARGET, 'actual_s': round(dur, 3), 'frames': n, 'off_by_s': round(dur - spec.TARGET, 3),
          'size_mb': round(os.path.getsize(final) / 1e6, 1), 'audio': 'baked'}
    qa['length_ok'] = abs(dur - spec.TARGET) <= 1 / FPS
    json.dump(qa, open(os.path.splitext(final)[0] + '.qa.json', 'w'))
    print(json.dumps(qa)); print(final)
    if not qa['length_ok']:
        sys.exit('LENGTH MISMATCH')



import numpy as np, soundfile as sf
SR = 24000
VOICES = json.load(open('/home/claude/src/Viral-Cartoon-Video/voices/voices.json'))
VOICES['n'] = {'kokoro_voice': 'am_michael', 'speed': 0.95}
_K = None
def kok():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro('/tmp/kk/kokoro.onnx', '/tmp/kk/voices.bin')
    return _K
def line(who, text, speed):
    v = VOICES[who]
    a, sr = kok().create(text.replace('\n', ' '), voice=v['kokoro_voice'], speed=speed, lang='en-us')
    if 'pitch' in v:
        sf.write('/tmp/_l.wav', a, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_l.wav', '-af', f"rubberband=pitch={v['pitch']}:formant={v['formant']}:pitchq=quality", '-ar', str(sr), '-ac', '1', '/tmp/_l2.wav'], check=True)
        a, sr = sf.read('/tmp/_l2.wav')
    idx = np.where(np.abs(a) > 0.01)[0]
    return a[max(0, idx[0] - 200): idx[-1] + 1200]
def voice_track():
    tl = np.zeros(int(spec.TARGET * SR) + SR)
    rep = []
    for st, en, who, text in spec.VO:
        base = VOICES[who]['speed']; sp = base
        while True:
            a = line(who, text, sp)
            if len(a) / SR <= en - st or sp > base * 1.45: break
            sp = round(sp + 0.05, 3)
        if len(a) / SR > en - st + 0.05: sys.exit(f'VO TOO LONG: {text!r} {len(a)/SR:.2f}s > {en-st:.2f}s')
        i0 = int(st * SR); tl[i0:i0 + len(a)] += a
        rep.append({'t': st, 'who': who, 'len': round(len(a) / SR, 2), 'slot': round(en - st, 2), 'speed': sp, 'text': text})
    tl = tl[:int(spec.TARGET * SR)]
    sf.write(f'{W}/vo.wav', tl / max(1e-6, np.abs(tl).max()) * 0.9, SR)
    json.dump(rep, open(f'{W}/vo.json', 'w'), indent=1)
    return rep
def add_audio(final):
    sys.path.insert(0, '/home/claude/src/Viral-Cartoon-Video/pipeline')
    from original_music import ensure
    bed = ensure(getattr(spec, 'BED', 1)); T = spec.TARGET
    tmp = final.replace('.mp4', '.tmp.mp4'); os.replace(final, tmp)
    fade = f'afade=t=in:d=0.3,afade=t=out:st={T-1.2:.2f}:d=1.2'
    if getattr(spec, 'VO', None):
        voice_track()
        fc = f'[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,volume=0.22,{fade}[b];[2:a]aresample=44100,apad,atrim=0:{T}[v];[v][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]'
        ins = ['-i', tmp, '-i', bed, '-i', f'{W}/vo.wav']
    else:
        fc = f'[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,{fade},loudnorm=I=-14:TP=-1.5:LRA=8[a]'
        ins = ['-i', tmp, '-i', bed]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-profile:v', 'main', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-t', f'{T}', final], check=True)
    os.remove(tmp)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final], capture_output=True, text=True).stdout)
    print('AUDIO OK', round(d, 3), 'target', T)
    if abs(d - T) > 1 / FPS + 0.01: sys.exit('LENGTH MISMATCH AFTER AUDIO')

html = build()
if mode == 'preview': preview(html)
elif mode == 'vo': print(json.dumps(voice_track(), indent=1))
else:
    render(html); add_audio(f'{OUT}/{slug.replace("_", "-")}.mp4')

