p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()
count = h.count("<span class=\"marquee-circle\"></span>")
print("circles found:", count)
h = h.replace("<span class=\"marquee-circle\"></span>", "")
open(p, "w", encoding="utf-8").write(h)
