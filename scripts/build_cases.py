# Genera las páginas de los proyectos a partir de los textos de este archivo.
# Así no hay que copiar y pegar a mano el <head>, el header y el footer en
# cinco HTML distintos. Si cambias un texto, edita aquí y ejecuta:
#     python scripts/build_cases.py
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "proyectos"
OUT.mkdir(exist_ok=True)
SITE = "https://gabriel-smx.github.io"

ICON_ARROW_R = '<svg class="arrow-right" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICON_UP_R = '<svg class="arrow-up-right" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
ICON_DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg>'
ICON_LEFT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>'
ICON_SUN = '<svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2.2M12 19.8V22M4.9 4.9l1.6 1.6M17.5 17.5l1.6 1.6M2 12h2.2M19.8 12H22M4.9 19.1l1.6-1.6M17.5 6.5l1.6-1.6"/></svg>'
ICON_MOON = '<svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7Z"/></svg>'
ICON_MENU = '<svg class="icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
ICON_CLOSE = '<svg class="icon-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'
ICON_ARROW_CIRCLE = '<span class="arrow-circle" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>'


def head(title, description, slug):
    url = f"{SITE}/proyectos/{slug}.html"
    image = f"{SITE}/assets/og-cover.png"
    return f'''<!doctype html>
<!-- Página generada desde scripts/build_cases.py. Para cambiar un texto, edítalo ahí y vuelve a ejecutarlo. -->
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="author" content="Gabriel Bartomeu Hrybaila">
  <meta name="theme-color" content="#f3efe4">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/svg+xml" href="../assets/img/favicon.svg">

  <meta property="og:type" content="article">
  <meta property="og:locale" content="es_ES">
  <meta property="og:site_name" content="Gabriel Bartomeu · Portafolio">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{image}">

  <link rel="preload" href="../assets/fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="../assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="../assets/fonts/instrument-serif-italic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="../assets/css/styles.css">
  <script>
    (function () {{
      var root = document.documentElement;
      try {{
        var saved = localStorage.getItem('gb-theme');
        if (saved === 'dark' || saved === 'light') root.setAttribute('data-theme', saved);
      }} catch (e) {{}}
      root.classList.add('js');
    }})();
  </script>
</head>
<body>
  <a class="skip-link" href="#contenido">Saltar al contenido</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="../index.html" aria-label="Gabriel Bartomeu — Inicio">
        <span class="brand-mark" aria-hidden="true">GB</span>
        <span class="brand-text">
          <span class="brand-name">Gabriel Bartomeu</span>
          <span class="brand-role">Desarrollador web</span>
        </span>
      </a>

      <nav class="site-nav" id="site-nav" aria-label="Navegación principal">
        <a href="../index.html#proyectos">Proyectos</a>
        <a href="../index.html#sobre-mi">Sobre mí</a>
        <a href="../index.html#experiencia">Trayectoria</a>
        <a href="../index.html#contacto">Contacto</a>
        <a class="btn btn--primary mobile-nav-cta" href="../assets/cv/Gabriel_Bartomeu_CV.pdf" download>Descargar CV</a>
      </nav>

      <div class="header-actions">
        <a class="btn btn--primary btn--sm header-cv" href="../assets/cv/Gabriel_Bartomeu_CV.pdf" download>
          Descargar CV
          {ICON_DOWN}
        </a>
        <button class="icon-btn theme-toggle" type="button" data-theme-toggle aria-label="Cambiar a tema oscuro" title="Cambiar a tema oscuro">
          {ICON_MOON}
          {ICON_SUN}
        </button>
        <button class="icon-btn menu-toggle" type="button" data-menu-toggle aria-controls="site-nav" aria-expanded="false" aria-label="Abrir menú">
          {ICON_MENU}
          {ICON_CLOSE}
        </button>
      </div>
    </div>
  </header>
'''


def footer(next_href, next_label, next_name):
    return f'''  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span class="footer-brand"><span class="brand-mark" aria-hidden="true">GB</span> © 2026 Gabriel Bartomeu</span>
      <div class="footer-links">
        <a href="../index.html#proyectos">Proyectos</a>
        <a href="../index.html#sobre-mi">Sobre mí</a>
        <a href="../index.html#experiencia">Trayectoria</a>
        <a href="https://github.com/gabriel-smx" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="../assets/cv/Gabriel_Bartomeu_CV.pdf" download>CV</a>
      </div>
      <span>Hecho por mí, con HTML, CSS, JS y un poco de IA</span>
    </div>
  </footer>

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <script src="../assets/js/main.js" defer></script>
</body>
</html>
'''


def case_page(slug, title, description, body):
    html = head(title, description, slug) + body + footer("", "", "")
    # footer next project is embedded in body for each page; remove placeholder args usage
    (OUT / f"{slug}.html").write_text(html, encoding="utf-8")
    print("wrote", slug)


def meta_grid(items):
    cells = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in items)
    return f'<dl class="case-meta">{cells}</dl>'


def hero(kicker, h1, lead, metas, visual_src, visual_alt, visual_caption, actions=""):
    return f'''  <main id="contenido">
    <section class="case-hero" aria-labelledby="case-title">
      <div class="container">
        <a class="case-back" href="../index.html#proyectos">{ICON_LEFT} Volver al portafolio</a>
        <p class="kicker"><span class="num">{kicker[0]}</span> {kicker[1]}</p>
        <h1 id="case-title">{h1}</h1>
        <p class="case-lead">{lead}</p>
        {meta_grid(metas)}
        {actions}
        <figure class="case-visual">
          <img src="../assets/img/projects/{visual_src}" alt="{visual_alt}" width="1440" height="900">
          <figcaption>{visual_caption}</figcaption>
        </figure>
      </div>
    </section>
'''


def toc(items):
    links = "".join(f'<a href="#{anchor}">{label}</a>' for anchor, label in items)
    return f'<nav class="case-toc" aria-label="Contenido del caso"><span class="label">En esta página</span>{links}</nav>'


def next_project(slug, label, name):
    return f'''        <div class="next-project">
          <a class="next-link" href="{slug}.html">
            <span><span class="small">{label}</span><span class="name">{name}</span></span>
            <span class="arrow-circle" aria-hidden="true">{ICON_ARROW_R.replace('class="arrow-right" ', '')}</span>
          </a>
        </div>
'''


