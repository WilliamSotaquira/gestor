# Plan de construcción por página — Landing del Observatorio

- Servicio: CUL-CU-L-261211-001
- Entidad: Culturas (SharePoint)
- Carpeta de la landing: `sites/culturas/landings/observatorio/`
- Naturaleza de este documento: plan de trabajo. No se ha modificado ninguna página de la landing.
- Forma de trabajo acordada con el usuario: hoja por hoja, página por página, componente por componente. Cada componente se construye, se muestra y se valida antes de pasar al siguiente.

## 0. Fuentes revisadas

| Fuente | Qué aporta |
|---|---|
| `registro.md` | Correo de la DEDE (Diana Vargas) con los ajustes de distribución, y correo de María José Silva con la hoja de call to action. |
| `recursos/matriz-v2/` (7 hojas en CSV, sufijo `(1)`) | **Fuente vigente de textos**, junto con la hoja Call to action (idéntica en ambas versiones). Informe de comparación: `.agents/tasks/matriz-v2-diferencias.md`. |
| `recursos/matriz/` (7 hojas en CSV, versión anterior) | Call to action, Instrucciones generales, Investigaciones, Mediciones, Observatorio, Publicaciones, Repositorio. Hojas del archivo `2026_10_08_Matriz_Montaje_Micrositio_Observatorio.xlsx`. |
| `recursos/visualizaciones/` | Carpeta vacía. Las visualizaciones horizontal y vertical del Drive aún no están cargadas. |
| `ACTA-DECISIONES-MESA.md`, `REVISION-IMPLEMENTACION.md`, `CRONOGRAMA-IMPLEMENTACION.md`, `VALIDACION-SECCIONES.md`, `LEEME-REVISION.txt`, `BORRADOR-RESPUESTA.md`, `insumos/LEEME-insumos.md` | Decisiones D1 a D9 sin marcar en el acta, comparación previa de cada página contra una versión anterior de la matriz, orden de montaje y plan de tiempos. |

Dos hechos que condicionan todo el plan:

1. La matriz actual (2026-10-08) ya no es la que usó `REVISION-IMPLEMENTACION.md`. Esa revisión cita filas que hoy no existen (Evaluación Escuelas Taller, 4 casos piloto, La Abundancia, tarjetas "Otras investigaciones asociadas") y textos distintos (por ejemplo el Objetivo del Observatorio y las tarjetas de líneas estratégicas). Los textos de `REVISION-IMPLEMENTACION.md` no deben copiarse; la fuente de textos es el CSV de cada hoja.
2. Ya existen archivos de otra solicitud (CUL-CU-M-261208-001, commit `5d98d3d`): `index-nuevo-antiguo.html`, `mediciones-v2-antiguo.html`, `mediciones-v3-antiguo.html` (antes `index-nuevo.html`, `mediciones-v2.html`, `mediciones-v3.html`). Son una propuesta visual más cercana al mockup, con otra estructura de código que las páginas `*-obs`. Ver duda DA-1.

## 1. Estado actual de los archivos de la landing

| Archivo | Papel hoy | Observación |
|---|---|---|
| `observatorio-antiguo.html` (antes `observatorio.html`) | Inicio anterior según `LEEME-REVISION.txt` | Estructura antigua (hero, objetivos, líneas, qué es, cifras, institucional). Ya no lo enlaza el menú. Reemplazado por `inicio.html`. |
| `index-nuevo-antiguo.html` (antes `index-nuevo.html`) | Propuesta anterior de inicio (otra solicitud) | Hero, 4 líneas estratégicas, banda "Información que inspira decisiones", pie. Sin cifras ni piezas infográficas. |
| `index.html` | Inicio DEDE, descartado | Referencia histórica. No se renombró a `index-antiguo.html` porque `vite.config.js` (`discoverPages`) toma `index.html` de cada carpeta de landing como punto de entrada del build. Solo se actualizaron sus enlaces a `inicio.html`. |
| `mediciones-antiguo.html` (antes `mediciones.html`) | Mediciones con estructura antigua | Incluye CSECC, ECC con tablero, "Otras mediciones", "Acceso rápido". |
| `mediciones-v2-antiguo.html`, `mediciones-v3-antiguo.html` (antes `mediciones-v2.html`, `mediciones-v3.html`) | Variantes anteriores de Mediciones (otra solicitud) | v3 es la más limpia: hero, ¿Qué es?, 2 tarjetas. v3 no trae banda inferior ni cuadernillo. |
| `publicaciones.html` | Revista Faro, ediciones, otros recursos | Ediciones 4.ª a 15.ª con contenido pendiente. Edición 15 validada por el usuario (2026-12-18). |
| `investigaciones.html` | Escuelas Taller, Economías de la Fiesta, casos piloto, otras investigaciones | Churo Cósmico y Territorios Bioculturales dentro de "Otras investigaciones asociadas". |
| `repositorio.html` | Anuarios, informes sectoriales, Informe Estímulos 2022–2026, indicadores, reportes | No coincide con la hoja Repositorio. |
| `herramientas.html` | Fuentes de Financiación, Propiedad Intelectual | Fuera del menú de la matriz (D1/D2 del acta). |
| `otras-publicaciones.html` | Revistas (Tierra de aguas, La Abundancia) y 6 Story Maps | Fuera del menú de la matriz. |
| `partials/` (head, header, footer, styles-base) | Piezas compartidas | El menú actual tiene 7 ítems; la matriz tiene 5. |

## 2. Resumen de ajustes del correo (referencia rápida)

