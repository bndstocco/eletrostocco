# -*- coding: utf-8 -*-
import sys

p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()

def rep(old, new, label, required=True):
    global h
    if old not in h:
        print(("MISS: " if required else "skip: ") + label)
        return False
    h = h.replace(old, new, 1)
    print("ok: " + label)
    return True

# 1) Security/meta
if 'name="referrer"' not in h:
    rep(
        '  <meta name="description" content="Eletrostocco - Instalações elétricas com garantia em Passo Fundo e região. Atendimento 24h para residências e empresas. Orçamento gratuito.">',
        """  <meta name="description" content="Eletrostocco - Instalações elétricas com garantia em Passo Fundo e região. Atendimento 24h para residências e empresas. Orçamento gratuito.">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' https://images.unsplash.com data:; media-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com data:; script-src 'self' 'unsafe-inline'; connect-src 'self'; base-uri 'self'; form-action 'self'; object-src 'none'">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0D53BC">""",
        'security meta'
    )
else:
    print('ok: security meta')

# 2) noreferrer
if 'rel="noopener"' in h:
    n = h.count('rel="noopener"')
    h = h.replace('rel="noopener"', 'rel="noopener noreferrer"')
    print(f'ok: noreferrer ({n})')
else:
    print('ok: noreferrer')

# 3) Favicon
if 'rel="icon"' not in h:
    rep(
        '  <title>Eletrostocco | Instalações Elétricas com Garantia</title>',
        """  <title>Eletrostocco | Instalações Elétricas com Garantia</title>
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect rx='16' width='64' height='64' fill='%230D53BC'/%3E%3Cpath d='M36 10 16 36h14l-4 18 22-26H34z' fill='%23F5F7FA'/%3E%3C/svg%3E">""",
        'favicon'
    )
else:
    print('ok: favicon')

# 4) Nav CTA icon removal (if present)
nav_old = """        <a class="nav-cta" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener noreferrer">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.15 12.81 19.79 19.79 0 0 1 1.08 4.16 2 2 0 0 1 3.06 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
          Falar Agora
        </a>"""
nav_new = """        <a class="nav-cta" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener noreferrer">Falar Agora</a>"""
if nav_old in h:
    h = h.replace(nav_old, nav_new, 1)
    print('ok: nav icon removed')
else:
    # try without noreferrer (in case order different)
    nav_old2 = nav_old.replace('rel="noopener noreferrer"', 'rel="noopener"')
    if nav_old2 in h:
        h = h.replace(nav_old2, nav_new, 1)
        print('ok: nav icon removed (v2)')
    else:
        print('ok: nav icon already clean')

# 5) Hero CTA
if 'Ver projetos' not in h:
    rep(
        """            <a class="btn btn-outline" href="tel:+5554991649229">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.15 12.81 19.79 19.79 0 0 1 1.08 4.16 2 2 0 0 1 3.06 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
              (54) 99164-9229
            </a>""",
        """            <a class="btn btn-outline" href="#projetos">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6-10-6-10-6Z"/><circle cx="12" cy="12" r="2.8"/></svg>
              Ver projetos
            </a>""",
        'hero ver projetos'
    )
else:
    print('ok: ver projetos')

# 6) Marquee sparks
if '<span class="spark">&#9889;</span>' in h:
    h = h.replace('<span class="spark">&#9889;</span>', '')
    print('ok: sparks removed')
else:
    print('ok: sparks already gone')
h = h.replace('    .marquee-item .spark{color:var(--blue-bright);font-size:1rem;line-height:1}\n', '')
h = h.replace(
    '.marquee-track{display:flex;align-items:center;gap:28px;width:max-content;animation:marquee 32s linear infinite}',
    '.marquee-track{display:flex;align-items:center;gap:34px;width:max-content;animation:marquee 32s linear infinite}'
)

# 7) Panel icons (emoji -> SVG)
rep(
    """          <ul class="panel-list">
            <li><span class="ico" aria-hidden="true">&#9889;</span><span>Diagnóstico claro e solução na raiz do problema.</span></li>
            <li><span class="ico" aria-hidden="true">&#128737;</span><span>Segurança em primeiro lugar para sua família e seu patrimônio.</span></li>
            <li><span class="ico" aria-hidden="true">&#128295;</span><span>Do reparo urgente ao projeto completo, com capricho.</span></li>
          </ul>""",
    """          <ul class="panel-list">
            <li>
              <span class="ico" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
              </span>
              <span>Diagnóstico claro e solução na raiz do problema.</span>
            </li>
            <li>
              <span class="ico" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>
              </span>
              <span>Segurança em primeiro lugar para sua família e seu patrimônio.</span>
            </li>
            <li>
              <span class="ico" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>
              </span>
              <span>Do reparo urgente ao projeto completo, com capricho.</span>
            </li>
          </ul>""",
    'panel icons'
)

# 8) Problem icons: first two must be different
rep(
    """        <article class="problem-card reveal d1">
          <div class="p-icon">
            <svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 10-12h-7z"/></svg>
          </div>
          <h3>Queda de energia constante</h3>""",
    """        <article class="problem-card reveal d1">
          <div class="p-icon">
            <svg viewBox="0 0 24 24"><path d="M18.36 6.64a9 9 0 1 1-12.73 0"/><path d="M12 2v10"/></svg>
          </div>
          <h3>Queda de energia constante</h3>""",
    'problem icon 1'
)
# ensure second remains bolt (it already is a bolt variant)
rep(
    """        <article class="problem-card reveal d2">
          <div class="p-icon">
            <svg viewBox="0 0 24 24"><path d="m13 2-2 6h7l-8 14 2-8H5z"/></svg>
          </div>
          <h3>Curto-circuito</h3>""",
    """        <article class="problem-card reveal d2">
          <div class="p-icon">
            <svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 10-12h-7z"/></svg>
          </div>
          <h3>Curto-circuito</h3>""",
    'problem icon 2'
)

open(p, 'w', encoding='utf-8').write(h)
print('DONE-PART1')
