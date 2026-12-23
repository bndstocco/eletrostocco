# -*- coding: utf-8 -*-
import sys

p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()

def rep(old, new, label):
    global h
    if old not in h:
        print('MISS: ' + label)
        return False
    h = h.replace(old, new, 1)
    print('ok: ' + label)
    return True

# ---------- FAVICON ----------
if 'rel="icon"' not in h:
    rep(
        '  <title>Eletrostocco | Instalações Elétricas com Garantia</title>',
        """  <title>Eletrostocco | Instalações Elétricas com Garantia</title>
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect rx='16' width='64' height='64' fill='%230D53BC'/%3E%3Cpath d='M36 10 16 36h14l-4 18 22-26H34z' fill='%23F5F7FA'/%3E%3C/svg%3E">""",
        'favicon'
    )
else:
    print('ok: favicon')

# ---------- NAV CTA (no icon) ----------
if '>Falar Agora</a>' in h and 'M22 16.92v3a2 2 0 0 1-2.18 2 19.79' not in h[h.find('class="nav-cta"'):h.find('class="nav-cta"')+700]:
    print('ok: nav cta')
else:
    rep(
        """        <a class="nav-cta" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.15 12.81 19.79 19.79 0 0 1 1.08 4.16 2 2 0 0 1 3.06 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
          Falar Agora
        </a>""",
        """        <a class="nav-cta" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener">Falar Agora</a>""",
        'nav cta'
    )

# ---------- HERO CTA -> Ver projetos ----------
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
    print('ok: hero ver projetos')

# ---------- MARQUEE: remove spark icons ----------
if '<span class="spark">&#9889;</span>' in h:
    h = h.replace('<span class="spark">&#9889;</span>', '')
    print('ok: marquee sparks')
else:
    print('ok: marquee sparks (none)')
h = h.replace("""    .marquee-item .spark{color:var(--blue-bright);font-size:1rem;line-height:1}
""", "")
h = h.replace(
    """.marquee-track{display:flex;align-items:center;gap:28px;width:max-content;animation:marquee 32s linear infinite}""",
    """.marquee-track{display:flex;align-items:center;gap:34px;width:max-content;animation:marquee 32s linear infinite}"""
)

# ---------- PORTFOLIO CSS ----------
old_portfolio_css = r"""    /* portfolio */
    .portfolio{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
    .portfolio-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:24px}
    .work-card{background:rgba(21,26,33,.8);border:1px solid var(--line);border-radius:24px;overflow:hidden;transition:all var(--t)}
    .work-card:hover{transform:translateY(-6px);border-color:rgba(13,83,188,.35);box-shadow:0 24px 50px rgba(0,0,0,.3)}
    .work-media{position:relative;overflow:hidden;background:#0a0f16}
    .work-media img,.work-media video{width:100%;height:100%;object-fit:cover;display:block;transition:transform .7s ease,filter .5s ease;filter:saturate(.85) brightness(.82)}
    .work-card:hover .work-media img,.work-card:hover .work-media video{transform:scale(1.03);filter:saturate(1) brightness(.95)}
    .work-card.photo .work-media{aspect-ratio:4/5;max-height:620px}
    .work-card.video-card .work-media{aspect-ratio:9/12;max-height:620px}
    .work-overlay{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,17,22,.05) 0%,rgba(14,17,22,.15) 35%,rgba(14,17,22,.88) 100%);pointer-events:none}
    .work-badge{position:absolute;top:20px;left:20px;z-index:2;display:inline-flex;align-items:center;gap:8px;padding:10px 16px;background:rgba(14,17,22,.55);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.14);border-radius:999px;font-size:.75rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase}
    .work-badge .dot{width:7px;height:7px;background:var(--blue-bright);border-radius:50%;box-shadow:0 0 0 4px rgba(46,123,255,.2)}
    .work-caption{padding:24px 26px 28px}
    .work-caption .meta{font-size:.75rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#7EB2FF;margin-bottom:8px}
    .work-caption h3{font-family:'Sora',sans-serif;font-size:1.4rem;font-weight:700;margin-bottom:6px}
    .work-caption p{color:var(--muted);font-size:.92rem}
    .portfolio-cta{margin-top:32px;background:linear-gradient(135deg,rgba(13,83,188,.18),rgba(13,83,188,.05));border:1px solid rgba(13,83,188,.28);border-radius:20px;padding:28px 32px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
    .portfolio-cta h3{font-size:1.15rem;font-weight:800;margin-bottom:4px}
    .portfolio-cta p{color:var(--muted);font-size:.92rem}"""
