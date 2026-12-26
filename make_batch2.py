#!/usr/bin/env python3
"""Batch 2 free printables (US Letter 300dpi) + previews + Pinterest pins."""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap
exec(open(os.path.expanduser("~/workspace/digitalprinting-site/make_printables.py")).read().split("# ---------- 1.")[0])

def pin(slug, title, sub, acc):
    im = Image.new("RGB", (1000, 1500), NAVY)
    d = ImageDraw.Draw(im)
    cols = [(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
    for i,c in enumerate(cols):
        d.rectangle([i*250, 0, (i+1)*250, 12], fill=c)
    y = 70
    for line in textwrap.wrap("FREE " + title, 20):
        d.text((60, y), line, font=f(FB, 64), fill=(255,255,255)); y += 78
    y += 8
    for line in textwrap.wrap(sub, 34):
        d.text((60, y), line, font=f(FR, 40), fill=(190,200,215)); y += 54
    prev = Image.open(f"{OUT}/{slug}-preview.png").resize((760, 984))
    im.paste(prev, (120, y + 36))
    by = 1500 - 92
    d.text((60, by), "digitalprinting.shop", font=f(FB, 42), fill=(255,255,255))
    d.rounded_rectangle([716, by-14, 940, by+58], 16, fill=acc)
    d.text((748, by), "FREE PDF", font=f(FB, 40), fill=(255,255,255))
    im.save(f"{OUT}/{slug}-pin.png")
    print("pin", slug)

def check_items(d, x, y, items, w, gap, acc, size=52):
    for it in items:
        d.rounded_rectangle([x, y, x+56, y+56], 13, outline=acc, width=5)
        d.text((x+92, y), it, font=f(FR, size), fill=INK)
        y += gap
    return y

# 1 Monthly Budget Planner
def q1():
    acc = (16,150,105); im,d = page(acc)
    header(d, "Monthly Budget Planner", "Give every dollar a job before the month begins.", acc)
    d.text((M,470),"Month:",font=f(FS,52),fill=INK); d.line([M+230,540,M+900,540],fill=LINE,width=3)
    d.text((M+1020,470),"Income $",font=f(FS,52),fill=INK); d.line([M+1360,540,W-M,540],fill=LINE,width=3)
    cols=[("Category",760),("Planned",430),("Actual",430),("Left",430)]
    x=M; y=640; d.rounded_rectangle([M,y,W-M,y+115],24,fill=NAVY)
    for name,w in cols:
        d.text((x+35,y+30),name,font=f(FB,50),fill=(255,255,255)); x+=w
    y+=115
    cats=["Rent / mortgage","Utilities","Groceries","Transport","Insurance","Debt payments","Savings","Fun & eating out","Kids & pets","Other"]
    for r,cat in enumerate(cats):
        y2=y+150
        if r%2==0: d.rectangle([M,y,W-M,y2],fill=(248,250,252))
        d.text((M+35,y+42),cat,font=f(FR,52),fill=INK)
        d.line([M,y2,W-M,y2],fill=LINE,width=3)
        x=M
        for name,w in cols[:-1]:
            x+=w; d.line([x,y,x,y2],fill=LINE,width=3)
        y=y2
    y+=60; card(d,[M,y,W-M,y+330],(240,253,246))
    label(d,M+55,y+45,"Money goal this month",acc)
    lines(d,M+55,y+200,W-2*M-110,1)
    footer(d); save(im,"monthly-budget-planner")
    pin("monthly-budget-planner","Monthly Budget Planner","Plan income, bills and savings on one simple page",acc)

# 2 Weekly Cleaning Schedule
def q2():
    acc=(0,150,199); im,d=page(acc)
    header(d,"Weekly Cleaning Schedule","A clean home in small daily jobs, no marathon weekends.",acc)
    days=[("Monday","Kitchen",["Counters & stove","Fridge check","Trash out"]),
          ("Tuesday","Bathrooms",["Mirror & sink","Toilet & shower","Fresh towels"]),
          ("Wednesday","Bedrooms",["Change sheets","Dust surfaces","Laundry load"]),
          ("Thursday","Living room",["Vacuum & mop","Dust shelves","Tidy clutter"]),
          ("Friday","Floors & entry",["Vacuum all rooms","Mop hard floors","Entryway reset"]),
          ("Saturday","Catch-up",["One deep-clean job","Groceries & fridge","Plan next week"]),
          ("Sunday","Rest day",["10-minute tidy","Prep for Monday","Relax, you earned it"])]
    y=520
    for day,room,items in days:
        card(d,[M,y,W-M,y+330])
        d.text((M+55,y+38),day,font=f(FB,58),fill=acc)
        tw=d.textlength(room,font=f(FS,50)); d.text((W-M-55-tw,y+46),room,font=f(FS,50),fill=MUT)
        x=M+55
        for it in items:
            d.rounded_rectangle([x,y+175,x+56,y+231],13,outline=acc,width=5)
            d.text((x+78,y+178),it,font=f(FR,46),fill=INK)
            x+=720
        y+=375
    footer(d); save(im,"weekly-cleaning-schedule")
    pin("weekly-cleaning-schedule","Weekly Cleaning Schedule","Small daily jobs for a clean home, room by room",acc)

# 3 Wedding Planning Checklist
def q3():
    acc=(230,0,126); im,d=page(acc)
    header(d,"Wedding Planning Checklist","Everything to book, buy and confirm, step by step.",acc)
    d.text((M,470),"Our date:",font=f(FS,52),fill=INK); d.line([M+300,540,M+980,540],fill=LINE,width=3)
    d.text((M+1100,470),"Budget $",font=f(FS,52),fill=INK); d.line([M+1430,540,W-M,540],fill=LINE,width=3)
    colw=(W-2*M-60)//2
    left=[("12+ months before",["Set the budget","Book the venue","Choose wedding party","Start guest list","Book photographer"]),
          ("9-11 months before",["Buy the dress / suit","Book caterer & cake","Book music / DJ","Reserve hotel block","Create wedding website"]),
          ("6-8 months before",["Order invitations","Book florist","Plan honeymoon","Register for gifts","Book hair & makeup"])]
    right=[("3-5 months before",["Send invitations","Order wedding rings","Finalize menu tasting","Book transport","Plan rehearsal dinner"]),
           ("1-2 months before",["Final dress fitting","Confirm all vendors","Make seating chart","Write vows","Get marriage license"]),
           ("Final week",["Pick up rings & attire","Confirm final guest count","Pack emergency kit","Rehearse ceremony","Rest & enjoy it"])]
    for col,sections in enumerate([left,right]):
        x=M+col*(colw+60); y=640
        for title,items in sections:
            card(d,[x,y,x+colw,y+760])
            label(d,x+50,y+42,title,acc)
            check_items(d,x+50,y+145,items,colw-100,118,acc,50)
            y+=810
    footer(d); save(im,"wedding-planning-checklist")
    pin("wedding-planning-checklist","Wedding Planning Checklist","12 months of tasks on one page, nothing forgotten",acc)

# 4 Teacher Lesson Planner
def q4():
    acc=(124,92,220); im,d=page(acc)
    header(d,"Weekly Lesson Planner","One calm page for the whole teaching week.",acc)
    d.text((M,470),"Week of:",font=f(FS,52),fill=INK); d.line([M+300,540,M+980,540],fill=LINE,width=3)
    d.text((M+1100,470),"Class:",font=f(FS,52),fill=INK); d.line([M+1330,540,W-M,540],fill=LINE,width=3)
    days=["Monday","Tuesday","Wednesday","Thursday","Friday"]
    y=620
    for day in days:
        card(d,[M,y,M+1500,y+400])
        d.text((M+55,y+40),day,font=f(FB,58),fill=acc)
        d.text((M+55,y+150),"Lesson goal:",font=f(FS,46),fill=MUT)
        lines(d,M+55,y+300,1390,1)
        y+=445
    x=M+1560
    card(d,[x,620,W-M,620+5*445-45],(247,245,255))
    label(d,x+45,675,"Reminders",acc)
    checks(d,x+45,880,12,W-M-x-90,150,acc)
    footer(d); save(im,"teacher-lesson-planner")
    pin("teacher-lesson-planner","Teacher Lesson Planner","Plan the whole teaching week on one calm page",acc)

# 5 Self-Care Weekly Planner
def q5():
    acc=(240,140,0); im,d=page(acc)
    header(d,"Self-Care Weekly Planner","Small kind moments, planned like they matter. They do.",acc)
    days=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    prompts=["Move my body","Fresh air & sunlight","Call someone I love","Read / learn something","No-screen hour","Treat myself kindly","Rest without guilt"]
    y=540
    for day,prompt in zip(days,prompts):
        card(d,[M,y,W-M,y+295])
        d.text((M+55,y+42),day,font=f(FB,58),fill=acc)
        d.rounded_rectangle([M+55,y+165,M+111,y+221],13,outline=acc,width=5)
        d.text((M+140,y+168),prompt,font=f(FR,50),fill=INK)
        d.text((W-M-640,y+52),"Mood:",font=f(FS,48),fill=MUT)
        for i in range(5):
            cx=W-M-450+i*82
            d.ellipse([cx,y+55,cx+56,y+111],outline=acc,width=5)
        lines(d,M+1080,y+222,W-M-(M+1080)-55,1)
        y+=340
    card(d,[M,y+5,W-M,y+215],(255,251,235))
    label(d,M+55,y+50,"One thing I am grateful for this week",(214,150,0))
    lines(d,M+55,y+165,W-2*M-110,1)
    footer(d); save(im,"self-care-weekly-planner")
    pin("self-care-weekly-planner","Self-Care Weekly Planner","One kind moment a day plus a mood tracker",acc)

for fn in (q1,q2,q3,q4,q5): fn()
print("batch2 done")
