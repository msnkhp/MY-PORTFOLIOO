from pathlib import Path

MARQUEE_BLOCK = [
    "    ap('</div></div>')",
    "    ap('<motion class=\"marquee-strip\"><motion class=\"marquee-inner\">')",
    "    for w in ['FinTech', 'AI', 'Blockchain', 'PropToken', 'Data', 'Build', 'Innovate', 'FAST-NUCES', 'Turing', 'Product'] * 2:",
    "        ap('<span>' + w + '</span>')",
    "    ap('</div></div></section>')",
]
MARQUEE_BLOCK = [
    "    ap('</div></div>')",
    '    ap(\'<div class="marquee-strip"><motion class="marquee-inner">\')'.replace("motion", "div"),
    "    for w in ['FinTech', 'AI', 'Blockchain', 'PropToken', 'Data', 'Build', 'Innovate', 'FAST-NUCES', 'Turing', 'Product'] * 2:",
    "        ap('<span>' + w + '</span>')",
    "    ap('</div></div></section>')",
]

p = Path(__file__).parent / "build_solar.py"
lines = p.read_text(encoding="utf-8").splitlines()
out = []
i = 0
seen_marquee = False
while i < len(lines):
    if i + len(MARQUEE_BLOCK) <= len(lines) and lines[i : i + len(MARQUEE_BLOCK)] == MARQUEE_BLOCK:
        if not seen_marquee:
            out.extend(MARQUEE_BLOCK)
            seen_marquee = True
        else:
            out.append("    ap('</div></div></section>')")
        i += len(MARQUEE_BLOCK)
        continue
    out.append(lines[i])
    i += 1

text = "\n".join(out) + "\n"
text = text.replace(
    "    return html.replace(\"<div \", \"<div \").replace(\"</motion>\", \"</motion>\")",
    "    return html",
)
if "return html.replace" in text:
    text = text.replace(
        '    html = "\\n".join(b)\n    html = re.sub(r"</motion\\.motion>", "</div>", html)\n    html = html.replace("<motion ", "<div ").replace("</motion>", "</motion>")\n    return html.replace("<div ", "<div ").replace("</motion>", "</motion>")',
        '    return "\\n".join(b)',
    )

p.write_text(text, encoding="utf-8")
print("marquee blocks:", text.count("marquee-strip"), "seen:", seen_marquee)
