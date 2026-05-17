from pathlib import Path

p = Path("build_3d.py")
lines = p.read_text(encoding="utf-8").splitlines()
out = []
i = 0
while i < len(lines):
    if lines[i].strip() == "def ach_html():":
        out.append(lines[i])
        out.append("    return \"\\n\".join(")
        out.append("        f'<article class=\"ach-card\" data-tilt>'")
        out.append("        f'<img src=\"{img(k)}\" alt=\"{t}\" loading=\"lazy\">'")
        out.append("        f'<motion class=\"ach-body\"><h4>{t}</h4><p>{d}</p></div></article>'")
        out.append("        for k, t, d in ACHIEVEMENTS")
        out.append("    )")
        i += 1
        while i < len(lines) and not lines[i].startswith("def skills_html"):
            i += 1
        continue
    out.append(lines[i])
    i += 1
text = "\n".join(out) + "\n"
text = text.replace("<motion class=", "<div class=")
p.write_text(text, encoding="utf-8")
print("ach_html fixed")
