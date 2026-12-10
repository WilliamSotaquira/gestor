---
inclusion: always
---

# Ciclo de una solicitud

Toda solicitud (correo, llamada, WhatsApp) sigue el mismo ciclo. Cambia la complejidad, no las fases. Cada conversación atiende una sola solicitud.

## Fases

1. **Interpretar.** El usuario pega la solicitud. Identifica entidad (Movilidad o Culturas), plataforma de publicación (Drupal o SharePoint), solicitante y dependencia, fecha del correo, y qué se pide en concreto. Si algo cambia el alcance, pregunta antes de seguir.
2. **ITIL (automática).** Genérala sin preguntar, junto con la interpretación, siguiendo `itil-output-format`. Es el primer entregable: el usuario la usa para abrir el caso en la plataforma de servicio.
3. **Número de servicio (obligatorio).** Lo entrega el usuario después de abrir el caso con la ITIL. No lo pidas antes de entregar la ITIL. Es la clave que ordena todo lo relacionado con la solicitud: nombre de la conversación, texto del historial y commit. Sin él no entregues el texto del historial, no pidas la confirmación de publicación ni hagas el commit: pídelo de nuevo. No inventes, deduzcas ni completes el prefijo: varía entre solicitudes y no es fijo por entidad. Usa el número exactamente como lo pegue el usuario y renombra la conversación al recibirlo.
4. **Ubicar y responder.** Busca la página en `sites/<entidad>/cms/`. Si no existe en el repositorio (varias páginas de Movilidad viven solo en Drupal), pide de entrada el HTML vigente y créalo con ese contenido como migración, no como vista nueva. Haz el cambio directamente, sin workflow, salvo que la tarea sea grande.
5. **Entregar código y texto del historial, juntos.** El usuario reemplaza el código en SharePoint o Drupal y pega el texto del historial al publicar. Sin ese texto no puede publicar, así que entrégalo siempre en el mismo mensaje que el código y **antes** de pedir la confirmación de publicación. Formato del texto, breve:
   `<número de servicio> | <pestaña o sección> > <bloque>: <cambio>. Solicitado por <nombre> (<dependencia>).`
6. **Confirmación de publicación.** Solo después de entregar el código y el texto del historial, pregunta si el cambio ya quedó publicado.
7. **Correo de confirmación al solicitante (opcional).** Ofrécelo como opción tras la confirmación de publicación, con todas las actividades realizadas. No siempre se hace desde aquí; no lo generes sin que el usuario lo acepte o lo pida.
8. **Cierre en la plataforma de servicio.** Lo hace el usuario (evidencia y respuesta del caso).
9. **Versionar.** Solo tras el cierre del caso: commit. El mensaje del commit sigue la convención del repositorio e incluye el número de servicio al final: `<tipo>: <descripción> (<número de servicio>)`. Después del commit, el push puede hacerlo el agente, pero **siempre con confirmación previa del usuario**, para no subir versiones de más ni acumular cargas innecesarias. Antes de pedirla, muestra la rama, el comando exacto (por ejemplo `git push origin main`) y la lista de commits que se subirían (`git log origin/<rama>..<rama> --oneline`), marcando los que no pertenecen a la solicitud actual. Sin un "sí" explícito no hagas push. Si el entorno bloquea el push, muestra el mensaje y deja el comando para que el usuario lo ejecute.
## Solicitudes sin desarrollo

Si la solicitud se resuelve sin cambiar archivos del repositorio (una consulta, una aclaración, una respuesta, un trámite), el ciclo se acorta:

- Se mantienen: interpretar, ITIL automática, número de servicio, la respuesta para el solicitante y el cierre del caso en la plataforma de servicio.
- El texto del historial del gestor de contenidos solo se entrega si hubo un cambio publicado.
- **No hay commit ni push.** Un commit vacío no aporta trazabilidad y ensucia el historial. La trazabilidad queda en la plataforma de servicio, con el número de servicio.
- Si en el camino surge un cambio de archivos, la solicitud pasa al ciclo completo.
- Al cerrar el caso, marca la conversación como completada.

## Nombre de la conversación

Nombra cada conversación al interpretar la solicitud, con este formato:

`<Entidad> | <tema corto>`

Ejemplo: `Movilidad | PQRSD petición anónima`.

Cuando el usuario dé el número de servicio, antepónselo: `<número> | <Entidad> | <tema corto>`. Al cerrar el ciclo (commit hecho), marca la conversación como completada.

## Reglas relacionadas

- Una página que se incorpora al repositorio desde Drupal o SharePoint con su contenido vigente no cuenta como vista nueva para `vistas-vacias`.
- Evita la palabra "CMS" en textos de cara al usuario (`terminologia-contenido`).

