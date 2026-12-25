---
title: Mysore
seo_title: "Mysore 3-Day Itinerary: Palace, Zoo, Cost"   # shown in Google and the browser tab
state: Karnataka
date: 2025-08-01            # August 2025; the exact day is not known. Used to sort trips
summary: "The palace, the zoo, a church and the night show in one day from Bengaluru, plus a 3-day plan with Chamundi Hills, Tipu Sultan's palace and the museums, staying at Zostel."
month: "August 2025"
days_count: 3
best_season: "Oct – Mar"
cost_note: "per person, for the 1 day I did"
share_cost: false           # the cost covers only a part of the trip, so link previews leave it out
stay_short: "Zostel Mysore"

cover: /assets/images/mysore/cover.jpg
cover_alt: "A collage of Mysore: the Mysuru Junction sign, the zoo letters, a tiger, a vintage truck and the two of us, next to the palace lit up at night"
cover_portrait: true          # show the cover and the card whole, not cropped
card: /assets/images/mysore/card.jpg
banner: /assets/images/mysore/banner.svg
gallery: []
# Printable guide, made by tools/build_trip_guide.py from _data/guides/mysore.yml
guide_pdf: /assets/maps/mysore-travel-guide.pdf

instagram:
  - https://www.instagram.com/p/DDYq2oLz_lx/?img_index=1
  - https://www.instagram.com/p/DZEW6nziTMq/?img_index=1
  - https://www.instagram.com/p/DDDCXoBTKs6/

expenses:                   # rupees per person, for the one day I did (the sheet's shared items split in half; the souvenir magnet is left out)
  - category: Getting there
    note: "Bus from Satellite to Mysore, train tickets (one was for a train we missed), the ride from Majestic to Satellite and the KR Puram to Majestic cab"
    amount: 642
  - category: Local autos and parking
    note: "Autos to the zoo, from the palace to the church and to the station, plus bike parking"
    amount: 116
  - category: Entry and small fees
    note: "Zoo, palace, night show, bag and shoe keeping, washroom"
    amount: 391
  - category: Food
    note: "Dosa and coffee, lunch, ice cream, Limca, masala puri, coffee, tea and dinner at the station"
    amount: 430

things_to_do:
  - "Day 1: zoo, Mysore Palace, St. Philomena's Church, then the palace night show"
  - "Day 2: Chamundi Hills (temple and Nandi), then the Sand Museum"
  - "Day 3: Tipu Sultan's Summer Palace, Payana Vintage Museum and the Rail Museum"
  - "Buy the palace ticket before you queue for the night show"
  - "Stay at Zostel Mysore if you want a hostel base for 3 days"
things_to_skip:
  - "Trying to see everything in one day: the palace night show forces a late finish"
  - "Reaching the palace after 5:30 PM: day entry closes then"
  - "Buying a magnet at the first stall: compare shops (I paid ₹100)"

eat:
  - name: Dosa and coffee
    note: "Our breakfast on the way in, ₹180 for two"
  - name: Annapurna, opposite the zoo
    note: "Our lunch, a local thali, about ₹130 to ₹140 each"
  - name: Masala puri
    note: "A snack near the church, ₹70 for two"
  - name: Railway station dinner
    note: "₹190 for two before the night train"
  - name: Street food outside the palace
    note: "Cut fruit and snacks, cheap and quick"

details:
  - label: Getting there
    value: "Bus from Satellite bus stand, ₹190 each, or the train, ₹151 each"
  - label: Where to stay
    value: "Zostel Mysore (I did not stay on my one-day trip, so no price here)"
  - label: Palace
    value: "10 AM to 5:30 PM, ₹120 per person"
  - label: Night show
    value: "7 to 8 PM, Monday to Saturday, ₹125 per person. On Sundays the palace is lit up instead"
  - label: Zoo
    value: "8:30 AM to 5:30 PM, closed on Tuesday. I paid ₹100, now reported as ₹120"
  - label: Budget level
    value: "Backpacker"

