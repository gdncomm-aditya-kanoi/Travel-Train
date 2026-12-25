---
title: Manali
seo_title: "Manali 2-Day Itinerary: Old Manali and Cafés"   # shown in Google and the browser tab
state: Himachal Pradesh
date: 2025-09-26            # used to sort trips, newest first (arrival day; I came back through Manali on 2 to 3 October)
summary: "Old Manali on foot and on a rented bike: the Hidimba Devi temple, cafés by the river, Tibetan food and a dorm bed with a valley view, before and after the Hampta Pass trek."
month: "September 2025"
days_count: 2
best_season: "Sep – Nov (autumn, clear skies) and Mar – Jun"
cost_note: "per person, the hostel and the Delhi bus only (food and bike not logged)"
share_cost: false           # the cost covers only a part of the trip, so link previews leave it out
stay_short: "Social Stays, Old Manali"

cover: /assets/images/manali/cover.jpg
cover_alt: "Manali valley at dusk with the town lights below an orange sky"
cover_strip: true             # show the cover whole at full width
card: /assets/images/manali/card-bike.jpg
banner: /assets/images/manali/banner.svg
gallery: []

# Printable guide, made by tools/build_trip_guide.py from _data/guides/manali.yml
guide_pdf: /assets/maps/manali-travel-guide.pdf
series: himachal-trip
series_order: 1
series_title: "The Himachal trip"
series_label: "Manali"

instagram:
  - https://www.instagram.com/p/DQa1xFHCdoe/?img_index=1
  - https://www.instagram.com/p/DQgLUQVk8SY/?img_index=1

expenses:                   # rupees per person (from the group sheet and my own sheet)
  - category: Hostel, first two nights
    note: "The Social Stays, Old Manali, 6-bed mixed dorm with a balcony and valley view, booked as 5 beds and split 5 ways, because a fifth friend paid for his bed but did not come (₹4,762.80 in all, from the invoice)"
    amount: 953
  - category: Bus, Delhi to Manali
    note: "Overnight bus, ₹3,597 split 4 ways"
    amount: 900

things_to_do:
  - "Stay in Old Manali, not on the Mall Road: the cafés, the river and Hidimba Devi are all a short walk"
  - "Visit the Hidimba Devi temple early, when the cedar forest around it is still quiet"
  - "Rent a bike for a day and ride out to the viewpoints and to Naggar"
  - "Eat Tibetan: momos, thukpa and soups at the small places near the stay"
  - "Walk the Old Manali streets after sunset, the cafés light up"
  - "Keep a night spare after a trek: a hot meal and a real bed matter"
  - "Add the Manu Temple, the Vashisht hot springs and Jogini Waterfall if you have a spare half day"
things_to_skip:
  - "The Mall Road for sightseeing: it is for eating and shopping, not for views"
  - "Renting a bike without checking the brakes and fuel first"
  - "Riding after dark on the mountain roads"

eat:
  - name: Krishna Dhaba, Old Manali
    note: "Breakfast near the stay"
    map: "https://maps.app.goo.gl/cGaoS5n6DM7EA569A"
  - name: Rocky Cafe, Old Manali
    note: "Any meal, expensive, with a view, near the stay"
    map: "https://maps.app.goo.gl/zVxGB5u29XdX4FXo8"
  - name: Backyard Cafe, Old Manali
    note: "Evening snacks by the river, expensive"
    map: "https://maps.app.goo.gl/mwm4t9NArbhe7ASV6"
  - name: Woodo Cafe
    note: "Momos and soups, Tibetan food, near Social Stays"
    map: "https://maps.app.goo.gl/f9tqFNW8xfjqjoEd8"
  - name: Sanju Dhaba, Sissu
    note: "Meal and tea on the roadside on the way to Sissu"
    map: "https://maps.app.goo.gl/TYBB9vRHVguxyWVm9"

