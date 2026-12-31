---
inclusion: always
---
# Recursos de una solicitud (documentos, imágenes y otros archivos)

Cuando el usuario comparte un recurso para una solicitud, el agente puede tomarlo, ajustarlo y optimizarlo para la web sin pedir permiso aparte. Esta regla fija dónde se trabaja, de dónde se toma y qué se le pide al usuario.

## Dónde se toma el recurso

- Cuando el usuario diga que descargó o compartió un archivo o enlace, búscalo primero en la carpeta de descargas del usuario (`C:\Users\<usuario>\Downloads`, en Windows `$env:USERPROFILE\Downloads`), incluidas sus subcarpetas. Ordena por fecha de modificación y confirma con el nombre que mencionó el usuario.
- Si el usuario pega un archivo dentro del repositorio (por ejemplo en `docs/solicitudes/<número>/recursos/`), úsalo desde ahí.
- Lee, copia y transforma, pero **nunca borres ni muevas** el original de la carpeta de descargas. Trabaja siempre sobre una copia.
- Un enlace que exige sesión (SharePoint, Drive privado) no se puede abrir desde aquí. No lo intentes con credenciales: pide al usuario que lo descargue y lo deje en descargas.

## Carpeta temporal de trabajo

- Ruta: `.tmp-recursos/<número de servicio>/` en la raíz del repositorio. El prefijo `.tmp-` ya está ignorado por git y entra en la limpieza de `limpieza-temporales`.
- Ahí se guardan las copias de trabajo y las versiones optimizadas antes de subirlas al portal. No se versiona.
- Lo que sí se versiona es el resultado final: imágenes optimizadas en el `assets/` de la landing o del sitio, y los respaldos livianos de `docs/solicitudes/<número>/recursos/` según `ciclo-solicitud`.
- Al cerrar la solicitud, la carpeta se borra junto con los demás temporales.

## Libertad para manipular

El agente puede, sin consultar:
- Redimensionar, recortar márgenes evidentes, convertir de formato y comprimir imágenes (WebP o JPG, ancho máximo 1600 px, idealmente menos de 300 KB, nombres en minúsculas con guiones bajos entre palabras).
- Extraer texto de PDF, Word o Excel y convertir hojas a CSV.
- Comprimir un PDF o dividirlo cuando haga falta, y rasterizar páginas a miniaturas para revisarlas.
- Renombrar la copia con la convención del proyecto.

Consulta antes de: recortar contenido que cambie el sentido de la pieza, editar el texto de un documento oficial, o descartar un recurso.

## Solicitar y confirmar las fuentes (siempre)

El agente solicita los recursos y confirma su fuente con el usuario. El usuario puede compartirlos antes, pero no está obligado: si no los ha compartido, el agente los pide.

- Antes de usar un recurso en una pieza (portada, PDF, imagen, enlace, tablero, texto), verifica que su fuente esté confirmada. Si no lo está, pídela: di qué pieza lo necesita y qué archivo o enlace entiendes que es.
- Cuando un recurso ya esté en descargas o en el repositorio, no lo des por bueno solo por el nombre: muestra al usuario cuál encontraste (nombre, peso, fecha) y pide confirmación de que es la fuente correcta antes de usarlo. Si el usuario ya lo confirmó o lo compartió explícitamente para esa pieza, no repitas la pregunta.
- Si el usuario comparte los recursos antes de que se pidan, tómalos igual, y confirma en una línea para qué pieza los usarás.
- Toda decisión de fuente (cuál PDF, cuál portada, cuál enlace) queda anotada en `registro.md` o en el plan de la solicitud.

## Normalización de archivos (obligatoria para todos los recursos)

Todo recurso que se publique se normaliza antes de cargarse. El nombre original se conserva solo como referencia en `recursos-a-cargar.md`.

