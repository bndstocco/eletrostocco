# -*- coding: utf-8 -*-
p=r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h=open(p,encoding="utf-8").read()

# panel list
i=h.find('<ul class="panel-list">')
j=h.find('</ul>', i)+5
print("===PANEL===")
print(h[i:j])

# problems
i=h.find('<div class="problems-grid">')
j=h.find('</div>\n\n      <div class="alert-banner reveal">', i)
if j == -1:
    j=h.find('<div class="alert-banner reveal">', i)
print("===PROBLEMS===")
print(h[i:j])

# hero actions
i=h.find('<div class="hero-actions reveal d3">')
j=h.find('</div>', h.find('</a>', h.find('</a>', i)+1)+1)+6
print("===HERO ACTIONS===")
print(h[i:j])
