# Ajuste de fotos de banners - Observatorio (seguimiento de CUL-CU-L-261211-001)
Solicitante: Juan Martin Martin Camargo (Coordinador GIT Divulgacion y Prensa). Numero de servicio: pendiente.

## Mapeo usado (fuentes confirmadas por el usuario, PNG en D:\, sin modificar)
| Pagina | Escritorio (2880x1620) | Movil (1620x2025) |
|---|---|---|
| Inicio | PORTADA HOME\Home_Observatorio_05_DIC_IMA.png | PORTADA HOME\Home_Mobile_Observatorio_05_DIC_IMA.png |
| Publicaciones | ESCRITORIO\Diseno_Observatorio_05_DIC_IMA_-.png | MOBILE\...PUBLICACIONES-01.png |
| Investigaciones | ESCRITORIO\...INVESTIGACIONES-02-09.png | MOBILE\...INVESTIGACIONES-01.png |
| Repositorio | ESCRITORIO\...INVESTIGACIONES-02-10.png | MOBILE\...REPOSITORIO-01.png |
No se uso Home_Observatorio_05_DIC_IMA_02.png (maqueta con textos) ni los de MEDICIONES.

## Pesos reales (WebP, sin EXIF)
Ver tabla al final (se llena con la medicion real).

## Excepcion de resolucion
Escritorio 2560x1440 px y hasta 400 KB, movil 1620x2025 px y hasta 300 KB, en vez de 1600 px/300 KB. Justificacion: son fondos a pantalla completa; los anteriores medían 1600 px y se estiraban (causa del pixelado).

## Tratamiento por pagina
- Inicio: imagen distinta por ancho (movil por defecto, escritorio desde 1200 px). Escritorio ampliada al 115% anclada a la izquierda para correr al sujeto a la derecha y que el titular no toque su rostro; el grafico rosado queda recortado en el borde derecho. Capa de degradado azul marino (80% a 0% de izquierda a derecha) para el texto blanco sobre el mural amarillo.
- Publicaciones e Investigaciones (escritorio): las fotos originales tienen a las personas en todo el ancho y el texto va a la izquierda. Se redujo la foto al 80%, alineada arriba-derecha, y se completo el resto con la misma foto desenfocada y teñida de azul marino (lienzo 16:9). Los rostros quedan a la derecha del 37% del ancho; el titular y el parrafo quedan sobre la zona desenfocada. La franja inferior difuminada queda tapada por el bloque negro inferior.
- Repositorio (escritorio): foto completa; sujetos a la derecha; degradado a la izquierda por la mesa clara.
- CSS escritorio de las 3 paginas internas: antes background-size 100% 100% (deformaba la foto a >1920 px); ahora cover, posicion 50% 0.
- Movil: degradado vertical (60% arriba, 78% abajo) para titular y parrafo. Publicaciones usa posicion horizontal 30% para conservar al hombre y a la mujer central en 320 px.

## Contraste (texto blanco sobre el percentil 95 mas claro del area de cada texto, sin sombra de texto)
Todos >= 3,8 en titulares (grandes) y >= 4,5 en parrafos y rotulos, salvo Inicio escritorio 1280-1920: titular 3,4 (texto grande, cumple 3:1). Medido con Playwright (Edge) a 320, 390, 768, 1024, 1280, 1920 y 2560.

## Observaciones
- Archivo mal rotulado: ...INVESTIGACIONES-02-10.png (ESCRITORIO) contiene la imagen de Repositorio (equivale a REPOSITORIO-01 movil). Se uso para Repositorio. Conviene avisar al diseñador.
- En movil el texto va sobre la foto (diseno de la pagina) y cubre parcialmente rostros en 320/390 px; se mitigo con posicion y degradado, no se elimino.
- Imagenes viejas (inicio-hero.webp y otras) quedan en el repositorio; inicio-hero.webp ya no esta referenciada por inicio.html (revisar si la usan paginas -antiguo).
- lint:a11y: inicio, publicaciones, investigaciones, repositorio y mediciones sin problemas. Otros archivos de la carpeta (herramientas, index, otras-publicaciones, partials) ya tenian hallazgos; no se tocaron.

## No se pudo verificar
- Carga real en SharePoint (rutas /assets/img/ de las .aspx verificadas solo por texto).
- Navegadores reales / dispositivos fisicos (solo emulacion Playwright con Edge).
- Aprobacion visual del cliente: recorte desenfocado de Publicaciones/Investigaciones es una decision de diseno propia.
- Contraste medido sobre captura sin sombra de texto; no es un calculo WCAG formal por pixel de cada letra.