details:
  - label: Altitude
    value: "About 2,050 m"
  - label: Getting there
    value: "Overnight bus from Delhi, or via Mandi"
  - label: Stay
    value: "The Social Stays, Ink Chowk, Manu Temple Rd, Old Manali"
  - label: Around town
    value: "Walk in Old Manali, rented bike for the day trips"
  - label: Budget level
    value: "Backpacker"

# Coordinates are approximate, picked by eye from the map. Check them in Google Maps before you rely on them.
# "route" opens in Google Maps with every stop in order.
days:
  - title: Arrive and settle in Old Manali
    route: "https://www.google.com/maps/dir/?api=1&origin=32.2441,77.1899&destination=32.2550,77.1769&waypoints=32.2484,77.1809&travelmode=walking"
    stops:
      - name: Manali bus stand
        type: bus
        note: "The Delhi bus gets in here in the morning"
        lat: 32.24411
        lng: 77.18987
      - name: The Social Stays, Old Manali
        type: home
        note: "Dorm bed, freshen up, a first look at the valley from the balcony"
        lat: 32.255
        lng: 77.1769
      - name: Hidimba Devi Temple
        type: temple
        note: "The wooden temple in the cedar forest, 8 AM to 6 PM, free"
        lat: 32.24841
        lng: 77.18092
      - name: Old Manali cafés
        type: town
        note: "Rocky Cafe, Backyard Cafe and the riverside lanes"
        lat: 32.25637
        lng: 77.17584
      - name: Bike rental
        type: bike
        note: "Pick up the bike for the next day's ride to Naggar and Jana"
        lat: 32.2440
        lng: 77.1880
  - title: Back from the trek, and on to Sissu
    route: "https://www.google.com/maps/dir/?api=1&origin=32.2561,77.1788&destination=32.4689,77.1323&waypoints=32.2445,77.1894&travelmode=driving"
    stops:
      - name: Old Manali, second stay
        type: home
        note: "The trek drop-off is around 1:30 PM, then a cheap hostel and a rest"
        lat: 32.25614
        lng: 77.17877
      - name: Himalayan Nyingmapa Buddhist Monastery
        type: temple
        note: "The Tibetan monastery on the town side, 6 AM to 7 PM, free"
        lat: 32.24222
        lng: 77.18824
      - name: Mall Road
        type: town
        note: "Momos, thukpa and the painted-cup shops"
        lat: 32.2445
        lng: 77.18944
      - name: Sissu Valley
        type: town
        note: "A day trip up the Lahaul road, tea and a meal at Sanju Dhaba"
        lat: 32.46885
        lng: 77.13233
        return: true
credits:
  - title: "Manali to Rohtang Pass 03"
    author: "RAJENDRAN TM"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Manali_to_Rohtang_Pass_03.jpg
  - title: "Chandra River from Rohtang Himachal Jul19"
    author: "Timothy Gonsalves"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Chandra_River_from_Rohtang_Himachal_Jul19.jpg
  - title: "Solang Valley ,Manali, Himachal Pardes, India"
    author: "Harvinder Chandigarh"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Solang_Valley_,Manali,_Himachal_Pardes,_India.JPG
  - title: "Ktoya, Jogini Falls, Manali 41"
    author: "Ktoya"
    license: "CC BY-SA 3.0"
    license_url: https://creativecommons.org/licenses/by-sa/3.0
    source: https://commons.wikimedia.org/wiki/File:Ktoya,_Jogini_Falls,_Manali_41.jpg
  - title: "Vashisht temple near manali"
    author: "Sharvipul"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Vashisht_temple_near_manali.jpg
---

Manali is the base for this whole trip. I came in on the Delhi bus before the [Hampta Pass trek]({{ '/trips/hampta-pass/' | relative_url }}) and came back through it after, so this page covers both visits. The next page is [Naggar and Jana]({{ '/trips/naggar-jana/' | relative_url }}), the day I spent on a bike. The costs below are per person.

<div class="callout"><strong>The short version.</strong> Overnight bus from Delhi, a dorm bed in Old Manali, Hidimba Devi in the morning, cafés by the river in the evening, a rented bike the next day. After the trek, a cheap hostel, the monastery and Sissu.</div>

