# -*- coding: utf-8 -*-
import sys

p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
html = open(p, encoding="utf-8").read()

def rep(old, new, label):
    global html
    if old not in html:
        print('NOT FOUND:', label)
        # helpful debug
        # print(old[:120])
        sys.exit(1)
    html = html.replace(old, new)
    print('ok:', label)

# 1) Marquee: remove spark icons
rep(
    '      <span class="marquee-item"><span class="spark">&#9889;</span>Atendimento Rápido</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Orçamento Grátis</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Emergência 24h</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Instalação Residencial</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Instalação Industrial</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Projetos Elétricos</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Padrão de Entrada</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Atendimento Rápido</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Orçamento Grátis</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Emergência 24h</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Instalação Residencial</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Instalação Industrial</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Projetos Elétricos</span>\n      <span class="marquee-item"><span class="spark">&#9889;</span>Padrão de Entrada</span>',
    """      <span class="marquee-item">Atendimento Rápido</span>
      <span class="marquee-item">Orçamento Grátis</span>
      <span class="marquee-item">Emergência 24h</span>
      <span class="marquee-item">Instalação Residencial</span>
      <span class="marquee-item">Instalação Industrial</span>
      <span class="marquee-item">Projetos Elétricos</span>
      <span class="marquee-item">Padrão de Entrada</span>
      <span class="marquee-item">Atendimento Rápido</span>
      <span class="marquee-item">Orçamento Grátis</span>
      <span class="marquee-item">Emergência 24h</span>
      <span class="marquee-item">Instalação Residencial</span>
      <span class="marquee-item">Instalação Industrial</span>
      <span class="marquee-item">Projetos Elétricos</span>
      <span class="marquee-item">Padrão de Entrada</span>""",
    'marquee icons'
)

# 2) Hero secondary button -> Ver projetos
rep(
    """            <a class="btn btn-outline" href="tel:+5554991649229">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.15 12.81 19.79 19.79 0 0 1 1.08 4.16 2 2 0 0 1 3.06 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
              (54) 99164-9229
            </a>""",
    """            <a class="btn btn-outline" href="#projetos">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg>
              Ver projetos
            </a>""",
    'hero cta'
)

# 3) Portfolio CSS - make compact
old_portfolio_css = r"""    /* portfolio */
    .portfolio{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
    .portfolio-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px;align-items:stretch}
    .work-card{background:rgba(21,26,33,.85);border:1px solid var(--line);border-radius:24px;overflow:hidden;transition:all var(--t);display:flex;flex-direction:column}
    .work-card:hover{transform:translateY(-6px);border-color:rgba(13,83,188,.35);box-shadow:0 24px 50px rgba(0,0,0,.3)}
    .work-media{position:relative;overflow:hidden;background:#0a0f16;aspect-ratio:4/5}
    .work-media img{width:100%;height:100%;object-fit:cover;object-position:center 35%;display:block;transition:transform .6s ease,filter .5s ease;filter:saturate(.9) brightness(.92)}
    .work-media video{width:100%;height:100%;object-fit:cover;object-position:center;display:block;background:#0a0f16;filter:saturate(.9) brightness(.92);transition:transform .6s ease,filter .5s ease}
    .work-card:hover .work-media img,.work-card:hover .work-media video{transform:scale(1.02);filter:saturate(1) brightness(.98)}
    .work-overlay{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,17,22,.02) 0%,rgba(14,17,22,.06) 40%,rgba(14,17,22,.62) 100%);pointer-events:none}
    .work-top{position:absolute;top:18px;left:18px;right:18px;z-index:2;display:flex;align-items:flex-start;justify-content:space-between;gap:12px;pointer-events:none}
    .work-badge{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;background:rgba(14,17,22,.62);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.14);border-radius:999px;font-size:.74rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#F1F5F9}
    .work-badge .dot{width:7px;height:7px;background:var(--blue-bright);border-radius:50%;box-shadow:0 0 0 4px rgba(46,123,255,.2)}
    .work-type{display:inline-flex;align-items:center;gap:8px;padding:10px 14px;background:rgba(13,83,188,.78);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(124,178,255,.35);border-radius:999px;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fff}
    .work-type svg{width:14px;height:14px;fill:currentColor;flex-shrink:0}
    .media-open{position:absolute;right:18px;bottom:18px;z-index:3;width:52px;height:52px;border-radius:16px;background:rgba(14,17,22,.62);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.18);color:#fff;display:grid;place-items:center;cursor:pointer;transition:all .25s ease}
    .media-open:hover{transform:scale(1.06);background:var(--blue);border-color:var(--blue)}
    .media-open svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .media-open.play svg{fill:currentColor;stroke:none;margin-left:2px}
    .work-caption{padding:24px 26px 28px;display:flex;flex-direction:column;gap:6px;flex:1}
    .work-caption .meta{font-size:.75rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#7EB2FF;margin-bottom:4px}
    .work-caption h3{font-family:'Sora',sans-serif;font-size:1.4rem;font-weight:700;margin-bottom:2px}
    .work-caption p{color:var(--muted);font-size:.92rem;line-height:1.75}
    .work-note{margin-top:auto;padding-top:14px;font-size:.78rem;color:#8ea2b8;display:flex;align-items:center;gap:8px}
    .work-note::before{content:'';width:6px;height:6px;border-radius:50%;background:#5AA0FF;flex-shrink:0}
    .portfolio-cta{margin-top:32px;background:linear-gradient(135deg,rgba(13,83,188,.18),rgba(13,83,188,.05));border:1px solid rgba(13,83,188,.28);border-radius:20px;padding:28px 32px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
    .portfolio-cta h3{font-size:1.15rem;font-weight:800;margin-bottom:4px}
    .portfolio-cta p{color:var(--muted);font-size:.92rem}

    /* lightbox */
    .lightbox{position:fixed;inset:0;background:rgba(10,14,20,.88);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);z-index:400;display:none;align-items:center;justify-content:center;padding:24px}
    .lightbox.open{display:flex}
    .lightbox-inner{position:relative;width:min(1100px,100%);max-height:calc(100vh - 48px);display:flex;align-items:center;justify-content:center}
    .lightbox-media{max-width:100%;max-height:calc(100vh - 96px);width:auto;height:auto;border-radius:16px;box-shadow:0 24px 80px rgba(0,0,0,.5);background:#0a0f16}
    .lightbox-media video,.lightbox-media img{max-width:100%;max-height:calc(100vh - 96px);width:auto;height:auto;display:block;border-radius:16px}
    .lightbox-close{position:absolute;top:-8px;right:-8px;width:46px;height:46px;border-radius:14px;background:#1C232D;border:1px solid rgba(255,255,255,.14);color:#fff;display:grid;place-items:center;cursor:pointer;font-size:1.4rem;line-height:1;transition:all .2s ease;z-index:2}
    .lightbox-close:hover{background:var(--blue);border-color:var(--blue)}
    .lightbox-caption{position:absolute;left:0;right:0;bottom:-38px;text-align:center;color:#cfd8e5;font-size:.88rem;font-weight:600;padding:0 16px}"""

