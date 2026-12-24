// Megazillo Radio 3D page: radio.glb (build_glb.py), assembled or exploded. Adapted from design/mockup/main.js.
// Parts, exploded offsets, part texts (French and English) and hardware counts come from the model
// (GROUPS in build_glb.py, written into the GLB): nothing to change here when the design changes.
// Only the interface texts below (TEXTS) are written here.
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";

// View axes in the scene frame: x to the right, y up, front towards +z. Keys are the values of ?view=.
const VIEWS = { iso: [0.9, 0.42, 1], front: [0, 0.02, 1], side: [1, 0.16, 0.05], back: [-0.75, 0.38, -1] };

const HIGHLIGHT = new THREE.Color(0x3a2c0c);
const DELAY = 0.3;       // share of the travel during which the nearest parts wait for the farthest ones
const FOV = 26;
const MARGIN = 0.92;     // share of the image taken by the object
const MM = 1000;         // model in metres, scene in millimetres
const HARDWARE = "hardware";
const SCREEN_MATERIAL = "led_screen";
const SCREEN_GLOW = 1.5;
const LANGUAGES = ["fr", "en"];
const STORAGE_KEY = "megazillo-radio-lang";

// --- languages

const TEXTS = {
  fr: {
    title: "Radio Megazillo",
    description: "Maquette 3D de la Radio Megazillo : un afficheur LED de 192 × 64 pixels dans un boîtier de poste des années 50-60.",
    lede: "Un afficheur LED dans un boîtier de vieux poste de radio, à imprimer en 3D.",
    lang: "Langue",
    scene: "Maquette 3D : glisser pour tourner, molette ou pincement pour zoomer",
    loading: "Chargement du modèle…",
    model: "Maquette",
    help: "Glisser pour tourner, molette pour zoomer. Survoler une pièce pour la nommer.",
    helpTouch: "Glisser pour tourner, pincer pour zoomer. Toucher une pièce pour la nommer.",
    controls: "Commandes de la maquette",
    explode: "Ouverture",
    assembled: "Assemblé",
    exploded: "Éclaté",
    slider: "Ouverture de l'éclaté, en pour cent",
    view: "Vue",
    viewIso: "Trois quarts",
    viewFront: "Face",
    viewSide: "Côté",
    viewBack: "Dos",
    screen: "Écran",
    screenOn: "Allumé",
    screenOff: "Éteint",
    acrylic: "Acrylique (option)",
    acrylicOn: "Avec",
    acrylicOff: "Sans",
    parts: "Pièces",
    webgl: "Cette page a besoin de WebGL, qui n'est pas disponible dans ce navigateur.",
    error: "Le modèle n'a pas pu être chargé.",
    mb: (n) => `${n.toFixed(1).replace(".", ",")} Mo`,
    hardwareName: "Visserie",
    hardwareDetail: ({ screws, inserts_m3: inserts }) =>
      `${list(Object.entries(screws).map(([k, n]) => `${n} ${k.replace("SHCS", "CHC").replace("FHCS", "FHC")}`), "et")} ; ${inserts} inserts laiton M3 à chaud.`,
    date: (d) => `Modèle du ${d.split("-").reverse().join("/")}.`,
  },
  en: {
    title: "Megazillo Radio",
    description: "3D model of the Megazillo Radio: a 192 × 64 pixel LED display in a 1950s-60s radio enclosure.",
    lede: "An LED display in an old radio enclosure, to be 3D printed.",
    lang: "Language",
    scene: "3D model: drag to rotate, scroll or pinch to zoom",
    loading: "Loading the model…",
    model: "Model",
    help: "Drag to rotate, scroll to zoom. Hover over a part to name it.",
    helpTouch: "Drag to rotate, pinch to zoom. Tap a part to name it.",
    controls: "Model controls",
    explode: "Explode",
    assembled: "Assembled",
    exploded: "Exploded",
    slider: "Explosion amount, in percent",
    view: "View",
    viewIso: "Three-quarter",
    viewFront: "Front",
    viewSide: "Side",
    viewBack: "Back",
    screen: "Screen",
    screenOn: "On",
    screenOff: "Off",
    acrylic: "Acrylic (optional)",
    acrylicOn: "With",
    acrylicOff: "Without",
    parts: "Parts",
    webgl: "This page needs WebGL, which is not available in this browser.",
    error: "The model could not be loaded.",
    mb: (n) => `${n.toFixed(1)} MB`,
    hardwareName: "Hardware",
    hardwareDetail: ({ screws, inserts_m3: inserts }) =>
      `${list(Object.entries(screws).map(([k, n]) => `${n} ${k}`), "and")} screws (SHCS: socket head cap, FHCS: flat head countersunk); ${inserts} M3 brass heat-set inserts.`,
    date: (d) => `Model dated ${d.replaceAll("-", "‑")}.`,   // non-breaking hyphens
  },
};