### Getting there

I flew from Bengaluru to Delhi, then took an overnight bus from the Delhi ISBT to Manali. The bus was ₹3,597 for four of us, about ₹900 each. The road goes through Mandi and the Beas gorge. It is a long ride, so plan to do very little on the first morning. The map links for the route are in the plan below.

{% include shot.html file="bus-ticket.webp" class="map" caption="The Delhi to Manali bus: 11:55 PM from Kashmiri Gate, 11:05 AM next morning, 4 seats for ₹3,597 (names and ticket numbers hidden)" %}

The flights, from the tickets: Bengaluru to Delhi on 25 September (IndiGo 6E 6034, 6 PM to 8:55 PM, ₹5,343), and home on 11 October from Hindon with a change at Ahmedabad (6E 2568 and 6E 863, 11:15 AM to 7 PM, ₹6,093).

<div class="shots">
{% include shot.html file="ticket-blr-del.webp" class="map" caption="Bengaluru to Delhi, 25 Sep (details hidden)" %}
{% include shot.html file="ticket-hdo-blr.webp" class="map" caption="Hindon to Bengaluru via Ahmedabad, 11 Oct (details hidden)" %}
</div>

### Where I stayed

The Social Stays, in Old Manali, near the Manu Temple. We took a standard 6-bed mixed dorm with a balcony and a valley view. It is a room-only stay, and the two nights came to about ₹953 each (we were four, but we booked five beds and the fifth friend paid his share without coming, so it was split five ways). It is a short walk to Hidimba Devi, and the cafés are all around it. After the trek I took a cheaper Zostel bed in Old Manali for the night.

<div class="shots stories">
{% include shot.html file="valley.webp" class="full" caption="The valley, from the stay" %}
{% include shot.html file="fit-check.webp" class="full" caption="Fit check: jackets, even in the afternoon" %}
{% include shot.html file="night.webp" class="full" caption="Manali after dark" %}
</div>

{% include shot.html file="hostel-invoice.webp" class="map" caption="The Social Stays invoice for 5 beds, 2 nights, 26 to 28 Sep (names and references hidden)" %}

### Hidimba Devi and the old town

Hidimba Devi is a wooden temple of stacked roofs in the middle of a cedar forest, open from 8 AM to 6 PM with no ticket. I went in the morning, when the cedars were still in shade and few people were around. The ceiling and doors are carved with animals.

<div class="shots stories">
{% include shot.html file="hidimba.webp" class="full" caption="Hidimba Devi, the wooden temple in the cedars" %}
{% include shot.html file="hidimba-forest.webp" class="full" caption="The forest around it" %}
{% include shot.html file="carving.webp" class="full" caption="Carved wood under the eaves" %}
</div>

The streets of Old Manali are just as much a part of the trip: painted walls, cats and dogs on every step, and a lot of small cafés.

<div class="shots stories">
{% include shot.html file="mural.webp" class="full" caption="A mural in Old Manali" %}
{% include shot.html file="cat.webp" class="full" caption="A cat on the walk" %}
{% include shot.html file="dog.webp" class="full" caption="A sleeping dog at the temple" %}
</div>

### The bike

I rented a bike for the next day to ride to [Naggar and Jana]({{ '/trips/naggar-jana/' | relative_url }}). Three rental places I had saved are listed below, and I did not log the price, so ask at each one.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Rental</th><th>Map</th></tr></thead><tbody>
<tr><td>Himalayan Inder Motors</td><td><a href="https://maps.app.goo.gl/yRwuU7RVsUxYF3Ui6" target="_blank" rel="noopener">Open in Maps</a></td></tr>
<tr><td>Two Wheel Himalayas</td><td><a href="https://maps.app.goo.gl/L4sXS7Yrcq4gNXbJ9" target="_blank" rel="noopener">Open in Maps</a></td></tr>
<tr><td>Biker Point Manali</td><td><a href="https://maps.app.goo.gl/Jtpc9c9GJgN3VGne9" target="_blank" rel="noopener">Open in Maps</a></td></tr>
</tbody></table></div>

