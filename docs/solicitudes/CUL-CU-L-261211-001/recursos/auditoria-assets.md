# Auditoría de assets de la landing del Observatorio (2026-12-18)

Solicitud CUL-CU-L-261211-001. Carpeta: `sites/culturas/landings/observatorio/assets/img/`. Páginas auditadas: inicio, mediciones, publicaciones, investigaciones y repositorio (.html).

Método: tamaños mostrados medidos con Playwright (Edge) a 320, 390, 768, 1024, 1280 y 1920 px de ancho; se reporta el mayor ancho mostrado en escritorio (1920 px) y en móvil (390 px). Una fila con "0 px" significa que esa variante no se usa en ese ancho (los fondos `-escritorio` y `-movil` se alternan). Norma: WebP o JPG, minúsculas y guiones, menos de 300 KB, ancho real igual o mayor a 2x el mostrado hasta 1600 px. Los PNG de íconos y logos se aceptan (la norma permite PNG para íconos y transparencias).

No hay metaetiquetas og/twitter de imagen en las 5 páginas. Todas las imágenes `<img>` tienen `alt`, `width` y `height` (los íconos decorativos con `alt=""`); los fondos CSS son los heroes.

## Tabla de las imágenes usadas por las 5 páginas

| Archivo | Real (px) | Peso | Mostrado escritorio | Mostrado móvil | Formato | Nombre ok | <300 KB | Páginas | Estiramiento | Resolución | Observación |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `inicio-banner-decisiones.webp` | 1600x645 | 109 KB | 1882 px | 679 px | WebP/JPG | sí | sí | inicio | se estira 1.18x a 1920 | ok | Se estira 1,18x a 1920 px. Aceptable por el mismo motivo. Se corrigió height 646 a 645 en la página. |
| `inicio-hero.webp` | 1600x1068 | 198 KB | 1920 px | 390 px | WebP/JPG | sí | sí | inicio | se estira 1.20x a 1920 | ok | Se estira 1,2x a 1920 px (1600 px es el máximo de la norma). Aceptable por ser fondo fotográfico; fuente mayor opcional. |
| `inicio-icono-investigaciones.png` | 200x201 | 9 KB | 112 px | 48 px | PNG (ícono/logo) | sí | sí | inicio | reduce | 1x (ícono/logo PNG; ok al ser vectorial-like) | Se corrigió height 200 a 201 en la página. |
| `inicio-icono-medicion.png` | 200x200 | 6 KB | 112 px | 48 px | PNG (ícono/logo) | sí | sí | inicio | reduce | 1x (ícono/logo PNG; ok al ser vectorial-like) |  |
| `inicio-icono-publicaciones.png` | 200x198 | 3 KB | 112 px | 48 px | PNG (ícono/logo) | sí | sí | inicio | reduce | 1x (ícono/logo PNG; ok al ser vectorial-like) |  |
| `inicio-icono-repositorio.png` | 200x200 | 4 KB | 112 px | 48 px | PNG (ícono/logo) | sí | sí | inicio | reduce | 1x (ícono/logo PNG; ok al ser vectorial-like) |  |
| `inicio-logo-colombia.png` | 71x70 | 11 KB | 90 px | 64 px | PNG (ícono/logo) | sí | sí | inicio, investigaciones, mediciones, publicaciones, repositorio | se estira 1.27x a 1920 | baja resolución | Baja resolución: requiere fuente mejor. 71x70 px se muestra a ~90 px en escritorio (1,27x). Origen: logo Marca País del pie; misma copia en logo-colombia-pie.png (71x70). Pedir al área el logo en SVG o PNG de al menos 180 px. |
| `inicio-logo-culturas.png` | 260x167 | 16 KB | 86 px | 64 px | PNG (ícono/logo) | sí | sí | inicio, investigaciones, mediciones, publicaciones, repositorio | reduce | ok |  |
| `investigaciones-economias-fiesta.webp` | 388x508 | 12 KB | 388 px | 144 px | WebP/JPG | sí | sí | investigaciones | 1x | baja resolución | Baja resolución: requiere fuente mejor. Sale de la visualización aprobada (Visualización escritorio_5.svg y los dos PDF), que la traen a 388x508. Candidata en .tmp-recursos (por confirmar). |
| `investigaciones-hero-escritorio.webp` | 1600x901 | 109 KB | 1920 px | 0 px | WebP/JPG | sí | sí | investigaciones | se estira 1.20x a 1920 | ok | Se estira 1,2x a 1920 px (tope de la norma 1600). |
| `investigaciones-hero-movil.webp` | 1080x876 | 95 KB | 0 px | 390 px | WebP/JPG | sí | sí | investigaciones | reduce | ok |  |
| `investigaciones-icono-conocimiento.png` | 136x136 | 7 KB | 58 px | 30 px | PNG (ícono/logo) | sí | sí | investigaciones | reduce | ok |  |
| `mediciones-hero-escritorio.webp` | 1600x900 | 214 KB | 1920 px | 0 px | WebP/JPG | sí | sí | mediciones | se estira 1.20x a 1920 | ok | Se estira 1,2x a 1920 px (tope de la norma 1600). |
| `mediciones-hero-movil.webp` | 1080x878 | 87 KB | 0 px | 390 px | WebP/JPG | sí | sí | mediciones | reduce | ok |  |
| `mediciones-icono-medicion.png` | 144x144 | 2 KB | 58 px | 30 px | PNG (ícono/logo) | sí | sí | mediciones | reduce | ok |  |
| `mediciones-portada-cuadernillo-ecc.webp` | 800x1163 | 61 KB | 260 px | 260 px | WebP/JPG | sí | sí | mediciones | reduce | ok |  |
| `publicaciones-faro-04.webp` | 800x1131 | 73 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-05.webp` | 800x1035 | 79 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-06.webp` | 800x1035 | 75 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-07.webp` | 800x1035 | 43 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-08.webp` | 715x932 | 38 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-09.webp` | 715x932 | 37 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-10.webp` | 800x1035 | 55 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-11.webp` | 800x1035 | 114 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-12.webp` | 800x1025 | 60 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-13.webp` | 800x1035 | 116 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-14.webp` | 800x1035 | 118 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-faro-15.webp` | 800x1035 | 89 KB | 180 px | 76 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-hero-escritorio.webp` | 1920x1080 | 251 KB | 1920 px | 0 px | WebP/JPG | sí | sí | publicaciones | 1x | ok |  |
| `publicaciones-hero-movil.webp` | 1080x720 | 123 KB | 0 px | 390 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-herramientas.webp` | 1390x1042 | 76 KB | 1390 px | 282 px | WebP/JPG | sí | sí | publicaciones | 1x | baja resolución | Baja resolución: 1390 px se muestran a 1390 px (1x); lo ideal serían 1600 px. Origen no documentado en el repositorio (viene de la visualización de Publicaciones). Pedir fuente mejor. |
| `publicaciones-icono-publicaciones.png` | 124x106 | 3 KB | 58 px | 30 px | PNG (ícono/logo) | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-portada-guia-financiacion.webp` | 800x1257 | 107 KB | 220 px | 110 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-portada-guia-propiedad-intelectual.webp` | 800x1257 | 55 KB | 220 px | 110 px | WebP/JPG | sí | sí | publicaciones | reduce | ok |  |
| `publicaciones-portada-tierra-aguas.webp` | 800x561 | 61 KB | 420 px | 342 px | WebP/JPG | sí | sí | publicaciones | reduce | baja resolución | Margen justo: 800 px para 420 px mostrados (1,9x). Se acepta; no se pixela. Generada de la primera página del PDF. |
| `repositorio-hero-escritorio.webp` | 1600x900 | 37 KB | 1920 px | 0 px | WebP/JPG | sí | sí | repositorio | se estira 1.20x a 1920 | ok | Se estira 1,2x a 1920 px (tope de la norma 1600). |
| `repositorio-hero-movil.webp` | 1080x880 | 26 KB | 0 px | 390 px | WebP/JPG | sí | sí | repositorio | reduce | ok |  |
| `repositorio-icono-aviso.png` | 245x224 | 6 KB | 84 px | 34 px | PNG (ícono/logo) | sí | sí | repositorio | reduce | ok |  |
| `repositorio-icono-informes.png` | 117x117 | 3 KB | 58 px | 30 px | PNG (ícono/logo) | sí | sí | repositorio | reduce | ok |  |
| `repositorio-icono-participacion.png` | 449x448 | 13 KB | 150 px | 64 px | PNG (ícono/logo) | sí | sí | repositorio | reduce | ok |  |
| `repositorio-icono-practicas.png` | 402x409 | 8 KB | 150 px | 64 px | PNG (ícono/logo) | sí | sí | repositorio | reduce | ok |  |
| `repositorio-icono-relatos.png` | 448x448 | 11 KB | 150 px | 64 px | PNG (ícono/logo) | sí | sí | repositorio | reduce | ok |  |
| `repositorio-icono-resultados.png` | 448x448 | 8 KB | 150 px | 64 px | PNG (ícono/logo) | sí | sí | repositorio | reduce | ok |  |

Resultado: 47 imágenes usadas; todas cumplen nombre y peso; ninguna necesitó renombrarse ni reoptimizarse. Se corrigieron dos atributos `height` en `inicio.html`. Baja resolución (requieren fuente mejor): `investigaciones-economias-fiesta.webp`, `inicio-logo-colombia.png`, `publicaciones-herramientas.webp`.

## Imágenes de assets/img/ sin ninguna referencia en el repositorio (no se borraron)

| Archivo | Peso | Observación |
|---|---|---|
| `26_03_25__8M_Dia_Mujer_Wayuu_FLauretteArdila_1.jpg` | 3,5 MB | Foto original sin optimizar; nombre fuera de norma |
| `26_04_15_JardinBotanico_FLauretteArdila_19.jpg` | 8,0 MB | Foto original sin optimizar; nombre fuera de norma |
| `27_03_25_Mujeres_Wayuu_Tejedoras__Foto_Laurette_Ardila_48.jpg` | 3,3 MB | Foto original sin optimizar; nombre fuera de norma |
| `hero-inicio-mascara-ceremonial.jpg` | 248 KB | Sin uso |
| `hero-observatorio-sabedora-costera.jpg` | 121 KB | Sin uso |
| `hero-otras-publicaciones-hilos-tejido.jpg` | 229 KB | Sin uso |
| `isotipo-ministerio-culturas.png` | 5 KB | Sin uso |
| `logo-observatorio-economias-culturales-oficial.jpg` | 39 KB | Sin uso |

También hay `assets/img.7z` (21,7 MB) en `assets/`, fuera de `img/`; no se tocó.

## Pesadas (más de 300 KB) usadas solo por páginas antiguas (no se borraron)

| Archivo | Peso | Usada por |
|---|---|---|
| `hero-inicio-mascara-bandera.png` | 1,2 MB | `index.html` |
| `hero-inicio-mascara-observatorio.jpg` | 564 KB | `investigaciones-antiguo.html`, `mediciones-antiguo.html`, `repositorio-antiguo.html` |
| `hero-inicio-mujer-observatorio.jpg` | 734 KB | `index-nuevo-antiguo.html`, `observatorio-antiguo.html` |
| `mediciones-hero-bailarinas.webp` | 461 KB | `mediciones-v3-antiguo.html` |

## Otros hallazgos de la revisión (fuera del alcance, sin cambios)

- Desbordamiento horizontal: `publicaciones.html` sobrepasa 1 px el ancho en todos los anchos probados, y `repositorio.html` sobrepasa 8 px a 320 px.
- Botón rosado "Autodiagnóstico para Fiestas" (deshabilitado, con opacidad .7): su contraste queda bajo. El lint no lo marca por ser un control deshabilitado.

## Ficha "Economías culturales de la fiesta"

Portada candidata (sin usar en la página): `.tmp-recursos/CUL-CU-L-261211-001/investigaciones-economias-fiesta-candidata.webp`, 800x566 px, 71 KB, primera página del PDF público "Cultura Festiva Diagramación WEB_opt.pdf" (93 páginas, 176 MB). Es una portada horizontal turquesa con foto, distinta de la portada amarilla vertical de la visualización. En el PDF no existe la versión amarilla con la bailarina.