const FLAGS = {
  fr: '<svg viewBox="0 0 3 2"><path fill="#002654" d="M0 0h1v2H0z"/><path fill="#fff" d="M1 0h1v2H1z"/><path fill="#ce1126" d="M2 0h1v2H2z"/></svg>',
  en: '<svg viewBox="0 0 60 30" preserveAspectRatio="none"><clipPath id="uj"><path d="M30 15h30v15zv15H0zH0V0zV0h30z"/></clipPath><path fill="#012169" d="M0 0v30h60V0z"/><path stroke="#fff" stroke-width="6" d="M0 0l60 30m0-30L0 30"/><path stroke="#c8102e" stroke-width="4" clip-path="url(#uj)" d="M0 0l60 30m0-30L0 30"/><path stroke="#fff" stroke-width="10" d="M30 0v30M0 15h60"/><path stroke="#c8102e" stroke-width="6" d="M30 0v30M0 15h60"/></svg>',
};

function list(items, and) {
  return items.length < 2 ? items.join("") : `${items.slice(0, -1).join(", ")} ${and} ${items.at(-1)}`;
}

// ?lang=fr|en, else the last choice made in the picker, else French if the browser prefers it, else English.
function initialLanguage() {
  const asked = new URLSearchParams(location.search).get("lang");
  if (LANGUAGES.includes(asked)) return asked;
  try {
    const kept = localStorage.getItem(STORAGE_KEY);
    if (LANGUAGES.includes(kept)) return kept;
  } catch { /* storage unavailable */ }
  const preferred = navigator.languages?.length ? navigator.languages : [navigator.language || ""];
  return preferred.some((l) => l.toLowerCase().startsWith("fr")) ? "fr" : "en";
}

let lang = initialLanguage();
const t = (key) => TEXTS[lang][key];

const $ = (id) => document.getElementById(id);
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
const params = new URLSearchParams(location.search);
const zone = $("scene");
const canvas = $("view");
const waiting = $("waiting");
let waitingState = "loading";   // message shown until the model is there: loading, error, webgl

const clamp01 = (v) => Math.min(Math.max(v, 0), 1);
const smooth = (u) => u * u * (3 - 2 * u);

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: "high-performance" });
} catch {
  waitingState = "webgl";
  waiting.textContent = t("webgl");
  throw new Error("WebGL unavailable");
}
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.toneMapping = THREE.NeutralToneMapping;
renderer.toneMappingExposure = 0.85;

const scene = new THREE.Scene();
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.55;
scene.add(new THREE.HemisphereLight(0xffffff, 0x34362b, 0.9));
const keyLight = new THREE.DirectionalLight(0xffffff, 1.8);
keyLight.position.set(300, 420, 520);
const backLight = new THREE.DirectionalLight(0xffffff, 0.9);
backLight.position.set(-300, 160, -520);
scene.add(keyLight, backLight);

const camera = new THREE.PerspectiveCamera(FOV, 1, 10, 20000);
const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true;
controls.dampingFactor = 0.09;
controls.minDistance = 80;
controls.maxDistance = 6000;

