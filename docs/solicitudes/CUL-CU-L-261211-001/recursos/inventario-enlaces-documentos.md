# Inventario y validación de enlaces, documentos y recursos (CUL-CU-L-261211-001)

Investigación de solo lectura. No se modificó ningún archivo del repositorio. Entregables: este informe y `e:\gestor\.agents\tasks\inventario-enlaces-documentos.csv` (333 filas, separador `;`, UTF-8 con BOM). Los scripts y miniaturas de apoyo quedaron en `e:\gestor\.tmp-inv\` (temporales, para la limpieza de cierre).

## 1. Resumen

- Las cinco páginas están completas en estructura. Lo que impide publicar no es código: son **14 vínculos de SharePoint que no se pueden abrir sin sesión, 17 botones inactivos, 11 portadas inexistentes y 4 documentos sin nombre ni URL** (cuadernillos 1 a 4 de Territorios Bioculturales).
- Todas las imágenes que usan las páginas existen en `assets/img/` y pesan menos de 300 KB (la mayor es `mediciones-hero-escritorio.webp`, 219 KB). Ningún enlace interno está roto: las 24 anclas y las 39 páginas internas existen.
- Los 6 mapas (StoryMaps) responden HTTP 200. Los enlaces públicos de mincultura.gov.co responden 200.
- Las URL de SharePoint no se pueden verificar sin autenticarse (no se intentó). Una consulta anónima a cada una redirige (301) a la biblioteca de documentos, y la del Word (`:w:`) a `Authenticate.aspx`. Todas tienen forma `/:b:/r/...` o `/:f:/r/...`, no `/:b:/s/` ni `/:b:/g/`. Eso indica enlaces para personas con acceso, no enlaces anónimos. Es una inferencia: solo el área puede confirmarlo.
- Existen alternativas públicas ya publicadas en el portal para varias piezas (ver sección 5).

### Totales por clasificación (255 elementos extraídos de las cinco páginas; los 37 de `partials/` van en el CSV aparte)

| Clasificación | Total | Detalle |
|---|---|---|
| a OK interno | 68 | 24 anclas, 39 páginas, 5 controles de menú |
| b OK público externo | 101 | 20 `mailto:`/`tel:` (sin HTTP), el resto con HTTP 200 o 206 (portal, StoryMaps, hojas de estilo, logos) |
| c SharePoint interno (requiere autenticación) | 14 | Mediciones 1, Publicaciones 2, Investigaciones 1, Repositorio 10 |
| d Sin destino | 32 | 15 con `#` (Glosario, Privacidad y Términos, ×5 páginas) y 17 botones inactivos |
| e Imagen local | 40 existentes, 0 inexistentes entre las usadas | |
| f Recurso roto | 0 en las páginas | |

Aparte, en `partials/head.html` el favicon `https://www.mincultura.gov.co/Style%20Library/images/favicon.ico` responde 404 (f). Ninguna de las cinco páginas incluye los partials, así que no afecta lo publicado.

La matriz v2 pide 41 recursos que la página no tiene o tiene sin usar (filas añadidas al CSV): 14 sin destino, 13 imágenes, 10 vínculos SharePoint, 2 públicos y 2 internos.

## 2. Necesidades específicas por entregar

Responsable: la matriz no nombra personas salvo en la hoja Call to action (columna Responsable): Nathalia y Valentina (Mediciones), Luz Mary (Publicaciones, Territorios bioculturales, Churo cósmico, Cartografía de saberes), Adriana Carolina (casos de Economías culturales de la fiesta). El resto se asigna por tipo de pieza: equipo del Observatorio/DEDE (Gestión del Conocimiento) para documentos, Divulgación y Prensa para piezas gráficas. Es inferencia, no hay nombres confirmados.

### A. Equipo del Observatorio / DEDE: documentos y enlaces (prioridad alta)

**Mediciones**
- Enlace público del tablero CSECC (hoy "Tablero próximamente"). La matriz v2 solo dice "Tablero CSECC / recurso del equipo". La v1 traía la carpeta de CSV "04_Archivos CSV Cuenta Satélite... para tablero en Micrositio DEDE" y el correo ofrece Power BI. Tipo: enlace de tablero.
- Confirmar que `2026_10_23_Cuadernillo_Encuesta_Consumo_Cultural.pdf` abre sin sesión, o entregar el PDF. Tipo: PDF.
- Portada turquesa «Cuadernillo Encuesta de Consumo Cultural 2025». Tipo: imagen. No existe en el repositorio.

