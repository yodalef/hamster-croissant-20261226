import os, math
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (255, 243, 222))
d = ImageDraw.Draw(img, "RGBA")

# cozy kitchen wall + window with morning light
for y in range(640):
    t = y / 640
    d.line([(0, y), (W, y)], fill=(255 - int(18*t), 240 - int(26*t), 214 - int(30*t)))
d.rounded_rectangle([660, 70, 950, 400], 24, fill=(196, 228, 246), outline=(150, 105, 70), width=14)
d.line([(805, 70), (805, 400)], fill=(150, 105, 70), width=10)
d.line([(660, 235), (950, 235)], fill=(150, 105, 70), width=10)
d.ellipse([720, 110, 800, 190], fill=(255, 214, 90))  # sun
d.ellipse([835, 300, 930, 345], fill=(255, 255, 255, 200))
d.ellipse([690, 320, 775, 360], fill=(255, 255, 255, 180))
# hanging utensils / shelf jars (background, kept light)
d.rounded_rectangle([60, 300, 330, 322], 8, fill=(170, 120, 80))
for x, c in [(90, (214, 120, 110)), (165, (140, 180, 140)), (240, (240, 200, 120))]:
    d.rounded_rectangle([x, 215, x+55, 300], 12, fill=c, outline=(120, 85, 60), width=4)
    d.rounded_rectangle([x+8, 198, x+47, 218], 6, fill=(120, 85, 60))
# bunting
for i in range(6):
    x = 60 + i*95
    d.polygon([(x, 60), (x+70, 60), (x+35, 125)], fill=[(235,130,130),(245,190,110),(150,200,160),(140,180,225),(200,160,220),(235,150,170)][i])

# counter
d.rectangle([0, 640, W, H], fill=(186, 138, 96))
d.rectangle([0, 640, W, 668], fill=(214, 170, 122))
for x in range(0, W, 128):
    d.line([(x, 700), (x+90, 1024)], fill=(168, 120, 82), width=4)
# checked cloth under the action
for i in range(8):
    for j in range(2):
        if (i+j) % 2 == 0:
            d.rectangle([90+i*105, 800+j*70, 90+(i+1)*105, 800+(j+1)*70], fill=(250, 225, 215, 160))

# drag trail: crumbs + scrape marks behind croissant
for i, (cx, cy, r) in enumerate([(880, 850, 9), (905, 880, 7), (855, 905, 6), (930, 830, 6), (845, 825, 5)]):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(196, 130, 62))
d.arc([700, 760, 1010, 960], 15, 80, fill=(150, 105, 70), width=5)

# GIANT croissant (right side), crescent of overlapping golden segments
def segment(cx, cy, rx, ry, ang, base, dark):
    pts = []
    for a in range(0, 360, 6):
        rad = math.radians(a)
        x, y = rx*math.cos(rad), ry*math.sin(rad)
        ca, sa = math.cos(ang), math.sin(ang)
        pts.append((cx + x*ca - y*sa, cy + x*sa + y*ca))
    d.polygon(pts, fill=base, outline=dark, width=5)
    # flaky ridges
    for f in (-0.45, 0.0, 0.45):
        pts2 = []
        for a in range(200, 345, 8):
            rad = math.radians(a)
            x, y = rx*0.82*math.cos(rad), ry*0.82*math.sin(rad) + f*ry*0.5
            ca, sa = math.cos(ang), math.sin(ang)
            pts2.append((cx + x*ca - y*sa, cy + x*sa + y*ca))
        d.line(pts2, fill=dark, width=4)

