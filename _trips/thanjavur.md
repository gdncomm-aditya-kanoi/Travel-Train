---
title: Tanjore, Kumbakonam & Cholapuram
seo_title: "Thanjavur 2-Day Itinerary, Temples and Cost"   # shown in Google and the browser tab
state: Tamil Nadu
date: 2026-01-03            # used to sort trips, newest first (train on 2 January, there on 3 and 4 January 2026)
summary: "Chola temples, a Maratha palace and an ancient dam, in two days around Thanjavur."
month: "January 2026"
days_count: 2
best_season: "Oct – Mar"
cost_note: "per person"
stay_short: "ABM Guest House"
art: chola                  # which line-art banner tools/build_assets.py draws

cover: /assets/images/thanjavur/cover.jpg
cover_alt: "A collage of Thanjavur: the Brihadisvara temple carvings and tower at dusk, a temple elephant, a drummer inside the temple and the long stone corridor"
card: /assets/images/thanjavur/card.jpg
banner: /assets/images/thanjavur/banner.svg
guide_pdf: /assets/maps/thanjavur-travel-guide.pdf
gallery: []

map_pdf: /assets/maps/thanjavur-guide.pdf

instagram:
  - https://www.instagram.com/p/DTiM9BdiYwv/?img_index=1
  - https://www.instagram.com/p/DTWxqAMCdON/?img_index=1
  - https://www.instagram.com/p/DTmUKJfiZa6/?img_index=1
  - https://www.instagram.com/p/Dc_L6HGCfwq/?img_index=1
  - https://www.instagram.com/p/Dc81-vpCVTE/?img_index=1

expenses:                   # rupees per person (the trip was for 2, split in half, from the expense sheet)
  - category: Getting there
    note: "Bengaluru to Thanjavur train and the bus back, plus the metro and bus legs at home"
    amount: 1416
  - category: Stay
    note: "ABM Guest House"
    amount: 750
  - category: Food
    note: "Coffee Palace breakfasts, two dinners, tea, snacks, juice, coconut water and water"
    amount: 909
  - category: Bike and petrol
    note: "Bike hire for the trip, two fill-ups, and two autos in Thanjavur"
    amount: 980
  - category: Entry and fees
    note: "Palace tickets, washrooms and shoe keeping"
    amount: 80
  - category: Souvenirs and odds
    note: "Wooden dolls and a fridge magnet, a postcard, a bag deposit, glue"
    amount: 388

things_to_do:
  - "See the Big Temple twice if you can: in the day and lit up at night"
  - "Hire a bike for Day 2: Kumbakonam and Cholapuram are far apart"
  - "End Day 1 at the Kallanai dam around dusk"
  - "Do the palace complex properly: the Durbar Hall, art gallery and Saraswathi Mahal Library are all in one place"
  - "Buy a Thanjavur dancing doll (thalayatti bommai) before you leave"
  - "Have the filter coffee and rava dosa at Coffee Palace"
  - "Carry water and snacks on Day 2: the temple stretches are quiet"
things_to_skip:
  - "Squeezing Kumbakonam and Cholapuram into the same day as the city: Day 2 is already a long ride"
  - "Missing the palace timings: the museum and library close on Wednesdays"
  - "Leaving the doll shopping for the last minute"
  - "Eating only at the tourist-facing places: the little shops near the new bus stand do eggs and Kerala parotta cheap"

eat:
  - name: Sri Krishna Bhavan, KRA Complex
    note: "Dosa is the famous bit · dinner · medium price"
    map: https://share.google/kVBoKMvHPVMmwrkJm
  - name: Chellammal's Manpaanai Samayal
    note: "Lunch buffet cooked in clay pots · medium price"
    map: https://maps.app.goo.gl/7afvyvugn1EdGCb87
  - name: Coffee Palace
    note: "Best coffee and rava dosa · breakfast · cheap"
    map: https://maps.app.goo.gl/JHCgYk4aAuevtjKK8
  - name: Shops near the new bus stand
    note: "Eggs and Kerala parotta · cheap"
    map: https://maps.app.goo.gl/ku2xptMtqHpEoCnX8

details:
  - label: Getting to Thanjavur
    value: "Overnight train 16232 from Bengaluru, and a 9:20 PM KSRTC bus back"
  - label: Nearest station
    value: "Thanjavur Junction, in the middle of the city"
  - label: Nearest airport
    value: "Tiruchirappalli, about 61 km"
  - label: Where I stayed
    value: "ABM Guest House"
  - label: Bike hire
    value: "About ₹800 for the trip, plus petrol"
  - label: Budget level
    value: "Backpacker"

