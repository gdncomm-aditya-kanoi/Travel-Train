---
title: Amritsar
seo_title: "Amritsar 2-Day Itinerary: Golden Temple, Wagah, Food"   # shown in Google and the browser tab
state: Punjab
date: 2024-12-22            # used to sort trips, newest first (22 and 23 December 2024)
summary: "Two winter days in Amritsar: the Golden Temple by day and by night, langar, Jallianwala Bagh, kulcha and kesar lassi, and the Attari border, where I came too late for the ceremony."
month: "December 2024"
days_count: 2
best_season: "Oct – Mar"
cost_note: "per person, for the flight in, the train out, the border auto and two snacks (hotel, airport cab and the other meals not noted)"
share_cost: false           # the cost covers only a part of the trip, so link previews leave it out
stay_short: "A hotel near the Golden Temple"

cover: /assets/images/amritsar/cover.jpg
cover_alt: "Four pictures: an Amritsar collage, sitting by the pool at the Golden Temple, the Lahore 22 km stone at the Attari border, and the temple lit up at night"
cover_strip: true             # show the cover whole at full width
card: /assets/images/amritsar/card.jpg
banner: /assets/images/amritsar/banner.svg
gallery: []
# Printable guide, made by tools/build_trip_guide.py from _data/guides/amritsar.yml
guide_pdf: /assets/maps/amritsar-travel-guide.pdf

# The pages of this trip link to each other at the top of the page.
series: north-winter-trip
series_order: 1
series_title: "The winter trip north"
series_label: "Amritsar"

expenses:                   # rupees, per person
  - category: Flight, Bengaluru to Amritsar
    note: "IndiGo, non-stop, ₹30,901 for four"
    amount: 7725
  - category: Train, Amritsar to Katra
    note: "Overnight in second AC, ₹2,877 for four"
    amount: 719
  - category: Auto to the Attari border
    note: "About ₹50 to ₹60 each, both ways"
    amount: 60
  - category: Food
    note: "Amritsari kulcha, about ₹90, and a boiled egg at the border, ₹15. I did not note the other meals"
    amount: 105
  - category: Hotel and airport cab
    note: "Not noted"
    amount: 0

things_to_do:
  - "See the Golden Temple twice: once by day and once after dark"
  - "Eat langar at the temple"
  - "Walk Heritage Street in the evening, when the lights come on"
  - "Read the walls at Jallianwala Bagh slowly. The bullet marks are ringed in white"
  - "Drink a kesar lassi, even in December"
  - "Leave for the Attari border by 2 PM in winter"
things_to_skip:
  - "Leaving for the border after 3:30 PM, like us. We missed the ceremony"
  - "Bags at the border. Travel sites say they are not allowed in the stands"
  - "A thin jacket in December. The nights are cold"

eat:
  - name: "Langar at the Golden Temple"
    note: "The community meal. Everyone sits on the floor in rows and eats together"
    map: "https://www.google.com/maps/search/?api=1&query=Guru+Ka+Langar+Golden+Temple+Amritsar"
  - name: "Amritsari kulcha near the temple"
    note: "Stuffed kulcha with butter and chole. About ₹90"
    map: "https://www.google.com/maps/search/?api=1&query=Amritsari+kulcha+near+Golden+Temple+Amritsar"
  - name: "Heritage Street and the lanes behind it"
    note: "Paneer and mushroom tikka, aloo tikki, roasted pahadi aloo, hot milk and kesar lassi"
    map: "https://www.google.com/maps/search/?api=1&query=Heritage+Street+Amritsar"
  - name: "Pehalwan Lassi"
    note: "Kesar lassi in a clay cup"
    map: "https://www.google.com/maps/search/?api=1&query=Pehalwan+Lassi+Amritsar"
  - name: "Stalls at the Attari border"
    note: "Boiled eggs with onion and masala, ₹60 for four"
    map: "https://www.google.com/maps/search/?api=1&query=Attari+Wagah+Border"

details:
  - label: Getting there
    value: "Non-stop flight from Bengaluru, 9:40 AM to 1:00 PM. ₹7,725 each"
  - label: Where I stayed
    value: "A hotel near the Golden Temple, one night"
  - label: Getting around
    value: "On foot in the old city. Auto to the border, about ₹60 each both ways"
  - label: Leaving
    value: "Night train to Katra, 11:45 PM to 6:15 AM. ₹719 each in second AC"
  - label: Weather
    value: "Cold in December: about 20 °C by day and 7 °C at night"
  - label: How long
    value: "2 days. Add a third for the museums and the fort"
  - label: Carry
    value: "A scarf to cover your head, warm clothes, socks, and a photo ID for the border"

