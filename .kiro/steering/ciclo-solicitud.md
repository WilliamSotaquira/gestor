---
inclusion: always
---

# Ciclo de una solicitud

Toda solicitud (correo, llamada, WhatsApp) sigue el mismo ciclo. Cambia la complejidad, no las fases. Cada conversación atiende una sola solicitud.

## Fases

1. **Interpretar.** El usuario pega la solicitud. Identifica entidad (Movilidad o Culturas), plataforma de publicación (Drupal o SharePoint), solicitante y dependencia, fecha del correo, y qué se pide en concreto. Si algo cambia el alcance, pregunta antes de seguir.
2. **ITIL (automática).** Genérala sin preguntar, junto con la interpretación, siguiendo `itil-output-format`. Es el primer entregable: el usuario la usa para abrir el caso en la plataforma de servicio.
3. **Número de servicio (obligatorio).** Lo entrega el usuario después de abrir el caso con la ITIL. No lo pidas antes de entregar la ITIL. Es la clave que ordena todo lo relacionado con la solicitud: nombre de la conversación, texto del historial y commit. Sin él no entregues el texto del historial, no pidas la confirmación de publicación ni hagas el commit: pídelo de nuevo. No inventes, deduzcas ni completes el prefijo: varía entre solicitudes y no es fijo por entidad. Usa el número exactamente como lo pegue el usuario y renombra la conversación al recibirlo.
4. **Ubicar y responder.** Busca la página en `sites/<entidad>/cms/` (y, en Culturas, también en `sites/culturas/landings/`). Si no existe en el repositorio (varias páginas de Movilidad viven solo en Drupal), pide de entrada el HTML vigente y créalo con ese contenido como migración, no como vista nueva. Haz el cambio directamente, sin workflow, salvo que la tarea sea grande.
5. **Entregar código y texto del historial, juntos.** El usuario reemplaza el código en SharePoint o Drupal y pega el texto del historial al publicar. Sin ese texto no puede publicar, así que entrégalo siempre en el mismo mensaje que el código y **antes** de pedir la confirmación de publicación. En ese mismo mensaje da la ruta completa de cada recurso y archivo ajustado y abre solo los recursos en el Explorador (el código se abre desde Kiro), sin repetir en el chat el código que ya está en un archivo del repositorio: solo indica qué archivo editaste (ver `recursos-de-solicitud`, "Acceso rápido a lo que se entrega"). Formato del texto, breve:
   `<número de servicio> | <pestaña o sección> > <bloque>: <cambio>. Solicitado por <nombre> (<dependencia>).`
6. **Confirmación de publicación.** Solo después de entregar el código y el texto del historial, pregunta si el cambio ya quedó publicado.
7. **Correo de confirmación al solicitante (opcional).** Ofrécelo como opción tras la confirmación de publicación, con todas las actividades realizadas. No siempre se hace desde aquí; no lo generes sin que el usuario lo acepte o lo pida.
8. **Cierre en la plataforma de servicio.** Lo hace el usuario (evidencia y respuesta del caso).
9. **Versionar.** Solo cuando el usuario indique de forma explícita cerrar la solicitud (por ejemplo "cierra la solicitud"). Que el caso esté publicado, confirmado o cerrado en la plataforma de servicio no basta: no hagas registro, limpieza, commit ni push por tu cuenta ni los ofrezcas como paso automático. Una vez el usuario da esa indicación, **sin pedir confirmaciones intermedias** (ni para la limpieza, ni para el commit, ni para el push): crea el registro de la solicitud (ver "Registro de la solicitud"), limpia los archivos temporales (`limpieza-temporales`), haz commit y haz push. El commit incluye siempre ese registro, además de los archivos modificados. El mensaje del commit sigue la convención del repositorio e incluye el número de servicio al final: `<tipo>: <descripción> (<número de servicio>)`. El push se hace directamente a la rama actual (por ejemplo `git push origin main`), **sin pedir confirmación**, y nunca con `--force`. Informa en un solo mensaje lo limpiado, el commit y el resultado del push, con la lista de commits subidos (`git log origin/<rama>..<rama> --oneline` antes del push). Si un push queda mal, se corrige después con un commit nuevo o, si el usuario lo pide, revirtiéndolo. Si el entorno bloquea el push, muestra el mensaje y deja el comando para que el usuario lo ejecute.