# Coordinates are from OpenStreetMap, the same as in _data/guides/mysore.yml.
# "route" opens in Google Maps with every stop in order.
days:
  - title: "Zoo, palace, church and the night show"
    route: "https://www.google.com/maps/dir/?api=1&origin=12.3121,76.6588&destination=12.3170,76.6453&waypoints=12.3020,76.6640%7C12.3052,76.6552%7C12.3210,76.6583%7C12.3052,76.6552&travelmode=driving"
    stops:
      - name: Mysuru bus stand
        type: bus
        note: "Bus from Satellite in Bengaluru (₹190 each), then an auto to the zoo (₹50)"
        lat: 12.3121
        lng: 76.6588
      - name: Mysore Zoo
        type: town
        note: "8:30 AM to 5:30 PM, closed on Tuesday. ₹100 when I went. Lunch was a thali at Annapurna, opposite the gate"
        lat: 12.3020
        lng: 76.6640
      - name: Mysore Palace
        type: palace
        note: "10 AM to 5:30 PM, ₹120 per person. Last entry is 5 PM"
        lat: 12.3052
        lng: 76.6552
      - name: St. Philomena's Church
        type: temple
        note: "6 AM to 8 PM, free. Auto from the palace (₹70)"
        lat: 12.3210
        lng: 76.6583
      - name: Palace night show
        type: palace
        note: "7 to 8 PM. We went back for the Light and Sound show, then an auto to the railway station (₹52)"
        lat: 12.3052
        lng: 76.6552
  - title: "Chamundi Hills and the Sand Museum (plan)"
    route: "https://www.google.com/maps/dir/?api=1&origin=12.3226,76.6345&destination=12.3226,76.6345&waypoints=12.2725,76.6707%7C12.2795,76.6680%7C12.2950,76.6820&travelmode=driving"
    stops:
      - name: Zostel Mysore
        type: home
        note: "Base for the stay, on Valmiki Road in V V Mohalla"
        lat: 12.3226
        lng: 76.6345
      - name: Chamundi Hills
        type: hill
        note: "The hill above the city, with a view over Mysore"
        lat: 12.2724
        lng: 76.6704
      - name: Chamundeshwari Temple
        type: temple
        note: "The temple at the top. Opens 7:30 AM, with a break from 2 to 3:30 PM"
        lat: 12.2725
        lng: 76.6707
      - name: Nandi statue
        type: temple
        note: "The huge Nandi bull on the way down the hill"
        lat: 12.2795
        lng: 76.6680
      - name: Mysore Sand Sculpture Museum
        type: town
        note: "Sculptures made of sand. Listed 8:30 AM to 6:30 PM, about ₹60"
        lat: 12.2950
        lng: 76.6820
  - title: "Tipu Sultan's palace, vintage cars and the Rail Museum (plan)"
    route: "https://www.google.com/maps/dir/?api=1&origin=12.3226,76.6345&destination=12.3170,76.6453&waypoints=12.3898,76.6680%7C12.4198,76.6968%7C12.3161,76.6440&travelmode=driving"
    stops:
      - name: Payana Vintage Museum
        type: town
        note: "Old cars and trucks, on the Bengaluru–Mysuru Expressway. About 9 AM to 8 PM, about ₹50"
        lat: 12.3898
        lng: 76.6680
      - name: Tipu Sultan's Summer Palace
        type: palace
        note: "At Srirangapatna, about 15 km from Mysore. About 9 AM to 5 PM, about ₹25"
        lat: 12.4198
        lng: 76.6968
      - name: Rail Museum, Mysuru
        type: train
        note: "Old locomotives and coaches. 10 AM to 5:30 PM, ₹50, closed on Tuesday"
        lat: 12.3161
        lng: 76.6440
      - name: Mysuru railway station
        type: train
        note: "Train back to Bengaluru"
        lat: 12.3170
        lng: 76.6453