let dirty = true;         // the image must be redrawn
let parts = [];
let targets = [];         // meshes the pointer can pick
let model = null;         // model data: groups, hardware, note, date, source
let groups = {};          // id -> [name, detail] in the page language, in list order
let explode = 0;          // from 0 (assembled) to 1 (exploded)
const shown = {};
let hardwareShown = true;
let screenMaterials = [];
let screenOn = params.get("screen") !== "off";

// --- animations

const tweens = new Map();
function animate(name, duration, step) {
  if (reducedMotion) {
    step(1);
    dirty = true;
    return;
  }
  tweens.set(name, { start: performance.now(), duration, step });
}

// --- framing

// Share of a part's travel for an explode amount k.
const progress = (p, k) => smooth(clamp01((k - p.delay) / (1 - p.delay)));

// Target and distance so that every part fits in the image, for a view axis and an explode amount.
function framing(axis, k) {
  const right = new THREE.Vector3().crossVectors(camera.up, axis);
  if (right.lengthSq() < 1e-6) right.set(1, 0, 0);
  right.normalize();
  const up = new THREE.Vector3().crossVectors(axis, right);
  const v = new THREE.Vector3();
  const points = parts.filter((p) => p.object.visible).flatMap((p) => {
    const f = progress(p, k);
    return p.corners.map((c) => {
      v.copy(p.offset).multiplyScalar(f).add(c);
      return [v.dot(right), v.dot(up), v.dot(axis)];
    });
  });
  if (!points.length) return { target: new THREE.Vector3(), distance: 1000 };
  const middle = (i) => {
    const values = points.map((q) => q[i]);
    return (Math.min(...values) + Math.max(...values)) / 2;
  };
  const [cx, cy, cz] = [middle(0), middle(1), middle(2)];
  const tv = Math.tan(THREE.MathUtils.degToRad(FOV) / 2) * MARGIN;
  const th = tv * camera.aspect;
  const back = Math.max(...points.map(([x, y, z]) => z + Math.max(Math.abs(x - cx) / th, Math.abs(y - cy) / tv)));
  const target = right.multiplyScalar(cx).addScaledVector(up, cy).addScaledVector(axis, cz);
  return { target, distance: back - cz };
}

// Follows a change of explode amount or of format without losing the chosen point of view and zoom.
function reframe(change) {
  const axis = camera.position.clone().sub(controls.target).normalize();
  const before = framing(axis, change.before);
  change.apply?.();
  const after = framing(axis, explode);
  const distance = camera.position.distanceTo(controls.target) * (after.distance / before.distance);
  controls.target.add(after.target.sub(before.target));
  camera.position.copy(controls.target).addScaledVector(axis, distance);
}

function setView(name, immediate) {
  const end = new THREE.Vector3(...VIEWS[name]).normalize();
  const axis = camera.position.clone().sub(controls.target);
  const d0 = axis.length();
  const start = axis.normalize();
  const t0 = controls.target.clone();
  const step = (u) => {
    const e = smooth(u);
    const { target, distance } = framing(end, explode);
    controls.target.lerpVectors(t0, target, e);
    const dir = start.clone().lerp(end, e).normalize();
    camera.position.copy(controls.target).addScaledVector(dir, THREE.MathUtils.lerp(d0, distance, e));
  };
  if (immediate) step(1);
  else animate("view", 700, step);
  for (const b of $("views").children) b.setAttribute("aria-pressed", String(b.dataset.view === name));
  dirty = true;
}

// --- explode

function setExplode(k) {
  const before = explode;
  explode = k;
  for (const p of parts) p.object.position.copy(p.base).add(p.offsetModel.clone().multiplyScalar(progress(p, k)));
  reframe({ before });
  $("explode").value = Math.round(k * 100);
  $("assembled").setAttribute("aria-pressed", String(k === 0));
  $("exploded").setAttribute("aria-pressed", String(k === 1));
  dirty = true;
}

