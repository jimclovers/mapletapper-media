# MapleTapper studio (build tools backup)

The scripts that make the MapleTapper Instagram slides and Reels, kept here so a new Claude chat can pick up where the last one left off.

- `build.py`, `post0*.py`, `tree0*.py`, `bonus01.py`, `funfacts.py`: carousel slides (1080x1350), rendered with `render.js` (Playwright).
- `reels/build_reel.py`: Reels from Jim's video clips (maroon frame, captions, fact cards).
- `reels/photo_reel.py`: photo-montage Reels (full-bleed photos, color labels, lesson + call-to-action cards).
- `captions/`: final Instagram captions for every scheduled post.
- `tools/meta_audit.py`: checks that no photo or video carries hidden location/date data before posting.

House rules every post follows: facts checked against 2+ sources and rewritten in our own words; main house and license plates blurred, no location data; AI pictures carry no AI label of any kind: no tag on the slide, no caption note, no Instagram label (isAiGenerated false). Jim's call, Nov 4 2026: do only what Meta requires, and Meta only requires its label for photorealistic AI video or realistic AI audio (turn it on if we ever post those). Never call an AI picture a real photo; never AI people; brand colors maroon #7A1E1A, red #C8321F, gold #F4B63F, cream #FFF5DE; fonts Bricolage Grotesque + Special Elite.

Logo rule (Jim, Nov 7 2026): every carousel and Reel shows the MapleTapper logo (studio/assets/logo.png, the version with www.mapletapper.com) at least once, on the last slide / end card. The logo is dark brown on transparent, so place it on cream or gold, or on a cream badge over maroon. Never over a photo.

Call-to-action rule (Jim, Nov 8 2026): no "Next up" teaser boxes on slides, since they point nowhere. The box beside the logo on the last slide asks for a direct action tied to the post ("Your turn · comment below" + a short question, or share a photo / tag @mapletapper). Captions end with the comment question, then "🔔 Follow @mapletapper (Facebook: MapleTapper) so you don't miss tomorrow's post: ...".