# =====================================================================
# 01 · PIPELINE DE LICITACIONES PÚBLICAS
# =====================================================================
pipeline_body = hero(
    ("Caso 01", "Datos y automatización · Reto técnico"),
    "De 50.370 registros a <em>5 expedientes auditables.</em>",
    "Pipeline de recuperación, filtrado y análisis de licitaciones públicas del 24 de noviembre de 2026 relacionadas con desarrollo web, software e IA, con un presupuesto base inferior a 70.000 € sin IVA.",
    [
        ("Rol", "Desarrollo y análisis de datos · reto individual"),
        ("Año", "Noviembre 2026"),
        ("Stack", "Node.js, JavaScript, Python, pypdf, Socrata / PSCP"),
        ("Estado", "Entrega completada · resultados verificados"),
    ],
    "pipeline-licitaciones-cover.webp",
    "Portada del pipeline de licitaciones públicas: embudo de 50.370 registros a 5 expedientes auditables y ficha del expediente CONMIX-0310/2026",
    "Resumen visual del pipeline y de la ficha CONMIX-0310/2026. Datos públicos de PSCP Cataluña; cobertura parcial verificada.",
) + f'''    <section class="case-body">
      <div class="container case-layout">
        {toc([("reto", "El reto"), ("solucion", "La solución"), ("resultados", "Resultados"), ("stack", "Stack y arquitectura"), ("limites", "Límites y aprendizaje")])}
        <div class="case-content">
          <section class="case-block" id="reto">
            <p class="kicker"><span class="num">01</span> El reto</p>
            <h2>Encontrar licitaciones reales sin inventar un solo dato.</h2>
            <p>El objetivo era localizar las licitaciones publicadas por primera vez el <strong>24/11/2026</strong> en España sobre desarrollo web, software o IA, con un PBL sin IVA estrictamente inferior a <strong>70.000 €</strong>, y extraer de cada una cuatro bloques: qué piden, cuánto pagan, cómo se valora la oferta y cuándo cierra.</p>
            <p>Los feeds estatales de PLACSP (643, 1044 y 1143) respondían con bloqueo y el ZIP histórico de 330 MB presentaba anomalías estructurales que impedían su descompresión con herramientas estándar. El único export real disponible era el de <strong>PSCP Cataluña (Socrata)</strong>: 109 MB, 50.370 registros legibles y la última línea truncada.</p>
            <div class="callout callout--warn">
              <span class="mark" aria-hidden="true">!</span>
              <p><strong>Regla del proyecto:</strong> ningún dato se inventa. Si una variable no está definida en los pliegos o una fecha tiene matiz, se reproduce la fórmula literal y se marca la salvedad. La entrega es una base verificada de Cataluña, no la lista completa de España.</p>
            </div>
          </section>

          <section class="case-block" id="solucion">
            <p class="kicker"><span class="num">02</span> La solución</p>
            <h2>Un pipeline modular, del export bruto al dossier citado.</h2>
            <p>El proyecto separa fuentes, parsers, normalización, clasificación y generación de informes. Cada paso conserva el original, deja trazabilidad y puede probarse por separado.</p>
            <ol class="steps">
              <li><b>Ingesta tolerante.</b> Parser Socrata que lee 50.370 registros aunque el último esté truncado, conserva el SHA-256 del export original y no modifica el fichero fuente.</li>
              <li><b>Normalización y filtro.</b> Filtra anuncios por fecha de publicación del 24/11/2026, deduplica por órgano + expediente conservando lotes y aplica el umbral PBL sin IVA &lt; 70.000 € (el valor exacto de 70.000 € queda excluido).</li>
              <li><b>Clasificación explicable.</b> Combina códigos CPV y palabras clave; los casos dudosos se etiquetan aparte. Se revisaron manualmente los 26 expedientes que no pasaron el filtro amplio: 0 falsos negativos.</li>
              <li><b>Validación oficial y pliegos.</b> Los 5 candidatos se contrastaron con el JSON oficial de PSCP. Se descargaron PCAP, PPT y anuncios, y se extrajo el texto página a página con pypdf (63 páginas de PCAP y 47 de PPT en CONMIX, entre otros).</li>
              <li><b>Dossier trazable.</b> Cada ficha cita la fuente exacta (documento y página) y deja explícitos los matices: el expediente 006_26001719 se publicó en DOUE el 23/11 y en PSCP el 24/11; la fórmula de Tarragona no define Om ni P.</li>
            </ol>
          </section>

          <section class="case-block" id="resultados">
            <p class="kicker"><span class="num">03</span> Resultados</p>
            <h2>El embudo completo, desde el export bruto hasta la ficha.</h2>
            <div class="funnel" role="img" aria-label="Embudo de filtrado: 50.370 registros parseados, 229 anuncios del 24/11/2026, 108 expedientes únicos, 39 con PBL sin IVA menor de 70.000 euros y 5 candidatos core">
              <div class="funnel-row"><span class="lbl">Registros PSCP parseados</span><span class="funnel-track"><span class="funnel-bar" style="width:100%"></span></span><span class="val">50.370</span></div>
              <div class="funnel-row"><span class="lbl">Anuncios del 24/11/2026</span><span class="funnel-track"><span class="funnel-bar" style="width:62%"></span></span><span class="val">229</span></div>
              <div class="funnel-row"><span class="lbl">Expedientes únicos</span><span class="funnel-track"><span class="funnel-bar" style="width:49%"></span></span><span class="val">108</span></div>
              <div class="funnel-row"><span class="lbl">PBL sin IVA &lt; 70.000 €</span><span class="funnel-track"><span class="funnel-bar" style="width:35%"></span></span><span class="val">39</span></div>
              <div class="funnel-row hot"><span class="lbl">Candidatos core revisados</span><span class="funnel-track"><span class="funnel-bar" style="width:24%"></span></span><span class="val">5</span></div>
            </div>
            <div class="metric-grid">
              <div class="metric-card"><b>5</b><span>fichas completas con los cuatro bloques extraídos</span></div>
              <div class="metric-card"><b>77</b><span>tests en verde: 51 MVP + 16 PSCP + 10 dossier</span></div>
              <div class="metric-card"><b>18/18</b><span>enlaces con HTTP 200 comprobados el 30/11/2026</span></div>
              <div class="metric-card"><b>8/8</b><span>PDFs con MD5 coincidente con el hash oficial de PSCP</span></div>
            </div>
            <p style="margin-top:22px">Además se revisaron 26 expedientes no temáticos sin falsos negativos, se clasificaron 3 dudosos con motivo explícito y se documentaron 31 descartes. Los cinco candidatos fueron CONMIX-0310/2026 (Ajuntament de Reus), 2611MS04 (CCMA), 914787/26 (Àrea Metropolitana de Barcelona), 8004330008-2026-0011604 (Diputació de Tarragona) y 006_26001719 (Institut de Cultura de Barcelona).</p>
            <figure class="case-gallery" style="grid-template-columns:1fr">
              <figure class="wide">
                <img src="../assets/img/projects/pipeline-licitaciones-report.webp" width="1440" height="1000" alt="Extracto del entregable del pipeline de licitaciones públicas con la tabla de resultados del filtro y los cinco candidatos" loading="lazy">
                <figcaption>Extracto del entregable final: aviso de alcance, métricas del filtro y tabla de candidatos con presupuesto y fecha de cierre.</figcaption>
              </figure>
            </figure>
          </section>

          <section class="case-block" id="stack">
            <p class="kicker"><span class="num">04</span> Stack y arquitectura</p>
            <h2>JavaScript para orquestar, Python para leer los pliegos.</h2>
            <p>Sin frameworks pesados: Node.js para el pipeline y Python con pypdf para extraer el texto de los PDF oficiales. Los datos originales se conservan sin modificar.</p>
            <div class="tags">
              <span class="tag">Node.js</span><span class="tag">JavaScript</span><span class="tag">Python</span><span class="tag">pypdf</span><span class="tag">Socrata / PSCP</span><span class="tag">JSON</span><span class="tag">Markdown</span>
            </div>
            <div class="file-grid">
              <div class="file-item"><code>src/parsers/socrata_parser.js</code><span>Parser tolerante del export Socrata.</span></div>
              <div class="file-item"><code>src/sources/pscp_catalunya.js</code><span>Conector de la fuente PSCP Cataluña.</span></div>
              <div class="file-item"><code>src/normalization/pscp_mapper.js</code><span>Normalización de fechas, importes, CPV y lotes.</span></div>
              <div class="file-item"><code>src/normalization/theme_classifier.js</code><span>Clasificación por CPV + palabras clave y revisión manual.</span></div>
              <div class="file-item"><code>src/pipeline/pscp_phase1.js</code><span>Orquestación del filtro y generación de informes.</span></div>
              <div class="file-item"><code>tools/pdf_extract.py</code><span>Extracción de texto página a página con pypdf.</span></div>
              <div class="file-item"><code>tests/test_pscp.js</code><span>16 tests del pipeline PSCP.</span></div>
              <div class="file-item"><code>tests/test_conmix_dossier.js</code><span>10 tests del dossier y sus citas.</span></div>
            </div>
          </section>

          <section class="case-block" id="limites">
            <p class="kicker"><span class="num">05</span> Límites y aprendizaje</p>
            <h2>Lo que queda fuera también forma parte de la entrega.</h2>
            <ul class="clean">
              <li><strong>Cobertura:</strong> solo Cataluña (PSCP). PLACSP estatal no se pudo recuperar; no se afirma que sean todas las licitaciones de España.</li>
              <li><strong>Trazabilidad:</strong> los datos ausentes se marcan como pendientes; no se completan umbrales ni variables por intuición.</li>
              <li><strong>Salvedades documentales:</strong> se documentan el matiz DOUE/PSCP de 006_26001719 y las variables no definidas en la fórmula de Tarragona.</li>
              <li><strong>Aprendizaje:</strong> separar fuente, parser, normalización y clasificación hace que cada decisión sea auditable y que los tests cubran lógica de negocio real.</li>
            </ul>
            <div class="callout callout--lime">
              <span class="mark" aria-hidden="true">✓</span>
              <p><strong>Lo que me llevo:</strong> trabajar con datos públicos sucios, documentar lo que queda fuera y entregar algo que se puede comprobar con tests. Y que decir «no lo sé» también es una respuesta válida.</p>
            </div>
          </section>
{next_project("hashforge", "Siguiente proyecto · 02", "HashForge — Web corporativa y portal")}        </div>
      </div>
    </section>
'''
case_page(
    "pipeline-licitaciones-publicas",
    "Pipeline de licitaciones públicas | Gabriel Bartomeu",
    "Caso de estudio: pipeline en Node.js y Python que filtra 50.370 registros de contratación pública y genera dossieres auditables con citas a PCAP y PPT.",
    pipeline_body,
)