# Coordinates are from OpenStreetMap. Kumbakonam is the Sarangapani Temple area.
# "route" opens in Google Maps with every stop in order.
days:
  - title: Thanjavur and the Kallanai dam
    route: "https://www.google.com/maps/dir/?api=1&origin=10.77819,79.13967&destination=10.83075,78.81883&waypoints=10.78269,79.13167%7C10.78434,79.13115%7C10.79141,79.13593&travelmode=driving"
    stops:
      - name: Thanjavur Junction
        type: train
        note: "Arrive by train and head to your stay"
        lat: 10.77819
        lng: 79.13967
      - name: Brihadeeswarar Temple
        type: temple
        note: "The Big Temple. Come back after dark"
        lat: 10.78269
        lng: 79.13167
      - name: Sivaganga Park
        type: town
        note: "Tank with sweet water, right by the temple"
        lat: 10.78434
        lng: 79.13115
      - name: Thanjavur Maratha Palace
        type: palace
        note: "Durbar Hall, art gallery, library and museum"
        lat: 10.79141
        lng: 79.13593
      - name: Kallanai (Grand Anicut)
        type: waterfall
        note: "The old dam, about 48 km by road. Go for dusk"
        far: true
        lat: 10.83075
        lng: 78.81883
  - title: Kumbakonam and Gangaikonda Cholapuram
    route: "https://www.google.com/maps/dir/?api=1&origin=10.77819,79.13967&destination=10.75007,79.11232&waypoints=10.95925,79.3748%7C11.20628,79.4488&travelmode=two-wheeler"
    stops:
      - name: Thanjavur
        type: home
        note: "Pick up the bike early"
        lat: 10.77819
        lng: 79.13967
      - name: Kumbakonam
        type: temple
        note: "Temple town, about 36 km out"
        lat: 10.95925
        lng: 79.3748
      - name: Gangaikonda Cholapuram
        type: temple
        note: "Rajendra Chola's temple, the quiet one"
        lat: 11.20628
        lng: 79.4488
      - name: Thanjavur New Bus Stand
        type: bus
        note: "Night bus to Bengaluru"
        lat: 10.75007
        lng: 79.11232
credits:
  - title: "Church - N-TN-C191 - 007"
    author: "Nandhinikandhasamy"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Church_-_N-TN-C191_-_007.jpg"
  - title: "Punnainallur Mariamman Entrance"
    author: "Nittavinoda"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Punnainallur_Mariamman_Entrance.jpg"
  - title: "Kaviri at Thiruvaiyaru"
    author: "Vadakkan"
    license: "CC BY-SA 3.0"
    license_url: "https://creativecommons.org/licenses/by-sa/3.0"
    source: "https://commons.wikimedia.org/wiki/File:Kaviri_at_Thiruvaiyaru.jpg"
  - title: "Swamimalai Murugan Temple"
    author: "Ravichandar84"
    license: "CC BY-SA 3.0"
    license_url: "https://creativecommons.org/licenses/by-sa/3.0"
    source: "https://commons.wikimedia.org/wiki/File:Swamimalai_Murugan_Temple.jpg"
  - title: "Darasuram, Airavatesvara Temple, Dusk, India"
    author: "Vyacheslav Argenberg"
    license: "CC BY 4.0"
    license_url: "https://creativecommons.org/licenses/by/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Darasuram,_Airavatesvara_Temple,_Dusk,_India.jpg"
---

Thanjavur (Tanjore to most of us) is where the Cholas put their best stone work, and it sits in the middle of the Cauvery delta, so a bike can reach a lot in a day. I went with a friend for two days, 3 and 4 January 2026: the first around Thanjavur and out to the Kallanai dam, the second on a bike to Kumbakonam and Gangaikonda Cholapuram. I had few notes, so I filled the gaps from a tourist brochure, and I say so where I did.

<div class="callout"><strong>The short version.</strong> Overnight train in, a guest house, the Big Temple, the palace and the Kallanai dam on Day 1, a rented bike on Day 2 for Kumbakonam and Gangaikonda Cholapuram, then a night bus home.</div>

<div class="shots">
{% include shot.html file="slide-intro.webp" class="slide" caption="Postcards from Tanjore" %}
{% include shot.html file="slide-peruvudaiyar.webp" class="slide" caption="Peruvudaiyar Kovil at night" %}
</div>

### Getting there

I took the overnight train from Bengaluru to Thanjavur on 2 January: 16232, the Mysuru to Cuddalore Port express, in sleeper class (₹780 for two, so ₹390 each). For the way back I took a KSRTC non-AC sleeper bus on 4 January, 9:20 PM from the New Bus Stand to Majestic (₹1,838 for two, ₹919 each). Thanjavur Junction is right in the city, and Tiruchirappalli is the nearest airport, about 61 km away. Getting to the Bengaluru station and back home on the metro and buses added a little more.

