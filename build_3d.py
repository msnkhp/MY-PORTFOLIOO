# -*- coding: utf-8 -*-
"""Build 3D interactive portfolio — Three.js + animated UI."""
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "sohail_nasir_portfolio.html"
RESUME = "Sohail_Nasir_Resume.pdf"
EMAIL = "msnkhp@gmail.com"
PHONE = "+92-313-5793951"
LINKEDIN = "https://www.linkedin.com/in/sohail-nasir-241352261/"
GITHUB = "https://github.com/msnkhp"
IMG_DIR = ROOT / "images"


def img(key: str) -> str:
    """Local image path — always works offline and on deploy."""
    for ext in (".jpg", ".jpeg", ".png", ".webp", ".svg"):
        if (IMG_DIR / f"{key}{ext}").exists():
            return f"images/{key}{ext}"
    return f"images/{key}.svg"

PROJECTS = [
    ("p1", "PropToken", "Blockchain real estate tokenization.", ["Blockchain", "Solidity", "React"], True),
    ("p2", "FinTrack 2.0", "Personal finance intelligence platform.", ["React", "MongoDB", "Analytics"], False),
    ("p3", "AI Blog Summariser", "LLM summaries with Urdu translation.", ["OpenAI", "React", "MongoDB"], False),
    ("p4", "FinDash Analytics", "Power BI & Tableau executive KPIs.", ["Power BI", "Tableau", "SQL"], False),
    ("p5", "Hotel Management", "Full-stack booking & billing system.", ["Python", "SQL", "MongoDB"], False),
    ("p6", "Next Build", "Always shipping AI × FinTech.", [], False),
]

EXPERIENCE = [
    ("e1", "Turing", "Data Analyst – AI Trainer", "Mar 2026 – Present", "AI training pipelines & data workflows."),
    ("e2", "PropToken", "Founder", "May 2025 – Present", "Real estate tokenization on blockchain."),
    ("e3", "Aurus Chain", "Product Dev Executive", "Nov – Dec 2025", "Blockchain product feasibility."),
    ("e4", "Nexium", "Web Dev Intern", "Jul – Aug 2025", "OpenAI APIs, React, MongoDB."),
    ("e5", "U Microfinance Bank", "Banking Intern", "Jun – Aug 2024", "Branchless banking operations."),
    ("e6", "Ufone 4G", "Product Intern", "Jul 2024", "Segmentation & churn analytics."),
]

CERTS = [
    ("c1", "Blockchain Fundamentals", "101 Blockchains"),
    ("c2", "Machine Learning with Python", "Cognitive Class"),
    ("c3", "FinTech Masterclass", "CFTE"),
    ("c4", "Deloitte Data Analytics", "Deloitte"),
    ("c5", "AWS Solutions Architecture", "Amazon Web Services"),
    ("c6", "Google Analytics", "Google"),
    ("c7", "BCG GenAI", "Boston Consulting Group"),
    ("c8", "Blockchain for Business", "Binance"),
    ("c9", "SQL & Relational Databases", "IBM"),
    ("c10", "AI for Beginners", "Microsoft"),
]

ACHIEVEMENTS = [
    ("ach1", "Dean's List Awards", "Academic excellence at FAST-NUCES."),
    ("ach2", "Bronze Medal", "Outstanding institutional performance."),
    ("ach3", "Founder — PropToken", "Blockchain real estate from zero."),
    ("ach4", "Head of Marketing", "FAST FinTech Society growth."),
]

SKILLS = ["Python", "React", "Next.js", "Solidity", "SQL", "Power BI", "Tableau", "MongoDB", "OpenAI", "Web3", "TypeScript", "Figma"]

EDUCATION = [
    ("ach1", "BS Financial Technology", "FAST-NUCES Islamabad", "2022 – Present",
     "Specializing in FinTech, algorithms, software engineering, blockchain labs, and data-driven product design."),
]

EDU_HIGHLIGHTS = [
    "Dean's List — Academic Excellence",
    "FAST FinTech Society — Head of Marketing",
    "Coursework: Blockchain, ML, Financial Markets, Databases",
    "Capstone focus: AI × FinTech product systems",
]


def projects_html():
    h = []
    for i, item in enumerate(PROJECTS):
        k, title, desc, tags, feat = item[0], item[1], item[2], item[3], item[4]
        cls = "proj-card featured" if feat else "proj-card"
        tags_h = "".join(f'<span class="tag">{t}</span>' for t in tags)
        links = f'<a href="{GITHUB}" class="btn-sm">GitHub</a>' if tags else f'<a href="{GITHUB}" class="btn-sm">GitHub</a>'
        h.append(f'''<article class="{cls} flow-item" data-tilt data-flow="{i}" style="--flow-i:{i};--delay:{i*0.08}s">
<img src="{img(k)}" alt="{title}" loading="lazy">
<div class="proj-inner"><h3>{title}</h3><p>{desc}</p><div class="tags">{tags_h}</div>
<div class="proj-foot">{links}</div></div></article>''')
    return "\n".join(h)


def exp_html():
    return "\n".join(
        f'''<div class="exp-card flow-item" data-tilt data-flow="{i}" style="--flow-i:{i}">
<span class="exp-node" aria-hidden="true"></span>
<img src="{img(k)}" alt="{co}" loading="lazy" decoding="async">
<div><span class="exp-co">{co}</span><h4>{role}</h4><time>{dt}</time><p>{desc}</p></div></div>'''
        for i, (k, co, role, dt, desc) in enumerate(EXPERIENCE)
    )


def certs_html():
    return "\n".join(
        f'<div class="cert-chip flow-item" data-tilt data-flow="{i}" style="--flow-i:{i}"><img src="{img(k)}" alt="{n}"><div><strong>{n}</strong><span>{iss}</span></div></div>'
        for i, (k, n, iss) in enumerate(CERTS)
    )


def ach_html():
    return "\n".join(
        f'<article class="ach-card flow-item" data-tilt data-flow="{i}" style="--flow-i:{i}">'
        f'<img src="{img(k)}" alt="{tit}" loading="lazy">'
        f'<div class="ach-body"><h4>{tit}</h4><p>{d}</p></div></article>'
        for i, (k, tit, d) in enumerate(ACHIEVEMENTS)
    )

