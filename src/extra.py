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


def faq(items):
    q = "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in items)
    return _wrap(f'<div class="faq">{q}</div>', "Questions", "Frequently asked.")


EXTRA = {
    "engineering": (
        table("Chip design flow", "From specification to silicon.", ["Stage", "What happens", "What you receive"], [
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
        table("Roles", "Skills you can add.", ["Area", "Typical roles", "Useful when"], [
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
            ("Location", "Danville, California", "Austin, Texas and India"),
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
        grid("Before you write", "What helps us answer.", [
            ("For a design program", "Chip type, stage, process node if known, and timeline."),
            ("For talent", "Roles, number of people, location and start date."),
            ("For IP, tools or cloud", "What you use today, what is up for renewal and the problem to solve."),
        ])
        + grid("What happens next", "Three steps.", [
            ("1. Review", "We read your note and pass it to the right lead."),
            ("2. Call", "We talk through scope, constraints and fit."),
            ("3. Proposal", "You receive a suggested approach and engagement model."),
        ])
        + faq([
            ("Should I send confidential design data?", "No. Keep the first message general. Share details after a confidentiality agreement."),
            ("I am looking for a job. Where should I go?", 'See the <a href="careers.html">Careers page</a>.'),
        ])),
}

# (slug, category, title, summary, sections)
ARTICLES = [
    ("insight-first-pass-silicon", "Verification", "Planning verification for first-pass silicon", "What to settle before the first testbench is written.", [
        ("Start from the specification", "A verification plan lists each behaviour the chip must show and how it will be checked. Writing it early exposes unclear requirements while they are still cheap to change."),
        ("Mix the methods", "Simulation with constrained random stimulus covers broad behaviour. Formal checks suit control logic and protocols. FPGA or emulation runs long software scenarios that simulation cannot."),
        ("Define done", "Agree the coverage goals, open-bug limits and regression stability needed for tapeout. Review them as the design changes."),
    ]),
    ("insight-dft-early", "DFT", "Why design for test belongs at the start", "Late test insertion costs timing, area and schedule.", [
        ("Test is a design requirement", "Every manufactured part must be screened. Scan chains, memory self-test and test access need pins, area and timing margin."),
        ("Decide early", "Set fault coverage targets, clocking for test and the test access method during architecture, when changes are simple."),
        ("Close the loop", "Production test results show which faults appear in real parts. Feed them into the next revision."),
    ]),
    ("insight-custom-or-fpga", "Custom silicon", "Custom chip or FPGA: how to decide", "Four questions that shape the choice.", [
        ("Volume", "A custom chip carries a high one-time cost that is spread over every unit. At low volume an FPGA is often the better buy."),
        ("Performance and power", "If an FPGA cannot meet the power, speed or size target, custom silicon may be the only route."),
        ("Change and time", "An FPGA can be updated after shipping and reaches market sooner. A custom chip is fixed once made. Many teams prototype on FPGA first."),
    ]),
    ("insight-buying-ip", "IP and tools", "Buying semiconductor IP without surprises", "Check the deliverables and the licence, not only the data sheet.", [
        ("Ask for evidence", "Request silicon results on a process close to yours, along with the known-issue list."),
        ("List the deliverables", "Models, constraints, test content, integration guides and support terms should be written into the order."),
        ("Read the licence", "Confirm the number of projects and sites covered, royalty terms and what happens if the supplier is acquired."),
    ]),
]
