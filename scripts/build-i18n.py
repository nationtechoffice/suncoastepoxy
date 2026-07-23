#!/usr/bin/env python3
"""Generate Spanish pages and add hreflang + language switcher to all pages."""
import os, re, glob, json

SITE = "https://suncoastflooringepoxy.com"
INDEXNOW = "a7f3c9e2b8d14f6a9c2e5b7d4f8a1c3e"
PHONE = "813-666-0115"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV_EN = [("Home","/"),("Services","/services/"),("Portfolio","/portfolio.html"),("Service Areas","/service-areas/"),("Blog","/blog/"),("About","/about.html"),("Contact","/contact.html")]
NAV_ES = [("Inicio","/es/"),("Servicios","/es/servicios/"),("Portafolio","/es/portafolio.html"),("Áreas de Servicio","/es/areas-de-servicio/"),("Blog","/es/blog/"),("Nosotros","/es/nosotros.html"),("Contacto","/es/contacto.html")]

SERVICES = [
("epoxy-flooring","Pisos de Epoxy Tampa FL","Contratista de Pisos","/images/service-epoxy.jpg","Instalación profesional de pisos de epoxy para hogares y negocios en Tampa Bay.","Recubrimientos de epoxy de grado industrial","Opciones metálicas y de color sólido","Aplicaciones comerciales y residenciales","Fórmulas UV-estables para el clima de Florida","Topcoats antideslizantes disponibles","Durabilidad de 10-20+ años"),
("metallic-epoxy-flooring","Pisos de Epoxy Metálico Tampa FL","Contratista de Pisos","/images/gallery-marble-epoxy.jpg","Pisos de epoxy metálico que imitan mármol, piedra y agua fluida.","Diseños de arte fluido únicos","Acabado espejo de alto brillo","Mezcla de colores personalizada","Ideal para garajes y showrooms","Resistente a humedad y químicos","Fácil de limpiar y mantener"),
("flake-epoxy-flooring","Pisos de Epoxy con Escamas Tampa FL","Contratista de Pisos","/images/hero-epoxy.jpg","Sistemas de epoxy con escamas multicolor antideslizantes para garajes y comercios.","Escamas de vinilo decorativas","Superior resistencia al deslizamiento","Oculta imperfecciones en concreto","Resistente a neumáticos calientes","Combinaciones de colores personalizadas","Perfecto para garajes y almacenes"),
("garage-epoxy","Epoxy para Garaje Tampa FL","Contratista de Pisos","/images/hero-epoxy.jpg","Transforme su garaje con recubrimientos resistentes al aceite, químicos y neumáticos calientes.","Resistente al aceite y químicos","Prevención de adherencia de neumáticos","Opciones de escamas y metálico","Instalación en 2-3 días","Acabados antideslizantes","Estimados gratuitos en sitio"),
("commercial-epoxy-flooring","Epoxy Comercial Tampa FL","Contratista de Pisos","/images/service-epoxy.jpg","Recubrimientos de epoxy de grado industrial para almacenes, retail y restaurantes.","Clasificado para maquinaria pesada","Opciones compatibles con FDA","Sistemas de curado rápido","Instalación con mínima interrupción","Superficies higiénicas sin juntas","Rayado de líneas personalizado"),
("residential-epoxy-flooring","Epoxy Residencial Tampa FL","Contratista de Pisos","/images/gallery-marble-epoxy.jpg","Soluciones de epoxy hermosas para sótanos, cocinas, patios y áreas de estar.","Superficies sin juntas fáciles de limpiar","Barrera de humedad","Acabados metálicos decorativos","Aplicaciones en sótanos y patios","Amigable con mascotas y niños","Aumenta el valor de la vivienda"),
("luxury-vinyl-plank","Vinilo de Lujo LVP Tampa FL","Contratista de Pisos","/images/gallery-lvp.jpg","Pisos de vinilo de lujo 100% impermeables que replican madera natural.","LVP 100% impermeable","Opciones aspecto madera y piedra","Sistemas click-lock y pegado","Resistente a mascotas y rayones","Instalación profesional rápida","Perfecto para cocinas y baños"),
("laminate-flooring","Pisos Laminados Tampa FL","Contratista de Pisos","/images/gallery-hardwood.jpg","Pisos laminados resistentes a rayones y económicos para cualquier habitación.","Opción económica","Resistente a rayones y decoloración","Amplia selección de estilos","Base incluida","Instalación profesional","Ideal para áreas de alto tráfico"),
("flooring-installation","Instalación de Pisos Tampa FL","Contratista de Pisos","/images/about-team.jpg","Instalación integral de todos los tipos de materiales de piso premium.","Todos los tipos de revestimientos","Solo instaladores certificados","Inspección de subpiso incluida","Corte y ajuste de precisión","Garantía de sitio limpio","Promesa de satisfacción 100%"),
("flooring-replacement","Reemplazo de Pisos Tampa FL","Contratista de Pisos","/images/gallery-herringbone.jpg","Remoción eficiente de pisos viejos y preparación para superficies nuevas.","Servicio completo de demolición","Eliminación ecológica","Reparación de subpiso incluida","Pruebas de humedad","Programación en la misma semana","Estimados de reemplazo gratis"),
("flooring-repairs","Reparación de Pisos Tampa FL","Contratista de Pisos","/images/service-hardwood.jpg","Restauración experta de pisos dañados para extender su vida útil.","Reparación de rayones y abolladuras","Restauración por daño de agua","Reinstalación de azulejos sueltos","Parches y re-estirado de alfombra","Reparación de chips en epoxy","Servicio de emergencia el mismo día"),
("subfloor-preparation","Preparación de Subpiso Tampa FL","Contratista de Pisos","/images/service-epoxy.jpg","Nivelación, reparación y mitigación de humedad antes de cualquier instalación.","Nivelación y rectificado de concreto","Reparación de subpiso de plywood","Instalación de barrera de humedad","Relleno y parcheo de grietas","Compuestos autonivelantes","Crítico para pisos duraderos"),
("commercial-flooring","Pisos Comerciales Tampa FL","Contratista de Pisos","/images/service-epoxy.jpg","Soluciones completas de pisos comerciales para oficinas, retail y almacenes.","Epoxy, azulejo, vinilo, alfombra","Mínima interrupción del negocio","Instalación fuera de horario","Opciones compatibles con ADA","Precios por volumen disponibles","Licenciado y asegurado"),
("residential-flooring","Pisos Residenciales Tampa FL","Contratista de Pisos","/images/gallery-lvp.jpg","Transformaciones de pisos para hogares en Tampa Bay.","Especialistas en cocinas y baños","Madera para salas","Alfombra para dormitorios","Epoxy para garajes","Consulta de diseño gratis en casa","Opciones de financiamiento"),
("floor-leveling","Nivelación de Pisos Tampa FL","Contratista de Pisos","/images/about-team.jpg","Nivelación experta y preparación de concreto para instalación impecable.","Precisión con láser","Capas autonivelantes","Rectificado de puntos altos","Corrección de pendiente","Esencial antes de azulejo y LVP","Previene grietas futuras"),
("tile-installation","Instalación de Azulejos Tampa FL","Contratista de Azulejos","/images/service-tile.jpg","Instalación de cerámica, porcelana y piedra natural por contratistas certificados.","Azulejo de piso y pared","Impermeabilización de áreas húmedas","Patrones y bordes personalizados","Compatible con piso radiante","Sellado de lechada incluido","Experiencia con humedad de Florida"),
("ceramic-tile","Azulejo Cerámico Tampa FL","Contratista de Azulejos","/images/service-tile.jpg","Instalación profesional de azulejo cerámico para cocinas, baños y salas.","Amplia guía de selección","Aplicación correcta de adhesivo","Planificación de juntas de expansión","Membranas de aislamiento de grietas","Cortes y diseños de precisión","15+ años de experiencia"),
("porcelain-tile","Azulejo de Porcelana Tampa FL","Contratista de Azulejos","/images/gallery-marble-epoxy.jpg","Instalación de porcelana duradera — perfecta para áreas de alto tráfico.","Porcelana extremadamente duradera","Experiencia en formato grande","Patios de porcelana exterior","Baja absorción de agua","Opciones resistentes a heladas","Instalaciones sin juntas en áreas grandes"),
("natural-stone-tile","Azulejo de Piedra Natural Tampa FL","Contratista de Azulejos","/images/gallery-marble-epoxy.jpg","Instalación de mármol, travertino, pizarra y granito para hogares de lujo.","Mármol y travertino","Pizarra y granito","Sellado apropiado de piedra","Diseños book-matched","Diseños de baño de lujo","Tratamiento para humedad costera"),
("backsplash-installation","Instalación de Backsplash Tampa FL","Contratista de Azulejos","/images/service-tile.jpg","Instalación de backsplash personalizado para cocinas y baños.","Azulejo subway y mosaico","Backsplash de vidrio y piedra","Precisión en cortes de tomacorrientes","Consulta de color de lechada","Instalación en la misma semana","Complementa cualquier encimera"),
("shower-tile","Azulejo de Ducha Tampa FL","Contratista de Azulejos","/images/service-tile.jpg","Instalación impermeable de azulejo para duchas y bañeras.","Sistemas completos de impermeabilización","Construcción de nichos y bancos","Integración de drenaje lineal","Opciones de lechada antimoho","Paneras de ducha personalizadas","Instalaciones conformes al código"),
("hardwood-flooring","Pisos de Madera Tampa FL","Contratista de Pisos de Madera","/images/service-hardwood.jpg","Instalación, refinado y reparación de pisos de madera para hogares en Tampa Bay.","Madera sólida y engineered","Lijado y acabado en sitio","Colores de tinte personalizados","Selección de especies para humedad","Transiciones de precisión","Aumenta el valor de la propiedad"),
("engineered-hardwood","Madera Engineered Tampa FL","Contratista de Pisos de Madera","/images/gallery-hardwood.jpg","Pisos de madera engineered — estables y hermosos en el clima húmedo de Florida.","Superior estabilidad ante humedad","Capa superior de chapa de madera real","Flotante y clavado","Compatible con sótanos","Opciones de tablón ancho","Aclimatación profesional"),
("wood-floor-refinishing","Refinado de Pisos de Madera Tampa FL","Contratista de Pisos de Madera","/images/gallery-hardwood.jpg","Restaure pisos de madera desgastados a condición como nuevos.","Sistemas de lijado sin polvo","Igualación de tinte personalizada","Acabados de poliuretano y aceite","Reparación de rayones y gouges","Screen and recoat disponible","Fracción del costo de reemplazo"),
("wood-floor-repair","Reparación de Pisos de Madera Tampa FL","Contratista de Pisos de Madera","/images/gallery-herringbone.jpg","Reparación experta — tablas, rayones, daño por agua y pisos chirriantes.","Reemplazo de tablas","Reparación por daño de agua","Eliminación de chirridos","Relleno de huecos","Refinado parcial","Asistencia con reclamos de seguro"),
("carpet-installation","Instalación de Alfombras Tampa FL","Instalador de Alfombras","/images/gallery-herringbone.jpg","Instalación profesional con estirado, costura y selección de acolchado experto.","Estirado con garantía","Opciones de acolchado premium","Igualación de patrones","Expertos en escaleras y pasillos","Movimiento de muebles incluido","Medidas de habitación gratis"),
("carpet-replacement","Reemplazo de Alfombras Tampa FL","Instalador de Alfombras","/images/about-team.jpg","Remoción completa e instalación de alfombra nueva para hogares y oficinas.","Remoción de alfombra vieja","Inspección de subpiso","Instalación de acolchado nuevo","Transiciones sin costuras","Opciones resistentes a mascotas y manchas","Entrega en la misma semana"),
("stair-carpet","Alfombra para Escaleras Tampa FL","Instalador de Alfombras","/images/gallery-lvp.jpg","Instalación profesional de alfombra en escaleras estilo waterfall y Hollywood.","Método waterfall","Estilo Hollywood wrap","Experiencia en escaleras bullnose","Acolchado antideslizante","Alfombra a juego con pasillos","Instalación enfocada en seguridad"),
]