def edu_html():
    items = "\n".join(f'<li class="edu-highlight flow-item" style="--flow-i:{i}">{h}</li>' for i, h in enumerate(EDU_HIGHLIGHTS))
    k, degree, school, years, desc = EDUCATION[0]
    return f'''<article class="edu-hero flow-item" data-tilt style="--flow-i:0">
<img class="edu-img" src="{img(k)}" alt="{school}" loading="lazy">
<div class="edu-content">
<span class="edu-tag">Education</span>
<h3>{degree}</h3>
<p class="edu-school">{school}</p>
<time class="edu-years">{years}</time>
<p class="edu-desc">{desc}</p>
</div>
</article>
<ul class="edu-highlights">{items}</ul>'''

def skills_html():
    return "".join(f'<span class="orbit-tag flow-item" data-flow="{i}" style="--i:{i};--flow-i:{i}">{s}</span>' for i, s in enumerate(SKILLS))


CSS = r"""
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#030308;--glass:rgba(12,12,20,.72);--border:rgba(250,204,21,.15);--gold:#facc15;--amber:#f59e0b;--glow:rgba(250,204,21,.45);--text:#f5f5f4;--muted:#a8a29e;--radius:20px}
html{scroll-behavior:smooth}
body{font-family:'Syne',system-ui,sans-serif;background:var(--bg);color:var(--text);overflow-x:hidden;line-height:1.6}
#canvas3d{position:fixed;inset:0;z-index:0;pointer-events:none}
.scroll-bar{position:fixed;top:0;left:0;height:3px;background:linear-gradient(90deg,var(--gold),var(--amber));z-index:200;width:0;box-shadow:0 0 16px var(--glow)}
.ui-layer{position:relative;z-index:2}
a{color:inherit;text-decoration:none}
.loader{position:fixed;inset:0;z-index:9999;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;transition:opacity .8s,visibility .8s}
.loader.hide{opacity:0;visibility:hidden}
.loader-bar{width:200px;height:3px;background:rgba(255,255,255,.08);border-radius:4px;overflow:hidden;margin-top:24px}
.loader-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--gold),var(--amber));animation:load 1.8s ease forwards}
@keyframes load{to{width:100%}}
.loader-txt{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.3em;color:var(--amber);margin-top:16px}
nav{position:fixed;top:0;left:0;right:0;z-index:100;padding:16px 40px;display:flex;align-items:center;justify-content:space-between;transition:background .4s,backdrop-filter .4s}
nav.scrolled{background:var(--glass);backdrop-filter:blur(20px);border-bottom:1px solid var(--border)}
.logo{font-weight:800;font-size:1.2rem;letter-spacing:-.02em}
.logo span{color:var(--gold)}
.nav-links{display:flex;gap:24px;list-style:none}
.nav-links a{font-size:.7rem;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);transition:color .2s,transform .2s}
.nav-links a:hover{color:var(--gold);transform:translateY(-2px)}
.nav-cta{display:flex;gap:10px}
.btn{padding:10px 20px;border-radius:100px;font-size:.75rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;transition:all .3s;cursor:pointer;border:none}
.btn-gold{background:linear-gradient(135deg,var(--gold),var(--amber));color:#0a0a0a;box-shadow:0 0 30px var(--glow)}
.btn-gold:hover{transform:translateY(-3px) scale(1.03);box-shadow:0 0 50px var(--glow)}
.btn-ghost{background:transparent;border:1px solid var(--border);color:var(--gold)}
.btn-ghost:hover{background:rgba(250,204,21,.08);border-color:var(--gold)}
.menu-btn{display:none;background:var(--glass);border:1px solid var(--border);color:var(--text);width:44px;height:44px;border-radius:12px;font-size:1.2rem;cursor:pointer}
#hero{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:120px 40px 48px;position:relative;overflow:hidden}
.hero-fx{position:absolute;inset:0;pointer-events:none;z-index:0}
.hero-aurora{position:absolute;inset:-20%;background:radial-gradient(ellipse 50% 40% at 20% 30%,rgba(250,204,21,.18),transparent 50%),radial-gradient(ellipse 40% 35% at 80% 70%,rgba(245,158,11,.12),transparent 55%),radial-gradient(ellipse 60% 50% at 50% 50%,rgba(250,204,21,.06),transparent 70%);animation:aurora-shift 12s ease-in-out infinite alternate}
@keyframes aurora-shift{0%{transform:scale(1) rotate(0deg)}100%{transform:scale(1.08) rotate(3deg)}}
.hero-glow-orb{position:absolute;border-radius:50%;filter:blur(60px);animation:orb-drift 10s ease-in-out infinite}
.hero-glow-orb.o1{width:280px;height:280px;background:rgba(250,204,21,.25);top:10%;left:5%;animation-delay:0s}
.hero-glow-orb.o2{width:200px;height:200px;background:rgba(245,158,11,.2);bottom:20%;right:10%;animation-delay:-3s}
.hero-glow-orb.o3{width:160px;height:160px;background:rgba(253,224,71,.15);top:50%;left:40%;animation-delay:-6s}
@keyframes orb-drift{0%,100%{transform:translate(0,0) scale(1)}33%{transform:translate(30px,-20px) scale(1.1)}66%{transform:translate(-20px,25px) scale(.95)}}
.hero-grid-lines{position:absolute;inset:0;background-image:linear-gradient(rgba(250,204,21,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(250,204,21,.04) 1px,transparent 1px);background-size:60px 60px;mask-image:radial-gradient(ellipse 70% 60% at 50% 50%,black,transparent);animation:grid-pulse 4s ease-in-out infinite}
@keyframes grid-pulse{0%,100%{opacity:.4}50%{opacity:.9}}
.hero-particles{position:absolute;inset:0;overflow:hidden}
.hero-particle{position:absolute;width:4px;height:4px;background:var(--gold);border-radius:50%;box-shadow:0 0 10px var(--gold);animation:particle-rise linear infinite}
@keyframes particle-rise{0%{transform:translateY(100vh) scale(0);opacity:0}10%{opacity:1}90%{opacity:.8}100%{transform:translateY(-20vh) scale(1);opacity:0}}
.hero-grid{display:grid;grid-template-columns:1.1fr 1fr;gap:48px;max-width:1280px;margin:0 auto;width:100%;align-items:center;position:relative;z-index:2}
.hero-copy>*{animation:hero-in 1s cubic-bezier(.16,1,.3,1) backwards}
.hero-copy .hero-tag{animation-delay:.2s}
.hero-copy .hero-title{animation-delay:.35s}
.hero-copy .hero-sub{animation-delay:.5s}
.hero-copy .hero-btns{animation-delay:.65s}
.hero-copy .hero-stats{animation-delay:.8s}
@keyframes hero-in{from{opacity:0;transform:translateY(40px) rotateX(12deg)}to{opacity:1;transform:none}}
.hero-tag{font-family:'JetBrains Mono',monospace;font-size:.65rem;letter-spacing:.25em;text-transform:uppercase;color:var(--amber);margin-bottom:20px;display:inline-flex;align-items:center;gap:10px;padding:8px 16px;border:1px solid rgba(250,204,21,.25);border-radius:100px;background:rgba(250,204,21,.06);animation:tag-glow 3s ease-in-out infinite}
@keyframes tag-glow{0%,100%{box-shadow:0 0 20px rgba(250,204,21,.1)}50%{box-shadow:0 0 30px rgba(250,204,21,.35)}}
.hero-tag::before{content:'';width:8px;height:8px;background:var(--gold);border-radius:50%;box-shadow:0 0 12px var(--gold);animation:pulse 1.5s infinite}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.4;transform:scale(.7)}}
.hero-title{font-size:clamp(2.8rem,6vw,5rem);font-weight:800;line-height:1.02;letter-spacing:-.03em;margin-bottom:16px}
.hero-title .grad{background:linear-gradient(135deg,#fff 0%,var(--gold) 40%,var(--amber) 70%,#fff 100%);background-size:200% auto;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:shimmer 4s linear infinite}
@keyframes shimmer{to{background-position:200% center}}
.hero-title .word{display:inline-block;animation:word-pop .8s cubic-bezier(.34,1.56,.64,1) backwards}
.hero-title .word:nth-child(2){animation-delay:.45s}
.hero-title .word:nth-child(3){animation-delay:.55s}
@keyframes word-pop{from{opacity:0;transform:translateY(30px) scale(.8)}to{opacity:1;transform:none}}
.hero-sub{font-size:clamp(1rem,2vw,1.25rem);color:var(--muted);max-width:520px;margin-bottom:32px;border-left:3px solid var(--gold);padding-left:20px;animation:border-pulse 2s ease-in-out infinite}
@keyframes border-pulse{0%,100%{border-color:var(--gold)}50%{border-color:rgba(250,204,21,.3)}}
.hero-btns{display:flex;flex-wrap:wrap;gap:12px;margin-bottom:40px}
.btn-gold{position:relative;overflow:hidden}
.btn-gold::after{content:'';position:absolute;inset:0;background:linear-gradient(105deg,transparent 40%,rgba(255,255,255,.4) 50%,transparent 60%);transform:translateX(-120%);animation:btn-shine 3s ease-in-out infinite}
@keyframes btn-shine{0%,100%{transform:translateX(-120%)}50%{transform:translateX(120%)}}
.hero-stats{display:flex;gap:36px;flex-wrap:wrap}
.hero-stats>div{animation:stat-pop .6s ease backwards}
.hero-stats>div:nth-child(1){animation-delay:.9s}
.hero-stats>div:nth-child(2){animation-delay:1s}
.hero-stats>div:nth-child(3){animation-delay:1.1s}
@keyframes stat-pop{from{opacity:0;transform:scale(.5)}to{opacity:1;transform:scale(1)}}
.hero-stats div strong{display:block;font-size:2rem;font-weight:800;color:var(--gold);font-variant-numeric:tabular-nums;text-shadow:0 0 30px var(--glow);animation:stat-glow 2s ease-in-out infinite}
@keyframes stat-glow{0%,100%{text-shadow:0 0 20px rgba(250,204,21,.3)}50%{text-shadow:0 0 40px rgba(250,204,21,.7)}}
.hero-stats div span{font-size:.65rem;text-transform:uppercase;letter-spacing:.1em;color:var(--muted)}
.hero-3d{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:420px;perspective:1200px;animation:hero-in 1.2s ease .3s backwards;isolation:isolate;z-index:5}
.hero-stage-core{position:relative;width:min(360px,82vw);aspect-ratio:1;display:flex;align-items:center;justify-content:center}
.orbit-ring{position:absolute;border-radius:50%;border:1px dashed rgba(250,204,21,.25);animation:orbit-spin linear infinite;pointer-events:none}
.orbit-ring.r1{width:100%;height:100%;animation-duration:18s}
.orbit-ring.r2{width:115%;height:115%;animation-duration:28s;animation-direction:reverse;border-color:rgba(245,158,11,.15)}
.orbit-ring.r3{width:130%;height:130%;animation-duration:40s;border-color:rgba(250,204,21,.08)}
.orbit-ring.r4{width:145%;height:145%;animation-duration:55s;border-style:solid;border-width:1px;border-color:rgba(253,224,71,.06)}
@keyframes orbit-spin{to{transform:rotate(360deg)}}
.avatar-wrap{position:relative;z-index:10;transform-style:preserve-3d}
.avatar-ring{position:relative;width:min(300px,72vw);aspect-ratio:1;display:flex;align-items:center;justify-content:center;animation:avatar-float 5s ease-in-out infinite}
@keyframes avatar-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
.avatar-ring::before{content:'';position:absolute;inset:-10px;border-radius:50%;background:conic-gradient(from 0deg,var(--gold),var(--amber),#fff,var(--gold),transparent,var(--amber),var(--gold));animation:ring-spin 6s linear infinite}
.avatar-ring::after{content:'';position:absolute;inset:5px;border-radius:50%;background:var(--bg);z-index:1}
@keyframes ring-spin{to{transform:rotate(360deg)}}
.avatar-pulse{position:absolute;inset:-20px;border-radius:50%;border:2px solid rgba(250,204,21,.35);animation:ripple-out 2.5s ease-out infinite;pointer-events:none}
.avatar-pulse:nth-child(2){animation-delay:1.2s}
@keyframes ripple-out{0%{transform:scale(.9);opacity:.6}100%{transform:scale(1.15);opacity:0}}
.avatar-ring img{position:relative;z-index:2;width:92%;height:92%;object-fit:cover;object-position:center 20%;border-radius:50%;border:3px solid rgba(250,204,21,.6);box-shadow:0 8px 32px rgba(0,0,0,.4);image-rendering:auto;-webkit-backface-visibility:hidden;backface-visibility:hidden;transform:translateZ(0)}
.hero-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:28px;max-width:420px;position:relative;z-index:6}
.hero-chip{display:flex;align-items:center;gap:8px;padding:10px 16px;background:rgba(12,12,20,.92);border:1px solid rgba(250,204,21,.28);border-radius:100px;font-size:.7rem;font-weight:600;color:var(--text);transition:transform .25s,border-color .25s,box-shadow .25s;animation:chip-in .7s ease backwards}
.hero-chip:nth-child(1){animation-delay:.2s}
.hero-chip:nth-child(2){animation-delay:.35s}
.hero-chip:nth-child(3){animation-delay:.5s}
.hero-chip:nth-child(4){animation-delay:.65s}
@keyframes chip-in{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.hero-chip:hover{transform:translateY(-3px);border-color:var(--gold);box-shadow:0 8px 28px rgba(250,204,21,.2)}
.hero-chip em{font-style:normal;font-size:.95rem;color:var(--gold);font-weight:800}
.hero-chip span{color:var(--muted);font-size:.65rem;text-transform:uppercase;letter-spacing:.06em}
.hero-marquee-wrap{width:100%;max-width:1100px;margin:36px auto 0;padding:0 24px;position:relative;z-index:4}
.hero-marquee{position:relative;overflow:hidden;border-radius:100px;border:1px solid rgba(250,204,21,.2);background:linear-gradient(180deg,rgba(12,12,20,.95),rgba(3,3,8,.98));padding:12px 0;box-shadow:0 4px 24px rgba(0,0,0,.4),inset 0 1px 0 rgba(255,255,255,.04)}
.hero-marquee::before,.hero-marquee::after{content:'';position:absolute;top:0;bottom:0;width:80px;z-index:2;pointer-events:none}
.hero-marquee::before{left:0;background:linear-gradient(90deg,var(--bg),transparent)}
.hero-marquee::after{right:0;background:linear-gradient(270deg,var(--bg),transparent)}
.hero-marquee-track{display:flex;width:max-content;animation:marquee-run 32s linear infinite}
.hero-marquee-track span{padding:0 28px;font-family:'JetBrains Mono',monospace;font-size:.62rem;letter-spacing:.18em;text-transform:uppercase;color:var(--amber);white-space:nowrap;opacity:.85}
.hero-marquee-track span::before{content:'·';margin-right:28px;color:var(--gold);opacity:.5}
@keyframes marquee-run{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.hero-vignette{position:absolute;inset:0;background:radial-gradient(ellipse 80% 70% at 50% 45%,transparent 30%,rgba(3,3,8,.85) 100%)}
.hero-beams{position:absolute;inset:-50%;background:conic-gradient(from 0deg at 50% 50%,transparent 0deg,rgba(250,204,21,.08) 20deg,transparent 40deg,transparent 120deg,rgba(245,158,11,.06) 140deg,transparent 160deg);animation:beams-spin 20s linear infinite}
@keyframes beams-spin{to{transform:rotate(360deg)}}
.hero-comet{position:absolute;height:2px;width:120px;background:linear-gradient(90deg,transparent,var(--gold),transparent);opacity:0;animation:comet-fly 4s ease-in-out infinite;filter:blur(.5px);box-shadow:0 0 20px var(--gold)}
.hero-comet.c1{top:15%;left:-10%;animation-delay:0s;transform:rotate(-25deg)}
.hero-comet.c2{top:55%;left:-15%;animation-delay:1.8s;transform:rotate(-18deg);width:80px}
.hero-comet.c3{top:75%;left:-8%;animation-delay:3.2s;transform:rotate(-30deg);width:160px}
@keyframes comet-fly{0%{opacity:0;transform:translateX(0) rotate(-25deg)}8%{opacity:1}40%{opacity:.9;transform:translateX(120vw) rotate(-25deg)}45%,100%{opacity:0;transform:translateX(120vw) rotate(-25deg)}}
.hero-streaks{position:absolute;inset:0;overflow:hidden}
.hero-streak{position:absolute;height:1px;width:40%;background:linear-gradient(90deg,transparent,rgba(250,204,21,.5),transparent);animation:streak-slide 3s ease-in-out infinite}
.hero-streak:nth-child(1){top:22%;animation-delay:0s}
.hero-streak:nth-child(2){top:48%;animation-delay:1.1s;width:55%}
.hero-streak:nth-child(3){top:68%;animation-delay:2.3s;width:35%}
@keyframes streak-slide{0%,100%{transform:translateX(-120%);opacity:0}15%{opacity:1}50%{transform:translateX(180%);opacity:.8}85%{opacity:0}}
.hero-cursor-glow{position:absolute;width:320px;height:320px;border-radius:50%;background:radial-gradient(circle,rgba(250,204,21,.18),transparent 70%);pointer-events:none;transform:translate(-50%,-50%);opacity:0;transition:opacity .3s;z-index:1;filter:blur(8px)}
#hero:hover .hero-cursor-glow{opacity:1}
.orbit-dot{position:absolute;width:10px;height:10px;background:var(--gold);border-radius:50%;box-shadow:0 0 16px var(--gold),0 0 32px var(--amber);animation:dot-orbit linear infinite}
@keyframes dot-orbit{to{transform:rotate(360deg) translateX(calc(50% - 5px)) rotate(-360deg)}}
.hero-copy{transition:transform .15s ease-out}
@media(prefers-reduced-motion:reduce){
.hero-aurora,.hero-glow-orb,.hero-grid-lines,.hero-particle,.orbit-ring,.avatar-ring,.hero-chip,.hero-marquee-track,.hero-beams,.hero-comet,.hero-streak{animation:none!important}
.hero-cursor-glow{display:none}
}
.scroll-hint{margin-top:20px;font-family:'JetBrains Mono',monospace;font-size:.6rem;letter-spacing:.2em;color:var(--muted);text-align:center;animation:bob 2s ease-in-out infinite}
.scroll-hint::after{content:'';display:block;width:1px;height:40px;background:linear-gradient(var(--gold),transparent);margin:8px auto 0;animation:line-grow 2s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(8px)}}
@keyframes line-grow{0%,100%{opacity:.3;height:20px}50%{opacity:1;height:50px}}
section{padding:100px 40px;max-width:1280px;margin:0 auto}
.section-head{margin-bottom:56px}
.section-head .eyebrow{font-family:'JetBrains Mono',monospace;font-size:.65rem;letter-spacing:.25em;text-transform:uppercase;color:var(--amber);margin-bottom:12px}
.section-head h2{font-size:clamp(2rem,4vw,3rem);font-weight:800;letter-spacing:-.02em}
.glass-panel{background:var(--glass);backdrop-filter:blur(24px);border:1px solid var(--border);border-radius:var(--radius);padding:40px;box-shadow:0 24px 80px rgba(0,0,0,.5)}
.about-grid{display:grid;grid-template-columns:1fr 1.2fr;gap:40px;align-items:center}
.about-grid img{width:100%;border-radius:var(--radius);aspect-ratio:4/5;object-fit:cover;box-shadow:0 0 40px var(--glow)}
.about-grid p{color:var(--muted);margin-bottom:16px;font-size:1.05rem}
.about-grid .hl{color:var(--gold);font-weight:600}
.projects-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;perspective:1200px}
.proj-card{position:relative;border-radius:var(--radius);overflow:hidden;background:var(--glass);border:1px solid var(--border);transform-style:preserve-3d;transition:transform .15s ease,box-shadow .3s;animation:fade-up .8s ease backwards;animation-delay:var(--delay,0s)}
@keyframes fade-up{from{opacity:0;transform:translateY(40px) rotateX(8deg)}to{opacity:1;transform:none}}
.proj-card.featured{grid-column:span 2}
.proj-card:hover{box-shadow:0 20px 60px var(--glow);border-color:rgba(250,204,21,.4)}
.proj-card img{width:100%;height:180px;object-fit:cover;transition:transform .6s}
.proj-card:hover img{transform:scale(1.08)}
.proj-inner{padding:22px}
.proj-inner h3{font-size:1.1rem;margin-bottom:8px}
.proj-inner p{font-size:.85rem;color:var(--muted);margin-bottom:14px}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}
.tag{font-size:.6rem;padding:4px 10px;border-radius:100px;background:rgba(250,204,21,.12);color:var(--gold);font-family:'JetBrains Mono',monospace}
.btn-sm{display:inline-block;padding:8px 16px;background:var(--gold);color:#0a0a0a;font-size:.7rem;font-weight:700;border-radius:8px}
.exp-list{display:flex;flex-direction:column;gap:20px}
.exp-card{display:grid;grid-template-columns:160px 1fr;gap:24px;background:var(--glass);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:transform .3s,box-shadow .3s}
.exp-card:hover{transform:translateX(8px);box-shadow:-8px 0 40px var(--glow)}
.exp-card img{width:100%;height:100%;min-height:140px;object-fit:cover}
.exp-co{font-family:'JetBrains Mono',monospace;font-size:.65rem;color:var(--amber);letter-spacing:.15em;text-transform:uppercase}
.exp-card h4{font-size:1.15rem;margin:6px 0}
.exp-card time{font-size:.8rem;color:var(--muted)}
.exp-card p{margin-top:10px;font-size:.88rem;color:var(--muted)}
.skills-orbit{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;padding:24px 0}
.orbit-tag{padding:12px 20px;background:rgba(250,204,21,.08);border:1px solid var(--border);border-radius:100px;font-size:.8rem;font-weight:600;animation:tag-float 4s ease-in-out infinite;animation-delay:calc(var(--i) * 0.15s)}
@keyframes tag-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
#achievements{padding-bottom:80px}
.ach-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;width:100%;align-items:stretch}
.ach-card{display:flex;flex-direction:column;background:var(--glass);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:transform .35s,box-shadow .35s;height:100%}
.ach-card:hover{transform:translateY(-8px);box-shadow:0 20px 50px var(--glow);border-color:rgba(250,204,21,.35)}
.ach-card img{width:100%;height:140px;object-fit:cover;flex-shrink:0}
.ach-body{padding:20px;flex:1;display:flex;flex-direction:column}
.ach-body h4{font-size:1rem;font-weight:700;margin-bottom:8px;line-height:1.3}
.ach-body p{font-size:.82rem;color:var(--muted);line-height:1.55;margin:0}
.certs-row{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}
.cert-chip{display:flex;gap:14px;align-items:center;padding:16px;background:var(--glass);border:1px solid var(--border);border-radius:14px;transition:all .3s}
.cert-chip:hover{transform:translateY(-6px);border-color:var(--gold)}
.cert-chip img{width:64px;height:48px;object-fit:cover;border-radius:8px}
.cert-chip strong{display:block;font-size:.85rem}
.cert-chip span{font-size:.7rem;color:var(--muted)}
.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:40px}
.contact-links{display:flex;flex-direction:column;gap:12px}
.contact-links a{padding:16px 20px;background:var(--glass);border:1px solid var(--border);border-radius:14px;display:flex;justify-content:space-between;transition:all .25s}
.contact-links a:hover{border-color:var(--gold);transform:translateX(6px);box-shadow:0 0 24px var(--glow)}
form input,form textarea{width:100%;padding:14px 18px;margin-bottom:12px;background:rgba(0,0,0,.4);border:1px solid var(--border);border-radius:12px;color:var(--text);font-family:inherit;outline:none}
form input:focus,form textarea:focus{border-color:var(--gold);box-shadow:0 0 0 3px rgba(250,204,21,.15)}
form textarea{height:100px;resize:vertical}
form button{width:100%;padding:16px;background:linear-gradient(135deg,var(--gold),var(--amber));border:none;border-radius:12px;font-weight:800;cursor:pointer;color:#0a0a0a}
footer{text-align:center;padding:60px 40px;border-top:1px solid var(--border);color:var(--muted)}
footer .footer-head{margin-bottom:20px}
footer .footer-head h2{font-size:clamp(1.5rem,3vw,2rem)}
footer .motto{color:var(--gold);font-size:1.2rem;font-weight:700;margin-bottom:8px}
.reveal{opacity:0;transform:translateY(50px) rotateX(5deg);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1)}
.reveal.visible{opacity:1;transform:none}
@media(max-width:1200px) and (min-width:769px){
.ach-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.certs-row{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:1024px){
.hero-grid{padding:0 24px}
.hero-chips{max-width:100%}
.hero-marquee-wrap{margin-top:24px;padding:0 16px}
.hero-grid,.about-grid,.projects-grid,.contact-grid,.certs-row,.ach-grid{grid-template-columns:1fr}
.ach-grid{gap:16px}
.certs-row{grid-template-columns:1fr}
.proj-card.featured{grid-column:span 1}
.exp-card{grid-template-columns:1fr}
.nav-links{display:none}
.menu-btn{display:flex;align-items:center;justify-content:center}
}
.mobile-nav{display:none;position:fixed;top:72px;left:16px;right:16px;background:var(--glass);backdrop-filter:blur(20px);border:1px solid var(--border);border-radius:var(--radius);padding:12px;z-index:99;flex-direction:column}
.mobile-nav.open{display:flex}
.mobile-nav a{padding:14px 16px;border-radius:10px;font-weight:600;color:var(--muted)}
.flow-bridge{height:72px;max-width:1280px;margin:0 auto;position:relative;display:flex;align-items:center;justify-content:center;overflow:hidden}
.flow-bridge-line{width:2px;height:100%;background:linear-gradient(180deg,transparent,rgba(250,204,21,.5),rgba(245,158,11,.8),transparent);transform:scaleY(0);transform-origin:top;transition:transform 1.1s cubic-bezier(.16,1,.3,1)}
.flow-bridge.visible .flow-bridge-line{transform:scaleY(1)}
.flow-bridge-dot{width:10px;height:10px;border-radius:50%;background:var(--gold);box-shadow:0 0 20px var(--glow);position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);opacity:0;transition:opacity .5s .4s}
.flow-bridge.visible .flow-bridge-dot{opacity:1}
.flow-section{position:relative}
.flow-section .section-head{transform:translateY(40px);opacity:0;transition:opacity .8s cubic-bezier(.16,1,.3,1),transform .8s cubic-bezier(.16,1,.3,1)}
.flow-section.visible .section-head{transform:none;opacity:1}
.flow-section::after{content:'';position:absolute;left:50%;bottom:-36px;width:min(600px,80%);height:1px;transform:translateX(-50%);background:linear-gradient(90deg,transparent,rgba(250,204,21,.35),transparent);opacity:0;transition:opacity .8s .3s}
.flow-section.visible::after{opacity:1}
.flow-item{opacity:0;transform:translate3d(calc((var(--flow-i,0) % 2 * 2 - 1) * 40px),36px,0) scale(.96);transition:opacity .7s cubic-bezier(.16,1,.3,1),transform .7s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--flow-i,0) * .09s + .1s)}
.flow-section.visible .flow-item{opacity:1;transform:translate3d(0,0,0) scale(1)}
.proj-card.flow-item:hover{transform:translateY(-6px) scale(1.02)!important}
.projects-grid.flow-cascade{perspective:1400px}
.exp-list{position:relative;padding-left:28px}
.exp-list::before{content:'';position:absolute;left:6px;top:0;bottom:0;width:2px;background:linear-gradient(180deg,var(--gold),var(--amber),rgba(250,204,21,.1));transform:scaleY(0);transform-origin:top;transition:transform 1.4s cubic-bezier(.16,1,.3,1)}
.flow-section.visible .exp-list::before{transform:scaleY(1)}
.exp-card{position:relative}
.exp-node{position:absolute;left:-28px;top:50%;width:14px;height:14px;border-radius:50%;background:var(--gold);border:3px solid var(--bg);box-shadow:0 0 16px var(--glow);transform:translateY(-50%) scale(0);transition:transform .5s cubic-bezier(.34,1.56,.64,1);transition-delay:calc(var(--flow-i,0) * .09s + .2s)}
.flow-section.visible .exp-node{transform:translateY(-50%) scale(1)}
.certs-row.flow-wave .flow-item{--flow-x:0px}
.skills-orbit .flow-item{display:inline-block}
#education .edu-timeline{display:grid;grid-template-columns:1.2fr 1fr;gap:32px;align-items:start}
.edu-hero{display:grid;grid-template-columns:200px 1fr;gap:28px;background:var(--glass);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;padding:0}
.edu-hero .edu-img{width:100%;height:100%;min-height:220px;object-fit:cover}
.edu-content{padding:28px 28px 28px 0;display:flex;flex-direction:column;justify-content:center}
.edu-tag{font-family:'JetBrains Mono',monospace;font-size:.65rem;letter-spacing:.25em;text-transform:uppercase;color:var(--amber);margin-bottom:10px}
.edu-hero h3{font-size:1.5rem;font-weight:800;margin-bottom:6px}
.edu-school{color:var(--gold);font-weight:600;font-size:1rem;margin-bottom:4px}
.edu-years{font-size:.8rem;color:var(--muted);margin-bottom:12px}
.edu-desc{font-size:.9rem;color:var(--muted);line-height:1.6}
.edu-highlights{list-style:none;display:flex;flex-direction:column;gap:12px;margin:0;padding:0}
.edu-highlight{padding:14px 18px;background:rgba(250,204,21,.06);border:1px solid var(--border);border-radius:14px;font-size:.88rem;color:var(--muted);border-left:3px solid var(--gold);transition:transform .3s,border-color .3s}
.edu-highlight:hover{transform:translateX(8px);border-color:rgba(250,204,21,.5);color:var(--text)}
@media(max-width:1024px){
#education .edu-timeline{grid-template-columns:1fr}
.edu-hero{grid-template-columns:1fr}
.edu-hero .edu-img{min-height:180px;max-height:200px}
.edu-content{padding:24px}
}
@media(prefers-reduced-motion:reduce){
.flow-item{opacity:1!important;transform:none!important;transition:none!important}
.flow-bridge-line,.exp-list::before{transform:scaleY(1)!important}
}
"""

