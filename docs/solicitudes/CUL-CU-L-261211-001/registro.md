# CUL-CU-L-261211-001
- Servicio: CUL-CU-L-261211-001
- Estado: cerrada (2026-12-19). Se reabrió el mismo día por el Ajuste 1 (fotografías de los banners, pedido de Juan Martín Martín Camargo), que quedó publicado y verificado; el usuario la marcó como cerrada en la plataforma de servicio.
- Entidad: Culturas
- Solicitante: Diana Cristina Vargas Quintero (Dirección de Estrategia, Desarrollo y Emprendimiento, DEDE). Solicitud de aprobación de diseño de Alicia Jiménez Mantilla (Grupo Divulgación y Prensa) y matriz de call to action de María José Silva Zanna.
- Fecha: correos del 3, 7 y 9 de diciembre de 2026; caso abierto el 2026-12-11
- Tipo de solicitud: cadena de correos
- Proyecto: asociada al proyecto del Observatorio (actualización que llega desde los documentos). Se vincula a ese proyecto en la plataforma de servicio.
- Subservicio ITIL: Gestión de Secciones Especiales y Campañas
- Solicitud: ajustar la landing del Observatorio (`sites/culturas/landings/observatorio`). (1) Vista más infográfica, con cifras grandes y enlaces desde las piezas, en vez de la estructura repetida título-descripción-botón. (2) Investigaciones, solo: Economías de la fiesta (con portada), Actualización de la Encuesta de Consumo Cultural, Emprendimientos culturales, Territorios Bioculturales (revisar el título), Churo cósmico, Cartografía de saberes; se elimina "Casos de estudio piloto". (3) Publicaciones: Cuadernillo de financiación (con portada), Cuadernillo de propiedad intelectual (con portada), Tierra de aguas (con portada), FARO (sin portadas). (4) Retirar: Documento de Escuelas Taller, Diversidad biocultural en el río Magdalena, Turismo cultural y comunitario, Coca, Estación de la Sabana, Revista La Abundancia, y el apartado de la revista de la Red Nacional de Observatorios con la sección de artículos, diagnósticos, entrevistas y su descripción. (5) Estímulos pasa al Repositorio y deja de ser apartado individual. (6) Aplicar los call to action de la hoja adicional del Excel `2026_10_08_Matriz_Montaje_Micrositio_Observatorio.xlsx`.
- Respuesta: las cinco vistas del micrositio (Inicio, Mediciones, Publicaciones, Investigaciones y Repositorio) quedaron publicadas como .aspx en la biblioteca Paginas del sitio del Observatorio, con 29 PDF cargados y enlazados, siguiendo los diseños de Wilson Estrada. Se verificó por HTTP: 5 de 5 páginas con 200 y UTF-8, 45 imágenes, 29 PDF y los enlaces del menú (también desde la raíz del sitio). Respuesta al solicitante por correo a Alicia Jiménez, con el documento de validación `validacion-entrega-observatorio.xlsx` (borrador en `correo-entrega-area.md`).
- Cambios en archivos: `sites/culturas/landings/observatorio/` (inicio.html, mediciones.html, publicaciones.html, investigaciones.html y repositorio.html nuevas; versiones anteriores renombradas con sufijo `-antiguo`; `partials/header.html` y `footer.html`; imágenes nuevas en `assets/img/`); `vite.config.js` (ruta principal a inicio.html); `.kiro/steering/recursos-de-solicitud.md` (regla nueva sobre recursos); y en `docs/solicitudes/CUL-CU-L-261211-001/`: plan-por-pagina.md, recursos-a-cargar.md, guia-de-publicacion.md, preparar-publicacion.py, correo-entrega-area.md, correo-solicitud-insumos.md, anexo-rutas-entrega.md y validacion-entrega-observatorio.xlsx.
- Pendientes: del área (ver hoja Novedades del Excel y `correo-entrega-area.md`): cuadernillos 1 a 4 de Territorios Bioculturales; enlace del tablero de la Cuenta Satélite; enlace del Autodiagnóstico para Fiestas y textos de las fichas de la Encuesta de Consumo Cultural y de Emprendimientos culturales; contenido de la tarjeta "Resultados de los estímulos"; enlace de "Ver todos los mapas"; fuente y año de las cifras del Home; año del cuadernillo de la Encuesta (matriz 2025, portada 2026); créditos de la guía de Propiedad Intelectual; reposición de "Trabajo en red" y de las Investigaciones del Repositorio; destino de los botones "Consulta más" y del banner de Investigaciones; título y botones del banner del Home; revisión de las versiones web de Tierra de aguas y del bocadillo; versiones accesibles de los PDF. Del usuario: enviar el correo de entrega al área y decidir si se ocultan los botones sin enlace en producción. Se atienden en una solicitud nueva cuando el área responda.
- Decisiones del usuario (2026-12-17), sobre la matriz nueva (recursos/matriz-v2): (1) La Abundancia se conserva en Repositorio con visualización discreta; los 6 mapas van en Publicaciones; los botones de las fichas de Investigaciones apuntan provisionalmente al Repositorio; "Trabajo en red" queda retirado. (2) FARO: se cargan todas las ediciones más la 15. (3) Propiedad Intelectual: enlace al PDF. (4) Banner de Investigaciones sin cambios, solo baja el documento de Escuelas Taller. (5) Los textos se basan en la hoja Call to action.
- Puntos por confirmar con el área (Divulgación y Prensa / DEDE): "Trabajo en red" (Red Nacional e Internacional) en Repositorio, retirado según el correo del 7 de diciembre y conservado en la matriz nueva; botones del banner de Investigaciones (la matriz nueva solo trae "Economías de la Fiesta"); destino de los botones "Consulta más sobre…" de Investigaciones; Territorios Bioculturales en Publicaciones y Repositorio (matriz nueva) frente a solo Investigaciones (correo); nombre de la guía de financiación (matriz: "Fuentes de Financiación"; correo: "Cuadernillo de financiación"; documento: "¡Sí hay recursos 2.0!"); año del cuadernillo de la Encuesta de Consumo Cultural (matriz: 2025; portada del PDF: 2026); tres PDF de Estímulos 2022–2023 (jutes, KIRIGAI y bocadillo) que no se tenían: el área los entregó el 2026-12-18 y ya están recibidos; peso de la guía Tierra de aguas (original de 84 MB; se sube la versión web de 35 MB, que conviene revisar completa).
- Recursos: `recursos/matriz` y `recursos/matriz-v2` (hojas de la matriz de montaje en CSV, 14 archivos), `recursos/referencia-pie-govco.md`, `recursos/auditoria-assets.md`, `recursos/inventario-enlaces-documentos.md` y `.csv`, `recursos/matriz-v2-diferencias.md`. Total aproximado: 252 KB. Los diseños de referencia (PDF y SVG de escritorio y móvil, unos 110 MB) no se versionan; quedan en `recursos/visualizaciones/` solo en el equipo local. Los 29 PDF publicados están en el servidor del portal y sus rutas en `anexo-rutas-entrega.md`. Ajuste 1: `recursos/ajuste-1-fotos/` (notas técnicas, lista de archivos, borrador del correo de respuesta y tres comparativos en JPG; unos 730 KB). Las imágenes de origen (PNG de alta resolución, en `D:\EXPO IMA ALTA`, `D:\PORTADA HOME` y `D:\Diseño_Observatorio_05_DIC_IMA_-`) no se versionan.