**Publicaciones**
- PDF de la guía de Fuentes de Financiación. La matriz da una carpeta (`05_Contenido_Fuentes_Financiacion`), y la hoja Instrucciones prohíbe enlazar carpetas. Tipo: PDF.
- PDF de la guía de Propiedad Intelectual: la página usa `2026_07_28_Herramientas_Creador.pdf` (URL de la v1, interna).
- PDF de Tierra de aguas. La matriz v2 solo dice `2026_07_14_Tierra_Aguas` (sin extensión ni URL; la v1 traía la carpeta `08_Contenido_Publicaciones/2026_07_14_Tierra_Aguas`).
- PDF de cada edición de FARO, 4 a 15 (12 PDF). La matriz exige un enlace propio por edición; solo trae la carpeta `01_Ediciones_Revista_Faro`.

**Investigaciones**
- Confirmar cuál es el PDF vigente de Economías culturales de la fiesta. La matriz v2 pide `2026_07_14_Cultura_Festiva.pdf` (sin URL). La página usa la URL de la v1, `Cultura festiva_online.pdf`, en otro sitio de SharePoint (`dir.emprendimiento`, carpeta `08_Contenido_Cultura_Festiva`).
- Enlace del Autodiagnóstico para Fiestas (tipo Excel). La matriz dice "enlace independiente" y no lo trae.
- Qué recibe cada ficha "Consulta más": Actualización de la ECC y Emprendimientos culturales no tienen texto, documento ni URL en ninguna hoja. Churo cósmico: artículo sin nombre de archivo (Luz Mary).
- **Territorios Bioculturales**: ver sección 4.

**Repositorio**
- Confirmar acceso público de los 10 PDF de Estímulos y que el título coincida con el PDF (la matriz lo pide literalmente). Tres de ellos (De 'jutes'…, KIRIGAI, bocadillo) están en el sitio `dir.emprendimiento`, con enlace de "copiar vínculo" (`d=…&csf=1&web=1&e=…`). Los otros siete están en `EQUIPOOBSERVATORIO/…/13_Repositorio_Micrositio/04_Estímulos_2022_2023/`.
- PDF de la Revista La Abundancia. La matriz trae `2026_07_14_Revista_Abundancia` sin extensión ni URL.
- Resultados de los estímulos: sin PDF (matriz: "Propuesto; sin PDF asignado").

**Inicio**
- Fuente y año de las cifras 1M+, 3.1 % y 700+ (DA-10). Si no llegan, deben retirarse antes de publicar.

### B. Divulgación y Prensa: piezas gráficas (prioridad alta/media)

Portadas pedidas por la matriz. Estado actual:

| Portada | Estado | Qué pedir |
|---|---|---|
| Economías de la fiesta ("Portada de la cartilla") | Existe: `investigaciones-economias-fiesta.webp`, 388×508 px, 13 KB | Confirmar que es la oficial |
| Tierra de aguas | Existe: `publicaciones-tierra-de-aguas.webp`, 286×267 px, 10 KB | Confirmar que es la oficial. Es pequeña y de proporción casi cuadrada |
| Guía Fuentes de Financiación | No existe | Entregar |
| Guía Propiedad Intelectual | No existe | Entregar |
| Cuadernillo ECC 2025 | No existe | Entregar (turquesa) |
| FARO 15 (carpeta `01_Ediciones_Revista_Faro`) | No existe | Entregar |
| FARO 11 a 14 | Existen, ~180×234 px, 7 a 14 KB | Confirmar que son las oficiales |
| FARO 4 a 10 (7 portadas) | No existen | Entregar con año de cada edición |

Años: faltan los de las ediciones 15 y 4 a 10. Los de 11 a 14 son 2023, 2024, 2025 y 2026 y están en la página.

Otras decisiones gráficas: diseño del banner "Información que inspira decisiones" (la matriz espera el Manual de identidad) y destino real de los dos botones del banner de Inicio.

### C. Divulgación y Prensa / oficina del portal: pie de página

URL de Glosario, Política de privacidad y protección de datos, y Términos y condiciones. Hoy apuntan a `#` en las cinco páginas (15 vínculos). Ya existen públicos en mincultura.gov.co: Políticas (`transparencia.aspx#politicas`) y Mapa del sitio.

### D. Decisiones del área (sin archivo)

