#!/usr/bin/env python3
"""Build preview pages for digitalprinting.shop.

Catalog cards carry an inline arrow slideshow of every page, so visitors
can flip through a design right in the catalog without opening a new page,
then download the free PDF from the card. Standalone preview/<slug>.html
pages are still generated for SEO and direct links.
Re-runnable: renders page images, regenerates preview pages, index cards
and sitemap. Run after adding a design to DESIGNS below and recording its
added timestamp in ADDED_AT; the catalog is always sorted newest first, so
a newly added design automatically appears at the top.
"""
import html
import os
import subprocess
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://digitalprinting.shop"

# slug, title, tag, color, short description, what's inside (10-page sets)
DESIGNS = [
    ("focus-day-planner", "Focus Day Planner", "Productivity", "#35bdf0",
     "An ADHD-friendly one-page planner: top 3 priorities, quick wins and a brain dump box. Zero overwhelm.", None),
    ("sinking-funds-tracker", "Sinking Funds Tracker", "Money", "#2ecc8f",
     "Save a little each payday for emergencies, holidays, car repairs and more. Color a box as you save.", None),
    ("weekly-meal-planner", "Weekly Meal Planner", "Home", "#ff5cab",
     "Plan dinners once, shop once. Seven days of meals plus a grocery checklist on a single page.", None),
    ("30-day-habit-tracker", "30-Day Habit Tracker", "Wellness", "#a78bfa",
     "Small steps daily beat big plans someday. Track one habit for 30 days and earn your reward.", None),
    ("kids-reward-chart", "Kids Reward Chart", "Kids", "#ffb02e",
     "Stars for brushing teeth, reading, tidying up and being kind. A full week of good habits.", None),
    ("small-business-order-tracker", "Order Tracker", "Small business", "#7fd4f5",
     "For small shops, crafters and market sellers: track customers, items, totals and payments.", None),
    ("monthly-budget-planner", "Monthly Budget Planner", "Money", "#2ecc8f",
     "Give every dollar a job: income, planned vs actual spending, and one money goal for the month.",
     ["Monthly budget overview", "Bill tracker", "Expense log", "No-spend challenge",
      "Debt tracker", "52-week savings challenge", "Savings goals", "Subscription tracker"]),
    ("weekly-cleaning-schedule", "Weekly Cleaning Schedule", "Home", "#35bdf0",
     "A clean home in small daily jobs, room by room. No marathon cleaning weekends.",
     ["Weekly cleaning schedule", "Daily reset checklist", "Deep-clean kitchen", "Deep-clean bathroom",
      "Declutter checklist", "Kids chore chart", "Monthly home tasks", "Cleaning supplies list"]),
    ("wedding-planning-checklist", "Wedding Planning Checklist", "Wedding", "#ff5cab",
     "Twelve months of wedding tasks, from booking the venue to the final week.",
     ["12-month checklist", "Wedding budget tracker", "Guest list", "Vendor list",
      "Seating chart", "Day-of timeline", "Honeymoon checklist", "Thank-you tracker"]),
    ("teacher-lesson-planner", "Teacher Lesson Planner", "Classroom", "#a78bfa",
     "A calm plan for the whole teaching week: daily lesson goals plus a reminders list.",
     ["Weekly lesson planner", "Class roster", "Grade tracker", "Classroom jobs",
      "Reading log", "Student notes", "Parent contact log", "Substitute notes"]),
    ("self-care-weekly-planner", "Self-Care Weekly Planner", "Wellness", "#ffb02e",
     "One kind moment a day, a mood tracker, and a gratitude note for the week.",
     ["Weekly self-care plan", "Mood tracker", "Digital detox day", "Sleep notes",
      "Daily affirmations", "Energy tracker", "Rest-day planner", "Monthly reflection"]),
    ("birthday-party-labels", "Birthday Party Labels", "Party", "#ff5cab",
     "Round party labels to cut out and stick on cups, bags and gift boxes.",
     ["Party labels", "Cupcake toppers", "Gift tags", "Party checklist",
      "Party games list", "Food labels", "Drink labels", "Thank-you tags"]),
    ("alphabet-tracing-worksheet", "Alphabet Tracing Worksheet", "Kids & classroom", "#35bdf0",
     "Trace A-Z uppercase and lowercase letters, then say each sound out loud.",
     ["Letter tracing A-Z", "Alphabet flashcards", "Beginning sounds", "Scavenger hunt",
      "Number cards", "Shape tracing", "Color words", "Name practice"]),
    ("small-business-thank-you-cards", "Thank You Cards", "Small business", "#7fd4f5",
     "Thank you cards to print, cut and tuck into every customer order.",
     ["Thank you cards", "Package stickers", "Price list", "Inventory tracker",
      "Packing checklist", "Sales log", "Market-day checklist", "Customer notes"]),
    ("new-year-2027-goals-planner", "New Year 2027 Goals Planner", "Seasonal", "#a78bfa",
     "Set goals for health, money, home and joy, plus your top 3 for the year.",
     ["2027 goals planner", "Vision board", "Letter to future me", "Bucket list",
      "Quarterly review", "Habit goals", "Money goals", "Year in review"]),
    ("pantry-jar-labels", "Pantry Jar Labels", "Stickers & labels", "#2ecc8f",
     "Clean labels for jars, bins and baskets, from flour to spices.",
     ["Pantry jar labels", "Spice labels", "Fridge labels", "Pantry inventory",
      "Baking labels", "Freezer labels", "Blank labels", "Expiry tracker"]),
    ("family-bingo-game", "Family Bingo Game", "Games", "#ffb02e",
     "Spot it, mark it, first line wins. Bingo cards for family game night.",
     ["Bingo card 1", "Bingo cards 2-4", "Scavenger hunt", "Road-trip hunt",
      "Score cards", "Call sheet", "Winner certificates", "Game-night checklist"]),
    ("gratitude-journal-page", "Gratitude Journal Page", "Faith & journaling", "#e0a458",
     "Three good things, a kind moment, and a prayer or hope for tomorrow.",
     ["Gratitude journal page", "Morning page", "Evening page", "30 days of gratitude",
      "Kindness challenge", "Prayer journal", "Weekly reflection", "Blessings list"]),
    ("2027-global-calendar-atlas", "2027 Global Calendar — Atlas", "Calendar", "#35bdf0",
     "A clean global 2027 calendar for anywhere in the world: Monday-start weeks, week numbers, no holidays, just dates.",
     ["Cover with year at a glance", "January–December 2027", "Monday-start weeks + week numbers", "Notes on every month"]),
    ("2027-global-calendar-terra", "2027 Global Calendar — Terra", "Calendar", "#c96f4a",
     "A warm, calm global 2027 calendar: Monday-start weeks and clean dates with no holidays marked.",
     ["Cover with year at a glance", "January–December 2027", "Monday-start weeks", "Notes on every month"]),
    # Weekly batch 2026-12-28
    ("90-day-reset-planner", "90-Day Reset Planner", "Planner", "#a78bfa",
     "Three goals, twelve weeks, one fresh start: weekly reviews, a 90-day habit grid and a money reset tracker.",
     ["90-day goals page", "Week 1 reset checklist", "Weekly review", "90-day habit grid",
      "Healthy reset ideas", "Money reset tracker", "Letter to day-90 me", "Reset notes"]),
    ("debt-payoff-tracker", "Debt Payoff Tracker", "Money", "#2ecc8f",
     "List every debt, log every payment and color your way to debt-free, $50 at a time.",
     ["Debt payoff tracker", "Monthly payment log", "Ways to find extra money", "Debt-free countdown",
      "My debt-free why", "Bill calendar", "No-spend challenge week", "Money notes"]),
    ("workout-log-fitness-tracker", "Workout Log & Fitness Tracker", "Wellness", "#ff5cab",
     "Log workouts, plan your week, track measurements, water and steps — stronger every week.",
     ["Workout log", "Weekly workout plan", "30-day movement challenge", "Body measurements",
      "Beginner workout ideas", "Personal records", "Water & steps log", "Recovery checklist"]),
    ("reading-log-book-tracker", "Reading Log & Book Tracker", "Journaling", "#e0a458",
     "Track every book, rate your reads, keep favorite quotes and join a 30-book challenge.",
     ["Reading log", "30-book challenge", "Books I want to read", "Monthly reading summary",
      "Reading challenge ideas", "Book review page", "Book club cards", "Favorite authors"]),
    ("kids-chore-chart", "Kids Chore Chart", "Kids", "#ffb02e",
     "A weekly chore chart with morning and bedtime routines, star rewards and kindness checklist.",
     ["Kids chore chart", "Morning routine chart", "Bedtime routine chart", "Star reward tracker",
      "Chore cards to cut out", "My weekly goal", "Kindness checklist", "Allowance tracker"]),
    ("sight-words-flashcards", "Sight Words Flashcards", "Kids & classroom", "#35bdf0",
     "48 sight word flashcards to cut out and practice, plus games and a reading star chart.",
     ["Sight words set 1", "Sight words sets 2-4", "Words I can read checklist", "Reading star chart",
      "Write the word practice", "Fun ways to practice", "Teacher / parent notes"]),
    ("baby-shower-games", "Baby Shower Games", "Party", "#ff5cab",
     "Baby predictions, wishes for baby, bingo, advice cards and more sweet shower games.",
     ["Baby predictions & wishes", "Baby bingo", "Guess the baby food", "Price is right: baby edition",
      "Advice cards for mom", "Who knows mom best", "Name suggestions", "Diaper raffle tickets"]),
    ("social-media-content-planner", "Social Media Content Planner", "Small business", "#7fd4f5",
     "Plan a week of posts in one sitting, with a content ideas bank and performance log.",
     ["Weekly content planner", "Monthly content calendar", "Content ideas bank", "Caption & hashtag bank",
      "Post performance log", "Photo shoot checklist", "30-day posting challenge", "Content notes"]),
    ("pet-care-planner", "Pet Care Planner", "Pets", "#2ecc8f",
     "Vaccinations, vet visits, daily routine, expenses and pet sitter instructions in one planner.",
     ["Pet care planner", "Vet visit log", "Daily pet routine", "Walk & play tracker",
      "Food & treats notes", "Pet expenses log", "Pet sitter instructions", "Training progress"]),
    ("valentines-love-notes", "Valentine's Day Love Notes", "Seasonal", "#ff5cab",
     "Love notes and gift tags to cut out, a love letter page, date night ideas and classroom cards.",
     ["Valentine's love notes", "Gift tags", "Love letter page", "Date night ideas",
      "Classroom valentine cards", "Reasons I love you", "14 days of kindness", "Party checklist"]),
]