# =====================================================================
# 02 · HASHFORGE
# =====================================================================
hashforge_actions = '''        <div class="case-hero-actions">
          <a class="btn btn--primary btn--sm" href="https://hashforge-demo.surge.sh/" target="_blank" rel="noopener noreferrer">Abrir demo en vivo ''' + ICON_UP_R + '''</a>
          <a class="btn btn--ghost btn--sm" href="https://github.com/gabriel-smx" target="_blank" rel="noopener noreferrer">Más proyectos en GitHub ''' + ICON_UP_R + '''</a>
        </div>'''
hashforge_body = hero(
    ("Caso 02", "Frontend y producto · Demo"),
    "HashForge: una web corporativa que parece <em>producto real.</em>",
    "Diseño y desarrollo de la web pública y el portal de cliente de una empresa ficticia de minería cripto. Marketing, calculadora de rentabilidad, catálogo de hardware, recursos, legal y dashboard operativo en una sola SPA.",
    [
        ("Rol", "Diseño y desarrollo front-end"),
        ("Año", "Diciembre 2026"),
        ("Stack", "React 19, TypeScript, Vite 8, Tailwind CSS 4, React Router 7"),
        ("Estado", "Demo publicada · marca ficticia"),
    ],
    "hashforge-home.webp",
    "Portada de HashForge con el panel de operaciones y el titular sobre hashrate",
    "Portada de HashForge. Marca, cifras y testimonios son ficticios; el proyecto es una demostración de producto.",
    hashforge_actions,
) + f'''    <section class="case-body">
      <div class="container case-layout">
        {toc([("reto", "El reto"), ("construi", "Qué construí"), ("qa", "QA y accesibilidad"), ("stack", "Stack"), ("nota", "Nota y aprendizaje")])}
        <div class="case-content">
          <section class="case-block" id="reto">
            <p class="kicker"><span class="num">01</span> El reto</p>
            <h2>No era una landing: era una pieza de producto completa.</h2>
            <p>El objetivo era construir la presencia digital de una empresa de minería cripto ficticia con el nivel de acabado de un producto real: varias rutas, estados de carga y error, lógica financiera interactiva, un portal con datos simulados y una base técnica que aguantara una auditoría de accesibilidad y pruebas automatizadas.</p>
            <p>El resultado es una SPA con <strong>10 rutas</strong> que cubre todo el recorrido: descubrir el servicio, calcular rentabilidad, comparar hardware, leer recursos, contactar y entrar al panel de cliente.</p>
          </section>

          <section class="case-block" id="construi">
            <p class="kicker"><span class="num">02</span> Qué construí</p>
            <h2>Marketing, herramienta y panel en una misma experiencia.</h2>
            <ul class="clean">
              <li><strong>Home editorial</strong> con hero animado, panel de operaciones, ticker de mercado, bento de valor, planes, proceso, instalaciones, testimonios, FAQ y CTA de conversión.</li>
              <li><strong>Calculadora interactiva:</strong> 4 monedas (BTC, LTC, KAS, ETC), 13 equipos de referencia, tarifa energética, comisión de pool, moneda de visualización, desglose de costes, ROI, proyección y ajustes avanzados.</li>
              <li><strong>Catálogo de hardware</strong> con filtros por algoritmo, búsqueda y ordenación por precio; <strong>centro de recursos</strong> con seis artículos completos, filtros por categoría y navegación contextual.</li>
              <li><strong>Portal de cliente demo</strong> (<code>/portal</code>): gráficas SVG por rango temporal, filtro de flota, copia de wallet, exportación CSV, alertas y facturación estimada.</li>
              <li><strong>Formulario de contacto</strong> con validación y prefill desde la calculadora; preferencias de cookies persistentes y cuatro documentos legales.</li>
              <li><strong>Base técnica:</strong> rutas lazy con code splitting (~117 KB gzip de entrada), metadatos dinámicos por página, Open Graph, manifest, sitemap y robots, error boundary global y fallback sin JavaScript.</li>
            </ul>
            <figure class="case-gallery">
              <figure>
                <img src="../assets/img/projects/hashforge-portal.webp" width="1440" height="1947" alt="Portal de cliente demo de HashForge con tarjetas de resumen, gráfica de rendimiento, wallet y tabla de flota" loading="lazy">
                <figcaption>Portal de cliente demo: resumen de flota, rendimiento, wallet, actividad, liquidaciones y facturación.</figcaption>
              </figure>
              <figure>
                <img src="../assets/img/projects/hashforge-calculadora.webp" width="1440" height="900" alt="Página de la calculadora de rentabilidad de HashForge" loading="lazy">
                <figcaption>Calculadora de rentabilidad: 4 monedas y 13 equipos con datos de referencia.</figcaption>
              </figure>
            </figure>
          </section>

          <section class="case-block" id="qa">
            <p class="kicker"><span class="num">03</span> QA y accesibilidad</p>
            <h2>Verificado con Playwright y Axe antes de darlo por terminado.</h2>
            <div class="metric-grid">
              <div class="metric-card"><b>75/75</b><span>pruebas funcionales superadas</span></div>
              <div class="metric-card"><b>0</b><span>violaciones Axe WCAG A/AA en rutas principales</span></div>
              <div class="metric-card"><b>390 · 768 · 1440</b><span>anchos verificados sin scroll horizontal</span></div>
              <div class="metric-card"><b>~117 KB</b><span>gzip de entrada gracias al code splitting</span></div>
            </div>
            <p style="margin-top:22px">Los scripts de QA comprueban flujos, formularios, filtros, portal y responsive; la auditoría Axe recorre las rutas principales y las capturas visuales cubren escritorio y móvil. También se cuidaron navegación por teclado, atributos <code>aria-*</code>, skip link, foco visible, respeto de <code>prefers-reduced-motion</code> y estados de error.</p>
          </section>

          <section class="case-block" id="stack">
            <p class="kicker"><span class="num">04</span> Stack</p>
            <h2>Tecnología actual, sin librerías de más.</h2>
            <div class="tags">
              <span class="tag">React 19</span><span class="tag">TypeScript</span><span class="tag">Vite 8</span><span class="tag">Tailwind CSS 4</span><span class="tag">React Router 7</span><span class="tag">Lucide</span><span class="tag">Playwright</span><span class="tag">Axe</span><span class="tag">oxlint</span>
            </div>
            <div class="two-col">
              <div class="info-card">
                <p class="label">Producto</p>
                <h3>Datos tipados y contenido real</h3>
                <p>Planes, hardware, monedas, FAQs, artículos y legal viven en módulos de datos tipados; las gráficas, mapas e ilustraciones son SVG y CSS propios.</p>
              </div>
              <div class="info-card">
                <p class="label">Calidad</p>
                <h3>Rendimiento y accesibilidad</h3>
                <p>Code splitting por ruta, fuentes locales, foco visible, contraste cuidado, fallback sin JS y respeto por las preferencias de movimiento.</p>
              </div>
            </div>
          </section>

          <section class="case-block" id="nota">
            <p class="kicker"><span class="num">05</span> Nota y aprendizaje</p>
            <h2>Una demo honesta también se diseña.</h2>
            <div class="callout callout--warn">
              <span class="mark" aria-hidden="true">!</span>
              <p><strong>HashForge es una marca ficticia.</strong> Las cifras, testimonios, equipos y pagos son simulados; no se ofrece ningún servicio real de inversión, hosting o minería. El aviso de riesgos y el resto de documentos legales están incluidos dentro de la propia web.</p>
            </div>
            <p style="margin-top:22px">Aprendizaje: construir una demo con la misma exigencia que un producto real —accesibilidad, QA y rendimiento— obliga a tomar mejores decisiones de arquitectura y de diseño, y deja un resultado que se puede enseñar sin matices incómodos.</p>
          </section>
{next_project("revuelta", "Siguiente proyecto · 03", "ReVuelta — Marketplace de segunda mano")}        </div>
      </div>
    </section>
'''
case_page(
    "hashforge",
    "HashForge · Web corporativa y portal de cliente (demo) | Gabriel Bartomeu",
    "Caso de estudio de HashForge: web corporativa y portal de cliente demo en React, TypeScript y Tailwind, con calculadora de rentabilidad, QA con Playwright y 0 violaciones WCAG.",
    hashforge_body,
)

