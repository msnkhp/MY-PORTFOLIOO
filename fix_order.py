from pathlib import Path
p = Path(__file__).parent / "gen.py"
lines = p.read_text(encoding="utf-8").splitlines()
# find indices
start_about = next(i for i,l in enumerate(lines) if "id=\"about\"" in l and "p(L," in l)
start_track = next(i for i,l in enumerate(lines) if "build_track(L)" in l)
end_footer = next(i for i,l in enumerate(lines) if "motto-footer" in l and "p(L," in l)
block = lines[start_about:end_footer+1]
# remove block from current position
new_lines = lines[:start_about] + lines[end_footer+1:]
# fix build_track indent in new_lines
for i,l in enumerate(new_lines):
    if "build_track(L)" in l:
        new_lines[i] = "    build_track(L)"
        track_close = i
        break
# insert block after hero section close line
close_hero = next(i for i,l in enumerate(new_lines) if "</section>" in l and i > track_close)
# find line with closing section after track - should be p(L, '</motion></motion></section>')
for i in range(track_close, len(new_lines)):
    if "card-track" in new_lines[i-1] if i else False:
        pass
close_idx = None
for i in range(track_close, min(track_close+5, len(new_lines))):
    if "</section>" in new_lines[i]:
        close_idx = i
        break
if close_idx is None:
    close_idx = track_close + 1
    new_lines.insert(close_idx, "    p(L, '</motion></motion></section>')")
final = new_lines[:close_idx+1] + block + new_lines[close_idx+1:]
# fix contact motion tag in block already in final
text = "\n".join(final) + "\n"
text = text.replace("<motion>", "<div>").replace('class="contact-grid"><motion>', 'class="contact-grid"><div>')
p.write_text(text, encoding="utf-8")
print("reordered", start_about, close_idx)