credits:
  - title: "Chamundi From Karanji"
    author: "Timothy A. Go"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Chamundi_From_Karanji_Mysore_Nov23_A7C_08173.jpg
  - title: "Colossal Bull at the Chamundeswari Temple"
    author: "RaghavendraDorai"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Colossal_Bull_at_the_Chamundeswari_Temple,_Mysuru,_Karnataka,_India_(2018).jpg
  - title: "Tipu Sultan’s Summer Palace, Srirangapatna"
    author: "Ananthmohanram18"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Tipu_Sultan%E2%80%99s_Summer_Palace,_Srirangapatna,_Karnataka.jpg
  - title: "Payana Museum, Karnataka (2025) 187"
    author: "Gpkp"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Payana_Museum,_Karnataka_(2025)_187.jpg
  - title: "Brindavan Garden Mysore fountain2"
    author: "Ezhuttukari"
    license: "Public domain"
    license_url: https://commons.wikimedia.org/wiki/File:Brindavan_Garden_Mysore_fountain2.JPG
    source: https://commons.wikimedia.org/wiki/File:Brindavan_Garden_Mysore_fountain2.JPG
  - title: "Boats Pelicans Islands Kaveri Ranganathittu Jan24 A7C 09122"
    author: "Timothy A. Go"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Boats_Pelicans_Islands_Kaveri_Ranganathittu_Jan24_A7C_09122.jpg
  - title: "View from entrance, Keshava Temple, Somanathapura"
    author: "Vasukrishnan57"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:View_from_entrance,_Keshava_Temple,_Somanathapura.jpg
  - title: "A view of Jaganmohan Palace"
    author: "Christopher J. Fynn"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:A_view_of_Jaganmohan_Palace.jpg
  - title: "Lalit Mahal 2789"
    author: "Basavaraj M"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Lalit_Mahal_2789.jpg
  - title: "Mysuru - Devaraja Market Entrance"
    author: "Ingo Mehling"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Mysuru_-_Devaraja_Market_Entrance.jpg
  - title: "Pigments at Devaraja Market in Mysore (5992956369)"
    author: "Kenneth Lu"
    license: "CC BY 2.0"
    license_url: https://creativecommons.org/licenses/by/2.0
    source: https://commons.wikimedia.org/wiki/File:Pigments_at_Devaraja_Market_in_Mysore_(5992956369).jpg
  - title: "Mysuru Rail Museum - Locomotive YDM4 6200"
    author: "Ingo Mehling"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Mysuru_Rail_Museum_-_Locomotive_YDM4_6200.jpg
  - title: "Ranganathaswamy Temple, Srirangapatna - Wide Shot"
    author: "ChinyaSuhail"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Ranganathaswamy_Temple,_Srirangapatna_-_Wide_Shot.jpg
  - title: "IMG MYSORE SAND ART MEUSEUM DSC001"
    author: "Kunalsaxena2109"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:IMG_MYSORE_SAND_ART_MEUSEUM_DSC001.jpg
  - title: "Mysore pak"
    author: "Charles Haynes"
    license: "CC BY-SA 2.0"
    license_url: https://creativecommons.org/licenses/by-sa/2.0
    source: https://commons.wikimedia.org/wiki/File:Mysore_pak.jpg
  - title: "Mysore masala dosa in Mysuru, July 2013"
    author: "Sunnya343"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:Mysore_masala_dosa_in_Mysuru,_July_2013.jpg
  - title: "A cub of coffee"
    author: "Thamizhpparithi Maari"
    license: "CC BY-SA 4.0"
    license_url: https://creativecommons.org/licenses/by-sa/4.0
    source: https://commons.wikimedia.org/wiki/File:A_cub_of_coffee.jpg
---

Mysore is Karnataka's palace city, and it is close enough to Bengaluru to do in a day. I did exactly that in August 2025: bus in, zoo, palace, a church, and the palace night show before the train home. This page has what I spent on that day, plus a 3-day plan for doing it properly with Chamundi Hills, Tipu Sultan's palace and the museums, staying at Zostel Mysore.

<div class="callout"><strong>The short version.</strong> Take an early bus or train from Bengaluru, start at the zoo, give the palace the afternoon and stay for the night show. If you have 3 days, add Chamundi Hills, Tipu Sultan's Summer Palace and the museums, and stay at Zostel Mysore.</div>

### Getting there

I took the bus from the Satellite bus stand in Bengaluru to Mysore (₹380 for two, so ₹190 each). Train tickets were ₹302 for two each way, so ₹151 each. We missed the train going there, which is why we took the bus. On the way home, the KR Puram to Majestic cab cost ₹280, so it is worth planning the last stretch before you leave.

### Getting around

Autos did most of the work: ₹50 from the bus stop to the zoo, ₹70 from the palace to the church and ₹52 to the station. Everything on Day 1 is inside the city, so you do not need your own vehicle.

### Where to stay

For the 3-day version, stay at **Zostel Mysore**. I did not stay there on my one-day trip, so I have no price or photos of my own and nothing here is first-hand. Check the current rate and the location in the Zostel app, and book ahead if you are going on a weekend or in the Dasara season.

### The days

**Day 1: zoo, palace, church and the night show.** This is the day I actually did. Breakfast was dosa and coffee (₹180 for two), then an auto from the bus stop to the zoo (₹50). The zoo is open 8:30 AM to 5:30 PM and shut on Tuesday. I paid ₹100, and it is reported as ₹120 now, plus ₹30 for a bag ticket. Lunch was a local thali at Annapurna, opposite the zoo (₹260 for two on the bill), and then we went to the palace (10 AM to 5:30 PM, ₹120 per person, ₹10 for shoe keeping). An auto took us to St. Philomena's Church (no ticket, ₹30 to keep bags and shoes), where we had coffee and masala puri. Then back to the palace for the Light and Sound show, 7 to 8 PM.

<div class="shots">
{% include shot.html file="palace.webp" class="tall" caption="Mysore Palace, from the garden" %}
{% include shot.html file="palace-hall.webp" class="tall" caption="The palace durbar hall" %}
{% include shot.html file="church.webp" class="tall" caption="St. Philomena's Church" %}
{% include shot.html file="palace-lights.webp" class="tall" caption="The palace lit up for the night show" %}
</div>

**Day 2: Chamundi Hills and the Sand Museum (plan).** Go up Chamundi Hills in the morning for the Chamundeshwari Temple and the view over the city, and stop at the huge Nandi bull on the way down. Then see the Mysore Sand Sculpture Museum, and end at Devaraja Market for flowers, spices and Mysore pak. I have not done this day, so check the timings and fees before you go.

