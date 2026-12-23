# Guía de publicación: landing del Observatorio (CUL-CU-L-261211-001)

Fecha: 2026-12-18. Verificada con el repositorio en e:\gestor.

## Hallazgo principal

No hay un comando de compilación que genere lo que se sube. Las cinco páginas son HTML autocontenidas (estilos en la propia página, enlaces entre páginas y de imágenes relativos), por lo que **se suben los archivos de la carpeta de origen tal como están**.

- `npm run build:cms` solo procesa `sites/<sitio>/cms/` (salida `dist/cms/`). No toca la landing.
- `npm run build` (vite) se probó con `--outDir .tmp-build` (carpeta temporal ya borrada). `discoverPages()` solo toma `landings/<carpeta>/index.html`, así que de la landing del Observatorio solo copia el `index.html` antiguo. No genera inicio, mediciones, publicaciones, investigaciones ni repositorio, y no copia `assets/img/`. No sirve para publicar.
- `npm run build:aspx` aparece en el README, pero no existe en `package.json` ni en `scripts/`. No hay generador de `.aspx`.
- `HOME_ROUTE` de `vite.config.js` apunta a `/sites/culturas/landings/observatorio/inicio.html`. Es correcto, pero solo afecta al servidor local (`npm run dev`), no a lo que se sube.

## Pasos

1. Origen: `sites/culturas/landings/observatorio/`. No se ejecuta ningún build.
2. Subir las 5 páginas (202 KB en total) a la carpeta de destino del Observatorio en el portal:
   `inicio.html`, `mediciones.html`, `publicaciones.html`, `investigaciones.html`, `repositorio.html`.
3. Subir, en una subcarpeta `assets/img/` junto a las páginas, solo las 41 imágenes que las páginas usan (2,6 MB en total, ver lista abajo). Ruta de destino sugerida: `<carpeta del Observatorio>/assets/img/<archivo>`. Las páginas llaman a `assets/img/<archivo>`, por lo que esa estructura relativa debe respetarse.
4. Los PDF no salen de aquí: ya están cargados según `recursos-a-cargar.md` (rutas `.../assets/observatorio-0X-.../`).
5. Verificar en el portal: abrir `inicio.html`, recorrer los enlaces entre las 5 páginas y el ancla `repositorio.html#territorios-bioculturales`, y confirmar que cargan las imágenes.

## Qué no subir

- Todos los `*-antiguo.html`, `index.html`, `index-nuevo-antiguo.html`, `herramientas.html`, `otras-publicaciones.html` (propuestas viejas).
- `partials/`, `insumos/`, `.temp/`, `assets/img.7z`, los `.md`, `.txt` y `.docx` de la carpeta.
- De `assets/img/`, las imágenes no usadas por las 5 páginas (heroes y fotos anteriores de 3 a 8 MB, logos duplicados). Un envío de toda la carpeta `assets/img/` pesaría unos 30 MB.

El repositorio no filtra esto solo: al no haber build, hay que subir la lista exacta.

## Problemas y decisiones pendientes

- **Extensión `.aspx`:** el flujo documentado (README) habla de `.aspx`, pero no existe el script. Si SharePoint exige `.aspx`, hay que definir el método (renombrar el archivo o pegar el HTML en una página del sitio) o pedir que se cree el generador. Es una decisión del usuario.
- **Pie de página y favicon:** usan rutas del portal (`/_catalogs/...`, `/Paginas/...aspx`). Funcionan al estar publicadas en mincultura.gov.co, no en el entorno local.
- **Fuentes y estilos externos:** se cargan de CDN (Bootstrap, Google Fonts), igual que el resto de landings.
- `dist/` está en `.gitignore`. No se versionó ninguna salida de compilación.

## Imágenes a subir (41)

