# -*- coding: utf-8 -*-
import json
from gen_common import page, wa_link, DOMINIO, write_page

SCHEMA = f"""<script type="application/ld+json">
{json.dumps({
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "MedicalClinic",
      "@id": f"{DOMINIO}/#clinica",
      "name": "Clínica Angular",
      "url": DOMINIO,
      "image": f"{DOMINIO}/assets/img/fachada.svg",
      "telephone": "+506-2253-8303",
      "email": "info@angular.cr",
      "priceRange": "$$",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "75 metros oeste del Estadio Colleya Fonseca",
        "addressLocality": "Guadalupe",
        "addressRegion": "San José",
        "addressCountry": "CR"
      },
      "medicalSpecialty": ["Podiatric", "Wound Care", "Physiotherapy"],
      "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "09:00", "closes": "17:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "13:00"}
      ]
    },
    {
      "@type": "WebSite",
      "@id": f"{DOMINIO}/#website",
      "url": DOMINIO,
      "name": "Clínica Angular",
      "inLanguage": "es-CR"
    }
  ]
}, ensure_ascii=False, indent=2)}
</script>"""

BODY = f"""
<section class="hero hero-tall">
  <div class="hero-media">
    <img src="/assets/img/hero-equipo.svg" alt="Equipo clínico de Clínica Angular durante una consulta de podología" loading="eager" fetchpriority="high">
  </div>
  <div class="hero-overlay"></div>
  <div class="container hero-content">
    <p class="eyebrow">Podología clínica · Pie diabético · Heridas · Fisioterapia · Psicología · Medicina general</p>
    <h1>Su pie merece un criterio clínico que no improvisa.</h1>
    <p class="lead">Somos un centro especializado en podología clínica avanzada, pie diabético, biomecánica y tratamiento avanzado de heridas — con un enfoque que antepone la prevención, el criterio clínico y la evidencia a la tecnología por sí sola, sostenido por un equipo multidisciplinario bajo un mismo techo.</p>
    <p class="closing-line">No somos comerciales. Somos diferentes y progresistas de vanguardia.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="/contactenos/">Agendar cita</a>
      <a class="btn btn-whatsapp" href="{wa_link('Hola, quisiera agendar una cita en Clínica Angular.')}" target="_blank" rel="noopener">WhatsApp</a>
      <a class="btn btn-outline" href="tel:+50622538303">Llamar</a>
    </div>
  </div>
</section>

<section>
  <div class="container" data-animate>
    <span class="evidence-badge evidence-clinical">La honestidad como criterio clínico</span>
    <h2 style="margin-top:1rem;">"¿Ya le dijeron que 'eso' se cura con láser en una sesión?"</h2>
    <p>Empezamos la página con la misma honestidad que aplicamos en cada consulta: en salud, la certeza fácil suele ser la señal de alerta, no la garantía. Por eso en cada tratamiento le explicamos qué está demostrado, qué es prometedor, y qué todavía no lo sabemos con certeza.</p>
  </div>
</section>

<section class="bg-alt">
  <div class="container">
    <span class="section-eyebrow">Accesos directos</span>
    <h2>Especialidades destacadas</h2>
    <div class="card-grid">
      <a class="service-card" href="/especialidades/podologia/" data-animate>
        <img src="/assets/img/podologia-card.svg" alt="Valoración podológica clínica en consultorio" loading="lazy">
        <div class="card-body"><h3>Podología</h3><p>Aplicamos las guías internacionales más recientes de onicomicosis.</p></div>
      </a>
      <a class="service-card" href="/pie-diabetico/" data-animate>
        <img src="/assets/img/pie-diabetico-card.svg" alt="Valoración de pie diabético en consultorio" loading="lazy">
        <div class="card-body"><h3>Clínica de Pie Diabético</h3><p>Aplicamos las guías internacionales del Grupo Internacional de Trabajo sobre Pie Diabético (IWGDF).</p></div>
      </a>
      <a class="service-card" href="/biomecanica-plantillas/" data-animate>
        <img src="/assets/img/biomecanica-card.svg" alt="Estudio biomecánico de la marcha" loading="lazy">
        <div class="card-body"><h3>Biomecánica</h3><p>Estudio de la marcha y plantillas a la medida de su pisada.</p></div>
      </a>
      <a class="service-card" href="/heridas-cronicas/" data-animate>
        <img src="/assets/img/heridas-card.svg" alt="Curación avanzada de heridas crónicas" loading="lazy">
        <div class="card-body"><h3>Tratamiento Avanzado de Heridas</h3><p>Encontramos la causa antes de elegir el apósito.</p></div>
      </a>
      <a class="service-card" href="/fisioterapia/" data-animate>
        <img src="/assets/img/fisioterapia-card.svg" alt="Sesión de fisioterapia especializada" loading="lazy">
        <div class="card-body"><h3>Fisioterapia</h3><p>Rehabilitación con objetivos medibles, no sesiones genéricas.</p></div>
      </a>
    </div>
  </div>
</section>

<section class="brand-strip">
  <div class="container">
    <h2>Por qué Clínica Angular</h2>
    <div class="stat-grid">
      <div data-animate><div class="stat-num">Desde 2000</div><p>en tratamiento avanzado de heridas, y desde 2015 en podología clínica avanzada.</p></div>
      <div data-animate><div class="stat-num"><span data-count="400">400</span> m²</div><p>de instalaciones propias, accesibles (Ley 7600) y con bioseguridad estricta.</p></div>
      <div data-animate><div class="stat-num"><span data-count="5">5</span> disciplinas</div><p>bajo un mismo techo: podología, heridas, fisioterapia, psicología, medicina general.</p></div>
      <div data-animate><div class="stat-num">50–70</div><p>consultas especializadas atendidas por semana.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="container split" style="gap:2.5rem; align-items:center;" data-animate>
    <div>
      <span class="section-eyebrow">Nuestro equipo</span>
      <h2>Diez profesionales, una sola forma de trabajar</h2>
      <p>Con criterio verificable, no con títulos decorativos.</p>
      <a class="btn btn-primary" href="/nuestros-especialistas/">Conozca a nuestro equipo</a>
    </div>
    <div class="reveal-media">
      <img src="/assets/img/equipo-grupo.svg" alt="Equipo multidisciplinario de Clínica Angular" loading="lazy">
    </div>
  </div>
</section>

<section class="bg-alt">
  <div class="container">
    <span class="section-eyebrow">Centro de Conocimiento</span>
    <h2>Contenido con nivel de evidencia declarado</h2>
    <div class="card-grid">
      <a class="service-card" href="/blog/" data-animate>
        <div class="card-body">
          <span class="evidence-badge evidence-strong">Evidencia sólida</span>
          <h3 style="margin-top:.8rem;">¿El láser cura los hongos en las uñas?</h3>
          <p>Qué dice la evidencia y qué es exageración de marketing.</p>
        </div>
      </a>
      <a class="service-card" href="/blog/" data-animate>
        <div class="card-body">
          <span class="evidence-badge evidence-mixed">Evidencia mixta</span>
          <h3 style="margin-top:.8rem;">Plantillas "genéricas" vs. estudio biomecánico</h3>
          <p>Por qué no toda plantilla resuelve el mismo problema.</p>
        </div>
      </a>
      <a class="service-card" href="/blog/" data-animate>
        <div class="card-body">
          <span class="evidence-badge evidence-clinical">Manejo clínico</span>
          <h3 style="margin-top:.8rem;">Pie diabético: prevención antes que curación</h3>
          <p>Qué revisar en casa y cuándo consultar de inmediato.</p>
        </div>
      </a>
    </div>
  </div>
</section>

<section>
  <div class="container split" style="gap:2.5rem; align-items:center;" data-animate>
    <div class="reveal-media">
      <img src="/assets/img/instalaciones-plano.svg" alt="Plano de las instalaciones de 400 m² de Clínica Angular" loading="lazy">
    </div>
    <div>
      <span class="section-eyebrow">Instalaciones</span>
      <h2>400 m² diseñados para el cuidado integral del pie</h2>
      <a class="btn btn-primary" href="/instalaciones/">Conozca nuestras instalaciones</a>
    </div>
  </div>
</section>

<section class="bg-alt text-center" data-animate>
  <div class="container">
    <span class="section-eyebrow">Confianza</span>
    <h2>Testimonios y respaldo profesional</h2>
    <p style="margin:0 auto;">Espacio reservado para testimonios reales de pacientes, publicados solo con consentimiento informado, y logos de asociaciones profesionales (Colegio de Enfermeras de Costa Rica, Asociación Costarricense de Heridas y Ostomías).</p>
  </div>
</section>
"""

HTML = page(
    slug="/",
    title="Clínica Angular | Podología y Heridas en San José, CR",
    description="Clínica Angular: podología, tratamiento avanzado de heridas y pie diabético en San José, Costa Rica. Fundamento científico, sin promesas exageradas.",
    body_html=BODY,
    schema_json=SCHEMA,
    active_path="/",
)
write_page("/", HTML)
print("Home generada.")