new_portfolio_css = r"""    /* portfolio */
    .portfolio{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
    .portfolio-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;align-items:stretch}
    .work-card{background:rgba(21,26,33,.85);border:1px solid var(--line);border-radius:22px;overflow:hidden;transition:all var(--t);display:flex;flex-direction:column;min-width:0}
    .work-card:hover{transform:translateY(-5px);border-color:rgba(13,83,188,.35);box-shadow:0 20px 44px rgba(0,0,0,.28)}
    .work-media{position:relative;overflow:hidden;background:#0a0f16;aspect-ratio:16/10;cursor:pointer}
    .work-media img{width:100%;height:100%;object-fit:cover;object-position:center 30%;display:block;transition:transform .55s ease,filter .45s ease;filter:saturate(.88) brightness(.86)}
    .work-media video{width:100%;height:100%;object-fit:cover;object-position:center;display:block;background:#0a0f16;filter:saturate(.88) brightness(.86);transition:transform .55s ease,filter .45s ease}
    .work-card:hover .work-media img,.work-card:hover .work-media video{transform:scale(1.02);filter:saturate(1) brightness(.96)}
    .work-overlay{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,17,22,.04) 0%,rgba(14,17,22,.10) 35%,rgba(14,17,22,.72) 100%);pointer-events:none}
    .work-top{position:absolute;top:16px;left:16px;right:16px;z-index:2;display:flex;align-items:flex-start;justify-content:space-between;gap:12px;pointer-events:none}
    .work-badge{display:inline-flex;align-items:center;gap:8px;padding:9px 14px;background:rgba(14,17,22,.62);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.14);border-radius:999px;font-size:.72rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#F1F5F9}
    .work-badge .dot{width:7px;height:7px;background:var(--blue-bright);border-radius:50%;box-shadow:0 0 0 4px rgba(46,123,255,.2)}
    .work-type{display:inline-flex;align-items:center;gap:8px;padding:9px 13px;background:rgba(13,83,188,.82);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(124,178,255,.35);border-radius:999px;font-size:.7rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fff}
    .work-type svg{width:13px;height:13px;fill:currentColor;flex-shrink:0}
    .media-trigger{position:absolute;inset:0;z-index:3;display:grid;place-items:center;border:0;background:transparent;color:#fff;cursor:pointer}
    .media-trigger .play-ring{width:68px;height:68px;border-radius:22px;background:rgba(14,17,22,.52);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.2);display:grid;place-items:center;transition:all .25s ease;box-shadow:0 10px 30px rgba(0,0,0,.28)}
    .media-trigger:hover .play-ring,.work-media:hover .play-ring,.work-media:focus-within .play-ring{transform:scale(1.07);background:var(--blue);border-color:var(--blue-bright)}
    .media-trigger svg{width:26px;height:26px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .media-trigger.is-video svg{fill:currentColor;stroke:none;margin-left:3px}
    .media-hint{position:absolute;left:16px;bottom:16px;z-index:2;padding:9px 14px;background:rgba(14,17,22,.58);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.12);border-radius:10px;font-size:.72rem;font-weight:700;color:#e9eef5;pointer-events:none}
    .work-caption{padding:20px 22px 22px;display:flex;gap:16px;align-items:flex-start;justify-content:space-between}
    .work-caption .meta{font-size:.72rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#7EB2FF;margin-bottom:6px}
    .work-caption h3{font-family:'Sora',sans-serif;font-size:1.2rem;font-weight:700;margin-bottom:4px}
    .work-caption p{color:var(--muted);font-size:.88rem;line-height:1.7;max-width:420px}
    .work-action{display:inline-flex;align-items:center;gap:8px;padding:10px 14px;border-radius:10px;border:1px solid rgba(13,83,188,.35);background:rgba(13,83,188,.1);color:#9CC5FF;font-size:.78rem;font-weight:700;white-space:nowrap;cursor:pointer;transition:all .25s ease;flex-shrink:0}
    .work-action:hover{background:var(--blue);color:#fff;border-color:var(--blue)}
    .portfolio-cta{margin-top:28px;background:linear-gradient(135deg,rgba(13,83,188,.18),rgba(13,83,188,.05));border:1px solid rgba(13,83,188,.28);border-radius:20px;padding:26px 30px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
    .portfolio-cta h3{font-size:1.1rem;font-weight:800;margin-bottom:4px}
    .portfolio-cta p{color:var(--muted);font-size:.9rem}

    /* lightbox */
    .lightbox{position:fixed;inset:0;background:rgba(10,14,20,.9);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);z-index:400;display:none;align-items:center;justify-content:center;padding:24px}
    .lightbox.open{display:flex}
    .lightbox-inner{position:relative;width:min(1100px,100%);max-height:calc(100vh - 48px);display:flex;flex-direction:column;align-items:center;justify-content:center}
    .lightbox-media{max-width:100%;max-height:calc(100vh - 120px);display:flex;align-items:center;justify-content:center}
    .lightbox-media img,.lightbox-media video{max-width:100%;max-height:calc(100vh - 120px);width:auto;height:auto;display:block;border-radius:16px;box-shadow:0 24px 80px rgba(0,0,0,.55);background:#0a0f16}
    .lightbox-close{position:absolute;top:-10px;right:-10px;width:46px;height:46px;border-radius:14px;background:#1C232D;border:1px solid rgba(255,255,255,.14);color:#fff;display:grid;place-items:center;cursor:pointer;font-size:1.6rem;line-height:1;transition:all .2s ease;z-index:2}
    .lightbox-close:hover{background:var(--blue);border-color:var(--blue)}
    .lightbox-caption{margin-top:16px;text-align:center;color:#d7e1ee;font-size:.9rem;font-weight:600;padding:0 16px}"""
if old_portfolio_css in h:
    h = h.replace(old_portfolio_css, new_portfolio_css)
    print('ok: portfolio css')
elif '.media-trigger{' in h:
    print('ok: portfolio css already present')
else:
    print('MISS: portfolio css')

# ---------- PORTFOLIO HTML ----------
old_portfolio_html = r"""      <div class="portfolio-grid">
        <article class="work-card photo reveal d1">
          <div class="work-media">
            <img src="foto.jpeg" alt="Projeto elétrico realizado pela Eletrostocco em Passo Fundo" loading="lazy">
            <div class="work-overlay"></div>
            <div class="work-badge"><span class="dot"></span>Trabalho real</div>
          </div>
          <div class="work-caption">
            <p class="meta">Instalação</p>
            <h3>Quadro Elétrico</h3>
            <p>Passo Fundo, RS &bull; Execução com organização, segurança e acabamento profissional.</p>
          </div>
        </article>

        <article class="work-card video-card reveal d2">
          <div class="work-media">
            <video src="video.mp4" muted loop playsinline autoplay preload="metadata" aria-label="Vídeo de serviço elétrico realizado pela Eletrostocco"></video>
            <div class="work-overlay"></div>
            <div class="work-badge"><span class="dot"></span>Em campo</div>
          </div>
          <div class="work-caption">
            <p class="meta">Serviço em campo</p>
            <h3>Execução profissional</h3>
            <p>Atendimento ágil e solução feita do jeito certo, do início ao fim.</p>
          </div>
        </article>
      </div>"""
