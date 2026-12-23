/* Trip pages: highlight the current section in the sticky bar, and open story photos full screen */
(function () {
  "use strict";

  /* Section bar */
  var links = Array.prototype.slice.call(document.querySelectorAll(".section-bar a"));
  var bar = document.querySelector(".section-bar");
  if (links.length) {
    var current = null, waiting = false;
    var mark = function () {
      waiting = false;
      var main = document.querySelector(".trip-main"), side = document.querySelector(".trip-side");
      var beside = main && side && side.getBoundingClientRect().left > main.getBoundingClientRect().left + 50;
      var best = null, bestTop = -Infinity;
      links.forEach(function (a) {
        if (beside && a.hash === "#eat") return;          /* on wide screens it sits next to the story */
        var el = document.querySelector(a.hash);
        if (!el) return;
        var top = el.getBoundingClientRect().top;
        if (top < 140 && top > bestTop) { best = a; bestTop = top; }
      });
      if (best === current) return;
      if (current) current.removeAttribute("aria-current");
      current = best;
      if (current) {
        current.setAttribute("aria-current", "true");
        bar.scrollLeft = current.offsetLeft - (bar.clientWidth - current.offsetWidth) / 2;
      }
    };
    window.addEventListener("scroll", function () { if (!waiting) { waiting = true; setTimeout(mark, 80); } }, { passive: true });
    window.addEventListener("resize", mark);
    mark();
  }

  /* Photo viewer */
  var photos = Array.prototype.slice.call(document.querySelectorAll(".story .shot img")).filter(function (i) { return !i.closest("a"); });
  if (!photos.length || !window.HTMLDialogElement) return;
  var box = document.createElement("dialog");
  box.className = "viewer";
  box.setAttribute("aria-label", "Photo viewer");
  box.innerHTML = '<img class="viewer-img" alt=""><p class="viewer-cap"><span class="viewer-text"></span><span class="viewer-count"></span></p>' +
    '<button type="button" class="viewer-btn viewer-close" aria-label="Close">&times;</button>' +
    '<button type="button" class="viewer-btn viewer-prev" aria-label="Previous photo">&lsaquo;</button>' +
    '<button type="button" class="viewer-btn viewer-next" aria-label="Next photo">&rsaquo;</button>';
  document.body.appendChild(box);
  var big = box.querySelector(".viewer-img"), at = 0;

  function show(i) {
    at = (i + photos.length) % photos.length;
    var src = photos[at].currentSrc || photos[at].src, n = at;
    big.src = src;
    big.alt = photos[at].alt;
    box.querySelector(".viewer-text").textContent = photos[at].alt;
    box.querySelector(".viewer-count").textContent = (at + 1) + " of " + photos.length;
    /* the page shows a light WebP copy; load the full-size original behind it */
    if (/\.webp$/.test(src)) {
      var full = new Image();
      full.onload = function () { if (box.open && at === n) big.src = full.src; };
      full.src = src.replace(/\.webp$/, ".jpg");
    }
  }
  function open(i) { box.showModal(); document.documentElement.classList.add("viewer-open"); show(i); }

  photos.forEach(function (img, i) {
    img.tabIndex = 0;
    img.setAttribute("role", "button");
    img.setAttribute("aria-label", "Open photo: " + img.alt);
    img.addEventListener("click", function () { open(i); });
    img.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(i); } });
  });
  box.querySelector(".viewer-close").addEventListener("click", function () { box.close(); });
  box.querySelector(".viewer-prev").addEventListener("click", function () { show(at - 1); });
  box.querySelector(".viewer-next").addEventListener("click", function () { show(at + 1); });
  box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
  box.addEventListener("close", function () {
    document.documentElement.classList.remove("viewer-open");
    photos[at].focus({ preventScroll: true });
    photos[at].scrollIntoView({ block: "nearest" });
  });
  box.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") show(at - 1);
    if (e.key === "ArrowRight") show(at + 1);
  });
  var x0 = null;
  box.addEventListener("touchstart", function (e) { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  box.addEventListener("touchend", function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) show(at + (dx < 0 ? 1 : -1));
  });
})();
