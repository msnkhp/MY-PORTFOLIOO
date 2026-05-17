# -*- coding: utf-8 -*-
"""Fix corrupted motion tags in build_solar.py and regenerate HTML."""
import re
from pathlib import Path

ROOT = Path(__file__).parent
p = ROOT / "build_solar.py"
t = p.read_text(encoding="utf-8")

# Fix tags: <motion -> <motion, </motion.div> -> </motion.div>
t = re.sub(r"<motion\s", "<" + "div ", t)
t = re.sub(r"</motion>", "</" + "div>", t)
t = re.sub(r"</motion\.motion>", "</" + "div>", t)
t = re.sub(r"</motion\.div>", "</" + "div>", t)

t = t.replace("TRACK * 2", "TRACK_LOOP")

t = re.sub(
    r"def track_cards_html\(\):.*?^def build_body\(\):",
    "def build_body():",
    t,
    count=1,
    flags=re.S | re.M,
)

old_return = '    return html.replace("<motion ", "<div ").replace("</motion>", "</div>")'
new_return = """    return re.sub(r"</motion\\.motion>", "</div>", html)"""
if old_return in t:
    t = t.replace(old_return, new_return)
elif "sanitize_html" not in t:
    t = t.replace(
        '    html = "\\n".join(b)\n    return',
        '    html = "\\n".join(b)\n    html = re.sub(r"</motion\\.motion>", "</div>", html)\n    html = html.replace("<motion ", "<div ").replace("</motion>", "</div>")\n    return',
    )

# Insert marquee after card track closes
if "marquee-strip" not in t:
    insert_after = "    ap('</div></div></section>')"
    marquee = """    ap('</div></div>')
    ap('<div class="marquee-strip"><div class="marquee-inner">')
    for w in ['FinTech', 'AI', 'Blockchain', 'PropToken', 'Data', 'Build', 'Innovate', 'FAST-NUCES', 'Turing', 'Product'] * 2:
        ap(f'<span>{w}</span>')
    ap('</div></motion></section>')"""
    marquee = marquee.replace("</motion>", "</div>")
    # find hero section end - the line before about section
    marker = "    ap('</motion></motion></section>')\n\n    ap('<section id=\"about\""
    marker2 = "    ap('</div></div></section>')\n\n    ap('<section id=\"about\""
    if marker2 in t:
        t = t.replace(
            marker2,
            marquee + "\n\n    ap('<section id=\"about\"",
            1,
        )

p.write_text(t, encoding="utf-8")
print("Fixed build_solar.py, motion tokens:", len(re.findall(r"motion", t)))

# Regenerate
import build_solar
build_solar.main()

# Post-fix HTML
for name in ("sohail_nasir_portfolio.html", "index.html"):
    h = (ROOT / name).read_text(encoding="utf-8")
    h = re.sub(r"</motion\.motion>", "</div>", h)
    h = re.sub(r"</motion\.div>", "</div>", h)
    h = h.replace("<motion ", "<div ").replace("</motion>", "</div>")
    (ROOT / name).write_text(h, encoding="utf-8")
    print("Patched", name)
