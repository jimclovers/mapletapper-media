"""Last-call gift post Sun Dec 20 2026 (gift26). Order-by date Dec 21 (Jim). Prices checked in Shopify Dec 5:
Kit + Book $39.97 (book is NOT in the $34.97 kit), Kid's Kit $39.97, Deluxe Kit + Book $69.96, gift cards from $25 (checked Dec 20).
Product photos shown whole. No discounts or coupons."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build import C, ROOT, preview_html  # noqa: E402
from covers_v2 import PINE  # noqa: E402
from closing import card  # noqa: E402
import gifts2_posts as g2  # noqa: E402
from gifts3_nov23 import product_cover  # noqa: E402

M, CR, G, R = C["maroon"], C["cream"], C["gold"], C["red"]
PR = lambda n: os.path.join(ROOT, "photos", "products", n)

POSTS = [
 dict(n=26, slug="lastcall", date="2026-12-20",
      cover=lambda: product_cover(R, "#FFFFFF", "Last call", G, M, "Still time for a maple Christmas", PR("kit10_book.jpg"),
                                  "Maple tapping kit with 10 taps, blue tubes, a filter and the Guide to Maple Tapping", 96,
                                  right_tag="Order by Dec 21"),
      kicker="Last-minute gift ideas", head="Under the tree now, tapping in February", photo="kids_kit_flatlay.jpg",
      items=["Kit + Book, 10 taps: $39.97", "Kid’s Kit, 5 taps: $39.97",
             "Deluxe Kit + Book, 20 taps: $69.96", "Gift cards from $25, sent by email"],
      price="Kits from $34.97", q="Who on your list has a maple tree?", close="One gift is just the start."),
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