<div class="shots wide">
{% include shot.html file="chamundi.webp" caption="Chamundi Hills, seen from Karanji Lake" %}
{% include shot.html file="nandi.webp" caption="The Nandi statue" %}
</div>

**Day 3: Tipu Sultan's palace, vintage cars and the Rail Museum (plan).** Tipu Sultan's Summer Palace is at Srirangapatna, a short way out of Mysore. The Payana Vintage Museum, a car museum, is also near Srirangapatna on the Bengaluru–Mysore expressway, so the two fit one trip. Come back for the Rail Museum before the train to Bengaluru. This day is a plan too, so check the timings and fees.

<div class="shots wide">
{% include shot.html file="tipu.webp" caption="Tipu Sultan's Summer Palace" %}
{% include shot.html file="car-museum.webp" caption="A vintage car at the Payana Museum" %}
</div>

### More places to see

I have not been to these yet, but they are the popular ones to add if you have time. Prices are what I found online in December 2026, so check before you go.

<div class="shots wide">
{% include shot.html file="extra-brindavan.webp" caption="Brindavan Gardens, for the musical fountain after dark. About 20 km out, ₹100 reported" %}
{% include shot.html file="extra-ranganathittu.webp" caption="Ranganathittu Bird Sanctuary, by boat. Near Srirangapatna, about ₹80 plus the boat" %}
{% include shot.html file="extra-somanathapura.webp" caption="Keshava Temple, Somanathapura. Hoysala carving, about 35 km out, about ₹25" %}
{% include shot.html file="extra-jaganmohan.webp" caption="Jaganmohan Palace and its art gallery, in the city" %}
{% include shot.html file="extra-lalitha-mahal.webp" caption="Lalitha Mahal, a white palace that is now a hotel" %}
{% include shot.html file="devaraja.webp" caption="Devaraja Market, for flowers, spices and sweets" %}
</div>

### Food

Dosa and coffee for breakfast, a local thali at Annapurna opposite the zoo, masala puri at the church and dinner at the railway station: nothing fancy, and about ₹430 a head for the whole day. Street stalls outside the palace sell cut fruit and snacks, and the souvenir stalls are where I bought the ₹100 magnet.

<div class="shots">
{% include shot.html file="street-food.webp" class="tall" caption="Street food outside the palace" %}
{% include shot.html file="market.webp" class="tall" caption="Souvenir stalls near the palace" %}
</div>

Popular places I would try next time: **Vinayaka Mylari** on Nazarbad Main Road and **GTR** for dosa, **Mahesh Prasad** for vegetarian breakfast, **Hotel RRR** at Gandhi Square for Andhra meals, **Hotel Hanumanthu** for mutton pulao and **Guru Sweet Mart** by the market for Mysore pak.

### Prices and timings

<div class="table-scroll"><table class="timetable"><thead><tr><th>Time</th><th>Place</th><th>Price</th></tr></thead><tbody>
<tr><td>8:30 AM to 5:30 PM, closed Tuesday</td><td>Mysore Zoo</td><td>₹100 when I went, ₹120 reported now</td></tr>
<tr><td>10:00 AM to 5:30 PM</td><td>Mysore Palace</td><td>₹120 per person</td></tr>
<tr><td>7:00 to 8:00 PM, Monday to Saturday</td><td>Light and Sound show, Mysore Palace</td><td>₹125 per person</td></tr>
<tr><td>6:00 AM to 8:00 PM</td><td>Church</td><td>Free</td></tr>
</tbody></table></div>

### What I'd add to this plan

<div class="callout"><strong>A few things worth adding</strong>, from reading around rather than from my own trip, so check them locally:
<ul>
<li><strong>Do the zoo first.</strong> It opens at 8:30 AM and the afternoon is hot, so the palace is better after lunch.</li>
<li><strong>Pick your evening.</strong> The sound and light show runs Monday to Saturday (Kannada until Wednesday, English from Thursday). On Sundays and public holidays there is no show, but the whole palace is lit up from 7 to 8 PM.</li>
<li><strong>Avoid Tuesday.</strong> The zoo and the Rail Museum are both closed.</li>
<li><strong>Chamundi Hills</strong> can be reached by road or on foot up the steps. Go early, before the temple queues build up.</li>
<li><strong>Tipu Sultan's Summer Palace</strong> is in Srirangapatna, so group it with the other Srirangapatna sights instead of making a separate trip.</li>
<li><strong>Buy tickets yourself.</strong> Entry prices are fixed, so do not pay anyone extra to get you in.</li>
<li><strong>Carry cash.</strong> Autos and small stalls may not take UPI.</li>
</ul></div>
