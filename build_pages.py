#!/usr/bin/env python3
"""
Build IDANICS multi-page site from shared header + per-page body + shared footer.
Run from repo root: python3 build_pages.py
Outputs: index.html (home), capabilities.html, markets.html, about.html, contact.html.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


SITE_URL = "https://idanics.github.io/idanics-website"
OG_IMAGE = f"{SITE_URL}/assets/img/og-default.jpg"


def head(title, description, canonical_page, og_title=None, og_description=None, og_image=None):
    """Build an SEO + OG + Twitter meta block."""
    canonical = f"{SITE_URL}/{canonical_page}"
    og_t = (og_title or title)
    og_d = (og_description or description)
    og_i = og_image or OG_IMAGE
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="author" content="IDANICS Ltd.">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canonical}">

<!-- Open Graph -->
<meta property="og:site_name" content="IDANICS / ITPC">
<meta property="og:type" content="website">
<meta property="og:title" content="{og_t}">
<meta property="og:description" content="{og_d}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_i}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">

<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_t}">
<meta name="twitter:description" content="{og_d}">
<meta name="twitter:image" content="{og_i}">

<!-- Icons -->
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta name="theme-color" content="#0A1E3A">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="assets/common.css">

<!-- JSON-LD: Organization -->
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "IDANICS Ltd.",
  "alternateName": "ITPC (Israel Taiwan Production Center)",
  "url": "{SITE_URL}/",
  "logo": "{SITE_URL}/assets/img/og-default.jpg",
  "email": "lior@idanics.com",
  "telephone": "+972-9-773-7753",
  "address": {{
    "@type": "PostalAddress",
    "streetAddress": "HaTaasia 25",
    "addressLocality": "Ra'anana",
    "postalCode": "4365413",
    "postOfficeBoxNumber": "2554",
    "addressCountry": "IL"
  }},
  "faxNumber": "+972-77-470-1062",
  "description": "End-to-end engineering house delivering RF antennas, optical interconnects, phased arrays, custom motors, power and thermal systems, and PCBA for satellites, defense, and AI data centers."
}}
</script>

<!-- Accessibility: IS 5568 / WCAG 2.0 AA -->
<link rel="stylesheet" href="assets/css/a11y.css">
</head>
<body>
'''


def topnav(active, cap_slug=None):
    """Shared top navigation + capability pill row.

    active: one of home/capabilities/markets/about/contact.
    cap_slug: when on a cap-*.html page, the slug (e.g. "cap-motors") so its pill is highlighted.
    """
    def cls(key):
        return ' class="active"' if key == active else ''
    def pill(slug, label):
        css = 'cap-pill active' if slug == cap_slug else 'cap-pill'
        return f'    <a href="{slug}.html" class="{css}">{label}</a>'
    pills = "\n".join([
        pill("cap-optical-cables", "Optical"),
        pill("cap-mmwave-antennas", "mmWave"),
        pill("cap-solar-panels", "Solar"),
        pill("cap-rf-cables", "RF cables"),
        pill("cap-quantum-pcba", "Quantum PCBA"),
        pill("cap-cooling-thermal", "Cooling"),
        pill("cap-backup-power", "Backup power"),
        pill("cap-phased-array", "Phased array"),
        pill("cap-motors", "Motors"),
        pill("cap-sofc-generators", "SOFC"),
    ])
    return f'''<nav class="topnav" aria-label="Primary navigation">
  <div class="topnav-inner">
    <div class="topnav-logo">
      <a href="index.html" aria-label="IDANICS home">
        <svg viewBox="0 0 320 60" xmlns="http://www.w3.org/2000/svg" height="44" width="235" style="display:block;height:44px;width:auto">
          <defs>
            <linearGradient id="navgrad" x1="0" y1="50" x2="42" y2="22" gradientUnits="userSpaceOnUse">
              <stop offset="0" stop-color="#0E6BB0"/><stop offset="1" stop-color="#2AB0E6"/>
            </linearGradient>
          </defs>
          <g transform="translate(0 4)">
            <!-- Gömböc back (white, smaller) — mono-monostatic profile, apex shifted toward ridge -->
            <path d="M 17 44 C 8 43, 3 38, 3 30 C 3 20, 10 10, 20 8 C 29 6, 35 9, 36 16 C 37 22, 34 28, 29 33 C 25 37, 21 41, 17 44 Z" fill="#FFFFFF" opacity="0.92"/>
            <!-- Gömböc front (gradient, larger) — stable bottom, asymmetric ridge at upper-right -->
            <path d="M 29 54 C 16 53, 7 46, 6 34 C 5 20, 15 8, 30 6 C 44 4, 52 10, 53 20 C 54 30, 47 38, 40 43 C 35 47, 32 51, 29 54 Z" fill="url(#navgrad)"/>
            <!-- 3D highlight tracing the ridge -->
            <path d="M 30 6 C 44 4, 52 10, 53 20 C 53 24, 51 27, 48 29 C 44 20, 37 12, 30 6 Z" fill="#FFFFFF" opacity="0.2"/>
            <!-- subtle stable-point marker (the equilibrium contact) -->
            <circle cx="29" cy="54" r="1.4" fill="#FFFFFF" opacity="0.65"/>
          </g>
          <text x="62" y="36" font-family="Space Grotesk, sans-serif" font-size="26" font-weight="600" fill="#FFFFFF" letter-spacing="1.5">IDANICS</text>
          <text x="62" y="52" font-family="JetBrains Mono, monospace" font-size="7.5" fill="#9FC3E6" letter-spacing="2.5">ISRAEL TAIWAN PRODUCTION CENTER</text>
        </svg>
      </a>
    </div>
    <div class="topnav-links">
      <a href="capabilities.html"{cls("capabilities")}>Capabilities</a>
      <a href="markets.html"{cls("markets")}>Markets</a>
      <a href="about.html"{cls("about")}>About</a>
      <a href="contact.html"{cls("contact")} class="cta-mini">Contact</a>
    </div>
  </div>
</nav>

<nav class="capnav" aria-label="Capabilities quick access">
  <div class="capnav-inner">
    <span class="cap-pill-label">Disciplines:</span>
{pills}
  </div>
</nav>
'''


FOOTER = '''<section class="cta-band">
  <div class="cta-wrap">
    <div>
      <h2>Have a project to build?</h2>
      <p class="cta-sub">Send us a drawing, a spec, or just a question. We reply within one business day.</p>
    </div>
    <a href="contact.html" class="btn btn-primary btn-lg">
      Start a conversation
      <span class="arrow">→</span>
    </a>
  </div>
</section>

<footer class="footer">
  <div class="foot-wrap">
    <div class="foot-brand">
      <svg viewBox="0 0 320 60" xmlns="http://www.w3.org/2000/svg" aria-label="IDANICS" class="foot-logo">
        <defs>
          <linearGradient id="fgrad" x1="0" y1="50" x2="42" y2="22" gradientUnits="userSpaceOnUse">
            <stop offset="0" stop-color="#0E6BB0"/><stop offset="1" stop-color="#2AB0E6"/>
          </linearGradient>
        </defs>
        <g transform="translate(0 4)">
          <!-- Gömböc back (white, smaller) -->
          <path d="M 17 44 C 8 43, 3 38, 3 30 C 3 20, 10 10, 20 8 C 29 6, 35 9, 36 16 C 37 22, 34 28, 29 33 C 25 37, 21 41, 17 44 Z" fill="#FFFFFF" opacity="0.92"/>
          <!-- Gömböc front (gradient) -->
          <path d="M 29 54 C 16 53, 7 46, 6 34 C 5 20, 15 8, 30 6 C 44 4, 52 10, 53 20 C 54 30, 47 38, 40 43 C 35 47, 32 51, 29 54 Z" fill="url(#fgrad)"/>
          <!-- 3D highlight -->
          <path d="M 30 6 C 44 4, 52 10, 53 20 C 53 24, 51 27, 48 29 C 44 20, 37 12, 30 6 Z" fill="#FFFFFF" opacity="0.2"/>
          <!-- stable-point marker -->
          <circle cx="29" cy="54" r="1.4" fill="#FFFFFF" opacity="0.65"/>
        </g>
        <text x="62" y="36" font-family="Space Grotesk, sans-serif" font-size="26" font-weight="600" fill="#FFFFFF" letter-spacing="1.5">IDANICS</text>
        <text x="62" y="52" font-family="JetBrains Mono, monospace" font-size="7.5" fill="#9FC3E6" letter-spacing="2.5">ISRAEL TAIWAN PRODUCTION CENTER</text>
      </svg>
      <p class="foot-tag">End-to-end engineering for the systems that connect tomorrow.</p>
    </div>

    <div class="foot-col">
      <h5>Contact</h5>
      <p><a href="mailto:lior@idanics.com">lior@idanics.com</a></p>
      <p><a href="tel:+972545339113">+972 54 533 9113</a> &middot; mobile</p>
      <p><a href="tel:+97297737753">+972 9 773 7753</a> &middot; office</p>
      <p>HaTaasia 25, Ra'anana 4365413, Israel</p>
    </div>

    <div class="foot-col">
      <h5>Explore</h5>
      <p><a href="capabilities.html">Capabilities</a></p>
      <p><a href="markets.html">Markets</a></p>
      <p><a href="about.html">About &amp; the ITPC model</a></p>
      <p><a href="how-we-build-it.html">How we build it</a></p>
      <p><a href="contact.html">Contact</a></p>
    </div>

    <div class="foot-col">
      <h5>Standards</h5>
      <p>ISO 9001</p>
      <p>IPC/WHMA-A-620</p>
      <p>MIL-DTL-38999</p>
      <p>EN 45545-2</p>
      <p>ITAR-aware</p>
    </div>
  </div>

  <div class="foot-bottom">
    <span>IDANICS Ltd. &middot; C.N. 514743319 &middot; &copy; 2026 &middot; <a href="accessibility.html" style="color:#9FC3E6;">Accessibility</a></span>
    <span class="foot-standards">Facilities in Taiwan &middot; Europe &middot; Israel</span>
  </div>
</footer>

<script src="assets/js/a11y.js" defer></script>
</body>
</html>
'''


# =====================================================================
# PAGE BODIES
# =====================================================================

HOME_BODY = '''<!-- HERO with satellite animation -->
<section class="hero" id="home-hero">
  <!-- The hero's CSS, SVG scene and script live in assets/hero.js + assets/hero.css for home only. -->
</section>

<!-- TRUST STRIP -->
<section class="trust">
  <div class="trust-wrap">
    <span>ISO 9001</span><span class="dot"></span>
    <span>IPC/WHMA-A-620</span><span class="dot"></span>
    <span>MIL-DTL-38999</span><span class="dot"></span>
    <span>EN 45545-2</span><span class="dot"></span>
    <span>ITAR-aware</span><span class="dot"></span>
    <span>Facilities in Taiwan + Europe</span>
  </div>
</section>

<!-- WHAT WE DO — 4 short cards, each linking elsewhere -->
<section class="section-paper">
  <div class="wrap">
    <div class="section-label">What we do</div>
    <h2 class="section-head">Four service pillars, one house, one point of contact.</h2>
    <div class="grid-4">
      <article class="card">
        <div class="num">01</div>
        <svg class="icon" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M6 30 L6 8 L24 8"/><path d="M14 14 L30 14 L30 30 L14 30 Z"/>
          <line x1="18" y1="18" x2="26" y2="18"/><line x1="18" y1="22" x2="26" y2="22"/><line x1="18" y1="26" x2="22" y2="26"/>
        </svg>
        <h3>Design &amp; engineering</h3>
        <p>Electrical, mechanical and RF design from concept through qualification.</p>
        <a class="more" href="capabilities.html">Discover <span>→</span></a>
      </article>
      <article class="card">
        <div class="num">02</div>
        <svg class="icon" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="4" y="12" width="28" height="18" rx="1"/><line x1="4" y1="18" x2="32" y2="18"/>
          <circle cx="10" cy="24" r="1.5"/><circle cx="16" cy="24" r="1.5"/><path d="M10 12 L10 6 L26 6 L26 12"/>
        </svg>
        <h3>Manufacturing &amp; assembly</h3>
        <p>Harnesses, cable assemblies, optical interconnects and PCB-level builds.</p>
        <a class="more" href="capabilities.html">Discover <span>→</span></a>
      </article>
      <article class="card">
        <div class="num">03</div>
        <svg class="icon" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <circle cx="18" cy="18" r="13"/><line x1="5" y1="18" x2="31" y2="18"/><path d="M18 5 Q10 18, 18 31 Q26 18, 18 5"/>
        </svg>
        <h3>Supply chain &amp; logistics</h3>
        <p>Qualified production in Taiwan and Europe, Israeli program management.</p>
        <a class="more" href="about.html">Discover <span>→</span></a>
      </article>
      <article class="card">
        <div class="num">04</div>
        <svg class="icon" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M18 4 L30 10 L30 20 Q30 28, 18 32 Q6 28, 6 20 L6 10 Z"/><polyline points="13 18 17 22 24 14"/>
        </svg>
        <h3>Quality &amp; compliance</h3>
        <p>First-article inspection, documented traceability, qualification packages.</p>
        <a class="more" href="about.html">Discover <span>→</span></a>
      </article>
    </div>
  </div>
</section>

<!-- CAPABILITIES PREVIEW -->
<section class="section-soft">
  <div class="wrap">
    <div class="section-label">Capabilities</div>
    <h2 class="section-head">Ten disciplines. From solar panels to 800G optical crosslinks.</h2>
    <p class="section-lead">
      We design and manufacture every discipline on a modern satellite &mdash; and their ground-side equivalents
      for data centers and defense. Ten disciplines, each with its own standards, suppliers and quality cadence,
      all run through one house.
    </p>
    <div style="display:flex;gap:1rem;flex-wrap:wrap">
      <a href="capabilities.html" class="btn btn-ghost-dark">
        Explore all capabilities <span class="arrow">→</span>
      </a>
    </div>
  </div>
</section>

<!-- INDUSTRIES PREVIEW -->
<section class="section-navy">
  <div class="wrap">
    <div class="section-label light">Markets</div>
    <h2 class="section-head">Fields where failure is not an option.</h2>
    <p class="section-lead">
      Defense, rail, medical, telecom and industrial research — if the system has to work the first time, every time, under conditions that don't forgive a shortcut, we've built hardware for it.
    </p>
    <div style="display:flex;gap:1rem;flex-wrap:wrap;margin-top:2rem">
      <a href="markets.html" class="btn btn-ghost">
        See our markets <span class="arrow">→</span>
      </a>
    </div>
  </div>
</section>
'''

CAPABILITIES_BODY = '''<section class="page-hero">
  <div class="page-hero-inner">
    <div class="eyebrow">Capabilities</div>
    <h1>Ten disciplines, one point of contact.</h1>
    <p class="lead">
      Optical and RF cables, mmWave antennas, phased arrays, custom solar panels, cooling and thermal systems,
      backup power and batteries, BLDC motors and their drivers, quantum-grade PCBAs, and SOFC-based generators.
      Every discipline has its own standards and its own supply chain &mdash; we own all of them.
    </p>
  </div>
</section>

<section class="section-paper">
  <div class="wrap">
    <div class="grid-6">

      <a class="tile tile-link" href="cap-optical-cables.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <line x1="6" y1="10" x2="34" y2="10"/><line x1="6" y1="20" x2="34" y2="20"/><line x1="6" y1="30" x2="34" y2="30"/>
          <circle cx="12" cy="10" r="1.6" fill="currentColor"/><circle cx="22" cy="20" r="1.6" fill="currentColor"/><circle cx="30" cy="30" r="1.6" fill="currentColor"/>
        </svg>
        <h3>Optical communication cables</h3>
        <p>Short- and long-reach fiber, DAC, AOC, up to 800G coherent at 1550 nm. QSFP, OSFP form factors, LPO roadmap. Transceivers built on photonic integrated circuits through our supply partner.</p>
        <span class="tile-foot">1550 nm &middot; 800G OISL</span>
      </a>

      <a class="tile tile-link" href="cap-mmwave-antennas.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M20 8 L30 24 L10 24 Z"/><line x1="20" y1="24" x2="20" y2="34"/>
          <circle cx="20" cy="8" r="1.2" fill="currentColor"/>
          <path d="M14 14 Q20 11, 26 14"/><path d="M11 18 Q20 13, 29 18"/>
        </svg>
        <h3>Ka / Ku &amp; mmWave antennas</h3>
        <p>mmWave arrays, SatCom terminals, dish and patch designs from concept to flight hardware. 2&ndash;110 GHz coverage. In-house R&amp;D on antenna arrays for drone detection, SatCom ground segment and mobile backhaul.</p>
        <span class="tile-foot">In-house RF R&amp;D</span>
      </a>

      <a class="tile tile-link" href="cap-solar-panels.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="6" y="8" width="28" height="24" rx="1"/>
          <line x1="13" y1="8" x2="13" y2="32"/><line x1="20" y1="8" x2="20" y2="32"/><line x1="27" y1="8" x2="27" y2="32"/>
          <line x1="6" y1="20" x2="34" y2="20"/>
        </svg>
        <h3>Custom solar panels</h3>
        <p>Solar arrays sized and laid out per mission &mdash; satellite body-mounted, deployable wings, and rooftop industrial / hotel installs. Power budget to spec, thermal and radiation hardening for LEO.</p>
        <span class="tile-foot">Sized per mission</span>
      </a>

      <a class="tile tile-link" href="cap-rf-cables.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="6" y="18" width="6" height="4" rx="1"/><rect x="28" y="18" width="6" height="4" rx="1"/>
          <path d="M12 20 Q20 10, 28 20"/><path d="M12 20 Q20 30, 28 20"/><path d="M12 20 Q20 15, 28 20" stroke-dasharray="1 1.5"/>
        </svg>
        <h3>Flexible &amp; rigid RF cables</h3>
        <p>Coax, waveguide and hybrid interconnects for satellite, airborne and defense RF chains. MIL-DTL-38999 connectors, phase-matched sets, low-loss assemblies up to 110 GHz.</p>
        <span class="tile-foot">Coax &middot; waveguide &middot; hybrids</span>
      </a>

      <a class="tile tile-link" href="cap-quantum-pcba.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="6" y="6" width="28" height="28" rx="1"/>
          <circle cx="14" cy="14" r="1.6"/><circle cx="26" cy="14" r="1.6"/>
          <circle cx="14" cy="26" r="1.6"/><circle cx="26" cy="26" r="1.6"/>
          <line x1="14" y1="16" x2="14" y2="24"/><line x1="26" y1="16" x2="26" y2="24"/>
          <line x1="16" y1="14" x2="24" y2="14"/><line x1="16" y1="26" x2="24" y2="26"/>
          <line x1="20" y1="14" x2="20" y2="26"/>
        </svg>
        <h3>Quantum PCBA capabilities</h3>
        <p>High-density boards for quantum-era payloads &mdash; cryo-compatible stack-ups, controlled impedance to 110 GHz, mixed-signal with on-board analog front-ends. Prototype through qualified serial production.</p>
        <span class="tile-foot">Cryo &middot; mixed-signal</span>
      </a>

      <a class="tile tile-link" href="cap-cooling-thermal.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M20 4 L20 36"/><path d="M20 10 L14 14 M20 10 L26 14"/><path d="M20 20 L14 24 M20 20 L26 24"/>
          <circle cx="20" cy="30" r="4"/>
        </svg>
        <h3>Cooling &amp; thermal systems</h3>
        <p>Liquid and two-phase cooling loops for satellite payloads, AI server racks (CDU, sidecar, rear-door) and defense electronics. Heat-pipe and cold-plate design, loop qualification, serial manufacture.</p>
        <span class="tile-foot">Liquid &middot; two-phase</span>
      </a>

      <a class="tile tile-link" href="cap-backup-power.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="8" y="10" width="24" height="20" rx="1"/>
          <rect x="4" y="16" width="4" height="8"/>
          <line x1="14" y1="16" x2="14" y2="24"/><line x1="18" y1="16" x2="18" y2="24"/>
          <line x1="22" y1="16" x2="22" y2="24"/><line x1="26" y1="16" x2="26" y2="24"/>
        </svg>
        <h3>Backup power &amp; batteries</h3>
        <p>Battery pack integration and BMS for satellite, rail and industrial storage. Cell selection, thermal design, safety and abuse testing, qualification to the program's standards.</p>
        <span class="tile-foot">Pack &middot; BMS</span>
      </a>

      <a class="tile tile-link" href="cap-phased-array.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <circle cx="12" cy="12" r="1.6"/><circle cx="20" cy="12" r="1.6"/><circle cx="28" cy="12" r="1.6"/>
          <circle cx="12" cy="20" r="1.6"/><circle cx="20" cy="20" r="1.6"/><circle cx="28" cy="20" r="1.6"/>
          <circle cx="12" cy="28" r="1.6"/><circle cx="20" cy="28" r="1.6"/><circle cx="28" cy="28" r="1.6"/>
          <rect x="6" y="6" width="28" height="28" rx="1"/>
        </svg>
        <h3>Phased array</h3>
        <p>Beam-steered downlink and uplink arrays for satellite, ground segment and defense radar. Element design, calibration, beam-forming firmware and tested array integration.</p>
        <span class="tile-foot">Beam-steered downlink</span>
      </a>

      <a class="tile tile-link" href="cap-motors.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <circle cx="20" cy="20" r="11"/><circle cx="20" cy="20" r="4"/>
          <line x1="20" y1="4" x2="20" y2="9"/><line x1="20" y1="31" x2="20" y2="36"/>
          <line x1="4" y1="20" x2="9" y2="20"/><line x1="31" y1="20" x2="36" y2="20"/>
        </svg>
        <h3>Custom motors, drivers &amp; electromagnets</h3>
        <p>BLDC motors and their matched FOC drivers designed as one set. Gimbals, solenoids, latching valves, reaction wheels. GL40-class program in prototype &mdash; motor and driver firmware together.</p>
        <span class="tile-foot">BLDC + matched drivers</span>
      </a>

      <a class="tile tile-link" href="cap-sofc-generators.html">
        <svg class="tile-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="8" y="12" width="24" height="20" rx="1"/>
          <line x1="8" y1="18" x2="32" y2="18"/><line x1="8" y1="24" x2="32" y2="24"/>
          <path d="M14 12 L14 6 L26 6 L26 12"/>
          <circle cx="20" cy="9" r="1.2" fill="currentColor"/>
        </svg>
        <h3>SOFC-based generators</h3>
        <p>Solid-oxide fuel cell systems for industrial, data-center and remote power. Gas-to-electricity with cogeneration; ~60% electrical efficiency. Partnership with Delta Electronics (Taiwan).</p>
        <span class="tile-foot">Ground power &middot; cogen</span>
      </a>

    </div>
  </div>
</section>

<section class="section-soft">
  <div class="wrap">
    <div class="section-label">How it comes together</div>
    <h2 class="section-head">See how we build it, step by step.</h2>
    <p class="section-lead">
      An interactive walkthrough of the IDANICS value chain &mdash; from the client intent that starts every project,
      to the system operating in service.
    </p>
    <a href="how-we-build-it.html" class="btn btn-ghost-dark" target="_blank" rel="noopener">
      Open the explainer <span class="arrow">→</span>
    </a>
  </div>
</section>
'''

MARKETS_BODY = '''<section class="page-hero">
  <div class="page-hero-inner">
    <div class="eyebrow">Markets</div>
    <h1>Fields where failure is not an option.</h1>
    <p class="lead">
      Defense primes, rail OEMs, medical device makers, telecom operators and industrial research labs.
      If the system has to work under conditions that don't forgive a shortcut, we've built hardware for it.
    </p>
  </div>
</section>

<section class="section-paper">
  <div class="wrap">
    <div class="grid-4" style="grid-template-columns:repeat(2,1fr);gap:2rem">

      <article class="card" style="border-top-color:var(--blue-600)">
        <svg class="icon" width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M24 4 L36 10 L36 26 Q36 36, 24 42 Q12 36, 12 26 L12 10 Z"/><path d="M18 24 L22 28 L32 18"/>
        </svg>
        <h3>Defense &amp; aerospace</h3>
        <p>
          Harnesses, interconnects and electromechanical assemblies for airborne, naval and ground programs.
          MIL-DTL-38999 connectors, MIL-STD-810 environmental, MIL-STD-461 EMC. Full qualification packages for IDF, RAFAEL and prime contractor programs.
        </p>
        <span class="tile-foot">MIL-SPEC &middot; EMC &middot; Qualification</span>
      </article>

      <article class="card" style="border-top-color:var(--blue-600)">
        <svg class="icon" width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="8" y="10" width="32" height="24" rx="2"/><line x1="8" y1="26" x2="40" y2="26"/>
          <circle cx="14" cy="38" r="2"/><circle cx="34" cy="38" r="2"/>
          <line x1="14" y1="34" x2="14" y2="36"/><line x1="34" y1="34" x2="34" y2="36"/>
        </svg>
        <h3>Rail &amp; transportation</h3>
        <p>
          EN 45545-2 fire-rated harnesses, signal cables and panel assemblies for rolling stock, signaling and depot infrastructure.
          Design review against hazard level 3 requirements, material certification, serial production with full traceability.
        </p>
        <span class="tile-foot">EN 45545-2 &middot; HL3 &middot; Rolling stock</span>
      </article>

      <article class="card" style="border-top-color:var(--blue-600)">
        <svg class="icon" width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M24 8 L24 40"/><path d="M8 24 L40 24"/><circle cx="24" cy="24" r="14"/>
        </svg>
        <h3>Medical devices</h3>
        <p>
          Cable assemblies for imaging systems, surgical tools, diagnostics and life-support equipment.
          ISO 13485 pathway available on request. Clean-build processes, biocompatible materials where required, documented process controls.
        </p>
        <span class="tile-foot">ISO 13485 &middot; Diagnostics &middot; Imaging</span>
      </article>

      <article class="card" style="border-top-color:var(--blue-600)">
        <svg class="icon" width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <rect x="8" y="10" width="32" height="28" rx="1"/><line x1="8" y1="18" x2="40" y2="18"/><line x1="8" y1="26" x2="40" y2="26"/>
          <circle cx="13" cy="14" r="0.8" fill="currentColor"/><circle cx="13" cy="22" r="0.8" fill="currentColor"/><circle cx="13" cy="30" r="0.8" fill="currentColor"/>
        </svg>
        <h3>Telecom &amp; data center</h3>
        <p>
          AI-ready server racks, liquid-cooling CDUs, 800G optical interconnects for hyperscale builds and research clusters.
          OISL and phased-array ground segment for satellite operators. Delivered under the IDANICS.AIDC brand.
        </p>
        <span class="tile-foot">AI &middot; 800G &middot; Liquid cooling</span>
      </article>

      <article class="card" style="border-top-color:var(--blue-600);grid-column:1/-1;max-width:50%">
        <svg class="icon" width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <circle cx="24" cy="24" r="8"/><circle cx="24" cy="24" r="2"/>
          <line x1="24" y1="6" x2="24" y2="10"/><line x1="24" y1="38" x2="24" y2="42"/>
          <line x1="6" y1="24" x2="10" y2="24"/><line x1="38" y1="24" x2="42" y2="24"/>
        </svg>
        <h3>Industrial &amp; research</h3>
        <p>
          Custom assemblies for test labs, universities and automation lines. Short-run friendly, prototype-to-pilot support,
          and documentation standards that scale with the program.
        </p>
        <span class="tile-foot">Short run &middot; Prototype &middot; Pilot</span>
      </article>

    </div>
  </div>
</section>
'''

ABOUT_BODY = '''<section class="page-hero">
  <div class="page-hero-inner">
    <div class="eyebrow">About</div>
    <h1>Engineered in Israel. Built with Taiwan and Europe. Delivered under one name.</h1>
    <p class="lead">
      IDANICS is an end-to-end engineering and manufacturing house. ITPC &mdash; Israel Taiwan Production Center &mdash;
      is how we deliver: one interface, one quote, one delivery date, backed by a network of qualified factories.
    </p>
  </div>
</section>

<section class="section-paper">
  <div class="wrap">
    <div class="section-label">The ITPC model</div>
    <h2 class="section-head">You get one point of contact. We handle the rest.</h2>
    <p class="section-lead">
      Behind the ITPC interface sit qualified factories, decades of Israeli-Asian industrial relationships, and engineering ownership of every step.
      Nothing is sub-contracted blindly. Nothing ships without our QA signature.
    </p>

    <div class="itpc-stages">
      <div class="itpc-stage">
        <div class="itpc-stage-head">
          <span class="itpc-num">01</span>
          <span class="itpc-loc">Ra'anana &middot; Israel</span>
        </div>
        <h3>Engineering &amp; program management</h3>
        <ul>
          <li>Specification, design review, DfM analysis</li>
          <li>Supplier qualification &amp; on-site audits</li>
          <li>Program ownership &mdash; one engineer, named</li>
          <li>Direct client contact in Israeli business hours</li>
        </ul>
      </div>
      <div class="itpc-arrow" aria-hidden="true">
        <svg viewBox="0 0 48 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">
          <line x1="2" y1="12" x2="40" y2="12"/><path d="M34 4 L44 12 L34 20"/>
        </svg>
      </div>
      <div class="itpc-stage">
        <div class="itpc-stage-head">
          <span class="itpc-num">02</span>
          <span class="itpc-loc">Taiwan &middot; Europe</span>
        </div>
        <h3>Qualified manufacturing</h3>
        <ul>
          <li>Taiwan: connectors, cables, PCBs, servers</li>
          <li>Europe: defense-grade harness, EMC-sensitive builds</li>
          <li>All production to IPC/WHMA-A-620 Rev D and above</li>
          <li>Direct line to factory leadership on every program</li>
        </ul>
      </div>
      <div class="itpc-arrow" aria-hidden="true">
        <svg viewBox="0 0 48 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">
          <line x1="2" y1="12" x2="40" y2="12"/><path d="M34 4 L44 12 L34 20"/>
        </svg>
      </div>
      <div class="itpc-stage">
        <div class="itpc-stage-head">
          <span class="itpc-num">03</span>
          <span class="itpc-loc">Back to Israel</span>
        </div>
        <h3>QA, integration &amp; delivery</h3>
        <ul>
          <li>Incoming inspection against your spec</li>
          <li>Integration, labeling, kitting to your line format</li>
          <li>Door-to-door delivery, local service, local accountability</li>
          <li>10+ year documentation retention</li>
        </ul>
      </div>
    </div>

    <div style="margin-top:3rem;display:flex;gap:1rem;flex-wrap:wrap">
      <a href="how-we-build-it.html" class="btn btn-ghost-dark" target="_blank" rel="noopener">
        See the full 8-step explainer <span class="arrow">→</span>
      </a>
    </div>
  </div>
</section>

<section class="section-soft">
  <div class="wrap">
    <div class="section-label">Case in brief</div>
    <h2 class="section-head">A three-year defense harness program.</h2>
    <div class="case-grid">
      <div class="case-copy">
        <p>
          A Tier-1 defense prime had a cable assembly program slipping on quality and schedule.
          We took the drawings, qualified a new Europe-based build partner, ran a corrective-action
          cycle on the Rev A design, and have delivered every lot since on time.
        </p>
        <p class="case-note">
          Program details are confidential. Reference available on request under NDA.
        </p>
      </div>
      <div class="case-stats">
        <div class="stat"><div class="stat-val">300<span class="stat-unit">+</span></div><div class="stat-lbl">Assemblies delivered</div></div>
        <div class="stat"><div class="stat-val">3<span class="stat-unit">yr</span></div><div class="stat-lbl">Program length so far</div></div>
        <div class="stat"><div class="stat-val">100<span class="stat-unit">%</span></div><div class="stat-lbl">First-pass yield since Rev B</div></div>
        <div class="stat"><div class="stat-val">0</div><div class="stat-lbl">Field failures reported</div></div>
      </div>
    </div>
  </div>
</section>

<section class="section-paper">
  <div class="wrap">
    <div class="section-label">The company</div>
    <h2 class="section-head">Who we are.</h2>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:3rem;max-width:960px">
      <div>
        <h3 style="font-family:var(--font-display);font-weight:500;font-size:1.2rem;letter-spacing:-0.01em;margin:0 0 .75rem">Legal entity</h3>
        <p style="font-size:.95rem;line-height:1.6;color:var(--ink-muted);margin:0">
          IDANICS Ltd. (<span lang="he">עידניקס בע״מ</span>)<br>
          Company number: 514743319<br>
          HaTaasia 25, Ra'anana, Israel
        </p>
      </div>
      <div>
        <h3 style="font-family:var(--font-display);font-weight:500;font-size:1.2rem;letter-spacing:-0.01em;margin:0 0 .75rem">Leadership</h3>
        <p style="font-size:.95rem;line-height:1.6;color:var(--ink-muted);margin:0">
          Tal Haliva &mdash; CEO<br>
          Background: electronics manufacturing, Israeli-Taiwanese industrial partnerships, program management for defense and telecom primes.
        </p>
      </div>
    </div>
  </div>
</section>
'''

CONTACT_BODY = '''<section class="page-hero">
  <div class="page-hero-inner">
    <div class="eyebrow">Contact</div>
    <h1>Let's start a conversation.</h1>
    <p class="lead">
      Send a drawing, a specification, or just a question. We reply to every inquiry within one business day,
      in English or Hebrew.
    </p>
  </div>
</section>

<section class="section-paper">
  <div class="wrap">
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:4rem;max-width:1080px">

      <div>
        <div class="section-label">Direct contact</div>
        <h2 class="section-head" style="font-size:1.8rem">Prefer email or phone?</h2>

        <div style="display:grid;gap:2rem;margin-top:1.5rem">
          <div>
            <h3 style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--ink-muted);margin:0 0 .4rem">Your point of contact</h3>
            <p style="font-size:1.05rem;margin:0 0 .15rem;font-weight:600;color:var(--ink)">Lior Asherian</p>
            <p style="font-size:.9rem;margin:0 0 .5rem;color:var(--ink-muted)">VP Operations, IDANICS / ITPC</p>
            <p style="font-size:1.1rem;margin:0"><a href="mailto:lior@idanics.com" style="color:var(--blue-600);text-decoration:none">lior@idanics.com</a></p>
          </div>
          <div>
            <h3 style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--ink-muted);margin:0 0 .4rem">Phone</h3>
            <p style="font-size:1rem;margin:0 0 .3rem"><a href="tel:+972545339113" style="color:var(--ink);text-decoration:none">+972 54 533 9113</a> &middot; <span style="color:var(--ink-muted)">mobile</span></p>
            <p style="font-size:1rem;margin:0 0 .3rem"><a href="tel:+97297737753" style="color:var(--ink);text-decoration:none">+972 9 773 7753</a> &middot; <span style="color:var(--ink-muted)">office</span></p>
            <p style="font-size:.95rem;margin:0;color:var(--ink-muted)">+972 77 470 1062 &middot; fax</p>
          </div>
          <div>
            <h3 style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--ink-muted);margin:0 0 .4rem">Office</h3>
            <p style="font-size:1rem;margin:0;line-height:1.6">
              IDANICS Ltd.<br>
              HaTaasia 25<br>
              Ra'anana 4365413, Israel<br>
              <span style="color:var(--ink-muted);font-size:.9rem">P.O. Box 2554</span>
            </p>
          </div>
          <div>
            <h3 style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--ink-muted);margin:0 0 .4rem">Hours</h3>
            <p style="font-size:1rem;margin:0;line-height:1.6">
              Sunday &ndash; Thursday, 09:00 &ndash; 18:00 IST<br>
              <span style="color:var(--ink-muted);font-size:.9rem">Email monitored outside hours</span>
            </p>
          </div>
        </div>
      </div>

      <div>
        <div class="section-label">Send a message</div>
        <h2 class="section-head" style="font-size:1.8rem">Or use this form.</h2>

        <!-- Success banner shown after Formsubmit redirects with ?sent=1 -->
        <div id="contact-sent" style="display:none;margin-top:1.5rem;padding:1.4rem 1.6rem;background:#E8F4EC;border-left:3px solid #1B8A5A;color:#0F3D28;font-size:.98rem;line-height:1.55">
          <strong style="display:block;margin-bottom:.35rem;font-size:1.05rem">Thank you &mdash; your message is on its way.</strong>
          We reply to every inquiry within one business day. If it&rsquo;s urgent, email
          <a href="mailto:lior@idanics.com" style="color:#0E6BB0">lior@idanics.com</a> directly.
        </div>

        <form id="contact-form" method="POST" action="https://formsubmit.co/tal@idanics.com"
              style="margin-top:1.5rem;display:grid;gap:1.1rem">

          <!-- Formsubmit.co configuration (hidden) -->
          <input type="hidden" name="_subject" value="Website inquiry — IDANICS">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="_next" value="https://idanics.github.io/idanics-website/contact.html?sent=1">
          <input type="hidden" name="_autoresponse" value="Thank you for contacting IDANICS. We have received your message and will reply within one business day. — The IDANICS team">
          <!-- Honeypot anti-spam (bots fill this, humans leave it empty) -->
          <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">

          <label style="display:grid;gap:.35rem">
            <span style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-muted)">Your name</span>
            <input type="text" name="name" required autocomplete="name"
              style="padding:.75rem;border:1px solid var(--stroke-strong);border-radius:2px;font:inherit;background:var(--paper)">
          </label>
          <label style="display:grid;gap:.35rem">
            <span style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-muted)">Company</span>
            <input type="text" name="company" autocomplete="organization"
              style="padding:.75rem;border:1px solid var(--stroke-strong);border-radius:2px;font:inherit;background:var(--paper)">
          </label>
          <label style="display:grid;gap:.35rem">
            <span style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-muted)">Email</span>
            <input type="email" name="email" required autocomplete="email"
              style="padding:.75rem;border:1px solid var(--stroke-strong);border-radius:2px;font:inherit;background:var(--paper)">
          </label>
          <label style="display:grid;gap:.35rem">
            <span style="font-family:var(--font-mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-muted)">What are you building?</span>
            <textarea name="message" rows="5" required
              style="padding:.75rem;border:1px solid var(--stroke-strong);border-radius:2px;font:inherit;background:var(--paper);resize:vertical"></textarea>
          </label>
          <button type="submit" class="btn btn-primary" style="background:var(--navy-850);color:#fff;justify-self:start">
            Send message <span class="arrow">→</span>
          </button>
          <p style="font-size:.8rem;color:var(--ink-muted);margin:0;line-height:1.5">
            We never share your details. Prefer email? Write to <a href="mailto:lior@idanics.com" style="color:var(--blue-600)">lior@idanics.com</a>.
          </p>
        </form>

        <script>
          // Show the success banner and hide the form when Formsubmit redirects back with ?sent=1.
          (function(){
            try {
              var p = new URLSearchParams(window.location.search);
              if (p.get("sent") === "1") {
                var banner = document.getElementById("contact-sent");
                var form = document.getElementById("contact-form");
                if (banner) banner.style.display = "block";
                if (form) form.style.display = "none";
                if (banner) banner.scrollIntoView({behavior:"smooth", block:"center"});
              }
            } catch(e) {}
          })();
        </script>
      </div>

    </div>
  </div>
</section>
'''


# =====================================================================
# WRITE PAGES
# =====================================================================

pages = [
    ("index.html", "home",
     "IDANICS &middot; End-to-end engineering for the systems that connect tomorrow",
     "Ten engineering disciplines designed in Israel and manufactured with our partners in Taiwan and Europe: RF antennas, phased arrays, optical and RF cables, solar panels, quantum PCBAs, motors with matched drivers, cooling, backup power, SOFC generators.",
     None),  # home uses a custom body (built separately — see below)
    ("capabilities.html", "capabilities",
     "Capabilities &middot; IDANICS",
     "Ten engineering disciplines under one roof: optical cables, Ka/Ku/mmWave antennas, custom solar panels, RF cables, quantum PCBAs, cooling and thermal, backup power, phased arrays, custom motors with matched FOC drivers, and SOFC generators.",
     CAPABILITIES_BODY),
    ("markets.html", "markets",
     "Markets &middot; IDANICS",
     "Defense, rail, medical, telecom and industrial research — the markets IDANICS supplies hardware to.",
     MARKETS_BODY),
    ("about.html", "about",
     "About &middot; IDANICS",
     "IDANICS and the ITPC model: engineered in Israel, built with qualified factories in Taiwan and Europe, delivered under one name.",
     ABOUT_BODY),
    ("contact.html", "contact",
     "Contact &middot; IDANICS",
     "Contact IDANICS. Lior Asherian, VP Operations. lior@idanics.com, +972 54 533 9113, HaTaasia 25, Ra'anana 4365413, Israel.",
     CONTACT_BODY),
]

# Home has a special body — reuse the full hero animation from the old single-page site.
# That full hero (SVG satellite, stage indicator, starfield, replay) is sizable; we keep
# it inline in index.html and include the shared common.css above. The home body below
# is injected into a wrapper placeholder; we'll replace that placeholder with the real
# hero HTML/CSS from the existing index.html in a second step.

for path, active, title, description, body in pages:
    if body is None:
        continue  # home handled separately below
    html = head(title, description, path) + topnav(active) + body + FOOTER
    full = os.path.join(HERE, path)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {path} ({os.path.getsize(full)} bytes)")

print("Done (home page built separately).")
