# -*- coding: utf-8 -*-
"""Download portfolio images locally (works when CDN is blocked)."""
import ssl
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)

# key -> unsplash url
URLS = {
    "about": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=900&h=600&fit=crop&q=85",
    "p1": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?w=800&h=500&fit=crop&q=85",
    "p2": "https://images.unsplash.com/photo-1611974789855-9c98aafeaa80?w=800&h=500&fit=crop&q=85",
    "p3": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&h=500&fit=crop&q=85",
    "p4": "https://images.unsplash.com/photo-1553877522-43269d4ea984?w=800&h=500&fit=crop&q=85",
    "p5": "https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?w=800&h=500&fit=crop&q=85",
    "p6": "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?w=800&h=500&fit=crop&q=85",
    "e1": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=240&fit=crop&q=80",
    "e2": "https://images.unsplash.com/photo-1639765487014-5c9539a88340?w=400&h=240&fit=crop&q=80",
    "e3": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=400&h=240&fit=crop&q=80",
    "e4": "https://images.unsplash.com/photo-1531482615713-2afd69097998?w=400&h=240&fit=crop&q=80",
    "e5": "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=400&h=240&fit=crop&q=80",
    "e6": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=400&h=240&fit=crop&q=80",
    "c1": "https://images.unsplash.com/photo-1639765487014-5c9539a88340?w=400&h=200&fit=crop&q=80",
    "c2": "https://images.unsplash.com/photo-1556740758-90de374c12ad?w=400&h=200&fit=crop&q=80",
    "c3": "https://images.unsplash.com/photo-1559526324-593bc073d938?w=400&h=200&fit=crop&q=80",
    "c4": "https://images.unsplash.com/photo-1552664730-d307ca884978?w=400&h=200&fit=crop&q=80",
    "c5": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=400&h=200&fit=crop&q=80",
    "c6": "https://images.unsplash.com/photo-1504384308090-4bfe963bd52d?w=400&h=200&fit=crop&q=80",
    "c7": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=400&h=200&fit=crop&q=80",
    "c8": "https://images.unsplash.com/photo-1642104701106-0f21be4d3ce0?w=400&h=200&fit=crop&q=80",
    "c9": "https://images.unsplash.com/photo-1544383835-bda2bc66a55d?w=400&h=200&fit=crop&q=80",
    "c10": "https://images.unsplash.com/photo-1519682337059-a94d519337bc?w=400&h=200&fit=crop&q=80",
    "ach1": "https://images.unsplash.com/photo-1523050854058-8df90110c9f0?w=600&h=300&fit=crop&q=80",
    "ach2": "https://images.unsplash.com/photo-1605810234510-95afadd734fa?w=600&h=300&fit=crop&q=80",
    "ach3": "https://images.unsplash.com/photo-1620712943543-004b2d4a7f6a?w=600&h=300&fit=crop&q=80",
    "ach4": "https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=600&h=300&fit=crop&q=80",
    "float1": "https://images.unsplash.com/photo-1486406146926-c627a92fd1ab?w=200&h=120&fit=crop&q=80",
    "float2": "https://images.unsplash.com/photo-1563986768609-322da13575f3?w=200&h=120&fit=crop&q=80",
    "float3": "https://images.unsplash.com/photo-1643240708086-0d47843a9dd0?w=200&h=120&fit=crop&q=80",
    "float4": "https://images.unsplash.com/photo-1579621970563-ebec7560ff3e?w=200&h=120&fit=crop&q=80",
}

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def svg_placeholder(key: str, w: int, h: int) -> str:
    colors = {
        "p1": ("#1a1a2e", "#facc15"), "p2": ("#16213e", "#f59e0b"),
        "p3": ("#0f3460", "#fde047"), "p4": ("#1b1b2f", "#fbbf24"),
        "p5": ("#2d2d44", "#eab308"), "p6": ("#1c1917", "#fcd34d"),
        "e1": ("#111827", "#facc15"), "e2": ("#1f2937", "#f59e0b"),
        "e3": ("#374151", "#fde047"), "e4": ("#1e293b", "#fbbf24"),
        "e5": ("#0f172a", "#eab308"), "e6": ("#18181b", "#fcd34d"),
        "c1": ("#292524", "#facc15"), "c2": ("#1c1917", "#f59e0b"),
        "c3": ("#44403c", "#fde047"), "c4": ("#1a1a2e", "#fbbf24"),
        "c5": ("#0c0a09", "#eab308"), "c6": ("#27272a", "#fcd34d"),
        "about": ("#030308", "#facc15"), "ach1": ("#1e1b4b", "#f59e0b"),
        "ach2": ("#312e81", "#fde047"), "ach3": ("#1e3a5f", "#fbbf24"),
        "ach4": ("#134e4a", "#eab308"),
    }
    bg, accent = colors.get(key, ("#0a0a0f", "#facc15"))
    label = key.upper().replace("_", " ")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" style="stop-color:{bg}"/><stop offset="100%" style="stop-color:{accent};stop-opacity:.35"/>
