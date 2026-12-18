# Referencia: pie de página GOV.CO (portales-pie-pagina-govco)

Entregado por el usuario el 2026-12-18 desde la guía de GOV.CO. Se conserva el HTML completo y el CSS que usa el pie (variables, tipografías, iconos, pie y botón `fill-link-btn-govco`). Se omiten las variantes de botón que el pie no usa.

## HTML

```html
<div class="portales-pie-pagina-govco">
  <div class="first-section">
    <div class="first-logo-section">
      <div><span class="govco-logo-potencia"></span></div>
      <div><span class="govco-logo-entidad-cit"></span></div>
    </div>
    <div class="second-logo-section">
      <div><span class="govco-logo"></span></div>
      <div><span class="govco-co"></span></div>
    </div>
  </div>
  <div class="second-third-section">
    <div class="second-section">
      <h5>Nombre completo del portal</h5>
      <ul class="contact-data-container">
        <li><p>Dirección: xxxxxx xxx xxx </p><p>Departamento y municipio.</p></li>
        <li><p>Código postal: xxxx</p></li>
        <li><p>Horario de atención: Lunes a viernes </p><p>xx:xx a.m. - xx:xx p.m.</p></li>
      </ul>
      <div class="links-container">
        <a href="#" role="button" class="btn-govco fill-link-btn-govco" style="width: 123px; height: 33px;" aria-label="enlace al twiter de la entidad">
          <span class="govco-svg govco-twitter" aria-hidden="true"></span><span>@Entidad</span>
        </a>
        <a href="#" role="button" class="btn-govco fill-link-btn-govco" style="width: 123px; height: 33px;" aria-label="enlace al instagram de la entidad">
          <span class="govco-svg govco-instagram" aria-hidden="true"></span><span>@Entidad</span>
        </a>
        <a href="#" role="button" class="btn-govco fill-link-btn-govco" style="width: 123px; height: 33px;" aria-label="enlace al facebook de la entidad">
          <span class="govco-svg govco-facebook-f" aria-hidden="true"></span><span>@Entidad</span>
        </a>
      </div>
    </div>
    <div class="third-section">
      <h5><span class="govco-icon govco-phone-alt"></span> Contacto</h5>
      <ul class="contact-data-container">
        <li><p>Teléfono conmutador: +57(xx) xxx xx xx</p></li>
        <li><p>Línea gratuita: 01-800-xxxxxxxx</p></li>
        <li><p>Línea anticorrupción: 01-800-xxxxxxxx</p></li>
        <li><p>Correo institucional:
          <a href="mailto:entidad@entidad.gov.co" class="btn-govco fill-link-btn-govco" aria-label="Permite enviar correo" target="_blank">entidad@entidad.gov.co</a></p></li>
      </ul>
      <div class="end-links-container">
        <a href="#" class="btn-govco fill-link-btn-govco">Políticas</a>
        <a href="#" class="btn-govco fill-link-btn-govco">Mapa del sitio</a>
        <a href="#" class="btn-govco fill-link-btn-govco">Términos y condiciones</a>
        <a href="#" class="btn-govco fill-link-btn-govco">Accesibilidad</a>
      </div>
    </div>
  </div>
</div>
```

## CSS

