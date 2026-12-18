# -*- coding: utf-8 -*-
import json
from gen_common import page, DOMINIO, write_page

FAQS = [
    ("¿Dónde está ubicada Clínica Angular?",
     "Clínica Angular está en Guadalupe, Goicoechea, San José, Costa Rica, 75 metros oeste del Estadio Colleya Fonseca. Atiende pacientes de toda el Área Metropolitana y del resto del país que necesitan atención podológica especializada, en especial en pie diabético, heridas que no cierran y alteraciones de la pisada."),
    ("¿Qué incluye la valoración podológica integral?",
     "Incluye la historia clínica, la revisión del estado de la piel, de las uñas, de la circulación y de la sensibilidad, la identificación de alteraciones o factores de riesgo del pie y el análisis de la pisada cuando corresponde. El objetivo es identificar la causa del problema y definir un plan de tratamiento individualizado, con metas y controles medibles."),
    ("¿Atienden a personas con diabetes?",
     "Sí. El pie diabético es una de nuestras áreas principales. Realizamos la valoración del riesgo, educación preventiva y el tratamiento de heridas. Si usted tiene diabetes, se recomienda revisar sus pies al menos una vez al año, o con más frecuencia si tiene factores de riesgo."),
    ("¿Se necesita una referencia médica para agendar?",
     "Puede agendar directamente por WhatsApp. Si usted ya tiene un médico tratante, le recomendamos traer sus exámenes recientes y la lista de los medicamentos que toma, para que la valoración sea más completa."),
]

SLUG = "/nuestra-clinica/"
SCHEMA = f"""<script type="application/ld+json">
{json.dumps({
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": DOMINIO + "/"},
        {"@type": "ListItem", "position": 2, "name": "Nuestra Clínica", "item": DOMINIO + SLUG}
    ]},
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS
    ]}
  ]
}, ensure_ascii=False, indent=2)}
</script>"""

