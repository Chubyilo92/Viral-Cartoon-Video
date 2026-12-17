"""Remake of @dinklygame DgId9LmB-3L (221K, 8.009s, original audio). Rain, white handwriting. SILENT.
Source's second half was a product card -> replaced with the payoff line (no product)."""
from _jj2 import two
TARGET = 8.009
BED = 3
SONG = None
TAGS = "#loveyou #relationshiptips #healing #soulmate #couplegoals"
T_ = {'size': 72, 'y': 330, 'col': '#fffdf7'}
SC = r'''sky('#3d5470','#55708c');rain(80);ctx.fillStyle='#3a5a48';ctx.fillRect(-400,1170,2000,900);puddle(540,G+90,460);'''
BEATS = [
 ("life is hard.", SC + two('open', 'open', 'flat', 'flat', gx=420, bx=660, gbrows='sad', bbrows='sad', glook='[0,-1]', blook='[0,-1]', blush=.2), 3.6, T_),
 ("but i have you,\nso it's alright.", SC + "umbrella(540,G-470,1.05,'#f2c94c');" + two('happy', 'closed', 'smile', 'smile', gx=440, bx=640, tilt=.12, blush=.8), 0, T_),
]
