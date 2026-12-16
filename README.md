# Portafolio · Gabriel Bartomeu

Portafolio personal de **Gabriel Bartomeu Hrybaila**, desarrollador web en Terrassa (Barcelona).

**En línea:** https://gabriel-smx.github.io/

Web estática sin frameworks ni build (HTML, CSS y JavaScript a pelo), con fuentes autoalojadas y tema claro/oscuro. Incluye la página de inicio y cinco fichas de proyectos:

| Ruta | Proyecto |
| --- | --- |
| `/` | Inicio: proyectos, sobre mí, trayectoria y contacto |
| `/proyectos/pipeline-licitaciones-publicas.html` | Pipeline de licitaciones públicas |
| `/proyectos/hashforge.html` | HashForge · web corporativa y portal de cliente (demo) |
| `/proyectos/revuelta.html` | ReVuelta · marketplace de segunda mano (demo) |
| `/proyectos/medview3d.html` | MedView3D · visualizador de imágenes médicas NIfTI |
| `/proyectos/pathowatch.html` | PathoWatch · vigilancia y modelado de enfermedades (proyecto académico en equipo) |

## Estructura

```
index.html                  Página de inicio
proyectos/                  Casos de estudio (generados con scripts/build_cases.py)
assets/
  css/styles.css            Sistema de diseño, componentes, responsive y tema oscuro
  js/main.js                Tema, menú móvil, animaciones de entrada y copiar correo
  fonts/                    Bricolage Grotesque, Manrope e Instrument Serif (OFL)
  img/                      Favicon, portada Open Graph y capturas de proyectos en WebP
  cv/                       Currículum en PDF
  og-cover.png              Imagen Open Graph 1200 × 630
scripts/
  build_cases.py            Genera las páginas de proyectos/*.html
  qa-screenshots.mjs        Auditoría con Playwright (escritorio, móvil, tableta y tema oscuro)
  render-visuals.mjs        Renderiza las portadas visuales de los proyectos
  visuals/                  Plantillas HTML de las portadas
```

## Cómo está hecho

- HTML, CSS y JavaScript sin framework, sin bundler y sin dependencias en producción.
- Fuentes autoalojadas (Bricolage Grotesque, Manrope e Instrument Serif) y tema claro/oscuro guardado en `localStorage`.
- Los textos, los datos y el diseño son míos. Uso la IA como herramienta para avanzar más rápido en lo repetitivo (borradores, refactor, pruebas); después reviso, pruebo y ajusto cada cambio. Si no sé explicar algo, no se sube.
- El código intenta ser fácil de leer: comentarios en español, nombres claros y pocas florituras.

## Editar y publicar

1. Edita `index.html`, `assets/css/styles.css` o `assets/js/main.js`.
2. Si cambias los textos o los datos de un caso de estudio, edita `scripts/build_cases.py` y regenera:
   ```bash
   python scripts/build_cases.py
   ```
3. Publica los cambios:
   ```bash
   git add -A && git commit -m "Describe el cambio" && git push
   ```
   GitHub Pages sirve la rama `main` en https://gabriel-smx.github.io/ automáticamente.

## QA local

```bash
python -m http.server 8090 --bind 127.0.0.1
node scripts/qa-screenshots.mjs
```

El script usa `playwright-core` del proyecto hermano `../hashforge` y Microsoft Edge/Chrome instalado en el sistema. Comprueba consola, errores de carga, imágenes rotas y desbordamiento horizontal en escritorio, móvil, tableta y tema oscuro. Las capturas se guardan en `%TEMP%\opencode\pf\qa`.

## Enlaces a proyectos

- HashForge (demo): https://hashforge-demo.surge.sh/ (surge.sh, `200.html` para rutas SPA)
- ReVuelta (demo): https://revuelta-demo.surge.sh/ (surge.sh)
- MedView3D (código): https://github.com/gabriel-smx/medview3d
- PathoWatch (código): https://gitlab.com/newtonthapa35/dawbioFinal

Las demos y repositorios son proyectos independientes con su propio código; este repositorio solo contiene el portafolio que los enlaza.
