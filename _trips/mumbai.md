---
title: Mumbai
seo_title: "Mumbai Travel Guide: 2 Days by Local Train, Cost"   # shown in Google and the browser tab
state: Maharashtra
date: 2025-06-18            # used to sort trips, newest first
summary: "Two days in the first rains: coffee in Bandra, Siddhivinayak, Marine Drive, the Gateway from a boat, the museum and CSMT lit up at night, with what each part cost."
month: "June 2025"
days_count: 2
best_season: "Oct – Feb (Jun – Sep for rain by the sea)"
cost_note: "per person, sharing with two friends, with flights both ways from Bengaluru"
stay_short: "Zostel Mumbai, Andheri East"

cover: /assets/images/mumbai/cover.jpg
cover_alt: "A collage of Mumbai: the CSMT station lit up at night, the red wall of Subko in Bandra, Marine Drive under a grey sky, and the Taj at dusk"
cover_strip: true             # show the cover whole at full width
card: /assets/images/mumbai/card.jpg
banner: /assets/images/mumbai/banner.svg
gallery: []
# Printable guide, made by tools/build_trip_guide.py from _data/guides/mumbai.yml
guide_pdf: /assets/maps/mumbai-travel-guide.pdf

# The two pages of this trip link to each other at the top of the page.
series: maharashtra-trip
series_order: 1
series_title: "The Maharashtra trip"
series_label: "Mumbai"

instagram:
  - https://www.instagram.com/p/DLRKvkhqDYk/
  - https://www.instagram.com/p/DLY6a1uqldT/
  - https://www.instagram.com/p/DLbqt0ozM9u/
  - https://www.instagram.com/reel/DLb7sSNTX6d/
  - https://www.instagram.com/p/DLe2Y9dsccc/
  - https://www.instagram.com/p/Bza0-lWnYfE/
  - https://www.instagram.com/p/BlPdCY7DnNg/

expenses:                   # rupees, per person
  - category: Flights
    note: "Akasa Air. Bengaluru to Mumbai ₹3,210, Mumbai to Bengaluru ₹2,741"
    amount: 5951
  - category: Stay
    note: "Zostel Mumbai twice, ₹1,455 and ₹1,343"
    amount: 2798
  - category: Cabs, autos and bus
    note: "My share, Zostel to the Nashik train included"
    amount: 476
  - category: Local train
    note: "Andheri to Churchgate and back"
    amount: 20
  - category: Food and drink
    note: "My share on the last day: breakfast, juice, snacks, bhel and dinner"
    amount: 277
  - category: Entry tickets
    note: "CSMVS museum ₹200, harbour boat ₹130"
    amount: 330
  - category: Shopping
    note: "A watch"
    amount: 150
  - category: First day in Mumbai
    note: "A rough figure: my share of the ₹300 auto to Bandra, local trains, coffee and snacks"
    amount: 500

things_to_do:
  - "Ride a Mumbai local outside the rush hours"
  - "Sit on the wall at Marine Drive in the evening"
  - "Take the harbour boat, to see the Gateway and the Taj from the water"
  - "See CSMT once by day and once lit up at night"
  - "Walk from Churchgate to the Gateway, past Oval Maidan and the High Court"
things_to_skip:
  - "Cabs across Mumbai in the evening. The local train is quicker and costs ₹10"
  - "Reaching the museum after 5 PM. You need more than an hour"
  - "Siddhivinayak on a Tuesday, the busiest day"

eat:
  - name: "Subko, Bandra"
    note: "Coffee, in an old house painted red and white"
    map: "https://www.google.com/maps/search/?api=1&query=Subko+Bandra+Mumbai"
  - name: "Andheri, near the station"
    note: "Vada pav, bhel and pav bhaji. ₹300 for dinner for three"
    map: "https://www.google.com/maps/search/?api=1&query=street+food+Andheri+station+Mumbai"
  - name: "Marine Drive"
    note: "Hot roasted corn, cutting chai and vada pav"
    map: "https://www.google.com/maps/search/?api=1&query=Marine+Drive+Mumbai"

