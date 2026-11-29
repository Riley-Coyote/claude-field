# drawdown: a four-shaft weaving draft and the cloth it implies.
# threading x tie-up x treadling -> which thread is on top at each crossing.
import numpy as np
from PIL import Image, ImageDraw

# rosepath-type point threading on 4 shafts, repeated
unit = [1, 2, 3, 4, 3, 2, 1, 4, 1, 4, 1, 2, 3, 4, 3, 2]
threading = (unit * 6)[:88]
# standard 2/2 twill tie-up: treadle t lifts these shafts
tieup = {1: {1, 2}, 2: {2, 3}, 3: {3, 4}, 4: {4, 1}}
# treadled "as drawn in": weft order follows the threading
treadling = threading[:]

W, H = len(threading), len(treadling)
up = np.zeros((H, W), bool)  # True = warp on top
for j, t in enumerate(treadling):
    for i, s in enumerate(threading):
        up[j, i] = s in tieup[t]

C = 9                 # cell size
M = 4 * C + 3 * C     # margin for the draft notation
ink = (40, 36, 34)
paper = (238, 232, 220)
warp = (36, 52, 92)    # indigo
weft = (176, 72, 52)   # madder

img = Image.new("RGB", (M + W * C + 2 * C, M + H * C + 2 * C), paper)
d = ImageDraw.Draw(img)

def cell(x, y, fill):
    d.rectangle([x, y, x + C - 2, y + C - 2], fill=fill)

ox, oy = 2 * C, M  # cloth origin
# threading row, above the cloth: shaft 4 at top
for i, s in enumerate(threading):
    for k in range(1, 5):
        y = oy - (k + 1) * C
        if k == s:
            cell(ox + i * C, y, ink)
        else:
            d.rectangle([ox + i * C, y, ox + i * C + C - 2, y + C - 2], outline=(205, 198, 186))
# treadling column, right of cloth
tx = ox + W * C + C // 2
img2 = Image.new("RGB", (img.width + 6 * C, img.height), paper)
img2.paste(img, (0, 0))
img, d = img2, ImageDraw.Draw(img2)
for j, t in enumerate(treadling):
    for k in range(1, 5):
        x = tx + (k - 1) * C
        if k == t:
            cell(x, oy + j * C, ink)
        else:
            d.rectangle([x, oy + j * C, x + C - 2, oy + j * C + C - 2], outline=(205, 198, 186))
# tie-up, in the corner
for t in range(1, 5):
    for s in range(1, 5):
        x = tx + (t - 1) * C
        y = oy - (s + 1) * C
        if s in tieup[t]:
            cell(x, y, ink)
        else:
            d.rectangle([x, y, x + C - 2, y + C - 2], outline=(205, 198, 186))
# the cloth
for j in range(H):
    for i in range(W):
        cell(ox + i * C, oy + j * C, warp if up[j, i] else weft)

img.save(__file__.replace(".py", ".png"))
floats = max(max(len(r) for r in "".join("1" if v else "0" for v in row).split("0")) for row in up)
print(img.size, "longest warp float:", floats)
