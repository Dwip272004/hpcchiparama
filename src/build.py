#!/usr/bin/env python3
"""Generate the HPC Chiparama site into ../site. Run: python3 src/build.py"""
from pathlib import Path
import re
import shutil
import sys

SRC = Path(__file__).resolve().parent
OUT = SRC.parent / "site"
sys.path.insert(0, str(SRC))
import hashlib
from articles import ARTICLES
from extra import EXTRA
from company import LEADERS, advisors, leadership_body
EXTRA.pop("company", None)

NAV = [("Home", "index"), ("Engineering", "engineering"), ("Talent", "talent"), ("Solutions", "solutions"),
       ("Blogs", "blogs"), ("Careers", "careers"), ("Contact", "contact")]

# calm, work-related photos (see images/CREDITS.txt)
PHOTO = {
    "engineering": "roundtable", "asic-turnkey": "die", "rtl-architecture": "silver-die", "verification": "connectors",
    "dft": "socket", "physical-design": "traces", "analog-mixed-signal": "hero-chip", "fpga-emulation": "board-glow",
    "silicon-embedded": "bench", "talent": "team", "resource-augmentation": "team", "startup-workforce": "planning",
    "solutions": "racks", "ip-eda": "designer", "cloud": "data-hall",
    "company": "roundtable", "blogs": "traces", "careers": "designer",
    "insight-first-pass-silicon": "connectors", "insight-dft-early": "socket", "insight-custom-or-fpga": "bench",
    "insight-buying-ip": "die",
}


def ver(name):
    """Changes whenever the file does, so browsers never mix old and new files."""
    return hashlib.md5((SRC / name).read_bytes()).hexdigest()[:8]


def thumb(slug):
    return f'<img class="thumb" src="images/{PHOTO[slug]}.webp" alt="" loading="lazy">' if slug in PHOTO else ""


ZOHO = "https://hpcamericasconsulting.zohorecruit.com/jobs/Careers"


def page(slug, title, desc, body, section=None):
    section = section or slug
    if slug in EXTRA:
        cut = body.find('<section class="cta">')
        body = body[:cut] + EXTRA[slug] + body[cut:] if cut >= 0 else body + EXTRA[slug]
    if slug in PHOTO:
        body = re.sub(r'<div class="hero page-hero dark"><div class="wrap" style="display:block">(.*?</p>)</div></div>',
                      lambda m: f'<div class="page-hero"><img src="images/{PHOTO[slug]}.webp" alt="" fetchpriority="high"><div class="wrap">{m[1]}</div></div>',
                                body, count=1, flags=re.S)
    links = "".join(
        f'<li><a href="{s}.html"{" aria-current=\"page\"" if s == section else ""}>{n}</a></li>' for n, s in NAV)
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="images/favicon.png" type="image/png">
<link rel="stylesheet" href="styles.css?v={ver("consulting.css")}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header>
  <div class="wrap bar">
    <a class="logo" href="index.html"><img src="images/logo-light.png" width="877" height="132" alt="HPC Chiparama Consulting, home"></a>
    <button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav id="nav" aria-label="Main"><ul>{links}</ul></nav>
    <a class="btn primary" href="contact.html">Discuss your program</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="foot">
      <div><img class="footlogo" src="images/logo-light.png" width="877" height="132" alt="HPC Chiparama Consulting"><p>Semiconductor engineering, talent and solutions.</p></div>
      <div><h4>Services</h4><ul><li><a href="engineering.html">Engineering</a></li><li><a href="talent.html">Talent</a></li><li><a href="solutions.html">Solutions</a></li></ul></div>
      <div><h4>More</h4><ul><li><a href="leadership.html">Leadership</a></li><li><a href="blogs.html">Blogs</a></li><li><a href="careers.html">Careers</a></li></ul></div>
      <div><h4>Legal</h4><ul><li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms and conditions</a></li></ul></div>
    </div>
    <p class="legal">© 2026 HPC Chiparama Consulting. Draft for review, not for publication.</p>
  </div>