| Ref. | Ajuste del correo | Dónde se aplica |
|---|---|---|
| C1 | Vista más infográfica: cifras grandes, datos, infografías, pósteres, códigos QR, enlaces desde las piezas; fin de la estructura repetida título-descripción-botón. | Todas las páginas, con más peso en inicio y Mediciones |
| C2 | Cada botón debe guardar relación con el texto que lo acompaña; gancho con dato destacado y "Desliza para conocer más". Tableros interactivos (Power BI) ofrecidos por la DEDE. | Todas las páginas |
| C3 | Investigaciones (únicamente): Economías de la fiesta (con portada), Actualización de la Encuesta de Consumo Cultural, Emprendimientos culturales, Territorios Bioculturales (corregir título), Churo cósmico, Cartografía de saberes. | `investigaciones.html` |
| C4 | Se elimina "Casos de estudio piloto". | `investigaciones.html` |
| C5 | Publicaciones: Cuadernillo de financiación (portada), Cuadernillo de propiedad intelectual (portada), Tierra de aguas (portada), FARO (sin portadas). | `publicaciones.html` |
| C6 | Retirar: Documento de Escuelas Taller, Diversidad biocultural en el río Magdalena, Turismo cultural y comunitario, Coca, Estación de la Sabana, Revista La Abundancia, y el apartado de la revista de la Red Nacional de Observatorios con la sección siguiente (artículos, diagnósticos, entrevistas y su descripción). | Varias páginas |
| C7 | Estímulos pasa al Repositorio y deja de ser apartado individual. | `repositorio.html` y menú |
| C8 | Aplicar los call to action de la hoja adicional (hoja "Call to action"). | Investigaciones, Publicaciones, Mediciones |

## 3. Discrepancias entre la matriz y el correo

No se resuelven aquí. Cada una remite a la decisión abierta del apartado 5.

| # | Discrepancia | Matriz | Correo | Decisión |
|---|---|---|---|---|
| X1 | Casos de estudio de fiestas | La hoja Call to action trae 4 fichas: Fiesta de la Afrocolombianidad, Festival de la expresión cultural del mar y del volcán, Festival del mango, Fiestas de la Virgen del Carmen. La ficha de Economías de la fiesta habla de "cuatro estudios de caso". La hoja Investigaciones ya no los lista. | Elimina "Casos de estudio piloto" y no los nombra en Investigaciones. | DA-3 |
| X2 | Mapas (Story Maps) en Publicaciones | La hoja Publicaciones conserva la sección "Mapas para ilustrar la cultura" con 6 tarjetas. | La lista de Publicaciones tiene solo 4 piezas, sin Mapas. Retira 4 de los 6 mapas (Magdalena, Turismo cultural y comunitario del Darién, Coca, Estación de la Sabana). Quedarían Colombia Biocultural y Turismo en el norte del Tolima. | DA-4 |
| X3 | Cartografía de saberes | La ficha de call to action la describe como "seis recorridos digitales" (Magdalena, Darién, norte del Tolima). Parece ser la sección de mapas movida a Investigaciones, pero seis mapas contradicen el retiro de cuatro. | Cartografía de saberes es la sexta investigación. | DA-4 |
| X4 | Revista Faro | La hoja Publicaciones pide galería de ediciones con portada y enlace propio por edición. | "FARO (sin portadas)". | DA-5 |
| X5 | Herramientas | La hoja Publicaciones pone la franja "Recursos para fortalecer la gestión cultural" con dos guías: Fuentes de Financiación y Propiedad Intelectual. | Las llama "Cuadernillo de financiación" y "Cuadernillo de propiedad intelectual", con portada. Nombres distintos para lo que parece ser lo mismo. Las dos hojas de call to action no traen ficha para estas guías. | DA-6 |
| X6 | La Abundancia | La hoja Publicaciones no trae la tarjeta de La Abundancia (el número de orden 9 falta; en la hoja solo está Tierra de Aguas). | Pide retirarla. | Sin conflicto. Se confirma el retiro. |
| X7 | Red Nacional y bloque de investigaciones en Repositorio | La hoja Repositorio conserva "Trabajo en red" (Red Nacional y Red Internacional, 3 PDF) y "Investigaciones" (Artículos, Diagnósticos, Entrevistas, 3 PDF). | Retira "el apartado de la revista de la Red Nacional de Observatorios, junto con la sección siguiente de artículos, diagnósticos, entrevistas y su descripción". La redacción es ambigua: puede referirse a los bloques "Trabajo en red" e "Investigaciones" de Repositorio o a otra pieza. | DA-2 |
| X8 | Estímulos | La hoja Repositorio ya incluye "Estímulos 2022–2023" como sección, con 10 documentos y 4 agrupaciones. | Estímulos "pasa al Repositorio". | Casi coincide. El título dice 2022–2023 y la página actual dice 2022–2026 (DA-7). |
| X9 | Encuesta de Consumo Cultural en dos hojas | Hoja Mediciones: "Cuadernillo Encuesta de Consumo Cultural" (sustituye el tablero). Hoja Investigaciones: "Actualización de la encuesta de consumo cultural". Call to action: una ficha, ubicada en Mediciones. | Lista la "Actualización de la ECC" solo en Investigaciones. | DA-8 |
| X10 | Título y grafía | Hoja Investigaciones: "Churu cósmico". Call to action: "Churo Cósmico". | "Churo cósmico". Territorios Bioculturales: "revisar el título, que aparece sin la letra inicial". | DA-9 |
| X11 | Orden de Publicaciones | La hoja Instrucciones fija Banner, Herramientas, Ediciones (FARO), Revistas, Mapas, Cierre. | La lista del correo no dice orden. | Se sigue la matriz salvo DA-4 y DA-5. |
| X12 | Vista infográfica frente a textos literales | La hoja Instrucciones exige textos literales y estructura por filas de mockup; propone tarjetas de texto, banner y botón. | Pide romper la estructura título-descripción-botón y usar cifras grandes, infografías, pósteres y QR. | DA-1 y DA-10 |
| X13 | Título del banner de inicio | Hoja Observatorio: "Observatorio de las economías en la cultura" más "El portal de la información estratégica". `observatorio-antiguo.html` dice "…en las culturas, las artes y los saberes". | Sin mención. | DA-11 |
| X14 | Cifras destacadas en inicio | La hoja Observatorio no las incluye. El acta las deja como D3. | Pide cifras en gran formato. | DA-10 |
| X15 | Textos distintos entre la matriz actual y `REVISION-IMPLEMENTACION.md` | Textos del Objetivo, de las 4 tarjetas, del banner de Investigaciones y del cierre cambiaron. | n/a | La fuente es el CSV actual. |

