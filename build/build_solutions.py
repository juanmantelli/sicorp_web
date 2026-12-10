#!/usr/bin/env python3
"""Static generator for SICORP individual solution pages (/soluciones/{slug}/index.html)."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "build" / "data" / "solutions.json"
BASE_URL = "https://sicorpsrl.com.ar"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def render_brand(sol: dict) -> str:
    return f'<span class="sicorp-si">{esc(sol["prefix"])}</span>{esc(sol["suffix"])}'


def render_navbar(active_slug: str, solutions: list) -> str:
    dropdown_items = []
    for s in solutions:
        active_cls = " active" if s["slug"] == active_slug else ""
        dropdown_items.append(
            f'                        <a href="/soluciones/{s["slug"]}/" class="dropdown-item{active_cls}">'
            f'{render_brand(s)} — {esc(s["badge"].title())}</a>'
        )
    items_html = "\n".join(dropdown_items)
    return f'''    <!-- Navbar Start -->
    <nav class="navbar navbar-expand-lg sticky-top p-0 px-4 px-lg-5">
        <a href="/" class="navbar-brand navbar-brand-modern d-flex align-items-center me-auto">
            <img class="brand-logo-sin-fondo-header" src="/img/logosicorpsinfondo.png" alt="SICORP — Organizaciones Inteligentes">
        </a>
        <button type="button" class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#navbarCollapse" aria-label="Abrir navegación">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarCollapse">
            <div class="navbar-nav ms-auto p-4 p-lg-0">
                <a href="/" class="nav-item nav-link">Inicio</a>
                <div class="nav-item dropdown">
                    <a href="/suite.html" class="nav-link dropdown-toggle active" data-bs-toggle="dropdown">Soluciones</a>
                    <div class="dropdown-menu m-0">
{items_html}
                        <div class="dropdown-divider"></div>
                        <a href="/suite.html" class="dropdown-item">Ver toda la Suite SICORP</a>
                    </div>
                </div>
                <a href="/capacidades.html" class="nav-item nav-link">Capacidades</a>
                <a href="/industrias.html" class="nav-item nav-link">Industrias</a>
                <a href="/casos.html" class="nav-item nav-link">Casos de Éxito</a>
                <a href="/nosotros.html" class="nav-item nav-link">Nosotros</a>
            </div>
            <a href="/diagnostico.html?origen={active_slug}" class="btn btn-primary ms-lg-4 rounded-pill px-4" style="font-size: 13px; font-weight: 600; white-space: nowrap;">Solicitá una demo</a>
        </div>
    </nav>
    <!-- Navbar End -->'''


def render_footer(active_slug: str) -> str:
    return f'''    <!-- Footer Start -->
    <div class="container-fluid bg-dark text-body footer mt-5 pt-5 wow fadeIn" data-wow-delay="0.1s">
        <div class="container py-5">
            <div class="row g-5">
                <div class="col-lg-4 col-md-6">
                    <div class="d-flex align-items-center mb-4">
                        <img src="/img/logo_sicorp_transparente.png" alt="SICORP — Organizaciones Inteligentes" style="height: 40px; margin-right: 15px;">
                        <h5 class="text-white m-0 font-secondary" style="font-weight: 700 !important;">SICORP</h5>
                    </div>
                    <p class="mb-4">Transformamos empresas en organizaciones inteligentes. Integramos personas, procesos, datos e inteligencia artificial mediante soluciones adaptables.</p>
                    <div class="d-flex pt-2">
                        <a class="btn btn-square btn-outline-light rounded-circle me-1" href="https://wa.me/5493364027967" target="_blank" rel="noopener" aria-label="WhatsApp SICORP" data-track-whatsapp="footer-{active_slug}"><i class="fab fa-whatsapp"></i></a>
                        <a class="btn btn-square btn-outline-light rounded-circle me-1" href="https://www.linkedin.com/in/leandro-moisello-2391b34a" target="_blank" rel="noopener" aria-label="LinkedIn SICORP"><i class="fab fa-linkedin-in"></i></a>
                        <a class="btn btn-square btn-outline-light rounded-circle me-1" href="https://www.instagram.com/sicorp.srl/" target="_blank" rel="noopener" aria-label="Instagram SICORP"><i class="fab fa-instagram"></i></a>
                    </div>
                </div>
                <div class="col-lg-2 col-md-6">
                    <h5 class="text-white mb-4 font-secondary">Navegación</h5>
                    <a class="btn btn-link" href="/">Inicio</a>
                    <a class="btn btn-link" href="/suite.html">Suite SICORP</a>
                    <a class="btn btn-link" href="/capacidades.html">Capacidades</a>
                    <a class="btn btn-link" href="/industrias.html">Industrias</a>
                    <a class="btn btn-link" href="/casos.html">Casos de Éxito</a>
                    <a class="btn btn-link" href="/nosotros.html">Nosotros</a>
                    <a class="btn btn-link" href="/diagnostico.html?origen=footer-{active_slug}">Contacto</a>
                </div>
                <div class="col-lg-3 col-md-6">
                    <h5 class="text-white mb-4 font-secondary">Contacto Directo</h5>
                    <p class="mb-2"><i class="fa fa-map-marker-alt text-primary me-3"></i>San Nicolás de los Arroyos, Argentina</p>
                    <p class="mb-2"><i class="fa fa-phone-alt text-primary me-3"></i>+54 9 3364027967</p>
                    <p class="mb-2"><i class="far fa-clock text-primary me-3"></i>Lunes a Viernes: 9:00 a 15:00 hs</p>
                </div>
                <div class="col-lg-3 col-md-6">
                    <h5 class="text-white mb-4 font-secondary">Soluciones</h5>
                    <a class="btn btn-link" href="/soluciones/sierp/"><span class="sicorp-si">Si</span>ERP (Gestión Empresarial)</a>
                    <a class="btn btn-link" href="/soluciones/sisync/"><span class="sicorp-si">Si</span>Sync (Gestión de RRHH)</a>
                    <a class="btn btn-link" href="/soluciones/siprov/"><span class="sicorp-si">Si</span>Prov (Compras y Proveedores)</a>
                    <a class="btn btn-link" href="/soluciones/sicopilot/"><span class="sicorp-si">Si</span>Copilot (IA Empresarial)</a>
                    <a class="btn btn-link" href="/soluciones/sicheck/"><span class="sicorp-si">Si</span>Check (Asistencia Móvil)</a>
                    <a class="btn btn-link" href="/suite.html#sifleet"><span class="sicorp-si">Si</span>Fleet (Gestión de Flotas)</a>
                    <a class="btn btn-link" href="/suite.html#sistore"><span class="sicorp-si">Si</span>Store (Gestión de Tiendas)</a>
                    <a class="btn btn-link" href="/suite.html#sihabs"><span class="sicorp-si">Si</span>Habs (Habilitaciones)</a>
                    <a class="btn btn-link" href="/suite.html#siescri"><span class="sicorp-si">Si</span>Escri (Procesos Notariales)</a>
                    <a class="btn btn-link" href="/suite.html#siticket"><span class="sicorp-si">Si</span>Ticket (Soporte)</a>
                </div>
            </div>
        </div>
        <div class="container">
            <div class="copyright">
                <div class="row">
                    <div class="col-md-6 text-center text-md-start mb-3 mb-md-0">
                        &copy; <a class="border-bottom" href="/">SICORP</a>, Todos los derechos reservados.
                    </div>
                    <div class="col-md-6 text-center text-md-end">
                        SICORP — Organizaciones Inteligentes
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Footer End -->'''


def render_highlight_box(sol: dict) -> str:
    box = sol.get("highlight_box")
    if not box:
        return ""
    col_cls = "col-md-6" if len(box["items"]) in (2, 4) else "col-md-4"
    cards = []
    for item in box["items"]:
        cards.append(f'''                <div class="{col_cls}">
                    <div class="solution-feature-card">
                        <div class="d-flex align-items-center mb-3">
                            <div class="btn-lg-square bg-dark rounded-circle border border-primary me-3 flex-shrink-0">
                                <i class="fa {esc(item["icon"])} text-primary"></i>
                            </div>
                            <h3 class="h5 m-0 text-white">{esc(item["title"])}</h3>
                        </div>
                        <p class="small mb-0 text-muted">{esc(item["text"])}</p>
                    </div>
                </div>''')
    cards_html = "\n".join(cards)
    return f'''
    <!-- Destacado Especial Start -->
    <div class="container-xxl py-5 bg-dark border-top border-bottom border-secondary" style="background: linear-gradient(135deg, rgba(37,211,102,0.06) 0%, rgba(19, 39, 56, 0.5) 100%) !important;">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 780px;">
                <span class="badge bg-dark border border-primary text-primary font-secondary py-2 px-3 mb-3">{esc(box["badge"])}</span>
                <h2 class="mb-3" style="font-weight: 700 !important; font-size: 2rem;">{esc(box["title"])}</h2>
                <p class="text-muted mb-0">{esc(box["description"])}</p>
            </div>
            <div class="row g-4">
{cards_html}
            </div>
        </div>
    </div>
    <!-- Destacado Especial End -->'''


def render_hero_video(sol: dict) -> str:
    videos = sol.get("media", {}).get("videos", [])
    if not videos:
        return ""
    vid = videos[0]
    url = (vid.get("url") or "").strip()
    if not url:
        return ""
    anchor_id = ' id="demo-multimedia"' if len(videos) == 1 else ""
    extra_link = ""
    if len(videos) > 1:
        extra_link = (
            f'<a href="#demo-multimedia" class="small text-primary text-decoration-none fw-semibold">'
            f'Ver los {len(videos)} videos <i class="fa fa-arrow-down ms-1"></i></a>'
        )
    else:
        extra_link = (
            f'<a href="/diagnostico.html?origen={sol["slug"]}-video" '
            f'class="small text-primary text-decoration-none fw-semibold">Consultar</a>'
        )
    return f'''                <div class="col-lg-5"{anchor_id}>
                    <div class="video-showcase-frame">
                        <div class="ratio ratio-16x9 bg-black">
                            <video controls playsinline preload="metadata" style="width:100%;height:100%;object-fit:contain;" data-track-video="{esc(vid["id"])}">
                                <source src="{esc(url)}#t=0.5" type="video/mp4">
                                Tu navegador no soporta video HTML5.
                            </video>
                        </div>
                        <div class="p-3 border-top border-secondary d-flex align-items-center justify-content-between gap-2">
                            <span class="small text-white fw-semibold"><i class="fa fa-play-circle text-primary me-2"></i>{esc(vid["title"])}</span>
                            {extra_link}
                        </div>
                    </div>
                </div>'''


def render_media_section(sol: dict) -> str:
    media = sol["media"]
    videos = media.get("videos", [])
    screenshots = media.get("screenshots", [])
    workflow_steps = media.get("workflow_steps", [])

    # When there is only 1 video and no screenshots, it is already featured above-the-fold in the Hero.
    if len(videos) == 1 and not screenshots:
        return ""

    blocks = []

    if videos:
        col_cls = "col-lg-6" if len(videos) > 1 else "col-lg-9 mx-auto"
        for vid in videos:
            url = (vid.get("url") or "").strip()
            if url:
                if url.endswith((".mp4", ".webm", ".ogg")):
                    player = (
                        f'                        <div class="ratio ratio-16x9 bg-black">\n'
                        f'                            <video controls playsinline preload="metadata" '
                        f'style="width:100%;height:100%;object-fit:contain;" '
                        f'data-track-video="{esc(vid["id"])}">\n'
                        f'                                <source src="{esc(url)}#t=0.5" type="video/mp4">\n'
                        f'                                Tu navegador no soporta video HTML5.\n'
                        f'                            </video>\n'
                        f'                        </div>'
                    )
                else:
                    player = (
                        f'<div class="ratio ratio-16x9 bg-black">'
                        f'<iframe src="{esc(url)}" title="{esc(vid["title"])}" '
                        f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" '
                        f'allowfullscreen loading="lazy"></iframe></div>'
                    )
            else:
                player = f'''                        <div class="video-showcase-placeholder">
                            <div class="btn-lg-square bg-dark rounded-circle border border-primary mb-3" style="width: 64px; height: 64px;">
                                <i class="fa fa-play text-primary fs-4"></i>
                            </div>
                            <h3 class="h5 text-white mb-2">{esc(vid["title"])}</h3>
                            <p class="small text-muted mb-4" style="max-width: 480px;">{esc(vid["description"])}</p>
                            <a href="/diagnostico.html?origen={sol["slug"]}-demo" class="btn btn-primary rounded-pill px-4">
                                <i class="fa fa-desktop me-2"></i>Solicitar demo guiada en vivo
                            </a>
                        </div>'''
            blocks.append(f'''                <div class="{col_cls}">
                    <div class="video-showcase-frame h-100">
{player}
                        <div class="p-3 border-top border-secondary d-flex align-items-center justify-content-between">
                            <span class="small text-white fw-semibold"><i class="fa fa-video text-primary me-2"></i>{esc(vid["title"])}</span>
                            <a href="/diagnostico.html?origen={sol["slug"]}-video" class="small text-primary text-decoration-none">Consultar</a>
                        </div>
                    </div>
                </div>''')

    if screenshots:
        for shot in screenshots:
            blocks.append(f'''                <div class="col-md-6">
                    <div class="video-showcase-frame h-100">
                        <img src="{esc(shot["src"])}" alt="{esc(shot["alt"])}" class="img-fluid w-100" loading="lazy">
                        <div class="p-3 border-top border-secondary">
                            <p class="small text-muted mb-0">{esc(shot["caption"])}</p>
                        </div>
                    </div>
                </div>''')

    if workflow_steps and not videos and not screenshots:
        step_pills = []
        for step in workflow_steps:
            step_pills.append(
                f'<div class="col-sm-6 col-lg-4">'
                f'<div class="solution-feature-card text-center py-3">'
                f'<span class="text-white fw-semibold small">{esc(step)}</span>'
                f'</div></div>'
            )
        blocks.append(
            '                <div class="col-12">\n'
            '                    <div class="row g-3 mb-4">\n'
            + "\n".join(step_pills)
            + '\n                    </div>\n'
            f'                    <div class="text-center"><a href="/diagnostico.html?origen={sol["slug"]}-circuito" class="btn btn-primary rounded-pill px-4">'
            'Solicitar recorrido en vivo de la plataforma</a></div>\n'
            '                </div>'
        )

    blocks_html = "\n".join(blocks)
    return f'''
    <!-- Demo / Capturas Start -->
    <div id="demo-multimedia" class="container-xxl py-5">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 780px;">
                <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Plataforma en Acción</h6>
                <h2 class="mb-3" style="font-weight: 700 !important; font-size: 2rem;">{esc(media["section_title"])}</h2>
                <p class="text-muted">{esc(media["section_subtitle"])}</p>
            </div>
            <div class="row g-4">
{blocks_html}
            </div>
        </div>
    </div>
    <!-- Demo / Capturas End -->'''


def build_json_ld(sol: dict) -> str:
    canonical = f'{BASE_URL}/soluciones/{sol["slug"]}/'
    graph = [
        {
            "@type": "Organization",
            "@id": f"{BASE_URL}/#organization",
            "name": "SICORP",
            "legalName": "SICORP SRL",
            "url": f"{BASE_URL}/",
            "logo": f"{BASE_URL}/img/logosicorpsinfondo.png",
            "telephone": "+5493364027967",
            "sameAs": [
                "https://www.linkedin.com/in/leandro-moisello-2391b34a",
                "https://www.instagram.com/sicorp.srl/",
                "https://wa.me/5493364027967",
            ],
        },
        {
            "@type": "SoftwareApplication",
            "@id": f"{canonical}#software",
            "name": sol["name"],
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Web, Android, iOS",
            "inLanguage": "es-AR",
            "url": canonical,
            "description": sol["meta_description"],
            "provider": {"@id": f"{BASE_URL}/#organization"},
        },
        {
            "@type": "Service",
            "@id": f"{canonical}#service",
            "name": f'{sol["name"]} — Implementación e Integración',
            "serviceType": sol["badge"].title(),
            "url": canonical,
            "description": sol["presentation"],
            "provider": {"@id": f"{BASE_URL}/#organization"},
            "areaServed": {"@type": "Country", "name": "Argentina"},
        },
        {
            "@type": "BreadcrumbList",
            "@id": f"{canonical}#breadcrumb",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": 1,
                    "name": "Inicio",
                    "item": f"{BASE_URL}/",
                },
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": "Soluciones",
                    "item": f"{BASE_URL}/suite.html",
                },
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": sol["name"],
                    "item": canonical,
                },
            ],
        },
        {
            "@type": "FAQPage",
            "@id": f"{canonical}#faq",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": f["question"],
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": f["answer"],
                    },
                }
                for f in sol["faqs"]
            ],
        },
    ]

    for vid in sol["media"].get("videos", []):
        url = (vid.get("url") or "").strip()
        if url:
            full_url = url if url.startswith("http") else f"{BASE_URL}{url}"
            poster = vid.get("poster", "/img/CAROUSEL-1.png")
            full_poster = poster if poster.startswith("http") else f"{BASE_URL}{poster}"
            video_obj = {
                "@type": "VideoObject",
                "name": vid["title"],
                "description": vid["description"],
                "thumbnailUrl": full_poster,
            }
            if url.endswith((".mp4", ".webm", ".ogg")):
                video_obj["contentUrl"] = full_url
            else:
                video_obj["embedUrl"] = full_url
            graph.append(video_obj)

    payload = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(payload, ensure_ascii=False, indent=4)


def render_page(sol: dict, solutions_by_slug: dict, all_solutions: list) -> str:
    slug = sol["slug"]
    canonical = f"{BASE_URL}/soluciones/{slug}/"
    brand_html = render_brand(sol)

    problems_html = "\n".join(
        f'''                <div class="col-md-6">
                    <div class="solution-feature-card">
                        <h3 class="h5 text-white mb-2"><i class="fa fa-circle-exclamation text-primary me-2"></i>{esc(p["title"])}</h3>
                        <p class="small text-muted mb-0">{esc(p["text"])}</p>
                    </div>
                </div>'''
        for p in sol["problems"]
    )

    features_html = "\n".join(
        f'''                <div class="col-md-6 col-lg-3">
                    <div class="solution-feature-card">
                        <div class="btn-lg-square bg-dark rounded-circle border border-secondary mb-3">
                            <i class="fa {esc(f["icon"])} text-primary"></i>
                        </div>
                        <h3 class="h6 text-white mb-2">{esc(f["title"])}</h3>
                        <p class="small text-muted mb-0">{esc(f["text"])}</p>
                    </div>
                </div>'''
        for f in sol["features"]
    )

    benefits_html = "\n".join(
        f'                        <li class="mb-3 d-flex align-items-start"><i class="fa fa-check-circle text-primary me-3 mt-1"></i><span>{esc(b)}</span></li>'
        for b in sol["benefits"]
    )

    differentials_html = "\n".join(
        f'                        <li class="mb-3 d-flex align-items-start"><i class="fa fa-shield-halved text-primary me-3 mt-1"></i><span>{esc(d)}</span></li>'
        for d in sol["differentials"]
    )

    integrations_html = "\n".join(
        f'                        <li class="mb-3 d-flex align-items-start"><i class="fa fa-plug text-primary me-3 mt-1"></i><span>{esc(i)}</span></li>'
        for i in sol["integrations"]
    )

    industries_html = "\n".join(
        f'                <span class="solution-industry-pill"><i class="fa fa-industry"></i>{esc(ind)}</span>'
        for ind in sol["industries"]
    )

    cases_html = "\n".join(
        f'''                <div class="col-md-6 col-lg-4">
                    <div class="solution-feature-card d-flex flex-column justify-content-between">
                        <div>
                            <span class="badge bg-dark border border-secondary text-primary mb-2">Caso de Éxito</span>
                            <h3 class="h5 text-white mb-2">{esc(c["client"])}</h3>
                            <p class="small text-muted mb-3">{esc(c["summary"])}</p>
                        </div>
                        <a href="{esc(c["url"])}" class="small text-primary fw-semibold text-decoration-none">Ver caso completo <i class="fa fa-arrow-right ms-1"></i></a>
                    </div>
                </div>'''
        for c in sol["cases"]
    )

    faqs_html = []
    for idx, f in enumerate(sol["faqs"], start=1):
        collapse_id = f"faq-{slug}-{idx}"
        expanded = "true" if idx == 1 else "false"
        btn_cls = "" if idx == 1 else " collapsed"
        show_cls = " show" if idx == 1 else ""
        faqs_html.append(f'''                <div class="accordion-item">
                    <h3 class="accordion-header" id="heading-{collapse_id}">
                        <button class="accordion-button{btn_cls}" type="button" data-bs-toggle="collapse" data-bs-target="#{collapse_id}" aria-expanded="{expanded}" aria-controls="{collapse_id}">
                            {esc(f["question"])}
                        </button>
                    </h3>
                    <div id="{collapse_id}" class="accordion-collapse collapse{show_cls}" aria-labelledby="heading-{collapse_id}" data-bs-parent="#faqAccordion">
                        <div class="accordion-body">
                            {esc(f["answer"])}
                        </div>
                    </div>
                </div>''')
    faqs_block = "\n".join(faqs_html)

    complementary_cards = []
    for comp_slug in sol["complementary"]:
        comp = solutions_by_slug[comp_slug]
        complementary_cards.append(f'''                <div class="col-md-4">
                    <div class="card priority-solution-card p-4 h-100 d-flex flex-column justify-content-between">
                        <div>
                            <span class="badge bg-dark border border-secondary text-primary mb-2">{esc(comp["badge"])}</span>
                            <h3 class="h5 text-white mb-2">{render_brand(comp)}</h3>
                            <p class="small text-muted mb-3">{esc(comp["subtitle"])}</p>
                        </div>
                        <a href="/soluciones/{comp["slug"]}/" class="btn btn-outline-primary btn-sm rounded-pill w-100">Conocer {esc(comp["name"])} <i class="fa fa-arrow-right ms-1"></i></a>
                    </div>
                </div>''')
    complementary_html = "\n".join(complementary_cards)

    wa_text = html.escape(
        f"Hola equipo de SICORP, estuve viendo {sol['name']} en la web y me gustaría solicitar una demostración.",
        quote=True,
    )
    wa_href = f"https://wa.me/5493364027967?text={wa_text.replace(' ', '%20')}"

    return f'''<!DOCTYPE html>
<html lang="es-AR">

<head>
    <meta charset="utf-8">
    <!-- Google Tag Manager -->
    <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
    new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
    j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
    'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
    }})(window,document,'script','dataLayer','GTM-W57SM6TH');</script>
    <!-- End Google Tag Manager -->
    <title>{esc(sol["seo_title"])}</title>
    <meta content="width=device-width, initial-scale=1.0" name="viewport">
    <meta content="{esc(sol["keywords"])}" name="keywords">
    <meta content="{esc(sol["meta_description"])}" name="description">
    <link rel="canonical" href="{canonical}">

    <!-- Open Graph / Facebook / LinkedIn -->
    <meta property="og:type" content="website">
    <meta property="og:locale" content="es_AR">
    <meta property="og:site_name" content="SICORP — Organizaciones Inteligentes">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{esc(sol["seo_title"])}">
    <meta property="og:description" content="{esc(sol["meta_description"])}">
    <meta property="og:image" content="{BASE_URL}/img/CAROUSEL-1.png">

    <!-- Twitter Cards -->
    <meta property="twitter:card" content="summary_large_image">
    <meta property="twitter:url" content="{canonical}">
    <meta property="twitter:title" content="{esc(sol["seo_title"])}">
    <meta property="twitter:description" content="{esc(sol["meta_description"])}">
    <meta property="twitter:image" content="{BASE_URL}/img/CAROUSEL-1.png">

    <!-- Favicon -->
    <link href="/img/favicon.ico" rel="icon">

    <!-- Google Web Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">

    <!-- Icon Font Stylesheet -->
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.5/font/bootstrap-icons.css" rel="stylesheet">

    <!-- Libraries Stylesheet -->
    <link href="/lib/animate/animate.min.css" rel="stylesheet">

    <!-- Customized Bootstrap Stylesheet -->
    <link href="/css/bootstrap.min.css" rel="stylesheet">

    <!-- Template Stylesheet -->
    <link href="/css/style.css" rel="stylesheet">

    <!-- Structured Data / JSON-LD -->
    <script type="application/ld+json">
{build_json_ld(sol)}
    </script>
</head>

<body>
    <!-- Google Tag Manager (noscript) -->
    <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-W57SM6TH"
    height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
    <!-- End Google Tag Manager (noscript) -->
    <!-- Spinner Start -->
    <div id="spinner" class="show bg-dark position-fixed translate-middle w-100 vh-100 top-50 start-50 d-flex align-items-center justify-content-center">
        <div class="spinner-border text-primary" style="width: 3rem; height: 3rem;" role="status">
            <span class="sr-only">Cargando...</span>
        </div>
    </div>
    <!-- Spinner End -->

{render_navbar(slug, all_solutions)}

    <!-- Hero Solución Start -->
    <div class="container-fluid py-5 mb-4" style="background: linear-gradient(135deg, #0A1F2D 0%, #132738 100%); border-bottom: 1px solid var(--border-color);">
        <div class="container py-4">
            <nav aria-label="breadcrumb" class="mb-3">
                <ol class="breadcrumb mb-0 small">
                    <li class="breadcrumb-item"><a class="text-primary" href="/">Inicio</a></li>
                    <li class="breadcrumb-item"><a class="text-primary" href="/suite.html">Soluciones</a></li>
                    <li class="breadcrumb-item text-white active" aria-current="page">{esc(sol["name"])}</li>
                </ol>
            </nav>
            <div class="row align-items-center g-5">
                <div class="col-lg-7">
                    <span class="badge bg-dark border border-primary text-primary font-secondary py-2 px-3 mb-3">{esc(sol["badge"])}</span>
                    <h1 class="display-5 text-white font-secondary mb-3" style="font-weight: 800 !important; line-height: 1.2;">
                        {brand_html}: {esc(sol["h1"])}
                    </h1>
                    <p class="fs-5 text-light-grey mb-4" style="color: var(--grey) !important; max-width: 720px; line-height: 1.7;">
                        {esc(sol["subtitle"])}
                    </p>
                    <div class="d-flex flex-wrap gap-3">
                        <a href="/diagnostico.html?origen={slug}" class="btn btn-primary py-3 px-4 rounded">{esc(sol["cta_label"])}</a>
                        <a href="{wa_href}" target="_blank" rel="noopener" class="btn btn-outline-primary py-3 px-4 rounded" data-track-whatsapp="{slug}-hero"><i class="fab fa-whatsapp me-2"></i>Hablemos de tu organización</a>
                    </div>
                </div>
{render_hero_video(sol)}
            </div>
        </div>
    </div>
    <!-- Hero Solución End -->

    <!-- Presentación Start -->
    <div class="container-xxl py-5">
        <div class="container">
            <div class="row g-5 align-items-center">
                <div class="col-lg-7">
                    <div style="border-left: 4px solid var(--primary); padding-left: 22px;">
                        <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Qué es {esc(sol["name"])}</h6>
                        <h2 class="mb-3" style="font-weight: 700 !important; font-size: 1.9rem;">Tecnología adaptable a los procesos reales de tu empresa</h2>
                    </div>
                    <p class="fs-6 mt-3 mb-0" style="line-height: 1.8; color: var(--white) !important;">
                        {esc(sol["presentation"])}
                    </p>
                </div>
                <div class="col-lg-5">
                    <div class="p-4 rounded border border-secondary bg-dark">
                        <p class="text-primary font-secondary small fw-bold text-uppercase mb-2">Principio SICORP</p>
                        <p class="fs-5 text-white font-secondary mb-3" style="font-style: italic; font-weight: 600;">
                            "La tecnología debe adaptarse a la organización y no al revés."
                        </p>
                        <p class="small text-muted mb-0">
                            Implementamos {esc(sol["name"])} acompañando a tu equipo como socio tecnológico, integrándolo con tus sistemas propios o de terceros.
                        </p>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Presentación End -->
{render_highlight_box(sol)}

    <!-- Problemas que Resuelve Start -->
    <div class="container-xxl py-5 bg-light">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 760px;">
                <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Desafíos Operativos</h6>
                <h2 class="mb-3" style="font-weight: 700 !important; font-size: 2rem;">Problemas empresariales que resuelve {brand_html}</h2>
            </div>
            <div class="row g-4">
{problems_html}
            </div>
        </div>
    </div>
    <!-- Problemas que Resuelve End -->

    <!-- Funcionalidades Start -->
    <div class="container-xxl py-5">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 780px;">
                <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Capacidades Clave</h6>
                <h2 class="mb-3" style="font-weight: 700 !important; font-size: 2rem;">Principales funcionalidades de {brand_html}</h2>
            </div>
            <div class="row g-4">
{features_html}
            </div>
        </div>
    </div>
    <!-- Funcionalidades End -->

    <!-- Beneficios, Diferenciales e Integraciones Start -->
    <div class="container-xxl py-5 bg-light">
        <div class="container">
            <div class="row g-4">
                <div class="col-lg-4">
                    <div class="solution-feature-card">
                        <h2 class="h4 text-white mb-4"><i class="fa fa-chart-line text-primary me-2"></i>Beneficios para tu organización</h2>
                        <ul class="list-unstyled small mb-0">
{benefits_html}
                        </ul>
                    </div>
                </div>
                <div class="col-lg-4">
                    <div class="solution-feature-card">
                        <h2 class="h4 text-white mb-4"><i class="fa fa-award text-primary me-2"></i>Diferenciales de SICORP</h2>
                        <ul class="list-unstyled small mb-0">
{differentials_html}
                        </ul>
                    </div>
                </div>
                <div class="col-lg-4">
                    <div class="solution-feature-card">
                        <h2 class="h4 text-white mb-4"><i class="fa fa-network-wired text-primary me-2"></i>Integraciones disponibles</h2>
                        <ul class="list-unstyled small mb-0">
{integrations_html}
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Beneficios, Diferenciales e Integraciones End -->

    <!-- Industrias Start -->
    <div class="container-xxl py-5">
        <div class="container text-center">
            <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Sectores</h6>
            <h2 class="mb-4" style="font-weight: 700 !important; font-size: 2rem;">Industrias a las que está dirigida {brand_html}</h2>
            <div class="d-flex flex-wrap justify-content-center gap-3">
{industries_html}
            </div>
        </div>
    </div>
    <!-- Industrias End -->
{render_media_section(sol)}

    <!-- Casos de Éxito Start -->
    <div class="container-xxl py-5 bg-light">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 760px;">
                <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Experiencia Real</h6>
                <h2 class="mb-3" style="font-weight: 700 !important; font-size: 2rem;">Organizaciones que ya trabajan con {brand_html}</h2>
            </div>
            <div class="row g-4 justify-content-center">
{cases_html}
            </div>
        </div>
    </div>
    <!-- Casos de Éxito End -->

    <!-- Preguntas Frecuentes Start -->
    <div class="container-xxl py-5">
        <div class="container" style="max-width: 900px;">
            <div class="text-center mx-auto mb-5">
                <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Dudas Habituales</h6>
                <h2 class="mb-3" style="font-weight: 700 !important; font-size: 2rem;">Preguntas frecuentes sobre {brand_html}</h2>
            </div>
            <div class="accordion solution-faq" id="faqAccordion">
{faqs_block}
            </div>
        </div>
    </div>
    <!-- Preguntas Frecuentes End -->

    <!-- CTA Demostración Start -->
    <div class="container-xxl py-5 bg-dark border-top border-bottom border-secondary" style="background: linear-gradient(to right, #0A1F2D, #132738) !important;">
        <div class="container py-4 text-center">
            <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Próximo Paso</h6>
            <h2 class="display-6 text-white font-secondary mb-3" style="font-weight: 800 !important;">¿Querés ver {brand_html} aplicado a tu empresa?</h2>
            <p class="text-muted mb-4 mx-auto" style="max-width: 680px;">
                Coordiná una demostración personalizada con el equipo de SICORP para analizar tus procesos actuales, integraciones y oportunidades de mejora.
            </p>
            <div class="d-flex justify-content-center flex-wrap gap-3">
                <a href="/diagnostico.html?origen={slug}" class="btn btn-primary py-3 px-5 rounded">{esc(sol["cta_label"])}</a>
                <a href="{wa_href}" target="_blank" rel="noopener" class="btn btn-outline-primary py-3 px-5 rounded" data-track-whatsapp="{slug}-cta"><i class="fab fa-whatsapp me-2"></i>Hablemos de tu organización</a>
            </div>
        </div>
    </div>
    <!-- CTA Demostración End -->

    <!-- Soluciones Complementarias Start -->
    <div class="container-xxl py-5">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 760px;">
                <h6 class="text-primary font-secondary text-uppercase mb-2" style="letter-spacing: 2px;">Ecosistema Conectado</h6>
                <h2 class="mb-3" style="font-weight: 700 !important; font-size: 2rem;">Soluciones complementarias</h2>
            </div>
            <div class="row g-4">
{complementary_html}
            </div>
            <div class="text-center mt-4">
                <a href="/suite.html" class="btn btn-link text-primary fw-semibold">Ver todas las plataformas de la Suite SICORP <i class="fa fa-arrow-right ms-1"></i></a>
            </div>
        </div>
    </div>
    <!-- Soluciones Complementarias End -->

{render_footer(slug)}

    <!-- Back to Top -->
    <a href="#" class="btn btn-lg btn-primary btn-lg-square rounded-circle back-to-top" aria-label="Volver arriba"><i class="bi bi-arrow-up"></i></a>

    <!-- JavaScript Libraries -->
    <script src="https://code.jquery.com/jquery-3.4.1.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="/lib/wow/wow.min.js"></script>
    <script src="/lib/easing/easing.min.js"></script>
    <script src="/lib/waypoints/waypoints.min.js"></script>
    <script src="/lib/counterup/counterup.min.js"></script>
    <script src="/lib/owlcarousel/owl.carousel.min.js"></script>
    <script src="/lib/isotope/isotope.pkgd.min.js"></script>
    <script src="/lib/lightbox/js/lightbox.min.js"></script>

    <!-- Template & Tracking Javascript -->
    <script src="/js/main.js"></script>
    <script src="/js/tracking.js"></script>
</body>

</html>
'''


def main() -> None:
    solutions = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    by_slug = {s["slug"]: s for s in solutions}

    for sol in solutions:
        out_dir = ROOT / "soluciones" / sol["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "index.html"
        out_file.write_text(render_page(sol, by_slug, solutions), encoding="utf-8")
        print(f"Generated {out_file.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
