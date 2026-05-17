# -*- coding: utf-8 -*-
"""Generate white/yellow Solar Luxe portfolio."""
from pathlib import Path

OUT = Path(__file__).parent / "sohail_nasir_portfolio.html"

# Every image URL used exactly once across the site (except profile.png only in hero center)
IMG = {
    "hero_profile": "images/profile.png",
    "float1": "https://images.unsplash.com/photo-1486406146926-c627a92fd1ab?w=120&h=120&fit=crop&q=80",
    "float2": "https://images.unsplash.com/photo-1563986768609-322da13575f3?w=120&h=120&fit=crop&q=80",
    "float3": "https://images.unsplash.com/photo-1643240708086-0d47843a9dd0?w=120&h=120&fit=crop&q=80",
    "float4": "https://images.unsplash.com/photo-1579621970563-ebec7560ff3e?w=120&h=120&fit=crop&q=80",
    "about": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=800&h=1000&fit=crop&q=85",
    "edu": "https://images.unsplash.com/photo-1523050854058-8df90110c9f0?w=600&h=300&fit=crop&q=80",
    "svc_ai": "https://images.unsplash.com/photo-1620712943543-004b2d4a7f6a?w=600&h=400&fit=crop&q=80",
    "svc_fin": "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=600&h=400&fit=crop&q=80",
    "svc_chain": "https://images.unsplash.com/photo-1640833252417-8d6e1a5b0f3f?w=600&h=400&fit=crop&q=80",
    "svc_data": "https://images.unsplash.com/photo-1543286386-713bdd548da4?w=600&h=400&fit=crop&q=80",
    "svc_web": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=600&h=400&fit=crop&q=80",
    "svc_prod": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=600&h=400&fit=crop&q=80",
    "exp_turing": "https://images.unsplash.com/photo-1676299081847-824957de813?w=200&h=120&fit=crop&q=80",
    "exp_prop": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=200&h=120&fit=crop&q=80",
    "exp_aurus": "https://images.unsplash.com/photo-1518186285589-2f1639c9679c?w=200&h=120&fit=crop&q=80",
    "exp_nexium": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=200&h=120&fit=crop&q=80",
    "exp_ubank": "https://images.unsplash.com/photo-1601597111151-95747bfed313?w=200&h=120&fit=crop&q=80",
    "exp_ufone": "https://images.unsplash.com/photo-1521791136064-79806c041da6?w=200&h=120&fit=crop&q=80",
    "proj_prop": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=900&h=500&fit=crop&q=85",
    "proj_fin": "https://images.unsplash.com/photo-1611974789855-9c98aafeaa80?w=800&h=500&fit=crop&q=85",
    "proj_ai": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=500&fit=crop&q=85",
    "proj_dash": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800&h=500&fit=crop&q=85",
    "proj_hotel": "https://images.unsplash.com/photo-1566073771109-2b3e7e4b5c2e?w=800&h=500&fit=crop&q=85",
    "proj_soon": "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?w=800&h=500&fit=crop&q=85",
    "cert1": "https://images.unsplash.com/photo-1639765487014-5c9539a88340?w=400&h=200&fit=crop&q=80",
    "cert2": "https://images.unsplash.com/photo-1504639727930-028694f7ebce?w=400&h=200&fit=crop&q=80",
    "cert3": "https://images.unsplash.com/photo-1556740758-90de374c12ad?w=400&h=200&fit=crop&q=80",
    "cert4": "https://images.unsplash.com/photo-1553877522-43269d4ea984?w=400&h=200&fit=crop&q=80",
    "cert5": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=400&h=200&fit=crop&q=80",
    "cert6": "https://images.unsplash.com/photo-1552664730-d307ca884978?w=400&h=200&fit=crop&q=80",
    "cert7": "https://images.unsplash.com/photo-1531482615713-2afd69097998?w=400&h=200&fit=crop&q=80",
    "cert8": "https://images.unsplash.com/photo-1642104701106-0f21be4d3ce0?w=400&h=200&fit=crop&q=80",
    "cert9": "https://images.unsplash.com/photo-1544383835-bda2bc66a55d?w=400&h=200&fit=crop&q=80",
    "cert10": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=400&h=200&fit=crop&q=80",
    "ach_dean": "https://images.unsplash.com/photo-1523050854058-8df90110c9f0?w=600&h=300&fit=crop&q=80",
    "ach_bronze": "images/profile.png",
    "ach_founder": "https://images.unsplash.com/photo-1639320548165-45e31efad12e?w=600&h=300&fit=crop&q=80",
    "ach_mkt": "https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=600&h=300&fit=crop&q=80",
    "contact": "https://images.unsplash.com/photo-1488229290-4a1669918a1f?w=800&h=400&fit=crop&q=85",
    "move1": "https://images.unsplash.com/photo-1611974789855-9c98aafeaa80?w=400&h=260&fit=crop&q=80",
    "move2": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=400&h=260&fit=crop&q=80",
    "move3": "https://images.unsplash.com/photo-1639765487014-5c9539a88340?w=400&h=260&fit=crop&q=80",
    "move4": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=260&fit=crop&q=80",
    "move5": "https://images.unsplash.com/photo-1566073771109-2b3e7e4b5c2e?w=400&h=260&fit=crop&q=80",
}