# =====================================================================
# 03 · REVUELTA
# =====================================================================
revuelta_actions = '''        <div class="case-hero-actions">
          <a class="btn btn--primary btn--sm" href="https://revuelta-demo.surge.sh/" target="_blank" rel="noopener noreferrer">Abrir demo en vivo ''' + ICON_UP_R + '''</a>
        </div>'''
revuelta_body = hero(
    ("Caso 03", "Producto y frontend · Demo funcional"),
    "ReVuelta: un marketplace de segunda mano que funciona <em>sin backend.</em>",
    "Borrador funcional para vender electrónica, motores y herramientas cerca de casa. Diseño, identidad y desarrollo completo de una demo que se abre en cualquier navegador, sin instalar nada y sin costes de servidor.",
    [
        ("Rol", "Producto, diseño y desarrollo front-end"),
        ("Año", "Diciembre 2026"),
        ("Stack", "HTML, CSS, JavaScript, localStorage"),
        ("Estado", "Demo publicada · datos locales"),
    ],
    "revuelta-home.webp",
    "Portada de ReVuelta con el titular «Dale una segunda vuelta a lo que ya no usas» y una moto destacada",
    "Portada de ReVuelta. Anuncios, precios y perfiles son de ejemplo; las fotografías son de Unsplash.",
    revuelta_actions,
) + f'''    <section class="case-body">
      <div class="container case-layout">
        {toc([("reto", "El reto"), ("incluye", "Qué incluye"), ("calidad", "Calidad"), ("stack", "Stack"), ("nota", "Nota y siguiente paso")])}
        <div class="case-content">
          <section class="case-block" id="reto">
            <p class="kicker"><span class="num">01</span> El reto</p>
            <h2>Validar una idea de negocio sin gastar un euro en infraestructura.</h2>
            <p>La idea era validar un marketplace familiar sin asumir costes de servidor: debía parecer un producto real, funcionar abriendo un archivo y guardar todo en el navegador de cada visitante. El reto técnico era sostener una experiencia completa —catálogo, publicación, ofertas y panel de vendedor— solo con <strong>HTML, CSS y JavaScript</strong>.</p>
            <p>El proyecto incluye también la identidad visual, los textos, la guía de lanzamiento y las plantillas para preparar las primeras publicaciones reales.</p>
          </section>

          <section class="case-block" id="incluye">
            <p class="kicker"><span class="num">02</span> Qué incluye</p>
            <h2>Todo el recorrido de compra y venta, en el navegador.</h2>
            <ul class="clean">
              <li><strong>Catálogo:</strong> 15 anuncios activos y 1 vendido en 8 categorías, búsqueda, filtros combinados (categoría, estado, precio, ubicación, envío), ordenación y filtros reflejados en la URL para compartir búsquedas.</li>
              <li><strong>Ficha de producto:</strong> galería, visor ampliado, especificaciones, vendedor, consejos de seguridad, favoritos persistentes, contacto con mensaje preparado y apertura de WhatsApp, y flujo de oferta.</li>
              <li><strong>Publicación de anuncios:</strong> validación campo a campo, subida y compresión de hasta 6 fotos en el navegador (máx. 1200 px, JPEG 0,74), vista previa en directo y edición de anuncios existentes.</li>
              <li><strong>Panel de vendedor:</strong> estadísticas, ofertas recibidas, pausa, marcar como vendido, reactivación y borrado; perfil editable, exportación JSON de la demo y reinicio a los datos originales.</li>
              <li><strong>Accesibilidad y detalle:</strong> diseño responsive probado a 1440 y 390 px, tipografías incrustadas para funcionar con <code>file://</code>, foco visible, etiquetas de formulario, textos alternativos, cierre con Escape y bloqueo de scroll en modales.</li>
              <li><strong>Privacidad:</strong> sin cookies de analítica ni peticiones a terceros; todo se guarda en la clave <code>revuelta.v1.*</code> de localStorage.</li>
            </ul>
            <figure class="case-gallery">
              <figure class="wide">
                <img src="../assets/img/projects/revuelta-producto.webp" width="1440" height="1000" alt="Ficha de producto de ReVuelta con galería de un iPhone, precio, vendedor y acciones de propietario" loading="lazy">
                <figcaption>Ficha de producto con galería, vendedor, oferta y acciones de propietario.</figcaption>
              </figure>
              <figure>
                <div class="shot-phone-tile"><div class="shot-phone"><img src="../assets/img/projects/revuelta-movil.webp" width="780" height="1688" alt="Inicio de ReVuelta en móvil" loading="lazy"></div></div>
                <figcaption>Inicio en móvil (390 px): menú, buscador, categorías y destacados.</figcaption>
              </figure>
              <figure>
                <div class="shot-phone-tile"><div class="shot-phone"><img src="../assets/img/projects/revuelta-cuenta.webp" width="780" height="1688" alt="Panel de vendedor de ReVuelta en móvil" loading="lazy"></div></div>
                <figcaption>Panel de vendedor en móvil: anuncios, ofertas y gestión de la cuenta.</figcaption>
              </figure>
            </figure>
          </section>

          <section class="case-block" id="calidad">
            <p class="kicker"><span class="num">03</span> Calidad</p>
            <h2>Probado en navegador real, sin errores de consola.</h2>
            <div class="metric-grid">
              <div class="metric-card"><b>16</b><span>anuncios de ejemplo en 8 categorías</span></div>
              <div class="metric-card"><b>2</b><span>anchos clave verificados: 1440 y 390 px</span></div>
              <div class="metric-card"><b>0</b><span>dependencias y 0 € de infraestructura</span></div>
              <div class="metric-card"><b>100 %</b><span>del estado guardado en el navegador</span></div>
            </div>
            <p style="margin-top:22px">Se probaron en Chromium/Brave la navegación entre rutas, la búsqueda desde cabecera, los filtros combinados y compartibles, «cargar más», favoritos persistentes, ficha, galería, visor ampliado, contacto y oferta, publicación con compresión de foto, edición, panel de vendedor, perfil editable y reinicio. La apertura mediante <code>file://</code> también funciona.</p>
          </section>

          <section class="case-block" id="stack">
            <p class="kicker"><span class="num">04</span> Stack</p>
            <h2>Menos herramientas, más producto.</h2>
            <div class="tags">
              <span class="tag">HTML5</span><span class="tag">CSS3 · sistema de diseño</span><span class="tag">JavaScript vanilla</span><span class="tag">localStorage</span><span class="tag">WebP</span><span class="tag">Fuentes OFL incrustadas</span>
            </div>
            <div class="two-col">
              <div class="info-card">
                <p class="label">Diseño</p>
                <h3>Identidad propia</h3>
                <p>Paleta papel + lima + verde tinta, tipografía Bricolage Grotesque y Manrope, tarjetas editoriales y microinteracciones cuidadas.</p>
              </div>
              <div class="info-card">
                <p class="label">Técnica</p>
                <h3>Estado y router propios</h3>
                <p>Sin build ni dependencias: router por hash, estado en localStorage, compresión de imágenes con canvas y exportación de copia JSON.</p>
              </div>
            </div>
          </section>

          <section class="case-block" id="nota">
            <p class="kicker"><span class="num">05</span> Nota y siguiente paso</p>
            <h2>Un borrador muy completo, no un marketplace operativo.</h2>
            <div class="callout callout--warn">
              <span class="mark" aria-hidden="true">!</span>
              <p><strong>Es una demo local:</strong> los datos se guardan solo en el navegador de cada visitante. No hay cuentas reales, pagos, envíos, mensajes ni moderación; los anuncios, perfiles y fotos son de ejemplo y la web incluye <code>noindex</code> mientras sea un borrador.</p>
            </div>
            <p style="margin-top:22px">El siguiente paso natural es validar el catálogo real y, si funciona, añadir autenticación, base de datos y almacenamiento (por ejemplo con Supabase) manteniendo la misma experiencia. El README incluye el modelo de datos mínimo, las políticas RLS y el plan de lanzamiento por fases.</p>
          </section>
{next_project("medview3d", "Siguiente proyecto · 04", "MedView3D — Imágenes médicas NIfTI")}        </div>
      </div>
    </section>
'''
case_page(
    "revuelta",
    "ReVuelta · Marketplace de segunda mano (demo) | Gabriel Bartomeu",
    "Caso de estudio de ReVuelta: marketplace de segunda mano para electrónica, motores y herramientas, desarrollado con HTML, CSS y JavaScript sin backend ni costes de servidor.",
    revuelta_body,
)