new_portfolio_html = r"""      <div class="portfolio-grid">
        <article class="work-card reveal d1">
          <div class="work-media" data-lightbox="image" data-src="foto.jpeg" data-caption="Quadro elétrico — instalação realizada em Passo Fundo, RS">
            <img src="foto.jpeg" alt="Projeto elétrico realizado pela Eletrostocco em Passo Fundo" loading="lazy">
            <div class="work-overlay"></div>
            <div class="work-top">
              <div class="work-badge"><span class="dot"></span>Trabalho real</div>
              <div class="work-type">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4" fill="#0a0f16"/></svg>
                Foto
              </div>
            </div>
            <button class="media-trigger" type="button" aria-label="Ampliar foto">
              <span class="play-ring">
                <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/><path d="M11 8v6M8 11h6"/></svg>
              </span>
            </button>
            <span class="media-hint">Clique para ampliar</span>
          </div>
          <div class="work-caption">
            <div>
              <p class="meta">Instalação</p>
              <h3>Quadro Elétrico</h3>
              <p>Execução organizada e segura em Passo Fundo, RS.</p>
            </div>
            <button class="work-action" type="button" data-open-media="image" data-src="foto.jpeg" data-caption="Quadro elétrico — instalação realizada em Passo Fundo, RS">Ver foto</button>
          </div>
        </article>

        <article class="work-card reveal d2">
          <div class="work-media" data-lightbox="video" data-src="video.mp4" data-caption="Serviço em campo — execução profissional Eletrostocco">
            <video src="video.mp4" muted loop playsinline autoplay preload="metadata" aria-label="Vídeo de serviço elétrico realizado pela Eletrostocco"></video>
            <div class="work-overlay"></div>
            <div class="work-top">
              <div class="work-badge"><span class="dot"></span>Em campo</div>
              <div class="work-type">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m23 7-7 5 7 5V7Z"/><rect x="1" y="5" width="15" height="14" rx="2" ry="2"/></svg>
                Vídeo
              </div>
            </div>
            <button class="media-trigger is-video" type="button" aria-label="Assistir vídeo">
              <span class="play-ring">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l11 7-11 7z"/></svg>
              </span>
            </button>
            <span class="media-hint">Clique para assistir</span>
          </div>
          <div class="work-caption">
            <div>
              <p class="meta">Serviço em campo</p>
              <h3>Execução profissional</h3>
              <p>Atendimento ágil e solução feita do jeito certo.</p>
            </div>
            <button class="work-action" type="button" data-open-media="video" data-src="video.mp4" data-caption="Serviço em campo — execução profissional Eletrostocco">Assistir</button>
          </div>
        </article>
      </div>"""
if old_portfolio_html in h:
    h = h.replace(old_portfolio_html, new_portfolio_html)
    print('ok: portfolio html')
elif 'data-open-media="image"' in h:
    print('ok: portfolio html already present')
else:
    print('MISS: portfolio html')

