---
inclusion: always
---

# Limpieza de archivos temporales

Al cerrar una solicitud, elimina los archivos temporales o de desecho que se generaron durante ella, para no dejar basura en el espacio de trabajo ni en el repositorio.

## Cuándo

Después de guardar el registro de la solicitud (`ciclo-solicitud`) y antes del commit final. Si el usuario cierra la solicitud sin cambios en archivos, también se limpia.

## Qué se elimina

Solo lo que se creó durante esta solicitud y ya no hace falta:

- Informes y borradores de trabajo de los agentes en `.agents/tasks/` (por ejemplo investigaciones, anexos y correos en HTML). Si algo de eso es necesario como respaldo, antes se pasa a `docs/solicitudes/<número de servicio>/recursos/` como archivo liviano.
- Carpetas y archivos temporales de la sesión: `.tmp-*`, `*.tmp`, `*.bak`, copias (`* copy.*`, `copia-*`), borradores (`Untitled-*`, `temp-*`) y salidas de prueba.
- Registros de ejecución (`*.log`) y salidas de compilación que no se versionan, solo si se generaron en esta solicitud.
- Imágenes intermedias (originales sin optimizar, carpetas `_optimizadas-*`) cuando ya existe la versión final.
- Archivos de prueba que el agente creó para verificar algo.

## Qué NO se elimina

- Nada que esté versionado en git y no se haya creado en esta solicitud.
- Cambios sin commitear de otras solicitudes ni archivos del usuario. Si hay dudas sobre quién creó un archivo, no se borra: se lista y se pregunta.
- `node_modules/`, `dist/` y los archivos de memoria (`ltm/`), que tienen su propio manejo.
- Cualquier archivo que el usuario haya pedido conservar.

## Cómo

1. Revisa `git status --short` y las carpetas de trabajo para identificar lo generado en esta solicitud.
2. Muestra al usuario la lista de lo que vas a borrar, con ruta y peso, en un solo mensaje.
3. Borra solo lo que quedó en la lista y confirma lo eliminado. Si un archivo está abierto en otro proceso y no se puede borrar, indícalo y deja la ruta para que el usuario lo elimine.
4. Verifica con `git status --short` que no quedaron temporales sin versionar creados por esta solicitud.

No pidas confirmación aparte para los archivos que sin duda se crearon durante esta solicitud (en `.agents/`, `.tmp-*`, o intermedios sin versionar como imágenes optimizadas ya publicadas en el gestor de contenidos); bórralos y repórtalo en el mismo mensaje del commit. Solo pregunta si hay dudas sobre quién creó un archivo o si estaba versionado.