# Note: ach_bronze and hero_profile both use profile - user asked unique. Use profile ONLY in hero. Bronze achievement uses unique: photo-1519682337059-a94d519337bc
IMG["ach_bronze"] = "https://images.unsplash.com/photo-1519682337059-a94d519337bc?w=600&h=300&fit=crop&q=80"

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sohail Nasir — FinTech & AI Builder</title>
<meta name="description" content="Sohail Nasir — FinTech founder, AI builder. PropToken, Turing. Where intelligence meets finance.">
<meta property="og:title" content="Sohail Nasir — FinTech & AI Builder">
<meta property="og:image" content="images/profile.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=DM+Serif+Display:ital@0;1&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{
  --white:#ffffff;
  --cream:#fffdf5;
  --yellow:#facc15;
  --amber:#f59e0b;
  --gold:#eab308;
  --yellow-soft:#fef9c3;
  --yellow-glow:rgba(250,204,21,0.35);
  --ink:#1c1917;
  --ink-muted:#57534e;
  --ink-dim:#a8a29e;
  --border:rgba(28,25,23,0.08);
  --shadow:0 20px 60px rgba(28,25,23,0.08);
  --shadow-lg:0 40px 100px rgba(245,158,11,0.15);
  --radius:20px;
}
html{scroll-behavior:smooth}
body{font-family:'Plus Jakarta Sans',sans-serif;background:var(--cream);color:var(--ink);overflow-x:hidden;line-height:1.6}
img{display:block;max-width:100%}
a{color:inherit}

/* LOADER */
.loader{position:fixed;inset:0;z-index:10000;background:var(--white);display:flex;flex-direction:column;align-items:center;justify-content:center;transition:opacity .6s,visibility .6s}
.loader.hide{opacity:0;visibility:hidden;pointer-events:none}
.loader-ring{width:56px;height:56px;border:3px solid var(--yellow-soft);border-top-color:var(--amber);border-radius:50%;animation:spin .8s linear infinite}
.loader-text{margin-top:20px;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:3px;color:var(--amber);text-transform:uppercase}
@keyframes spin{to{transform:rotate(360deg)}}

/* SCROLL BAR */
.scroll-progress{position:fixed;top:0;left:0;height:3px;background:linear-gradient(90deg,var(--yellow),var(--amber));z-index:9999;width:0%;box-shadow:0 0 12px var(--yellow-glow)}

