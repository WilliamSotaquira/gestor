---
inclusion: always
---

# Formato de salida ITIL

## Cuándo generar una solicitud ITIL

Cada solicitud nueva (correo, chat de WhatsApp, mensaje reenviado, invitación, resumen de llamada o texto libre) necesita una ITIL para abrir el caso en la plataforma de servicio. **Genérala automáticamente** al interpretar la solicitud, sin preguntar antes. Es el primer entregable: el número de servicio nace de abrir el caso con esta ITIL, por eso no se pide antes.

Si el usuario pega material solo como contexto de una solicitud que ya tiene ITIL, no la generes de nuevo.

## Formato

Al generar una solicitud ITIL (según los prompts en `storage/app/prompts/`):

- Entrega **siempre** el resultado ITIL dentro de un único bloque de código (```) para que sea copiable y pegable directo en el sistema.
- El bloque debe contener **solo** la solicitud ITIL en su formato línea por línea (asunto, descripción, fecha, solicitante, subservicio, enlaces, título de actividad y acciones). Nada más.
- No agregues texto explicativo, encabezados ni comentarios dentro del bloque de código.
- Cualquier aclaración sobre clasificación, entidad o supuestos va **fuera** del bloque (antes o después), nunca dentro.
- Esta regla manda en el chat: aunque `storage/app/prompts/itil-*.txt` diga «no uses bloques de código» (eso es para la salida de la aplicación), aquí la ITIL se entrega siempre en un bloque de código.
- Esta regla manda en el chat: aunque `storage/app/prompts/itil-*.txt` diga «no uses bloques de código» (eso es para la salida de la aplicación), aquí la ITIL se entrega siempre en un bloque de código.
- Hay un prompt por entidad: `itil-mincultura.txt` (Culturas) e `itil-movilidad.txt` (Movilidad). Ese archivo es la fuente de verdad del catálogo de subservicios y del formato, y cambia cuando cambian los contratos. Léelo completo cada vez que generes una ITIL; no te apoyes en versiones anteriores ni en lo que recuerdes de él.
- Determina la entidad (Movilidad o Culturas) por el contenido; si es ambiguo, pregunta antes de generar.

