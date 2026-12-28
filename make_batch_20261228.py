#!/usr/bin/env python3
"""Weekly batch 2026-12-28: 10 new free printables, 10 pages each (cover + main + 8)."""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap
exec(open(os.path.expanduser("~/workspace/digitalprinting-site/make_printables.py")).read().split("# ---------- 1.")[0])

def footer(d):
    d.text((M, H-130), "digitalprinting.shop", font=f(FB, 44), fill=MUT)
    t = "Free for personal use"
    tw = d.textlength(t, font=f(FR, 44))
    d.text((W-M-tw, H-130), t, font=f(FR, 44), fill=MUT)

def check_items(d, x, y, items, gap, acc, size=54):
    for it in items:
        d.rounded_rectangle([x, y, x+58, y+58], 13, outline=acc, width=5)
        d.text((x+95, y), it, font=f(FR, size), fill=INK)
        y += gap
    return y

def table(d, y, cols, rows, row_h=150, labels=None):
    widths = [820] + [(W-2*M-820)//(len(cols)-1)]*(len(cols)-1) if len(cols) > 2 else [W-2*M-500, 500]
    x = M
    d.rounded_rectangle([M, y, W-M, y+125], 24, fill=NAVY)
    for name, w in zip(cols, widths):
        d.text((x+35, y+34), name, font=f(FB, 50), fill=(255, 255, 255)); x += w
    y += 125
    for r in range(rows):
        y2 = y + row_h
        if r % 2 == 0: d.rectangle([M, y, W-M, y2], fill=(248, 250, 252))
        if labels and r < len(labels):
            d.text((M+35, y+row_h//2-34), labels[r], font=f(FR, 52), fill=INK)
        d.line([M, y2, W-M, y2], fill=LINE, width=3); x = M
        for w in widths[:-1]:
            x += w; d.line([x, y, x, y2], fill=LINE, width=3)
        y = y2
    return y

# ---------------- main pages ----------------
def main_90day():
    acc = (124, 92, 220); im, d = page(acc)
    header(d, "90-Day Reset Planner", "Three goals. Twelve weeks. One fresh start.", acc)
    d.text((M, 470), "Start date:", font=f(FS, 52), fill=INK)
    d.line([M+340, 540, M+980, 540], fill=LINE, width=3)
    d.text((M+1080, 470), "End date:", font=f(FS, 52), fill=INK)
    d.line([M+1400, 540, W-M, 540], fill=LINE, width=3)
    goals = [("Goal 1 — Health", "Move, eat and sleep better"), ("Goal 2 — Money", "Save more, spend with a plan"), ("Goal 3 — Life", "Home, family and joy")]
    y = 640
    for title, sub in goals:
        card(d, [M, y, W-M, y+430], (247, 245, 255))
        label(d, M+55, y+45, title, acc)
        d.text((M+55, y+125), sub, font=f(FR, 48), fill=MUT)
        lines(d, M+55, y+280, W-2*M-110, 1)
        d.text((M+55, y+320), "First small step this week:", font=f(FS, 46), fill=INK)
        d.line([M+760, y+385, W-M-55, y+385], fill=LINE, width=3)
        y += 490
    card(d, [M, y, W-M, y+520], (255, 251, 235))
    label(d, M+55, y+45, "My word for these 90 days", (214, 150, 0))
    lines(d, M+55, y+260, W-2*M-110, 2, 150)
    footer(d); return im

def main_debt():
    acc = (16, 150, 105); im, d = page(acc)
    header(d, "Debt Payoff Tracker", "Every payment brings freedom closer.", acc)
    d.text((M, 470), "Debt-free goal date:", font=f(FS, 52), fill=INK)
    d.line([M+620, 540, W-M, 540], fill=LINE, width=3)
    y = table(d, 640, ["Debt", "Balance", "Min. payment", "Extra"], 8, 165,
              ["Credit card 1", "Credit card 2", "Personal loan", "Car loan", "Student loan", "Store card", "Medical bill", "Other"])
    y += 70
    card(d, [M, y, W-M, y+560], (240, 253, 246))
    label(d, M+55, y+45, "Payoff progress — color a box per $100 paid", acc)
    seg, sw = 20, (W-2*M-110-19*14)//20
    for row in range(2):
        for i in range(seg):
            x = M+55+i*(sw+14); yy = y+170+row*170
            d.rounded_rectangle([x, yy, x+sw, yy+120], 16, outline=acc, width=4)
    footer(d); return im

def main_workout():
    acc = (230, 0, 126); im, d = page(acc)
    header(d, "Workout Log", "Stronger every week, one session at a time.", acc)
    d.text((M, 470), "Week of:", font=f(FS, 52), fill=INK)
    d.line([M+300, 540, M+980, 540], fill=LINE, width=3)
    d.text((M+1080, 470), "Goal:", font=f(FS, 52), fill=INK)
    d.line([M+1280, 540, W-M, 540], fill=LINE, width=3)
    y = table(d, 640, ["Day & workout", "Exercise", "Sets x reps", "Weight"], 10, 165,
              ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    y += 60
    card(d, [M, y, W-M, y+430], (253, 242, 248))
    label(d, M+55, y+45, "How my body felt this week", acc)
    lines(d, M+55, y+260, W-2*M-110, 1)
    footer(d); return im

def main_reading():
    acc = (180, 120, 40); im, d = page(acc)
    header(d, "Reading Log", "Every book leaves a little magic behind.", acc)
    d.text((M, 470), "Reading goal this year:", font=f(FS, 52), fill=INK)
    d.line([M+760, 540, M+1100, 540], fill=LINE, width=3)
    d.text((M+1140, 470), "books", font=f(FR, 52), fill=MUT)
    y = table(d, 640, ["Book title & author", "Started", "Finished", "Rating"], 10, 170)
    y += 60
    card(d, [M, y, W-M, y+420], (255, 251, 235))
    label(d, M+55, y+45, "Favorite quote so far", acc)
    lines(d, M+55, y+260, W-2*M-110, 1)
    footer(d); return im

def main_chore():
    acc = (240, 140, 0); im, d = page(acc)
    header(d, "Kids Chore Chart", "Helping at home feels great. Check each job done!", acc)
    d.text((M, 470), "Name:", font=f(FS, 56), fill=INK)
    d.line([M+220, 545, M+980, 545], fill=LINE, width=3)
    d.text((M+1080, 470), "Week:", font=f(FS, 56), fill=INK)
    d.line([M+1280, 545, W-M, 545], fill=LINE, width=3)
    chores = ["Make my bed", "Put toys away", "Feed the pet", "Set the table", "Water the plants", "Tidy my room", "Help with laundry"]
    days = ["M", "T", "W", "T", "F", "S", "S"]
    x0, y0 = M+760, 680; cw = (W-M-x0)//7
    for i, day in enumerate(days):
        d.text((x0+i*cw+cw//2-22, y0), day, font=f(FB, 58), fill=acc)
    y = y0+140
    for chore in chores:
        card(d, [M, y, W-M, y+290])
        d.text((M+55, y+105), chore, font=f(FB, 56), fill=INK)
        for i in range(7):
            cx = x0+i*cw+cw//2; cy = y+145
            d.rounded_rectangle([cx-52, cy-52, cx+52, cy+52], 20, outline=acc, width=6)
        y += 335
    card(d, [M, y, W-M, y+240], (255, 251, 235))
    label(d, M+55, y+40, "My reward when the week is done", acc)
    lines(d, M+55, y+190, W-2*M-110, 1)
    footer(d); return im

def main_sight():
    acc = (0, 150, 199); im, d = page(acc)
    header(d, "Sight Words Flashcards", "Cut out the cards. Read, say, repeat!", acc)
    words = ["the", "and", "is", "you", "that", "it", "he", "was", "for", "on", "are", "with"]
    cols, rows = 3, 4
    cw = (W-2*M-(cols-1)*40)//cols; ch = 520; x0, y0 = M, 560
    for i, w in enumerate(words):
        x = x0+(i%cols)*(cw+40); y = y0+(i//cols)*(ch+40)
        d.rounded_rectangle([x, y, x+cw, y+ch], 40, fill=(240, 249, 253), outline=acc, width=5)
        tw = d.textlength(w, font=f(FB, 150))
        d.text((x+(cw-tw)/2, y+ch//2-95), w, font=f(FB, 150), fill=INK)
    footer(d); return im

def main_baby():
    acc = (255, 92, 171); im, d = page(acc)
    header(d, "Baby Shower Games", "Sweet games for the mom-to-be celebration.", acc)
    card(d, [M, 540, W-M, 1500], (253, 242, 248))
    label(d, M+55, 600, "Game 1 — Baby predictions", acc)
    items = ["Date of birth:", "Time of birth:", "Weight:", "Length:", "Hair color:", "Eye color:", "First word will be:", "Looks like:"]
    y = 760
    for it in items:
        d.text((M+55, y), it, font=f(FR, 56), fill=INK)
        d.line([M+720, y+68, W-M-55, y+68], fill=LINE, width=3)
        y += 95
    card(d, [M, 1580, W-M, 2450])
    label(d, M+55, 1640, "Game 2 — Wishes for baby", acc)
    lines(d, M+55, 1860, W-2*M-110, 4, 150)
    card(d, [M, 2530, W-M, 3060], (255, 251, 235))
    label(d, M+55, 2590, "Advice for the new parents", (214, 150, 0))
    lines(d, M+55, 2800, W-2*M-110, 2, 140)
    footer(d); return im

def main_content():
    acc = (16, 24, 48); im, d = page(acc)
    header(d, "Social Media Content Planner", "Plan a week of posts in one calm sitting.", (0, 150, 199))
    d.text((M, 470), "Week of:", font=f(FS, 52), fill=INK)
    d.line([M+300, 540, M+980, 540], fill=LINE, width=3)
    d.text((M+1080, 470), "Platform:", font=f(FS, 52), fill=INK)
    d.line([M+1400, 540, W-M, 540], fill=LINE, width=3)
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    y = 640
    for day in days:
        card(d, [M, y, W-M, y+300])
        d.text((M+55, y+38), day, font=f(FB, 58), fill=(0, 150, 199))
        d.text((W-M-620, y+48), "Posted", font=f(FR, 48), fill=MUT)
        d.rounded_rectangle([W-M-130, y+44, W-M-62, y+112], 14, outline=(0, 150, 199), width=5)
        lines(d, M+55, y+230, W-2*M-110, 1)
        y += 345
    footer(d); return im

def main_pet():
    acc = (16, 150, 105); im, d = page(acc)
    header(d, "Pet Care Planner", "Happy pet, organized human.", acc)
    fields = [("Pet name:", M+340), ("Breed:", M+1280)]
    d.text((M, 470), "Pet name:", font=f(FS, 52), fill=INK)
    d.line([M+340, 540, M+980, 540], fill=LINE, width=3)
    d.text((M+1080, 470), "Breed:", font=f(FS, 52), fill=INK)
    d.line([M+1280, 540, W-M, 540], fill=LINE, width=3)
    d.text((M, 610), "Birthday:", font=f(FS, 52), fill=INK)
    d.line([M+340, 680, M+980, 680], fill=LINE, width=3)
    d.text((M+1080, 610), "Vet:", font=f(FS, 52), fill=INK)
    d.line([M+1280, 680, W-M, 680], fill=LINE, width=3)
    y = table(d, 800, ["Care task", "How often", "Last done", "Next due"], 8, 170,
              ["Vaccinations", "Flea & tick", "Deworming", "Grooming", "Nail trim", "Dental check", "Weight check", "Food reorder"])
    y += 60
    card(d, [M, y, W-M, y+520], (240, 253, 246))
    label(d, M+55, y+45, "Favorite things & notes", acc)
    lines(d, M+55, y+260, W-2*M-110, 2, 150)
    footer(d); return im

def main_valentine():
    acc = (230, 0, 126); im, d = page(acc)
    header(d, "Valentine's Love Notes", "Cut out, write from the heart, share the love.", acc)
    notes = ["You are loved", "Be mine", "Sweetheart", "You + Me", "Hugs & kisses", "Forever yours", "Love you lots", "My favorite"]
    cols, rows = 2, 4
    cw = (W-2*M-(cols-1)*40)//cols; ch = 560; x0, y0 = M, 560
    for i, t in enumerate(notes):
        x = x0+(i%cols)*(cw+40); y = y0+(i//cols)*(ch+40)
        d.rounded_rectangle([x, y, x+cw, y+ch], 44, fill=(253, 242, 248), outline=acc, width=5)
        # heart
        cx, cy, r = x+cw//2, y+170, 78
        d.ellipse([cx-r, cy-r, cx, cy+r//2], fill=acc)
        d.ellipse([cx, cy-r, cx+r, cy+r//2], fill=acc)
        d.polygon([(cx-r+8, cy+10), (cx+r-8, cy+10), (cx, cy+r+70)], fill=acc)
        tw = d.textlength(t, font=f(FB, 78))
        d.text((x+(cw-tw)/2, y+360), t, font=f(FB, 78), fill=INK)
        d.line([x+90, y+500, x+cw-90, y+500], fill=LINE, width=3)
    footer(d); return im

# ---------------- extras (8 per design) ----------------
META = {
 "90-day-reset-planner": ("90-Day Reset Planner", "Three goals. Twelve weeks. One fresh start.", (124,92,220), main_90day),
 "debt-payoff-tracker": ("Debt Payoff Tracker", "Every payment brings freedom closer.", (16,150,105), main_debt),
 "workout-log-fitness-tracker": ("Workout Log & Fitness Tracker", "Stronger every week, one session at a time.", (230,0,126), main_workout),
 "reading-log-book-tracker": ("Reading Log & Book Tracker", "Every book leaves a little magic behind.", (180,120,40), main_reading),
 "kids-chore-chart": ("Kids Chore Chart", "Helping at home feels great.", (240,140,0), main_chore),
 "sight-words-flashcards": ("Sight Words Flashcards", "Read, say, repeat — 48 words to master.", (0,150,199), main_sight),
 "baby-shower-games": ("Baby Shower Games", "Sweet games for the celebration.", (255,92,171), main_baby),
 "social-media-content-planner": ("Social Media Content Planner", "Plan a week of posts in one calm sitting.", (0,150,199), main_content),
 "pet-care-planner": ("Pet Care Planner", "Happy pet, organized human.", (16,150,105), main_pet),
 "valentines-love-notes": ("Valentine's Day Love Notes", "Cut out, write from the heart, share the love.", (230,0,126), main_valentine),
}

C = {
"90-day-reset-planner":[
 ("check","Week 1 Reset Checklist","Start small, start today",["Clear one drawer","Plan 3 healthy meals","Walk 20 minutes daily","Check bank balance","Set a sleep time","Tell a friend your goals","Schedule weekly review","Celebrate day 7"]),
 ("table","Weekly Review","Twelve weeks, one honest look",["Week","Win of the week","Lesson","Next focus"]),
 ("grid","90-Day Habit Grid","Color a square every day you show up",90),
 ("lines","What Got in the Way?","Honest days teach the most",["This week was hard because","Next week I will","I need help with"]),
 ("check","Healthy Reset Ideas","Pick one per week",["Drink water before coffee","Vegetables at lunch","No screens after 10 pm","Stretch in the morning","Cook at home 5 nights","10,000 steps on Saturday","Protein at breakfast","Lights out by 11 pm"]),
 ("table","Money Reset Tracker","Small savings, big calm",["Week","Saved","Spent less on","Balance"]),
 ("lines","Letter to Day-90 Me","Read it when you finish",["Dear future me,","I am proud that","Keep going with"]),
 ("notes","Reset Notes & Ideas","Everything else",[])],
"debt-payoff-tracker":[
 ("table","Monthly Payment Log","Every payment, recorded",["Date","Debt","Amount","New balance"]),
 ("check","Ways to Find Extra Money","Tick each one you try",["Sell unused items","Cancel one subscription","No-spend weekend","Cook from pantry","Ask for a raise / extra shift","Compare insurance","Use cashback rewards","Return unused purchases"]),
 ("grid","Debt-Free Countdown","Color a box for every $50 paid",60),
 ("lines","My Debt-Free Why","Read this on hard days",["I want to be debt-free because","First thing I will do","I will celebrate by"]),
 ("table","Bill Calendar","Due dates at a glance",["Bill","Due date","Amount","Paid"]),
 ("check","No-Spend Challenge Week","Seven days, zero extras",["Day 1: pack lunch","Day 2: free fun only","Day 3: shop your pantry","Day 4: walk, don't drive","Day 5: library day","Day 6: home movie night","Day 7: review & celebrate","Bonus: sell one item"]),
 ("lines","Negotiation Notes","Calls that save money",["Company & date","What I asked","Result"]),
 ("notes","Money Notes","Wins and lessons",[])],
"workout-log-fitness-tracker":[
 ("table","Weekly Workout Plan","Plan it, then do it",["Day","Workout","Time","Done"]),
 ("grid","30-Day Movement Challenge","Color a day you moved your body",30),
 ("table","Body Measurements","Once a month is enough",["Date","Weight","Waist","Notes"]),
 ("check","Beginner Workout Ideas","No equipment needed",["20-minute walk","Bodyweight squats","Wall push-ups","Glute bridges","Standing march","Chair dips","Bird-dog core","Gentle stretching"]),
 ("lines","Personal Records","Stronger than yesterday",["Exercise","Best so far","Date"]),
 ("table","Water & Steps Log","Daily healthy basics",["Day","Water glasses","Steps","Sleep hours"]),
 ("check","Recovery Checklist","Rest is training too",["Stretch 10 minutes","Protein-rich meal","Early night","Foam roll / massage","Rest day walk","Hydrate well","Plan next session","Celebrate progress"]),
 ("notes","Fitness Notes","How it felt, what is next",[])],
"reading-log-book-tracker":[
 ("grid","Reading Challenge: 30 Books","Color a book for every finish",30),
 ("lines","Books I Want to Read","The ever-growing list",["Next up","Recommended by a friend","A classic I missed"]),
 ("table","Monthly Reading Summary","Pages and favorites",["Month","Books","Pages","Favorite"]),
 ("check","Reading Challenge Ideas","Stretch your shelf",["A book from another country","A biography","A book over 400 pages","A childhood favorite","A book of poems","A mystery","A book a friend loves","A book published this year"]),
 ("lines","Book Review Page","Your thoughts, kept forever",["Title & author","What I loved","Who should read it"]),
 ("labels","Book Club Cards","Cut out for your club",["Best Quote","Discussion Q","5 Stars!","Book Club Pick","Next Meeting","Bring Snacks","My Rating","Favorite Character","Plot Twist!","Loved It","Reading Buddy","Book Club"]),
 ("lines","Favorite Authors","And their best books",["Author 1","Author 2","Author 3"]),
 ("notes","Reading Notes","Quotes and ideas",[])],
"kids-chore-chart":[
 ("check","Morning Routine Chart","Start the day like a star",["Wake up & smile","Make my bed","Get dressed","Eat breakfast","Brush teeth","Pack my bag","Shoes on","Out the door on time"]),
 ("check","Bedtime Routine Chart","Calm evenings, happy mornings",["Tidy my room","Bath or shower","Pajamas on","Brush teeth","Story time","Hug goodnight","Lights out","Sleep tight"]),
 ("grid","Star Reward Tracker","Color a star for every great day",30),
 ("labels","Chore Cards to Cut Out","Pick a card, do the job",["Make Bed","Feed Pet","Tidy Toys","Set Table","Water Plants","Sort Laundry","Wipe Table","Put Shoes Away","Help Cook","Read Aloud","Be Kind","Super Helper"]),
 ("lines","My Weekly Goal","One thing to practice",["This week I will","I did it on","I feel"]),
 ("check","Kindness Checklist","Small acts, big heart",["Say please & thank you","Share a toy","Help a friend","Compliment someone","Hug family","Draw a picture for someone","Clean up without asking","Smile at a neighbor"]),
 ("table","Allowance Tracker","Saving for something special",["Week","Earned","Saved","Spent on"]),
 ("notes","Parent Notes & Praise","Celebrate the effort",[])],
"sight-words-flashcards":[
 ("labels","Sight Words Set 2","Cut out and practice",["as","I","his","they","be","at","one","have","this","from","or","had"]),
 ("labels","Sight Words Set 3","Keep going, superstar",["by","hot","word","but","what","some","we","can","out","other","were","all"]),
 ("labels","Sight Words Set 4","Almost there",["there","when","up","use","your","how","said","an","each","she","which","their"]),
 ("check","Words I Can Read","Tick each word you master",["the / and / is","you / that / it","he / was / for","on / are / with","as / I / his","they / be / at","one / have / this","from / or / had"]),
 ("grid","Reading Star Chart","Color a star per practice session",30),
 ("lines","Write the Word","Copy three words each day",["Word 1","Word 2","Word 3"]),
 ("check","Fun Ways to Practice","Games that teach",["Flashcard race","Word hunt in a book","Write words in sand","Matching pairs game","Read to a teddy","Word bingo","Hide & seek cards","Speed reading timer"]),
 ("notes","Teacher / Parent Notes","Progress and praise",[])],
"baby-shower-games":[
 ("check","Baby Bingo","Mark gifts as they are opened",["Onesie","Bottle","Blanket","Diapers","Pacifier","Toy","Book","Hat"]),
 ("lines","Guess the Baby Food","Taste, guess, laugh",["Flavor 1","Flavor 2","Flavor 3"]),
 ("table","Price Is Right: Baby Edition","Guess the price",["Item","My guess","Real price","Points"]),
 ("labels","Advice Cards for Mom","Cut out and collect",["Sleep When Baby Sleeps","You Got This","Trust Yourself","Ask for Help","Enjoy Snuggles","Take Photos","Be Patient","Love Wins","Rest Mama","One Day at a Time","You Are Enough","Welcome Baby"]),
 ("check","Who Knows Mom Best?","Circle your answers together",["Mom's favorite food","Mom's dream vacation","Mom's first job","Mom's favorite song","Mom's hidden talent","Mom's coffee order","Mom's childhood pet","Mom's happy place"]),
 ("lines","Name Suggestions","Help pick the perfect name",["Girl names","Boy names","Meaning I love"]),
 ("table","Diaper Raffle Tickets","Name and phone, good luck",["Name","Phone","Ticket #","Winner"]),
 ("notes","Shower Memories","Sweet moments to keep",[])],
"social-media-content-planner":[
 ("table","Monthly Content Calendar","Themes for the month",["Week","Theme","Goal","Best post"]),
 ("check","Content Ideas Bank","Never stare at a blank screen",["Behind the scenes","Customer review","How it is made","Quick tip / tutorial","Before & after","FAQ answer","Meet the maker","Sale announcement"]),
 ("lines","Caption & Hashtag Bank","Words that work",["Best caption","Hashtag set 1","Hashtag set 2"]),
 ("table","Post Performance Log","Learn what your audience loves",["Date","Post","Likes","Saves / shares"]),
 ("check","Photo Shoot Checklist","Batch your content",["Clean background","Natural light","Props ready","Outfits / products","Shot list","Charge phone","Tripod set","Edit & schedule"]),
 ("lines","Brand Voice Notes","Sound like you, every time",["Words we use","Words we avoid","Our promise"]),
 ("grid","30-Day Posting Challenge","Color a day you posted",30),
 ("notes","Content Notes & Ideas","Sparkles for later",[])],
"pet-care-planner":[
 ("table","Vet Visit Log","Health history in one place",["Date","Reason","Treatment","Cost"]),
 ("check","Daily Pet Routine","Happy, healthy days",["Fresh water","Breakfast","Walk / playtime","Training practice","Brush coat","Clean litter / cage","Dinner","Cuddle time"]),
 ("grid","Walk & Play Tracker","Color a day you played together",30),
 ("lines","Food & Treats Notes","What your pet loves",["Favorite food","Treats","Allergies / avoid"]),
 ("table","Pet Expenses Log","Budget for your best friend",["Date","Item","Cost","Notes"]),
 ("check","Pet Sitter Instructions","Everything they need",["Feeding times","Walk route","Favorite toy","Vet phone","Emergency contact","House rules","Medicine notes","Thank you note"]),
 ("lines","Training Progress","Good pet, proud human",["Skill learned","Working on","Best trick"]),
 ("notes","Pet Memories","Moments to treasure",[])],
"valentines-love-notes":[
 ("labels","Valentine Gift Tags","Tie onto sweet gifts",["For You","With Love","Be Mine","Sweet Treat","XOXO","Love You","My Valentine","Hugs","Kisses","Forever","Sweetheart","Adore You"]),
 ("lines","Love Letter Page","Say it all, from the heart",["Dear","I love you because","Forever yours"]),
 ("check","Date Night Ideas","Pick one together",["Cook dinner together","Stargazing walk","Home movie night","Picnic in the park","Bake something sweet","Dance in the kitchen","Write love notes","Sunset drive"]),
 ("labels","Classroom Valentine Cards","For kids to share",["You Are Kind","Great Friend","You Rock","Super Star","Be My Valentine","You Are Sweet","Best Classmate","Happy Valentine's","You Shine","Cool Kid","Thank You","Friends Forever"]),
 ("lines","Reasons I Love You","List them all",["Reason 1","Reason 2","Reason 3"]),
 ("grid","14 Days of Kindness","Color a day you spread love",14),
 ("check","Valentine Party Checklist","Celebrate in style",["Send invitations","Bake heart cookies","Decorate with hearts","Make a playlist","Photo corner","Sweet drinks","Love notes station","Party favors"]),
 ("notes","Valentine Memories","Keep the sweet moments",[])],
}

def cover(slug):
    title, sub, acc, _ = META[slug]
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    cols = [(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
    for i, c in enumerate(cols): d.rectangle([i*W//4, 0, (i+1)*W//4, 26], fill=c)
    d.text((M, 300), "FREE PRINTABLE", font=f(FB, 64), fill=acc)
    y = 430
    for line in textwrap.wrap(title, 16):
        d.text((M, y), line, font=f(FB, 170), fill=(255,255,255)); y += 205
    y += 30
    for line in textwrap.wrap(sub, 34):
        d.text((M, y), line, font=f(FR, 72), fill=(190,200,215)); y += 96
    d.rounded_rectangle([M, y+60, M+760, y+230], 40, fill=acc)
    d.text((M+70, y+105), "10 PAGES · FREE", font=f(FB, 72), fill=(255,255,255))
    prev = META[slug][3]().resize((1050, 1359))
    im.paste(prev, (W-M-1050, 1500))
    d.text((M, H-300), "digitalprinting.shop", font=f(FB, 64), fill=(255,255,255))
    d.text((M, H-210), "Print at home · US Letter PDF", font=f(FB, 56), fill=(190,200,215))
    d.text((M, H-130), "Free for personal use", font=f(FR, 50), fill=(160,170,190))
    return im

def extra_page(slug, idx, spec):
    kind, title, sub, items = spec; acc = META[slug][2]
    im, d = page(acc); header(d, title, sub, acc)
    if kind == "check":
        y = 580
        for it in items:
            card(d, [M, y, W-M, y+250])
            d.rounded_rectangle([M+55, y+88, M+127, y+160], 16, outline=acc, width=6)
            d.text((M+180, y+92), it, font=f(FR, 58), fill=INK); y += 300
    elif kind == "lines":
        y = 580
        for it in items:
            h = 760
            card(d, [M, y, W-M, y+h]); label(d, M+55, y+50, it, acc)
            lines(d, M+55, y+250, W-2*M-110, 3, 150); y += h+60
    elif kind == "table":
        table(d, 580, items, 14, 160)
    elif kind == "grid":
        n = items; cols = 6 if n <= 60 else 9; rows = (n+cols-1)//cols
        cw = (W-2*M-(cols-1)*36)//cols; ch = min(380, (H-1000)//rows-36); gx, gy = M, 600
        for i in range(n):
            x = gx+(i%cols)*(cw+36); y = gy+(i//cols)*(ch+36)
            card(d, [x, y, x+cw, y+ch], (248,250,252))
            d.text((x+24, y+16), str(i+1), font=f(FB, 44), fill=acc)
            r = min(58, cw//4)
            cy = y+ch-r-28
            d.ellipse([x+cw//2-r, cy-r, x+cw//2+r, cy+r], outline=acc, width=6)
    elif kind == "labels":
        cols = 3; cw = (W-2*M-(cols-1)*40)//cols; rows = (len(items)+cols-1)//cols
        ch = min(560, (H-900)//rows-36); x0, y0 = M, 580
        for i, t in enumerate(items):
            x = x0+(i%cols)*(cw+40); y = y0+(i//cols)*(ch+36)
            cx, cy, r = x+cw//2, y+ch//2, min(cw, ch)//2-16
            d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=acc, width=7)
            d.ellipse([cx-r+26, cy-r+26, cx+r-26, cy+r-26], outline=acc, width=3)
            size = 72
            while d.textlength(t, font=f(FB, size)) > 2*r-90 and size > 36: size -= 6
            tw = d.textlength(t, font=f(FB, size))
            d.text((cx-tw/2, cy-size//2-8), t, font=f(FB, size), fill=acc)
    elif kind == "notes":
        y = 580
        for i in range(4):
            card(d, [M, y, W-M, y+560]); lines(d, M+55, y+180, W-2*M-110, 3, 140); y += 620
    footer(d)
    d.text((W//2-30, H-210), str(idx), font=f(FR, 44), fill=MUT)
    return im

def cover_pin(slug):
    title, sub, acc, _ = META[slug]
    im = Image.new("RGB", (1000, 1500), NAVY); d = ImageDraw.Draw(im)
    cols = [(0,169,224),(230,0,126),(255,210,0),(42,50,63)]
    for i, c in enumerate(cols): d.rectangle([i*250, 0, (i+1)*250, 12], fill=c)
    d.text((60, 64), "FREE PRINTABLE", font=f(FB, 40), fill=acc)
    y = 140
    for line in textwrap.wrap("FREE " + title, 18):
        d.text((60, y), line, font=f(FB, 72), fill=(255,255,255)); y += 88
    y += 6
    for line in textwrap.wrap(sub, 36):
        d.text((60, y), line, font=f(FR, 42), fill=(190,200,215)); y += 58
    prev = META[slug][3]().resize((560, 725))
    im.paste(prev, (220, y+30))
    by = 1500-96
    d.text((60, by), "digitalprinting.shop", font=f(FB, 42), fill=(255,255,255))
    d.rounded_rectangle([640, by-16, 940, by+60], 16, fill=acc)
    d.text((672, by), "10 PAGES", font=f(FB, 42), fill=(255,255,255))
    im.save(f"{OUT}/{slug}-pin.png")

for slug in META:
    pages = [cover(slug), META[slug][3]()] + [extra_page(slug, i+3, s) for i, s in enumerate(C[slug])]
    assert len(pages) == 10, (slug, len(pages))
    pages[0].save(f"{OUT}/{slug}.pdf", "PDF", resolution=300.0, quality=82, save_all=True, append_images=pages[1:])
    pages[0].resize((850, 1100)).save(f"{OUT}/{slug}-preview.png")
    cover_pin(slug)
    print("10-page", slug)
print("batch 2026-12-28 done")