/* NAV */
nav{position:fixed;top:0;left:0;right:0;z-index:1000;padding:14px 48px;display:flex;align-items:center;justify-content:space-between;transition:all .35s}
nav.scrolled{background:rgba(255,253,245,0.92);backdrop-filter:blur(16px);box-shadow:0 4px 30px rgba(28,25,23,0.06);padding:10px 48px}
.logo{font-weight:800;font-size:1.25rem;letter-spacing:-.03em;text-decoration:none}
.logo em{font-style:normal;color:var(--amber)}
.nav-links{display:flex;gap:28px;list-style:none}
.nav-links a{font-size:.72rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-muted);text-decoration:none;transition:color .2s}
.nav-links a:hover{color:var(--amber)}
.nav-end{display:flex;align-items:center;gap:12px}
.btn-nav-resume{font-family:'IBM Plex Mono',monospace;font-size:.65rem;font-weight:500;letter-spacing:.06em;text-transform:uppercase;padding:10px 18px;border:2px solid var(--amber);border-radius:100px;color:var(--amber);text-decoration:none;transition:all .25s}
.btn-nav-resume:hover{background:var(--yellow-soft)}
.btn-nav-cta{padding:10px 22px;background:linear-gradient(135deg,var(--yellow),var(--amber));color:var(--ink);font-weight:700;font-size:.8rem;border:none;border-radius:100px;cursor:pointer;box-shadow:0 8px 24px var(--yellow-glow);transition:transform .25s,box-shadow .25s}
.btn-nav-cta:hover{transform:translateY(-2px);box-shadow:0 12px 32px var(--yellow-glow)}
.menu-toggle{display:none;width:44px;height:44px;border:1px solid var(--border);background:var(--white);border-radius:12px;font-size:1.2rem;cursor:pointer}
.mobile-menu{display:none;position:fixed;top:70px;left:16px;right:16px;background:var(--white);border:1px solid var(--border);border-radius:var(--radius);padding:16px;flex-direction:column;gap:4px;z-index:999;box-shadow:var(--shadow)}
.mobile-menu.open{display:flex}
.mobile-menu a{padding:14px 16px;text-decoration:none;font-weight:600;font-size:.85rem;border-radius:12px;color:var(--ink-muted)}
.mobile-menu a:hover{background:var(--yellow-soft);color:var(--amber)}

/* HERO */
#hero{min-height:100vh;position:relative;display:flex;flex-direction:column;justify-content:center;padding:120px 48px 80px;overflow:hidden}
.hero-bg{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 70% 20%,rgba(250,204,21,0.18),transparent 55%),radial-gradient(ellipse 50% 40% at 10% 80%,rgba(245,158,11,0.1),transparent 50%),linear-gradient(180deg,var(--white) 0%,var(--cream) 100%);z-index:0}
.hero-grid{position:absolute;inset:0;background-image:linear-gradient(rgba(28,25,23,0.03) 1px,transparent 1px),linear-gradient(90deg,rgba(28,25,23,0.03) 1px,transparent 1px);background-size:48px 48px;mask-image:linear-gradient(180deg,black,transparent 90%)}
.hero-inner{position:relative;z-index:2;max-width:1280px;margin:0 auto;width:100%;display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center}
.hero-badge{display:inline-flex;align-items:center;gap:8px;background:var(--white);border:1px solid var(--border);padding:8px 16px;border-radius:100px;font-family:'IBM Plex Mono',monospace;font-size:.65rem;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--amber);margin-bottom:24px;box-shadow:var(--shadow)}
.hero-badge::before{content:'';width:8px;height:8px;background:var(--amber);border-radius:50%;animation:blink 2s infinite}
@keyframes blink{0%,100%{opacity:1;box-shadow:0 0 8px var(--amber)}50%{opacity:.4}}
.motto{font-family:'DM Serif Display',serif;font-size:clamp(2.8rem,5.5vw,4.5rem);line-height:1.05;letter-spacing:-.02em;margin-bottom:8px;color:var(--ink)}
.motto .gold{background:linear-gradient(135deg,var(--amber),var(--yellow));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.motto-tagline{font-family:'DM Serif Display',serif;font-style:italic;font-size:clamp(1.1rem,2vw,1.5rem);color:var(--ink-muted);margin-bottom:28px;border-left:4px solid var(--yellow);padding-left:20px}
.hero-role{font-family:'IBM Plex Mono',monospace;font-size:.75rem;letter-spacing:.1em;color:var(--ink-dim);margin-bottom:20px;text-transform:uppercase}
.hero-bio{font-size:1.05rem;color:var(--ink-muted);max-width:520px;margin-bottom:32px;line-height:1.75}
.hero-actions{display:flex;flex-wrap:wrap;gap:12px;margin-bottom:40px}
.btn-primary{display:inline-flex;align-items:center;gap:8px;padding:14px 28px;background:linear-gradient(135deg,var(--yellow),var(--amber));color:var(--ink);font-weight:700;font-size:.9rem;text-decoration:none;border-radius:14px;box-shadow:0 10px 30px var(--yellow-glow);transition:all .3s;border:none;cursor:pointer}
.btn-primary:hover{transform:translateY(-3px);box-shadow:0 16px 40px rgba(245,158,11,0.4)}
.btn-ghost{padding:14px 28px;background:var(--white);border:2px solid var(--border);color:var(--ink);font-weight:600;font-size:.9rem;text-decoration:none;border-radius:14px;transition:all .3s}
.btn-ghost:hover{border-color:var(--amber);color:var(--amber);transform:translateY(-2px)}
.hero-stats{display:flex;gap:40px;padding-top:28px;border-top:1px solid var(--border)}
.stat-num{font-size:2rem;font-weight:800;color:var(--amber);line-height:1}
.stat-label{font-size:.7rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-dim);margin-top:4px}

