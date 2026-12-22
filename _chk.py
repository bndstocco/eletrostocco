# -*- coding: utf-8 -*-
p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()
keys = [
    'class="nav-cta" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener">Falar Agora</a>',
    '.process-grid{',
    '.audience-grid{',
    '.commit-layout{',
    '.faq-layout{',
    'id="lightbox"',
    'openLightbox',
    'id="como-funciona"',
    'id="atendimento"',
    'id="compromisso"',
    'id="duvidas"',
    'data-open-media',
    'spark',
]
for k in keys:
    print(('YES' if k in h else 'NO ') + ' | ' + k[:80])
