"""Shared snippets for the Dec 2026 JJ batch (jj2_*)."""
def sofa_scene(wall, floor, s1, s2, girl='open', boy='open', gm='smile', bm='smile', extra=''):
    return (f"room('{wall}','{floor}','rgba(255,255,255,.06)');sofa('{s1}','{s2}');{extra}"
            f"pup({{kind:'girl',x:345,y:G-150,s:.95,eyes:'{girl}',mouth:'{gm}',blush:.6,shadow:false}});"
            f"pup({{kind:'boy',x:735,y:G-150,s:.95,flip:-1,eyes:'{boy}',mouth:'{bm}',blush:.6,shadow:false}});")
def two(girl='open', boy='open', gm='smile', bm='smile', y='G+40', s=1.0, gx=380, bx=700, gbrows='', bbrows='', glook='', blook='', tilt=0, blush=.6):
    gb = f",brows:'{gbrows}'" if gbrows else ''; bb = f",brows:'{bbrows}'" if bbrows else ''
    gl = f",look:{glook}" if glook else ''; bl = f",look:{blook}" if blook else ''
    return (f"pup({{kind:'girl',x:{gx},y:{y},s:{s},eyes:'{girl}',mouth:'{gm}',blush:{blush},tilt:{tilt}{gb}{gl}}});"
            f"pup({{kind:'boy',x:{bx},y:{y},s:{s},flip:-1,eyes:'{boy}',mouth:'{bm}',blush:{blush},tilt:{tilt}{bb}{bl}}});")
L, R = 300, 780   # dialogue text x (screen)
def say(lt, rt, y=880, col='#fffdf7', rt_at=None, size=84):
    out = []
    if lt: out.append([L, y, lt, col, None, size])
    if rt: out.append([R, y, rt, col, rt_at, size])
    return out

def dialogue(rows, target, qwho='girl', awho='boy', y=880, voice_q=True):
    """rows: (scene_js, dur, q, a, a_at, col[, swap]) -> (BEATS, VO). Last row's dur is ignored (remainder).
    q is said by qwho on the LEFT pup side, a by awho on the RIGHT, a appears at a_at s into the beat."""
    beats, vo, t = [], [], 0.0
    durs = [r[1] for r in rows[:-1]]; durs.append(round(target - sum(durs), 4))
    for (r, d) in zip(rows, durs):
        js, _, q, a, a_at, col = r[:6]
        sw = len(r) > 6 and r[6]
        lw, rw = (awho, qwho) if sw else (qwho, awho)
        beats.append(("", js, d if r is not rows[-1] else 0, {'say': say(q, a, y=y, col=col, rt_at=a_at)}))
        if q and voice_q: vo.append((round(t + 0.12, 3), round(t + a_at - 0.06, 3), lw, q))
        if a: vo.append((round(t + a_at, 3), round(t + d - 0.05, 3) if r is not rows[-1] else round(t + min(d, 3.0), 3), rw, a))
        t += d
    return beats, vo