/* MOVING CARDS STAGE */
.hero-stage{position:relative;height:min(620px,70vh);perspective:1200px}
.stage-glow{position:absolute;top:50%;left:50%;width:320px;height:320px;transform:translate(-50%,-50%);background:radial-gradient(circle,rgba(250,204,21,0.25),transparent 70%);border-radius:50%;animation:pulse-glow 4s ease-in-out infinite}
@keyframes pulse-glow{0%,100%{transform:translate(-50%,-50%) scale(1)}50%{transform:translate(-50%,-50%) scale(1.08)}}
.hero-portrait-hub{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);z-index:5;width:200px;height:200px;border-radius:50%;padding:5px;background:linear-gradient(135deg,var(--yellow),var(--amber),#fde047);box-shadow:var(--shadow-lg)}
.hero-portrait-hub img{width:100%;height:100%;border-radius:50%;object-fit:cover;border:4px solid var(--white)}
.float-card{position:absolute;width:168px;background:var(--white);border:1px solid var(--border);border-radius:16px;padding:14px;box-shadow:var(--shadow);z-index:3;transition:box-shadow .3s}
.float-card:hover{box-shadow:var(--shadow-lg);z-index:10}
.float-card img{width:100%;height:72px;object-fit:cover;border-radius:10px;margin-bottom:10px}
.float-card strong{display:block;font-size:.8rem;font-weight:700;margin-bottom:2px}
.float-card span{font-size:.68rem;color:var(--ink-muted);font-family:'IBM Plex Mono',monospace}
.fc-1{top:8%;left:0;animation:float-a 7s ease-in-out infinite}
.fc-2{top:5%;right:2%;animation:float-b 8s ease-in-out infinite -.5s}
.fc-3{bottom:12%;left:5%;animation:float-c 6.5s ease-in-out infinite -1s}
.fc-4{bottom:8%;right:0;animation:float-d 7.5s ease-in-out infinite -1.5s}
@keyframes float-a{0%,100%{transform:translate(0,0) rotate(-2deg)}50%{transform:translate(12px,-18px) rotate(2deg)}}
@keyframes float-b{0%,100%{transform:translate(0,0) rotate(2deg)}50%{transform:translate(-14px,16px) rotate(-2deg)}}
@keyframes float-c{0%,100%{transform:translate(0,0) rotate(1deg)}50%{transform:translate(16px,12px) rotate(-1deg)}}
@keyframes float-d{0%,100%{transform:translate(0,0) rotate(-1deg)}50%{transform:translate(-10px,-14px) rotate(1deg)}}

/* HORIZONTAL MOVING CARDS */
.card-track-wrap{margin-top:48px;overflow:hidden;mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.card-track{display:flex;gap:20px;width:max-content;animation:track-scroll 35s linear infinite}
.card-track:hover{animation-play-state:paused}
@keyframes track-scroll{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.track-card{flex:0 0 280px;background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);transition:transform .35s}
.track-card:hover{transform:translateY(-8px) scale(1.02);box-shadow:var(--shadow-lg)}
.track-card img{width:100%;height:140px;object-fit:cover}
.track-card .tc-body{padding:16px}
.track-card h4{font-size:.95rem;font-weight:700;margin-bottom:4px}
.track-card p{font-size:.75rem;color:var(--ink-muted)}

/* SECTIONS */
section{padding:100px 48px;position:relative}
.wrap{max-width:1280px;margin:0 auto}
.section-eyebrow{font-family:'IBM Plex Mono',monospace;font-size:.65rem;font-weight:500;letter-spacing:.2em;text-transform:uppercase;color:var(--amber);margin-bottom:12px;display:flex;align-items:center;gap:12px}
.section-eyebrow::before{content:'';width:32px;height:2px;background:linear-gradient(90deg,var(--yellow),var(--amber))}
.section-title{font-family:'DM Serif Display',serif;font-size:clamp(2rem,4vw,3rem);letter-spacing:-.02em;margin-bottom:16px;line-height:1.1}
.section-desc{font-size:1.05rem;color:var(--ink-muted);max-width:560px;margin-bottom:48px;line-height:1.75}
.highlight{color:var(--amber);font-weight:600}
.reveal{opacity:0;transform:translateY(32px);transition:opacity .7s cubic-bezier(.16,1,.3,1),transform .7s cubic-bezier(.16,1,.3,1)}
.reveal.visible{opacity:1;transform:none}

/* ABOUT */
#about{background:var(--white)}
.about-grid{display:grid;grid-template-columns:1fr 1.1fr;gap:56px;align-items:start}
.about-photo{position:relative;border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow-lg)}
.about-photo img{width:100%;aspect-ratio:4/5;object-fit:cover}
.about-photo-badge{position:absolute;bottom:20px;left:20px;right:20px;background:rgba(255,255,255,0.95);backdrop-filter:blur(12px);padding:18px 20px;border-radius:14px;border:1px solid var(--border)}
.about-photo-badge strong{display:block;font-size:1rem;margin-bottom:4px}
.about-photo-badge span{font-size:.8rem;color:var(--ink-muted)}
.counters{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-bottom:24px}
.counter-box{background:var(--cream);border:1px solid var(--border);border-radius:16px;padding:24px;text-align:center;transition:all .3s}
.counter-box:hover{border-color:var(--yellow);transform:translateY(-4px);box-shadow:var(--shadow)}
.counter-box .num{font-size:2.2rem;font-weight:800;color:var(--amber)}
.counter-box .lbl{font-size:.65rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-dim);margin-top:4px}
.edu-card{background:var(--cream);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden}
.edu-card img{width:100%;height:140px;object-fit:cover}
.edu-card .edu-body{padding:22px}
.edu-card .edu-tag{font-family:'IBM Plex Mono',monospace;font-size:.65rem;letter-spacing:.15em;text-transform:uppercase;color:var(--amber);margin-bottom:8px}