new_portfolio_css = r"""    /* portfolio */
    .portfolio{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
    .portfolio-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;align-items:stretch}
    .work-card{background:rgba(21,26,33,.85);border:1px solid var(--line);border-radius:22px;overflow:hidden;transition:all var(--t);display:flex;flex-direction:column}
    .work-card:hover{transform:translateY(-5px);border-color:rgba(13,83,188,.35);box-shadow:0 20px 44px rgba(0,0,0,.28)}
    .work-media{position:relative;overflow:hidden;background:#0a0f16;aspect-ratio:16/10;cursor:pointer}
    .work-media img{width:100%;height:100%;object-fit:cover;object-position:center 30%;display:block;transition:transform .55s ease,filter .45s ease;filter:saturate(.88) brightness(.86)}
    .work-media video{width:100%;height:100%;object-fit:cover;object-position:center;display:block;background:#0a0f16;filter:saturate(.88) brightness(.86);transition:transform .55s ease,filter .45s ease}
    .work-card:hover .work-media img,.work-card:hover .work-media video{transform:scale(1.02);filter:saturate(1) brightness(.96)}
    .work-overlay{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,17,22,.04) 0%,rgba(14,17,22,.10) 35%,rgba(14,17,22,.70) 100%);pointer-events:none}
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
rep(old_portfolio_css, new_portfolio_css, 'portfolio css')

# 4) Portfolio HTML - compact
old_portfolio_html = r"""      <div class="portfolio-grid">
        <article class="work-card reveal d1">
          <div class="work-media">
            <img src="foto.jpeg" alt="Projeto elétrico realizado pela Eletrostocco em Passo Fundo" loading="lazy">
            <div class="work-overlay"></div>
            <div class="work-top">
              <div class="work-badge"><span class="dot"></span>Trabalho real</div>
              <div class="work-type">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4" fill="#0a0f16"/></svg>
                Foto
              </div>
            </div>
            <button class="media-open" type="button" data-lightbox="image" data-src="foto.jpeg" data-caption="Quadro elétrico — instalação realizada em Passo Fundo, RS" aria-label="Ampliar foto">
              <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/><path d="M11 8v6M8 11h6"/></svg>
            </button>
          </div>
          <div class="work-caption">
            <p class="meta">Instalação</p>
            <h3>Quadro Elétrico</h3>
            <p>Execução com organização, segurança e acabamento profissional em Passo Fundo, RS.</p>
            <span class="work-note">Clique na foto para visualizar em tamanho real.</span>
          </div>
        </article>

        <article class="work-card reveal d2">
          <div class="work-media">
            <video src="video.mp4" muted loop playsinline autoplay preload="metadata" aria-label="Vídeo de serviço elétrico realizado pela Eletrostocco"></video>
            <div class="work-overlay"></div>
            <div class="work-top">
              <div class="work-badge"><span class="dot"></span>Em campo</div>
              <div class="work-type">
                <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m23 7-7 5 7 5V7Z"/><rect x="1" y="5" width="15" height="14" rx="2" ry="2"/></svg>
                Vídeo
              </div>
            </div>
            <button class="media-open play" type="button" data-lightbox="video" data-src="video.mp4" data-caption="Serviço em campo — execução profissional Eletrostocco" aria-label="Assistir vídeo">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l11 7-11 7z"/></svg>
            </button>
          </div>
          <div class="work-caption">
            <p class="meta">Serviço em campo</p>
            <h3>Execução profissional</h3>
            <p>Atendimento ágil e solução feita do jeito certo, do início ao fim.</p>
            <span class="work-note">Clique para assistir o vídeo com controles.</span>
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
rep(old_portfolio_html, new_portfolio_html, 'portfolio html')

