---
title: Nashik and Trimbakeshwar
seo_title: "Nashik and Trimbakeshwar Trip: Sula, Temple, Cost"   # shown in Google and the browser tab
state: Maharashtra
date: 2025-06-19            # used to sort trips, newest first
summary: "Three days in the first rains: the ghats from a sleeper coach, wine at Sula Vineyards, the black stone temple at Trimbakeshwar and lamps at Ram Kund, with what each part cost."
month: "June 2025"
days_count: 3
best_season: "Oct – Feb (Jun – Sep for green hills and rain)"
cost_note: "per person, sharing with two friends, with trains both ways from Mumbai"
stay_short: "Hotel Panchvati Inn, Nashik"

cover: /assets/images/nashik/cover.jpg
cover_alt: "A collage: a railway bridge in the green ghats, the path at Sula Vineyards, the Trimbakeshwar temple in the rain, and a diya at Ram Kund"
cover_strip: true             # show the cover whole at full width
card: /assets/images/nashik/card.jpg
banner: /assets/images/nashik/banner.svg
gallery: []
# Printable guide, made by tools/build_trip_guide.py from _data/guides/nashik.yml
guide_pdf: /assets/maps/nashik-travel-guide.pdf

# The two pages of this trip link to each other at the top of the page.
series: maharashtra-trip
series_order: 2
series_title: "The Maharashtra trip"
series_label: "Nashik and Trimbakeshwar"

instagram:
  - https://www.instagram.com/p/DLTu-9YKDfc/
  - https://www.instagram.com/p/DLWSaF-TEvX/
  - https://www.instagram.com/reel/DRi61P5iQcT/

expenses:                   # rupees, per person
  - category: Stay
    note: "My share of one night at Hotel Panchvati Inn, ₹3,500 for three. I paid nothing for the other two nights"
    amount: 1167
  - category: Trains
    note: "Mumbai to Nashik ₹151 in sleeper, and about the same coming back"
    amount: 302
  - category: Cabs, autos and van
    note: "My share. It includes the shared van to Trimbakeshwar, ₹40 each way"
    amount: 601
  - category: Food and drink
    note: "My share of the meals, sweets, tea and street food"
    amount: 916
  - category: Entry tickets
    note: "Sula tour and tasting ₹600, Trimbakeshwar ₹200"
    amount: 800
  - category: Shopping
    note: "Wine, a gift box and keychains from Sula ₹708, a raincoat ₹80"
    amount: 788
  - category: Temple offerings and small things
    note: "Flowers, tilak, shoe stand and a donation, about"
    amount: 100

things_to_do:
  - "Take the day train from Mumbai to Nashik in the rains, for the ghats"
  - "Do the winery tour and tasting at Sula, then stay for the evening light"
  - "Float a diya at Ram Kund after sunset"
  - "Walk to the lake at Trimbak after the temple"
  - "Eat chaat and kulfi at Shalimar"
things_to_skip:
  - "Trimbakeshwar without checking the news first: the temple closes for works and busy days"
  - "An umbrella at Trimbak. A raincoat is much better in that wind"
  - "Driving after the tasting at Sula"

eat:
  - name: "Hotel 7/12, Nashik"
    note: "Late lunch on the road to the vineyards, ₹500 for two"
    map: "https://www.google.com/maps/search/?api=1&query=Hotel+7+12+Nashik"
  - name: "Shalimar, Nashik"
    note: "Chaat, bhaji pav and kulfi on the street. ₹510 for three"
    map: "https://www.google.com/maps/search/?api=1&query=Shalimar+Nashik"
  - name: "Trimbak market"
    note: "Hot tea and roasted corn in the rain. ₹30 each time"
    map: "https://www.google.com/maps/search/?api=1&query=Trimbakeshwar+market"
  - name: "On the train to Nashik"
    note: "Samosa and vada pav from the sellers, ₹30 each time"

details:
  - label: Getting there
    value: "By train from Mumbai, about 3 hours 20 minutes. ₹151 each in sleeper"
  - label: Where I stayed
    value: "Hotel Panchvati Inn, Nashik"
  - label: Nashik to Trimbakeshwar
    value: "About 28 km. Shared van, ₹40 each way"
  - label: Weather
    value: "June to September is the monsoon. October to February is dry and pleasant"
  - label: How long
    value: "3 days with the train. With 2 days, do one at Sula and one at Trimbakeshwar"
  - label: Carry
    value: "A raincoat, shoes that can get wet, cash for vans and temples, and an ID for the wine tasting"
  - label: Budget level
    value: "Backpacker, with one hotel night"