## Tabla de pesos
| Archivo | Dimensiones | Peso |
|---|---|---|
| inicio-hero-escritorio.webp | 2560x1440 | 328 KB |
| inicio-hero-movil.webp | 1620x2025 | 280 KB |
| publicaciones-hero-escritorio.webp | 2560x1440 | 358 KB |
| publicaciones-hero-movil.webp | 1620x2025 | 279 KB |
| investigaciones-hero-escritorio.webp | 2560x1440 | 306 KB |
| investigaciones-hero-movil.webp | 1620x2025 | 278 KB |
| repositorio-hero-escritorio.webp | 2560x1440 | 180 KB |
| repositorio-hero-movil.webp | 1620x2025 | 166 KB |

Sin referencias en sites/: inicio-hero.webp (203 KB, el anterior de Inicio), no se borro.

## Mediciones (completado despues)
Fuentes (PNG en D:\EXPO IMA ALTA, sin modificar; copias en src/): ESCRITORIO\...MEDICIONES-02.png (2880x1620) y MOBILE\...MEDICIONES-01.png (1620x2025). Script: compose-med.py (misma funcion reducida() y save()).
| Archivo | Dimensiones | Peso |
|---|---|---|
| mediciones-hero-escritorio.webp | 2560x1440 | 253 KB |
| mediciones-hero-movil.webp | 1620x2025 | 269 KB |
Tratamiento: escritorio con foto al 80% arriba-derecha y resto desenfocado azul marino (como Publicaciones/Investigaciones): los rostros quedan a la derecha del 44% del ancho y el titular/parrafo (hasta 44%) no los tocan; con la foto completa el parrafo tapaba el rostro de la bailarina inferior. CSS: cover, posicion 50% 0. Degradado horizontal aclarado a 30%/22%/8%/0% (las otras paginas usan 78/62/30/0) porque el contraste lo permite. Movil: foto completa, mismo degradado vertical que Repositorio (60/45/30/78%), posicion 50% 0.
Contraste (contraste.py, p95): escritorio 1280-2560 titular 8,9-11,4, parrafo 6,5-8,1, rotulo 11,7-11,8. Movil/tablet: titular 3,9-4,5 (texto grande, >=3), parrafo 4,5-10,9, rotulo 4,6-4,9. El minimo (4,5 del parrafo a 1024) se deja asi: oscurecer menos lo bajaria del umbral.
Observacion: la fuente movil trae una franja gris/negra inferior (~9%) en el diseno; queda cubierta por el bloque negro inferior de la pagina.
Capturas: capturas/antes-mediciones-<ancho>.png y despues-..., comparativo-mediciones.jpg. lint:a11y: mediciones.html sin problemas.
Zips actualizados: observatorio-10-fotos-banners.zip (10 imagenes, assets/img/) y observatorio-11-paginas-aspx.zip (5 .aspx). Verificado por texto: 0 caracteres no ASCII, imagenes con ruta absoluta /observatorio-.../assets/img/, enlaces entre paginas /.../Paginas/<pagina>.aspx; unico href no absoluto es tel:.
No se pudo verificar: carga real en SharePoint, dispositivos reales; en movil 320/390 el texto cubre parcialmente el rostro de la bailarina inferior (diseno de la pagina).

## Seguimiento: caja del Home, icono de Publicaciones y paquetes
- Tarea 1 (Home, escritorio): la caja negra detras de "Lineas estrategicas" ya estaba bien (alcanza el borde derecho, alineada con la franja inferior en 1280-2560, sin tocar el rostro ni el boton). Unico ajuste: la flecha pasaba de left 1706u a 1634u (igual a la de las otras paginas, left 960u+674u) porque en 1920 quedaba bajo el boton de volver arriba. Movil/tablet sin cambios. Capturas: capturas/antes-t1-home-<ancho>.png y despues-t1-home-<ancho>.png (320 a 2560).
- Tarea 2: de todos los iconos y logos sobre fondo oscuro solo el de Publicaciones no se veia (negro, 124x106, 532 px opacos, borroso). La visualizacion aprobada muestra un icono de periodico blanco; es el mismo dibujo de inicio-icono-publicaciones.png (200x198). Se creo publicaciones-icono-publicaciones-blanco.png (200x198, blanco, fondo transparente, 2,7 KB) con esa forma y se actualizo la referencia en publicaciones.html. El archivo anterior no se borra; nombre nuevo evita el riesgo de cache. Capturas: capturas/t2-*.png.
- Tarea 3: paquetes regenerados con preparar-publicacion.py. observatorio-10-fotos-banners.zip (10 banners + icono blanco) y observatorio-11-paginas-aspx.zip (5 .aspx). Verificado: 0 no ASCII, imagenes y enlaces con ruta absoluta del sitio, sin href relativos. lint:a11y: las 5 paginas sin problemas.
- No se pudo verificar: carga real en SharePoint ni dispositivos reales.

