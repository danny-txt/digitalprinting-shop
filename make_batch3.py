#!/usr/bin/env python3
"""Batch 3: party, kids worksheet, small business, seasonal, labels, games, faith."""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap, random
exec(open(os.path.expanduser("~/workspace/digitalprinting-site/make_batch2.py")).read().split("# 1 Monthly")[0])

# 1 Party: Birthday Party Games - Would You Rather cards? Make party labels + game: Birthday Bingo? Games separate. Party = cupcake toppers/labels sheet circles
def r1():
    acc=(230,0,126); im,d=page(acc)
    header(d,"Birthday Party Labels","Cut out, stick on, party on. 12 round labels.",acc)
    texts=["Happy Birthday!","Yay!","Party Time","Make a Wish","Hip Hip Hooray","Cake Time","Let's Celebrate","Birthday Star","Eat Cake","Cheers!","Fun Zone","Thank You!"]
    cols=[(230,0,126),(0,169,224),(255,180,0),(124,92,220)]
    x0,y0=M,560; cw=(W-2*M)//3; ch=560
    for i,t in enumerate(texts):
        cx=x0+(i%3)*cw+cw//2; cy=y0+(i//3)*ch+ch//2; r=245; c=cols[i%4]
        d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=c,width=7)
        d.ellipse([cx-r+28,cy-r+28,cx+r-28,cy+r-28],outline=c,width=3)
        words=t.split()
        if len(words)>1 and len(t)>11:
            l1,l2=" ".join(words[:-1]),words[-1]
            for j,line in enumerate([l1,l2]):
                tw=d.textlength(line,font=f(FB,58)); d.text((cx-tw/2,cy-70+j*78),line,font=f(FB,58),fill=c)
        else:
            tw=d.textlength(t,font=f(FB,62)); d.text((cx-tw/2,cy-40),t,font=f(FB,62),fill=c)
    footer(d); save(im,"birthday-party-labels")
    pin("birthday-party-labels","Birthday Party Labels","12 cute round labels to cut out and stick on",acc)