planner_note: "The three days as I did them. Do Sula on a weekday if you can, because it is cheaper and quieter."

# Coordinates come from my photos, or are picked by eye. "route" opens in Google Maps with every stop in order.
days:
  - title: "Train through the ghats to Nashik"
    route: "https://www.google.com/maps/dir/?api=1&origin=19.0696,72.8915&destination=20.0319,73.6982&waypoints=19.6733,73.5189%7C19.9476,73.8421&travelmode=driving"
    stops:
      - name: "Lokmanya Tilak Terminus"
        type: train
        note: "11061 Jaynagar Express at 11:30 AM. Sleeper, about ₹151 each"
        lat: 19.0696
        lng: 72.8915
      - name: "Kasara ghat"
        type: waterfall
        note: "Seen from the train: green hills, bridges and waterfalls in the rain"
        lat: 19.67329
        lng: 73.51892
      - name: "Nashik Road station"
        type: train
        note: "Reach at 2:50 PM. ₹350 by auto to the hotel, for three"
        lat: 19.9476
        lng: 73.8421
      - name: "Hotel 7/12"
        type: town
        note: "Late lunch. Maharashtrian food"
        lat: 20.0319
        lng: 73.6982
  - title: "Sula Vineyards"
    route: "https://www.google.com/maps/dir/?api=1&origin=19.9947,73.7632&destination=20.0057,73.6877&travelmode=driving"
    stops:
      - name: "Panchavati, Nashik"
        type: home
        note: "Start late. Sula is best in the afternoon"
        lat: 19.9947
        lng: 73.7632
      - name: "Sula Vineyards"
        type: hill
        note: "Winery tour and tasting, ₹600. Stay for the evening light"
        lat: 20.0057
        lng: 73.6877
  - title: "Trimbakeshwar and Ram Kund"
    route: "https://www.google.com/maps/dir/?api=1&origin=19.9947,73.7632&destination=20.0025,73.7863&waypoints=19.9323,73.5311%7C19.9316,73.5302%7C20.0083,73.7925&travelmode=driving"
    stops:
      - name: "Nashik"
        type: home
        note: "Breakfast, then a shared van, ₹40 each"
        lat: 19.9947
        lng: 73.7632
      - name: "Trimbakeshwar Temple"
        type: temple
        note: "₹200 for the paid line. Check that it is open before you go"
        lat: 19.9323
        lng: 73.5311
      - name: "The lake at Trimbak"
        type: hill
        note: "A short walk from the temple, with the hills behind it"
        lat: 19.9316
        lng: 73.5302
      - name: "Ram Kund, Nashik"
        type: temple
        note: "Float a diya on the Godavari after sunset"
        lat: 20.0083
        lng: 73.7925
      - name: "Shalimar, Nashik"
        type: town
        note: "Street food for dinner: chaat, bhaji pav and kulfi"
        lat: 20.0025
        lng: 73.7863
credits:
  - title: "Brahmagiri a mountain range of Maharashtra"
    author: "Ketankale"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Brahmagiri_a_mountain_range_of_Maharashtra.jpg"
  - title: "Anjaneri mountain,nashik"
    author: "Mahi29"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Anjaneri_mountain,nashik.jpg"
  - title: "Someshwar Dhabdaba,nashik"
    author: "Mahi29"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Someshwar_Dhabdaba,nashik.jpg"
  - title: "Kalaram Temple, Panchavati, Nashik"
    author: "K.Venkataramana"
    license: "CC0"
    license_url: "http://creativecommons.org/publicdomain/zero/1.0/deed.en"
    source: "https://commons.wikimedia.org/wiki/File:Kalaram_Temple,_Panchavati,_Nashik.jpg"
  - title: "Pandavleni Caves Nashik"
    author: "Katyare"
    license: "CC BY-SA 3.0"
    license_url: "https://creativecommons.org/licenses/by-sa/3.0"
    source: "https://commons.wikimedia.org/wiki/File:Pandavleni_Caves_Nashik.jpg"
---

