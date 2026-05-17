import re
from collections import Counter
from pathlib import Path

h = Path("sohail_nasir_portfolio.html").read_text(encoding="utf-8")
urls = re.findall(r'https://images\.unsplash\.com/[^"\']+', h)
for u, c in Counter(urls).most_common():
    if c > 1:
        print(c, u[:80])
print("total unsplash:", len(urls), "unique:", len(set(urls)))