GOLD, DARK = (232, 164, 76), (170, 104, 44)
segment(905, 560, 95, 62, -0.85, GOLD, DARK)   # top tip
segment(820, 625, 130, 88, -0.45, (238, 176, 84), DARK)
segment(705, 690, 150, 105, -0.12, (244, 188, 94), DARK)  # fat middle
segment(600, 755, 125, 85, 0.28, (238, 176, 84), DARK)
segment(525, 810, 88, 58, 0.65, GOLD, DARK)    # bottom tip hamster grips
# glossy highlights
for (hx, hy, hr) in [(700, 640, 34), (815, 585, 24), (605, 720, 22)]:
    d.ellipse([hx-hr, hy-hr//2, hx+hr, hy+hr//2], fill=(255, 226, 160, 150))

# rope from croissant tip to hamster harness
d.line([(500, 800), (415, 790)], fill=(150, 60, 60), width=9)
d.line([(500, 800), (415, 790)], fill=(190, 90, 90), width=4)

# TINY hamster (left), leaning hard into the pull, feet braced
hx, hy = 330, 790
# tail + back leg braced
d.ellipse([hx-95, hy+52, hx-55, hy+82], fill=(245, 205, 180), outline=(170, 120, 90), width=4)
d.line([(hx-40, hy+70), (hx-95, hy+118)], fill=(238, 190, 150), width=26)
d.ellipse([hx-125, hy+104, hx-70, hy+130], fill=(245, 205, 180), outline=(170, 120, 90), width=4)
d.line([(hx+15, hy+78), (hx-5, hy+122)], fill=(238, 190, 150), width=26)
d.ellipse([hx-38, hy+108, hx+18, hy+134], fill=(245, 205, 180), outline=(170, 120, 90), width=4)
# body leaning left (rotated ellipse)
pts = []
for a in range(0, 360, 5):
    rad = math.radians(a)
    x, y = 95*math.cos(rad), 78*math.sin(rad)
    ang = -0.38
    pts.append((hx + x*math.cos(ang) - y*math.sin(ang), hy + x*math.sin(ang) + y*math.cos(ang)))
d.polygon(pts, fill=(246, 196, 140), outline=(170, 120, 90), width=5)
d.ellipse([hx-62, hy-8, hx+52, hy+82], fill=(255, 238, 218))  # belly
# harness strap
d.line([(hx-55, hy-38), (hx+38, hy+52)], fill=(150, 60, 60), width=14)
# arms gripping rope
d.line([(hx+45, hy+18), (hx+92, hy+2)], fill=(238, 190, 150), width=22)
d.ellipse([hx+78, hy-14, hx+108, hy+14], fill=(245, 205, 180), outline=(170, 120, 90), width=4)
# head: determined, cheeks puffed, eyes squeezed shut
d.ellipse([hx-118, hy-118, hx+8, hy+2], fill=(246, 196, 140), outline=(170, 120, 90), width=5)
d.ellipse([hx-108, hy-128, hx-66, hy-92], fill=(246, 196, 140), outline=(170, 120, 90), width=5)  # ear
d.ellipse([hx-98, hy-118, hx-76, hy-100], fill=(245, 170, 170))
d.ellipse([hx-52, hy-140, hx-12, hy-104], fill=(246, 196, 140), outline=(170, 120, 90), width=5)
d.ellipse([hx-42, hy-130, hx-20, hy-112], fill=(245, 170, 170))
d.ellipse([hx-96, hy-52, hx-30, hy+2], fill=(255, 238, 218))  # muzzle/cheek pouch
d.ellipse([hx-16, hy-52, hx+16, hy-16], fill=(252, 214, 170))  # other cheek
# squeezed-shut eye (>< effort) + brow
d.line([(hx-72, hy-78), (hx-50, hy-66)], fill=(70, 45, 35), width=7)
d.line([(hx-72, hy-54), (hx-50, hy-66)], fill=(70, 45, 35), width=7)
d.line([(hx-84, hy-96), (hx-44, hy-86)], fill=(120, 80, 55), width=8)
# gritted teeth mouth
d.rounded_rectangle([hx-58, hy-34, hx-24, hy-12], 6, fill=(255, 255, 255), outline=(120, 80, 55), width=4)
d.line([(hx-41, hy-34), (hx-41, hy-12)], fill=(120, 80, 55), width=3)
d.ellipse([hx-30, hy-58, hx-14, hy-44], fill=(235, 130, 140))  # nose
for dy in (-6, 4, 14):  # whiskers swept back by effort
    d.line([(hx-18, hy-48+dy), (hx+38, hy-58+dy)], fill=(150, 120, 100), width=3)
# sweat drops flying
for (sx, sy, s) in [(hx-140, hy-95, 15), (hx-165, hy-55, 12), (hx-120, hy-150, 11)]:
    d.polygon([(sx, sy-s), (sx-s*0.7, sy+s*0.6), (sx+s*0.7, sy+s*0.6)], fill=(120, 190, 240))
    d.ellipse([sx-s*0.7, sy, sx+s*0.7, sy+s], fill=(120, 190, 240))
# tipped jam jar the croissant escaped from + tiny paw prints along the drag path
d.rounded_rectangle([905, 880, 985, 950], 14, fill=(200, 70, 90), outline=(140, 50, 70), width=5)
d.ellipse([880, 892, 918, 938], fill=(235, 150, 160), outline=(140, 50, 70), width=4)
d.ellipse([845, 915, 905, 945], fill=(215, 85, 105, 200))
for i in range(4):
    px, py = 470 - i*55, 915 + (i % 2)*22
    d.ellipse([px-9, py-6, px+9, py+6], fill=(170, 120, 82, 170))
    for toe in (-8, 0, 8):
        d.ellipse([px+toe-3, py-14, px+toe+3, py-7], fill=(170, 120, 82, 170))
# effort motion lines at feet
for i in range(3):
    d.line([(hx-150-i*8, hy+105+i*14), (hx-105-i*8, hy+105+i*14)], fill=(170, 120, 82), width=5)

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
img.save(os.path.join(out, "entry.png"))
print("wrote entry.png", img.size)