function explodeTo(k, duration = 1400) {
  const from = explode;
  animate("explode", duration * Math.max(Math.abs(k - from), 0.25), (u) => setExplode(THREE.MathUtils.lerp(from, k, u)));
}

// --- parts

function applyVisibility() {
  const change = () => {
    for (const p of parts) p.object.visible = shown[p.group] !== false && (!p.hardware || hardwareShown);
  };
  if (parts.length) reframe({ before: explode, apply: change });
  else change();
  targets = parts.filter((p) => p.object.visible).flatMap((p) => p.meshes);
  dirty = true;
}

let hovered = null;       // group under the pointer or in the list
let pinned = null;        // group chosen by a tap or a click

function hardwareCard() {
  return model?.hardware ? [t("hardwareName"), t("hardwareDetail")(model.hardware)] : [t("hardwareName"), ""];
}

function showCard() {
  const g = hovered ?? pinned;
  const [name, detail] = g === HARDWARE ? hardwareCard() : (groups[g] ?? [t("model"), defaultCard()]);
  $("card-name").textContent = name;
  $("card-detail").textContent = detail;
  for (const l of $("parts").children) l.classList.toggle("marked", l.dataset.group === g);
  for (const p of parts) {
    const lit = g === HARDWARE ? p.hardware : p.group === g && !p.hardware;
    for (const m of p.materials) {
      if (m.name.startsWith(SCREEN_MATERIAL)) continue;
      m.emissive.copy(m.userData.emissive);
      if (lit) m.emissive.add(HIGHLIGHT);
    }
  }
  dirty = true;
}
const touch = matchMedia("(hover: none)").matches;
const defaultCard = () => t(touch ? "helpTouch" : "help");

function highlight(group) {
  if (group === hovered) return;
  hovered = group;
  showCard();
}

function row(group, onToggle) {
  const l = document.createElement("label");
  l.className = "part";
  l.dataset.group = group;
  const c = document.createElement("input");
  c.type = "checkbox";
  c.id = `part-${group}`;
  c.checked = true;
  c.addEventListener("change", () => onToggle(c.checked));
  const n = document.createElement("span");
  l.append(c, n);
  l.addEventListener("pointerenter", () => highlight(group));
  l.addEventListener("pointerleave", () => highlight(null));
  c.addEventListener("focus", () => highlight(group));
  c.addEventListener("blur", () => highlight(null));
  return l;
}

function buildList() {
  const list = $("parts");
  for (const g of Object.keys(groups)) {
    list.append(row(g, (v) => {
      if (g === ACRYLIC) return setAcrylic(v);
      shown[g] = v;
      applyVisibility();
    }));
  }
  if (!model.hardware) return translateModel();   // no screws in this model
  const l = row(HARDWARE, (v) => {
    hardwareShown = v;
    applyVisibility();
  });
  l.classList.add("hardware");
  list.append(l);
  translateModel();
}

// --- screen: the image of the lit surface (led_content in the Blender scene)

function applyScreen() {
  for (const m of screenMaterials) {
    m.emissiveIntensity = SCREEN_GLOW;
    m.visible = screenOn;          // the lit pixels are separate shapes: hidden when the screen is off
  }
  for (const b of $("screens").children) b.setAttribute("aria-pressed", String((b.dataset.screen === "on") === screenOn));
  dirty = true;
}

// --- optional acrylic sheet: the buttons and the checkbox of the list do the same thing

const ACRYLIC = "acrylic";

function setAcrylic(on) {
  shown[ACRYLIC] = on;
  $(`part-${ACRYLIC}`).checked = on;
  for (const b of $("acrylics").children) b.setAttribute("aria-pressed", String((b.dataset.acrylic === "on") === on));
  applyVisibility();
}
for (const b of $("acrylics").children) b.addEventListener("click", () => setAcrylic(b.dataset.acrylic === "on"));

// --- pointer

const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();
let pickPending = false;
let pressAt = null;

