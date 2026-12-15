"""Add bed (+ optional narrator/pup VO from spec.VO) to a make_split render. Usage: python3 split_audio.py <slug>"""
import importlib, json, os, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, 'specs'); slug = sys.argv[1]; spec = importlib.import_module(slug)
FPS = 30; W = f'/home/claude/jj/work/{slug}'; os.makedirs(W, exist_ok=True)
final = f'/home/claude/jj/out/{slug.replace("_", "-")}.mp4'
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
    tl = np.zeros(int(spec.TARGET * SR) + SR); rep = []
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
    return rep
sys.path.insert(0, '/home/claude/src/Viral-Cartoon-Video/pipeline')
from original_music import ensure
bed = ensure(getattr(spec, 'BED', 1)); T = spec.TARGET
tmp = final.replace('.mp4', '.tmp.mp4'); os.replace(final, tmp)
fade = f'afade=t=in:d=0.3,afade=t=out:st={T-1.2:.2f}:d=1.2'
if getattr(spec, 'VO', None):
    print(json.dumps(voice_track()))
    fc = f'[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,volume=0.22,{fade}[b];[2:a]aresample=44100,apad,atrim=0:{T}[v];[v][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]'
    ins = ['-i', tmp, '-i', bed, '-i', f'{W}/vo.wav']
else:
    fc = f'[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,{fade},loudnorm=I=-14:TP=-1.5:LRA=8[a]'
    ins = ['-i', tmp, '-i', bed]
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-profile:v', 'main', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-t', f'{T}', final], check=True)
os.remove(tmp)
d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final], capture_output=True, text=True).stdout)
print('AUDIO OK', round(d, 3), 'target', T)
