# -*- coding: utf-8 -*-
import sys
p = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
h = open(p, encoding="utf-8").read()

def rep(old, new, label, required=True):
    global h
    if old not in h:
        msg = f'NOT FOUND: {label}'
        if required:
            print(msg); sys.exit(1)
        else:
            print('SKIP: ' + label)
            return False
    h = h.replace(old, new, 1)
    print('ok: ' + label)
    return True

# 1) Remove icon from "Falar Agora" nav button
rep(
    """        <a class="nav-cta" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.15 12.81 19.79 19.79 0 0 1 1.08 4.16 2 2 0 0 1 3.06 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
          Falar Agora
        </a>""",
    """        <a class="nav-cta" href="https://wa.me/5554991649229?text=Ol%C3%A1%2C%20preciso%20de%20um%20eletricista%20e%20gostaria%20de%20um%20or%C3%A7amento." target="_blank" rel="noopener">Falar Agora</a>""",
    'nav cta icon'
)

# 2) Add CSS for new sections if missing
if '.process-grid' not in h:
    marker = "    /* responsive */"
    new_css = r"""    /* process */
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

    /* commitments */
    .commitments{background:var(--ink)}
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
    rep(marker, new_css + marker, 'new sections css')
    # responsive patches
    h = h.replace(
"""@media (max-width: 1120px){
      .hero-grid,.services-layout,.why-layout{grid-template-columns:1fr}
      .hero{min-height:auto;padding-top:132px}
      .hero-panel{max-width:680px}
      .portfolio-grid{grid-template-columns:1fr 1fr}
    }""",
"""@media (max-width: 1120px){
      .hero-grid,.services-layout,.why-layout,.commit-layout,.faq-layout{grid-template-columns:1fr}
      .hero{min-height:auto;padding-top:132px}
      .hero-panel{max-width:680px}
      .portfolio-grid{grid-template-columns:1fr 1fr}
      .audience-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
    }""")
    h = h.replace(
"""@media (max-width: 920px){
      .problems-grid,.reviews{grid-template-columns:1fr 1fr}
      .portfolio-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:16/10}""",
"""@media (max-width: 920px){
      .problems-grid,.reviews,.process-grid{grid-template-columns:1fr 1fr}
      .portfolio-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:16/10}""")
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
      .work-media{aspect-ratio:4/3.2}
      .work-top{top:14px;left:14px;right:14px}
      .work-caption{padding:20px;flex-direction:column;align-items:flex-start}
      .work-action{width:100%;justify-content:center}
      .commit-panel{padding:26px}""",
"""@media (max-width: 680px){
      .container{width:min(1200px,calc(100% - 40px))}
      .hero h1{font-size:2.55rem}
      .hero-lead{font-size:1rem}
      .hero-actions{flex-direction:column;align-items:stretch}
      .btn{justify-content:center}
      .panel-stats{grid-template-columns:1fr;gap:10px}
      .stat{display:flex;align-items:center;justify-content:space-between;text-align:left;padding:16px 18px}
      .stat-value{margin-bottom:0}
      .problems-grid,.reviews,.why-badges,.process-grid,.audience-grid{grid-template-columns:1fr}
      .work-media{aspect-ratio:4/3.2}
      .work-top{top:14px;left:14px;right:14px}
      .work-caption{padding:20px;flex-direction:column;align-items:flex-start}
      .work-action{width:100%;justify-content:center}
      .commit-panel{padding:26px}""")
    print('ok: responsive patches')
else:
    print('skip: css already present')

# 3) Insert sections (only if missing)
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

if 'id="compromisso"' not in h:
    rep(
        """      </div>
    </div>
  </section>

  <!-- Testimonials -->""",
        r"""      </div>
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

  <!-- Testimonials -->""",
        'commitments section'
    )

if 'id="duvidas"' not in h:
    rep(
        """      </div>
    </div>
  </section>

  <!-- CTA Final -->""",
        r"""      </div>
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

  <!-- CTA Final -->""",
        'faq section'
    )

# 4) Lightbox HTML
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

# 5) JS for lightbox + FAQ
if "openLightbox" not in h:
    rep(
        """    // Ensure hero/portfolio preview video plays (mobile/autoplay policies)
    document.querySelectorAll('.work-media video').forEach(v => {
      const tryPlay = () => v.play().catch(() => {});
      document.addEventListener('touchstart', tryPlay, { once: true });
      document.addEventListener('click', tryPlay, { once: true });
    });
  </script>""",
        r"""    // Ensure hero/portfolio preview video plays (mobile/autoplay policies)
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
    if (lightbox) {
      lightbox.addEventListener('click', (e) => { if (e.target === lightbox) closeLightbox(); });
    }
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
        'js lightbox+faq', required=False
    )
    # fallback if previous replacement didn't match due to slightly different tail
    if "openLightbox" not in h:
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
        video.src = src; video.controls = true; video.autoplay = true; video.playsInline = true;
        lbMedia.appendChild(video);
      } else {
        const img = document.createElement('img');
        img.src = src; img.alt = caption || 'Imagem do projeto';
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
        e.preventDefault(); e.stopPropagation();
        openLightbox(btn.getAttribute('data-open-media'), btn.getAttribute('data-src'), btn.getAttribute('data-caption'));
      });
    });
    document.querySelectorAll('.faq-item').forEach(item => {
      const btn = item.querySelector('.faq-q');
      const answer = item.querySelector('.faq-a');
      if (!btn || !answer) return;
      btn.addEventListener('click', () => {
        const isOpen = item.classList.contains('open');
        document.querySelectorAll('.faq-item.open').forEach(other => {
          if (other !== item) {
            other.classList.remove('open');
            const b = other.querySelector('.faq-q'); const a = other.querySelector('.faq-a');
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
            'js lightbox+faq fallback'
        )

open(p, 'w', encoding='utf-8').write(h)
print('DONE')
