# Matriz de montaje v2 frente a la versión anterior (CUL-CU-L-261211-001)

Investigación de solo lectura. No se modificó ningún archivo salvo este informe.

- Anterior: `docs/solicitudes/CUL-CU-L-261211-001/recursos/matriz/`
- Nueva: `docs/solicitudes/CUL-CU-L-261211-001/recursos/matriz-v2/` (sufijo `(1)`)
- Método: comparación campo a campo de cada fila (CSV con `;`), ignorando mayúsculas, espacios, saltos de línea y codificación. Las páginas se contrastaron con `sites/culturas/landings/observatorio/{inicio,mediciones,publicaciones,investigaciones,repositorio}.html` y con `plan-por-pagina.md` (secciones 3, 5 y 8) y `registro.md`.

## 1. Respuesta resumida

1. **Call to action e Instrucciones generales son idénticas** (mismo hash en los dos archivos). Las otras cinco hojas cambiaron. Ver sección 2.
2. **Cambios que afectan lo ya construido:**
   - Mediciones: textos del banner, del ¿Qué es? y de la descripción de la ECC; se quitó la instrucción interna de cifras y mapa.
   - Investigaciones: textos del ¿Qué es?, nombres de las fichas y botón del banner.
   - Repositorio: textos del banner y del ¿Qué es?.
   - Publicaciones: texto de Propiedad Intelectual, su URL, FARO y Tierra de aguas.
   - Inicio: solo se quitó una URL del banner (sin efecto en la página).
3. **Resuelto por la v2:**
   - DA-9 (grafía): la hoja Investigaciones ahora dice "Churo cósmico" y "Territorios Bioculturales".
   - Error de URL del banner de Inicio: la URL que apuntaba a la carpeta Tierra Aguas ya no está. Quedó vacía.
   - "Este sección" corregido a "Esta sección".
4. **Sigue abierto:** DA-1, DA-2, DA-3, DA-4, DA-6, DA-7, DA-8, DA-10, DA-12, DA-13, DA-14, DA-15 y X11 (orden).
   - DA-2 y DA-4 se complican: la v2 agrega contenido a los bloques que el correo retira.
   - DA-5 queda ambigua (ver 2.3).
5. **Contradicciones nuevas con el correo:**
   - Repositorio v2 agrega la Revista La Abundancia, que el correo retira.
   - Repositorio v2 agrega Territorios Bioculturales como cuadernillos en Repositorio y en Publicaciones. El correo lo pone en Investigaciones.
   - La v2 conserva "Trabajo en red" e "Investigaciones" en Repositorio y los 6 mapas en Publicaciones.
   - Hay una incoherencia interna: "cinco cuadernillos" (v2 Publicaciones) frente a "cuatro cuadernillos" (Call to action).
6. **Advertencia de dirección.** La v2 no siempre es "más completa". Pierde URLs que la v1 sí traía (Economías de la fiesta, Propiedad Intelectual, banner inferior de Mediciones) y vuelve a textos más cortos ("culturales y creativas", sin "de los saberes"). Antes de aplicar nada conviene confirmar con el usuario que la v2 prevalece en todo, incluso donde retrocede frente a la v1.

## 2. Evidencia por hoja

Las citas son filas de la columna "Orden" del CSV. "Construido" es lo que hoy tiene la página.

### 2.1 Observatorio (inicio.html)

