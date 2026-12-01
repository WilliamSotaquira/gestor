---
inclusion: always
---

# Formato de salida ITIL

## Cuándo generar una solicitud ITIL

**No generes la ITIL por tu cuenta.** Cada solicitud nueva (correo, chat de WhatsApp, mensaje reenviado, invitación, resumen de llamada o texto libre) normalmente necesita una ITIL para abrir el caso en la plataforma de servicio. Por eso, al interpretar la solicitud, **sugiérela** como opción (por ejemplo: "¿Genero la ITIL?") y espera la respuesta del usuario. Genérala solo si la acepta o la pide explícitamente.

Si el usuario pega material solo como contexto de una solicitud que ya tiene ITIL, no la sugieras.

## Formato

Al generar una solicitud ITIL (según los prompts en `storage/app/prompts/`):

- Entrega **siempre** el resultado ITIL dentro de un único bloque de código (```) para que sea copiable y pegable directo en el sistema.
- El bloque debe contener **solo** la solicitud ITIL en su formato línea por línea (asunto, descripción, fecha, solicitante, subservicio, enlaces, título de actividad y acciones). Nada más.
- No agregues texto explicativo, encabezados ni comentarios dentro del bloque de código.
- Cualquier aclaración sobre clasificación, entidad o supuestos va **fuera** del bloque (antes o después), nunca dentro.
- Determina la entidad (Movilidad o Culturas) por el contenido; si es ambiguo, pregunta antes de generar.