# Explicit added timestamp (Asia/Jakarta) per design. The catalog sorts by
# this, newest first; designs added in the same batch keep their DESIGNS
# order. When adding a design, add its slug here with the current time so
# it lands at the top of the catalog automatically.
ADDED_AT = {
    # First batch, 2026-12-26 midday
    "focus-day-planner": "2026-12-26T12:01+07:00",
    "sinking-funds-tracker": "2026-12-26T12:01+07:00",
    "weekly-meal-planner": "2026-12-26T12:01+07:00",
    "30-day-habit-tracker": "2026-12-26T12:01+07:00",
    "kids-reward-chart": "2026-12-26T12:01+07:00",
    "small-business-order-tracker": "2026-12-26T12:01+07:00",
    # 10-page batch, 2026-12-26 afternoon
    "monthly-budget-planner": "2026-12-26T15:44+07:00",
    "weekly-cleaning-schedule": "2026-12-26T15:44+07:00",
    "wedding-planning-checklist": "2026-12-26T15:44+07:00",
    "teacher-lesson-planner": "2026-12-26T15:44+07:00",
    "self-care-weekly-planner": "2026-12-26T15:44+07:00",
    "birthday-party-labels": "2026-12-26T15:44+07:00",
    "alphabet-tracing-worksheet": "2026-12-26T15:44+07:00",
    "small-business-thank-you-cards": "2026-12-26T15:44+07:00",
    "new-year-2027-goals-planner": "2026-12-26T15:44+07:00",
    "pantry-jar-labels": "2026-12-26T15:44+07:00",
    "family-bingo-game": "2026-12-26T15:44+07:00",
    "gratitude-journal-page": "2026-12-26T15:44+07:00",
    # 2027 global calendars (Monday-start, no holidays), 2026-12-26
    "2027-global-calendar-atlas": "2026-12-26T16:42+07:00",
    "2027-global-calendar-terra": "2026-12-26T16:42+07:00",
    # Weekly batch 2026-12-28
    "90-day-reset-planner": "2026-12-28T10:09+07:00",
    "debt-payoff-tracker": "2026-12-28T10:09+07:00",
    "workout-log-fitness-tracker": "2026-12-28T10:09+07:00",
    "reading-log-book-tracker": "2026-12-28T10:09+07:00",
    "kids-chore-chart": "2026-12-28T10:09+07:00",
    "sight-words-flashcards": "2026-12-28T10:09+07:00",
    "baby-shower-games": "2026-12-28T10:09+07:00",
    "social-media-content-planner": "2026-12-28T10:09+07:00",
    "pet-care-planner": "2026-12-28T10:09+07:00",
    "valentines-love-notes": "2026-12-28T10:09+07:00",
}