inicio-banner-decisiones.webp, inicio-hero.webp, inicio-icono-investigaciones.png, inicio-icono-medicion.png, inicio-icono-publicaciones.png, inicio-icono-repositorio.png, inicio-logo-culturas.png,
investigaciones-economias-fiesta.webp, investigaciones-hero-escritorio.webp, investigaciones-hero-movil.webp, investigaciones-icono-conocimiento.png,
mediciones-hero-escritorio.webp, mediciones-hero-movil.webp, mediciones-icono-medicion.png, mediciones-portada-cuadernillo-ecc.webp,
publicaciones-faro-04.webp a publicaciones-faro-15.webp (12 archivos), publicaciones-hero-escritorio.webp, publicaciones-hero-movil.webp, publicaciones-herramientas.webp, publicaciones-icono-publicaciones.png, publicaciones-portada-guia-financiacion.webp, publicaciones-portada-guia-propiedad-intelectual.webp, publicaciones-portada-tierra-aguas.webp,
repositorio-hero-escritorio.webp, repositorio-hero-movil.webp, repositorio-icono-informes.png, repositorio-icono-participacion.png, repositorio-icono-practicas.png, repositorio-icono-relatos.png, repositorio-icono-resultados.png.

## Corrección tras la primera publicación (2026-12-18)

El usuario publicó `https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/Paginas/inicio.aspx` y se vieron dos fallas, verificadas contra el servidor:

1. **Tildes rotas ("informaciÃ³n").** El servidor responde con `charset=utf-8` y el HTML declara `<meta charset="utf-8">`, pero el archivo guardado ya estaba doble codificado (78 caracteres con mojibake, igual al número de caracteres no ASCII del origen). La causa fue la codificación al subir o guardar el archivo.
2. **Imágenes rotas.** Las páginas viven en `/Paginas/` y las imágenes del origen estaban con ruta relativa (`assets/img/…`), que resuelve a `/Paginas/assets/img/…`. Además, las imágenes aún no se habían subido: `…/assets/img/inicio-hero.webp` responde 404.

**Solución:** `preparar-publicacion.py` (en esta carpeta) genera las 5 páginas como `.aspx` en `.tmp-recursos/CUL-CU-L-261211-001/publicar/` sin tocar los `.html` de origen:
- Todos los caracteres no ASCII salen como entidades (`&#243;`), en CSS como escapes y en JS como `\uXXXX`. El archivo queda 100 % ASCII y no puede romperse por codificación.
- Las imágenes llevan la ruta absoluta del sitio: `/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/img/<archivo>`.
- Los enlaces entre las 5 páginas pasan de `.html` a `.aspx`.
- Verificado: el contenido visible es idéntico al origen, todas las imágenes referenciadas están en el zip 07 y todos los enlaces `.aspx` apuntan a páginas que existen.

**Pasos para publicar (en este orden):**
1. Subir las imágenes del zip `observatorio-07-landing-imagenes.zip` a `…/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/img/` (los 41 archivos, sin cambiar el nombre).
2. Subir el contenido de `observatorio-09-paginas-aspx.zip` a `…/Paginas/`, reemplazando los `.aspx` ya publicados. Subir como archivo, sin abrir ni pegar el contenido en un editor.
3. Abrir `Paginas/inicio.aspx` y comprobar tildes, imágenes y enlaces entre las 5 páginas.

### Ajuste de rutas de imágenes (2026-12-18, segunda corrección)

El usuario subió el zip de imágenes con la convención de los PDF: la carpeta lleva el nombre del zip y conserva la ruta interna. Las 41 imágenes quedaron en `…/assets/observatorio-07-landing-imagenes/assets/img/<archivo>`, verificadas con HTTP 200 y con el mismo tamaño que el original (41 de 41). `preparar-publicacion.py` genera ahora las páginas con esa ruta (constante `RUTA_IMG`) y se volvió a generar `observatorio-09-paginas-aspx.zip`. Las 5 páginas usan en total 41 imágenes únicas y todas responden 200. Paso pendiente del usuario: subir las 5 `.aspx` a `Paginas`, reemplazando las existentes. Cuando cambie una página de origen se repite: `python docs/solicitudes/CUL-CU-L-261211-001/preparar-publicacion.py` y se comprime `.tmp-recursos/CUL-CU-L-261211-001/publicar/*.aspx`.