- Destino definitivo de los botones "Consulta más" de Investigaciones (hoy `repositorio.html`, genérico).
- Botón "Ver todos los mapas" (la matriz no trae URL).
- Si se repone "Trabajo en red" (Red Nacional e Internacional).
- Si se reponen Artículos, Diagnósticos y Entrevistas en Repositorio (ver 4.3).
- Botones del banner de Investigaciones (la v2 solo trae "Economías de la Fiesta").
- Qué documentos van en "Resultados de los estímulos", o si se oculta la tarjeta.
- Si la nota "se habilitarán progresivamente" es visible (D9 del acta sugiere ocultarla).
- Buscador del banner.

## 3. Recursos inaccesibles y por qué

| Recurso | Dónde está | Por qué no se puede acceder |
|---|---|---|
| Cuadernillo ECC (PDF) | SharePoint EQUIPOOBSERVATORIO, `/:b:/r/` con `share=` | Requiere sesión. Consulta anónima: 301 a la biblioteca |
| Guía Fuentes de Financiación | SharePoint, carpeta `/:f:/r/` | Carpeta interna y requiere sesión. La matriz prohíbe enlazar carpetas |
| Guía Propiedad Intelectual (PDF) | SharePoint, `/:b:/r/` | Requiere sesión |
| Economías de la fiesta (PDF) | SharePoint `dir.emprendimiento`, `/:b:/r/` | Requiere sesión. Además el nombre no coincide con la v2 |
| 10 PDF de Estímulos | SharePoint (siete en EQUIPOOBSERVATORIO, tres en `dir.emprendimiento`) | Requiere sesión |
| Cuadernillo 5 de Territorios bioculturales | SharePoint `05_Cuadernillos_Bioculturales/05. Una casa grande, muy grande.pdf` | Requiere sesión. Además la página no lo usa |
| Carpetas de portadas FARO, banner de Publicaciones, carpeta de Tierra de aguas (v1) | SharePoint `/:f:/r/` | Carpetas. No se pueden leer ni descargar |
| Word `:w:/s/…` (v2 Mediciones fila 7) | SharePoint | Redirige a `Authenticate.aspx`. Es un documento interno, no un destino público |
| `Cultura_Festiva.pdf`, `Texto_SINIC_Cuenta_Satelite.docx`, `Revista_Abundancia`, `Tierra_Aguas`, cuadernillos 1 a 4, portadas ECC/guías/FARO 15 y 4 a 10 | Solo nombrados en la matriz | No están en el repositorio y la matriz no da URL. La carpeta `insumos/` solo trae los 5 mockups (PNG) |
| Behance (ABORDA) | Página antigua | HTTP 403 a consulta automática. Está retirado, sin uso |

Los PDF y SVG de `recursos\visualizaciones\` no se abrieron enteros: se usaron las imágenes rasterizadas ya existentes en `.temp/` para ver Inicio y Mediciones. No se pudo confirmar visualmente qué portada muestra cada pieza de Publicaciones e Investigaciones; ese dato sale de la matriz (columna "Imagen / recurso").

## 4. Casos específicos

### 4.1 Territorios Bioculturales (Investigaciones y Repositorio)

- Hoy: ficha en Investigaciones con gancho de la hoja Call to action y botón "Consulta más" que apunta a `repositorio.html`. En Repositorio no existe ninguna sección ni ancla de Territorios Bioculturales. La redirección lleva a la página general.
- La matriz v2 lo menciona en tres sitios: Investigaciones (ficha sin URL), Publicaciones (Libros, "Ver publicación", sin URL ni portada) y Repositorio ("Documentos PDF", con texto "cinco cuadernillos" y una sola URL).
- Esa única URL es la del quinto, `05. Una casa grande, muy grande.pdf`, y la matriz la rotula "Foros de los países megadiversos COP16", que es el título del conjunto de cuatro. Es un error de rótulo.
- Faltan los cuadernillos 1 a 4: desarrollo, paz, soberanía alimentaria y economías culturales (orden de la hoja Call to action). La matriz no da nombres de archivo. Por el patrón del quinto (`05_…`, carpeta `05_Cuadernillos_Bioculturales`) probablemente se llamen `01.` a `04.`, pero los títulos no se conocen y no se inventan.
- Inconsistencia de texto: la ficha dice "cuatro cuadernillos y una «casa grande»" y la matriz "cinco cuadernillos".
- Alcance mínimo para la redirección: (1) bloque con ancla en `repositorio.html` con los 5 cuadernillos; (2) apuntar la ficha a esa ancla; (3) entregar 4 PDF y confirmar acceso al quinto. Sin esos PDF el bloque quedaría vacío: se puede dejar la redirección con el quinto como único vínculo y el resto "próximamente", o esperar. Decisión del usuario.
- Publicaciones: el usuario dijo dejarlo en Investigaciones con redirección. Queda como punto a confirmar.

### 4.2 Revista La Abundancia

- Bloque reservado en Repositorio, sin URL ("Enlace al PDF próximamente"). La matriz pide `2026_07_14_Revista_Abundancia` (sin extensión ni URL).
- Existen dos fuentes públicas viejas: PDF en filesusr.com (HTTP 206, 19 MB, de `publicaciones-antiguo.html`) y `https://gaceta.co/micasa/revista-la-abundancia-1/` (HTTP 200, de `otras-publicaciones.html`). Hay que validar si son la versión vigente.

