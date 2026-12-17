/* Galle Fort 3D: numbered stops on a model-viewer. Reads window.GALLE_STOPS. */
(function () {
  "use strict";
  var root = document.getElementById("galle-3d-card"), S = window.GALLE_STOPS;
  if (!root || !S) return;
  var mv = root.querySelector("model-viewer"), chips = root.querySelector(".gl-chips");
  var tag = root.querySelector(".gl-tag"), ttl = root.querySelector(".gl-title"), txt = root.querySelector(".gl-txt"), facts = root.querySelector(".gl-facts");
  var hots = root.querySelectorAll(".gl-hot"), cur = -1;
  S.forEach(function (s, i) {
    var b = document.createElement("button"); b.type = "button"; b.textContent = i + 1; b.setAttribute("aria-label", s.n);
    b.addEventListener("click", function () { pick(i); }); chips.appendChild(b);
  });
  hots.forEach(function (h, i) { h.addEventListener("click", function () { pick(i); }); });
  function pick(i) {
    cur = i; var s = S[i];
    [].forEach.call(chips.children, function (c, k) { c.setAttribute("aria-current", k === i ? "true" : "false"); });
    hots.forEach(function (h, k) { h.classList.toggle("on", k === i); });
    tag.textContent = s.tag; ttl.textContent = s.n; txt.textContent = s.txt;
    facts.textContent = s.when + ". " + s.cost + ".";
    mv.cameraTarget = s.target.split(" ").map(function (v) { return v + "m"; }).join(" ");
    mv.cameraOrbit = "30deg 55deg 6m";
  }
  function reset() {
    cur = -1; [].forEach.call(chips.children, function (c) { c.setAttribute("aria-current", "false"); }); hots.forEach(function (h) { h.classList.remove("on"); });
    tag.textContent = "Overview"; ttl.textContent = "Galle Fort"; txt.textContent = "A walled town on the sea. Tap a number to see each stop on the loop.";
    facts.textContent = "Open loop of about 2.7 km, about 3.5 h with stops.";
    mv.cameraTarget = "0m 0.8m 0m"; mv.cameraOrbit = "35deg 58deg auto";
  }
  root.querySelector(".gl-reset").addEventListener("click", reset);
  reset();
})();
