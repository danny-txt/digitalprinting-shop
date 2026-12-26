#!/usr/bin/env python3
"""Generate free printable PDFs (US Letter, 300dpi) + previews + Pinterest pins."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 2550, 3300
M = 180  # margin
OUT = os.path.expanduser("~/workspace/digitalprinting-site/printables")
os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"
FR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
INK = (27, 34, 48); MUT = (110, 120, 138); LINE = (214, 220, 230)
NAVY = (16, 24, 48)

def f(path, size): return ImageFont.truetype(path, size)

def page(accent):
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    # CMYK top strip
    cols = [(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
    for i,c in enumerate(cols):
        d.rectangle([i*W//4, 0, (i+1)*W//4, 26], fill=c)
    return im, d

def header(d, title, sub, accent):
    d.text((M, 130), title, font=f(FB, 118), fill=INK)
    d.text((M, 285), sub, font=f(FR, 52), fill=MUT)
    d.rounded_rectangle([M, 385, M+260, 405], 10, fill=accent)

def footer(d):
    d.text((M, H-130), "digitalprinting.shop", font=f(FS, 44), fill=MUT)
    t = "Free for personal use"
    tw = d.textlength(t, font=f(FR, 44))
    d.text((W-M-tw, H-130), t, font=f(FR, 44), fill=MUT)

def card(d, box, fill=(248,250,252)):
    d.rounded_rectangle(box, 36, fill=fill, outline=LINE, width=3)

def label(d, x, y, text, accent):
    d.text((x, y), text.upper(), font=f(FB, 46), fill=accent)

def lines(d, x, y, w, n, gap=118):
    for i in range(n):
        yy = y + i*gap
        d.line([x, yy, x+w, yy], fill=LINE, width=3)

def checks(d, x, y, n, w, gap=132, accent=(0,169,224)):
    for i in range(n):
        yy = y + i*gap
        d.rounded_rectangle([x, yy-58, x+62, yy+4], 14, outline=accent, width=5)
        d.line([x+105, yy, x+w, yy], fill=LINE, width=3)

def save(im, slug):
    im.save(f"{OUT}/{slug}.pdf", "PDF", resolution=300.0)
    prev = im.resize((850, 1100))
    prev.save(f"{OUT}/{slug}-preview.png")
    print("made", slug)

# ---------- 1. Focus Day Planner (ADHD-friendly) ----------
def p1():
    acc = (0, 150, 199)
    im, d = page(acc)
    header(d, "Focus Day Planner", "One page. Three priorities. Zero overwhelm.", acc)
    d.text((M, 470), "Date:", font=f(FS, 52), fill=INK)
    d.line([M+170, 540, M+760, 540], fill=LINE, width=3)
    d.text((W-M-620, 470), "Energy today:", font=f(FS, 52), fill=INK)
    for i in range(5):
        cx = W-M-620+400+i*82
        d.ellipse([cx, 478, cx+58, 536], outline=acc, width=5)
    card(d, [M, 640, W-M, 1290], (240, 249, 253))
    label(d, M+60, 700, "Top 3 priorities", acc)
    for i in range(3):
        yy = 900 + i*150
        d.ellipse([M+60, yy-78, M+150, yy+12], fill=acc)
        d.text((M+92, yy-66), str(i+1), font=f(FB, 56), fill=(255,255,255))
        d.line([M+200, yy, W-M-60, yy], fill=(180,205,220), width=4)
    # two columns
    colw = (W - 2*M - 60)//2
    card(d, [M, 1370, M+colw, 2450])
    label(d, M+55, 1430, "Quick wins (5 min)", acc)
    checks(d, M+55, 1660, 6, colw-110, 132, acc)
    x2 = M+colw+60
    card(d, [x2, 1370, W-M, 2450])
    label(d, x2+55, 1430, "Brain dump", acc)
    lines(d, x2+55, 1640, colw-110, 7, 118)
    card(d, [M, 2530, W-M, 3060], (255, 251, 235))
    label(d, M+60, 2590, "One kind thing for future me", (214, 150, 0))
    lines(d, M+60, 2780, W-2*M-120, 2, 130)
    footer(d); save(im, "focus-day-planner")

# ---------- 2. Sinking Funds Tracker ----------
def p2():
    acc = (16, 150, 105)
    im, d = page(acc)
    header(d, "Sinking Funds Tracker", "Save a little each payday for the big things.", acc)
    funds = ["Emergency fund", "Car repairs", "Holidays & gifts", "Home repairs", "Vacation", "Annual bills"]
    y = 560
    for name in funds:
        card(d, [M, y, W-M, y+360])
        d.text((M+60, y+45), name, font=f(FB, 64), fill=INK)
        d.text((W-M-760, y+55), "Goal $", font=f(FR, 50), fill=MUT)
        d.line([W-M-520, y+125, W-M-60, y+125], fill=LINE, width=3)
        # progress segments
        seg = 20; sw = (W-2*M-120-(seg-1)*14)//seg
        for i in range(seg):
            x = M+60+i*(sw+14)
            d.rounded_rectangle([x, y+190, x+sw, y+300], 18, outline=acc, width=4)
        y += 425
    footer(d); save(im, "sinking-funds-tracker")

# ---------- 3. Weekly Meal Planner ----------
def p3():
    acc = (230, 0, 126)
    im, d = page(acc)
    header(d, "Weekly Meal Planner", "Plan dinners once. Shop once. Stress less.", acc)
    days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    y = 540
    for day in days:
        card(d, [M, y, M+1420, y+300])
        d.text((M+55, y+40), day, font=f(FB, 60), fill=acc)
        lines(d, M+55, y+215, 1310, 1)
        y += 345
    x = M+1480
    card(d, [x, 540, W-M, 540+7*345-45], (253, 242, 248))
    label(d, x+50, 600, "Grocery list", acc)
    checks(d, x+50, 800, 15, W-M-x-100, 140, acc)
    footer(d); save(im, "weekly-meal-planner")

# ---------- 4. 30-Day Habit Tracker ----------
def p4():
    acc = (124, 92, 220)
    im, d = page(acc)
    header(d, "30-Day Habit Tracker", "Small steps daily beat big plans someday.", acc)
    d.text((M, 480), "My habit:", font=f(FS, 56), fill=INK)
    d.line([M+330, 555, W-M, 555], fill=LINE, width=3)
    d.text((M, 620), "Why it matters:", font=f(FS, 56), fill=INK)
    d.line([M+470, 695, W-M, 695], fill=LINE, width=3)
    cols, rows = 5, 6
    gx, gy = M, 830
    cw = (W-2*M-(cols-1)*40)//cols; ch = 300
    n = 1
    for r in range(rows):
        for c in range(cols):
            x = gx + c*(cw+40); y = gy + r*(ch+40)
            card(d, [x, y, x+cw, y+ch], (247, 245, 255))
            d.text((x+38, y+30), str(n), font=f(FB, 62), fill=acc)
            d.ellipse([x+cw//2-62, y+ch-165, x+cw//2+62, y+ch-41], outline=acc, width=6)
            n += 1
    y = gy + rows*(ch+40) + 30
    card(d, [M, y, W-M, y+230], (255,251,235))
    label(d, M+55, y+45, "My reward at day 30", (214,150,0))
    lines(d, M+55, y+185, W-2*M-110, 1)
    footer(d); save(im, "30-day-habit-tracker")

# ---------- 5. Kids Reward Chart ----------
def p5():
    acc = (240, 140, 0)
    im, d = page(acc)
    header(d, "My Reward Chart", "Great job! Color a star every time you do it.", acc)
    d.text((M, 480), "Name:", font=f(FS, 56), fill=INK)
    d.line([M+220, 555, M+980, 555], fill=LINE, width=3)
    d.text((M+1080, 480), "Goal:", font=f(FS, 56), fill=INK)
    d.line([M+1280, 555, W-M, 555], fill=LINE, width=3)
    rows = ["Brush teeth", "Make my bed", "Read 15 minutes", "Tidy my toys", "Be kind", "Homework done"]
    days = ["M","T","W","T","F","S","S"]
    x0, y0 = M+640, 720
    cw = (W-M-x0)//7
    for i, day in enumerate(days):
        d.text((x0+i*cw+cw//2-22, y0), day, font=f(FB, 58), fill=acc)
    y = y0+150
    for row in rows:
        card(d, [M, y, W-M, y+320])
        d.text((M+55, y+115), row, font=f(FB, 58), fill=INK)
        for i in range(7):
            cx = x0+i*cw+cw//2; cy = y+160
            star(d, cx, cy, 78, acc)
        y += 375
    footer(d); save(im, "kids-reward-chart")

def star(d, cx, cy, r, acc):
    import math
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r*0.45
        a = -math.pi/2 + i*math.pi/5
        pts.append((cx+rad*math.cos(a), cy+rad*math.sin(a)))
    d.polygon(pts, outline=acc, width=6)

# ---------- 6. Small Business Order Tracker ----------
def p6():
    acc = (16, 24, 48)
    im, d = page(acc)
    header(d, "Order Tracker", "For small shops, crafters and market sellers.", (0,150,199))
    cols = [("Date", 300), ("Customer", 560), ("Item", 640), ("Qty", 170), ("Total", 260), ("Paid", 160)]
    x = M; y = 560
    d.rounded_rectangle([M, y, W-M, y+120], 24, fill=NAVY)
    for name, w in cols:
        d.text((x+35, y+32), name, font=f(FB, 50), fill=(255,255,255))
        x += w
    y += 120
    for r in range(16):
        y2 = y + 128
        if r % 2 == 0:
            d.rectangle([M, y, W-M, y2], fill=(248,250,252))
        d.line([M, y2, W-M, y2], fill=LINE, width=3)
        x = M
        for name, w in cols[:-1]:
            x += w
            d.line([x, y, x, y2], fill=LINE, width=3)
        d.rounded_rectangle([W-M-115, y+34, W-M-45, y+104], 12, outline=(0,150,199), width=5)
        y = y2
    y += 70
    d.text((M, y), "Week total: $", font=f(FB, 60), fill=INK)
    d.line([M+480, y+82, M+1000, y+82], fill=LINE, width=3)
    d.text((M+1120, y), "Best seller:", font=f(FB, 60), fill=INK)
    d.line([M+1580, y+82, W-M, y+82], fill=LINE, width=3)
    footer(d); save(im, "small-business-order-tracker")

for fn in (p1, p2, p3, p4, p5, p6):
    fn()
print("done")