### Where to stay

ABM Guest House, ₹1,500 for the room, so ₹750 each. It was a simple, cheap base and I did not need more.

### Getting around

In town I used autos (₹200 each time, split between us). I hired a bike for ₹800 and filled it twice (₹420 and ₹340). The bike shop I used and the stretch from our stay are in the box below.

<details class="ref">
<summary>Bike rental in Thanjavur</summary>
<div class="table-scroll"><table class="timetable"><thead><tr><th>Name</th><th>Phone</th><th>Map</th></tr></thead><tbody>
<tr><td>Bike Rental Thanjavur, TN 49</td><td>09043121949</td><td><a href="https://maps.app.goo.gl/2GLVMq8skVnzHZUg6" target="_blank" rel="noopener">Open</a></td></tr>
</tbody></table></div>
<p class="small">The shop I used. From my stay, <a href="https://maps.app.goo.gl/SZdBNr8utHr4QRX59" target="_blank" rel="noopener">this is the way to it</a>.</p>
</details>

### Day 1: Thanjavur and the Kallanai dam

Start with the **Brihadeeswarar Temple**, called the Big Temple. Raja Raja Chola built it, finishing in about 1010, and UNESCO lists it as a World Heritage Site. The tower over the sanctum is 64.8 m tall. Inside there is a huge lingam, and a Nandi cut from a single rock outside, the second largest in India. Look at the inner wall of the first floor: 108 dance poses are carved there. Most temples have a big gateway and a small tower, but here the tower is the big thing and the gateway is small.

Walk next door to **Sivaganga Park**, a large tank with long walls that is known for its sweet water. Then go on to the **Thanjavur Maratha Palace**, built partly by the Nayaks and partly by the Marathas. It is a big, airy complex with tall halls, painted ceilings and carved pillars, and several things to see in one place: the Durbar Hall, an art gallery of bronzes and stone sculptures, the Saraswathi Mahal Library and the Royal Museum. The palace tickets cost ₹20 and ₹100 for the two of us. Do not skip the Durbar Hall.

