# -*- coding: utf-8 -*-
"""Build Solar Luxe portfolio — white & yellow theme."""
import re
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "sohail_nasir_portfolio.html"
RESUME = "Sohail_Nasir_Resume.pdf"

# Each URL used exactly once (profile.png only in hero hub)
U = {
    "float1": "https://images.unsplash.com/photo-1486406146926-c627a92fd1ab?w=200&h=120&fit=crop&q=80",
    "float2": "https://images.unsplash.com/photo-1563986768609-322da13575f3?w=200&h=120&fit=crop&q=80",
    "float3": "https://images.unsplash.com/photo-1643240708086-0d47843a9dd0?w=200&h=120&fit=crop&q=80",
    "float4": "https://images.unsplash.com/photo-1579621970563-ebec7560ff3e?w=200&h=120&fit=crop&q=80",
    "track1": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=400&h=260&fit=crop&q=80",
    "track2": "https://images.unsplash.com/photo-1611974789855-9c98aafeaa80?w=400&h=260&fit=crop&q=80",
    "track3": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=400&h=260&fit=crop&q=80",
    "track4": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=260&fit=crop&q=80",
    "track5": "https://images.unsplash.com/photo-1566073771109-2b3e7e4b5c2e?w=400&h=260&fit=crop&q=80",
    "track6": "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?w=400&h=260&fit=crop&q=80",
    "about": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=800&h=1000&fit=crop&q=85",
    "edu": "https://images.unsplash.com/photo-1523050854058-8df90110c9f0?w=600&h=300&fit=crop&q=80",
    "svc1": "https://images.unsplash.com/photo-1620712943543-004b2d4a7f6a?w=600&h=400&fit=crop&q=80",
    "svc2": "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=600&h=400&fit=crop&q=80",
    "svc3": "https://images.unsplash.com/photo-1640833252417-8d6e1a5b0f3f?w=600&h=400&fit=crop&q=80",
    "svc4": "https://images.unsplash.com/photo-1543286386-713bdd548da4?w=600&h=400&fit=crop&q=80",
    "svc5": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=600&h=400&fit=crop&q=80",
    "svc6": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=600&h=400&fit=crop&q=80",
    "exp1": "https://images.unsplash.com/photo-1676299081847-824957de813?w=200&h=120&fit=crop&q=80",
    "exp2": "https://images.unsplash.com/photo-1518186285589-2f1639c9679c?w=200&h=120&fit=crop&q=80",
    "exp3": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=200&h=120&fit=crop&q=80",
    "exp4": "https://images.unsplash.com/photo-1531482615713-2afd69097998?w=200&h=120&fit=crop&q=80",
    "exp5": "https://images.unsplash.com/photo-1601597111151-95747bfed313?w=200&h=120&fit=crop&q=80",
    "exp6": "https://images.unsplash.com/photo-1521791136064-79806c041da6?w=200&h=120&fit=crop&q=80",
    "proj1": "https://images.unsplash.com/photo-1560520033-3a48ff1b3f1a?w=900&h=500&fit=crop&q=85",
    "proj2": "https://images.unsplash.com/photo-1642790551116-18e150f248e5?w=800&h=500&fit=crop&q=85",
    "proj3": "https://images.unsplash.com/photo-1504639727930-028694f7ebce?w=800&h=500&fit=crop&q=85",
    "proj4": "https://images.unsplash.com/photo-1553877522-43269d4ea984?w=800&h=500&fit=crop&q=85",
    "proj5": "https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=800&h=500&fit=crop&q=85",
    "proj6": "https://images.unsplash.com/photo-1488229290-4a1669918a1f?w=800&h=500&fit=crop&q=85",
    "cert1": "https://images.unsplash.com/photo-1639765487014-5c9539a88340?w=400&h=200&fit=crop&q=80",
    "cert2": "https://images.unsplash.com/photo-1556740758-90de374c12ad?w=400&h=200&fit=crop&q=80",
    "cert3": "https://images.unsplash.com/photo-1559526324-593bc073d938?w=400&h=200&fit=crop&q=80",
    "cert4": "https://images.unsplash.com/photo-1552664730-d307ca884978?w=400&h=200&fit=crop&q=80",
    "cert5": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=400&h=200&fit=crop&q=80",
    "cert6": "https://images.unsplash.com/photo-1504384308090-4bfe963bd52d?w=400&h=200&fit=crop&q=80",
    "cert7": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=400&h=200&fit=crop&q=80",
    "cert8": "https://images.unsplash.com/photo-1642104701106-0f21be4d3ce0?w=400&h=200&fit=crop&q=80",
    "cert9": "https://images.unsplash.com/photo-1544383835-bda2bc66a55d?w=400&h=200&fit=crop&q=80",
    "cert10": "https://images.unsplash.com/photo-1519682337059-a94d519337bc?w=400&h=200&fit=crop&q=80",
    "ach1": "https://images.unsplash.com/photo-1523240795612-9a054b0de644?w=600&h=300&fit=crop&q=80",
    "ach2": "https://images.unsplash.com/photo-1605810234510-95afadd734fa?w=600&h=300&fit=crop&q=80",
    "trackd1": "https://images.unsplash.com/photo-1557804506-761de3f3b265?w=400&h=260&fit=crop&q=80",
    "trackd2": "https://images.unsplash.com/photo-1526628953301-3e589a166b74?w=400&h=260&fit=crop&q=80",
    "trackd3": "https://images.unsplash.com/photo-1533750349088-cb971fc09553?w=400&h=260&fit=crop&q=80",
    "trackd4": "https://images.unsplash.com/photo-1551434678-e076c223a692?w=400&h=260&fit=crop&q=80",
    "trackd5": "https://images.unsplash.com/photo-1568998034531-4e25aeef66c0?w=400&h=260&fit=crop&q=80",
    "trackd6": "https://images.unsplash.com/photo-1573164713714-d95e436ab8d6?w=400&h=260&fit=crop&q=80",
    "ach3": "https://images.unsplash.com/photo-1639320548165-45e31efad12e?w=600&h=300&fit=crop&q=80",
    "ach4": "https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=600&h=300&fit=crop&q=80",
    "contact": "https://images.unsplash.com/photo-1556761175-5973dc0f32e7?w=800&h=400&fit=crop&q=85",
}

