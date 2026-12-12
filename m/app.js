(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); };
  /* phone only: block big screens with a mouse unless previewing */
  var desk = window.matchMedia("(min-width: 900px) and (pointer: fine)").matches;
  var preview = false;
  try { preview = sessionStorage.getItem("sl-preview") === "1" || /[?&]preview=1/.test(location.search); } catch (e) {}
  if (desk && !preview) {
    var b = $(".deskblock"); if (b) b.hidden = false;
    var pb = $("#preview");
    if (pb) pb.addEventListener("click", function () { try { sessionStorage.setItem("sl-preview", "1"); } catch (e) {} b.hidden = true; });
  }
  /* current day chip into view */
  var cur = $(".chips a[aria-current]");
  if (cur && cur.scrollIntoView) cur.scrollIntoView({ inline: "center", block: "nearest" });
  /* today / countdown on home */
  var box = $("#today");
  if (box) {
    var days = document.querySelectorAll(".day");
    var t0 = new Date(2027, 2, 13), now = new Date(), d0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    var diff = Math.round((d0 - t0) / 864e5);
    box.hidden = false;
    if (diff < 0) {
      box.innerHTML = "<b>Countdown</b><span class='big'>" + (-diff) + " day" + (diff === -1 ? "" : "s") + " to go</span>";
    } else if (diff <= 8) {
      var n = diff + 1; days[diff].classList.add("now");
      box.innerHTML = "<b>Today</b><span class='big'>Day " + n + "</span><br><a href='day-" + n + ".html'>Open today's plan &rarr;</a>";
    } else { box.innerHTML = "<b>Trip finished</b><span class='big'>Welcome home</span>"; }
  }
  /* offline */
  var btn = $("#offline"), msg = $("#offmsg");
  if (btn && window.caches) {
    btn.addEventListener("click", function () {
      btn.disabled = true; msg.textContent = "Saving...";
      fetch("precache.json", { cache: "reload" }).then(function (r) { return r.json(); }).then(function (j) {
        return caches.open("sl-m-img").then(function (c) {
          var done = 0, total = j.images.length, i = 0;
          function next() {
            if (i >= total) { msg.textContent = "Saved " + done + " of " + total + " images. You can go offline."; btn.disabled = false; return; }
            var u = j.images[i++];
            return c.match(u).then(function (hit) { return hit || c.add(u).catch(function () {}); }).then(function () { done++; msg.textContent = "Saving " + done + " of " + total; return next(); });
          }
          return next();
        });
      }).catch(function () { msg.textContent = "Could not save. Try again on Wi-Fi."; btn.disabled = false; });
    });
  } else if (btn) { btn.hidden = true; }
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(function () {});
})();
