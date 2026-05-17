from pathlib import Path
import re

root = Path(__file__).parent
bs = (root / "build_solar.py").read_text(encoding="utf-8")
prefix_end = bs.find("\n\nhtml = r")
prefix = bs[:prefix_end]
head_start = bs.find("html = r'''") + len("html = r'''")
head_end = bs.find("</style>", head_start) + len("</style>")
head = bs[head_start:head_end] + "\n</head>\n<body>\n"
head = head.replace("--ink-muted;margin-bottom", "--ink-muted);margin-bottom")
fixes = """
IMG["ach_bronze"] = "https://images.unsplash.com/photo-1519682337059-a94d519337bc?w=600&h=300&fit=crop&q=80"
IMG["proj_prop"] = "https://images.unsplash.com/photo-1560520033-3a48ff1b3f1a?w=900&h=500&fit=crop&q=85"
IMG["ach_dean"] = "https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=600&h=300&fit=crop&q=80"
IMG["move1"] = "https://images.unsplash.com/photo-1559526324-593bc073d938?w=400&h=260&fit=crop&q=80"
"""
body = (root / "body_snippet.py").read_text(encoding="utf-8")
body = re.sub(
    r"def sanitize\(html\):.*?^def main\(\):",
    "def sanitize(html):\n    return html.replace(\"</motion>\", \"</motion>\").replace(\"<motion \", \"<div \")\n\ndef main():",
    body,
    count=1,
    flags=re.M | re.S,
)
# fix sanitize - motion closing tag is </motion> in file typo
body = body.replace(
    'return html.replace("</motion>", "</motion>").replace("<motion ", "<motion ")',
    'return html.replace("<motion ", "<div ").replace("</motion>", "</div>")',
)
gen = prefix + fixes + "\nHEAD_HTML = " + repr(head) + "\n\n" + body
(root / "gen.py").write_text(gen, encoding="utf-8")
print("gen.py lines", len(gen.splitlines()))