# ---------- SECTION CSS (add once) ----------
if '.process-grid{' not in h:
    extra_css = r"""
    /* process */
    .process{background:var(--ink);border-top:1px solid var(--line)}
    .process-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
    .step-card{background:linear-gradient(180deg,rgba(28,35,45,.78),rgba(21,26,33,.9));border:1px solid var(--line);border-radius:22px;padding:30px;position:relative;overflow:hidden;transition:all var(--t)}
    .step-card:hover{transform:translateY(-6px);border-color:rgba(13,83,188,.35);box-shadow:0 18px 40px rgba(0,0,0,.22)}
    .step-top{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:22px}
    .step-num{font-family:'Sora',sans-serif;font-size:.82rem;font-weight:800;color:#8CB8FF;letter-spacing:.12em}
    .step-icon{width:52px;height:52px;border-radius:16px;background:rgba(13,83,188,.14);border:1px solid rgba(13,83,188,.28);display:grid;place-items:center;color:#7EB2FF}
    .step-icon svg{width:24px;height:24px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .step-card h3{font-size:1.18rem;font-weight:700;margin-bottom:10px}
    .step-card p{color:var(--muted);font-size:.93rem;line-height:1.75}
    .step-line{position:absolute;left:30px;right:30px;bottom:0;height:3px;background:linear-gradient(90deg,var(--blue-bright),transparent);transform:scaleX(0);transform-origin:left;transition:transform .45s ease}
    .step-card:hover .step-line{transform:scaleX(1)}

    /* audience */
    .audience{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
    .audience-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
    .aud-card{background:rgba(21,26,33,.75);border:1px solid var(--line);border-radius:20px;padding:28px 24px;transition:all var(--t)}
    .aud-card:hover{transform:translateY(-6px);border-color:rgba(13,83,188,.32);background:rgba(28,35,45,.9)}
    .aud-icon{width:50px;height:50px;border-radius:14px;background:rgba(13,83,188,.12);border:1px solid rgba(13,83,188,.24);display:grid;place-items:center;color:#7EB2FF;margin-bottom:18px}
    .aud-icon svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .aud-card h3{font-size:1.05rem;font-weight:700;margin-bottom:8px}
    .aud-card p{color:var(--muted);font-size:.88rem;line-height:1.72}

    /* safety */
    .safety{background:var(--ink)}
    .safety-layout{display:grid;grid-template-columns:1.05fr .95fr;gap:28px;align-items:stretch}
    .safety-photo{position:relative;border-radius:26px;overflow:hidden;border:1px solid var(--line);min-height:420px;background:#0a0f16}
    .safety-photo img{width:100%;height:100%;object-fit:cover;object-position:center;filter:saturate(.7) brightness(.62);display:block}
    .safety-photo::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,17,22,.15) 0%,rgba(14,17,22,.45) 45%,rgba(14,17,22,.88) 100%)}
    .safety-photo-content{position:absolute;left:28px;right:28px;bottom:28px;z-index:2;max-width:520px}
    .safety-photo-content .kicker{display:inline-flex;align-items:center;gap:8px;padding:8px 14px;background:rgba(13,83,188,.2);border:1px solid rgba(13,83,188,.35);border-radius:999px;font-size:.72rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#A9CCFF;margin-bottom:16px}
    .safety-photo-content h3{font-family:'Sora',sans-serif;font-size:clamp(1.6rem,3vw,2.2rem);line-height:1.15;margin-bottom:10px}
    .safety-photo-content p{color:#d3dceb;line-height:1.75;font-size:.96rem}
    .safety-cards{display:grid;grid-template-columns:1fr;gap:16px}
    .safety-card{background:linear-gradient(180deg,rgba(28,35,45,.78),rgba(21,26,33,.9));border:1px solid var(--line);border-radius:20px;padding:24px;display:flex;gap:18px;align-items:flex-start}
    .safety-card .s-ico{width:46px;height:46px;min-width:46px;border-radius:14px;background:rgba(13,83,188,.14);border:1px solid rgba(13,83,188,.28);display:grid;place-items:center;color:#7EB2FF}
    .safety-card .s-ico svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .safety-card h3{font-size:1.02rem;font-weight:700;margin-bottom:6px}
    .safety-card p{color:var(--muted);font-size:.9rem;line-height:1.72}

    /* coverage */
    .coverage{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
    .coverage-box{background:linear-gradient(135deg,rgba(13,83,188,.16),rgba(13,83,188,.04));border:1px solid rgba(13,83,188,.28);border-radius:28px;padding:40px;display:grid;grid-template-columns:1.1fr .9fr;gap:34px;align-items:center}
    .coverage-points{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:26px}
    .coverage-point{display:flex;gap:12px;align-items:flex-start;padding:14px 16px;background:rgba(14,17,22,.35);border:1px solid rgba(255,255,255,.06);border-radius:14px}
    .coverage-point .cp-ico{width:28px;height:28px;min-width:28px;border-radius:8px;background:rgba(13,83,188,.2);display:grid;place-items:center;color:#8CB8FF;font-size:.8rem}
    .coverage-point span{font-size:.9rem;color:#dbe5f2;line-height:1.6}
    .coverage-map{background:linear-gradient(180deg,rgba(21,26,33,.9),rgba(14,17,22,.95));border:1px solid rgba(255,255,255,.08);border-radius:22px;padding:28px;position:relative;overflow:hidden;min-height:280px}
    .coverage-map::before{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(124,178,255,.18) 1px, transparent 1px);background-size:22px 22px;opacity:.45}
    .coverage-map .map-badge{display:inline-flex;align-items:center;gap:10px;padding:10px 16px;background:rgba(13,83,188,.18);border:1px solid rgba(13,83,188,.35);border-radius:999px;color:#A9CCFF;font-size:.76rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;position:relative}
    .coverage-map .map-badge .dot{width:8px;height:8px;border-radius:50%;background:#4ADE80;box-shadow:0 0 0 5px rgba(74,222,128,.12)}
    .coverage-map h3{font-family:'Sora',sans-serif;font-size:1.8rem;line-height:1.15;margin:20px 0 10px;position:relative}
    .coverage-map p{color:var(--muted);font-size:.94rem;line-height:1.75;max-width:320px;position:relative}
    .map-pin{position:absolute;right:28px;bottom:28px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 50% 50%, rgba(46,123,255,.35), rgba(46,123,255,.05) 60%, transparent 72%);display:grid;place-items:center}
    .map-pin::before,.map-pin::after{content:'';position:absolute;border-radius:50%;border:1px solid rgba(90,160,255,.35)}
    .map-pin::before{inset:18px}
    .map-pin::after{inset:36px}
    .map-pin svg{width:34px;height:34px;fill:#5AA0FF;filter:drop-shadow(0 8px 18px rgba(13,83,188,.55));position:relative;z-index:1}

    /* tips */
    .tips{background:var(--ink)}
    .tips-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
    .tip-card{background:linear-gradient(180deg,rgba(28,35,45,.78),rgba(21,26,33,.9));border:1px solid var(--line);border-radius:20px;padding:28px;transition:all var(--t)}
    .tip-card:hover{transform:translateY(-5px);border-color:rgba(13,83,188,.32)}
    .tip-icon{width:48px;height:48px;border-radius:14px;background:rgba(13,83,188,.14);border:1px solid rgba(13,83,188,.26);display:grid;place-items:center;color:#7EB2FF;margin-bottom:18px}
    .tip-icon svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .tip-card h3{font-size:1.05rem;font-weight:700;margin-bottom:10px;line-height:1.35}
    .tip-card p{color:var(--muted);font-size:.9rem;line-height:1.75}
    .tips-note{margin-top:28px;padding:20px 24px;background:rgba(13,83,188,.08);border:1px solid rgba(13,83,188,.22);border-radius:16px;display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap}
    .tips-note p{color:#d7e2ef;font-size:.93rem}
    .tips-note strong{color:#fff}

    /* commitments */
    .commitments{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
    .commit-layout{display:grid;grid-template-columns:0.95fr 1.05fr;gap:48px;align-items:start}
    .commit-panel{background:linear-gradient(180deg,rgba(28,35,45,.82),rgba(21,26,33,.94));border:1px solid rgba(255,255,255,.08);border-radius:28px;padding:34px;box-shadow:var(--shadow);position:relative;overflow:hidden}
    .commit-panel::before{content:'';position:absolute;top:-100px;right:-80px;width:240px;height:240px;background:radial-gradient(circle,rgba(13,83,188,.32),transparent 68%);pointer-events:none}
    .commit-list{list-style:none;display:flex;flex-direction:column}
    .commit-item{display:flex;gap:18px;padding:20px 0;border-bottom:1px solid var(--line)}
    .commit-item:last-child{border-bottom:none;padding-bottom:0}
    .commit-item:first-of-type{padding-top:0}
    .commit-ico{width:44px;height:44px;min-width:44px;border-radius:12px;background:rgba(13,83,188,.14);border:1px solid rgba(13,83,188,.28);display:grid;place-items:center;color:#7EB2FF}
    .commit-ico svg{width:20px;height:20px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .commit-item h3{font-size:1rem;font-weight:700;margin-bottom:5px}
    .commit-item p{color:var(--muted);font-size:.88rem;line-height:1.72}
    .commit-note{margin-top:28px;padding:20px 22px;background:rgba(13,83,188,.08);border:1px solid rgba(13,83,188,.22);border-radius:16px;display:flex;gap:14px;align-items:flex-start}
    .commit-note .n-ico{width:36px;height:36px;min-width:36px;border-radius:10px;background:rgba(13,83,188,.2);display:grid;place-items:center;color:#8CB8FF}
    .commit-note p{color:#d5deea;font-size:.9rem;line-height:1.7}
    .commit-note strong{color:#fff}

    /* faq */
    .faq{background:var(--ink)}
    .faq-layout{display:grid;grid-template-columns:0.9fr 1.1fr;gap:40px;align-items:start}
    .faq-list{display:flex;flex-direction:column;gap:14px}
    .faq-item{background:rgba(21,26,33,.78);border:1px solid var(--line);border-radius:18px;overflow:hidden;transition:border-color .25s ease, background .25s ease}
    .faq-item:hover{border-color:rgba(13,83,188,.28)}
    .faq-item.open{border-color:rgba(13,83,188,.4);background:rgba(28,35,45,.88)}
    .faq-q{width:100%;text-align:left;padding:22px 24px;display:flex;align-items:center;justify-content:space-between;gap:20px;font-weight:700;font-size:.98rem;line-height:1.5;color:var(--white);cursor:pointer}
    .faq-q span{flex:1}
    .faq-chev{width:34px;height:34px;min-width:34px;border-radius:10px;background:rgba(13,83,188,.12);border:1px solid rgba(13,83,188,.2);display:grid;place-items:center;color:#7EB2FF;transition:all .25s ease}
    .faq-chev svg{width:16px;height:16px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .25s ease}
    .faq-item.open .faq-chev{background:var(--blue);color:#fff;border-color:var(--blue)}
    .faq-item.open .faq-chev svg{transform:rotate(180deg)}
    .faq-a{max-height:0;overflow:hidden;transition:max-height .32s ease}
    .faq-a-inner{padding:0 24px 24px;color:var(--muted);font-size:.92rem;line-height:1.8;max-width:760px}
    .faq-aside{padding:10px 0}
    .faq-aside .section-head{margin-bottom:24px}
    .faq-contact-card{margin-top:28px;padding:24px;background:rgba(13,83,188,.08);border:1px solid rgba(13,83,188,.22);border-radius:18px}
    .faq-contact-card h3{font-size:1.05rem;font-weight:700;margin-bottom:8px}
    .faq-contact-card p{color:var(--muted);font-size:.9rem;line-height:1.7;margin-bottom:16px}
    .faq-contact-card a{color:#8CB8FF;font-weight:700}
    .faq-contact-card a:hover{color:#fff}
"""
    rep('    /* responsive */', extra_css + '    /* responsive */', 'extra css')