### Estado en producción (verificado el 2026-12-18)

Las 5 páginas están publicadas en `…/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/Paginas/` (`inicio`, `mediciones`, `publicaciones`, `investigaciones`, `repositorio`, `.aspx`). Verificación por HTTP: las 5 responden 200 con `charset=utf-8`, sin caracteres rotos; 45 imágenes y 29 PDF referenciados responden 200; los 25 enlaces entre páginas resuelven. En producción las imágenes quedaron en `/assets/img/` (no en la carpeta del zip), por lo que `RUTA_IMG` de `preparar-publicacion.py` se ajustó a `/assets/img/` para que una regeneración coincida con lo publicado.

### Menú roto al abrir desde la raíz del sitio (2026-12-18)

**Síntoma.** Al abrir `https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes` (sin `/Paginas/` ni nombre de archivo), SharePoint muestra el contenido de `inicio.aspx` como página predeterminada pero **la dirección del navegador no cambia**. Los enlaces relativos del menú (`inicio.aspx`, `mediciones.aspx`, …) se resuelven contra esa dirección, que no termina en `/`, y apuntan a `https://www.mincultura.gov.co/inicio.aspx`, que no existe.

**Causa.** Los enlaces entre páginas eran relativos al archivo (`href="mediciones.aspx"`). Un enlace relativo depende de la dirección con que se abrió la página, no de dónde está el archivo.

**Corrección.** `preparar-publicacion.py` genera ahora los enlaces entre las cinco páginas con la ruta absoluta del sitio: `/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/Paginas/<página>.aspx` (y con ancla cuando la lleva). Funcionan igual desde la raíz, desde `/Paginas/` o desde `/Paginas/inicio.aspx`. Las imágenes ya usaban ruta absoluta, y los enlaces internos de la misma página (`#ancla`) no cambian. Verificado: 40 enlaces entre páginas en las 5 `.aspx`, todos con ruta absoluta, y ningún `href` relativo.

**Pendiente del usuario.** Volver a subir las 5 `.aspx` de `observatorio-09-paginas-aspx.zip` a la biblioteca `Paginas`, reemplazando las actuales.

**Nota.** Cloudflare (la capa del portal) reescribe los correos `mailto:` del pie en la respuesta del servidor (`/cdn-cgi/l/email-protection…`); es un comportamiento del portal, funciona con su propio script y no es un error del desarrollo.

### Ajuste 1: fotografías de los banners (2026-12-19)

Paquetes en `.tmp-recursos/ajuste-fotos/definitivos/` (mientras no se publiquen; luego se limpian):

1. Subir los 11 archivos de `1-subir-a-assets-img/` (o `observatorio-10-fotos-banners.zip`) a `…/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/img/`, con el mismo nombre. Reemplazan los banners anteriores de Mediciones, Publicaciones, Investigaciones y Repositorio y agregan los de Inicio (escritorio y celular) y el icono blanco de Publicaciones.
2. Subir las 5 `.aspx` de `2-subir-a-Paginas/` (o `observatorio-11-paginas-aspx.zip`) a la biblioteca `Paginas`, reemplazando las actuales. Subirlas como archivo, sin pegarlas en un editor.
3. Verificar: tildes, imágenes (Inicio sin foto oscura, rostros completos en celular) y enlaces del menú.

Caché: los banners de Publicaciones llevan `?v=2` en las `.aspx` (lo genera `preparar-publicacion.py`, constante `VERSIONES`). Los de Mediciones, Investigaciones y Repositorio conservan su nombre; si el navegador muestra la foto anterior, agregar una versión en `VERSIONES` y regenerar las páginas.