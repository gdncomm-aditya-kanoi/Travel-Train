---
title: Katra and Jammu
seo_title: "Vaishno Devi from Katra: 1-Day Yatra, Pony, Cost"   # shown in Google and the browser tab
state: "Jammu & Kashmir"          # as named on the map page
date: 2024-12-24            # used to sort trips, newest first (24 and 25 December 2024)
summary: "Vaishno Devi in one day from Katra in December: the covered path, the ponies, a quick darshan, hot milk in the market, and the sunrise drive to Jammu airport."
month: "December 2024"
days_count: 2
best_season: "Oct – Nov and Mar – Apr (Dec – Jan is cold)"
cost_note: "per person, for the hotel, the taxi and the flight to Srinagar (pony and food not noted)"
share_cost: false           # the cost covers only a part of the trip, so link previews leave it out
stay_short: "A budget hotel in Katra"

cover: /assets/images/katra-jammu/cover.jpg
cover_alt: "A collage: the Bhawan of Vaishno Devi on the hillside, the covered path from the back of a pony, a clay cup of hot milk, and chai at sunrise"
cover_strip: true             # show the cover whole at full width
card: /assets/images/katra-jammu/card.jpg
banner: /assets/images/katra-jammu/banner.svg
gallery: []
# Printable guide, made by tools/build_trip_guide.py from _data/guides/katra-jammu.yml
guide_pdf: /assets/maps/katra-jammu-travel-guide.pdf

# The pages of this trip link to each other at the top of the page.
series: north-winter-trip
series_order: 2
series_title: "The winter trip north"
series_label: "Katra and Jammu"

expenses:                   # rupees, per person
  - category: Hotel in Katra
    note: "One night, about ₹2,000 for four"
    amount: 500
  - category: Taxi, Katra to Jammu airport
    note: "Pre-paid taxi, ₹1,700 for four"
    amount: 425
  - category: Flight, Jammu to Srinagar
    note: "Air India Express, ₹9,375 for four"
    amount: 2344
  - category: Pony and food
    note: "Not noted. See the table of official pony rates"
    amount: 0

things_to_do:
  - "Register and get your RFID card before anything else"
  - "Start by 9 AM if you want to be back the same evening"
  - "Look for the first view of the Bhawan across the valley"
  - "Drink the hot milk in a clay cup in Katra market"
  - "Stop for chai on the road to Jammu, if you leave at sunrise"
things_to_skip:
  - "Paying a pony owner without checking the official rate list first"
  - "Counting on the ropeway to Bhairon on a busy day. We had booked it, and the line was still too long"
  - "Leather belts, big bags and cameras. They stay in the lockers"

eat:
  - name: "Hot milk in Katra market"
    note: "Thick milk from a very wide pan, in a clay cup. Best after the walk down"
    map: "https://www.google.com/maps/search/?api=1&query=Katra+Main+Market+Katra+Jammu"
  - name: "Small shops in Katra"
    note: "We ate at whichever shop was open. I did not note the names"
    map: "https://www.google.com/maps/search/?api=1&query=vegetarian+restaurant+Katra+Jammu"
  - name: "Tea stall on the Jammu road"
    note: "Chai and a hot fried snack on a leaf plate, about 7 km from Katra"
    map: "https://www.google.com/maps/search/?api=1&query=32.939,74.9252"

details:
  - label: Getting there
    value: "Night train from Amritsar, 11:45 PM to 6:15 AM. ₹719 each in second AC"
  - label: Where I stayed
    value: "A budget hotel in Katra, about ₹2,000 for four"
  - label: The walk
    value: "About 12 to 13 km each way from Katra to the Bhawan"
  - label: Registration
    value: "Needed for everyone. No charge. You get an RFID card"
  - label: Leaving
    value: "Taxi to Jammu airport, ₹1,700. Then a one-hour flight to Srinagar"
  - label: Weather
    value: "Cold in December: 10 °C at 9 AM and 9 °C at night on my phone"
  - label: Carry
    value: "Warm layers, good shoes, water, cash and a photo ID"

planner_note: "The two days as I did them. We started the climb at about 11:30 AM. Start two hours earlier and you can be back for dinner."

