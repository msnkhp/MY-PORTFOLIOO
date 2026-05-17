from pathlib import Path

p = Path(__file__).parent / "build_3d.py"
t = p.read_text(encoding="utf-8")
t = t.replace(
    'return "\\n".join(h).replace("<div class=", "<motion class>").replace("<motion class=", "<div class>").replace("</motion>", "")',
    'return "\\n".join(h)',
)
t = t.replace(
    'return "\\n".join(h).replace("<div class=", "<div class>").replace("<div class=", "<div class>").replace("</div>", "")',
    'return "\\n".join(h)',
)
# Fix broken CSS literal backslash-n
t = t.replace("\\n.ach-grid", "\n.ach-grid")
t = t.replace("{U[k]}", "{img(k)}")
t = t.replace("{U['a1']}", "{img('about')}")
p.write_text(t, encoding="utf-8")
print("ok")