Three days around Nashik in the first rains, with two friends: up through the ghats by train from Mumbai, wine at Sula Vineyards, the black stone temple at Trimbakeshwar, and lamps on the Godavari. The [day-wise plan with maps](#day-planner) is further down, and the city half of the trip is on the [Mumbai page]({{ '/trips/mumbai/' | relative_url }}).

<div class="callout"><strong>Going before the end of January 2027? The temple is closed.</strong> Trimbakeshwar temple and Kushavarta kund are <a href="https://www.freepressjournal.in/lifestyle/trimbakeshwar-temple-to-remain-closed-for-58-days-ahead-of-kumbh-mela-check-dates-and-more-details" target="_blank" rel="noopener">closed to visitors from 5 December 2026 to 31 January 2027</a> for works before the Kumbh Mela. The main bathing days of the Kumbh are <a href="https://deccanchronicle.com/nation/nashik-kumbh-mela-2027-to-begin-with-flag-hoisting-on-october-31-2026-1882836" target="_blank" rel="noopener">2 August, 31 August and 11 September 2027</a>, so expect very big crowds and full hotels in Nashik around those dates.</div>

{% include postcards.html label="Postcards from Nashik" items="ghat-viaduct.webp|A bridge in the ghats;;sula-path.webp|Sula Vineyards;;trimbak-temple.webp|Trimbakeshwar;;ramkund-diya.webp|A diya at Ram Kund;;ghat-waterfall.webp|A waterfall by the track;;sula-barrels.webp|The barrel room;;trimbak-lake.webp|The lake at Trimbak;;hotel-712.webp|Hotel 7/12;;ramkund.webp|Ram Kund" %}

### Weather and when to go

I went in the third week of June, just as the rains had started. The hills were green and the waterfalls were running.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Months</th><th>What it is like</th><th>Good for</th></tr></thead><tbody>
<tr><td>June to September</td><td>Monsoon. About 180 mm of rain in June and over 300 mm in July, much less than Mumbai</td><td>The train ride, green hills and Trimbak</td></tr>
<tr><td>October to February</td><td>Dry, with cool mornings and evenings</td><td>The easiest months</td></tr>
<tr><td>March to May</td><td>Hot</td><td>Early mornings and evenings only</td></tr>
</tbody></table></div>

The rain figures are from [Nomad Season](https://nomadseason.com/climate/india/maharashtra/nashik.html). Check the forecast before you leave in the monsoon.

### The train from Mumbai

This is a very pretty train ride, and it cost ₹151. The line climbs from Mumbai to Nashik through the ghats, and in the rains you pass bridges, tunnels, green valleys and waterfalls right beside the track. Take a **day train** and a **sleeper coach**, because the windows open. Buy samosa and vada pav from the sellers.

<div class="shots stories">
{% include shot.html file="ghat-viaduct.webp" class="full" caption="A railway bridge over the valley" %}
{% include shot.html file="ghat-waterfall.webp" class="full" caption="A waterfall beside the track" %}
{% include shot.html file="train-window.webp" class="full" caption="The view from the seat" %}
{% include shot.html file="train-samosa.webp" class="full" caption="Samosa on the train" %}
{% include shot.html file="train-vada-pav.webp" class="full" caption="Vada pav in newspaper" %}
</div>
<div class="table-scroll"><table class="timetable"><thead><tr><th>Train</th><th>When</th><th>Time</th><th>I paid</th></tr></thead><tbody>
<tr><td>Mumbai LTT to Nashik Road, 11061 Jaynagar Express</td><td>19 June</td><td>11:30 AM to 2:50 PM</td><td>₹151, sleeper</td></tr>
<tr><td>Nashik Road to Mumbai CSMT, 17611 Rajyarani Express</td><td>22 June</td><td>6:15 AM to 10:07 AM</td><td>About the same, sleeper</td></tr>
</tbody></table></div>

{% include shot.html file="ticket-ltt-nk.webp" class="map" caption="Mumbai to Nashik, ₹454.05 for three (details hidden)" %}
{% include shot.html file="ticket-nk-csmt.webp" class="map" caption="Nashik to Mumbai, the early train back (details hidden)" %}

### Where to stay

We had one night at **Hotel Panchvati Inn** on Trimbak Road in Nashik, ₹3,500, which I have split between the three of us. Staying in the city works well, because Sula, Trimbakeshwar and Ram Kund are in different directions.

### Getting around, and what we paid

All of these are for three people together, unless it says each.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Ride</th><th>We paid</th></tr></thead><tbody>
<tr><td>Nashik Road station to the hotel (auto)</td><td>₹350</td></tr>
<tr><td>Nashik to Trimbakeshwar (shared van)</td><td>₹120 each way, so ₹40 each</td></tr>
<tr><td>Hotel to Ram Kund (auto)</td><td>₹70</td></tr>
<tr><td>Ram Kund to Shalimar (auto)</td><td>₹90</td></tr>
<tr><td>Hotel to Nashik Road station, early morning (Ola)</td><td>₹248</td></tr>
<tr><td>Cabs for Sula</td><td>₹66 each</td></tr>
</tbody></table></div>

### Nashik: Hotel 7/12

After the train we had a late lunch at **Hotel 7/12**, a restaurant with a tiled roof and a village look. The name comes from the 7/12, the land paper that every farmer in Maharashtra knows. Lunch was ₹500 for two.

<div class="shots">
{% include shot.html file="hotel-712.webp" class="full" caption="Hotel 7/12" %}
{% include shot.html file="hotel-712-hut.webp" class="full" caption="After the rain" %}
</div>

### Sula Vineyards

Go in the afternoon and stay until the evening. We were there from about 4 to 6:15 PM on a Friday. You walk past giant bottles and yellow windmills, then a guide takes you through the steel tanks and the barrel room, and the tasting comes at the end.

The tour with a tasting of six wines is <a href="https://sulavineyards.com/faq.php" target="_blank" rel="noopener">₹600 on weekdays and ₹700 on weekends</a>. Some guides also list a separate entry fee that you can spend inside, so ask at the gate. It is usually open from about 11:30 AM to 6:30 PM.

<div class="shots stories">
{% include shot.html file="sula-gate.webp" class="full" caption="The gate" %}
{% include shot.html file="sula-path.webp" class="full" caption="The path with the giant bottles" %}
{% include shot.html file="sula-frame.webp" class="full" caption="The photo frame" %}
{% include shot.html file="sula-pinwheel.webp" class="full" caption="A yellow windmill in the vines" %}
{% include shot.html file="sula-chenin.webp" class="full" caption="Chenin Blanc vines" %}
{% include shot.html file="sula-bottle.webp" class="full" caption="One very big bottle" %}
{% include shot.html file="sula-tanks.webp" class="full" caption="The steel tanks" %}
{% include shot.html file="sula-barrels.webp" class="full" caption="The barrel room" %}
{% include shot.html file="sula-white.webp" class="full" caption="Tasting a white" %}
{% include shot.html file="sula-red.webp" class="full" caption="Tasting a red" %}
{% include shot.html file="sula-shelves.webp" class="full" caption="The shop" %}
{% include shot.html file="sula-box.webp" class="full" caption="The gift box" %}
{% include shot.html file="sula-door.webp" class="full" caption="The door with the Sula sun" %}
{% include shot.html file="sula-sign.webp" class="full" caption="SULA, on barrels" %}
</div>

Do not drive after a tasting. Take a cab, and plan the ride back before you start. We bought wine, a gift box and keychains at the shop.

### Trimbakeshwar

**Trimbakeshwar** is one of the twelve Jyotirlingas, about 28 km from Nashik, under the Brahmagiri hills where the Godavari begins. The temple is black stone, carved all over, and in the rain it shines. We took a shared van from Nashik, ₹40 each, and were there from about 12:30 to 5:30 PM.

- **Entry:** the normal line is free and can be long. The paid line was ₹200 each. It is stopped on some busy days, such as <a href="https://www.freepressjournal.in/pune/nashik-vip-darshan-suspended-at-trimbakeshwar-temple-during-shravan-vvip-access-also-restricted" target="_blank" rel="noopener">the month of Shravan</a>.
- **Timings:** guides say from about 5:30 AM to 9 PM, but they do not all agree. Check with the temple trust.
- **Photos:** not allowed inside the temple. Ask before you take any in the courtyard.
- **Clothes:** dress modestly, and keep ₹20 for the shoe stand.
- **Rain:** we bought raincoats there for ₹80 each.

<div class="shots stories">
{% include shot.html file="trimbak-road.webp" class="full" caption="The hills on the way" %}
{% include shot.html file="trimbak-temple.webp" class="full" caption="Trimbakeshwar Temple in the rain" %}
{% include shot.html file="trimbak-me.webp" class="full" caption="The yellow raincoat" %}
{% include shot.html file="trimbak-carving.webp" class="full" caption="The carving on the walls" %}
{% include shot.html file="trimbak-shikhara.webp" class="full" caption="The temple and the hills" %}
{% include shot.html file="trimbak-trishul.webp" class="full" caption="The trishul" %}
</div>

The market outside sells shells, beads and flowers, and datura, the spiky green fruit that is offered to Shiva. Walk to the **lake** after the temple. The hills are right behind it, and they were in the clouds when we went.

<div class="shots stories">
{% include shot.html file="trimbak-lake.webp" class="full" caption="The lake at Trimbak" %}
{% include shot.html file="trimbak-lake-me.webp" class="full" caption="Looking at the hills" %}
{% include shot.html file="trimbak-tea.webp" class="full" caption="Tea in the rain" %}
{% include shot.html file="datura.webp" class="full" caption="Datura for the puja" %}
{% include shot.html file="shells.webp" class="full" caption="Shells and beads" %}
{% include shot.html file="plums.webp" class="full" caption="Plums" %}
{% include shot.html file="bhutta.webp" class="full" caption="Roasted corn, ₹30" %}
{% include shot.html file="puppy.webp" class="full" caption="A friend by the road" %}
{% include shot.html file="dosa.webp" class="full" caption="The dosa before we left Nashik" %}
</div>

### Ram Kund and dinner in Nashik

Back in Nashik, go to **Ram Kund** on the Godavari around 7 PM. People come to pray, and they float small lamps on the water. Buy a diya with flowers and float one too. Then take an auto to **Shalimar** for street food: dinner was ₹510 for the three of us.

<div class="shots stories">
{% include shot.html file="ramkund.webp" class="full" caption="Ram Kund in the evening" %}
{% include shot.html file="ramkund-diya.webp" class="full" caption="The diya" %}
{% include shot.html file="ramkund-me.webp" class="full" caption="Letting it go" %}
{% include shot.html file="ramkund-diyas.webp" class="full" caption="Lamps on the Godavari" %}
{% include shot.html file="marigold.webp" class="full" caption="Marigolds" %}
{% include shot.html file="chaat.webp" class="full" caption="Chaat" %}
{% include shot.html file="bhaji-pav.webp" class="full" caption="Bhaji pav" %}
{% include shot.html file="kulfi.webp" class="full" caption="Kulfi" %}
</div>

### More places to see

I have not been to these yet, but they are the popular ones to add if you have time. Timings are what I found online in December 2026, so check before you go. These photos are from Wikimedia Commons.

<div class="shots wide">
{% include shot.html file="extra-pandavleni.webp" caption="Pandavleni Caves, old Buddhist caves on a hill, about 200 steps up" %}
{% include shot.html file="extra-kalaram.webp" caption="Kalaram Temple in Panchavati, close to Ram Kund. No ticket" %}
{% include shot.html file="extra-someshwar.webp" caption="Someshwar waterfall, on the way to Sula. Best in the rains" %}
{% include shot.html file="extra-anjaneri.webp" caption="Anjaneri, the hill on the road to Trimbak, for a morning trek" %}
{% include shot.html file="extra-brahmagiri.webp" caption="Brahmagiri above Trimbak, where the Godavari begins" %}
</div>

### Tickets

<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>I paid, each</th><th>Good to know</th></tr></thead><tbody>
<tr><td>Sula Vineyards, tour and tasting</td><td>₹600</td><td>₹700 on weekends</td></tr>
<tr><td>Trimbakeshwar, paid line</td><td>₹200</td><td>The normal line is free</td></tr>
<tr><td>Ram Kund</td><td>Free</td><td>A diya costs a little extra</td></tr>
</tbody></table></div>

### My advice

<div class="callout"><strong>If you only remember a few things:</strong>
<ul>
<li><strong>Check that Trimbakeshwar is open</strong> before you book anything.</li>
<li><strong>Take the train in daylight.</strong> The ghats are the best part of the way.</li>
<li><strong>Go to Sula on a weekday afternoon,</strong> and plan the cab back.</li>
<li><strong>Buy a raincoat, not an umbrella,</strong> in the monsoon.</li>
<li><strong>Be at Ram Kund around 7 PM,</strong> when the lamps are on the water.</li>
</ul></div>