## Clasificación de la solicitud (ruta)

Al interpretar, y antes de generar la ITIL, declara la ruta en una línea:
`Ruta: <letra> — hará: <fases>; omite: <fases>.`
Las rutas y sus fases son una guía, no un guion fijo.

| Ruta | Cuándo | Corre | Omite |
|---|---|---|---|
| A. Sin acción en el portal | Consulta, reunión, respuesta, trámite o informativa. No nombra página ni archivo. | ITIL, número, respuesta, registro | Ubicar, código, historial, recursos, verificación |
| B. Directa en el gestor | Cambio puntual de texto que el usuario pega en el gestor. Sin archivo ni estructura nueva. | ITIL, número, texto ajustado listo para pegar, texto del historial, registro | Archivos del repositorio, recursos, validadores |
| C. Página o código | Vista nueva, landing, o cambio de estructura de una página. | Ciclo completo | Fase de recursos si no hay archivos |
| D. Recurso en página existente | Adjunto (PDF, Excel, imagen) más una página y una posición. | Ciclo completo, con insumos y verificación de URL | Nada |
| E. Sin procesamiento | Solo enterado, copia, ya resuelta o sin insumos para atenderla. | ITIL, número, registro con el motivo | Todo lo demás |

Cómo clasificar: ¿hay adjunto y de qué tipo real?, ¿nombra una página y existe en el repositorio?, ¿el cambio es de texto, estructura o archivo?, ¿lo resuelve el usuario directo en el gestor?

Reglas:
- La ruta se informa siempre. Se pide confirmación solo si las señales son ambiguas (por ejemplo, el correo y una captura dicen cosas distintas).
- Si en el camino la solicitud cambia de ruta (una B que exige estructura pasa a C), avisa en una línea y retoma las fases que falten.
- En B, el texto ajustado se entrega para pegar en el gestor y, si el cambio afecta el historial, se entrega el texto del historial de cada registro afectado.
- El registro anota la ruta aplicada (`Ruta:`).
- Las rutas se validan en solicitudes reales: si una no cuadra, se anota en el registro (`Observación de ruta:`) para ajustarla después.
## Solicitudes sin desarrollo

Si la solicitud se resuelve sin cambiar archivos del repositorio (una consulta, una aclaración, una respuesta, un trámite), el ciclo se acorta:

- Se mantienen: interpretar, ITIL automática, número de servicio, la respuesta para el solicitante y el cierre del caso en la plataforma de servicio.
- El texto del historial del gestor de contenidos solo se entrega si hubo un cambio publicado.
- **El commit es solo el registro de la solicitud** (ver "Registro de la solicitud") y se hace únicamente cuando el usuario indique cerrar la solicitud. No se hace un commit vacío. El push sigue la misma regla: directo, sin confirmación previa.
- Si en el camino surge un cambio de archivos, la solicitud pasa al ciclo completo.
- Al cerrar el caso (registro, commit y push hechos), marca la conversación como completada.

## Solicitudes pausadas

Una solicitud puede quedar en pausa (pausado, suspendido, aplazado u otro estado que indique el usuario) a la espera de insumos o decisiones. No debe quedar en el olvido.

