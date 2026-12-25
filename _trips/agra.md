---
title: Agra
seo_title: "Agra 2-Day Itinerary: Taj Mahal, Fort, Food"   # shown in Google and the browser tab
state: Uttar Pradesh
date: 2025-10-08            # used to sort trips, newest first (a one-day trip on 8 October 2025)
summary: "The Taj Mahal and Agra Fort in one day by train from Delhi, plus a 2-day plan with a hostel, Mehtab Bagh, Itimad-ud-Daulah, Akbar's Tomb and Fatehpur Sikri."
month: "October 2025"
days_count: 2
best_season: "Oct – Mar"
cost_note: "per person, 2 of us, for the 1 day I did (food not counted)"
share_cost: false           # the cost covers only a part of the trip, so link previews leave it out
stay_short: "Zostel Agra (for the 2-day plan)"

cover: /assets/images/agra/cover.jpg
cover_alt: "A collage of the Taj Mahal through a red arch with a minaret and pigeons, and the Agra Fort arches"
cover_strip: true             # show the cover whole at full width
card: /assets/images/agra/card.jpg
banner: /assets/images/agra/banner.svg
gallery: []
# Printable guide, made by tools/build_trip_guide.py from _data/guides/agra.yml
guide_pdf: /assets/maps/agra-travel-guide.pdf

instagram:
  - https://www.instagram.com/p/DQOFevQicgY/
  - https://www.instagram.com/p/DQZRYNviU-1/?img_index=1
  - https://www.instagram.com/p/DQWjkMOCaUr/?img_index=1
  - https://www.instagram.com/p/DcnJGmKCMtl/?img_index=1

expenses:                   # rupees per person, for the one day I did (2 of us; the two train tickets cost ₹2,015.40 in all)
  - category: Getting there and back
    note: "Kongu Express sleeper Delhi to Agra (₹371.80 for two) and Vande Bharat chair car back (₹1,643.60 for two)"
    amount: 1008
  - category: Entry and small fees
    note: "Taj Mahal ₹50 plus the ₹200 main mausoleum ticket, Agra Fort ₹50, ₹10 footwear bag. No charge for baggage keeping"
    amount: 310
  - category: Local transport
    note: "Agra Metro, ₹10 for one ride"
    amount: 10
  - category: Food
    note: "Aloo paratha with tea, then lunch of chole bhature and noodles. I did not note the total, so this is left blank"
    amount: 0

things_to_do:
  - "Take the early Delhi to Agra train so you reach the Taj in the morning"
  - "Do the Taj Mahal first, then Agra Fort"
  - "Buy the extra ₹200 ticket if you want to go inside the main mausoleum"
  - "Ride the Agra Metro once, it costs ₹10"
  - "Stay 2 days and add Mehtab Bagh, Itimad-ud-Daulah, Akbar's Tomb and Fatehpur Sikri"
things_to_skip:
  - "Doing it all in one day: I did, and I would not again"
  - "Going on a Friday: the Taj Mahal is closed (Agra Fort stays open, so plan the Fort for Friday)"
  - "Carrying a big bag around: leave it at the free baggage keeping at the Taj"

eat:
  - name: Aloo paratha and tea
    note: "Our breakfast near the station, ₹70 per paratha"
  - name: Chole bhature
    note: "Lunch after the Fort"
  - name: Noodles
    note: "Had them with the chole bhature at lunch"
  - name: Old England Cafe
    note: "A cafe in Agra from my photos. Check the timings and prices before you go"
    map: "https://www.google.com/maps/search/?api=1&query=Old+England+Cafe+Agra"

details:
  - label: Getting there
    value: "Train from Delhi (Hazrat Nizamuddin) to Agra Cantt, about 188 km and 2 hours 10 minutes"
  - label: Taj Mahal
    value: "₹50 for Indians, plus ₹200 for the main mausoleum. Closed on Fridays"
  - label: Agra Fort
    value: "₹50 per person"
  - label: Agra Metro
    value: "₹10 for the ride I took"
  - label: Where to stay
    value: "Zostel Agra, Plot No. 11, Amar Lok Colony, Fatehabad Road (for the 2-day plan, not tried on this trip)"
  - label: Budget level
    value: "Backpacker"

