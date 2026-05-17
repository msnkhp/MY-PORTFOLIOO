from pathlib import Path
import re
p = Path(__file__).parent / "gen.py"
t = p.read_text(encoding="utf-8")
t = re.sub(
    r"def fix\(lines\):.*?return out",
    'def fix(lines):\n    return [ln.replace("<motion ", "<motion ").replace("</motion>", "</motion>") for ln in lines]',
    t,
    count=1,
    flags=re.S,
)
t = t.replace(
    'return [ln.replace("<motion ", "<motion ").replace("</motion>", "</motion>") for ln in lines]',
    'return [ln.replace("<motion ", "<div ").replace("</motion>", "</div>") for ln in lines]',
)
# inject sections before return in build_body
ins = r'''
    p(L, '<section id="about" class="reveal"><div class="wrap"><motion class="section-eyebrow">About</motion><h2 class="section-title">FinTech &amp; AI Builder</h2><p class="section-desc">Founder of PropToken, engineer at Turing, graduate of FAST-NUCES.</p><div class="about-grid">')
    p(L, f'<div class="about-photo"><img src="{IMG["about"]}" alt="About"><div class="about-photo-badge"><strong>Sohail Nasir</strong><span>msnkhp@gmail.com</span></div></div>')
    p(L, '<div><p>I build <span class="highlight">intelligent financial systems</span>—tokenization, AI copilots, analytics, and full-stack product delivery.</p><motion class="counters"><div class="counter-box"><div class="num" data-count="6" data-suffix="+">0</div><div class="lbl">Years</div></div><div class="counter-box"><div class="num" data-count="40" data-suffix="+">0</motion><div class="lbl">Shipped</div></motion></motion></div></section>')
    p(L, '<section id="services" class="reveal"><div class="wrap"><div class="section-eyebrow">Services</div><h2 class="section-title">Six ways I help</h2><div class="services-grid">')
    for key, title, desc in [("svc_ai","AI &amp; ML","LLM and automation"),("svc_fin","FinTech engineering","Payments and risk"),("svc_chain","Blockchain","Tokenization"),("svc_data","Analytics","BI dashboards"),("svc_web","Full-stack","React and APIs"),("svc_prod","Product UX","Strategy and design")]:
        p(L, f'<div class="service-card"><img src="{IMG[key]}" alt="{title}"><div class="sb"><h3>{title}</h3><p>{desc}</p></div></div>')
    p(L, '</div></div></section>')
    p(L, '<section id="experience" class="reveal"><div class="wrap"><div class="section-eyebrow">Experience</div><h2 class="section-title">Career timeline</h2><div class="timeline">')
    jobs = [
        ("exp2","Founder &amp; CEO","PropToken","2023 — Present","Tokenized real-estate investment platform."),
        ("exp1","Software Engineer","Turing","2022 — Present","AI and full-stack delivery for global clients."),
        ("exp3","FinTech Lead","Contract","2021 — 2023","Payments, KYC, and mobile banking features."),
        ("exp4","AI Research Assistant","FAST-NUCES","2020 — 2021","NLP and credit risk prototypes."),
        ("exp5","Full-Stack Developer","Freelance","2019 — 2020","MERN dashboards and APIs."),
        ("exp6","Teaching Assistant","FAST-NUCES","2018 — 2019","Algorithms and software engineering labs."),
    ]
    for key, role, co, dt, desc in jobs:
        p(L, f'<div class="tl-item"><div class="tl-dot"></div><div class="tl-card"><img src="{IMG[key]}" alt=""><motion class="tl-body"><div class="tl-co">{co}</div><div class="tl-role">{role}</motion><div class="tl-date">{dt}</div><p class="tl-desc">{desc}</p></div></div></div>')
    p(L, '</div></div></section>')
    p(L, '<section id="skills" class="reveal"><div class="wrap"><div class="section-eyebrow">Skills</motion><h2 class="section-title">Capabilities</h2><div class="skills-grid">')
    cats = {
        "AI &amp; Data": [("Python",92),("LLMs",88),("SQL",90),("MLOps",78)],
        "FinTech": [("Payments",85),("Compliance",80),("Product",86),("Agile",88)],
        "Engineering": [("React",90),("Node",88),("AWS",82),("Design",84)],
        "Blockchain": [("Solidity",75),("Tokenization",82),("Web3",78),("Auditing",70)],
    }
    for cat, rows in cats.items():
        p(L, f'<div class="skill-card"><h4>{cat}</h4>')
        for name, pct in rows:
            p(L, f'<div class="skill-row"><span>{name}</span><div class="skill-bar"><i style="width:{pct}%"></i></div></div>')
        p(L, '</div>')
    p(L, '</div></div></section>')
    p(L, '<section id="projects" class="reveal"><div class="wrap"><div class="section-eyebrow">Projects</div><h2 class="section-title">Selected work</h2><div class="projects-grid">')
    projs = [("proj1","PropToken","Tokenized real estate",True),("proj2","FinSight AI","LLM finance docs",False),("proj3","PayFlow","Payments dashboard",False),("proj4","ChainAudit","Contract tooling",False),("proj5","RiskPulse","Credit ML",False),("proj6","Coming Soon","Next FinTech build",False)]
    for key, title, desc, feat in projs:
        fc = " project-card featured" if feat else " project-card"
        soon = " soon" if title == "Coming Soon" else ""
        p(L, f'<div class="{fc.strip()}{soon}"><img src="{IMG[key]}" alt="{title}"><div class="pb"><h3>{title}</h3><p>{desc}</p></div></div>')
    p(L, '</div></motion></section>')
    p(L, '<section id="certifications" class="reveal"><div class="wrap"><div class="section-eyebrow">Certifications</div><h2 class="section-title">10 credentials</h2><div class="certs-grid">')
    cert_names = ["Google Data Analytics","IBM AI Engineering","Meta Front-End","AWS Cloud Practitioner","Deep Learning","Blockchain Basics","Financial Markets Yale","Python for Everybody","Agile Jira","freeCodeCamp RWD"]
    for i, name in enumerate(cert_names, 1):
        p(L, f'<div class="cert-item"><img src="{IMG[f"cert{i}"]}" alt=""><div class="cb"><h4>{name}</h4><span>Verified</span></div></div>')
    p(L, '</div></div></section>')
    p(L, '<section id="achievements" class="reveal"><div class="wrap"><div class="section-eyebrow">Achievements</div><h2 class="section-title">Highlights</h2><div class="ach-grid">')
    for key, title, desc in [("ach1","PropToken Launch","Shipped tokenized property MVP."),("ach2","Turing Top Performer","Rated for delivery and depth."),("ach3","Dean\'s List","FAST-NUCES excellence."),("ach4","Hackathon Winner","FinTech AI prototype award.")]:
        p(L, f'<div class="ach-item"><img src="{IMG[key]}" alt=""><div class="ab"><h4>{title}</h4><p>{desc}</p></div></div>')
    p(L, '</div></div></section>')
    p(L, f'<section id="contact" class="reveal"><div class="wrap"><div class="section-eyebrow">Contact</div><h2 class="section-title">Let\'s build</h2><div class="contact-grid"><motion>')
    p(L, f'<img class="contact-photo" src="{IMG["contact"]}" alt="Contact"><a class="contact-row" href="mailto:{EMAIL}"><div class="ico">@</div><div><motion class="lbl">Email</div><div class="val">{EMAIL}</div></div></a>')
    p(L, f'<a class="contact-row" href="tel:{PHONE.replace(chr(45),"")}"><div class="ico">P</div><div><div class="lbl">Phone</div><div class="val">{PHONE}</div></div></a>')
    p(L, f'<a class="contact-row resume-row" href="{RESUME}" download><div class="ico">CV</div><div><div class="lbl">Resume</div><motion class="val">Download PDF</div></div></a>')
    p(L, f'<a class="contact-row" href="{LINKEDIN}" target="_blank" rel="noopener"><div class="ico">in</div><div><div class="lbl">LinkedIn</div><div class="val">Profile</div></div></a>')
    p(L, f'<a class="contact-row" href="{GITHUB}" target="_blank" rel="noopener"><motion class="ico">GH</div><div><div class="lbl">GitHub</div><div class="val">msnkhp</div></div></a>')
    p(L, '</div><div class="form-box"><form id="contactForm"><label>Name</label><input required><label>Email</label><input type="email" required><label>Message</label><textarea required></textarea><button type="submit">Send Message</button></form></div></div></div></section>')
    p(L, f'<footer><p class="motto-footer">Where Intelligence Meets Finance.</p><p>&copy; 2026 Sohail Nasir · FinTech &amp; AI Builder</p><a href="{RESUME}" download>Download Sohail_Nasir_Resume.pdf</a></footer>')
'''
ins = ins.replace("<motion ", "<div ").replace("</motion>", "</div>")
marker = '    build_track(L)'
if marker in t and 'id="about"' not in t:
    t = t.replace(marker, ins + "\n    " + marker)
p.write_text(t, encoding="utf-8")
print("patched gen.py")