### 4.3 Documentos de la matriz v2 sin uso en la página (retirados)

La v2 entrega URL para 7 piezas que la página no usa. El correo del 7-dic pedía retirarlas; el usuario dijo después que Investigaciones apunta a Repositorio, donde se conserva esta información. **Confirmar si se reponen.** Son: carpeta Red Nacional (es una carpeta, no PDF), Caracterización Red Internacional, Declaración de Cali, Artículo Cultura Festiva (Ritzy Medina), Diagnóstico Economía Popular 2023 IPSOS, Entrevista DENAJI. La matriz rotula la Caracterización Red Internacional como "Caracterización Red Nacional" (error). Si se reponen, el área solo debe confirmar acceso público.

### 4.4 Mapas (StoryMaps)

Los 6 enlaces de la v2 están en la página y responden 200. Falta "Ver todos los mapas" (sin URL). `otras-publicaciones.html` tenía un 7.º (`…b1df02365ced4ee8a4124d81fa5b54e6`, HTTP 206) que la v2 no respalda.

### 4.5 FARO ediciones 4 a 15 y Tierra de aguas

Doce botones "Consultar edición" inactivos y el de Tierra de aguas inactivo. La edición 15 y la 4 a 10 no tienen portada ni año. Tierra de aguas tiene portada local pero no URL.

### 4.6 Estímulos (10 documentos) y los dos PDF "no asignados"

Los 10 tienen URL SharePoint en la v2 y en la página, coincidentes con la v2. Ninguno es público ni verificable. La tarjeta "Resultados de los estímulos" no tiene ningún PDF. El acta anotaba dos PDF sin URL (bocadillo y matachines de Guapi); ahora ambos tienen URL. No se pudo identificar con certeza a qué "dos PDF no asignados" se refiere el usuario. Si son otros, indicar cuáles.

## 5. Se puede cargar ya (con lo que existe)

Públicos ya verificados (HTTP 200/206) que sirven mientras llegan los oficiales, a validar con el área:

| Recurso | URL pública existente | Peso | Observación |
|---|---|---|---|
| Guía de financiación | `…/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/img/GUIA DE FINANCIACION_online.pdf` | 5,9 MB | Quizá no es la versión de 2026 |
| Herramientas para un creador (propiedad intelectual) | `…/assets/img/HERRAMIENTAS PARA UN CREADOR_online.pdf` | 6,3 MB | Idem. También sirve `…/Paginas/herramientas.aspx` (v2) |
| Autodiagnóstico para Fiestas (xlsx) | `…/Documents/2026_07_14_Instrumento_Autodiagnostico_Fiestas1.xlsx` | 222 KB | Nombre con fecha 2026_07_14, coincide con la numeración de la matriz |
| Cultura Festiva (PDF) | `…/Documents/Cultura Festiva Diagramación WEB_opt.pdf` | 176 MB | Demasiado pesado para enlazar al público |
| Revista La Abundancia | filesusr.com PDF / gaceta.co | 19 MB / página | Ver 4.2 |

Con lo que ya hay en el repositorio, sin esperar al área:
- Cierres "Continúa explorando el Observatorio" en Publicaciones, Investigaciones y Repositorio (enlaces internos).
- Bloque con ancla de Territorios Bioculturales en Repositorio, con el quinto cuadernillo y "próximamente" en los demás, si el usuario lo aprueba.
- Ya listos y sin cambios: 6 mapas, 24 anclas, menú y 39 enlaces entre páginas.
- Pie: Políticas y Mapa del sitio ya tienen URL pública.

### Dónde y cómo cargar cada tipo

