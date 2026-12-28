"""Longer content for the pages in the main menu, and the Insights articles."""


def _wrap(inner, eyebrow, title, intro=None):
    lead = f'<p class="intro">{intro}</p>' if intro else ""
    return (f'<section><div class="wrap reveal"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>{lead}{inner}</div></section>')


def table(eyebrow, title, head, rows, intro=None):
    h = "".join(f'<th scope="col">{c}</th>' for c in head)
    b = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return _wrap(f'<div class="scroll"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>', eyebrow, title, intro)


def grid(eyebrow, title, items, intro=None):
    c = "".join(f'<article class="card"><h3>{t}</h3><p>{x}</p></article>' for t, x in items)
    return _wrap(f'<div class="grid3">{c}</div>', eyebrow, title, intro)


def flow(eyebrow, title, stages, note):
    """Design flow as a sliding set of video stages with the text laid over each one."""
    n = len(stages)
    slides = "".join(
        f'<li class="slide" id="stage-{i}" aria-label="Stage {i} of {n}">'
        f'<video src="videos/stage-{i}.mp4" muted playsinline preload="{"auto" if i < 3 else "metadata"}" aria-hidden="true"></video>'
        f'<div class="slide-text"><p class="step">{i:02d}<span> / {n:02d}</span></p><h3>{a}</h3><p>{b}</p>'
        f'<p class="out"><span>You receive</span>{c}</p></div></li>'
        for i, (a, b, c) in enumerate(stages, 1))
    tabs = "".join(f'<button type="button" data-go="{i}"><i></i><span>{a}</span></button>' for i, (a, _, _) in enumerate(stages))
    return (f'<section class="stages" aria-roledescription="carousel" aria-label="{eyebrow}">'
            f'<div class="scroller" style="--n:{n}"><div class="pin">'
            f'<div class="wrap pin-head"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2></div>'
            f'<div class="viewport"><ul class="track">{slides}</ul></div>'
            f'<div class="wrap pin-foot"><div class="stage-tabs">{tabs}</div>'
            f'<div class="controls"><button type="button" data-prev aria-label="Previous stage">↑</button>'
            f'<button type="button" data-next aria-label="Next stage">↓</button></div>'
            f'<p class="flow-note">{note}</p></div></div></div></section>')


def roles(eyebrow, title, rows):
    li = "".join(f'<li><h3>{a}</h3><p>{b}</p><p class="out"><span>Useful when</span>{c}</p></li>' for a, b, c in rows)
    return (f'<section class="flow plain" id="roles"><div class="wrap reveal"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>'
            f'<ul>{li}</ul></div></section>')


def faq(items):
    q = "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in items)
    return _wrap(f'<div class="faq">{q}</div>', "Questions", "Frequently asked.")


