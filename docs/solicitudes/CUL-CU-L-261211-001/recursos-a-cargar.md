# Recursos a cargar al servidor (CUL-CU-L-261211-001)

Control de los recursos confirmados. El usuario los sube al final y entrega las URL definitivas. No se publica ningún botón con la URL pendiente. Los nombres siguen la normalización de `recursos-de-solicitud` (minúsculas, guiones medios, sin espacios ni caracteres especiales).

Estados: `confirmado` (fuente aprobada, copia lista en `.tmp-recursos/CUL-CU-L-261211-001/`), `cargado` (subido, con URL) y `verificado` (la URL abre sin sesión).

| # | Nombre normalizado (el que se sube) | Nombre original | Pieza que lo usa | Origen | Peso (antes → después) | Acción | Estado | URL definitiva |
|---|---|---|---|---|---|---|---|---|
| 1 | `2026-10-23-cuadernillo-encuesta-consumo-cultural.pdf` | `2026_10_23_Cuadernillo_Encuesta_Consumo_Cultural.pdf` | Mediciones, cuadernillo ECC: botón de descarga | Archivo del usuario (`D:\`), confirmado el 2026-12-17 | 11,3 MB → 11,3 MB | Solo renombrado. No se comprime: las 18 imágenes ya vienen comprimidas y no se degrada un documento oficial | confirmado | pendiente |
| 2 | `mediciones-portada-cuadernillo-ecc.webp` | n/a (generada de la primera página del PDF 1) | Mediciones, cuadernillo ECC: portada | PDF 1 | 800×1163 px, 61 KB | Rasterizada a 150 dpi, redimensionada a 800 px y convertida a WebP | en `assets/img/` (viaja con la landing) | no aplica |
| 3 | `2026-07-28-guia-financiacion.pdf` | `2026_07_28_Guia_Financiacion.pdf` | Publicaciones, franja "Recursos para fortalecer la gestión cultural": botón de la guía de financiación | Archivo del usuario (`D:\OneDrive_1_18-12-2026(1)\`), confirmado el 2026-12-18. Se descartó `2026_07_28_Guia_Financiacion_Digital.pdf` porque sus créditos (página 3) traen otras autoridades; el usuario indicó que la ministra vigente es Paola Holguín, como figura en la versión elegida | 5,8 MB (54 páginas) → 5,8 MB | Solo renombrado | confirmado | pendiente |
| 4 | `publicaciones-portada-guia-financiacion.webp` | n/a (generada de la primera página del PDF 3) | Publicaciones, tarjeta de la guía de financiación: portada | PDF 3 | 800×1257 px, 106 KB | Rasterizada a 150 dpi, redimensionada a 800 px y convertida a WebP | en `assets/img/` | no aplica |
| 5 | `2026-07-28-herramientas-creador.pdf` | `HERRAMIENTAS PARA UN CREADOR_online.pdf` (la matriz lo nombra `2026_07_28_Herramientas_Creador.pdf`; la fecha del nombre normalizado sale de la matriz) | Publicaciones, franja "Recursos para fortalecer la gestión cultural": botón de la guía de Propiedad Intelectual | URL pública que dio el usuario (2026-12-18): `https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/img/HERRAMIENTAS%20PARA%20UN%20CREADOR_online.pdf`. Título del documento: "Caja de herramientas para un creador" | 6,1 MB (74 páginas) → 6,1 MB | Descargado y renombrado | confirmado, con una duda de vigencia (ver observaciones). Decisión del usuario (2026-12-18): se vuelve a subir con el nombre normalizado, no se enlaza la URL del portal anterior | pendiente |
| 6 | `publicaciones-portada-guia-propiedad-intelectual.webp` | n/a (generada de la primera página del PDF 5) | Publicaciones, tarjeta de Propiedad Intelectual: portada | PDF 5 | 800×1257 px, 55 KB | Rasterizada a 150 dpi, redimensionada a 800 px y convertida a WebP | en `assets/img/` | no aplica |
| 7 | `2026-07-03-tierra-aguas.pdf` | `2026_07_03_Tierra_Aguas.pdf` (la matriz lo nombra `2026_07_14_Tierra_Aguas`) | Publicaciones, tarjeta de Tierra de aguas: botón de la publicación | Archivo del usuario (`D:\`), confirmado el 2026-12-18. Título en la portada: "Tierra de aguas, bioculturalidades en La Mojana" | **84 MB** (260 páginas, horizontal 666×468 pt) | Solo renombrado. Es el original; no se sube (ver fila 7b) | confirmado como original, no se sube | no aplica |
| 8 | `publicaciones-portada-tierra-aguas.webp` | n/a (generada de la primera página del PDF 7) | Publicaciones, tarjeta de Tierra de aguas: portada | PDF 7 | 800×561 px (horizontal), 61 KB | Rasterizada a 150 dpi, redimensionada a 800 px y convertida a WebP. Reemplaza la portada pequeña que había (286×267 px) | en `assets/img/` (portada horizontal; CSS con aspect-ratio y object-fit) | no aplica |
| 7b | `2026-07-03-tierra-aguas-web.pdf` | derivada de `2026_07_03_Tierra_Aguas.pdf` (sin cambios en el original de `D:\`) | Publicaciones, tarjeta de Tierra de aguas: botón de la publicación (esta es la versión que se sube) | Decisión del usuario (2026-12-18): se usa la versión optimizada, siempre que no afecte la versión original. El `2026_07_03_Tierra_Aguas-1.pdf` y el `.zip` de `D:\` son copias idénticas del original (misma huella SHA-256) | 84 MB → 35,2 MB (260 páginas) | Imágenes reducidas a 130 ppp con calidad 72. Se verificó que el texto de las 260 páginas es idéntico al original y que se conservan los 3 marcadores y los 2 enlaces. Comparación visual de la página 83 sin diferencias apreciables a 96 ppp | confirmado (revisión visual completa por el usuario recomendada antes de subir) | pendiente |

Revisión de accesibilidad:

| # | Recurso | Idioma | Título en metadatos | Texto seleccionable | Etiquetado | Marcadores | Alternativo / contraste | Estado |
|---|---|---|---|---|---|---|---|---|
| 1 | PDF cuadernillo | es-ES (sí) | No (vacío) | Sí (24 de 25 páginas) | No tiene etiquetas | No (25 páginas) | n/a | pendiente del área: versión etiquetada y con marcadores. Título en metadatos: por consultar |
| 2 | Portada WebP | n/a | n/a | n/a | n/a | n/a | Alt "…2026, en tonos turquesa" en la página. El texto de la portada está en la imagen, pero el título del bloque lo repite como texto | cumple |
| 3 | PDF guía de financiación | es-ES (sí) | No (vacío) | Sí (52 de 54 páginas) | No tiene etiquetas | Sí (38) | n/a | pendiente del área: versión etiquetada. Título en metadatos: por consultar |
| 4 | Portada WebP de la guía | n/a | n/a | n/a | n/a | n/a | Alt redactado en la página; el título de la tarjeta también va como texto | cumple |
| 5 | PDF guía de propiedad intelectual | es-ES (sí) | No (vacío) | Sí (69 de 74 páginas) | No tiene etiquetas | Sí (36) | n/a | pendiente del área: versión etiquetada. Título en metadatos: por consultar |
| 6 | Portada WebP de la guía | n/a | n/a | n/a | n/a | n/a | Alt redactado en la página; el título de la tarjeta también va como texto | cumple |
| 7 | PDF Tierra de aguas | No definido (falta) | No (vacío) | Parcial: 198 de 260 páginas con texto. El texto de la portada sale letra por letra por el lettering decorativo | No tiene etiquetas | Solo 3, con 260 páginas | n/a | pendiente del área: versión etiquetada, con idioma, título y marcadores por capítulo |
| 8 | Portada WebP de Tierra de aguas | n/a | n/a | n/a | n/a | n/a | Alt redactado en la página; el título también va como texto en la tarjeta | cumple |

Observaciones:
- Nombre de la tarjeta de la guía de financiación: se usa el de la matriz, "Fuentes de Financiación" (decisión del usuario, 2026-12-18). Novedad a confirmar con el área: el correo de Diana lo llama "Cuadernillo de financiación" y el documento se titula "¡Sí hay recursos 2.0! Guía de financiación para agentes de la economía cultural".
- El texto del botón de descarga debe indicar formato y peso (por ejemplo "Descargar el cuadernillo (PDF, 11 MB)").
- La portada del PDF dice 2026 y la matriz dice 2025. Confirmar con el área.
- El PDF supera el criterio ideal de 10 MB. Se deja a consulta del usuario.
- Guía de Propiedad Intelectual (PDF 5): sus créditos (página 3) traen como ministra a Yannai Kadamani Fonrodona, mientras la guía de financiación elegida trae a Paola Holguín. El usuario dijo que la ministra vigente es Paola Holguín. Confirmar con el área si este PDF, ya publicado en el portal anterior, es la versión vigente o hay otra.
- Tierra de aguas (PDF 7): el nombre del archivo trae fecha 2026-07-03 y la matriz dice 2026-07-14. Se conserva la del archivo entregado. La portada del PDF es horizontal; la tarjeta construida en Publicaciones puede esperar una portada vertical.

## FARO, ediciones 4 a 15 (fuente: `D:\01_Ediciones_Revista_Faro\01_Ediciones_Revista_Faro\`, confirmada por el usuario el 2026-12-18)

Los 12 PDF se copiaron a `.tmp-recursos/CUL-CU-L-261211-001/faro/` con el nombre normalizado `2026-02-23-revista-faro-NN.pdf` (la fecha es la que traen los archivos originales, `2026_02_23_Revista_FARO_N.pdf`; el número se rellena a dos dígitos para ordenar). Las portadas se generaron de la primera página como `publicaciones-faro-NN.webp` (ancho máximo 800 px). Estado de todos: `confirmado`, URL definitiva pendiente. Pieza que los usa: Publicaciones, sección de la Revista FARO (botón "Consultar edición" de cada edición).

| Ed. | PDF normalizado | Páginas | Peso | Portada WebP | Año que muestra el documento (evidencia) | Idioma / etiquetas / marcadores / título en metadatos |
|---|---|---|---|---|---|---|
| 4 | `2026-02-23-revista-faro-04.pdf` | 15 | 1,4 MB | 73 KB | "Abril de 2014" en la portada. Es un boletín de texto, sin portada gráfica (sector musical) | sin idioma / no / 0 / "Boletín No4_Música" |
| 5 | `2026-02-23-revista-faro-05.pdf` | 10 | 3,6 MB | 78 KB | "Diciembre 2014" (boletín, "Edición No. 5 • Espectáculo en vivo") | sin idioma / no / 0 / vacío |
| 6 | `2026-02-23-revista-faro-06.pdf` | 19 | 0,8 MB | 74 KB | "Mayo de 2015" (boletín, "Edición No. 6 • Derecho de autor") | sin idioma / no / 0 / vacío |
| 7 | `2026-02-23-revista-faro-07.pdf` | 30 | **51,5 MB** | 43 KB | Crowdfunding; no se lee el año en la portada | sin idioma / no / 0 / "BOLETÍN FARO final_2" |
| 8 | `2026-02-23-revista-faro-08.pdf` | 68 | 2,1 MB | 38 KB | 2018 | sin idioma / no / 0 / vacío |
| 9 | `2026-02-23-revista-faro-09.pdf` | 92 | 2,0 MB | 37 KB | 2019 | sin idioma / no / 0 / vacío |
| 10 | `2026-02-23-revista-faro-10.pdf` | 103 | 3,0 MB | 54 KB | 2020 ("Anuario de investigaciones… 2020") | sin idioma / no / 0 / "Revista Faro 10 - frases adaptadas" |
| 11 | `2026-02-23-revista-faro-11.pdf` | 130 | **38,4 MB** | 114 KB | 2021 (anuario de investigaciones) | sin idioma / no / 8 / "Working Papers" |
| 12 | `2026-02-23-revista-faro-12.pdf` | 28 | **11,3 MB** | 60 KB | "Una mirada estadística del 2023" | es-ES / **sí** / 3 / vacío |
| 13 | `2026-02-23-revista-faro-13.pdf` | 52 | **15,3 MB** | 116 KB | "Septiembre de 2025" (portada) | en-US / no / 0 / vacío |
| 14 | `2026-02-23-revista-faro-14.pdf` | 27 | 7,6 MB | 118 KB | "Noviembre de 2025" (ISSN 3028-676X) | en-US / no / 0 / vacío |
| 15 | `2026-02-23-revista-faro-15.pdf` | 52 | **23,9 MB** | 89 KB | "Julio de 2025" según el texto. **Incoherencia:** la primera página del archivo dice "14" y la fecha es anterior a la de la edición 14 (noviembre de 2025). Validada por el usuario el 2026-12-18 como la edición 15 correcta | en-US / no / 0 / vacío |

Observaciones de FARO:
- **Edición 15 validada por el usuario (2026-12-18):** el archivo `2026_02_23_Revista_FARO_15.pdf` muestra el número 14 en su primera página y la fecha de julio de 2025, anterior a la edición 14 (noviembre de 2025). Se confirmó que es la edición 15 correcta.- **Años por confirmar con el área.** La página construida hoy muestra FARO 11 a 14 con años 2023, 2024, 2025 y 2026, tomados de la visualización. Los documentos muestran otros años (11: 2021, 12: 2023, 13: septiembre de 2025, 14: noviembre de 2025). Hay que decidir si el año de cada tarjeta es el de la edición o el de publicación, y corregir los que no coincidan.
- **Más de 10 MB (a consulta del usuario):** ediciones 7 (51,5 MB), 11 (38,4 MB), 15 (23,9 MB), 13 (15,3 MB) y 12 (11,3 MB).
- **Accesibilidad:** solo la edición 12 está etiquetada y con idioma es-ES. Las ediciones 13, 14 y 15 tienen idioma en-US (incorrecto para un documento en español). Ninguna de las otras trae idioma. Ninguna trae título adecuado en los metadatos. Todo pendiente del área.
- **Portadas de las ediciones 4, 5 y 6:** son páginas de texto de boletín, no portadas gráficas; la miniatura resulta poco legible. Decidir si se usa tal cual o se coloca una portada genérica de la serie.
- Las portadas de las ediciones 4 a 15 están en `assets/img/` (800 px) y reemplazaron las de 11 a 14 (180×234 px), que se borraron junto con la portada vieja de Tierra de aguas, sin referencias en el repositorio. Estado de las portadas: en `assets/img/`.
- FARO, años (decisión del usuario, 2026-12-18): se retiran los años de las tarjetas de todas las ediciones. Queda sin efecto la duda de los años 2023 a 2026 de las ediciones 11 a 14.
- FARO 15: la portada del documento muestra el número 15 y "ISSN 3028-676X / JULIO DE 2025" (confirmado por el usuario con captura). Lo que se leyó como "14" al extraer el texto de la primera página no es la numeración de la edición. Persiste una duda de fechas: la edición 14 dice noviembre de 2025 y la 15 julio de 2025. Edición 15 validada por el usuario el 2026-12-18 como la correcta; la página no muestra el año.
- FARO 4, 5 y 6: las portadas de texto de boletín se dejan así (decisión del usuario, 2026-12-18: son versiones primitivas).

## Estímulos 2022–2023 (Repositorio): recursos sin acceso

Registrado el 2026-12-18. El usuario no tiene acceso a estos tres documentos. En la matriz v2 están enlazados desde otro sitio de SharePoint (`dir.emprendimiento`), distinto del sitio del Observatorio (EQUIPOOBSERVATORIO), donde están los otros siete.

| # | Grupo | Documento | Archivo que nombra la matriz | Estado |
|---|---|---|---|---|
| 1 | Prácticas y saberes ancestrales | De 'jutes' y saberes ancestrales: rescate de una técnica de fermentación de alimentos | `DE-JUTES-Y-SABERES-ANCESTRALES-Rescate-de-una-Tecnica-de-Fermentacion-de-Alimentos.pdf` | sin acceso: pedir al área |
| 2 | Prácticas y saberes ancestrales | KIRIGAI – MI: conocimientos ancestrales en tejidos y cestería aplicados a sistemas modulares ligeros para construcción | `KIRIGAI-MI_Conocimientos-ancestrales-en-tejidos-y-cesteria-aplicados-a-sistemas-modulares-ligeros-para-construccion.pdf` | sin acceso: pedir al área |
| 3 | Prácticas y saberes ancestrales | Las dulces historias del bocadillo | `Las-dulces-historias-del-bocadillo_NARRATIVAS-1_11_2023.pdf` | sin acceso: pedir al área |

Qué hacer: pedir al área que comparta estos tres PDF con el usuario o los entregue descargados (con el nombre exacto de la matriz), para normalizar su nombre, revisar su accesibilidad y registrarlos. Mientras no lleguen, el grupo "Prácticas y saberes ancestrales" queda con las tres tarjetas sin botón de descarga y marcadas como "próximamente", o se oculta el grupo, a decisión del usuario.

Pendiente de ubicar y registrar: los siete documentos restantes de Estímulos (grupos "Participación, género y territorio" y "Relatos y memorias territoriales"), de la carpeta `04_Estímulos_2022_2023` del sitio EQUIPOOBSERVATORIO.
## Carpeta `D:\repositorio` (entregada por el usuario el 2026-12-18)

18 archivos: 15 distintos y 3 copias exactas (misma huella SHA-256, no se usan: `Caracterizacion_Observatorios.pdf` y `-2` son copias de `-1`; `Diagnostico_Economia_Popular_2023_IPSOS.pdf` es copia de `-1`). Los 15 se copiaron con nombre normalizado a `.tmp-recursos/CUL-CU-L-261211-001/repositorio/`. Los originales de `D:\repositorio` no se tocaron. Estado de todos: `confirmado`, URL definitiva pendiente. Los que no traen fecha en el nombre llevan la de la entrega (2026-12-18), a confirmar.

### Estímulos 2022–2023 (7 de los 10 documentos)

| Nombre normalizado | Original | Páginas / peso | Idioma / etiquetas / marcadores | Observación |
|---|---|---|---|---|
| `2026-10-08-bailes-palenque-ure.pdf` | `2026_10_08_Bailes_Palenque_Ure.pdf` | 25 / 0,3 MB | es-CO / sí / 0 | |
| `2026-10-08-destejer-silencio-participacion-femenina-antioquia.pdf` | `2026_10_08_Destejer_Silencio_Participacion_Femenina_Antioquia.pdf` | 25 / 0,9 MB | en-US (incorrecto) / sí / 8 | Idioma mal definido |
| `2026-10-08-paisaje-cultural-guajiro.pdf` | `2026_10_08_Paisaje_Cultural_Guajiro.pdf` | 20 / 1,4 MB | es / sí / 0 | |
| `2026-10-08-permitame-maria.pdf` | `2026_10_08_Permitame_Maria.pdf` | 21 / 0,3 MB | es-CO / sí / 0 | |
| `2026-10-08-preservacion-carnaval-guapi.pdf` | `2026_10_08_Preservacion_Carnaval_Guapi.pdf` | 21 / 1,8 MB | es-CO / sí / 0 | |
| `2026-10-08-raices-vivas.pdf` | `2026_10_08_Raices_Vivas.pdf` | 17 / 0,6 MB | es-CO / sí / 0 | Título en metadatos "AS"; la primera página no tiene texto (16 de 17 con texto) |
| `2026-10-08-relatos-entre-montanas.pdf` | `2026_10_08_Relatos_Entre_Montañas.pdf` | 18 / 3,2 MB | es-419 / sí / 0 | |

Faltan los otros tres (ver sección "Estímulos 2022–2023: recursos sin acceso"). Pendiente verificar el título literal de cada PDF contra el título de la tarjeta.

### Trabajo en red (apartado retirado por el correo; el usuario decidió mantenerlo retirado, pero entregó los archivos)

| Nombre normalizado | Original | Páginas / peso | Idioma / etiquetas / marcadores | Observación |
|---|---|---|---|---|
| `2026-10-08-caracterizacion-observatorios-1.pdf` | `2026_10_08_Caracterizacion_Observatorios-1.pdf` (y 2 copias) | 17 / 0,6 MB | en / sí / 17 | Es la "Caracterización de la red nacional de observatorios". Idioma en inglés |
| `2026-10-08-caracterizacion-red-internacional.pdf` | `2026_10_08_Caracterizacion_Red_Internacional.pdf` | 19 / 0,9 MB | en / sí / 19 | Idioma en inglés |
| `2026-10-08-declaracion-cali.pdf` | `2026_10_08_Declaracion_Cali.pdf` | 1 / 44 KB | sin idioma / no / 0 | **Sin texto**: es una página escaneada como imagen. No se publica sin versión accesible o alternativa en texto |

### "Investigaciones" del Repositorio (artículos, diagnósticos, entrevistas; retirado)

| Nombre normalizado | Original | Páginas / peso | Idioma / etiquetas / marcadores | Observación |
|---|---|---|---|---|
| `2026-10-08-articulo-cultura-festival-ritzy-medina.pdf` | `2026_10_08_Articulo_Cultura_Festival_Ritzy_Medina.pdf` | 31 / 0,3 MB | es / sí / 1 | La matriz dice "Cultura Festiva"; el archivo dice "Festival" |
| `2026-10-08-diagnostico-economia-popular-2023-ipsos-1.pdf` | `2026_10_08_Diagnostico_Economia_Popular_2023_IPSOS-1.pdf` (y 1 copia) | 160 / 5,5 MB | es / sí / 0 | |
| `2026-10-08-entrevista-denaji.pdf` | `2026_10_08_Entrevista_DENAJI.pdf` | 13 / 0,2 MB | es / sí / 0 | |

### Revista La Abundancia (se conserva, discreta)

| Nombre normalizado | Original | Páginas / peso | Idioma / etiquetas / marcadores | Observación |
|---|---|---|---|---|
| `2026-07-14-revista-abundancia.pdf` | `2026_07_14_Revista_Abundancia.pdf` | 128 / **22,4 MB** | es-ES / no / 0 | Supera los 10 MB: a consulta del usuario. Ya existía una versión en el portal anterior (19 MB) |

### Territorios Bioculturales (quinto cuadernillo)

| Nombre normalizado | Original | Páginas / peso | Idioma / etiquetas / marcadores | Observación |
|---|---|---|---|---|
| `2026-12-18-05-una-casa-grande-muy-grande.pdf` | `05. Una casa grande, muy grande.pdf` | 58 / 0,9 MB | sin idioma / no / 3 | Fecha del nombre = entrega (el original no trae). Cuadernillos 1 a 4: todavía no entregados |

Observaciones de esta carpeta:
- La carpeta incluye los documentos de "Trabajo en red" y de las "Investigaciones" del Repositorio, que la matriz nueva conserva y el correo retira. El usuario decidió dejarlos retirados; entregar los archivos no cambia esa decisión, pero deja lista la opción de reponerlos.
- La matriz rotula la "Caracterización de la red nacional" con tres nombres de archivo distintos y entrega copias idénticas: el área debe confirmar cuál es la vigente.

## Novedades de datos de Estímulos
Datos de las tarjetas de `repositorio.html` extraídos de los PDF normalizados (solo lo escrito literalmente en las primeras páginas). Peso en MB decimales.

| Documento | Dato faltante o novedad | Por qué |
|---|---|---|
| De ‘jutes’ y saberes ancestrales… | Programa de estímulos como tal | El PDF dice "Proyecto ganador en la convocatoria «PROYECTOS DE INVESTIGACIÓN Y APROPIACIÓN SOCIAL DE CONOCIMIENTO PARA LAS ARTES, LAS CULTURAS Y LOS SABERES»", Ministerio, "COLOMBIA - 2023"; se muestra tal cual. Territorio del índice (área de estudio: Aquitania, Mongua y Ramiriquí). Título igual al de la matriz |
| KIRIGAI – MI… | Autoría, programa de estímulos y año | Portada y resumen no nombran autoría (solo figura en los metadatos del archivo, no visible); no se muestra. Territorio: "Gachantivá y Ráquira" (objetivos del PDF). Título igual al de la matriz. El PDF tiene el idioma mal definido (en) |
| Las dulces historias del bocadillo | Autoría, programa de estímulos y año; título | Las páginas 3 a 12 no nombran autoría ni programa. Diferencia de fondo: el PDF titula "Las dulces historias del bocadillo. Desde las Provincias de Ricaurte y Vélez hasta el Valle del Cauca" y la matriz solo "Las dulces historias del bocadillo"; se conserva el de la matriz. Peso de la versión web: 14,7 MB (a consulta, más de 10 MB) |
| Resultados de los estímulos (tarjeta de grupo) | Sin PDF asignado | Se deja como está; el área debe indicar su contenido o se oculta |
| Destejer el silencio… | Programa de estímulos y año | El PDF no los menciona en sus primeras páginas |
| Bailes cantaos del palenque de Uré… | Programa de estímulos y año | El PDF no los menciona en sus primeras páginas |
| Paisaje Cultural Guajiro… | Programa de estímulos | Solo trae el código E6926-2023 (se muestra tal cual) |
| Raíces vivas… | Programa de estímulos y año | La primera página es una imagen sin texto; título y autoría salen de la página 2, donde no se menciona el programa |
| Relatos entre montañas | Título | Diferencia de fondo: el PDF (créditos) dice "Relatos entre montañas: co-creación transmedia sobre los saberes tradicionales de las mujeres rurales del Municipio de Génova- Quindío"; la portada es imagen. Se conserva el título de la matriz |
| Permítame María… | Título y programa | Título del PDF con diferencia de puntuación (“Ariguaní- Magdalena”), se usó el del PDF. El PDF dice "Ganadora del Programa Nacional Estimulo" (sin tilde); se muestra con tilde. La página 2 del PDF titula "Arte y género en Ariguani y San Jacinto" |
| Todos por la preservación del carnaval… | Título | El PDF va en mayúsculas ("Carnaval de los Matachines" en la matriz); solo cambia el uso de mayúsculas, se conserva el de la tarjeta |
| Revista La Abundancia | ISSN | La portada dice "ISNN 3028-7839" (errata del PDF); se muestra "ISSN 3028-7839". Peso 22,4 MB: a consulta del usuario |

## Paquete de carga consolidado (2026-12-18)

Carpeta lista para subir: `.tmp-recursos/CUL-CU-L-261211-001/para-subir/`, con `lista-de-carga.csv` (carpeta, archivo, página, pieza, peso, estado, huella SHA-256, columna `url_definitiva` vacía y nota). 31 archivos: 25 para subir (unos 251 MB) y 6 retirados que no se suben mientras no se repongan. Los originales de `D:\` y las copias de trabajo no se tocaron. Cuando el usuario suba los archivos, entrega las URL definitivas y se rellena la columna `url_definitiva` para verificarlas y ponerlas en las páginas.

Pendientes que afectan al paquete: tres PDF de Estímulos sin acceso, cuadernillos 1 a 4 de Territorios Bioculturales, cuadernillos 1 a 4 de Territorios Bioculturales pendientes (el 5 ya está verificado), y los archivos a consulta por peso (más de 10 MB: ECC, FARO 7, 11, 12, 13 y 15, La Abundancia y Tierra de aguas en versión web).

## Actualización del 2026-12-18: llegaron los tres PDF de Estímulos que faltaban

El área confirmó los recursos. Carpeta entregada: `D:\04_Estímulos_2022_2023\04_Estímulos_2022_2023` (10 archivos). Siete son idénticos a los de `D:\repositorio` (misma huella SHA-256). Tres son nuevos:

| Nombre normalizado | Original | Páginas / peso | Idioma / etiquetas / marcadores | Observación |
|---|---|---|---|---|
| `2026-10-08-jutes-saberes-ancestrales-fermentacion.pdf` | `2026_10_08_Jutes_Saberes_Ancestrales_Fermentacion.pdf` | 48 / 3,9 MB | es / sí / 0 | Autora en portada: Andrea del Pilar Castillo Monroy, "Una producción de Café Turmequé"; "Proyecto ganador en la convocatoria…" |
| `2026-10-08-kirigai.pdf` | `2026_10_08_KIRIGAI.pdf` | 26 / 0,5 MB | en (incorrecto) / sí / 27 | |
| `2026-10-08-historias-bocadillo-web.pdf` | `2026_10_08_Historias_Bocadillo.pdf` | 98 / 70,7 MB → 14,7 MB | es-ES / sí / 0 | Imágenes a 130 ppp con calidad 72; el texto de las 98 páginas es idéntico y se conservan las etiquetas. El original queda en `D:\`. Supera 10 MB: a consulta. Las dos primeras páginas no tienen texto (imagen) |

Con esto los 10 documentos de Estímulos quedan recibidos. Desaparece la novedad "sin acceso" de las tarjetas de jutes, KIRIGAI y bocadillo. Se actualizó `para-subir/lista-de-carga.csv`.

## Paquete de carga re-consolidado (2026-12-18, después de recibir los 10 documentos de Estímulos)

.tmp-recursos/CUL-CU-L-261211-001/para-subir/: 34 archivos; 28 para subir (270,4 MB) y 6 retirados. Se regeneró desde cero y se verificó que cada archivo existe, abre y tiene la misma huella SHA-256 que su original en D:\ (salvo las versiones web de Tierra de aguas y de bocadillo, que son derivadas). Sin problemas. Reemplaza al paquete de 31 archivos descrito arriba. Archivos de más de 10 MB (a consulta): cuadernillo ECC, Tierra de aguas web, FARO 7, 11, 12, 13 y 15, bocadillo web y La Abundancia.

## Assets de la landing (auditoría 2026-12-18)

Detalle completo en `.agents/tasks/auditoria-assets.md` (temporal; se limpia al cierre).

- 47 imágenes usadas por las 5 páginas nuevas: todas cumplen nombre (minúsculas y guiones) y peso (menos de 300 KB). No hubo renombrados ni reoptimizaciones. Se corrigieron dos atributos `height` en `inicio.html`.
- Baja resolución, requieren fuente mejor: `investigaciones-economias-fiesta.webp` (388x508 px; la visualización aprobada la trae así), `inicio-logo-colombia.png` (71x70 px mostrado a 90 px) y `publicaciones-herramientas.webp` (1390 px mostrados a 1x).
- Portada de la ficha de fiestas: candidata `investigaciones-economias-fiesta-candidata.webp` (800x566 px, 71 KB) en `.tmp-recursos/CUL-CU-L-261211-001/`. Sale de la primera página del PDF público "Cultura Festiva Diagramación WEB_opt.pdf" (portada horizontal turquesa, distinta de la amarilla de la visualización). Estado: por confirmar por el usuario; no está en la página.
- Sin referencia en el repositorio (no se borraron): tres fotos originales de Laurette Ardila (3,3 a 8,0 MB, nombres fuera de norma), `hero-inicio-mascara-ceremonial.jpg`, `hero-observatorio-sabedora-costera.jpg`, `hero-otras-publicaciones-hilos-tejido.jpg`, `isotipo-ministerio-culturas.png` y `logo-observatorio-economias-culturales-oficial.jpg`.
- Pesadas usadas solo por páginas antiguas (no se borraron): `hero-inicio-mascara-bandera.png`, `hero-inicio-mascara-observatorio.jpg`, `hero-inicio-mujer-observatorio.jpg` y `mediciones-hero-bailarinas.webp`.

<!DOCTYPE html>
<html data-bs-theme="light" lang="es-CO">
<head>
    <meta charset="utf-8">
    <link rel="icon" href="/_catalogs/masterpage/Gobierno/img/icons/favicon-white-32x32.png" sizes="32x32" type="image/png" />
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-7SBQV6YKFY"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag(){dataLayer.push(arguments);}
        gtag('js', new Date());
        gtag('config', 'G-7SBQV6YKFY');
    </script>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, shrink-to-fit=no">
    <title>Investigaciones y Estudios | Observatorio de las economías en la cultura | Ministerio de las Culturas</title>
    <meta name="description" content="Documentos técnicos, diagnósticos, evaluaciones y producción de conocimiento del Grupo de Gestión del Conocimiento de la Dirección de Estrategia, Desarrollo y Emprendimiento (DEDE).">
    <meta property="og:type" content="website">
    <meta property="og:title" content="Investigaciones y Estudios | Observatorio de las economías en la cultura">
    <meta property="og:description" content="Investigaciones y estudios del Observatorio sobre las economías culturales en Colombia.">
    <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
    <link rel="preconnect" href="https://fonts.googleapis.com" crossorigin>
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@800&family=Nunito+Sans:wght@400;600;700;800&display=swap">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
    <style>
        /*
          INVESTIGACIONES Y ESTUDIOS DEL OBSERVATORIO (vista 4 de la visualización).
          Misma base que inicio.html: --u = 1 px del lienzo de escritorio (1920 px), --m = 1 px del lienzo móvil (1080 px).
          En pantallas menores a 1200 px se usa la composición móvil, con tamaños mínimos legibles.
        */
        :root {
            --u: calc(min(100vw, 1920px) / 1920);
            --m: calc(100vw / 1080);
            --ob-pink: #ff4ac4;
            --ob-sand: #d0cec2;
            --ob-blue: #bcd1d6;
            --ob-navy: #272759;
            --ob-violet: #4b3c87;
            --ob-link: #9c9ce2;
            --ob-yellow: #f4c542;
            --ob-salmon: #fc8696;
            --ob-rose: #ff6f91;
        }
        html { scroll-behavior: smooth; }
        body { margin: 0; font-family: 'Nunito Sans', Arial, Helvetica, sans-serif; color: #000; background: var(--ob-blue); }
        .ob-cond { font-family: 'Barlow Condensed', 'Arial Narrow', Arial, sans-serif; font-weight: 800; text-transform: uppercase; }
        a:focus-visible, button:focus-visible { outline: 3px solid var(--ob-yellow); outline-offset: 3px; border-radius: 4px; }
        .ob-skip { position: absolute; top: 0; left: 0; z-index: 9999; padding: .5rem 1rem; background: #fff; color: #000; font-weight: 700; }

        /* ---------- Banner principal ---------- */
        .ob-hero {
            position: relative; overflow: hidden; color: #fff;
            background: var(--ob-blue) url("assets/img/investigaciones-hero-movil.webp") no-repeat 50% 0 / cover;
            padding: 0 max(20px, calc(66 * var(--m))) max(32px, calc(60 * var(--m)));
        }
        .ob-nav { position: relative; z-index: 5; display: flex; align-items: flex-start; justify-content: space-between; padding-top: max(16px, calc(45 * var(--m))); }
        .ob-logo { display: block; width: max(64px, calc(120 * var(--m))); text-align: center; }
        .ob-logo img { display: block; width: 100%; height: auto; filter: drop-shadow(0 2px 6px rgba(0,0,0,.45)); }
        .ob-logo__bars { display: flex; width: 38%; margin: 5px auto 0; height: 3px; }
        .ob-logo__bars i { flex: 1; }
        .ob-logo__bars i:nth-child(1) { background: #ffa300; }
        .ob-logo__bars i:nth-child(2) { background: #1a3a75; }
        .ob-logo__bars i:nth-child(3) { background: #f10001; }
        .ob-toggler { width: max(48px, calc(75 * var(--m))); height: max(48px, calc(75 * var(--m))); border: 0; border-radius: 12px; background: var(--ob-blue); color: var(--ob-violet); display: inline-flex; align-items: center; justify-content: center; font-size: 1.9rem; }
        .ob-menu { list-style: none; margin: 0; padding: 0; }
        .ob-menu a { display: block; padding: .55rem 1rem; border-radius: 999px; background: var(--ob-blue); color: var(--ob-violet); font-size: .85rem; font-weight: 700; letter-spacing: .03em; text-transform: uppercase; text-decoration: none; text-align: center; }
        .ob-menu a:hover { background: #fff; }
        .ob-menu a[aria-current="page"] { background: var(--ob-violet); color: #fff; }
        .ob-nav__panel { position: absolute; top: 100%; right: 0; left: 0; z-index: 10; padding: .75rem; margin-top: .5rem; background: rgba(39,39,89,.96); border-radius: 12px; }
        .ob-nav__panel .ob-menu { display: grid; gap: .5rem; }
        .ob-hero__txt { position: relative; z-index: 2; display: flex; flex-direction: column; margin-top: max(24px, calc(40 * var(--m))); text-shadow: 0 2px 14px rgba(0,0,0,.45); }
        .ob-kicker { display: flex; align-items: center; gap: max(10px, calc(24 * var(--m))); margin: 0; font-size: max(13px, calc(30 * var(--m))); line-height: 1.08; letter-spacing: .02em; text-transform: uppercase; }
        .ob-kicker img { flex: none; width: max(30px, calc(60 * var(--m))); height: auto; }
        .ob-hero h1 { margin: max(4px, calc(10 * var(--m))) 0 0; font-size: max(48px, calc(138 * var(--m))); line-height: .95; }
        .ob-hero__lead { order: 3; max-width: 100%; margin: max(18px, calc(40 * var(--m))) 0 0; font-size: max(16px, calc(29 * var(--m))); line-height: 1.17; }
        .ob-btns { order: 2; display: flex; flex-wrap: wrap; gap: max(10px, calc(35 * var(--m))); margin-top: max(18px, calc(50 * var(--m))); text-shadow: none; }
        .ob-btn { display: inline-flex; align-items: center; min-height: 44px; padding: 0 max(18px, calc(30 * var(--m))); border: 0; border-radius: 999px; font-family: inherit; font-size: max(14px, calc(25 * var(--m))); text-transform: uppercase; text-decoration: none; color: #000; cursor: pointer; }
        .ob-btn--pink { background: var(--ob-pink); }
        .ob-btn--sand { background: var(--ob-sand); }
        .ob-btn strong { font-weight: 800; }
        .ob-btn:hover { filter: brightness(1.08); color: #000; }
        .ob-btn[aria-disabled="true"] { cursor: not-allowed; filter: grayscale(.35) opacity(.7); }


        /* ---------- Franjas negras de sección (¿Qué es?, Otras investigaciones) ---------- */
        .ob-fran { position: relative; z-index: 2; display: flex; align-items: center; justify-content: space-between; gap: 1rem; padding: max(14px, calc(30 * var(--m))) max(20px, calc(66 * var(--m))); background: #000; color: #fff; overflow: hidden; }
        .ob-fran h2 { margin: 0; font-size: max(44px, calc(100 * var(--m))); line-height: 1; }
        .ob-fran p { margin: max(2px, calc(6 * var(--m))) 0 0; font-size: max(12px, calc(25 * var(--m))); line-height: 1.12; text-transform: uppercase; }
        .ob-fran__go { flex: none; display: block; width: max(56px, calc(150 * var(--m))); }
        .ob-fran__go svg { display: block; width: 100%; height: auto; }
        .ob-fran--hero { margin: max(24px, calc(60 * var(--m))) calc(-1 * max(20px, calc(66 * var(--m)))) calc(-1 * max(32px, calc(60 * var(--m)))); }
        .ob-fran--hero h2 { color: #fff; }
        .ob-fran--rev h2 { color: var(--ob-rose); }

        .ob-link { align-self: flex-start; padding: 0 0 2px; border: 0; border-bottom: 2px solid currentColor; background: none; color: #000; font-family: inherit; font-size: max(14px, calc(27 * var(--m))); font-weight: 800; text-decoration: none; cursor: pointer; }
        .ob-link[aria-disabled="true"] { cursor: not-allowed; opacity: .6; }
        .ob-link:hover { color: #000; }




        /* ---------- Pie ---------- */
        .ob-footer { background: var(--ob-navy); color: #fff; padding: 2.5rem max(20px, calc(66 * var(--m))); font-size: .9rem; }
        .ob-footer__grid { display: grid; gap: 1.75rem; }
        .ob-footer__logo { width: 64px; height: auto; }
        .ob-footer h2 { margin: 0 0 .9rem; font-size: 1rem; font-weight: 700; color: #fff; }
        .ob-footer p { margin: 0 0 .8rem; color: var(--ob-link); line-height: 1.35; }
        .ob-footer ul { list-style: none; margin: 0 0 1.1rem; padding: 0; }
        .ob-footer li { margin: 0 0 .15rem; }
        .ob-footer a { color: var(--ob-link); text-decoration: none; }
        .ob-footer a:hover { color: #fff; text-decoration: underline; }
        .ob-main { display: block; }
        .ob-top { position: fixed; right: 1rem; bottom: 1rem; z-index: 1000; width: 44px; height: 44px; display: flex; align-items: center; justify-content: center; border-radius: 50%; background: var(--ob-violet); color: #fff; text-decoration: none; box-shadow: 0 2px 8px rgba(0,0,0,.3); }
        .ob-top:hover { color: #fff; background: #3a2e6b; }

        /* ---------- Escritorio (composición 1920) ---------- */
        @media (min-width: 1200px) {
            .ob-hero { height: calc(1080 * var(--u)); padding: 0; background-image: url("assets/img/investigaciones-hero-escritorio.webp"); background-size: 100% 100%; background-position: 0 0; }
            .ob-nav { position: absolute; top: 0; left: 0; right: 0; padding: 0; }
            .ob-logo { position: absolute; left: calc(125 * var(--u)); top: calc(76 * var(--u)); width: calc(86 * var(--u)); }
            .ob-logo__bars { height: calc(3 * var(--u)); margin-top: calc(8 * var(--u)); }
            .ob-toggler { display: none; }
            .ob-nav__panel { position: absolute; top: calc(69 * var(--u)); right: calc(112 * var(--u)); left: auto; display: block !important; padding: 0; margin: 0; background: none; border-radius: 0; }
            .ob-nav__panel .ob-menu { display: flex; gap: calc(19 * var(--u)); }
            .ob-menu a { height: calc(33 * var(--u)); display: flex; align-items: center; padding: 0 calc(20 * var(--u)); font-size: max(11px, calc(16 * var(--u))); }
            .ob-hero__txt { position: static; display: block; margin: 0; }
            .ob-kicker { position: absolute; left: calc(113 * var(--u)); top: calc(255 * var(--u)); gap: calc(24 * var(--u)); font-size: calc(32 * var(--u)); line-height: calc(34 * var(--u)); }
            .ob-kicker img { width: calc(58 * var(--u)); }
            .ob-hero h1 { position: absolute; left: calc(108 * var(--u)); top: calc(318 * var(--u)); margin: 0; font-size: calc(138 * var(--u)); line-height: calc(130 * var(--u)); }
            .ob-hero__lead { position: absolute; left: calc(117 * var(--u)); top: calc(672 * var(--u)); width: calc(720 * var(--u)); max-width: none; margin: 0; font-size: calc(31 * var(--u)); line-height: calc(34 * var(--u)); }
            .ob-btns { position: absolute; left: calc(126 * var(--u)); top: calc(936 * var(--u)); gap: calc(36 * var(--u)); margin: 0; }
            .ob-btn { min-height: calc(53 * var(--u)); padding: 0 calc(21 * var(--u)); font-size: calc(25 * var(--u)); }
            .ob-fran { height: calc(212 * var(--u)); padding: 0 calc(116 * var(--u)); }
            .ob-fran h2 { font-size: calc(80 * var(--u)); }
            .ob-fran p { margin-top: calc(8 * var(--u)); font-size: calc(26 * var(--u)); line-height: calc(28 * var(--u)); }
            .ob-fran__go { width: calc(164 * var(--u)); margin-right: calc(50 * var(--u)); }
            .ob-fran--hero { position: absolute; left: calc(960 * var(--u)); top: calc(885 * var(--u)); width: calc(960 * var(--u)); height: calc(195 * var(--u)); margin: 0; padding: 0 0 0 calc(66 * var(--u)); justify-content: flex-start; }
            .ob-fran--hero .ob-fran__go { position: absolute; left: calc(674 * var(--u)); top: calc(36 * var(--u)); width: calc(176 * var(--u)); margin: 0; }
            .ob-fran--hero h2 { font-size: calc(78 * var(--u)); }
            .ob-link { font-size: calc(26 * var(--u)); }
            .ob-hero__lead { width: calc(660 * var(--u)); }
            .ob-footer { padding: calc(98 * var(--u)) calc(108 * var(--u)) calc(100 * var(--u)); font-size: max(14px, calc(19 * var(--u))); }
            .ob-footer__grid { grid-template-columns: calc(176 * var(--u)) calc(582 * var(--u)) calc(576 * var(--u)) 1fr; gap: 0; }
            .ob-footer__logo { width: calc(90 * var(--u)); margin-top: calc(6 * var(--u)); }
            .ob-footer h2 { font-size: max(14px, calc(19 * var(--u))); margin-bottom: calc(28 * var(--u)); }
            .ob-footer p { margin-bottom: calc(29 * var(--u)); }
            .ob-footer li { margin: 0; line-height: calc(27 * var(--u)); }
            .ob-footer ul { margin-bottom: calc(27 * var(--u)); }
        }
        @media (min-width: 576px) and (max-width: 1199.98px) {
            .ob-footer__grid { grid-template-columns: repeat(3, 1fr); }
            .ob-footer__logo { grid-column: 1 / -1; }
        }
        @media (prefers-reduced-motion: reduce) {
            html { scroll-behavior: auto; }
        }

        /* ---------- ¿Qué es? (bloque simple, matriz fila 3) ---------- */
        .ob-que { display: grid; gap: max(18px, calc(40 * var(--m))); padding: max(28px, calc(60 * var(--m))) max(20px, calc(66 * var(--m))) max(32px, calc(70 * var(--m))); background: #fff; }
        .ob-que p { margin: 0; font-size: max(16px, calc(31 * var(--m))); line-height: 1.34; }

        /* ---------- Investigación destacada ---------- */
        .ob-dest { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: max(14px, calc(30 * var(--m))); padding: max(24px, calc(50 * var(--m))) max(20px, calc(66 * var(--m))) max(28px, calc(70 * var(--m))); background: var(--ob-sand); position: relative; }
        .ob-dest__txt { min-width: 0; }
        .ob-dest h2 { margin: 0; font-size: max(21px, calc(42 * var(--m))); font-weight: 800; line-height: 1.02; text-transform: uppercase; }
        .ob-dest__lead { margin: max(8px, calc(14 * var(--m))) 0 0; font-size: max(15px, calc(30 * var(--m))); line-height: 1.12; }
        .ob-dest__body { margin: max(14px, calc(40 * var(--m))) 0 0; font-size: max(13px, calc(21 * var(--m))); line-height: 1.22; }
        .ob-dest__gancho { margin: max(14px, calc(30 * var(--m))) 0 0; font-size: max(15px, calc(28 * var(--m))); font-weight: 800; line-height: 1.15; }
        .ob-dest__fig { margin: max(36px, calc(80 * var(--m))) 0 0; align-self: start; }
        .ob-dest__fig img { display: block; width: 100%; max-width: calc(400 * var(--m)); height: auto; margin-left: auto; }
        .ob-dest__btns { grid-column: 1 / -1; display: flex; flex-wrap: wrap; justify-content: space-between; gap: max(10px, calc(20 * var(--m))); margin-top: max(18px, calc(40 * var(--m))); }
        .ob-btn--white { background: #fff; }
        .ob-btn--sm { font-size: max(13px, calc(21 * var(--m))); }
        .ob-dest__arrow { position: absolute; top: max(22px, calc(48 * var(--m))); right: max(20px, calc(66 * var(--m))); width: max(22px, calc(44 * var(--m))); }

        /* ---------- Otras investigaciones (fichas) ---------- */
        .ob-inv { background: var(--ob-salmon); }
        .ob-inv__grid { display: grid; grid-template-columns: minmax(0, 1fr); }
        .ob-ficha { position: relative; display: flex; flex-direction: column; min-height: max(250px, calc(400 * var(--m))); padding: max(18px, calc(40 * var(--m))) max(20px, calc(48 * var(--m))) max(22px, calc(44 * var(--m))); border-top: 1px solid rgba(255,255,255,.45); }
        .ob-ficha:first-child { border-top: 0; }
        .ob-ficha h3 { margin: 0; max-width: 78%; font-size: max(21px, calc(44 * var(--m))); font-weight: 800; line-height: 1.02; text-transform: uppercase; }
        .ob-ficha__gancho { margin: max(10px, calc(20 * var(--m))) 0 0; max-width: 88%; font-size: max(14px, calc(27 * var(--m))); font-weight: 800; line-height: 1.14; }
        .ob-ficha__arrow { position: absolute; top: max(20px, calc(44 * var(--m))); right: max(20px, calc(48 * var(--m))); width: max(22px, calc(44 * var(--m))); }
        .ob-ficha .ob-link { margin-top: auto; padding-top: max(16px, calc(30 * var(--m))); }
        .ob-link { align-self: flex-start; padding: 0 0 2px; border: 0; border-bottom: 2px solid currentColor; background: none; color: #000; font-family: inherit; font-size: max(14px, calc(27 * var(--m))); font-weight: 800; text-decoration: none; cursor: pointer; }
        .ob-link[aria-disabled="true"] { cursor: not-allowed; opacity: .6; }
        .ob-inv__pend { margin: 0; padding: max(10px, calc(20 * var(--m))) max(20px, calc(48 * var(--m))) max(18px, calc(36 * var(--m))); font-size: max(12px, calc(20 * var(--m))); }
        .ob-hero h1 { font-size: max(36px, calc(100 * var(--m))); }

        @media (min-width: 1200px) {
            .ob-kicker { left: calc(135 * var(--u)); top: calc(222 * var(--u)); }
            .ob-kicker img { width: calc(58 * var(--u)); }
            .ob-hero h1 { left: calc(130 * var(--u)); top: calc(303 * var(--u)); font-size: calc(98 * var(--u)); line-height: calc(94 * var(--u)); }
            .ob-hero__lead { left: calc(132 * var(--u)); top: calc(647 * var(--u)); width: calc(540 * var(--u)); }
            .ob-btns { left: calc(138 * var(--u)); top: calc(936 * var(--u)); }
            .ob-que { grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: calc(100 * var(--u)); padding: calc(92 * var(--u)) calc(166 * var(--u)) calc(100 * var(--u)); }
            .ob-que p { font-size: calc(32 * var(--u)); line-height: calc(41 * var(--u)); }
            .ob-dest { grid-template-columns: calc(905 * var(--u)) minmax(0, 1fr); column-gap: 0; padding: calc(72 * var(--u)) calc(166 * var(--u)) calc(110 * var(--u)); }
            .ob-dest h2 { font-size: calc(44 * var(--u)); line-height: calc(46 * var(--u)); max-width: calc(700 * var(--u)); }
            .ob-dest__lead { font-size: calc(35 * var(--u)); line-height: calc(37 * var(--u)); max-width: calc(700 * var(--u)); }
            .ob-dest__body { margin-top: calc(48 * var(--u)); font-size: calc(24 * var(--u)); line-height: calc(31 * var(--u)); max-width: calc(760 * var(--u)); }
            .ob-dest__gancho { font-size: calc(28 * var(--u)); line-height: calc(33 * var(--u)); max-width: calc(760 * var(--u)); }
            .ob-dest__fig img { width: calc(404 * var(--u)); max-width: none; margin-left: 0; }
            .ob-dest__fig { margin-top: 0; }
            .ob-dest__btns { justify-content: flex-start; gap: 0; margin-top: calc(60 * var(--u)); }
            .ob-dest__btns > :first-child { width: calc(880 * var(--u)); }
            .ob-btn--sm { min-height: calc(53 * var(--u)); padding: 0 calc(30 * var(--u)); font-size: calc(24 * var(--u)); }
            .ob-dest__arrow { top: calc(72 * var(--u)); right: calc(110 * var(--u)); width: calc(52 * var(--u)); }
            .ob-inv__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
            .ob-ficha { min-height: calc(400 * var(--u)); padding: calc(40 * var(--u)) calc(80 * var(--u)) calc(44 * var(--u)) calc(80 * var(--u)); border-top: 1px solid rgba(255,255,255,.45); }
            .ob-ficha:nth-child(2) { border-top: 0; }
            .ob-ficha:nth-child(even) { border-left: 1px solid rgba(255,255,255,.45); }
            .ob-ficha:last-child:nth-child(odd) { grid-column: 1 / -1; }
            .ob-ficha h3 { max-width: calc(560 * var(--u)); font-size: calc(44 * var(--u)); line-height: calc(44 * var(--u)); }
            .ob-ficha__gancho { max-width: calc(640 * var(--u)); font-size: calc(27 * var(--u)); line-height: calc(31 * var(--u)); }
            .ob-ficha__arrow { top: calc(46 * var(--u)); right: calc(80 * var(--u)); width: calc(48 * var(--u)); }
            .ob-ficha .ob-link { font-size: calc(30 * var(--u)); }
            .ob-inv__pend { padding: calc(14 * var(--u)) calc(80 * var(--u)) calc(34 * var(--u)); font-size: max(12px, calc(18 * var(--u))); }
        }
        </style>
</head>
<body>

    <!-- 1. BANNER PRINCIPAL (matriz, hoja Investigaciones, filas 1 y 2) -->
    <header class="ob-hero" id="top">
        <a href="#contenido-principal" class="ob-skip visually-hidden-focusable">Saltar al contenido principal</a>
        <nav class="ob-nav" aria-label="Navegación principal">
            <a class="ob-logo" href="https://www.mincultura.gov.co/" aria-label="Ir al sitio del Ministerio de las Culturas, las Artes y los Saberes">
                <img src="assets/img/inicio-logo-culturas.png" width="260" height="167" alt="Ministerio de las Culturas">
                <span class="ob-logo__bars" aria-hidden="true"><i></i><i></i><i></i></span>
            </a>
            <button class="ob-toggler d-xl-none" type="button" data-bs-toggle="collapse" data-bs-target="#obMenu" aria-controls="obMenu" aria-expanded="false" aria-label="Abrir menú de navegación">
                <i class="bi bi-list" aria-hidden="true"></i>
            </button>
            <div class="collapse ob-nav__panel" id="obMenu">
                <ul class="ob-menu">
                    <li><a href="inicio.html">Observatorio</a></li>
                    <li><a href="mediciones.html">Mediciones</a></li>
                    <li><a href="publicaciones.html">Publicaciones</a></li>
                    <li><a href="investigaciones.html" aria-current="page">Investigaciones</a></li>
                    <li><a href="repositorio.html">Repositorio</a></li>
                </ul>
            </div>
        </nav>
        <div class="ob-hero__txt">
            <!-- Rótulo de la visualización (no figura en la matriz; se conserva por diseño). -->
            <p class="ob-kicker"><img src="assets/img/investigaciones-icono-conocimiento.png" width="136" height="136" alt=""><span>Producción<br>de conocimiento</span></p>
            <h1 class="ob-cond">Investigaciones<br>y Estudios</h1>
            <!-- PENDIENTE: la visualización dibuja aquí un buscador (pastilla blanca con lupa). La matriz lo deja "si es técnicamente viable" y no hay destino de búsqueda definido; no se construye un campo que no funcione. -->
            <p class="ob-hero__lead">Documentos técnicos, diagnósticos, evaluaciones y producción de conocimiento del Grupo de Gestión del Conocimiento de la Dirección de Estrategia, Desarrollo y Emprendimiento (DEDE).</p>
            <!-- Botones: textos de la matriz (la visualización dice "Escuelas Taller" y "Economías de la fiesta"; Escuelas Taller se retira por el correo). -->
            <div class="ob-btns">
                <a class="ob-btn ob-btn--pink" href="#investigaciones">Conoce los&nbsp;<strong>contenidos</strong></a>
                <a class="ob-btn ob-btn--sand" href="inicio.html">Volver al&nbsp;<strong>inicio</strong></a>
            </div>
        </div>
        <div class="ob-fran ob-fran--hero">
            <div>
                <h2 class="ob-cond" id="que-es-titulo">¿Qué es?</h2>
            </div>
            <a class="ob-fran__go" href="#que-es" aria-label="Ir a ¿Qué es?"><svg viewBox="0 0 173 173" fill="none" stroke="#fff" stroke-width="6" aria-hidden="true" focusable="false"><circle cx="86.5" cy="86.5" r="82"/><path d="M44 74 86.5 117 129 74" stroke-linecap="square"/><path d="M86.5 36v80" stroke-linecap="square"/></svg></a>
        </div>
    </header>

    <main id="contenido-principal" class="ob-main" tabindex="-1">
        <!-- 2. ¿QUÉ ES? (matriz fila 3). Bloque simple, sin recuadro de objetivo. -->
        <section class="ob-que" id="que-es" aria-labelledby="que-es-titulo">
            <p>Organizamos, consolidamos y visibilizamos estudios, investigaciones y otros productos de conocimiento desarrollados por el Grupo de Gestión del Conocimiento de la Dirección de Estrategia, Desarrollo y Emprendimiento (DEDE).</p>
            <p>Esta sección facilita la consulta, el análisis y la apropiación de información rigurosa y pertinente sobre las dinámicas culturales, creativas, populares y comunitarias del país, contribuyendo a la toma de decisiones, la formulación de políticas públicas y el fortalecimiento del sector cultural.</p>
        </section>

        <!-- 3. INVESTIGACIÓN DESTACADA: Economías culturales de la Fiesta (matriz fila 4; hoja Call to action) -->
        <!-- PENDIENTE (DA-3): el gancho de la hoja Call to action sigue con "Explora cuatro casos y una herramienta de autodiagnóstico…"; el correo elimina los casos de estudio piloto. Se publica solo la pregunta inicial. -->
        <!-- PENDIENTE: URL del botón "Autodiagnóstico para Fiestas" (la matriz pide enlace independiente y no lo trae). -->
        <section class="ob-dest" id="investigaciones" aria-labelledby="dest-titulo">
            <div class="ob-dest__txt">
                <h2 id="dest-titulo">Economías culturales de la Fiesta</h2>
                <p class="ob-dest__lead">Investigación sobre las prácticas económicas vinculadas a las fiestas y carnavales en Colombia.</p>
                <p class="ob-dest__body">Este estudio analiza el impacto económico, social y cultural de las fiestas y carnavales en el país, reconociendo su valor como motores de desarrollo local, identidad y cohesión social. A través de un enfoque territorial y participativo, se identifican dinámicas productivas, cadenas de valor y oportunidades de fortalecimiento para la sostenibilidad de estas expresiones culturales.</p>
                <p class="ob-dest__gancho">Cuando la fiesta termina y los visitantes se van, ¿qué queda en el territorio?</p>
            </div>
            <svg class="ob-dest__arrow" viewBox="0 0 46 20" fill="none" stroke="#000" stroke-width="2.4" aria-hidden="true" focusable="false"><path d="M0 10h43M34 1l9 9-9 9"/></svg>
            <figure class="ob-dest__fig"><img src="assets/img/investigaciones-economias-fiesta.webp" width="388" height="508" alt="Portada de la investigación Economías culturales de la fiesta" loading="lazy"></figure>
            <div class="ob-dest__btns">
                <a class="ob-btn ob-btn--white ob-btn--sm" href="https://mcultura.sharepoint.com/:b:/r/sites/dir.emprendimiento/Documentos%20compartidos/Emprendimiento%20cultural/EMPRENDIMIENTO%202026/02_Gestion_Conocimiento_Economia_Popular/11_Micrositio/08_Contenido_Cultura_Festiva_Imagenes_Videos/Cultura%20festiva_online.pdf?d=w993cc72afa8d437ab03e4e254ed379bf&amp;csf=1&amp;web=1&amp;e=tybA5h" target="_blank" rel="noopener"><strong>Consulta</strong>&nbsp;el documento<span class="visually-hidden"> Economías culturales de la Fiesta (se abre en una pestaña nueva)</span></a>
                <button type="button" class="ob-btn ob-btn--pink ob-btn--sm" aria-disabled="true" aria-describedby="autodiagnostico-pend"><strong>Autodiagnóstico</strong>&nbsp;para Fiestas</button>
            </div>
            <p class="ob-inv__pend" id="autodiagnostico-pend" style="grid-column:1/-1;padding:0;margin-top:.5rem">Enlace del autodiagnóstico próximamente.</p>
        </section>

        <!-- 4. OTRAS INVESTIGACIONES: fichas del correo (matriz filas 8 a 12; hoja Call to action) -->
        <!-- SUPUESTO: se conserva el rótulo "Otras investigaciones asociadas" de la visualización para agrupar las cinco fichas. -->
        <!-- PENDIENTE (DA-12): sin texto en ninguna hoja para "Actualización de la encuesta de consumo cultural" y "Emprendimientos culturales". -->
        <!-- DECISIÓN (usuario): los botones "Consulta más sobre…" apuntan a repositorio.html, donde se conserva esta información. DESTINO PROVISIONAL por confirmar: la matriz no trae URL por ficha. -->
        <section class="ob-inv" aria-labelledby="otras-titulo">
            <div class="ob-fran ob-fran--rev">
                <div>
                    <h2 class="ob-cond" id="otras-titulo">Otras investigaciones<br>asociadas</h2>
                </div>
                <span class="ob-fran__go" aria-hidden="true"><svg viewBox="0 0 173 173" fill="none" stroke="#ff6f91" stroke-width="6" aria-hidden="true" focusable="false"><circle cx="86.5" cy="86.5" r="82"/><path d="M44 74 86.5 117 129 74" stroke-linecap="square"/><path d="M86.5 36v80" stroke-linecap="square"/></svg></span>
            </div>
            <div class="ob-inv__grid">
                <article class="ob-ficha">
                    <h3>Actualización de la encuesta de consumo cultural</h3>
                    <svg class="ob-ficha__arrow" viewBox="0 0 46 20" fill="none" stroke="#000" stroke-width="2.4" aria-hidden="true" focusable="false"><path d="M0 10h43M34 1l9 9-9 9"/></svg>
                    <a class="ob-link" href="repositorio.html">Consulta más<span class="visually-hidden"> sobre Actualización de la encuesta de consumo cultural</span></a>
                </article>
                <article class="ob-ficha">
                    <h3>Emprendimientos culturales</h3>
                    <svg class="ob-ficha__arrow" viewBox="0 0 46 20" fill="none" stroke="#000" stroke-width="2.4" aria-hidden="true" focusable="false"><path d="M0 10h43M34 1l9 9-9 9"/></svg>
                    <a class="ob-link" href="repositorio.html">Consulta más<span class="visually-hidden"> sobre Emprendimientos culturales</span></a>
                </article>
                <article class="ob-ficha">
                    <h3>Territorios Bioculturales</h3>
                    <p class="ob-ficha__gancho">¿Qué tiene que ver la deuda externa de un país con el cuidado de su biodiversidad? En la COP16, en Cali, comunidades, sabedores e investigadores le dieron respuesta en cuatro cuadernillos y una «casa grande». Descárgalos y súmate a la conversación.</p>
                    <svg class="ob-ficha__arrow" viewBox="0 0 46 20" fill="none" stroke="#000" stroke-width="2.4" aria-hidden="true" focusable="false"><path d="M0 10h43M34 1l9 9-9 9"/></svg>
                    <a class="ob-link" href="repositorio.html">Consulta más<span class="visually-hidden"> sobre Territorios Bioculturales</span></a>
                </article>
                <article class="ob-ficha">
                    <h3>Churo cósmico</h3>
                    <p class="ob-ficha__gancho">¿Qué trabajos sostienen el carnaval? ¿Quiénes deciden su futuro? Desde el Nariño serrano, una espiral ancestral ayuda a responderlas. Atrévete a descubrir más.</p>
                    <svg class="ob-ficha__arrow" viewBox="0 0 46 20" fill="none" stroke="#000" stroke-width="2.4" aria-hidden="true" focusable="false"><path d="M0 10h43M34 1l9 9-9 9"/></svg>
                    <a class="ob-link" href="repositorio.html">Consulta más<span class="visually-hidden"> sobre Churo cósmico</span></a>
                </article>
                <article class="ob-ficha">
                    <h3>Cartografía de saberes</h3>
                    <p class="ob-ficha__gancho">¿Qué puede contar un mapa? Mucho más que rutas: oficios, memorias y saberes de cada territorio. Desliza y recorre seis mapas digitales, de la vida anfibia del Magdalena al turismo cultural en el Darién y el norte del Tolima.</p>
                    <svg class="ob-ficha__arrow" viewBox="0 0 46 20" fill="none" stroke="#000" stroke-width="2.4" aria-hidden="true" focusable="false"><path d="M0 10h43M34 1l9 9-9 9"/></svg>
                    <a class="ob-link" href="repositorio.html">Consulta más<span class="visually-hidden"> sobre Cartografía de saberes</span></a>
                </article>
            </div>
        </section>

        <!-- 5. CIERRE "Continúa explorando el Observatorio" (matriz fila 16): la visualización no lo dibuja; se omite por ahora. -->
    </main>
        <!-- PIE (visualización: tres columnas, sin redes sociales) -->
        <footer class="ob-footer" aria-label="Pie de página del Ministerio de las Culturas">
            <div class="ob-footer__grid">
                <div><img class="ob-footer__logo" src="assets/img/inicio-logo-colombia.png" width="71" height="70" alt="Logo Colombia" loading="lazy"></div>
                <div>
                    <h2>Ministerio de las Culturas,<br>las Artes y los Saberes</h2>
                    <p>Dirección: Calle 9 No. 8 - 31 Bogotá</p>
                    <p>Horario de atención: 8:00 a.m. a 5:00 p.m. jornada continua.</p>
                    <p>Teléfono: <a href="tel:+576013424100">+57 (601) 3424100</a></p>
                    <p>Línea gratuita: <a href="tel:018000938081">018000 938081</a></p>
                </div>
                <div>
                    <h2>Contacto Correspondencia:</h2>
                    <p>Dirección: Calle 9 No. 8 - 31 Bogotá</p>
                    <p>Lunes a viernes de 8:00 a.m. a 4:00 p.m. jornada continua</p>
                    <p>Correo: <a href="mailto:servicioalciudadano@mincultura.gov.co">servicioalciudadano@mincultura.gov.co</a><br>(Los correos que se reciban después de las 5:00 p. m., se radicarán el siguiente día hábil)</p>
                    <p>Registro de denuncias de corrupción:<br><a href="mailto:soytransparente@mincultura.gov.co">soytransparente@mincultura.gov.co</a></p>
                </div>
                <div>
                    <h2>Servicios a la Ciudadanía</h2>
                    <ul>
                        <li><a href="https://www.mincultura.gov.co/atencion-y-servicio-a-la-ciudadania/Paginas/atencion-pqrs.aspx">PQRSD</a></li>
                        <li><a href="https://www.mincultura.gov.co/transparencia/Paginas/tramites/preguntas-frecuentes.aspx">Preguntas Frecuentes</a></li>
                        <li><a href="#">Glosario</a></li><!-- PENDIENTE: URL -->
                        <li><a href="https://www.mincultura.gov.co/atencion-y-servicio-a-la-ciudadania/Paginas/tramites-y-servicios.aspx">Trámites y servicios</a></li>
                    </ul>
                    <h2>Acerca del sitio</h2>
                    <ul>
                        <li><a href="https://www.mincultura.gov.co/transparencia/Paginas/transparencia.aspx#politicas">Políticas</a></li>
                        <li><a href="#">Política de privacidad y protección de datos</a></li><!-- PENDIENTE: URL -->
                        <li><a href="https://www.mincultura.gov.co/Paginas/mapa-del-sitio.aspx">Mapa del sitio</a></li>
                        <li><a href="#">Términos y condiciones</a></li><!-- PENDIENTE: URL -->
                    </ul>
                </div>
            </div>
            <a href="#top" class="ob-top" aria-label="Volver arriba"><i class="bi bi-arrow-up" aria-hidden="true"></i></a>
        </footer>


    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
| `2026-10-23-cuadernillo-encuesta-consumo-cultural.pdf` | Cuadernillo de la Encuesta de Consumo Cultural: botón de descarga | 11.26 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-01-mediciones/2026-10-23-cuadernillo-encuesta-consumo-cultural.pdf |
| `2026-07-28-guia-financiacion.pdf` | Guía Fuentes de Financiación (¡Sí hay recursos 2.0!) | 5.94 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-02-publicaciones-guias-tierra-aguas/2026-07-28-guia-financiacion.pdf |
| `2026-07-28-herramientas-creador.pdf` | Guía Propiedad Intelectual (Caja de herramientas para un creador) | 6.35 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-02-publicaciones-guias-tierra-aguas/2026-07-28-herramientas-creador.pdf |
| `2026-07-03-tierra-aguas-web.pdf` | Tierra de aguas, versión web | 35.24 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-02-publicaciones-guias-tierra-aguas/2026-07-03-tierra-aguas-web.pdf |
| `2026-02-23-revista-faro-04.pdf` | Revista FARO edición 4: botón Consultar edición | 1.42 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-04.pdf |
| `2026-02-23-revista-faro-05.pdf` | Revista FARO edición 5: botón Consultar edición | 3.62 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-05.pdf |
| `2026-02-23-revista-faro-06.pdf` | Revista FARO edición 6: botón Consultar edición | 0.81 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-06.pdf |
| `2026-02-23-revista-faro-07.pdf` | Revista FARO edición 7: botón Consultar edición | 51.47 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-07.pdf |
| `2026-02-23-revista-faro-08.pdf` | Revista FARO edición 8: botón Consultar edición | 2.09 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-08.pdf |
| `2026-02-23-revista-faro-09.pdf` | Revista FARO edición 9: botón Consultar edición | 1.98 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-09.pdf |
| `2026-02-23-revista-faro-10.pdf` | Revista FARO edición 10: botón Consultar edición | 2.99 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-10.pdf |
| `2026-02-23-revista-faro-11.pdf` | Revista FARO edición 11: botón Consultar edición | 38.36 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-11.pdf |
| `2026-02-23-revista-faro-12.pdf` | Revista FARO edición 12: botón Consultar edición | 11.28 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-12.pdf |
| `2026-02-23-revista-faro-13.pdf` | Revista FARO edición 13: botón Consultar edición | 15.30 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-13.pdf |
| `2026-02-23-revista-faro-14.pdf` | Revista FARO edición 14: botón Consultar edición | 7.58 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-14.pdf |
| `2026-02-23-revista-faro-15.pdf` | Revista FARO edición 15: botón Consultar edición | 23.87 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-15.pdf |
| `2026-10-08-bailes-palenque-ure.pdf` | Estímulos 2022–2023: Bailes cantaos del palenque de Uré | 0.32 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-bailes-palenque-ure.pdf |
| `2026-10-08-destejer-silencio-participacion-femenina-antioquia.pdf` | Estímulos 2022–2023: Destejer el silencio | 0.91 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-destejer-silencio-participacion-femenina-antioquia.pdf |
| `2026-10-08-paisaje-cultural-guajiro.pdf` | Estímulos 2022–2023: Paisaje Cultural Guajiro | 1.35 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-paisaje-cultural-guajiro.pdf |
| `2026-10-08-permitame-maria.pdf` | Estímulos 2022–2023: Permítame María | 0.26 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-permitame-maria.pdf |
| `2026-10-08-preservacion-carnaval-guapi.pdf` | Estímulos 2022–2023: Carnaval de los Matachines, Guapi | 1.83 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-preservacion-carnaval-guapi.pdf |
| `2026-10-08-raices-vivas.pdf` | Estímulos 2022–2023: Raíces vivas | 0.57 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-raices-vivas.pdf |
| `2026-10-08-relatos-entre-montanas.pdf` | Estímulos 2022–2023: Relatos entre montañas | 3.22 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-relatos-entre-montanas.pdf |
| `2026-10-08-jutes-saberes-ancestrales-fermentacion.pdf` | Estímulos 2022–2023: De 'jutes' y saberes ancestrales | 3.92 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-jutes-saberes-ancestrales-fermentacion.pdf |
| `2026-10-08-kirigai.pdf` | Estímulos 2022–2023: KIRIGAI – MI | 0.52 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-kirigai.pdf |
| `2026-10-08-historias-bocadillo-web.pdf` | Estímulos 2022–2023: Las dulces historias del bocadillo (versión web) | 14.70 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-historias-bocadillo-web.pdf |
| `2026-07-14-revista-abundancia.pdf` | Revista La Abundancia (tarjeta discreta) | 22.39 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-05-repositorio-revista-abundancia/2026-07-14-revista-abundancia.pdf |

No activos todavía: cuadernillos 1 a 4 de Territorios Bioculturales (no entregados) y la carpeta 
etirados-no-subir-aun. FARO 15 queda activo, validado por el usuario el 2026-12-18.


## URL definitivas (2026-12-18)

El usuario subió los PDF y confirmó el patrón de URL. Las 27 URL de abajo se verificaron con HTTP 200 anónimo (HEAD) y quedaron activas en `mediciones.html`, `publicaciones.html `y `repositorio.html`. Estado de todas: **verificado**. Fuente: columna url_definitiva de `para-subir/lista-de-carga.csv`.

| Archivo | Pieza | Peso (MB) | Estado | URL |
|---|---|---|---|---|
| `2026-10-23-cuadernillo-encuesta-consumo-cultural.pdf` | Cuadernillo de la Encuesta de Consumo Cultural: botón de descarga | 11.26 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-01-mediciones/2026-10-23-cuadernillo-encuesta-consumo-cultural.pdf |
| `2026-07-28-guia-financiacion.pdf` | Guía Fuentes de Financiación (¡Sí hay recursos 2.0!) | 5.94 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-02-publicaciones-guias-tierra-aguas/2026-07-28-guia-financiacion.pdf |
| `2026-07-28-herramientas-creador.pdf` | Guía Propiedad Intelectual (Caja de herramientas para un creador) | 6.35 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-02-publicaciones-guias-tierra-aguas/2026-07-28-herramientas-creador.pdf |
| `2026-07-03-tierra-aguas-web.pdf` | Tierra de aguas, versión web | 35.24 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-02-publicaciones-guias-tierra-aguas/2026-07-03-tierra-aguas-web.pdf |
| `2026-02-23-revista-faro-04.pdf` | Revista FARO edición 4: botón Consultar edición | 1.42 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-04.pdf |
| `2026-02-23-revista-faro-05.pdf` | Revista FARO edición 5: botón Consultar edición | 3.62 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-05.pdf |
| `2026-02-23-revista-faro-06.pdf` | Revista FARO edición 6: botón Consultar edición | 0.81 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-06.pdf |
| `2026-02-23-revista-faro-07.pdf` | Revista FARO edición 7: botón Consultar edición | 51.47 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-07.pdf |
| `2026-02-23-revista-faro-08.pdf` | Revista FARO edición 8: botón Consultar edición | 2.09 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-08.pdf |
| `2026-02-23-revista-faro-09.pdf` | Revista FARO edición 9: botón Consultar edición | 1.98 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-09.pdf |
| `2026-02-23-revista-faro-10.pdf` | Revista FARO edición 10: botón Consultar edición | 2.99 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-10.pdf |
| `2026-02-23-revista-faro-11.pdf` | Revista FARO edición 11: botón Consultar edición | 38.36 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-11.pdf |
| `2026-02-23-revista-faro-12.pdf` | Revista FARO edición 12: botón Consultar edición | 11.28 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-12.pdf |
| `2026-02-23-revista-faro-13.pdf` | Revista FARO edición 13: botón Consultar edición | 15.30 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-13.pdf |
| `2026-02-23-revista-faro-14.pdf` | Revista FARO edición 14: botón Consultar edición | 7.58 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-14.pdf |
| `2026-02-23-revista-faro-15.pdf` | Revista FARO edición 15: botón Consultar edición | 23.87 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-03-publicaciones-faro/2026-02-23-revista-faro-15.pdf |
| `2026-10-08-bailes-palenque-ure.pdf` | Estímulos 2022–2023: Bailes cantaos del palenque de Uré | 0.32 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-bailes-palenque-ure.pdf |
| `2026-10-08-destejer-silencio-participacion-femenina-antioquia.pdf` | Estímulos 2022–2023: Destejer el silencio | 0.91 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-destejer-silencio-participacion-femenina-antioquia.pdf |
| `2026-10-08-paisaje-cultural-guajiro.pdf` | Estímulos 2022–2023: Paisaje Cultural Guajiro | 1.35 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-paisaje-cultural-guajiro.pdf |
| `2026-10-08-permitame-maria.pdf` | Estímulos 2022–2023: Permítame María | 0.26 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-permitame-maria.pdf |
| `2026-10-08-preservacion-carnaval-guapi.pdf` | Estímulos 2022–2023: Carnaval de los Matachines, Guapi | 1.83 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-preservacion-carnaval-guapi.pdf |
| `2026-10-08-raices-vivas.pdf` | Estímulos 2022–2023: Raíces vivas | 0.57 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-raices-vivas.pdf |
| `2026-10-08-relatos-entre-montanas.pdf` | Estímulos 2022–2023: Relatos entre montañas | 3.22 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-relatos-entre-montanas.pdf |
| `2026-10-08-jutes-saberes-ancestrales-fermentacion.pdf` | Estímulos 2022–2023: De 'jutes' y saberes ancestrales | 3.92 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-jutes-saberes-ancestrales-fermentacion.pdf |
| `2026-10-08-kirigai.pdf` | Estímulos 2022–2023: KIRIGAI – MI | 0.52 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-kirigai.pdf |
| `2026-10-08-historias-bocadillo-web.pdf` | Estímulos 2022–2023: Las dulces historias del bocadillo (versión web) | 14.70 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-04-repositorio-estimulos/2026-10-08-historias-bocadillo-web.pdf |
| `2026-07-14-revista-abundancia.pdf` | Revista La Abundancia (tarjeta discreta) | 22.39 | verificado | https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-05-repositorio-revista-abundancia/2026-07-14-revista-abundancia.pdf |

No activos todavía: cuadernillos 1 a 4 de Territorios Bioculturales (no entregados) y la carpeta retirados-no-subir-aun. FARO 15 queda activo, validado por el usuario el 2026-12-18.


## Pie de página (nota del 2026-12-18)

El pie de las cinco páginas es copia del pie de la página maestra de mincultura.gov.co. No se cargan recursos nuevos al servidor:

- Logos GOV.CO y Colombia e iconos de redes: rutas del portal (`/_catalogs/masterpage/Gobierno/img/logo-gov.co.png`, `gov.co_co-footer.png` y `icons/icon-*-blanco-relleno.png`), raíz-relativas. Funcionan porque la landing se publica en el mismo servidor del portal.
- Estilos: bloque `<style>` propio en cada página, acotado a `footer.bg-secondary-cultura` (sin cargar las hojas de la maestra). Fuentes: Nunito Sans por Google Fonts, que las páginas ya cargan.
- Enlaces del pie (PQRSD, Políticas, Mapa del sitio, Accesibilidad, etc.): rutas del portal, sin cambios.
- Referencia descartada: `recursos/referencia-pie-govco.md` (componente GOV.CO), conservada.

## Economías culturales de la fiesta (2026-12-18)

- **PDF:** `2026-07-14-cultura-festiva.pdf` (original `2026_07_14_Cultura_Festiva.pdf`, entregado por el usuario desde `D:\`). 76 páginas, 17,5 MB (supera 10 MB: a consulta), idioma es-ES, etiquetado, sin título en metadatos, 73 de 76 páginas con texto, sin marcadores. Está en `para-subir/investigaciones/` y en `observatorio-08-investigaciones-cultura-festiva.zip`. Pendiente de subir al servidor; su URL irá en el botón "Consulta el documento". Reemplaza al PDF público del portal anterior (176 MB, con otra portada).
- **Portada:** la primera página del PDF es la portada amarilla con la bailarina que muestra el diseño. Se rasterizó a 160 ppp, se redujo a 800×1257 px y se guardó como WebP de 59 KB en `assets/img/investigaciones-economias-fiesta.webp`, que reemplaza a la de 388×508 px que se veía pixelada. La página muestra la portada a un máximo de 388 px, es decir, a más de 2x de resolución.
- La candidata anterior (`investigaciones-economias-fiesta-candidata.webp`, turquesa, del PDF público) queda descartada.
- Paquete de imágenes `observatorio-07-landing-imagenes.zip` regenerado con la portada nueva.
- **Subido y verificado (2026-12-18):** $u responde HTTP 200, pplication/pdf, 17.458.332 bytes, igual al archivo local. Botón 'Consulta el documento' de Economías culturales de la fiesta activado en investigaciones.html con texto 'PDF, 17,5 MB'. El enlace de SharePoint de la v1 se retiró por ser privado e incorrecto.

- **Territorios Bioculturales, cuadernillo 5 (2026-12-18): estado erificado.** URL: https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/assets/observatorio-06-territorios-bioculturales-en-espera/2026-12-18-05-una-casa-grande-muy-grande.pdf (HTTP 200). Botón activo en repositorio.html (#territorios-bioculturales), con enlaces desde investigaciones.html y publicaciones.html. Cuadernillos 1 a 4 (desarrollo, paz, soberanía alimentaria, economías culturales): pendientes, sin botón ni aviso en la página; comentario HTML PENDIENTE en repositorio.html.