<div class="shots stories">
{% include shot.html file="offroads.webp" class="full" caption="Real offroads" %}
{% include shot.html file="sheep.webp" class="full" caption="Traffic of another kind" %}
{% include shot.html file="apples-stolen.webp" class="full" caption="Stopping for apples, until they caught us" %}
</div>

### Food in Manali

The cafés in Old Manali are good but expensive, and a simple dhaba is cheaper and just as good. Tibetan food was my favourite: momos and thukpa, with hot tea.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>Area</th><th>Good for</th><th>Notes</th><th>Map</th></tr></thead><tbody>
<tr><td>Krishna Dhaba</td><td>Old Manali</td><td>Breakfast</td><td>Near the stay</td><td><a href="https://maps.app.goo.gl/cGaoS5n6DM7EA569A" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Rocky Cafe</td><td>Old Manali</td><td>Any meal</td><td>Expensive, a view, near the stay</td><td><a href="https://maps.app.goo.gl/zVxGB5u29XdX4FXo8" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Backyard Cafe</td><td>Old Manali, riverside</td><td>Evening snack</td><td>Expensive, river view</td><td><a href="https://maps.app.goo.gl/mwm4t9NArbhe7ASV6" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Sabali Cafe</td><td>Old Manali</td><td>Snack</td><td>Expensive, river view</td><td><a href="https://maps.app.goo.gl/jyUA2VVi5V1tbJwf6" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Hangout 2020 Cafe</td><td>Old Manali</td><td>Meal</td><td>Lunch special</td><td><a href="https://maps.app.goo.gl/fHPsGSLiDRVPmyX66" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Woodo Cafe</td><td>Near Social Stays</td><td>Momos and soups</td><td>Tibetan food</td><td><a href="https://maps.app.goo.gl/f9tqFNW8xfjqjoEd8" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Babumoshai Multi Cuisine Food Joint</td><td>Mall Road</td><td>Meal</td><td>On the main road</td><td><a href="https://maps.app.goo.gl/HZaGctHwRBxRVAGt8" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Tasty Bite Mandiwala</td><td>Mall Road</td><td>Meal</td><td>On the main road</td><td><a href="https://maps.app.goo.gl/afT8oxp6NgRUKtsM6" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Sanju Dhaba</td><td>Sissu</td><td>Meal and tea</td><td>Roadside, on the Sissu trip</td><td><a href="https://maps.app.goo.gl/TYBB9vRHVguxyWVm9" target="_blank" rel="noopener">Maps</a></td></tr>
</tbody></table></div>

<div class="shots stories">
{% include shot.html file="breakfast.webp" class="full" caption="Breakfast: poha, a paratha and tea" %}
{% include shot.html file="tibetan-food.webp" class="full" caption="The Tibetan masterpiece" %}
{% include shot.html file="momos.webp" class="full" caption="Momos and thukpa" %}
{% include shot.html file="cafe-dog.webp" class="full" caption="After sunset, the free guide of Himachal" %}
{% include shot.html file="corn.webp" class="full" caption="Winter essentials: roasted corn" %}
{% include shot.html file="cups.webp" class="full" caption="The hardest decision: painted cups on the Mall Road" %}
</div>

### After the trek: the monastery and Sissu

After the trek we got back to Manali in the afternoon and I took a cheap Zostel bed in Old Manali to rest. The next day I went to the Himalayan Nyingmapa Buddhist Monastery (6 AM to 7 PM, free), which has Tibetan masks and prayer flags, and then to Sissu Valley, which is on the road to Lahaul. A friend took the bus back to Delhi from here, and two of us went on to [Barot]({{ '/trips/barot/' | relative_url }}), which is a separate page.

<div class="shots stories">
{% include shot.html file="masks.webp" class="full" caption="Tibetan masks and script" %}
{% include shot.html file="husky.webp" class="full" caption="Meet our husky" %}
{% include shot.html file="see-you.webp" class="full" caption="See you tomorrow" %}
</div>

