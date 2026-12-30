"""X1 카드 그림(thumb_x1)과 공유용 그림(og_x1)을 픽셀풍으로 그린다. 낮은 해상도로 그린 뒤 2배로 키운다.
캐릭터는 해설 페이지에 들어 있는 adminmrobo/fruitfly-lab-expressions 그림, 글꼴은 Galmuri(OFL, npm galmuri).
사용: python scripts/draw_cover_x1.py <galmuri/dist>"""
import base64, io, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
FT = Path(sys.argv[1]); OUT = Path(__file__).resolve().parent.parent/"docs/images"
font = lambda n, s: ImageFont.truetype(str(FT/n), s)
INK, SUB, GRN = "#1d2433", "#596078", "#0b7a4b"; STEP = ["#c9d6f2", "#b7dfe0", "#bfe6cd", "#f5e0a8", "#f3c3b0"]
def pack(key, hgt, flip=False):
    """해설 페이지에 이미 들어 있는 투명 배경 캐릭터 그림을 쓴다."""
    h = (OUT.parent.parent/"X1_poll_reweighting.html").read_text(encoding="utf-8"); c = [Image.open(io.BytesIO(base64.b64decode(b))).convert("RGBA") for b in re.findall(f'"{key}": ?"data:image/webp;base64,([^"]+)"', h)]
    im = max(c, key=lambda i: i.width); im = im.crop(im.getchannel("A").getbbox()); im = im.resize((round(im.width*hgt/im.height), hgt), Image.LANCZOS)
    im.putalpha(im.getchannel("A").point(lambda v: 255 if v > 150 else 0)); return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
def room(W, H, floor):
    im = Image.new("RGB", (W, H), "#ffffff"); d = ImageDraw.Draw(im)
    for y in range(6, floor, 16):
        for x in range((y//16 % 2)*8+4, W, 16): d.point((x, y), "#e3e6f0")
    d.rectangle((0, floor, W, H), fill="#ece6f7"); d.rectangle((0, floor, W, floor+1), fill="#8d7fb5")
    for y in range(floor+4, H, 4):
        for x in range((y//4 % 2)*4, W, 8): d.point((x, y), "#d3c8ea")
    return im, d
def person(d, x, y, col, loud=False):
    d.rectangle((x+1, y-12, x+5, y-8), fill="#f2cba4", outline=INK); d.rectangle((x, y-7, x+6, y-2), fill=col, outline=INK); d.line((x+1, y-1, x+1, y), INK); d.line((x+5, y-1, x+5, y), INK)
    if loud:
        d.rectangle((x-3, y-28, x+13, y-17), fill="#c93a26", outline=INK); d.polygon(((x+3, y-17), (x+7, y-17), (x+4, y-14)), fill="#c93a26")
        for k in (0, 4, 8): d.rectangle((x+k, y-24, x+k+1, y-20), fill="#fff")
def crowd(d, x0, y, n, rows, loud):
    cs = ["#a9b0c2", "#bcc2d0", "#9aa3b8"]
    for r in range(rows):
        for i in range(n): person(d, x0+i*13+(r % 2)*6, y+r*11, "#c93a26" if (r, i) in loud else cs[(i+r) % 3], (r, i) in loud)
def stairs(d, x, y, w, h, f):
    top = []
    for i in range(5):
        a, t = x+i*w, y-(i+1)*h; d.rectangle((a, t, a+w, y), fill=STEP[i], outline=INK); d.rectangle((a+1, t+1, a+w-1, t+3), fill="#ffffff")
        d.text((a+w//2+1, t+5), str(i+1), INK, f, anchor="ma"); top.append((a+w//2, t))
    return top
def ballot(d, x, y, s):
    d.rectangle((x-s, y-s*3//2, x+s, y), fill="#fbfaf4", outline=INK); d.rectangle((x-s-2, y-s*3//2-3, x+s+2, y-s*3//2), fill="#7440d0", outline=INK)
    d.rectangle((x-s//2, y-s*3//2-11, x+s//2, y-s*3//2-2), fill="#fff", outline=INK); d.line((x-s//4, y-s*3//2-7, x, y-s*3//2-5), GRN); d.line((x, y-s*3//2-5, x+s//3, y-s*3//2-9), GRN)
    d.rectangle((x-s//2, y-s, x+s//2, y-s//2+1), fill=GRN)
def save(im, n): im.resize((im.width*2, im.height*2), Image.NEAREST).quantize(128, dither=0).save(OUT/n, optimize=True); print(n, (OUT/n).stat().st_size//1024, "KB")
def text(im, d, items):
    d.fontmode = "1"
    for x, y, s, f, c in items: d.text((x, y), s, c, f)
F9, F11, B = "Galmuri9.ttf", "Galmuri11.ttf", "Galmuri11-Bold.ttf"
# 카드 600×400
im, d = room(300, 200, 168); d.fontmode = "1"
text(im, d, [(16, 13, "AI 연구실 해설 대시보드 · X1", font(F9, 10), GRN), (15, 29, "목소리 큰 응답자,", font(B, 24), INK), (15, 58, "조용한 유권자", font(B, 24), INK), (16, 90, "여론조사 보정의 다섯 단계", font(F11, 12), SUB)])
t = stairs(d, 164, 172, 25, 13, font(F9, 10)); ballot(d, t[4][0], t[4][1], 9); crowd(d, 12, 166, 6, 3, {(0, 1), (0, 4)})
s = pack("fly_e08", 56); im.paste(s, (98, 128), s); save(im, "thumb_x1.png")
# 공유용 1200×630
im, d = room(600, 315, 262); d.fontmode = "1"
text(im, d, [(34, 28, "AI 연구실 해설 대시보드 · X1", font(F11, 12), GRN), (32, 50, "목소리 큰 응답자,", font(B, 36), INK), (32, 94, "조용한 유권자", font(B, 36), INK), (34, 143, "여론조사 보정의 다섯 단계", font(F11, 24), SUB)])
t = stairs(d, 350, 270, 42, 22, font(F11, 12)); ballot(d, t[4][0], t[4][1], 14); crowd(d, 26, 270, 10, 3, {(0, 1), (0, 5), (0, 8)})
for k, hh, x, y in (("fly_e08", 96, 176, 296), ("robo_e16", 92, 268, 300)):
    s = pack(k, hh); im.paste(s, (x, y-hh), s)
save(im, "og_x1.png")
