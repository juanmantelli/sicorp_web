(function () {
    "use strict";

    var STORAGE_KEY = "sicorp_attribution_v1";
    var UTM_KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"];

    window.dataLayer = window.dataLayer || [];

    function readStoredAttribution() {
        try {
            var raw = sessionStorage.getItem(STORAGE_KEY);
            return raw ? JSON.parse(raw) : {};
        } catch (e) {
            return {};
        }
    }

    function saveAttribution(data) {
        try {
            sessionStorage.setItem(STORAGE_KEY, JSON.stringify(data));
        } catch (e) {
            // Storage unavailable
        }
    }

    function detectProductFromPathOrOrigin(path, origen) {
        var combined = ((path || "") + " " + (origen || "")).toLowerCase();
        if (combined.indexOf("sisync") !== -1) return "SiSync";
        if (combined.indexOf("sierp") !== -1) return "SiERP";
        if (combined.indexOf("siprov") !== -1) return "SiProv";
        if (combined.indexOf("sicopilot") !== -1 || combined.indexOf("/ia.html") !== -1) return "SiCopilot";
        if (combined.indexOf("sicheck") !== -1) return "SiCheck";
        return "";
    }

    function captureAttribution() {
        var params = new URLSearchParams(window.location.search);
        var stored = readStoredAttribution();

        if (!stored.landing_page) {
            stored.landing_page = window.location.pathname;
        }
        if (!stored.referrer && document.referrer) {
            stored.referrer = document.referrer;
        }

        UTM_KEYS.forEach(function (key) {
            var val = params.get(key);
            if (val) {
                stored[key] = val;
            }
        });

        var origen = params.get("origen");
        if (origen) {
            stored.origen = origen;
        }

        var detectedProduct = detectProductFromPathOrOrigin(window.location.pathname, origen || stored.origen);
        if (detectedProduct) {
            stored.producto_interes = detectedProduct;
        }

        stored.pagina_actual = window.location.pathname;
        saveAttribution(stored);
        return stored;
    }

    function pushDataLayer(eventName, payload) {
        var attr = captureAttribution();
        var base = {
            event: eventName,
            page_path: window.location.pathname,
            origen: attr.origen || "directo",
            producto_interes: attr.producto_interes || "",
            landing_page: attr.landing_page || window.location.pathname,
            utm_source: attr.utm_source || "",
            utm_medium: attr.utm_medium || "",
            utm_campaign: attr.utm_campaign || "",
            utm_term: attr.utm_term || "",
            utm_content: attr.utm_content || ""
        };
        var merged = Object.assign(base, payload || {});
        window.dataLayer.push(merged);
    }

    // Initialize attribution on page load
    var initialAttr = captureAttribution();
    if (initialAttr.producto_interes) {
        window.dataLayer.push({
            event: "product_page_context",
            producto_interes: initialAttr.producto_interes,
            origen: initialAttr.origen || "directo",
            page_path: window.location.pathname
        });
    }

    // Single delegated click listener to avoid duplicate events
    document.addEventListener("click", function (e) {
        var link = e.target.closest("a, button");
        if (!link) return;

        var href = (link.getAttribute("href") || "").trim();
        var text = (link.textContent || "").trim().replace(/\s+/g, " ").slice(0, 80);

        // 1. WhatsApp clicks
        if (href.indexOf("wa.me") !== -1) {
            pushDataLayer("whatsapp_click", {
                whatsapp_location: link.getAttribute("data-track-whatsapp") || window.location.pathname,
                cta_text: text
            });
            return;
        }

        // 2. Demo / diagnostic CTA clicks
        if (href.indexOf("diagnostico.html") !== -1) {
            var targetOrigen = "";
            try {
                var parsed = new URL(href, window.location.origin);
                targetOrigen = parsed.searchParams.get("origen") || "";
            } catch (err) {
                targetOrigen = "";
            }
            var productFromHref = detectProductFromPathOrOrigin(href, targetOrigen);
            pushDataLayer("demo_request_click", {
                cta_text: text,
                cta_url: href,
                origen: targetOrigen || initialAttr.origen || window.location.pathname,
                producto_interes: productFromHref || initialAttr.producto_interes || ""
            });
            return;
        }

        // 3. Commercial CTA buttons (excluding nav/dropdown toggles and back-to-top)
        if (
            link.classList.contains("btn") &&
            !link.classList.contains("back-to-top") &&
            !link.hasAttribute("data-bs-toggle") &&
            link.getAttribute("type") !== "submit"
        ) {
            var targetProduct = detectProductFromPathOrOrigin(href, text);
            pushDataLayer("cta_click", {
                cta_text: text,
                cta_url: href,
                producto_interes: targetProduct || initialAttr.producto_interes || ""
            });
        }
    });

    // 4. HTML5 video plays & completions (applies to all <video> elements across the site)
    var playedVideos = {};
    var completedVideos = {};

    document.addEventListener("play", function (e) {
        var el = e.target;
        if (!el || el.tagName !== "VIDEO") return;
        var videoId = el.getAttribute("data-track-video") || el.currentSrc || "video";

        // Allow a fresh completion event only if playback genuinely restarts near the beginning
        if (completedVideos[videoId] && el.currentTime < 2) {
            completedVideos[videoId] = false;
        }

        if (playedVideos[videoId]) return;
        playedVideos[videoId] = true;
        pushDataLayer("video_play", {
            video_id: videoId,
            video_src: el.currentSrc || ""
        });
    }, true);

    document.addEventListener("ended", function (e) {
        var el = e.target;
        if (!el || el.tagName !== "VIDEO") return;
        var videoId = el.getAttribute("data-track-video") || el.currentSrc || "video";
        if (completedVideos[videoId]) return;
        completedVideos[videoId] = true;
        pushDataLayer("video_complete", {
            video_id: videoId,
            video_src: el.currentSrc || ""
        });
    }, true);

    // Public helper for forms (e.g. diagnostico.html)
    window.SICORPTracking = {
        getAttribution: captureAttribution,
        trackEvent: pushDataLayer
    };
})();
