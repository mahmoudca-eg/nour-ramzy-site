import io

p = "assets/css/style.css"
s = io.open(p, encoding="utf-8").read()

s = s.replace("  --gold:#a67c3d;\n", "  --gold:#8a6229;\n")

s = s.replace(
    ".hero-img::before{\n  content:\"\";position:absolute;inset:0;\n  transform:translate(-11px,11px);",
    ".hero-img::before{\n  content:\"\";position:absolute;inset:0;\n  transform:translate(-11px,11px);",
)

s += """
/* small screens: keep the offset frame inside the gutter */
@media (max-width:720px){
  .hero-img::before{transform:translate(-8px,8px)}
  .hero-fig figcaption{font-size:.8rem}
}
"""

io.open(p, "w", encoding="utf-8").write(s)
print("ok", "--gold:#8a6229" in s)