## Ajuste 1 (2026-12-19): fotografías de los banners

- Servicio: CUL-CU-L-261211-001 (mismo número de caso; el ajuste hace parte de la solicitud inicial, por decisión del usuario).
- Solicitante: Juan Martín Martín Camargo (Coordinador GIT Divulgación y Prensa).
- Fecha: sin fecha visible en el correo; atendido el 2026-12-19.
- Tipo de solicitud: correo (respuesta a la cadena "Landing Observatorio de Cultura y Economía").
- Solicitud: revisar la calidad de las fotografías usadas en las secciones y reemplazar la foto de la portada (muy oscura), la de Publicaciones (mal cortada, revisar su tratamiento o reemplazar), la de Investigaciones (baja calidad, se pixela) y la de Repositorio (se pixela). "Es clave cuidar más la imagen en el sitio."
- Fuentes de imagen (confirmadas por el usuario, PNG de alta resolución del diseño de Wilson Estrada): `D:\PORTADA HOME` (Inicio), `D:\EXPO IMA ALTA` (Publicaciones, Investigaciones, Repositorio y Mediciones) y `D:\Diseño_Observatorio_05_DIC_IMA_-` (versión actualizada de Publicaciones, con la revista de portada turquesa).
- Respuesta: se reemplazaron los banners de Inicio, Publicaciones, Investigaciones y Repositorio, y también el de Mediciones para mantener las cinco páginas homogéneas. Escritorio a 2560 px de ancho y celular a 1620 px (los anteriores medían 1600 px y se estiraban, causa del pixelado), en WebP de entre 170 y 400 KB. Se validaron los puntos focales (rostros y objeto principal) en las cinco páginas a diez anchos, de 320 a 2560 px: 130 de 130 combinaciones sin colisión tras los ajustes (59 antes). En celular y tablet la foto va arriba y el texto debajo, con transición suave en lugar de banda plana. Otros ajustes: caja negra de "Líneas estratégicas" en el Inicio, como en las demás páginas; icono blanco para Publicaciones; parámetro de versión `?v=2` en los banners de Publicaciones para evitar la caché. Respuesta al solicitante por correo (borrador en `recursos/ajuste-1-fotos/correo-respuesta-juan-martin.md`).
- Cambios en archivos: `sites/culturas/landings/observatorio/` (inicio.html, mediciones.html, publicaciones.html, investigaciones.html y repositorio.html; imágenes `inicio-hero-escritorio.webp`, `inicio-hero-movil.webp` y los `-hero-escritorio` y `-hero-movil` de mediciones, publicaciones, investigaciones y repositorio; `publicaciones-icono-publicaciones-blanco.png`); `docs/solicitudes/CUL-CU-L-261211-001/preparar-publicacion.py` (versión de imágenes) y `guia-de-publicacion.md`.
- Pendientes: ninguno del lado del desarrollo. Publicado y verificado por HTTP: las 11 imágenes del ajuste en `assets/img/` tienen el mismo tamaño que los archivos definitivos y las cinco páginas `.aspx` del servidor referencian los banners nuevos (con `?v=2` en Publicaciones) y la caja negra del Inicio. A consultar con el área: si se aclara la capa de color azul oscuro que cubre las fotos, y la composición en celular (foto arriba, texto debajo), que cambia respecto al diseño de escritorio y conviene que Wilson valide. Si se quieren las fotos a sangre completa en escritorio, hay que pedir al diseño versiones recompuestas para el texto de la izquierda (hoy se usa la foto al 80 % sobre un fondo desenfocado). Del usuario: enviar el correo de respuesta a Juan Martín Martín Camargo (borrador en `recursos/ajuste-1-fotos/correo-respuesta-juan-martin.md`).
- Texto del historial: `CUL-CU-L-261211-001 | Landing del Observatorio > Banners de Inicio, Mediciones, Publicaciones, Investigaciones y Repositorio: reemplazo de las fotografías por versiones de alta resolución, corrección del encuadre en computador y celular, caja negra del Inicio e icono de Publicaciones. Solicitado por Juan Martín Martín Camargo (GIT Divulgación y Prensa).`

