"""Wed Dec 30 2026 (suggested): Sugarmaker's Almanac No. 33, the kids' book. 9 weeks to sap season. Kids/family day.
Jim, Dec 22: "This would be a good thing to do a social media post about" (after the kids' book product page went live).

Rule for this post (Jim, Dec 22): nothing made up. Every line about the book comes from the book itself
(56-page print proof) or Jim. Science lines are also checked against 2+ outside sources.

Book pictures: single pages and spreads cut from the print proof PDF (project files, never in this repo).
Only the spreads already public on the product page are used: pp. 10 (tapping), 16-17 (boiling), 36-37 (activities).
The cut pages live outside the repo: set BOOKPAGES to their folder (default /tmp/kbcrop).

Facts (own words):
- Book: real printed softcover, 56 pages, full color, 8.5 x 8.5 in (Jim; proof page 1; bookstore listings, ISBN 9781503193291).
  Follows sap from tree to table (book p. 3), "Sweet Facts" throughout, 7 activities (book p. 29 list),
  grown-up step-by-step section at the back (book p. 26 and pp. 46+).
- Tap hole 5/16 inch wide (book p. 8; our posted rule; UMaine Ext. 7036).
- Fresh sap is clear, barely sweet, about 98% water / 2% sugar (book p. 13; UMaine Ext. 7036; Univ. of Minnesota Ext.; MSU Ext.).
- Syrup is done at 219 F, 7 degrees above water's boiling point (book pp. 16-17; UMaine 7036; Univ. of Minnesota Ext.; MSU Ext.).
- Boil it hotter and it becomes candy (book p. 17; sugar-on-snow sources in week_dec21.py: about 234 F for taffy).
- NOT used: "almost 12 gallons of sap per tap" (book p. 11). Our posts say about 10 gallons; left out to stay consistent.
- NOT used: "maple trees are the only ones with sugary enough sap" (book p. 4): other trees can be tapped; not repeated.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import lessons_nov16 as ln  # noqa: E402
from lessons_nov16 import (M, CR, G, R, SP, rows, your_turn, src_line, inner, pill)  # noqa: E402
from build import DISPLAY, ROOT, headline, body, preview_html, font_faces_local  # noqa: E402
from covers_v2 import SKY, NAVY, PINE, logo_badge, tag, handle, rootdiv, data_uri  # noqa: E402
from closing import card  # noqa: E402
import pins_nov16 as pn  # noqa: E402

WEEKS = 9
ln.WEEKS = WEEKS
BOOK = os.environ.get("BOOKPAGES", "/tmp/kbcrop")
BP = lambda n: os.path.join(BOOK, n)
COVER = os.path.join(ROOT, "photos", "products", "kids_guide_cover_hi.jpg")


def book_img(path, alt, h, bg="#FFFFFF", pad=14):
    """A book page or spread, shown whole (contain), on a white card with a soft shadow."""
    return (f'<div data-chk="pic" style="flex: none; height: {h}px; border-radius: 26px; background: {bg}; padding: {pad}px; '
            f'box-sizing: border-box; box-shadow: 0 10px 28px rgba(0,0,0,.18)"><img src="{data_uri(path)}" alt="{alt}" '
            f'style="width: 100%; height: 100%; object-fit: contain; display: block"></div>')


def cover():
    return rootdiv(SKY, (
        f'<div data-chk="pills" style="position: absolute; left: 110px; right: 110px; top: 60px; display: flex; flex-wrap: wrap; gap: 12px">'
        f'{tag("Winter break reading", R, "#FFFFFF", 22)}{pill(f"Almanac · No. 33 · {WEEKS} weeks to sap", "#FFFFFF", NAVY, 21)}</div>'
        f'<div style="position: absolute; left: 110px; right: 110px; top: 150px">'
        + headline(f'From the tree<br><span style="color: {R}">to the pancakes.</span>', 104, NAVY, chk="title") + '</div>'
        f'<div style="position: absolute; left: 190px; right: 190px; top: 410px; height: 740px">'
        f'<img src="{data_uri(COVER)}" alt="The cover of A Kid\'s Guide to Maple Tapping: two kids looking into a sap bucket on a maple" '
        f'style="width: 100%; height: 100%; object-fit: contain; display: block; filter: drop-shadow(0 14px 26px rgba(0,0,0,.25))"></div>'
        + handle(NAVY) + logo_badge(bg="#FFFFFF", bottom=40, size=130)))


def s2():
    return inner(CR, M, "Real photos, real sugaring", "2 / 5", [
        headline(f'Kids see every<br><span style="color: {R}">step for real.</span>', 92, M),
        book_img(BP("p10.jpg"), "Page 10 of the kids' book: a blue spile being tapped into a maple trunk", 640),
        body("Our Kid’s Guide to Maple Tapping follows the sap from the tree all the way to the breakfast table, "
             "with bright color photos on every page. Here a spile goes into a hole just 5/16 inch wide.", 34, M, "p1"),
        SP])


def s3():
    return inner(G, M, "Boil it down", "3 / 5", [
        headline(f'Sap is mostly<br><span style="color: {R}">water.</span>', 100, M),
        book_img(BP("p16-17.jpg"), "Pages 16 and 17 of the kids' book: sap boiling in a big pot, a thermometer and maple candy", 400),
        rows([("Fresh sap is about 98% water", "It looks clear and tastes only a little sweet."),
              ("Boil the water off", "Syrup is done at 219°F, 7 degrees past boiling water."),
              ("Keep going", "Boil it hotter and it turns into maple candy!")], size=36, sub=29, gap=14),
        SP,
        src_line("UMaine Extension; Univ. of Minnesota Extension; MSU Extension")])


def s4():
    return inner(SKY, NAVY, "Seven activities", "4 / 5", [
        headline(f'Read it, then<br><span style="color: {R}">try it.</span>', 100, NAVY),
        book_img(BP("p36-37.jpg"), "Pages 36 and 37 of the kids' book: an evaporation experiment and a filter experiment", 440),
        body("Find a hard maple, see how sap is made, try an evaporation experiment, play with filters, make a leaf rubbing, "
             "cook with maple syrup and color a maple leaf. Plus a how-to section for grown-ups in the back.", 32, NAVY, "p1",
             "; font-weight: 600"),
        SP,
        your_turn("Which one would your kids try first?")])


POSTS = [("almanac33", lambda: [cover(), s2(), s3(), s4(), card("One good book is just the start.", 1080, 1350)])]

KIDSBOOK = "a-kids-guide-to-maple-tapping"


def utm(url, slug):
    return f"{url}?utm_source=pinterest&utm_medium=social&utm_campaign=winter2027&utm_content={slug}"


# (name, date, time, image, product?, pos, kicker, title, sub, link, board, alt, description)
PINS = [
    ("pin75-kids-book", "2026-12-30", "20:00", COVER, True, "", "Winter break reading",
     "A Kid's Guide to Maple Tapping", "56 full-color pages, from tree to pancakes",
     utm(pn.SHOP + KIDSBOOK, "pin75"), "kids", "The cover of A Kid's Guide to Maple Tapping",
     "A real printed picture book that follows maple sap from the tree to the pancakes, with color photos on every page, "
     "Sweet Facts, seven hands-on activities and a how-to section for grown-ups."),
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
    else:
        os.makedirs(pn.OUT, exist_ok=True)
        for name, d, t, photo, product, pos, kicker, title, sub, link, board, alt, desc in PINS:
            html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
                    f'<style>{font_faces_local()} body{{margin:0}}</style></head><body>{pn.pin(photo, product, pos, kicker, title, sub, alt)}</body></html>')
            p = os.path.join(pn.OUT, name + ".html")
            open(p, "w").write(html)
            out.append(p)
    print(" ".join(out))
