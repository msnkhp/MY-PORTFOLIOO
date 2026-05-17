from pathlib import Path

tail = r'''
def build_html():
    hero_bg = photo(1920)
    float_imgs = [photo(400) for _ in range(4)]
    marquee_strip = [photo(520) for _ in range(12)] + [photo(520) for _ in range(12)]
    about_img = photo(800)
    service_imgs = [photo(480) for _ in range(6)]
    exp_imgs = [photo(560) for _ in range(6)]
    project_imgs = [photo(600) for _ in range(6)]
    cert_imgs = [photo(400) for _ in range(10)]
    ach_imgs = [photo(500) for _ in range(4)]
    contact_img = photo(700)

    L = []
    def a(x=""):
        L.append(x)

    a("<!DOCTYPE html>")
    a('<html lang="en">')
    a("<head>")
    a('<meta charset="UTF-8">')
    a('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
    a("<title>Sohail Nasir | FinTech &amp; AI Builder</title>")
    a('<meta name="description" content="Sohail Nasir - FinTech founder, AI builder, PropToken, Turing, FAST-NUCES.">')
    a('<link rel="preconnect" href="https://fonts.googleapis.com">')
    a('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>')
    a('<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
    a(build_css())
    a("</head>")
    a("<body>")
    a('<motion class="scroll-progress"></motion>')
    a('<div id="loader"><motion class="loader-ring"></motion><p>Loading portfolio</p></div>')
    return "\n".join(L)

def main():
    html = build_html() + build_js() + "\n</body>\n</html>\n"
    html = html.replace("<motion ", "<div ").replace("</motion>", "</div>")
    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT} ({len(html.splitlines())} lines)")

if __name__ == "__main__":
    main()
'''

# Fix motion placeholders to div via replace in main
tail = tail.replace("<motion ", "<div ").replace("</motion>", "</motion>")

p = Path(__file__).parent / "gen.py"
text = p.read_text(encoding="utf-8")
if "def build_html" not in text:
    p.write_text(text.rstrip() + "\n" + tail, encoding="utf-8")
    print("appended tail")
else:
    print("already has build_html")