function setPointer(e) {
  const r = canvas.getBoundingClientRect();
  pointer.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
}

// The smoked acrylic covers the whole front: pick what lies behind it, the acrylic only when nothing else is hit.
function groupUnderPointer() {
  raycaster.setFromCamera(pointer, camera);
  const hits = raycaster.intersectObjects(targets, false);
  const hit = hits.find((h) => !h.object.material.transparent) ?? hits[0];
  return hit ? hit.object.userData.pickGroup : null;
}

canvas.addEventListener("pointermove", (e) => {
  if (e.pointerType === "mouse" && !e.buttons) {
    setPointer(e);
    pickPending = true;
  }
});
canvas.addEventListener("pointerleave", () => {
  pickPending = false;
  highlight(null);
});
canvas.addEventListener("pointerdown", (e) => {
  pressAt = [e.clientX, e.clientY];
});
canvas.addEventListener("pointerup", (e) => {
  if (!pressAt || Math.hypot(e.clientX - pressAt[0], e.clientY - pressAt[1]) > 6) return;
  setPointer(e);
  const g = groupUnderPointer();
  pinned = g === pinned ? null : g;
  showCard();
});

// --- loading

function prepare(gltf) {
  const root = gltf.scene;
  root.scale.setScalar(MM);
  scene.add(root);

  model = JSON.parse(root.userData.mockup ?? "{}");
  groups = Object.fromEntries((model.groups ?? []).map((g) => [g.id, g[lang] ?? g.fr]));

  root.traverse((o) => {
    const off = o.userData.mockup_offset;
    if (!off) return;
    // Blender: y towards the wall, z up; scene: y up, front towards +z
    const offset = new THREE.Vector3(off[0], off[2], -off[1]);
    const p = {
      object: o, name: o.name, group: o.userData.mockup_group, hardware: Boolean(o.userData.mockup_hardware),
      offset, offsetModel: offset.clone().divideScalar(MM), base: o.position.clone(), meshes: [], materials: [],
    };
    o.traverse((m) => {
      if (!m.isMesh) return;
      m.material = m.material.clone();
      if (m.material.name.startsWith(SCREEN_MATERIAL)) {
        if (m.material.emissiveMap) {
          m.material.emissiveMap.magFilter = THREE.NearestFilter;
          m.material.emissiveMap.minFilter = THREE.LinearFilter;
          m.material.emissiveMap.generateMipmaps = false;
          m.material.emissiveMap.needsUpdate = true;
        }
        m.material.toneMapped = false;
        screenMaterials.push(m.material);
      }
      if (m.material.transparent) m.material.depthWrite = false;
      m.material.userData.emissive = m.material.emissive.clone();
      m.userData.pickGroup = p.hardware ? HARDWARE : p.group;
      p.materials.push(m.material);
      p.meshes.push(m);
    });
    parts.push(p);
  });

  const farthest = Math.max(...parts.map((p) => p.offset.length()), 1);
  for (const p of parts) p.delay = DELAY * (1 - p.offset.length() / farthest);

  // Part corners for framing, in the scene frame, assembled.
  root.updateMatrixWorld(true);
  for (const p of parts) {
    const b = new THREE.Box3().setFromObject(p.object);
    p.corners = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => new THREE.Vector3(
      (i & 1 ? b.max : b.min).x, (i & 2 ? b.max : b.min).y, (i & 4 ? b.max : b.min).z,
    ));
  }
  camera.position.set(0, 0, 1);

  // Edges of the printed parts, to read the dark shapes.
  const light = new THREE.LineBasicMaterial({ color: 0xb4b79c, transparent: true, opacity: 0.3 });
  const dark = new THREE.LineBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.38 });
  for (const p of parts) {
    if (!p.object.userData.mockup_edges) continue;
    for (const m of p.meshes) {
      const c = m.material.color;
      m.add(new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 28), c.r + c.g + c.b < 0.2 ? light : dark));
    }
  }

  if (screenMaterials.length) {
    $("screen-block").hidden = false;
    applyScreen();
  }

  buildList();
  applyVisibility();
  if (groups[ACRYLIC]) {
    $("acrylic-block").hidden = false;
    setAcrylic(params.get("acrylic") !== "off");   // ?acrylic=off opens without the sheet
  }
  setView(params.has("view") && VIEWS[params.get("view")] ? params.get("view") : "iso", true);
  waiting.hidden = true;
  showCard();

  // ?explode=40 opens at 40 %; otherwise the radio starts assembled.
  if (params.has("explode")) setExplode(clamp01(Number(params.get("explode")) / 100));
  else setExplode(0);
}