# 2 Kids & classroom: Alphabet tracing worksheet Aa-Ee? Full A-Z grid trace letters light
def r2():
    acc=(0,150,199); im,d=page(acc)
    header(d,"Alphabet Tracing Worksheet","Trace each letter, then say its sound out loud.",acc)
    d.text((M,470),"Name:",font=f(FS,52),fill=INK); d.line([M+220,540,M+980,540],fill=LINE,width=3)
    letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cols=4; x0,y0=M,620; cw=(W-2*M)//cols; ch=360
    for i,ch_ in enumerate(letters):
        x=x0+(i%cols)*cw; y=y0+(i//cols)*ch
        card(d,[x+14,y,x+cw-14,y+ch-36])
        d.text((x+60,y+55),ch_,font=f(FB,150),fill=(200,220,235))
        d.text((x+215,y+105),ch_.lower(),font=f(FB,110),fill=(200,220,235))
        d.line([x+50,y+ch-95,x+cw-50,y+ch-95],fill=LINE,width=3)
    footer(d); save(im,"alphabet-tracing-worksheet")
    pin("alphabet-tracing-worksheet","Alphabet Tracing Worksheet","Trace A-Z uppercase and lowercase letters",acc)

# 3 Small business thank you cards 4-up
def r3():
    acc=(16,24,48); im,d=page(acc)
    header(d,"Thank You Cards","Four cards to print, cut and tuck into every order.",(0,150,199))
    msgs=[("Thank you!","Your order made our day.","Thanks for supporting a small business."),
          ("Thank you!","We packed this with care.","We hope you love it as much as we do."),
          ("Thank you!","You are the best part of our shop.","Tag us to be featured!"),
          ("Thank you!","Small order, big gratitude.","Come back and see us again soon.")]
    cw=(W-2*M-50)//2; ch=1080; x0,y0=M,560
    for i,(t,a,b) in enumerate(msgs):
        x=x0+(i%2)*(cw+50); y=y0+(i//2)*(ch+50)
        d.rounded_rectangle([x,y,x+cw,y+ch],36,fill=(248,250,252),outline=LINE,width=3)
        cols=[(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
        for j,c in enumerate(cols):
            d.rectangle([x+j*cw//4,y,x+(j+1)*cw//4,y+18],fill=c)
        tw=d.textlength(t,font=f(FB,104)); d.text((x+(cw-tw)/2,y+250),t,font=f(FB,104),fill=INK)
        for j,line in enumerate([a,b]):
            tw=d.textlength(line,font=f(FR,50)); d.text((x+(cw-tw)/2,y+470+j*80),line,font=f(FR,50),fill=MUT)
        tw=d.textlength("digitalprinting.shop",font=f(FS,44)); d.text((x+(cw-tw)/2,y+ch-150),"digitalprinting.shop",font=f(FS,44),fill=(0,150,199))
    footer(d); save(im,"small-business-thank-you-cards")
    pin("small-business-thank-you-cards","Thank You Cards for Small Business","4 printable cards to tuck into every order",(0,150,199))

# 4 Seasonal New Year 2027 goals
def r4():
    acc=(124,92,220); im,d=page(acc)
    header(d,"New Year 2027 Goals","One page to dream it, plan it, and actually do it.",acc)
    d.text((M,470),"My word for 2027:",font=f(FS,52),fill=INK); d.line([M+560,540,W-M,540],fill=LINE,width=3)
    sections=[("Health & body","Move, sleep, eat well"),("Money & work","Save, earn, grow"),("Home & family","Time with my people"),("Mind & joy","Learn, read, play")]
    colw=(W-2*M-60)//2; y=640
    for i,(t,sub) in enumerate(sections):
        x=M+(i%2)*(colw+60); yy=y+(i//2)*760
        card(d,[x,yy,x+colw,yy+700])
        label(d,x+50,yy+45,t,acc)
        d.text((x+50,yy+125),sub,font=f(FR,46),fill=MUT)
        checks(d,x+50,yy+300,3,colw-100,140,acc)
    y=y+2*760+10
    card(d,[M,y,W-M,y+560],(247,245,255))
    label(d,M+55,y+50,"My top 3 goals for 2027",acc)
    for i in range(3):
        yy=y+235+i*125
        d.ellipse([M+55,yy-68,M+145,yy+22],fill=acc)
        d.text((M+86,yy-56),str(i+1),font=f(FB,54),fill=(255,255,255))
        d.line([M+195,yy,W-M-55,yy],fill=LINE,width=3)
    footer(d); save(im,"new-year-2027-goals-planner")
    pin("new-year-2027-goals-planner","New Year 2027 Goals Planner","Set goals for health, money, home and joy",acc)

# 5 Stickers & labels: pantry labels
def r5():
    acc=(16,150,105); im,d=page(acc)
    header(d,"Pantry Jar Labels","Cut out and stick on jars, bins and baskets.",acc)
    items=["Flour","Sugar","Rice","Pasta","Coffee","Tea","Oats","Salt","Pepper","Cereal","Nuts","Beans","Lentils","Cookies","Snacks","Spices","Honey","Oil","Vinegar","Baking"]
    cols=2; cw=(W-2*M-50)//2; ch=225; x0,y0=M,540
    for i,t in enumerate(items):
        x=x0+(i%cols)*(cw+50); y=y0+(i//cols)*(ch+28)
        d.rounded_rectangle([x,y,x+cw,y+ch],60,fill=(240,253,246),outline=acc,width=4)
        tw=d.textlength(t,font=f(FB,76)); d.text((x+(cw-tw)/2,y+72),t,font=f(FB,76),fill=INK)
    footer(d); save(im,"pantry-jar-labels")
    pin("pantry-jar-labels","Pantry Jar Labels","20 labels for jars, bins and baskets",acc)

# 6 Games: Family Bingo blank? filled words
def r6():
    acc=(240,140,0); im,d=page(acc)
    header(d,"Family Bingo","Mark each square when you spot it. First line wins!",acc)
    words=["Dog","Red car","Bird","Flower","Bike","Cat","Bus","Tree","Cloud","Ball","Book","Hat","Star","Fish","Cake","Rain","Sun","Frog","Boat","Bear","Apple","Train","Moon","Kite"]
    random.seed(7); random.shuffle(words)
    words.insert(12,"FREE SPACE")
    n=5; gx,gy=M,600; cw=(W-2*M)//n; ch=440
    for i,w in enumerate(words[:25]):
        x=gx+(i%n)*cw; y=gy+(i//n)*ch
        fill=(255,251,235) if w=="FREE SPACE" else (248,250,252)
        card(d,[x+12,y,x+cw-12,y+ch-30],fill)
        lines_w=textwrap.wrap(w,9)
        yy=y+ch//2-45*len(lines_w)
        for line in lines_w:
            tw=d.textlength(line,font=f(FB,58)); d.text((x+(cw-tw)/2,yy),line,font=f(FB,58),fill=INK); yy+=72
    footer(d); save(im,"family-bingo-game")
    pin("family-bingo-game","Family Bingo Game","Spot it, mark it, first line wins",acc)

# 7 Faith & journaling gratitude journal page
def r7():
    acc=(180,120,40); im,d=page(acc)
    header(d,"Gratitude Journal","Three good things, every single day.",acc)
    d.text((M,470),"Date:",font=f(FS,52),fill=INK); d.line([M+170,540,M+760,540],fill=LINE,width=3)
    d.text((M+900,470),"Today I feel:",font=f(FS,52),fill=INK); d.line([M+1330,540,W-M,540],fill=LINE,width=3)
    prompts=[("Three things I am grateful for today",3),("A kind moment I noticed",2),("Someone I want to thank",1),("A prayer or hope for tomorrow",2)]
    y=640
    for title,n in prompts:
        h=190+n*125
        card(d,[M,y,W-M,y+h],(253,250,242))
        label(d,M+55,y+45,title,acc)
        lines(d,M+55,y+205,W-2*M-110,n,125)
        y+=h+55
    footer(d); save(im,"gratitude-journal-page")
    pin("gratitude-journal-page","Gratitude Journal Page","Three good things, every single day",acc)

for fn in (r1,r2,r3,r4,r5,r6,r7): fn()
print("batch3 done")