SCENE_JS = r"""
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


HERO_JS = r"""
(function(){
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mobile = innerWidth < 768;
  const particleCount = reduced ? 0 : mobile ? 35 : 95;

  const particles = document.getElementById('heroParticles');
  if (particles && particleCount) {
    for (let i = 0; i < particleCount; i++) {
      const el = document.createElement('span');
      el.className = 'hero-particle';
      el.style.left = Math.random() * 100 + '%';
      el.style.animationDuration = (3 + Math.random() * 10) + 's';
      el.style.animationDelay = Math.random() * 6 + 's';
      const s = 2 + Math.random() * 5;
      el.style.width = el.style.height = s + 'px';
      if (Math.random() > 0.7) el.style.background = 'linear-gradient(var(--gold),#fff)';
      particles.appendChild(el);
    }
  }

  const ticker = document.getElementById('heroMarquee');
  if (ticker) {
    const words = ['FinTech','AI','Blockchain','PropToken','Turing','Build','Innovate','FAST-NUCES','Data','Web3','Solidity','React'];
    ticker.innerHTML = words.concat(words).map(w => '<span>' + w + '</span>').join('');
  }

  const hero = document.getElementById('hero');
  const glow = document.getElementById('heroCursorGlow');
  const copy = document.querySelector('.hero-copy');
  if (hero && glow && !reduced) {
    hero.addEventListener('mousemove', e => {
      const r = hero.getBoundingClientRect();
      glow.style.left = (e.clientX - r.left) + 'px';
      glow.style.top = (e.clientY - r.top) + 'px';
      if (copy) {
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        copy.style.transform = 'translate(' + (x * 12) + 'px,' + (y * 8) + 'px)';
      }
    });
    hero.addEventListener('mouseleave', () => { if (copy) copy.style.transform = ''; });
  }

  document.querySelectorAll('.orbit-ring').forEach((ring, ri) => {
    if (reduced) return;
    const dots = mobile ? 2 : 4;
    for (let d = 0; d < dots; d++) {
      const dot = document.createElement('span');
      dot.className = 'orbit-dot';
      dot.style.animationDuration = (14 + ri * 8 + d * 3) + 's';
      dot.style.animationDelay = (d * -4) + 's';
      dot.style.top = dot.style.left = '50%';
      dot.style.marginTop = dot.style.marginLeft = '-5px';
      ring.appendChild(dot);
    }
  });

  const stage = document.getElementById('heroStage');
  const avatar = document.getElementById('avatarWrap');
  if (stage && avatar && !reduced) {
    document.addEventListener('mousemove', e => {
      const r = stage.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      avatar.style.transform = 'rotateY(' + (x * 22) + 'deg) rotateX(' + (-y * 18) + 'deg) translateZ(28px) scale(1.02)';
    });
    stage.addEventListener('mouseleave', () => { avatar.style.transform = ''; });
  }


  document.querySelectorAll('#hero .hero-stats strong[data-count]').forEach(el => {
    const t = +el.dataset.count, sfx = el.dataset.suffix || '';
    let c = 0;
    const step = Math.max(1, Math.ceil(t / 50));
    const id = setInterval(() => {
      c += step;
      if (c >= t) { c = t; clearInterval(id); }
      el.textContent = c + sfx;
    }, 25);
  });
})();
"""


UI_JS = r"""
window.addEventListener('load', () => setTimeout(() => document.getElementById('loader')?.classList.add('hide'), 1200));