# Coordinates come from my photos and OpenStreetMap. "route" opens in Google Maps with every stop in order.
days:
  - title: "Vaishno Devi, up and down in a day"
    route: "https://www.google.com/maps/dir/?api=1&origin=32.98304,74.93500&destination=32.9917,74.9315&waypoints=32.99823,74.93978%7C33.0108,74.9422%7C33.03008,74.94809&travelmode=walking"
    stops:
      - name: "Katra station"
        type: train
        note: "The night train from Amritsar is due at 6:15 AM"
        lat: 32.98304
        lng: 74.93500
      - name: "Start of the climb"
        type: hill
        note: "Shops, the gate and the pony stand. We were here at 11:30 AM"
        lat: 32.99823
        lng: 74.93978
      - name: "Halfway, near Adhkuwari"
        type: hill
        note: "Pine trees, tea and a rest for the ponies. About 2:20 PM"
        lat: 33.0108
        lng: 74.9422
      - name: "First view of the Bhawan"
        type: hill
        note: "White buildings on the hill across the valley. 3:25 PM"
        lat: 33.0272
        lng: 74.9447
      - name: "The Bhawan"
        type: temple
        note: "Darshan was quick for us. Lockers for bags and leather"
        lat: 33.03008
        lng: 74.94809
      - name: "Katra market"
        type: town
        note: "Back by about 10 PM. Hot milk in a clay cup"
        lat: 32.9917
        lng: 74.9315
  - title: "Katra to Jammu airport"
    route: "https://www.google.com/maps/dir/?api=1&origin=32.9917,74.9315&destination=32.68108,74.8423&waypoints=32.939,74.9252&travelmode=driving"
    stops:
      - name: "Katra"
        type: home
        note: "Pre-paid taxi at about 7 AM, ₹1,700"
        lat: 32.9917
        lng: 74.9315
      - name: "Tea stall on the Jammu road"
        type: town
        note: "Chai at sunrise, and a snack on a leaf plate. About 8:10 AM"
        lat: 32.939
        lng: 74.9252
      - name: "Nandini tunnels"
        type: hill
        note: "The road goes through the hills here"
        lat: 32.8759
        lng: 74.9566
      - name: "Jammu airport"
        type: town
        note: "Reached by about 10 AM. The flight to Srinagar was at 12:40 PM"
        lat: 32.68108
        lng: 74.8423
credits_note: "The photos of the trip are mine. These, in “More places to see”, are from Wikimedia Commons; tap a name for the original."
credits:
  - title: "Patnitop Park"
    author: "My Lord"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Patnitop_Park.jpg"
  - title: "Shiv khori"
    author: "Devika Robin Singh"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Shiv_khori.jpg"
  - title: "Mubarak Mandi Palace Jammu 02"
    author: "J P Dutt"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Mubarak_Mandi_Palace_Jammu_02.jpg"
  - title: "Bahu Fort 02"
    author: "Ashish3724"
    license: "CC BY-SA 3.0"
    license_url: "https://creativecommons.org/licenses/by-sa/3.0"
    source: "https://commons.wikimedia.org/wiki/File:Bahu_Fort_02.jpg"
---