</linearGradient></defs>
<rect width="100%" height="100%" fill="url(#g)"/>
<circle cx="{w*0.75}" cy="{h*0.25}" r="{min(w,h)*0.2}" fill="{accent}" opacity=".25"/>
<text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" fill="{accent}" font-family="Arial,sans-serif" font-size="{min(w,h)//8}" font-weight="bold">{label}</text>
</svg>'''


def main():
  profile_src = Path(
      r"C:\Users\FAST\.cursor\projects\c-Users-FAST-Desktop-Portfolio\assets"
      r"\c__Users_FAST_AppData_Roaming_Cursor_User_workspaceStorage_d6fc5d53e7af254a33531a7c00367c46"
      r"_images_1777607726572ggggggggggg-3d08c52b-63df-4ba9-8e51-3be5428b0677.png"
  )
  if profile_src.exists():
      (IMG / "profile.png").write_bytes(profile_src.read_bytes())
      print("profile.png OK")

  for key, url in URLS.items():
    out = IMG / f"{key}.jpg"
    svg_out = IMG / f"{key}.svg"
    if out.exists() and out.stat().st_size > 5000:
      if svg_out.exists():
        svg_out.unlink()
      print("skip", key)
      continue
    try:
      req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
      data = urllib.request.urlopen(req, context=CTX, timeout=30).read()
      if len(data) > 1000:
        out.write_bytes(data)
        print("ok", key, len(data))
        continue
    except Exception as ex:
      print("fail", key, ex)
    # Picsum fallback (real photos, reliable CDN)
    wh = (800, 500) if key.startswith("p") else (400, 240) if key.startswith("e") else (400, 200)
    if key == "about":
      wh = (900, 600)
    if key.startswith("ach"):
      wh = (600, 300)
    if key.startswith("float"):
      wh = (200, 120)
    try:
      pu = f"https://picsum.photos/seed/sohail{key}/{wh[0]}/{wh[1]}.jpg"
      req = urllib.request.Request(pu, headers={"User-Agent": "Mozilla/5.0"})
      data = urllib.request.urlopen(req, context=CTX, timeout=30).read()
      if len(data) > 1000:
        out.write_bytes(data)
        if svg_out.exists():
          svg_out.unlink()
        print("picsum", key, len(data))
        continue
    except Exception as ex2:
      print("picsum fail", key, ex2)
    # SVG fallback
    wh = (800, 500) if key.startswith("p") else (400, 240) if key.startswith("e") else (400, 200)
    if key == "about":
      wh = (900, 600)
    if key.startswith("ach"):
      wh = (600, 300)
    svg_path = IMG / f"{key}.svg"
    svg_path.write_text(svg_placeholder(key, *wh), encoding="utf-8")
    print("svg", key)

  print("Done. Files:", len(list(IMG.iterdir())))


if __name__ == "__main__":
  main()