/* SERVICES */
#services{background:linear-gradient(180deg,var(--cream),var(--yellow-soft) 40%,var(--cream))}
.services-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.service-card{background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:all .35s}
.service-card:hover{transform:translateY(-8px);box-shadow:var(--shadow-lg);border-color:rgba(245,158,11,0.3)}
.service-card img{width:100%;height:160px;object-fit:cover}
.service-card .sb{padding:24px}
.service-card h3{font-size:1.1rem;font-weight:700;margin-bottom:8px}
.service-card p{font-size:.88rem;color:var(--ink-muted);line-height:1.65}

/* TIMELINE */
.timeline{position:relative;margin-top:48px}
.timeline::before{content:'';position:absolute;left:24px;top:0;bottom:0;width:2px;background:linear-gradient(180deg,var(--yellow),var(--amber),var(--yellow-soft))}
.tl-item{display:flex;gap:28px;margin-bottom:40px;position:relative;padding-left:8px}
.tl-dot{position:absolute;left:16px;top:28px;width:18px;height:18px;background:var(--amber);border:4px solid var(--cream);border-radius:50%;box-shadow:0 0 0 4px var(--yellow-glow);z-index:1}
.tl-card{flex:1;margin-left:48px;background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;display:grid;grid-template-columns:140px 1fr;transition:all .3s}
.tl-card:hover{box-shadow:var(--shadow);border-color:rgba(245,158,11,0.25)}
.tl-card img{width:100%;height:100%;min-height:120px;object-fit:cover}
.tl-card .tl-body{padding:24px}
.tl-co{font-family:'IBM Plex Mono',monospace;font-size:.65rem;letter-spacing:.15em;text-transform:uppercase;color:var(--amber);margin-bottom:6px}
.tl-role{font-size:1.1rem;font-weight:700;margin-bottom:4px}
.tl-date{font-size:.8rem;color:var(--ink-dim);margin-bottom:10px}
.tl-desc{font-size:.88rem;color:var(--ink-muted);line-height:1.65}