TRACK = [
    ("track1", "PropToken", "Real estate tokenization"),
    ("track2", "FinTrack 2.0", "Personal finance intelligence"),
    ("track3", "AI Blog Summariser", "LLM + Urdu translation"),
    ("track4", "FinDash Analytics", "Power BI & Tableau KPIs"),
    ("track5", "Hotel Management", "Full-stack operations"),
    ("track6", "More Building", "AI × FinTech next"),
]
TRACK_LOOP = TRACK + [
    ("trackd1", "Turing AI", "Training pipelines at scale"),
    ("trackd2", "Blockchain Labs", "Smart contract R&D"),
    ("trackd3", "Data Storytelling", "Executive dashboards"),
    ("trackd4", "Product Sprint", "Ship fast, learn faster"),
    ("trackd5", "FinTech Society", "Community & outreach"),
    ("trackd6", "Next Big Build", "AI × finance frontier"),
]

SERVICES = [
    ("svc1", "AI-Powered Solutions", "Intelligent apps, automation, chatbots, and OpenAI-powered platforms."),
    ("svc2", "FinTech Product Development", "Digital finance systems, analytics platforms, and blockchain products."),
    ("svc3", "Blockchain & Web3", "Smart contracts, tokenization, and decentralized workflows."),
    ("svc4", "Data Analytics & Dashboards", "Power BI, Tableau, SQL, and executive BI systems."),
    ("svc5", "Full-Stack Development", "React.js, Next.js, MongoDB, Tailwind, Supabase, and modern APIs."),
    ("svc6", "Product Strategy & Research", "Market research, user flows, and feasibility studies."),
]

EXPERIENCE = [
    ("exp1", "Turing", "Data Analyst – AI Trainer", "Mar 2026 – Present", "AI-driven data workflows and intelligent training pipelines."),
    ("exp2", "PropToken", "Founder", "May 2025 – Present", "Blockchain real estate tokenization and fractional ownership."),
    ("exp3", "Aurus Chain", "Product Development Executive", "Nov 2025 – Dec 2025", "Blockchain product concepts and feasibility studies."),
    ("exp4", "Nexium", "Web Development Intern", "Jul 2025 – Aug 2025", "AI apps with OpenAI APIs, React.js, and MongoDB."),
    ("exp5", "U Microfinance Bank", "Branchless Banking Intern", "Jun 2024 – Aug 2024", "Banking operations and reconciliation in regulated environment."),
    ("exp6", "Ufone 4G", "Segments & Product Intern", "Jul 2024", "Customer segmentation, churn, and CVM strategies."),
]

PROJECTS = [
    ("proj1", "PropToken", "Blockchain-powered real estate tokenization with fractional ownership.", ["Blockchain", "Solidity", "React.js"], True),
    ("proj2", "FinTrack 2.0", "Full-stack expense tracking and personal finance intelligence.", ["React.js", "MongoDB", "Analytics"], False),
    ("proj3", "AI Blog Summariser", "Live blog extraction with intelligent summaries and Urdu support.", ["OpenAI API", "React.js", "MongoDB"], False),
    ("proj4", "Financial Dashboard Analytics", "Interactive Power BI and Tableau executive dashboards.", ["Power BI", "Tableau", "SQL"], False),
    ("proj5", "Hotel Management System", "Booking, billing, reporting, and operational workflows.", ["Python", "SQL", "MongoDB"], False),
    ("proj6", "More Coming Soon", "Always building the next AI & FinTech innovation.", [], False, True),
]

CERTS = [
    ("cert1", "Blockchain Fundamentals", "101 Blockchains"),
    ("cert2", "Machine Learning with Python", "Cognitive Class"),
    ("cert3", "FinTech Masterclass", "CFTE"),
    ("cert4", "Deloitte Data Analytics", "Deloitte"),
    ("cert5", "AWS Solutions Architecture", "Amazon Web Services"),
    ("cert6", "Google Analytics", "Google"),
    ("cert7", "BCG GenAI", "Boston Consulting Group"),
    ("cert8", "Blockchain for Business", "Binance"),
    ("cert9", "SQL & Relational Databases", "IBM"),
    ("cert10", "AI for Beginners", "Microsoft"),
]

ACH = [
    ("ach1", "Multiple Dean's List Awards", "Academic excellence at FAST-NUCES across multiple semesters."),
    ("ach2", "Bronze Medal", "Outstanding performance and contribution at institutional level."),
    ("ach3", "Founder of PropToken", "Launched blockchain real estate tokenization from the ground up."),
    ("ach4", "Head of Marketing & Outreach", "FAST FinTech Society — campaigns, partnerships, growth."),
]