document.querySelectorAll('.reveal').forEach(el => {
  new IntersectionObserver((es, o) => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('visible'); o.unobserve(e.target); }
  }), { threshold: 0.1 }).observe(el);
});

document.querySelectorAll('.flow-section, .flow-bridge').forEach(el => {
  new IntersectionObserver((es, o) => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('visible'); o.unobserve(e.target); }
  }), { threshold: 0.08, rootMargin: '0px 0px -40px 0px' }).observe(el);
});

document.querySelectorAll('.flow-section').forEach(sec => {
  const items = sec.querySelectorAll('.flow-item');
  items.forEach((item, i) => item.style.setProperty('--flow-i', i));
});

document.querySelectorAll('[data-count]').forEach(el => {
  new IntersectionObserver((es, o) => es.forEach(e => {
    if (!e.isIntersecting) return;
    const t = +e.target.dataset.count, sfx = e.target.dataset.suffix || '';
    let c = 0; const step = Math.max(1, Math.ceil(t / 40));
    const id = setInterval(() => { c += step; if (c >= t) { c = t; clearInterval(id); } e.target.textContent = c + sfx; }, 30);
    o.unobserve(e.target);
  }), { threshold: 0.5 }).observe(el);
});

window.addEventListener('scroll', () => {
  document.getElementById('navbar')?.classList.toggle('scrolled', scrollY > 50);
  const d = document.documentElement;
  const p = (d.scrollTop / (d.scrollHeight - d.clientHeight)) * 100;
  const bar = document.getElementById('scrollBar');
  if (bar) bar.style.width = p + '%';
}, { passive: true });

