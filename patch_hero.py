# -*- coding: utf-8 -*-
from pathlib import Path

p = Path("build_3d.py")
t = p.read_text(encoding="utf-8")
t = t.replace(".hero-stats>motion{", ".hero-stats>div{")
t = t.replace(".hero-stats>motion:nth-child(3)", ".hero-stats>div:nth-child(3)")

d = "div"
HERO_HTML = f"""
<section id="hero">
<div class="hero-fx">
<div class="hero-aurora"></{d}>
<div class="hero-scan"></{d}>
<div class="hero-glow-orb o1"></{d}>
<div class="hero-glow-orb o2"></{d}>
<div class="hero-glow-orb o3"></{d}>
<div class="hero-grid-lines"></{d}>
<div class="hero-particles" id="heroParticles"></{d}>
</{d}>
<div class="hero-grid">
<div class="hero-copy">
<p class="hero-tag">Founder @ PropToken · Turing AI</p>
<h1 class="hero-title">Where <span class="grad"><span class="word">Intelligence</span></span><br><span class="word">Meets</span> <span class="word grad">Finance.</span></h1>
<p class="hero-sub">I engineer the future with AI, blockchain, and relentless product vision — not predictions.</p>
<div class="hero-btns">
<a href="#projects" class="btn btn-gold">Explore Work →</a>
<a href="Sohail_Nasir_Resume.pdf" class="btn btn-ghost" download>↓ Download CV</a>
</{d}>
<div class="hero-stats">
<{d}><strong data-count="10" data-suffix="+">0</strong><span>Certifications</span></{d}>
<{d}><strong data-count="5" data-suffix="+">0</strong><span>Projects</span></{d}>
<{d}><strong data-count="6">0</strong><span>Experiences</span></{d}>
</{d}>
</{d}>
<div class="hero-3d" id="heroStage">
<div class="orbit-ring r1"></{d}>
<div class="orbit-ring r2"></{d}>
<div class="orbit-ring r3"></{d}>
<div class="float-orb"><em>5+</em>Projects</{d}>
<div class="float-orb"><em>AI</em>PropToken</{d}>
<div class="float-orb"><em>★</em>Dean's List</{d}>
<div class="float-orb"><em>📊</em>Analytics</{d}>
<div class="avatar-wrap" id="avatarWrap">
<div class="avatar-pulse"></{d}>
<div class="avatar-pulse"></{d}>
<div class="avatar-ring">
<img src="images/profile.png" alt="Sohail Nasir" width="280" height="280" loading="eager">
</{d}>
</{d}>
</{d}>
</{d}>
<p class="scroll-hint">SCROLL TO EXPLORE ↓</p>
<div class="hero-ticker"><div class="hero-ticker-track" id="heroTicker"></{d}></{d}>
</section>
"""

start = t.index('<section id="hero">')
end = t.index('<section id="about"')
t = t[:start] + HERO_HTML + "\n" + t[end:]

SCENE_START = 'SCENE_JS = r"""'
SCENE_END = '"""\n\nUI_JS'
i0 = t.index(SCENE_START) + len(SCENE_START)
i1 = t.index(SCENE_END, i0)