## 4. Plan por página

Leyenda de estado: pendiente / construido / validado. Todos los componentes parten en **pendiente**.

### 4.1 Inicio — Observatorio

- Hoja de origen: `Observatorio` (9 filas) y `Instrucciones generales`. La hoja Call to action no trae fichas para el inicio.
- Archivo anterior: `observatorio-antiguo.html` (antes `observatorio.html`). Alternativa: `index-nuevo-antiguo.html` (antes `index-nuevo.html`) (DA-1).
- Estado actual: estructura antigua. El hero, los objetivos y las líneas coinciden en parte; sobran "¿Qué es?", "Información institucional" (con "Historia del Observatorio" vacío) y "Cifras destacadas" sin fuente validada; las líneas son más de cuatro e incluyen Otras Publicaciones y Herramientas; falta el banner inferior.
- Archivo construido: `inicio.html` (nombre definitivo). Las versiones anteriores se conservan con sufijo `-antiguo` (`observatorio-antiguo.html`, `index-nuevo-antiguo.html`); DA-1 sigue abierta.
- Estado de la página: **construido** (pendiente de validación del usuario).

| # | Componente | Fuente (hoja, fila) | Cambio necesario | Estado |
|---|---|---|---|---|
| 1 | Menú de 5 ítems (Observatorio, Mediciones, Publicaciones, Investigaciones, Repositorio) | Observatorio, f.1 | Quitar Otras Publicaciones y Herramientas (D1 del acta). Se hace una vez en `partials/header.html` y vale para todas las páginas. | construido |
| 2 | Banner principal: título, bajada, botones "Explorar contenidos" y "Conoce el Observatorio" | Observatorio, f.2 | Aplicar textos de la hoja (DA-11). Destinos de los botones por decidir (D4 del acta). La URL de la hoja apunta a la carpeta de Tierra Aguas, lo que parece un error de copia. | construido |
| 3 | Objetivo (2 párrafos exactos) | Observatorio, f.3 | Reemplazar las 3 tarjetas de objetivos por los 2 párrafos. Retirar "¿Qué es el Observatorio?" que lo repite. | construido |
| 4 | Encabezado "Líneas estratégicas del Observatorio" y 4 tarjetas 2 × 2 | Observatorio, f.4 a f.8 | Dejar 4 tarjetas (Mediciones, Publicaciones, Investigaciones, Repositorio) con los textos y botones de la hoja. Retirar las tarjetas de Otras Publicaciones y Herramientas. | construido |
| 5 | Franja de cifras grandes e infográfica (con piezas enlazadas) | Correo C1/C2. No existe en la hoja. | Componente nuevo por pedido del correo. Cifras candidatas: las de la hoja Call to action (Cuenta Satélite) o las 3 actuales sin validar. Requiere decisión (DA-10). Cada cifra enlaza a su pieza. | construido |
| 6 | Banner inferior "Información que inspira decisiones" | Observatorio, f.9 | Crear. La hoja deja el diseño a la espera del Manual de identidad (D6 del acta). | construido |
| 7 | Retiros | Correo C1 y `VALIDACION-SECCIONES.md` | Quitar "Información institucional", el acordeón "Historia del Observatorio" y los placeholders. | construido |

### 4.2 Investigaciones

