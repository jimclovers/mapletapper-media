"""Pins Thu Dec 3 - Sun Dec 6 2026 (pin56-pin67), 1000x1500, 3 a day at 10am, 3pm, 8pm Central.
Jim (Dec 2): lead with great information (history, renewable resource, fun outdoor family activity), not sales.
So 9 of 12 pins teach and link to a blog article; 3 product pins (the site's best sellers Nov 2025-Mar 2026: 10-tap kits,
filters, Deluxe Kit) still teach one thing first. Products never cropped (contain).

Facts (2+ sources each, own words):
- Indigenous peoples of northeastern North America were the first to collect maple sap and make sweeteners, and taught European settlers:
  Penn State Extension; Audubon Vermont (Abenaki history); FAO; Atlas Obscura; UMaine 7036 ("long before recorded history").
- Sugar maples grow wild only in eastern North America; nearly all maple syrup is North American: Penn State Ext.; Britannica; Canada.ca.
- Renewable: the same healthy trees are tapped year after year; many tapped trees are over 100 years old; tapholes close in a year or two:
  Canadian Encyclopedia; Maple from Canada; Penn State Ext.; UVM Proctor (compartmentalization).
- Rule of 86 / 2% sap: see lessons_dec3.py. Fresh sap is mostly water (about 2% sugar -> about 98% water): Univ. of Minnesota Ext.; UW Ext.
- Opposite branching (MAD Horse): see lessons_dec3.py.
- Sap runs with freezing nights and days in the 40s; season about 4-6 weeks: see lessons_nov23.py.
- Sugar sand = gritty minerals that settle out as sap is boiled; filter hot syrup to remove it: UMaine 7036; Cornell Maple; UVM.
- Sugar on snow: hot boiled-down syrup poured on packed snow turns to soft maple taffy, a sugaring-season tradition: Vermont Maple Sugar
  Makers' Assn; Cornell Maple (confections notebook).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build import font_faces_local  # noqa: E402
from pins_nov16 import pin, utm, SHOP, BLOG, PROD, OUT, J, JJ, PR  # noqa: E402

PROD = dict(PROD, kit10book="maple-tree-tapping-kit-includes-5-16-tree-saver-taps-spiles-plus-3-foot-drop-line-tubes-pack-of-10-and-80-page-fully-illustrated-guide-to-maple-tapping-book-1-quart-sap-filter",
            filters="maple-syrup-filters-three-piece-set-one-quart-size-for-small-batches")

# (name, date, time, image, product?, pos, kicker, title, sub, link, board, alt, description)
PINS = [
    ("pin56-history", "2026-12-03", "10:00", J("IMG_2834_gold_canopy_wide.jpg"), False, "50% 50%", "Maple history",
     "Who Made Maple Syrup First?", "Indigenous peoples of the Northeast, long before Europeans arrived",
     utm(BLOG + "maple-tapping-101/", "pin56"), "tips", "A wide maple canopy in green and gold",
     "Maple sugaring began with the Indigenous peoples of northeastern North America, who collected maple sap and made sweeteners long before Europeans arrived, then shared what they knew with settlers."),
    ("pin57-rule-of-86", "2026-12-03", "15:00", JJ("milk_jug_tubing_blue.jpg"), False, "50% 70%", "Maple math",
     "The Rule of 86: How Much Sap Makes Syrup?", "Divide 86 by the sugar in your sap",
     utm(BLOG + "how-to-make-maple-syrup/", "pin57"), "tips", "A maple tap with blue tubing running into a milk jug",
     "The Rule of 86: divide 86 by the percent sugar in your sap to find the gallons needed for 1 gallon of syrup. 2% sap takes about 43 gallons; 1% sap takes 86."),
    ("pin58-start-ten", "2026-12-03", "20:00", PR("kit10_book.jpg"), True, "", "Backyard sugaring",
     "Your First Season: Start With 10 Taps", "Taps, tubes, a filter and our 80-page guide",
     utm(SHOP + PROD["kit10book"], "pin58"), "backyard", "Maple tapping kit with 10 taps, blue tubes, a filter, recipe cards and the Guide to Maple Tapping",
     "Starting maple tapping? Ten taps is a great first season for a family with a few big maples. Our kit has 10 food-grade taps and tubes, a filter and our 80-page Guide to Maple Tapping."),
    ("pin59-renewable", "2026-12-04", "10:00", J("IMG_2638_tree_tall.jpg"), False, "50% 45%", "A renewable treat",
     "The Same Maple, Year After Year", "Healthy trees are tapped for generations",
     utm(BLOG + "common-questions/", "pin59"), "tips", "A big round maple alone on a green lawn",
     "Maple syrup is a renewable resource: nothing is cut down. Healthy maples are tapped year after year, many tapped trees are over 100 years old, and the small taphole closes over in a year or two."),
    ("pin60-winter-id", "2026-12-04", "15:00", J("IMG_2643_branches_sky.jpg"), False, "50% 45%", "Tree detective",
     "How to Spot a Maple in Winter", "Look for twigs and buds in matching pairs",
     utm(BLOG + "marking-maple-trees-for-easy-identification/", "pin60"), "treeid", "Looking up into maple branches against a blue sky",
     "Identify maple trees in winter: maples have opposite branching, with buds and twigs in pairs. Remember MAD Horse: maple, ash, dogwood and horse chestnut. Then check bark and fallen leaves."),
    ("pin61-sugar-sand", "2026-12-04", "20:00", PR("filters_pour.jpg"), True, "", "Finishing tip",
     "Why Filter Maple Syrup?", "To catch gritty “sugar sand”",
     utm(SHOP + PROD["filters"], "pin61"), "tips", "Hot maple syrup poured through a white one-quart filter",
     "Boiling sap leaves gritty minerals called sugar sand. Pour hot syrup through a filter for clear, smooth syrup. Our reusable one-quart filters are made for small batches."),
    ("pin62-measure", "2026-12-05", "10:00", JJ("bucket_tubing_tap.jpg"), False, "60% 40%", "Kids' project",
     "Is Your Tree Big Enough to Tap?", "38 inches around = about 12 inches across",
     utm(BLOG + "maple-tapping-101/", "pin62"), "kids", "A maple tap and blue tubing on a big trunk in the snow",
     "A winter-break math project: measure around a maple 4½ feet up and divide by 3.14. Trees at least 12 inches across (about 38 inches around) are big enough for one tap."),
    ("pin63-why-sap-runs", "2026-12-05", "15:00", PR("kids_kit_snow_jugs.jpg"), False, "50% 45%", "How it works",
     "Why Does Maple Sap Run?", "Freezing nights + days in the 40s",
     utm(BLOG + "when-to-tap-maple-trees/", "pin63"), "tips", "Blue tubing from maple taps into jugs in a snowy woods",
     "Maple sap flows when nights drop below freezing and days warm into the 40s. The freeze and thaw builds pressure in the tree. The season usually lasts about 4 to 6 weeks."),
    ("pin64-sugar-on-snow", "2026-12-05", "20:00", JJ("milk_jug_tubing.jpg"), False, "50% 60%", "Family fun",
     "Sugar on Snow: A Sugaring Tradition", "Hot syrup on clean snow turns to maple taffy",
     utm(BLOG + "jack-wax-on-snow/", "pin64"), "kids", "A maple tap with tubing running into a jug in the snow",
     "Sugar on snow (jack wax) is a favorite sugaring-season tradition: boiled-down maple syrup poured over clean packed snow turns into chewy maple taffy. A grown-up handles the hot syrup."),
    ("pin65-tree-health", "2026-12-06", "10:00", J("IMG_2630_canopy_branch.jpg"), False, "50% 50%", "Good question",
     "Does Tapping Hurt a Maple Tree?", "A healthy tree walls off the hole and keeps growing",
     utm(BLOG + "common-questions/", "pin65"), "tips", "Close-up of ridged maple bark",
     "Does tapping hurt maple trees? A healthy maple seals off the small taphole and grows new wood over it. Tap trees at least 12 inches across, use 5/16-inch spouts and skip old holes."),
    ("pin66-deluxe", "2026-12-06", "15:00", PR("deluxe_flatlay.jpg"), True, "", "A yard full of maples",
     "Tap 20 Trees This Season", "Taps, tubes, filter, drill bit and our guide",
     utm(SHOP + PROD["deluxe"], "pin66"), "backyard", "Deluxe maple tapping kit laid out",
     "Got a yard full of maples? Our Deluxe Kit + Book has 20 food-grade taps and tubes, a sap filter, a drill bit and our 80-page Guide to Maple Tapping. Lifetime guarantee on taps and tubes."),
    ("pin67-sap-water", "2026-12-06", "20:00", J("IMG_2607_looking_up_trunks.jpg"), False, "50% 40%", "Surprising fact",
     "Maple Sap Is About 98% Water", "Clear, cold and only faintly sweet",
     utm(BLOG + "maple-water/", "pin67"), "tips", "Gold and orange maple leaves against a blue sky",
     "Fresh maple sap looks like water and tastes only faintly sweet: it's about 2% sugar and 98% water. That's why it takes so much boiling to make syrup."),
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    out = []
    for name, d, t, photo, product, pos, kicker, title, sub, link, board, alt, desc in PINS:
        html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
                f'<style>{font_faces_local()} body{{margin:0}}</style></head><body>{pin(photo, product, pos, kicker, title, sub, alt)}</body></html>')
        p = os.path.join(OUT, name + ".html")
        open(p, "w").write(html)
        out.append(p)
    print(" ".join(out))