CAT_MAP = {"Contratista de Pisos":"flooring","Contratista de Azulejos":"tile","Contratista de Pisos de Madera":"wood","Instalador de Alfombras":"carpet"}
CAT_ES = {"flooring":"Contratista de Pisos","tile":"Contratista de Azulejos","wood":"Pisos de Madera","carpet":"Instalador de Alfombras"}

def header(lang, active_path=""):
    nav = NAV_ES if lang == "es" else NAV_EN
    prefix = "/es" if lang == "es" else ""
    en_active = "active" if lang == "en" else ""
    es_active = "active" if lang == "es" else ""
    home = "/es/" if lang == "es" else "/"
    nav_html = ""
    for label, href in nav:
        cls = ' class="active"' if href == active_path or (active_path and href.rstrip('/') == active_path.rstrip('/')) else ""
        nav_html += f'<a href="{href}"{cls}>{label}</a>'
    estimate = "Cotización Gratis" if lang == "es" else "Free Estimate"
    contact = f"{prefix}/contacto.html" if lang == "es" else "/contact.html"
    return f'''  <header class="site-header" role="banner">
    <div class="container header-inner">
      <a href="{home}" class="logo"><img src="/images/logo.png" alt="Suncoast Flooring & Epoxy" width="180" height="52"></a>
      <nav class="main-nav" role="navigation" aria-label="{'Navegación principal' if lang=='es' else 'Main navigation'}">{nav_html}</nav>
      <div class="header-cta">
        <div class="lang-switch" role="navigation" aria-label="Language">
          <a href="{prefix or '/'}" class="lang-btn {en_active}" hreflang="en" lang="en">EN</a>
          <a href="/es/" class="lang-btn {es_active}" hreflang="es" lang="es">ES</a>
        </div>
        <a href="tel:+18136660115" class="header-phone"><span>{PHONE}</span></a>
        <a href="{contact}" class="btn btn-primary">{estimate}</a>
      </div>
      <button class="mobile-toggle" aria-label="Menu"><span></span><span></span><span></span></button>
    </div>
  </header>'''