planner_note: "The two days as I did them. The one thing to change is the border: go there first after lunch, and see the temple in the morning and at night."

# Coordinates come from my photos and OpenStreetMap. "route" opens in Google Maps with every stop in order.
days:
  - title: "Jallianwala Bagh, the bazaar and street food"
    route: "https://www.google.com/maps/dir/?api=1&origin=31.70867,74.79745&destination=31.6196,74.8788&waypoints=31.6163,74.8782%7C31.6203,74.8803%7C31.6216,74.8794%7C31.6239,74.8796&travelmode=driving"
    stops:
      - name: "Amritsar airport"
        type: town
        note: "Landed around 1 PM. Cab to the hotel"
        lat: 31.70867
        lng: 74.79745
        far: true
      - name: "Hotel near the Golden Temple"
        type: home
        note: "Drop the bags, then lunch near the temple"
        lat: 31.6163
        lng: 74.8782
      - name: "Jallianwala Bagh"
        type: town
        note: "The narrow lane, the galleries, the bullet marks and the memorial. No ticket"
        lat: 31.6203
        lng: 74.8803
      - name: "Jutti and dupatta shops"
        type: town
        note: "The lanes between Jallianwala Bagh and the temple"
        lat: 31.6216
        lng: 74.8794
      - name: "Maharaja Ranjit Singh statue"
        type: town
        note: "On Heritage Street. Best at dusk, when the lights come on"
        lat: 31.62385
        lng: 74.87957
      - name: "Street food"
        type: town
        note: "Tikki, tikka, hot milk and kesar lassi, from 8 to 9:30 PM"
        lat: 31.6196
        lng: 74.8788
  - title: "Golden Temple, the Attari border and the night train"
    route: "https://www.google.com/maps/dir/?api=1&origin=31.6163,74.8782&destination=31.63321,74.86714&waypoints=31.6219,74.8801%7C31.61998,74.87653%7C31.60497,74.57647%7C31.6206,74.8769&travelmode=driving"
    stops:
      - name: "Kulcha breakfast"
        type: town
        note: "Late, at 12:30 PM. About ₹90"
        lat: 31.6219
        lng: 74.8801
      - name: "Golden Temple"
        type: temple
        note: "From 1 to 3 PM: the walk round the pool, the main shrine and langar"
        lat: 31.61998
        lng: 74.87653
      - name: "Attari border"
        type: town
        note: "About 30 km. We came at 5:30 PM, after the ceremony. Be there by 3 PM"
        lat: 31.60497
        lng: 74.57647
        far: true
      - name: "Golden Temple at night"
        type: temple
        note: "Go back at 8 PM, when it is lit up"
        lat: 31.6206
        lng: 74.8769
      - name: "Amritsar Junction"
        type: train
        note: "Night train to Katra at 11:45 PM"
        lat: 31.63321
        lng: 74.86714
credits_note: "The photos of the trip are mine. These, in “More places to see”, are from Wikimedia Commons; tap a name for the original."
credits:
  - title: "Imposing entrance arch to the Town Hall- Partition Museum in Amritsar (24074291387)"
    author: "shankar s. from Dubai, united arab emirates"
    license: "CC BY 2.0"
    license_url: "https://creativecommons.org/licenses/by/2.0"
    source: "https://commons.wikimedia.org/wiki/File:Imposing_entrance_arch_to_the_Town_Hall-_Partition_Museum_in_Amritsar_(24074291387).jpg"
  - title: "Khalsa College ,Amritsar , Punjab, India"
    author: "Harvinder Chandigarh"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Khalsa_College_,Amritsar_,_Punjab,_India.jpg"
  - title: "Gobindgarh fort, Amritsar, Punjab, India"
    author: "Harvinder Chandigarh"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Gobindgarh_fort,_Amritsar,_Punjab,_India.jpg"
  - title: "Durgiana Temple, Amritsar"
    author: "Guilhem Vellut"
    license: "CC BY-SA 2.0"
    license_url: "https://creativecommons.org/licenses/by-sa/2.0"
    source: "https://commons.wikimedia.org/wiki/File:Durgiana_Temple,_Amritsar.jpg"