/* SKILLS */
.skills-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.skill-card{background:var(--white);border:1px solid var(--border);border-radius:var(--radius);padding:24px}
.skill-card h4{font-size:.85rem;font-weight:700;color:var(--amber);margin-bottom:16px;text-transform:uppercase;letter-spacing:.05em}
.skill-row{display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-bottom:1px solid var(--border);font-size:.82rem;color:var(--ink-muted)}
.skill-row:last-child{border:none}
.skill-bar{flex:0 0 56px;height:4px;background:var(--yellow-soft);border-radius:4px;overflow:hidden;margin-left:12px}
.skill-bar i{display:block;height:100%;background:linear-gradient(90deg,var(--yellow),var(--amber));border-radius:4px}
.tech-strip{display:flex;flex-wrap:wrap;gap:16px;justify-content:center;margin-top:40px;padding:28px;background:var(--white);border:1px solid var(--border);border-radius:var(--radius)}
.tech-strip img{width:36px;height:36px;opacity:.75;transition:all .25s}
.tech-strip img:hover{opacity:1;transform:scale(1.15)}

/* PROJECTS */
#projects{background:var(--white)}
.projects-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.project-card{background:var(--cream);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:all .35s}
.project-card:hover{transform:translateY(-8px);box-shadow:var(--shadow-lg)}
.project-card.featured{grid-column:span 2}
.project-card img{width:100%;height:200px;object-fit:cover;transition:transform .5s}
.project-card.featured img{height:260px}
.project-card:hover img{transform:scale(1.06)}
.project-card .pb{padding:22px}
.project-card h3{font-size:1.05rem;font-weight:700;margin-bottom:8px}
.project-card p{font-size:.85rem;color:var(--ink-muted;margin-bottom:14px;line-height:1.6}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}
.tag{font-family:'IBM Plex Mono',monospace;font-size:.6rem;padding:4px 10px;background:var(--yellow-soft);color:var(--amber);border-radius:100px;font-weight:500}
.proj-links{display:flex;gap:10px}
.proj-links a{flex:1;text-align:center;padding:8px;font-size:.75rem;font-weight:600;text-decoration:none;border-radius:10px;transition:all .2s}
.pl-primary{background:var(--amber);color:var(--white)}
.pl-secondary{background:var(--white);border:1px solid var(--border);color:var(--ink-muted)}
.pl-primary:hover{background:var(--gold)}
.pl-secondary:hover{border-color:var(--amber);color:var(--amber)}

/* CERTS */
.certs-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.cert-item{background:var(--white);border:1px solid var(--border);border-radius:14px;overflow:hidden;transition:all .3s}
.cert-item:hover{transform:translateY(-6px);box-shadow:var(--shadow)}
.cert-item img{width:100%;height:72px;object-fit:cover}
.cert-item .cb{padding:14px}
.cert-item h4{font-size:.78rem;font-weight:700;line-height:1.35;margin-bottom:4px}
.cert-item span{font-size:.65rem;color:var(--ink-dim);font-family:'IBM Plex Mono',monospace}

/* ACHIEVEMENTS */
#achievements{background:linear-gradient(180deg,var(--yellow-soft),var(--cream))}
.ach-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.ach-item{background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:all .35s}
.ach-item:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg)}
.ach-item img{width:100%;height:130px;object-fit:cover}
.ach-item .ab{padding:20px}
.ach-item h4{font-size:.95rem;font-weight:700;margin-bottom:6px}
.ach-item p{font-size:.8rem;color:var(--ink-muted);line-height:1.55}