def footer(lang):
    sticky_call = "Llamar Ahora" if lang == "es" else "Call Now"
    sticky_est = "Cotización Gratis" if lang == "es" else "Free Estimate"
    contact = "/es/contacto.html" if lang == "es" else "/contact.html"
    return f'''  <footer class="site-footer"><div class="container"><div class="footer-bottom" style="border:none;padding-top:0;"><p>&copy; 2026 Suncoast Flooring &amp; Epoxy | 5005 W Laurel St, Suite 100, Tampa, FL 33607</p></div></div></footer>
  <div class="sticky-call"><div class="sticky-call-inner"><a href="tel:+18136660115" class="call-btn">&#128222; {sticky_call}</a><a href="{contact}" class="estimate-btn">{sticky_est}</a></div></div>
  <script src="/js/main.js" defer></script>'''

def head_seo(lang, title, desc, canonical_en, canonical_es, keywords=""):
    canon = canonical_es if lang == "es" else canonical_en
    locale = "es_US" if lang == "es" else "en_US"
    alt_locale = "en_US" if lang == "es" else "es_US"
    kw = f'  <meta name="keywords" content="{keywords}">' if keywords else ""
    schema_desc = desc.replace('"', '\\"')
    in_lang = "es-US" if lang == "es" else "en-US"
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <meta name="author" content="Suncoast Flooring & Epoxy">
  <meta name="geo.region" content="US-FL">
  <meta name="geo.placename" content="Tampa">
{kw}
  <link rel="canonical" href="{canon}">
  <link rel="alternate" hreflang="en" href="{canonical_en}">
  <link rel="alternate" hreflang="es" href="{canonical_es}">
  <link rel="alternate" hreflang="x-default" href="{canonical_en}">
  <link rel="icon" type="image/png" href="/images/logo.png">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canon}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{SITE}/images/hero-epoxy.jpg">
  <meta property="og:locale" content="{locale}">
  <meta property="og:locale:alternate" content="{alt_locale}">
  <meta property="og:site_name" content="Suncoast Flooring & Epoxy">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="indexnow" content="{INDEXNOW}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/styles.css">
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"LocalBusiness","name":"Suncoast Flooring & Epoxy","url":"{SITE}","telephone":"+1-813-666-0115","description":"{schema_desc}","address":{{"@type":"PostalAddress","streetAddress":"5005 W Laurel St, Suite 100","addressLocality":"Tampa","addressRegion":"FL","postalCode":"33607","addressCountry":"US"}},"inLanguage":"{in_lang}"}}
  </script>
</head>
<body>'''

def generate_spanish_homepage():
    path = os.path.join(ROOT, "es", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    ce, cs = f"{SITE}/", f"{SITE}/es/"
    content = head_seo("es",
        "Contratista de Pisos Tampa FL | Epoxy, Azulejo, Madera y Alfombra | Suncoast Flooring",
        "Suncoast Flooring & Epoxy es el contratista de pisos de confianza en Tampa Bay. Expertos en epoxy, azulejo, madera, vinilo y alfombras en Tampa, Clearwater, St. Pete y alrededores. Cotizaciones gratis. Llame al 813-666-0115.",
        ce, cs,
        "contratista de pisos Tampa, pisos de epoxy Tampa, instalación de azulejos Tampa, pisos de madera Tampa, instalador de alfombras Tampa Bay")
    content += header("es", "/es/")
    content += '''
  <main>
    <section class="hero" aria-label="Hero">
      <div class="hero-slideshow" aria-hidden="true">
        <div class="hero-slide active" style="background-image:url('/images/hero-epoxy.jpg')"></div>
        <div class="hero-slide" style="background-image:url('/images/gallery-marble-epoxy.jpg')"></div>
        <div class="hero-slide" style="background-image:url('/images/gallery-hardwood.jpg')"></div>
        <div class="hero-slide" style="background-image:url('/images/gallery-lvp.jpg')"></div>
        <div class="hero-slide" style="background-image:url('/images/service-tile.jpg')"></div>
      </div>
      <div class="hero-overlay"></div>
      <div class="hero-particles"></div>
      <div class="container hero-content">
        <div class="hero-badge"><span class="pulse-dot"></span> Contratista de Pisos #1 en Tampa Bay</div>
        <h1>Eleve Su Espacio con <em>Pisos Premium</em> y Epoxy</h1>
        <p>Epoxy, azulejo, madera, vinilo y alfombra — instalados por profesionales certificados de un solo equipo de confianza en Tampa. Garantía de satisfacción 100% en Hillsborough, Pinellas y Pasco.</p>
        <div class="hero-buttons">
          <a href="/es/contacto.html" class="btn btn-primary">Cotización Gratis</a>
          <a href="tel:+18136660115" class="btn btn-secondary">Llamar 813-666-0115</a>
        </div>
        <div class="hero-stats">
          <div class="stat-item"><strong data-count="15" data-suffix="+">15+</strong><span>Años de Experiencia</span></div>
          <div class="stat-item"><strong data-count="2500" data-suffix="+">2,500+</strong><span>Proyectos Completados</span></div>
          <div class="stat-item"><strong>28</strong><span>Servicios de Pisos</span></div>
        </div>
      </div>
      <div class="hero-slide-indicators"><button type="button" class="active" aria-label="Slide 1"></button><button type="button" aria-label="Slide 2"></button><button type="button" aria-label="Slide 3"></button><button type="button" aria-label="Slide 4"></button><button type="button" aria-label="Slide 5"></button></div>
    </section>
    <div class="showcase-strip" aria-hidden="true"><div class="showcase-track">
      <img src="/images/hero-epoxy.jpg" alt="" loading="lazy"><img src="/images/gallery-marble-epoxy.jpg" alt="" loading="lazy"><img src="/images/gallery-hardwood.jpg" alt="" loading="lazy"><img src="/images/gallery-lvp.jpg" alt="" loading="lazy"><img src="/images/gallery-herringbone.jpg" alt="" loading="lazy"><img src="/images/service-tile.jpg" alt="" loading="lazy"><img src="/images/service-epoxy.jpg" alt="" loading="lazy"><img src="/images/about-team.jpg" alt="" loading="lazy">
      <img src="/images/hero-epoxy.jpg" alt="" loading="lazy"><img src="/images/gallery-marble-epoxy.jpg" alt="" loading="lazy"><img src="/images/gallery-hardwood.jpg" alt="" loading="lazy"><img src="/images/gallery-lvp.jpg" alt="" loading="lazy"><img src="/images/gallery-herringbone.jpg" alt="" loading="lazy"><img src="/images/service-tile.jpg" alt="" loading="lazy"><img src="/images/service-epoxy.jpg" alt="" loading="lazy"><img src="/images/about-team.jpg" alt="" loading="lazy">
    </div></div>
    <section id="services"><div class="container">
      <div class="section-header reveal"><span class="section-label">Nuestros Servicios</span><h2>28 Servicios de Pisos en Tampa Bay</h2><p>Categorías verificadas de Google: Contratista de Pisos, Contratista de Azulejos, Contratista de Pisos de Madera e Instalador de Alfombras — todo desde una ubicación en Tampa.</p></div>
      <div class="category-tabs reveal">
        <button class="category-tab active" data-category="all" type="button">Todos</button>
        <button class="category-tab" data-category="flooring" type="button">Contratista de Pisos</button>
        <button class="category-tab" data-category="tile" type="button">Azulejos</button>
        <button class="category-tab" data-category="wood" type="button">Madera</button>
        <button class="category-tab" data-category="carpet" type="button">Alfombras</button>
      </div>
      <div class="services-grid">
