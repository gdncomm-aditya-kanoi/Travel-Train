/* Sigiriya exploded view. Needs the global THREE (r160). Reads data-* from #sigiriya-3d.
   The rock is built from code: one elongated granite monolith sliced into layers, with the
   Mirror Wall, the Lion's Paws and stairs, the iron stairway and the terraced summit palace. */
(function () {
  "use strict";
  var root = document.getElementById("sigiriya-3d");
  if (!root || typeof THREE === "undefined") return;
  var stage = root.querySelector(".sg-stage");
  var IMG = root.dataset.img || "";

  var LAYERS = [
    { n: "Water Gardens", tag: "Flat ground at the start", img: "sigiriya-layer-water.webp", az: 0.0, pol: 1.15,
      by: "VINUKR86", lic: "CC BY-SA 4.0", src: "File:Sigiriya_from_Water_Garden.jpg",
      txt: "Symmetrical pools, canals and brick-edged paths laid out before the rock. You walk through them from the ticket office to the foot of the rock." },
    { n: "Boulder Gardens", tag: "Foot of the rock", img: "sigiriya-layer-boulder.webp", az: 0.5, pol: 1.15,
      by: "Cherubino", lic: "CC BY-SA 3.0", src: "File:Sigiriya_boulder_gardens_12.JPG",
      txt: "Huge boulders and shaded stone steps at the base. The climb really starts here, and it is the last shade for a while." },
    { n: "Mirror Wall and Frescoes", tag: "First rock face", img: "sigiriya-layer-mirror.webp", az: -1.45, pol: 1.2,
      by: "Cherubino", lic: "CC BY-SA 3.0", src: "File:Sigiriya_mirror_wall_02.JPG",
      txt: "A walkway along the rock face leads to the painted ladies in a pocket of the rock. Beside it runs the polished Mirror Wall, covered in old visitors' writing." },
    { n: "Lion's Paws Terrace", tag: "About halfway", img: "sigiriya-lion-paws.jpg", az: 0.0, pol: 1.3,
      by: "shankar s.", lic: "CC BY 2.0", src: "File:Sigiriya_'lion_paws'_(7567477194).jpg",
      txt: "The gateway where a giant lion once stood: two stone paws and brick walls flanking the stairs. The lion's body is gone, but the paws are still there. Rest here, the final stairs are steep." },
    { n: "Upper Rock and Stairs", tag: "The steep part", img: "sigiriya-layer-stairs.webp", az: 0.35, pol: 1.25,
      by: "David Stanley", lic: "CC BY 2.0", src: "File:Sigiriya_Stairway_(43150408180).jpg",
      txt: "A sheer face with a zig-zag iron stairway fixed to it, then narrow stairs and railings cut into the rock. Slow and exposed, so take it steady and let people pass on the narrow parts." },
    { n: "Summit Palace", tag: "The top", img: "sigiriya-layer-summit.webp", az: 0.6, pol: 0.85,
      by: "Shoka", lic: "CC BY-SA 3.0", src: "File:Sigiriya_summit_ruins1.jpg",
      txt: "Terraces of King Kashyapa's palace, a pool cut into the rock, and wide views over the forest and plain. The garden terraces step down from the highest part of the palace." }
  ];

  var renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); }
  catch (e) { root.classList.add("no-gl"); renderer = null; }

  /* ---------- side panel ---------- */
  var chips = root.querySelector(".sg-chips"), pic = root.querySelector(".sg-pic img"),
      credit = root.querySelector(".sg-credit"), tag = root.querySelector(".sg-tag"),
      title = root.querySelector(".sg-title"), txt = root.querySelector(".sg-txt"),
      slider = root.querySelector(".sg-ex"), bSun = root.querySelector(".sg-sun"),
      bNight = root.querySelector(".sg-night");
  var sel = 5, pins = [];
  var onSelect = function () {};

  LAYERS.forEach(function (L, i) {
    var b = document.createElement("button");
    b.type = "button"; b.textContent = String(i + 1); b.setAttribute("aria-label", L.n);
    b.addEventListener("click", function () { select(i, true); });
    chips.appendChild(b);
  });

  function select(i, fly) {
    sel = i;
    var L = LAYERS[i], cs = chips.children, k;
    for (k = 0; k < cs.length; k++) cs[k].setAttribute("aria-current", String(k === i));
    for (k = 0; k < pins.length; k++) pins[k].classList.toggle("on", k === i);
    pic.src = IMG + L.img; pic.alt = L.n;
    credit.textContent = "Photo: " + L.by + " · " + L.lic + " · ";
    var a = document.createElement("a");
    a.href = "https://commons.wikimedia.org/wiki/" + L.src; a.target = "_blank"; a.rel = "noopener";
    a.textContent = "Wikimedia Commons"; credit.appendChild(a);
    tag.textContent = (i + 1) + " of 6 · " + L.tag; title.textContent = L.n; txt.textContent = L.txt;
    onSelect(i, fly);
  }

  if (!renderer) { select(5); return; }

  /* ---------- scene ---------- */
  var scene = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(36, 1, 0.1, 200);
  var amb = new THREE.HemisphereLight(0xffffff, 0x8a8576, 0.95); scene.add(amb);
  var sun = new THREE.DirectionalLight(0xffffff, 1.0); sun.position.set(-7, 10, 7); scene.add(sun);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  stage.insertBefore(renderer.domElement, stage.firstChild);

  function sm(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
  function nz(x, y, z, s) {
    return Math.sin(x * 1.7 + s) * Math.cos(z * 1.9 + y * 1.3 + s * 2) * 0.5 + Math.sin(x * 4.1 + z * 3.7 + s * 3) * 0.18;
  }
  function std(col, rough) { return new THREE.MeshStandardMaterial({ color: col, flatShading: true, roughness: rough || 0.92 }); }
  function box(w, h, d, col, x, y, z) { var m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), std(col, 0.9)); m.position.set(x, y, z); return m; }
  function ball(r, col, x, y, z, sy) { var m = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 0), std(col, 1)); m.position.set(x, y, z); m.scale.y = sy || 1; return m; }
  function beam(p, q, w, h, col) {
    var d = new THREE.Vector3().subVectors(q, p), len = d.length();
    var m = new THREE.Mesh(new THREE.BoxGeometry(w, h, len), std(col, 0.6));
    m.position.copy(p).add(q).multiplyScalar(0.5);
    m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), d.normalize());
    return m;
  }

  /* ---------- the monolith ---------- */
  var RX = 2.1, RZ = 3.1, H = 8.6, Y0 = 0.25, N = 72, ROWS = 7;
  function prof(t) {
    var b = t < 0.2 ? 1.2 - 0.2 * sm(t / 0.2) : 1.0 + 0.09 * Math.sin((t - 0.2) / 0.8 * Math.PI * 0.8);
    if (t > 0.94) b *= 1 - 0.1 * sm((t - 0.94) / 0.06);
    return b;
  }
  function rad(t, th) {
    var n = nz(Math.cos(th) * 1.3, t * 3, Math.sin(th) * 1.3, 3.1) * 0.06 + Math.sin(th * 5 + 1.3) * 0.025 + nz(th * 3, t * 9, 0, 7.7) * 0.015;
    return prof(t) * (1 + n);
  }
  function P(t, th, k) { var r = rad(t, th) * (k || 1); return new THREE.Vector3(Math.cos(th) * RX * r, Y0 + H * t, Math.sin(th) * RZ * r); }

  var cDark = new THREE.Color(0x40382f), cTan = new THREE.Color(0x8d7b66), cRust = new THREE.Color(0xb06a3e),
      cMoss = new THREE.Color(0x6f8f5c), cTmp = new THREE.Color();
  function rockColour(t, th) {
    var s = nz(th * 6.5, t * 0.8, 1.0, 4.2) + Math.sin(th * 11 + t * 2) * 0.25, s2 = nz(th * 2.2, t * 2.5, 0, 9.1);
    cTmp.copy(cTan);
    if (t < 0.55) cTmp.lerp(cRust, sm((s2 + 0.3) * 1.5) * (1.1 - t) * 1.0);
    cTmp.lerp(cDark, sm((s - 0.05) * 2.2) * 0.75);
    if (t > 0.93) cTmp.lerp(cMoss, sm((t - 0.93) / 0.07) * 0.9);
    if (t < 0.04) cTmp.lerp(cMoss, 0.35);
    return cTmp;
  }
  function slab(t0, t1) {
    var pos = [], col = [], idx = [], i, j;
    for (j = 0; j <= ROWS; j++) {
      var t = t0 + (t1 - t0) * j / ROWS;
      for (i = 0; i < N; i++) {
        var th = i / N * Math.PI * 2, p = P(t, th), c = rockColour(t, th);
        pos.push(p.x, p.y, p.z); col.push(c.r, c.g, c.b);
      }
    }
    for (j = 0; j < ROWS; j++) for (i = 0; i < N; i++) {
      var a = j * N + i, b = j * N + (i + 1) % N, c2 = (j + 1) * N + i, d = (j + 1) * N + (i + 1) % N;
      idx.push(a, c2, b, b, c2, d);
    }
    var g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
    g.setIndex(idx); g.computeVertexNormals();
    var wall = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 }));
    /* flat cut faces, pale like a section drawing */
    function cap(t, up, colr) {
      var ps = [], ix = [], k, y = Y0 + H * t;
      for (k = 0; k < N; k++) { var th2 = k / N * Math.PI * 2, q = P(t, th2); ps.push(q.x, y, q.z); }
      ps.push(0, y, 0);
      for (k = 0; k < N; k++) { if (up) ix.push(N, (k + 1) % N, k); else ix.push(N, k, (k + 1) % N); }
      var cg = new THREE.BufferGeometry();
      cg.setAttribute("position", new THREE.Float32BufferAttribute(ps, 3)); cg.setIndex(ix); cg.computeVertexNormals();
      return new THREE.Mesh(cg, new THREE.MeshStandardMaterial({ color: colr, roughness: 0.9 }));
    }
    var grp = new THREE.Group();
    grp.add(wall, cap(t0, false, 0xd9cdb3), cap(t1, true, t1 > 0.99 ? 0x8fb07a : 0xd9cdb3));
    return grp;
  }
  /* a curved strip that hugs the rock face (Mirror Wall, fresco pocket) */
  function strip(t0, t1, th0, th1, k, colr, emis) {
    var pos = [], idx = [], i, j, nn = 24;
    for (j = 0; j <= 1; j++) for (i = 0; i <= nn; i++) {
      var th = th0 + (th1 - th0) * i / nn, p = P(j ? t1 : t0, th, k); pos.push(p.x, p.y, p.z);
    }
    for (i = 0; i < nn; i++) { var a = i, b = i + 1, c = nn + 1 + i, d = nn + 2 + i; idx.push(a, b, c, b, d, c); }
    var g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
    return new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: colr, emissive: emis || 0x000000, roughness: 0.45, side: THREE.DoubleSide }));
  }

  var C = { sage: 0x8fb08a, water: 0x86b3d1, brick: 0xa65a3c, sand: 0xe4d8bd, lawn: 0x86ad6f, stone: 0xc7a47a, steel: 0x2f3540, leaf: 0x5f8f55 };
  function water(w, d, x, z) { var m = box(w, 0.07, d, C.water, x, Y0 + 0.02, z); m.material.emissive = new THREE.Color(0x0b2230); return m; }
  var groups = [], i;

  /* 1 water gardens */
  var g0 = new THREE.Group();
  var disc = new THREE.Mesh(new THREE.CylinderGeometry(6.5, 6.5, Y0, 56), std(C.sage)); disc.position.y = Y0 / 2; g0.add(disc);
  [[-2.5, 5.0], [2.5, 5.0], [-2.5, -5.0], [2.5, -5.0]].forEach(function (p) { g0.add(box(2.2, 0.06, 1.0, C.brick, p[0], Y0 + 0.01, p[1]), water(2.0, 0.8, p[0], p[1])); });
  [-4.9, 4.9].forEach(function (x) { g0.add(box(0.8, 0.06, 5.4, C.brick, x, Y0 + 0.01, 0), water(0.6, 5.2, x, 0)); });
  g0.add(box(1.0, 0.06, 2.4, C.sand, 0, Y0 + 0.02, 5.2));
  for (i = 0; i < 12; i++) { var ta = i / 12 * 6.283 + 0.3; g0.add(ball(0.32 + (i % 3) * 0.08, C.leaf, Math.cos(ta) * 6.05, Y0 + 0.28, Math.sin(ta) * 6.05, 1.2)); }
  groups.push(g0);

  /* 2 boulder gardens and the rock base */
  var g1 = slab(0, 0.18);
  for (i = 0; i < 11; i++) {
    var ba = i / 11 * 6.283 + 0.25, bp = P(0.0, ba, 1.12 + (i % 3) * 0.06);
    var bo = new THREE.Mesh(new THREE.DodecahedronGeometry(0.42 + (i % 4) * 0.1, 0), std(0xa79683, 1));
    bo.position.set(bp.x, Y0 + 0.25, bp.z); bo.rotation.set(i, i * 2, i * 3); g1.add(bo);
  }
  for (i = 0; i < 5; i++) { var sp = P(0.0, Math.PI / 2, 1.0); g1.add(box(1.0, 0.1, 0.3, C.sand, 0, Y0 + 0.05 + i * 0.1, sp.z + 0.5 - i * 0.22)); }
  groups.push(g1);

  /* 3 Mirror Wall and the fresco pocket, on the west face */
  var g2 = slab(0.18, 0.42);
  g2.add(strip(0.24, 0.31, Math.PI - 0.8, Math.PI + 0.8, 1.012, 0xf1e9d3));
  g2.add(strip(0.34, 0.4, Math.PI - 0.32, Math.PI + 0.32, 1.012, 0xd8583a, 0x4a1308));
  g2.add(strip(0.315, 0.325, Math.PI - 0.8, Math.PI + 0.8, 1.02, C.steel));
  groups.push(g2);

  /* 4 Lion's Paws, brick towers and the stairs, on the north face */
  var g3 = slab(0.42, 0.62);
  function paw(flip) {
    var g = new THREE.Group(), mt = std(C.stone, 0.95), k;
    var palm = new THREE.Mesh(new THREE.SphereGeometry(0.5, 16, 12), mt); palm.scale.set(1, 0.5, 1.3); palm.position.set(0, 0.25, 0); g.add(palm);
    var heel = new THREE.Mesh(new THREE.SphereGeometry(0.34, 12, 10), mt); heel.scale.set(1.2, 0.7, 1); heel.position.set(0, 0.2, -0.45); g.add(heel);
    for (k = -1.5; k <= 1.5; k++) {
      var toe = new THREE.Mesh(new THREE.SphereGeometry(0.19, 12, 10), mt); toe.scale.set(0.95, 0.75, 1.5); toe.position.set(k * 0.27, 0.17, 0.78); g.add(toe);
      var claw = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.16, 6), std(0x7a6a50)); claw.rotation.x = Math.PI / 2; claw.position.set(k * 0.27, 0.12, 1.08); g.add(claw);
    }
    g.add(ball(0.28, 0x7f9a62, 0, 0.5, 0.0, 0.4));
    g.scale.setScalar(1.45); if (flip) g.rotation.y = 0.06; return g;
  }
  var fp = P(0.42, Math.PI / 2, 1.0), tz = fp.z + 0.5, ty = Y0 + H * 0.42;
  g3.add(box(3.6, 0.28, 2.4, C.brick, 0, ty + 0.14, tz + 0.4));
  var pl = paw(false); pl.position.set(-1.15, ty + 0.28, tz + 0.5); g3.add(pl);
  var pr = paw(true); pr.position.set(1.15, ty + 0.28, tz + 0.5); g3.add(pr);
  [-0.85, 0.85].forEach(function (x) {
    var tw = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.46, 1.7, 4), std(C.brick, 0.95));
    tw.rotation.y = Math.PI / 4; tw.position.set(x, ty + 1.0, tz - 0.25); g3.add(tw);
  });
  for (i = 0; i < 9; i++) g3.add(box(0.8, 0.1, 0.32, C.sand, 0, ty + 0.34 + i * 0.13, tz - 0.05 - i * 0.2));
  groups.push(g3);

  /* 5 sheer upper rock with the iron zig-zag stairway */
  var g4 = slab(0.62, 0.84);
  var zig = [[0.64, 1.15], [0.69, 1.75], [0.73, 1.2], [0.78, 1.8], [0.83, 1.3]], zp = [];
  zig.forEach(function (z) { zp.push(P(z[0], z[1], 1.03)); });
  for (i = 0; i < zp.length - 1; i++) {
    g4.add(beam(zp[i], zp[i + 1], 0.3, 0.05, C.steel));
    g4.add(beam(zp[i].clone().add(new THREE.Vector3(0, 0.22, 0)), zp[i + 1].clone().add(new THREE.Vector3(0, 0.22, 0)), 0.04, 0.04, C.steel));
  }
  groups.push(g4);

  /* 6 summit palace: terraces, pool and the trees on the rim */
  var g5 = slab(0.84, 1.0), topY = Y0 + H;
  for (i = 0; i < 5; i++) {
    var zc = 1.9 - i * 0.95, hh = 0.42 - i * 0.07, hw = 1.05 - (i === 0 ? 0.15 : 0);
    g5.add(box(hw * 2, hh, 0.82, C.brick, 0.1, topY + hh / 2, zc));
    g5.add(box(hw * 2 - 0.16, 0.03, 0.66, C.lawn, 0.1, topY + hh + 0.015, zc));
  }
  g5.add(box(0.34, 0.04, 4.6, C.sand, 0.1, topY + 0.46, -0.1));
  g5.add(box(0.5, 0.3, 0.4, C.sand, -0.5, topY + 0.6, 1.9), box(0.4, 0.2, 0.4, C.sand, 0.7, topY + 0.55, 2.0));
  g5.add(water(0.9, 1.5, -1.65, 0.1));
  g5.children[g5.children.length - 1].position.y = topY + 0.02;
  for (i = 0; i < 12; i++) {
    var th3 = i / 12 * 6.283 + 0.2, tp = P(1.0, th3, 0.9);
    g5.add(ball(0.2 + (i % 3) * 0.07, C.leaf, tp.x, topY + 0.22, tp.z, 1.1));
  }
  groups.push(g5);

  var ySpan = [[0, 0.0], [0, 0.18], [0.18, 0.42], [0.42, 0.62], [0.62, 0.84], [0.84, 1.0]];
  var centre = ySpan.map(function (s, k) { return k === 0 ? Y0 / 2 : Y0 + H * (s[0] + s[1]) / 2; });
  groups.forEach(function (g) { scene.add(g); });

  function highlight() {
    groups.forEach(function (g, k) {
      g.traverse(function (o) {
        if (!o.material || !o.material.emissive) return;
        if (o.userData.e0 === undefined) o.userData.e0 = o.material.emissive.getHex();
        o.material.emissive.setHex(k === sel ? 0x3a2410 : o.userData.e0);
      });
    });
  }

  /* ---------- pins ---------- */
  LAYERS.forEach(function (L, k) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "sg-pin";
    var s = document.createElement("span"), em = document.createElement("em"), it = document.createElement("i");
    em.textContent = String(k + 1); it.textContent = L.n; s.appendChild(em); s.appendChild(it); b.appendChild(s);
    b.addEventListener("click", function (e) { e.stopPropagation(); select(k, true); });
    stage.appendChild(b); pins.push(b);
  });

  /* ---------- controls ---------- */
  var az = 0.5, pol = 1.15, dist = 24, tAz = az, tPol = pol;
  var ex = 0, tEx = 0.75, night = false, drag = false, lx = 0, ly = 0, auto = true, visible = false;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce) ex = tEx;
  onSelect = function (k, fly) {
    highlight();
    if (!fly) return;
    auto = false;
    var a = LAYERS[k].az; tAz = a + Math.PI * 2 * Math.round((tAz - a) / (Math.PI * 2)); tPol = LAYERS[k].pol;
  };
  slider.addEventListener("input", function () { tEx = slider.value / 100; });
  function light(n) {
    night = n; root.classList.toggle("night", n);
    bSun.setAttribute("aria-pressed", String(!n)); bNight.setAttribute("aria-pressed", String(n));
  }
  bSun.onclick = function () { light(false); }; bNight.onclick = function () { light(true); };
  var el = renderer.domElement;
  el.addEventListener("pointerdown", function (e) { drag = true; auto = false; lx = e.clientX; ly = e.clientY; try { el.setPointerCapture(e.pointerId); } catch (_) {} });
  el.addEventListener("pointermove", function (e) {
    if (!drag) return;
    tAz -= (e.clientX - lx) * 0.008;
    if (e.pointerType === "mouse") tPol = Math.max(0.4, Math.min(1.5, tPol - (e.clientY - ly) * 0.006));
    lx = e.clientX; ly = e.clientY;
  });
  el.addEventListener("pointerup", function () { drag = false; });
  el.addEventListener("pointercancel", function () { drag = false; });

  function resize() {
    var w = stage.clientWidth, h = stage.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  if (window.ResizeObserver) new ResizeObserver(resize).observe(stage); else window.addEventListener("resize", resize);
  if (window.IntersectionObserver) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }, { threshold: 0.05 }).observe(stage); else visible = true;

  var GAP = 2.1, v = new THREE.Vector3(), dayAmb = new THREE.Color(0xffffff), nightAmb = new THREE.Color(0x9bb0e0),
      daySun = new THREE.Color(0xfff0d6), nightSun = new THREE.Color(0x8fa8ff);
  function frame() {
    requestAnimationFrame(frame);
    if (!visible) return;
    var k = reduce ? 1 : 0.1, w = stage.clientWidth, h = stage.clientHeight, j;
    ex += (tEx - ex) * (reduce ? 1 : 0.06); az += (tAz - az) * k; pol += (tPol - pol) * k;
    if (auto && !reduce) tAz += 0.0016;
    for (j = 0; j < groups.length; j++) groups[j].position.y = j * GAP * ex;
    var total = Y0 + H + 5 * GAP * ex, tgt = total * 0.46, d = 19 + total * 0.95;
    dist += (d - dist) * k;
    camera.position.set(Math.sin(az) * Math.sin(pol) * dist, tgt + Math.cos(pol) * dist, Math.cos(az) * Math.sin(pol) * dist);
    camera.lookAt(0, tgt, 0);
    amb.color.lerp(night ? nightAmb : dayAmb, 0.08); sun.color.lerp(night ? nightSun : daySun, 0.08);
    amb.intensity += ((night ? 0.5 : 0.95) - amb.intensity) * 0.08;
    sun.intensity += ((night ? 0.5 : 1.05) - sun.intensity) * 0.08;
    renderer.render(scene, camera);
    var compact = ex < 0.3 || w < 520;
    for (j = 0; j < groups.length; j++) {
      v.set(0, centre[j] + groups[j].position.y, 0).project(camera);
      pins[j].style.left = ((v.x * 0.5 + 0.5) * w + (w < 520 ? 0 : 30)) + "px";
      pins[j].style.top = ((-v.y * 0.5 + 0.5) * h) + "px";
      pins[j].classList.toggle("compact", compact);
    }
  }
  resize(); select(5, false); frame();
})();
