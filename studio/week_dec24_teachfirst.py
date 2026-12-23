"""Teach-first rebuild of Dec 24-30 2026 (Jim, Dec 23: "Ok go").
Jim, Dec 23: "the posts all look like a sales page... start giving useful information on tapping and then at the end
we have a little picture of the kit." Shape: cover hook, teaching slides (each with the why), last slide = save-it recap +
question, small kit/book photo + one plain line + small logo. No prices, no product lists, no "shop" words.

Posts:
- Thu Dec 24: bonus01... "kid science" bonus (no Almanac number, so Dec 26/27/30 keep 31/32/33): where maple sweetness comes from.
  Replaces gift28 (gift card) and its Story.
- Sat Dec 26: Almanac 31 v2, unwrapped a kit (tree photo cover, small kit at the end).
- Sun Dec 27: Almanac 32 v2, your first tree start to finish (teachfirst_dec27.py).
- Wed Dec 30: Almanac 33 v2, maple science for winter break (kids' book small at the end).

Facts (2+ sources each, own words):
- Leaves make sugar in summer, stored as starch in wood and roots; in late winter enzymes turn it back to sugar, which sweetens the sap:
  Cornell Maple Program; Penn State Ext.; UVM Ext. Maple Minute (see lessons_nov16.py).
- Sap about 2% sugar, about 98% water: Univ. of Minnesota Ext.; UMaine 7036; MSU Ext.; kids' book p. 13.
- About 40 gal sap per gal syrup for sugar maple (Rule of 86): UNH Ext.; Ohio State; UVM (lessons_dec3.py).
- Bigger trees with big sunny crowns give more and sweeter sap: UVM Proctor (Perkins et al. 2018); Univ. of Kentucky; Northern Woodlands.
- Opposite branching = maple, ash, dogwood, horse chestnut: UNH Ext.; Virginia Tech; Ohio State BYGL; Minnesota DNR.
- Across = around / 3.14 (math); 12 in across at 4 1/2 ft: our rule; UMaine 7036; USU.
- 1 cup water ~237 g; 1 level tsp sugar ~4.2 g, so 1 tsp in 1 cup is about 2% sugar, close to sap (kitchen math).
- Kids' book: 56 pages, 7 activities incl. an evaporation experiment, finding a hard maple, filters, leaf rubbing (kidsbook_dec30.py, book p. 29).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import lessons_nov16 as ln  # noqa: E402
from lessons_nov16 import (M, CR, G, R, SP, J, photo_box, rows, your_turn, src_line, inner, full_photo_cover, pill)  # noqa: E402
from build import DISPLAY, TYPE, ROOT, headline, body, preview_html, root, column, kicker_row, footer_row, font_faces_local  # noqa: E402
from covers_v2 import PINE, SKY, NAVY, rootdiv, data_uri, tag, handle, logo_badge  # noqa: E402
import teachfirst_dec27 as tf  # noqa: E402
import stories_dec3 as st  # noqa: E402

P = lambda *a: os.path.join(ROOT, "photos", *a)
JIMP = lambda n: "file://" + P("jim", n)
PRODF = lambda n: "file://" + P("products", n)
SNOW = "#F7F4EE"

TAP_BUCKET = JIMP("bucket_tubing_tap.jpg")
JUG_BLUE = JIMP("milk_jug_tubing_blue.jpg")
JUG = JIMP("milk_jug_tubing.jpg")
SNOW_JUGS = PRODF("kids_kit_snow_jugs.jpg")
LONE_TREE = J("IMG_2638_tree_tall.jpg")
TREE_WIDE = J("IMG_2635_tree_wide.jpg")
BRANCHES = J("IMG_2643_branches_sky.jpg")
GREEN_LEAVES = J("IMG_2845_leaves_close.jpg")
PLATES = J("IMG_2630_canopy_branch.jpg")   # bark plates (file name doesn't match picture)
TRUNKS = J("IMG_2607_looking_up_trunks.jpg")
KIT = P("products", "kit10_book.jpg")
KIT_ALT = "Maple tapping kit with 10 taps, blue tubes, a filter and the Guide to Maple Tapping"
KIDS_BOOK = P("products", "kids_guide_cover_hi.jpg")
# Winter photos (Jim, Dec 23: "I need some images of the trees with no leaves... this looks like fall")
STOCKP = lambda n: "file://" + P("stock_canva", n)
OPEN_MAPLE = STOCKP("open_maple_buckets_bare.jpg")
BARE_WOODS = STOCKP("bucket_bare_woods_snow.jpg")
GIRL_SNOW = STOCKP("girl_snowshoes_sap.jpg")
TUBE_BUCKET = JIMP("canva/tube_bucket_snow.jpg")
TUBE_TREE = JIMP("canva/tube_and_tree_snow.jpg")
TAP_CLOSE = JIMP("canva/tap_closeup_bark.jpg")
# Jim, Dec 23: no tee fittings or tubing lines linking several taps (confusing for first-time tappers)
KIDS_DRILL = JIMP("canva/kids_drilling_snow.jpg")
# Jim, Dec 23: "we are selling the tubing now and not those blue buckets that attach to the tree" -> no hanging buckets


def soft_end(kicker, page, title, recap, photo, alt, line, question):
    logo = data_uri(os.path.join(ROOT, "assets", "logo.png"))
    kit = (f'<div data-chk="kit" style="display: flex; align-items: center; gap: 26px; padding-top: 22px; '
           f'border-top: 3px solid rgba(122,30,26,.18)">'
           f'<div style="width: 210px; height: 170px; flex: none; background: #FFFFFF; border-radius: 22px; padding: 10px; box-sizing: border-box">'
           f'<img src="{data_uri(photo)}" alt="{alt}" style="width: 100%; height: 100%; object-fit: contain; display: block"></div>'
           f'<div style="flex: 1; font-family: {DISPLAY}; font-weight: 600; font-size: 28px; line-height: 1.25; color: {M}">{line}</div>'
           f'<img src="{logo}" alt="MapleTapper logo" style="width: 150px; flex: none; display: block"></div>')
    parts = [headline(title, 84, M), rows(recap, size=36, sub=28, gap=16), your_turn(question), SP, kit]
    return root(CR, column(kicker_row(kicker, page, M) + "".join(parts) + footer_row(M, ""), gap=26), M)


def bonus_cover(src, alt, pos, label, title, size=104):
    """Like full_photo_cover but with a 'Kid science' pill instead of the Almanac number."""
    shade = ('<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 760px; '
             'background: linear-gradient(to top, rgba(15,10,5,.85), rgba(15,10,5,0))"></div>')
    pills = (f'<div data-chk="pills" style="position: absolute; left: 110px; right: 110px; top: 60px; display: flex; flex-wrap: wrap; gap: 12px; z-index: 4">'
             f'{pill("Sugarmaker’s Almanac · Bonus", CR, M)}{pill("10 weeks to sap season", G, M)}</div>')
    words = (f'<div style="position: absolute; left: 110px; right: 110px; bottom: 210px">'
             f'<div style="margin-bottom: 18px">{tag(label, "rgba(255,255,255,.92)", M, 28)}</div>'
             + headline(title, size, "#FFFFFF", chk="title", extra="; text-shadow: 0 3px 16px rgba(0,0,0,.45)") + '</div>')
    return rootdiv("#222", f'<div style="position: absolute; inset: 0">{ln.img(src, alt, pos)}</div>' + shade + pills + words
                   + handle("#FFFFFF") + logo_badge(bottom=40, size=130))


# ---------------------------------------------------------------- Thu Dec 24: bonus, where the sweetness comes from
def sweet():
    ln.WEEKS = 10
    s1 = bonus_cover(SNOW_JUGS, "Blue tubing running from maple taps into jugs in a snowy woods", "50% 45%",
                     "Kid science", "Where does the sweet come from?", 100)
    s2 = inner(CR, M, "All summer", "2 / 5", [
        headline(f'Leaves make<br><span style="color: {R}">the sugar.</span>', 96, M),
        photo_box(GREEN_LEAVES, "Close-up of green maple leaves", 400, "50% 50%"),
        body("A maple’s leaves use sunlight to make sugar all summer long. The tree tucks the extra away as starch, packed into its wood and roots.",
             36, M, "p1"),
        body("Think of it as the tree’s pantry for winter.", 32, M, "p2", "; font-weight: 600"),
        SP])
    s3 = inner(SKY, NAVY, "Late winter", "3 / 5", [
        headline(f'Starch turns<br><span style="color: {R}">back into sugar.</span>', 92, NAVY),
        photo_box(TAP_BUCKET, "A maple tap and blue tubing on a trunk in the snow", 380, "60% 40%"),
        body("As spring gets close, the tree turns that stored starch back into sugar to feed its new buds. The sugar mixes into the sap, and that’s what you collect.",
             35, NAVY, "p1"),
        SP])
    s4 = inner(G, M, "How sweet is it?", "4 / 5", [
        headline(f'Barely sweet<br><span style="color: {R}">at all!</span>', 96, M),
        photo_box(JUG_BLUE, "Sap running through blue tubing into a milk jug at the base of a maple", 330, "50% 75%"),
        rows([("About 2% sugar", "Fresh sap is about 98% water. It looks and tastes almost like water."),
              ("About 40 gallons for 1 of syrup", "From sugar maples. Boiling drives off all that water."),
              ("Big sunny crowns help", "Trees with a big crown in full sun tend to give more sap, and sweeter sap.")],
             size=36, sub=29, gap=16),
        SP,
        src_line("Cornell Maple Program; Penn State Ext.; UVM; Univ. of Minnesota Ext.; UNH Ext.")])
    s5 = soft_end("Save this for February", "5 / 5", f'Sweet sap<br><span style="color: {R}">in 3 steps.</span>',
                  [("Summer", "Leaves make sugar and store it as starch."), ("Late winter", "Starch turns back into sugar."),
                   ("Tapping time", "You collect sap that’s about 2% sugar.")],
                  KIT, KIT_ALT, "Our 10-tap kit has the spouts, tubing and filter to collect your own.",
                  "Did you know trees store sugar all winter?")
    return [s1, s2, s3, s4, s5]


# ---------------------------------------------------------------- Sat Dec 26: Almanac 31 v2, unwrapped a kit
def a31v2():
    ln.WEEKS = 10
    s1 = full_photo_cover(31, TUBE_BUCKET, "Blue tubing running from a tap into a white bucket at the base of a maple in the snow", "22% 50%",
                          "New tapper?", "Unwrapped a kit? Start here.", 104, bottom_title=True)
    s2 = inner(CR, M, "Three small jobs", "2 / 4", [
        headline(f'Do these<br><span style="color: {R}">before February.</span>', 92, M),
        photo_box(KIDS_DRILL, "A grown-up drilling a tap hole in a big maple in the snow", 330, "40% 45%"),
        rows([("Find your maples", "Look for twigs and buds in matching pairs."),
              ("Measure the trunk", "At least 12″ across, 4½ feet up. That’s about 38″ around."),
              ("Gather the rest", "A drill with a 5/16″ bit, clean food-grade jugs or buckets, and a big pot.")], size=38, sub=30, gap=18),
        SP])
    s3 = inner(SKY, NAVY, "Then wait for it", "3 / 4", [
        headline(f'Watch the<br><span style="color: {R}">forecast.</span>', 100, NAVY),
        photo_box(JUG_BLUE, "Sap running through blue tubing into a milk jug at the base of a maple", 400, "50% 75%"),
        body("Tap when nights drop below freezing and days climb into the 40s. In much of the Midwest that’s late February; farther north, March.",
             36, NAVY, "p1"),
        body("One tap can give about 10 gallons of sap in a season. That’s about a quart of syrup.", 32, NAVY, "p2", "; font-weight: 600"),
        SP])
    s4 = soft_end("Save this for February", "4 / 4", f'Your kit,<br><span style="color: {R}">step by step.</span>',
                  [("Find your maples", "Twigs and buds in pairs."), ("Measure the trunk", "12″ across at 4½ feet up."),
                   ("Gather the rest", "Drill, 5/16″ bit, jugs, big pot."), ("Watch the forecast", "Freezing nights, 40° days.")],
                  KIT, KIT_ALT, "Questions about your kit? Our Common Questions page has answers at mapletapper.com.",
                  "What was in your kit? Tell us!")
    return [s1, s2, s3, s4]


# ---------------------------------------------------------------- Wed Dec 30: Almanac 33 v2, maple science for winter break
def a33v2():
    ln.WEEKS = 9
    s1 = full_photo_cover(33, KIDS_DRILL, "A grown-up drilling a tap hole in a big maple trunk in the snow", "42% 50%",
                          "Winter break", "Maple science you can do this week", 100, bottom_title=True)
    s2 = inner(CR, M, "Try it 1 · Outside", "2 / 5", [
        headline(f'Be a<br><span style="color: {R}">twig detective.</span>', 96, M),
        photo_box(TUBE_BUCKET, "Blue tubing running from a tap into a white bucket at the base of a maple in the snow", 380, "30% 55%"),
        body("Walk the yard and look closely at the twigs. On a maple, twigs and buds grow in matching pairs, right across from each other.",
             35, M, "p1"),
        body("Only a few trees do this: maple, ash, dogwood and horse chestnut. How many can your kids find?", 31, M, "p2", "; font-weight: 600"),
        SP])
    s3 = inner(G, M, "Try it 2 · Outside", "3 / 5", [
        headline(f'Do some<br><span style="color: {R}">tree math.</span>', 96, M),
        photo_box(TUBE_TREE, "A big maple trunk with a tap and blue tubing, snow behind", 360, "50% 45%"),
        rows([("Wrap a string around the trunk", "Hold it 4½ feet up, about as high as a grown-up’s chest."),
              ("Measure the string", "Then divide by 3.14. That’s how wide the tree is across."),
              ("12 inches or more?", "That maple is big enough to tap this spring!")], size=36, sub=29, gap=16),
        SP])
    s4 = inner(SKY, NAVY, "Try it 3 · Kitchen", "4 / 5", [
        headline(f'Make the water<br><span style="color: {R}">disappear.</span>', 92, NAVY),
        photo_box(JUG, "A milk jug collecting sap from blue tubing at the base of a maple", 330, "50% 60%"),
        rows([("Stir 1 teaspoon of sugar into 1 cup of water", "That’s about as sweet as real maple sap!"),
              ("Pour a little into a shallow dish", "Set it on a sunny windowsill and check it each day."),
              ("Watch the water dry up", "The sugar stays behind. Boiling sap works the same way, only faster.")],
             color=NAVY, size=34, sub=28, gap=14),
        SP,
        src_line("Univ. of Minnesota Ext.; UMaine Ext.; UNH Ext.; Virginia Tech Dendrology", NAVY)])
    s5 = soft_end("Save this for winter break", "5 / 5", f'Three things<br><span style="color: {R}">to try this week.</span>',
                  [("Twig detective", "Find the twigs that grow in pairs."), ("Tree math", "Around ÷ 3.14 = across."),
                   ("Disappearing water", "Sugar water on a sunny windowsill.")],
                  KIDS_BOOK, "The cover of A Kid's Guide to Maple Tapping",
                  "Want more? Our Kid’s Guide to Maple Tapping has seven hands-on activities.",
                  "Which one will your kids try first?")
    return [s1, s2, s3, s4, s5]


POSTS = [("bonus02-sweet", sweet), ("almanac31v2", a31v2), ("almanac32v2", tf.a32v2), ("almanac33v2", a33v2)]
STORY24 = ("story-dec24v2", "Kid science", "Where does the sweet come from?", "The tree’s secret pantry", P("products", "kids_kit_snow_jugs.jpg"), "50% 45%")

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "preview"), exist_ok=True)
    out = []
    if len(sys.argv) > 1 and sys.argv[1] == "stories":
        name, kicker, title, sub, photo, pos = STORY24
        p = os.path.join(ROOT, "preview", name + ".html")
        open(p, "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{font_faces_local()} body{{margin:0}}</style></head>'
                          f'<body>{st.story(kicker, title, sub, photo, pos)}</body></html>')
        out.append(p)
    else:
        for name, fn in POSTS:
            for i, m in enumerate(fn()):
                p = os.path.join(ROOT, "preview", f"{name}-{i + 1}.html")
                open(p, "w").write(preview_html(f"{name}-{i + 1}", m))
                out.append(p)
    print(" ".join(out))