'''
    for slug, title, cat, img, desc, *features in SERVICES[:12]:
        ck = CAT_MAP[cat]
        short = title.split(" Tampa")[0]
        content += f'''        <article class="service-card reveal" data-category="{ck}"><img src="{img}" alt="{title}" loading="lazy"><div class="service-card-body"><span class="service-category-tag">{cat}</span><h3>{short}</h3><p>{desc[:80]}...</p><a href="/es/servicios/{slug}.html" class="service-link">Ver Detalles &rarr;</a></div></article>\n'''
    content += '''      </div>
      <div style="text-align:center;margin-top:2.5rem;" class="reveal"><a href="/es/servicios/" class="btn btn-outline">Ver Los 28 Servicios</a></div>
    </div></section>
    <section id="why-us" class="section-bg-image" style="background-image:url('/images/gallery-marble-epoxy.jpg')"><div class="container">
      <div class="section-header reveal"><span class="section-label">Por Qué Suncoast</span><h2>El Equipo de Pisos Más Confiable de Tampa Bay</h2><p>Una ubicación. Un equipo. Todos los revestimientos. Sin subcontratistas — nunca.</p></div>
      <div class="why-grid reveal">
        <div class="why-card"><div class="why-icon">&#127942;</div><h3>15+ Años</h3><p>Más de una década transformando hogares y negocios en Tampa Bay.</p></div>
        <div class="why-card"><div class="why-icon">&#128737;</div><h3>Licenciado y Asegurado</h3><p>Licencia completa para todos los revestimientos con cobertura total.</p></div>
        <div class="why-card"><div class="why-icon">&#128170;</div><h3>Sin Subcontratistas</h3><p>Nuestros propios instaladores certificados en cada trabajo.</p></div>
        <div class="why-card"><div class="why-icon">&#11088;</div><h3>5 Estrellas</h3><p>Cientos de reseñas de 5 estrellas en Google, Yelp y Facebook.</p></div>
      </div>
    </div></section>
    <section><div class="container"><div class="cta-banner reveal"><h2>¿Listo Para Transformar Sus Pisos?</h2><p>Cotización gratis de los expertos en pisos de Tampa Bay. Licenciado, asegurado y comprometido con su satisfacción.</p><div class="cta-buttons"><a href="tel:+18136660115" class="btn btn-gold">Llamar 813-666-0115</a><a href="/es/contacto.html" class="btn btn-secondary">Solicitar Cotización</a></div>
      <div class="trust-badges"><span class="trust-badge">&#10003; Licenciado y Asegurado</span><span class="trust-badge">&#10003; Cotizaciones Gratis</span><span class="trust-badge">&#10003; Garantía 100%</span><span class="trust-badge">&#10003; Hablamos Español</span></div>
    </div></div></section>
  </main>\n'''
    content += footer("es") + "\n</body>\n</html>"
    open(path, "w").write(content)
    print("es/index.html")

def generate_spanish_service_pages():
    os.makedirs(os.path.join(ROOT, "es", "servicios"), exist_ok=True)
    for slug, title, cat, img, desc, *features in SERVICES:
        ce = f"{SITE}/services/{slug}.html"
        cs = f"{SITE}/es/servicios/{slug}.html"
        fl = "".join(f"<li>{f}</li>" for f in features)
        content = head_seo("es", f"{title} | Suncoast Flooring & Epoxy", f"{desc} Servimos Tampa, Clearwater, St. Pete y Tampa Bay. Cotizaciones gratis. Llame al {PHONE}.", ce, cs)
        content += header("es", "/es/servicios/")
        content += f'''
  <main><div class="page-hero"><div class="container">
    <nav class="breadcrumb"><a href="/es/">Inicio</a><span>/</span><a href="/es/servicios/">Servicios</a><span>/</span><span>{title.split(" Tampa")[0]}</span></nav>
    <h1>{title}</h1><p>{desc}</p>
  </div></div>
  <section><div class="container service-detail-grid">
    <div class="reveal"><span class="section-label">{cat}</span>
      <h2>{title.split(" Tampa")[0]} Profesional en Tampa Bay</h2>
      <p style="margin:1rem 0;color:var(--gray-700);">{desc} Suncoast Flooring &amp; Epoxy es un {cat.lower()} licenciado y asegurado sirviendo Hillsborough, Pinellas y Pasco desde Tampa.</p>
      <ul class="feature-list">{fl}</ul>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;margin-top:2rem;">
        <a href="tel:+18136660115" class="btn btn-primary">Llamar {PHONE}</a>
        <a href="/es/contacto.html" class="btn btn-outline">Cotización Gratis</a>
      </div>
    </div>
    <div class="service-detail-image reveal"><img src="{img}" alt="{title}" loading="lazy"></div>
  </div></section>
  <section><div class="container"><div class="cta-banner reveal"><h2>Cotización Gratis de {title.split(" Tampa")[0]}</h2><p>Una ubicación en Tampa. Todo Tampa Bay. Licenciado, asegurado y 5 estrellas.</p><div class="cta-buttons"><a href="tel:+18136660115" class="btn btn-gold">Llamar {PHONE}</a><a href="/es/contacto.html" class="btn btn-secondary">Solicitar Cotización</a></div></div></div></section>
  </main>\n'''
        content += footer("es") + "\n</body>\n</html>"
        open(os.path.join(ROOT, "es", "servicios", f"{slug}.html"), "w").write(content)
    # services index
    cards = ""
    for slug, title, cat, img, desc, *rest in SERVICES:
        ck = CAT_MAP[cat]
        cards += f'<article class="service-card reveal" data-category="{ck}"><img src="{img}" alt="{title}" loading="lazy"><div class="service-card-body"><span class="service-category-tag">{cat}</span><h3>{title.split(" Tampa")[0]}</h3><p>{desc[:70]}...</p><a href="/es/servicios/{slug}.html" class="service-link">Ver Detalles &rarr;</a></div></article>\n'
    ce, cs = f"{SITE}/services/", f"{SITE}/es/servicios/"
    idx = head_seo("es", "28 Servicios de Pisos Tampa | Epoxy, Azulejo, Madera, Alfombra", "28 servicios profesionales de pisos en Tampa Bay. Contratista de Pisos, Azulejos, Madera y Alfombras. Cotizaciones gratis.", ce, cs)
    idx += header("es", "/es/servicios/")
    idx += f'''<main><div class="page-hero"><div class="container"><nav class="breadcrumb"><a href="/es/">Inicio</a><span>/</span><span>Servicios</span></nav><h1>28 Servicios Expertos de Pisos en Tampa</h1><p>Todos los revestimientos de un solo equipo licenciado en Tampa.</p></div></div>