else:
    print('ok: extra css already present')

# ---------- RESPONSIVE ----------
h = h.replace(
"""@media (max-width: 1120px){
      .hero-grid,.services-layout,.why-layout{grid-template-columns:1fr}
      .hero{min-height:auto;padding-top:132px}
      .hero-panel{max-width:680px}
      .portfolio-grid{grid-template-columns:1fr 1fr}
    }""",
"""@media (max-width: 1120px){
      .hero-grid,.services-layout,.why-layout,.commit-layout,.faq-layout,.safety-layout,.coverage-box{grid-template-columns:1fr}
      .hero{min-height:auto;padding-top:132px}
      .hero-panel{max-width:680px}
      .portfolio-grid{grid-template-columns:1fr 1fr}
      .audience-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
    }""")

h = h.replace(
"""@media (max-width: 920px){
      .problems-grid,.reviews{grid-template-columns:1fr 1fr}
      .portfolio-grid{grid-template-columns:1fr}
      .work-card.photo .work-media,.work-card.video-card .work-media{max-height:560px}
      .cta-box{flex-direction:column;align-items:flex-start;padding:44px 32px}
      .cta-actions{min-width:0;width:100%}
      .nav-links,.nav-cta{display:none}
      .menu-toggle{display:inline-flex}
      .nav.open .nav-links{
        display:flex;flex-direction:column;align-items:flex-start;
        position:absolute;top:calc(100% + 14px);left:24px;right:24px;
        background:rgba(21,26,33,.96);backdrop-filter:blur(18px);
        border:1px solid var(--line);border-radius:18px;padding:22px;gap:16px;
        box-shadow:var(--shadow);
      }
      .nav.open .nav-cta{
        display:inline-flex;position:absolute;
        top:calc(100% + 14px + var(--menu-h, 220px) + 12px);left:24px;right:24px;justify-content:center;
      }
    }""",
"""@media (max-width: 920px){
      .problems-grid,.reviews,.process-grid,.tips-grid{grid-template-columns:1fr 1fr}
      .portfolio-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:16/10}
      .safety-photo{min-height:340px}
      .cta-box{flex-direction:column;align-items:flex-start;padding:44px 32px}
      .cta-actions{min-width:0;width:100%}
      .nav-links,.nav-cta{display:none}
      .menu-toggle{display:inline-flex}
      .nav.open .nav-links{
        display:flex;flex-direction:column;align-items:flex-start;
        position:absolute;top:calc(100% + 14px);left:24px;right:24px;
        background:rgba(21,26,33,.96);backdrop-filter:blur(18px);
        border:1px solid var(--line);border-radius:18px;padding:22px;gap:16px;
        box-shadow:var(--shadow);
      }
      .nav.open .nav-cta{
        display:inline-flex;position:absolute;
        top:calc(100% + 14px + var(--menu-h, 220px) + 12px);left:24px;right:24px;justify-content:center;
      }
    }""")

h = h.replace(
"""@media (max-width: 680px){
      .container{width:min(1200px,calc(100% - 40px))}
      .hero h1{font-size:2.55rem}
      .hero-lead{font-size:1rem}
      .hero-actions{flex-direction:column;align-items:stretch}
      .btn{justify-content:center}
      .panel-stats{grid-template-columns:1fr;gap:10px}
      .stat{display:flex;align-items:center;justify-content:space-between;text-align:left;padding:16px 18px}
      .stat-value{margin-bottom:0}
      .problems-grid,.reviews,.why-badges{grid-template-columns:1fr}
      .alert-banner{padding:24px}
      .alert-left{flex-direction:column;gap:12px}
      .service-card{padding:22px;gap:16px;flex-wrap:wrap}
      .service-arrow{display:none}
      .why-panel{padding:28px}
      .why-panel blockquote{font-size:1.2rem}
      .footer-bottom{flex-direction:column;align-items:flex-start}
      .btn-white{width:100%;justify-content:center}
    }""",
"""@media (max-width: 680px){
      .container{width:min(1200px,calc(100% - 40px))}
      .section-pad{padding:64px 0}
      .section-head{margin-bottom:32px}
      .hero{padding:122px 0 44px;min-height:auto}
      .hero h1{font-size:2.55rem;margin-bottom:20px}
      .hero-lead{font-size:1rem;margin-bottom:28px}
      .hero-actions{flex-direction:column;align-items:stretch;margin-bottom:28px;gap:12px}
      .btn{justify-content:center}
      .panel-stats{grid-template-columns:1fr;gap:10px}
      .stat{display:flex;align-items:center;justify-content:space-between;text-align:left;padding:16px 18px}
      .stat-value{margin-bottom:0}
      .problems-grid,.reviews,.why-badges,.process-grid,.audience-grid,.coverage-points,.tips-grid{grid-template-columns:1fr}
      .alert-banner{padding:24px}
      .alert-left{flex-direction:column;gap:12px}
      .service-card{padding:22px;gap:16px;flex-wrap:wrap}
      .service-arrow{display:none}
      .work-media{aspect-ratio:4/3.2}
      .work-top{top:14px;left:14px;right:14px}
      .work-caption{padding:20px;flex-direction:column;align-items:flex-start}
      .work-action{width:100%;justify-content:center}
      .portfolio-cta{padding:22px;margin-top:22px}
      .safety-photo{min-height:300px}
      .safety-photo-content{left:22px;right:22px;bottom:22px}
      .coverage-box{padding:24px}
      .commit-panel{padding:26px}
      .why-panel{padding:28px}
      .why-panel blockquote{font-size:1.2rem}
      .cta-section{padding:34px 0 72px}
      .cta-box{padding:34px 24px}
      .footer{padding:36px 0 28px}
      .footer-bottom{flex-direction:column;align-items:flex-start}
      .btn-white{width:100%;justify-content:center}
      .wa-float{right:16px;bottom:16px;width:56px;height:56px}
    }""")