## Seguimiento 2: fotos nuevas de Publicaciones y validacion de puntos focales
- Tarea 1: fuentes nuevas (revista FARO turquesa) en D:\Diseno_Observatorio_05_DIC_IMA_-\ (sin modificar), copias en src/pub-nueva-esc.png (2880x1620) y src/pub-nueva-mov.png (1620x2025). Script compose-pub.py (mismas funciones reducida() y save()). publicaciones-hero-escritorio.webp 2560x1440, 399 KB (q92); publicaciones-hero-movil.webp 1620x2025, 297 KB (q84). Se reemplazaron con el mismo nombre; en las .aspx (no en los .html) se agrego ?v=2 a esas dos rutas (6 apariciones en publicaciones.aspx, script version.py) para que el navegador no use la copia vieja en cache.
- Tarea 2, metodo: OpenCV no esta instalado; puntos focales anotados a mano sobre las fuentes con cuadricula (src/g-*.jpg) y verificados en la hoja capturas/focales-cajas.jpg. focales.py calcula con Playwright (Edge; 800 de alto movil, 900 escritorio) la caja en pantalla segun el background-size/position calculado y la composicion al 80% de escritorio, y la cruza con getBoundingClientRect de titular, subtitulo, parrafo, rotulo, botones, logo/menu y caja negra (incluida la de Lineas estrategicas del Home). COLISION = mas de 5% del punto focal tapado o mas de 3% fuera del banner.
- Correcciones (solo CSS de los banners):
  - Movil y tableta (hasta 1199 px), las 5 paginas: la foto va arriba, encuadrada en los rostros (zoom 100-160% y posicion por pagina, script movil-css.py), y el texto empieza debajo (padding-top del banner). El logo y el menu quedan sobre la parte alta de la misma foto, desenfocada y tenida (::before con blur y mascara de degradado), sin banda de color plana. Degradado inferior a azul marino para el texto. Inicio: se quito el espacio grande entre subtitulo y parrafo (ya no hace falta).
  - Publicaciones a mas de 1920 px: la foto se limita al alto del banner (alineada a la derecha) sobre la misma imagen en cover, para que la revista no quede bajo la franja Ediciones. Queda una costura suave en la zona desenfocada de la izquierda.
  - Repositorio a mas de 1920 px: posicion 50% 15% para que el hombre no quede bajo la franja.
  - Mediciones 1280-1920: la colision con el menu era de la caja inicial (incluia el pelo); al ajustarla a la cara queda libre. No se cambio CSS.
- Contraste despues (contraste.py, p95): titulares 4,9-16,2 en movil/tableta, parrafos 16,9; escritorio igual que antes (Inicio 1280-1920 titular 3,4, texto grande). Logo blanco (contraste-logo.py): 3,0-9,6 (minimo Inicio 320 px).
- Capturas: capturas/f-antes-<pagina>-<ancho>.png y f-despues-... (320-2560); f-antes2-/f-despues2- (estado con banda plana y corregido, 390-1199).
- Paquetes: preparar-publicacion.py + version.py + zips.py. Verificado: 0 no ASCII, imagenes y url() con /observatorio-.../assets/img/, enlaces /.../Paginas/<pagina>.aspx. lint:a11y: las 5 paginas sin problemas.
- No se pudo verificar: carga real en SharePoint, dispositivos reales, Safari/Firefox (mask-image y filter del relleno superior solo probados en Edge).
### Antes (59 OK / 71 COLISION de 130)

| Pagina | Punto focal | 320 | 360 | 390 | 414 | 768 | 1024 | 1280 | 1440 | 1920 | 2560 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| inicio | rostro | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| inicio | gorro | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| mediciones | bailarina-sup | OK | OK | OK | OK | OK | OK | COLISION | COLISION | COLISION | OK |
| mediciones | bailarina-inf | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| publicaciones | hombre | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| publicaciones | mujer-centro | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| publicaciones | mujer-der | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK | OK | OK |
| publicaciones | revista | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | COLISION |
| investigaciones | hombre | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| investigaciones | mujer-centro | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| investigaciones | mujer-der | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | OK |
| repositorio | mujer | OK | OK | OK | OK | COLISION | COLISION | OK | OK | OK | OK |
| repositorio | hombre | COLISION | COLISION | COLISION | COLISION | COLISION | COLISION | OK | OK | OK | COLISION |

### Despues (130 OK / 0 COLISION de 130)

| Pagina | Punto focal | 320 | 360 | 390 | 414 | 768 | 1024 | 1280 | 1440 | 1920 | 2560 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| inicio | rostro | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| inicio | gorro | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| mediciones | bailarina-sup | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| mediciones | bailarina-inf | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| publicaciones | hombre | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| publicaciones | mujer-centro | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| publicaciones | mujer-der | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| publicaciones | revista | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| investigaciones | hombre | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| investigaciones | mujer-centro | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| investigaciones | mujer-der | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| repositorio | mujer | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| repositorio | hombre | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |

