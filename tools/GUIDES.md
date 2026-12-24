# Writing a travel guide for a trip

Each trip page can offer one PDF guide. Its content is `_data/guides/<slug>.yml`; `python3 tools/build_trip_guide.py <slug>`
turns that into `assets/maps/<slug>-travel-guide.pdf`, three preview pictures and `_data/guide_info/<slug>.json`.
`guide_pdf: /assets/maps/<slug>-travel-guide.pdf` in the trip's front matter makes the download section appear.
**`_data/guides/mysore.yml` is the model: copy its structure, its length and its tone.**

## Facts
- The trip page is the source for what was done, paid, eaten and where the night was spent. Never change or contradict it, and never
  invent a first-hand experience. Mark each day `tag: "The day I did"` or `"A plan, not done yet"`; say which one the page supports.
- Anything looked up online (timings, prices, closing days, popular food and shops, extra places) must be worded as such: "about ₹50",
  "₹120 reported", "I have not eaten here". When sources disagree, say "about" or "check first". If a price is not found, say "Ask at the gate".
- Clock times are suggestions unless the page gives them. Check that opening hours, closing days and distances fit the timetable.
- Private: never write names of companions, phone numbers of private people, booking or ticket numbers, seats, emails or home addresses.
  Do not use ticket, bill or booking images in the guide.
- Plain, short English in the first person, as on the page. No em dashes. Never use the word "free" about the guide itself.

## Fields that differ from Mysore
- `cover_word`: one word, or a list of two for two lines. `cover_local`: the name in the local script. `cover_photo`: one of the owner's own
  strong photos from `assets/images/<slug>/` (look at it), with `cover_crop: [left, top, right, bottom]` in pixels to cut away borders, handles or
  printed text. The space is roughly 5:6, portrait. `colors`: pick main (dark), accent (light, the cover background), dark to suit the place. The main
  colour must read clearly on the accent. Give each trip its own look.
- `places`: at most 24. Every place on any day map. `lat`/`lng` from OpenStreetMap (Overpass or photon.komoot.io), not guessed. `q` is searched in Google Maps
  with `, <city>` added; start it with `=` to search it exactly as written (use this for places in another town: `"=Badami Caves, Badami, Karnataka"`).
- `stay`: `{name, q, text}`; `title` changes the heading (for a one-day trip: "If you stay a night"). Not needed: a `zostel` place.
- A day needs `title, tag, map, map_note, facts (exactly 4), carry (4), blanks (2 or 3), rows, photos (3 or 4)`. `route` is optional: leave it out where there is no
  road (treks). At most 9 stops in it, from start to end. `mode: walking` for walking routes. `far: [key]` keeps a distant place off the zoomed day map. `lines: false` draws pins only.
  Every key in `rows` must be in that day's `map`. 6 to 10 rows a day. `day_start` in the trip is respected.
- `overview_far: [key]`: far places left off the overview map. `shops`/`shops_title`/`shop_photos` can be left out (treks). `extras`: 4 or 5 places not on the page's plan,
  each with a photo. `weather`: paste the ready block. `inside`: 8 short bullets that are true for this guide.
- `prices` at most 12 rows, `backup` 4 to 6, `food` 5 to 8, `shops` 4 to 7, `before` 5 to 7.

## Photos
Use the owner's photos first. For extras and gaps: `python3 tools/guide_photos.py find <slug> <key> "words"` (or `"Category:..."`), **look at the contact sheet**,
then `... use <slug> <key> <number> <file-name>`. It saves the picture and writes the credit. Name extras `extra-<place>`. Only use a photo that clearly shows the right place.

## The trip page
Small additions only: `guide_pdf`, and a `### More places to see` section with the extras' photos, like the one in `_trips/mysore.md` (before Food, or before the last sections).
Leave the owner's words, amounts, dates and photos alone.

## Check
Run the builder until it prints no `SPILL` line. Then look at every page as a picture: nothing cut, photos show what the caption says, pins are where they should be, and the road line makes sense.