- **Estado:** lo da el usuario, en texto libre. Se anota en una línea `Estado:` del `registro.md`, justo después de `Servicio:`. Es un campo opcional del registro: solo existe mientras la solicitud está pausada.
- **Número de servicio al pausar:** el registro, el índice y el commit exigen el número. Si el usuario pausa antes de tenerlo, pídeselo (recuerda que nace al abrir el caso con la ITIL) y no crees el registro ni el commit hasta recibirlo. No inventes uno provisional. `docs/solicitudes/<número>/registro.md` con lo que haya (solicitud original completa y `Pendientes:` con lo que falta y de quién).
- **Registro al pausar:** se crea `docs/solicitudes/<número>/registro.md` con lo que haya (solicitud original completa y `Pendientes:` con lo que falta y de quién).
- **Índice:** `docs/solicitudes/pendientes.md`, una línea por solicitud abierta: `<número> | <estado> | <fecha de pausa> | <qué falta>`.
- **Motivo de la pausa:** al pausar, entrega al usuario en un párrafo muy breve (dos o tres frases) el motivo de la pausa: qué se pidió, por qué queda en pausa y qué falta para retomarla. Si el usuario no ha dado el motivo y no se deduce de la conversación, pídeselo antes de crear el registro y no lo inventes. Se da en el mismo mensaje en que se informa el commit del registro.
- **Commit al pausar:** solo el registro y el índice, con `docs: registrar solicitud pendiente (<número>)`. No incluye cambios de código a medias, que quedan sin commitear hasta el cierre. El push se hace directo, sin confirmación previa.
- **Retomar:** el usuario da el número de servicio; se lee el `registro.md` y se continúa desde `Pendientes:`. Al cerrar, se quita la línea de `pendientes.md`, se quita o actualiza `Estado:` y se completa el registro con lo resuelto (`Respuesta:`, `Cambios en archivos:`, `Pendientes:`) y se sigue con el ciclo normal (limpieza, commit `<tipo>: <descripción> (<número>)` y push).
- **Consulta:** si el usuario pregunta por pendientes, se lee `pendientes.md`. Al iniciar una conversación nueva con pendientes abiertas, se recuerda una sola vez.
- **Conversación:** se deja con el título `<número> | <Entidad> | <tema corto>` y estado "esperando al usuario", sin marcarla como completada.

## Registro de la solicitud

Toda solicitud deja un archivo de texto que conserva la solicitud completa y un resumen de lo atendido. Es el commit mínimo de cualquier solicitud: en una solicitud sin desarrollo es lo único que se versiona, y en una con desarrollo va en el mismo commit que los archivos modificados.

- **Ruta:** carpeta `docs/solicitudes/<número de servicio>/` con el archivo `registro.md` y, solo si hacen falta, una subcarpeta `recursos/`. Usa el número exactamente como lo dio el usuario.
- **Cuándo se crea:** cuando el usuario indique cerrar la solicitud, antes del commit. Si el usuario lo pide antes, se crea con lo que haya y se completa después.
- **Formato de `registro.md`:** Markdown liviano. Los campos de abajo van como lista, un campo por línea, y la solicitud original en una sección `## Solicitud original`. El texto original se pega tal cual, sin darle formato. No hay límite de líneas: el registro debe quedar completo, sin recortar ni escatimar.
- **Solicitud original.** Todo lo que el usuario comparte como solicitud queda clasificado como solicitud y se guarda completo, sea cual sea su forma: un correo, una cadena de correos, un chat de WhatsApp, un mensaje reenviado, una invitación, el resumen de una llamada o texto libre. Copia el texto tal como lo pegó el usuario, sin reescribirlo ni resumirlo: remitente, destinatarios, fecha, asunto y cuerpo cuando existan. Si hay varios mensajes, inclúyelos todos, en orden, del más antiguo al más reciente. Solo se puede omitir lo claramente repetido: firmas y avisos legales idénticos, y mensajes citados que ya aparecen enteros más arriba en la misma cadena. En caso de duda, conserva. Si la solicitud llegó como imagen o archivo adjunto, transcribe todo su contenido en texto y no guardes el archivo, salvo que sea necesario (ver recursos).
- **Conversación posterior.** Además de la solicitud original, registra en `Respuesta:` y `Pendientes:` lo que se resolvió o decidió con el usuario en la conversación, con el detalle suficiente para reconstruirlo (decisiones, criterios acordados, datos confirmados).
- **Contenido**, un campo por línea:
  - `Servicio:` número de servicio.
  - `Estado:` solo si la solicitud está pausada (ver "Solicitudes pausadas"); se quita o actualiza al cerrar.
  - `Entidad:` Movilidad o Culturas.
  - `Ruta:` letra de la ruta aplicada (ver "Clasificación de la solicitud"), y `Observación de ruta:` solo si la ruta no cuadró.
  - `Solicitante:` nombre y dependencia.
  - `Fecha:` fecha de la solicitud.
  - `Tipo de solicitud:` correo, cadena de correos, chat, llamada, mensaje reenviado, invitación o texto libre.
  - `Solicitud:` qué se pidió, con el detalle necesario para entenderlo sin abrir el texto original.
  - `Respuesta:` qué se entregó o decidió, y por qué canal (correo, plataforma de servicio).
  - `Cambios en archivos:` rutas modificadas, o "ninguno".
  - `Pendientes:` lo que quedó por confirmar, o "ninguno".
  - `Recursos:` archivos de `recursos/` con su peso, o "ninguno".