def catalog_designs():
    """Designs newest first. Python's sort is stable, so designs sharing a
    timestamp keep their DESIGNS order within the batch."""
    missing = [d[0] for d in DESIGNS if d[0] not in ADDED_AT]
    if missing:
        raise RuntimeError("Missing ADDED_AT timestamp for: " + ", ".join(missing))
    return sorted(DESIGNS, key=lambda d: ADDED_AT[d[0]], reverse=True)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}body{font-family:Manrope,system-ui,sans-serif;background:#0b0e13;color:#f4f6f8;line-height:1.55}
.cmyk{display:flex;height:6px}.cmyk i{flex:1}.c{background:#00a9e0}.m{background:#e6007e}.y{background:#ffd200}.k{background:#2a323f}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}header{padding:64px 0 40px;text-align:center}
.badge{display:inline-block;background:#13202e;color:#7fd4f5;border:1px solid #1f3a4d;padding:6px 14px;border-radius:999px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
h1{font-size:clamp(34px,6vw,58px);font-weight:800;line-height:1.08;margin:20px 0 14px}
h1 span{background:linear-gradient(90deg,#00a9e0,#e6007e,#ffd200);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:#9aa6b5;font-size:18px;max-width:640px;margin:0 auto}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:26px;padding:34px 0 10px}
.card{background:#11161f;border:1px solid rgba(255,255,255,.1);border-radius:20px;overflow:hidden;display:flex;flex-direction:column}
.card img{width:100%;display:block;background:#fff}.body{padding:20px 22px 24px;display:flex;flex-direction:column;gap:8px;flex:1}
.tag{font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}h2{font-size:21px;font-weight:800}
p{color:#9aa6b5;font-size:15px;flex:1}.btn{display:inline-block;text-align:center;background:#00a9e0;color:#04121c;font-weight:800;padding:13px 18px;border-radius:12px;text-decoration:none;margin-top:10px}
.btn:hover{background:#35bdf0}section.info{padding:22px 0}.box{background:#11161f;border:1px solid rgba(255,255,255,.1);border-radius:20px;padding:30px}
.box h2{margin-bottom:10px}footer{border-top:1px solid rgba(255,255,255,.1);padding:34px 0 44px;color:#9aa6b5;font-size:14px;text-align:center;margin-top:30px}
footer a,.box a{color:#7fd4f5;text-decoration:none}
.card a.cover{display:block}.card h2 a{color:#f4f6f8;text-decoration:none}.card h2 a:hover{color:#7fd4f5}
.pages{font-size:13px;font-weight:700;color:#7fd4f5}
.back{display:inline-block;margin:28px 0 6px;color:#7fd4f5;text-decoration:none;font-weight:700}
.preview-head{padding:10px 0 6px}.preview-head h1{font-size:clamp(30px,5vw,46px);margin:14px 0 10px}
.meta{color:#9aa6b5;font-size:15px;margin:8px 0 4px}.meta b{color:#f4f6f8}
.inside{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 4px}.inside span{background:#13202e;border:1px solid #1f3a4d;color:#cfe9f7;padding:5px 12px;border-radius:999px;font-size:13px;font-weight:600}
.dl{font-size:17px;padding:16px 30px;margin:20px 0 6px}
.slideshow{position:relative;max-width:760px;margin:26px auto 6px}
.slide-viewport{overflow:hidden;border:1px solid rgba(255,255,255,.12);border-radius:16px;background:#fff}
.slide-track{display:flex;transition:transform .35s ease;touch-action:pan-y;will-change:transform}
.slide{min-width:100%}
.slide img{width:100%;display:block;background:#fff;cursor:zoom-in;-webkit-user-drag:none;user-select:none}
.arrow{position:absolute;top:50%;transform:translateY(-50%);z-index:5;width:52px;height:52px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(11,14,19,.82);color:#fff;font-size:32px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0 0 4px}
.arrow:hover{background:#00a9e0;color:#04121c}
.arrow.prev{left:12px}.arrow.next{right:12px}
@media(max-width:640px){.arrow{width:44px;height:44px;font-size:27px}.arrow.prev{left:8px}.arrow.next{right:8px}}
.slide-meta{display:flex;align-items:center;justify-content:space-between;gap:14px;margin:14px 2px 0}
.slide-count{color:#9aa6b5;font-size:15px;font-weight:700;white-space:nowrap}
.slide-count b{color:#f4f6f8}
.dots{display:flex;gap:7px;flex-wrap:wrap;justify-content:flex-end}
.dot{width:10px;height:10px;border-radius:50%;border:0;background:#2a323f;cursor:pointer;padding:0}
.dot.active{background:#00a9e0;transform:scale(1.25)}
.thumbs{display:flex;gap:10px;overflow-x:auto;padding:14px 2px 8px;scrollbar-width:thin}
.thumb{flex:0 0 64px;border:2px solid transparent;border-radius:8px;overflow:hidden;background:#fff;cursor:pointer;padding:0;opacity:.55}
.thumb img{width:100%;display:block}
.thumb.active{border-color:#00a9e0;opacity:1}
#lightbox{position:fixed;inset:0;background:rgba(4,8,13,.94);display:none;align-items:center;justify-content:center;z-index:50;cursor:zoom-out;padding:18px}
#lightbox.open{display:flex}#lightbox img{max-width:100%;max-height:100%;border-radius:8px;background:#fff}
.more{padding:14px 0 4px}.more a{color:#7fd4f5;text-decoration:none;font-weight:700}
.card .slideshow{margin:0;max-width:none}
.card .slide-viewport{border:0;border-bottom:1px solid rgba(255,255,255,.1);border-radius:0;aspect-ratio:900/1165}
.card .slide img{height:100%;object-fit:contain}
.card .arrow{width:42px;height:42px;font-size:27px}
.card .arrow.prev{left:8px}.card .arrow.next{right:8px}
.card .slide-meta{margin:10px 14px 0}
.card .slide-count{font-size:13px}
.card .hint{font-size:12px;color:#9aa6b5;font-weight:600}
"""

# Temporary bridge until GitHub Pages issues the TLS certificate and
# https_enforced can be turned on: on http, probe the https version first
# and redirect only if it answers, so the site never breaks while the
# certificate is still missing. Remove once https_enforced is on.
HTTPS_BRIDGE_JS = """<script>
(function(){
  if(location.protocol!=='http:')return;
  var target='https://'+location.host+location.pathname+location.search+location.hash;
  try{
    var ctrl=new AbortController();
    setTimeout(function(){ctrl.abort();},4000);
    fetch(target,{method:'HEAD',mode:'no-cors',signal:ctrl.signal})
      .then(function(){location.replace(target);})
      .catch(function(){});
  }catch(e){}
})();
</script>
"""

SLIDESHOW_JS = """
<script>
(function(){
  var lb=document.getElementById('lightbox');
  var lbi=lb?lb.querySelector('img'):null;
  if(lb)lb.addEventListener('click',function(){lb.classList.remove('open');lbi.src='';});
  document.querySelectorAll('[data-slideshow]').forEach(function(box){
    var track=box.querySelector('.slide-track');
    if(!track)return;
    var slides=track.children,total=slides.length,idx=0;
    var count=box.querySelector('.slide-count');
    var dots=box.querySelectorAll('.dot'),thumbs=box.querySelectorAll('.thumb');
    var first=true;
    function load(i){
      var im=slides[((i%total)+total)%total].querySelector('img');
      if(im&&im.dataset.src){im.src=im.dataset.src;delete im.dataset.src;}
    }
    function show(n){
      idx=((n%total)+total)%total;
      load(idx);load(idx+1);load(idx-1);
      track.style.transform='translateX(-'+(idx*100)+'%)';
      if(count)count.innerHTML='<b>'+(idx+1)+'</b> / '+total;
      dots.forEach(function(d,i){d.classList.toggle('active',i===idx);});
      thumbs.forEach(function(t,i){
        t.classList.toggle('active',i===idx);
        if(i===idx&&!first&&t.parentNode){
          var strip=t.parentNode;
          strip.scrollTo({left:t.offsetLeft-(strip.clientWidth-t.clientWidth)/2,behavior:'smooth'});
        }
      });
      first=false;
    }
    var prev=box.querySelector('.arrow.prev'),next=box.querySelector('.arrow.next');
    if(prev)prev.addEventListener('click',function(){show(idx-1);});
    if(next)next.addEventListener('click',function(){show(idx+1);});
    dots.forEach(function(d,i){d.addEventListener('click',function(){show(i);});});
    thumbs.forEach(function(t,i){t.addEventListener('click',function(){show(i);});});
    if(box.dataset.keyboard){
      document.addEventListener('keydown',function(e){
        if(e.key==='ArrowLeft')show(idx-1);
        else if(e.key==='ArrowRight')show(idx+1);
        else if(e.key==='Escape'&&lb){lb.classList.remove('open');lbi.src='';}
      });
    }
    var startX=null,startY=null,swiped=false;
    track.addEventListener('touchstart',function(e){
      startX=e.touches[0].clientX;startY=e.touches[0].clientY;swiped=false;
    },{passive:true});
    track.addEventListener('touchend',function(e){
      if(startX===null)return;
      var dx=e.changedTouches[0].clientX-startX,dy=e.changedTouches[0].clientY-startY;
      if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){swiped=true;show(idx+(dx<0?1:-1));}
      startX=null;
    },{passive:true});
    track.querySelectorAll('img').forEach(function(im){
      im.addEventListener('click',function(){
        if(swiped){swiped=false;return;}
        if(!lb)return;
        load(idx);
        lbi.src=im.src||im.dataset.src;lbi.alt=im.alt;lb.classList.add('open');
      });
    });
    show(0);
  });
})();
</script>
"""


def page_count(pdf):
    out = subprocess.check_output(["pdfinfo", pdf], text=True)
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    raise RuntimeError(pdf)


def render_pages(slug, pdf, pages):
    """Render every PDF page to preview-images/<slug>/page-NN.jpg (max 900px wide)."""
    outdir = os.path.join(ROOT, "preview-images", slug)
    os.makedirs(outdir, exist_ok=True)
    done = [os.path.join(outdir, "page-%02d.jpg" % i) for i in range(1, pages + 1)]
    if all(os.path.exists(p) and os.path.getmtime(p) >= os.path.getmtime(pdf) for p in done):
        return done
    tmp = os.path.join(outdir, "_raw")
    subprocess.check_call(["pdftoppm", "-jpeg", "-r", "110", pdf, tmp])
    raw = sorted(f for f in os.listdir(outdir) if f.startswith("_raw"))
    assert len(raw) == pages, (slug, raw, pages)
    for i, name in enumerate(raw, 1):
        src = os.path.join(outdir, name)
        im = Image.open(src).convert("RGB")
        if im.width > 900:
            im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
        im.save(done[i - 1], "JPEG", quality=78, optimize=True)
        os.remove(src)
    return done


def head(title, desc, canonical, og_image=None):
    og_img = ('<meta property="og:image" content="%s">\n' % og_image) if og_image else ""
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{HTTPS_BRIDGE_JS}<meta name="description" content="{html.escape(desc)}">
<meta name="p:domain_verify" content="50cf0720fd1754965588147f667e4011"/>
<meta name="robots" content="index, follow"><meta name="author" content="Digital Printing">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Digital Printing">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
{og_img}<meta name="twitter:card" content="summary">
<title>{html.escape(title)} | digitalprinting.shop</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="cmyk"><i class="c"></i><i class="m"></i><i class="y"></i><i class="k"></i></div>
"""


FOOTER = """<footer><div class="wrap">Digital Printing · digitalprinting.shop · <a href="mailto:hello@digitalprinting.shop">hello@digitalprinting.shop</a><br>Free printables for personal use. New designs every week.</div></footer>
</body></html>
"""


def build_preview(slug, title, tag, color, desc, inside, pages):
    page_word = "1 page" if pages == 1 else "%d pages" % pages
    meta_desc = ("Free %s printable (%s, US Letter PDF). %s Preview every page, then download free."
                 % (title, page_word, desc))
    og = "%s/preview-images/%s/page-01.jpg" % (SITE, slug)
    parts = [head("Free %s Printable — Preview & Download" % title, meta_desc,
                  "%s/preview/%s.html" % (SITE, slug), og)]
    parts.append('<div class="wrap">')
    parts.append('<a class="back" href="../">&larr; All free printables</a>')
    parts.append('<div class="preview-head">')
    parts.append('<span class="tag" style="color:%s">%s</span>' % (color, html.escape(tag)))
    parts.append("<h1>Free %s</h1>" % html.escape(title))
    parts.append('<p class="sub" style="margin:0">%s</p>' % html.escape(desc))
    parts.append('<p class="meta"><b>%s</b> · US Letter PDF · Free for personal and classroom use</p>' % page_word)
    if inside:
        parts.append('<div class="inside">%s</div>' %
                     "".join("<span>%s</span>" % html.escape(x) for x in inside))
    parts.append('<a class="btn dl" href="../printables/%s.pdf" download>Download free PDF (%s)</a>'
                 % (slug, page_word))
    if pages > 1:
        parts.append('<p class="meta">Flip through every page with the arrows or swipe sideways — '
                     'tap a page to see it bigger. Print at 100%% (actual size) on US Letter paper.</p>')
    else:
        parts.append('<p class="meta">Tap the page to see it bigger. '
                     'Print at 100%% (actual size) on US Letter paper.</p>')
    parts.append("</div>")
    parts.append('<div class="slideshow" data-slideshow data-keyboard="1">')
    parts.append('<div class="slide-viewport"><div class="slide-track">')
    for i in range(1, pages + 1):
        parts.append('<div class="slide"><img src="../preview-images/%s/page-%02d.jpg" '
                     'alt="%s printable, page %d of %d" decoding="async"></div>'
                     % (slug, i, html.escape(title), i, pages))
    parts.append("</div></div>")
    if pages > 1:
        parts.append('<button class="arrow prev" aria-label="Previous page">&#8249;</button>')
        parts.append('<button class="arrow next" aria-label="Next page">&#8250;</button>')
        dots = "".join('<button class="dot%s" aria-label="Go to page %d"></button>'
                       % (" active" if i == 1 else "", i) for i in range(1, pages + 1))
        parts.append('<div class="slide-meta"><span class="slide-count">'
                     '<b>1</b> / %d</span><span class="dots">%s</span></div>' % (pages, dots))
        thumbs = "".join(
            '<button class="thumb%s" aria-label="Preview page %d">'
            '<img src="../preview-images/%s/page-%02d.jpg" alt="" loading="lazy"></button>'
            % (" active" if i == 1 else "", i, slug, i) for i in range(1, pages + 1))
        parts.append('<div class="thumbs">%s</div>' % thumbs)
    parts.append("</div>")
    parts.append('<a class="btn dl" href="../printables/%s.pdf" download>Download free PDF (%s)</a>'
                 % (slug, page_word))
    parts.append('<p class="more"><a href="../">&larr; Browse all free printables</a></p>')
    parts.append("</div>")
    parts.append('<div id="lightbox"><img alt=""></div>')
    parts.append(SLIDESHOW_JS)
    parts.append(FOOTER)
    path = os.path.join(ROOT, "preview", slug + ".html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(parts))


def build_index(counts):
    with open(os.path.join(ROOT, "index.html")) as f:
        old = f.read()
    # keep the original SEO head (title/meta/og/keywords) verbatim, swap in new CSS
    head_old = old.split("<style>")[0]
    # refresh the temporary https bridge script (drop any previous copy)
    import re
    head_old = re.sub(r"<script>\n\(function\(\)\{\n  if\(location\.protocol.*?</script>\n",
                      "", head_old, flags=re.S)
    head_old = head_old.replace('<meta name="description">',
                                HTTPS_BRIDGE_JS + '<meta name="description">', 1) \
        if '<meta name="description">' in head_old else \
        head_old.replace('<meta name="description"',
                         HTTPS_BRIDGE_JS + '<meta name="description"', 1)
    cards = []
    for slug, title, tag, color, desc, _ in catalog_designs():
        pages = counts[slug]
        page_word = "1 page" if pages == 1 else "%d pages" % pages
        # Inline slideshow in the card: flip through every page with the
        # arrows right here in the catalog, no new page needed. Only the
        # cover loads up front; the other pages load on demand (data-src).
        slides = []
        for i in range(1, pages + 1):
            src = "preview-images/%s/page-%02d.jpg" % (slug, i)
            if i == 1:
                slides.append(
                    '<div class="slide"><img src="%s" alt="%s printable, page 1 of %d" '
                    'decoding="async"></div>' % (src, html.escape(title), pages))
            else:
                slides.append(
                    '<div class="slide"><img data-src="%s" alt="%s printable, page %d of %d" '
                    'loading="lazy" decoding="async"></div>'
                    % (src, html.escape(title), i, pages))
        show = ['<div class="slideshow" data-slideshow>',
                '<div class="slide-viewport"><div class="slide-track">',
                "".join(slides), "</div></div>"]
        if pages > 1:
            dots = "".join('<button class="dot%s" aria-label="Go to page %d"></button>'
                           % (" active" if i == 1 else "", i) for i in range(1, pages + 1))
            show.append('<button class="arrow prev" aria-label="Previous page of %s">&#8249;</button>'
                        % html.escape(title))
            show.append('<button class="arrow next" aria-label="Next page of %s">&#8250;</button>'
                        % html.escape(title))
            show.append('<div class="slide-meta"><span class="slide-count"><b>1</b> / %d</span>'
                        '<span class="dots">%s</span></div>' % (pages, dots))
        show.append("</div>")
        cards.append(
            '<article class="card">%s'
            '<div class="body"><span class="tag" style="color:%s">%s</span>'
            '<h2>%s</h2><p>%s</p>'
            '<span class="pages">%s · Free PDF</span>'
            '<a class="btn" href="printables/%s.pdf" download>Download free PDF</a>'
            '</div></article>'
            % ("".join(show), color, html.escape(tag),
               html.escape(title), html.escape(desc), page_word, slug))
    body = f"""{head_old}<style>{CSS}</style></head><body>
<div class="cmyk"><i class="c"></i><i class="m"></i><i class="y"></i><i class="k"></i></div>
<div class="wrap">
<header><span class="badge">Free PDF downloads</span>
<h1>Free printable designs<br>that make life <span>organized</span></h1>
<p class="sub">Planners, trackers and charts in US Letter PDF — flip through every page with the arrows right here, then download free and print at home in seconds. New designs added every week.</p></header>
<div class="grid">
{chr(10).join(cards)}
</div>
<section class="info"><div class="box"><h2>How it works</h2>
<p>1. Pick a design and flip through its pages with the arrows (or swipe on your phone). 2. Download the free PDF. 3. Print at 100% (actual size) on US Letter paper. All printables are free for personal and classroom use — please don't resell or redistribute the files.</p></div></section>
<section class="info"><div class="box"><h2>Want a custom design?</h2>
<p>We design printable planners, trackers and charts for creators and small businesses. Tell us what you need at <a href="mailto:hello@digitalprinting.shop">hello@digitalprinting.shop</a>.</p></div></section>
</div>
<div id="lightbox"><img alt=""></div>
{SLIDESHOW_JS}
{FOOTER}"""
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(body)


def build_sitemap():
    urls = ['  <url><loc>%s/</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>' % SITE]
    for slug, *_ in catalog_designs():
        urls.append('  <url><loc>%s/preview/%s.html</loc><changefreq>monthly</changefreq>'
                    '<priority>0.8</priority></url>' % (SITE, slug))
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "\n".join(urls) + "\n</urlset>\n")


def main():
    counts = {}
    for slug, title, tag, color, desc, inside in DESIGNS:
        pdf = os.path.join(ROOT, "printables", slug + ".pdf")
        pages = page_count(pdf)
        counts[slug] = pages
        imgs = render_pages(slug, pdf, pages)
        total_kb = sum(os.path.getsize(p) for p in imgs) // 1024
        build_preview(slug, title, tag, color, desc, inside, pages)
        print("%-36s %2d pages  preview images %4d KB" % (slug, pages, total_kb))
    build_index(counts)
    build_sitemap()
    print("index + sitemap rebuilt,", len(DESIGNS), "designs")


if __name__ == "__main__":
    main()
