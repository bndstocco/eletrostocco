p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()
old = ".coverage-box{grid-template-columns:1.1fr .9fr;"
new = ".coverage-box{grid-template-columns:1fr;"
count = h.count(old)
print("found", count)
h = h.replace(old, new)
open(p, "w", encoding="utf-8").write(h)