SKILLS = {
    "AI & Data": [("Python", 90), ("SQL", 85), ("Machine Learning", 75), ("Power BI", 80), ("Tableau", 78), ("Excel", 92)],
    "Web Dev": [("React.js", 85), ("Next.js", 78), ("TypeScript", 72), ("Tailwind CSS", 88), ("MongoDB", 80), ("APIs", 85)],
    "Blockchain": [("Solidity", 70), ("Smart Contracts", 72), ("Web3", 75), ("Tokenization", 80), ("FinTech", 82)],
    "Tools": [("GitHub", 90), ("Vercel", 85), ("Firebase", 75), ("OpenAI APIs", 80), ("Figma", 70)],
}

CSS = r"""
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
:root{--white:#fff;--cream:#fffdf5;--yellow:#facc15;--amber:#f59e0b;--gold:#eab308;--yellow-soft:#fef9c3;--yellow-glow:rgba(250,204,21,.35);--ink:#1c1917;--ink-muted:#57534e;--ink-dim:#a8a29e;--border:rgba(28,25,23,.08);--shadow:0 20px 60px rgba(28,25,23,.08);--shadow-lg:0 40px 100px rgba(245,158,11,.15);--radius:20px}
html{scroll-behavior:smooth}
body{font-family:'Plus Jakarta Sans',sans-serif;background:var(--cream);color:var(--ink);overflow-x:hidden;line-height:1.6}
img{display:block;max-width:100%}
a{color:inherit}
.loader{position:fixed;inset:0;z-index:10000;background:var(--white);display:flex;flex-direction:column;align-items:center;justify-content:center;transition:opacity .6s,visibility .6s}
.loader.hide{opacity:0;visibility:hidden;pointer-events:none}
.loader-ring{width:56px;height:56px;border:3px solid var(--yellow-soft);border-top-color:var(--amber);border-radius:50%;animation:spin .8s linear infinite}
.loader-text{margin-top:20px;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:3px;color:var(--amber);text-transform:uppercase}
@keyframes spin{to{transform:rotate(360deg)}}
.scroll-progress{position:fixed;top:0;left:0;height:3px;background:linear-gradient(90deg,var(--yellow),var(--amber));z-index:9999;width:0%;box-shadow:0 0 12px var(--yellow-glow)}
nav{position:fixed;top:0;left:0;right:0;z-index:1000;padding:14px 48px;display:flex;align-items:center;justify-content:space-between;transition:all .35s}
nav.scrolled{background:rgba(255,253,245,.92);backdrop-filter:blur(16px);box-shadow:0 4px 30px rgba(28,25,23,.06);padding:10px 48px}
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
#hero{min-height:100vh;position:relative;display:flex;flex-direction:column;justify-content:center;padding:120px 48px 80px;overflow:hidden}
.hero-bg{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 70% 20%,rgba(250,204,21,.18),transparent 55%),radial-gradient(ellipse 50% 40% at 10% 80%,rgba(245,158,11,.1),transparent 50%),linear-gradient(180deg,var(--white) 0%,var(--cream) 100%);z-index:0}
.hero-grid{position:absolute;inset:0;background-image:linear-gradient(rgba(28,25,23,.03) 1px,transparent 1px),linear-gradient(90deg,rgba(28,25,23,.03) 1px,transparent 1px);background-size:48px 48px;mask-image:linear-gradient(180deg,black,transparent 90%)}
.hero-inner{position:relative;z-index:2;max-width:1280px;margin:0 auto;width:100%;display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center}
.hero-badge{display:inline-flex;align-items:center;gap:8px;background:var(--white);border:1px solid var(--border);padding:8px 16px;border-radius:100px;font-family:'IBM Plex Mono',monospace;font-size:.65rem;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--amber);margin-bottom:24px;box-shadow:var(--shadow)}
.hero-badge::before{content:'';width:8px;height:8px;background:var(--amber);border-radius:50%;animation:blink 2s infinite}
@keyframes blink{0%,100%{opacity:1;box-shadow:0 0 8px var(--amber)}50%{opacity:.4}}
.motto{font-family:'DM Serif Display',serif;font-size:clamp(2.8rem,5.5vw,4.5rem);line-height:1.05;letter-spacing:-.02em;margin-bottom:8px;color:var(--ink)}
.motto .gold{background:linear-gradient(135deg,var(--amber),var(--yellow));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.motto-tagline{font-family:'DM Serif Display',serif;font-style:italic;font-size:clamp(1.05rem,2vw,1.45rem);color:var(--ink-muted);margin-bottom:28px;border-left:4px solid var(--yellow);padding-left:20px;max-width:540px}
.hero-role{font-family:'IBM Plex Mono',monospace;font-size:.75rem;letter-spacing:.1em;color:var(--ink-dim);margin-bottom:20px;text-transform:uppercase}
.hero-bio{font-size:1.05rem;color:var(--ink-muted);max-width:520px;margin-bottom:32px;line-height:1.75}
.hero-actions{display:flex;flex-wrap:wrap;gap:12px;margin-bottom:40px}
.btn-primary{display:inline-flex;align-items:center;gap:8px;padding:14px 28px;background:linear-gradient(135deg,var(--yellow),var(--amber));color:var(--ink);font-weight:700;font-size:.9rem;text-decoration:none;border-radius:14px;box-shadow:0 10px 30px var(--yellow-glow);transition:all .3s}
.btn-primary:hover{transform:translateY(-3px);box-shadow:0 16px 40px rgba(245,158,11,.4)}
.btn-ghost{padding:14px 28px;background:var(--white);border:2px solid var(--border);color:var(--ink);font-weight:600;font-size:.9rem;text-decoration:none;border-radius:14px;transition:all .3s}
.btn-ghost:hover{border-color:var(--amber);color:var(--amber);transform:translateY(-2px)}
.hero-stats{display:flex;gap:40px;padding-top:28px;border-top:1px solid var(--border);flex-wrap:wrap}
.stat-num{font-size:2rem;font-weight:800;color:var(--amber);line-height:1}
.stat-label{font-size:.7rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-dim);margin-top:4px}
.hero-stage{position:relative;height:min(620px,70vh);perspective:1200px}
.stage-glow{position:absolute;top:50%;left:50%;width:320px;height:320px;transform:translate(-50%,-50%);background:radial-gradient(circle,rgba(250,204,21,.25),transparent 70%);border-radius:50%;animation:pulse-glow 4s ease-in-out infinite}
@keyframes pulse-glow{0%,100%{transform:translate(-50%,-50%) scale(1)}50%{transform:translate(-50%,-50%) scale(1.08)}}
.hero-portrait-hub{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);z-index:5;width:200px;height:200px;border-radius:50%;padding:5px;background:linear-gradient(135deg,var(--yellow),var(--amber),#fde047);box-shadow:var(--shadow-lg)}
.hero-portrait-hub img{width:100%;height:100%;border-radius:50%;object-fit:cover;border:4px solid var(--white)}
.float-card{position:absolute;width:168px;background:var(--white);border:1px solid var(--border);border-radius:16px;padding:14px;box-shadow:var(--shadow);z-index:3;transition:box-shadow .3s,transform .3s}
.float-card:hover{box-shadow:var(--shadow-lg);z-index:10;transform:scale(1.04)}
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
.card-track-wrap{margin-top:0;overflow:hidden;mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);position:relative;z-index:2;max-width:1280px;margin-left:auto;margin-right:auto;padding:0 48px 0}
.card-track{display:flex;gap:20px;width:max-content;animation:track-scroll 32s linear infinite;padding:8px 0}
.card-track:hover{animation-play-state:paused}
@keyframes track-scroll{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.track-card{flex:0 0 280px;background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);transition:transform .35s,box-shadow .35s}
.track-card:hover{transform:translateY(-10px) scale(1.02);box-shadow:var(--shadow-lg)}
.track-card img{width:100%;height:140px;object-fit:cover}
.track-card .tc-body{padding:16px}
.track-card h4{font-size:.95rem;font-weight:700;margin-bottom:4px}
.track-card p{font-size:.75rem;color:var(--ink-muted)}
.marquee-strip{overflow:hidden;background:linear-gradient(90deg,var(--amber),var(--yellow),var(--amber));padding:14px 0;margin-top:24px;border-radius:12px;box-shadow:0 8px 32px var(--yellow-glow)}
.marquee-inner{display:flex;width:max-content;animation:marquee-run 28s linear infinite}
.marquee-inner span{flex:0 0 auto;padding:0 40px;font-family:'IBM Plex Mono',monospace;font-size:.72rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--ink);white-space:nowrap}
@keyframes marquee-run{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.cursor-glow{position:fixed;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle,rgba(250,204,21,.12),transparent 70%);pointer-events:none;z-index:1;transform:translate(-50%,-50%);transition:opacity .3s;opacity:0}
body.cursor-on .cursor-glow{opacity:1}
section{padding:100px 48px;position:relative}
.wrap{max-width:1280px;margin:0 auto}
.section-eyebrow{font-family:'IBM Plex Mono',monospace;font-size:.65rem;font-weight:500;letter-spacing:.2em;text-transform:uppercase;color:var(--amber);margin-bottom:12px;display:flex;align-items:center;gap:12px}
.section-eyebrow::before{content:'';width:32px;height:2px;background:linear-gradient(90deg,var(--yellow),var(--amber))}
.section-title{font-family:'DM Serif Display',serif;font-size:clamp(2rem,4vw,3rem);letter-spacing:-.02em;margin-bottom:16px;line-height:1.1}
.section-desc{font-size:1.05rem;color:var(--ink-muted);max-width:560px;margin-bottom:48px;line-height:1.75}
.highlight{color:var(--amber);font-weight:600}
.reveal{opacity:0;transform:translateY(32px);transition:opacity .7s cubic-bezier(.16,1,.3,1),transform .7s cubic-bezier(.16,1,.3,1)}
.reveal.visible{opacity:1;transform:none}
#about{background:var(--white)}
.about-grid{display:grid;grid-template-columns:1fr 1.1fr;gap:56px;align-items:start}
.about-photo{position:relative;border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow-lg)}
.about-photo img{width:100%;aspect-ratio:4/5;object-fit:cover}
.about-photo-badge{position:absolute;bottom:20px;left:20px;right:20px;background:rgba(255,255,255,.95);backdrop-filter:blur(12px);padding:18px 20px;border-radius:14px;border:1px solid var(--border)}
.about-photo-badge strong{display:block;font-size:1rem;margin-bottom:4px}
.about-photo-badge span{font-size:.8rem;color:var(--ink-muted)}
.about-text{font-size:1rem;color:var(--ink-muted);line-height:1.85}
.about-text p{margin-bottom:18px}
.counters{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-bottom:24px}
.counter-box{background:var(--cream);border:1px solid var(--border);border-radius:16px;padding:24px;text-align:center;transition:all .3s}
.counter-box:hover{border-color:var(--yellow);transform:translateY(-4px);box-shadow:var(--shadow)}
.counter-box .num{font-size:2.2rem;font-weight:800;color:var(--amber)}
.counter-box .lbl{font-size:.65rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-dim);margin-top:4px}
.edu-card{background:var(--cream);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden}
.edu-card img{width:100%;height:140px;object-fit:cover}
.edu-card .edu-body{padding:22px}
.edu-card .edu-tag{font-family:'IBM Plex Mono',monospace;font-size:.65rem;letter-spacing:.15em;text-transform:uppercase;color:var(--amber);margin-bottom:8px}
#services{background:linear-gradient(180deg,var(--cream),var(--yellow-soft) 40%,var(--cream))}
.services-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.service-card{background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:all .35s}
.service-card:hover{transform:translateY(-8px);box-shadow:var(--shadow-lg);border-color:rgba(245,158,11,.3)}
.service-card img{width:100%;height:160px;object-fit:cover}
.service-card .sb{padding:24px}
.service-card h3{font-size:1.1rem;font-weight:700;margin-bottom:8px}
.service-card p{font-size:.88rem;color:var(--ink-muted);line-height:1.65}
.timeline{position:relative;margin-top:48px}
.timeline::before{content:'';position:absolute;left:24px;top:0;bottom:0;width:2px;background:linear-gradient(180deg,var(--yellow),var(--amber),var(--yellow-soft))}
.tl-item{display:flex;gap:28px;margin-bottom:40px;position:relative;padding-left:8px}
.tl-dot{position:absolute;left:16px;top:28px;width:18px;height:18px;background:var(--amber);border:4px solid var(--cream);border-radius:50%;box-shadow:0 0 0 4px var(--yellow-glow);z-index:1}
.tl-card{flex:1;margin-left:48px;background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;display:grid;grid-template-columns:140px 1fr;transition:all .3s}
.tl-card:hover{box-shadow:var(--shadow);border-color:rgba(245,158,11,.25)}
.tl-card img{width:100%;height:100%;min-height:120px;object-fit:cover}
.tl-card .tl-body{padding:24px}
.tl-co{font-family:'IBM Plex Mono',monospace;font-size:.65rem;letter-spacing:.15em;text-transform:uppercase;color:var(--amber);margin-bottom:6px}
.tl-role{font-size:1.1rem;font-weight:700;margin-bottom:4px}
.tl-date{font-size:.8rem;color:var(--ink-dim);margin-bottom:10px}
.tl-desc{font-size:.88rem;color:var(--ink-muted);line-height:1.65}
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
.project-card p{font-size:.85rem;color:var(--ink-muted);margin-bottom:14px;line-height:1.6}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}
.tag{font-family:'IBM Plex Mono',monospace;font-size:.6rem;padding:4px 10px;background:var(--yellow-soft);color:var(--amber);border-radius:100px;font-weight:500}
.proj-links{display:flex;gap:10px}
.proj-links a{flex:1;text-align:center;padding:8px;font-size:.75rem;font-weight:600;text-decoration:none;border-radius:10px;transition:all .2s}
.pl-primary{background:var(--amber);color:var(--white)}
.pl-secondary{background:var(--white);border:1px solid var(--border);color:var(--ink-muted)}
.pl-primary:hover{background:var(--gold)}
.pl-secondary:hover{border-color:var(--amber);color:var(--amber)}
.certs-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.cert-item{background:var(--white);border:1px solid var(--border);border-radius:14px;overflow:hidden;transition:all .3s}
.cert-item:hover{transform:translateY(-6px);box-shadow:var(--shadow)}
.cert-item img{width:100%;height:72px;object-fit:cover}
.cert-item .cb{padding:14px}
.cert-item h4{font-size:.78rem;font-weight:700;line-height:1.35;margin-bottom:4px}
.cert-item span{font-size:.65rem;color:var(--ink-dim);font-family:'IBM Plex Mono',monospace}
#achievements{background:linear-gradient(180deg,var(--yellow-soft),var(--cream))}
.ach-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.ach-item{background:var(--white);border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;transition:all .35s}
.ach-item:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg)}
.ach-item img{width:100%;height:130px;object-fit:cover}
.ach-item .ab{padding:20px}
.ach-item h4{font-size:.95rem;font-weight:700;margin-bottom:6px}
.ach-item p{font-size:.8rem;color:var(--ink-muted);line-height:1.55}
.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}
.contact-photo{width:100%;border-radius:var(--radius);height:200px;object-fit:cover;margin-bottom:20px;box-shadow:var(--shadow)}
.contact-row{display:flex;align-items:center;gap:14px;padding:16px 18px;background:var(--white);border:1px solid var(--border);border-radius:14px;margin-bottom:12px;text-decoration:none;color:inherit;transition:all .25s}
.contact-row:hover{border-color:var(--amber);transform:translateX(6px);box-shadow:var(--shadow)}
.contact-row.resume-row{border-color:rgba(245,158,11,.4);background:var(--yellow-soft)}
.contact-row .ico{width:44px;height:44px;background:var(--yellow-soft);border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1rem;font-weight:700;color:var(--amber)}
.contact-row .lbl{font-size:.65rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-dim)}
.contact-row .val{font-size:.9rem;font-weight:600}
.form-box{background:var(--white);border:1px solid var(--border);border-radius:var(--radius);padding:32px;box-shadow:var(--shadow)}
.form-box label{display:block;font-size:.7rem;font-weight:600;text-transform:uppercase;letter-spacing:.06em;color:var(--ink-dim);margin-bottom:6px}
.form-box input,.form-box textarea{width:100%;padding:14px 18px;border:1px solid var(--border);border-radius:12px;font-family:inherit;font-size:.9rem;margin-bottom:14px;background:var(--cream);outline:none;transition:border .2s}
.form-box input:focus,.form-box textarea:focus{border-color:var(--amber);box-shadow:0 0 0 3px var(--yellow-glow)}
.form-box textarea{height:120px;resize:vertical}
.form-box button{width:100%;padding:16px;background:linear-gradient(135deg,var(--yellow),var(--amber));border:none;border-radius:12px;font-weight:700;font-size:1rem;cursor:pointer;transition:all .3s;color:var(--ink)}
.form-box button:hover{transform:translateY(-2px);box-shadow:0 12px 32px var(--yellow-glow)}
.socials{display:flex;gap:12px;margin-top:20px}
.socials a{width:44px;height:44px;display:flex;align-items:center;justify-content:center;background:var(--white);border:1px solid var(--border);border-radius:12px;color:var(--ink-muted);transition:all .25s}
.socials a:hover{background:var(--amber);color:var(--white);border-color:var(--amber)}
footer{text-align:center;padding:60px 48px 40px;background:var(--ink);color:rgba(255,255,255,.7)}
footer .motto-footer{font-family:'DM Serif Display',serif;font-size:clamp(1.2rem,3vw,1.6rem);color:var(--yellow);margin-bottom:12px;font-style:italic}
footer p{font-size:.85rem;margin-bottom:8px}
footer a{color:var(--yellow);text-decoration:none;margin-top:16px;display:inline-block;padding:12px 28px;border:2px solid var(--yellow);border-radius:100px;font-weight:600;font-size:.85rem;transition:all .25s}
footer a:hover{background:var(--yellow);color:var(--ink)}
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
.card-track-wrap{padding:0 20px}
.services-grid,.projects-grid,.skills-grid,.ach-grid,.certs-grid,.counters{grid-template-columns:1fr}
.float-card{width:140px;padding:10px}
.fc-1{left:-5%}.fc-4{right:-5%}
}
"""

