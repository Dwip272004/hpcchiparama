"""Company and Leadership content, drawn from both companies' current sites (reworded)."""

# (name, photo or None, current title at own company, company, biography or None)
LEADERS = [
    ("Vik Chaudhary", None, "Founder & CEO", "HPC Americas", None),
    ("Saurabh Mishra", "saurabh", "Founder & President", "Chiparama",
     "More than twenty years leading semiconductor engineering teams on ASIC, SoC and embedded programs. Sets the technical and delivery standard and connects the US and India teams."),
    ("Mark Shi", None, "VP of Operations", "HPC Americas", None),
    ("Prashant Gautam", "prashant", "Co-Founder", "Chiparama",
     "Semiconductor engineering and business leader focused on delivery partnerships in RTL, verification, physical design, DFT and STA. Leads growth and operations."),
    ("Nupur Kaudan", "nupur", "Head of GTM & Growth", "Chiparama",
     "Go-to-market leader with 16 years across data, technology and intelligence businesses in India and Asia Pacific, including NielsenIQ and IDC. MBA, University of Chicago Booth."),
]
ADVISORS = ["George Apostol", "Frank Sauk", "Shujiro Miyazaki"]


def _initials(n):
    return "".join(w[0] for w in n.split())


def _initials(n):
    return "".join(w[0] for w in n.split())


def people():
    cards = ""
    for name, photo, title, firm, bio in LEADERS:
        face = (f'<img src="images/{photo}.webp" alt="{name}" loading="lazy">' if photo
                else f'<span class="mono" aria-hidden="true">{_initials(name)}</span>')
        cards += (f'<article class="profile" data-firm="{firm}"><div class="face">{face}</div><div>'
                  f'<h3>{name}</h3><p class="role">{title} · {firm}</p><p>{bio or "Biography to be added."}</p></div></article>')
    chips = "".join(f'<button class="chipbtn" data-filter="{f}" aria-pressed="{str(f == "All").lower()}">{f}</button>'
                    for f in ["All", "HPC Americas", "Chiparama"])
    return f'<div class="filters" role="group" aria-label="Show leaders from">{chips}</div><div class="profiles">{cards}</div>'


def advisors():
    return '<div class="advisors">' + "".join(
        f'<div><strong>{n}</strong><span class="role">Board of advisors</span></div>' for n in ADVISORS) + "</div>"


def _section(title, inner, kind="", link=""):
    return (f'<section{f' class="{kind}"' if kind else ""}><div class="wrap reveal">'
            f'<div class="head"><h2>{title}</h2>{link}</div>{inner}</div></section>')


def _firm(name, place, text, points):
    return (f'<div class="card"><h3>{name}</h3><p class="role">{place}</p><p>{text}</p><ul>'
            + "".join(f"<li>{p}</li>" for p in points) + "</ul></div>")


def company_body():
    facts = ('<div class="band"><dl class="wrap facts">' + "".join(
        f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in
        [("HPC established", "2014"), ("Engineering areas", "8"), ("Engagement models", "3"), ("Delivery", "US + India")]) + "</dl></div>")

    story = ('<section><div class="wrap reveal split2"><div><h2>Built by engineers, for engineering teams.</h2>'
             '<p class="big-text">Critical chip work needs people who understand the milestone, the dependencies and what good execution looks like.</p>'
             '<p class="intro">HPC Chiparama Consulting brings together HPC Americas, a semiconductor engineering firm established in 2014, '
             'and Chiparama, with its US program leadership and engineering depth in India. Together they cover digital and analog design, '
             'the people to deliver it, and the IP, tools and cloud infrastructure around it.</p>'
             '<a class="link" href="engineering.html">See what we do →</a></div>'
             '<img src="images/planning.webp" alt="" loading="lazy"></div></section>')

    firms = ('<div class="grid2">'
             + _firm("HPC Americas", "Danville, California",
                     "Semiconductor engineering for large and medium-sized companies, from ideation to execution.",
                     ["ASIC turnkey programs", "Analog and mixed-signal design", "Resource augmentation", "IP and EDA procurement", "Cloud infrastructure"])
             + _firm("Chiparama", "Austin, Texas, and India",
                     "Senior-led delivery across the silicon lifecycle, for semiconductor companies and tech startups.",
                     ["RTL and verification", "DFT, physical design and STA", "FPGA, silicon and embedded", "Startup Workforce", "Build–Operate–Transfer"])
             + "</div>"
             '<p class="together"><strong>Together:</strong> one point of contact for digital and analog design, delivery in the US and India, '
             'and a choice of defined scope, augmentation or a full team build.</p>')

    values = '<div class="grid3 values">' + "".join(f"<div><h3>{t}</h3><p>{x}</p></div>" for t, x in [
        ("Domain authority", "Work is scoped, screened and delivered by people who have done it before."),
        ("Engineering partnership", "We fit into your tools, cadence and technical leadership."),
        ("Precision and trust", "Clear ownership, measurable deliverables and care for your IP.")]) + "</div>"

    direction = ('<div class="grid2">'
                 '<div class="card"><h3>Mission</h3><p class="statement">To be a trusted technology partner, delivering chip design and verification '
                 'that helps clients lead in their industries, from AI and 5G to automotive.</p></div>'
                 '<div class="card"><h3>Vision</h3><p class="statement">To help shape a connected, intelligent and sustainable world through the '
                 'semiconductors behind tomorrow’s products.</p></div></div>')

    places = '<div class="grid3">' + "".join(f'<div class="card"><h3>{t}</h3><p>{x}</p></div>' for t, x in [
        ("Danville, California", "Home of HPC Americas since 2014."),
        ("Austin, Texas", "Chiparama’s US base and program interface."),
        ("Bangalore and Smriti Nagar, India", "Engineering teams and current open roles.")]) + "</div>"

    return (facts + story
            + _section("Two firms, one company", firms, "dark")
            + _section("How we work", values, "navy")
            + _section("Mission and vision", direction)
            + _section("Leadership", people(), "dark")
            + _section("Advisors", advisors())
            + _section("Where we work", places, "dark", '<a class="link" href="careers.html">Open roles →</a>'))


def leadership_body():
    return _section("Leadership team", people()) + _section("Advisors", advisors(), "dark")