---

Two days in Amritsar in December, on the way to [Katra and Vaishno Devi]({{ '/trips/katra-jammu/' | relative_url }}). The Golden Temple is the reason to come, and it is worth seeing twice: once in daylight, and once after dark, when it glows in the water. The [day-wise plan with maps](#day-planner) is further down.

<div class="callout"><strong>Learn from my mistake: leave for the border early.</strong> We were still in the city at 3:45 PM, and reached the Attari gate around 5:30 PM. The ceremony was over. <a href="https://suzutravels.com/wagah-border-ceremony/" target="_blank" rel="noopener">It is reported to start at 4:30 PM from 16 November 2026</a>, and the time changes with the season, so ask your hotel on the day. In winter, leave Amritsar by 2 PM.</div>

{% include postcards.html label="Postcards from Amritsar" items="collage.webp|Amritsar;;temple-sit.webp|By the pool;;temple-night.webp|The temple at night;;jallianwala-wall.webp|Jallianwala Bagh;;kulcha.webp|Amritsari kulcha;;ranjit-singh.webp|Maharaja Ranjit Singh;;lahore-stone.webp|Lahore, 22 km;;jutti.webp|Punjabi juttis;;lassi.webp|Kesar lassi;;temple-boat.webp|A boat on the pool;;tikka.webp|Mushroom tikka" %}

### Weather and when to go

I went in the fourth week of December. The days were mild, and the nights needed a jacket and a cap.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Months</th><th>What it is like</th><th>Good for</th></tr></thead><tbody>
<tr><td>October, November, February, March</td><td>Dry, 21 to 31 °C by day</td><td>The easiest months</td></tr>
<tr><td>December and January</td><td>About 17 to 20 °C by day and 6 °C at night, with fog on some mornings</td><td>Food, and long walks. Flights and trains can run late in fog</td></tr>
<tr><td>April to June</td><td>Hot, 34 to 38 °C</td><td>Early mornings and nights only</td></tr>
<tr><td>July to September</td><td>Hot and humid, with the most rain</td><td>The temple early in the morning, or at night</td></tr>
</tbody></table></div>

The temperatures are averages of 2016 to 2025 from [Open-Meteo](https://open-meteo.com/).

### Getting there, and leaving

<div class="table-scroll"><table class="timetable"><thead><tr><th>Trip</th><th>When</th><th>Time</th><th>I paid, each</th></tr></thead><tbody>
<tr><td>Bengaluru to Amritsar, IndiGo 6E-6288, non-stop</td><td>22 December</td><td>9:40 AM to 1:00 PM</td><td>₹7,725</td></tr>
<tr><td>Amritsar to Katra, 19415 express, second AC</td><td>23 December</td><td>11:45 PM to 6:15 AM</td><td>₹719</td></tr>
</tbody></table></div>

The night train works well: you get two full days in the city, and wake up in Katra for Vaishno Devi. I booked it four months ahead.

### Where to stay

We had one night in a hotel near the Golden Temple. Stay in this area if you can. Jallianwala Bagh, Heritage Street and most of the food are a short walk away, and you can go back to the temple at night without a cab.

### Jallianwala Bagh

This is a small garden with a heavy history. On 13 April 1919 British troops fired here on a peaceful crowd that had almost no way out. You enter through the same narrow lane, now lined with statues of the people who came that day.

- **Look for** the brick walls with the bullet marks, ringed in white, the Martyrs' Well, and the red memorial.
- **The galleries** by the entrance tell the story of Punjab and the Ghadar movement.
- **Time:** we took about 45 minutes. No ticket. <a href="https://trawell.in/punjab/amritsar/jallianwala-bagh" target="_blank" rel="noopener">Travel sites say about 6:30 AM to 7:30 PM</a>.

<div class="shots stories">
{% include shot.html file="jallianwala-wall.webp" class="full" caption="Bullet marks, ringed in white" %}
{% include shot.html file="jallianwala-statue.webp" class="full" caption="The memorial on Heritage Street" %}
{% include shot.html file="jallianwala-museum.webp" class="full" caption="The gallery building" %}
{% include shot.html file="jallianwala-gallery.webp" class="full" caption="The Ghadar gallery" %}
{% include shot.html file="jallianwala-bullets.webp" class="full" caption="Another wall" %}
{% include shot.html file="jallianwala-memorial.webp" class="full" caption="The garden and the red memorial" %}
</div>

### Heritage Street and the bazaar

The road from the Town Hall to the Golden Temple is closed to most cars, with red and gold fronts on both sides. The big statue in the middle is **Maharaja Ranjit Singh** on his horse. Come at dusk, around 5:45 PM in December.

The lanes off it are for shopping: Punjabi juttis, phulkari dupattas, shawls and suits. The signs said ₹300 for juttis on sale. Ask the price in two or three shops before you buy.

<div class="shots stories">
{% include shot.html file="ranjit-singh.webp" class="full" caption="Maharaja Ranjit Singh at dusk" %}
{% include shot.html file="ranjit-day.webp" class="full" caption="The same statue by day" %}
{% include shot.html file="ranjit-me.webp" class="full" caption="Me, before the food" %}
{% include shot.html file="heritage-street.webp" class="full" caption="Heritage Street at dusk" %}
{% include shot.html file="jutti.webp" class="full" caption="A wall of juttis" %}
{% include shot.html file="jutti-shop.webp" class="full" caption="Suits on Golden Temple Road" %}
{% include shot.html file="shops-night.webp" class="full" caption="Phulkari shawls, Sita Ram Gali" %}
{% include shot.html file="shawls.webp" class="full" caption="More shawls" %}
</div>

### Street food and kulcha

Come hungry. On the first night we walked past stall after stall between 8 and 9:30 PM. The next day started with **Amritsari kulcha**, crisp and stuffed, with butter on top and chole on the side, about ₹90.

<div class="shots stories">
{% include shot.html file="kulcha.webp" class="full" caption="Amritsari kulcha, Heritage Street" %}
{% include shot.html file="temple-boat.webp" class="full" caption="The food of the golden city" %}
{% include shot.html file="lassi.webp" class="full" caption="Kesar lassi, Pehalwan Lassi" %}
{% include shot.html file="tikka.webp" class="full" caption="Paneer and mushroom tikka" %}
{% include shot.html file="pahadi-aloo.webp" class="full" caption="Pahadi aloo, Ram Bagh" %}
{% include shot.html file="milk-stall.webp" class="full" caption="Rabdi kulfi ₹30, hot milk ₹50" %}
{% include shot.html file="khajoor.webp" class="full" caption="Khajoor, a fried sweet, Ghanta Ghar Chowk" %}
{% include shot.html file="tikki.webp" class="full" caption="Tikki on the tawa" %}
{% include shot.html file="hot-milk.webp" class="full" caption="Hot milk on a cold night" %}
</div>

### The Golden Temple by day

Sri Harmandir Sahib stands in the middle of a square pool, with a white marble walk all around it. You come through a tall gate, down some steps, and there it is, gold on the water.

- **Before you go in:** cover your head, leave your shoes at the counter, and wash your feet. Scarves are kept at the gates, and <a href="https://www.skyscanner.co.in/destinations/advice/golden-temple-darshan-all-you-need-know" target="_blank" rel="noopener">both men and women need one</a>.
- **The walk:** go all the way around the pool. The view changes on every side, and orange and white fish come up to the edge.
- **The main shrine:** there is a line for the causeway. We were at the golden doorway at 1:50 PM and back by the water at 2:25 PM.
- **Akal Takht:** the white and gold building that faces the shrine.
- **Langar:** we ate here. Everyone sits on the floor in rows, side by side, and eats the same meal. It is served all day. Take only what you can finish.
- **Photos:** fine around the pool. Not inside the main shrine.
- **Ticket:** none, for the temple or for langar. You can leave a donation.

<div class="shots stories">
{% include shot.html file="temple-sit.webp" class="full" caption="Sit for a while" %}
{% include shot.html file="temple-outside.webp" class="full" caption="Outside the gate" %}
{% include shot.html file="temple-first.webp" class="full" caption="The first look" %}
{% include shot.html file="temple-day.webp" class="full" caption="The pool" %}
{% include shot.html file="temple-me.webp" class="full" caption="Me, head covered" %}
{% include shot.html file="temple-lamp.webp" class="full" caption="From the causeway" %}
{% include shot.html file="temple-fish.webp" class="full" caption="Fish in the pool" %}
{% include shot.html file="akal-takht.webp" class="full" caption="Akal Takht" %}
{% include shot.html file="temple-arch.webp" class="full" caption="Through an arch" %}
</div>
{% include shot.html file="temple-gate.webp" class="map" caption="The golden doorway to the causeway" %}

### The Attari border

The border is about 30 km from the city, past flat green fields. We went by auto, about ₹60 each for both ways. Every evening Indian and Pakistani soldiers lower their flags together here, with a lot of marching and shouting from the stands.

**We missed it.** By the time we reached, the ceremony was over. We still walked around: the big INDIA gate, the very tall flag, the stone that says Lahore is 22 km away, and a small hall with a model of the border post. Then we had boiled eggs with onion and masala at a stall, ₹60 for four.

To see the ceremony, which is the whole point:

- **Leave by 2 PM in winter.** Seats fill early, and there is a security check.
- **Take a photo ID, and no bags.** <a href="https://visitindia.co/wagah-border-ceremony-amritsar/" target="_blank" rel="noopener">Travel sites say</a> bags and power banks are not allowed in the stands.
- **No ticket** is needed. Be careful with anyone who sells you a seat.

<div class="shots stories">
{% include shot.html file="border-ceremony.webp" class="full" caption="What we missed. Photo: a friend" %}
{% include shot.html file="fields.webp" class="full" caption="Fields on the way" %}
{% include shot.html file="border-gate.webp" class="full" caption="The INDIA gate" %}
{% include shot.html file="border-flag.webp" class="full" caption="The flag" %}
{% include shot.html file="lahore-stone.webp" class="full" caption="Lahore, 22 km" %}
{% include shot.html file="border-gun.webp" class="full" caption="An old gun" %}
{% include shot.html file="border-hands.webp" class="full" caption="Two hands" %}
{% include shot.html file="border-hall.webp" class="full" caption="The hall with the model" %}
{% include shot.html file="border-snack.webp" class="full" caption="Boiled eggs, ₹60 for four" %}
</div>

### The Golden Temple at night

If you do only one thing here, do this. We went back at 8 PM before the train. The shrine is lit up and the gold is all over the water. There were a lot of people even then, so give it an hour.

<div class="shots stories">
{% include shot.html file="temple-night.webp" class="full" caption="Gold on the water" %}
{% include shot.html file="street-night.webp" class="full" caption="The street to the temple" %}
{% include shot.html file="temple-night-crowd.webp" class="full" caption="The first look at night" %}
{% include shot.html file="temple-night-arch.webp" class="full" caption="From the arches" %}
{% include shot.html file="temple-night-walk.webp" class="full" caption="The marble outside, by the Sikh Museum" %}
</div>
{% include shot.html file="temple-night-wide.webp" class="map" caption="The temple from across the pool" %}

### More places to see

I have not been to these yet, but they are the popular ones to add if you have a third day. Timings are what I found online in December 2026, so check before you go. These photos are from Wikimedia Commons.

<div class="shots wide">
{% include shot.html file="extra-partition.webp" caption="Partition Museum in the Town Hall, on Heritage Street. Closed on Mondays" %}
{% include shot.html file="extra-durgiana.webp" caption="Durgiana Temple, in the middle of its own pool, near the station" %}
{% include shot.html file="extra-gobindgarh.webp" caption="Gobindgarh Fort, with museums and evening shows" %}
{% include shot.html file="extra-khalsa.webp" caption="Khalsa College, on the road to the border" %}
</div>

### Tickets

<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>Ticket</th><th>Good to know</th></tr></thead><tbody>
<tr><td>Golden Temple and langar</td><td>None</td><td>Cover your head, leave your shoes outside</td></tr>
<tr><td>Jallianwala Bagh</td><td>None</td><td>About 45 minutes</td></tr>
<tr><td>Attari border ceremony</td><td>None</td><td>Take an ID. Come two hours early</td></tr>
</tbody></table></div>

### My advice

<div class="callout"><strong>If you only remember a few things:</strong>
<ul>
<li><strong>See the Golden Temple at night,</strong> even if you have seen it by day.</li>
<li><strong>Leave for the border by 2 PM</strong> in winter, or you will miss the ceremony like me.</li>
<li><strong>Stay near the temple,</strong> so you can walk to almost everything.</li>
<li><strong>Eat langar.</strong> It is part of the visit, not only a meal.</li>
<li><strong>Carry a scarf and socks.</strong> The marble is cold in December.</li>
</ul></div>