# ---------- SECTION INSERTIONS ----------
if 'id="como-funciona"' not in h:
    rep(
        """          </article>
        </div>
      </div>
    </div>
  </section>

  <!-- Portfolio -->""",
        r"""          </article>
        </div>
      </div>
    </div>
  </section>

  <!-- Process -->
  <section class="section-pad process" id="como-funciona">
    <div class="container">
      <div class="section-head reveal">
        <p class="tag">Como funciona</p>
        <h2 class="section-title">Simples, rápido e <span class="accent">sem complicação.</span></h2>
        <p class="section-lead">Do primeiro contato até a solução, você sabe o que vai acontecer em cada etapa.</p>
      </div>
      <div class="process-grid">
        <article class="step-card reveal d1">
          <div class="step-top">
            <span class="step-num">01</span>
            <div class="step-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg></div>
          </div>
          <h3>Você chama</h3>
          <p>Entre em contato pelo WhatsApp ou telefone e explique o que está acontecendo. Em emergência, o atendimento é prioritário.</p>
          <span class="step-line" aria-hidden="true"></span>
        </article>
        <article class="step-card reveal d2">
          <div class="step-top">
            <span class="step-num">02</span>
            <div class="step-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="m9 15 2 2 4-4"/></svg></div>
          </div>
          <h3>Avaliamos e orientamos</h3>
          <p>Fazemos a avaliação com transparência e passamos o orçamento gratuito. Você decide com clareza, sem surpresa.</p>
          <span class="step-line" aria-hidden="true"></span>
        </article>
        <article class="step-card reveal d3">
          <div class="step-top">
            <span class="step-num">03</span>
            <div class="step-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 10-12h-7z"/></svg></div>
          </div>
          <h3>Resolvemos com garantia</h3>
          <p>Executamos o serviço com segurança, capricho e acabamento profissional. O problema é resolvido na raiz.</p>
          <span class="step-line" aria-hidden="true"></span>
        </article>
      </div>
    </div>
  </section>

  <!-- Portfolio -->""",
        'process section'
    )

if 'id="atendimento"' not in h:
    rep(
        """      </div>
    </div>
  </section>

  <!-- Why -->""",
        r"""      </div>
    </div>
  </section>

  <!-- Audience -->
  <section class="section-pad audience" id="atendimento">
    <div class="container">
      <div class="section-head reveal">
        <p class="tag">Para quem atendemos</p>
        <h2 class="section-title">Atendimento para <span class="accent">cada necessidade.</span></h2>
        <p class="section-lead">Estrutura e experiência para atender do pequeno reparo ao projeto completo, em Passo Fundo e região.</p>
      </div>
      <div class="audience-grid">
        <article class="aud-card reveal d1">
          <div class="aud-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg></div>
          <h3>Residências</h3>
          <p>Instalações, reparos e manutenção para deixar sua casa segura e funcionando sem sustos.</p>
        </article>
        <article class="aud-card reveal d2">
          <div class="aud-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 21h18"/><path d="M5 21V7l8-4v18"/><path d="M19 21V11l-6-4"/><path d="M9 9v.01M9 12v.01M9 15v.01"/></svg></div>
          <h3>Comércios</h3>
          <p>Soluções ágeis para sua loja ou escritório não parar por problema elétrico.</p>
        </article>
        <article class="aud-card reveal d3">
          <div class="aud-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M2 20h20"/><path d="M5 20V8.5L12 4l7 4.5V20"/><path d="M9 20v-6h6v6"/><path d="M9 10h.01M15 10h.01"/></svg></div>
          <h3>Empresas e indústrias</h3>
          <p>Instalações e manutenção com padrão técnico para operações que exigem confiabilidade.</p>
        </article>
        <article class="aud-card reveal d4">
          <div class="aud-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg></div>
          <h3>Obras e reformas</h3>
          <p>Projetos, padrão de entrada e instalações novas feitos do jeito certo desde o início.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- Why -->""",
        'audience section'
    )

if 'id="seguranca"' not in h:
    rep(
        """  <!-- Why -->""",
        r"""  <!-- Safety -->
  <section class="section-pad safety" id="seguranca">
    <div class="container">
      <div class="section-head reveal">
        <p class="tag">Segurança em primeiro lugar</p>
        <h2 class="section-title">Energia boa é energia <span class="accent">segura.</span></h2>
        <p class="section-lead">Uma instalação bem feita evita riscos, reduz prejuízos e traz tranquilidade para o dia a dia.</p>
      </div>
      <div class="safety-layout">
        <figure class="safety-photo reveal d1">
          <img src="https://images.unsplash.com/photo-1621905251189-08b45d6a269e?auto=format&fit=crop&w=1200&q=80" alt="Eletricista trabalhando com segurança em quadro elétrico" loading="lazy">
          <figcaption class="safety-photo-content">
            <span class="kicker">Cuidado técnico</span>
            <h3>Serviço elétrico não é lugar para improviso.</h3>
            <p>A Eletrostocco trabalha com atenção aos detalhes para entregar uma solução segura, limpa e confiável.</p>
          </figcaption>
        </figure>
        <div class="safety-cards reveal d2">
          <article class="safety-card">
            <div class="s-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div>
            <div>
              <h3>Proteção para pessoas e patrimônio</h3>
              <p>Reduza riscos de choque, curto-circuito e incêndio com uma instalação correta.</p>
            </div>
          </article>
          <article class="safety-card">
            <div class="s-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 10-12h-7z"/></svg></div>
            <div>
              <h3>Mais estabilidade no dia a dia</h3>
              <p>Equipamentos funcionando melhor, sem quedas e desarmes constantes.</p>
            </div>
          </article>
          <article class="safety-card">
            <div class="s-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></div>
            <div>
              <h3>Tranquilidade depois do serviço</h3>
              <p>Atendimento claro, execução responsável e garantia no que foi feito.</p>
            </div>
          </article>
        </div>
      </div>
    </div>
  </section>

  <!-- Why -->""",
        'safety section'
    )

