#!/usr/bin/env python3
"""2027 printable calendars, 3 styles x 13 pages (cover + 12 months). US Letter 300dpi.
No site watermark in PDF. Dates verified with Python calendar module."""
from PIL import Image, ImageDraw, ImageFont
import calendar, os, math

W, H = 2550, 3300
M = 170
OUT = os.path.expanduser("~/workspace/digitalprinting-site/printables")
FB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"
FR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SERB = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERR = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
def f(p, s): return ImageFont.truetype(p, s)
def center(d, cx, y, text, font, fill):
    d.text((cx - d.textlength(text, font=font)/2, y), text, font=font, fill=fill)

MONTHS = [calendar.month_name[m] for m in range(1, 13)]
# US holidays 2027 (month, day): label — weekdays asserted below
HOLIDAYS = {
 (1,1):"New Year's Day", (1,18):"MLK Day", (2,14):"Valentine's Day",
 (2,15):"Presidents' Day", (3,17):"St. Patrick's Day", (3,28):"Easter",
 (5,9):"Mother's Day", (5,31):"Memorial Day", (6,20):"Father's Day",
 (7,4):"Independence Day", (9,6):"Labor Day", (10,31):"Halloween",
 (11,11):"Veterans Day", (11,25):"Thanksgiving", (12,25):"Christmas",
}
# sanity: known weekdays 2027
assert calendar.weekday(2027,1,1) == 4   # Friday
assert calendar.weekday(2027,11,25) == 3  # Thanksgiving Thursday
assert calendar.weekday(2027,12,25) == 5  # Christmas Saturday
assert calendar.weekday(2027,7,4) == 6    # Independence Sunday
DAYS = ["SUN","MON","TUE","WED","THU","FRI","SAT"]

ACCENTS = [(0,150,199),(230,0,126),(16,150,105),(240,140,0),(124,92,220),(220,60,80),
           (0,169,224),(230,0,126),(240,140,0),(180,90,40),(124,92,220),(16,120,90)]
PASTELS = [(219,240,250),(252,224,238),(220,245,232),(253,238,214),(235,228,252),(252,226,228),
           (219,240,250),(252,224,238),(253,238,214),(250,232,218),(235,228,252),(220,242,234)]

