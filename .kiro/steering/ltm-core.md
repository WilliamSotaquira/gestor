---
inclusion: always
---

# LTM CORE — Memoria persistente del proyecto

## Objetivo
Mantener continuidad real entre sesiones. La memoria LTM es la fuente
de referencia para recuperar el historial, decisiones y contexto del proyecto.

## Recuperación obligatoria

Antes de iniciar cualquier tarea sustantiva del proyecto:

1. Consultar ltm/runtime/active-context.json.
2. Consultar ltm/runtime/last-recall.md.
3. Ejecutar:
   python3 ltm/bin/ltm.py health
   python3 ltm/bin/ltm.py sessions --limit 5
   python3 ltm/bin/ltm.py files --limit 10
4. Comprobar la fecha de actualización del contexto.
5. Buscar en LTM los antecedentes relacionados con la tarea actual.
6. Consultar checkpoints y decisiones anteriores cuando sean relevantes.

No repetir consultas innecesarias si el contexto ya está actualizado
y la información necesaria está disponible.

## Reglas de integridad de memoria

- No inventar recuerdos, decisiones ni antecedentes.
- Diferenciar hechos registrados, inferencias y datos pendientes.
- No interpretar un registro estructural como memoria semántica.
- No asumir que un archivo modificado representa una tarea terminada.
- No sustituir decisiones anteriores sin comprobar su contexto.
- Si existe contradicción entre registros, señalarla.
- Nunca presentar información no recuperada como un recuerdo confirmado.

## Captura y consolidación

Cuando se complete una tarea sustantiva:

1. Revisar los cambios y resultados reales.
2. Identificar decisiones, motivos y consecuencias.
3. Registrar conocimientos reutilizables.
4. Identificar asuntos pendientes y próximos pasos.
5. Crear un checkpoint semántico cuando corresponda.
6. Regenerar el contexto de trabajo después de consolidar.

No crear checkpoints vacíos ni duplicar información.

## Organización de memoria

Mantener diferenciadas cuatro categorías:

1. Episódica: sesiones, actividades y acontecimientos.
2. Semántica: conocimientos, decisiones y razones.
3. Trabajo: proyectos activos, avances y pendientes.
4. Persistente: reglas y conocimientos estables.

## Seguridad

- Respetar las reglas de redacción de secretos de LTM.
- No almacenar contraseñas, tokens ni credenciales.
- No volcar archivos JSONL completos en el contexto del agente.
- Utilizar las interfaces CLI existentes.

## Procedimientos

Para operaciones detalladas consultar:
.kiro/steering/ltm-operations.md

Para formatos de almacenamiento consultar:
.kiro/steering/ltm-memory-format.md
