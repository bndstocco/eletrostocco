# -*- coding: utf-8 -*-
path = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
html = open(path, encoding="utf-8").read()

# 1) Portfolio CSS
old = """    /* portfolio */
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
new = """    /* portfolio */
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
if old not in html:
    print('NOT FOUND CSS')
    raise SystemExit(1)
html = html.replace(old, new)

# 2) Portfolio HTML
old2 = """      <div class="portfolio-grid">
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
new2 = """      <div class="portfolio-grid">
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
if old2 not in html:
    print('NOT FOUND HTML')
    raise SystemExit(1)
html = html.replace(old2, new2)

open(path, 'w', encoding='utf-8').write(html)
print('ok')