<section><div class="container"><div class="category-tabs reveal" style="margin-bottom:2.5rem;">
<button class="category-tab active" data-category="all" type="button">Todos (28)</button>
<button class="category-tab" data-category="flooring" type="button">Contratista de Pisos (15)</button>
<button class="category-tab" data-category="tile" type="button">Azulejos (6)</button>
<button class="category-tab" data-category="wood" type="button">Madera (4)</button>
<button class="category-tab" data-category="carpet" type="button">Alfombras (3)</button>
</div><div class="services-grid">{cards}</div></div></section></main>\n'''
    idx += footer("es") + "\n</body>\n</html>"
    open(os.path.join(ROOT, "es", "servicios", "index.html"), "w").write(idx)
    print(f"es/servicios: {len(SERVICES)} pages")

def generate_spanish_static_pages():
    pages = {
        "contacto.html": ("Contacto | Cotización Gratis Tampa | Suncoast Flooring",
            "Contacte a Suncoast Flooring & Epoxy para cotización gratis en Tampa Bay. 5005 W Laurel St, Tampa, FL. Llame al 813-666-0115.",
            "/contact.html", "/es/contacto.html", "/es/contacto.html",
            '''<main><div class="page-hero"><div class="container"><h1>Contáctenos</h1><p>Cotización gratis sin compromiso de los expertos en pisos de Tampa.</p></div></div>
<section><div class="container contact-grid"><div>
<div class="contact-info-card reveal"><h3>&#128205; Dirección</h3><p>5005 W Laurel St, Suite 100<br>Tampa, FL 33607</p></div>
<div class="contact-info-card reveal"><h3>&#128222; Teléfono</h3><p><a href="tel:+18136660115" style="font-size:1.25rem;font-weight:700;color:var(--teal);">813-666-0115</a></p></div>
<div class="contact-info-card reveal"><h3>&#9993; Email</h3><p><a href="mailto:info@suncoastflooring.com">info@suncoastflooring.com</a></p></div>
<div class="contact-info-card reveal"><h3>&#128337; Horario</h3><p>Lunes – Sábado: 9 AM – 7 PM<br>Domingos cerrado</p></div>
<div class="map-embed reveal"><iframe src="https://maps.google.com/maps?q=5005+W+Laurel+St+Suite+100+Tampa+FL+33607&output=embed" title="Mapa Suncoast Flooring" loading="lazy" style="border:0;width:100%;height:360px;"></iframe></div>
</div><form class="contact-form reveal" id="contact-form"><h2>Enviar Mensaje</h2>
<div class="form-group"><label for="name">Nombre Completo *</label><input type="text" id="name" name="name" required placeholder="Su nombre"></div>
<div class="form-group"><label for="email">Email *</label><input type="email" id="email" name="email" required placeholder="su@email.com"></div>
<div class="form-group"><label for="phone">Teléfono *</label><input type="tel" id="phone" name="phone" required placeholder="(813) 555-0100"></div>
<div class="form-group"><label for="message">Mensaje *</label><textarea id="message" name="message" required placeholder="Cuéntenos sobre su proyecto..."></textarea></div>
<button type="submit" class="btn btn-primary" style="width:100%;">Enviar Mensaje</button>
<p style="margin-top:1rem;text-align:center;font-size:0.85rem;color:var(--gray-500);">¿Prefiere hablar? Llame al <a href="tel:+18136660115">813-666-0115</a></p>
</form></div></section></main>'''),
        "nosotros.html": ("Nosotros | Expertos en Pisos Tampa | Suncoast Flooring",
            "Conozca Suncoast Flooring & Epoxy — contratista de pisos de confianza en Tampa Bay con 15+ años de experiencia.",
            "/about.html", "/es/nosotros.html", "/es/nosotros.html",
            '''<main><div class="page-hero"><div class="container"><h1>Construidos en Integridad, Impulsados por Calidad</h1><p>15+ años transformando hogares y negocios en Tampa Bay.</p></div></div>