| Tipo | Destino | Formato y peso |
|---|---|---|
| Portadas (ECC, guías, FARO 4 a 15, Tierra de aguas, Economías de la fiesta) | `sites/culturas/landings/observatorio/assets/img/`, nombres como `publicaciones-faro-15.webp`, `mediciones-portada-cuadernillo-ecc.webp` | WebP o JPG, ancho máx. 1600 px (en pantalla se ven a ~180 a 400 px; con 800 px alcanza), idealmente <300 KB |
| Imágenes de banner nuevas | Ídem | Ídem |
| PDF (cuadernillos, guías, FARO, Tierra de aguas, Estímulos, Abundancia) | Enlace a SharePoint con vínculo público ("Cualquier persona"), o URL en mincultura.gov.co. No incrustar en `assets/img/` | PDF aparte; para este repo, <1 MB si fuera oficial pequeño; los de revistas y libros pesan más y se alojan fuera |
| Tablero CSECC | Enlace público de Power BI | n/a |
| StoryMaps | Ya enlazados | n/a |
| Word (`.docx`) | No se publica. Se usa solo el texto | n/a |

Peso a vigilar en `assets/img/` (versionado en git): hay 3 fotos sin uso por las cinco páginas de 3,4 a 8,4 MB (`26_03_25__8M…jpg`, `26_04_15_JardinBotanico…jpg`, `27_03_25_Mujeres_Wayuu…jpg`), 7 imágenes sin ninguna referencia, y `.temp/` con 4 archivos (SVG de 9,8 y 17 MB, WebP de 3 y 3,5 MB). Exceden la guía de <300 KB por imagen y no pertenecen a lo publicado. Conviene decidir si se retiran o se optimizan antes de subir.

Nota de publicación: en el repo, `npm run build:cms` solo procesa `sites/<sitio>/cms/` (`scripts/build-cms.js`, salida `dist/cms/`). La landing vive en `sites/culturas/landings/observatorio/` y `vite.config.js` la incluye como entrada de `vite build` (salida `dist/`). Hay que confirmar con el usuario qué comando produce lo que se sube a `dist/culturas/`; no se ejecutó ningún build.

## 6. Matriz v2 frente a páginas

**La matriz trae, la página no usa:**
- URL Word `:w:` del banner inferior de Mediciones (documento interno; no es destino público).
- Carpeta de banner `01_Imagen_Banner_Observatorio` en la columna de destino del botón de Publicaciones (error de la matriz).
- Carpeta FARO `01_Ediciones_Revista_Faro` (portada edición 15).
- URL pública `herramientas.aspx` (decisión del usuario: se mantiene el PDF).
- 7 URL de Repositorio sin uso: Red Nacional (carpeta), Red Internacional (2), Declaración de Cali, Artículo, Diagnóstico, Entrevista (sección retirada).
- URL del 5.º cuadernillo de Territorios Bioculturales.
- Nombres sin URL: `2026_07_14_Cultura_Festiva.pdf`, `2026_08_12_Texto_SINIC_Cuenta_Satelite.docx`, `2026_07_14_Tierra_Aguas`, `2026_07_14_Revista_Abundancia`.

**La página tiene, la v2 no respalda:**
- URL del PDF de Propiedad Intelectual (`2026_07_28_Herramientas_Creador.pdf`): es de la v1; la v2 la cambió por `herramientas.aspx`. Es decisión del usuario.
- URL del PDF de Economías de la fiesta (`Cultura festiva_online.pdf`): es de la v1; la v2 pide otro nombre.
- Botón "Autodiagnóstico para Fiestas" y los botones "Consulta más" (la v2 lista las fichas sin destino).
- Botones del banner de Investigaciones, "Conoce los contenidos" y "Volver al inicio" (la v2 solo trae "Economías de la Fiesta").
- Cifras de Estímulos (10, 4, 2022–2023): son conteo de la propia matriz.
- Las 12 ediciones FARO (4 a 15) y su orden: decisión del usuario; la v2 solo respalda la 15 con la carpeta.

## 7. Prioridades

1. Acceso público (o PDF) del Cuadernillo ECC, las dos guías, Economías de la fiesta y los 10 de Estímulos. Mientras no se confirme, ningún botón debe publicarse (regla de la hoja Instrucciones).
2. URL del tablero CSECC.
3. Territorios Bioculturales: cuadernillos 1 a 4 y decisión del alcance.
4. FARO: PDF de las 12 ediciones, portadas de la 15 y 4 a 10, años.
5. Tierra de aguas: PDF y portada oficial. Portadas de guías y de la ECC.
6. Cifras de Inicio con fuente o retiro.
7. Decisiones: botones "Consulta más", Trabajo en red, Investigaciones del Repositorio, tarjeta Resultados, nota editorial.
8. Pie (3 URL), cierres, buscador (bajo).