details:
  - label: Getting there
    value: "Flight from Bengaluru, ₹3,210. Flight home, ₹2,741"
  - label: Where I stayed
    value: "Zostel Mumbai, in Andheri East near the airport"
  - label: Getting around
    value: "Local trains, autos and cabs. Autos do not run in South Mumbai, so take a taxi or a bus there"
  - label: Weather
    value: "June to September is the monsoon. October to February is dry and more comfortable"
  - label: How long
    value: "2 days covers this page"
  - label: Carry
    value: "A raincoat, and shoes that can get wet"
  - label: Budget level
    value: "Backpacker"

planner_note: "My two days in Mumbai. You can swap them."

# Coordinates come from my photos, or are picked by eye. "route" opens in Google Maps with every stop in order.
days:
  - title: "Bandra, Siddhivinayak and Marine Drive"
    route: "https://www.google.com/maps/dir/?api=1&origin=19.0532,72.8301&destination=18.9395,72.8239&waypoints=19.0551,72.8401%7C19.0170,72.8304%7C18.9371,72.8250&travelmode=driving"
    stops:
      - name: "Subko, Bandra"
        type: town
        note: "Coffee in an old red and white house. About ₹300 by auto from the hostel, for three"
        lat: 19.0532
        lng: 72.8301
      - name: "Bandra station"
        type: train
        note: "An old station with carved wood and stone. Take the local from here"
        lat: 19.0551
        lng: 72.8401
      - name: "Siddhivinayak Temple"
        type: temple
        note: "The famous Ganesha temple. Dadar is the nearest big station"
        lat: 19.017
        lng: 72.8304
      - name: "Wankhede Stadium"
        type: town
        note: "Seen from the gate, close to Marine Drive"
        lat: 18.9371
        lng: 72.825
      - name: "Marine Drive"
        type: beach
        note: "Sit on the wall by the sea in the evening. Free"
        lat: 18.9395
        lng: 72.8239
  - title: "South Mumbai"
    route: "https://www.google.com/maps/dir/?api=1&origin=18.9343,72.8275&destination=18.9400,72.8364&waypoints=18.9298,72.8284%7C18.9267,72.8323%7C18.9224,72.8346&travelmode=walking"
    stops:
      - name: "Churchgate station"
        type: train
        note: "Local from Andheri, ₹20 return"
        lat: 18.9343
        lng: 72.8275
      - name: "Oval Maidan and the High Court"
        type: town
        note: "A big green field with the clock tower on one side. Free"
        lat: 18.9298
        lng: 72.8284
      - name: "CSMVS museum"
        type: palace
        note: "₹200. Ticket counter closes at 5:45 PM"
        lat: 18.9267
        lng: 72.8323
      - name: "Gateway of India and the Taj"
        type: palace
        note: "Free. The harbour boat was ₹130 each"
        lat: 18.9224
        lng: 72.8346
      - name: "CSMT"
        type: train
        note: "Come after dark, when it is lit up"
        lat: 18.94
        lng: 72.8364
credits:
  - title: "Dhobi Ghat, Mumbai"
    author: "Bernard Gagnon"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Dhobi_Ghat,_Mumbai.jpg"
  - title: "Banganga talav"
    author: "Nahushraj"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Banganga_talav.jpg"
  - title: "Haji ali dargah mumbai - irfani"
    author: "Irfan indo"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Haji_ali_dargah_mumbai_-_irfani.jpg"
  - title: "Kanheri Caves 3"
    author: "Swapneeiil"
    license: "CC BY-SA 3.0"
    license_url: "https://creativecommons.org/licenses/by-sa/3.0"
    source: "https://commons.wikimedia.org/wiki/File:Kanheri_Caves_3.jpg"
  - title: "Elephanta - Mahesh Murti"
    author: "Ingo Mehling"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Elephanta_-_Mahesh_Murti.jpg"
---

