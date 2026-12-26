import io

p = "assets/css/style.css"
s = io.open(p, encoding="utf-8").read()

old = """.hero{padding-block:clamp(30px,5vw,70px) clamp(40px,6.5vw,86px)}
.hero-grid{display:grid;gap:clamp(26px,4vw,54px);align-items:center}
@media (min-width:900px){
  .hero-grid{grid-template-columns:1fr 1.1fr}
}
"""
new = """.hero{padding-block:clamp(28px,4.4vw,62px) clamp(34px,5vw,64px)}
.hero-copy{max-width:44rem}
"""
assert old in s, "hero block not found"
s = s.replace(old, new)
s = s.replace(".hero-fig{position:relative;margin:0}", ".hero-fig{position:relative;margin:clamp(28px,4vw,48px) 0 0}")
io.open(p, "w", encoding="utf-8").write(s)
print("patched css")
