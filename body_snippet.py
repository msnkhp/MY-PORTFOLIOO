def build_track_cards():
    items = [
        ("PropToken", "move1", "Tokenized real estate"),
        ("FinSight AI", "move2", "LLM document intelligence"),
        ("PayFlow", "move3", "Payments analytics"),
        ("ChainAudit", "move4", "Smart contract tooling"),
        ("RiskPulse", "move5", "Credit scoring ML"),
        ("Investor Hub", "cert2", "Cap table UX"),
    ]
    out = []
    for title, key, desc in items * 2:
        out.append(
            f'<motion class="track-card"><img src="{IMG[key]}" alt="{title}">'
            f'<div class="tc-body"><h4>{title}</h4><p>{desc}</p></div></div>'
        )
    return "".join(out).replace('<motion class="track-card">', '<div class="track-card">')


def build_body():
    parts = []
    p = parts.append

    p('<div class="loader" id="loader"><div class="loader-ring"></motion><p class="loader-text">Loading brilliance</p></motion>')
    p('<div class="scroll-progress" id="scrollProgress"></motion>')

    p('<nav id="navbar">')
    p('  <a href="#hero" class="logo">Sohail <em>Nasir</em></a>')
    p('  <ul class="nav-links">')
    for href, label in [("#hero","Home"),("#about","About"),("#services","Services"),("#experience","Experience"),("#skills","Skills"),("#projects","Projects"),("#certifications","Certs"),("#achievements","Awards"),("#contact","Contact")]:
        p(f'    <li><a href="{href}">{label}</a></li>')
    p('  </ul>')
    p('  <div class="nav-end">')
    p(f'    <a href="{RESUME}" class="btn-nav-resume" download>Resume</a>')
    p('    <button class="btn-nav-cta" type="button" onclick="document.getElementById(\'contact\').scrollIntoView({behavior:\'smooth\'})">Let\'s Talk</button>')
    p('    <button class="menu-toggle" id="menuToggle" type="button" aria-label="Menu">&#9776;</button>')
    p('  </div></nav>')

    p('<div class="mobile-menu" id="mobileMenu">')
    p(f'  <a href="{RESUME}" download>Download Resume</a>')
    for href, label in [("#hero","Home"),("#about","About"),("#services","Services"),("#experience","Experience"),("#skills","Skills"),("#projects","Projects"),("#certifications","Certs"),("#achievements","Awards"),("#contact","Contact")]:
        p(f'  <a href="{href}">{label}</a>')
    p('</div>')

    p('<section id="hero">')
    p('  <div class="hero-bg"></motion><div class="hero-grid"></motion>')
    p('  <div class="wrap hero-inner">')
    p('    <div>')
    p('      <motion class="hero-badge">Available for opportunities</motion>')
    p('      <p class="hero-role">Founder @ PropToken &middot; Software Engineer @ Turing</p>')
    p('      <h1 class="motto">Where <span class="gold">Intelligence</span><br>Meets Finance.</h1>')
    p('      <p class="motto-tagline"><em>Engineering the future where AI, blockchain, and bold product vision reshape how capital moves.</em></p>')
    p('      <p class="hero-bio">FinTech &amp; AI builder shipping intelligent financial systems. BS FinTech @ FAST-NUCES.</p>')
    p('      <div class="hero-actions">')
    p('        <a href="#projects" class="btn-primary">Explore My Work</a>')
    p(f'        <a href="{RESUME}" class="btn-ghost" download>Download Resume</a>')
    p('        <a href="mailto:msnkhp@gmail.com" class="btn-ghost">Email Me</a>')
    p('      </motion>')
    p('      <div class="hero-stats">')
    p('        <div><div class="stat-num" data-count="10" data-suffix="+">0</div><div class="stat-label">Certifications</div></motion>')
    p('        <div><div class="stat-num" data-count="5" data-suffix="+">0</div><div class="stat-label">Projects</motion></motion>')
    p('        <div><div class="stat-num" data-count="6">0</div><div class="stat-label">Experiences</div></motion>')
    p('      </motion>')
    p('    </motion>')
    p('    <div class="hero-stage">')
    p('      <div class="stage-glow"></motion>')
    p('      <div class="hero-portrait-hub">')
    p(f'        <img src="{IMG["hero_profile"]}" alt="Sohail Nasir" width="190" height="190" loading="eager">')
    p('      </motion>')
    floats = [("fc-1","float1","5+ Projects","AI &amp; FinTech"),("fc-2","float2","PropToken","Founder"),("fc-3","float3","FAST-NUCES","FinTech BS"),("fc-4","float4","Turing","Engineer")]
    for cls, key, strong, span in floats:
        p(f'      <div class="float-card {cls}"><img src="{IMG[key]}" alt=""><strong>{strong}</strong><span>{span}</span></motion>')
    p('    </motion>')
    p('  </motion>')
    p('  <div class="wrap card-track-wrap"><div class="card-track" id="cardTrack">')
    p(build_track_cards())
    p('  </motion></motion>')
    p('</section>')

    return "\n".join(parts)

JS = "/**/"
def sanitize(html):
    return html
def main():
    pass