```css
:root {
  --govcolor-cobalt: #0943B5; --govcolor-white: #FFFFFF; --govcolor-havelock-lue: #4672C8;
  --govcolor-tropical-blue: #B5C7E9; --govcolor-black: #000000; --govcolor-silver-dis: #C8C8C8;
  --govcolor-solitude: #E5ECF8; --govcolor-tulip: #E8A045; --govcolor-matterhorn: #4C4C4C;
  --govcolor-svg-cobalt: invert(20%) sepia(53%) saturate(3248%) hue-rotate(212deg) brightness(97%) contrast(107%);
  --govcolor-svg-white: invert(100%) sepia(100%) saturate(2%) hue-rotate(61deg) brightness(103%) contrast(101%);
  --govcolor-svg-silver-dis: invert(92%) sepia(0%) saturate(0%) hue-rotate(140deg) brightness(91%) contrast(83%);
  --govcolor-svg-havelock-lue: invert(41%) sepia(68%) saturate(553%) hue-rotate(181deg) brightness(90%) contrast(89%);
  --govcolor-svg-tropical-blue: invert(81%) sepia(24%) saturate(403%) hue-rotate(187deg) brightness(94%) contrast(93%);
}
@font-face { font-family: 'Verdana-Regular'; src: url('../assets/fonts/Verdana/static/Verdana-Regular.ttf'); }
@font-face { font-family: 'Nunito_Sans-Bold'; src: url('../assets/fonts/Nunito_Sans/static/NunitoSans-Bold.ttf'); }
@font-face { font-family: "govco-fontv5"; src: url("../assets/icons/fonts/gov-co-font.ttf") format("truetype"); font-weight: normal; font-style: normal; }
.govco-icon::after { font-family: "govco-fontv5"; }
.govco-svg { min-width: 1rem; min-height: 1rem; display: inline-block; background-repeat: no-repeat; background-size: 1rem 1rem; }
.govco-svg.govco-facebook-f { background-image: url(../assets/icons/facebook-f.svg); }
.govco-svg.govco-twitter { background-image: url(../assets/icons/twitter.svg); }
.govco-svg.govco-instagram { background-image: url(../assets/icons/instagram.svg); }
.govco-icon.govco-phone-alt:after { content: "\e9bb"; }
.pie-pagina-govco .govco-logo-potencia, .portales-pie-pagina-govco .govco-logo-potencia { height: 48px; content: url(https://cdn.www.gov.co/layout-govco-v5/assets/images/Colombia-Potencia.png); }
.pie-pagina-govco .govco-logo-entidad { height: 48px; content: url(https://cdn.www.gov.co/layout-govco-v5/assets/images/Logo-v2-MinTIC.png); }
.portales-pie-pagina-govco .govco-logo-entidad-cit { height: 48px; content: url(https://cdn.www.gov.co/layout-govco-v5/assets/images/logo_comercio_largo.svg); }
.pie-pagina-govco .govco-logo, .portales-pie-pagina-govco .govco-logo { height: 30px; content: url(https://cdn.www.gov.co/layout-govco-v5/assets/images/logo.svg); }
.pie-pagina-govco .govco-co, .portales-pie-pagina-govco .govco-co { height: 48px; content: url(https://cdn.www.gov.co/layout-govco-v5/assets/images/logo-colombia.svg); }
.portales-pie-pagina-govco { width: 100%; background-color: var(--govcolor-cobalt); padding: 2.5rem 1.75rem 2.5rem 3.875rem; display: flex; flex-direction: row; }
.portales-pie-pagina-govco .first-section, .portales-pie-pagina-govco .first-section .first-logo-section, .portales-pie-pagina-govco .first-section .second-logo-section { display: flex; flex-direction: column; row-gap: 1.25rem; align-items: start; }
.portales-pie-pagina-govco .first-section { padding-right: 2.5rem; }
.portales-pie-pagina-govco .govco-logo-potencia { filter: invert(100%) brightness(5000%); height: 2.5rem; }
.portales-pie-pagina-govco .govco-logo { height: 1.5rem; }
.portales-pie-pagina-govco .govco-logo-entidad-cit, .portales-pie-pagina-govco .govco-co { height: 2.5rem; }
.portales-pie-pagina-govco .second-third-section { display: flex; flex-direction: row; justify-content: space-between; }
.portales-pie-pagina-govco .second-section { border-left: 0.125rem solid var(--govcolor-white); padding-left: 1rem; padding-right: 1rem; width: 60%; }
.portales-pie-pagina-govco h5 { color: var(--govcolor-white); font-size: 20px; font-family: 'Nunito_Sans-Bold'; margin-bottom: 1.5rem; }
.portales-pie-pagina-govco .third-section { border-left: 0.125rem solid var(--govcolor-white); padding-left: 1rem; padding-right: 1rem; }
.portales-pie-pagina-govco .third-section .govco-icon { font-size: 18px; padding-right: 1rem; }
.portales-pie-pagina-govco .contact-data-container { list-style: none; padding: 0; margin: 0; }
.portales-pie-pagina-govco .contact-data-container li { display: flex; flex-direction: row; column-gap: 0.313rem; flex-wrap: wrap; }
.portales-pie-pagina-govco p { margin: 0; font-family: 'Verdana-Regular'; font-size: 15px; color: var(--govcolor-white); display: flex; align-items: center; column-gap: 0.313rem; flex-wrap: wrap; }
.portales-pie-pagina-govco p a { font-size: 15px!important; padding: 0.125rem!important; text-decoration: underline!important; }
.portales-pie-pagina-govco .links-container { display: flex; flex-direction: row; column-gap: 0.5rem; margin-top: 3.5rem; margin-bottom: 13px; }
.portales-pie-pagina-govco .links-container .govco-svg { min-width: 1.25rem !important; min-height: 1.25rem !important; background-size: 1.25rem 1.25rem !important; }
.portales-pie-pagina-govco .end-links-container { display: flex; flex-direction: row; column-gap: 1rem; row-gap: 0.25rem; flex-wrap: wrap; margin-top: 1.188rem; }
.portales-pie-pagina-govco .end-links-container a { padding: 0.313rem; font-size: 15px; text-decoration: underline; }
@media (max-width: 991px) {
  .portales-pie-pagina-govco { flex-direction: column-reverse; padding: 2.5rem 1.25rem; }
  .portales-pie-pagina-govco h5 { margin-bottom: 1.25rem; }
  .portales-pie-pagina-govco .second-third-section { flex-direction: column; }
  .portales-pie-pagina-govco .second-section, .portales-pie-pagina-govco .third-section { border-left: 0; padding-left: 0; }
  .portales-pie-pagina-govco .second-section { width: initial; }
  .portales-pie-pagina-govco .contact-data-container li { flex-direction: column; }
  .portales-pie-pagina-govco .links-container { flex-direction: column; row-gap: 0.625rem; margin-top: 1.438rem; margin-bottom: 2rem; }
  .portales-pie-pagina-govco .end-links-container { margin-top: 21px; margin-bottom: 43px; }
  .portales-pie-pagina-govco .first-section { padding: 0; align-items: center; row-gap: 0; }
  .portales-pie-pagina-govco .first-section .first-logo-section, .portales-pie-pagina-govco .first-section .second-logo-section { flex-direction: row; width: 283px; align-items: center; }
  .portales-pie-pagina-govco .first-section .first-logo-section div, .portales-pie-pagina-govco .first-section .second-logo-section div { width: 50%; display: flex; align-items: center; justify-content: center; height: 2.5rem; padding-left: 14px; }
  .portales-pie-pagina-govco .first-section .first-logo-section div { padding-bottom: 2.125rem; height: 4.625rem; }
  .portales-pie-pagina-govco .first-section .first-logo-section div:first-child, .portales-pie-pagina-govco .first-section .second-logo-section div:first-child { border-right: 0.063rem solid var(--govcolor-white); padding-right: 1.75rem; padding-left: 0; }
  .portales-pie-pagina-govco .govco-logo-entidad-cit { content: url(https://cdn.www.gov.co/layout-govco-v5/assets/images/logo_comercio_resp.svg); }
}
.btn-govco { border-radius: 1.563rem; font-family: 'Verdana-Regular'; font-size: 16px; padding: 0.688rem 0.938rem; border-width: 0.125rem; border-style: solid; text-align: center; text-decoration: none; -webkit-user-select: none; -moz-user-select: none; user-select: none; line-height: 1rem; display: flex; align-items: center; justify-content: center; }
.btn-govco.link-btn-govco, .btn-govco.fill-link-btn-govco { font-size: 14px; padding: 0.375rem 0.688rem 0.375rem 0.375rem; border: 0; background-color: transparent; display: flex; justify-content: space-between; align-items: center; gap: 0.625rem; color: var(--govcolor-cobalt); text-align: start; }
.btn-govco.fill-link-btn-govco { color: var(--govcolor-white); }
.btn-govco.fill-link-btn-govco .govco-icon, .btn-govco.fill-link-btn-govco .govco-svg { min-width: 1.5rem; min-height: 1.5rem; display: flex; align-items: center; justify-content: center; background-size: 1.5rem 1.5rem; }
.btn-govco.fill-link-btn-govco span:not(.govco-icon):not(.govco-svg) { width: 100%; text-decoration: underline; }
.btn-govco.fill-link-btn-govco span:first-child { text-align: end; }
.btn-govco.fill-link-btn-govco .govco-svg { filter: var(--govcolor-svg-white); }
.btn-govco.fill-link-btn-govco:hover, .btn-govco.fill-link-btn-govco:focus-visible { color: var(--govcolor-tropical-blue); }
.btn-govco.fill-link-btn-govco:hover .govco-svg, .btn-govco.fill-link-btn-govco:focus-visible .govco-svg { filter: var(--govcolor-svg-tropical-blue); }
.btn-govco.fill-link-btn-govco:focus-visible { outline: max(0.125rem, 0.125rem) solid var(--govcolor-white); }
.btn-govco.fill-link-btn-govco:disabled, .btn-govco.fill-link-btn-govco.disabled { color: var(--govcolor-silver-dis); }
```

## Buenas prácticas y accesibilidad de la guía

1. La barra inferior tiene un módulo con información de la entidad y un módulo de cierre; ambos ocupan 12 columnas.
2. Usar el color característico de la entidad en el fondo (el ejemplo muestra #E8A046 de MinTIC). Ver anexo de integración.
3. El módulo de cierre lleva el logo GOV.CO y el logo marca país Colombia - CO (alineados a la izquierda) y, cuando aplique, el logo "Colombia, potencia de la vida".
4. Usar la etiqueta `<footer>` para marcar el pie de página.
5. Contraste mínimo 4,5:1 entre el fondo y el texto normal.
6. Subtítulos con elementos semánticos (`<h2>`, `<h3>`), descriptivos y relevantes, no solo tamaño de fuente.
7. Enlaces: texto descriptivo y único; distinguibles del texto normal (subrayado, color); navegables con teclado y con foco visible; los de redes sociales con atributo `title` descriptivo (por ejemplo "Ir a Facebook de nombre entidad").
8. Logos: atributo `alt` con descripción significativa; los que son enlace, con `title` que describa la funcionalidad.