def grid_cells(month):
    first, ndays = calendar.monthrange(2027, month)  # Monday=0
    start = (first + 1) % 7  # Sunday start column
    cells = []
    for day in range(1, ndays+1):
        idx = start + day - 1
        cells.append((day, idx % 7, idx // 7))
    rows = (start + ndays + 6)//7
    return cells, rows

def footer(d, color=(150,158,172)):
    t = "Free for personal use"
    d.text((W-M-d.textlength(t, font=f(FR,40)), H-115), t, font=f(FR,40), fill=color)

def notes(d, y, ink, line, accent, font=FB):
    d.text((M, y), "NOTES", font=f(font,44), fill=accent)
    for i in range(3):
        yy = y + 120 + i*105
        d.line([M, yy, W-M, yy], fill=line, width=3)

# ---------- Style A: Minimal Modern ----------
def style_a(month):
    acc = ACCENTS[month-1]; ink=(27,34,48); mut=(120,130,148); line=(222,228,238)
    im = Image.new("RGB",(W,H),(255,255,255)); d = ImageDraw.Draw(im)
    d.rectangle([0,0,W,26], fill=acc)
    d.text((M,150), MONTHS[month-1].upper(), font=f(FB,190), fill=ink)
    d.text((M,375), "2027", font=f(FR,84), fill=acc)
    d.rounded_rectangle([M,510,M+300,532],10,fill=acc)
    cw = (W-2*M)/7; gy = 620
    for i,dn in enumerate(DAYS):
        center(d, M+cw*i+cw/2, gy, dn, f(FB,46), acc if i in (0,6) else mut)
    cells, rows = grid_cells(month); ch = 315; gy += 110
    for r in range(rows):
        d.line([M, gy+r*ch, W-M, gy+r*ch], fill=line, width=3)
    d.line([M, gy+rows*ch, W-M, gy+rows*ch], fill=line, width=3)
    for day,col,row in cells:
        x = M+cw*col; y = gy+row*ch
        hol = HOLIDAYS.get((month,day))
        if hol:
            d.ellipse([x+28,y+26,x+118,y+116], fill=acc)
            center(d, x+73, y+38, str(day), f(FB,56), (255,255,255))
            # wrap holiday label
            words = hol.split(); l1=""
            for w_ in words:
                if d.textlength(l1+" "+w_, font=f(FS,34)) < cw-36: l1=(l1+" "+w_).strip()
                else:
                    d.text((x+30,y+140), l1, font=f(FS,34), fill=acc); l1=w_
            d.text((x+30,y+140 if len(words)<3 else y+185), l1, font=f(FS,34), fill=acc)
        else:
            d.text((x+32,y+30), str(day), font=f(FB,58), fill=acc if col in (0,6) else ink)
    notes(d, gy+rows*ch+70, ink, line, acc)
    footer(d); return im

# ---------- Style B: Colorful Playful ----------
def style_b(month):
    acc = ACCENTS[month-1]; past = PASTELS[month-1]; ink=(35,40,60)
    im = Image.new("RGB",(W,H),(255,253,248)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([-80,-80,W+80,560],90,fill=acc)
    for i in range(14):  # confetti dots
        x = 140+i*175; y = 70+(i%3)*55
        d.ellipse([x,y,x+34,y+34], fill=(255,255,255))
    center(d, W/2, 165, MONTHS[month-1], f(FB,205), (255,255,255))
    center(d, W/2, 450, "2 0 2 7", f(FB,68), (255,255,255))
    cw = (W-2*M)/7; gy = 640
    for i,dn in enumerate(DAYS):
        d.rounded_rectangle([M+cw*i+10,gy,M+cw*(i+1)-10,gy+92],40,fill=past)
        center(d, M+cw*i+cw/2, gy+18, dn, f(FB,48), acc)
    cells, rows = grid_cells(month); ch = 300; gy += 135
    for day,col,row in cells:
        x = M+cw*col; y = gy+row*ch
        hol = HOLIDAYS.get((month,day))
        d.rounded_rectangle([x+10,y+10,x+cw-10,y+ch-14],42,
                            fill=acc if hol else (past if (day+row)%2==0 else (255,255,255)),
                            outline=(238,232,220), width=3)
        d.text((x+38,y+32), str(day), font=f(FB,66), fill=(255,255,255) if hol else ink)
        if hol:
            words=hol.split(); lines=[]; cur=""
            for w_ in words:
                if d.textlength(cur+" "+w_, font=f(FB,33)) < cw-50: cur=(cur+" "+w_).strip()
                else: lines.append(cur); cur=w_
            lines.append(cur)
            for i,ln in enumerate(lines[:3]):
                d.text((x+34,y+130+i*46), ln, font=f(FB,33), fill=(255,255,255))
    notes(d, gy+rows*ch+55, ink, (238,232,220), acc)
    footer(d); return im

# ---------- Style C: Botanical Elegant ----------
def sprig(d, x, y, scale, color, flip=1):
    # stem + pointed leaves
    pts = [(x + flip*math.sin(t/9)*28*scale, y + t*16*scale) for t in range(16)]
    d.line(pts, fill=color, width=max(3,int(6*scale)))
    for i in range(2,16,2):
        px,py = pts[i]
        for s in (-1,1):
            ang = math.radians(-38) if s>0 else math.radians(180+38)
            if flip<0: ang = math.pi-ang
            L = 120*scale; Wd = 34*scale
            tip = (px+math.cos(ang)*L, py+math.sin(ang)*L)
            mid = (px+math.cos(ang)*L*0.5, py+math.sin(ang)*L*0.5)
            perp = ang+math.pi/2
            p1 = (mid[0]+math.cos(perp)*Wd, mid[1]+math.sin(perp)*Wd)
            p2 = (mid[0]-math.cos(perp)*Wd, mid[1]-math.sin(perp)*Wd)
            d.polygon([(px,py),p1,tip,p2], fill=color)

def style_c(month):
    sage=(96,124,96); terra=(188,110,74); ink=(62,58,48); line=(216,208,188)
    acc = terra if month%2 else sage
    im = Image.new("RGB",(W,H),(250,247,240)); d = ImageDraw.Draw(im)
    d.rectangle([70,70,W-70,H-70], outline=line, width=4)
    sprig(d, 230, 150, 1.0, sage, 1); sprig(d, W-230, 150, 1.0, sage, -1)
    center(d, W/2, 170, MONTHS[month-1], f(SERB,205), ink)
    center(d, W/2, 430, "· 2027 ·", f(SERR,76), acc)
    cw = (W-2*M-60)/7; x0 = M+30; gy = 640
    for i,dn in enumerate(DAYS):
        center(d, x0+cw*i+cw/2, gy, dn.title(), f(SERB,50), acc if i in (0,6) else (140,132,112))
    cells, rows = grid_cells(month); ch = 305; gy += 115
    for r in range(rows+1):
        d.line([x0, gy+r*ch, x0+cw*7, gy+r*ch], fill=line, width=3)
    for c in range(8):
        d.line([x0+c*cw, gy, x0+c*cw, gy+rows*ch], fill=line, width=3)
    for day,col,row in cells:
        x = x0+cw*col; y = gy+row*ch
        hol = HOLIDAYS.get((month,day))
        center(d, x+cw/2, y+34, str(day), f(SERB,64), acc if (hol or col in (0,6)) else ink)
        if hol:
            d.ellipse([x+cw/2-13,y+128,x+cw/2+13,y+154], fill=terra)
            words=hol.split(); lines=[]; cur=""
            for w_ in words:
                if d.textlength(cur+" "+w_, font=f(SERR,32)) < cw-30: cur=(cur+" "+w_).strip()
                else: lines.append(cur); cur=w_
            lines.append(cur)
            for i,ln in enumerate(lines[:2]):
                center(d, x+cw/2, y+170+i*44, ln, f(SERR,32), terra)
    d.text((x0, gy+rows*ch+65), "Notes", font=f(SERB,52), fill=acc)
    for i in range(3):
        yy = gy+rows*ch+185+i*100
        d.line([x0, yy, x0+cw*7, yy], fill=line, width=3)
    footer(d, (160,150,130)); return im

# ---------- Covers ----------
def mini_year(d, x0, y0, cw, ch, ink, acc, font=FB):
    for m in range(1,13):
        cx = x0 + ((m-1)%4)*cw; cy = y0 + ((m-1)//4)*ch
        d.text((cx,cy), MONTHS[m-1][:3].upper(), font=f(font,40), fill=acc)
        cells,_ = grid_cells(m)
        for day,col,row in cells:
            d.text((cx+col*52, cy+70+row*46), str(day), font=f(FR,30),
                   fill=acc if (m,day) in HOLIDAYS else ink)

def cover_a():
    ink=(27,34,48); acc=(0,150,199)
    im=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    cols=[(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
    for i,c in enumerate(cols): d.rectangle([i*W//4,0,(i+1)*W//4,26],fill=c)
    d.text((M,300),"2027",font=f(FB,560),fill=ink)
    d.text((M,920),"CALENDAR",font=f(FB,215),fill=acc)
    d.text((M,1180),"Minimal modern · US holidays marked · Notes on every month",font=f(FR,54),fill=(120,130,148))
    mini_year(d, M, 1420, 560, 470, ink, acc)
    d.text((M,H-260),"Print at home · US Letter PDF · 13 pages",font=f(FS,52),fill=ink)
    footer(d); return im

def cover_b():
    im=Image.new("RGB",(W,H),(255,253,248)); d=ImageDraw.Draw(im)
    for i,c in enumerate(ACCENTS[:6]):
        d.rounded_rectangle([-60, i*210-60, W+60, i*210+150], 80, fill=c)
    center(d,W/2,1330,"2027",f(FB,520),(35,40,60))
    center(d,W/2,1920,"Colorful Calendar",f(FB,185),(230,0,126))
    center(d,W/2,2160,"Bright months, big boxes, room to write",f(FR,58),(120,120,135))
    mini_year(d, M+60, 2320, 540, 300, (90,95,110), (230,0,126))
    footer(d); return im

def cover_c():
    sage=(96,124,96); terra=(188,110,74); ink=(62,58,48)
    im=Image.new("RGB",(W,H),(250,247,240)); d=ImageDraw.Draw(im)
    d.rectangle([70,70,W-70,H-70],outline=(216,208,188),width=4)
    sprig(d,300,220,1.6,sage,1); sprig(d,W-300,220,1.6,sage,-1)
    center(d,W/2,620,"2027",f(SERB,520),ink)
    center(d,W/2,1220,"Botanical Calendar",f(SERB,170),terra)
    center(d,W/2,1450,"A calm year, month by month",f(SERR,62),(140,132,112))
    mini_year(d, M+60, 1700, 540, 400, ink, terra, font=SERB)
    center(d,W/2,H-320,"Print at home · US Letter PDF · 13 pages",f(SERR,52),ink)
    footer(d,(160,150,130)); return im

STYLES = [
 ("2027-calendar-minimal", cover_a, style_a, "2027 Calendar — Minimal Modern"),
 ("2027-calendar-colorful", cover_b, style_b, "2027 Calendar — Colorful"),
 ("2027-calendar-botanical", cover_c, style_c, "2027 Calendar — Botanical"),
]

def make_pin(cover, slug, title):
    pin = Image.new("RGB",(1000,1500),(11,14,19)); d=ImageDraw.Draw(pin)
    cov = cover.resize((760, int(760*H/W)))
    pin.paste(cov,(120,150))
    center(d,500,58,"FREE PRINTABLE",f(FB,54),(127,212,245))
    d.rounded_rectangle([270,1190,730,1280],45,fill=(230,0,126))
    center(d,500,1208,"13 PAGES · FREE",f(FB,50),(255,255,255))
    for i,ln in enumerate(title.split(" — ")):
        center(d,500,1310+i*66,ln,f(FB,52),(244,246,248))
    pin.save(f"{OUT}/{slug}-pin.png")

for slug, cover_fn, month_fn, title in STYLES:
    cover = cover_fn()
    pages = [cover] + [month_fn(m) for m in range(1,13)]
    pages[0].save(f"{OUT}/{slug}.pdf","PDF",resolution=300.0,save_all=True,append_images=pages[1:])
    cover.resize((850,1100)).save(f"{OUT}/{slug}-preview.png")
    make_pin(cover, slug, title)
    print("made", slug, len(pages), "pages")
print("dates verified: Jan 1 2027 = Friday, Thanksgiving Nov 25, Christmas Sat")