**Nombre**
- Solo minúsculas, números y guiones bajos (`a-z`, `0-9`, `_`) entre palabras: los espacios y guiones del nombre original pasan a `_`. El único guion medio permitido está dentro de la fecha (`aaaa-mm-dd`). Sin espacios, tildes, eñes, paréntesis, comas, puntos intermedios ni otros caracteres especiales. Aplica a todos los recursos, documentos e imágenes, de Culturas y de Movilidad. La `ñ` pasa a `n` y las vocales con tilde pierden la tilde.
- Un solo punto, antes de la extensión, que va en minúsculas (`.pdf`, `.webp`, `.jpg`, `.png`, `.csv`).
- Máximo 80 caracteres en total. Sin palabras como `final`, `nuevo`, `copia`, `v2`, ni sufijos de descarga como `(1)`. Si se necesita versionar, se usa la fecha.
- Documentos: `aaaa-mm-dd_tema_corto.ext`. La fecha es la que trae el nombre original (por ejemplo `2026_10_23_` pasa a `2026-10-23_`) y, si no trae, la de la publicación. Ejemplo: `2026-10-23_cuadernillo_encuesta_consumo_cultural.pdf`.
- Imágenes de las páginas: `pagina_componente_detalle.ext`. Ejemplos: `mediciones_portada_cuadernillo_ecc.webp`, `publicaciones_faro_14_2026.webp`. Las imágenes que ya están en `assets/img/` con guiones medios no se renombran.
- Se omiten artículos y conectores (de, la, el, y) cuando el nombre queda claro sin ellos.
- **El prefijo de fecha es obligatorio en todo documento (PDF, Word, Excel, CSV descargable).** Un nombre sin `aaaa-mm-dd_` al inicio no está normalizado. Si el nombre original solo trae mes y año, usa la fecha de la solicitud (o la de publicación, si el usuario la indica) y dilo en el mensaje.
- **Verifica el nombre antes de entregar el archivo.** El nombre se revisa contra esta lista (prefijo de fecha, solo `a-z`, `0-9` y `_`, guion medio solo en la fecha, un solo punto, máximo 80 caracteres) antes de decirle al usuario que el archivo está listo para cargar. La copia que se entrega ya lleva el nombre final: no entregues una copia con nombre provisional ni la corrijas después.

**Optimización por tipo**
- Imágenes: WebP (o JPG si es foto sin transparencia y WebP no sirve), ancho máximo 1600 px, idealmente menos de 300 KB; las portadas pequeñas, 800 px de ancho. Sin metadatos EXIF. PNG solo para iconos o transparencias necesarias. Siempre con texto alternativo y atributos `width` y `height` en la página.
- PDF: nombre normalizado, título del documento en los metadatos si falta, abrir bien en navegador. Se intenta optimizar para web sin degradar el contenido; si no baja el peso, se deja el original y se anota. Más de 10 MB se marca para consulta. No se editan documentos oficiales.
- Hojas de cálculo y Word: no se publican como página; si se enlazan, se normaliza el nombre y se informa el formato. Su texto se extrae a CSV o Markdown liviano para trabajar.
- Texto: UTF-8 sin BOM salvo CSV de Excel, fin de línea consistente con el repositorio.

**Control**
- Al normalizar, `recursos-a-cargar.md` registra: nombre original, nombre normalizado, tipo, peso antes y después, y la acción aplicada.
- Si dos recursos quedan con el mismo nombre normalizado, se diferencian con el detalle (número de edición, año) y no con sufijos genéricos.
- El nombre normalizado es el que se sube al servidor. Si el usuario lo sube con otro nombre, la URL definitiva que entregue es la que manda y el agente anota la diferencia.

## Accesibilidad de los recursos

Criterio de referencia: WCAG 2.2 nivel AA, NTC 5854 y los anexos de la Resolución 1519 de 2020 de MinTIC. Todo recurso se revisa antes de cargarse y el resultado queda en `recursos-a-cargar.md`.

**Imágenes**
- Toda imagen informativa lleva texto alternativo que diga qué muestra o qué transmite. Las decorativas llevan `alt=""`.
- Si la imagen contiene texto o cifras (portadas, infografías, banners), ese contenido también debe estar disponible como texto en la página o en el alternativo. No se deja información solo dentro de una imagen.
- Texto sobre imagen con contraste mínimo 4,5:1 (3:1 si es texto grande). Si la imagen de fondo lo impide, se pone capa de color o se separa el texto de la imagen.
- Los iconos que no llevan texto visible se describen o se ocultan a lectores de pantalla, según su función.

**PDF y documentos descargables**
- Revisión mínima: idioma definido, título en los metadatos, texto seleccionable (no escaneado como imagen), y, si es posible, etiquetas de accesibilidad (PDF etiquetado), orden de lectura y marcadores en documentos largos.
- Los documentos oficiales no se editan. Si no cumplen, se registra la carencia (por ejemplo "sin etiquetas") y se le avisa al usuario para que el área responsable decida si entrega una versión accesible. El agente no repara etiquetas por su cuenta. Poner el título en los metadatos sí se consulta con el usuario, porque modifica el archivo.
- Un PDF escaneado sin texto no se publica sin una alternativa en texto o una versión accesible.

