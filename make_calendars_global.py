#!/usr/bin/env python3
"""2027 GLOBAL printable calendars, 2 styles x 13 pages (cover + 12 months).
Monday-start weeks (global standard), NO holidays or observances at all —
clean dates only. US Letter 300dpi. No site watermark in PDF.
Dates verified with Python calendar module."""
from PIL import Image, ImageDraw, ImageFont
import calendar, os, math, datetime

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
DAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]  # Monday start
assert calendar.weekday(2027, 1, 1) == 4    # Jan 1 2027 = Friday
assert calendar.weekday(2027, 12, 31) == 4  # Dec 31 2027 = Friday
assert not calendar.isleap(2027)

ACCENTS = [(0,150,199),(230,0,126),(16,150,105),(240,140,0),(124,92,220),(220,60,80),
           (0,169,224),(230,0,126),(240,140,0),(180,90,40),(124,92,220),(16,120,90)]

def grid_cells(month):
    """Monday-start grid: (day, col 0=Mon..6=Sun, row), plus row count."""
    first, ndays = calendar.monthrange(2027, month)  # Monday=0 already
    cells = []
    for day in range(1, ndays+1):
        idx = first + day - 1
        cells.append((day, idx % 7, idx // 7))
    rows = (first + ndays + 6)//7
    return cells, rows

def week_no(month, row):
    """ISO week number of the Monday starting that grid row."""
    first, _ = calendar.monthrange(2027, month)
    monday = datetime.date(2027, month, 1) - datetime.timedelta(days=first) \
        + datetime.timedelta(weeks=row)
    return monday.isocalendar()[1]

def footer(d, color=(150,158,172)):
    t = "Free for personal use"
    d.text((W-M-d.textlength(t, font=f(FR,40)), H-115), t, font=f(FR,40), fill=color)

def notes(d, y, line, accent, font=FB, label="NOTES"):
    d.text((M, y), label, font=f(font,44), fill=accent)
    for i in range(3):
        yy = y + 120 + i*105
        d.line([M, yy, W-M, yy], fill=line, width=3)

# ---------- Style A: Global Atlas (deep navy, modern) ----------
def atlas_month(month):
    acc = ACCENTS[month-1]; ink=(27,34,48); mut=(120,130,148); line=(222,228,238)
    navy=(13,27,48)
    im = Image.new("RGB",(W,H),(255,255,255)); d = ImageDraw.Draw(im)
    d.rectangle([0,0,W,300], fill=navy)
    d.rectangle([0,300,W,326], fill=acc)
    d.text((M,72), MONTHS[month-1].upper(), font=f(FB,150), fill=(255,255,255))
    t = "2027"
    d.text((W-M-d.textlength(t,font=f(FB,150)),72), t, font=f(FB,150), fill=acc)
    cw = (W-2*M)/7; gy = 430
    for i,dn in enumerate(DAYS):
        center(d, M+cw*i+cw/2, gy, dn, f(FB,48), acc if i>=5 else mut)
    cells, rows = grid_cells(month); ch = 330; gy += 115
    for r in range(rows+1):
        d.line([M, gy+r*ch, W-M, gy+r*ch], fill=line, width=3)
    for c in range(8):
        d.line([M+c*cw, gy, M+c*cw, gy+rows*ch], fill=line, width=3)
    for r in range(rows):  # ISO week number, small, top-left of row
        d.text((M+18, gy+r*ch+16), "W%02d" % week_no(month,r), font=f(FR,34), fill=(185,193,208))
    for day,col,row in cells:
        x = M+cw*col; y = gy+row*ch
        d.text((x+34,y+58), str(day), font=f(FB,64), fill=acc if col>=5 else ink)
    notes(d, gy+rows*ch+60, line, acc)
    footer(d); return im

def dotted_globe(d, cx, cy, R, color):
    for lat in range(-75, 76, 15):
        r = R*math.cos(math.radians(lat)); yy = cy + R*math.sin(math.radians(lat))
        n = max(6, int(r/46))
        for i in range(n+1):
            x = cx - r + 2*r*i/n
            d.ellipse([x-9,yy-9,x+9,yy+9], fill=color)
    for lon in range(-75, 76, 25):
        rx = R*math.sin(math.radians(lon))
        for t in range(0, 181, 6):
            x = cx + rx*math.sin(math.radians(t)); y = cy - R*math.cos(math.radians(t))
            d.ellipse([x-8,y-8,x+8,y+8], fill=color)

def atlas_cover():
    navy=(13,27,48); acc=(0,169,224)
    im = Image.new("RGB",(W,H),navy); d = ImageDraw.Draw(im)
    dotted_globe(d, W//2, 990, 560, (52,110,160))
    center(d, W/2, 250, "2027", f(FB,430), (255,255,255))
    center(d, W/2, 1660, "GLOBAL CALENDAR", f(FB,168), acc)
    center(d, W/2, 1880, "Monday-start weeks · Clean dates, no clutter", f(FR,58), (190,205,225))
    mini_year(d, M, 2030, 560, 300, (210,222,238), acc)
    center(d, W/2, H-270, "Print at home · US Letter PDF · 13 pages", f(FS,52), (255,255,255))
    footer(d, (140,160,185)); return im

# ---------- Style B: Global Terra (warm cream, serif, arches) ----------
def sprig(d, x, y, scale, color, flip=1):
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

def terra_month(month):
    sage=(96,124,96); terra=(188,110,74); ink=(62,58,48); line=(216,208,188)
    acc = terra if month%2 else sage
    im = Image.new("RGB",(W,H),(250,247,240)); d = ImageDraw.Draw(im)
    d.rectangle([70,70,W-70,H-70], outline=line, width=4)
    sprig(d, 230, 150, 1.0, sage, 1); sprig(d, W-230, 150, 1.0, sage, -1)
    center(d, W/2, 170, MONTHS[month-1], f(SERB,205), ink)
    center(d, W/2, 430, "· 2027 ·", f(SERR,76), acc)
    cw = (W-2*M-60)/7; x0 = M+30; gy = 640
    for i,dn in enumerate(DAYS):
        center(d, x0+cw*i+cw/2, gy, dn.title(), f(SERB,50), acc if i>=5 else (140,132,112))
    cells, rows = grid_cells(month); ch = 305; gy += 115
    for r in range(rows+1):
        d.line([x0, gy+r*ch, x0+cw*7, gy+r*ch], fill=line, width=3)
    for c in range(8):
        d.line([x0+c*cw, gy, x0+c*cw, gy+rows*ch], fill=line, width=3)
    for day,col,row in cells:
        x = x0+cw*col; y = gy+row*ch
        center(d, x+cw/2, y+40, str(day), f(SERB,66), acc if col>=5 else ink)
    d.text((x0, gy+rows*ch+65), "Notes", font=f(SERB,52), fill=acc)
    for i in range(3):
        yy = gy+rows*ch+185+i*100
        d.line([x0, yy, x0+cw*7, yy], fill=line, width=3)
    footer(d, (160,150,130)); return im

def terra_cover():
    sage=(96,124,96); terra=(188,110,74); ink=(62,58,48)
    im = Image.new("RGB",(W,H),(250,247,240)); d = ImageDraw.Draw(im)
    d.rectangle([70,70,W-70,H-70], outline=(216,208,188), width=4)
    # arch
    d.pieslice([W//2-620, 330, W//2+620, 1570], 180, 360, fill=(238,228,210))
    d.rectangle([W//2-620, 950, W//2+620, 1560], fill=(238,228,210))
    sprig(d, 300, 220, 1.6, sage, 1); sprig(d, W-300, 220, 1.6, sage, -1)
    center(d, W/2, 700, "2027", f(SERB,470), ink)
    center(d, W/2, 1240, "Global Calendar", f(SERB,175), terra)
    center(d, W/2, 1720, "Monday-start weeks · A calm year, month by month", f(SERR,58), (140,132,112))
    mini_year(d, M+60, 1920, 540, 320, ink, terra, font=SERB)
    center(d, W/2, H-320, "Print at home · US Letter PDF · 13 pages", f(SERR,52), ink)
    footer(d, (160,150,130)); return im

def mini_year(d, x0, y0, cw, ch, ink, acc, font=FB):
    for m in range(1,13):
        cx = x0 + ((m-1)%4)*cw; cy = y0 + ((m-1)//4)*ch
        d.text((cx,cy), MONTHS[m-1][:3].upper(), font=f(font,40), fill=acc)
        cells,_ = grid_cells(m)
        for day,col,row in cells:
            d.text((cx+col*52, cy+62+row*40), str(day), font=f(FR,30),
                   fill=acc if col>=5 else ink)

STYLES = [
    ("2027-global-calendar-atlas", atlas_cover, atlas_month, "2027 Global Calendar — Atlas"),
    ("2027-global-calendar-terra", terra_cover, terra_month, "2027 Global Calendar — Terra"),
]

def make_pin(cover, slug, title):
    pin = Image.new("RGB",(1000,1500),(11,14,19)); d = ImageDraw.Draw(pin)
    cov = cover.resize((760, int(760*H/W)))
    pin.paste(cov,(120,150))
    center(d,500,58,"FREE PRINTABLE",f(FB,54),(127,212,245))
    d.rounded_rectangle([270,1190,730,1280],45,fill=(230,0,126))
    center(d,500,1208,"13 PAGES · FREE",f(FB,50),(255,255,255))
    for i,ln in enumerate(title.split(" — ")):
        center(d,500,1310+i*66,ln,f(FB,52),(244,246,248))
    pin.save(f"{OUT}/{slug}-pin.png")

if __name__ == "__main__":
    for slug, cover_fn, month_fn, title in STYLES:
        cover = cover_fn()
        pages = [cover] + [month_fn(m) for m in range(1,13)]
        pages[0].save(f"{OUT}/{slug}.pdf","PDF",resolution=300.0,save_all=True,append_images=pages[1:])
        cover.resize((850,1100)).save(f"{OUT}/{slug}-preview.png")
        make_pin(cover, slug, title)
        print("made", slug, len(pages), "pages")
    print("global: Monday-start, no holidays, Jan 1 2027 = Friday verified")