Katra is the town at the foot of the Trikuta hills, where the walk to Vaishno Devi begins. We came by night train from [Amritsar]({{ '/trips/amritsar/' | relative_url }}), went up and came down the same day, and took a taxi to Jammu airport the next morning. The [day-wise plan with maps](#day-planner) is further down.

<div class="callout"><strong>Going around New Year? Check first.</strong> The Shrine Board <a href="https://www.newkerala.com/news/a/shri-mata-vaishno-devi-shrine-board-suspends-registration-267.htm" target="_blank" rel="noopener">has stopped registration for a while</a> in past New Year rushes. Look at <a href="https://www.maavaishnodevi.org/" target="_blank" rel="noopener">maavaishnodevi.org</a> before you travel. On 24 December our darshan was quick and the place was quite empty, so a day or two can make a big difference.</div>

{% include postcards.html label="Postcards from Katra" items="bhawan.webp|The Bhawan;;pony-path.webp|The covered path;;flowers.webp|Flowers on the way;;milk.webp|Hot milk;;bhawan-night.webp|The Bhawan at night;;deer.webp|A deer on the hill;;chai-sunrise.webp|Chai at sunrise;;pony.webp|A pony at rest;;mountains-2.webp|From the plane" %}

### Weather and when to go

I went on 24 December. My phone said 10 °C at 9 AM and 9 °C at night. Walking keeps you warm, and then you feel the cold as soon as you stop.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Months</th><th>What it is like in Katra</th><th>Good to know</th></tr></thead><tbody>
<tr><td>October, November, March, April</td><td>21 to 28 °C by day</td><td>The easiest months to walk</td></tr>
<tr><td>December to February</td><td>15 to 18 °C by day, 5 to 7 °C at night</td><td>The Bhawan is higher and colder, and can get snow</td></tr>
<tr><td>May and June</td><td>31 to 33 °C</td><td>Start very early, or walk in the evening</td></tr>
<tr><td>July to September</td><td>About 28 °C, with rain on most days in July and August</td><td>The yatra can stop after heavy rain. Check the news</td></tr>
</tbody></table></div>

The temperatures are averages of 2016 to 2025 from [Open-Meteo](https://open-meteo.com/).

### Getting there, and leaving

<div class="table-scroll"><table class="timetable"><thead><tr><th>Trip</th><th>When</th><th>Time</th><th>I paid, each</th></tr></thead><tbody>
<tr><td>Amritsar to Katra, 19415 express, second AC</td><td>23 December</td><td>11:45 PM to 6:15 AM</td><td>₹719, counted on the Amritsar page</td></tr>
<tr><td>Katra to Jammu airport, pre-paid taxi</td><td>25 December</td><td>About 7 AM to 10 AM, with a tea stop</td><td>₹425 (₹1,700 for the car)</td></tr>
<tr><td>Jammu to Srinagar, Air India Express</td><td>25 December</td><td>12:40 PM to 1:40 PM</td><td>₹2,344</td></tr>
</tbody></table></div>

Book the taxi the evening before, at the taxi association in Katra. We paid ₹1,000 in advance and the rest later. Tolls are extra.

### Where to stay

We took a simple, cheap hotel in Katra, about ₹2,000 for four people for the night. You only need it for a bath before the walk and for sleep after it. The Shrine Board also has dormitory beds, ₹150, or ₹200 with AC.

### First, registration and the RFID card

Everyone needs to register, and gets an **RFID card** to wear. We did this before we started.

- **Cost:** none. If somebody asks for money for it, walk away.
- **Where:** at the counters in Katra. You can also <a href="https://matavaishnodevi.com/yatra-registration/" target="_blank" rel="noopener">register online first</a>.
- **Time limit:** guides say you must cross the first check post at Banganga within six hours of getting the card. So get it when you are ready to walk.
- **Carry** a photo ID, and keep the card on you until you are back.

### The walk up

It is about 12 to 13 km from Katra to the Bhawan, on a paved path. Long parts have a roof, and there are tea stalls, shops, toilets and places to sit all the way. We were at the start at 11:30 AM, took ponies soon after, stopped halfway among the pine trees, and saw the Bhawan across the valley at 3:25 PM.

That first view is the best moment of the climb. The white buildings hang on the side of the hill, with nothing but rock and forest around them.

<div class="shots stories">
{% include shot.html file="katra-morning.webp" class="full" caption="Katra in the morning" %}
{% include shot.html file="start-shops.webp" class="full" caption="Shops at the start" %}
{% include shot.html file="flowers.webp" class="full" caption="Flowers over the path" %}
{% include shot.html file="goat.webp" class="full" caption="A goat beside the path" %}
{% include shot.html file="pines.webp" class="full" caption="Under the pine trees" %}
{% include shot.html file="deer.webp" class="full" caption="A deer on the hillside" %}
{% include shot.html file="pony-path.webp" class="full" caption="The covered path, from the pony" %}
{% include shot.html file="bhawan.webp" class="full" caption="The first view of the Bhawan" %}
{% include shot.html file="bhawan-near.webp" class="full" caption="Getting closer" %}
</div>

### Pony, palki, battery car, helicopter

You can walk all of it, or take help for a part. These are the <a href="https://www.maavaishnodevi.org/ratelist" target="_blank" rel="noopener">official rates of the Shrine Board</a> on 26 December 2026, for one adult. I did not note what we paid in 2024.

<div class="table-scroll"><table class="timetable"><thead><tr><th>From and to</th><th>Pony</th><th>Palki, up to 100 kg</th><th>Pithoo, up to 25 kg</th></tr></thead><tbody>
<tr><td>Katra to Adhkuwari</td><td>₹750</td><td>₹2,200</td><td>₹380</td></tr>
<tr><td>Katra to the Bhawan, via Sanjichhat</td><td>₹1,500</td><td>₹4,630</td><td>₹750</td></tr>
<tr><td>Banganga to the Bhawan, via Sanjichhat</td><td>₹1,380</td><td>₹4,320</td><td>₹700</td></tr>
<tr><td>Adhkuwari to the Bhawan, via Sanjichhat</td><td>₹750</td><td>₹2,500</td><td>₹380</td></tr>
<tr><td>The Bhawan to Bhairon</td><td>₹440</td><td>₹1,250</td><td>₹250</td></tr>
<tr><td>The Bhawan to Katra, via Bhairon</td><td>₹2,000</td><td>₹6,070</td><td>₹1,070</td></tr>
</tbody></table></div>

<div class="table-scroll"><table class="timetable"><thead><tr><th>Other ways</th><th>Official rate, each</th></tr></thead><tbody>
<tr><td>Battery car, Adhkuwari to the Bhawan</td><td>₹450 up, ₹300 down</td></tr>
<tr><td>Ropeway, the Bhawan to Bhairon and back</td><td>₹100</td></tr>
<tr><td>Helicopter, Katra to Sanjichhat</td><td>₹2,700 one way, ₹5,400 both ways</td></tr>
</tbody></table></div>

Ask for the rate card at the pony stand and agree the price and the drop point before you get on.

<div class="shots stories">
{% include shot.html file="pony.webp" class="full" caption="Waiting at the halfway stop" %}
{% include shot.html file="pony-rest.webp" class="full" caption="Ponies at rest" %}
{% include shot.html file="market-pony.webp" class="full" caption="Coming down through the shops" %}
</div>

### Darshan at the Bhawan

We were lucky. It was very empty, and our darshan was over early. On a holiday or in Navratri the wait can be many hours.

- **Lockers:** <a href="https://suzutravels.com/vaishno-devi-in-december/" target="_blank" rel="noopener">guides say</a> cameras, big bags and leather belts and wallets have to stay outside.
- **Aarti:** the line stops twice a day, at dawn and at dusk, for about two hours each time. Try to reach before that.
- **Photos:** none inside. Take yours from across the valley.

Stay until dark if you can. The whole Bhawan is lit up in red, blue and gold.

<div class="shots stories">
{% include shot.html file="bhawan-close.webp" class="full" caption="The Bhawan" %}
{% include shot.html file="bhawan-night.webp" class="full" caption="After dark" %}
</div>
<div class="shots wide">
{% include shot.html file="lit-building.webp" caption="Lit up, near the Bhawan" %}
{% include shot.html file="katra-lights.webp" caption="The lights of Katra from the way down" %}
</div>

### Bhairon temple: we missed it

Many people go on to the Bhairon temple, on the hill above the Bhawan. We had booked the ropeway, but the line was so long that we left it. If it matters to you, go to the ropeway straight after darshan, or keep time to walk up, about 2 km. A travel guide says the ropeway runs <a href="https://suzutravels.com/vaishno-devi-in-december/" target="_blank" rel="noopener">from 9 AM to 5 PM</a>.

### Down to Katra, and hot milk

We came down in the dark, partly by pony, and were in Katra market a little before 10 PM. The path has lights and the shops are open. We ate at small shops, and ended with **hot milk** from a pan as wide as a table, thick and yellow, in a clay cup.

<div class="shots">
{% include shot.html file="milk-shop.webp" class="full" caption="The milk shop in the market" %}
{% include shot.html file="milk.webp" class="full" caption="Hot milk at 10 PM" %}
</div>

### The road to Jammu

We left at about 7 AM. A few kilometres down the road there was a tea stall under a tree, with the sun coming up over the hills. Chai in a glass, and something hot and fried on a leaf plate. Then the tunnels, and Jammu airport by 10 AM.

We did not stop in Jammu city. If your flight is later, there are a few good places in the next section. On the flight to Srinagar, look out for the snow peaks. It takes only an hour. The trip goes on in [Kashmir]({{ '/trips/kashmir/' | relative_url }}).

<div class="shots stories">
{% include shot.html file="me-hotel.webp" class="full" caption="Me, 7 AM, ready to go" %}
{% include shot.html file="leaf-plate.webp" class="full" caption="Breakfast on a leaf plate" %}
{% include shot.html file="chai-sunrise.webp" class="full" caption="Chai at sunrise" %}
{% include shot.html file="chai-stop.webp" class="full" caption="The tea stall" %}
{% include shot.html file="tunnel.webp" class="full" caption="Through the tunnels" %}
{% include shot.html file="jammu-airport.webp" class="full" caption="Jammu airport" %}
{% include shot.html file="mountains.webp" class="full" caption="Snow peaks from the plane" %}
{% include shot.html file="mountains-2.webp" class="full" caption="Half way to Srinagar" %}
{% include shot.html file="mountains-3.webp" class="full" caption="Sun over the clouds" %}
</div>

### More places to see

I have not been to these yet. The first two are in Jammu city, for a late flight. The other two need an extra day. In Jammu you can add **Raghunath Temple** in the old bazaar too. These photos are from Wikimedia Commons.

<div class="shots wide">
{% include shot.html file="extra-bahu.webp" caption="Bahu Fort in Jammu, with the Bagh-e-Bahu garden below it" %}
{% include shot.html file="extra-mandi.webp" caption="Mubarak Mandi, the old palace of the Dogra kings in Jammu" %}
{% include shot.html file="extra-shivkhori.webp" caption="Shiv Khori, a cave temple, as a day trip from Katra" %}
{% include shot.html file="extra-patnitop.webp" caption="Patnitop, meadows and deodar trees, with snow in winter" %}
</div>

### My advice

<div class="callout"><strong>If you only remember a few things:</strong>
<ul>
<li><strong>Start by 9 AM.</strong> We started at 11:30 AM and were back at 10 PM.</li>
<li><strong>Know the official pony rates</strong> before you talk to anyone.</li>
<li><strong>Do the ropeway early,</strong> or be ready to miss Bhairon like us.</li>
<li><strong>Take a warm layer for the top,</strong> even if Katra feels fine.</li>
<li><strong>Book the Jammu taxi the evening before.</strong></li>
</ul></div>