</footer>
<script src="main.js?v={ver("main.js")}"></script>
</body>
</html>
"""
    (OUT / f"{slug}.html").write_text(html, encoding="utf-8")


def hero(eyebrow, h1, lead, crumb=None):
    trail = f'<p class="crumb"><a href="{crumb[1]}.html">{crumb[0]}</a> / {eyebrow}</p>' if crumb else ""
    return (f'<div class="hero page-hero dark"><div class="wrap" style="display:block">{trail}'
            f'<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></div>')


def section(inner, eyebrow=None, title=None, intro=None, dark=False):
    head = (f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else "") + (f"<h2>{title}</h2>" if title else "") + (
        f'<p class="intro">{intro}</p>' if intro else "")
    return f'<section{" class=\"dark\"" if dark else ""}><div class="wrap reveal">{head}{inner}</div></section>'


def cards(items, photos=True):
    out = []
    for title, text, href in items:
        if href:
            out.append(f'<a class="card" href="{href}.html">{thumb(href) if photos else ""}<h3>{title}</h3><p>{text}</p><span class="more">Learn more →</span></a>')
        else:
            out.append(f'<article class="card"><h3>{title}</h3><p>{text}</p></article>')
    return f'<div class="grid3">{"".join(out)}</div>'


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cta(title, text, label="Discuss your program", href="contact.html"):
    rows = ""
    if href == "contact.html":
        rows = '<div class="cta-rows">' + "".join(
            f'<a href="contact.html?topic={n}"><span><strong>{n}</strong>{d}</span><i aria-hidden="true">→</i></a>'
            for n, d in [("Engineering", "A single block or a whole program"), ("Talent", "Specialists, or a whole team"),
                         ("Solutions", "IP, tools and cloud")]) + "</div>"
    return (f'<section class="cta"><div class="wrap reveal cta-panel{"" if rows else " solo"}"><div><p class="mono-tag">Next step</p>'
            f'<h2>{title}</h2><p class="intro">{text}</p><a class="btn primary" href="{href}">{label} →</a></div>{rows}</div></section>')


# ---------------------------------------------------------------- services
ENGINEERING = [
    ("asic-turnkey", "ASIC turnkey", "From idea to silicon.",
     "A custom chip, from first idea to working silicon.",
     "One team to take a custom ASIC from concept through to product, for markets that need their own silicon.",
     ["Concept and feasibility", "Architecture and specification", "Design and verification", "Implementation and signoff", "Test and bring-up"],
     [("AI and machine learning", "Silicon for inference and surveillance workloads."), ("Image and video", "Processors for cameras, AR/VR and 4K/8K encoding."),
      ("Automotive and industrial", "Including LiDAR, ADC, DAC and analog front ends.")]),
    ("rtl-architecture", "RTL and architecture", "Micro-architecture, RTL and IP integration.",
     "Architecture and RTL that hold up downstream.",
     "Senior engineers define the micro-architecture and write RTL with verification and implementation in mind.",
     ["Micro-architecture", "RTL development", "IP integration", "CDC and lint", "Low-power design"], []),
    ("verification", "Design verification", "UVM, formal and coverage closure.",
     "Find the bugs before silicon does.",
     "Verification planning, environments and closure for blocks, subsystems and SoCs.",
     ["UVM testbenches", "Formal and assertion-based verification", "Coverage closure", "Regression management", "Verification infrastructure", "Metrics-based verification"], []),
    ("dft", "DFT and test", "Scan, ATPG, BIST and test engineering.",
     "Testability designed in from the start.",
     "Test architecture and signoff, through to debug on real parts.",
     ["Scan and ATPG", "Memory and logic BIST", "Test architecture", "DFT signoff", "Silicon debug", "Test and product engineering"], []),
    ("physical-design", "Physical design and STA", "Synthesis to signoff.",
     "From netlist to a layout ready for tapeout.",
     "Implementation and timing closure, with physical verification and signoff.",
     ["Synthesis", "Floorplanning, placement and routing", "Static timing analysis", "Timing closure", "Physical verification", "Design signoff"], []),
    ("analog-mixed-signal", "Analog and mixed-signal", "Custom IP, from concept to product.",
     "Analog and mixed-signal IP, from concept to product.",
     "Custom circuit design and process porting for the parts of your chip that meet the real world.",
     ["Analog circuit design", "Mixed-signal circuit design", "SerDes PHYs", "DDR and LPDDR PHYs", "MIPI interfaces", "PLLs and LDOs", "IP porting", "Sub-7nm to 22nm FDSOI"], []),
    ("fpga-emulation", "FPGA and emulation", "Prototype before you tape out.",
     "Run your design before the silicon exists.",
     "FPGA design, prototyping and emulation so software and validation can start early.",
     ["FPGA design", "Prototyping", "Emulation", "Pre-silicon validation"], []),
    ("silicon-embedded", "Silicon and embedded", "Bring-up, validation and firmware.",
     "From first silicon to working product.",
     "Lab bring-up and characterization, plus the low-level software that makes the chip useful.",
     ["Silicon bring-up", "Bench characterization", "Silicon validation and lab access", "Firmware and bare metal programming", "Board support packages",
      "Device drivers", "OS porting and customization", "Diagnostics"], []),
]

TALENT = [
    ("resource-augmentation", "Resource augmentation", "Hardware and software specialists for your team."),
    ("startup-workforce", "Startup Workforce", "One partner to plan, build and run a startup team."),
]

SOLUTIONS = [
    ("ip-eda", "IP / EDA procurement", "Choose, qualify and negotiate for IP and design tools."),
    ("cloud", "Cloud infrastructure", "Cloud, DevOps and architecture services."),
]


def build():
    OUT.mkdir(exist_ok=True)
    shutil.copy(SRC / "consulting.css", OUT / "styles.css")
    shutil.copy(SRC / "main.js", OUT / "main.js")
    (OUT / "art.js").unlink(missing_ok=True)
    shutil.rmtree(OUT / "images", ignore_errors=True)
    (OUT / "images").mkdir()
    shutil.copytree(SRC / "videos", OUT / "videos", dirs_exist_ok=True)
    used = sorted({f"{n}.webp" for n in PHOTO.values()} | {"meeting.webp", "bench.webp", "planning.webp", "automotive.webp", "robotics.webp", "board-glow.webp",
                                                        "silver-die.webp", "hero-chip.webp", "team.webp", "racks.webp", "data-hall.webp"})
    for name in ["logo.png", "logo-light.png", "favicon.png", "circuit-a.svg", "circuit-b.svg", "circuit-dark-a.svg", "circuit-dark-b.svg", "vik.webp", "saurabh.webp", "prashant.webp", *used]:
        shutil.copy(SRC / "images" / name, OUT / "images" / name)

    # Home
    home = (SRC / "home.html").read_text().replace("</main>", "")
    cards_html = "".join(
        f'<a class="card" href="{slug}.html">{thumb(slug)}<span class="tag">{k}</span><h3>{t}</h3><p>{x}</p></a>'
        for slug, k, t, x, _ in ARTICLES[:3])
    caps = "".join(f'<a href="{slug}.html"><h3>{n}</h3><p>{short}</p><span aria-hidden="true">→</span></a>' for slug, n, short, *_ in ENGINEERING)
    face = lambda photo, name: (f'<img src="images/{photo}.webp" alt="" loading="lazy">' if photo
                                else f'<span class="mono">{"".join(w[0] for w in name.split())}</span>')
    people = "".join(f'<a href="leadership.html">{face(ph, n)}<strong>{n}</strong><span>{t}</span></a>' for n, ph, t, firm, _ in LEADERS)
    home = home.replace("{CAPABILITIES}", caps).replace("{LEADERS}", people).replace("{ADVISORS}", advisors()).replace("{CTA}", cta("Discuss your program", "Tell us the stage you are at and what is in the way.", "Contact us")).replace("{HEADLINES}", "".join(
        f'<a href="{slug}.html"><strong>{t}</strong><span>{x}</span></a>' for slug, k, t, x, _ in ARTICLES[:3]))
    start = home.index('<section id="insights"')
    g = home.index('<div class="grid3">', start)
    end = home.index('</section>', g)
    home = home[:g] + f'<div class="grid3">{cards_html}</div>\n    </div>\n  ' + home[end:]
    page("index", "HPC Chiparama Consulting | Semiconductor design engineering",
         "Semiconductor engineering, talent and solutions from the merged HPC Americas and Chiparama teams.", home, section="")

    # Engineering
    body = hero("Engineering", "Digital and analog design, under one roof.", "Join at any stage of the lifecycle, or hand us the whole flow.")
    body += '<nav class="jump" aria-label="Engineering areas"><div class="wrap">' + "".join(
        f'<a href="#{slug}">{n}</a>' for slug, n, *_ in ENGINEERING) + "</div></nav>"
    rows = "".join(
        f'<article class="cap" id="{slug}"><div class="cap-photo">{thumb(slug)}<span aria-hidden="true">{i:02d}</span></div>'
        f'<div><p class="kicker">{n}</p><h3>{headline}</h3><p>{lead}</p>'
        f'<ul class="chips">{"".join(f"<li>{x}</li>" for x in items)}</ul>'
        f'<a class="link" href="{slug}.html">Explore {n} →</a></div></article>'
        for i, (slug, n, short, headline, lead, items, _) in enumerate(ENGINEERING, 1))
    body += section(f'<div class="caps">{rows}</div>', "Capabilities", "Eight areas of work.",
                    "Take one area, several, or the whole flow from specification to silicon.")
    body += cta("Have a design need?", "Tell us the stage you are at and what is in the way.")
    page("engineering", "Engineering | HPC Chiparama", "ASIC, RTL, verification, DFT, physical design, analog, FPGA and embedded.", body)

    for slug, name, short, headline, lead, items, extra in ENGINEERING:
        body = hero(name, headline, lead, crumb=("Engineering", "engineering"))
        body += section(checks(items), "Scope", "What we do.")
        if extra:
            body += section(cards([(t, x, None) for t, x in extra]), "Markets", "Where it fits.")
        body += section('<div class="index-list">' + "".join(f'<a href="{o}.html"><h3>{n}</h3><p>{t}</p><span aria-hidden="true">→</span></a>'
                        for o, n, t, *_ in ENGINEERING if o != slug)
                        + '<a href="engineering.html"><h3>All engineering</h3><p>See the eight areas together.</p><span aria-hidden="true">→</span></a></div>',
                        "Related", "Other engineering areas.")
        body += cta("Have a program in mind?", "A few lines about it are enough to start.")
        page(slug, f"{name} | HPC Chiparama", lead, body, section="engineering")

    # Talent
    body = hero("Talent", "The people your program needs.", "Add specialists, stand up a team, or have one built and handed over.")
    body += '<nav class="jump" aria-label="Talent services"><div class="wrap">' + "".join(
        f'<a href="#{slug}">{n}</a>' for slug, n, _ in TALENT) + '<a href="#roles">Skills you can add</a></div></nav>'
    panels = [
        ("resource-augmentation", "Resource augmentation", "meeting", "Specialists who work as part of your team.",
         "Hardware and software talent, screened on the skills your program needs.",
         ["Contract-to-hire", "Extended team", "Managed service"]),
        ("startup-workforce", "Startup Workforce", "planning", "One accountable partner for your startup team.",
         "From workforce plan to a running team, and changes as you grow.",
         ["Managed hiring", "Flexible workforce", "Managed team or pod", "Build–Operate–Transfer"]),
    ]
    rows = "".join(
        f'<article class="cap" id="{slug}"><div class="cap-photo"><img src="images/{photo}.webp" alt="" loading="lazy"><span aria-hidden="true">{i:02d}</span></div>'
        f'<div><p class="kicker">{n}</p><h3>{headline}</h3><p>{lead}</p>'
        f'<ul class="chips">{"".join(f"<li>{x}</li>" for x in items)}</ul>'
        f'<a class="link" href="{slug}.html">Explore {n} →</a></div></article>'
        for i, (slug, n, photo, headline, lead, items) in enumerate(panels, 1))
    body += section(f'<div class="caps">{rows}</div>', "Services", "Two ways we build your team.",
                    "Add a few specialists, or have a whole team planned, built and run.")
    body += cta("Need people on your program?", "Tell us the roles, the timing and the location.", "Build your team")
    page("talent", "Talent | HPC Chiparama", "Resource augmentation and Startup Workforce.", body)

    crumb = ("Talent", "talent")
    body = hero("Resource augmentation", "Specialists who work as part of your team.", "Hardware and software talent, screened on the skills your program needs.", crumb)
    body += section(checks(["SoC architects", "RTL and verification engineers", "Physical design engineers", "FPGA engineers",
                            "Embedded and firmware engineers", "Cloud engineers", "DevOps engineers", "Database architects"]), "Roles", "Hardware and software.")
    body += section(cards([("Contract-to-hire", "Work together first, then bring the person on permanently.", None),
                           ("Extended team", "Engineers who join your team for as long as you need them.", None),
                           ("Managed service", "We manage the people and the delivery of an agreed function.", None)]), "Models", "Pick what fits.")
    body += section(checks(["Identify candidates", "Vet skills", "Live interviews", "Background checks", "Secure the talent"]), "How we hire", "Five steps.")
    body += cta("Which roles are open on your team?", "Send us the job descriptions or a short outline.", "Build your team")
    page("resource-augmentation", "Resource augmentation | HPC Chiparama", "Hardware and software specialists for your team.", body, section="talent")

    body = hero("Startup Workforce", "One accountable partner for your startup team.", "From workforce plan to a running team, and changes as you grow.", crumb)
    body += section(checks(["Workforce blueprint", "Team build", "Workforce activation", "Ongoing operations", "Scale and change"]), "Scope", "What we take on.")
    body += section(cards([("Managed hiring", "We find and hire your people.", None), ("Flexible workforce", "Capacity that moves with your plan.", None),
                           ("Managed team or pod", "A team we run against your goals.", None), ("Build–Operate–Transfer", "We build it, run it, then hand it over.", None)]),
                    "Models", "Four ways to start.")
    body += section(checks(["Align", "Design", "Build", "Activate", "Operate"]), "Process", "How it runs.")
    body += cta("Planning your first team?", "Tell us where you are and what you need to ship.", "Plan my workforce")
    page("startup-workforce", "Startup Workforce | HPC Chiparama", "One partner to plan, build and run a startup team.", body, section="talent")

    # Solutions
    body = hero("Solutions", "Help with everything around the design.", "Buying IP and tools, and running the cloud they depend on.")
    body += section(cards([(n, s, slug) for slug, n, s in SOLUTIONS], photos=False))
    body += cta("Tell us what is slowing you down.", "Tools, licences or infrastructure: start with the problem.")
    page("solutions", "Solutions | HPC Chiparama", "IP and EDA procurement and cloud infrastructure services.", body)

    crumb = ("Solutions", "solutions")
    body = hero("IP / EDA procurement", "Buy the right IP and tools on better terms.", "A partner at your side through vendor choice, qualification and negotiation.", crumb)
    body += section(checks(["Vendor identification", "Vendor profiling", "IP qualification", "Price negotiation", "Licensing negotiation", "Vendor management"]), "Scope", "What we do.")
    body += cta("Facing a renewal or a new IP purchase?", "Bring us in before you negotiate.")
    page("ip-eda", "IP / EDA procurement | HPC Chiparama", "Vendor selection, IP qualification and licensing negotiation.", body, section="solutions")

    body = hero("Cloud infrastructure", "Cloud that supports the way you build.", "Engineering and architecture services for cloud platforms and applications.", crumb)
    body += section(cards([("Cloud engineering", "Design and run your cloud environment.", None), ("DevOps engineering", "Pipelines and automation for reliable releases.", None),
                           ("Solutions architecture", "Plan systems that meet your scale and cost goals.", None), ("Cloud applications", "Build and move applications to the cloud.", None)]),
                    "Scope", "Four services.")
    body += cta("Planning a move or a clean-up?", "Tell us what you run today.")
    page("cloud", "Cloud infrastructure | HPC Chiparama", "Cloud, DevOps and solutions architecture.", body, section="solutions")

    # Leadership
    body = hero("Leadership", "Built by engineers, for engineering teams.", "The people leading HPC Chiparama.")
    body += leadership_body()
    page("leadership", "Leadership | HPC Chiparama", "Leadership and advisors of HPC Chiparama.", body)

    # Insights
    body = hero("Blogs", "Engineering perspectives.", "Notes on chip design, test, IP and the choices behind them.")
    body += section('<div class="grid3">' + "".join(
        f'<a class="card" href="{slug}.html">{thumb(slug)}<span class="tag">{k}</span><h3>{t}</h3><p>{x}</p><span class="more">Read article →</span></a>'
        for slug, k, t, x, _ in ARTICLES) + "</div>")
    body += cta("Have a topic in mind?", "Tell us what you would like our engineers to write about.", "Contact us")
    page("blogs", "Blogs | HPC Chiparama", "Semiconductor engineering perspectives.", body)

    for slug, kind, title, summary, parts in ARTICLES:
        body = hero(kind, title, summary, ("Blogs", "blogs"))
        body += section('<div class="prose">' + "".join((f"<h2>{h}</h2>" if h else "") + t for h, t in parts) + "</div>")
        body += cta("Working through this now?", "We can talk it over against your program.")
        page(slug, f"{title} | HPC Chiparama", summary, body, section="blogs")

    # Careers
    jobs = [("Senior Digital IC Design Engineer", "Bangalore"), ("Physical Design Engineer", "Smriti Nagar"),
            ("Verification Engineer (UVM)", "Smriti Nagar")]
    body = hero("Careers", "Build semiconductor systems that matter.", "Join senior-led engineering teams.")
    body += section('<div class="grid3">' + "".join(
        f'<article class="card"><h3>{t}</h3><p>Full time · {loc}</p><p class="more">[ application email to confirm ]</p></article>'
        for t, loc in jobs) + "</div>", "Open roles", "Current openings.", "Listed on chiparama.com. Confirm they are still open before launch.")
    body += section(checks(["Domain screen", "Client alignment", "Interview", "Engagement"]), "Selection", "How selection works.")
    body += cta("See more openings.", "Our job board lists further roles.", "Open the job board", ZOHO)
    page("careers", "Careers | HPC Chiparama", "Semiconductor engineering jobs.", body)

    # Contact
    home_contact = (SRC / "contact-form.html").read_text()
    body = home_contact
    page("contact", "Contact | HPC Chiparama", "Contact HPC Chiparama.", body)

    # Legal: outlines only, the text needs a lawyer
    def legal(slug, title, heads):
        inner = '<div class="prose"><p class="box">Outline only. The final text must name the merged legal entity and be reviewed by a lawyer.</p>' + "".join(
            f"<h2>{h}</h2><p>To be written.</p>" for h in heads) + "</div>"
        page(slug, f"{title} | HPC Chiparama", title, hero("Legal", title, "HPC Chiparama") + section(inner), section="")

    legal("privacy", "Privacy policy", ["Information we collect", "How we use it", "Cookies and tracking", "SMS and email consent",
                                         "Your privacy rights (US and Canada)", "Retention and security", "Contact"])
    legal("terms", "Terms and conditions", ["Use of services", "Intellectual property", "Acceptable use", "Disclaimers",
                                             "Limitation of liability", "Governing law", "Contact"])

    page("404", "Page not found | HPC Chiparama", "Page not found.",
         hero("404", "That page has moved.", "Use the menu, or go back to the home page.") + cta("Back to the start.", "Our services are a click away.", "Go to home page", "index.html"), section="")

    for gone in ["company", "insights", "engagement-models"]:
        (OUT / f"{gone}.html").unlink(missing_ok=True)

    # 301 redirects from the old URLs (Netlify / Cloudflare Pages format)
    old = {"/services": "/engineering", "/startup-workforce": "/startup-workforce", "/about": "/", "/company": "/", "/insights": "/blogs", "/engagement-models": "/talent",
           "/candidates": "/careers", "/news-blogs": "/blogs", "/blog/*": "/blogs", "/contact": "/contact",
           "/privacy-policy": "/privacy", "/terms-and-conditions": "/terms", "/asic-partnership/": "/asic-turnkey",
           "/resource-augmentation/": "/resource-augmentation", "/analog-and-mixed-signal-design/": "/analog-mixed-signal",
           "/ip-eda-consulting/": "/ip-eda", "/cloud-infrastructure-services/": "/cloud", "/contact-us/": "/contact", "/careers/": "/careers"}
    # skip rules that would redirect a page to itself
    (OUT / "_redirects").write_text("".join(f"{a} {b} 301\n" for a, b in old.items() if a.rstrip("/") != b), encoding="utf-8")


if __name__ == "__main__":
    build()
    print("Built", len(list(OUT.glob("*.html"))), "pages in", OUT)