# Coordinates are approximate, picked by eye from the map. Check them in Google Maps before you rely on them.
# "route" opens in Google Maps with every stop in order.
days:
  - title: "Taj Mahal and Agra Fort in one day"
    route: "https://www.google.com/maps/dir/?api=1&origin=27.1580,77.9890&destination=27.1580,77.9890&waypoints=27.1751,78.0421%7C27.1795,78.0211&travelmode=driving"
    stops:
      - name: Agra Cantt railway station
        type: train
        note: "Kongu Express from Delhi, 07:00 to 09:10. Breakfast of aloo paratha and tea nearby"
        lat: 27.1580
        lng: 77.9890
      - name: Taj Mahal
        type: palace
        note: "₹50 plus ₹200 for the main mausoleum. ₹10 footwear bag, free baggage keeping. Closed on Fridays"
        lat: 27.1751
        lng: 78.0421
      - name: Agra Fort
        type: palace
        note: "₹50 per person"
        lat: 27.1795
        lng: 78.0211
      - name: Agra Cantt railway station
        type: train
        note: "Lunch on the way (chole bhature and noodles), then the 21:00 Vande Bharat back to Delhi"
        lat: 27.1580
        lng: 77.9890
  - title: "A better 2 days: Mehtab Bagh, the tombs and Fatehpur Sikri (plan)"
    route: "https://www.google.com/maps/dir/?api=1&origin=27.1644,78.0559&destination=27.1644,78.0559&waypoints=27.1796,78.0434%7C27.1925,78.0306%7C27.2207,77.9455%7C27.0940,77.6679&travelmode=driving"
    stops:
      - name: Zostel Agra
        type: home
        note: "Base for the 2 days, on Fatehabad Road. Map: https://maps.app.goo.gl/UFk5gKp1AuU2iT6EA"
        lat: 27.1644
        lng: 78.0559
      - name: Mehtab Bagh
        type: town
        note: "The garden across the river, for the Taj at sunset. Entry ₹25"
        lat: 27.1796
        lng: 78.0434
      - name: Itimad-ud-Daulah
        type: palace
        note: "The tomb called the baby Taj. Entry ₹30"
        lat: 27.1925
        lng: 78.0306
      - name: Akbar's Tomb, Sikandra
        type: palace
        note: "Entry ₹30"
        lat: 27.2207
        lng: 77.9455
      - name: Fatehpur Sikri
        type: palace
        note: "About 40 km from Agra. Entry ₹50"
        lat: 27.0940
        lng: 77.6679
credits:
  - title: "Buland Darwaza, Fatehpur Sikri, Agra"
    author: "Fastestfaraz1"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Buland_Darwaza,_Fatehpur_Sikri,_Agra.jpg"
  - title: "Main Gate to the Akbar's Tomb, Sikandra"
    author: "*_*"
    license: "CC BY-SA 2.0"
    license_url: "https://creativecommons.org/licenses/by-sa/2.0"
    source: "https://commons.wikimedia.org/wiki/File:Main_Gate_to_the_Akbar%27s_Tomb,_Sikandra.jpg"
  - title: "Mariam-uz-Zamani Ka Maqbara"
    author: "Sharvarism"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Mariam-uz-Zamani_Ka_Maqbara.jpg"
  - title: "Chhatri at Aram Bagh 1"
    author: "Rangan Datta Wiki"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Chhatri_at_Aram_Bagh_1.jpg"
  - title: "Chini ka Rauza, Agra"
    author: "Varun Shiv Kapur"
    license: "CC BY 2.0"
    license_url: "https://creativecommons.org/licenses/by/2.0"
    source: "https://commons.wikimedia.org/wiki/File:Chini_ka_Rauza,_Agra.jpg"
  - title: "Agra Jama Masjid (9960553353)"
    author: "Varun Shiv Kapur from New Delhi, India"
    license: "CC BY 2.0"
    license_url: "https://creativecommons.org/licenses/by/2.0"
    source: "https://commons.wikimedia.org/wiki/File:Agra_Jama_Masjid_(9960553353).jpg"
  - title: "Itimad-ud-Daulah’s Tomb"
    author: "Rohit Sharma"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Itimad-ud-Daulah%E2%80%99s_Tomb.jpg"
  - title: "Aks The Reflection Taj Mahal"
    author: "Antrix3"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0"
    source: "https://commons.wikimedia.org/wiki/File:Aks_The_Reflection_Taj_Mahal.jpg"
---

Agra is the Taj Mahal city, and it is close enough to Delhi to do in a day. I did exactly that: a morning train in, the Taj Mahal, Agra Fort, a short Metro ride and a Vande Bharat back the same night. It works, but I would not do it this way again. This page has what I spent, what I did, and a 2-day plan for doing it properly.