## Solicitud original

Landing Observatorio de Cultura y Economía

Alicia Cristina Jimenez Mantilla
Enviado: jueves, 3 de diciembre de 2026 17:51
Asunto: Landing Observatorio de Cultura y Economía
Para: Jazmin Rodriguez Cespedes; Diana Cristina Vargas Quintero; Adela Marcela Triana Arevalo; William Mauricio Sotaquira Garavito; Wilson Alexander Estrada Ardila; Jaime Hernan Cortes Fonseca; Alejandro Tamayo Montoya

Estimadas, buenas tardes:
Con el propósito de continuar avanzando en el desarrollo y la carga de contenidos por parte del equipo web, solicitamos su aprobación de las visualizaciones adjuntas correspondientes al look and feel y la estructura de diseño (las cuales ya cuentan con el visto bueno de los jefes de la OAC), así como la validación final de los textos de las secciones.
De igual manera, les agradecemos compartir las actualizaciones de los textos call to action y llamados a la acción de los botones, que hayan proyectado desde el área técnica, de acuerdo con la versión final de la arquitectura de la landing concertada con nuestro equipo. Esta información sería valiosa para complementarla con la línea narrativa de la estrategia, si aplica.
Agradecemos su apoyo con esta retroalimentación para avanzar con los tiempos proyectados de carga.
Anexos en Drive: Visualizaciones horizontal y vertical para su respectiva adaptación.
Enlace: LANDING OBSERVATORIO