Two days in Mumbai in the first rains, with two friends, one at each end of a trip to Nashik. We did the city by local train: coffee in Bandra, Siddhivinayak, Marine Drive, then the old buildings of South Mumbai, a boat ride and the museum. The [day-wise plan with maps](#day-planner) is further down, and the other half of the trip is on the [Nashik and Trimbakeshwar page]({{ '/trips/nashik/' | relative_url }}).

{% include postcards.html label="Postcards from Mumbai" items="csmt-night.webp|CSMT at night;;marine-drive.webp|Marine Drive;;subko-door.webp|Subko, Bandra;;museum-nataraja.webp|Nataraja, CSMVS;;boat-view.webp|The Gateway from the boat;;siddhivinayak.webp|Siddhivinayak;;taj-dusk.webp|The Taj at dusk;;bmc-night.webp|The BMC building;;oval-maidan.webp|Oval Maidan" %}

### Weather and when to go

I went in the third week of June, just as the rains had started. The sky was grey most of the day, with some sun on the last afternoon.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Months</th><th>What it is like</th><th>Good for</th></tr></thead><tbody>
<tr><td>June to September</td><td>Monsoon. June days are about 31 to 32°C with over 500 mm of rain, and July is the wettest month</td><td>Marine Drive and grey skies. Local trains can stop on very heavy days</td></tr>
<tr><td>October to February</td><td>Dry and more comfortable</td><td>The easiest months</td></tr>
<tr><td>March to May</td><td>Hot and humid</td><td>Early mornings and evenings only</td></tr>
</tbody></table></div>

The rain figures are from [Weather Atlas](https://www.weather-atlas.com/en/india/mumbai-climate). Check the forecast before you leave in the monsoon.

### Getting there and back

I flew Akasa Air both ways from Bengaluru. Both flights were in the middle of the night, which is often cheaper and gives you full days, but you will be tired on the first one.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Trip</th><th>When</th><th>Time</th><th>I paid</th></tr></thead><tbody>
<tr><td>Bengaluru to Mumbai, Akasa Air</td><td>18 June</td><td>3:25 AM to 5:15 AM</td><td>₹3,210</td></tr>
<tr><td>Mumbai to Bengaluru, Akasa Air</td><td>23 June</td><td>2:20 AM to 4:10 AM</td><td>₹2,741</td></tr>
</tbody></table></div>

{% include shot.html file="ticket-blr-bom.webp" class="map" caption="Bengaluru to Mumbai, 18 June, ₹9,630 for three (details hidden)" %}
{% include shot.html file="ticket-bom-blr.webp" class="map" caption="Mumbai to Bengaluru, 23 June (details hidden)" %}

### Where to stay

**Zostel Mumbai** is in Andheri East, close to the airport, so it works well for late and early flights. I stayed there at the start and again on the last day: ₹1,455 and ₹1,343. It is far from South Mumbai, but the local from Andheri takes you there.

<div class="shots stories">
{% include shot.html file="zostel-sign.webp" class="full" caption="Zostel Mumbai" %}
{% include shot.html file="zostel-lounge.webp" class="full" caption="The common room, with prayer flags" %}
{% include shot.html file="zostel-mural.webp" class="full" caption="A painted wall near the hostel, in the rain" %}
</div>

### Getting around, and what we paid

All of these are for three people together, unless it says each.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Ride</th><th>We paid</th></tr></thead><tbody>
<tr><td>Zostel Mumbai to Subko, Bandra (auto)</td><td>About ₹300</td></tr>
<tr><td>Zostel Mumbai to Lokmanya Tilak Terminus (cab)</td><td>₹450</td></tr>
<tr><td>Mumbai station to Zostel (cab)</td><td>₹446</td></tr>
<tr><td>Andheri to Churchgate and back (local train)</td><td>₹60, so ₹20 each</td></tr>
<tr><td>Double-decker bus, South Mumbai</td><td>₹36</td></tr>
<tr><td>CSMT to Churchgate (taxi)</td><td>₹70</td></tr>
<tr><td>Andheri station to Zostel (auto)</td><td>₹150</td></tr>
<tr><td>Zostel to the airport (auto)</td><td>₹275</td></tr>
</tbody></table></div>

**The Mumbai local** is the best deal in the city. Buy the ticket at the counter or on the UTS app. Stay away from the rush hours, about 8 to 11 AM towards South Mumbai and 5 to 9 PM coming back, because the trains are packed.

<div class="shots stories">
{% include shot.html file="bandra-station.webp" class="full" caption="Bandra station" %}
{% include shot.html file="local-platform.webp" class="full" caption="A wet platform, waiting for the local" %}
{% include shot.html file="churchgate.webp" class="full" caption="The Churchgate sign" %}
</div>

### Bandra and Siddhivinayak

Start with coffee. **Subko** in Bandra is in an old house painted red and white, on a quiet lane, and **Art & Charlie**, an art gallery, is close by. The lanes are good for a slow walk after a night flight.

<div class="shots stories">
{% include shot.html file="subko-house.webp" class="full" caption="The Subko house, Bandra" %}
{% include shot.html file="subko-door.webp" class="full" caption="The red wall" %}
{% include shot.html file="subko-coffee.webp" class="full" caption="Coffee at Subko" %}
{% include shot.html file="art-charlie.webp" class="full" caption="Art &amp; Charlie" %}
{% include shot.html file="eat-around.webp" class="full" caption="A cafe sign in Bandra" %}
{% include shot.html file="bandra-flowers.webp" class="full" caption="Flowers for sale" %}
</div>

From Bandra station, take the local towards **Siddhivinayak**, the Ganesha temple that all of Mumbai comes to. The lane outside is full of flowers, garlands and sweets. We were there from about 1:45 to 3:15 PM. Tuesdays are the busiest day, so choose another one.

<div class="shots stories">
{% include shot.html file="siddhivinayak.webp" class="full" caption="Siddhivinayak Temple" %}
{% include shot.html file="siddhivinayak-flowers.webp" class="full" caption="The offering" %}
{% include shot.html file="garlands.webp" class="full" caption="Garlands outside the temple" %}
</div>

### Marine Drive

We reached around 5 PM, under a grey monsoon sky. Sit on the wall by the sea and eat a hot roasted corn. **Wankhede Stadium** is just behind. End with cutting chai and a vada pav.

<div class="shots stories">
{% include shot.html file="marine-drive.webp" class="full" caption="Marine Drive in June" %}
{% include shot.html file="marine-tetrapods.webp" class="full" caption="The sea wall" %}
{% include shot.html file="wankhede.webp" class="full" caption="Wankhede Stadium" %}
{% include shot.html file="corn.webp" class="full" caption="Corn on the coals" %}
{% include shot.html file="cutting-chai.webp" class="full" caption="Cutting chai for three" %}
{% include shot.html file="vada-pav.webp" class="full" caption="Vada pav" %}
{% include shot.html file="book-stall.webp" class="full" caption="A book stall in Andheri" %}
</div>

### South Mumbai in one day

We came in from Nashik at **CSMT**, so look up when you walk out of that station. We dropped our bags in Andheri, driving over the **sea link**, and took the local to Churchgate. From there it is all walkable: the Western Railway building, **Oval Maidan** with the clock tower, the **High Court**, and down to the **Gateway of India** and the **Taj**.

<div class="shots stories">
{% include shot.html file="csmt-day.webp" class="full" caption="CSMT by day" %}
{% include shot.html file="sea-link.webp" class="full" caption="The sea link" %}
{% include shot.html file="wr-building.webp" class="full" caption="The Western Railway building" %}
{% include shot.html file="oval-maidan.webp" class="full" caption="Oval Maidan and the clock tower" %}
{% include shot.html file="high-court.webp" class="full" caption="The High Court, from Oval Maidan" %}
{% include shot.html file="double-decker.webp" class="full" caption="The double-decker bus" %}
</div>

At the Gateway, take the **harbour boat**. It was ₹130 each, and you see the Gateway and the Taj together from the water. The Gateway had scaffolding on it when I went.

<div class="shots stories">
{% include shot.html file="gateway.webp" class="full" caption="The Gateway of India" %}
{% include shot.html file="taj-day.webp" class="full" caption="The Taj Mahal Palace" %}
{% include shot.html file="boat.webp" class="full" caption="On the boat" %}
{% include shot.html file="boat-view.webp" class="full" caption="The Gateway and the Taj from the water" %}
{% include shot.html file="taj-dusk.webp" class="full" caption="The Taj at dusk" %}
</div>

**CSMVS**, the old Prince of Wales Museum, is a short walk away. The building is worth it even before you see the galleries. We paid ₹200 each. It is <a href="https://csmvs.in/visit-us" target="_blank" rel="noopener">open every day from 10:15 AM to 6 PM</a>, and the ticket counter closes at 5:45 PM. We had only an hour and a bit. Give it two.

<div class="shots stories">
{% include shot.html file="museum.webp" class="full" caption="CSMVS from the garden" %}
{% include shot.html file="museum-postcard.webp" class="full" caption="The postcard and the real one" %}
{% include shot.html file="museum-dome.webp" class="full" caption="Under the dome" %}
{% include shot.html file="museum-gallery.webp" class="full" caption="In the galleries" %}
{% include shot.html file="museum-nataraja.webp" class="full" caption="Nataraja" %}
{% include shot.html file="museum-buddha.webp" class="full" caption="The Buddhist room" %}
</div>

Stay until dark. **CSMT** and the **BMC building** opposite are lit up, and it is the best free show in the city. Then have a last dinner on the street near Andheri station and go to the airport.

<div class="shots stories">
{% include shot.html file="csmt-night.webp" class="full" caption="CSMT at night" %}
{% include shot.html file="csmt-me.webp" class="full" caption="From across the road" %}
{% include shot.html file="bmc-night.webp" class="full" caption="The BMC building" %}
{% include shot.html file="mumbai-vada-pav.webp" class="full" caption="Vada pav" %}
{% include shot.html file="bhel.webp" class="full" caption="Bhel" %}
{% include shot.html file="pav-bhaji.webp" class="full" caption="Pav bhaji" %}
</div>

### More places to see

I have not been to these yet, but they are the popular ones to add if you have time. Prices are what I found online in December 2026, so check before you go. These photos are from Wikimedia Commons.

<div class="shots wide">
{% include shot.html file="extra-elephanta.webp" caption="Elephanta Caves, an hour by ferry from the Gateway. Shut on Mondays" %}
{% include shot.html file="extra-kanheri.webp" caption="Kanheri Caves, inside the national park at Borivali. Shut on Mondays" %}
{% include shot.html file="extra-haji-ali.webp" caption="Haji Ali Dargah, in the sea at Worli. Check the tide first" %}
{% include shot.html file="extra-banganga.webp" caption="Banganga Tank, an old temple tank on Malabar Hill" %}
{% include shot.html file="extra-dhobi.webp" caption="The Dhobi Ghat, seen from the bridge at Mahalaxmi station" %}
</div>

### Tickets

<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>I paid, each</th><th>Good to know</th></tr></thead><tbody>
<tr><td>Siddhivinayak Temple</td><td>Free</td><td>Tuesdays are very busy</td></tr>
<tr><td>Marine Drive, Oval Maidan, Gateway</td><td>Free</td><td></td></tr>
<tr><td>Harbour boat, Gateway</td><td>₹130</td><td>May not run in rough sea</td></tr>
<tr><td>CSMVS museum</td><td>₹200</td><td>Counter closes at 5:45 PM</td></tr>
</tbody></table></div>

### My advice

<div class="callout"><strong>If you only remember a few things:</strong>
<ul>
<li><strong>Use the local train,</strong> but not in the rush hours.</li>
<li><strong>Keep one full day for South Mumbai.</strong> From Churchgate to the Gateway it is all walkable.</li>
<li><strong>Reach the museum by 4 PM,</strong> because the ticket counter closes at 5:45 PM.</li>
<li><strong>See CSMT at night.</strong> Then go to the airport.</li>
<li><strong>With more days,</strong> <a href="{{ '/trips/nashik/' | relative_url }}">take the train to Nashik</a> for the ghats, Sula and Trimbakeshwar.</li>
</ul></div>