<div class="callout"><strong>The short version.</strong> Take the early train from Delhi, do the Taj Mahal first and Agra Fort next. If you can, give Agra 2 days and stay at the Zostel, so you also get Mehtab Bagh, Itimad-ud-Daulah, Akbar's Tomb and Fatehpur Sikri.</div>

### Getting there

I went from Hazrat Nizamuddin in Delhi to Agra Cantt on the Kongu Express (07:00 to 09:10), sleeper class, which cost ₹371.80 for two of us. Coming back I took the 21:00 Vande Bharat (22469) from Agra Cantt, which reaches Delhi at 23:10 and cost ₹1,643.60 for two in chair car. The distance is 188 km. If you start earlier, you get more time at the monuments.

### Getting around

The Agra Metro was a fun extra. I rode it from the first stop to the last for ₹10. I do not remember the stations. The open line is the priority corridor, which opened on 6 March 2024 and runs from Taj East Gate to Mankameshwar, about 5 km. Most sources list six stations: Taj East Gate, Basai, Fatehabad Road, Taj Mahal, Dr. Ambedkar Chowk and Mankameshwar. Fares are quoted differently on different sites (about ₹10 for one station up to about ₹20 to ₹25 for the full line), so check the fare at the counter. Autos and walking covered everything else.

### Where to stay