Photo rule (Jim, Nov 8 2026): never show people boiling sap next to a propane tank (safety). Show maple tapping with the tubing-and-bucket setup instead (plenty in Drive: Clover's Maple Tapping Photos, e.g. maple-tapping-tube-through-lid, tube and tree). The kid's BUCKET kit is not sold; the Kid's Maple Tree Tapping Kit is the tubing version, so never use the kid's bucket kit product photo.

Guarantee (Jim, Nov 8 2026): all MapleTapper taps, tubing and equipment carry a lifetime guarantee. Jim: in years of selling, no tap or tube has deteriorated or been returned for failure. OK to say: lifetime guarantee; food-grade; made to last for years; in all our years selling, we've never had a tap or tube fail with regular use and good care. Do NOT name or describe other sellers' or overseas products (no claims about others without documented proof); keep it positive about ours. OK as a general buyer tip: not every tube or tap sold online is made for food (some tubing is made for oil, grease or industrial use), so check that tubing and taps are food-grade and made for maple sap. Ours are.

## Maple Kitchen recipe series
- Ink-and-watercolor illustrations (dish only, no syrup bottle or leaves). Built by studio/kitchen.py from studio/kitchen_recipes.py.
- Heading on slide 2 is "Ingredients".
- Uses the watercolor-style logo assets/logo_rough2.png (made by logo_rough.py --strong). Maple Kitchen ONLY; every other post keeps the regular logo.
- Last slide says the free cookbook is coming until the mapletapper.com/pages/maple-kitchen page and signup email are live (BOOK_LIVE in kitchen.py).
- Every recipe drawing must look different (it all goes into one cookbook): vary the vessel (mug, jar, skillet, tin, stoneware, copper, glass), its color and the setting (board, coaster, towel, side plate). Log used vessels below and don't repeat back-to-back.
  - 01 carrots: white oval dish, blue rim · 02 cocoa: speckled brown stoneware mug · 03 granola: glass mason jar · 04 sap tea: glass mug on wooden coaster · 05 pumpkin pie: rust-red stoneware pie dish + slice on cream plate · 06 pecan pie: tin pie pan on wooden board + slice with vanilla ice cream on sage-green plate · 07 whipped cream: copper bowl with whisk · 08 sweet potatoes: black cast-iron skillet, linen towel · 09 cranberry sauce: blue enamel saucepan, wooden spoon · 10 cinnamon butter: white fluted ramekin + rolls on blue-striped linen · 11 turkey sandwich: dark slate board · 12 candied pecans: kraft-paper gift box, red baker’s twine · 13 kettle popcorn: red-and-white striped paper bucket, blue gingham · 14 sugar cookies: black wire rack on sage linen · 15 maple cream: glass flip-top jar + toast on white marble board

## Grid variety (Jim, Nov 11 2026)
Covers rotate styles so the IG grid isn't all maroon bands: full real photo, close-up texture with big white words, cream watercolor (Maple Kitchen), bright solid color (sky blue #9FD3F0, pine #1F4A36, navy #16233F, gold, snow #F7F4EE), product flat-lay, Reel video frame. Max 1 maroon-band cover per row of 3. Small round logo badge on every cover. Builder: studio/covers_v2.py (helpers: logo_badge, tag, handle). Nov 12-15 covers replaced with *-1-cover-v2.jpg (post07-10, gift04-06); gift07 keeps its maroon cover on purpose.

## Leaf bottle rule (Jim, Nov 11 2026)
Whenever the maple-leaf glass bottles appear (covers, inner slides, pins, Reels), show the gold cap on top. Never crop the cap off. Use photos with the cap on, e.g. studio/photos/products/leaf_bottle_gold_cap.jpg.

## Standard closing (Jim, Nov 11 2026) - every carousel and video
Last slide of every carousel / last 5-8 s of every video. Warm invitation, not a sales pitch: no "buy now", "shop today" or prices. Builder: studio/closing.py (card(topic, w, h)).
- Line 1 (swap per post): "[Today's topic] is just the start."  Default: "Beautiful maple trees are just the start."
- On screen: "Tapping kits, food-grade spiles and tubing, plus our tapping guide and kids' book." + mapletapper.com + "Everything your family needs to make pure maple syrup."
- Spoken: "[Topic] is just the start. You'll find tapping kits, food-grade spiles and tubing, plus our tapping guide and kids' book, at Maple Tapper dot com. Everything your family needs to make pure maple syrup."
- No "buckets" (none sold now). Real MapleTapper photo on the card; logo + website big enough to read on a phone; on Reels keep them above the bottom ~300 px.
- A "who we are" line (like Clovers' "Three generations...") is still to be chosen. Never use a business claim (family owned, years, made in USA) until Jim confirms it.
- The "Your turn · comment below" box moves to the slide before the closing.
- Every line must teach something specific in plain words.

## Narration (Jim, Nov 11 2026)
- Voice: ElevenLabs "Holden - Warm Midwest Narrator" (oXpouBLuKFVTJwcJO3YL), model eleven_v4 (same as Clovers).
- Script first, one sentence per scene, each teaching something; [pause] between scenes. Split at the pauses (silencedetect), time each scene to its sentence + ~0.5 s, no dead air. Say "Maple Tapper dot com". Loudnorm to about -14 LUFS for phones.
- AI voice = turn on Meta's AI label when scheduling (instagramData.isAiGenerated). Jim's own voice needs no label.
- Tell Jim the credit cost every time (sample: ~416 credits per take of a 28 s script).

## Business facts Jim confirmed (Nov 11 2026) - use only these
- MapleTapper is family run. Say "family run" / "a family business" without naming who.
- Mission angle: getting people outside tapping maple trees and making pure maple syrup; a back-to-nature activity.
- Gear: say "made in North America" (mix of USA and Canada). Don't say "Made in USA" for the line as a whole.
- Never mention that we make syrup ourselves (we don't sell syrup; people would ask to buy it).
- Books: "our Guide to Maple Tapping" and "our Kid's Guide to Maple Tapping". Don't name the author.
- No start year / years-in-business claim (not given).

## Closing: who-we-are line + tagline (Jim, Nov 11 2026)
- Who we are (on every closing card, italic, under the "Everything your family needs..." line): "Three generations tapping our Michigan family farm, and we love getting you started."
- Tagline (under mapletapper.com on the card, last spoken line, and a good caption sign-off): "Tap a tree this season and see what sweet things happen!" (already on mapletapper.com/pages/about-us)
- Confirmed fact: "three generations tapping our Michigan farm" may be used.
- Never use "We'll show you how, bring you the gear, and be there for you" (sounds like we'll meet them in the woods).

## Never crop products (Jim, Nov 14 2026)
Every product photo (kits, bottles with gold caps, spiles, books, gift card) must show the WHOLE product on every slide, cover and pin. Use object-fit: contain (or a box sized to the photo), never object-fit: cover or a zoomed crop on a product image. Before scheduling, open every rendered slide and check that no product, bottle top or kit piece is cut off at any edge. Scenery photos (trees, snow, bark) may still be cropped.
Known bad (already published, can't be swapped on Instagram): gift04 Ultimate cover (kit cut off), gift05 stocking stuffers cover (bottle tops cut off).

## Slide image rule (Jim, Nov 26 2026)
1. A picture on EVERY page. No text-only pages or slides, on any channel: fun-fact cards, how-to steps, gear lists, "at a glance", "your turn" pages, Reel covers, TikTok slides, YouTube Shorts, Pinterest pins. Every page needs a visual, even a small one: a real photo, a graphic, a chart, an illustration from our maple books, or an AI sketch.
2. Real MapleTapper photos first (taps, tubing, buckets, trees, sap, boiling, syrup, kids tapping). Book illustrations next. AI sketches only to fill a gap. A small round photo in a corner counts when the page is mostly text.
3. Before any post goes out, check every page has an image. Fix text-only pages in posts already scheduled or in drafts.
4. Usual rules still apply to every image: no dates, no hidden location data, blur the main house only, existing AI-label rule, never crop products, no drawn leaves for leaf ID.

## Safe zone + feed preview check (Jim, Dec 21 2026) - every post, before scheduling
Facebook shows multi-photo posts as a grid that trims each 1080x1350 slide (about 90 px off each side in the 3-photo layout; the small tiles in the 4-photo layout also lose the top and bottom). The Instagram profile grid trims about 34 px off each side of the cover. The Dec 20 "Last call" post went out with its first and last letters cut off on Facebook because text sat 56 px from the edge.
1. Keep every line of text, tag, pill and the logo at least 110 px in from the left and right edges (build.column pads 110 px; covers use left/right 110px). Photos and color blocks may still run to the edge.
2. render.js fails any slide with text or the logo inside 100 px of a side ("SAFEZONE ..."). Fix every SAFEZONE, OUTSIDE and OVERLAP line before exporting.
3. Run `python3 studio/tools/feed_preview.py preview.png posts/<post>/<post>-1.jpg ...` for each post and open the PNG. It shows the Facebook grid, the Instagram grid tile and each full slide with the safe-zone lines. Nothing may be cut in the Facebook big tile or the 2:3 tiles. Do this before uploading to Metricool, and include the previews when sending Jim the weekly preview.