if 'id="atendimento-regiao"' not in h:
    rep(
        """  <!-- Commitments -->""" if '<!-- Commitments -->' in h else """  <!-- Testimonials -->""",
        r"""  <!-- Coverage -->
  <section class="section-pad coverage" id="atendimento-regiao">
    <div class="container">
      <div class="coverage-box reveal">
        <div>
          <p class="tag">Atendimento local</p>
          <h2 class="section-title">Passo Fundo e <span class="accent">região.</span></h2>
          <p class="section-lead">Atendimento ágil para quem precisa de eletricista de confiança, com suporte para residências, comércios e empresas.</p>
          <div class="coverage-points">
            <div class="coverage-point"><span class="cp-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2 4 14h7l-1 8 10-12h-7z"/></svg></span><span>Emergências elétricas 24 horas</span></div>
            <div class="coverage-point"><span class="cp-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 12-9 12S3 17 3 10a9 9 0 0 1 18 0Z"/><circle cx="12" cy="10" r="3"/></svg></span><span>Presença local em Passo Fundo</span></div>
            <div class="coverage-point"><span class="cp-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg></span><span>Reparo, instalação e manutenção</span></div>
            <div class="coverage-point"><span class="cp-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></span><span>Orçamento fácil pelo WhatsApp</span></div>
          </div>
        </div>
        <div class="coverage-map">
          <div class="map-badge"><span class="dot"></span>Pronto para atender</div>
          <h3>Atendimento onde você precisa.</h3>
          <p>Chame a Eletrostocco e receba orientação rápida para resolver seu problema elétrico com segurança.</p>
          <div class="map-pin" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Commitments -->""",
        'coverage section'
    )

# Commitments section (insert before Testimonials if not present)
if 'id="compromisso"' not in h:
    rep(
        """  <!-- Testimonials -->""",
        r"""  <!-- Commitments -->
  <section class="section-pad commitments" id="compromisso">
    <div class="container">
      <div class="commit-layout">
        <div class="reveal">
          <div class="section-head">
            <p class="tag">Nosso compromisso</p>
            <h2 class="section-title">Serviço bem feito, <span class="accent">sem dor de cabeça.</span></h2>
            <p class="section-lead">Cada atendimento é tratado com responsabilidade. O objetivo é simples: resolver seu problema com segurança e deixar tudo funcionando.</p>
          </div>
          <a class="btn btn-primary" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20gostaria%20de%20falar%20com%20a%20Eletrostocco." target="_blank" rel="noopener">Falar com a Eletrostocco</a>
        </div>
        <div class="commit-panel reveal d2">
          <ul class="commit-list">
            <li class="commit-item">
              <div class="commit-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div>
              <div>
                <h3>Segurança em primeiro lugar</h3>
                <p>Execução cuidadosa para proteger sua família, seu patrimônio e seus equipamentos.</p>
              </div>
            </li>
            <li class="commit-item">
              <div class="commit-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg></div>
              <div>
                <h3>Agilidade quando você precisa</h3>
                <p>Atendimento rápido e disponível 24 horas para emergências elétricas.</p>
              </div>
            </li>
            <li class="commit-item">
              <div class="commit-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></div>
              <div>
                <h3>Transparência no orçamento</h3>
                <p>Avaliação honesta, explicação clara e decisão sem pressão.</p>
              </div>
            </li>
            <li class="commit-item">
              <div class="commit-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg></div>
              <div>
                <h3>Acabamento e capricho</h3>
                <p>Serviço organizado, bem executado e com garantia no que é feito.</p>
              </div>
            </li>
          </ul>
          <div class="commit-note">
            <div class="n-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M13 2 4 14h7l-1 8 10-12h-7z"/></svg></div>
            <p><strong>Precisa de ajuda agora?</strong> Chame no WhatsApp e explique a situação. A Eletrostocco orienta você no próximo passo.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Testimonials -->""",
        'commitments section'
    )

# Tips section (useful, not fake) - 7th extra section
if 'id="dicas"' not in h:
    rep(
        """  <!-- FAQ -->""" if '<!-- FAQ -->' in h else """  <!-- CTA Final -->""",
        r"""  <!-- Tips -->
  <section class="section-pad tips" id="dicas">
    <div class="container">
      <div class="section-head reveal">
        <p class="tag">Dicas importantes</p>
        <h2 class="section-title">Quando chamar um <span class="accent">eletricista?</span></h2>
        <p class="section-lead">Alguns sinais não devem ser ignorados. Agir rápido evita prejuízo e aumenta a segurança.</p>
      </div>
      <div class="tips-grid">
        <article class="tip-card reveal d1">
          <div class="tip-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><path d="M12 9v4"/><path d="M12 17h.01"/></svg></div>
          <h3>Cheiro de queimado ou faísca</h3>
          <p>Desligue o disjuntor se for seguro e chame atendimento imediato. Esse sinal pode indicar risco de incêndio.</p>
        </article>
        <article class="tip-card reveal d2">
          <div class="tip-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M18.36 6.64a9 9 0 1 1-12.73 0"/><path d="M12 2v10"/></svg></div>
          <h3>Quedas e desarmes frequentes</h3>
          <p>Disjuntor desarmando ou quedas repetidas indicam sobrecarga, curto ou falha na instalação.</p>
        </article>
        <article class="tip-card reveal d3">
          <div class="tip-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 9h18"/><path d="M9 21V9"/><path d="m5 9 1.5-5h11L19 9"/><path d="M5 9v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V9"/></svg></div>
          <h3>Reforma ou equipamento novo</h3>
          <p>Antes de instalar chuveiro, ar-condicionado ou ampliar a rede, vale revisar a capacidade elétrica.</p>
        </article>
      </div>
      <div class="tips-note reveal">
        <p><strong>Na dúvida, não arrisque.</strong> Um diagnóstico rápido pode evitar um problema maior.</p>
        <a class="mini-btn" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20orienta%C3%A7%C3%A3o%20sobre%20um%20problema%20el%C3%A9trico." target="_blank" rel="noopener">Pedir orientação</a>
      </div>
    </div>
  </section>

  <!-- FAQ -->""",
        'tips section'
    )