# 5) Insert 4 new sections
services_end = """          </article>
        </div>
      </div>
    </div>
  </section>

  <!-- Portfolio -->"""
process_section = r"""          </article>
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

  <!-- Portfolio -->"""
rep(services_end, process_section, 'process section')

portfolio_end = """      </div>
    </div>
  </section>

  <!-- Why -->"""
audience_section = r"""      </div>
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

  <!-- Why -->"""
rep(portfolio_end, audience_section, 'audience section')

why_end = """      </div>
    </div>
  </section>

  <!-- Testimonials -->"""
commitments_section = r"""      </div>
    </div>
  </section>

  <!-- Commitments -->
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

  <!-- Testimonials -->"""
rep(why_end, commitments_section, 'commitments section')

testimonials_end = """      </div>
    </div>
  </section>

  <!-- CTA Final -->"""
faq_section = r"""      </div>
    </div>
  </section>

  <!-- FAQ -->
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

  <!-- CTA Final -->"""
rep(testimonials_end, faq_section, 'faq section')

# 6) Add lightbox HTML + JS
old_footer_block = """  <!-- Floating WhatsApp -->
  <a class="wa-float" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">
    <span class="wa-ping" aria-hidden="true"></span>
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>
  </a>

  <script>"""

new_footer_block = r"""  <!-- Floating WhatsApp -->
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

  <script>"""
rep(old_footer_block, new_footer_block, 'lightbox html')

# 7) Add JS for lightbox + FAQ + media triggers
old_js_tail = """    // Ensure video plays (mobile/autoplay policies)
    const v = document.querySelector('.work-media video');
    if (v) {
      const tryPlay = () => v.play().catch(() => {});
      document.addEventListener('touchstart', tryPlay, { once: true });
      document.addEventListener('click', tryPlay, { once: true });
    }
  </script>"""
new_js_tail = r"""    // Ensure hero/portfolio preview video plays (mobile/autoplay policies)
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
        video.setAttribute('aria-label', caption || 'Vídeo');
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

    lbClose.addEventListener('click', closeLightbox);
    lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && lightbox.classList.contains('open')) closeLightbox(); });

    function bindLightbox(el) {
      el.addEventListener('click', (e) => {
        // avoid double-trigger when clicking the button inside
        const trigger = el.closest('[data-lightbox]') || el;
        const type = trigger.getAttribute('data-lightbox') || trigger.getAttribute('data-open-media');
        const src = trigger.getAttribute('data-src');
        const caption = trigger.getAttribute('data-caption');
        if (!type || !src) return;
        e.preventDefault();
        openLightbox(type, src, caption);
      });
    }

    document.querySelectorAll('.work-media[data-lightbox]').forEach(media => {
      media.addEventListener('click', (e) => {
        // let button handle via its own handler? no, handle here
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
  </script>"""
rep(old_js_tail, new_js_tail, 'js')

# 8) Tweak responsive portfolio rule to match new layout
html = html.replace(
    """      .portfolio-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:4/4.8}""",
    """      .portfolio-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:16/10}"""
)
html = html.replace(
    """      .work-media{aspect-ratio:4/4.6}
      .work-top{top:14px;left:14px;right:14px}
      .work-caption{padding:22px}
      .commit-panel{padding:26px}""",
    """      .work-media{aspect-ratio:4/3.2}
      .work-top{top:14px;left:14px;right:14px}
      .work-caption{padding:20px;flex-direction:column;align-items:flex-start}
      .work-action{width:100%;justify-content:center}
      .commit-panel{padding:26px}"""
)

open(p, 'w', encoding='utf-8').write(html)
print('DONE')
