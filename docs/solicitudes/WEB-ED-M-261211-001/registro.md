# WEB-ED-M-261211-001

- Servicio: WEB-ED-M-261211-001
- Entidad: Movilidad
- Solicitante: Nancy Gómez Cañón (Oficina Asesora de Comunicaciones y Cultura para la Movilidad, OACCM)
- Fecha: 11/12/2026
- Tipo de solicitud: chat (WhatsApp)
- Solicitud: Ajustar la landing `plan-navidad` (sitio Navidad con Prudencia) con los textos y fechas del documento "Micrositio Navidad" (Drive). Cargar tres imágenes: QR del taxi (bloque Taxis), Tintatón y Confiésale a Prudencia. Usar íconos para Salida de patios, Centro de Conciliación y Patios y grúas. Retirar las actividades y acciones que no están en el documento: Parche con Prudencia, Moviparque, Brindis por la vida, Personal en vía y Operativos de control. Dejar visibles Tintatón (9 dic), Ciclovía nocturna y Registratón (10 dic) aunque la fecha ya pasó o es el día de la solicitud. Dejar los años y los días de la semana como están. Perfiles de Recomendaciones en infinitivo. Quitar "Elija cómo se mueve usted." porque no está en el documento. Escribir "tullave". Publicar el mismo día. Los banners se entregan en otra actividad, bajo otra solicitud.
- Respuesta: Se actualizó `index.html` de la landing y se publicó en Drupal; el solicitante confirmó que los cambios funcionan correctamente. Cambios hechos: textos alineados al documento (perfiles en infinitivo, pestaña "Usuarios de transporte público", "tullave", sin la frase "Elija cómo se mueve usted."); imágenes optimizadas a WebP (66, 69 y 77 KB) y subidas a Drupal por el usuario (`/sites/default/files/micrositios/assets/2026-12-11/`); retiro de las cinco actividades y acciones; íconos del CDN GOV.CO para Salida de patios, Centro de Conciliación y Patios y grúas. A petición posterior del usuario: el párrafo de verificación del taxi pasó de "Si no está el código QR, verificar el servicio a través de Mi Movilidad a un Clic" a "Consulta la información del taxi y de su conductor en Mi Movilidad a un Clic", con enlace, porque la condición contradecía el objetivo de la página. Se redujo el espacio en blanco de las tarjetas de Transporte público (`align-items: start` en `.pn-bloques`). Los íconos nuevos se pusieron dentro del mismo círculo con fondo (`.pn-accion__icono`) que usan las demás tarjetas de Acciones. Ajuste final, a pedido de Nancy Gómez Cañón porque la foto "queda descuadrada": se retiró la foto del QR del bloque Taxis (y su regla `.pn-bloque__img`), y se quitó `align-items: start` de `.pn-bloques` para que las tarjetas Transporte público y Taxis tengan la misma altura y se ajusten al contenido. Canal: texto del historial en Drupal y caso en la plataforma de servicio.
- Cambios en archivos: `sites/movilidad/landings/plan-navidad/index.html`
- Pendientes: ninguno. Aviso: `npm run lint:a11y` sobre la landing reportó un hallazgo moderado, "Ensure all page content is contained by landmarks" (estructura de la página, no del contenido). No se comprobó si ya existía antes de esta solicitud.
- Recursos: ninguno

## Solicitud original

[12:28 p. m., 10/12/2026] Nancy Gómez Cañón - Nany: Las fotos te las puedo pasar a ti o toca a diseño??

[12:28 p. m., 10/12/2026] William Sotaquirá: Nany a mi

[12:29 p. m., 10/12/2026] Nancy Gómez Cañón - Nany: Textos, dejar los que están en el drive

[12:29 p. m., 10/12/2026] Nancy Gómez Cañón - Nany: Fechas, dejar las que están en el drive

[12:29 p. m., 10/12/2026] Nancy Gómez Cañón - Nany: Todas las actividades tienen fechas

[12:30 p. m., 10/12/2026] Nancy Gómez Cañón - Nany: Hola Nany, buen día. Ya cargué en el sitio de Navidad con Prudencia los textos que me enviaste. Para terminarlo necesito que me confirmes lo siguiente:

Material que falta

Foto del código QR del taxi, para el bloque de Taxis.

Imagen para las actividades Tintatón y Confiésale a Prudencia.

Icono o imagen para Salida de patios, Centro de Conciliación y Patios y grúas.

Actividades y acciones que están en el sitio pero no en tu texto

¿Se quedan o se retiran? Si se quedan, necesito el texto de cada una:

Actividades: Parche con Prudencia, Moviparque y Brindis por la vida.

Acciones: Personal en vía y Operativos de control.

Fechas

