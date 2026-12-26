#!/usr/bin/env python3
"""Expand batch2+3 designs to 10-page PDFs with attractive covers + cover pins."""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap, random
exec(open(os.path.expanduser("~/workspace/digitalprinting-site/make_batch2.py")).read().split("# 1 Monthly")[0])

captured={}
def save(im, slug): captured[slug]=im.copy()
def pin(*a, **k): pass
src2=open(os.path.expanduser("~/workspace/digitalprinting-site/make_batch2.py")).read()
exec(src2.split("# 1 Monthly")[1].join(["# 1 Monthly",""]).rsplit("for fn in",1)[0])
src3=open(os.path.expanduser("~/workspace/digitalprinting-site/make_batch3.py")).read()
exec(src3.split("# 1 Party")[1].join(["# 1 Party",""]).rsplit("for fn in",1)[0])
for fn in (q1,q2,q3,q4,q5,r1,r2,r3,r4,r5,r6,r7): fn()
print("captured", len(captured))

META={
"monthly-budget-planner":("Monthly Budget Planner","Plan every dollar, calmly",(16,150,105)),
"weekly-cleaning-schedule":("Weekly Cleaning Schedule","A clean home, small daily jobs",(0,150,199)),
"wedding-planning-checklist":("Wedding Planning Checklist","From yes to I do, step by step",(230,0,126)),
"teacher-lesson-planner":("Teacher Lesson Planner","One calm page for the teaching week",(124,92,220)),
"self-care-weekly-planner":("Self-Care Weekly Planner","Small kind moments, every day",(240,140,0)),
"birthday-party-labels":("Birthday Party Labels","Cut, stick, celebrate",(230,0,126)),
"alphabet-tracing-worksheet":("Alphabet Tracing Worksheet","Trace, say, learn A-Z",(0,150,199)),
"small-business-thank-you-cards":("Thank You Cards","For small shops with big hearts",(0,150,199)),
"new-year-2027-goals-planner":("New Year 2027 Goals","Dream it. Plan it. Do it.",(124,92,220)),
"pantry-jar-labels":("Pantry Jar Labels","A pantry that makes sense",(16,150,105)),
"family-bingo-game":("Family Bingo Game","Spot it, mark it, win",(240,140,0)),
"gratitude-journal-page":("Gratitude Journal","Three good things, every day",(180,120,40)),
}