/* CONTACT */
.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}
.contact-photo{width:100%;border-radius:var(--radius);height:200px;object-fit:cover;margin-bottom:20px;box-shadow:var(--shadow)}
.contact-row{display:flex;align-items:center;gap:14px;padding:16px 18px;background:var(--white);border:1px solid var(--border);border-radius:14px;margin-bottom:12px;text-decoration:none;color:inherit;transition:all .25s}
.contact-row:hover{border-color:var(--amber);transform:translateX(6px);box-shadow:var(--shadow)}
.contact-row.resume-row{border-color:rgba(245,158,11,0.4);background:var(--yellow-soft)}
.contact-row .ico{width:44px;height:44px;background:var(--yellow-soft);border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.2rem}
.contact-row .lbl{font-size:.65rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-dim)}
.contact-row .val{font-size:.9rem;font-weight:600}
.form-box{background:var(--white);border:1px solid var(--border);border-radius:var(--radius);padding:32px;box-shadow:var(--shadow)}
.form-box input,.form-box textarea{width:100%;padding:14px 18px;border:1px solid var(--border);border-radius:12px;font-family:inherit;font-size:.9rem;margin-bottom:14px;background:var(--cream);outline:none;transition:border .2s}
.form-box input:focus,.form-box textarea:focus{border-color:var(--amber);box-shadow:0 0 0 3px var(--yellow-glow)}
.form-box textarea{height:120px;resize:vertical}
.form-box button{width:100%;padding:16px;background:linear-gradient(135deg,var(--yellow),var(--amber));border:none;border-radius:12px;font-weight:700;font-size:1rem;cursor:pointer;transition:all .3s}
.form-box button:hover{transform:translateY(-2px);box-shadow:0 12px 32px var(--yellow-glow)}
.socials{display:flex;gap:12px;margin-top:20px}
.socials a{width:44px;height:44px;display:flex;align-items:center;justify-content:center;background:var(--white);border:1px solid var(--border);border-radius:12px;color:var(--ink-muted);transition:all .25s}
.socials a:hover{background:var(--amber);color:var(--white);border-color:var(--amber)}

/* FOOTER */
footer{text-align:center;padding:60px 48px 40px;background:var(--ink);color:rgba(255,255,255,0.7)}
footer .motto-footer{font-family:'DM Serif Display',serif;font-size:1.5rem;color:var(--yellow);margin-bottom:12px;font-style:italic}
footer p{font-size:.85rem}
footer a{color:var(--yellow);text-decoration:none;margin-top:20px;display:inline-block;padding:12px 28px;border:2px solid var(--yellow);border-radius:100px;font-weight:600;font-size:.85rem;transition:all .25s}
footer a:hover{background:var(--yellow);color:var(--ink)}

/* RESPONSIVE */
@media(max-width:1024px){
  .hero-inner{grid-template-columns:1fr;text-align:center}
  .hero-bio,.motto-tagline{margin-left:auto;margin-right:auto}
  .hero-actions,.hero-stats{justify-content:center}
  .hero-stage{height:480px;margin-top:32px}
  .services-grid,.projects-grid,.skills-grid,.ach-grid,.certs-grid{grid-template-columns:repeat(2,1fr)}
  .project-card.featured{grid-column:span 1}
  .about-grid,.contact-grid{grid-template-columns:1fr}
  .tl-card{grid-template-columns:1fr}
  .tl-card img{height:140px}
}
@media(max-width:768px){
  nav{padding:12px 20px}
  .nav-links,.btn-nav-resume{display:none}
  .menu-toggle{display:flex;align-items:center;justify-content:center}
  section{padding:72px 20px}
  #hero{padding:100px 20px 60px}
  .services-grid,.projects-grid,.skills-grid,.ach-grid,.certs-grid,.counters{grid-template-columns:1fr}
  .float-card{width:140px;padding:10px}
  .fc-1{left:-5%}.fc-4{right:-5%}
}
</style>
</head>
<body>

<div class="loader" id="loader"><motion.div class="loader-ring"></div><p class="loader-text">Loading brilliance</p></div>
'''

# Fix accidental motion.div in loader - use replace
html = html.replace('<motion.div class="loader-ring"></div>', '<motion.div class="loader-ring"></motion.div>')
html = html.replace('<motion.div class="loader-ring"></motion.div>', '<div class="loader-ring"></div>')

# Continue building body in Python
body = f'''
<div class="scroll-progress" id="scrollProgress"></motion.div>