<section><div class="container about-grid"><div class="reveal"><span class="section-label">Nuestra Historia</span><h2>Los Expertos en Pisos de Tampa Bay</h2>
<p style="margin:1rem 0;color:var(--gray-700);">Suncoast Flooring &amp; Epoxy comenzó con una visión simple: traer artesanía honesta y de alta calidad de vuelta al área de Tampa Bay. Por más de 15 años, nuestro equipo ha transformado miles de espacios residenciales y comerciales.</p>
<p style="color:var(--gray-700);"><strong>Una ubicación. Un equipo. Todo Tampa Bay.</strong> Operamos desde 5005 W Laurel St, Suite 100 — nunca subcontratamos a instaladores no capacitados.</p>
<a href="/es/contacto.html" class="btn btn-primary" style="margin-top:2rem;">Cotización Gratis</a></div>
<div class="about-image reveal"><img src="/images/about-team.jpg" alt="Equipo Suncoast Flooring Tampa" loading="lazy"></div></div></section></main>'''),
        "portafolio.html": ("Portafolio de Pisos Tampa | Proyectos Epoxy y Madera | Suncoast",
            "Vea nuestro portafolio de epoxy, madera, LVP y azulejo en Tampa, Clearwater, St. Pete y Tampa Bay.",
            "/portfolio.html", "/es/portafolio.html", "/es/portafolio.html",
            '''<main><div class="page-hero"><div class="container"><h1>Transformaciones de Pisos Destacadas</h1><p>Artesanía de calidad en epoxy, madera, vinilo y azulejo en Tampa Bay.</p></div></div>
<section><div class="container"><div class="gallery-grid">
<div class="gallery-item reveal"><img src="/images/gallery-hardwood.jpg" alt="Madera Tampa" loading="lazy"><div class="gallery-overlay"><h4>Madera</h4><span>Tampa, FL</span></div></div>
<div class="gallery-item reveal"><img src="/images/gallery-marble-epoxy.jpg" alt="Epoxy Clearwater" loading="lazy"><div class="gallery-overlay"><h4>Epoxy Mármol</h4><span>Clearwater, FL</span></div></div>
<div class="gallery-item reveal"><img src="/images/gallery-lvp.jpg" alt="LVP St Pete" loading="lazy"><div class="gallery-overlay"><h4>Vinilo de Lujo</h4><span>St. Petersburg, FL</span></div></div>
<div class="gallery-item reveal"><img src="/images/gallery-herringbone.jpg" alt="Espiga Brandon" loading="lazy"><div class="gallery-overlay"><h4>Patrón Espiga</h4><span>Brandon, FL</span></div></div>
<div class="gallery-item reveal"><img src="/images/hero-epoxy.jpg" alt="Garaje epoxy" loading="lazy"><div class="gallery-overlay"><h4>Epoxy de Garaje</h4><span>Wesley Chapel, FL</span></div></div>
<div class="gallery-item reveal"><img src="/images/service-tile.jpg" alt="Azulejo Tampa" loading="lazy"><div class="gallery-overlay"><h4>Azulejo</h4><span>South Tampa, FL</span></div></div>
</div></div></section></main>'''),
    }
    for fname, (title, desc, en_path, es_path, active, body) in pages.items():
        ce = SITE + en_path
        cs = SITE + es_path
        html = head_seo("es", title, desc, ce, cs) + header("es", active) + body + footer("es") + "\n</body>\n</html>"
        open(os.path.join(ROOT, "es", fname), "w").write(html)
    # service areas index
    ce, cs = f"{SITE}/service-areas/", f"{SITE}/es/areas-de-servicio/"
    sa = head_seo("es", "Áreas de Servicio Tampa Bay | Suncoast Flooring", "Servimos Tampa, Clearwater, St. Pete, Brandon, Wesley Chapel y todo Tampa Bay desde una ubicación en Tampa.", ce, cs)
    sa += header("es", "/es/areas-de-servicio/")
    sa += '''<main><div class="page-hero"><div class="container"><h1>Áreas Que Servimos</h1><p>Epoxy, LVP, madera, azulejo y alfombra en todo Tampa Bay desde Tampa.</p></div></div>
<section><div class="container"><div class="areas-grid reveal">
<a href="/es/areas-de-servicio/tampa.html" class="area-tag">Tampa</a><a href="/es/areas-de-servicio/clearwater.html" class="area-tag">Clearwater</a>
<a href="/es/areas-de-servicio/st-petersburg.html" class="area-tag">St. Petersburg</a><a href="/es/areas-de-servicio/brandon.html" class="area-tag">Brandon</a>
<a href="/es/areas-de-servicio/wesley-chapel.html" class="area-tag">Wesley Chapel</a><span class="area-tag">Riverview</span><span class="area-tag">Largo</span>
<span class="area-tag">Condado de Hillsborough</span><span class="area-tag">Condado de Pinellas</span><span class="area-tag">Condado de Pasco</span>
</div></div></section></main>\n''' + footer("es") + "\n</body>\n</html>"
    os.makedirs(os.path.join(ROOT, "es", "areas-de-servicio"), exist_ok=True)
    open(os.path.join(ROOT, "es", "areas-de-servicio", "index.html"), "w").write(sa)
    # key city pages
    cities = [
        ("tampa","Tampa","El corazón de Hillsborough County. Especialistas en epoxy de garaje, LVP y epoxy comercial."),
        ("clearwater","Clearwater","Condos frente al mar, azulejo resistente a humedad y epoxy UV-estable en Pinellas."),
        ("st-petersburg","St. Petersburg","Epoxy, madera, LVP y azulejo para hogares y negocios en St. Pete."),
        ("brandon","Brandon","Madera espiga, epoxy de garaje y transformaciones LVP para hogares en Brandon."),
        ("wesley-chapel","Wesley Chapel","Epoxy, azulejo, alfombra y vinilo en comunidades de Pasco County."),
    ]
    for slug, city, desc in cities:
        ce = f"{SITE}/service-areas/{slug}.html"
        cs = f"{SITE}/es/areas-de-servicio/{slug}.html"
        p = head_seo("es", f"Contratista de Pisos {city} FL | Suncoast Flooring", f"Contratista de pisos en {city}, FL. Epoxy, azulejo, madera, vinilo y alfombra. Cotizaciones gratis.", ce, cs)
        p += header("es", "/es/areas-de-servicio/")
        p += f'''<main><div class="page-hero"><div class="container"><h1>Pisos y Epoxy en {city}, FL</h1><p>{desc}</p></div></div>