- Hoja de origen: `Investigaciones` (filas 1 a 4, 8 a 12 y 16; faltan los números 5 a 7 y 13 a 15) y `Call to action` (secciones "Investigaciones - …").
- Archivo: `investigaciones.html`.
- Estado actual: banner con botones "Escuelas Taller" y "Economías de la Fiesta"; ¿Qué es? con aside Objetivo; Evaluación Escuelas Taller; Economías Culturales de la Fiesta con dimensiones y casos piloto; "Otras investigaciones asociadas" (Churo Cósmico, Territorios Bioculturales, Plan Nacional de Cultura 2024–2038); cierre relacionado.
- Archivo construido: `investigaciones.html` (nombre definitivo). La versión anterior quedó como `investigaciones-antiguo.html`.
- Quedan sin publicar: URL de cada ficha y del Autodiagnóstico, textos de Actualización de la ECC y Emprendimientos culturales (DA-12), cierre "Continúa explorando" (la visualización no lo dibuja), buscador del banner (DA-3, DA-8, DA-9, DA-10, DA-13 abiertas).`n- Estado de la página: **construido** (pendiente de validación del usuario).

| # | Componente | Fuente | Cambio necesario | Estado |
|---|---|---|---|---|
| 1 | Banner "Investigaciones y Estudios" con botones "Conoce los contenidos" y "Volver al inicio" | Investigaciones, f.2 | Texto de la hoja. Botón principal a ancla interna. Cambia los botones actuales. | construido |
| 2 | ¿Qué es? (2 párrafos, bloque simple, sin recuadro azul) | Investigaciones, f.3 | Reemplazar texto y quitar el aside "Objetivo". | construido |
| 3 | Ficha destacada: Economías culturales de la Fiesta, con portada, botones "Consulta el documento" y "Autodiagnóstico para Fiestas" | Investigaciones, f.4. Call to action. | Texto largo de la hoja Investigaciones; gancho de la hoja Call to action como entrada o botón (DA-12). Autodiagnóstico con enlace independiente (falta URL). Portada: pide el correo; falta el archivo. | construido |
| 4 | Ficha: Actualización de la Encuesta de Consumo Cultural | Investigaciones, f.8 (sin texto). | Sin cuerpo en la hoja Investigaciones. Ver X9 / DA-8. No hay ficha de call to action propia en esta sección. | construido |
| 5 | Ficha: Emprendimientos culturales | Investigaciones, f.9 (sin texto). | Sin cuerpo ni gancho en ninguna hoja. Falta texto (DA-12). | construido |
| 6 | Ficha: Territorios Bioculturales | Investigaciones, f.10. Call to action. | Corregir el título (DA-9). Gancho y reseña existen. | construido |
| 7 | Ficha: Churo cósmico | Investigaciones, f.11. Call to action. | Grafía (DA-9). Gancho y reseña existen. | construido |
| 8 | Ficha: Cartografía de saberes | Investigaciones, f.12. Call to action. | Gancho y reseña existen. Posible destino de los mapas (X3 / DA-4). | construido |
| 9 | Cierre "Continúa explorando el Observatorio" con "Ir a Mediciones" e "Ir a Publicaciones" | Investigaciones, f.16 | Alinear texto y botones. | construido |
| 10 | Retiros | Correo C4, C6 | Quitar Evaluación Escuelas Taller (y el botón "Escuelas Taller" del banner), "Casos de estudio piloto" con las dimensiones de análisis y los placeholders, y Plan Nacional de Cultura 2024–2038 (no está en la lista del correo; DA-13). | construido |
| 11 | Presentación infográfica | Correo C1 | Las 6 fichas como piezas visuales (portada o cifra grande), no como tarjetas repetidas de título, texto y botón. | construido |

### 4.3 Publicaciones

- Hoja de origen: `Publicaciones` (17 filas) y `Call to action` (Tierra de aguas, Revista Faro).
- Archivo construido: `publicaciones.html` (nombre definitivo). La versión anterior quedó como `publicaciones-antiguo.html`.
- Estado anterior: banner, Revista Faro con 12 ediciones sin contenido, "Otros recursos" (Autodiagnóstico para Fiestas, Cultura Festiva, ABORDA, ABUNDANCIA, MAPAS), cierre.
- Orden construido: el de la visualización (Ediciones, Revistas, Herramientas). La matriz pide Herramientas antes de Ediciones (X11); por confirmar.
- Portadas nuevas (generadas de los PDF oficiales) en `assets/img/`: Faro 4 a 15, Tierra de aguas y las dos guías. Quedan sin publicar: URL de cada edición de Faro, de Tierra de aguas y de las dos guías, buscador y botón "Ver más contenidos" (DA-4, DA-5, DA-6).
- Estado de la página: **construido** (pendiente de validación del usuario).

| # | Componente | Fuente | Cambio necesario | Estado |
|---|---|---|---|---|
| 1 | Banner "Publicaciones" con "Explorar publicaciones" y "Volver al inicio" | Publicaciones, f.2 | Texto de la hoja; botones distintos a los actuales. | construido |
| 2 | Franja de herramientas "Recursos para fortalecer la gestión cultural" con 2 guías con portada | Publicaciones, f.3 a f.5 (importante: va antes de Ediciones). Correo C5 | Traer desde `herramientas.html`. Nombre: "Fuentes de Financiación" y "Propiedad Intelectual" en la hoja; "Cuadernillo de financiación" y "…de propiedad intelectual" en el correo (DA-6). Sin gancho propio en la hoja Call to action. La URL de Propiedad Intelectual puede estar duplicada (acta, pendiente 6). En la visualización la franja va al final; portadas de las dos guías en `assets/img/`. | construido |
| 3 | Revista FARO (ediciones) | Publicaciones, f.6 y f.7. Call to action (Revista Faro). Correo C5 | El correo dice "sin portadas"; la hoja pide portada, número y año con PDF por edición. Ver X4 / DA-5. Gancho de Call to action disponible. Se construyó con las 12 ediciones (15 a 4) y sus portadas nuevas en `assets/img/`; botones con formato y peso; enlaces pendientes. Sin años (decisión del usuario, 2026-12-18). Ver recursos-a-cargar.md. | construido |
| 4 | Tierra de aguas, con portada | Publicaciones, f.10. Call to action (Tierra de aguas) | Tarjeta verde. Gancho y reseña disponibles. La sección "Revistas" quedaría con una sola tarjeta tras retirar La Abundancia. Enlace pendiente. Portada nueva horizontal en `assets/img/`. | construido |
| 5 | Mapas para ilustrar la cultura | Publicaciones, f.11 a f.16 | Por decidir (X2 / DA-4). Si se aplica el correo, retirar 4 mapas; si se mueve a Investigaciones, no va aquí. No se construyó: la visualización dibuja los 4 mapas que el correo retira; espera DA-4. | pendiente |
| 6 | Cierre "Continúa explorando el Observatorio" con "Ir a Mediciones" e "Ir a Investigaciones" | Publicaciones, f.17 | Alinear. | pendiente |
| 7 | Retiros | Correo C6 | Quitar La Abundancia, "Otros recursos" actuales (ABORDA, ABUNDANCIA, MAPAS) y las ediciones sin contenido. Autodiagnóstico para Fiestas y Cultura Festiva se quitan de aquí (pasan a Investigaciones o desaparecen; DA-13). | construido |
| 8 | Presentación infográfica | Correo C1 | Piezas con portada grande y dato destacado. Gancho de Call to action en Faro y Tierra de aguas; sin cifras (DA-10). | construido |

### 4.4 Mediciones

- Hoja de origen: `Mediciones` (7 filas) y `Call to action` (2 fichas: Encuesta de consumo cultural y Cuenta Satélite).
- Archivos anteriores: `mediciones-antiguo.html` (antes `mediciones.html`) y variantes `mediciones-v2-antiguo.html` / `mediciones-v3-antiguo.html` (otra solicitud; DA-1).
- Estado anterior: en `mediciones-antiguo.html`, banner, ¿Qué es? con objetivo, CSECC, ECC con placeholder de tablero, "Otras mediciones", "Acceso rápido", relacionados. v3 trae 2 tarjetas sin cuadernillo ni banda.
- Archivo construido: `mediciones.html` (nombre definitivo; antes `mediciones-nuevo.html`). Las versiones anteriores quedan como `mediciones-antiguo.html`, `mediciones-v2-antiguo.html` y `mediciones-v3-antiguo.html`; DA-1 sigue abierta. Quedan sin publicar: cifras destacadas y mapa del banner (DA-10), URL del tablero CSECC, descripción larga de la ECC (DA-8 / DA-12).
- Estado de la página: **construido** (pendiente de validación del usuario).
- Nota: la hoja pide cifras destacadas y un mapa con protagonismo en el banner ("INCLUIR CIFRAS DESTACADAS Y UNO DE LOS MAPAS"). Coincide con el pedido del correo C1. Ese texto es una instrucción interna, no se publica.

| # | Componente | Fuente | Cambio necesario | Estado |
|---|---|---|---|---|
| 1 | Banner "Mediciones" con "Consulta las mediciones" y "Volver al inicio", con cifras destacadas y un mapa protagonista | Mediciones, f.2. Correo C1 | Texto de la hoja sin la instrucción entre paréntesis. Cifras y mapa requieren datos validados (DA-10). | construido |
| 2 | ¿Qué es? (2 párrafos) | Mediciones, f.3 | Estado "Por validar": confirmar texto completo o abreviado. Quitar el aside Objetivo. | construido |
| 3 | CSECC con tablero ("Explorar tablero") y gancho de Call to action | Mediciones, f.4. Call to action (Cuenta Satélite) | Falta URL del tablero. Cifras del mockup son referenciales y no se publican sin validar. Gancho disponible: "Detrás de cada idea hay trabajo, producción y economía…". Power BI ofrecido por la DEDE (correo C2). | construido |
| 4 | Cuadernillo Encuesta de Consumo Cultural 2025 (texto a la izquierda, portada a la derecha) | Mediciones, f.5 y f.6. Call to action (Encuesta de consumo cultural) | Sustituye el tablero ECC (cambio prioritario 1 de Instrucciones). Dos textos para el mismo bloque: la descripción de la hoja y la reseña/gancho de Call to action (DA-12). | construido |
| 5 | Banner inferior "Información que inspira decisiones" | Mediciones, f.7 | Crear. Depende del Manual de identidad. | construido |
| 6 | Retiros | `VALIDACION-SECCIONES.md`, hoja Mediciones | Quitar "Otras mediciones" (placeholder), "Acceso rápido" (no figura en la matriz), "Fuentes de Financiación" y "Cómo consultar la información". | construido |

### 4.5 Repositorio

- Hoja de origen: `Repositorio` (36 filas).
- Archivo: `repositorio.html`.
- Estado actual: "Contenidos del Repositorio" con Anuarios estadísticos, Informes sectoriales, Informe Estímulos 2022–2026, Indicadores estratégicos y Reportes institucionales, más relacionados. No coincide con la hoja.
- Archivo construido: repositorio.html (nombre definitivo). La versión anterior quedó como repositorio-antiguo.html.
- Construido según la visualización (vista 5) y el correo: se retiran Trabajo en red e Investigaciones (C6, DA-2 abierta); Estímulos 2022–2023 queda como sección del Repositorio con cifras de la matriz (10 documentos, 4 líneas) y lista de documentos con enlaces de la matriz. Quedan sin publicar: buscador del banner, documentos de Resultados de los estímulos, cierre "Continúa explorando" (la visualización no lo dibuja).
- Estado de la página: **construido** (pendiente de validación del usuario).

| # | Componente | Fuente | Cambio necesario | Estado |
|---|---|---|---|---|
| 1 | Banner "Repositorio" con "Explorar contenidos" y "Volver al inicio" | Repositorio, f.2 | Texto de la hoja. | construido |
| 2 | ¿Qué es? (2 párrafos) | Repositorio, f.3 | Estado "Por validar": el texto es casi idéntico al de Investigaciones (D7 del acta, sin resolver). | construido |
| 3 | Trabajo en red: Red Nacional (1 PDF) y Red Internacional (2 PDF: Caracterización y Declaración de Cali) | Repositorio, f.4 a f.9 | Posible retiro por el correo (X7 / DA-2). Los nombres de PDF de las filas 6 y 8 están repetidos y la fila 8 se llama "Caracterización red nacional" para el documento internacional. | construido |
| 4 | Investigaciones: Artículos, Diagnósticos, Entrevistas (3 PDF) | Repositorio, f.10 a f.16 | Posible retiro por el correo (X7 / DA-2). Agrupaciones marcadas "Texto propuesto" (D8 del acta). | construido |
| 5 | Estímulos 2022–2023: 4 agrupaciones (Resultados, Prácticas y saberes ancestrales, Participación, género y territorio, Relatos y memorias) y 10 documentos | Repositorio, f.19 a f.33. Correo C7 | Reubicación pedida por el correo. La hoja ya la trae. Verificar título literal de cada PDF; el acta anotaba dos PDF sin URL (bocadillo y matachines de Guapi); en la hoja actual sí traen URL, a validar. Presentación visual (DA-7). | construido |
| 6 | Nota editorial de cierre ("se habilitarán progresivamente") | Repositorio, f.34 | Estado "Por validar"; el acta (D9) recomienda ocultarla. | construido |
| 7 | Cierre "Continúa explorando el Observatorio" con "Ir a Mediciones" e "Ir a Publicaciones" y pie | Repositorio, f.35 y f.36 | Alinear. | construido |
| 8 | Retiros | Hoja Repositorio | Quitar Anuarios, Informes sectoriales, Indicadores estratégicos, Reportes institucionales y el Informe Estímulos 2022–2026 actual, que no están en la hoja. | construido |

### 4.6 Herramientas (`herramientas.html`)

- Hoja de origen: no tiene hoja propia. Su contenido se absorbe en `Publicaciones` (f.3 a f.5).
- Estado actual: Fuentes de Financiación, Propiedad Intelectual, "Herramientas para fortalecer la gestión cultural".
- Cambios: sin menú; su contenido pasa a Publicaciones. Archivo a eliminar, ocultar o conservar (D2 del acta, sin marcar). No se toca hasta cerrar Publicaciones.
- Estado de la página: **pendiente** (depuración).

### 4.7 Otras publicaciones (`otras-publicaciones.html`)

- Hoja de origen: sin hoja propia. Revistas y mapas pasan a `Publicaciones`.
- Estado actual: Tierra de aguas, La Abundancia y 7 Story Maps (Magdalena, Darién, Coca, Estación de la Sabana, Colombia Biocultural, Visión Guajira, norte del Tolima). La hoja Publicaciones trae 6: la Visión Guajira no está en ella.
- Cambios: sin menú. La Abundancia y 4 mapas se retiran por el correo. Tierra de aguas pasa a Publicaciones. Archivo a depurar (D2 del acta).
- Estado de la página: **pendiente** (depuración).

### 4.8 Piezas compartidas (`partials/`)

| # | Componente | Cambio necesario | Estado |
|---|---|---|---|
| 1 | `header.html` (menú) | 5 ítems. Buscador por definir (la hoja dice "si es técnicamente viable"). | construido |
| 2 | `footer.html` y pie de las cinco páginas nuevas | Decisión del usuario (2026-12-18): el pie es copia fiel del pie de la página maestra de mincultura.gov.co (`<footer class="bg-secondary-cultura">`), idéntico en las cinco páginas, con las rutas del portal sin cambios (raíz del servidor). Se descartó el componente GOV.CO `portales-pie-pagina-govco` (queda como referencia en `recursos/referencia-pie-govco.md`). Las reglas de estilo del pie se copiaron acotadas a `footer.bg-secondary-cultura` (de `pruebamenu2.css` del portal). Cambios de accesibilidad: se quitó `alt` de los `<a>`, se añadió `title` a los enlaces de redes, foco visible, enlaces subrayados y los `<h5>` pasaron a `<h2>` con el mismo estilo (lint: salto de encabezados). `partials/footer.html` no se actualizó. | construido |
| 3 | `head.html` y `styles-base.html` | Identidad visual: línea del mockup frente a GOV.CO v5 (D6 del acta). | pendiente |
| 4 | Franja de cierre "Continúa explorando el Observatorio" y banda "Información que inspira decisiones" | Hoy cada página repite su propio bloque. Candidatos a componente común. | pendiente |

### 4.9 Páginas fuera del plan

- `index.html` (Inicio DEDE, descartada) y `index-nuevo-antiguo.html`, `mediciones-v2-antiguo.html`, `mediciones-v3-antiguo.html` (propuestas de otra solicitud) no se modifican hasta decidir DA-1.

## 5. Decisiones abiertas para el usuario

| # | Pregunta | Efecto |
|---|---|---|
| DA-1 | ¿Cuál es la base de cada página? Inicio: `observatorio-antiguo.html` o `index-nuevo-antiguo.html`. Mediciones: `mediciones-antiguo.html`, v2 o v3 (todas con sufijo `-antiguo`). ¿Se reutiliza el código de la propuesta nueva o se rehace sobre el estilo `*-obs`? | Define dónde se construye y evita estilos mezclados. |
| DA-2 | **RESUELTA (decisión 1).** "Trabajo en red" (Red Nacional e Internacional) NO se toca: sigue retirado. Queda como punto a explicar al usuario, que no entendió de qué se trata. | Sin cambio en `repositorio.html`. |
| DA-3 | Las 4 fichas de fiestas (Afrocolombianidad, mar y volcán, mango, Virgen del Carmen) de la hoja Call to action: ¿se publican dentro de Economías de la fiesta (por ejemplo como "cuatro estudios de caso"), como fichas aparte o no se publican? | Define el cuerpo de la ficha destacada y la aplicación de C4. |
| DA-4 | **RESUELTA (decisión 1).** Los 6 mapas (Story Maps) van en Publicaciones, con los textos cortos de la v2, el botón "Ver todos los mapas" (sin URL) y las URL de StoryMaps de la matriz. | `publicaciones.html` con sección de mapas. Cartografía de saberes sigue mencionando "seis mapas", ahora coherente. |
| DA-5 | **RESUELTA (decisión 2).** FARO carga todas las ediciones (4 a 15, de la más reciente a la más antigua). | `publicaciones.html`. Faltan portadas de la 15 y la 4 a 10, años de esas ediciones y todas las URL. |
| DA-6 | ¿"Cuadernillo de financiación" y "Cuadernillo de propiedad intelectual" son las guías Fuentes de Financiación y Propiedad Intelectual de la hoja? ¿Hay ficha de call to action para ellas? | Nombres y ganchos de esas dos tarjetas. |
| DA-7 | Estímulos: ¿se mantiene el rótulo 2022–2023 de la hoja o 2022–2026 de la página actual? ¿Se presenta como sección dentro del Repositorio o sus documentos se integran sin apartado propio? | Título de la sección y estructura. |
| DA-8 | Encuesta de Consumo Cultural: ¿el cuadernillo vive en Mediciones y la "Actualización" en Investigaciones como piezas distintas, o es el mismo contenido? | Evita duplicado. |
| DA-9 | **RESUELTA.** "Churo cósmico" y "Territorios Bioculturales" son la grafía final (matriz v2). No se copia "Empredimientos". | Sin cambio pendiente. |
| DA-10 | Cifras grandes e infografías: ¿qué cifras, con qué fuente y año? Las del inicio actual (2.256; $825.584 M; 32) siguen sin validar. ¿Se incluye Power BI y se espera el enlace de la DEDE? ¿Hay pósteres o códigos QR para cargar? | Define los componentes nuevos de inicio y Mediciones. Sin esto no se construyen. |
| DA-11 | Título del banner del inicio: "Observatorio de las economías en la cultura" (hoja) o "…en las culturas, las artes y los saberes" (actual). | Título de la marca. |
| DA-12 | Textos de las fichas de Emprendimientos culturales y Actualización de la ECC: la hoja Investigaciones no trae cuerpo y la hoja Call to action no trae ficha. ¿Quién los entrega? Para las demás fichas, ¿se usa el gancho de Call to action como texto visible, la reseña, o ambos? | Evita publicar texto inventado. |
| DA-13 | Qué pasa con Plan Nacional de Cultura 2024–2038 (en Investigaciones), Autodiagnóstico para Fiestas y Cultura Festiva (en Publicaciones): la hoja los deja fuera de las listas. ¿Se retiran? | Retiros no nombrados en el correo. |
| DA-14 | Visualizaciones horizontal y vertical del Drive: la carpeta `recursos/visualizaciones/` está vacía. ¿Se cargan antes de construir? Son la referencia de look and feel. | Condiciona el diseño de cada componente. |
| DA-15 | Páginas Herramientas y Otras publicaciones: eliminar, ocultar o conservar (D2 del acta, sin marcar). | Define la depuración al final. |

Dependencias externas sin resolver (no son decisiones de este plan): URLs públicas de PDF, portadas, tablero y banners (hoy son carpetas internas de SharePoint); línea del Manual de identidad para los banners inferiores; portadas de Economías de la fiesta, Tierra de aguas, y de las dos guías.

## 5.1 Decisiones del usuario tras la matriz v2 (2026-12-09)

Fuente de textos: matriz v2 + hoja Call to action. Donde la v2 recorta o cambia frases sin respaldo en Call to action, se conserva lo construido.

1. **Repositorio.** La Revista La Abundancia se conserva con presencia reservada (bloque pequeño al final de Documentos de estímulos, texto de la v2, sin URL aún). Los 6 mapas van en Publicaciones. Los botones "Consulta más sobre…" de Investigaciones apuntan a `repositorio.html` (destino provisional por confirmar). "Trabajo en red" no se toca (retirado; punto a explicar al usuario). Territorios Bioculturales se deja solo en Investigaciones (pregunta abierta).
2. **FARO.** Todas las ediciones (4 a 15), de la más reciente a la más antigua. URL pendientes, sin inventar.
3. **Propiedad Intelectual.** Se mantiene el enlace al PDF de SharePoint (no `herramientas.aspx`).
4. **Banner de Investigaciones.** Solo baja el Documento de Escuelas Taller (ya retirado). Los botones "Conoce los contenidos" y "Volver al inicio" se quedan. Punto a consultar con el área (la v2 solo trae "Economías de la Fiesta").
5. **Textos.** Base: Call to action. No se aplican los recortes de la v2 sin respaldo: "y de los saberes", "creativas, populares y comunitarias", texto largo de la ECC, "edición 15" como única portada, "Libros" sin encabezado en Publicaciones, texto nuevo de Tierra de aguas, "Aquí" y "Ver" en Repositorio, "Conoce más sobre" en Mediciones.

Cambios menores aplicados: "Esta sección", "Guía" con mayúscula, botón "Consulta mediciones", comentarios SUPUESTO/PENDIENTE sin objeto retirados. No se copian "Empredimientos" ni "Cartografía de Saberes".

Preguntas abiertas nuevas: qué es "Trabajo en red" y si se repone; banner de Investigaciones con el área; destino definitivo de "Consulta más"; URL de "Ver todos los mapas", de La Abundancia y de las ediciones de FARO; portadas y años de FARO 4 a 10 (la edición 15 fue validada por el usuario el 2026-12-18); "cinco" frente a "cuatro" cuadernillos; corrección de "conomías" en el texto de La Abundancia (corregido a "economías").

## 6. Orden de construcción propuesto

1. Cerrar decisiones DA-1, DA-14 y DA-15 (base y referencia visual).
2. **Piezas compartidas** (`partials/`): menú de 5 ítems, pie y franja de cierre común.
3. **Investigaciones.** Es la hoja más acotada: 6 fichas, ganchos casi completos, pocas dependencias. Sirve de piloto del componente "ficha infográfica con portada y gancho". Depende de DA-3, DA-9, DA-12, DA-13.
4. **Mediciones.** Cuadernillo ECC y CSECC; es el cambio prioritario de la matriz. Depende de DA-8 y DA-10.
5. **Publicaciones.** Más trabajo de reordenar: herramientas, FARO, Tierra de aguas y mapas. Depende de DA-4, DA-5, DA-6.
6. **Repositorio.** Depende de DA-2 y DA-7. Puede ir antes de Publicaciones si las decisiones llegan primero.
7. **Inicio (Observatorio).** Va al final porque sus 4 tarjetas, las cifras grandes y las piezas enlazadas apuntan a las otras páginas ya construidas. Depende de DA-10 y DA-11.
8. **Depuración:** Herramientas y Otras publicaciones, una vez que Publicaciones absorba su contenido.
9. **Auditoría final:** enlaces públicos (ningún botón a una carpeta interna), accesibilidad, revisión editorial.

Dentro de cada página: se construye un componente, se muestra al usuario, se marca como construido y luego como validado, antes de pasar al siguiente.

## 7. Seguimiento de estados

Revisión de conjunto de las cinco páginas nuevas. Todas figuran **construidas, ninguna validada** por el usuario. `npm run lint:a11y`: las cinco sin problemas, igual que `partials/head.html`.

| Página | Estado | Componentes | Construidos | Validados | Salvedad de la revisión |
|---|---|---|---|---|---|
| Piezas compartidas | en curso | 4 | 2 (menú y pie) | 0 | Menú de 5 ítems y pie idéntico en las cinco páginas. Faltan identidad visual (D6) y cierre común. |
| Inicio (Observatorio) | construido | 7 | 7 | 0 | Cifras (1M+, 3.1 %, 700+) sin fuente (DA-10). |
| Mediciones | construido con salvedades | 6 | 4 | 0 | Sin cifras ni mapa en el banner (DA-10) y sin banda inferior "Información que inspira decisiones". |
| Publicaciones | construido con salvedades | 8 | 6 | 0 | Mapas (DA-4) y cierre "Continúa explorando" sin construir. |
| Investigaciones | construido con salvedades | 11 | 10 | 0 | Sin cierre "Continúa explorando". Fichas sin enlace. |
| Repositorio | construido con salvedades | 8 | 7 | 0 | Sin cierre "Continúa explorando". Resultados de los estímulos sin documentos. |
| Herramientas | pendiente | depuración | 0 | 0 | Sigue en la carpeta; ninguna página nueva la enlaza. |
| Otras publicaciones | pendiente | depuración | 0 | 0 | Sigue en la carpeta; ninguna página nueva la enlaza. |

## 8. Pendientes de insumos y decisiones

Consolidado por página tras la revisión de conjunto. Los marcadores `PENDIENTE` están en comentarios del código; los textos "próximamente" sí se ven en la página.

### Todas las páginas
- Buscador del banner (la matriz lo deja "si es técnicamente viable"; no se construyó).
- Pie (copia del portal): el enlace "Glosario" queda con `href="#"` porque el portal mismo lo tiene así; falta la URL. Términos y condiciones y Política de privacidad apuntan al mismo PDF, como en el portal. `partials/footer.html` conserva el pie anterior (sin actualizar).
- Identidad visual (D6) y componente común de cierre.
- DA-1, DA-14 y DA-15 siguen abiertas.
- Enlaces a SharePoint en Mediciones, Publicaciones, Investigaciones y Repositorio: son carpetas o visores internos. Hay que confirmar que sean públicos antes de publicar.

### Inicio
- DA-10: cifras 1M+, 3.1 % y 700+ sin fuente ni año.
- DA-11: título del banner.
- D4 del acta: destino de los botones del banner.
- D6: diseño del banner inferior (Manual de identidad).

### Mediciones
- URL del tablero CSECC (hoy "Tablero próximamente").
- Portada del cuadernillo de la ECC: entregada (`assets/img/mediciones-portada-cuadernillo-ecc.webp`, tomada del PDF `2026_10_23_Cuadernillo_Encuesta_Consumo_Cultural.pdf`). A confirmar con el área: la matriz dice «Cuadernillo Encuesta de Consumo Cultural 2025» y la portada del PDF dice 2026.
- DA-8 y DA-12: descripción larga de la ECC.
- DA-10: cifras y mapa del banner.
- Banda inferior "Información que inspira decisiones".
- Confirmar si el "¿Qué es?" va completo o abreviado.

### Publicaciones
- URL de las ediciones de Faro (11 a 14) y de Tierra de aguas (hoy "próximamente").
- Portadas de las dos guías.
- DA-4: mapas. DA-5: Faro con o sin portadas. DA-6: nombre de las guías.
- DA-13: Autodiagnóstico para Fiestas y Cultura Festiva.
- X11: orden de Herramientas frente a Ediciones.
- Cierre "Continúa explorando".

### Investigaciones
- DA-9: grafía "Churo cósmico" (correo y Call to action, la usada) o "Churu cósmico" (hoja). Título de "Territorios Bioculturales", que se publica con ese nombre.
- DA-12: texto de Actualización de la ECC y de Emprendimientos culturales (hoy solo título y botón).
- DA-3: casos de fiestas. DA-13: Plan Nacional de Cultura.
- URL de las seis fichas y del Autodiagnóstico para Fiestas. Los botones "Consulta más sobre…" no tienen destino.
- Portada de Economías de la fiesta.
- Cartografía de saberes menciona "seis mapas digitales" y "turismo cultural en el Darién" (texto de la hoja Call to action). Choca con el retiro del correo (DA-4).
- Cierre "Continúa explorando".

### Repositorio
- DA-2: confirmar que "Trabajo en red" e "Investigaciones" se retiran por completo.
- DA-7: rótulo 2022–2023 o 2022–2026.
- Documentos de "Resultados de los estímulos" (hoy "próximamente").
- Verificar los 10 enlaces de Estímulos y el título literal de cada PDF.
- Nota editorial "se habilitarán progresivamente" (D9 del acta sugiere ocultarla).
- Cierre "Continúa explorando".
## Registro de renombrados (nombres definitivos)

| Antes | Después |
|---|---|
| mediciones-nuevo.html | mediciones.html |
| mediciones.html | mediciones-antiguo.html |
| mediciones-v2.html | mediciones-v2-antiguo.html |
| mediciones-v3.html | mediciones-v3-antiguo.html |
| repositorio.html (versión anterior) | repositorio-antiguo.html |
| observatorio.html | observatorio-antiguo.html |
| index-nuevo.html | index-nuevo-antiguo.html |
| inicio.html | inicio.html (sin cambio) |
| index.html | sin cambio (entrada de build en vite.config.js) |

Sin renombrar todavía: investigaciones, publicaciones, 
repositorio, herramientas, otras-publicaciones.

## Decisión: Territorios Bioculturales (2026-12-18)
Se deja como en la matriz nueva, en las tres páginas. Investigaciones: ficha con 'Consulta más' hacia repositorio.html#territorios-bioculturales. Publicaciones: tarjeta editorial en la sección 'Revistas' (sin portada; la matriz propone 'Libros', no se renombra), botón 'Ver publicación' hacia el ancla del Repositorio. Repositorio: bloque 'Territorios Bioculturales' (id territorios-bioculturales) con el cuadernillo 5 activo; cuadernillos 1 a 4 pendientes (comentario HTML PENDIENTE). Queda resuelta la pregunta abierta sobre dónde vive Territorios.

