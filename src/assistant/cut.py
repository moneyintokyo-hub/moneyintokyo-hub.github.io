# 用法：python3 src/assistant/cut.py  → mia.webp（去背，主頁用）、face.webp、_交付/小助理/Mia_頭像.png
import os
from collections import deque
from PIL import Image, ImageFilter
d = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(d, '../../../小助理')
im = Image.open(d + '/mia_原圖.png').convert('RGB'); W, H = im.size; px = im.load()
bg = px[8, 8]; near = lambda p: sum((a - b) ** 2 for a, b in zip(p, bg)) < 48 ** 2
seen = bytearray(W * H); q = deque()
for x in range(W): q.append((x, 0))
for y in range(H): q.extend(((0, y), (W - 1, y)))
while q:
    x, y = q.popleft()
    if not (0 <= x < W and 0 <= y < H) or seen[y * W + x] or not near(px[x, y]): continue
    seen[y * W + x] = 1; q.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
m = Image.frombytes('L', (W, H), bytes(0 if s else 255 for s in seen))
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
c = im.convert('RGBA'); c.putalpha(m)
c.resize((760, 760), Image.LANCZOS).save(d + '/mia.webp', quality=86)
im.crop((55, 20, 956, 922)).resize((1024, 1024), Image.LANCZOS).save(out + '/Mia_頭像.png')
im.crop((225, 92, 840, 707)).resize((168, 168), Image.LANCZOS).save(d + '/face.webp', quality=90)
