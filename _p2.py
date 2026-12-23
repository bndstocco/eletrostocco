# -*- coding: utf-8 -*-
p=r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h=open(p,encoding='utf-8').read()

old = r"""    /* portfolio */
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
    .lightbox{position:fixed;inset:0;background:rgba(10,14,20,.9);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);z-index:400;display:none;align-items:center;justify-content:center;padding:24px}
    .lightbox.open{display:flex}
    .lightbox-inner{position:relative;width:min(1100px,100%);max-height:calc(100vh - 48px);display:flex;flex-direction:column;align-items:center;justify-content:center}
    .lightbox-media{max-width:100%;max-height:calc(100vh - 120px);display:flex;align-items:center;justify-content:center}
    .lightbox-media img,.lightbox-media video{max-width:100%;max-height:calc(100vh - 120px);width:auto;height:auto;display:block;border-radius:16px;box-shadow:0 24px 80px rgba(0,0,0,.55);background:#0a0f16}
    .lightbox-close{position:absolute;top:-10px;right:-10px;width:46px;height:46px;border-radius:14px;background:#1C232D;border:1px solid rgba(255,255,255,.14);color:#fff;display:grid;place-items:center;cursor:pointer;font-size:1.6rem;line-height:1;transition:all .2s ease;z-index:2}
    .lightbox-close:hover{background:var(--blue);border-color:var(--blue)}
    .lightbox-caption{margin-top:16px;text-align:center;color:#d7e1ee;font-size:.9rem;font-weight:600;padding:0 16px}"""

new = r"""    /* portfolio */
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

print(old in h)
if old in h:
    open(p,'w',encoding='utf-8').write(h.replace(old, new))
    print('ok')
