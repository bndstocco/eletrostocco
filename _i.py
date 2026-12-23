# -*- coding: utf-8 -*-
p=r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h=open(p,encoding='utf-8').read()

# CTA css/html
i=h.find('/* cta */')
print(h[i:i+900])
print('====')
i=h.find('<!-- CTA Final -->')
print(h[i:i+900])
print('====')
# safety html exists?
i=h.find('id="seguranca"')
print('seg idx', i)
if i!=-1:
    # show around
    s=max(0,h.rfind('<section',0,i))
    print(h[s:s+500])