JS = r"""
<script>
window.addEventListener('load',function(){setTimeout(function(){var l=document.getElementById('loader');if(l)l.classList.add('hide');},600);});
window.addEventListener('scroll',function(){var d=document.documentElement,p=(d.scrollTop/(d.scrollHeight-d.clientHeight))*100,sp=document.getElementById('scrollProgress');if(sp)sp.style.width=p+'%';var n=document.getElementById('navbar');if(n)n.classList.toggle('scrolled',window.scrollY>40);});
document.querySelectorAll('.reveal').forEach(function(el){new IntersectionObserver(function(es,o){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visible');o.unobserve(e.target);}});},{threshold:0.12}).observe(el);});
document.querySelectorAll('[data-count]').forEach(function(el){new IntersectionObserver(function(es,o){es.forEach(function(e){if(!e.isIntersecting)return;var t=+e.target.dataset.count,s=e.target.dataset.suffix||'',c=0,st=Math.max(1,Math.ceil(t/45)),id=setInterval(function(){c+=st;if(c>=t){c=t;clearInterval(id);}e.target.textContent=c+s;},30);o.unobserve(e.target);});},{threshold:0.5}).observe(el);});
var cg=document.createElement("div");cg.className="cursor-glow";document.body.appendChild(cg);document.body.classList.add("cursor-on");
document.addEventListener("mousemove",function(e){cg.style.left=e.clientX+"px";cg.style.top=e.clientY+"px";});
document.querySelectorAll('.float-card').forEach(function(card){card.addEventListener('mousemove',function(e){var r=card.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;card.style.transform='perspective(600px) rotateY('+x*12+'deg) rotateX('+(-y*12)+'deg) scale(1.04)';});card.addEventListener('mouseleave',function(){card.style.transform='';});});
var mt=document.getElementById('menuToggle'),mm=document.getElementById('mobileMenu');if(mt&&mm){mt.addEventListener('click',function(){mm.classList.toggle('open');});mm.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){mm.classList.remove('open');});});}
var f=document.getElementById('contactForm');if(f)f.addEventListener('submit',function(e){e.preventDefault();alert('Thank you! Sohail will reply at msnkhp@gmail.com.');f.reset();});
</script>
"""


