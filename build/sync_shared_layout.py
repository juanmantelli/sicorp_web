#!/usr/bin/env python3
"""Synchronize shared Navbar, Footer, canonical links, es-AR lang, and tracking script across existing static HTML pages."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://sicorpsrl.com.ar"
GTM_ID = "GTM-W57SM6TH"

GTM_HEAD = f'''    <!-- Google Tag Manager -->
    <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
    new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
    j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
    'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
    }})(window,document,'script','dataLayer','{GTM_ID}');</script>
    <!-- End Google Tag Manager -->'''

GTM_BODY = f'''    <!-- Google Tag Manager (noscript) -->
    <noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}"
    height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
    <!-- End Google Tag Manager (noscript) -->'''

ALL_PUBLIC_HTML = [
    "index.html",
    "suite.html",
    "capacidades.html",
    "industrias.html",
    "casos.html",
    "ia.html",
    "nosotros.html",
    "diagnostico.html",
    "404.html",
    "sicorp-solucion-san-nicolas.html",
    "sicorp-solucion-entre.html",
    "sicorp-solucion-sijam.html",
    "sicorp-solucion-grupo-alpina.html",
    "sicorp-solucion-ver-by-mt.html",
    "sicorp-infographic-chatbot.html",
    "sicorp-infographic-habilitaciones.html",
    "sicorp-infographic-proveedores.html",
    "sicorp-infographic-stock.html",
]

PAGES = {
    "capacidades.html": {"active": "capacidades", "canonical": f"{BASE_URL}/capacidades.html"},
    "industrias.html": {"active": "industrias", "canonical": f"{BASE_URL}/industrias.html"},
    "casos.html": {"active": "casos", "canonical": f"{BASE_URL}/casos.html"},
    "ia.html": {"active": "soluciones", "canonical": f"{BASE_URL}/ia.html"},
    "nosotros.html": {"active": "nosotros", "canonical": f"{BASE_URL}/nosotros.html"},
    "diagnostico.html": {"active": "diagnostico", "canonical": f"{BASE_URL}/diagnostico.html"},
    "404.html": {"active": "", "canonical": None},
}


def build_navbar(active: str) -> str:
    def cls(key: str) -> str:
        return " active" if active == key else ""

    return f'''<!-- Navbar Start -->
    <nav class="navbar navbar-expand-lg sticky-top p-0 px-4 px-lg-5">
        <a href="/" class="navbar-brand navbar-brand-modern d-flex align-items-center me-auto">
            <img class="brand-logo-sin-fondo-header" src="/img/logosicorpsinfondo.png" alt="SICORP — Organizaciones Inteligentes">
        </a>
        <button type="button" class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#navbarCollapse" aria-label="Abrir navegación">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarCollapse">
            <div class="navbar-nav ms-auto p-4 p-lg-0">
                <a href="/" class="nav-item nav-link{cls("inicio")}">Inicio</a>
                <div class="nav-item dropdown">
                    <a href="/suite.html" class="nav-link dropdown-toggle{cls("soluciones")}" data-bs-toggle="dropdown">Soluciones</a>
                    <div class="dropdown-menu m-0">
                        <a href="/soluciones/sierp/" class="dropdown-item"><span class="sicorp-si">Si</span>ERP — Gestión Empresarial</a>
                        <a href="/soluciones/sisync/" class="dropdown-item"><span class="sicorp-si">Si</span>Sync — Gestión de RRHH</a>
                        <a href="/soluciones/siprov/" class="dropdown-item"><span class="sicorp-si">Si</span>Prov — Compras y Proveedores</a>
                        <a href="/soluciones/sicopilot/" class="dropdown-item"><span class="sicorp-si">Si</span>Copilot — IA Empresarial</a>
                        <a href="/soluciones/sicheck/" class="dropdown-item"><span class="sicorp-si">Si</span>Check — Asistencia Móvil</a>
                        <div class="dropdown-divider"></div>
                        <a href="/suite.html" class="dropdown-item">Ver toda la Suite SICORP</a>
                    </div>
                </div>
                <a href="/capacidades.html" class="nav-item nav-link{cls("capacidades")}">Capacidades</a>
                <a href="/industrias.html" class="nav-item nav-link{cls("industrias")}">Industrias</a>
                <a href="/casos.html" class="nav-item nav-link{cls("casos")}">Casos de Éxito</a>
                <a href="/nosotros.html" class="nav-item nav-link{cls("nosotros")}">Nosotros</a>
            </div>
            <a href="/diagnostico.html?origen=navbar" class="btn btn-primary ms-lg-4 rounded-pill px-4{cls("diagnostico")}" style="font-size: 13px; font-weight: 600; white-space: nowrap;">Solicitá una demo</a>
        </div>
    </nav>
    <!-- Navbar End -->'''


FOOTER_ECOSISTEMA = '''                <div class="col-lg-3 col-md-6">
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
                </div>'''


def sync_page(filename: str, cfg: dict) -> None:
    path = ROOT / filename
    content = path.read_text(encoding="utf-8")

    # 1. lang="es-AR"
    content = re.sub(r'<html\s+lang="es">', '<html lang="es-AR">', content, count=1)

    # 2. Canonical link
    if cfg["canonical"] and 'rel="canonical"' not in content:
        content = content.replace(
            '</head>',
            f'    <link rel="canonical" href="{cfg["canonical"]}">\n</head>',
            1,
        )

    # 3. Navbar
    nav_pattern = re.compile(r'<!-- Navbar Start -->.*?<!-- Navbar End -->', re.DOTALL)
    if nav_pattern.search(content):
        content = nav_pattern.sub(build_navbar(cfg["active"]), content, count=1)

    # 4. Footer Ecosistema column
    eco_pattern = re.compile(
        r'                <div class="col-lg-3 col-md-6">\s*<h5 class="text-white mb-4 font-secondary">(?:Ecosistema|Soluciones)</h5>.*?</div>',
        re.DOTALL,
    )
    if eco_pattern.search(content):
        content = eco_pattern.sub(FOOTER_ECOSISTEMA, content, count=1)

    # 5. Tracking script
    if '/js/tracking.js' not in content:
        content = content.replace(
            '<script src="js/main.js"></script>',
            '<script src="/js/main.js"></script>\n    <script src="/js/tracking.js"></script>',
        )
        content = content.replace(
            '<script src="/js/main.js"></script>',
            '<script src="/js/main.js"></script>\n    <script src="/js/tracking.js"></script>',
        )
        # Avoid duplicate if both matched
        content = content.replace(
            '<script src="/js/tracking.js"></script>\n    <script src="/js/tracking.js"></script>',
            '<script src="/js/tracking.js"></script>',
        )

    # 6. Fix secondary H1 tags in casos.html and nosotros.html
    if filename in ("casos.html", "nosotros.html"):
        h1_matches = list(re.finditer(r'<h1([^>]*)>(.*?)</h1>', content, re.DOTALL))
        if len(h1_matches) > 1:
            # Keep the first H1, convert subsequent ones to H2
            for m in reversed(h1_matches[1:]):
                replacement = f'<h2{m.group(1)}>{m.group(2)}</h2>'
                content = content[:m.start()] + replacement + content[m.end():]

    path.write_text(content, encoding="utf-8")
    print(f"Synced {filename}")


def inject_gtm_and_tracking(filename: str) -> None:
    path = ROOT / filename
    if not path.exists():
        return
    content = path.read_text(encoding="utf-8")
    changed = False

    if f"'{GTM_ID}'" not in content:
        # Insert GTM head snippet as high as possible in <head> (right after <meta charset...> if present, else right after <head>)
        if re.search(r'<meta\s+charset=["\']utf-8["\'][^>]*>', content, re.I):
            content = re.sub(
                r'(<meta\s+charset=["\']utf-8["\'][^>]*>)',
                r'\1\n' + GTM_HEAD,
                content,
                count=1,
                flags=re.I,
            )
        else:
            content = re.sub(r'(<head[^>]*>)', r'\1\n' + GTM_HEAD, content, count=1, flags=re.I)
        changed = True

    if f'ns.html?id={GTM_ID}' not in content:
        content = re.sub(r'(<body[^>]*>)', r'\1\n' + GTM_BODY, content, count=1, flags=re.I)
        changed = True

    if '/js/tracking.js' not in content:
        content = content.replace('</body>', '    <script src="/js/tracking.js"></script>\n</body>', 1)
        changed = True

    if changed:
        path.write_text(content, encoding="utf-8")
        print(f"Injected GTM/tracking in {filename}")


def main() -> None:
    for filename, cfg in PAGES.items():
        sync_page(filename, cfg)

    for filename in ALL_PUBLIC_HTML:
        inject_gtm_and_tracking(filename)


if __name__ == "__main__":
    main()
