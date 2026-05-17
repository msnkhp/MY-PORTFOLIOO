from pathlib import Path

def fix_tags(s):
    s = s.replace("</motion>", "</motion>")
    s = s.replace("<motion ", "<div ")
    s = s.replace("</motion>", "</div>")
    return s

root = Path(__file__).parent
text = (root / "body_snippet.py").read_text(encoding="utf-8-sig")
# fix wrong closing tag </motion> -> </div>
text = text.replace("</motion>", "</div>")
text = text.replace("<motion ", "<motion ")
text = text.replace("<motion class", "<div class")
text = text.replace("<motion>", "<div>")

# inject sections before return in build_body
marker = '    return "\\n".join(parts)'
if marker not in text:
    marker = '    return "\n".join(parts)'

sections = r'''
    p('<section id="about" class="reveal"><motion class="wrap">')
    p('<motion class="section-eyebrow">About</motion><h2 class="section-title">FinTech &amp; AI Builder</h2>')
    p('<p class="section-desc">I design and ship intelligent financial products—from tokenized assets to LLM copilots—for founders and enterprises.</p>')
    p('<motion class="about-grid">')
    p(f'  <motion class="about-photo"><img src="{IMG["about"]}" alt="Team collaboration"><motion class="about-photo-badge"><strong>Sohail Nasir</strong><span>PropToken Founder · Turing Engineer</span></motion></motion>')
    p('  <motion>')
    p('    <p>I am a <span class="highlight">FinTech &amp; AI builder</span> with a BS in Financial Technology from <strong>FAST-NUCES</strong>. I founded <strong>PropToken</strong> to open tokenized real-estate investing with compliance-first UX.</p>')
    p('    <p>At <strong>Turing</strong>, I deliver production AI and analytics for global clients. I blend product strategy, data science, and full-stack engineering to launch systems that earn trust.</p>')
    p('    <motion class="counters">')
    p('      <motion class="counter-box"><motion class="num" data-count="6" data-suffix="+">0</motion><motion class="lbl">Years building</motion></motion>')
    p('      <motion class="counter-box"><motion class="num" data-count="40" data-suffix="+">0</motion><motion class="lbl">Features shipped</motion></motion>')
    p('      <motion class="counter-box"><motion class="num" data-count="10">0</motion><motion class="lbl">Certifications</motion></motion>')
    p('      <motion class="counter-box"><motion class="num" data-count="5">0</motion><motion class="lbl">Major projects</motion></motion>')
    p('    </motion>')
    p(f'    <motion class="edu-card reveal"><img src="{IMG["edu"]}" alt="FAST-NUCES campus"><motion class="edu-body"><motion class="edu-tag">Education</motion><h3>BS Financial Technology</h3><p>FAST-NUCES — algorithms, software engineering, and FinTech labs.</p></motion></motion>')
    p('  </motion>')
    p('</motion></section>')

    p('<section id="services" class="reveal"><motion class="wrap">')
    p('<motion class="section-eyebrow">Services</motion><h2 class="section-title">What I Build</h2>')
    p('<p class="section-desc">Six core ways I help teams ship faster with AI, data, and modern finance stacks.</p>')
    p('<motion class="services-grid">')
    services = [
        ("svc_ai", "AI &amp; Machine Learning", "Custom models, LLM integrations, and intelligent automation."),
        ("svc_fin", "FinTech Product Engineering", "Payments, lending, risk engines, and investor dashboards."),
        ("svc_chain", "Blockchain &amp; Web3", "Tokenization, smart contracts, and on-chain analytics."),
        ("svc_data", "Data Analytics &amp; BI", "Pipelines, forecasting, and executive dashboards."),
        ("svc_web", "Full-Stack Development", "React, Node, APIs, and cloud-native delivery."),
        ("svc_prod", "Product Strategy &amp; UX", "Discovery, prototyping, and conversion-focused design."),
    ]
    for key, title, desc in services:
        p(f'  <motion class="service-card reveal"><img src="{IMG[key]}" alt="{title}"><motion class="sb"><h3>{title}</h3><p>{desc}</p></motion></motion>')
    p('</motion></section>')
'''

sections = fix_tags(sections)
text = text.replace(marker, sections + "\n" + marker)
text = fix_tags(text)

# Replace stub JS and main
js_main = r'''
RESUME = "Sohail_Nasir_Resume.pdf"
LINKEDIN = "https://www.linkedin.com/in/sohail-nasir-241352261/"
GITHUB = "https://github.com/msnkhp"

JS = """
<script>
window.addEventListener('load',function(){setTimeout(function(){var l=document.getElementById('loader');if(l)l.classList.add('hide');},650);});
window.addEventListener('scroll',function(){var d=document.documentElement,p=(d.scrollTop/(d.scrollHeight-d.clientHeight))*100,sp=document.getElementById('scrollProgress');if(sp)sp.style.width=p+'%';var n=document.getElementById('navbar');if(n)n.classList.toggle('scrolled',window.scrollY>40);});
document.querySelectorAll('.reveal').forEach(function(el){new IntersectionObserver(function(es,o){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visible');o.unobserve(e.target);}});},{threshold:0.12}).observe(el);});
document.querySelectorAll('[data-count]').forEach(function(el){new IntersectionObserver(function(es,o){es.forEach(function(e){if(!e.isIntersecting)return;var t=+e.target.dataset.count,s=e.target.dataset.suffix||'',c=0,st=Math.max(1,Math.ceil(t/50)),id=setInterval(function(){c+=st;if(c>=t){c=t;clearInterval(id);}e.target.textContent=c+s;},25);o.unobserve(e.target);});},{threshold:0.5}).observe(el);});
var mt=document.getElementById('menuToggle'),mm=document.getElementById('mobileMenu');if(mt&&mm){mt.addEventListener('click',function(){mm.classList.toggle('open');});mm.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){mm.classList.remove('open');});});}
var f=document.getElementById('contactForm');if(f)f.addEventListener('submit',function(e){e.preventDefault();alert('Thank you! Sohail will reply at msnkhp@gmail.com.');f.reset();});
</script>
"""

def sanitize(html):
    return html.replace("<motion ", "<div ").replace("</motion>", "</motion>").replace("</motion>", "</div>")

def main():
    body = build_body()
    html = HEAD_HTML + sanitize(body) + JS + "\n</body>\n</html>\n"
    OUT.write_text(html, encoding="utf-8")
    print("Wrote", OUT, "lines:", len(html.splitlines()))

if __name__ == "__main__":
    main()
'''
js_main = js_main.replace("</motion>", "</motion>").replace("<motion ", "<div ").replace("</motion>", "</motion>")
js_main = js_main.replace("</motion>", "</motion>")
# proper fix for js_main sanitize line
js_main = js_main.replace('return html.replace("<motion ", "<motion ").replace("</motion>", "</motion>").replace("</motion>", "</div>")',
    'return html.replace("<motion ", "<div ").replace("</motion>", "</div>")')

if "JS = \"/**/\"" in text:
    text = text[:text.index('JS = "/**/"')] + js_main
else:
    text = text + js_main

text = fix_tags(text)
(root / "body_full.txt").write_text(text, encoding="utf-8")
print("body_full lines", len(text.splitlines()))
