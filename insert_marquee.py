from pathlib import Path

p = Path(__file__).parent / "build_solar.py"
lines = p.read_text(encoding="utf-8").splitlines()
out = []
for i, line in enumerate(lines):
    if line.strip() == "ap('</motion></motion></section>')" or line.strip() == "ap('</div></motion></section>')":
        pass  # skip old
    if line.strip() == "ap('</div></div></section>')":
        out.append("    ap('</div></div>')")
        out.append('    ap(\'<div class="marquee-strip"><div class="marquee-inner">\')')
        out.append("    for w in ['FinTech', 'AI', 'Blockchain', 'PropToken', 'Data', 'Build', 'Innovate', 'FAST-NUCES', 'Turing', 'Product'] * 2:")
        out.append("        ap('<span>' + w + '</span>')")
        out.append("    ap('</div></div></section>')")
        continue
    out.append(line)
p.write_text("\n".join(out) + "\n", encoding="utf-8")
print("marquee inserted")