For the 2-day version, stay at **Zostel Agra** ([open it in Google Maps](https://maps.app.goo.gl/UFk5gKp1AuU2iT6EA)). The address is Plot No. 11, Amar Lok Colony, Fatehabad Road, near Jalma Hospital. Listings put it about 1.5 km from the Taj Mahal, and guests say it is roughly a 15 minute walk. It has dorms and private rooms, and breakfast is included. I did not stay there on my one-day trip, so I have no price or photos of my own and nothing here is first-hand. Check the current rate in the Zostel app.

### The days

**Day 1: Taj Mahal and Agra Fort.** This is the day I actually did. We reached Agra at 09:10 and had aloo paratha (₹70 each) with tea. Then the Taj Mahal: ₹50 for the outer ticket and ₹200 more to go inside the main mausoleum, plus ₹10 for a footwear bag. Baggage keeping was free. After the Taj we went to Agra Fort (₹50). Lunch was chole bhature and noodles, and in the evening we took the train back to Delhi.

<div class="shots">
{% include shot.html file="taj-arches.webp" class="full" caption="The Taj Mahal, from the foot of the white marble" %}
{% include shot.html file="taj-gate.webp" class="full" caption="The Great Gate, the red entrance to the Taj" %}
{% include shot.html file="taj-tree.webp" class="full" caption="The Taj Mahal and a minaret behind the trees" %}
{% include shot.html file="taj-minarets.webp" class="full" caption="Minarets and the dome" %}
</div>

<div class="shots">
{% include shot.html file="fort-wall.webp" class="full" caption="The red sandstone walls of Agra Fort" %}
{% include shot.html file="diwan-e-aam.webp" class="full" caption="Diwan-e-Aam, the hall of public audience in the Fort" %}
{% include shot.html file="fort-view.webp" class="full" caption="The Taj in the distance from the Fort, on the bank of the Yamuna" %}
</div>

**Day 2: Mehtab Bagh, the tombs and Fatehpur Sikri (plan).** I have not done this day, but it is what I would do next time. Start at Itimad-ud-Daulah and Akbar's Tomb in the morning. Go to Fatehpur Sikri, about 40 km away, in the afternoon. End at Mehtab Bagh, the garden across the river, to see the Taj at sunset. Check the timings before you go.

### More places to see

I have not been to any of these yet. The first four are the Day 2 plan above, and the others are extra, if you have more time. Prices are what I found online in December 2026, so check before you go.

<div class="shots wide">
{% include shot.html file="itimad.webp" caption="Itimad-ud-Daulah, the baby Taj. ₹30" %}
{% include shot.html file="akbar-tomb.webp" caption="The gate of Akbar&#39;s Tomb, Sikandra. ₹30" %}
{% include shot.html file="fatehpur-sikri.webp" caption="Buland Darwaza at Fatehpur Sikri. ₹50 for the palaces" %}
{% include shot.html file="mehtab-bagh.webp" caption="The Taj across the river, from the Mehtab Bagh side. ₹25" %}
{% include shot.html file="extra-chini-ka-rauza.webp" caption="Chini ka Rauza, a tomb with old Persian tiles, near Itimad-ud-Daulah" %}
{% include shot.html file="extra-ram-bagh.webp" caption="Ram Bagh, one of the oldest Mughal gardens. ₹25" %}
{% include shot.html file="extra-mariam-tomb.webp" caption="Mariam&#39;s Tomb, close to Akbar&#39;s Tomb. ₹25" %}
{% include shot.html file="extra-jama-masjid.webp" caption="Inside Jama Masjid, near the Fort. No ticket" %}
</div>

### Food

Aloo paratha with tea for breakfast, then chole bhature and noodles for lunch: simple, cheap, and enough to keep you walking. A paratha was ₹70.

<div class="shots">
{% include shot.html file="cafe.webp" class="full" caption="Old England Cafe, Agra" %}
</div>

### Timings and what to know

<div class="table-scroll"><table class="timetable"><thead><tr><th>Place</th><th>When it is open</th><th>Good to know</th></tr></thead><tbody>
<tr><td>Taj Mahal</td><td>30 minutes before sunrise to 30 minutes before sunset. Closed on Fridays</td><td>Reach in the morning. Buy the ₹50 ticket and the ₹200 mausoleum ticket together</td></tr>
<tr><td>Agra Fort</td><td>Sunrise to sunset, every day including Friday</td><td>Ticket counters close about an hour early. ₹40 on Fridays instead of ₹50. Children under 15 are free</td></tr>
<tr><td>Agra Fort light and sound show</td><td>In the evening, about 7:30 PM in Hindi and 8:30 PM in English</td><td>Timings change with the season, so check before you go</td></tr>
<tr><td>Agra Metro</td><td>From about 6:00 AM</td><td>Taj East Gate to Mankameshwar, about 5 km</td></tr>
</tbody></table></div>

The Taj Mahal also has night viewing on some days, from about 8:00 PM, for about 30 minutes. The official site says how to book it, so read the rules there before you plan around it.

### Taj Mahal tickets

You buy the Taj Mahal ticket online at the official site, [tajmahal.gov.in/ticketing.aspx](https://www.tajmahal.gov.in/ticketing.aspx), and all the monuments are on it. To go inside the main mausoleum you must buy an extra ticket of ₹200 along with the regular ticket. The Taj Mahal is closed on Fridays.

<div class="table-scroll"><table class="timetable"><thead><tr><th>Monument</th><th>Indian, weekdays except Friday</th><th>Indian, Friday</th><th>SAARC/BIMSTEC, weekdays except Friday</th></tr></thead><tbody>
<tr><td>Taj Mahal</td><td>₹50</td><td>Closed</td><td>₹540</td></tr>
<tr><td>Agra Fort</td><td>₹50</td><td>₹40</td><td>₹90</td></tr>
<tr><td>Fatehpur Sikri</td><td>₹50</td><td>₹40</td><td>₹50</td></tr>
<tr><td>Akbar's Tomb, Sikandra</td><td>₹30</td><td>₹25</td><td>₹30</td></tr>
<tr><td>Itimad-ud-Daulah</td><td>₹30</td><td>₹25</td><td>₹30</td></tr>
<tr><td>Mehtab Bagh</td><td>₹25</td><td>₹25</td><td>₹25</td></tr>
<tr><td>Ram Bagh</td><td>₹25</td><td>₹25</td><td>₹25</td></tr>
<tr><td>Mariyam's Tomb</td><td>₹25</td><td>₹25</td><td>₹25</td></tr>
</tbody></table></div>

Foreign visitors pay more: for example ₹1,100 for the Taj Mahal on a weekday and ₹650 for Agra Fort. The ₹200 mausoleum ticket is extra everywhere.

### What I'd do differently

<div class="callout"><strong>My advice:</strong>
<ul>
<li><strong>Do not do Agra in one day.</strong> We saw the Taj and the Fort and nothing else.</li>
<li><strong>Stay 2 days.</strong> There is a Zostel in Agra, so take a bed there.</li>
<li><strong>Add the other sights:</strong> Mehtab Bagh, Fatehpur Sikri, Akbar's Tomb and Itimad-ud-Daulah.</li>
<li><strong>Buy the Taj ticket online</strong> from the official site above, and do not forget the extra ₹200 for the main mausoleum.</li>
<li><strong>Check the day:</strong> the Taj Mahal is closed on Fridays.</li>
</ul></div>
