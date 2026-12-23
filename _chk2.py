# -*- coding: utf-8 -*-
p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()
keys = [
    'Falar Agora</a>',
    'M22 16.92v3a2 2 0 0 1-2.18 2 19.79', # phone icon path
    'class="spark"',
    'Ver projetos',
    'data-open-media',
    'media-trigger',
    'id="lightbox"',
    'openLightbox',
    'id="como-funciona"',
    'id="atendimento"',
    'id="seguranca"',
    'id="atendimento-regiao"',
    'id="compromisso"',
    'id="dicas"',
    'id="duvidas"',
    'rel="icon"',
    '.process-grid{',
    '.safety-layout{',
    '.coverage-box{',
    '.tips-grid{',
    'work-card photo',
    'aspect-ratio:16/10',
    'aspect-ratio:4/5',
    'foto.jpeg',
    'video.mp4',
]
for k in keys:
    print(('Y' if k in h else 'N') + '  ' + k)
# nav area
i = h.find('class="nav-cta"')
print('---')
print(h[i:i+140].replace('\n',' ')[:140])
# count sections by id
import re
ids = re.findall(r'<section[^>]+id="([^"]+)"', h)
print('SECTION IDS:', ids)