# FAQ section
if 'id="duvidas"' not in h:
    rep(
        """  <!-- CTA Final -->""",
        r"""  <!-- FAQ -->
  <section class="section-pad faq" id="duvidas">
    <div class="container">
      <div class="faq-layout">
        <div class="faq-aside reveal">
          <div class="section-head">
            <p class="tag">Dúvidas frequentes</p>
            <h2 class="section-title">Perguntas <span class="accent">comuns.</span></h2>
            <p class="section-lead">Algumas respostas rápidas para você entender como funciona o atendimento da Eletrostocco.</p>
          </div>
          <div class="faq-contact-card">
            <h3>Ainda com dúvida?</h3>
            <p>Fale direto com a Eletrostocco e receba orientação para o seu caso.</p>
            <a href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20tenho%20uma%20d%C3%BAvida%20sobre%20servi%C3%A7o%20el%C3%A9trico." target="_blank" rel="noopener">Chamar no WhatsApp &rarr;</a>
          </div>
        </div>
        <div class="faq-list reveal d2">
          <div class="faq-item">
            <button class="faq-q" type="button" aria-expanded="false">
              <span>Vocês atendem emergência 24 horas?</span>
              <span class="faq-chev" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></span>
            </button>
            <div class="faq-a"><div class="faq-a-inner">Sim. A Eletrostocco atende emergências elétricas 24h em Passo Fundo e região. Se houver risco, chame imediatamente.</div></div>
          </div>
          <div class="faq-item">
            <button class="faq-q" type="button" aria-expanded="false">
              <span>O orçamento tem custo?</span>
              <span class="faq-chev" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></span>
            </button>
            <div class="faq-a"><div class="faq-a-inner">Não. O orçamento é gratuito e sem compromisso. Você recebe a avaliação e decide com tranquilidade.</div></div>
          </div>
          <div class="faq-item">
            <button class="faq-q" type="button" aria-expanded="false">
              <span>Atendem residências e empresas?</span>
              <span class="faq-chev" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></span>
            </button>
            <div class="faq-a"><div class="faq-a-inner">Sim. Atendemos residências, comércios, empresas e indústrias, além de obras e reformas.</div></div>
          </div>
          <div class="faq-item">
            <button class="faq-q" type="button" aria-expanded="false">
              <span>Quais serviços vocês fazem?</span>
              <span class="faq-chev" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></span>
            </button>
            <div class="faq-a"><div class="faq-a-inner">Instalações elétricas residenciais e industriais, manutenção geral, projetos elétricos e padrão de entrada/ligação nova.</div></div>
          </div>
          <div class="faq-item">
            <button class="faq-q" type="button" aria-expanded="false">
              <span>O serviço tem garantia?</span>
              <span class="faq-chev" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg></span>
            </button>
            <div class="faq-a"><div class="faq-a-inner">Sim. Os serviços são executados com responsabilidade e garantia, para você ter segurança depois do atendimento.</div></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- CTA Final -->""",
        'faq section'
    )

# ---------- LIGHTBOX HTML ----------
if 'id="lightbox"' not in h:
    rep(
        """  <!-- Floating WhatsApp -->
  <a class="wa-float" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">
    <span class="wa-ping" aria-hidden="true"></span>
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>
  </a>

  <script>""",
        r"""  <!-- Floating WhatsApp -->
  <a class="wa-float" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">
    <span class="wa-ping" aria-hidden="true"></span>
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>
  </a>

  <!-- Lightbox -->
  <div class="lightbox" id="lightbox" aria-hidden="true" role="dialog" aria-label="Visualizador de mídia">
    <div class="lightbox-inner">
      <button class="lightbox-close" id="lightboxClose" type="button" aria-label="Fechar">&times;</button>
      <div class="lightbox-media" id="lightboxMedia"></div>
      <div class="lightbox-caption" id="lightboxCaption"></div>
    </div>
  </div>

  <script>""",
        'lightbox html'
    )

# ---------- JS ----------
if 'openLightbox' not in h:
    rep(
        """    // Ensure video plays (mobile/autoplay policies)
    const v = document.querySelector('.work-media video');
    if (v) {
      const tryPlay = () => v.play().catch(() => {});
      document.addEventListener('touchstart', tryPlay, { once: true });
      document.addEventListener('click', tryPlay, { once: true });
    }
  </script>""",
        r"""    // Ensure videos play (mobile/autoplay policies)
    document.querySelectorAll('.work-media video').forEach(v => {
      const tryPlay = () => v.play().catch(() => {});
      document.addEventListener('touchstart', tryPlay, { once: true });
      document.addEventListener('click', tryPlay, { once: true });
    });

    // Lightbox
    const lightbox = document.getElementById('lightbox');
    const lbMedia = document.getElementById('lightboxMedia');
    const lbCaption = document.getElementById('lightboxCaption');
    const lbClose = document.getElementById('lightboxClose');

    function openLightbox(type, src, caption) {
      lbMedia.innerHTML = '';
      if (type === 'video') {
        const video = document.createElement('video');
        video.src = src;
        video.controls = true;
        video.autoplay = true;
        video.playsInline = true;
        video.preload = 'metadata';
        lbMedia.appendChild(video);
      } else {
        const img = document.createElement('img');
        img.src = src;
        img.alt = caption || 'Imagem do projeto';
        lbMedia.appendChild(img);
      }
      lbCaption.textContent = caption || '';
      lightbox.classList.add('open');
      lightbox.setAttribute('aria-hidden', 'false');
      document.body.style.overflow = 'hidden';
    }

    function closeLightbox() {
      const vid = lbMedia.querySelector('video');
      if (vid) { vid.pause(); vid.removeAttribute('src'); vid.load(); }
      lbMedia.innerHTML = '';
      lightbox.classList.remove('open');
      lightbox.setAttribute('aria-hidden', 'true');
      document.body.style.overflow = '';
    }

    if (lbClose) lbClose.addEventListener('click', closeLightbox);
    if (lightbox) lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && lightbox && lightbox.classList.contains('open')) closeLightbox(); });

    document.querySelectorAll('.work-media[data-lightbox]').forEach(media => {
      media.addEventListener('click', (e) => {
        if (e.target.closest('[data-open-media]')) return;
        e.preventDefault();
        openLightbox(media.getAttribute('data-lightbox'), media.getAttribute('data-src'), media.getAttribute('data-caption'));
      });
    });
    document.querySelectorAll('[data-open-media]').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        openLightbox(btn.getAttribute('data-open-media'), btn.getAttribute('data-src'), btn.getAttribute('data-caption'));
      });
    });

    // FAQ
    document.querySelectorAll('.faq-item').forEach(item => {
      const btn = item.querySelector('.faq-q');
      const answer = item.querySelector('.faq-a');
      if (!btn || !answer) return;
      btn.addEventListener('click', () => {
        const isOpen = item.classList.contains('open');
        document.querySelectorAll('.faq-item.open').forEach(other => {
          if (other !== item) {
            other.classList.remove('open');
            const b = other.querySelector('.faq-q');
            const a = other.querySelector('.faq-a');
            if (b) b.setAttribute('aria-expanded', 'false');
            if (a) a.style.maxHeight = '0px';
          }
        });
        item.classList.toggle('open', !isOpen);
        btn.setAttribute('aria-expanded', String(!isOpen));
        answer.style.maxHeight = !isOpen ? (answer.scrollHeight + 'px') : '0px';
      });
    });
  </script>""",
        'js lightbox+faq'
    )

open(p, 'w', encoding='utf-8').write(h)
print('DONE')
