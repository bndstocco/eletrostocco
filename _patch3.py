# -*- coding: utf-8 -*-
path = r"C:\Users\Bernardo Stocco\Desktop\Empresa\Eletrostocco\index.html"
html = open(path, encoding="utf-8").read()

# Insert Process section after Services section
services_end = """    </div>
  </section>

  <!-- Portfolio -->"""
process = r"""    </div>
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
            <div class="step-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>
            </div>
          </div>
          <h3>Você chama</h3>
          <p>Entre em contato pelo WhatsApp ou telefone e explique o que está acontecendo. Em emergência, o atendimento é prioritário.</p>
          <span class="step-line" aria-hidden="true"></span>
        </article>

        <article class="step-card reveal d2">
          <div class="step-top">
            <span class="step-num">02</span>
            <div class="step-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>
            </div>
          </div>
          <h3>Avaliamos e orientamos</h3>
          <p>Fazemos a avaliação com transparência e passamos o orçamento gratuito. Você decide com clareza, sem surpresa.</p>
          <span class="step-line" aria-hidden="true"></span>
        </article>

        <article class="step-card reveal d3">
          <div class="step-top">
            <span class="step-num">03</span>
            <div class="step-icon" aria-hidden="true">
              <svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 10-12h-7z"/></svg>
            </div>
          </div>
          <h3>Resolvemos com garantia</h3>
          <p>Executamos o serviço com segurança, capricho e acabamento profissional. O problema é resolvido na raiz.</p>
          <span class="step-line" aria-hidden="true"></span>
        </article>
      </div>
    </div>
  </section>

  <!-- Portfolio -->"""
if services_end not in html:
    print('NOT FOUND SERVICES END')
    raise SystemExit(1)
html = html.replace(services_end, process)

# Insert Audience after Portfolio section
portfolio_end = """      </div>
    </div>
  </section>

  <!-- Why -->"""
audience = r"""      </div>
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
          <div class="aud-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg>
          </div>
          <h3>Residências</h3>
          <p>Instalações, reparos e manutenção para deixar sua casa segura e funcionando sem sustos.</p>
        </article>

        <article class="aud-card reveal d2">
          <div class="aud-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="M3 21h18"/><path d="M5 21V7l8-4v18"/><path d="M19 21V11l-6-4"/><path d="M9 9v.01M9 12v.01M9 15v.01"/></svg>
          </div>
          <h3>Comércios</h3>
          <p>Soluções ágeis para sua loja ou escritório não parar por problema elétrico.</p>
        </article>

        <article class="aud-card reveal d3">
          <div class="aud-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="M2 20h20"/><path d="M5 20V8.5L12 4l7 4.5V20"/><path d="M9 20v-6h6v6"/><path d="M9 10h.01M15 10h.01"/></svg>
          </div>
          <h3>Empresas e indústrias</h3>
          <p>Instalações e manutenção com padrão técnico para operações que exigem confiabilidade.</p>
        </article>

        <article class="aud-card reveal d4">
          <div class="aud-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>
          </div>
          <h3>Obras e reformas</h3>
          <p>Projetos, padrão de entrada e instalações novas feitos do jeito certo desde o início.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- Why -->"""
if portfolio_end not in html:
    print('NOT FOUND PORTFOLIO END')
    raise SystemExit(1)
html = html.replace(portfolio_end, audience)

# Insert Commitments after Why section
why_end = """      </div>
    </div>
  </section>

  <!-- Testimonials -->"""
commitments = r"""      </div>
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
              <div class="commit-ico" aria-hidden="true">
                <svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>
              </div>
              <div>
                <h3>Segurança em primeiro lugar</h3>
                <p>Execução cuidadosa para proteger sua família, seu patrimônio e seu equipamento.</p>
              </div>
            </li>
            <li class="commit-item">
              <div class="commit-ico" aria-hidden="true">
                <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
              </div>
              <div>
                <h3>Agilidade quando você precisa</h3>
                <p>Atendimento rápido e disponível 24 horas para emergências elétricas.</p>
              </div>
            </li>
            <li class="commit-item">
              <div class="commit-ico" aria-hidden="true">
                <svg viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg>
              </div>
              <div>
                <h3>Transparência no orçamento</h3>
                <p>Avaliação honesta, explicação clara e decisão sem pressão.</p>
              </div>
            </li>
            <li class="commit-item">
              <div class="commit-ico" aria-hidden="true">
                <svg viewBox="0 0 24 24"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>
              </div>
              <div>
                <h3>Acabamento e capricho</h3>
                <p>Serviço organizado, bem executado e com garantia no que é feito.</p>
              </div>
            </li>
          </ul>
          <div class="commit-note">
            <div class="n-ico" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/></svg>
            </div>
            <p><strong>Precisa de ajuda agora?</strong> Chame no WhatsApp e explique a situação. A Eletrostocco orienta você no próximo passo.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Testimonials -->"""
if why_end not in html:
    print('NOT FOUND WHY END')
    raise SystemExit(1)
html = html.replace(why_end, commitments)

# Insert FAQ after Testimonials
testimonials_end = """      </div>
    </div>
  </section>

  <!-- CTA Final -->"""
faq = r"""      </div>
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
if testimonials_end not in html:
    print('NOT FOUND TESTIMONIALS END')
    raise SystemExit(1)
html = html.replace(testimonials_end, faq)

open(path, 'w', encoding='utf-8').write(html)
print('ok')