Then go out to **Kallanai (the Grand Anicut)**, about 48 km by road from the city (that is the brochure's figure). Karikala Chola built it in the 2nd century to guide the Cauvery into the delta, and it still works. Go for dusk and watch the water rush over the weir.

Save the night for the Big Temple again. Lit up, it is a different place.

<div class="shots">
{% include shot.html file="slide-shiva.webp" class="slide" caption="The sitting Shiva" %}
{% include shot.html file="slide-flowers.webp" class="slide" caption="Flowers over water" %}
</div>

### The dancing dolls

Thanjavur is famous for its dancing dolls, clay figures that nod and sway on a round base, and for its gold-leaf paintings. We bought wooden dolls and a fridge magnet (₹650 in all) at one of the shops near the palace. Look around before you buy, since the prices and the quality swing a lot.

<div class="shots">
{% include shot.html file="slide-palace.webp" class="slide" caption="The Maratha palace" %}
{% include shot.html file="slide-dolls.webp" class="slide" caption="Tanjore dancing dolls" %}
</div>

<div class="shots">
{% include shot.html file="slide-kallanai.webp" class="slide" caption="Kallanai dam, the Grand Anicut" %}
</div>

### Day 2: Kumbakonam and Gangaikonda Cholapuram

Pick up the bike early, since this is a long ride. I did Kumbakonam first and Cholapuram after it, and then rode back for the night bus.

- **Kumbakonam**, about 36 km from Thanjavur. A temple town, with big old temples such as Sarangapani, Kumbeswarar, Nageswara and Ramaswamy. It is known for the Mahamaham festival, which comes round once in 12 years.
- **Gangaikonda Cholapuram.** Rajendra Chola built this one around 1035 after his campaigns, as the temple of his new capital. It is quieter than Thanjavur, with lawns, a calm courtyard and fine carvings on the walls. It is also a World Heritage Site.

Bring water and snacks, keep the petrol in mind (I filled up twice), and give yourself time for the ride back.

<div class="shots">
{% include shot.html file="slide-kumbakonam.webp" class="slide" caption="The alone god, Kumbakonam" %}
{% include shot.html file="slide-cholapuram.webp" class="slide" caption="Gangaikonda Cholapuram" %}
</div>

<div class="shots">
{% include shot.html file="slide-mural.webp" class="slide" caption="Carved wall at Gangaikonda Cholapuram" %}
</div>

### More places to see

I have not been to these yet, but they are the popular ones to add if you have time. Prices and hours are what I found online in December 2026, so check before you go.

<div class="shots wide">
{% include shot.html file="extra-darasuram.webp" caption="Airavatesvara Temple, Darasuram, a World Heritage Site on the way to Kumbakonam. No ticket" %}
{% include shot.html file="extra-swamimalai.webp" caption="Swamimalai, a hilltop Murugan temple in a town that casts bronze idols" %}
{% include shot.html file="extra-thiruvaiyaru.webp" caption="The Cauvery at Thiruvaiyaru, 13 km north, the town of the saint Thyagaraja" %}
{% include shot.html file="extra-mariamman.webp" caption="Punnainallur Mariamman Temple, about 6 km east of the city" %}
{% include shot.html file="extra-schwartz.webp" caption="Schwartz Church, from 1779, in the Sivaganga garden" %}
</div>

### Food

Breakfast was Coffee Palace both mornings, for good coffee and rava dosa (₹250 and ₹200 for two). For dinner I liked Sri Krishna Bhavan, where the dosa is the thing to order, and for a proper lunch Chellammal's does a buffet in clay pots. The little shops near the new bus stand sell eggs and Kerala parotta cheaply. All of them are on the list on the right, with maps.

### Timings from the brochure

I picked up a Tamil Nadu tourism brochure (printed December 2020), so please check these on the day. Here is the whole thing.

<p><a class="btn btn-solid" href="{{ '/assets/maps/thanjavur-brochure.pdf' | relative_url }}" download>Download the Thanjavur brochure (PDF)</a></p>

<details class="ref">
<summary>Read the brochure here</summary>
<iframe class="brochure" title="Thanjavur tourism brochure" src="{{ '/assets/maps/thanjavur-brochure.pdf' | relative_url }}" loading="lazy"></iframe>
</details>

<details class="ref">
<summary>Palace and museum timings</summary>
<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>Timings</th><th>Closed</th></tr></thead><tbody>
<tr><td>Royal Museum and Serfoji Memorial Hall</td><td>9:30 am to 6 pm</td><td>Wednesdays and national holidays</td></tr>
<tr><td>Art Gallery</td><td>9 am to 1 pm, 2 pm to 5 pm</td><td>National holidays</td></tr>
<tr><td>Maratha Durbar Hall</td><td>10 am to 5 pm</td><td></td></tr>
<tr><td>Saraswathi Mahal Library</td><td>10 am to 5:30 pm</td><td>Wednesdays and national holidays</td></tr>
<tr><td>Rajarajan Manimandapam museum</td><td>10 am to 5 pm</td><td>Wednesdays and national holidays</td></tr>
</tbody></table></div>
</details>

<details class="ref">
<summary>Nearby places, from the brochure</summary>
<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>From Thanjavur</th><th>Known for</th></tr></thead><tbody>
<tr><td>Thiruvaiyaru</td><td>13 km</td><td>Saint Thyagaraja and the Carnatic music festival in January</td></tr>
<tr><td>Thirukarukavoor</td><td>20 km</td><td>Garbarakshambigai Temple on the Vettaru</td></tr>
<tr><td>Papanasam</td><td>30 km</td><td>Palaivananathaswamy Temple and the 108 Sivalayam</td></tr>
<tr><td>Patteswaram</td><td>30 km</td><td>Durgai Amman Temple</td></tr>
<tr><td>Swamimalai</td><td>32 km</td><td>One of the six abodes of Lord Subramanya, and bronze idols</td></tr>
<tr><td>Darasuram</td><td>34 km</td><td>Airavatesvara Temple, a UNESCO World Heritage Site</td></tr>
<tr><td>Poondi</td><td>35 km</td><td>Matha Basilica, a pilgrim centre</td></tr>
<tr><td>Kumbakonam</td><td>36 km</td><td>Four big temples and the Mahamaham festival</td></tr>
</tbody></table></div>
</details>

### What I'd add to this plan

<div class="callout"><strong>A few things worth adding</strong>, from reading around rather than from my own trip, so check them locally:
<ul>
<li><strong>Darasuram.</strong> The Airavatesvara Temple is on the way between Thanjavur and Kumbakonam and is known for its small, fine sculptures.</li>
<li><strong>Cover up and take off your shoes.</strong> These are working temples, so wear clothes that cover your shoulders and knees. Shoe keeping costs a few rupees.</li>
<li><strong>Visit in winter.</strong> The delta is hot and humid for most of the year, and Oct to Mar is the comfortable window.</li>
<li><strong>Check the Wednesday closures.</strong> The museum and library close that day, so plan the palace around it.</li>
<li><strong>Carry cash.</strong> Small shops, autos and parking mostly take cash.</li>
<li><strong>Pace the bike day.</strong> Kumbakonam to Cholapuram is about 35 km, and the ride back to Thanjavur about 80 km, so start early. Darasuram fits in on the way.</li>
</ul></div>