# 8 extra pages per design: (kind, title, subtitle, items)
C={
"monthly-budget-planner":[
 ("check","Bill Due Date Tracker","Never miss a due date again",["Rent / mortgage","Electricity","Water","Internet","Phone","Insurance","Credit card","Subscriptions","Loan payment","Other"]),
 ("table","Expense Log","Write every purchase this week",["Date","What","Category","Amount"]),
 ("check","No-Spend Challenge","Color a day you spend nothing extra",["Week 1: pack lunch daily","Week 2: no takeout coffee","Week 3: shop your pantry","Week 4: free fun only","Sell one unused item","Cancel one subscription","Cook from leftovers","Library instead of buying"]),
 ("lines","Savings Goals","What are you saving for, and why?",["Goal 1","Goal 2","Goal 3"]),
 ("table","Debt Payoff Tracker","Watch balances shrink",["Debt","Balance","Payment","Left"]),
 ("check","Money Saving Ideas","Tick each one you try",["Meal plan weekly","Compare insurance yearly","Buy store brand","Use cash envelopes","Wait 24h before buying","Sell unused items","Negotiate bills","Automate savings"]),
 ("grid","52-Week Savings Challenge","Save a little more each week",52),
 ("notes","Monthly Money Review","Wins, lessons, next month",[])],
"weekly-cleaning-schedule":[
 ("check","Daily Reset Checklist","15 minutes to a calm home",["Make beds","Wipe kitchen counters","One laundry load","Tidy living room","Empty trash","Wipe bathroom sink","Put shoes away","Prep tomorrow"]),
 ("check","Deep Clean: Kitchen","Once a month, top to bottom",["Clean oven","Empty & wipe fridge","Degrease hood","Scrub sink","Clean microwave","Organize pantry","Mop floor","Take out recycling"]),
 ("check","Deep Clean: Bathroom","Sparkling in one session",["Scrub shower & tub","Clean toilet","Mirror & fixtures","Wash bath mats","Empty cabinets","Replace towels","Mop floor","Restock supplies"]),
 ("check","Declutter Challenge","One small zone a day",["Entryway","Kitchen drawer","Bathroom cabinet","Wardrobe shelf","Desk","Toy box","Garage corner","Paper pile"]),
 ("table","Chore Chart for the Family","Who does what this week",["Chore","Mon","Tue","Wed","Thu"]),
 ("check","Spring Cleaning List","Fresh home, fresh start",["Wash windows","Clean curtains","Dust ceiling fans","Shampoo carpets","Clean vents","Wipe baseboards","Organize closets","Wash outdoor furniture"]),
 ("lines","Cleaning Supplies List","Restock before you run out",["Kitchen","Bathroom","Laundry"]),
 ("notes","Home Care Notes","Repairs, ideas, reminders",[])],
"wedding-planning-checklist":[
 ("table","Wedding Budget Tracker","Planned vs actual, no surprises",["Item","Planned","Actual","Paid"]),
 ("table","Guest List","Names, invites and RSVPs",["Guest","Invited","RSVP","Meal"]),
 ("check","Vendor Contact List","Everyone, in one place",["Venue","Photographer","Caterer","Florist","DJ / band","Cake baker","Hair & makeup","Officiant"]),
 ("lines","Ceremony Planning","Readings, music, vows",["Processional song","Readings","Vows notes"]),
 ("table","Seating Chart Planner","Tables and who sits where",["Table","Guest 1","Guest 2","Guest 3"]),
 ("check","Wedding Day Timeline","Hour by hour, calm and clear",["Hair & makeup","Photos","Ceremony","Cocktail hour","Dinner","Speeches","First dance","Party"]),
 ("check","Honeymoon Packing List","Don't forget the essentials",["Passports","Tickets","Swimwear","Sunscreen","Chargers","Medicines","Nice outfit","Camera"]),
 ("notes","Wedding Notes & Ideas","Dreams, details, decisions",[])],
"teacher-lesson-planner":[
 ("table","Class Roster & Attendance","Names and daily marks",["Student","Mon","Tue","Wed","Thu"]),
 ("lines","Lesson Ideas Bank","Ideas for rainy days and Fridays",["Quick activities","Group projects","Reading corner"]),
 ("check","Classroom Jobs Chart","Helpers for this week",["Line leader","Door holder","Paper passer","Plant waterer","Board cleaner","Librarian","Messenger","Tech helper"]),
 ("table","Grade Tracker","Scores at a glance",["Student","Quiz","Homework","Test","Project"]),
 ("check","Parent Communication Log","Calls, notes and meetings",["Sent welcome note","Shared class news","Booked meetings","Sent progress update","Thanked volunteers","Shared photos","Sent reminders","Celebrated wins"]),
 ("lines","Substitute Teacher Notes","Everything a sub needs",["Class rules","Schedule","Helpful students"]),
 ("grid","Reading Log","Color a book for every story read",30),
 ("notes","Teacher Reflection","What worked this week?",[])],
"self-care-weekly-planner":[
 ("grid","Mood Tracker","Color how each day felt",31),
 ("check","Self-Care Ideas Menu","Pick one when you need a reset",["Warm bath","Walk in nature","Favorite music","Call a friend","Stretch 10 minutes","Make tea slowly","Read a chapter","Early night"]),
 ("lines","Sleep Tracker Notes","Rest is productive too",["Bedtime goal","Wind-down routine","Morning feeling"]),
 ("check","Digital Detox Day","One screen-free day plan",["Phone in a drawer","Paper book ready","Outdoor plan","Board game night","Cook something new","Write by hand","Early lights out","Notice how it feels"]),
 ("lines","Affirmations for Hard Days","Words to come back to",["I am enough because","I can handle","Today I choose"]),
 ("table","Water & Movement Log","Small healthy habits daily",["Day","Water","Steps","Sleep"]),
 ("check","Cozy Weekend Reset","Recharge before Monday",["Slow breakfast","Fresh sheets","Tidy one corner","Plan one treat","Nature time","No alarms","Prep easy meals","Gratitude list"]),
 ("notes","Self-Care Reflections","What filled your cup?",[])],
"birthday-party-labels":[
 ("labels","Cupcake Toppers","Cut circles, tape to toothpicks",["Yay!","Party!","Wow!","Fun!","Cake!","Hooray!","Star!","Cheers!","Yum!","Pop!","Glow!","Dance!"]),
 ("labels","Gift Bag Tags","One for every guest",["Thank You","For You","Enjoy!","Sweet Treat","Party Favor","With Love","Take Me Home","Yum Inside","For a Star","Happy Day","Party Time","Cheers"]),
 ("check","Party Planning Checklist","Everything for the big day",["Choose theme","Send invitations","Order cake","Buy decorations","Plan games","Buy party favors","Make playlist","Charge camera"]),
 ("table","Guest List & RSVPs","Who is coming?",["Guest","Invited","RSVP","Gift"]),
 ("check","Party Games List","Fun for every age",["Musical chairs","Treasure hunt","Pin the tail","Balloon pop","Dance freeze","Photo booth","Bingo","Piñata"]),
 ("labels","Food Table Labels","Name every dish in style",["Cupcakes","Cookies","Fruit Cups","Sandwiches","Juice","Lemonade","Popcorn","Candy","Chips & Dip","Cake Pops","Brownies","Veggies"]),
 ("lines","Birthday Wishes Page","Guests write a wish here",["Wish 1","Wish 2","Wish 3"]),
 ("notes","Party Notes","Ideas for next year",[])],
"alphabet-tracing-worksheet":[
 ("labels","Letter Flashcards A-L","Cut out and practice sounds",list("ABCDEFGHIJKL")),
 ("labels","Letter Flashcards M-Z","Cut out and practice sounds",list("MNOPQRSTUVWX")),
 ("check","Beginning Sounds Match","Say the word, hear the letter",["A is for Apple","B is for Ball","C is for Cat","D is for Dog","E is for Egg","F is for Fish","G is for Goat","H is for Hat"]),
 ("grid","Star Reward Chart","Color a star for every practice",30),
 ("lines","My Name Practice","Trace and write your name",["My name is","I am ___ years old","My favorite letter"]),
 ("check","Alphabet Scavenger Hunt","Find something for each letter",["Find A","Find B","Find C","Find D","Find E","Find F","Find G","Find H"]),
 ("labels","Number Flashcards 1-12","Count out loud together",[str(i) for i in range(1,13)]),
 ("notes","Teacher / Parent Notes","Progress and praise",[])],
"small-business-thank-you-cards":[
 ("labels","Thank You Stickers","Round stickers for packages",["Thank You!","With Love","Handmade","Small Shop","Packed With Care","You Rock!","Grateful","Come Again","Made For You","Happy Mail","Thank You!","With Love"]),
 ("table","Price List Template","Products and prices",["Product","Price","Notes","Stock"]),
 ("table","Inventory Tracker","Know what you have",["Item","Qty","Cost","Reorder"]),
 ("check","Packing Checklist","Every order, perfect",["Check item quality","Wrap safely","Add thank you card","Print label","Weigh package","Drop off / pickup","Send tracking","Message customer"]),
 ("lines","Customer Love Notes","Reviews to remember",["Review 1","Review 2","Review 3"]),
 ("table","Sales Log","Daily sales at a glance",["Date","Orders","Revenue","Fees"]),
 ("check","Social Media Planner","Post with purpose",["Product photo","Behind the scenes","Customer review","How it is made","Sale announcement","FAQ answer","Packing video","Thank you post"]),
 ("notes","Business Ideas & Goals","Grow, one step at a time",[])],
"new-year-2027-goals-planner":[
 ("grid","Habit Tracker: January","Start the year strong",31),
 ("check","Vision Board Prompts","Picture your best year",["Where do I live?","How do I feel?","Who is with me?","What do I do daily?","What am I proud of?","What did I let go?","What adventure awaits?","What word guides me?"]),
 ("lines","Letter to Future Me","Open on December 31, 2027",["Dear future me,","I hope you","Remember"]),
 ("table","Monthly Goal Tracker","One focus per month",["Month","Goal","Progress","Done"]),
 ("check","Bucket List 2027","Fun counts as a goal too",["Visit a new place","Learn a skill","Read 12 books","Run / walk a race","Cook a new cuisine","See live music","Volunteer","Take a photo a week"]),
 ("lines","Money Goals 2027","Save, earn, give",["Save for","Earn from","Give to"]),
 ("check","Quarterly Review","Check in every 3 months",["Q1 review done","Q2 review done","Q3 review done","Q4 review done","Celebrate progress","Adjust goals","Share with a friend","Plan next year"]),
 ("notes","2027 Notes & Dreams","Everything else",[])],
"pantry-jar-labels":[
 ("labels","Spice Jar Labels","Small labels, big order",["Paprika","Cumin","Turmeric","Cinnamon","Oregano","Basil","Thyme","Garlic","Onion","Chili","Curry","Ginger","Nutmeg","Vanilla","Bay Leaves","Rosemary","Sage","Mint","Dill","Parsley"]),
 ("labels","Fridge & Freezer Labels","Know what is what",["Leftovers","Soup","Sauce","Chicken","Beef","Fish","Veggies","Fruit","Bread","Cheese","Milk","Eggs","Yogurt","Butter","Jam","Dips","Salad","Dessert","Drinks","Snacks"]),
 ("table","Pantry Inventory","What is in stock?",["Item","Qty","Expires","Buy"]),
 ("check","Grocery Staples Checklist","Never run out again",["Rice","Pasta","Flour","Sugar","Coffee","Tea","Oil","Salt","Eggs","Milk"]),
 ("labels","Baking Labels","For sweet projects",["Cocoa","Baking Soda","Baking Powder","Cornstarch","Brown Sugar","Powdered Sugar","Chocolate Chips","Sprinkles","Yeast","Almonds","Walnuts","Raisins","Coconut","Peanut Butter","Jam","Honey","Maple Syrup","Vanilla","Food Color","Frosting"]),
 ("lines","Meal Ideas From the Pantry","Use what you have",["Monday","Wednesday","Friday"]),
 ("check","Kitchen Organization Plan","Zone by zone",["Baking zone","Breakfast zone","Spice drawer","Snack basket","Tea & coffee corner","Storage containers","Labels everywhere","Weekly tidy"]),
 ("notes","Kitchen Notes","Recipes to try",[])],
"family-bingo-game":[
 ("bingo","Bingo Card 2","A fresh card for round two",11),
 ("bingo","Bingo Card 3","Pass it to another player",23),
 ("bingo","Bingo Card 4","Four players, four cards",37),
 ("check","Scavenger Hunt: Outdoors","Find them all on a walk",["Smooth stone","Red leaf","Bird song","Butterfly","Pine cone","Cloud shape","Ant trail","Flower with 5 petals"]),
 ("check","Scavenger Hunt: At Home","Rainy day treasure hunt",["Something soft","Something blue","A book with animals","A round object","Something that makes noise","A photo of family","Something tiny","Something cozy"]),
 ("labels","Game Night Score Cards","Keep score in style",["Player 1","Player 2","Player 3","Player 4","Winner!","Rematch?","Best Play","Funniest Moment","Champion","Runner-Up","Team A","Team B"]),
 ("lines","Would You Rather?","Pick one and explain why",["Fly or swim?","Beach or mountains?","Cake or ice cream?"]),
 ("notes","Family Game Night Notes","Champions and memories",[])],
"gratitude-journal-page":[
 ("lines","Morning Gratitude","Start the day thankful",["Today I look forward to","I am grateful for","My intention today"]),
 ("lines","Evening Reflection","End the day in peace",["Best moment today","Lesson learned","Tomorrow I hope"]),
 ("grid","30 Days of Gratitude","Color a day, name a blessing",30),
 ("check","Kindness Challenge","Small acts, big ripples",["Compliment someone","Help a neighbor","Donate an item","Write a thank you note","Call family","Share a meal","Forgive quickly","Smile first"]),
 ("lines","Prayer Journal","Prayers and answers",["Prayer request","Answer received","Thanksgiving"]),
 ("lines","People I Am Thankful For","And why they matter",["Person 1","Person 2","Person 3"]),
 ("check","Gratitude Walk Prompts","Notice blessings outside",["Beautiful sky","Sound of birds","Warm sunlight","Green trees","Friendly face","Fresh air","My healthy body","A quiet moment"]),
 ("notes","Blessings & Memories","Never forget the good",[])],
}