<section><div class="container"><p style="max-width:700px;margin:0 auto 2rem;color:var(--gray-700);">{desc}</p>
<div class="cta-buttons" style="justify-content:center;display:flex;gap:1rem;"><a href="tel:+18136660115" class="btn btn-primary">Llamar {PHONE}</a><a href="/es/contacto.html" class="btn btn-outline">Cotización Gratis</a></div></div></section></main>\n'''
        p += footer("es") + "\n</body>\n</html>"
        open(os.path.join(ROOT, "es", "areas-de-servicio", f"{slug}.html"), "w").write(p)
    # blog index
    os.makedirs(os.path.join(ROOT, "es", "blog"), exist_ok=True)
    ce, cs = f"{SITE}/blog/", f"{SITE}/es/blog/"
    bi = head_seo("es", "Blog de Pisos Tampa Bay | Consejos y Guías | Suncoast Flooring", "Consejos expertos sobre pisos para propietarios en Tampa Bay. Epoxy, azulejo, madera y más.", ce, cs)
    bi += header("es", "/es/blog/")
    bi += '''<main><div class="page-hero"><div class="container"><h1>Consejos y Guías de Pisos</h1><p>Todo lo que necesita saber sobre pisos — de nuestros contratistas certificados.</p></div></div>
<section><div class="container"><div class="blog-grid">
<article class="blog-card reveal"><a href="/es/blog/por-que-elegir-suncoast-tampa.html"><img src="/images/about-team.jpg" alt="Por qué elegir Suncoast" loading="lazy"></a><div class="blog-card-body"><h3><a href="/es/blog/por-que-elegir-suncoast-tampa.html">Por Qué Tampa Elige Suncoast Flooring</a></h3><p>15+ años, 2,500+ proyectos y garantía 100% — lo que nos distingue.</p><a href="/es/blog/por-que-elegir-suncoast-tampa.html" class="service-link">Leer &rarr;</a></div></article>
<article class="blog-card reveal"><a href="/es/blog/mejor-piso-humedad-tampa.html"><img src="/images/gallery-lvp.jpg" alt="Mejor piso humedad Tampa" loading="lazy"></a><div class="blog-card-body"><h3><a href="/es/blog/mejor-piso-humedad-tampa.html">Mejor Piso para la Humedad de Tampa</a></h3><p>¿Qué pisos sobreviven el calor y humedad de Florida?</p><a href="/es/blog/mejor-piso-humedad-tampa.html" class="service-link">Leer &rarr;</a></div></article>
<article class="blog-card reveal"><a href="/es/blog/mejores-empresa-pisos-tampa.html"><img src="/images/gallery-marble-epoxy.jpg" alt="Mejor empresa pisos Tampa" loading="lazy"></a><div class="blog-card-body"><h3><a href="/es/blog/mejores-empresa-pisos-tampa.html">10 Razones Por Las Que Somos Los Mejores</a></h3><p>Licenciado, sin subcontratistas, obsesionados con la calidad.</p><a href="/es/blog/mejores-empresa-pisos-tampa.html" class="service-link">Leer &rarr;</a></div></article>
</div></div></section></main>\n''' + footer("es") + "\n</body>\n</html>"
    open(os.path.join(ROOT, "es", "blog", "index.html"), "w").write(bi)
    # blog articles
    blogs = [
        ("por-que-elegir-suncoast-tampa.html", "Por Qué Tampa Elige Suncoast Flooring & Epoxy",
         "why-choose-suncoast-flooring-tampa.html",
         '''<p>Cuando se trata de pisos en Tampa Bay, los propietarios tienen muchas opciones. ¿Por qué más de 2,500 familias confían en <strong>Suncoast Flooring &amp; Epoxy</strong>? Después de 15+ años sirviendo Hillsborough, Pinellas y Pasco, la respuesta es simple: tratamos cada piso como si fuera nuestro.</p>
<h2>Un Equipo, Una Ubicación, Cero Subcontratistas</h2><p>Cada proyecto Suncoast es completado por nuestros propios instaladores certificados desde Tampa — 5005 W Laurel St, Suite 100.</p>
<h2>Todos los Revestimientos, Un Solo Equipo Experto</h2><ul><li>Pisos de epoxy — metálico, escamas, comercial y residencial</li><li>Instalación de azulejos — cerámica, porcelana, piedra natural</li><li>Madera y engineered — instalar, refinar y reparar</li><li>Vinilo de lujo y laminado</li><li>Instalación y reemplazo de alfombras</li></ul>
<p>Llame al <a href="tel:+18136660115">813-666-0115</a> o <a href="/es/contacto.html">solicite su cotización gratis</a>.</p>'''),
        ("mejor-piso-humedad-tampa.html", "Mejor Piso para la Humedad y Clima de Tampa",
         "best-flooring-tampa-humidity.html",
         '''<p>Tampa Bay promedia más del 90% de humedad en verano. El piso equivocado causa deformación, moho y reemplazos costosos.</p>
<h2>1. Vinilo de Lujo (LVP) — Mejor Opción General</h2><p>100% impermeable, ideal para humedad, derrames y mascotas. <a href="/es/servicios/luxury-vinyl-plank.html">Instalación LVP</a>.</p>
<h2>2. Porcelana — Mejor para Áreas Húmedas</h2><p>Naturalmente resistente a la humedad. <a href="/es/servicios/porcelain-tile.html">Servicios de azulejo</a>.</p>
<h2>3. Epoxy — Mejor para Garajes</h2><p>Barrera impermeable sin juntas. <a href="/es/servicios/garage-epoxy.html">Epoxy de garaje</a>.</p>
<p><a href="/es/contacto.html">Consulta gratis</a> — <a href="tel:+18136660115">813-666-0115</a>.</p>'''),
        ("mejores-empresa-pisos-tampa.html", "10 Razones Por Las Que Suncoast Es la Mejor Empresa de Pisos en Tampa",
         "why-suncoast-is-best-flooring-company.html",
         '''<ol><li><strong>15+ años</strong> de experiencia en Tampa Bay</li><li><strong>2,500+ proyectos</strong> completados</li><li><strong>Licencia</strong> para todos los revestimientos</li><li><strong>Sin subcontratistas</strong> — nuestro propio equipo</li><li><strong>Una ubicación</strong> en Tampa</li><li><strong>Garantía 100%</strong> de satisfacción</li><li><strong>Cotizaciones gratis</strong></li><li><strong>Experiencia</strong> con clima de Florida</li><li><strong>5 estrellas</strong> en Google</li><li><strong>Materiales</strong> de grado industrial</li></ol>
