/* Open a restaurant menu in a card that twists to the middle, with the page blurred behind it. */
(function () {
  var btns = document.querySelectorAll("[data-menu]");
  if (!btns.length) return;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var cur = null;

  function close() {
    if (!cur) return;
    var o = cur; cur = null;
    document.documentElement.classList.remove("rm-open");
    document.removeEventListener("keydown", onKey);
    if (reduce || !o.card.animate) { o.ov.remove(); o.btn.focus(); return; }
    o.card.animate([{ transform: "none", opacity: 1 }, { transform: "scale(.2) rotateY(360deg)", opacity: 0 }], { duration: 450, easing: "ease-in", fill: "forwards" });
    var a = o.ov.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 450, fill: "forwards" });
    a.onfinish = function () { o.ov.remove(); o.btn.focus(); };
  }
  function onKey(e) { if (e.key === "Escape") close(); }

  function show(id, btn) {
    var t = document.getElementById(id);
    if (!t || cur) return;
    var ov = document.createElement("div"); ov.className = "rm-lb";
    var card = document.createElement("div"); card.className = "rm-card";
    card.setAttribute("role", "dialog"); card.setAttribute("aria-modal", "true");
    var x = document.createElement("button"); x.type = "button"; x.className = "rm-close"; x.textContent = "CLOSE";
    card.appendChild(x);
    card.appendChild(t.content.cloneNode(true));
    ov.appendChild(card); document.body.appendChild(ov);
    document.documentElement.classList.add("rm-open");
    cur = { ov: ov, card: card, btn: btn };
    ov.addEventListener("click", function (e) { if (!card.contains(e.target) || e.target === x) close(); });
    document.addEventListener("keydown", onKey);
    x.focus();
    if (!reduce && card.animate) {
      ov.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 350, fill: "backwards" });
      card.animate([{ transform: "scale(.2) rotateY(-360deg)", opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 650, easing: "cubic-bezier(.2,.8,.2,1)", fill: "backwards" });
    }
  }
  for (var i = 0; i < btns.length; i++) (function (b) { b.addEventListener("click", function () { show(b.getAttribute("data-menu"), b); }); })(btns[i]);
  /* A link such as restaurants/#menu-soul-food opens that menu straight away. */
  var h = location.hash.replace("#", "");
  if (h.indexOf("menu-") === 0) {
    var b = document.querySelector('[data-menu="' + h + '"]');
    if (b) { var card = b.closest(".rc"); if (card && card.scrollIntoView) card.scrollIntoView(); setTimeout(function () { show(h, b); }, 300); }
  }
})();
