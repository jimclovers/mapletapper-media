"""Teach-first format, first sample (Jim, Dec 23 2026): "the posts all look like a sales page. Start giving useful
information on tapping and then at the end have a little picture of the kit."

New post shape:
- Cover hook, then 3-4 slides that actually teach (each step gives the reason why).
- Last slide is a save-it recap of the lesson. The kit shows up only as a small photo at the bottom with one plain line
  and a small logo. No product list, no prices, no "shop" words. Replaces the big closing card (closing.card) on teach posts.

Sample: Sun Dec 27, Almanac 32 v2 "Your first tree, start to finish" (replaces the price-list version).
Facts (all already verified with 2+ sources, see lessons_dec3.py and lessons_nov23.py; own words):
- Opposite branching = maple, ash, dogwood, horse chestnut ("MAD Horse"); check several twigs because branches break off:
  UNH Ext.; Virginia Tech Dendrology; Ohio State BYGL; Minnesota DNR.
- At least 12 in across at 4 1/2 ft (about 38 in around); 1 tap for 12-18 in: our posted rule; UMaine 7036, USU.
- 5/16 in hole 1.5-2 in deep, straight or tilted very slightly up; tap the spout in gently; stay 6 in to the side and 2 ft
  above/below an old hole: UMaine 7036, Utah State Ext., Cornell (Warren County CCE).
- Tap when nights freeze and days reach the 40s; late February in southern Michigan: Northern Woodlands; Mass. Maple Producers; MSU Ext.
- Keep sap cold (under 40 F), boil within days, filter first: UNH Ext.; Smoky Lake.
- One tap about 10 gal sap a season, about 1 quart syrup: UMaine 7036; Univ. of Minnesota Ext.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import lessons_nov16 as ln  # noqa: E402
from lessons_nov16 import (M, CR, G, R, SP, J, photo_box, rows, your_turn, src_line, inner, full_photo_cover)  # noqa: E402
from build import DISPLAY, TYPE, ROOT, headline, body, preview_html, root, column, kicker_row, footer_row  # noqa: E402
from covers_v2 import PINE, SKY, NAVY, rootdiv, data_uri  # noqa: E402

ln.WEEKS = 10
P = lambda *a: os.path.join(ROOT, "photos", *a)
JIMP = lambda n: "file://" + P("jim", n)

TAP_BUCKET = JIMP("bucket_tubing_tap.jpg")
JUG_BLUE = JIMP("milk_jug_tubing_blue.jpg")
LONE_TREE = J("IMG_2638_tree_tall.jpg")
BRANCHES = J("IMG_2643_branches_sky.jpg")
# Winter photos (Jim, Dec 23: trees with no leaves)
BARE_TUBING = "file://" + P("stock_canva", "tubing_bare_woods_snow.jpg")
KIDS_DRILL = JIMP("canva/kids_drilling_snow.jpg")
TUBE_TREE = JIMP("canva/tube_and_tree_snow.jpg")


def soft_end(kicker, title, recap, kit_photo, kit_alt, kit_line, question):
    """Last slide: a recap people can save, then a small kit photo + one plain line + small logo. No prices."""
    logo = data_uri(os.path.join(ROOT, "assets", "logo.png"))
    kit = (f'<div data-chk="kit" style="display: flex; align-items: center; gap: 26px; padding-top: 22px; '
           f'border-top: 3px solid rgba(122,30,26,.18)">'
           f'<div style="width: 210px; height: 170px; flex: none; background: #FFFFFF; border-radius: 22px; padding: 10px; box-sizing: border-box">'
           f'<img src="{data_uri(kit_photo)}" alt="{kit_alt}" style="width: 100%; height: 100%; object-fit: contain; display: block"></div>'
           f'<div style="flex: 1; font-family: {DISPLAY}; font-weight: 600; font-size: 28px; line-height: 1.25; color: {M}">{kit_line}</div>'
           f'<img src="{logo}" alt="MapleTapper logo" style="width: 150px; flex: none; display: block"></div>')
    parts = [headline(title, 84, M), rows(recap, size=36, sub=28, gap=16), your_turn(question), SP, kit]
    return root(CR, column(kicker_row(kicker, "6 / 6", M) + "".join(parts) + footer_row(M, ""), gap=26), M)


def a32v2():
    s1 = full_photo_cover(32, TAP_BUCKET, "A maple tap and blue tubing on a big trunk in the snow", "60% 40%",
                          "New Year’s goal", "Your first tree, start to finish", 104, bottom_title=True)
    s2 = inner(CR, M, "Step 1 · Now", "2 / 6", [
        headline(f'Find your<br><span style="color: {R}">maple.</span>', 96, M),
        photo_box(BARE_TUBING, "A maple trunk with blue tubing in bare winter woods with snow on the ground", 400, "50% 55%"),
        body("No leaves in winter? Look at the twigs. On a maple, twigs and buds grow in matching pairs, right across from each other.", 36, M, "p1"),
        body("Only a few trees do this: maple, ash, dogwood and horse chestnut. Check several twigs, since a broken one can fool you.",
             31, M, "p2", "; font-weight: 600"),
        SP])
    s3 = inner(G, M, "Step 2 · Now", "3 / 6", [
        headline(f'Measure<br><span style="color: {R}">the trunk.</span>', 96, M),
        photo_box(TUBE_TREE, "A big maple trunk with a tap and blue tubing, snow behind", 400, "50% 45%"),
        rows([("At least 12″ across", "Measure 4½ feet up. With a sewing tape, that’s about 38″ around."),
              ("One tap for 12 to 18″", "Start there, and save extra taps for bigger trees.")], size=38, sub=30, gap=18),
        SP])
    s4 = inner(SKY, NAVY, "Step 3 · Late February", "4 / 6", [
        headline(f'Tap when<br><span style="color: {R}">the sap runs.</span>', 96, NAVY),
        photo_box("file://" + P("products", "kids_kit_snow_jugs.jpg"), "Blue tubing running from maple taps into jugs in a snowy woods", 360, "50% 45%"),
        rows([("Wait for the right weather", "Nights below freezing, days in the 40s."),
              ("Drill a 5/16″ hole, 1½ to 2″ deep", "Tilt it just slightly up so the sap runs out."),
              ("Tap the spout in gently", "A few light taps until it’s snug.")], color=NAVY, size=36, sub=29, gap=16),
        SP])
    s5 = inner(PINE, "#F7F4EE", "Step 4 · Every day", "5 / 6", [
        headline(f'Keep the sap<br><span style="color: {G}">cold and clean.</span>', 92, "#F7F4EE"),
        photo_box(JUG_BLUE, "Sap running through blue tubing into a milk jug at the base of a maple", 380, "50% 75%"),
        body("Fresh sap spoils fast, so keep it below 40°F (a snowbank works great) and boil it within a few days. Pour it through a filter first.",
             34, "#F7F4EE", "p1"),
        body("One tap gives about 10 gallons of sap in a season. That boils down to about a quart of syrup!", 31, "#F7F4EE", "p2", "; font-weight: 600"),
        SP,
        src_line("UMaine Extension; UNH Extension; Univ. of Minnesota Extension; Utah State Extension", "#F7F4EE")])
    s6 = soft_end("Save this for February", f'Your first tree<br><span style="color: {R}">in 4 steps.</span>',
                  [("Find it", "Twigs and buds in pairs."), ("Measure it", "12″ across at 4½ feet up."),
                   ("Tap it", "Freezing nights, 40° days. 5/16″ hole."), ("Keep it cold", "Below 40°F, boil within days.")],
                  P("products", "kit10_book.jpg"), "Maple tapping kit with 10 taps, blue tubes, a filter and the Guide to Maple Tapping",
                  "Our 10-tap kit has the spouts, tubing and filter for all of this.", "Do you have a maple picked out yet?")
    return [s1, s2, s3, s4, s5, s6]


if __name__ == "__main__":
    out = []
    os.makedirs(os.path.join(ROOT, "preview"), exist_ok=True)
    for i, m in enumerate(a32v2()):
        p = os.path.join(ROOT, "preview", f"almanac32v2-{i + 1}.html")
        open(p, "w").write(preview_html(f"almanac32v2-{i + 1}", m))
        out.append(p)
    print(" ".join(out))
