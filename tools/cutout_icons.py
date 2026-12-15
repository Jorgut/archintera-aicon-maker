#!/usr/bin/env python3
"""Cut each JSON sample sheet (4x3) into 12 transparent PNGs."""
import os, sys
sys.path.insert(0, os.path.expanduser('~/workspace/goals/aicon-maker/hidden_files'))
from build_icons_v2 import SETS
from PIL import Image, ImageFilter
import numpy as np
from collections import deque

SRC = os.path.expanduser('~/workspace/goals/aicon-maker/files/icon-sets-v2')
OUT = os.path.join(SRC, 'json-cutouts')

def cutout(cell, thresh=70):
    """Flood-fill background from borders (near-uniform off-white), feather edge."""
    a = np.asarray(cell).astype(np.int16)
    h, w, _ = a.shape
    bg = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
    dist = np.abs(a - bg).sum(axis=2)
    cand = dist < thresh
    seen = np.zeros((h, w), bool)
    dq = deque()
    for x in range(w):
        for y in (0, h - 1):
            if cand[y, x] and not seen[y, x]: seen[y, x] = True; dq.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if cand[y, x] and not seen[y, x]: seen[y, x] = True; dq.append((y, x))
    while dq:
        y, x = dq.popleft()
        for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny, nx = y+dy, x+dx
            if 0 <= ny < h and 0 <= nx < w and cand[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True; dq.append((ny, nx))
    alpha = np.where(seen, 0, 255).astype(np.uint8)
    # drop neighbor fragments: keep components that are large or central
    from scipy import ndimage
    lab, n = ndimage.label(alpha > 0)
    if n > 1:
        sizes = ndimage.sum(alpha > 0, lab, range(1, n + 1))
        keep = np.zeros(n + 1, bool)
        cy, cx = h // 2, w // 2
        for i, sz in enumerate(sizes, 1):
            ys, xs = np.where(lab == i)
            central = (abs(xs.mean() - cx) < w * 0.34) and (abs(ys.mean() - cy) < h * 0.34)
            keep[i] = sz > 0.02 * sizes.max() and central or sz > 0.35 * sizes.max()
        alpha = np.where(keep[lab], 255, 0).astype(np.uint8)
    img = Image.fromarray(np.dstack([np.asarray(cell), alpha]).astype(np.uint8), 'RGBA')
    # feather: blur alpha slightly, keep interior solid
    al = img.split()[3].filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
    img.putalpha(al)
    bbox = img.split()[3].point(lambda p: 255 if p > 24 else 0).getbbox()
    return img.crop(bbox) if bbox else img

total = 0
for key, (title, icons) in SETS.items():
    sheet = Image.open(os.path.join(SRC, f'json-sample-{key}.png')).convert('RGB')
    W, H = sheet.size
    os.makedirs(os.path.join(OUT, key), exist_ok=True)
    for i, (name, zh, prims, accent, insp) in enumerate(icons):
        cx, cy = i % 4, i // 4
        ix, iy = int(W/4*0.03), int(H/3*0.03)
        cell = sheet.crop((int(cx*W/4)+ix, int(cy*H/3)+iy, int((cx+1)*W/4)-ix, int((cy+1)*H/3)-iy))
        icon = cutout(cell, {'ai-agent':42,'commerce':55,'design':55}.get(key, 82))
        # pad to square 512
        side = max(icon.size)
        sq = Image.new('RGBA', (side, side), (0, 0, 0, 0))
        sq.alpha_composite(icon, ((side-icon.width)//2, (side-icon.height)//2))
        sq.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, key, name + '.png'))
        total += 1
    print(key, 'done')
print('total cutouts', total)

# verification sheet: cutouts on dark + checker
from PIL import ImageDraw, ImageFont
keys = list(SETS.keys())
tw, th = 150, 150
sheet = Image.new('RGB', (12*tw, 7*(th+36)), (24, 24, 30))
d = ImageDraw.Draw(sheet)
font = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 24)
for r, key in enumerate(keys):
    d.text((8, r*(th+36)+4), key, fill='white', font=font)
    for i, (name, *_ ) in enumerate(SETS[key][1]):
        im = Image.open(os.path.join(OUT, key, name + '.png')).resize((tw-16, th-16))
        sheet.paste(im, (i*tw+8, r*(th+36)+36), im)
sheet.save(os.path.join(SRC, 'json-cutouts-check.png'))
print('check sheet saved')