EXTRA = {
    "engineering": (
        flow("Chip design flow", "From specification to silicon.", [
            ("Specification", "Requirements, interfaces, power and performance targets are agreed.", "Specification and program plan"),
            ("Architecture and RTL", "The design is partitioned and written as synthesizable code.", "Micro-architecture notes, RTL, lint and CDC reports"),
            ("Verification", "Behaviour is checked against the specification before manufacture.", "Test plan, testbench, coverage reports"),
            ("Test architecture", "Scan and built-in self-test are planned and inserted.", "DFT netlist, test patterns, fault coverage"),
            ("Implementation", "The netlist is placed, routed and timed.", "Layout database, timing and physical signoff reports"),
            ("Pre-silicon", "FPGA or emulation runs software against the design.", "Prototype build and validation results"),
            ("Bring-up", "First parts are powered, measured and debugged.", "Characterization data and issue log"),
        ], "Deliverables are agreed for each program. These are typical.")
        + grid("Why verification matters", "A bug is cheapest before tapeout.", [
            ("Function", "Does the design do what the specification says, including corner cases?"),
            ("Crossings and power", "Are clock and reset crossings safe, and do low-power modes behave?"),
            ("Integration", "Do third-party IP blocks and interfaces work together as expected?"),
        ])
        + faq([
            ("Can you join a program that has already started?", "Yes. Work can begin at any stage, after a review of the current specification, code and reports."),
            ("Do you work with our tools and flow?", "Tell us the tools, process node and foundry you use. We confirm fit before any work starts."),
            ("Who owns the design?", "Ownership and confidentiality terms are set in the agreement for each program."),
        ])),
    "talent": (
        roles("Roles", "Skills you can add.", [
            ("Front end", "Architects, RTL designers, verification engineers", "Features or coverage are behind plan"),
            ("Back end", "DFT, physical design and timing engineers", "Tapeout is near and closure is slow"),
            ("Analog", "Analog and mixed-signal designers", "You need an IP block you cannot buy"),
            ("Silicon and software", "Validation, firmware and driver engineers", "First parts are arriving"),
            ("Platform", "Cloud and DevOps engineers", "Compute or release pipelines limit the team"),
        ])
        + grid("Choosing a model", "Start with the problem.", [
            ("A gap of a few skills", "Specialist augmentation: our engineers join your team and you direct the work."),
            ("A block of work", "Defined SOW: we agree the scope and own the delivery."),
            ("A new team or site", "Build–Operate–Transfer: we build and run it, then hand it to you."),
        ])
        + faq([
            ("What do you need to start a search?", "The role, the skills that matter most, location, start date and expected length."),
            ("Can a contractor become a permanent hire?", "Yes, through the contract-to-hire model. Terms are agreed up front."),
        ])),
    "solutions": (
        table("IP selection", "Questions to ask before you buy IP.", ["Check", "What to ask"], [
            ("Maturity", "Has it been proven in silicon, and on which process?"),
            ("Fit", "Do interfaces, power and area match your design?"),
            ("Deliverables", "Which models, constraints, test content and documents are included?"),
            ("Support", "Who fixes a bug, and how quickly?"),
            ("Licence", "Is it per project or per company, and are royalties due?"),
        ])
        + grid("Cloud for chip design", "Capacity when the schedule peaks.", [
            ("Burst compute", "Regressions and signoff runs need far more machines at some stages than others."),
            ("Data protection", "Design data needs controlled access, encryption and clear separation between projects."),
            ("Cost control", "Licences, storage and idle machines should be tracked as closely as compute."),
        ])
        + faq([
            ("When should we involve you in a renewal?", "Well before the renewal date, so there is time to compare options and negotiate."),
            ("Can you help with only one vendor or tool?", "Yes. The scope can be a single purchase or ongoing vendor management."),
        ])),
    "company": (
        grid("Direction", "What we are working towards.", [
            ("Mission", "Help product teams get working silicon, with senior engineers who stay accountable."),
            ("Vision", "A single partner that companies trust from first specification to production."),
            ("Focus", "Semiconductor design and the talent, IP, tools and infrastructure around it."),
        ])
        + table("Together", "What each side brings.", ["Area", "From HPC Americas", "From Chiparama"], [
            ("Design", "Analog, mixed-signal, turnkey ASIC", "RTL, verification, DFT, physical design, FPGA, embedded"),
            ("Talent", "Resource augmentation", "Startup Workforce"),
            ("Around the design", "IP and EDA procurement, cloud", "Build–Operate–Transfer"),
            ("Location", "Danville, California", "Austin, Texas"),
        ])),
    "careers": (
        grid("Disciplines", "Where you could work.", [
            ("Design and verification", "RTL, UVM, formal methods and IP integration."),
            ("Implementation", "DFT, synthesis, place and route, timing and signoff."),
            ("Analog and silicon", "Circuit design, bring-up, characterization and firmware."),
        ])
        + grid("What we look for", "Engineers who own their work.", [
            ("Fundamentals", "A firm grasp of digital or analog design, not only tool commands."),
            ("Clear communication", "You can explain a risk early and in plain words."),
            ("Follow-through", "You stay with a problem until the evidence says it is closed."),
        ])
        + faq([
            ("How do I apply?", "The application email is still to be confirmed. The job board lists further openings."),
            ("Do you consider applications without a matching opening?", "To be confirmed."),
            ("What should my application include?", "Your CV, the role, your location and two or three projects you can describe."),
        ])),
    "contact": (
        faq([
            ("Should I send confidential design data?", "No. Keep the first message general. Share details after a confidentiality agreement."),
            ("I am looking for a job. Where should I go?", 'See the <a href="careers.html">Careers page</a>.'),
        ])),
}