Hoy es 10 de diciembre. Tintatón (9 de diciembre) ya pasó, y Ciclovía nocturna y Registratón son hoy. ¿Las dejamos visibles o las

Usar

[12:30 p. m., 10/12/2026] Nancy Gómez Cañón - Nany: 9. Reviso bien y te confirmo

[12:30 p. m., 10/12/2026] Nancy Gómez Cañón - Nany: tullave

[9:52 a. m., 11/12/2026] Nancy Gómez Cañón - Nany: Will}

[9:52 a. m., 11/12/2026] Nancy Gómez Cañón - Nany: Holiii

[9:53 a. m., 11/12/2026] Nancy Gómez Cañón - Nany: Pero tal vez no fui tan clara

[9:53 a. m., 11/12/2026] Nancy Gómez Cañón - Nany: Te paso para mayor precisión:

Material que falta

1. Foto del código QR del taxi, para el bloque de Taxis. https://drive.google.com/file/d/1BOQmHso6-iHJz2HWxYVLRgK6cstffT-w/view?usp=sharing

2. Imagen para las actividades Tintatón y Confiésale a Prudencia. https://drive.google.com/file/d/1irVEx-lnKXrvT3NM-2qN-H3tGMnXmkSj/view?usp=sharing Tintatón: https://drive.google.com/file/d/1k4AoeOxA376xjKWcUXbguizuooSKZ-qf/view?usp=sharing

3. Icono o imagen para Salida de patios, Centro de Conciliación y Patios y grúas.

Actividades y acciones que están en el sitio pero no en tu texto Todas se quitan

4. ¿Se quedan o se retiran? Si se quedan, necesito el texto de cada una:

* Actividades: Parche con Prudencia, Moviparque y Brindis por la vida.

* Acciones: Personal en vía y Operativos de control.

Fechas

5. Hoy es 10 de diciembre. Tintatón (9 de diciembre) ya pasó, y Ciclovía nocturna y Registratón son hoy. ¿Las dejamos visibles o las retiramos? Dejarlas

Ajustes en el texto

6. Centros de Servicios: a las fechas de diciembre y enero no les pusiste el año. ¿Son 2026 y 2027, como en VUS? como están

7. Algunas fechas no tienen día de la semana (Registro bici comercios, Presentación en novenas y Centros de Servicios). ¿Lo agregamos o las dejamos así? Como están

8. En los perfiles de Recomendaciones tu texto usa infinitivo ("Usar los pasos seguros") y el sitio usa imperativo ("Use los pasos seguros"). ¿Cuál dejamos? Infinitivo

9. En el sitio aparece "Elija cómo se mueve usted." en la introducción de Recomendaciones y no está en tu texto. ¿Se queda o se quita?como está en el drive

10. ¿"TuLlave" o "tullave"? Hoy el sitio dice "TuLlave". tullave

[9:53 a. m., 11/12/2026] Nancy Gómez Cañón - Nany: La idea es que eso ya quede hoy al aire, te voy a pasar los banner

[9:56 a. m., 11/12/2026] William Sotaquirá: Hola Nany

[9:56 a. m., 11/12/2026] William Sotaquirá: Listo ya lo priorizo

[9:58 a. m., 11/12/2026] Nancy Gómez Cañón - Nany: Gracias!!!

## Conversación posterior

- Imágenes entregadas como archivos locales por el usuario: QR del taxi, Tintatón y Confiésale a Prudencia. Los banners van en otra actividad, bajo otra solicitud.
- Íconos de Salida de patios, Centro de Conciliación y Patios y grúas: usar los del CDN GOV.CO.
- Documento "Micrositio Navidad" (Drive): fuente de verdad de textos y fechas. Su contenido quedó implementado en `index.html`.
- Personal en vía y Operativos de control se retiran junto con Parche con Prudencia, Moviparque y Brindis por la vida.
- Ajuste solicitado en la revisión: el párrafo "Si no está el código QR…" no debía quedar con esa redacción porque va en contra del objetivo de la página y genera dudas; se debe disponer del enlace. El espacio de Transporte público era demasiado grande.
- Tercer ajuste (mismo número de servicio, publicado y confirmado por el usuario): Nancy respondió "mejor sin la foto de taxis, eso queda descuadrado" y pidió eliminarla. El usuario pidió además que las tarjetas Transporte público y Taxis queden con la misma altura y sean flexibles.
- Segundo ajuste: los íconos agregados no estaban dentro del contenido redondo con fondo que tienen los demás.
- Dependencia de la solicitante para el historial: OACCM, Oficina Asesora de Comunicaciones y Cultura para la Movilidad.
- El usuario confirmó la publicación y el funcionamiento correcto, aceptó el correo de confirmación y cerró el caso en la plataforma de servicio.