def cover(slug):
    title,sub,acc=META[slug]
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
    cols=[(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
    for i,c in enumerate(cols): d.rectangle([i*W//4,0,(i+1)*W//4,26],fill=c)
    d.text((M,300),"FREE PRINTABLE",font=f(FB,64),fill=acc)
    y=430
    for line in textwrap.wrap(title,16):
        d.text((M,y),line,font=f(FB,170),fill=(255,255,255)); y+=205
    y+=30
    for line in textwrap.wrap(sub,34):
        d.text((M,y),line,font=f(FR,72),fill=(190,200,215)); y+=96
    # badge
    d.rounded_rectangle([M,y+60,M+760,y+230],40,fill=acc)
    d.text((M+70,y+105),"10 PAGES · FREE",font=f(FB,72),fill=(255,255,255))
    # preview thumb
    prev=captured[slug].resize((1050,1359))
    im.paste(prev,(W-M-1050,1500))
    d.text((M,H-220),"Print at home · US Letter PDF",font=f(FB,64),fill=(255,255,255))
    d.text((M,H-130),"Free for personal use",font=f(FR,50),fill=(160,170,190))
    return im

def extra_page(slug, idx, spec):
    kind,title,sub,items=spec; acc=META[slug][2]
    im,d=page(acc); header(d,title,sub,acc)
    if kind=="check":
        y=580
        for it in items:
            card(d,[M,y,W-M,y+250])
            d.rounded_rectangle([M+55,y+88,M+127,y+160],16,outline=acc,width=6)
            d.text((M+180,y+92),it,font=f(FR,58),fill=INK); y+=300
    elif kind=="lines":
        y=580
        for it in items:
            h=760 if len(items)<=3 else 560
            card(d,[M,y,W-M,y+h]); label(d,M+55,y+50,it,acc)
            lines(d,M+55,y+250,W-2*M-110,3,150); y+=h+60
    elif kind=="table":
        cols=items; widths=[820]+[(W-2*M-820)//(len(cols)-1)]*(len(cols)-1)
        x=M; y=580; d.rounded_rectangle([M,y,W-M,y+125],24,fill=NAVY)
        for name,w in zip(cols,widths):
            d.text((x+35,y+34),name,font=f(FB,50),fill=(255,255,255)); x+=w
        y+=125
        for r in range(14):
            y2=y+160
            if r%2==0: d.rectangle([M,y,W-M,y2],fill=(248,250,252))
            d.line([M,y2,W-M,y2],fill=LINE,width=3); x=M
            for w in widths[:-1]:
                x+=w; d.line([x,y,x,y2],fill=LINE,width=3)
            y=y2
    elif kind=="grid":
        n=items; cols=6; rows=(n+cols-1)//cols
        cw=(W-2*M-(cols-1)*36)//cols; ch=380; gx,gy=M,600
        for i in range(n):
            x=gx+(i%cols)*(cw+36); y=gy+(i//cols)*(ch+36)
            card(d,[x,y,x+cw,y+ch],(248,250,252))
            d.text((x+36,y+30),str(i+1),font=f(FB,60),fill=acc)
            d.ellipse([x+cw//2-66,y+ch-180,x+cw//2+66,y+ch-48],outline=acc,width=6)
    elif kind=="labels":
        cols=3 if len(items)<=12 else 2
        cw=(W-2*M-(cols-1)*40)//cols; rows=(len(items)+cols-1)//cols
        ch=min(560,(H-900)//rows-36); x0,y0=M,580
        for i,t in enumerate(items):
            x=x0+(i%cols)*(cw+40); y=y0+(i//cols)*(ch+36)
            if cols==3:
                cx,cy,r=x+cw//2,y+ch//2,min(cw,ch)//2-16
                d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=acc,width=7)
                d.ellipse([cx-r+26,cy-r+26,cx+r-26,cy+r-26],outline=acc,width=3)
                tw=d.textlength(t,font=f(FB,72)); d.text((cx-tw/2,cy-46),t,font=f(FB,72),fill=acc)
            else:
                d.rounded_rectangle([x,y,x+cw,y+ch],56,fill=(248,250,252),outline=acc,width=4)
                tw=d.textlength(t,font=f(FB,66)); d.text((x+(cw-tw)/2,y+ch//2-44),t,font=f(FB,66),fill=INK)
    elif kind=="bingo":
        import random
        words=["Dog","Red car","Bird","Flower","Bike","Cat","Bus","Tree","Cloud","Ball","Book","Hat","Star","Fish","Cake","Rain","Sun","Frog","Boat","Bear","Apple","Train","Moon","Kite"]
        random.seed(items); random.shuffle(words); words.insert(12,"FREE SPACE")
        n=5; gx,gy=M,600; cw=(W-2*M)//n; ch=440
        for i,w in enumerate(words[:25]):
            x=gx+(i%n)*cw; y=gy+(i//n)*ch
            card(d,[x+12,y,x+cw-12,y+ch-30],(255,251,235) if w=="FREE SPACE" else (248,250,252))
            yy=y+ch//2-45*len(textwrap.wrap(w,9))
            for line in textwrap.wrap(w,9):
                tw=d.textlength(line,font=f(FB,58)); d.text((x+(cw-tw)/2,yy),line,font=f(FB,58),fill=INK); yy+=72
    elif kind=="notes":
        y=580
        for i in range(4):
            card(d,[M,y,W-M,y+560]); lines(d,M+55,y+180,W-2*M-110,3,140); y+=620
    footer(d)
    d.text((W//2-30,H-210),str(idx),font=f(FR,44),fill=MUT)
    return im

def cover_pin(slug):
    title,sub,acc=META[slug]
    im=Image.new("RGB",(1000,1500),NAVY); d=ImageDraw.Draw(im)
    cols=[(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
    for i,c in enumerate(cols): d.rectangle([i*250,0,(i+1)*250,12],fill=c)
    d.text((60,64),"FREE PRINTABLE",font=f(FB,40),fill=acc)
    y=140
    for line in textwrap.wrap(title,18):
        d.text((60,y),line,font=f(FB,76),fill=(255,255,255)); y+=92
    y+=6
    for line in textwrap.wrap(sub,36):
        d.text((60,y),line,font=f(FR,42),fill=(190,200,215)); y+=58
    prev=captured[slug].resize((620,802))
    im.paste(prev,(190,y+40))
    by=1500-96
    d.text((60,by),"digitalprinting.shop",font=f(FB,42),fill=(255,255,255))
    d.rounded_rectangle([640,by-16,940,by+60],16,fill=acc)
    d.text((672,by),"10 PAGES",font=f(FB,42),fill=(255,255,255))
    im.save(f"{OUT}/{slug}-pin.png")

for slug in META:
    pages=[cover(slug), captured[slug]]+[extra_page(slug,i+3,s) for i,s in enumerate(C[slug])]
    assert len(pages)==10, (slug,len(pages))
    pages[0].save(f"{OUT}/{slug}.pdf","PDF",resolution=300.0,quality=82,save_all=True,append_images=pages[1:])
    cover(slug).resize((850,1100)).save(f"{OUT}/{slug}-preview.png")
    cover_pin(slug)
    print("10-page",slug)
print("multipage done")
