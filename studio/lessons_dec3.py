"""10am lessons Thu Dec 3 - Sun Dec 6 2026 (Sugarmaker's Almanac No. 25-28), Cyber Week. 13 weeks to sap season.
Nov 30 - Dec 2 had already passed when this was built (Dec 2), so the week starts Thursday.
Slide image rule (Nov 26): a picture on every page. Real photos first; the twig diagram on No. 26 is a simple graphic, not a leaf drawing.

Facts (2+ sources each, own words):
- Jones Rule of 86: 86 / sap sugar % = gallons of sap per gallon of syrup; 2% -> 43 gal, 1% -> 86, 3% -> about 29:
  UNH Extension (backyard tips + Rep2976); Ohio State (u.osu.edu/ohiomaple); Univ. of Kentucky; Northern Woodlands; UVM (C.H. Jones, 1946).
- Sugar maple sap usually about 2% (can run higher); other maples lower: Penn State Ext.; Ohio State F-36; UMaine 7036.
- Opposite branching = maple, ash, dogwood, horse chestnut/buckeye ("MAD Horse"): UNH Ext.; Virginia Tech Dendrology; Ohio State BYGL;
  Minnesota DNR. Branches can break off, so check several twigs: UNH Ext. forester (via Chester Telegraph); VT Dendrology.
- Size rule (ours, already posted): tap trees at least 12 in across, measured 4 1/2 ft up; 1 tap for 12-18 in. Around = across x 3.14,
  so 12 in across is about 38 in around (math).
- Tapping and the tree: the tree walls off ("compartmentalizes") the wound and grows new wood over it; the hole is not refilled:
  UVM Proctor Maple Research Center (The Maple News); USDA Forest Service GTR NE-47 (Walters & Shigo 1978).
  Only a small share of the tree's stored sugar is removed: Northern Woodlands (citing C.H. Jones: 4-9% for an 8-10 in tree, less in bigger
  trees); UVM van den Berg et al. 2016 (tapped trees following guidelines kept growing). Don't over-tap; skip old holes; remove spouts after season:
  UMaine 7036; Cornell.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import lessons_nov16 as ln  # noqa: E402
from lessons_nov16 import (M, CR, G, R, SP, J, img, photo_box, rows, your_turn, src_line, inner, full_photo_cover, pill)  # noqa: E402
from build import DISPLAY, TYPE, ROOT, headline, body, preview_html  # noqa: E402
from covers_v2 import PINE, SKY, NAVY, SNOW, logo_badge, tag, handle, rootdiv  # noqa: E402
from closing import card  # noqa: E402

ln.WEEKS = 13
WEEKS = 13
P = lambda *a: os.path.join(ROOT, "photos", *a)
JIMP = lambda n: "file://" + P("jim", n)
PROD = lambda n: "file://" + P("products", n)

TAP_BUCKET = JIMP("bucket_tubing_tap.jpg")
JUG_BLUE = JIMP("milk_jug_tubing_blue.jpg")
SNOW_JUGS = PROD("kids_kit_snow_jugs.jpg")
LONE_TREE = J("IMG_2638_tree_tall.jpg")        # big round maple alone on a lawn, blue sky
BRANCHES = J("IMG_2643_branches_sky.jpg")      # looking up into branches, green and yellow leaves
BARK = J("IMG_2630_canopy_branch.jpg")         # actually shows ridged bark plates (file names don't match the pictures)
TREE_WIDE = J("IMG_2635_tree_wide.jpg")        # wide orange crown beside a field


def big_num(n, label, fg=NAVY):
    return (f'<div style="display: flex; flex-direction: column; align-items: center; gap: 4px; background: #FFFFFF; border-radius: 26px; '
            f'padding: 22px 10px; flex: 1"><div style="font-family: {DISPLAY}; font-weight: 800; font-size: 80px; line-height: 1; color: {R}">{n}</div>'
            f'<div style="font-family: {DISPLAY}; font-weight: 700; font-size: 30px; line-height: 1.1; color: {fg}; text-align: center">{label}</div></div>')


def twig_svg(opposite=True, w=420, h=440, color="#5B3A1E"):
    """Simple twig diagram: buds in pairs (opposite) or staggered (alternate). A plain graphic, not a leaf drawing."""
    cx = w // 2
    parts = [f'<line x1="{cx}" y1="{h - 20}" x2="{cx}" y2="30" stroke="{color}" stroke-width="14" stroke-linecap="round"/>',
             f'<ellipse cx="{cx}" cy="26" rx="16" ry="26" fill="#B5652B"/>']
    ys = [110, 210, 310]
    for k, y in enumerate(ys):
        sides = (-1, 1) if opposite else ((-1,) if k % 2 == 0 else (1,))
        yy = y if opposite else y + (k % 2) * 40
        for s in sides:
            x2 = cx + s * 70
            parts.append(f'<line x1="{cx}" y1="{yy + 30}" x2="{x2}" y2="{yy}" stroke="{color}" stroke-width="9" stroke-linecap="round"/>')
            parts.append(f'<ellipse cx="{x2 + s * 6}" cy="{yy - 10}" rx="11" ry="18" fill="#B5652B" transform="rotate({s * 35} {x2 + s * 6} {yy - 10})"/>')
    return f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'


def twig_card(opposite, label, sub, accent):
    return (f'<div style="flex: 1; background: #FFFFFF; border-radius: 30px; padding: 22px; display: flex; flex-direction: column; align-items: center; gap: 8px">'
            f'<div style="width: 300px; height: 300px">{twig_svg(opposite)}</div>'
            f'<div style="font-family: {DISPLAY}; font-weight: 800; font-size: 46px; color: {accent}">{label}</div>'
            f'<div style="font-family: {DISPLAY}; font-weight: 600; font-size: 29px; line-height: 1.15; color: {M}; text-align: center">{sub}</div></div>')


# ================================================================ No. 25 The Rule of 86 (Thu Dec 3) - surprising fact
def a25():
    s1 = rootdiv(SKY, (
        f'<div style="position: absolute; left: 56px; top: 60px; display: flex; gap: 12px">{tag("Surprising fact", NAVY, "#FFFFFF", 30)}'
        f'{pill(f"Almanac · No. 25 · {WEEKS} weeks to sap", "#FFFFFF", NAVY)}</div>'
        f'<div style="position: absolute; left: 56px; right: 56px; top: 150px">' + headline("The magic number is 86", 124, NAVY, chk="title") + '</div>'
        f'<div data-chk="nums" style="position: absolute; left: 56px; right: 56px; top: 470px; display: flex; gap: 18px">'
        + big_num("86 ÷ 2", "2% sugar sap") + big_num("= 43", "gallons of sap for 1 gallon of syrup") + '</div>'
        f'<div style="position: absolute; left: 56px; right: 56px; top: 760px; height: 400px; border-radius: 30px; overflow: hidden; '
        f'border: 12px solid #FFFFFF">' + img(JUG_BLUE, "A maple tap with blue tubing running into a milk jug at the base of a big trunk", "50% 80%") + '</div>'
        + handle(NAVY) + logo_badge(bg="#FFFFFF", bottom=40, size=130)))
    table_rows = [("1%", "86 gallons"), ("2%", "43 gallons"), ("3%", "about 29 gallons")]
    cell = lambda t, b=True: f'<div style="font-family: {DISPLAY}; font-weight: {800 if b else 600}; font-size: 44px; line-height: 1.1; color: {M}">{t}</div>'
    table = (f'<div data-chk="table" style="background: #FFFFFF; border-radius: 30px; padding: 14px 34px">'
             f'<div style="display: grid; grid-template-columns: 1fr 1.4fr; gap: 16px; padding: 12px 0; font-family: {TYPE}; font-size: 26px; '
             f'letter-spacing: .05em; text-transform: uppercase; color: {R}"><div>Sugar in the sap</div><div>Sap for 1 gal syrup</div></div>'
             + "".join(f'<div style="display: grid; grid-template-columns: 1fr 1.4fr; gap: 16px; padding: 16px 0; border-top: 3px solid rgba(122,30,26,.15)">'
                       f'{cell(a)}{cell(b)}</div>' for a, b in table_rows) + '</div>')
    s2 = inner(CR, M, "How it works", "2 / 4", [
        headline(f'Divide 86 by the<br><span style="color: {R}">sugar in your sap.</span>', 84, M),
        table,
        photo_box(SNOW_JUGS, "Blue tubing from maple taps running into jugs in a snowy woods", 330, "50% 45%"),
        body("A University of Vermont scientist worked out this shortcut back in 1946. Sugarmakers still use it.", 32, M, "p1", "; font-weight: 600"),
        SP,
        src_line("UNH Extension; Ohio State; Univ. of Kentucky; Northern Woodlands")])
    s3 = inner(G, M, "Why sugar maples?", "3 / 4", [
        photo_box(TREE_WIDE, "A big maple with an orange crown beside a field", 440, "50% 45%"),
        headline(f'Sweeter sap,<br><span style="color: {R}">less boiling.</span>', 96, M),
        body("Sugar maple sap usually runs about 2% sugar, sometimes more. Red and silver maples are often lower, so you need more sap for the same syrup.",
             34, M, "p1"),
        SP,
        your_turn("Guess: how many gallons of sap for 1% sap?")])
    s4 = card("The Rule of 86 is just the start.", 1080, 1350)
    return [s1, s2, s3, s4]


# ================================================================ No. 26 Find a maple in winter (Fri Dec 4)
def a26():
    s1 = full_photo_cover(26, BRANCHES, "Looking up into a maple's branches against a blue sky", "50% 45%",
                          "Tree detective", "Spot a maple with no leaves", 108, bottom_title=True)
    s2 = inner(CR, M, "Look at the twigs", "2 / 4", [
        headline(f'Maples grow<br><span style="color: {R}">in pairs.</span>', 100, M),
        f'<div data-chk="twigs" style="display: flex; gap: 22px">'
        + twig_card(True, "Opposite", "Buds and twigs in matching pairs: maple!", R)
        + twig_card(False, "Alternate", "Buds take turns, one side then the other", NAVY) + '</div>',
        body("Run your eye along a branch tip. On a maple, every bud has a twin straight across from it.", 34, M, "p1", "; font-weight: 600"),
        SP])
    s3 = inner(G, M, "Remember MAD Horse", "3 / 4", [
        photo_box(BARK, "Close-up of ridged maple bark", 400, "50% 50%"),
        rows([("M is for maple", "The tree you want to tap."),
              ("A is for ash", "Ash trees branch in pairs too."),
              ("D is for dogwood", "Usually a small tree or shrub."),
              ("Horse is for horse chestnut", "And its cousin, the buckeye.")], bullet=["🍁", "🌳", "🌸", "🌰"], size=36, sub=29, gap=16),
        body("Pairs narrow it down fast. Then check bark, buds and last fall’s leaves underneath. Twigs break off, so look at several.",
             30, M, "p1", "; font-weight: 600"),
        SP,
        src_line("UNH Extension; Virginia Tech Dendrology; Ohio State; Minnesota DNR"),
        your_turn("Go look: pairs or alternate on your tree?")])
    s4 = card("A winter tree walk is just the start.", 1080, 1350)
    return [s1, s2, s3, s4]


# ================================================================ No. 27 Kids: measure your tree (Sat Dec 5)
def a27():
    s1 = rootdiv(G, (
        f'<div style="position: absolute; left: 56px; top: 60px; display: flex; gap: 12px">{tag("Winter break project", PINE, "#FFFFFF", 30)}'
        f'{pill("Almanac · No. 27", CR, M)}</div>'
        f'<div style="position: absolute; left: 56px; right: 56px; top: 150px">' + headline(f'Is your tree<br><span style="color: {R}">big enough?</span>', 120, M, chk="title") + '</div>'
        f'<div data-chk="sub" style="position: absolute; left: 56px; top: 480px; width: 430px; font-family: {DISPLAY}; font-weight: 700; font-size: 42px; '
        f'line-height: 1.15; color: {M}">A string, a tape measure and a little tree math.</div>'
        f'<div style="position: absolute; right: 56px; top: 430px; width: 500px; height: 730px; border-radius: 40px; overflow: hidden; '
        f'border: 14px solid #FFFFFF; box-shadow: 0 14px 40px rgba(0,0,0,.2); transform: rotate(2deg)">'
        + img(LONE_TREE, "A big round maple standing alone on a green lawn", "50% 50%") + '</div>'
        + handle(M) + logo_badge(bg=CR, bottom=40, size=130)))
    s2 = inner(CR, M, "How to measure", "2 / 4", [
        photo_box(TAP_BUCKET, "A maple tap and blue tubing on a big trunk in the snow", 400, "60% 40%"),
        rows([("Find 4½ feet up", "About chest high on a grown-up. Mark it with chalk or tape."),
              ("Wrap it", "Run a string or soft tape measure all the way around the trunk."),
              ("Read the number", "That’s the distance around, in inches."),
              ("Do the math", "Divide by 3.14 to get the distance across.")], size=36, sub=29, gap=16),
        SP])
    big = lambda n, l: (f'<div style="flex: 1; background: #FFFFFF; border-radius: 26px; padding: 20px 10px; text-align: center">'
                        f'<div style="font-family: {DISPLAY}; font-weight: 800; font-size: 68px; line-height: 1; color: {R}">{n}</div>'
                        f'<div style="font-family: {DISPLAY}; font-weight: 700; font-size: 28px; line-height: 1.1; color: {M}">{l}</div></div>')
    s3 = inner(G, M, "The magic numbers", "3 / 4", [
        headline(f'38 inches around?<br><span style="color: {R}">You can tap it!</span>', 84, M),
        f'<div data-chk="nums" style="display: flex; gap: 16px">' + big("38″ around", "≈ 12″ across: 1 tap") + big("57″ around", "≈ 18″ across") + '</div>',
        photo_box(LONE_TREE, "A big round maple on a lawn", 330, "50% 40%"),
        body("Tap trees at least 12 inches across. One tap for 12 to 18 inches. Smaller? Let it grow a few more years.", 32, M, "p1", "; font-weight: 600"),
        SP,
        your_turn("How many inches around is your tree?")])
    s4 = card("A tape measure is just the start.", 1080, 1350)
    return [s1, s2, s3, s4]


# ================================================================ No. 28 Does tapping hurt the tree? (Sun Dec 6)
def a28():
    s1 = full_photo_cover(28, LONE_TREE, "A big round maple alone on a green lawn under a blue sky", "50% 45%",
                          "Good question", "Does tapping hurt the tree?", 100)
    s2 = inner(CR, M, "What happens inside", "2 / 4", [
        photo_box(BARK, "Close-up of thick ridged maple bark", 420, "50% 50%"),
        headline(f'The tree<br><span style="color: {R}">walls it off.</span>', 100, M),
        body("After the season, a healthy maple seals off the small wound and grows new wood over the hole. Next year you tap fresh wood nearby.",
             36, M, "p1"),
        SP,
        src_line("UVM Proctor Maple Research Center; USDA Forest Service")])
    s3 = inner(G, M, "Tap kindly", "3 / 4", [
        photo_box(TAP_BUCKET, "A 5/16 inch tap and blue tubing on a trunk in the snow", 360, "60% 40%"),
        rows([("Pick big, healthy trees", "At least 12″ across. 1 tap for 12–18″."),
              ("Use 5/16″ tree-saver spouts", "A smaller hole than old-style taps."),
              ("Skip last year’s holes", "6″ to the side, 2 ft above or below."),
              ("Pull the spouts after the season", "Let the tree start healing.")], size=34, sub=28, gap=14),
        body("A tap takes only a small share of the sugar the tree stores. Follow the rules and tapped maples keep growing for generations.",
             30, M, "p1", "; font-weight: 600"),
        SP,
        your_turn("What else do you wonder about tapping?")])
    s4 = card("A healthy tree is just the start.", 1080, 1350)
    return [s1, s2, s3, s4]


POSTS = [("almanac25", "Almanac25", a25), ("almanac26", "Almanac26", a26), ("almanac27", "Almanac27", a27), ("almanac28", "Almanac28", a28)]

if __name__ == "__main__":
    out = []
    for folder, pre, fn in POSTS:
        for i, m in enumerate(fn()):
            p = os.path.join(ROOT, "preview", f"{pre}-{i + 1}.html")
            open(p, "w").write(preview_html(f"{pre}-{i + 1}", m))
            out.append(p)
    print(" ".join(out))