// --- page language

function translateModel() {
  if (!model) return;
  groups = Object.fromEntries((model.groups ?? []).map((g) => [g.id, g[lang] ?? g.fr]));
  $("note").textContent = [model.note?.[lang], model.date && t("date")(model.date)].filter(Boolean).join(" ");
  for (const l of $("parts").children) {
    const g = l.dataset.group;
    l.querySelector("span").textContent = g === HARDWARE ? t("hardwareName") : groups[g]?.[0] ?? g;
  }
}

function setLanguage(l) {
  lang = LANGUAGES.includes(l) ? l : "fr";
  document.documentElement.lang = lang;
  document.title = t("title");
  const description = document.querySelector('meta[name="description"]');   // absent from the one-file page
  if (description) description.content = t("description");
  for (const e of document.querySelectorAll("[data-i18n]")) e.textContent = t(e.dataset.i18n);
  if (!waiting.hidden) waiting.textContent = t(waitingState);
  for (const e of document.querySelectorAll("[data-i18n-aria]")) e.setAttribute("aria-label", t(e.dataset.i18nAria));
  $("lang").value = lang;
  $("flag").innerHTML = FLAGS[lang];
  translateModel();
  if (parts.length) showCard();
  else $("card-detail").textContent = defaultCard();
}

$("lang").addEventListener("change", (e) => {
  try { localStorage.setItem(STORAGE_KEY, e.target.value); } catch { /* storage unavailable */ }
  setLanguage(e.target.value);
});
setLanguage(lang);

// --- loop: nothing is drawn while nothing changes

function loop(now) {
  requestAnimationFrame(loop);
  if (!parts.length) return;
  for (const [name, tw] of tweens) {
    const u = clamp01((now - tw.start) / tw.duration);
    tw.step(u);
    if (u === 1 && tweens.get(name) === tw) tweens.delete(name);
    dirty = true;
  }
  if (controls.update()) dirty = true;
  if (pickPending) {
    pickPending = false;
    highlight(groupUnderPointer());
  }
  if (dirty) {
    dirty = false;
    renderer.render(scene, camera);
  }
}

new ResizeObserver(() => {
  const w = zone.clientWidth;
  const h = zone.clientHeight;
  if (!w || !h) return;
  renderer.setSize(w, h, false);
  const apply = () => {
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  };
  if (parts.length) reframe({ before: explode, apply });
  else apply();
  dirty = true;
}).observe(zone);

$("assembled").addEventListener("click", () => explodeTo(0));
$("exploded").addEventListener("click", () => explodeTo(1));
$("explode").addEventListener("input", (e) => {
  tweens.delete("explode");
  setExplode(e.target.valueAsNumber / 100);
});
for (const b of $("views").children) b.addEventListener("click", () => setView(b.dataset.view));
for (const b of $("screens").children) {
  b.addEventListener("click", () => {
    screenOn = b.dataset.screen === "on";
    applyScreen();
  });
}

requestAnimationFrame(loop);

new GLTFLoader().load(
  "radio.glb",
  prepare,
  (e) => {
    // No percentage: GitHub Pages compresses the file, so the announced total is not the size received.
    waiting.textContent = `${t("loading")} ${t("mb")(e.loaded / 1e6)}`;
  },
  (error) => {
    console.error(error);
    waitingState = "error";
    waiting.textContent = t("error");
  },
);