def build_body():
    b = []
    ap = b.append

    ap('<div class="loader" id="loader"><div class="loader-ring"></div><p class="loader-text">Igniting Solar Luxe</p></div>')
    ap('<div class="scroll-progress" id="scrollProgress"></div>')

    ap('<nav id="navbar"><a href="#hero" class="logo">Sohail <em>Nasir</em></a><ul class="nav-links">')
    for h, l in [("#hero","Home"),("#about","About"),("#services","Services"),("#experience","Experience"),
                 ("#skills","Skills"),("#projects","Projects"),("#certifications","Certs"),("#achievements","Awards"),("#contact","Contact")]:
        ap(f'<li><a href="{h}">{l}</a></li>')
    ap(f'</ul><div class="nav-end"><a href="{RESUME}" class="btn-nav-resume" download="{RESUME}">Resume ↓</a>')
    ap('<button class="btn-nav-cta" type="button" onclick="document.getElementById(\'contact\').scrollIntoView({behavior:\'smooth\'})">Let\'s Talk</button>')
    ap('<button class="menu-toggle" id="menuToggle" type="button" aria-label="Menu">☰</button></div></nav>')
    ap(f'<div class="mobile-menu" id="mobileMenu"><a href="{RESUME}" download>Download Resume</a>')
    for h, l in [("#hero","Home"),("#about","About"),("#services","Services"),("#experience","Experience"),
                 ("#skills","Skills"),("#projects","Projects"),("#certifications","Certs"),("#achievements","Awards"),("#contact","Contact")]:
        ap(f'<a href="{h}">{l}</a>')
    ap('</div>')

    ap('<section id="hero"><div class="hero-bg"></div><div class="hero-grid"></div><div class="hero-inner"><div>')
    ap('<div class="hero-badge">Available for opportunities</div>')
    ap('<p class="hero-role">Founder @ PropToken · Data Analyst @ Turing</p>')
    ap('<h1 class="motto">Where <span class="gold">Intelligence</span><br>Meets Finance.</h1>')
    ap('<p class="motto-tagline">"I don\'t predict the future — I engineer it with AI, blockchain, and relentless product vision."</p>')
    ap('<p class="hero-bio">Building scalable intelligent financial systems through data, code, and innovation. BS FinTech @ FAST-NUCES · Islamabad.</p>')
    ap('<div class="hero-actions"><a href="#projects" class="btn-primary">Explore My Work →</a>')
    ap(f'<a href="{RESUME}" class="btn-ghost" download>↓ Download CV</a><a href="mailto:msnkhp@gmail.com" class="btn-ghost">Email Me</a></div>')
    ap('<div class="hero-stats">')
    for n, l, s in [("10","Certifications","+"),("5","Projects","+"),("6","Experiences","")]:
        ap(f'<div><div class="stat-num" data-count="{n}" data-suffix="{s}">0</div><div class="stat-label">{l}</div></div>')
    ap('</div></div><div class="hero-stage"><div class="stage-glow"></div><div class="hero-portrait-hub">')
    ap('<img src="images/profile.png" alt="Sohail Nasir" width="190" height="190" loading="eager"></div>')
    floats = [("fc-1","float1","5+ Projects","AI & FinTech"),("fc-2","float2","PropToken","Founder"),
              ("fc-3","float3","Dean's List","FAST-NUCES"),("fc-4","float4","Analytics","Data & BI")]
    for cls, k, t, s in floats:
        ap(f'<div class="float-card {cls}"><img src="{U[k]}" alt=""><strong>{t}</strong><span>{s}</span></div>')
    ap('</div></div><div class="card-track-wrap"><div class="card-track">')

    for key, title, desc in TRACK_LOOP:
        ap(f'<article class="track-card"><img src="{U[key]}" alt="{title}" loading="lazy"><div class="tc-body"><h4>{title}</h4><p>{desc}</p></div></article>')

    ap('</div></div>')
    ap('<div class="marquee-strip"><div class="marquee-inner">')
    for w in ['FinTech', 'AI', 'Blockchain', 'PropToken', 'Data', 'Build', 'Innovate', 'FAST-NUCES', 'Turing', 'Product'] * 2:
        ap('<span>' + w + '</span>')
    ap('</div></div></section>')

    ap('<section id="about" class="reveal"><div class="wrap"><div class="section-eyebrow">Who I Am</div>')
    ap('<h2 class="section-title">FinTech mind. Builder soul.</h2>')
    ap('<p class="section-desc">Student, founder, and engineer shaping the next wave of intelligent finance.</p><div class="about-grid">')
    ap(f'<div class="about-photo reveal"><img src="{U["about"]}" alt="Collaboration" loading="lazy">')
    ap('<div class="about-photo-badge"><strong>Sohail Nasir</strong><span>Bronze Medal · Dean\'s List · FAST FinTech Society</span></div></div><div>')
    ap('<div class="about-text reveal"><p>I\'m a <span class="highlight">FinTech student, AI enthusiast, and product builder</span> passionate about intelligent financial systems.</p>')
    ap('<p>Currently <span class="highlight">Data Analyst – AI Trainer at Turing</span> and <span class="highlight">Founder of PropToken</span> — blockchain real estate tokenization.</p>')
    ap('<p>Experience spans <span class="highlight">fintech, AI/ML, blockchain, product strategy, and full-stack development</span>.</p></div>')
    ap('<div class="counters reveal">')
    for n, l in [("10","Certifications"),("5","Projects"),("3","Dean's List"),("6","Experiences")]:
        ap(f'<div class="counter-box"><div class="num" data-count="{n}">0</div><div class="lbl">{l}</div></div>')
    ap(f'</div><div class="edu-card reveal"><img src="{U["edu"]}" alt="FAST campus" loading="lazy"><div class="edu-body">')
    ap('<div class="edu-tag">Education</div><strong>BS FinTech</strong><p style="margin-top:8px;color:var(--ink-muted);font-size:.9rem">FAST-NUCES — Islamabad, Pakistan</p></div></div></div></div></section>')

    ap('<section id="services" class="reveal"><div class="wrap"><div class="section-eyebrow">What I Do</div><h2 class="section-title">Services & Expertise</h2><div class="services-grid">')
    for k, t, d in SERVICES:
        ap(f'<div class="service-card"><img src="{U[k]}" alt="{t}" loading="lazy"><div class="sb"><h3>{t}</h3><p>{d}</p></div></div>')
    ap('</div></div></section>')

    ap('<section id="experience" class="reveal"><div class="wrap"><div class="section-eyebrow">Work History</div><h2 class="section-title">Professional Experience</h2><div class="timeline">')
    for k, co, role, dt, desc in EXPERIENCE:
        ap(f'<div class="tl-item"><div class="tl-dot"></div><div class="tl-card"><img src="{U[k]}" alt="{co}" loading="lazy"><div class="tl-body"><div class="tl-co">{co}</div><div class="tl-role">{role}</div><div class="tl-date">{dt}</div><p class="tl-desc">{desc}</p></div></div></div>')
    ap('</div></div></section>')

    ap('<section id="skills" class="reveal"><div class="wrap"><div class="section-eyebrow">Tech Stack</div><h2 class="section-title">Skills & Technologies</h2><div class="skills-grid">')
    for cat, rows in SKILLS.items():
        ap(f'<div class="skill-card"><h4>{cat}</h4>')
        for name, pct in rows:
            ap(f'<div class="skill-row"><span>{name}</span><div class="skill-bar"><i style="width:{pct}%"></i></div></div>')
        ap('</div>')
    ap('</div><div class="tech-strip reveal">')
    for icon in ["python","react","mongodb","typescript","nextjs","tailwindcss","figma","github","firebase"]:
        ap(f'<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/{icon}/{icon}-original.svg" alt="{icon}" width="36" height="36">')
    ap('</div></div></section>')

    ap('<section id="projects" class="reveal"><div class="wrap"><div class="section-eyebrow">Built by Me</div><h2 class="section-title">Featured Projects</h2><div class="projects-grid">')
    for item in PROJECTS:
        k, title, desc, tags, feat = item[0], item[1], item[2], item[3], item[4]
        soon = len(item) > 5 and item[5]
        cls = "project-card featured" if feat else "project-card"
        ap(f'<div class="{cls}"><img src="{U[k]}" alt="{title}" loading="lazy"><div class="pb"><h3>{title}</h3><p>{desc}</p>')
        if tags:
            ap('<div class="tags">' + "".join(f'<span class="tag">{t}</span>' for t in tags) + '</div>')
            ap('<div class="proj-links"><a href="https://github.com/msnkhp" class="pl-primary">GitHub</a><a href="#" class="pl-secondary">Live Demo</a></div>')
        elif soon:
            ap('<a href="https://github.com/msnkhp" class="pl-primary" style="display:inline-block;margin-top:8px;padding:10px 20px;border-radius:10px;text-decoration:none">View GitHub →</a>')
        ap('</div></div>')
    ap('</div></div></section>')

    ap('<section id="certifications" class="reveal"><div class="wrap"><div class="section-eyebrow">Credentials</div><h2 class="section-title">Certifications</h2><div class="certs-grid">')
    for k, name, issuer in CERTS:
        ap(f'<div class="cert-item"><img src="{U[k]}" alt="{name}" loading="lazy"><div class="cb"><h4>{name}</h4><span>{issuer}</span></div></div>')
    ap('</div></div></section>')

    ap('<section id="achievements" class="reveal"><div class="wrap"><div class="section-eyebrow">Milestones</div><h2 class="section-title">Key Achievements</h2><div class="ach-grid">')
    for k, title, desc in ACH:
        ap(f'<div class="ach-item"><img src="{U[k]}" alt="{title}" loading="lazy"><div class="ab"><h4>{title}</h4><p>{desc}</p></div></div>')
    ap('</div></div></section>')

    ap('<section id="contact" class="reveal"><div class="wrap"><div class="section-eyebrow">Get in Touch</div><h2 class="section-title">Let\'s Connect</h2><div class="contact-grid"><div>')
    ap(f'<img class="contact-photo" src="{U["contact"]}" alt="Contact" loading="lazy">')
    ap(f'<a class="contact-row resume-row" href="{RESUME}" download><div class="ico">CV</div><div><div class="lbl">Resume</div><div class="val">Download PDF →</div></div></a>')
    ap('<a class="contact-row" href="mailto:msnkhp@gmail.com"><div class="ico">@</div><div><div class="lbl">Email</div><div class="val">msnkhp@gmail.com</div></div></a>')
    ap('<a class="contact-row" href="tel:+923135793951"><div class="ico">P</div><div><div class="lbl">Phone</div><div class="val">+92-313-5793951</div></div></a>')
    ap('<a class="contact-row" href="https://www.linkedin.com/in/sohail-nasir-241352261/" target="_blank" rel="noopener"><div class="ico">in</div><div><div class="lbl">LinkedIn</div><div class="val">Profile →</div></div></a>')
    ap('<div class="socials"><a href="https://github.com/msnkhp" title="GitHub">GH</a></div></div>')
    ap('<div class="form-box"><form id="contactForm"><label>Name</label><input required><label>Email</label><input type="email" required><label>Message</label><textarea required></textarea><button type="submit">Send Message →</button></form></div></div></div></section>')

    ap('<footer><p class="motto-footer">Where Intelligence Meets Finance.</p><p>© 2026 Sohail Nasir · Islamabad, Pakistan</p>')
    ap(f'<a href="{RESUME}" download>Download Resume (PDF)</a></footer>')

    html = "\n".join(b)
    html = re.sub(r"</motion\.motion>", "</div>", html)
    html = html.replace("<motion ", "<div ").replace("</motion>", "</div>")
    return html.replace("<div ", "<div ").replace("</div>", "</div>")


def main():
    head = f"""<!DOCTYPE html>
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
<style>{CSS}</style>
</head>
<body>
"""
    full = head + build_body() + JS + "\n</body>\n</html>\n"
    OUT.write_text(full, encoding="utf-8")
    (ROOT / "index.html").write_text(full, encoding="utf-8")
    print("Built", OUT, "—", len(full.splitlines()), "lines")


if __name__ == "__main__":
    main()
