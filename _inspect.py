# -*- coding: utf-8 -*-
p=r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h=open(p,encoding="utf-8").read()
# nav
i=h.find('class="nav-cta"')
print("===NAV===")
print(h[i:i+280])
# hero actions
i=h.find('class="hero-actions"')
print("===HERO ACTIONS===")
print(h[i:i+800])
# panel list
i=h.find('<ul class="panel-list">')
print("===PANEL===")
print(h[i:i+500])
# portfolio css
i=h.find('/* portfolio */')
j=h.find('/* why */', i)
print("===PORTFOLIO CSS===")
print(h[i:i+700])
# portfolio html
i=h.find('class="portfolio-grid"')
print("===PORTFOLIO HTML===")
print(h[i:i+1400])
# mobile block
i=h.find('@media (max-width: 680px){')
print("===MOBILE===")
print(h[i:i+900])
# check for spark
print("===CHECKS===")
print('spark_span=', '<span class="spark">' in h)
print('spark_css=', '.marquee-item .spark' in h)
print('media-trigger=', 'media-trigger' in h)
print('data-open-media=', 'data-open-media' in h)
print('class="media-open"', 'class="media-open"' in h)
print('id=como-funciona', 'id="como-funciona"' in h)
print('id=atendimento', 'id="atendimento"' in h)
print('id=compromisso', 'id="compromisso"' in h)
print('id=duvidas', 'id="duvidas"' in h)
print('safety-layout css', '.safety-layout{' in h)
print('coverage-box css', '.coverage-box{' in h)
print('tips-grid css', '.tips-grid{' in h)
print('favicon', 'rel="icon"' in h)
print('ver projetos', 'Ver projetos' in h)
print('nav has svg', 'width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92' in h[h.find('class="nav-cta"'):h.find('class="nav-cta"')+500])
