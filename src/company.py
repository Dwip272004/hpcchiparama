"""Leadership content, drawn from both companies' current sites (reworded)."""

# (name, photo or None, current title at own company, company, biography or None)
LEADERS = [
    ("Vik Chaudhary", "vik", "Founder & CEO", "HPC Americas", None),
    ("Saurabh Mishra", "saurabh", "Founder & President", "Chiparama",
     "More than twenty years leading semiconductor engineering teams on ASIC, SoC and embedded programs. Sets the technical and delivery standard across the company’s teams."),
    ("Mark Shi", None, "VP of Operations", "HPC Americas", None),
    ("Prashant Gautam", "prashant", "Co-Founder", "Chiparama",
     "Semiconductor engineering and business leader focused on delivery partnerships in RTL, verification, physical design, DFT and STA. Leads growth and operations."),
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
        cards += (f'<article class="profile"><div class="face">{face}</div><div>'
                  f'<h3>{name}</h3><p class="role">{title}</p><p>{bio or "Biography to be added."}</p></div></article>')
    return f'<div class="profiles">{cards}</div>'


def advisors():
    return '<div class="advisors">' + "".join(
        f'<div><strong>{n}</strong><span class="role">Board of advisors</span></div>' for n in ADVISORS) + "</div>"


def _section(title, inner, kind="", link=""):
    return (f'<section{f' class="{kind}"' if kind else ""}><div class="wrap reveal">'
            f'<div class="head"><h2>{title}</h2>{link}</div>{inner}</div></section>')


def leadership_body():
    return _section("Leadership team", people()) + _section("Advisors", advisors(), "dark")
