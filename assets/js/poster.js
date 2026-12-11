/* Poster cards: click a poster to flip it up to the middle of the screen, blur the page behind,
   click anywhere outside the card (or press Esc) to flip it back. */
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var imgs = document.querySelectorAll(".trip-logo img");
  if (!imgs.length) return;
  var busy = false;

  function open(thumb) {
    if (busy) return;
    busy = true;
    var r = thumb.getBoundingClientRect();
    var ov = document.createElement("div");
    ov.className = "poster-lb";
    ov.setAttribute("role", "dialog");
    ov.setAttribute("aria-modal", "true");
    ov.setAttribute("aria-label", thumb.alt || "Poster");
    var card = document.createElement("img");
    card.className = "poster-card";
    card.src = thumb.currentSrc || thumb.src;
    card.alt = thumb.alt;
    ov.appendChild(card);
    document.body.appendChild(ov);
    document.documentElement.classList.add("poster-open");
    thumb.style.visibility = "hidden";

    function pose() {
      var c = card.getBoundingClientRect();
      var s = r.width / c.width;
      var dx = r.left + r.width / 2 - (c.left + c.width / 2);
      var dy = r.top + r.height / 2 - (c.top + c.height / 2);
      return "translate(" + dx + "px," + dy + "px) scale(" + s + ")";
    }
    var from = pose();
    var ease = "cubic-bezier(.2,.8,.2,1)";
    var openAnim = reduce
      ? card.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 200, fill: "both" })
      : card.animate(
          [{ transform: from + " rotateY(-360deg)" }, { transform: "none" }],
          { duration: 850, easing: ease, fill: "both" }
        );
    ov.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 350, fill: "both" });
    openAnim.onfinish = function () { busy = false; };

    var closing = false;
    function close() {
      if (closing || busy) return;
      closing = true;
      var a = reduce
        ? card.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 180, fill: "both" })
        : card.animate(
            [{ transform: "none" }, { transform: pose() + " rotateY(360deg)" }],
            { duration: 650, easing: "cubic-bezier(.5,0,.8,.4)", fill: "both" }
          );
      ov.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 450, delay: reduce ? 0 : 200, fill: "both" });
      a.onfinish = function () {
        thumb.style.visibility = "";
        ov.remove();
        document.documentElement.classList.remove("poster-open");
        document.removeEventListener("keydown", onKey);
        thumb.focus && thumb.focus({ preventScroll: true });
      };
    }
    function onKey(e) { if (e.key === "Escape") close(); }
    document.addEventListener("keydown", onKey);
    ov.addEventListener("click", close);   /* a click anywhere, the card included, closes it */
  }

  imgs.forEach(function (img) {
    img.classList.add("poster-thumb");
    img.tabIndex = 0;
    img.setAttribute("role", "button");
    img.addEventListener("click", function () { open(img); });
    img.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(img); }
    });
  });
})();