**Enlaces y botones a los recursos**
- El texto del enlace dice qué es y a dónde va, sin "clic aquí" ni "ver más" solos. Si el recurso es un archivo, el enlace o su contexto indica el formato y el peso (por ejemplo "Descargar el cuadernillo (PDF, 11 MB)").
- Los enlaces que abren fuera del sitio o descargan un archivo se señalan, y los que se abren en una pestaña nueva lo avisan.
- Si dos enlaces cercanos llevan el texto igual a destinos distintos, se diferencian con el título del documento.

**Video, audio y mapas interactivos**
- Video: subtítulos y, si hace falta, transcripción. Audio: transcripción. No se publican sin ellos.
- Tableros y mapas interactivos (Power BI, StoryMaps): se enlazan con una descripción en texto de lo que contienen y, si no son accesibles, se avisa al usuario y se ofrece una alternativa (tabla, documento).

**Verificación**
- Las páginas con los recursos se validan con `npm run lint:a11y` y la revisión manual de alternativos y contrastes.
- Las carencias de accesibilidad de un recurso oficial se listan en las observaciones de `recursos-a-cargar.md`, con el estado "pendiente del área".

## Control de recursos y carga al servidor

Los recursos confirmados se consideran definitivos. El agente los tiene bajo control y el usuario los sube al servidor al final.

- El agente mantiene `docs/solicitudes/<número>/recursos-a-cargar.md`: una tabla con cada recurso (nombre final, pieza que lo usa, origen, peso, estado y URL definitiva). Estados: `confirmado` (fuente aprobada y copia lista en `.tmp-recursos/`), `cargado` (el usuario lo subió y dio la URL) y `verificado` (la URL abre sin sesión).
- No se le pide al usuario que suba un recurso mientras se trabaja. Los botones y enlaces de recursos aún no cargados quedan con la URL pendiente, marcada en un comentario, y no salen a producción.
- Cuando el usuario cargue los recursos, dará las URL definitivas. El agente las pone en las páginas, verifica que abran sin sesión y pasa el estado a `verificado`.
- No inventes ni deduzcas URL definitivas.
- **Servidor de pruebas de Movilidad.** Si una URL que entrega el usuario contiene el host `ovprdnwportwebapp01.movilidadbogota.gov.co`, es del servidor interno. Antes de ponerla en una página, reemplaza ese host por el de producción, `www.movilidadbogota.gov.co`, y conserva el resto de la ruta igual (por ejemplo `https://ovprdnwportwebapp01.movilidadbogota.gov.co/sites/default/files/2026-12-23/x.pdf` pasa a `https://www.movilidadbogota.gov.co/sites/default/files/2026-12-23/x.pdf`). Verifica que la URL de producción abra sin sesión (código 200) antes de pasar el recurso a `verificado`. Si no abre, informa al usuario y no la publiques. En `recursos-a-cargar.md` anota la URL de producción y que se reemplazó el host.

## Acceso rápido a lo que se entrega

Al entregar el código (fase 5 de ciclo-solicitud), el usuario no debe buscar archivos:

- **Ruta completa en el mensaje.** Lista cada recurso listo para cargar y cada archivo de código o página ajustado, con su ruta absoluta, nombre final y peso.
- **Abrir en el Explorador solo los recursos.** Los archivos de código o páginas ajustados no se abren fuera de Kiro: basta con la ruta, porque el usuario los abre desde el editor. Para los recursos (PDF, imágenes, hojas de cálculo), abre el Explorador de Windows con esos archivos seleccionados (`explorer.exe /select,<ruta>`). Si son varios en carpetas distintas, abre una ventana por carpeta. Si el archivo solo existe en el mensaje (código para pegar), no hay nada que abrir.
- **No dupliques el código en el chat.** Si el cambio quedó en un archivo del repositorio, no pegues su contenido en el mensaje: indica qué archivo editaste (ruta completa), sin abrirlo fuera de Kiro. El código solo se muestra en el chat cuando no existe archivo que lo contenga (por ejemplo, un fragmento para pegar en una página que no está en el repositorio).
- Esto se hace sin pedir permiso y en el mismo mensaje en que se entrega el código.

## Qué se le pide al usuario

- Pide solo el recurso que realmente falta: el que la matriz o la solicitud nombra y no está en el repositorio ni en descargas. No pidas lo que ya puedes obtener o generar.
- Pídelo de forma específica: nombre exacto del archivo, para qué pieza es, formato y quién lo entrega si se sabe.
- Si hay varios candidatos en descargas, lista los nombres y pregunta cuál.
- Si falta y no es imprescindible, deja el espacio marcado como pendiente. No inventes enlaces, textos ni imágenes.

## Registro

- Anota en `registro.md` los recursos finales que sustentan la solicitud (`Recursos:`), con su peso, según `ciclo-solicitud`. Los originales pesados no se suben.