# =====================================================================
# 04 · MEDVIEW3D
# =====================================================================
medview_body = hero(
    ("Caso 04", "Bioinformática y datos · Proyecto académico"),
    "MedView3D: imágenes médicas en el navegador, <em>con máscaras editables.</em>",
    "Aplicación web en Python y Streamlit para visualizar volúmenes médicos NIfTI (.nii / .nii.gz), revisar fases y cortes, anotar hallazgos y crear máscaras de segmentación sin salir del navegador.",
    [
        ("Rol", "Desarrollo de aplicación · proyecto académico DAW"),
        ("Año", "2025 — 2026"),
        ("Stack", "Python, Streamlit, NumPy, NiBabel, Pillow"),
        ("Código", '<a href="https://github.com/gabriel-smx/medview3d" target="_blank" rel="noopener noreferrer">github.com/gabriel-smx/medview3d</a>'),
    ],
    "medview3d-cover.webp",
    "Interfaz de MedView3D con un corte cardíaco, una máscara de segmentación resaltada y herramientas de edición",
    "Mockup ilustrativo de la interfaz construido a partir de un volumen NIfTI real de ejemplo (patient0002); no es una captura literal de la aplicación.",
) + f'''    <section class="case-body">
      <div class="container case-layout">
        {toc([("reto", "El reto"), ("funciones", "Funcionalidades"), ("stack", "Stack y arquitectura"), ("aprendizaje", "Aprendizaje")])}
        <div class="case-content">
          <section class="case-block" id="reto">
            <p class="kicker"><span class="num">01</span> El reto</p>
            <h2>Llevar un flujo de imagen médica a una aplicación web sencilla.</h2>
            <p>El proyecto nace del perfil de Bioinformática del ciclo DAW: aplicar desarrollo web a un flujo real de revisión de imágenes médicas. Había que permitir cargar volúmenes <strong>NIfTI</strong>, navegar por sus fases y cortes, ajustar la visualización y anotar máscaras directamente en el navegador, exportándolas después en el mismo formato.</p>
            <p>La herramienta está pensada para revisar datasets, marcar cortes relevantes y crear o corregir segmentaciones sin depender de software de escritorio.</p>
          </section>

          <section class="case-block" id="funciones">
            <p class="kicker"><span class="num">02</span> Funcionalidades</p>
            <h2>Visualizar, anotar y exportar.</h2>
            <ul class="clean">
              <li><strong>Carga de volúmenes</strong> <code>.nii</code> y <code>.nii.gz</code> y lectura de datos con NiBabel y NumPy.</li>
              <li><strong>Navegación por fases y cortes</strong>, con ajuste de brillo y contraste para revisar tejidos y bordes.</li>
              <li><strong>Marcado de cortes relevantes</strong> y comentarios para dejar constancia de la revisión.</li>
              <li><strong>Editor de máscaras</strong> con pincel, borrador y polígono, además de importación de máscaras existentes.</li>
              <li><strong>Exportación de máscaras</strong> por corte o por volumen en formato NIfTI y resumen de anotaciones.</li>
            </ul>
            <div class="callout callout--lime">
              <span class="mark" aria-hidden="true">✓</span>
              <p><strong>Enfoque:</strong> interfaz en español, dependencias fijadas y un flujo de trabajo pensado para revisar un volumen de principio a fin: cargar, explorar, anotar y exportar.</p>
            </div>
          </section>

          <section class="case-block" id="stack">
            <p class="kicker"><span class="num">03</span> Stack y arquitectura</p>
            <h2>Python y Streamlit, con el canvas bien sujeto.</h2>
            <div class="tags">
              <span class="tag">Python</span><span class="tag">Streamlit</span><span class="tag">NumPy</span><span class="tag">NiBabel</span><span class="tag">Pillow</span><span class="tag">streamlit-drawable-canvas</span>
            </div>
            <div class="file-grid">
              <div class="file-item"><code>medview/medview.py</code><span>Aplicación principal: carga, visor, editor de máscaras y exportación.</span></div>
              <div class="file-item"><code>medview/requirements.txt</code><span>Dependencias fijadas para evitar incompatibilidades del canvas.</span></div>
              <div class="file-item"><code>medview/readme.md</code><span>Instalación y ejecución con <code>streamlit run</code>.</span></div>
              <div class="file-item"><code>patient0002.nii</code><span>Volumen de ejemplo para probar la aplicación (no incluido en el repo).</span></div>
            </div>
            <p style="margin-top:22px">Se fijaron versiones concretas de Streamlit (1.32) y streamlit-drawable-canvas (0.9.3) porque el canvas fallaba con versiones más recientes. La aplicación está pensada para ejecutarse en local con Python 3.9–3.11. El repositorio incluye instrucciones de instalación y ejecución.</p>
          </section>

          <section class="case-block" id="aprendizaje">
            <p class="kicker"><span class="num">04</span> Aprendizaje</p>
            <h2>Datos con contexto: cuando el código tiene que entender el dominio.</h2>
            <p>Trabajar con datos médicos reales obliga a pensar en formatos, ejes, fases y en una interfaz clara que no estorbe. Fue el proyecto que conectó mi formación en bioinformática con el desarrollo de aplicaciones web y el que me llevó a cuidar especialmente la visualización y el estado de la interfaz.</p>
            <p>El código está disponible en <a href="https://github.com/gabriel-smx/medview3d" target="_blank" rel="noopener noreferrer">github.com/gabriel-smx/medview3d</a>.</p>
          </section>
{next_project("pathowatch", "Siguiente proyecto · 05", "PathoWatch — Vigilancia y modelado de enfermedades")}        </div>
      </div>
    </section>
'''
case_page(
    "medview3d",
    "MedView3D · Visualizador y editor de imágenes médicas NIfTI | Gabriel Bartomeu",
    "Caso de estudio de MedView3D: aplicación web en Python y Streamlit para visualizar volúmenes médicos NIfTI y crear máscaras de segmentación.",
    medview_body,
)