<p><a href="/es/contacto.html">Solicite su cotización gratis</a> o llame al <a href="tel:+18136660115">813-666-0115</a>.</p>'''),
    ]
    for es_slug, es_title, en_slug, body in blogs:
        ce = f"{SITE}/blog/{en_slug}"
        cs = f"{SITE}/es/blog/{es_slug}"
        b = head_seo("es", f"{es_title} | Blog Suncoast Flooring", es_title + " — consejos de expertos en pisos para Tampa Bay.", ce, cs)
        b += header("es", "/es/blog/")
        b += f'<main><div class="page-hero"><div class="container"><h1>{es_title}</h1></div></div><section><div class="container article-content reveal">{body}</div></section></main>\n'
        b += footer("es") + "\n</body>\n</html>"
        open(os.path.join(ROOT, "es", "blog", es_slug), "w").write(b)
    print("Spanish static pages done")

# URL mapping EN -> ES for hreflang patching
URL_MAP = {
    "/": "/es/",
    "/index.html": "/es/",
    "/about.html": "/es/nosotros.html",
    "/contact.html": "/es/contacto.html",
    "/portfolio.html": "/es/portafolio.html",
    "/services/": "/es/servicios/",
    "/service-areas/": "/es/areas-de-servicio/",
    "/blog/": "/es/blog/",
}
for slug, *_ in SERVICES:
    URL_MAP[f"/services/{slug}.html"] = f"/es/servicios/{slug}.html"
for slug in ["tampa","clearwater","st-petersburg","brandon","wesley-chapel","riverview","largo","palm-harbor"]:
    URL_MAP[f"/service-areas/{slug}.html"] = f"/es/areas-de-servicio/{slug}.html"
URL_MAP["/blog/why-choose-suncoast-flooring-tampa.html"] = "/es/blog/por-que-elegir-suncoast-tampa.html"
URL_MAP["/blog/best-flooring-tampa-humidity.html"] = "/es/blog/mejor-piso-humedad-tampa.html"
URL_MAP["/blog/why-suncoast-is-best-flooring-company.html"] = "/es/blog/mejores-empresa-pisos-tampa.html"
URL_MAP["/blog/epoxy-garage-floors-tampa-guide.html"] = "/es/blog/"
URL_MAP["/blog/how-to-choose-flooring-contractor-tampa.html"] = "/es/blog/"
URL_MAP["/blog/tile-vs-hardwood-vs-vinyl-florida.html"] = "/es/blog/"

LANG_SWITCH_EN = '''        <div class="lang-switch" role="navigation" aria-label="Language">
          <a href="/" class="lang-btn active" hreflang="en" lang="en">EN</a>
          <a href="/es/" class="lang-btn" hreflang="es" lang="es">ES</a>
        </div>
'''

def patch_english_pages():
    for fpath in glob.glob(os.path.join(ROOT, "**/*.html"), recursive=True):
        if "/es/" in fpath or "/.git/" in fpath:
            continue
        with open(fpath) as f:
            html = f.read()
        if 'class="lang-switch"' in html:
            continue
        rel = "/" + os.path.relpath(fpath, ROOT).replace("\\", "/")
        if rel.endswith("index.html"):
            if rel == "/index.html":
                en_url = f"{SITE}/"
            elif rel.startswith("/services/"):
                en_url = f"{SITE}/services/"
            elif rel.startswith("/service-areas/"):
                en_url = f"{SITE}/service-areas/"
            elif rel.startswith("/blog/"):
                en_url = f"{SITE}/blog/"
            else:
                en_url = SITE + rel.replace("/index.html", "/")
        else:
            en_url = SITE + rel
        es_path = URL_MAP.get(rel.replace("/index.html", "/") if rel.endswith("index.html") else rel, "/es/")
        if rel.endswith("index.html") and rel != "/index.html":
            key = rel.rsplit("/", 1)[0] + "/"
            es_path = URL_MAP.get(key, "/es/")
        es_url = SITE + es_path if not es_path.startswith("http") else es_path
        # hreflang
        if 'hreflang="en"' not in html:
            hreflang = f'  <link rel="alternate" hreflang="en" href="{en_url}">\n  <link rel="alternate" hreflang="es" href="{es_url}">\n  <link rel="alternate" hreflang="x-default" href="{en_url}">\n'
            html = html.replace('<link rel="canonical"', hreflang + '  <link rel="canonical"', 1)
        # lang switch - customize ES link per page
        es_link = es_path if es_path.startswith("/") else "/es/"
        switch = f'''        <div class="lang-switch" role="navigation" aria-label="Language">
          <a href="{en_url.replace(SITE,'') if en_url.startswith(SITE) else '/'}" class="lang-btn active" hreflang="en" lang="en">EN</a>
          <a href="{es_link}" class="lang-btn" hreflang="es" lang="es">ES</a>
        </div>
'''
        if '<div class="header-cta">' in html and 'lang-switch' not in html:
            html = html.replace('<div class="header-cta">', '<div class="header-cta">\n' + switch, 1)
        # ensure indexnow
        if 'indexnow' not in html:
            html = html.replace('</head>', f'  <meta name="indexnow" content="{INDEXNOW}">\n</head>', 1)
        with open(fpath, 'w') as f:
            f.write(html)
    print("English pages patched")

def generate_sitemap():
    today = "2026-07-23"
    entries = []
    for fpath in sorted(glob.glob(os.path.join(ROOT, "**/*.html"), recursive=True)):
        if "/.git/" in fpath:
            continue
        rel = os.path.relpath(fpath, ROOT).replace("\\", "/")
        if rel == "index.html":
            url = f"{SITE}/"
            pri, freq = "1.0", "weekly"
        elif rel.endswith("/index.html"):
            url = f"{SITE}/{rel.replace('index.html','')}"
            pri, freq = "0.9", "weekly"
        elif rel.startswith("es/"):
            url = f"{SITE}/{rel}"
            pri, freq = "0.85", "weekly" if "blog" in rel else "monthly"
        else:
            url = f"{SITE}/{rel}"
            pri, freq = "0.8", "monthly"
        entries.append((url, pri, freq))
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for url, pri, freq in entries:
        xml += f'  <url><loc>{url}</loc><lastmod>{today}</lastmod><changefreq>{freq}</changefreq><priority>{pri}</priority></url>\n'
    xml += '</urlset>\n'
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml)
    print(f"sitemap: {len(entries)} URLs")

if __name__ == "__main__":
    generate_spanish_homepage()
    generate_spanish_service_pages()
    generate_spanish_static_pages()
    patch_english_pages()
    generate_sitemap()
    print("Done!")