| Fila | Anterior | Nueva |
|---|---|---|
| 2, col. URL | URL de SharePoint a la carpeta `2026_07_14_Tierra_Aguas` (copia errónea, ya anotada en plan 4.1 #2) | Vacía |
| 2, col. Texto | "Generamos, sistematizamos…" | Igual (solo salto de línea) |
| 2, título | "Observatorio de las economías en la cultura / El portal de la información estratégica" | Igual, en mayúsculas |
| 4, encabezado | "LÍNEAS ESTRATÉGICAS DEL OBSERVATORIO" | "Líneas estratégicas del Observatorio" (solo formato) |
| 3, 5 a 9 | Sin cambios de texto | Igual |

Efecto en la página:
- `inicio.html` no usa la URL del banner (botones con anclas internas, línea 224 y siguientes). No hay nada que cambiar.
- Observación previa, que la v2 no cambia: el subtítulo construido es "Información estratégica para el sector cultural" (`ob-hero__sub`, línea 220). La matriz pide "El portal de la información estratégica". Sigue sin resolverse (DA-11 cubre el título, no el subtítulo).

### 2.2 Mediciones (mediciones.html)

| Fila | Anterior | Nueva |
|---|---|---|
| 2, texto | "…en Colombia. (INCLUIR CIFRAS DESTACADAS Y UNO DE LOS MAPAS CON UN PROTAGONISMO VISUAL)" | Se quitó el paréntesis. Texto: "…en Colombia." |
| 2, botón | "Consulta las mediciones \| Volver al inicio" | "Consulta mediciones \| Volver al inicio" |
| 2, URL/imagen | URL SharePoint `03_Banner_Imagen_Mediciones` | Vacía |
| 2, estado | "Definido" | "Definido" |
| 3, texto | "…economías culturales, creativas **y de los saberes** en Colombia." | "…economías culturales **y creativas** en Colombia." |
| 3, col. URL | URL SharePoint a la carpeta `04_Archivos CSV Cuenta Satélite…` | `2026_08_12_Texto_SINIC_Cuenta_Satelite.docx` (nombre de archivo, no URL) |
| 3, estado | "Por validar" | "Por validar" (sigue) |
| 4 | Sin cambios (botón "Explorar tablero", sin URL, "datos por validar") | Igual |
| 5 | Cuadernillo ECC: texto, botón y URL del PDF | Igual |
| 6, descripción | "…es una **encuesta nacional** que mide… / …medir el gasto de los hogares en bienes, servicios y experiencias culturales; **contribuye además a medir el acceso efectivo a los derechos culturales y a generar información útil para la toma de decisiones en el sector.**" | "…es una **herramienta** que mide… / …experiencias culturales, **entre otros.**" |
| 6, botón | "Explorar encuesta", sin URL | Igual, sin URL |
| 7, texto | "Explora estudios, investigaciones y análisis sobre las dinámicas culturales, **creativas, populares y comunitarias** del país." | "**Conoce más sobre** estudios, investigaciones y análisis sobre las dinámicas culturales **y creativas** del país." |
| 7, col. URL | "Se debe, esperar la linea del Manual de identidad…" | URL SharePoint a un documento Word (`:w:/s/EQUIPOOBSERVATORIO/cQpbvVflr-…`). Es un Word, no el destino de "Explorar contenido". |

Efecto en la página:
- Banner (línea 196 y siguientes): texto coincide con v2. Botón construido "Consulta las mediciones" (línea 198) ya no coincide con v2.
- La instrucción interna de cifras y mapa desapareció de la matriz. El correo C1 sigue pidiendo cifras grandes. Los comentarios `PENDIENTE (DA-10)` (líneas 195 y 223) pierden el respaldo de la matriz.
- ¿Qué es? (líneas 217 y 218): el párrafo 1 construido dice "y de los saberes". La v2 lo quita.
- Descripción de la ECC: sigue sin publicarse (comentario `PENDIENTE (DA-8 / DA-12)`, línea 244). La v2 trae un texto más corto.
- Banner inferior "Información que inspira decisiones": no existe en `mediciones.html`. Ya estaba pendiente. La v2 cambia el texto y mete un enlace a un Word.

### 2.3 Publicaciones (publicaciones.html)

| Fila | Anterior | Nueva |
|---|---|---|
| 3 | Botón "Conoce la guía" | Igual (espacio final) |
| 5, Propiedad Intelectual, texto | "Visita la guía práctica…" | "Visita la **Guía** práctica…" |
| 5, URL | URL SharePoint al PDF `2026_07_28_Herramientas_Creador.pdf` | `https://www.mincultura.gov.co/observatorio-de-las-economias-en-las-culturas-artes-y-saberes/Paginas/herramientas.aspx` (página pública del portal anterior) |
| 4 | Fuentes de Financiación | Sin cambios (misma URL de carpeta) |
| 6, botón | "Ver todas las ediciones" | "Ver las ediciones" |
| 6, imagen | "Portadas de las ediciones de la revista FARO" + URL | "Portadas de las **edición 15** de la revista FARO" + misma URL |
| 7 → 8 | Fila 7 "Galería / Revista FARO", sección "04 Ediciones". Texto largo "¿Qué es Revista Faro? La revista de economías culturales, populares y comunitarias… Pacífico nariñense…" | Fila 8, sección "04 Revistas". Texto nuevo: "¿Qué es Revista Faro? es una revista de divulgación de conocimiento que explora las relaciones entre cultura y economía en Colombia…". Sigue "Listado de números… con portada, número y año de cada edición", "Consultar edición", "Por completar" |
| 8 (Revistas, título y descripción) | Fila "05 Revistas / Revistas / Revistas especializadas que analizan…" | **Eliminada.** La sección ahora es "05 Libros" y no trae encabezado |
| 10 → 9, Tierra de Aguas | "Exploración de la relación entre agua, territorio y comunidades." Sección "05 Revistas" | "Conoce la noción de cultura anfibia de Orlando Fals Borda para comprender las economías, los conocimientos y las formas de vida que las comunidades de La Mojana han construido en relación con el agua." Sección "05 Libros". URL: sigue `2026_07_14_Tierra_Aguas` (sin enlace) |
| **Nueva** fila 10, Territorios Bioculturales | No existía en Publicaciones | Tarjeta editorial "Territorios Bioculturales": "Descubre cinco cuadernillos, los cuatro primeros recogen las conversaciones de la COP16 en Cali… Y el último, que relata cómo se construyó la programación cultural de la cumbre." Botón "Ver publicación", sin URL |
| 11 (título de Mapas) | Texto de 3 párrafos, botón "Explorar los mapas" | Solo el primer párrafo, sin "Explora" inicial. Botón "Ver todos los mapas" |
| 12 a 17 (6 tarjetas de mapa) | Textos largos. Orden 11 a 16 más una fila sin número | Los mismos 6 mapas, mismas URL de StoryMaps, textos acortados. Ejemplos: "La relevancia del territorio anfibio del río Magdalena." (antes "Conoce la relevancia…"), "Santa María la Antigua del Darién, Unguía y Acandí." (antes "Visita…"). Norte del Tolima: el texto se reordenó. Numeración desplazada |
| 17 → 18 (cierre) | Texto y botones | Igual |

Efecto en la página:
- **Propiedad Intelectual:** `publicaciones.html` línea 348 usa la URL SharePoint del PDF. La v2 trae una URL pública, pero de la página general de Herramientas del portal anterior, no del PDF. Hay que decidir cuál va. La v2 es el primer caso de URL pública, pero apunta a una página que el Observatorio nuevo debería reemplazar.
- **FARO (DA-5):** la v2 dice "Portadas de la edición 15", que sugiere una sola portada. Pero la fila 8 sigue pidiendo galería con portada, número y año. La página construida tiene 4 ediciones (14 a 11, líneas 273 a 298). No coincide con "edición 15". DA-5 no queda resuelta.
- **Texto de FARO:** el construido es el gancho de Call to action (línea 301), que no cambió. El texto "¿Qué es Revista Faro?" no se publica hoy; cambió pero no hay nada que corregir.
- **Revistas → Libros:** el construido tiene el encabezado "Revistas" y "Revistas especializadas que analizan y reflexionan…" (líneas 309 y 310). La v2 elimina esa fila y rebautiza la sección como "Libros" sin encabezado. También cambia el "Exploración de la relación…" (línea 319).
- **Territorios Bioculturales en Publicaciones:** no está construido. Ver 5.
- **Mapas:** siguen sin construirse (comentario línea 327). La v2 conserva los 6 que el correo retira 4. DA-4 abierta. Si algún día se construyen, usar los textos cortos de la v2.

### 2.4 Investigaciones (investigaciones.html)

| Fila | Anterior | Nueva |
|---|---|---|
| 1, título | "Investigaciones" | "Investigaciones y Estudios" (el menú de la hoja Observatorio sigue diciendo "Investigaciones") |
| 2, botones | "Conoce los contenidos \| Volver al inicio" | Una sola entrada: " Economías de la Fiesta". Se perdieron los dos botones y no hay URL |
| 2, imagen | URL de SharePoint (banner) | Vacía. "Fotografía de mujer señalando territorio" se conserva |
| 3, texto | "**Este** sección facilita… dinámicas culturales, **creativas, populares y comunitarias** del país…" | "**Esta** sección facilita… dinámicas culturales **y creativas** del país…" |
| 4, título | "Economías culturales de la Fiesta" | Igual |
| 4, URL | URL SharePoint al PDF `Cultura festiva_online.pdf` (estaba en la columna de imagen) | `2026_07_14_Cultura_Festiva.pdf` (solo nombre) |
| 4, imagen | vacía | "Portada de la cartilla" |
| 8 | "Actualización de la encuesta de consumo cultural" | "Actualización de la Encuesta de Consumo Cultural" |
| 9 | "Emprendimientos culturales" | "**Empredimientos** culturales" (falta una "n"; error de digitación en la matriz) |
| 10 | "Territorios Bioculturales" | Igual (espacio final) |
| 11 | "**Churu** cósmico" | "**Churo** cósmico" |
| 12 | "Cartografía de saberes" | "Cartografía de Saberes" |
| 16 → 5 (cierre) | Orden 16, sección "08 Cierre" | Orden 5, sección "05 Cierre". Mismo texto y botones |
| Numeración | Faltaban números 5 a 7 y 13 a 15 | Las 5 fichas sin número. El plan decía "faltan los números 5 a 7…" |
| Textos de las fichas 8 a 12 | Vacíos | **Siguen vacíos** |

Efecto en la página:
- El ¿Qué es? construido (líneas 269 y 270) sigue con "creativas, populares y comunitarias". La v2 lo acorta. "Esta sección" ya está corregido en la página.
- El comentario `SUPUESTO` de la línea 267 sobre "Este sección" queda sin objeto.
- Los botones del banner construido ("Conoce los contenidos" y "Volver al inicio") ya no están en la v2 (queda "Economías de la Fiesta"). La visualización tenía "Escuelas Taller" y "Economías de la fiesta".
- Ficha 3: la URL del PDF ya no está en la matriz. La página la tiene en el enlace de la línea 286.
- Nombres de las fichas: "Churo cósmico" y "Territorios Bioculturales" ya son los de la página (líneas 315 y 321). La página usa minúsculas en "Actualización de la encuesta de consumo cultural" y "Cartografía de saberes".

### 2.5 Repositorio (repositorio.html)

| Fila | Anterior | Nueva |
|---|---|---|
| 2, texto | "Informes estratégicos, reportes institucionales y documentos…" | "**Ver informes estratégicos**, reportes institucionales y documentos…" |
| 2, imagen | URL SharePoint `01_Banner_Repositorio` | Vacía |
| 3, texto | "**Aquí organizamos**… dinámicas culturales, **creativas, populares y comunitarias** del país…" | "**Organizamos**… dinámicas culturales **y creativas** del país…" |
| 3, estado | "Por validar" | "Por validar" |
| 6, 8, 9, 27, 33 | "Caracterización red nacional", "Declaración Cali observatorios internacionales", "…San Jacinto Bolívar", "…carnaval de los matachines…" | Solo cambia el formato: "Caracterización Red Nacional", "Declaración Cali: Observatorios Internacionales", "San Jacinto - Bolívar", "Carnaval de los Matachines" |
| **Nueva** fila 17 | No existía | Documento PDF "Revista La Abundancia" con la nota "Revista de la abundancia queda pero chiquito como sin tanto protagonismo". URL: `2026_07_14_Revista_Abundancia`. Descripción: "Tres investigaciones colaborativas sobre conomías anfibia; asociaciones de mujeres piangüeras en San Andrés de Tumaco; Corredor Afroalimentario del Norte del Cauca" |
| **Nueva** fila sin número | No existía | Documentos PDF "Territorios Bioculturales" (texto de los cinco cuadernillos), botón "Consultar PDF". URL SharePoint `13_Repositorio_Micrositio/05_Cuadernillos_Bioculturales`. Nombre del PDF: "Foros de los países megadiversos COP16" |
| 4 a 16 y 19 a 36 | Trabajo en red, Investigaciones, Estímulos 2022–2023 con sus 10 PDF y 4 agrupaciones | Sin cambios de contenido, de URL ni de estado. Mismas observaciones. "Resultados de los estímulos" sigue "sin PDF asignado" |

Efecto en la página:
- Texto del banner (línea 254): la v2 agrega "Ver". La página no lo tiene.
- ¿Qué es? (líneas 273 y 274): la página tiene el texto anterior.
- Estímulos 2022–2023: los 10 enlaces y los títulos construidos no cambian de fondo. Los títulos construidos (líneas 342 y 352) siguen la v1, sin los dos puntos ni el guion de la v2. Es formato, no cambio.
- "Trabajo en red" e "Investigaciones" siguen retirados en la página (comentario línea 277). La v2 los conserva y los amplía.

### 2.6 Call to action e Instrucciones generales

Idénticas a la versión anterior. No hay cambios. Siguen vigentes:
- La ficha "Churo cósmico" usa "Churo Cósmico".
- La ficha de Territorios bioculturales dice "Cuatro cuadernillos".
- Cartografía de saberes dice "seis recorridos digitales".
- La instrucción "Cambio prioritario 2" fija Herramientas antes de Ediciones.

## 3. Pendientes y decisiones DA-x frente a la v2

| Ref. | Estado con la v2 | Detalle |
|---|---|---|
| DA-1 | Abierta | La matriz no la toca. |
| DA-2 (Red Nacional y bloque de investigaciones en Repositorio) | **Abierta y más tensa** | La v2 conserva "Trabajo en red" e "Investigaciones" y agrega La Abundancia y Territorios Bioculturales dentro del bloque Investigaciones. El correo retira ese bloque. No hay señal de que se retire. |
| DA-3 (casos de fiestas) | Abierta | Call to action sin cambios. |
| DA-4 (mapas) | Abierta | La v2 mantiene los 6 mapas con textos más cortos y botón "Ver todos los mapas". Sigue contradiciendo el retiro de 4. La ficha de Cartografía de saberes sigue diciendo "seis recorridos". |
| DA-5 (FARO sin portadas) | **Cambió, sin resolverse** | La v2 habla de "edición 15" (una portada), pero mantiene la galería con portada, número y año. Hay que confirmar cuántas ediciones y con qué portada. |
| DA-6 (nombre de las guías) | Abierta | Sigue "Fuentes de Financiación" y "Propiedad Intelectual". La URL de Propiedad Intelectual cambió. La URL de Fuentes de Financiación sigue siendo una carpeta de SharePoint. |
| DA-7 (Estímulos 2022–2023 o 2022–2026) | Abierta | La hoja conserva "2022–2023". |
| DA-8 (ECC en Mediciones e Investigaciones) | Abierta | La hoja Investigaciones ahora escribe "Actualización de la Encuesta de Consumo Cultural". La hoja Mediciones sigue con la descripción de la ECC (ahora más corta). |
| DA-9 (grafía) | **Resuelta en la matriz** | "Churo cósmico" (Investigaciones y Call to action). "Territorios Bioculturales". Nuevo error: "Empredimientos culturales". |
| DA-10 (cifras, Power BI, QR) | Abierta, con menos respaldo | La instrucción "INCLUIR CIFRAS DESTACADAS Y UNO DE LOS MAPAS" salió de la hoja Mediciones. El correo C1 sigue pidiendo cifras. No llegan cifras ni fuentes. |
| DA-11 (título del banner de Inicio) | Abierta | Sigue "Observatorio de las economías en la cultura" (en mayúsculas). |
| DA-12 (textos de Emprendimientos y ECC) | **Abierta** | Las fichas 8 y 9 de Investigaciones siguen sin cuerpo. Call to action sigue sin ficha para ellas. |
| DA-13 (Plan Nacional de Cultura, Autodiagnóstico, Cultura Festiva) | Abierta | Sin cambios. La v2 tiene "Cultura Festiva" solo como nombre del PDF de Economías de la fiesta. |
| DA-14 (visualizaciones vacías) | Fuera de la matriz | La carpeta `recursos/visualizaciones/` hoy tiene archivos SVG. Ver el estado en el plan. |
| DA-15 (Herramientas y Otras publicaciones) | Abierta | Sin cambios. |
| X11 (orden Herramientas antes de Ediciones) | Abierta | La v2 conserva el orden de la matriz. |

Otros pendientes de la sección 8 del plan:

| Pendiente | Con la v2 |
|---|---|
| Buscador del banner | Sin cambios ("si es técnicamente viable"). |
| URL del tablero CSECC | Sigue vacía. |
| Portada del cuadernillo ECC | La matriz no la entrega. |
| URL de Faro (11 a 14) y Tierra de aguas | Siguen sin URL ("02_Contenido_Revista_FARO" y "2026_07_14_Tierra_Aguas" son nombres de carpeta o archivo). |
| URLs de las 6 fichas de Investigaciones y del Autodiagnóstico | Siguen sin URL. La ficha de Economías de la fiesta perdió la URL del PDF. |
| Enlaces internos de SharePoint | La v2 reemplaza varios por nombres de archivo. No hay URL públicas nuevas, salvo la de Propiedad Intelectual. |
| Texto "Resultados de los estímulos" | Sigue sin PDF. |
| Nota editorial de Repositorio | Igual ("Por validar"). |
| Banda inferior de Mediciones | Cambió el texto. Sigue sin construirse y sin Manual de identidad. |
| "Estímulos 2022–2023" frente a 2022–2026 | Igual. |
| Cifras 1M+, 3.1 %, 700+ de Inicio | La matriz no las menciona. |

Resueltos por la v2: DA-9 (grafía) y la URL errónea del banner de Inicio. Todo lo demás depende de insumos o del usuario.

## 4. Contradicciones nuevas entre la matriz v2 y el correo (`registro.md`)

| # | Matriz v2 | Correo |
|---|---|---|
| N1 | Repositorio v2 agrega la fila 17 "Revista La Abundancia" ("queda pero chiquito") | Retira "Revista La Abundancia" |
| N2 | Publicaciones v2 agrega "Territorios Bioculturales" como libro. Repositorio v2 agrega los cuadernillos "Foros de los países megadiversos COP16" | Territorios Bioculturales va en Investigaciones. La lista de Publicaciones es solo: Cuadernillo de financiación, Cuadernillo de propiedad intelectual, Tierra de aguas, FARO |
| N3 | Repositorio v2 conserva "Trabajo en red" e "Investigaciones" (Artículos, Diagnósticos, Entrevistas) | Retira el apartado de la Red Nacional y la sección de artículos, diagnósticos y entrevistas con su descripción (X7 sigue vigente) |
| N4 | Publicaciones v2 conserva los 6 mapas, incluidos Magdalena, Turismo cultural y comunitario del Darién, Coca y Estación de la Sabana | Retira esos cuatro (X2 sigue vigente) |
| N5 | Investigaciones v2: banner con una sola entrada, "Economías de la Fiesta". Fichas "Empredimientos culturales" y "Cartografía de Saberes" (mayúscula) | Pide "Emprendimientos culturales" y "Cartografía de saberes" |
| N6 | Publicaciones v2 trata FARO como "edición 15" y a la vez como galería con número y año | "FARO (sin portadas)" |
| N7 | Publicaciones v2: sección "Libros" sin encabezado "Revistas". Tierra de aguas ya no está en una sección de revistas | Llama a la lista "Publicaciones" y a Tierra de aguas "con portada". No dice si es libro o revista; sin conflicto directo |
| N8 | Propiedad Intelectual con URL de la página pública del portal anterior (no el PDF) | Pide "Cuadernillo de propiedad intelectual (con portada)". No se pronuncia sobre la URL |
| N9 | Incoherencia entre hojas: Publicaciones v2 habla de "cinco cuadernillos" y Call to action (Territorios bioculturales) habla de "cuatro cuadernillos" | n/a |
| N10 | Mediciones v2 quita la instrucción de cifras y mapa en el banner | El correo (C1) sigue pidiendo cifras grandes |

Contradicciones previas que la v2 no resuelve: X1 (casos de fiestas), X3 (Cartografía de saberes con "seis recorridos"), X4 (FARO), X5 (nombres de las guías), X8 (Estímulos), X9 (ECC en dos hojas), X11 (orden de Publicaciones), X12 (vista infográfica frente a textos literales).

## 5. Tabla: cambio → página/componente afectado → acción propuesta

Acciones sin rediseño: solo texto, nombre, URL o decisión pendiente.

| Cambio en la v2 | Página y componente afectado | Acción propuesta |
|---|---|---|
| Observatorio: URL del banner eliminada | `inicio.html`, banner (botones con anclas) | Ninguna. Actualizar el plan (4.1 #2): ya no hay URL errónea |
| Mediciones: se quitó "(INCLUIR CIFRAS… MAPAS…)" | `mediciones.html`, banner y franja de cifras (líneas 195 y 223) | Mantener los comentarios `PENDIENTE (DA-10)`. Preguntar si el correo C1 basta para pedir cifras y mapa |
| Mediciones: botón "Consulta mediciones" | `mediciones.html`, banner (línea 198: "Consulta las mediciones") | Cambiar el texto del botón a "Consulta mediciones" si la v2 manda |
| Mediciones: ¿Qué es? sin "y de los saberes" | `mediciones.html`, ¿Qué es? (línea 217) | Cambiar a "economías culturales y creativas" si la v2 manda. Confirmar primero porque el banner de la misma hoja conserva "y de los saberes" |
| Mediciones: texto más corto de la ECC (fila 6) | `mediciones.html`, bloque Cuadernillo ECC (comentario línea 244) | Mantener sin publicar. DA-8 y DA-12 siguen abiertas. Guardar el texto nuevo como candidato |
| Mediciones: banner inferior con texto nuevo y enlace a un Word | `mediciones.html`, banda "Información que inspira decisiones" (no construida) | No construir hasta el Manual de identidad. No enlazar el botón al Word |
| Investigaciones: ¿Qué es? sin "populares y comunitarias" | `investigaciones.html`, ¿Qué es? (línea 270) | Cambiar a "dinámicas culturales y creativas" si la v2 manda. Quitar el comentario `SUPUESTO` de la línea 267 |
| Investigaciones: banner con "Economías de la Fiesta" | `investigaciones.html`, botones del banner (línea 253) | Preguntar si reemplaza a "Conoce los contenidos" y "Volver al inicio". Hasta tener respuesta, no cambiar |
| Investigaciones: "Churo cósmico" y "Territorios Bioculturales" | `investigaciones.html`, fichas 3 y 4 de "Otras investigaciones" (líneas 315 y 321) | Ninguna: ya coinciden. Cerrar DA-9 |
| Investigaciones: "Empredimientos culturales" | `investigaciones.html`, ficha (línea 310) | No copiar el error. Mantener "Emprendimientos culturales" (el correo la escribe bien) y avisar al área |
| Investigaciones: mayúsculas en "Actualización de la Encuesta de Consumo Cultural" y "Cartografía de Saberes" | `investigaciones.html`, fichas (líneas 305 y 327) | Cambio opcional de formato. El correo escribe "Cartografía de saberes". Mantener el del correo |
| Investigaciones: Economías de la fiesta sin URL del PDF (solo `2026_07_14_Cultura_Festiva.pdf`) | `investigaciones.html`, ficha destacada (botón línea 286) | No quitar el enlace actual. Pedir la URL pública del PDF. Anotar que la portada es la de la cartilla |
| Investigaciones: fichas 8 y 9 siguen sin texto | `investigaciones.html`, fichas Actualización de la ECC y Emprendimientos | Seguir con DA-12. Pedir los textos |
| Repositorio: banner con "Ver informes estratégicos…" | `repositorio.html`, banner (línea 254) | Cambiar si la v2 manda. Texto con "Ver" no es una descripción; preguntar |
| Repositorio: ¿Qué es? sin "Aquí" y sin "populares y comunitarias" | `repositorio.html`, ¿Qué es? (líneas 273 y 274) | Cambiar si la v2 manda. Sigue "Por validar" |
| Repositorio: agrega La Abundancia | `repositorio.html`, bloque de Investigaciones (retirado) | No publicar. Contradice el correo. Preguntar al usuario si la v2 revierte el retiro |
| Repositorio: agrega cuadernillos Territorios Bioculturales | `repositorio.html`; también `publicaciones.html` (Territorios Bioculturales como libro) | No publicar hasta decidir dónde vive (N2) |
| Repositorio: conserva Trabajo en red e Investigaciones | `repositorio.html` (retirados, comentario línea 277) | Resolver DA-2. Hoy el correo decide; si la v2 es la voluntad del cliente, hay que reponerlos |
| Repositorio: formato de 4 títulos de PDF (dos puntos, guion, mayúsculas) | `repositorio.html`, lista de Documentos de Estímulos (líneas 342 y 352) | Opcional. Los títulos deben coincidir con el PDF real. Verificar en SharePoint |
| Publicaciones: URL pública de Propiedad Intelectual | `publicaciones.html`, tarjeta Propiedad Intelectual (línea 348) | Decidir con el usuario. Hoy el enlace es el PDF en SharePoint |
| Publicaciones: "Guía" con mayúscula | `publicaciones.html`, línea 347 | Cambio opcional de formato; sin riesgo |
| Publicaciones: "Ver las ediciones"; "Portadas de la edición 15" | `publicaciones.html`, sección Ediciones (líneas 258 y 273 a 298) | No tocar las 4 ediciones. Preguntar si "edición 15" sustituye la galería o es una más (DA-5) |
| Publicaciones: texto de FARO ("revista de divulgación…") | `publicaciones.html`, Revista Faro. Hoy se usa el gancho de Call to action (línea 301) | Ninguna. Texto no publicado hoy |
| Publicaciones: "Revistas" pasa a "Libros" (sin encabezado) y nuevo texto de Tierra de aguas | `publicaciones.html`, sección Revistas (líneas 309 a 320) | Preguntar si se renombra la sección. Cambiar el texto de Tierra de aguas solo con confirmación |
| Publicaciones: Territorios Bioculturales como libro | `publicaciones.html` (no construido) | No construir. Contradice el correo (N2) |
| Publicaciones: Mapas con texto corto y botón "Ver todos los mapas" | `publicaciones.html`, Mapas (no construida, línea 327) | Sigue sin construirse (DA-4). Si se construye, usar los textos de la v2 |
| Instrucciones y Call to action | Todas | Sin cambios |

## 6. Conclusiones y recomendaciones

1. **No aplicar la v2 sin una confirmación.** Cambios de texto menores y sin riesgo: "Esta sección", "Churo cósmico", "Guía". Los demás cambian lo ya validado en el plan o contradicen el correo.
2. **Preguntas al usuario** (una sola conversación, ordenadas por impacto):
   - ¿La v2 prevalece sobre el correo en Repositorio (Trabajo en red, Investigaciones, La Abundancia, Territorios Bioculturales) y en Publicaciones (mapas, Territorios Bioculturales como libro)? Define DA-2 y DA-4.
   - ¿"Edición 15" reemplaza la galería de FARO? Define DA-5.
   - ¿Qué URL va en Propiedad Intelectual: el PDF de SharePoint o la página del portal anterior?
   - ¿El banner de Investigaciones lleva solo "Economías de la Fiesta"?
   - ¿Se acepta el cambio de "economías culturales, creativas y de los saberes" a "culturales y creativas" en los textos de Mediciones, Investigaciones y Repositorio?
3. **Pedir al área** (insumos): URL públicas de los PDF y portadas, texto de Emprendimientos culturales y Actualización de la ECC, corrección de "Empredimientos". No hay nada de esto en la v2.
4. **Actualizar `plan-por-pagina.md`** al aplicar: nuevo `recursos/matriz-v2/` como fuente; DA-9 resuelta; DA-5, DA-2 y DA-4 con la nota de la v2; N1 a N10 como nuevas discrepancias.
5. **Limpieza y versionado:** `matriz-v2/` está sin versionar (`git status`: `?? .../matriz-v2/`). Conserva solo lo necesario como respaldo según `ciclo-solicitud`. Los CSV pesan menos de 20 KB cada uno.