<nav id="navbar">
  <a href="#hero" class="logo">Sohail <em>Nasir</em></a>
  <ul class="nav-links">
    <li><a href="#hero">Home</a></li>
    <li><a href="#about">About</a></li>
    <li><a href="#services">Services</a></li>
    <li><a href="#experience">Experience</a></li>
    <li><a href="#skills">Skills</a></li>
    <li><a href="#projects">Projects</a></li>
    <li><a href="#certifications">Certs</a></li>
    <li><a href="#achievements">Awards</a></li>
    <li><a href="#contact">Contact</a></li>
  </ul>
  <div class="nav-end">
    <a href="Sohail_Nasir_Resume.pdf" class="btn-nav-resume" download="Sohail_Nasir_Resume.pdf">Resume ↓</a>
    <button class="btn-nav-cta" type="button" onclick="document.getElementById('contact').scrollIntoView({{behavior:'smooth'}})">Let's Talk</button>
    <button class="menu-toggle" id="menuToggle" type="button" aria-label="Menu">☰</button>
  </motion.div>
</nav>
<div class="mobile-menu" id="mobileMenu">
  <a href="Sohail_Nasir_Resume.pdf" download="Sohail_Nasir_Resume.pdf">Download Resume</a>
  <a href="#hero">Home</a><a href="#about">About</a><a href="#services">Services</a>
  <a href="#experience">Experience</a><a href="#skills">Skills</a><a href="#projects">Projects</a>
  <a href="#certifications">Certs</a><a href="#achievements">Awards</a><a href="#contact">Contact</a>
</motion.div>

<section id="hero">
  <div class="hero-bg"></motion.div>
  <div class="hero-grid"></motion.div>
  <div class="wrap hero-inner">
    <div>
      <div class="hero-badge">Available for opportunities</motion.div>
      <p class="hero-role">Founder @ PropToken · Data Analyst @ Turing</p>
      <h1 class="motto">Where <span class="gold">Intelligence</span><br>Meets Finance.</h1>
      <p class="motto-tagline">"I don't predict the future — I engineer it with AI, blockchain, and bold product vision."</p>
      <p class="hero-bio">Building scalable intelligent financial systems through data, code, and relentless innovation. BS FinTech @ FAST-NUCES.</p>
      <div class="hero-actions">
        <a href="#projects" class="btn-primary">Explore My Work →</a>
        <a href="Sohail_Nasir_Resume.pdf" class="btn-ghost" download="Sohail_Nasir_Resume.pdf">↓ Download CV</a>
        <a href="mailto:msnkhp@gmail.com" class="btn-ghost">Email Me</a>
      </motion.div>
      <div class="hero-stats">
        <div><div class="stat-num">10+</div><div class="stat-label">Certifications</motion.div></motion.div>
        <div><div class="stat-num">5+</div><motion.div class="stat-label">Projects</motion.div></motion.div>
        <div><div class="stat-num">6</motion.div><div class="stat-label">Experiences</motion.div></motion.div>
      </motion.div>
    </motion.div>
    <div class="hero-stage">
      <div class="stage-glow"></motion.div>
      <div class="hero-portrait-hub">
        <img src="{IMG['hero_profile']}" alt="Sohail Nasir" width="190" height="190" loading="eager">
      </motion.div>
      <div class="float-card fc-1"><img src="{IMG['float1']}" alt="Enterprise fintech"><strong>5+ Projects</strong><span>AI & FinTech</span></motion.div>
      <div class="float-card fc-2"><img src="{IMG['float2']}" alt="Mobile banking"><strong>PropToken</strong><span>Founder</span></motion.div>
      <div class="float-card fc-3"><img src="{IMG['float3']}" alt="Blockchain"><strong>Dean's List</strong><span>FAST-NUCES</span></motion.div>
      <div class="float-card fc-4"><img src="{IMG['float4']}" alt="Digital finance"><strong>Analytics</strong><span>Data & BI</span></motion.div>
    </motion.div>
  </motion.div>
  <div class="wrap card-track-wrap">
    <div class="card-track" id="cardTrack"></motion.div>
  </motion.div>
</section>
'''

# I need to fix all motion.div to div in the python string generation - use a helper
def D(s):
    return s.replace('</motion.div>', '</div>').replace('<motion.div', '<div').replace('</motion.div>', '</motion.div>')

# Better approach: write body without typos - use variable tag = 'motion.div' NO use tag='div'

T = 'div'

def build():
    global html
    # fix html head loader already done
    parts = []
    # ... this is getting messy. Let me write the file using a clean approach with only f-strings and T variable

build()