BODY = """
<nav class="breadcrumb container" aria-label="Ruta de navegación"><a href="/">Inicio</a> / <span>Nuestra Clínica</span></nav>

<div class="nc-progress" aria-hidden="true"></div>

<section class="nc-chapter" style="padding-top:1.5rem;">
  <div class="container nc-stagger">
    <p class="nc-eyebrow"><span class="nc-num">01</span><span class="nc-rule" aria-hidden="true"></span><span class="nc-label">Nuestra clínica</span></p>
    <h1>Clínica Angular: podología clínica, pie diabético y curación avanzada de heridas en Costa Rica</h1>
    <p>Clínica Angular es un centro especializado en podología clínica, ubicado en Guadalupe, San José, Costa Rica. Atendemos pie diabético, heridas que no cierran, alteraciones de la pisada y otros problemas del pie. Cada paciente inicia con una valoración clínica integral que busca la causa del problema, no solo el síntoma.</p>

    <h2>¿Cómo trabajamos?</h2>
    <p>A partir de esa valoración construimos un plan de tratamiento individualizado, basado en evidencia científica actualizada y en protocolos clínicos estandarizados. Cada paso tiene un criterio, un objetivo y una forma de medir la evolución.</p>

    <h2>¿Qué servicios ofrecemos?</h2>
    <ul>
      <li><a href="/especialidades/">Podología clínica avanzada</a>.</li>
      <li><a href="/pie-diabetico/">Pie diabético</a>: valoración del riesgo, prevención y tratamiento.</li>
      <li><a href="/heridas-cronicas/">Curación avanzada de heridas</a>.</li>
      <li><a href="/biomecanica-plantillas/">Biomecánica y ortopodología</a>: estudio de la pisada y plantillas a la medida.</li>
      <li><a href="/fisioterapia/">Fisioterapia</a>.</li>
      <li>Apoyo interdisciplinario en <a href="/medicina-general/">medicina general</a> y <a href="/psicologia-clinica/">psicología clínica</a>.</li>
    </ul>

    <h2>¿Con qué tecnología contamos?</h2>
    <p>Disponemos de <a href="/k-laser-cube-4/">láser terapéutico de alta potencia (clase IV)</a>, que usamos como complemento del tratamiento cuando la valoración clínica lo indica. Su expediente clínico es electrónico: cada valoración y cada control quedan registrados, lo que da continuidad a su tratamiento y permite compartir la información con su médico tratante cuando usted lo autorice.</p>

    <h2>¿Quién dirige la clínica?</h2>
    <p>La dirección clínica está a cargo del <a href="/sobre-el-dr-madrigal/">Dr. Marvin Madrigal Chaves</a>, enfermero (Colegio de Enfermeras de Costa Rica, código 2610) y técnico en podología clínica (Colegio de Médicos y Cirujanos de Costa Rica, código TEC5185), con Maestría en Intervención Terapéutica (UCR) y profesor universitario. Lo acompaña un <a href="/nuestros-especialistas/">equipo de diez profesionales</a> en podología, enfermería, fisioterapia, medicina general, psicología clínica y audiología.</p>
    <p>Trabajamos en tratamiento avanzado de heridas desde el año 2000 y en podología clínica avanzada desde 2015. Actualmente atendemos entre 50 y 70 consultas especializadas por semana.</p>
  </div>
</section>

<section class="bg-alt nc-chapter nc-mv">
  <div class="container">
    <p class="nc-eyebrow"><span class="nc-num">02</span><span class="nc-rule" aria-hidden="true"></span><span class="nc-label">Misión y visión</span></p>
  </div>
  <div class="container split nc-split" style="gap:2rem;">
    <span class="nc-vline" aria-hidden="true"></span>
    <div class="nc-card">
      <h2>Nuestra misión</h2>
      <p>Brindar atención especializada en podología clínica, pie diabético, curación avanzada de heridas y biomecánica, mediante una valoración rigurosa, tratamientos individualizados y protocolos basados en evidencia científica. Trabajamos para prevenir complicaciones <span style="white-space:nowrap">—incluidas</span> las <span style="white-space:nowrap">amputaciones—,</span> aliviar el dolor, mejorar la función del pie y preservar la autonomía y la calidad de vida de cada paciente, con un trato humano y respetuoso.</p>
    </div>
    <div class="nc-card">
      <h2>Nuestra visión</h2>
      <p>Ser la clínica privada de referencia en Costa Rica y Centroamérica en podología clínica avanzada, pie diabético y heridas complejas, a la vanguardia en la incorporación de tecnología validada por la evidencia científica, y proyectar a Clínica Angular como un centro clínico y académico reconocido en América Latina.</p>
    </div>
  </div>
</section>

<section class="nc-chapter">
  <div class="container">
    <p class="nc-eyebrow"><span class="nc-num">03</span><span class="nc-rule" aria-hidden="true"></span><span class="nc-label">Valores</span></p>
    <h2>Nuestros valores</h2>
    <ul class="nc-list nc-grid">
      <li><strong>Seguridad y compromiso con el paciente</strong> — cada decisión clínica prioriza su seguridad, su bienestar y su calidad de vida.</li>
      <li><strong>Resolutividad</strong> — buscamos la causa del problema y trabajamos con un plan claro, metas medibles y seguimiento continuo.</li>
      <li><strong>Excelencia clínica</strong> — actuamos con rigor científico, criterio profesional y mejora continua.</li>
      <li><strong>Humanización</strong> — escuchamos, acompañamos y atendemos a cada persona con empatía y respeto.</li>
      <li><strong>Respeto por la dimensión espiritual</strong> — reconocemos que la salud también abarca las creencias, los valores y el sentido de vida de cada paciente, y los respetamos en cada decisión de cuidado.</li>
      <li><strong>Ética e integridad</strong> — ejercemos con honestidad, transparencia y responsabilidad profesional.</li>
      <li><strong>Innovación responsable</strong> — incorporamos tecnologías y procedimientos cuando la evidencia respalda su beneficio y, cuando esa evidencia todavía es limitada, lo decimos con claridad y los usamos solo como complemento.</li>
      <li><strong>Docencia e investigación</strong> — promovemos la actualización permanente y la generación de conocimiento clínico.</li>
    </ul>
  </div>
</section>

<section class="bg-alt nc-chapter">
  <div class="container">
    <p class="nc-eyebrow"><span class="nc-num">04</span><span class="nc-rule" aria-hidden="true"></span><span class="nc-label">Diferenciales</span></p>
    <h2>¿Qué nos diferencia?</h2>
    <ul class="nc-list">
      <li><strong>Dirección clínica y académica</strong> — la clínica está dirigida por el <a href="/sobre-el-dr-madrigal/">Dr. Marvin Madrigal Chaves</a>, enfermero (Colegio de Enfermeras de Costa Rica, código 2610), técnico en podología clínica (Colegio de Médicos y Cirujanos de Costa Rica, código TEC5185) y profesor universitario.</li>
      <li><strong>Pie diabético con criterios internacionales</strong> — en pacientes con diabetes y en heridas complejas, clasificamos el riesgo con sistemas reconocidos internacionalmente, como los del IWGDF (Grupo de Trabajo Internacional sobre el Pie Diabético), para definir prioridades y tiempos de atención.</li>
      <li><strong>Decisiones basadas en evidencia</strong> — aplicamos protocolos clínicos con una base estandarizada y una aplicación individualizada, actualizados según la evidencia científica más reciente.</li>
      <li><strong>Tecnología con propósito</strong> — contamos con <a href="/baropodometro/">baropodómetro</a>, una plataforma que mide cómo se distribuye la presión de su pie al estar de pie y al caminar; con <a href="/k-laser-cube-4/">láser terapéutico de alta potencia (clase IV)</a> y <a href="/desbridamiento-ultrasonico/">desbridamiento ultrasónico de heridas</a>, que se utilizan cuando la valoración clínica lo indica, y con una sala de cirugía menor.</li>
      <li><strong>Seguimiento medible</strong> — cada control queda registrado en su expediente clínico electrónico, con mediciones y fotografías clínicas, para que usted y su médico vean la evolución con datos.</li>
      <li><strong>Equipo multidisciplinario</strong> — podología, biomecánica, enfermería, fisioterapia, medicina general y psicología clínica, en coordinación con médicos especialistas cuando su caso lo requiere.</li>
      <li><strong>Prevención antes que complicación</strong> — el objetivo no es solo aliviar las molestias de hoy, sino reducir el riesgo de infecciones, nuevas heridas y amputaciones.</li>
    </ul>
  </div>
</section>

<section class="nc-chapter">
  <div class="container">
    <p class="nc-eyebrow"><span class="nc-num">05</span><span class="nc-rule" aria-hidden="true"></span><span class="nc-label">Calidad y seguridad</span></p>
    <h2>Nuestro compromiso con la calidad y su seguridad</h2>
    <p>Su seguridad es el primer criterio de cada procedimiento. Por eso:</p>
    <ul class="nc-checks">
      <li><svg class="nc-check" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path d="M7.5 12.5l3 3 6-6.5"/></svg><span>Procesamos todo el instrumental en dos etapas: primero, desinfección química en frío y, luego, esterilización en autoclave de vapor de grado médico, con controles de calidad periódicos. Lo abrimos frente a usted al inicio de su atención.</span></li>
      <li><svg class="nc-check" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path d="M7.5 12.5l3 3 6-6.5"/></svg><span>Aplicamos protocolos de bioseguridad en cada consulta: desinfección del área clínica entre pacientes y uso de material desechable cuando corresponde.</span></li>
      <li><svg class="nc-check" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path d="M7.5 12.5l3 3 6-6.5"/></svg><span>Nuestro equipo participa en un programa de formación continua.</span></li>
      <li><svg class="nc-check" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path d="M7.5 12.5l3 3 6-6.5"/></svg><span>Su información clínica se registra en un expediente electrónico seguro y confidencial, conforme a la normativa costarricense de protección de datos personales.</span></li>
    </ul>
    <p>Clínica Angular cuenta con permiso sanitario de funcionamiento del Ministerio de Salud.</p>
  </div>
</section>

<section class="bg-alt" data-animate>
  <div class="container">
    <h2>Preguntas frecuentes</h2>
    <div class="faq-list">
""" + "".join(f'      <details class="faq-item"><summary>{q}</summary><p>{a}</p></details>\n' for q, a in FAQS) + """    </div>
  </div>
</section>

<section data-animate>
  <div class="container">
    <aside class="callout alarm-box" role="note">
      <strong>Si usted tiene diabetes, no espere: busque atención el mismo día si nota en su pie:</strong>
      <ul>
        <li>una herida o ampolla nueva, aunque no duela;</li>
        <li>enrojecimiento, calor, hinchazón, secreción o mal olor;</li>
        <li>un pie caliente e hinchado, aunque no tenga herida.</li>
      </ul>
      <p>Este contenido es informativo y no sustituye una valoración clínica.</p>
    </aside>
  </div>
</section>

<section class="brand-strip text-center" data-animate>
  <div class="container">
    <h2>Conozca al equipo detrás de este criterio clínico</h2>
    <a class="btn btn-primary" style="background:#fff; color:var(--color-primary-dark);" href="/nuestros-especialistas/">Nuestros Especialistas</a>
  </div>
</section>
"""

HTML = page(
    slug=SLUG,
    title="Nuestra Clínica: podología, pie diabético y heridas | Angular",
    description="Clínica Angular en Guadalupe, San José: podología clínica, pie diabético y curación avanzada de heridas. Cómo trabajamos, equipo y preguntas frecuentes.",
    body_html=BODY,
    schema_json=SCHEMA,
    active_path="/nuestra-clinica/",
    extra_scripts='<script src="/assets/js/clinica-motion.js"></script>',
)
write_page(SLUG, HTML)
print("Nuestra Clínica generada.")