Quedamos atentos.
Gracias, un abrazo.
Alicia Jiménez Mantilla
Grupo Divulgación y Prensa

---

Diana Cristina Vargas Quintero
Enviado: lunes, 7 de diciembre de 2026 15:10:16
Asunto: RE: Landing Observatorio de Cultura y Economía
Para: Alicia Cristina Jimenez Mantilla; Jazmin Rodriguez Cespedes; Maria Jose Silva Zanna; William Mauricio Sotaquira Garavito; Wilson Alexander Estrada Ardila; Jaime Hernan Cortes Fonseca; Alejandro Tamayo Montoya; Marcos Fidel Hernandez Vergara

Estimado equipo de Divulgación y Prensa.
Buenas tardes, espero que estén bien.
Muchas gracias por el trabajo adelantado en el micrositio; cada vez vemos la propuesta mucho más materializada. A continuación, consolidamos las observaciones y recomendaciones del equipo de la DEDE:
1. Navegación y diseño
La propuesta es ordenada, pero la navegación podría ser más dinámica. Actualmente se percibe muy cuadriculada, con una estructura repetida de título, descripción y botón de "Conoce más" o "Descarga".
Sugerimos retomar la idea planteada en la bitácora que adelantamos previamente, con una vista más infográfica que integre datos, infografías, pósteres, códigos QR y otras piezas que hemos producido, con enlaces desde esos mismos elementos para ampliar la información. Esto resultaría más atractivo a la vista e invitaría a interactuar.
2. Textos y llamados a la acción
Consideramos importante que cada botón guarde relación con el texto que acompaña, pues un llamado a la acción llamativo funciona mejor cuando lo precede un contenido igualmente dinámico.
Por ejemplo: "¿Sabías que la Cuenta Satélite…? [dato destacado]. Desliza para conocer más".
También recomendamos destacar cifras en gran formato que capten la atención. Sería muy valioso incluir tableros interactivos, por ejemplo, en Power BI, que les podemos brindar según nos recomienden.
3. Ajustes en las secciones
Por solicitud de nuestra Dirección, la distribución debe quedar así:
Investigaciones (únicamente):
Economías de la fiesta (con portada)
Actualización de la Encuesta de Consumo Cultural
Emprendimientos culturales
Territorios Bioculturales (revisar el título, que aparece sin la letra inicial
Churo cósmico
Cartografía de saberes
Al integrarse estos contenidos en Investigaciones, se elimina el apartado de "Casos de estudio piloto".
Publicaciones:
Cuadernillo de financiación (con portada)
Cuadernillo de propiedad intelectual (con portada)
Tierra de aguas (con portada)
FARO (sin portadas)
Contenidos que se retiran:
Documento de Escuelas Taller
Diversidad biocultural en el río Magdalena
Turismo cultural y comunitario
Coca
Estación de la Sabana
Revista La Abundancia
Apartado de la revista de la Red Nacional de Observatorios, junto con la sección siguiente de artículos, diagnósticos, entrevistas y su descripción
Reubicación:
La información de Estímulos pasa al Repositorio y deja de ser un apartado individual.
Agradecemos su disposición para incorporar estos ajustes. Quedamos atentos a sus comentarios y a la nueva versión.

Diana Cristina Vargas Quintero
Coordinadora Grupo de Gestión del Conocimiento para la Economía Cultural
Dirección de Estrategia, Desarrollo y Emprendimiento

---

Maria Jose Silva Zanna
Enviado: miércoles, 9 de diciembre de 2026 19:25
Para: Diana Cristina Vargas Quintero; Alicia Cristina Jimenez Mantilla; Jazmin Rodriguez Cespedes; William Mauricio Sotaquira Garavito; Jaime Hernan Cortes Fonseca; Alejandro Tamayo Montoya; Marcos Fidel Hernandez Vergara

Estimada Alicia,

Dando alcance al último correo de Diana, en el que se compartieron los ajustes de distribución de contenidos y la retroalimentación sobre la navegación de la propuesta, te comparto el archivo de Excel actualizado.

2026_10_08_Matriz_Montaje_Micrositio_Observatorio.xlsx

En este incluimos una hoja adicional con los call to action que teníamos pendientes.

Quedamos atentas a tus comentarios y a resolver las dudas que te compartí el lunes sobre opciones de distribución y circulación del boletín.

Saludos,
María José

---

Nota del usuario: esta tarea está asociada al proyecto del Observatorio; es una actualización que llega desde los documentos y se debe vincular a ese proyecto.

- Estímulos 2022–2023 (repositorio.html): tarjetas con datos literales extraídos de los PDF; sin acceso a 3 documentos; ver "Novedades de datos de Estímulos" en recursos-a-cargar.md.
- Decisiones del usuario (2026-12-18, segunda tanda): (a) Estímulos: se solicita al área acceso a los tres PDF sin acceso o la confirmación de documentos nuevos. (b) Territorios Bioculturales: solo se tiene el quinto cuadernillo; se solicitan los otros cuatro. (c) Investigaciones: se pide confirmar los PDF recibidos y se publican los que se tienen. (d) Inicio: se valida si llega la fuente de las cifras; si no, se retiran. (e) FARO: las tarjetas no muestran años y se pide validar que la edición 15 sea la correcta. (f) Cuadernillo de la Encuesta de Consumo Cultural: sin año y a consulta. (g) Guía de Propiedad Intelectual: créditos a consulta, sin bloquear. Borrador del correo al área en correo-solicitud-insumos.md.
- Actualización 2026-12-18: el área confirmó los recursos de Estímulos 2022–2023; los 10 documentos están recibidos (carpeta D:\04_Estímulos_2022_2023). La versión de bocadillo que se sube es la web de 14,7 MB (original de 70,7 MB sin cambios).

- Decisión del usuario (2026-12-18): Territorios Bioculturales queda como en la matriz nueva, en tres páginas: ficha en Investigaciones (el botón 'Consulta más' lleva a repositorio.html#territorios-bioculturales), tarjeta editorial en Publicaciones (sección 'Revistas', sin portada, no se renombra a 'Libros') y bloque en Repositorio con el cuadernillo 5 'Una casa grande, muy grande' (PDF, 0,9 MB, URL verificada con HTTP 200). El rótulo de la matriz 'Foros de los países megadiversos COP16' es un error y no se usa. Cuadernillos 1 a 4 pendientes del área. 'Trabajo en red' e 'Investigaciones' siguen fuera del Repositorio.
- Confirmación del usuario (2026-12-18): la edición 15 de la Revista FARO que se recibió es la correcta. Se retira el comentario PENDIENTE de publicaciones.html y se quita el pedido del borrador del correo al área.
- Publicación (2026-12-18): las 5 vistas quedaron publicadas como .aspx en la biblioteca Paginas del sitio del Observatorio. Verificadas por HTTP: 5 de 5 páginas con 200 y UTF-8 sin caracteres rotos, 45 imágenes y 29 PDF con 200, y 25 enlaces entre páginas que resuelven. Fallas encontradas y resueltas al publicar: tildes doble codificadas (las páginas se generaron con entidades) y rutas de imágenes relativas (se pasaron a absolutas). Guía en guia-de-publicacion.md y script en preparar-publicacion.py.


---

Juan Martín Martín Camargo (Coordinador GIT Divulgación y Prensa)
Asunto: RE: Landing Observatorio de Cultura y Economía
Enviado: sin fecha visible en el texto pegado (posterior a la entrega de las cinco vistas)

Hola,

De entrada, es clave que revisemos la calidad de las fotografías que se usaron en las secciones. Sugiero reemplazar:
• Foto de la Portada (Es una imagen muy oscura)
• Foto de Publicaciones: Se ve mal cortada, revisar su tratamiento o reemplazar.
• Foto de Investigaciones: La calidad es muy baja. Se pixela.
• Foto de Repositorio: La imagen se pixela.

En general es un buen avance, pero creo que es clave cuidar más la imagen en el sitio.

Saludos.

Juan Martín Martin Camargo
Coordinador GIT Divulgación y Prensa
