#!/usr/bin/env python3
"""Generate the 10 capability detail pages linked from the satellite callouts."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------- shared blocks ----------

def build_nav(current_slug=None):
    """Top navigation + capability pill row. current_slug highlights that pill."""
    def pill(slug, label):
        css = 'cap-pill active' if slug == current_slug else 'cap-pill'
        return f'    <a href="{slug}.html" class="{css}">{label}</a>'
    pills = "\n".join([
        pill("cap-optical-cables", "Optical"),
        pill("cap-mmwave-antennas", "mmWave"),
        pill("cap-solar-panels", "Solar"),
        pill("cap-rf-cables", "RF cables"),
        pill("cap-quantum-pcba", "Quantum PCBA"),
        pill("cap-quantum-rf", "Quantum RF"),
        pill("cap-cooling-thermal", "Cooling"),
        pill("cap-backup-power", "Backup power"),
        pill("cap-phased-array", "Phased array"),
        pill("cap-motors", "Motors"),
        pill("cap-integrated-servos", "Integrated servos"),
        pill("cap-sofc-generators", "SOFC"),
    ])
    return f'''<nav class="topnav" aria-label="Primary navigation">
  <div class="topnav-inner">
    <div class="topnav-logo">
      <a href="index.html" aria-label="IDANICS home">
        <img src="assets/img/logo-main-white.png" alt="ITPC — a brand of IDANICS Ltd.">
        <span class="brand-tag">ISRAEL TAIWAN<br>PRODUCTION CENTER</span>
      </a>
    </div>
    <div class="topnav-links">
      <a href="capabilities.html">Capabilities</a>
      <a href="markets.html">Markets</a>
      <a href="about.html">About</a>
      <a href="contact.html" class="cta-mini">Contact</a>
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

FOOTER = '''<footer class="footer">
  <div class="foot-wrap">
    <div class="foot-brand">
      <img src="assets/img/logo-main-white.png" alt="ITPC — a brand of IDANICS Ltd." class="foot-logo">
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


SITE_URL = "https://itpc.co.il"
OG_IMAGE = f"{SITE_URL}/assets/img/og-default.jpg"


def head(title, description, canonical_slug):
    canonical = f"{SITE_URL}/{canonical_slug}"
    full_title = f"{title} · IDANICS Capabilities"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{description}">
<meta name="author" content="IDANICS Ltd.">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canonical}">

<!-- Open Graph -->
<meta property="og:site_name" content="IDANICS / ITPC">
<meta property="og:type" content="article">
<meta property="og:title" content="{title} — IDANICS">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">

<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title} — IDANICS">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{OG_IMAGE}">

<!-- Icons -->
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta name="theme-color" content="#0A1E3A">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="assets/common.css">
<link rel="stylesheet" href="assets/css/a11y.css">
</head>
<body>
'''


# ---------- illustration SVGs per capability ----------
# Each is a schematic / technical diagram in the site's cyan-on-navy style.

ILL_OPTICAL = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="opSat" cx="0.35" cy="0.35" r="0.7">
      <stop offset="0" stop-color="#F5D373"/><stop offset="1" stop-color="#3A2614"/>
    </radialGradient>
  </defs>
  <!-- stars -->
  <g fill="#B8C8E0" opacity="0.5">
    <circle cx="60" cy="60" r="0.8"/><circle cx="920" cy="80" r="0.8"/>
    <circle cx="200" cy="360" r="0.6"/><circle cx="800" cy="340" r="0.6"/>
  </g>
  <!-- Satellite A (left) -->
  <g transform="translate(220,200)">
    <rect x="-16" y="-40" width="32" height="80" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.8"/>
    <rect x="-56" y="-18" width="40" height="34" fill="#1B3458" stroke="#5C7BA5" stroke-width="0.5"/>
    <rect x="16" y="-18" width="40" height="34" fill="#1B3458" stroke="#5C7BA5" stroke-width="0.5"/>
    <circle cx="0" cy="-54" r="10" fill="url(#opSat)"/>
    <circle cx="0" cy="-54" r="3" fill="#2AB0E6"/>
  </g>
  <!-- Satellite B (right) -->
  <g transform="translate(760,210)">
    <rect x="-16" y="-40" width="32" height="80" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.8"/>
    <rect x="-56" y="-18" width="40" height="34" fill="#1B3458" stroke="#5C7BA5" stroke-width="0.5"/>
    <rect x="16" y="-18" width="40" height="34" fill="#1B3458" stroke="#5C7BA5" stroke-width="0.5"/>
    <circle cx="0" cy="-54" r="10" fill="url(#opSat)"/>
    <circle cx="0" cy="-54" r="3" fill="#2AB0E6"/>
  </g>
  <!-- OISL laser beam -->
  <line x1="230" y1="146" x2="750" y2="156" stroke="#2AB0E6" stroke-width="1.2" opacity="0.9"/>
  <line x1="230" y1="146" x2="750" y2="156" stroke="#9EE6FF" stroke-width="2.6" opacity="0.25"/>
  <!-- beam label -->
  <text x="490" y="128" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#9EE6FF" letter-spacing="2">1550 nm &#183; 800 Gbps OISL</text>
  <!-- bitstream dots (data flowing) -->
  <g fill="#9EE6FF">
    <circle cx="340" cy="149" r="2"/><circle cx="430" cy="151" r="2"/>
    <circle cx="520" cy="152" r="2"/><circle cx="610" cy="154" r="2"/>
  </g>
  <!-- Cross-section callout (bottom) -->
  <g transform="translate(490,320)">
    <text x="0" y="-16" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">FIBER OPTIC HARNESS &#183; CROSS SECTION</text>
    <g transform="translate(-220,0)">
      <circle r="38" fill="#1B3458" stroke="#2AB0E6" stroke-width="1"/>
      <g fill="#9EE6FF">
        <circle cx="-14" cy="-10" r="3"/><circle cx="0" cy="-15" r="3"/><circle cx="14" cy="-10" r="3"/>
        <circle cx="-18" cy="6" r="3"/><circle cx="0" cy="4" r="3"/><circle cx="18" cy="6" r="3"/>
        <circle cx="-10" cy="18" r="3"/><circle cx="10" cy="18" r="3"/>
      </g>
      <text x="0" y="60" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">8-channel SM fiber</text>
    </g>
    <g transform="translate(0,0)">
      <rect x="-40" y="-26" width="80" height="52" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.8" rx="3"/>
      <rect x="-32" y="-18" width="16" height="36" fill="#2AB0E6" opacity="0.5"/>
      <rect x="-10" y="-18" width="16" height="36" fill="#2AB0E6" opacity="0.7"/>
      <rect x="12" y="-18" width="16" height="36" fill="#2AB0E6" opacity="0.9"/>
      <text x="0" y="48" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">MT/MPO connector</text>
    </g>
    <g transform="translate(220,0)">
      <rect x="-40" y="-26" width="80" height="52" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.8" rx="3"/>
      <rect x="-30" y="-16" width="60" height="4" fill="#2AB0E6" opacity="0.8"/>
      <rect x="-30" y="-8" width="60" height="4" fill="#2AB0E6" opacity="0.6"/>
      <rect x="-30" y="0" width="60" height="4" fill="#2AB0E6" opacity="0.4"/>
      <rect x="-30" y="8" width="60" height="4" fill="#2AB0E6" opacity="0.6"/>
      <text x="0" y="48" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">800G CPO module</text>
    </g>
  </g>
</svg>'''

ILL_MMWAVE = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <g fill="#B8C8E0" opacity="0.4">
    <circle cx="80" cy="60" r="0.7"/><circle cx="900" cy="80" r="0.7"/>
  </g>
  <!-- Horn antenna -->
  <g transform="translate(180,210)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">CONICAL HORN &#183; KA-BAND</text>
    <polygon points="-70,-80 70,-80 30,30 -30,30" fill="#17304F" stroke="#2AB0E6" stroke-width="1"/>
    <polygon points="-70,-80 70,-80 65,-72 -65,-72" fill="#2AB0E6" opacity="0.4"/>
    <rect x="-22" y="30" width="44" height="18" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.8"/>
    <rect x="-14" y="48" width="28" height="36" fill="#1B3458" stroke="#5C7BA5" stroke-width="0.5"/>
    <!-- waves -->
    <g stroke="#2AB0E6" fill="none" stroke-width="0.9" opacity="0.6">
      <path d="M -90 -100 Q 0 -140 90 -100"/>
      <path d="M -100 -120 Q 0 -168 100 -120"/>
      <path d="M -110 -140 Q 0 -196 110 -140"/>
    </g>
  </g>
  <!-- Patch array -->
  <g transform="translate(500,210)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">PATCH ARRAY &#183; MMWAVE</text>
    <rect x="-70" y="-80" width="140" height="140" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.8" rx="2"/>
    <g fill="#2AB0E6">
      <rect x="-56" y="-66" width="20" height="20" rx="2"/><rect x="-30" y="-66" width="20" height="20" rx="2"/>
      <rect x="-4" y="-66" width="20" height="20" rx="2"/><rect x="22" y="-66" width="20" height="20" rx="2"/>
      <rect x="48" y="-66" width="20" height="20" rx="2"/>
      <rect x="-56" y="-40" width="20" height="20" rx="2"/><rect x="-30" y="-40" width="20" height="20" rx="2"/>
      <rect x="-4" y="-40" width="20" height="20" rx="2"/><rect x="22" y="-40" width="20" height="20" rx="2"/>
      <rect x="48" y="-40" width="20" height="20" rx="2"/>
      <rect x="-56" y="-14" width="20" height="20" rx="2"/><rect x="-30" y="-14" width="20" height="20" rx="2"/>
      <rect x="-4" y="-14" width="20" height="20" rx="2"/><rect x="22" y="-14" width="20" height="20" rx="2"/>
      <rect x="48" y="-14" width="20" height="20" rx="2"/>
      <rect x="-56" y="12" width="20" height="20" rx="2"/><rect x="-30" y="12" width="20" height="20" rx="2"/>
      <rect x="-4" y="12" width="20" height="20" rx="2"/><rect x="22" y="12" width="20" height="20" rx="2"/>
      <rect x="48" y="12" width="20" height="20" rx="2"/>
    </g>
  </g>
  <!-- Dish -->
  <g transform="translate(820,210)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">OFFSET REFLECTOR &#183; KU</text>
    <path d="M -70 60 Q -90 -40 0 -90 Q 90 -40 70 60 Z" fill="#17304F" stroke="#2AB0E6" stroke-width="1"/>
    <ellipse cx="0" cy="-75" rx="75" ry="14" fill="#0A1222" opacity="0.6"/>
    <line x1="0" y1="-75" x2="0" y2="-30" stroke="#8B96A8" stroke-width="2"/>
    <circle cx="0" cy="-30" r="8" fill="#2AB0E6"/>
  </g>
</svg>'''

ILL_SOLAR = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="spSolar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#1B3458"/><stop offset="1" stop-color="#0E2240"/>
    </linearGradient>
    <radialGradient id="spSun" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#FFE499"/><stop offset="1" stop-color="#FFB64A" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <!-- Sun -->
  <circle cx="100" cy="90" r="70" fill="url(#spSun)"/>
  <circle cx="100" cy="90" r="22" fill="#FFE499"/>
  <!-- Sun rays -->
  <g stroke="#2AB0E6" stroke-width="0.8" opacity="0.5">
    <line x1="200" y1="100" x2="340" y2="170"/>
    <line x1="210" y1="120" x2="340" y2="190"/>
    <line x1="220" y1="140" x2="340" y2="210"/>
    <line x1="200" y1="160" x2="340" y2="240"/>
  </g>
  <!-- Solar panel array -->
  <g transform="translate(360,100)">
    <text x="300" y="-16" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">MONOCRYSTALLINE / TRIPLE-JUNCTION ARRAY</text>
    <rect x="0" y="0" width="600" height="220" fill="url(#spSolar)" stroke="#5C7BA5" stroke-width="1"/>
    <!-- grid of cells 8 x 4 -->
    <g stroke="#5C7BA5" stroke-width="0.6" fill="none">
      <line x1="75" y1="0" x2="75" y2="220"/><line x1="150" y1="0" x2="150" y2="220"/>
      <line x1="225" y1="0" x2="225" y2="220"/><line x1="300" y1="0" x2="300" y2="220"/>
      <line x1="375" y1="0" x2="375" y2="220"/><line x1="450" y1="0" x2="450" y2="220"/>
      <line x1="525" y1="0" x2="525" y2="220"/>
      <line x1="0" y1="55" x2="600" y2="55"/><line x1="0" y1="110" x2="600" y2="110"/>
      <line x1="0" y1="165" x2="600" y2="165"/>
    </g>
    <!-- highlight -->
    <rect x="0" y="0" width="600" height="20" fill="#FFF" opacity="0.07"/>
    <!-- busbar -->
    <line x1="0" y1="110" x2="600" y2="110" stroke="#C0C7D4" stroke-width="2" opacity="0.6"/>
    <!-- current flow dots -->
    <g fill="#9EE6FF">
      <circle cx="80" cy="110" r="3"/><circle cx="180" cy="110" r="3"/>
      <circle cx="280" cy="110" r="3"/><circle cx="380" cy="110" r="3"/>
      <circle cx="480" cy="110" r="3"/>
    </g>
  </g>
  <!-- Spec footer -->
  <text x="490" y="400" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" fill="#E5E9F0">Sized per mission profile &#183; redundant string routing &#183; coupon-tested in orbit-equivalent UV</text>
</svg>'''

ILL_RF_CABLES = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <!-- Flexible coax -->
  <g transform="translate(180,210)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">FLEXIBLE COAX &#183; CROSS SECTION</text>
    <circle r="100" fill="#17304F" stroke="#5C7BA5" stroke-width="0.8"/>
    <circle r="86" fill="#0A1222"/>
    <circle r="72" fill="#17304F" stroke="#2AB0E6" stroke-width="0.6" opacity="0.6"/>
    <circle r="56" fill="#0A1222"/>
    <circle r="40" fill="#3A2614" stroke="#C98F2F" stroke-width="1"/>
    <circle r="24" fill="#0A1222"/>
    <circle r="8" fill="#C98F2F"/>
    <!-- labels -->
    <text x="112" y="-78" font-size="10" fill="#95B0D0" font-family="Inter, sans-serif">Jacket</text>
    <line x1="88" y1="-55" x2="105" y2="-70" stroke="#95B0D0" stroke-width="0.6"/>
    <text x="112" y="-38" font-size="10" fill="#95B0D0" font-family="Inter, sans-serif">Braided shield</text>
    <line x1="68" y1="-30" x2="105" y2="-40" stroke="#95B0D0" stroke-width="0.6"/>
    <text x="112" y="2" font-size="10" fill="#95B0D0" font-family="Inter, sans-serif">Dielectric (PTFE)</text>
    <line x1="48" y1="0" x2="105" y2="0" stroke="#95B0D0" stroke-width="0.6"/>
    <text x="112" y="42" font-size="10" fill="#95B0D0" font-family="Inter, sans-serif">Silver center</text>
    <line x1="18" y1="18" x2="105" y2="38" stroke="#95B0D0" stroke-width="0.6"/>
  </g>
  <!-- Rigid waveguide -->
  <g transform="translate(560,210)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">RECTANGULAR WAVEGUIDE &#183; WR-28</text>
    <!-- isometric view -->
    <polygon points="-80,-90 80,-90 120,-60 120,50 80,80 -80,80 -120,50 -120,-60" fill="#17304F" stroke="#C0C7D4" stroke-width="1"/>
    <polygon points="-80,-90 80,-90 120,-60 -40,-60" fill="#0A1222" stroke="#C0C7D4" stroke-width="0.6"/>
    <polygon points="80,-90 120,-60 120,50 80,80" fill="#0E2240" stroke="#C0C7D4" stroke-width="0.6"/>
    <!-- bolt flanges -->
    <g fill="#8B96A8">
      <circle cx="-66" cy="-76" r="3"/><circle cx="-66" cy="66" r="3"/>
      <circle cx="66" cy="-76" r="3"/><circle cx="66" cy="66" r="3"/>
      <circle cx="0" cy="-76" r="3"/><circle cx="0" cy="66" r="3"/>
    </g>
    <!-- E-field arrows inside -->
    <g stroke="#2AB0E6" stroke-width="1.2" opacity="0.7" fill="none">
      <path d="M -40 -40 L -40 20" marker-end="url(#arrow)"/>
      <path d="M 0 -40 L 0 20" marker-end="url(#arrow)"/>
      <path d="M 40 -40 L 40 20" marker-end="url(#arrow)"/>
    </g>
  </g>
  <!-- Hybrid micro-coax bundle -->
  <g transform="translate(850,210)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">HYBRID BUNDLE</text>
    <circle r="78" fill="#17304F" stroke="#5C7BA5" stroke-width="0.8"/>
    <g>
      <circle cx="-30" cy="-30" r="14" fill="#3A2614" stroke="#C98F2F" stroke-width="0.8"/>
      <circle cx="-30" cy="-30" r="4" fill="#C98F2F"/>
      <circle cx="30" cy="-30" r="14" fill="#3A2614" stroke="#C98F2F" stroke-width="0.8"/>
      <circle cx="30" cy="-30" r="4" fill="#C98F2F"/>
      <circle cx="-30" cy="30" r="14" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.8"/>
      <circle cx="-30" cy="30" r="5" fill="#2AB0E6"/>
      <circle cx="30" cy="30" r="14" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.8"/>
      <circle cx="30" cy="30" r="5" fill="#2AB0E6"/>
    </g>
  </g>
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#2AB0E6"/>
    </marker>
  </defs>
</svg>'''

ILL_PCBA = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <!-- Isometric PCB stack -->
  <g transform="translate(260,230)">
    <text x="0" y="-180" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">MULTI-LAYER HDI STACK &#183; 24 LAYERS</text>
    <!-- 6 stacked layers isometric -->
    <g>
      <polygon points="-180,100 100,100 180,70 -100,70" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="0.8"/>
      <polygon points="-180,80 100,80 180,50 -100,50" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="0.8"/>
      <polygon points="-180,60 100,60 180,30 -100,30" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="0.8"/>
      <polygon points="-180,40 100,40 180,10 -100,10" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="0.8"/>
      <polygon points="-180,20 100,20 180,-10 -100,-10" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="0.8"/>
      <polygon points="-180,0 100,0 180,-30 -100,-30" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="0.8"/>
    </g>
    <!-- Traces on top -->
    <g stroke="#C98F2F" stroke-width="0.6" fill="none">
      <path d="M -150 -40 L -50 -40 L -50 -20 L 50 -20"/>
      <path d="M -120 -48 L -20 -48 L -20 -28 L 80 -28"/>
      <path d="M 10 -40 L 90 -40"/>
    </g>
    <!-- Microvia dots -->
    <g fill="#C98F2F">
      <circle cx="-50" cy="-40" r="2"/><circle cx="50" cy="-20" r="2"/>
      <circle cx="-20" cy="-48" r="2"/><circle cx="80" cy="-28" r="2"/>
    </g>
    <!-- Chip on top -->
    <rect x="-40" y="-78" width="60" height="30" fill="#0A1222" stroke="#C0C7D4" stroke-width="0.6"/>
    <g fill="#2AB0E6">
      <rect x="-36" y="-76" width="4" height="4"/><rect x="-28" y="-76" width="4" height="4"/>
      <rect x="-20" y="-76" width="4" height="4"/><rect x="-12" y="-76" width="4" height="4"/>
      <rect x="-4" y="-76" width="4" height="4"/><rect x="4" y="-76" width="4" height="4"/>
      <rect x="12" y="-76" width="4" height="4"/>
    </g>
  </g>
  <!-- Quantum chip zoom (right) -->
  <g transform="translate(760,210)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">QUANTUM-ERA PAYLOAD BOARD</text>
    <rect x="-100" y="-100" width="200" height="200" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="1"/>
    <!-- Qubit control lines (resonators) -->
    <g stroke="#2AB0E6" stroke-width="0.8" fill="none" opacity="0.7">
      <path d="M -90 -80 Q -60 -80 -60 -50 Q -60 -20 -30 -20"/>
      <path d="M -90 -50 Q -40 -50 -40 0"/>
      <path d="M -90 -20 Q -30 -20 -30 20"/>
      <path d="M -90 10 Q -50 10 -50 50"/>
    </g>
    <!-- Qubits -->
    <g fill="#9EE6FF">
      <circle cx="-30" cy="-20" r="5"/><circle cx="20" cy="-20" r="5"/>
      <circle cx="-40" cy="0" r="5"/><circle cx="10" cy="0" r="5"/>
      <circle cx="-30" cy="20" r="5"/><circle cx="20" cy="20" r="5"/>
      <circle cx="-50" cy="50" r="5"/><circle cx="0" cy="50" r="5"/>
    </g>
    <!-- Ground pour -->
    <g stroke="#2AB0E6" stroke-width="0.4" opacity="0.3" fill="none">
      <rect x="-90" y="-90" width="180" height="180"/>
      <line x1="-90" y1="-70" x2="90" y2="-70"/>
      <line x1="-90" y1="-50" x2="90" y2="-50"/>
      <line x1="-90" y1="70" x2="90" y2="70"/>
    </g>
  </g>
</svg>'''

ILL_COOLING = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <text x="490" y="40" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#95B0D0" letter-spacing="2">TWO-PHASE COOLING LOOP</text>
  <!-- Cold plate -->
  <g transform="translate(220,230)">
    <rect x="-80" y="-30" width="160" height="60" fill="#17304F" stroke="#2AB0E6" stroke-width="1" rx="4"/>
    <!-- fins -->
    <g stroke="#2AB0E6" stroke-width="0.5" opacity="0.6">
      <line x1="-70" y1="-25" x2="-70" y2="25"/><line x1="-60" y1="-25" x2="-60" y2="25"/>
      <line x1="-50" y1="-25" x2="-50" y2="25"/><line x1="-40" y1="-25" x2="-40" y2="25"/>
      <line x1="-30" y1="-25" x2="-30" y2="25"/><line x1="-20" y1="-25" x2="-20" y2="25"/>
      <line x1="-10" y1="-25" x2="-10" y2="25"/><line x1="0" y1="-25" x2="0" y2="25"/>
      <line x1="10" y1="-25" x2="10" y2="25"/><line x1="20" y1="-25" x2="20" y2="25"/>
      <line x1="30" y1="-25" x2="30" y2="25"/><line x1="40" y1="-25" x2="40" y2="25"/>
      <line x1="50" y1="-25" x2="50" y2="25"/><line x1="60" y1="-25" x2="60" y2="25"/>
      <line x1="70" y1="-25" x2="70" y2="25"/>
    </g>
    <!-- GPU/heat source on top -->
    <rect x="-40" y="-55" width="80" height="20" fill="#A14545" stroke="#F0A0A0" stroke-width="0.6"/>
    <text x="0" y="-62" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Payload (hot)</text>
    <text x="0" y="48" text-anchor="middle" font-size="10" fill="#9EE6FF" font-family="Inter, sans-serif">Cold plate</text>
  </g>
  <!-- Pump -->
  <g transform="translate(500,230)">
    <circle r="40" fill="#0A1222" stroke="#2AB0E6" stroke-width="1"/>
    <path d="M -22 0 A 22 22 0 0 1 22 0 A 22 22 0 0 1 -22 0" fill="none" stroke="#2AB0E6" stroke-width="1.5"/>
    <circle r="6" fill="#2AB0E6"/>
    <text x="0" y="60" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Pump</text>
  </g>
  <!-- Radiator -->
  <g transform="translate(780,230)">
    <rect x="-70" y="-50" width="140" height="100" fill="#17304F" stroke="#9EE6FF" stroke-width="1" rx="2"/>
    <g stroke="#9EE6FF" stroke-width="0.5" opacity="0.5">
      <line x1="-65" y1="-40" x2="65" y2="-40"/><line x1="-65" y1="-25" x2="65" y2="-25"/>
      <line x1="-65" y1="-10" x2="65" y2="-10"/><line x1="-65" y1="5" x2="65" y2="5"/>
      <line x1="-65" y1="20" x2="65" y2="20"/><line x1="-65" y1="35" x2="65" y2="35"/>
    </g>
    <text x="0" y="68" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Radiator (heat → space)</text>
  </g>
  <!-- Loop pipes -->
  <g stroke="#2AB0E6" stroke-width="2.4" fill="none" opacity="0.85">
    <!-- Hot side (cold plate → pump) top -->
    <path d="M 300 215 L 460 215"/>
    <!-- Hot side continues to radiator -->
    <path d="M 540 215 L 710 215"/>
    <!-- Return (cold) -->
    <path d="M 710 250 L 540 250 L 300 250" stroke="#9EE6FF"/>
  </g>
  <!-- Flow arrows -->
  <g fill="#9EE6FF">
    <polygon points="380,215 376,210 376,220"/>
    <polygon points="620,215 616,210 616,220"/>
    <polygon points="420,250 424,245 424,255"/>
    <polygon points="620,250 624,245 624,255"/>
  </g>
  <text x="490" y="340" text-anchor="middle" font-family="Inter, sans-serif" font-size="12" fill="#E5E9F0">Single-phase water glycol &#183; two-phase pumped &#183; capillary loop heat pipes</text>
</svg>'''

ILL_BACKUP = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <text x="490" y="40" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#95B0D0" letter-spacing="2">BATTERY PACK + BMS</text>
  <!-- Battery cells -->
  <g transform="translate(260,220)">
    <!-- 4 x 3 cells grid -->
    <g>
      <g transform="translate(-120,-90)">
        <g fill="#17304F" stroke="#2AB0E6" stroke-width="0.8">
          <rect x="0" y="0" width="30" height="60" rx="3"/><rect x="40" y="0" width="30" height="60" rx="3"/>
          <rect x="80" y="0" width="30" height="60" rx="3"/><rect x="120" y="0" width="30" height="60" rx="3"/>
          <rect x="160" y="0" width="30" height="60" rx="3"/><rect x="200" y="0" width="30" height="60" rx="3"/>
        </g>
        <g fill="#C98F2F">
          <rect x="12" y="-4" width="6" height="4"/><rect x="52" y="-4" width="6" height="4"/>
          <rect x="92" y="-4" width="6" height="4"/><rect x="132" y="-4" width="6" height="4"/>
          <rect x="172" y="-4" width="6" height="4"/><rect x="212" y="-4" width="6" height="4"/>
        </g>
      </g>
      <g transform="translate(-120,-10)">
        <g fill="#17304F" stroke="#2AB0E6" stroke-width="0.8">
          <rect x="0" y="0" width="30" height="60" rx="3"/><rect x="40" y="0" width="30" height="60" rx="3"/>
          <rect x="80" y="0" width="30" height="60" rx="3"/><rect x="120" y="0" width="30" height="60" rx="3"/>
          <rect x="160" y="0" width="30" height="60" rx="3"/><rect x="200" y="0" width="30" height="60" rx="3"/>
        </g>
        <g fill="#C98F2F">
          <rect x="12" y="-4" width="6" height="4"/><rect x="52" y="-4" width="6" height="4"/>
          <rect x="92" y="-4" width="6" height="4"/><rect x="132" y="-4" width="6" height="4"/>
          <rect x="172" y="-4" width="6" height="4"/><rect x="212" y="-4" width="6" height="4"/>
        </g>
      </g>
    </g>
    <text x="0" y="90" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">12s2p Li-ion / LFP cell stack</text>
  </g>
  <!-- BMS board -->
  <g transform="translate(680,220)">
    <rect x="-100" y="-80" width="200" height="160" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="1" rx="3"/>
    <!-- IC -->
    <rect x="-40" y="-30" width="80" height="40" fill="#0A1222" stroke="#C0C7D4" stroke-width="0.6"/>
    <text x="0" y="-5" text-anchor="middle" font-size="9" fill="#9EE6FF" font-family="JetBrains Mono, monospace">BMS IC</text>
    <text x="0" y="10" text-anchor="middle" font-size="7" fill="#95B0D0" font-family="JetBrains Mono, monospace">CELL MONITOR</text>
    <!-- Connectors -->
    <g fill="#C0C7D4">
      <rect x="-90" y="-50" width="30" height="8"/><rect x="60" y="-50" width="30" height="8"/>
      <rect x="-90" y="42" width="30" height="8"/><rect x="60" y="42" width="30" height="8"/>
    </g>
    <!-- Traces -->
    <g stroke="#C98F2F" stroke-width="0.5" fill="none" opacity="0.8">
      <path d="M -60 -46 L -40 -20"/><path d="M -60 -34 L -40 -10"/>
      <path d="M 60 -46 L 40 -20"/><path d="M 60 -34 L 40 -10"/>
      <path d="M -60 46 L -40 10"/><path d="M 60 46 L 40 10"/>
    </g>
    <text x="0" y="110" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Battery management system</text>
  </g>
  <!-- Connection between pack and BMS -->
  <g stroke="#2AB0E6" stroke-width="1.5" opacity="0.6" fill="none">
    <path d="M 410 220 L 580 220"/>
  </g>
  <polygon points="520,220 514,215 514,225" fill="#2AB0E6"/>
</svg>'''

ILL_PHASED = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <text x="490" y="40" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#95B0D0" letter-spacing="2">PHASED-ARRAY BEAM STEERING</text>
  <!-- Array -->
  <g transform="translate(490,320)">
    <rect x="-220" y="-20" width="440" height="40" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.8"/>
    <g fill="#2AB0E6">
      <circle cx="-200" cy="0" r="4"/><circle cx="-170" cy="0" r="4"/>
      <circle cx="-140" cy="0" r="4"/><circle cx="-110" cy="0" r="4"/>
      <circle cx="-80" cy="0" r="4"/><circle cx="-50" cy="0" r="4"/>
      <circle cx="-20" cy="0" r="4"/><circle cx="10" cy="0" r="4"/>
      <circle cx="40" cy="0" r="4"/><circle cx="70" cy="0" r="4"/>
      <circle cx="100" cy="0" r="4"/><circle cx="130" cy="0" r="4"/>
      <circle cx="160" cy="0" r="4"/><circle cx="190" cy="0" r="4"/>
    </g>
    <text x="0" y="40" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">14-element active phased array</text>
  </g>
  <!-- Beam 1 (steered left) -->
  <g opacity="0.5">
    <path d="M 250 300 L 80 100 L 360 100 Z" fill="#2AB0E6" opacity="0.15"/>
    <line x1="250" y1="300" x2="220" y2="100" stroke="#2AB0E6" stroke-width="1"/>
    <line x1="250" y1="300" x2="180" y2="100" stroke="#2AB0E6" stroke-width="0.6" stroke-dasharray="4 3"/>
    <line x1="250" y1="300" x2="260" y2="100" stroke="#2AB0E6" stroke-width="0.6" stroke-dasharray="4 3"/>
  </g>
  <!-- Beam 2 (center) -->
  <g>
    <path d="M 490 300 L 390 90 L 590 90 Z" fill="#9EE6FF" opacity="0.2"/>
    <line x1="490" y1="300" x2="490" y2="90" stroke="#9EE6FF" stroke-width="1.5"/>
    <line x1="490" y1="300" x2="430" y2="90" stroke="#9EE6FF" stroke-width="0.6" stroke-dasharray="4 3"/>
    <line x1="490" y1="300" x2="550" y2="90" stroke="#9EE6FF" stroke-width="0.6" stroke-dasharray="4 3"/>
  </g>
  <!-- Beam 3 (steered right) -->
  <g opacity="0.5">
    <path d="M 730 300 L 620 100 L 900 100 Z" fill="#2AB0E6" opacity="0.15"/>
    <line x1="730" y1="300" x2="760" y2="100" stroke="#2AB0E6" stroke-width="1"/>
    <line x1="730" y1="300" x2="700" y2="100" stroke="#2AB0E6" stroke-width="0.6" stroke-dasharray="4 3"/>
    <line x1="730" y1="300" x2="820" y2="100" stroke="#2AB0E6" stroke-width="0.6" stroke-dasharray="4 3"/>
  </g>
  <!-- Target markers -->
  <g fill="#FFE499">
    <circle cx="220" cy="100" r="5"/><circle cx="490" cy="90" r="6"/><circle cx="760" cy="100" r="5"/>
  </g>
  <text x="220" y="80" text-anchor="middle" font-size="10" fill="#FFE499" font-family="Inter, sans-serif">Target A</text>
  <text x="490" y="70" text-anchor="middle" font-size="10" fill="#FFE499" font-family="Inter, sans-serif">Target B</text>
  <text x="760" y="80" text-anchor="middle" font-size="10" fill="#FFE499" font-family="Inter, sans-serif">Target C</text>
</svg>'''

ILL_MOTORS = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <text x="490" y="40" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#95B0D0" letter-spacing="2">BLDC MOTOR &#183; CROSS SECTION</text>
  <!-- Motor cross section (left) -->
  <g transform="translate(260,230)">
    <circle r="130" fill="#17304F" stroke="#C0C7D4" stroke-width="1"/>
    <circle r="110" fill="#0A1222"/>
    <!-- Stator poles (6 coils) -->
    <g>
      <g transform="rotate(0)">
        <rect x="-18" y="-105" width="36" height="34" fill="#C98F2F" stroke="#0A1222" stroke-width="0.8"/>
        <text x="0" y="-85" text-anchor="middle" font-size="7" fill="#0A1222" font-family="monospace">A+</text>
      </g>
      <g transform="rotate(60)">
        <rect x="-18" y="-105" width="36" height="34" fill="#9B7338" stroke="#0A1222" stroke-width="0.8"/>
        <text x="0" y="-85" text-anchor="middle" font-size="7" fill="#0A1222" font-family="monospace">B-</text>
      </g>
      <g transform="rotate(120)">
        <rect x="-18" y="-105" width="36" height="34" fill="#C98F2F" stroke="#0A1222" stroke-width="0.8"/>
        <text x="0" y="-85" text-anchor="middle" font-size="7" fill="#0A1222" font-family="monospace">C+</text>
      </g>
      <g transform="rotate(180)">
        <rect x="-18" y="-105" width="36" height="34" fill="#9B7338" stroke="#0A1222" stroke-width="0.8"/>
        <text x="0" y="-85" text-anchor="middle" font-size="7" fill="#0A1222" font-family="monospace">A-</text>
      </g>
      <g transform="rotate(240)">
        <rect x="-18" y="-105" width="36" height="34" fill="#C98F2F" stroke="#0A1222" stroke-width="0.8"/>
        <text x="0" y="-85" text-anchor="middle" font-size="7" fill="#0A1222" font-family="monospace">B+</text>
      </g>
      <g transform="rotate(300)">
        <rect x="-18" y="-105" width="36" height="34" fill="#9B7338" stroke="#0A1222" stroke-width="0.8"/>
        <text x="0" y="-85" text-anchor="middle" font-size="7" fill="#0A1222" font-family="monospace">C-</text>
      </g>
    </g>
    <!-- Rotor -->
    <circle r="56" fill="#1B3458" stroke="#2AB0E6" stroke-width="1"/>
    <!-- Magnets -->
    <g fill="#2AB0E6">
      <path d="M -30 -45 L 30 -45 L 20 -28 L -20 -28 Z"/>
      <path d="M -30 45 L 30 45 L 20 28 L -20 28 Z"/>
    </g>
    <g fill="#FF8080">
      <path d="M -45 -30 L -45 30 L -28 20 L -28 -20 Z"/>
      <path d="M 45 -30 L 45 30 L 28 20 L 28 -20 Z"/>
    </g>
    <circle r="12" fill="#0A1222"/>
    <circle r="4" fill="#C0C7D4"/>
    <text x="0" y="160" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">3-phase outer-rotor BLDC</text>
  </g>
  <!-- Electromagnet (right) -->
  <g transform="translate(720,230)">
    <text x="0" y="-150" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">SOLENOID / ELECTROMAGNET</text>
    <!-- Core -->
    <rect x="-10" y="-70" width="20" height="140" fill="#C0C7D4" stroke="#8B96A8" stroke-width="0.8"/>
    <!-- Coil windings -->
    <g stroke="#C98F2F" stroke-width="3" fill="none">
      <ellipse cx="0" cy="-60" rx="42" ry="10"/>
      <ellipse cx="0" cy="-40" rx="42" ry="10"/>
      <ellipse cx="0" cy="-20" rx="42" ry="10"/>
      <ellipse cx="0" cy="0" rx="42" ry="10"/>
      <ellipse cx="0" cy="20" rx="42" ry="10"/>
      <ellipse cx="0" cy="40" rx="42" ry="10"/>
      <ellipse cx="0" cy="60" rx="42" ry="10"/>
    </g>
    <!-- Magnetic field lines -->
    <g stroke="#2AB0E6" stroke-width="0.6" opacity="0.5" fill="none">
      <path d="M 0 -90 Q 70 -60 70 0 Q 70 60 0 90"/>
      <path d="M 0 -90 Q -70 -60 -70 0 Q -70 60 0 90"/>
      <path d="M 0 -90 Q 100 -40 100 0 Q 100 40 0 90"/>
      <path d="M 0 -90 Q -100 -40 -100 0 Q -100 40 0 90"/>
    </g>
    <text x="0" y="110" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Custom solenoids &#183; latching valves</text>
  </g>
</svg>'''

ILL_SOFC = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <text x="490" y="40" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#95B0D0" letter-spacing="2">SOLID-OXIDE FUEL CELL &#183; GAS TO ELECTRICITY</text>
  <!-- Gas inlet -->
  <g transform="translate(140,230)">
    <text x="0" y="-70" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Natural gas /</text>
    <text x="0" y="-55" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">biogas inlet</text>
    <circle r="40" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="1"/>
    <text x="0" y="5" text-anchor="middle" font-size="11" fill="#9EE6FF" font-family="JetBrains Mono, monospace">CH4</text>
    <g fill="#9EE6FF">
      <circle cx="-14" cy="-10" r="1.5"/><circle cx="14" cy="-10" r="1.5"/>
      <circle cx="0" cy="20" r="1.5"/>
    </g>
  </g>
  <!-- Reformer -->
  <g transform="translate(300,230)">
    <rect x="-50" y="-60" width="100" height="120" fill="#17304F" stroke="#2AB0E6" stroke-width="1"/>
    <text x="0" y="-70" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Reformer</text>
    <g stroke="#2AB0E6" stroke-width="0.4" opacity="0.5" fill="none">
      <line x1="-40" y1="-40" x2="40" y2="-40"/><line x1="-40" y1="-20" x2="40" y2="-20"/>
      <line x1="-40" y1="0" x2="40" y2="0"/><line x1="-40" y1="20" x2="40" y2="20"/>
      <line x1="-40" y1="40" x2="40" y2="40"/>
    </g>
    <text x="0" y="5" text-anchor="middle" font-size="9" fill="#9EE6FF" font-family="JetBrains Mono, monospace">H2 + CO</text>
  </g>
  <!-- SOFC stack -->
  <g transform="translate(500,230)">
    <text x="0" y="-100" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">SOFC stack (700-850&deg;C)</text>
    <!-- Multi-cell stack -->
    <g>
      <rect x="-70" y="-80" width="140" height="18" fill="#C98F2F" stroke="#0A1222" stroke-width="0.6"/>
      <rect x="-70" y="-60" width="140" height="18" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.6"/>
      <rect x="-70" y="-40" width="140" height="18" fill="#C98F2F" stroke="#0A1222" stroke-width="0.6"/>
      <rect x="-70" y="-20" width="140" height="18" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.6"/>
      <rect x="-70" y="0" width="140" height="18" fill="#C98F2F" stroke="#0A1222" stroke-width="0.6"/>
      <rect x="-70" y="20" width="140" height="18" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.6"/>
      <rect x="-70" y="40" width="140" height="18" fill="#C98F2F" stroke="#0A1222" stroke-width="0.6"/>
      <rect x="-70" y="60" width="140" height="18" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.6"/>
    </g>
    <!-- Electron flow arrows -->
    <g stroke="#9EE6FF" stroke-width="1" fill="none">
      <path d="M 80 -30 L 110 -30" marker-end="url(#arr2)"/>
      <path d="M 80 10 L 110 10" marker-end="url(#arr2)"/>
      <path d="M 80 50 L 110 50" marker-end="url(#arr2)"/>
    </g>
    <text x="95" y="90" text-anchor="middle" font-size="10" fill="#9EE6FF" font-family="Inter, sans-serif">e&minus;</text>
  </g>
  <!-- Power output -->
  <g transform="translate(760,230)">
    <text x="0" y="-70" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">DC power</text>
    <text x="0" y="-55" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">+ heat (CHP)</text>
    <polygon points="-40,-30 40,-30 40,30 -40,30" fill="#17304F" stroke="#FFE499" stroke-width="1.2"/>
    <text x="0" y="-5" text-anchor="middle" font-size="18" fill="#FFE499" font-family="JetBrains Mono, monospace" font-weight="700">~60%</text>
    <text x="0" y="15" text-anchor="middle" font-size="8" fill="#FFE499" font-family="Inter, sans-serif" letter-spacing="1">ELECTRICAL</text>
  </g>
  <!-- Gas flow lines -->
  <g stroke="#2AB0E6" stroke-width="1.5" fill="none">
    <path d="M 180 230 L 250 230"/><polygon points="240,230 234,225 234,235" fill="#2AB0E6"/>
    <path d="M 350 230 L 430 230"/><polygon points="420,230 414,225 414,235" fill="#2AB0E6"/>
    <path d="M 570 230 L 720 230"/><polygon points="710,230 704,225 704,235" fill="#2AB0E6"/>
  </g>
  <defs>
    <marker id="arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#9EE6FF"/>
    </marker>
  </defs>
</svg>'''


ILL_QUANTUM_RF = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <text x="490" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#95B0D0" letter-spacing="2">DILUTION REFRIGERATOR &#183; NON-MAGNETIC RF CHAIN</text>
  <!-- Four temperature plates, top to bottom -->
  <g font-family="JetBrains Mono, monospace" font-size="10" fill="#9EE6FF">
    <!-- 300 K -->
    <line x1="140" y1="80" x2="840" y2="80" stroke="#5C7BA5" stroke-width="1"/>
    <text x="862" y="84">300 K</text>
    <text x="118" y="84" text-anchor="end" fill="#95B0D0">ROOM</text>
    <!-- 50 K -->
    <line x1="200" y1="150" x2="780" y2="150" stroke="#5C7BA5" stroke-width="1"/>
    <text x="802" y="154">50 K</text>
    <!-- 4 K -->
    <line x1="240" y1="220" x2="740" y2="220" stroke="#5C7BA5" stroke-width="1"/>
    <text x="762" y="224">4 K</text>
    <!-- Still (~0.8 K) -->
    <line x1="280" y1="285" x2="700" y2="285" stroke="#5C7BA5" stroke-width="1"/>
    <text x="722" y="289">0.8 K</text>
    <!-- Mixing chamber (10 mK) -->
    <line x1="320" y1="350" x2="660" y2="350" stroke="#9EE6FF" stroke-width="1.4"/>
    <text x="682" y="354" fill="#FFE499">10 mK</text>
    <text x="298" y="354" text-anchor="end" fill="#FFE499">QUBIT</text>
  </g>

  <!-- Vacuum can outline -->
  <path d="M 140 80 L 200 150 L 240 220 L 280 285 L 320 350 L 660 350 L 700 285 L 740 220 L 780 150 L 840 80"
        fill="none" stroke="#2AB0E6" stroke-width="0.6" stroke-dasharray="3 3" opacity="0.6"/>

  <!-- Input RF chain (left) -->
  <g>
    <!-- Connector at 300K -->
    <g transform="translate(300,80)">
      <circle r="8" fill="#17304F" stroke="#C98F2F" stroke-width="1.2"/>
      <circle r="3" fill="#C98F2F"/>
      <text x="-14" y="-12" text-anchor="end" font-family="Inter, sans-serif" font-size="9" fill="#95B0D0">SMA (non-mag)</text>
    </g>
    <!-- Semi-rigid coax going down, with attenuators -->
    <line x1="300" y1="88" x2="300" y2="146" stroke="#C0C7D4" stroke-width="2"/>
    <rect x="291" y="130" width="18" height="12" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.8"/>
    <text x="315" y="140" font-family="Inter, sans-serif" font-size="9" fill="#9EE6FF">-20 dB</text>

    <line x1="300" y1="154" x2="300" y2="216" stroke="#C0C7D4" stroke-width="2"/>
    <rect x="291" y="200" width="18" height="12" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.8"/>
    <text x="315" y="210" font-family="Inter, sans-serif" font-size="9" fill="#9EE6FF">-10 dB</text>

    <line x1="300" y1="224" x2="300" y2="281" stroke="#C0C7D4" stroke-width="2"/>
    <rect x="291" y="265" width="18" height="12" fill="#1B3458" stroke="#2AB0E6" stroke-width="0.8"/>
    <text x="315" y="275" font-family="Inter, sans-serif" font-size="9" fill="#9EE6FF">-6 dB</text>

    <line x1="300" y1="289" x2="300" y2="346" stroke="#C0C7D4" stroke-width="2"/>
    <text x="300" y="368" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" fill="#E5E9F0">Control lines</text>
  </g>

  <!-- Readout chain (right) with circulator and LNA -->
  <g>
    <g transform="translate(680,80)">
      <circle r="8" fill="#17304F" stroke="#C98F2F" stroke-width="1.2"/>
      <circle r="3" fill="#C98F2F"/>
      <text x="14" y="-12" font-family="Inter, sans-serif" font-size="9" fill="#95B0D0">SMA (non-mag)</text>
    </g>
    <line x1="680" y1="88" x2="680" y2="216" stroke="#C0C7D4" stroke-width="2"/>
    <!-- HEMT LNA at 4K -->
    <polygon points="668,208 692,208 680,224" fill="#1F4F2E" stroke="#9EE6FF" stroke-width="1"/>
    <text x="700" y="222" font-family="Inter, sans-serif" font-size="9" fill="#9EE6FF">HEMT LNA</text>

    <line x1="680" y1="224" x2="680" y2="281" stroke="#C0C7D4" stroke-width="2"/>
    <!-- Circulator at Still -->
    <circle cx="680" cy="286" r="10" fill="#17304F" stroke="#9EE6FF" stroke-width="1"/>
    <path d="M 674 282 A 7 7 0 1 1 686 284" fill="none" stroke="#9EE6FF" stroke-width="1" marker-end="url(#rfarr)"/>
    <text x="700" y="290" font-family="Inter, sans-serif" font-size="9" fill="#9EE6FF">Circulator</text>

    <line x1="680" y1="296" x2="680" y2="346" stroke="#C0C7D4" stroke-width="2"/>
    <text x="680" y="368" text-anchor="middle" font-family="Inter, sans-serif" font-size="10" fill="#E5E9F0">Readout</text>
  </g>

  <!-- Qubit chip at mixing chamber -->
  <g transform="translate(490,350)">
    <rect x="-70" y="-14" width="140" height="22" fill="#0A1222" stroke="#C98F2F" stroke-width="1"/>
    <g fill="#9EE6FF">
      <circle cx="-50" cy="-3" r="2"/><circle cx="-30" cy="-3" r="2"/>
      <circle cx="-10" cy="-3" r="2"/><circle cx="10" cy="-3" r="2"/>
      <circle cx="30" cy="-3" r="2"/><circle cx="50" cy="-3" r="2"/>
    </g>
    <text x="0" y="22" text-anchor="middle" font-family="Inter, sans-serif" font-size="9" fill="#FFE499">Qubit chip</text>
  </g>

  <!-- Side legend: non-mag note -->
  <g transform="translate(60,220)">
    <rect x="-40" y="-55" width="80" height="110" fill="#0A1222" stroke="#5C7BA5" stroke-width="0.6" opacity="0.6"/>
    <text x="0" y="-40" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#9EE6FF" letter-spacing="1">&#956;r = 1.001</text>
    <text x="0" y="-26" text-anchor="middle" font-family="Inter, sans-serif" font-size="8" fill="#95B0D0">non-magnetic</text>
    <text x="0" y="-12" text-anchor="middle" font-family="Inter, sans-serif" font-size="8" fill="#95B0D0">brass bodies,</text>
    <text x="0" y="0" text-anchor="middle" font-family="Inter, sans-serif" font-size="8" fill="#95B0D0">BeCu contacts,</text>
    <text x="0" y="12" text-anchor="middle" font-family="Inter, sans-serif" font-size="8" fill="#95B0D0">PTFE dielectric</text>
    <line x1="-30" y1="22" x2="30" y2="22" stroke="#5C7BA5" stroke-width="0.4"/>
    <text x="0" y="34" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#FFE499">4 &rarr; 0.01 K</text>
    <text x="0" y="46" text-anchor="middle" font-family="Inter, sans-serif" font-size="8" fill="#95B0D0">cryogenic rated</text>
  </g>

  <defs>
    <marker id="rfarr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#9EE6FF"/>
    </marker>
  </defs>
</svg>'''


ILL_ISERVO = '''<svg viewBox="0 0 980 420" xmlns="http://www.w3.org/2000/svg">
  <text x="490" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="#95B0D0" letter-spacing="2">INTEGRATED SERVO &#183; MOTOR + DRIVE + ENCODER + FIELDBUS</text>

  <!-- Motor housing silhouette (exploded view of integrated servo) -->
  <g transform="translate(260,220)">
    <!-- Motor body -->
    <rect x="-100" y="-55" width="180" height="110" fill="#17304F" stroke="#5C7BA5" stroke-width="1.2" rx="4"/>
    <text x="-10" y="-65" text-anchor="middle" font-size="10" fill="#E5E9F0" font-family="Inter, sans-serif">Servo motor (BLDC, FOC)</text>
    <!-- Flange -->
    <rect x="-110" y="-62" width="12" height="124" fill="#0A1222" stroke="#C0C7D4" stroke-width="0.8"/>
    <g fill="#C0C7D4">
      <circle cx="-104" cy="-50" r="2"/><circle cx="-104" cy="50" r="2"/>
      <circle cx="-104" cy="0" r="2"/>
    </g>
    <!-- Shaft -->
    <rect x="-128" y="-7" width="20" height="14" fill="#C0C7D4" stroke="#5C7BA5" stroke-width="0.6"/>
    <!-- Internal winding hint -->
    <g stroke="#2AB0E6" stroke-width="0.6" opacity="0.5" fill="none">
      <circle cx="-20" cy="0" r="30"/>
      <circle cx="-20" cy="0" r="20"/>
      <circle cx="-20" cy="0" r="10"/>
    </g>
    <text x="-20" y="4" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#9EE6FF">3-phase</text>

    <!-- Encoder section -->
    <rect x="80" y="-45" width="35" height="90" fill="#1F4F2E" stroke="#2AB0E6" stroke-width="0.8" rx="2"/>
    <text x="97" y="-55" text-anchor="middle" font-size="9" fill="#E5E9F0" font-family="Inter, sans-serif">Encoder</text>
    <text x="97" y="-5" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="9" fill="#9EE6FF">17-bit</text>
    <text x="97" y="10" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8" fill="#9EE6FF">multi-turn</text>

    <!-- Drive electronics (behind encoder / on top) -->
    <rect x="115" y="-45" width="55" height="90" fill="#3A2614" stroke="#C98F2F" stroke-width="0.8" rx="2"/>
    <text x="142" y="-55" text-anchor="middle" font-size="9" fill="#E5E9F0" font-family="Inter, sans-serif">Drive</text>
    <!-- MOSFET bank hint -->
    <g fill="#C98F2F">
      <rect x="123" y="-38" width="8" height="14"/>
      <rect x="135" y="-38" width="8" height="14"/>
      <rect x="147" y="-38" width="8" height="14"/>
      <rect x="123" y="-20" width="8" height="14"/>
      <rect x="135" y="-20" width="8" height="14"/>
      <rect x="147" y="-20" width="8" height="14"/>
    </g>
    <text x="142" y="25" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8" fill="#FFE499">FOC</text>
    <text x="142" y="38" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8" fill="#FFE499">SVPWM</text>
  </g>

  <!-- Fieldbus connectors on the right -->
  <g transform="translate(560,220)">
    <text x="0" y="-100" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#95B0D0" letter-spacing="1.5">FIELDBUS INTERFACE</text>

    <!-- Three M12 connector icons -->
    <g>
      <circle cx="0" cy="-60" r="18" fill="#17304F" stroke="#C0C7D4" stroke-width="1"/>
      <g fill="#FFE499">
        <circle cx="-5" cy="-63" r="2"/><circle cx="5" cy="-63" r="2"/>
        <circle cx="-5" cy="-57" r="2"/><circle cx="5" cy="-57" r="2"/>
      </g>
      <text x="30" y="-57" font-family="Inter, sans-serif" font-size="10" fill="#9EE6FF">EtherCAT (CoE, CiA 402)</text>

      <circle cx="0" cy="-10" r="18" fill="#17304F" stroke="#C0C7D4" stroke-width="1"/>
      <g fill="#FFE499">
        <circle cx="-5" cy="-13" r="2"/><circle cx="5" cy="-13" r="2"/>
        <circle cx="0" cy="-7" r="2"/>
      </g>
      <text x="30" y="-7" font-family="Inter, sans-serif" font-size="10" fill="#9EE6FF">CANopen @ 1 Mbps</text>

      <circle cx="0" cy="40" r="18" fill="#17304F" stroke="#C0C7D4" stroke-width="1"/>
      <g fill="#FFE499">
        <circle cx="-4" cy="40" r="2"/><circle cx="4" cy="40" r="2"/>
      </g>
      <text x="30" y="43" font-family="Inter, sans-serif" font-size="10" fill="#9EE6FF">Modbus RTU / RS-485</text>

      <!-- Pulse + direction -->
      <rect x="-18" y="72" width="36" height="20" fill="#17304F" stroke="#C0C7D4" stroke-width="1" rx="2"/>
      <text x="0" y="85" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="8" fill="#9EE6FF">P+D</text>
      <text x="30" y="85" font-family="Inter, sans-serif" font-size="10" fill="#9EE6FF">Pulse+Dir, 5V / 24V diff, &le;1 MHz</text>
    </g>
  </g>

  <!-- Flow arrows: fieldbus → drive → motor -->
  <g stroke="#2AB0E6" stroke-width="1.4" fill="none">
    <path d="M 540 160 L 440 200" marker-end="url(#ias)"/>
    <path d="M 540 220 L 440 220" marker-end="url(#ias)"/>
    <path d="M 540 280 L 440 240" marker-end="url(#ias)"/>
  </g>

  <!-- Bottom legend: all-in-one -->
  <g transform="translate(220,380)">
    <rect x="0" y="-16" width="300" height="24" fill="#0A1222" stroke="#2AB0E6" stroke-width="0.6" rx="2"/>
    <text x="150" y="1" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="#9EE6FF" letter-spacing="1">ONE HOUSING &#183; ZERO DRIVE CABINET</text>
  </g>

  <defs>
    <marker id="ias" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#2AB0E6"/>
    </marker>
  </defs>
</svg>'''


# ---------- the 10 capabilities (ordered: traversal order around the satellite) ----------

CAPS = [
    {
        "slug": "cap-optical-cables",
        "title": "Optical communication cables &amp; 800G interconnects",
        "subtitle": "1550 nm space-grade OISL harnesses and 800G OSFP active cables for AI data centers.",
        "meta_description": "Space and ground optical/high-speed interconnects from IDANICS: 1550 nm OISL harnesses, 800G OSFP ACC and AOC cables, MT/MPO connectors, CPO modules. 26AWG finned-top OSFP, up to 4 m copper active, and fiber for longer runs.",
        "illustration": ILL_OPTICAL,
        "overview": [
            "Optical crosslinks have taken over the space between satellites, and 800G pluggables have taken over the aisle between AI racks. A new LEO constellation that would have been limited to tens of gigabits per second over RF ten years ago can now move 800 Gbps per link at 1550 nm &mdash; the same wavelength data centers push through fiber today, and the same data rate that an NVIDIA AI cluster expects between its leaf and spine switches.",
            "IDANICS designs, builds and qualifies the full stack: the single-mode fiber bundle, the MT/MPO or custom connectors, the 800G OSFP ACC and AOC assemblies (26 AWG, finned-top / flat-top, 2&ndash;7 m typical), the strain relief, and the boards that house the CPO / pluggable modules at each end. From drawing to flight-qualified cable assembly &mdash; or, for the data-center side, from a rack-length active copper cable to a full inter-building fiber plant."
        ],
        "what_we_build": [
            "<strong>800G OSFP Active Copper Cables (ACC)</strong> &mdash; 26 AWG, finned-top and flat-top, 2&ndash;7 m reach, point-to-point AI rack interconnect",
            "<strong>800G OSFP Active Optical Cables (AOC)</strong> for longer runs where copper reach runs out",
            "<strong>800G OSFP DR / DR8 / 2xFR4 transceivers</strong> on MPO-16 fiber for switch-to-switch",
            "Single-mode fiber harnesses, 4 &ndash; 48 channels, with full bend-radius control",
            "MT, MPO, SC/APC and bespoke flight connectors with controlled loss budgets",
            "In-line splice enclosures and vibration-tolerant strain relief",
            "CPO / 800G transceiver carrier boards built with our partner factory",
            "Ground optical harness for inter-rack and inter-building data-center links"
        ],
        "why": [
            "Optical is the only way to push beyond 100 Gbps without blowing the power budget on an RF front end.",
            "Modern constellations (Starlink, Kuiper, government mesh programs) depend on OISL crosslinks for in-orbit routing &mdash; no ground station in between.",
            "For AI clusters, 800G OSFP is the switch-port standard the industry settled on; the ACC and AOC assemblies in our scope are the cables that physically connect every GPU server to the leaf switch.",
            "The 1550 nm band benefits from decades of telecom optics, so the component cost keeps falling while the data rate keeps climbing."
        ],
        "specs": [
            ("Wavelength (optical)", "1550 nm (C-band) &middot; 1310 nm (DR / FR)"),
            ("Form factor", "OSFP, QSFP-DD, MT / MPO"),
            ("Channels", "up to 48 SMF"),
            ("Rate per link", "100 G &middot; 400 G &middot; 800 G"),
            ("800G OSFP ACC", "26 AWG, 2&ndash;7 m, finned top / flat top"),
            ("Connector", "MT / MPO / OSFP / custom"),
            ("Qualification", "space + ground"),
            ("Standards", "IPC/WHMA-A-620, Telcordia GR-20, OSFP MSA"),
        ],
        "markets": ["LEO constellations", "Government SatCom", "AI data centers", "5G backhaul"],
        "photos": ["optical-03.jpg", "optical-04.jpg", "optical-01.jpg", "optical-02.jpg"],
    },
    {
        "slug": "cap-mmwave-antennas",
        "title": "Ka / Ku &amp; mmWave antennas, filters and BUC enclosures",
        "subtitle": "In-house RF antenna, filter and front-end design from 2 GHz through 110 GHz.",
        "meta_description": "Antennas, cavity filters and BUC/LNB enclosures by IDANICS: horn, patch array and offset reflector designs for Ka, Ku and mmWave satcom, radar and backhaul; precision-milled housings and cavity filters. In-house RF design, simulation and tuning.",
        "illustration": ILL_MMWAVE,
        "overview": [
            "Our antenna team covers the whole stack from concept to flight: substrate choice, radiating element design, EM simulation (HFSS / CST), near-field measurement and chamber-level characterization. We run internal R&amp;D on antenna arrays for SatCom ground segment, counter-UAS radar, and mobile backhaul.",
            "On the ground side we design patch arrays, horn feeds and Ka/Ku Block-Up-Converter (BUC) / LNB enclosures for SatCom VSATs and gateway earth stations. On the orbital side we deliver reflector and phased-array assemblies qualified to vibration, radiation and thermal cycling. All of it is paired with the matching mechanical work — CNC-milled cavity filters, diecast housings and IP-rated outdoor enclosures with integrated heat sinks."
        ],
        "what_we_build": [
            "Ka-band and Ku-band horn antennas with precision-milled flare profiles",
            "Patch array panels, 4&times;4 to 16&times;16 elements, mmWave through W-band",
            "Offset parabolic reflectors and feed assemblies for Ku and Ka SatCom",
            "Cavity filters, diplexers and combline filters &mdash; CNC-milled aluminium, in-house tuning",
            "Ka / Ku BUC and LNB outdoor housings with integrated heat sinks and IP-rated gaskets",
            "Counter-UAS radar front-ends (in R&amp;D collaboration with TMYTEK)",
            "mmWave mobile backhaul and 5G small-cell antennas"
        ],
        "why": [
            "Antenna performance is set at design, not integration. The customers who get this right have an RF team from day one — and most don't.",
            "A good antenna without the matching filter and housing is a prototype, not a product. We ship the full mechanical stack &mdash; cavity filter, BUC housing, feed, radome &mdash; as one qualified assembly.",
            "ITPC lets a program consume our RF team instead of hiring one. The deliverable is a measured, simulated-matching antenna with a dataset the systems integrator can hand to their regulator."
        ],
        "specs": [
            ("Frequency", "2 – 110 GHz"),
            ("Polarization", "LP / RHCP / LHCP / dual"),
            ("Gain", "15 – 45 dBi"),
            ("Topologies", "horn, patch, reflector, PAA"),
            ("Filters", "cavity, combline, diplexer"),
            ("Enclosures", "CNC Al, IP67 / IP68"),
            ("Simulation", "HFSS / CST"),
            ("Measurement", "near-field + chamber"),
        ],
        "markets": ["SatCom ground", "LEO payloads", "Counter-UAS", "5G / mobile backhaul"],
        "photos": ["mmwave-04.jpg", "mmwave-01.jpg", "mmwave-05.jpg", "mmwave-02.jpg",
                   "mmwave-06.jpg", "mmwave-07.jpg", "mmwave-08.jpg", "mmwave-03.jpg"],
    },
    {
        "slug": "cap-solar-panels",
        "title": "Custom solar panels",
        "subtitle": "Sized, laid out and qualified for each mission profile.",
        "meta_description": "Custom solar panel assemblies for small satellites, UAVs and remote installations. Mono-crystalline and triple-junction cells, redundant string routing, ITPC-qualified.",
        "illustration": ILL_SOLAR,
        "overview": [
            "A solar panel is not a commodity when you are flying it. Cell choice (silicon vs. GaAs vs. triple-junction InGaP/GaAs/Ge), cover-glass selection, UV resistance, and the layout of the series/parallel strings all have to match the mission's power profile and radiation environment.",
            "IDANICS sizes the panel to the duty cycle, lays out the cell matrix with redundant string routing so a single failure never dark-starves the bus, and qualifies the finished panel against a representative orbit — thermal cycling, UV, humidity, and vibration."
        ],
        "what_we_build": [
            "Rigid substrate panels (CFRP or honeycomb) with bonded triple-junction cells",
            "Flexible roll-out array segments for small-sat deployable wings",
            "Terrestrial industrial / hotel rooftop PV with automatic grid-backup transfer (see our Dominican Republic project)",
            "Dedicated redundant blocking-diode and bypass-diode harness",
            "Full characterization dataset: IV curves, string isolation, UV-aged coupon tests"
        ],
        "why": [
            "On a satellite, every watt saved on the solar side is a watt that can go to the payload. Over-sizing kills mass; under-sizing kills the mission.",
            "On the ground, the same engineering rigor lets us deliver turnkey industrial PV with automatic grid/backup transfer — the kind of installation a hotel or factory can actually trust during a blackout.",
            "Cell choice is a trade-off: Si is cheap but needs 2&times; the area; triple-junction is 2&times; as efficient but demands a different cover-glass and glue system."
        ],
        "specs": [
            ("Cell types", "Si mono / GaAs / triple-junction"),
            ("Efficiency", "22 – 32% (cell-level)"),
            ("Panel size", "custom to mission"),
            ("String topology", "redundant + bypass"),
            ("Qualification", "thermal cycle, UV, vibe"),
            ("Terrestrial", "with grid/backup ATS"),
        ],
        "markets": ["LEO satellites", "UAV / HAPS", "Remote ground stations", "Industrial rooftop PV"],
        "photos": ["solar-01.jpg", "solar-02.jpg", "solar-03.jpg"],
    },
    {
        "slug": "cap-rf-cables",
        "title": "Flexible &amp; rigid RF cables",
        "subtitle": "Coax, waveguide, hybrid bundles — from DC to W-band.",
        "meta_description": "RF cable assemblies by IDANICS: flexible coax, rigid waveguide (WR series), hybrid power+signal bundles. MIL-DTL-38999 connectors, IPC/WHMA-A-620 Rev D.",
        "illustration": ILL_RF_CABLES,
        "overview": [
            "RF cables are the circulatory system of any radio-based platform. A badly routed waveguide drops gain; a coax with marginal shielding leaks signal into adjacent channels; a hybrid bundle without proper strain relief fails exactly when vibration is highest.",
            "IDANICS manufactures the full set: flexible silver-plated coax, semi-rigid conformable coax, rectangular waveguide (WR-28 through WR-10), and hybrid cables that carry RF, DC power and digital on the same jacket. Everything is built to IPC/WHMA-A-620 Rev D with MIL-DTL-38999 connectors and full first-article documentation."
        ],
        "what_we_build": [
            "Flexible coax harnesses, DC – 40 GHz, silver-plated center, PTFE dielectric",
            "Semi-rigid / conformable assemblies for internal RF routing",
            "WR-28 / WR-22 / WR-15 / WR-10 waveguide runs and twists with precision-milled flanges",
            "Hybrid bundles: RF + power + Ethernet + optical in a single IP-rated jacket",
            "MIL-DTL-38999 and custom connectors with phase-matched pair sets"
        ],
        "why": [
            "Phase stability over temperature is what separates a cable that passes acceptance from one that passes qualification. We measure every assembly.",
            "Hybrid bundles save mass and installation hours on a satellite or a vehicle — one connector instead of four.",
            "Waveguide is still unbeatable at mmWave: it has no dielectric losses and handles the power levels coax simply cannot."
        ],
        "specs": [
            ("Frequency", "DC – 110 GHz"),
            ("Topologies", "coax, semi-rigid, waveguide, hybrid"),
            ("Connectors", "MIL-38999, SMA, 2.92, 1.85 mm"),
            ("Workmanship", "IPC/WHMA-A-620 Rev D"),
            ("Phase match", "&plusmn; 1&deg; / assembly"),
            ("First article", "full doc package"),
        ],
        "markets": ["Defense radar", "SatCom", "Rail (EN 45545-2)", "5G / backhaul"],
        "photos": ["rfcables-01.jpg", "rfcables-02.jpg", "rfcables-03.jpg", "rfcables-04.jpg"],
    },
    {
        "slug": "cap-quantum-pcba",
        "title": "Quantum PCBA capabilities",
        "subtitle": "High-density boards for quantum payloads and quantum-era data pipes.",
        "meta_description": "Printed circuit board assembly (PCBA) by IDANICS for quantum computing and quantum-era payloads: 24-layer HDI, microvia stackups, 50-ohm controlled impedance, cryogenic-compatible solders.",
        "illustration": ILL_PCBA,
        "overview": [
            "A quantum computer is, physically, a stack of PCBAs. The qubits themselves live on a chip, but every control line, every readout resonator, every bias and clock has to reach them through a board. That board carries extreme constraints: controlled impedance well under 1% tolerance, microwave routing clean enough for single-photon work, and often cryogenic-compatible solders because the lower stages hit millikelvin territory.",
            "IDANICS delivers quantum-era payload boards through our qualified PCB manufacturing partner &mdash; the high-density interconnect (HDI) stacks that sit above the dilution refrigerator, between it and the room-temperature electronics, and inside quantum-link transceivers in orbit."
        ],
        "what_we_build": [
            "24-layer HDI PCBAs with microvia / blind-via stackups",
            "Controlled 50 &#8486; impedance routing, &plusmn; 5% guaranteed, &plusmn; 2% typical",
            "Low-outgassing, radiation-tolerant substrates for space payloads",
            "Cryogenic-compatible soldering for stages below 4 K",
            "RF-tight ground pours, controlled coupling, and simulated crosstalk budgets",
            "Full X-ray inspection, impedance coupon measurement, and first-article dataset"
        ],
        "why": [
            "Quantum is no longer a research curiosity — Israel, Taiwan and the United States all have quantum roadmaps backed by real funding. The physical hardware those roadmaps need has to come from somewhere.",
            "A board designed for quantum work tends to also be a great board for mmWave radar and high-end AI accelerators. The same tolerances apply.",
            "Our PCB manufacturing partner's shift toward quantum-era PCBA is why we chose to work with them &mdash; their line is one of the few in Asia already set up for this kind of density."
        ],
        "specs": [
            ("Layer count", "up to 24"),
            ("Via technology", "microvia, buried, blind"),
            ("Impedance control", "&plusmn; 5% (typ &plusmn; 2%)"),
            ("Substrates", "Rogers, Megtron, PTFE"),
            ("Minimum feature", "50 &micro;m line / space"),
            ("Qualification", "X-ray + impedance coupon"),
        ],
        "markets": ["Quantum computing", "AI accelerators", "Space payloads", "Defense radar"],
        "photos": ["pcba-01.jpg", "pcba-02.jpg"],
    },
    {
        "slug": "cap-quantum-rf",
        "title": "Quantum &amp; cryogenic RF components",
        "subtitle": "RF/microwave connectors, cables and components &mdash; including cryogenic and non-magnetic variants for quantum computing and MRI.",
        "meta_description": "RF/Microwave Connectors and RF Components by IDANICS, including Cryogenic and Non-Magnetic RF Connectors for Quantum Computing and MRI equipment. SMA, MMCX, MCX, SMB, SMP, SMPM, SMPS, VITA67, BMA, BMMA, K-Connector. Measured on a FERROMASTER permeability meter to ASTM A342 / EN 60404-15.",
        "illustration": ILL_QUANTUM_RF,
        "overview": [
            "RF/Microwave Connectors and RF Components, including Cryogenic &amp; Non-Magnetic RF Connectors for Quantum Computing and MRI equipment. A quantum processor, an MRI gradient coil and an airborne SatCom head have more in common than they look: all three rely on RF interconnect that must behave perfectly in the presence of large magnetic fields, extreme temperature gradients, and tight phase and loss budgets.",
            "IDANICS supplies the full family through a qualified manufacturing partner: standard RF/microwave connectors for defense and SatCom use, and the demanding cryogenic and non-magnetic variants for quantum computing and medical imaging. Every non-magnetic unit is measured on a FERROMASTER permeability meter and verified against ASTM A342 and EN 60404-15, with acceptance criteria set per customer application."
        ],
        "what_we_build": [
            "Non-magnetic RF connectors: SMA, MMCX, MCX, SMB, SMP, SMPM, SMPS, VITA67, BMA, BMMA, K-Connector",
            "Snap-on, push-on and threaded couplings; straight and right-angle, cabled and uncabled receptacles",
            "Cryogenic cable assemblies for dilution-refrigerator stages from 300 K down to 10 mK",
            "Semi-rigid, semi-flex and flexible coax harnesses with phase-matched pair sets",
            "Custom non-magnetic contact and connector sets built to the system integrator's spec",
            "Standard RF/microwave connectors and adapters for defense, SatCom and 5G applications"
        ],
        "why": [
            "In quantum computing, every stray magnetic field is a decoherence source. A standard RF connector has nickel-plated contacts and ferromagnetic bodies &mdash; our non-magnetic range is built on non-magnetic brass bodies with beryllium-copper contacts (ASTM B196), PTFE dielectric (ASTM D1710), and silicone-rubber gaskets.",
            "In MRI, the same rule applies for the opposite reason: a ferromagnetic connector moves under the scanner's gradient field. Our non-magnetic range passes the same &#956;r &le; 1.01 bar that quantum integrators demand.",
            "In cryogenic use, differential thermal contraction kills ordinary assemblies. Our cryo cable assemblies are built with contraction-matched materials and verified from 4 K down to 10 mK."
        ],
        "specs": [
            ("Impedance", "50 &#8486;"),
            ("Frequency", "DC &ndash; 18 GHz (SMA), to 40 GHz (K)"),
            ("Permeability", "&#956;r &le; 1.01, FERROMASTER measured"),
            ("Test standards", "ASTM A342, EN 60404-15"),
            ("Materials", "non-mag brass, BeCu (ASTM B196), PTFE"),
            ("Temperature", "300 K down to 10 mK"),
        ],
        "markets": ["Quantum computing", "MRI / medical imaging", "Military communications", "Aerospace / satellites"],
        "photos": ["quantum-rf-01.jpg", "quantum-rf-02.jpg", "quantum-rf-03.jpg"],
    },
    {
        "slug": "cap-cooling-thermal",
        "title": "Cooling &amp; thermal systems &mdash; CDU, cold plate, two-phase",
        "subtitle": "Coolant Distribution Units, cold plates, liquid and two-phase loops for AI racks, satellites and power electronics.",
        "meta_description": "Thermal management by IDANICS: Coolant Distribution Units (CDU) for AI racks, in-row and rear-door liquid cooling, single-phase and two-phase pumped loops, cold plates, capillary loop heat pipes. For AI data centers, LEO satellites and power electronics.",
        "illustration": ILL_COOLING,
        "overview": [
            "Thermal is where every modern electronics program lives or dies. An NVIDIA H200 at the GPU dissipates 700 W; a Blackwell B200 dissipates over 1 kW; a GB200 NVL72 rack dissipates 120 kW continuous and the next generation will push past 200 kW. Air cooling has run out of runway &mdash; the fan power alone would collapse any reasonable PUE. From GB200 onward, liquid is not an option, it is the baseline.",
            "The heart of a liquid-cooled AI hall is the <strong>CDU &mdash; Coolant Distribution Unit</strong>. It is the heat exchanger and pumping skid that isolates the facility water loop (FWS) from the technology cooling loop (TCS) that reaches the GPU cold plates. One CDU feeds tens of racks; a hyperscale hall uses hundreds. IDANICS delivers the full stack &mdash; CDUs, manifolds, cold plates, QD hoses and leak detection &mdash; with our qualified manufacturing partners in Taiwan and Europe."
        ],
        "what_we_build": [
            "<strong>L2L CDU (Liquid-to-Liquid)</strong> &mdash; 1400 kW and 2500 kW class, brazed-plate HX between facility water (FWS) and technology cooling system (TCS), N+1 magnetic-coupled pumps, reservoir, degasser, filtration, PLC + HMI, Class II leak detection",
            "<strong>L2A CDU (Liquid-to-Air)</strong> &mdash; 1400 kW class for sites without a chilled-water loop; closed TCS loop rejecting heat to in-row / rooftop dry coolers or air handlers, same pump redundancy and controls as the L2L",
            "<strong>In-Rack CDU</strong> &mdash; CDU integrated into an ORv3 19\" or 21\" rack together with power shelf, bus bar and in-rack manifold; whole rack qualified to over 1,400 kg load",
            "<strong>Sidecar Cooling (80 kW / rack)</strong> &mdash; 600 &times; 2300 &times; 1070 mm sidecar unit with 2 OU ORv3 power shelf (2 &times; 1 OU 15 kW DC48V, N+1 redundancy), BBS optional; 80 kW @ 10,000 CFM, 90 LPM, ATD 9 &deg;C; coolant DI water or PG25",
            "<strong>Rear-door heat exchangers (RDHx)</strong> &mdash; passive and active doors up to 100 kW/rack, usable as a bridge during air-to-liquid transition, PUE 1.3&ndash;1.4 for CDU+RDHx",
            "<strong>Cold plates + in-rack manifold</strong> &mdash; CDU + cold plate + manifold combination delivers PUE 1.2&ndash;1.3; cold plates tuned per die shape (H200, B200, GB200, Hopper variants)",
            "<strong>Immersion Cooling</strong> &mdash; single-phase and two-phase tanks for PUE &lt; 1.1&ndash;1.05",
            "<strong>Containerized Data Center</strong> &mdash; split Power POD + IT POD configuration for Edge DC sites, each POD pre-integrated with cooling, power distribution and IT",
            "<strong>Dripless QD hoses, manifolds and UQD couplers</strong> (CPC, Staubli-class, UQD04) for hot-swap service without draining the loop",
            "<strong>Facility-side piping, valves and dosing skids</strong> &mdash; closed secondary loop with corrosion inhibitor, biocide dosing, pH and conductivity monitoring",
            "Single-phase water-glycol loops with redundant pumps and leak detection",
            "Two-phase pumped loops for high-flux GPU and transmitter cooling",
            "Capillary loop heat pipes (LHPs) for spacecraft thermal control",
            "Radiator panels with high-emissivity surface treatment for orbit"
        ],
        "why": [
            "A 120 kW GB200 rack &mdash; let alone a 200 kW next-gen rack &mdash; cannot be cooled with air. The arithmetic simply does not close: the fan power alone would blow the PUE past 1.6 before the GPU ever worked.",
            "The CDU is the component that decides whether an AI hall scales. Oversized and the PUE suffers; undersized and the GPUs throttle under load. IDANICS sizes each CDU to the actual workload profile &mdash; training-heavy, inference-heavy, mixed &mdash; not to a generic kW/rack rule of thumb.",
            "On a satellite, every watt of payload heat has to leave through the radiator. If the loop isn't optimal, the payload throttles.",
            "Our manufacturing partnership gives IDANICS access to serial production of data-center-scale liquid-cooling hardware with proper warranty support in Israel and Europe &mdash; the full industrial chain, under one umbrella."
        ],
        "specs": [
            ("L2L CDU capacity", "1400 kW &middot; 2500 kW"),
            ("L2A CDU capacity", "1400 kW"),
            ("Sidecar capacity", "80 kW / rack (10,000 CFM, 90 LPM)"),
            ("Sidecar ATD", "9 &deg;C @ full load"),
            ("Approach dT (CDU)", "&le; 3 &deg;C at full load"),
            ("Secondary loop temp (TCS)", "W32 / W40 / W45 (ASHRAE)"),
            ("Pump redundancy", "N+1 magnetic-coupled"),
            ("Working fluid", "DI water, water-glycol, PG25, dielectric for 2-phase"),
            ("Max heat flux (cold plate)", "&gt; 300 W/cm&sup2;"),
            ("PUE: CDU + RDHx", "1.3 &ndash; 1.4"),
            ("PUE: CDU + Cold Plate + Manifold", "1.2 &ndash; 1.3"),
            ("PUE: Immersion", "&lt; 1.1 &ndash; 1.05"),
            ("Rack format", "ORv3 19\" and 21\", &gt; 1,400 kg load"),
            ("Monitoring", "leak (Class II), flow, delta-T, pH, conductivity"),
            ("Telemetry", "Modbus TCP, BACnet/IP, SNMP, REST"),
            ("Scale", "80 kW rack &rarr; 10 MW hall"),
        ],
        "markets": ["AI data centers (NVIDIA GB200, Blackwell, Hopper)", "LEO satellites", "Power electronics", "HPC / research clusters", "Containerized / Edge DC"],
        "photos": ["cooling-01.jpg", "cooling-02.jpg", "cooling-03.jpg", "cooling-04.jpg", "cooling-05.jpg", "cooling-06.jpg", "cooling-07.jpg"],
    },
    {
        "slug": "cap-backup-power",
        "title": "Backup power &amp; batteries",
        "subtitle": "Pack integration, BMS, and automatic grid-backup transfer.",
        "meta_description": "Backup power systems by IDANICS: Li-ion / LFP pack integration, battery management systems (BMS), automatic transfer switching, UPS for AI data centers and remote installations.",
        "illustration": ILL_BACKUP,
        "overview": [
            "Backup power is unglamorous until the grid drops. Then it is the only thing that matters. IDANICS designs, builds and installs the full backup chain: the battery pack, the BMS that keeps it alive through 3000+ cycles, the automatic transfer switch that decides when to cut over, and the monitoring that tells the operator everything is healthy.",
            "For space we deliver Li-ion and LFP packs qualified to charge/discharge over 2000 orbital cycles. For data centers and remote industrial installations we deliver racks of battery-backed UPS with automatic grid transfer and remote monitoring. Both use the same engineering discipline."
        ],
        "what_we_build": [
            "Li-ion and LFP pack assemblies, 12s – 240s configurations",
            "Battery management systems (BMS) with per-cell monitoring and balancing",
            "Automatic grid-to-backup transfer switches (fast and standard)",
            "Rack-scale UPS integration for AI data centers",
            "Remote and hybrid solar + battery systems for off-grid sites",
            "Full electrical safety and thermal runaway protection packages"
        ],
        "why": [
            "In orbit the battery is the only thing between the payload and shutdown every time the satellite passes into eclipse. It has to last the whole mission with no maintenance.",
            "In an AI data center the battery is what gives the diesel generator time to start. If the transfer is slow or the pack is tired, the whole hall drops.",
            "On a remote installation (hotel, factory, agricultural site) the battery is what makes solar + grid a viable combination."
        ],
        "specs": [
            ("Chemistry", "Li-ion, LFP"),
            ("Pack config", "12s – 240s"),
            ("Cycle life", "> 3000 at 80% DoD"),
            ("BMS", "per-cell monitor + balance"),
            ("Transfer", "static and electro-mechanical"),
            ("Monitoring", "SNMP / Modbus / cloud"),
        ],
        "markets": ["AI data centers", "LEO satellites", "Hotel / industrial", "Off-grid solar"],
        "photos": ["battery-01.jpg", "battery-02.jpg", "battery-03.jpg", "battery-04.jpg"],
    },
    {
        "slug": "cap-phased-array",
        "title": "Phased-array antennas",
        "subtitle": "Beam-steered downlink and multi-target tracking for satcom and radar.",
        "meta_description": "Phased-array antennas by IDANICS: active beam-steered arrays for LEO downlink, SatCom gateway and counter-UAS radar. From antenna element design through full array integration.",
        "illustration": ILL_PHASED,
        "overview": [
            "A phased array is an antenna that points without moving. By adjusting the phase and amplitude of each element, the array forms a beam in any direction — and can split into several beams at once. For a LEO satellite tracking multiple ground users, or a counter-UAS radar watching a stadium, this is the only antenna architecture that scales.",
            "IDANICS designs active phased arrays from the element outward: the radiating patch, the T/R module behind it, the beamforming network, the digital front end, and the calibration loop. Through our R&amp;D collaboration with TMYTEK we have access to a Ka-band / W-band mmWave front-end library that would otherwise take years to develop."
        ],
        "what_we_build": [
            "Active phased arrays for LEO Ku / Ka downlink",
            "Hybrid analog + digital beamforming architectures",
            "Counter-UAS mmWave radar front-ends (with TMYTEK collaboration)",
            "T/R module boards with controlled thermal management",
            "Full calibration loop and self-test routines",
            "Phased-array ground terminals (flat-panel user terminals)"
        ],
        "why": [
            "Phased array is what makes modern LEO constellations economically viable — one array can track every visible satellite in the sky without a single moving part.",
            "In radar it lets a single aperture serve search and track simultaneously, which used to require two separate antennas.",
            "This is where the antenna world is going. Mechanical pointing is being phased out of new designs."
        ],
        "specs": [
            ("Frequency", "Ku / Ka / W-band"),
            ("Elements", "16 to 1024"),
            ("Beamforming", "analog, digital, hybrid"),
            ("Scan range", "&plusmn; 60&deg; from boresight"),
            ("EIRP", "up to 65 dBW (array-level)"),
            ("Beams", "simultaneous multi-beam"),
        ],
        "markets": ["LEO SatCom", "Counter-UAS radar", "Flat-panel user terminals", "Defense"],
        "photos": ["phased-array-01.jpg", "phased-array-02.jpg", "phased-array-03.jpg"],
    },
    {
        "slug": "cap-motors",
        "title": "Custom motors, drivers &amp; electromagnets",
        "subtitle": "BLDC motors, FOC drivers, gimbals, solenoids — designed as one matched set.",
        "meta_description": "Custom motor and driver design by IDANICS: BLDC motors, gimbal motors (GL40-class), matched FOC driver boards, solenoids, latching valves. Electromagnetic design, power electronics and qualified serial production.",
        "illustration": ILL_MOTORS,
        "overview": [
            "A motor from a catalog costs less. A motor designed to spec costs more but weighs less, draws less, lasts longer, and fits where the catalog motor does not. For gimbals, actuators, pumps and reaction wheels on a satellite or a UAV, this difference is what decides whether the system closes its budget.",
            "IDANICS runs an internal motor <em>and driver</em> design program — currently prototyping our own GL40 KV70-class gimbal motor together with the FOC driver that pairs with it. Each motor is designed to the torque-speed point the application actually needs, and each driver is tuned to the winding inductance, back-EMF and bus voltage of that exact motor. The two arrive as one matched set."
        ],
        "what_we_build": [
            "Three-phase outer-rotor BLDC motors (gimbal class)",
            "Inner-rotor BLDC motors for pumps and high-speed applications",
            "Matched BLDC driver boards &mdash; 3-phase MOSFET or GaN inverter, sensored (Hall, hall-effect, encoder) or sensor-less FOC firmware",
            "Driver interfaces to the host: CAN, RS-485, UART, SPI, EtherCAT, PWM / step-dir",
            "Custom solenoids and latching valves for fluid and power switching",
            "Reaction wheel assemblies and control-moment gyros (CMG) for small sats",
            "Flux-controlled electromagnets for test, hold and release",
            "Driver firmware: current / torque loop, velocity loop, position loop, field weakening, regen braking, trapezoidal or sinusoidal commutation"
        ],
        "why": [
            "A satellite gimbal has to point to arc-second accuracy, survive launch vibration, and still work after 10 years in orbit. Catalog motors rarely clear all three.",
            "A driver that was tuned for a different motor is always a compromise &mdash; too much ripple, too much heat, lag in the velocity loop. Designing the driver together with the motor removes every one of those compromises; the current loop sees the real plant it was tuned for.",
            "The GL40-class motor we are prototyping fits a slot that currently depends on a single imported supplier. Local manufacture removes the single point of failure &mdash; and the driver follows the same path.",
            "Solenoids and electromagnets are often the quiet single-point-of-failure in a mechanism. Designing them in-house means we can specify duty cycle, holding force and temperature derating that match the system."
        ],
        "specs": [
            ("Motor topology", "BLDC outer / inner rotor"),
            ("Torque", "0.01 – 50 N&middot;m"),
            ("Speed", "up to 30 000 rpm"),
            ("Winding", "Litz for high frequency"),
            ("Driver stage", "3-phase MOSFET or GaN inverter"),
            ("Driver control", "sensored / sensor-less FOC, torque / velocity / position loops"),
            ("Driver interface", "CAN, RS-485, UART, SPI, EtherCAT, PWM"),
            ("Qualification", "vibration, vacuum, thermal"),
        ],
        "markets": ["Gimbals &amp; actuators", "LEO reaction wheels", "Industrial pumps", "Precision valves"],
        "photos": ["motors-04.jpg", "motors-02.jpg", "motors-03.jpg", "motors-01.jpg"],
    },
    {
        "slug": "cap-integrated-servos",
        "title": "Integrated servo motors &mdash; motor, drive, encoder in one housing",
        "subtitle": "Catalog-grade integrated servos (48 VDC / 220 VAC, 50 W &ndash; 2 kW) &mdash; the adjacent axes around the gimbal you&rsquo;re already designing.",
        "meta_description": "Integrated servo motors from IDANICS/ITPC: motor + FOC drive + 17-bit multi-turn absolute encoder + fieldbus (EtherCAT CoE / CiA 402, CANopen, Modbus RTU) in a single housing. 40/60/80 mm flanges, 50 W to 2 kW, 48 VDC or 220 VAC supply. For gimbal designers who need plug-and-play axes around their precision pointing stage.",
        "illustration": ILL_ISERVO,
        "overview": [
            "When you are already designing a custom gimbal motor &mdash; the one axis in the system that has to point to arc-second accuracy &mdash; the last thing you want is to also design the drive cabinet for every other axis around it. The base rotation, the lens zoom, the trolley, the feed stage, the pan preset: these are all plug-and-play work, and the right answer is a catalog integrated servo.",
            "IDANICS supplies integrated servo motors that package the servo motor, FOC / SVPWM drive electronics, a 17-bit multi-turn absolute magnetic encoder and the fieldbus interface in a single housing. There is no drive box to mount, no encoder cable to run, no separate fuse holder &mdash; the motor plugs into the EtherCAT or CANopen bus and starts turning. For a program with ten axes, that is ten fewer things to go wrong at integration, and a cabinet that is a third of the size it would otherwise be."
        ],
        "what_we_build": [
            "Low-voltage DC servos &mdash; 48 VDC supply, 20&ndash;72 VDC input, 40 / 60 / 80 mm flange, 50 W to 1 kW",
            "High-voltage AC servos &mdash; 220 VAC supply, 176&ndash;264 VAC input, 60 / 80 mm flange, 200 W to 2 kW",
            "Fieldbus options on every size: EtherCAT (CoE, CiA 402, 100 Mbps), CANopen (up to 1 Mbps), Modbus RTU over RS-485 (115.2 kbps), Pulse + Direction up to 1 MHz",
            "Control modes: Profile Position / Velocity / Torque, Homing, Cyclic Synchronous Position / Velocity / Torque, interpolation, local pulse+direction",
            "17-bit multi-turn absolute magnetic encoder (65,536-turn counter) &mdash; power-cycle keeps absolute position, no homing on every start-up",
            "Built-in braking resistor (50 W / 20 &Omega; on the DC platform, 50 W / 100 &Omega; on the AC); optional 24 VDC holding brake on the 60 mm DC size",
            "Three opto-isolated digital inputs (1 MHz, &le;10 &mu;s response) + one configurable digital output",
            "Software position limits, electronic gear, and torque / current loop that follows the EtherCAT master at full line rate"
        ],
        "why": [
            "A gimbal is usually three to seven axes, not one. The precision pointing axis is where custom work pays back; the base, slew, coarse elevation and auxiliary axes do not. An integrated servo on those axes buys back the schedule.",
            "Removing the drive cabinet is not a cosmetic choice: it removes the motor cable, the encoder cable, the shield bond, the drive-side EMC filter and the heat that the drive used to dump into the panel. One connector on the motor instead of five in the cabinet.",
            "A catalog integrated servo also removes the firmware risk. The CSP / CSV / CST modes and the CiA 402 state machine are already compliant; the system integrator does not debug them at integration.",
            "For programs that cannot wait for a custom BLDC design cycle, this is the right answer for all adjacent axes while the custom motor is still in prototype."
        ],
        "specs": [
            ("Supply", "48 VDC or 220 VAC"),
            ("Flange", "40 / 60 / 80 mm"),
            ("Power", "50 W &ndash; 2 kW"),
            ("Rated speed", "3,000 rpm"),
            ("Rated torque", "0.16 &ndash; 6.4 N&middot;m"),
            ("Peak torque", "0.48 &ndash; 19.1 N&middot;m"),
            ("Encoder", "17-bit multi-turn absolute"),
            ("Fieldbus", "EtherCAT / CANopen / Modbus / P+D"),
            ("Control", "FOC + SVPWM, &le; 5% current accuracy"),
            ("Operating temp", "&minus;20 to +40 &deg;C"),
        ],
        "markets": ["Gimbal adjacent axes", "AGV / AMR drives", "Pick-and-place", "Packaging &amp; sorting"],
        "photos": ["iservo-01.jpg", "iservo-02.jpg"],
    },
    {
        "slug": "cap-sofc-generators",
        "title": "SOFC-based generators",
        "subtitle": "Solid-oxide fuel cells for grid-independent industrial and data-center power.",
        "meta_description": "SOFC-based generators from IDANICS: solid-oxide fuel cell systems for industrial, data-center and remote power. ~60% electrical efficiency, combined heat and power.",
        "illustration": ILL_SOFC,
        "overview": [
            "A solid-oxide fuel cell (SOFC) converts natural gas or biogas directly into electricity at the ceramic membrane, without a combustion cycle. The result is ~60% electrical efficiency &mdash; nearly double a gas turbine of the same size &mdash; plus high-grade heat that can be used for process steam or absorption cooling (CHP, combined heat and power).",
            "IDANICS delivers turnkey SOFC installations with a qualified Taiwanese manufacturing partner and an Israeli construction partner: siting, permitting, gas interface, SOFC stack, heat exchanger, and grid interconnection. For an AI data center or an industrial site that wants to be independent of the national grid, this is the cleanest way to get there without diesel."
        ],
        "what_we_build": [
            "Full-turnkey SOFC installations, 50 kW – 10 MW class",
            "Gas reformer and cleanup train (sulfur removal, pre-reforming)",
            "SOFC stack integration with inverter and grid interconnect",
            "Heat recovery for process steam, absorption cooling, or district heating",
            "Microgrid controls for grid-parallel and islanded operation",
            "Remote monitoring and preventive maintenance contracts"
        ],
        "why": [
            "AI data centers are starting to size at 200 MW and above. The local grid often cannot deliver, and diesel is a non-starter on emissions. SOFC is the only mature technology that fills the gap.",
            "At ~60% electrical efficiency, the fuel cost per kWh is roughly half of what a gas turbine would cost for the same output. The extra CapEx pays back inside 3 – 5 years.",
            "Our manufacturing partner has shipped multi-megawatt SOFC installations in Taiwan and Japan. Bringing that capability into Israel and Europe is a direct extension of the ITPC value chain."
        ],
        "specs": [
            ("Power range", "50 kW – 10 MW"),
            ("Electrical efficiency", "~60%"),
            ("Overall efficiency (CHP)", "up to 90%"),
            ("Fuel", "natural gas, biogas, H&#8322;"),
            ("Operating temp", "700 – 850 &deg;C"),
            ("Modes", "grid-parallel + islanded"),
        ],
        "markets": ["AI data centers", "Industrial", "District energy", "Remote / off-grid"],
        "photos": [],
    },
]


def render_cap_page(cap, prev_cap, next_cap, index, total):
    # content sections
    overview_html = "\n".join(f"      <p>{p}</p>" for p in cap["overview"])
    what_items = "\n".join(f"        <li>{x}</li>" for x in cap["what_we_build"])
    why_items = "\n".join(f"        <li>{x}</li>" for x in cap["why"])
    specs_html = "\n".join(
        f"          <dt>{k}</dt><dd>{v}</dd>" for k, v in cap["specs"]
    )
    markets_html = "\n".join(
        f'      <span class="market-chip">{m}</span>' for m in cap["markets"]
    )
    title_plain = cap["title"].replace("&amp;", "&")

    # Gallery section (only if the capability has photos)
    gallery_html = ""
    photos = cap.get("photos", [])
    if photos:
        figures = "\n".join(
            f'      <figure class="cap-photo"><img loading="lazy" src="assets/img/caps/{p}" alt="{title_plain} — production reference"></figure>'
            for p in photos
        )
        count_class = f"cols-{min(len(photos), 4)}"
        gallery_html = f'''
<section class="cap-gallery">
  <div class="wrap">
    <div class="cap-gallery-label">From our production</div>
    <div class="cap-gallery-grid {count_class}">
{figures}
    </div>
    <p class="cap-gallery-caption">Stylized reference photography from our shop floor and partner facilities. Product specifics and serial numbers removed.</p>
  </div>
</section>
'''

    prev_block = (
        f'''    <a href="{prev_cap["slug"]}.html">
      <span class="cap-nav-dir">&larr; Previous discipline</span>
      <span class="cap-nav-title">{prev_cap["title"]}</span>
    </a>'''
        if prev_cap else "<span></span>"
    )
    next_block = (
        f'''    <a href="{next_cap["slug"]}.html" class="cap-nav-next">
      <span class="cap-nav-dir">Next discipline &rarr;</span>
      <span class="cap-nav-title">{next_cap["title"]}</span>
    </a>'''
        if next_cap else "<span></span>"
    )

    return f'''{head(title_plain, cap["meta_description"], cap["slug"] + ".html")}{build_nav(cap["slug"])}
<section class="cap-hero">
  <div class="wrap">
    <a href="index.html#spacecraft" class="cap-back">&larr; Back to the spacecraft</a>
    <div class="cap-counter">Discipline {index:02d} of {total:02d}</div>
    <h1 class="cap-title">{cap["title"]}</h1>
    <p class="cap-lead">{cap["subtitle"]}</p>
  </div>
</section>

<section class="cap-visual">
  <div class="wrap">
    {cap["illustration"]}
  </div>
</section>

<section class="cap-content">
  <div class="cap-grid">
    <div class="cap-prose">
      <h2>Overview</h2>
{overview_html}
      <h2>What we build</h2>
      <ul>
{what_items}
      </ul>
      <h2>Why it matters</h2>
      <ul>
{why_items}
      </ul>
    </div>
    <aside class="cap-specs">
      <h3>Specifications</h3>
      <dl>
{specs_html}
      </dl>
    </aside>
  </div>
</section>

{gallery_html}
<section class="cap-markets">
  <div class="wrap">
    <h2>Markets served</h2>
    <div class="markets-row">
{markets_html}
    </div>
  </div>
</section>

<section class="cap-nav">
  <div class="cap-nav-inner">
{prev_block}
{next_block}
  </div>
</section>

{FOOTER}'''


def main():
    total = len(CAPS)
    for i, cap in enumerate(CAPS):
        prev_cap = CAPS[i - 1] if i > 0 else None
        next_cap = CAPS[i + 1] if i < total - 1 else None
        html = render_cap_page(cap, prev_cap, next_cap, i + 1, total)
        path = os.path.join(HERE, cap["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"wrote {cap['slug']}.html ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
