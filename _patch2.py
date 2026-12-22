# -*- coding: utf-8 -*-
path = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
html = open(path, encoding="utf-8").read()

# Add CSS for new sections (insert before responsive block)
marker = """    /* responsive */"""
new_css = r"""    /* process */
    .process{background:var(--ink);border-top:1px solid var(--line)}
    .process-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;counter-reset:step}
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
    .aud-card{background:rgba(21,26,33,.75);border:1px solid var(--line);border-radius:20px;padding:28px 24px;transition:all var(--t);min-height:100%}
    .aud-card:hover{transform:translateY(-6px);border-color:rgba(13,83,188,.32);background:rgba(28,35,45,.9)}
    .aud-icon{width:50px;height:50px;border-radius:14px;background:rgba(13,83,188,.12);border:1px solid rgba(13,83,188,.24);display:grid;place-items:center;color:#7EB2FF;margin-bottom:18px}
    .aud-icon svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
    .aud-card h3{font-size:1.05rem;font-weight:700;margin-bottom:8px}
    .aud-card p{color:var(--muted);font-size:.88rem;line-height:1.72}

    /* commitments */
    .commitments{background:var(--ink)}
    .commit-layout{display:grid;grid-template-columns:0.95fr 1.05fr;gap:48px;align-items:start}
    .commit-panel{background:linear-gradient(180deg,rgba(28,35,45,.82),rgba(21,26,33,.94));border:1px solid rgba(255,255,255,.08);border-radius:28px;padding:34px;box-shadow:var(--shadow);position:relative;overflow:hidden}
    .commit-panel::before{content:'';position:absolute;top:-100px;right:-80px;width:240px;height:240px;background:radial-gradient(circle,rgba(13,83,188,.32),transparent 68%);pointer-events:none}
    .commit-list{list-style:none;display:flex;flex-direction:column;gap:0}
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
    .faq{background:linear-gradient(180deg,#10151c 0%, var(--ink) 100%)}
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
if marker not in html:
    print('NOT FOUND RESPONSIVE')
    raise SystemExit(1)
html = html.replace(marker, new_css + marker)

# Responsive additions
old_resp = """@media (max-width: 1120px){
      .hero-grid,.services-layout,.why-layout{grid-template-columns:1fr}
      .hero{min-height:auto;padding-top:132px}
      .hero-panel{max-width:680px}
      .portfolio-grid{grid-template-columns:1fr 1fr}
    }"""
new_resp = """@media (max-width: 1120px){
      .hero-grid,.services-layout,.why-layout,.commit-layout,.faq-layout{grid-template-columns:1fr}
      .hero{min-height:auto;padding-top:132px}
      .hero-panel{max-width:680px}
      .portfolio-grid{grid-template-columns:1fr 1fr}
      .audience-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
    }"""
if old_resp not in html:
    print('NOT FOUND RESP 1120')
    raise SystemExit(1)
html = html.replace(old_resp, new_resp)

old_resp2 = """@media (max-width: 920px){
      .problems-grid,.reviews{grid-template-columns:1fr 1fr}
      .portfolio-grid{grid-template-columns:1fr}
      .work-card.photo .work-media,.work-card.video-card .work-media{max-height:560px}"""
new_resp2 = """@media (max-width: 920px){
      .problems-grid,.reviews,.process-grid{grid-template-columns:1fr 1fr}
      .portfolio-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:4/4.8}"""
if old_resp2 not in html:
    print('NOT FOUND RESP 920')
    raise SystemExit(1)
html = html.replace(old_resp2, new_resp2)

old_resp3 = """@media (max-width: 680px){
      .container{width:min(1200px,calc(100% - 40px))}
      .hero h1{font-size:2.55rem}
      .hero-lead{font-size:1rem}
      .hero-actions{flex-direction:column;align-items:stretch}
      .btn{justify-content:center}
      .panel-stats{grid-template-columns:1fr;gap:10px}
      .stat{display:flex;align-items:center;justify-content:space-between;text-align:left;padding:16px 18px}
      .stat-value{margin-bottom:0}
      .problems-grid,.reviews,.why-badges{grid-template-columns:1fr}"""
new_resp3 = """@media (max-width: 680px){
      .container{width:min(1200px,calc(100% - 40px))}
      .hero h1{font-size:2.55rem}
      .hero-lead{font-size:1rem}
      .hero-actions{flex-direction:column;align-items:stretch}
      .btn{justify-content:center}
      .panel-stats{grid-template-columns:1fr;gap:10px}
      .stat{display:flex;align-items:center;justify-content:space-between;text-align:left;padding:16px 18px}
      .stat-value{margin-bottom:0}
      .problems-grid,.reviews,.why-badges,.process-grid,.audience-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:4/4.6}
      .work-top{top:14px;left:14px;right:14px}
      .work-caption{padding:22px}
      .commit-panel{padding:26px}"""
if old_resp3 not in html:
    print('NOT FOUND RESP 680')
    raise SystemExit(1)
html = html.replace(old_resp3, new_resp3)

open(path, 'w', encoding='utf-8').write(html)
print('ok')