### Places to visit

<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>Area</th><th>Timings</th><th>Ticket</th><th>Map</th></tr></thead><tbody>
<tr><td>Hidimba Devi Temple</td><td>Old Manali</td><td>8 AM to 6 PM</td><td>Free</td><td><a href="https://maps.app.goo.gl/nZSujbYUb6FCnB3p6" target="_blank" rel="noopener">Maps</a></td></tr>
<tr><td>Himalayan Nyingmapa Buddhist Monastery</td><td>Manali</td><td>6 AM to 7 PM</td><td>Free</td><td><a href="https://share.google/X4cfTruaqJPLyq5a1" target="_blank" rel="noopener">Maps</a></td></tr>
</tbody></table></div>

### The plan

- [Delhi airport, Green Park and Kashmiri Gate](https://maps.app.goo.gl/fazWm6Ffr16gfenP6)
- [Delhi to Mandi, and Mandi to Manali](https://maps.app.goo.gl/Y2F7m6NfLJsm6Aci6)
- [Manali to the Hampta trek base camp](https://maps.app.goo.gl/ZhnFdBiAwGF45bbX7)
- [Manali to Sissu](https://maps.app.goo.gl/4EaFdzzGfmC9xkK66)
- [Manali to Delhi ISBT](https://maps.app.goo.gl/BRGSkhkoVqDiCsxKA)

### More places to see

I have not been to these yet, but they are the popular ones to add if you have a spare half day. Prices are what I found online in December 2026, so check before you go.

<div class="shots wide">
{% include shot.html file="extra-vashisht.webp" caption="Vashisht, a hillside village with a carved temple and hot spring baths, about 3 km out" %}
{% include shot.html file="extra-jogini.webp" caption="Jogini Falls, a forest walk of about 3 km from Vashisht" %}
{% include shot.html file="extra-solang.webp" caption="Solang Valley, about 13 km out. Ropeway ₹500 to ₹750 reported" %}
{% include shot.html file="extra-rohtang.webp" caption="The view from Rohtang Pass, usually open mid May to November. Vehicle permit ₹550" %}
</div>

### More places worth adding

From reading around rather than from my own trip, so check the timings locally.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>Area</th><th>Why go</th></tr></thead><tbody>
<tr><td>Manu Temple</td><td>Old Manali</td><td>The old temple to the sage Manu, a short walk up from the cafés</td></tr>
<tr><td>Vashisht Temple and hot springs</td><td>Vashisht, about 3 km</td><td>A hillside village with a stone temple and natural hot water baths</td></tr>
<tr><td>Jogini Waterfall</td><td>Above Vashisht</td><td>A short, easy walk from the village to a waterfall</td></tr>
<tr><td>Solang Valley</td><td>About 13 km</td><td>Open meadows with a view of the snow peaks</td></tr>
<tr><td>Rahala Falls</td><td>On the Rohtang road</td><td>A roadside waterfall on the way up</td></tr>
<tr><td>Atal Tunnel</td><td>Towards Sissu</td><td>The long tunnel under the Rohtang pass, on the way to Lahaul</td></tr>
</tbody></table></div>

### What I'd add to this plan

<div class="callout"><strong>A few things worth adding</strong>, from reading around rather than from my own trip, so check them locally:
<ul>
<li><strong>Give the first day to the altitude.</strong> Manali is about 2,000 m, so a slow day after the night bus helps before any trek.</li>
<li><strong>Book the dorm early</strong> for late September and October, which is peak season.</li>
<li><strong>Carry cash.</strong> Some of the smaller dhabas and the parking places do not take cards.</li>
<li><strong>Check the Rohtang and Atal Tunnel permits</strong> if you plan to go beyond Sissu.</li>
</ul></div>

**Next:** Day 2, a bike ride to [Naggar and Jana]({{ '/trips/naggar-jana/' | relative_url }}).
