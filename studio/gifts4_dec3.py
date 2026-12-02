"""Evening gift posts Thu Dec 3 - Sun Dec 6 2026 (gift22-25), Cyber Week. No discounts or coupons (Jim).
Every product photo shown whole (object-fit: contain). Prices from mapletapper.com/products.json (checked Dec 2).
Slide image rule (Nov 26): slide 2 always carries a photo (g2.mid with photo=...).
Business facts: only Jim-confirmed ones (family run; three generations tapping our Michigan family farm; made in North America;
lifetime guarantee on taps, tubing and equipment). St. Nicholas Day is Dec 6."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build import C, ROOT, headline, preview_html  # noqa: E402
from covers_v2 import PINE, SKY, NAVY, SNOW, logo_badge, tag, handle, rootdiv, data_uri  # noqa: E402
from closing import card  # noqa: E402
import gifts2_posts as g2  # noqa: E402
from gifts3_nov23 import product_cover  # noqa: E402

M, CR, G, R = C["maroon"], C["cream"], C["gold"], C["red"]
PR = lambda n: os.path.join(ROOT, "photos", "products", n)


def two_product_cover():
    return rootdiv(SNOW, (
        f'<div style="position: absolute; left: 56px; top: 60px">{tag("St. Nicholas Day", R, "#FFFFFF", 28)}</div>'
        f'<div style="position: absolute; right: 56px; top: 60px">{tag("Order by Dec 21", PINE, "#FFFFFF", 28)}</div>'
        f'<div style="position: absolute; left: 56px; top: 150px; width: 470px; height: 620px; border-radius: 30px; background: #FFFFFF; padding: 20px; box-sizing: border-box">'
        f'<img src="{data_uri(PR("pink_spiles.jpg"))}" alt="Ten pink maple tapping spiles" style="width: 100%; height: 100%; object-fit: contain"></div>'
        f'<div style="position: absolute; right: 56px; top: 150px; width: 470px; height: 620px; border-radius: 30px; background: #FFFFFF; padding: 20px; box-sizing: border-box">'
        f'<img src="{data_uri(PR("guide_book.jpg"))}" alt="The Guide to Maple Tapping book" style="width: 100%; height: 100%; object-fit: contain"></div>'
        f'<div style="position: absolute; left: 56px; right: 200px; top: 820px">' + headline("Little gifts for little shoes", 104, R, chk="title") + '</div>'
        + handle(PINE) + logo_badge(bg=CR, bottom=40, size=130)))


POSTS = [
 dict(n=22, slug="cyberweek", date="2026-12-03",
      cover=lambda: product_cover(PINE, CR, "Cyber Week", G, PINE, "Shop from the couch, tap in February", PR("kids_kit_flatlay.jpg"),
                                  "Kid's Maple Tree Tapping Kit laid out: taps, tubes, filters and the kids' book", 92),
      kicker="Pick by yard size", head="One click now, syrup in spring", photo="kids_kit_snow_jugs.jpg",
      items=["Kid’s Kit, 5 taps: $39.97", "Kit + Book, 10 taps: $39.97",
             "Deluxe Kit + Book, 20 taps: $69.96", "Ultimate Kit: $179.99"],
      price="Kits from $34.97", q="How many maples are in your yard?", close="One click is just the start."),
 dict(n=23, slug="teacher", date="2026-12-04",
      cover=lambda: product_cover(R, "#FFFFFF", "Teacher gift", G, M, "A science lesson they’ll still talk about in March",
                                  PR("kids_guide_cover_hi.jpg"), "The cover of A Kid's Guide to Maple Tapping", 84),
      kicker="For teachers and scout leaders", head="Tap the schoolyard maple", photo="kids_kit_flatlay.jpg",
      items=["A Kid’s Guide to Maple Tapping: $14.99", "Kid’s Kit, 5 taps and tubes: $39.97",
             "Measure the tree, track the sap, do the maple math"],
      price="Kid’s Kit + Kid’s Guide", q="Teachers: would your class try this?", close="One schoolyard maple is just the start."),
 dict(n=24, slug="giftcard", date="2026-12-05",
      cover=lambda: product_cover(NAVY, CR, "Can’t decide?", G, NAVY, "Let them pick their kit", PR("gift_card.jpg"),
                                  "A MapleTapper gift card", 112),
      kicker="The easy gift", head="A MapleTapper gift card", photo="deluxe_flatlay.jpg",
      items=["Gift cards from $10", "Sent by email, so it’s never too late", "Good for kits, spiles, filters, bottles and books",
             "Taps and tubing come with a lifetime guarantee"],
      price="Gift cards from $10", q="Who’s the hardest person on your list?", close="A gift card is just the start."),
 dict(n=25, slug="stnick", date="2026-12-06",
      cover=two_product_cover,
      kicker="Happy St. Nicholas Day", head="Small gifts, big adventure", photo="leaf_bottle_gold_cap.jpg",
      items=["Ten 5/16″ spiles, pink or white: $19.97", "Our tapping guides: $12.99 and $14.99",
             "3 maple-leaf glass bottles with gold caps: $33.79"],
      price="Little gifts from $12.99", q="Shoes, stockings, or both at your house?", close="A little gift is just the start."),
]

if __name__ == "__main__":
    g2.DEADLINE = "Order by Dec 21 to have it by Christmas"
    out = []
    for p in POSTS:
        n = p["n"]
        for k, html in ((1, p["cover"]()), (2, g2.mid(p)), (3, card(p["close"], 1080, 1350))):
            f = os.path.join(ROOT, "preview", f"gift{n:02d}-{k}-{p['slug']}.html")
            open(f, "w").write(preview_html(f"Gift {n} slide {k}", html))
            out.append(f)
    print(" ".join(out))
