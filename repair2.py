from pathlib import Path

def expand(s):
    return s.replace("[[D]]", "<div").replace("[[/D]]", "</motion>").replace("[[/D]]", "</div>")

root = Path(__file__).parent
text = (root / "body_snippet.py").read_text(encoding="utf-8-sig")
text = text.replace("</motion>", "</div>").replace("<motion ", "<div ")
if "JS = " in text:
    text = text.split("JS = ")[0]

marker = '    return "\n".join(parts)'

extra = expand(r'''
    # --- ABOUT ---
    p('<section id="about" class="reveal">[[D]] class="wrap">')
    p('[[D]] class="section-eyebrow">About[[/D]]<h2 class="section-title">FinTech &amp; AI Builder</h2>')
    p('<p class="section-desc">I design intelligent financial products—from tokenized assets to LLM copilots.</p>')
    p('[[D]] class="about-grid">')
    p(f'  [[D]] class="about-photo"><img src="{IMG["about"]}" alt="Collaboration">[[D]] class="about-photo-badge"><strong>Sohail Nasir</strong><span>PropToken · Turing · FAST-NUCES</span>[[/D]][[/D]]')
    p('  [[D]]>')
    p('    <p>Founder of <strong>PropToken</strong> and engineer at <strong>Turing</strong>, I ship AI, analytics, and investor-grade UX.</p>')
    p('    [[D]] class="counters">')
    p('      [[D]] class="counter-box">[[D]] class="num" data-count="6" data-suffix="+">0[[/D]][[D]] class="lbl">Years[[/D]][[/D]]')
    p('      [[D]] class="counter-box">[[D]] class="num" data-count="40" data-suffix="+">0[[/D]][[D]] class="lbl">Shipped[[/D]][[/D]]')
    p('      [[D]] class="counter-box">[[D]] class="num" data-count="10">0[[/D]][[D]] class="lbl">Certs[[/D]][[/D]]')
    p('      [[D]] class="counter-box">[[D]] class="num" data-count="5">0[[/D]][[D]] class="lbl">Projects[[/D]][[/D]]')
    p('    [[/D]]')
    p(f'    [[D]] class="edu-card"><img src="{IMG["edu"]}" alt="FAST-NUCES"><[[D]] class="edu-body"><[[D]] class="edu-tag">Education[[/D]]<h3>BS Financial Technology</h3><p>FAST-NUCES</p>[[/D]][[/D]]')
    p('  [[/D]]')
    p('[[/D]]</section>')
''')

# botched edu line - simplify repair2
