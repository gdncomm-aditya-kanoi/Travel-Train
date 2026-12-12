/* Sigiriya exploded view. Needs the global THREE (r160). Reads data-* from #sigiriya-3d. */
(function () {
  "use strict";
  var root = document.getElementById("sigiriya-3d");
  if (!root || typeof THREE === "undefined") return;
  var stage = root.querySelector(".sg-stage");
  var D = root.dataset;
  var IMG = D.img || "";

  var LAYERS = [
    { n: "Water Gardens", tag: "Flat ground at the start", img: "sigiriya-layer-water.webp",
      by: "VINUKR86", lic: "CC BY-SA 4.0", src: "File:Sigiriya_from_Water_Garden.jpg",
      txt: "Symmetrical pools, fountains and paths laid out before the rock. You walk through them from the ticket office to the foot of the rock." },
    { n: "Boulder Gardens", tag: "Foot of the rock", img: "sigiriya-layer-boulder.webp",
      by: "Cherubino", lic: "CC BY-SA 3.0", src: "File:Sigiriya_boulder_gardens_12.JPG",
      txt: "Huge boulders and shaded stone steps at the base. The climb really starts here, and it is the last shade for a while." },
    { n: "Mirror Wall and Frescoes", tag: "First rock face", img: "sigiriya-layer-mirror.webp",
      by: "Cherubino", lic: "CC BY-SA 3.0", src: "File:Sigiriya_mirror_wall_02.JPG",
      txt: "A walkway along the rock face leads to the painted ladies in a pocket of the rock. Beside it runs the polished Mirror Wall, covered in old visitors' writing." },
    { n: "Lion's Paws Terrace", tag: "About halfway", img: "sigiriya-lion-paws.jpg",
      by: "shankar s.", lic: "CC BY 2.0", src: "File:Sigiriya_'lion_paws'_(7567477194).jpg",
      txt: "The gateway where a giant lion once stood. Only the two paws and the start of the stairs are left. Rest here, the final stairs are steep." },
    { n: "Upper Rock and Stairs", tag: "The steep part", img: "sigiriya-layer-stairs.webp",
      by: "David Stanley", lic: "CC BY 2.0", src: "File:Sigiriya_Stairway_(43150408180).jpg",
      txt: "Narrow stairs and railings cut into the rock face. Slow and exposed, so take it steady and let people pass on the narrow parts." },
    { n: "Summit Palace", tag: "The top, from a 3D scan", img: "sigiriya-layer-summit.webp",
      by: "Shoka", lic: "CC BY-SA 3.0", src: "File:Sigiriya_summit_ruins1.jpg",
      txt: "Ruins of King Kashyapa's palace, with pools cut into the rock and wide views over the forest and plain. The model on this layer is a scan of the real summit." }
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

  LAYERS.forEach(function (L, i) {
    var b = document.createElement("button");
    b.type = "button"; b.textContent = String(i + 1); b.setAttribute("aria-label", L.n);
    b.addEventListener("click", function () { select(i); });
    chips.appendChild(b);
  });

  function select(i) {
    sel = i;
    var L = LAYERS[i], cs = chips.children, k;
    for (k = 0; k < cs.length; k++) cs[k].setAttribute("aria-current", String(k === i));
    for (k = 0; k < pins.length; k++) pins[k].classList.toggle("on", k === i);
    pic.src = IMG + L.img; pic.alt = L.n;
    credit.innerHTML = "";
    credit.appendChild(document.createTextNode("Photo: " + L.by + " · " + L.lic + " · "));
    var a = document.createElement("a");
    a.href = "https://commons.wikimedia.org/wiki/" + L.src; a.target = "_blank"; a.rel = "noopener";
    a.textContent = "Wikimedia Commons"; credit.appendChild(a);
    tag.textContent = (i + 1) + " of 6 · " + L.tag; title.textContent = L.n; txt.textContent = L.txt;
    highlight();
  }

  if (!renderer) { select(5); return; }

  /* ---------- scene ---------- */
  var scene = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(36, 1, 0.1, 200);
  var amb = new THREE.HemisphereLight(0xffffff, 0x8a8576, 0.95); scene.add(amb);
  var sun = new THREE.DirectionalLight(0xffffff, 1.0); sun.position.set(-7, 9, 6); scene.add(sun);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  stage.insertBefore(renderer.domElement, stage.firstChild);

  function nz(x, y, z, s) {
    return Math.sin(x * 1.7 + s) * Math.cos(z * 1.9 + y * 1.3 + s * 2) * 0.5 + Math.sin(x * 4.1 + z * 3.7 + s * 3) * 0.18;
  }
  function std(col, rough) { return new THREE.MeshStandardMaterial({ color: col, flatShading: true, roughness: rough || 0.95 }); }
  function rock(rTop, rBot, h, seed, rough, col) {
    var g = new THREE.CylinderGeometry(rTop, rBot, h, 28, 5), p = g.attributes.position, i;
    for (i = 0; i < p.count; i++) {
      var x = p.getX(i), y = p.getY(i), z = p.getZ(i);
      if (Math.abs(y) > h / 2 - 0.001 && x * x + z * z < 1e-4) continue;
      var k = 1 + nz(x, y, z, seed) * rough;
      p.setX(i, x * k); p.setZ(i, z * k);
      if (y < h / 2 - 0.001) p.setY(i, y + nz(z, x, y, seed + 1) * rough * 0.4);
    }
    g.computeVertexNormals();
    return new THREE.Mesh(g, std(col));
  }
  function box(w, h, d, col, x, y, z) { var m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), std(col, 0.9)); m.position.set(x, y, z); return m; }
  function tree(x, y, z, s) {
    var g = new THREE.Group();
    var t = new THREE.Mesh(new THREE.CylinderGeometry(0.04 * s, 0.06 * s, 0.3 * s, 5), std(0x6b5638)); t.position.y = 0.15 * s;
    var c = new THREE.Mesh(new THREE.ConeGeometry(0.28 * s, 0.6 * s, 7), std(0x6f9a64)); c.position.y = 0.55 * s;
    g.add(t, c); g.position.set(x, y, z); return g;
  }
  var C = { rock: 0xb9a78c, rock2: 0xa99478, sand: 0xe9dfc8, water: 0x86b3d1, grass: 0x8fb08a };
  var HEIGHTS = [0.25, 0.9, 1.6, 1.2, 1.3, 2.4], GAP = 1.7;
  var groups = [], rest = [], i;

  function water(w, d, x, z) { var m = box(w, 0.06, d, C.water, x, 0.14, z); m.material.emissive = new THREE.Color(0x0b2230); return m; }

  var g0 = new THREE.Group();
  g0.add(new THREE.Mesh(new THREE.CylinderGeometry(6, 6, 0.25, 48), std(C.grass)));
  g0.add(water(2.2, 1.2, -3.6, 3.2), water(2.2, 1.2, -3.6, -3.2), water(2.2, 1.2, 3.6, 3.2), water(2.2, 1.2, 3.6, -3.2), box(1.0, 0.05, 5.4, C.sand, 0, 0.14, 2.2));
  for (i = 0; i < 7; i++) g0.add(tree(Math.cos(i / 7 * 6.28) * 5.1, 0.12, Math.sin(i / 7 * 6.28) * 5.1, 0.9));
  g0.userData.r = 6; groups.push(g0);

  var g1 = new THREE.Group();
  g1.add(rock(3.0, 3.8, HEIGHTS[1], 1.3, 0.12, C.rock2));
  for (i = 0; i < 9; i++) {
    var a2 = i / 9 * 6.28 + 0.3, rr = 3.9 + ((i * 37) % 10) / 12;
    var bb = new THREE.Mesh(new THREE.DodecahedronGeometry(0.5 + ((i * 13) % 7) / 14, 0), std(C.rock, 1));
    bb.position.set(Math.cos(a2) * rr, -0.1, Math.sin(a2) * rr); bb.rotation.set(i, i * 2, i * 3); g1.add(bb);
  }
  g1.userData.r = 3.8; groups.push(g1);

  var g2 = new THREE.Group();
  g2.add(rock(2.6, 3.0, HEIGHTS[2], 2.1, 0.07, C.rock));
  var mw = new THREE.Mesh(new THREE.CylinderGeometry(2.88, 2.92, 0.7, 24, 1, true, 0.2, 1.9),
    new THREE.MeshStandardMaterial({ color: 0xf2ead6, roughness: 0.4, side: THREE.DoubleSide }));
  mw.position.y = -0.35; g2.add(mw);
  var fr = new THREE.Mesh(new THREE.CylinderGeometry(2.78, 2.8, 0.5, 16, 1, true, 3.1, 1.0),
    new THREE.MeshStandardMaterial({ color: 0xe2482b, emissive: 0x3a0f0a, side: THREE.DoubleSide }));
  fr.position.y = 0.45; g2.add(fr);
  g2.userData.r = 3.0; groups.push(g2);

  var g3 = new THREE.Group();
  g3.add(rock(2.3, 2.6, HEIGHTS[3], 3.7, 0.06, C.rock2));
  g3.add(box(2.2, 0.25, 1.5, C.rock, 0, -0.45, 2.2));
  [-0.55, 0.55].forEach(function (px) {
    g3.add(box(0.65, 0.4, 1.0, 0xd1a97c, px, -0.12, 2.35));
    for (var t = -1; t <= 1; t++) {
      var toe = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.35, 8), std(0xd1a97c));
      toe.rotation.x = Math.PI / 2; toe.position.set(px + t * 0.2, -0.14, 2.95); g3.add(toe);
    }
  });
  for (i = 0; i < 5; i++) g3.add(box(0.8, 0.12, 0.3, C.sand, 0, -0.52 + i * 0.12, 1.55 - i * 0.28));
  g3.userData.r = 2.9; groups.push(g3);

  var g4 = new THREE.Group();
  g4.add(rock(2.55, 2.3, HEIGHTS[4], 4.9, 0.08, C.rock));
  for (i = 0; i < 8; i++) {
    var s = box(0.55, 0.1, 0.25, C.sand, Math.cos(i * 0.6 + 0.5) * 2.28, -0.55 + i * 0.17, Math.sin(i * 0.6 + 0.5) * 2.28);
    s.rotation.y = -(i * 0.6 + 0.5); g4.add(s);
  }
  g4.userData.r = 2.6; groups.push(g4);

  var g5 = new THREE.Group(); g5.userData.r = 2.6; groups.push(g5);
  /* fallback summit until the scan loads */
  var fb = rock(2.6, 2.55, 0.3, 5.5, 0.05, C.rock2); g5.add(fb);

  var y = 0;
  for (i = 0; i < groups.length; i++) {
    if (i === 0) { rest.push(HEIGHTS[0] / 2); y = HEIGHTS[0]; }
    else { rest.push(y + HEIGHTS[i] / 2); y += HEIGHTS[i]; }
    scene.add(groups[i]);
  }

  /* ---------- the real scan, coloured by slope and height ---------- */
  function parseGLB(buf) {
    var dv = new DataView(buf), jl = dv.getUint32(12, true);
    var js = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl)));
    var bo = 20 + jl + 8, ia = js.accessors[0], pa = js.accessors[1];
    var iv = js.bufferViews[ia.bufferView], pv = js.bufferViews[pa.bufferView];
    var idx = ia.componentType === 5125 ? new Uint32Array(buf, bo + (iv.byteOffset || 0), ia.count) : new Uint16Array(buf, bo + (iv.byteOffset || 0), ia.count);
    var pos = new Float32Array(buf, bo + (pv.byteOffset || 0), pa.count * 3);
    return { idx: idx, pos: pos };
  }
  function colourScan(geo) {
    var n = geo.attributes.normal, p = geo.attributes.position, cnt = p.count, col = new Float32Array(cnt * 3);
    var minY = 1e9, maxY = -1e9, k;
    for (k = 0; k < cnt; k++) { var yy = p.getY(k); if (yy < minY) minY = yy; if (yy > maxY) maxY = yy; }
    var steep = new THREE.Color(0x8c7358), mid = new THREE.Color(0xb39a78), flat = new THREE.Color(0xe3d3ae),
        moss = new THREE.Color(0x8fae78), c = new THREE.Color();
    for (k = 0; k < cnt; k++) {
      var ny = n.getY(k), h = (p.getY(k) - minY) / (maxY - minY);
      var f = Math.min(1, Math.max(0, (ny - 0.35) / 0.55));
      c.copy(steep).lerp(mid, Math.min(1, f * 2));
      if (f > 0.5) c.lerp(h > 0.5 ? flat : moss, (f - 0.5) * 2);
      var jit = 1 + (nz(p.getX(k) * 9, p.getY(k) * 9, p.getZ(k) * 9, 1.7)) * 0.07;
      col[k * 3] = c.r * jit; col[k * 3 + 1] = c.g * jit; col[k * 3 + 2] = c.b * jit;
    }
    geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
  }
  if (D.glb && window.fetch) {
    fetch(D.glb).then(function (r) { return r.arrayBuffer(); }).then(function (buf) {
      var m = parseGLB(buf), geo = new THREE.BufferGeometry();
      geo.setAttribute("position", new THREE.BufferAttribute(m.pos, 3));
      geo.setIndex(new THREE.BufferAttribute(m.idx, 1));
      geo.computeVertexNormals(); colourScan(geo);
      var mesh = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 }));
      mesh.scale.setScalar(2.7);
      g5.remove(fb); g5.add(mesh); highlight();
    }).catch(function () {});
  }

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
    b.innerHTML = "<span><em>" + (k + 1) + "</em><i></i></span>";
    b.querySelector("i").textContent = L.n;
    b.addEventListener("click", function (e) { e.stopPropagation(); select(k); });
    stage.appendChild(b); pins.push(b);
  });

  /* ---------- controls ---------- */
  var az = 0.9, pol = 1.12, dist = 22, tAz = az, tPol = pol;
  var ex = 0, tEx = 0.75, night = false, drag = false, lx = 0, ly = 0, auto = true, visible = false;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce) { ex = tEx; }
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

  var v = new THREE.Vector3(), dayAmb = new THREE.Color(0xffffff), nightAmb = new THREE.Color(0x9bb0e0),
      daySun = new THREE.Color(0xfff0d6), nightSun = new THREE.Color(0x8fa8ff);
  function frame() {
    requestAnimationFrame(frame);
    if (!visible) return;
    var k = reduce ? 1 : 0.1, w = stage.clientWidth, h = stage.clientHeight, j;
    ex += (tEx - ex) * (reduce ? 1 : 0.06); az += (tAz - az) * k; pol += (tPol - pol) * k;
    if (auto && !reduce) tAz += 0.0016;
    for (j = 0; j < groups.length; j++) groups[j].position.y = rest[j] + j * GAP * ex;
    var total = rest[5] + 5 * GAP * ex + 1.2, tgt = total * 0.5, d = 17 + total * 1.05;
    dist += (d - dist) * k;
    camera.position.set(Math.sin(az) * Math.sin(pol) * dist, tgt + Math.cos(pol) * dist, Math.cos(az) * Math.sin(pol) * dist);
    camera.lookAt(0, tgt, 0);
    amb.color.lerp(night ? nightAmb : dayAmb, 0.08); sun.color.lerp(night ? nightSun : daySun, 0.08);
    amb.intensity += ((night ? 0.5 : 0.95) - amb.intensity) * 0.08;
    sun.intensity += ((night ? 0.5 : 1.05) - sun.intensity) * 0.08;
    renderer.render(scene, camera);
    var compact = ex < 0.3;
    for (j = 0; j < groups.length; j++) {
      v.set(0, groups[j].position.y, 0).project(camera);
      pins[j].style.left = ((v.x * 0.5 + 0.5) * w + (w < 520 ? 0 : 28)) + "px";
      pins[j].style.top = ((-v.y * 0.5 + 0.5) * h) + "px";
      pins[j].classList.toggle("compact", compact || w < 520);
    }
  }
  resize(); select(5); frame();
})();
