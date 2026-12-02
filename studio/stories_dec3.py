"""Instagram Stories Thu Dec 3 - Sun Dec 6 2026, 1080x1920, one a day at 8:30am Central (same routine as Clovers Garden:
one Story each morning teasing that day's main post; image only, no caption). Keep words and the website out of the top ~250 px
and bottom ~300 px, where Instagram puts its own buttons."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build import C, DISPLAY, TYPE, ROOT, font_faces_local  # noqa: E402
from covers_v2 import data_uri  # noqa: E402

M, CR, G, R = C["maroon"], C["cream"], C["gold"], C["red"]
J = lambda n: os.path.join(ROOT, "photos", "jim", "nov14", n)
JJ = lambda n: os.path.join(ROOT, "photos", "jim", n)
LOGO = os.path.join(ROOT, "assets", "logo.png")

STORIES = [
    ("story-dec03", "Almanac · No. 25", "The magic number is 86", "How much sap makes a gallon of syrup?", JJ("milk_jug_tubing_blue.jpg"), "50% 75%"),
    ("story-dec04", "Almanac · No. 26", "Spot a maple with no leaves", "A winter tree-walk trick for kids", J("IMG_2643_branches_sky.jpg"), "50% 45%"),
    ("story-dec05", "Winter break project", "Is your tree big enough to tap?", "All you need is a string", J("IMG_2638_tree_tall.jpg"), "50% 50%"),
    ("story-dec06", "Almanac · No. 28", "Does tapping hurt the tree?", "The question we hear most", JJ("bucket_tubing_tap.jpg"), "60% 40%"),
]


def story(kicker, title, sub, photo, pos):
    return (f'<div data-root style="position: relative; width: 1080px; height: 1920px; overflow: hidden; background: {M}; font-family: {DISPLAY}">'
            f'<div style="position: absolute; left: 70px; right: 70px; top: 270px">'
            f'<div style="font-family: {TYPE}; font-size: 34px; letter-spacing: .08em; text-transform: uppercase; color: {G}">MapleTapper · {kicker}</div>'
            f'<div data-chk="title" style="margin-top: 18px; font-weight: 800; font-size: 104px; line-height: .98; letter-spacing: -.02em; color: {CR}">{title}</div></div>'
            f'<div style="position: absolute; left: 0; right: 0; top: 700px; height: 760px">'
            f'<img src="{data_uri(photo)}" alt="" style="width: 100%; height: 100%; object-fit: cover; object-position: {pos}; display: block"></div>'
            f'<div style="position: absolute; left: 70px; right: 70px; top: 1490px; display: flex; align-items: center; gap: 26px">'
            f'<div style="flex: none; width: 120px; height: 120px; border-radius: 50%; background: {CR}; display: flex; align-items: center; justify-content: center">'
            f'<img src="{data_uri(LOGO)}" alt="MapleTapper logo" style="width: 96px"></div>'
            f'<div><div data-chk="sub" style="font-weight: 700; font-size: 44px; line-height: 1.1; color: {CR}">{sub}</div>'
            f'<div style="margin-top: 8px; font-family: {TYPE}; font-size: 34px; color: {G}">New post today · mapletapper.com</div></div></div>'
            f'</div>')


if __name__ == "__main__":
    out = []
    for name, kicker, title, sub, photo, pos in STORIES:
        p = os.path.join(ROOT, "preview", name + ".html")
        open(p, "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{font_faces_local()} body{{margin:0}}</style></head>'
                          f'<body>{story(kicker, title, sub, photo, pos)}</body></html>')
        out.append(p)
    print(" ".join(out))
