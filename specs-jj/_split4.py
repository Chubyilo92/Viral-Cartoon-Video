"""Shared timing for the original 'X / X WITH YOU' splits (framework: dk_lazy_days, dk_mondays, dk_sundays - our top shared JJ videos)."""
TARGET = 12.0
CUTS = [0, 2.4, 4.8, 7.2]
GRID_AT = 9.6
def vo(panels, outro="everything's better with you."):
    out = []
    for s, p in zip(CUTS, panels):
        out += [(round(s + .1, 2), round(s + 1.05, 2), 'n', p['left_label'].lower()), (round(s + 1.15, 2), round(s + 2.3, 2), 'n', p['right_label'].lower())]
    out.append((GRID_AT + .2, TARGET - .3, 'n', outro))
    return out