# =====================================================================
# 05 · PATHOWATCH
# =====================================================================
PATHO_GITLAB = "https://gitlab.com/newtonthapa35/dawbioFinal"
pathowatch_actions = '''        <div class="case-hero-actions">
          <a class="btn btn--primary btn--sm" href="https://gitlab.com/newtonthapa35/dawbioFinal" target="_blank" rel="noopener noreferrer">Ver repositorio en GitLab ''' + ICON_UP_R + '''</a>
        </div>'''
pathowatch_body = hero(
    ("Caso 05", "Proyecto académico · Full-stack en equipo"),
    "PathoWatch: vigilancia y modelado de <em>enfermedades infecciosas.</em>",
    "Plataforma web para consultar datos oficiales de la OMS, explorarlos con mapas y gráficas interactivas y simular brotes con modelos epidemiológicos SIR, SEIR y SEIRS. Proyecto final del ciclo DAW (perfil Bioinformática) desarrollado en equipo.",
    [
        ("Rol", "Desarrollo frontend · proyecto académico en equipo"),
        ("Año", "2024 — 2025 · Ciclo DAW · Bioinformática"),
        ("Stack", "Angular 19, TypeScript, Flask, MySQL, JWT, WHO API"),
        ("Código", '<a href="https://gitlab.com/newtonthapa35/dawbioFinal" target="_blank" rel="noopener noreferrer">gitlab.com/newtonthapa35/<wbr>dawbioFinal</a>'),
    ],
    "pathowatch-cover.webp",
    "Mockup ilustrativo de PathoWatch: panel de simulación epidémica con curvas SEIR, fuentes de datos de la OMS y parámetros del modelo",
    "Mockup ilustrativo construido a partir de las funcionalidades del repositorio. Las curvas son esquemáticas y no reproducen una simulación real.",
    pathowatch_actions,
) + f'''    <section class="case-body">
      <div class="container case-layout">
        {toc([("reto", "El reto"), ("funciones", "Qué hace"), ("aportacion", "Mi aportación"), ("stack", "Stack y arquitectura"), ("limites", "Límites y aprendizaje")])}
        <div class="case-content">
          <section class="case-block" id="reto">
            <p class="kicker"><span class="num">01</span> El reto</p>
            <h2>Convertir datos sanitarios oficiales en información útil y simulable.</h2>
            <p>PathoWatch nace como proyecto final del ciclo de <strong>Desarrollo de Aplicaciones Web</strong> (perfil Bioinformática). El objetivo: construir un sistema de vigilancia y análisis de enfermedades infecciosas que reuniera datos epidemiológicos de fuentes oficiales, los hiciera comprensibles para ciudadanía y profesionales y permitiera lanzar simulaciones con modelos matemáticos.</p>
            <p>El proyecto lo desarrollamos <strong>en equipo</strong> durante el curso 2024–2025. El repositorio es público en GitLab y conserva todo el histórico de trabajo: <strong>230 commits en la rama principal</strong>, con ramas de desarrollo por integrante y coordinación continua entre backend y frontend.</p>
            <div class="metric-grid">
              <div class="metric-card"><b>49</b><span>commits propios en la rama principal</span></div>
              <div class="metric-card"><b>230</b><span>commits totales del equipo en main</span></div>
              <div class="metric-card"><b>3</b><span>modelos epidémicos implementados</span></div>
              <div class="metric-card"><b>3</b><span>fuentes de datos sanitarios integradas</span></div>
            </div>
          </section>

          <section class="case-block" id="funciones">
            <p class="kicker"><span class="num">02</span> Qué hace la plataforma</p>
            <h2>De los datos de la OMS a la simulación, en un solo lugar.</h2>
            <ul class="clean">
              <li><strong>Datos de la OMS:</strong> integración con la API del Global Health Observatory (GHO) y con WHO Outbreak News, además de series históricas de COVID-19 por país.</li>
              <li><strong>Visualización interactiva:</strong> datos históricos por enfermedad y país, estadísticas gráficas comparativas y mapas mundiales de casos.</li>
              <li><strong>Noticias de brotes:</strong> lectura de artículos de la OMS y extracción automática de países y enfermedades mencionados mediante un modelo NER con spaCy.</li>
              <li><strong>Simulador epidémico:</strong> modelos SIR, SEIR y SEIRS con parámetros configurables (población, expuestos, infectados y recuperados iniciales, tasas de infección y recuperación, días) y guardado del histórico por usuario.</li>
              <li><strong>Cuentas de usuario:</strong> registro con verificación por correo, inicio y cierre de sesión con JWT en cookie httpOnly y rutas protegidas.</li>
            </ul>
            <div class="callout callout--lime">
              <span class="mark" aria-hidden="true">✓</span>
              <p><strong>Enfoque:</strong> acercar la información epidemiológica a perfiles muy distintos: desde la ciudadanía que consulta el mapa de brotes o las gráficas hasta profesionales que lanzan simulaciones y revisan su histórico.</p>
            </div>
          </section>

          <section class="case-block" id="aportacion">
            <p class="kicker"><span class="num">03</span> Mi aportación</p>
            <h2>Frontend en Angular: de los datos brutos a pantallas comprensibles.</h2>
            <p>Dentro del equipo me centré en el <strong>desarrollo frontend</strong>: construir las vistas que convierten los datos y las simulaciones en algo legible y ajustar la integración de la interfaz con la API. Estos son los módulos en los que trabajé según el histórico de commits:</p>
            <div class="file-grid">
              <div class="file-item"><code>Disease-Data/historical-data</code><span>Consulta de datos históricos por enfermedad y país.</span></div>
              <div class="file-item"><code>Data-Visualizacion/graphical-statistics</code><span>Estadísticas gráficas y comparativas.</span></div>
              <div class="file-item"><code>Article/world-map</code><span>Mapa mundial de casos y brotes.</span></div>
              <div class="file-item"><code>Article/news-outbreak</code><span>Listado de noticias de brotes de la OMS.</span></div>
              <div class="file-item"><code>features/epidemic-models</code><span>Vistas de simulación e historial de modelos.</span></div>
              <div class="file-item"><code>auth/* · components/navbar · about</code><span>Pantallas de acceso y verificación, navegación y presentación.</span></div>
            </div>
            <p style="margin-top:22px">También participé en el cambio de la API al entorno local para trabajar contra el backend propio, en la carga de datos de COVID-19, en la estructuración de las vistas de modelos y en una pasada de mejora de diseño y refactor de carpetas al final del proyecto.</p>
          </section>

          <section class="case-block" id="stack">
            <p class="kicker"><span class="num">04</span> Stack y arquitectura</p>
            <h2>Angular 19 al frente, Flask y MySQL detrás.</h2>
            <p>Una SPA en Angular con Tailwind CSS y librerías de visualización (amCharts, ngx-charts, Leaflet, D3) consume una API REST en Flask con MySQL. La autenticación usa JWT en cookie httpOnly y el código de verificación se envía por correo desde el backend.</p>
            <div class="tags">
              <span class="tag">Angular 19</span><span class="tag">TypeScript</span><span class="tag">Tailwind CSS 4</span><span class="tag">Flask 3</span><span class="tag">Python 3.12</span><span class="tag">MySQL</span><span class="tag">JWT</span><span class="tag">spaCy</span><span class="tag">amCharts</span><span class="tag">WHO API</span>
            </div>
            <div class="file-grid">
              <div class="file-item"><code>frontend/src/app/</code><span>SPA Angular: auth, datos, visualización, artículos, simulación y componentes.</span></div>
              <div class="file-item"><code>backend/app/routes.py</code><span>API REST: autenticación, enfermedades, países, artículos, modelos e historial.</span></div>
              <div class="file-item"><code>backend/app/services.py</code><span>Acceso a MySQL, usuarios, tokens JWT, correo y consultas de datos.</span></div>
              <div class="file-item"><code>backend/app/EPI_model/calculation.py</code><span>Implementación propia de los modelos SIR, SEIR y SEIRS con validación de parámetros.</span></div>
              <div class="file-item"><code>backend/app/NER_model/</code><span>Reconocimiento de países y enfermedades en noticias con spaCy.</span></div>
              <div class="file-item"><code>backend/app/WHOscrape · WHOCOUNTRY</code><span>Descarga, filtrado e ingesta de datos de la OMS en la base de datos.</span></div>
            </div>
            <p style="margin-top:22px">La API expone endpoints como <code>/SIR</code>, <code>/SEIR</code>, <code>/SEIRS</code> y sus variantes de simulación, <code>/userHistory</code>, <code>/getDiseasesByName</code>, <code>/getArticlesByCountry</code>, <code>/register</code> o <code>/login</code>.</p>
          </section>

          <section class="case-block" id="limites">
            <p class="kicker"><span class="num">05</span> Límites y aprendizaje</p>
            <h2>Un proyecto académico honesto, con equipo y alcance claros.</h2>
            <ul class="clean">
              <li><strong>Proyecto en equipo:</strong> la autoría es compartida; este caso describe el conjunto de la plataforma y señala mi aportación principal en frontend.</li>
              <li><strong>Sin demo pública:</strong> la aplicación necesita el backend Flask, MySQL y variables de entorno; el código y la documentación están en GitLab.</li>
              <li><strong>Ámbito académico:</strong> las simulaciones son educativas y no constituyen predicciones sanitarias reales ni asesoramiento médico.</li>
              <li><strong>Aprendizaje:</strong> trabajar con datos de la OMS y modelos epidemiológicos me permitió unir bioinformática y desarrollo web, y coordinarme con un equipo real usando ramas, merges y revisiones.</li>
            </ul>
            <div class="callout callout--lime">
              <span class="mark" aria-hidden="true">✓</span>
              <p><strong>Lo que me llevo:</strong> integrar una API REST con datos de la OMS en una SPA Angular, coordinarme con el equipo usando Git y traducir conceptos científicos a algo que se entienda en pantalla.</p>
            </div>
            <p style="margin-top:22px">El código completo está disponible en <a href="https://gitlab.com/newtonthapa35/dawbioFinal" target="_blank" rel="noopener noreferrer">gitlab.com/newtonthapa35/dawbioFinal</a>.</p>
          </section>
{next_project("pipeline-licitaciones-publicas", "Volver al principio · 01", "Pipeline de licitaciones públicas")}        </div>
      </div>
    </section>
'''
case_page(
    "pathowatch",
    "PathoWatch · Vigilancia y modelado de enfermedades | Gabriel Bartomeu",
    "Caso de estudio de PathoWatch: plataforma full-stack en Angular, Flask y MySQL para consultar datos de la OMS, visualizar enfermedades y simular brotes con modelos SIR, SEIR y SEIRS. Proyecto académico en equipo.",
    pathowatch_body,
)