const menuBtn = document.getElementById('menuBtn');
const mobileNav = document.getElementById('mobileNav');
menuBtn?.addEventListener('click', () => mobileNav?.classList.toggle('open'));
mobileNav?.querySelectorAll('a').forEach(a => a.addEventListener('click', () => mobileNav.classList.remove('open')));

document.querySelectorAll('[data-tilt]').forEach(card => {
  card.addEventListener('mousemove', e => {
    const r = card.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width - 0.5;
    const y = (e.clientY - r.top) / r.height - 0.5;
    card.style.transform = `perspective(800px) rotateY(${x * 14}deg) rotateX(${-y * 14}deg) translateZ(12px)`;
  });
  card.addEventListener('mouseleave', () => { card.style.transform = ''; });
});

document.getElementById('contactForm')?.addEventListener('submit', e => {
  e.preventDefault();
  alert('Thank you! Sohail will reply at msnkhp@gmail.com.');
  e.target.reset();
});
"""


def build_html():
    proj = projects_html()
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sohail Nasir — 3D FinTech Portfolio</title>
<meta name="description" content="Sohail Nasir — 3D interactive portfolio. FinTech, AI, PropToken, Turing.">
<meta property="og:image" content="images/profile.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="scroll-bar" id="scrollBar"></div>
<canvas id="canvas3d"></canvas>

<div class="loader" id="loader">
<div class="loader-bar"><i></i></div>
<p class="loader-txt">INITIALIZING 3D SPACE</p>
</div>

<div class="ui-layer">
<nav id="navbar">
<a href="#hero" class="logo">Sohail <span>Nasir</span></a>
<ul class="nav-links">
<li><a href="#hero">Hero</a></li>
<li><a href="#about">About</a></li>
<li><a href="#experience">Experience</a></li>
<li><a href="#education">Education</a></li>
<li><a href="#projects">Projects</a></li>
<li><a href="#skills">Stack</a></li>
<li><a href="#achievements">Awards</a></li>
<li><a href="#certifications">Certs</a></li>
<li><a href="#contact">Connect</a></li>
</ul>
<div class="nav-cta">
<a href="{RESUME}" class="btn btn-ghost" download>Resume</a>
<a href="#contact" class="btn btn-gold">Let's Connect</a>
</div>
<button class="menu-btn" id="menuBtn" type="button" aria-label="Menu">☰</button>
</nav>
<div class="mobile-nav" id="mobileNav">
<a href="#hero">Hero</a><a href="#about">About</a><a href="#experience">Experience</a>
<a href="#education">Education</a><a href="#projects">Projects</a><a href="#skills">Tech Stack</a>
<a href="#achievements">Achievements</a><a href="#certifications">Certifications</a><a href="#contact">Let's Connect</a>
<a href="{RESUME}" download>Resume PDF</a>
</div>


<section id="hero">
<div class="hero-cursor-glow" id="heroCursorGlow"></div>
<div class="hero-fx">
<div class="hero-beams"></div>
<div class="hero-aurora"></div>
<div class="hero-vignette"></div>
<div class="hero-streaks"><span class="hero-streak"></span><span class="hero-streak"></span><span class="hero-streak"></span></div>
<div class="hero-comet c1"></div><div class="hero-comet c2"></div><div class="hero-comet c3"></div>
<div class="hero-glow-orb o1"></div>
<div class="hero-glow-orb o2"></div>
<div class="hero-glow-orb o3"></div>
<div class="hero-grid-lines"></div>
<div class="hero-particles" id="heroParticles"></div>
</div>
<div class="hero-grid">
<div class="hero-copy">
<p class="hero-tag">Founder @ PropToken · Turing AI</p>
<h1 class="hero-title">Where <span class="grad"><span class="word">Intelligence</span></span><br><span class="word">Meets</span> <span class="word grad">Finance.</span></h1>
<p class="hero-sub">I engineer the future with AI, blockchain, and relentless product vision — not predictions.</p>
<div class="hero-btns">
<a href="#experience" class="btn btn-gold">Explore Work →</a>
<a href="Sohail_Nasir_Resume.pdf" class="btn btn-ghost" download>↓ Download CV</a>
</div>
<div class="hero-stats">
<div><strong data-count="10" data-suffix="+">0</strong><span>Certifications</span></div>
<div><strong data-count="5" data-suffix="+">0</strong><span>Projects</span></div>
<div><strong data-count="6">0</strong><span>Experiences</span></div>
</div>
</div>
<div class="hero-3d" id="heroStage">
<div class="hero-stage-core">
<div class="orbit-ring r1"></div>
<div class="orbit-ring r2"></div>
<div class="orbit-ring r3"></div>
<div class="orbit-ring r4"></div>
<div class="avatar-wrap" id="avatarWrap">
<div class="avatar-pulse"></div>
<div class="avatar-pulse"></div>
<div class="avatar-ring">
<img src="images/profile.png" alt="Sohail Nasir" width="400" height="400" loading="eager" decoding="sync" fetchpriority="high">
</div>
</div>
</div>
<div class="hero-chips">
<div class="hero-chip"><em>5+</em><span>Projects</span></div>
<div class="hero-chip"><em>AI</em><span>PropToken</span></div>
<div class="hero-chip"><em>★</em><span>Dean's List</span></div>
<div class="hero-chip"><em>📊</em><span>Analytics</span></div>
</div>
<p class="scroll-hint">SCROLL TO EXPLORE ↓</p>
</div>
</div>
<div class="hero-marquee-wrap">
<div class="hero-marquee"><div class="hero-marquee-track" id="heroMarquee"></div></div>
</div>

</section>

<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="about" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Profile</p><h2>About</h2></div>
<div class="glass-panel about-grid">
<img src="{img('about')}" alt="Sohail Nasir" loading="lazy">
<div>
<p>I'm a <span class="hl">FinTech student, AI enthusiast, and product builder</span> at FAST-NUCES Islamabad.</p>
<p>Currently <span class="hl">Data Analyst – AI Trainer at Turing</span> and <span class="hl">Founder of PropToken</span> — blockchain real estate tokenization.</p>
<p>Building intelligent financial systems through data, code, and product strategy.</p>
</div>
</div>
</section>
<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="experience" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Career</p><h2>Professional Experience</h2></div>
<div class="exp-list">
{exp_html()}
</div>
</section>
<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="education" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Academics</p><h2>Education</h2></div>
<div class="glass-panel edu-timeline">
{edu_html()}
</div>
</section>
<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="projects" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Portfolio</p><h2>Selected Projects</h2></div>
<div class="projects-grid flow-cascade">
{proj}
</div>
</section>
<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="skills" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Capabilities</p><h2>Tech Stack</h2></div>
<div class="glass-panel">
<div class="skills-orbit">{skills_html()}</div>
</div>
</section>
<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="achievements" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Milestones</p><h2>Achievements</h2></div>
<div class="glass-panel">
<div class="ach-grid">{ach_html()}</div>
</div>
</section>
<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="certifications" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Credentials</p><h2>Certifications</h2></div>
<div class="glass-panel">
<div class="certs-row flow-wave">{certs_html()}</div>
</div>
</section>
<div class="flow-bridge reveal"><div class="flow-bridge-line"></div><span class="flow-bridge-dot"></span></div>
<section id="contact" class="reveal flow-section">
<div class="section-head flow-head"><p class="eyebrow">Get in touch</p><h2>Let's Connect</h2></div>
<div class="contact-grid glass-panel">
<div class="contact-links">
<a href="{RESUME}" download><span>Resume PDF</span><span>↓</span></a>
<a href="mailto:{EMAIL}"><span>{EMAIL}</span><span>→</span></a>
<a href="tel:+923135793951"><span>{PHONE}</span><span>→</span></a>
<a href="{LINKEDIN}" target="_blank" rel="noopener"><span>LinkedIn</span><span>→</span></a>
<a href="{GITHUB}" target="_blank" rel="noopener"><span>GitHub</span><span>→</span></a>
</div>
<form id="contactForm">
<input type="text" placeholder="Name" required>
<input type="email" placeholder="Email" required>
<textarea placeholder="Message" required></textarea>
<button type="submit">Send Message →</button>
</form>
</div>
</section>

<footer id="footer">
<div class="section-head footer-head"><p class="eyebrow">Sohail Nasir</p><h2>Footer</h2></div>
<p class="motto">Where Intelligence Meets Finance.</p>
<p>© 2026 Sohail Nasir · Islamabad, Pakistan</p>
</footer>
</div>

<script type="importmap">
{{"imports":{{"three":"https://unpkg.com/three@0.160.0/build/three.module.js"}}}}
</script>
<script type="module">{SCENE_JS}</script>
<script>{HERO_JS}</script>
<script>{UI_JS}</script>
</body>
</html>
"""


def main():
    html = build_html()
    html = html.replace("</div>", "</div>").replace("<div ", "<div ")
    OUT.write_text(html, encoding="utf-8")
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print("Built 3D portfolio:", OUT, "—", len(html.splitlines()), "lines")


if __name__ == "__main__":
    main()
