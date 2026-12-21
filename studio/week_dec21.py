"""Mon Dec 21 - Sun Dec 27 2026: one post a day at 10am (IG + FB), one Story at 8:30am, one pin at 8pm. 10 weeks to sap season.
Christmas week, then Jim's New Year idea (Dec 20): "start the New Year fresh, outdoors" as a gift / goal.
Posts: gift27 last day to order (Mon) | Almanac 29 why sap runs (Tue) | Almanac 30 sugar on snow (Wed) | gift28 Christmas Eve gift card (Thu)
| xmas greeting (Fri) | Almanac 31 unwrapped a kit? start here (Sat) | Almanac 32 New Year outdoors (Sun).
Real photos only. Products shown whole. Prices and gift card amounts checked on mapletapper.com Dec 20 (gift cards $25-$200).

Facts (2+ sources each, own words):
- Why sap runs (freeze: gas-filled wood cells pull sap in and compress the gas, drawing water up; thaw: gas expands and pushes sap out;
  needs freezing nights and days above freezing, best in the 40s): see sapflow01.py (UVM Proctor / Graf et al.; Mass. Maple Producers;
  Northern Woodlands; Saint John's Univ.). Season about 4 to 6 weeks: lessons_nov23.py (MSU Ext.).
- Sugar on snow: pure maple syrup heated to about 234 F (22-28 F above the boiling point of water), poured unstirred over packed clean
  snow or shaved ice, cools into chewy taffy; traditionally served with sour/dill pickles and plain doughnuts to cut the sweetness:
  Mass. Maple Producers Assn (massmaple.org); Storey Publishing recipe (234 F); Smithsonian Magazine; Yankee Magazine 1939 (newengland.com);
  Cabot Creamery (235 F). Also called jack wax / maple taffy.
- Getting ready: opposite branching, 12 in across at 4 1/2 ft (about 38 in around), 5/16 in bit, hole 1.5-2 in deep, food-grade containers,
  tap when nights freeze and days reach the 40s, late February in southern Michigan: lessons_dec3.py and lessons_nov23.py.
- One tap gives about 10 gallons of sap, about 1 quart of syrup: lessons_nov23.py (UMaine 7036; Univ. of Minnesota Ext.).
- Business facts: Jim-confirmed only (family run; three generations tapping our Michigan family farm; lifetime guarantee on taps and tubes).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import lessons_nov16 as ln  # noqa: E402
from lessons_nov16 import (M, CR, G, R, SP, J, img, photo_box, rows, your_turn, src_line, inner, full_photo_cover, pill)  # noqa: E402
from build import C, DISPLAY, TYPE, ROOT, headline, body, preview_html, font_faces_local  # noqa: E402
from covers_v2 import PINE, SKY, NAVY, SNOW, logo_badge, tag, handle, rootdiv, data_uri  # noqa: E402
from closing import card  # noqa: E402
import gifts2_posts as g2  # noqa: E402
from gifts3_nov23 import product_cover  # noqa: E402
import stories_dec3 as st  # noqa: E402
import pins_nov16 as pn  # noqa: E402

ln.WEEKS = 10
WEEKS = 10
P = lambda *a: os.path.join(ROOT, "photos", *a)
PR = lambda n: P("products", n)
JIMP = lambda n: "file://" + P("jim", n)
PROD = lambda n: "file://" + P("products", n)

TAP_BUCKET = JIMP("bucket_tubing_tap.jpg")
JUG_BLUE = JIMP("milk_jug_tubing_blue.jpg")
JUG = JIMP("milk_jug_tubing.jpg")
SNOW_JUGS = PROD("kids_kit_snow_jugs.jpg")
LONE_TREE = J("IMG_2638_tree_tall.jpg")
BRANCHES = J("IMG_2643_branches_sky.jpg")
TRUNKS = J("IMG_2607_looking_up_trunks.jpg")


def gift_slides(p, deadline):
    g2.DEADLINE = deadline
    return [p["cover"](), g2.mid(p), card(p["close"], 1080, 1350)]


# ---------------------------------------------------------------- Mon Dec 21: gift27, last day to order
def gift27():
    p = dict(n=27, slug="lastday",
             cover=lambda: product_cover(PINE, CR, "Today is the day", G, PINE, "Last day to order for Christmas", PR("deluxe_flatlay.jpg"),
                                         "Deluxe maple tapping kit laid out: taps, blue tubes, filter, drill bit and guide book", 96),
             kicker="Order today", head="A kit under the tree, sap in the jug by spring", photo="kit10_book.jpg",
             items=["10-Tap Kit: $34.97", "Kit + Book, 10 taps: $39.97", "Deluxe Kit + Book, 20 taps: $69.96", "Ultimate Kit: $179.99"],
             price="Kits from $34.97", q="What’s the best gift you ever unwrapped?", close="Today’s order is just the start.")
    return gift_slides(p, "Order by Dec 21 to have it by Christmas")


# ---------------------------------------------------------------- Tue Dec 22: Almanac 29, why does sap run?
def a29():
    s1 = full_photo_cover(29, SNOW_JUGS, "Blue tubing running from maple taps into jugs in a snowy woods", "50% 45%",
                          "Kid science", "Why does sap run?", 112, bottom_title=True)
    s2 = inner(SKY, NAVY, "Cold night", "2 / 4", [
        headline(f'Freeze:<br><span style="color: {R}">the tree fills up.</span>', 96, NAVY),
        photo_box(TAP_BUCKET, "A maple tap and blue tubing on a trunk in the snow", 420, "60% 40%"),
        body("When the wood freezes, tiny air-filled cells pull sap in and squeeze the air inside, like pressing on a spring. "
             "That pull draws more water up from the roots.", 36, NAVY, "p1", "; font-weight: 600"),
        SP])
    s3 = inner(G, M, "Warm day", "3 / 4", [
        headline(f'Thaw:<br><span style="color: {R}">the tree pushes.</span>', 96, M),
        photo_box(JUG_BLUE, "Sap running through blue tubing into a milk jug at the base of a maple", 250, "50% 75%"),
        rows([("The squeezed air pushes back", "Sap flows down the trunk and out your tap."),
              ("The recipe", "Nights below freezing, days in the 40s."),
              ("How long?", "Usually about 4 to 6 weeks, until the freezing nights stop.")], size=36, sub=29, gap=16),
        SP,
        src_line("UVM Proctor Maple Research Center; Mass. Maple Producers; Northern Woodlands"),
        your_turn("How cold was it at your house last night?")])
    return [s1, s2, s3, card("Freeze and thaw is just the start.", 1080, 1350)]


# ---------------------------------------------------------------- Wed Dec 23: Almanac 30, sugar on snow
def a30():
    s1 = rootdiv(SNOW, (
        f'<div data-chk="pills" style="position: absolute; left: 110px; right: 110px; top: 60px; display: flex; flex-wrap: wrap; gap: 12px">{tag("Winter break treat", R, "#FFFFFF", 22)}'
        f'{pill(f"Almanac · No. 30 · {WEEKS} weeks to sap", "#FFFFFF", NAVY, 21)}</div>'
        f'<div style="position: absolute; left: 110px; right: 110px; top: 150px">'
        + headline(f'Sugar<br><span style="color: {R}">on snow!</span>', 150, NAVY, chk="title") + '</div>'
        f'<div data-chk="sub" style="position: absolute; left: 110px; right: 110px; top: 500px; font-family: {DISPLAY}; font-weight: 700; '
        f'font-size: 44px; line-height: 1.15; color: {NAVY}">Hot maple syrup + clean snow = chewy maple taffy.</div>'
        f'<div style="position: absolute; left: 110px; right: 110px; top: 650px; height: 500px; border-radius: 34px; overflow: hidden; '
        f'border: 12px solid #FFFFFF; box-shadow: 0 12px 34px rgba(0,0,0,.16)">'
        + img(JUG, "A maple tap with tubing running into a jug in the snow", "50% 60%") + '</div>'
        + handle(NAVY) + logo_badge(bg="#FFFFFF", bottom=40, size=130)))
    s2 = inner(CR, M, "How it works", "2 / 4", [
        headline(f'Four steps to<br><span style="color: {R}">maple taffy.</span>', 88, M),
        rows([("Pack a pan of clean snow", "No snow? Shaved ice works too."),
              ("A grown-up heats pure maple syrup", "To about 234°F on a candy thermometer. No stirring."),
              ("Drizzle it over the snow", "It cools into chewy taffy in seconds."),
              ("Twirl it up with a fork", "Eat it right away!")], size=38, sub=30, gap=18),
        photo_box(SNOW_JUGS, "Blue tubing from maple taps running into jugs in the snow", 300, "50% 45%"),
        SP,
        body("Hot syrup burns. Kids pack the snow and do the twirling; a grown-up does the pouring.", 30, M, "p1", "; font-weight: 600")])
    s3 = inner(G, M, "The old tradition", "3 / 4", [
        headline(f'Served with pickles<br><span style="color: {R}">and doughnuts.</span>', 84, M),
        photo_box(TAP_BUCKET, "A maple tap and blue tubing on a big trunk in the snow", 380, "60% 40%"),
        body("Really! At sugaring parties, sugar on snow comes with sour pickles and plain doughnuts. "
             "The pickle cuts the sweetness, so you’re ready for one more bite.", 36, M, "p1"),
        body("Some folks call it jack wax or maple taffy.", 32, M, "p2", "; font-weight: 600"),
        SP,
        src_line("Mass. Maple Producers Assn; Smithsonian Magazine; Yankee Magazine"),
        your_turn("Pickles with maple taffy: yes or no?")])
    return [s1, s2, s3, card("One pan of snow is just the start.", 1080, 1350)]


# ---------------------------------------------------------------- Thu Dec 24: gift28, Christmas Eve gift card
def gift28():
    p = dict(n=28, slug="xmaseve",
             cover=lambda: product_cover(NAVY, CR, "Christmas Eve", G, NAVY, "Still need a gift? Send one by email", PR("gift_card.jpg"),
                                         "A MapleTapper gift card", 96, right_tag="Never too late"),
             kicker="The last-minute gift", head="A MapleTapper gift card", photo="kit10_book.jpg",
             items=["Gift cards from $25", "Sent by email, so it’s never too late", "Good for kits, spiles, filters, bottles and books",
                    "They pick now and tap in late winter"],
             price="Gift cards from $25", q="Who’s still on your list tonight?", close="A gift card is just the start.")
    return gift_slides(p, "Sent by email")


# ---------------------------------------------------------------- Fri Dec 25: Merry Christmas
def xmas():
    s1 = rootdiv("#222", (
        f'<div style="position: absolute; inset: 0">{img(SNOW_JUGS, "Blue tubing from maple taps running into jugs in a snowy woods", "50% 45%")}</div>'
        '<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 860px; background: linear-gradient(to top, rgba(15,10,5,.88), rgba(15,10,5,0))"></div>'
        f'<div style="position: absolute; left: 110px; top: 60px">{tag("From our family to yours", CR, M, 30)}</div>'
        f'<div style="position: absolute; left: 110px; right: 110px; bottom: 230px">'
        + headline("Merry Christmas!", 150, "#FFFFFF", chk="title", extra="; text-shadow: 0 3px 16px rgba(0,0,0,.45)")
        + f'<div data-chk="sub" style="margin-top: 22px; font-family: {DISPLAY}; font-weight: 700; font-size: 46px; line-height: 1.15; color: {CR}">'
          f'Wishing you a warm house, a full table and a good maple tree out back.</div></div>'
        + handle("#FFFFFF") + logo_badge(bottom=40, size=130)))
    return [s1, card("Christmas morning is just the start.", 1080, 1350)]


# ---------------------------------------------------------------- Sat Dec 26: Almanac 31, unwrapped a kit? start here
def a31():
    s1 = rootdiv(G, (
        f'<div data-chk="pills" style="position: absolute; left: 110px; right: 110px; top: 60px; display: flex; flex-wrap: wrap; gap: 12px">{tag("New tapper?", PINE, "#FFFFFF", 24)}'
        f'{pill(f"Almanac · No. 31 · {WEEKS} weeks to sap", CR, M, 22)}</div>'
        f'<div style="position: absolute; left: 110px; right: 110px; top: 150px">'
        + headline(f'Unwrapped a kit?<br><span style="color: {R}">Start here.</span>', 112, M, chk="title") + '</div>'
        f'<div style="position: absolute; left: 110px; right: 110px; top: 470px; height: 680px; border-radius: 34px; background: #FFFFFF; '
        f'padding: 26px; box-sizing: border-box"><img src="{data_uri(PR("kit10_book.jpg"))}" '
        f'alt="Maple tapping kit with 10 taps, blue tubes, a filter and the Guide to Maple Tapping" style="width: 100%; height: 100%; object-fit: contain; display: block"></div>'
        + handle(M) + logo_badge(bg=CR, bottom=40, size=130)))
    s2 = inner(CR, M, "Three small jobs", "2 / 4", [
        headline(f'Do these<br><span style="color: {R}">before February.</span>', 92, M),
        photo_box(BRANCHES, "Looking up into maple branches against a blue sky", 330, "50% 45%"),
        rows([("Find your maples", "Look for twigs and buds in matching pairs."),
              ("Measure the trunk", "At least 12″ across, 4½ feet up. That’s about 38″ around."),
              ("Gather the rest", "A drill with a 5/16″ bit, clean food-grade jugs or buckets, and a big pot.")], size=38, sub=30, gap=18),
        SP])
    s3 = inner(SKY, NAVY, "Then wait for it", "3 / 4", [
        headline(f'Watch the<br><span style="color: {R}">forecast.</span>', 100, NAVY),
        photo_box(JUG_BLUE, "Sap running through blue tubing into a milk jug at the base of a maple", 380, "50% 75%"),
        body("Tap when nights drop below freezing and days climb into the 40s. In much of the Midwest that’s late February; farther north, March.",
             36, NAVY, "p1"),
        body("One tap can give about 10 gallons of sap in a season. That’s about a quart of syrup.", 32, NAVY, "p2", "; font-weight: 600"),
        SP,
        your_turn("What was in your kit? Tell us!")])
    return [s1, s2, s3, card("Opening the box is just the start.", 1080, 1350)]


# ---------------------------------------------------------------- Sun Dec 27: Almanac 32, New Year outdoors
def a32():
    s1 = full_photo_cover(32, TAP_BUCKET, "A maple tap and blue tubing on a big trunk in the snow", "60% 40%",
                          "New Year’s goal", "Start the year outdoors", 112, bottom_title=True)
    s2 = inner(CR, M, "A fresh start", "2 / 4", [
        headline(f'This year, make your<br><span style="color: {R}">own maple syrup.</span>', 84, M),
        photo_box(SNOW_JUGS, "Blue tubing from maple taps running into jugs in a snowy woods", 360, "50% 45%"),
        rows([("It gets you outside in late winter", "Right when everyone is stuck indoors."),
              ("The whole family can help", "Measure trees, check the jugs, watch the pot."),
              ("It starts with one tree", "One tap on a maple at least 12″ across.")], size=38, sub=30, gap=18),
        SP])
    s3 = inner(G, M, "A New Year’s gift idea", "3 / 4", [
        headline(f'Give a goal<br><span style="color: {R}">you can taste.</span>', 96, M),
        f'<div data-chk="pic" style="height: 360px; border-radius: 28px; background: #FFFFFF; padding: 18px; box-sizing: border-box; flex: none">'
        f'<img src="{data_uri(PR("kit10_book.jpg"))}" alt="Maple tapping kit with 10 taps, blue tubes, a filter and the Guide to Maple Tapping" '
        f'style="width: 100%; height: 100%; object-fit: contain; display: block"></div>',
        rows([("10-Tap Kit: $34.97", ""), ("Kit + Book, 10 taps: $39.97", ""), ("Kid’s Kit, 5 taps and the kids’ book: $39.97", "")],
             size=36, sub=28, gap=12),
        body("Order in January and you’re ready when the sap runs.", 32, M, "p1", "; font-weight: 600"),
        SP,
        your_turn("What’s your outdoor goal for the new year?")])
    return [s1, s2, s3, card("A new year is just the start.", 1080, 1350)]


POSTS = [("gift27", gift27), ("almanac29", a29), ("almanac30", a30), ("gift28", gift28), ("xmas26", xmas), ("almanac31", a31), ("almanac32", a32)]

STORIES = [
    ("story-dec21", "Last day", "Order today for Christmas", "Kits from $34.97", st.JJ("bucket_tubing_tap.jpg"), "60% 40%"),
    ("story-dec22", "Almanac · No. 29", "Why does sap run?", "The freeze-and-thaw secret", os.path.join(ROOT, "photos", "products", "kids_kit_snow_jugs.jpg"), "50% 45%"),
    ("story-dec23", "Winter break treat", "Sugar on snow!", "Hot syrup + snow = maple taffy", st.JJ("milk_jug_tubing.jpg"), "50% 60%"),
    ("story-dec24", "Christmas Eve", "Still need a gift?", "A gift card, sent by email", st.JJ("milk_jug_tubing_blue.jpg"), "50% 75%"),
    ("story-dec25", "From our family to yours", "Merry Christmas!", "Warm wishes from MapleTapper", os.path.join(ROOT, "photos", "products", "kids_kit_snow_jugs.jpg"), "50% 45%"),
    ("story-dec26", "Almanac · No. 31", "Unwrapped a kit? Start here", "Three small jobs before February", st.J("IMG_2643_branches_sky.jpg"), "50% 45%"),
    ("story-dec27", "New Year’s goal", "Start the year outdoors", "Make your own maple syrup", st.JJ("bucket_tubing_tap.jpg"), "60% 40%"),
]

KIT10BOOK = "maple-tree-tapping-kit-includes-5-16-tree-saver-taps-spiles-plus-3-foot-drop-line-tubes-pack-of-10-and-80-page-fully-illustrated-guide-to-maple-tapping-book-1-quart-sap-filter"


def utm(url, slug):
    return f"{url}?utm_source=pinterest&utm_medium=social&utm_campaign=winter2027&utm_content={slug}"


# (name, date, time, image, product?, pos, kicker, title, sub, link, board, alt, description)
PINS = [
    ("pin68-kids-kit", "2026-12-21", "20:00", PR("kids_kit_flatlay.jpg"), True, "", "For young sugarmakers",
     "A First Maple Tapping Kit for Kids", "5 taps and tubes, 2 filters and a kids’ book",
     utm(pn.SHOP + pn.PROD["kids"], "pin68"), "kids", "Kid's maple tree tapping kit laid out with taps, tubes, filters and the kids' book",
     "A first maple tapping kit for kids: 5 food-grade taps and tubes, 2 sap filters and A Kid's Guide to Maple Tapping, with a how-to section for grown-ups. Just add one maple at least 12 inches across."),
    ("pin69-freeze-thaw", "2026-12-22", "20:00", P("products", "kids_kit_snow_jugs.jpg"), False, "50% 45%", "Kid science",
     "Freeze, Thaw, Flow: Why Maple Sap Runs", "Cold nights fill the tree. Warm days push the sap out.",
     utm(pn.BLOG + "when-to-tap-maple-trees/", "pin69"), "tips", "Blue tubing from maple taps into jugs in a snowy woods",
     "Why does maple sap run? On freezing nights the wood pulls sap in and squeezes the air inside its cells. On warm days that air pushes back and sap flows out the tap. You need nights below freezing and days in the 40s."),
    ("pin70-sugar-on-snow", "2026-12-23", "20:00", P("jim", "bucket_tubing_tap.jpg"), False, "60% 40%", "Winter family fun",
     "How to Make Sugar on Snow", "Hot maple syrup on clean snow turns into taffy",
     utm(pn.BLOG + "jack-wax-on-snow/", "pin70"), "kids", "A maple tap and blue tubing on a big trunk in the snow",
     "Sugar on snow in four steps: pack a pan of clean snow, have a grown-up heat pure maple syrup to about 234°F, drizzle it over the snow and twirl up the chewy taffy with a fork. Traditionally served with sour pickles and plain doughnuts."),
    ("pin71-preseason", "2026-12-24", "20:00", P("jim", "nov14", "IMG_2643_branches_sky.jpg"), False, "50% 45%", "Get ready",
     "3 Things to Do Before Tapping Season", "Find your maples, measure the trunk, gather your gear",
     utm(pn.BLOG + "maple-tapping-preseason-checklist/", "pin71"), "backyard", "Looking up into maple branches against a blue sky",
     "Before maple tapping season: find your maples (buds and twigs in pairs), measure the trunk (at least 12 inches across, 4½ feet up) and gather a drill with a 5/16-inch bit, food-grade jugs or buckets and a big pot."),
    ("pin72-one-tap", "2026-12-25", "20:00", P("jim", "milk_jug_tubing_blue.jpg"), False, "50% 75%", "Surprising fact",
     "How Much Syrup From One Tap?", "About 10 gallons of sap, about 1 quart of syrup",
     utm(pn.BLOG + "how-to-make-maple-syrup/", "pin72"), "tips", "Sap running through blue tubing into a milk jug at the base of a maple",
     "One maple tap can give about 10 gallons of sap in a season. Boiled down, that's about one quart of pure maple syrup. A few taps make plenty for a family."),
    ("pin73-first-kit", "2026-12-26", "20:00", PR("kit10_book.jpg"), True, "", "New tapper?",
     "Got a Tapping Kit? Start Here", "Three small jobs before the sap runs",
     utm(pn.BLOG + "maple-tapping-101/", "pin73"), "backyard", "Maple tapping kit with 10 taps, blue tubes, a filter and the Guide to Maple Tapping",
     "Got a maple tapping kit? Start here: find your maples, measure the trunk and gather a drill, food-grade jugs and a big pot. Then tap when nights freeze and days reach the 40s."),
    ("pin74-new-year", "2026-12-27", "20:00", P("jim", "bucket_tubing_tap.jpg"), False, "60% 40%", "New Year’s goal",
     "This Year, Make Your Own Maple Syrup", "A late-winter project for the whole family",
     utm(pn.BLOG + "how-to-tap-trees/", "pin74"), "backyard", "A maple tap and blue tubing on a big trunk in the snow",
     "A New Year's goal you can taste: make your own maple syrup. It gets the family outside in late winter and it starts with one tap on one maple at least 12 inches across."),
]

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "posts"
    out = []
    if which == "posts":
        for name, fn in POSTS:
            for i, m in enumerate(fn()):
                p = os.path.join(ROOT, "preview", f"{name}-{i + 1}.html")
                open(p, "w").write(preview_html(f"{name}-{i + 1}", m))
                out.append(p)
    elif which == "stories":
        for name, kicker, title, sub, photo, pos in STORIES:
            p = os.path.join(ROOT, "preview", name + ".html")
            open(p, "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{font_faces_local()} body{{margin:0}}</style></head>'
                              f'<body>{st.story(kicker, title, sub, photo, pos)}</body></html>')
            out.append(p)
    else:
        os.makedirs(pn.OUT, exist_ok=True)
        for name, d, t, photo, product, pos, kicker, title, sub, link, board, alt, desc in PINS:
            html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
                    f'<style>{font_faces_local()} body{{margin:0}}</style></head><body>{pn.pin(photo, product, pos, kicker, title, sub, alt)}</body></html>')
            p = os.path.join(pn.OUT, name + ".html")
            open(p, "w").write(html)
            out.append(p)
    print(" ".join(out))