- **No incluyas** contraseñas, tokens, correos personales ni datos de terceros que no sean necesarios. Si la respuesta incluyó un documento largo (inventarios, tablas), guárdalo en `recursos/` como texto liviano y anótalo en `Recursos:`.
- **Recursos de respaldo.** Guarda en `recursos/` los archivos necesarios para entender o sustentar la solicitud: el documento entregado (inventario, anexo, respuesta) o la evidencia clave. Solo los necesarios, siempre ligeros y optimizados:
  - Prefiere texto (`.md`, `.txt`, `.csv`, `.html`). El correo o chat recibido no va en `recursos/`: va dentro de `registro.md`, en `Solicitud original:`.
  - Imágenes optimizadas (WebP o JPG comprimido, ancho máximo 1600 px). Procura que cada una pese menos de 300 KB.
  - PDF solo si es el documento oficial y no pasa de 1 MB; si no, guarda su texto.
  - Peso total de `recursos/` por solicitud: idealmente menos de 1 MB, y nunca más de 5 MB. Si no cabe, guarda una versión resumida y anota en `registro.md` dónde está el original.
  - No subas videos, comprimidos (`.zip`, `.7z`), hojas de cálculo grandes ni copias de contenido que ya está en el repositorio. Tampoco archivos con credenciales o datos personales innecesarios.
  - Comprueba el peso antes del commit y lista los recursos en `registro.md`.
- **Commit:** el mensaje sigue la convención del repositorio. Para una solicitud sin desarrollo usa `docs: registrar solicitud (<número de servicio>)`.

## Cambios sin explicar

Antes de modificar código, reglas o contenido, explica al usuario en qué consiste el ajuste y por qué, y espera su aprobación. Aplica también a correcciones que detectes tú durante la solicitud. No aplica a lo que este ciclo ya manda hacer sin preguntar: el registro, la limpieza, el commit y el push del cierre. Si hay cambios sin commitear que no son de esta solicitud, no los toques.

## Nombre de la conversación

Nombra cada conversación al interpretar la solicitud, con este formato:

`<Entidad> | <tema corto>`

Ejemplo: `Movilidad | PQRSD petición anónima`.

Cuando el usuario dé el número de servicio, antepónselo: `<número> | <Entidad> | <tema corto>`. Al cerrar el ciclo (commit y push hechos), marca la conversación como completada.

## Reglas relacionadas

- Una página que se incorpora al repositorio desde Drupal o SharePoint con su contenido vigente no cuenta como vista nueva para `vistas-vacias`.
- Evita la palabra "CMS" en textos de cara al usuario (`terminologia-contenido`).

