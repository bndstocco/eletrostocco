p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()
start = h.find("<!-- FAQ -->")
end_marker = "</section>"
end = h.find(end_marker, start)
new_h = h[:start] + h[end+len(end_marker):]
open(p, "w", encoding="utf-8").write(new_h)
print("removed from index", start, "to", end)