NEW_SCENE = r"""
import * as THREE from 'three';

const canvas = document.getElementById('canvas3d');
const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0x030308, 0.028);

const camera = new THREE.PerspectiveCamera(65, innerWidth / innerHeight, 0.1, 250);
camera.position.set(0, 0, 14);

const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setSize(innerWidth, innerHeight);
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setClearColor(0x030308, 1);

scene.add(new THREE.AmbientLight(0xfff5cc, 0.4));
const pl1 = new THREE.PointLight(0xfacc15, 3.5, 100);
pl1.position.set(10, 8, 12);
scene.add(pl1);
const pl2 = new THREE.PointLight(0xf59e0b, 2.5, 80);
pl2.position.set(-12, -6, 10);
scene.add(pl2);
const pl3 = new THREE.PointLight(0xfde047, 1.8, 60);
pl3.position.set(0, 10, 5);
scene.add(pl3);

function makeParticles(count, spread, size, color) {
  const geo = new THREE.BufferGeometry();
  const pos = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    pos[i * 3] = (Math.random() - 0.5) * spread;
    pos[i * 3 + 1] = (Math.random() - 0.5) * spread;
    pos[i * 3 + 2] = (Math.random() - 0.5) * spread;
  }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({
    color, size, transparent: true, opacity: 0.85,
    blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true
  });
  return new THREE.Points(geo, mat);
}

const pts1 = makeParticles(9000, 70, 0.07, 0xfacc15);
const pts2 = makeParticles(4000, 45, 0.04, 0xf59e0b);
scene.add(pts1, pts2);

const shapes = [];
const wire = (geo, color, op) => new THREE.Mesh(geo, new THREE.MeshBasicMaterial({
  color, wireframe: true, transparent: true, opacity: op || 0.55
}));

const addShape = (mesh, x, y, z) => {
  mesh.position.set(x, y, z);
  scene.add(mesh);
  shapes.push({ mesh, bx: x, by: y, bz: z, phase: Math.random() * 6 });
};

addShape(wire(new THREE.TorusKnotGeometry(1.3, 0.32, 128, 20), 0xfacc15), -6, 2, -5);
addShape(wire(new THREE.IcosahedronGeometry(1.6, 1), 0xf59e0b, 0.5), 7, -2, -6);
addShape(wire(new THREE.OctahedronGeometry(1.4, 0), 0xfde047), 5, 4, -7);
addShape(wire(new THREE.TorusGeometry(1.8, 0.4, 48, 80), 0xfbbf24, 0.45), -8, -4, -4);
addShape(wire(new THREE.DodecahedronGeometry(1.1, 0), 0xfacc15, 0.35), 9, 3, -8);
addShape(wire(new THREE.TetrahedronGeometry(1.5, 0), 0xf59e0b, 0.4), -4, -6, -5);

const grid = new THREE.GridHelper(50, 50, 0xfacc15, 0x1a1a24);
grid.position.y = -10;
grid.material.opacity = 0.15;
grid.material.transparent = true;
scene.add(grid);

let mx = 0, my = 0, targetMx = 0, targetMy = 0;
document.addEventListener('mousemove', e => {
  targetMx = (e.clientX / innerWidth - 0.5) * 2;
  targetMy = (e.clientY / innerHeight - 0.5) * 2;
});

const clock = new THREE.Clock();
function animate() {
  requestAnimationFrame(animate);
  const t = clock.getElapsedTime();
  mx += (targetMx - mx) * 0.06;
  my += (targetMy - my) * 0.06;

  [pts1, pts2].forEach((pts, pi) => {
    pts.rotation.y = t * (0.05 + pi * 0.02);
    pts.rotation.x = Math.sin(t * 0.15) * 0.08;
    const arr = pts.geometry.attributes.position.array;
    for (let i = 0; i < arr.length; i += 3) {
      arr[i + 1] += Math.sin(t + i * 0.01) * 0.008;
    }
    pts.geometry.attributes.position.needsUpdate = true;
  });

  shapes.forEach((s, i) => {
    const m = s.mesh;
    m.rotation.x = t * (0.2 + i * 0.05);
    m.rotation.y = t * (0.25 + i * 0.04);
    m.rotation.z = t * (0.1 + i * 0.02);
    m.position.x = s.bx + Math.sin(t * 0.7 + s.phase) * 0.8 + mx * 0.5;
    m.position.y = s.by + Math.cos(t * 0.5 + s.phase) * 0.6 - my * 0.4;
    m.position.z = s.bz + Math.sin(t * 0.3 + i) * 0.5;
    m.material.opacity = 0.45 + Math.sin(t + i) * 0.2;
  });

  pl1.position.x = 10 + mx * 3;
  pl1.position.y = 8 - my * 2;
  pl2.intensity = 2 + Math.sin(t * 2) * 0.8;

  camera.position.x += (mx * 3.5 - camera.position.x) * 0.05;
  camera.position.y += (-my * 2.2 - camera.position.y) * 0.05;
  camera.lookAt(mx * 0.5, -my * 0.3, 0);

  const scrollP = Math.min(1, scrollY / (innerHeight * 0.9));
  camera.position.z = 14 - scrollP * 4;
  pts1.material.opacity = 0.7 - scrollP * 0.2;

  renderer.render(scene, camera);
}
animate();

addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});
"""

t = t[:i0] + NEW_SCENE + t[i1:]

HERO_JS_BLOCK = r'''
HERO_JS = r"""
(function(){
  const particles = document.getElementById('heroParticles');
  if (particles) {
    for (let i = 0; i < 40; i++) {
      const el = document.createElement('span');
      el.className = 'hero-particle';
      el.style.left = Math.random() * 100 + '%';
      el.style.animationDuration = (4 + Math.random() * 8) + 's';
      el.style.animationDelay = Math.random() * 5 + 's';
      el.style.width = el.style.height = (2 + Math.random() * 4) + 'px';
      particles.appendChild(el);
    }
  }
  const ticker = document.getElementById('heroTicker');
  if (ticker) {
    const words = ['FinTech','AI','Blockchain','PropToken','Turing','Build','Innovate','FAST-NUCES','Data','Web3','Solidity','React'];
    ticker.innerHTML = words.concat(words).map(w => '<span>' + w + '</span>').join('');
  }
  const stage = document.getElementById('heroStage');
  const avatar = document.getElementById('avatarWrap');
  if (stage && avatar) {
    document.addEventListener('mousemove', e => {
      const r = stage.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      avatar.style.transform = 'rotateY(' + (x * 18) + 'deg) rotateX(' + (-y * 14) + 'deg) translateZ(20px)';
    });
    stage.addEventListener('mouseleave', () => { avatar.style.transform = ''; });
  }
  document.querySelectorAll('.float-orb').forEach(orb => {
    orb.addEventListener('mouseenter', () => {
      orb.style.transform = 'scale(1.15)';
      orb.style.borderColor = 'rgba(250,204,21,.8)';
      orb.style.boxShadow = '0 0 40px rgba(250,204,21,.5)';
    });
    orb.addEventListener('mouseleave', () => {
      orb.style.transform = '';
      orb.style.borderColor = '';
      orb.style.boxShadow = '';
    });
  });
})();
"""

'''

if "HERO_JS = r" not in t:
    t = t.replace("UI_JS = r", HERO_JS_BLOCK + "\nUI_JS = r", 1)

if "{HERO_JS}" not in t:
    t = t.replace("<script>{UI_JS}</script>", "<script>{HERO_JS}</script>\n<script>{UI_JS}</script>")

# Fix main() to include HERO_JS
if "head + build_body() + JS" in t and "HERO_JS" not in t.split("def main")[1][:200]:
    t = t.replace(
        "full = head + build_body() + JS +",
        "full = head + build_body() + HERO_JS + JS +",
    )

p.write_text(t, encoding="utf-8")
print("patched")
