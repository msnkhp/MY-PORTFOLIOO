from pathlib import Path
p = Path("build_3d.py")
t = p.read_text(encoding="utf-8")
t = t.replace(
    '<section id="achievements" class="reveal">\\n<div class="section-head"><p class="eyebrow">Milestones</p><h2>Achievements</h2></div>\\n<div class="ach-grid">{ach_html()}</motion></motion>\\n</section>\\n\\n<section id="certifications" class="reveal">',
    '''<section id="achievements" class="reveal">
<div class="section-head"><p class="eyebrow">Milestones</p><h2>Achievements</h2></div>
<div class="ach-grid">{ach_html()}</div>
</section>

<section id="certifications" class="reveal">''',
)
t = t.replace(
    '<section id="achievements" class="reveal">\\n<div class="section-head"><p class="eyebrow">Milestones</p><h2>Achievements</h2></div>\\n<div class="ach-grid">{ach_html()}</div>\\n</section>\\n\\n<section id="certifications" class="reveal">',
    '''<section id="achievements" class="reveal">
<div class="section-head"><p class="eyebrow">Milestones</p><h2>Achievements</h2></motion>
<div class="ach-grid">{ach_html()}</div>
</section>

<section id="certifications" class="reveal">''',
)
# fix motion typos from above
t = t.replace("</motion>", "</div>").replace("<motion ", "<motion ")
t = t.replace("<motion ", "<" + "motion ").replace("<" + "motion ", "<" + "div ")
import re
t = re.sub(r"<motion\s", "<div ", t)
t = re.sub(r"</motion>", "</div>", t)
if "img{display:block" in t and "min-height" not in t:
    t = t.replace(
        "body{font-family:'Syne'",
        "img{display:block;max-width:100%;min-height:48px;object-fit:cover;background:rgba(250,204,21,.06)}\nbody{font-family:'Syne'",
    )
p.write_text(t, encoding="utf-8")
print("done")
