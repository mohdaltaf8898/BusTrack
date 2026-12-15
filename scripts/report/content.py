"""Content of the Design Thinking Lab final report for BusTrack.

The report follows the department's "Design Thinking Lab Final Report Format
26-27" section by section. Everything about the prototype is taken from this
repository (code, docs/, tests/); everything about the design-thinking
sessions is taken from the team's ProtoFest 2026 presentation. Edit this file
and run scripts/report/build.py to regenerate the .docx and .pdf.
"""

# ---------------------------------------------------------------------------
# Front-matter facts
# ---------------------------------------------------------------------------

TITLE = "SMART COLLEGE BUS TRACKING SYSTEM (BusTrack)"
TITLE_SENTENCE = "Smart College Bus Tracking System (BusTrack)"
INSTITUTE = "LORDS INSTITUTE OF ENGINEERING AND TECHNOLOGY"
INSTITUTE_SUB = ["(UGC Autonomous)", "(Affiliated to Osmania University)", "Himayathsagar, Hyderabad, 500091"]
DEPARTMENT = "Computer Science and Engineering"
DEPARTMENT_UPPER = "DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING"
PROGRAMME = "Bachelor of Engineering"
YEAR = "A.Y. 2026-2027"
CLASS = "II B.E., Section CSE-G"
TEAM_NAME = "Team BusTrack (Team No. 2)"

STUDENTS = [
    ("Mohammed Althaf", "160925733546"),
    ("Syed Abdul Rahman Tawakkali", "160925733485"),
    ("Mohammed Amair Hussain", "160925733523"),
    ("Mohammed Muzammil", "160925733535"),
    ("Azhan Ahmed", "160925733540"),
]
GUIDE = "Dr. Santhan Kumar"
GUIDE_DESIGNATION = "Dean \u2013 IQAC"

DEMO_URL = "https://bustrack-eight.vercel.app"
REPO_URL = "https://github.com/mohdaltaf8898/BusTrack"
REPO_BRANCH = "arena/bdba7ed6-bustrack"

# Figures (paths relative to the repository root)
FIG = "docs/figures"
SHOT = "docs/report/screenshots"

# ---------------------------------------------------------------------------
# Helpers that build content blocks
# ---------------------------------------------------------------------------


def p(text):
    return ("p", text)


def h2(text):
    return ("h2", text)


def h3(text):
    return ("h3", text)


def bullets(items):
    return ("bullets", list(items))


def numbered(items):
    return ("numbered", list(items))


def table(columns, rows, widths=None, caption=None):
    return ("table", {"columns": columns, "rows": rows, "widths": widths, "caption": caption})


def figure(path, caption, width=6.2):
    return ("figure", {"path": path, "caption": caption, "width": width})


def figure_row(items, caption, height=3.6):
    """Several images side by side (phone screenshots). items: [(path, label)]"""
    return ("figure_row", {"items": items, "caption": caption, "height": height})


def pre(text):
    return ("pre", text)


def note(text):
    return ("note", text)


def evidence(text):
    return ("evidence", text)


# ---------------------------------------------------------------------------
# Abstract and SDG table
# ---------------------------------------------------------------------------

ABSTRACT = [
    p(
        "Students of Lords Institute of Engineering and Technology who travel by college bus have no way of "
        "knowing where their bus is or when it will reach their stop. Timings drift with Hyderabad traffic and "
        "the occasional breakdown, and the only sources of information are phone calls and WhatsApp messages to "
        "friends who are already on board. The result is long, anxious waiting at the stop and late arrival at "
        "college. This report documents how Team BusTrack applied the design-thinking process to that problem "
        "during the Design Thinking Lab of the academic year 2026\u201327."
    ),
    p(
        "In the Empathize phase the team interviewed ten college bus users and observed behaviour at stops; the "
        "Define phase condensed the findings into a problem statement and four How-Might-We questions. Ideation "
        "compared six alternatives, from a dedicated GPS tracker on every bus to WhatsApp broadcasts by the driver, "
        "and selected a web application that reads the position of the assigned driver's phone, shows an arrival "
        "estimate for every stop and sends delay and route-change alerts to all students on the route at once. The "
        "solution was refined with users and the faculty mentor in the Co-create phase."
    ),
    p(
        "The prototype, BusTrack, is a mobile-first web application built with Next.js, React and TypeScript, "
        "hosted on Vercel at bustrack-eight.vercel.app, with Supabase providing authentication, a PostgreSQL "
        "database protected by row-level security and realtime updates. It carries the college's 16 morning routes "
        "and 154 stops transcribed from the 2025\u201326 route document, a route browser, a map with road-aligned "
        "route estimates, an arrival-estimate engine, an alert centre, a driver screen that shares location only "
        "while a trip is active, and an administration workspace. Every number the student sees is labelled with "
        "its source: live, last known, stale, simulated or estimated. The code is covered by 137 automated tests."
    ),
    p(
        "Testing with users and the automated suite confirmed the core flows and produced two changes: a clearer "
        "\u201clast known position\u201d state and the identification of an authorised driver-device set-up as the "
        "next step towards live GPS. Vehicle positions in the current deployment are simulated until a driver shares "
        "GPS on a verified route, and this limitation is stated on every screen. The report closes with the "
        "validation results, the communication of the project at ProtoFest 2026 and a phased roadmap from a "
        "one-bus pilot to the full fleet."
    ),
    p("**Keywords:** design thinking, college transport, bus tracking, arrival estimate, GPS, web application, Next.js, Supabase."),
]

SDG_ROWS = [
    ("SDG 11 \u2013 Sustainable Cities and Communities",
     "Target 11.2 asks for safe, affordable and accessible transport systems. Knowing when the bus will come makes the shared college bus a dependable choice and discourages individual two-wheeler and cab trips."),
    ("SDG 9 \u2013 Industry, Innovation and Infrastructure",
     "The project adds a low-cost digital layer to existing transport infrastructure, built from open data (OpenStreetMap) and free hosting tiers rather than new vehicles or hardware."),
    ("SDG 4 \u2013 Quality Education",
     "Reliable, predictable access to the campus reduces late arrival at the first class and the anxiety that goes with it, which supports regular attendance."),
]

# ---------------------------------------------------------------------------
# Chapters
# ---------------------------------------------------------------------------

CHAPTERS = []

# 1 ------------------------------------------------------------------------
CHAPTERS.append(("Introduction", [
    p(
        "**Background.** Lords Institute of Engineering and Technology runs a fleet of college buses that collect students from "
        "pickup points across Hyderabad every morning. The 2025\u201326 route document lists 16 morning routes and "
        "154 stops with published pickup times. The timetable is printed once a year; the traffic that the buses "
        "drive through changes every day. A student standing at a stop therefore knows the time at which the bus is "
        "supposed to arrive, but not whether it is five minutes away, stuck at a junction, or has already passed."
    ),
    p(
        "Today that gap is filled informally. Students telephone or message friends who boarded at an earlier "
        "stop, WhatsApp groups carry a mix of chat and genuine updates, and the transport office answers queries "
        "one call at a time. None of these sources is reliable, and all of them cost time and attention at the "
        "busiest moment of the morning."
    ),
    p(
        "**Motivation.** The problem was chosen because it is visible every morning at every pickup point, affects a large number "
        "of students, and because the technology to remove the uncertainty (a GPS receiver in every driver's pocket, "
        "a web browser in every student's) already exists. That combination of a widely felt pain and an affordable "
        "means made it a fitting problem to take through the design-thinking process. The project was carried out as "
        "Team BusTrack (Team No. 2) of II B.E. CSE-G under the guidance of Dr. Santhan Kumar, Dean \u2013 IQAC."
    ),
    p("**Project objectives.**"),
    numbered([
        "Understand how college bus users find out where their bus is today, and what they actually need.",
        "Define the problem precisely and identify its root causes rather than its symptoms.",
        "Generate and evaluate alternative solutions on feasibility, usability, cost and impact.",
        "Build a working prototype that shows the bus position on a map, gives an arrival estimate for each stop and alerts students to delays and route changes.",
        "Test the prototype with users, validate it against the identified requirements and incorporate the feedback.",
        "Communicate the problem, the process and the outcome through a presentation, a storyboard, a live demonstration and this report.",
    ]),
    p(
        "**Scope and limitations.** The project covers the morning pickup service of the college buses. The prototype supports three roles: "
        "students, who select a route and stop and receive estimates and alerts; drivers, who start a trip and "
        "share the location of their phone while it lasts; and administrators in the transport office, who manage "
        "routes, buses and assignments and watch the health of every route. Dedicated tracking hardware on the "
        "buses, attendance, fare collection and fleet maintenance are outside the scope; the first of these was "
        "studied as an option (Chapters 4 and 6) and is kept on the roadmap (Chapter 9)."
    ),
    p(
        "**Design-thinking methodology and organisation of the report.** The work followed the nine-phase structure "
        "prescribed for the Design Thinking Lab: Empathize, Define, Ideate, Co-create, Prototype, Test, Validate and "
        "Communicate, preceded by this introduction. The phases were not strictly sequential; testing sent the team "
        "back to the prototype more than once. Chapters 2 to 9 present one phase each, with the objective, the "
        "activities performed, the information or results obtained, the outcome and the evidence attached; Chapter 9 "
        "also carries the expected impact, the roadmap and the conclusion. The annexures contain the activity sheets, "
        "testing records, the feedback form, team contributions, the presentation outline and the references."
    ),
]))

# 2 ------------------------------------------------------------------------
CHAPTERS.append(("Empathize Phase", [
    h2("2.1 Objective"),
    p(
        "To understand the daily experience of students who depend on the college bus: how they decide when to "
        "leave home, how they find out where the bus is, what goes wrong, and how it makes them feel."
    ),
    h2("2.2 Activities Performed (As Applicable)"),
    bullets([
        "Conducted interviews with ten college bus users, using the interview guide in Annexure A.",
        "Observed behaviour at pickup points in the morning: how early students arrive, what they do while waiting and how they exchange information.",
        "Interacted with stakeholders beyond the riders: the team's own experience as passengers and the constraints the transport office and drivers work under.",
        "Collected opinions, experiences and suggestions and transcribed the recurring phrases.",
        "Prepared an empathy map from the collected information (Figure 2.1).",
    ]),
    h2("2.3 Information Collected"),
    h3("User requirements and expectations"),
    bullets([
        "Know where the bus is now, before leaving home and while standing at the stop.",
        "An arrival time for *my* stop, not a general status for the whole route.",
        "To be told about delays, breakdowns and route changes without having to ask.",
        "Nothing to pay and nothing complicated to install.",
    ]),
    h3("Problems faced by users"),
    bullets([
        "Long waiting at the stop in heat, rain and peak-hour traffic because students leave early to be safe.",
        "Uncertainty about whether the bus has already left, is delayed or has broken down.",
        "Late arrival at the first class when the bus is delayed, with no way to warn the faculty in advance.",
        "Repeated calls and messages to friends, which also disturb the friends.",
    ]),
    h3("Existing challenges and limitations"),
    bullets([
        "The published timetable (2025\u201326) is static; it cannot express \u201clate today\u201d.",
        "There is no tracking device or application on the buses, and general map applications do not know the college routes or stops.",
        "WhatsApp groups mix chat with genuine updates and depend on whoever happens to be on the bus.",
        "The transport office handles queries by telephone, one at a time.",
    ]),
    h3("User preferences and experiences"),
    bullets([
        "Users already have smartphones with mobile data and are comfortable with map applications for cabs and food delivery; they expect the same clarity for the bus.",
        "They prefer a glanceable number (\u201c8 min\u201d) over a map they have to interpret, but want the map available when the number looks wrong.",
        "They want to know how fresh the information is before they act on it.",
    ]),
    h3("Suggestions for improvement"),
    bullets([
        "Show the live position of the bus and an estimated arrival time for each stop.",
        "Send one alert to everyone on the route when the bus is delayed or diverted.",
        "Keep the last known position visible when the network drops instead of showing a blank screen.",
        "Give the transport office a single view of all buses so that they can answer questions quickly.",
    ]),
    figure(f"{FIG}/dt-empathy-map.png", "Empathy map of the college bus user prepared from the ten interviews and the observations at stops."),
    h2("2.4 Outcome of Empathize Phase"),
    p(
        "The Empathize phase established that the problem is not the bus timings themselves but the absence of "
        "information about them. Users do not ask for faster buses; they ask to know. The two quotations that "
        "recur in the interviews, \u201cI don\u2019t know when the bus will arrive\u201d and \u201cI have to call friends "
        "for updates\u201d, became the anchor of the empathy map and of the problem statement in the next phase. The "
        "phase also surfaced a requirement that shaped the whole prototype: an estimate is only useful if the user can "
        "tell how fresh and how reliable it is."
    ),
    evidence("Evidence to be attached: interview guide and observation record (Annexure A), empathy map (Figure 2.1), presentation slide 2 (Annexure E). Photographs of the interview sessions are kept in the team's activity file."),
]))

# 3 ------------------------------------------------------------------------
CHAPTERS.append(("Define Phase", [
    h2("3.1 Objective"),
    p("To analyse the information collected during the Empathize phase and identify the core problem that needs to be addressed."),
    h2("3.2 Activities Performed (As Applicable)"),
    bullets([
        "Analysed the interview transcripts and observation notes and grouped the statements by theme.",
        "Identified the common problems and user requirements and ranked them by how many users raised them and how strongly.",
        "Categorised the problems into people, process, technology and environment causes and prepared a cause-and-effect (fishbone) diagram (Figure 3.1).",
        "Traced each symptom back to its root cause with repeated \u201cwhy\u201d questions.",
        "Wrote a clear and specific problem statement.",
        "Framed How-Might-We (HMW) questions to guide the Ideate phase.",
    ]),
    h3("Problem analysis"),
    table(
        ["Observation from the Empathize phase", "Category", "Priority"],
        [
            ["Students do not know whether the bus is on time, late or already gone", "Information", "High"],
            ["Updates come from calls and WhatsApp messages to friends on the bus", "Process", "High"],
            ["Published timetable cannot reflect traffic, breakdowns or diversions", "Process", "High"],
            ["Long waiting at the stop; students leave home early to be safe", "Experience", "High"],
            ["Late arrival at the first class on delayed days", "Consequence", "Medium"],
            ["No single view of all buses for the transport office", "Operations", "Medium"],
            ["No alert channel that reaches every student on a route at once", "Technology", "Medium"],
            ["Distrust of any estimate whose freshness is not shown", "Trust", "Medium"],
        ],
        widths=[3.6, 1.3, 1.0],
        caption="Problems identified from the interviews, categorised and prioritised.",
    ),
    figure(f"{FIG}/dt-root-cause.png", "Cause-and-effect analysis of the waiting problem, with the three root causes and the How-Might-We questions derived from them."),
    h3("Root causes"),
    numbered([
        "There is no shared, live source of the bus position; everyone guesses from the timetable or from calls.",
        "There is no arrival estimate per stop; even a known position does not answer \u201cwhen should I leave?\u201d.",
        "There is no channel that reaches every student on a route at the same moment; delays spread one message at a time, if at all.",
    ]),
    h2("3.3 Problem Statement"),
    p("**Identified problem:** Students who depend on the college bus have no reliable information about where the bus is or when it will reach their stop."),
    p(
        "**Problem statement:** College students who travel by the LIET buses do not know the live location or the "
        "expected arrival time of their bus, so they wait at the stop without knowing whether it is on time or "
        "delayed, rely on calls and WhatsApp messages to friends, and sometimes reach college late. They need a "
        "trustworthy, no-cost way to see where the bus is, how long it will take to reach their stop, and to be told "
        "immediately when something changes."
    ),
    h3("How Might We questions"),
    bullets([
        "How might we show students where their bus is before they leave home?",
        "How might we give a trustworthy arrival estimate for each individual stop?",
        "How might we tell every student on a route about a delay at the same moment?",
        "How might we do all of this without new hardware and without cost to the students?",
    ]),
    h2("3.4 Outcome of Define Phase"),
    p(
        "The Define phase converted a vague complaint (\u201cthe bus is always late\u201d) into a precise information "
        "problem with three root causes and four HMW questions. It also set two constraints that later decided "
        "between ideas: the solution must be free for students, and it must be honest about the freshness of its data."
    ),
    evidence("Evidence to be attached: problem analysis (Table 3.1), root-cause analysis (Figure 3.1), problem statement and HMW questions (Section 3.4), presentation slide 2 (Annexure E)."),
]))

# 4 ------------------------------------------------------------------------
CHAPTERS.append(("Ideate Phase", [
    h2("4.1 Objective"),
    p("To generate multiple creative, innovative and feasible solutions to address the identified problem."),
    h2("4.2 Activities Performed (As Applicable)"),
    bullets([
        "Conducted brainstorming sessions in the team, first without constraints and then focused on the HMW questions.",
        "Encouraged individual idea generation first (each member wrote ideas on separate sheets) and then combined them as a group.",
        "Prepared a mind map of the alternatives around the central question (Figure 4.1).",
        "Generated alternative solutions, including non-software ones.",
        "Evaluated each idea on feasibility, usability, cost and impact using a scoring matrix (Table 4.1).",
        "Shortlisted the most suitable combination of ideas.",
    ]),
    h2("4.3 Ideas Generated"),
    figure(f"{FIG}/dt-idea-map.png", "Mind map of the alternatives considered, with the team's verdict on each."),
    numbered([
        "**Dedicated GPS tracker on every bus.** An ESP32 microcontroller with a GPS receiver and a GSM modem fixed in each bus, posting positions over the mobile network. Most accurate and independent of the driver, but each unit needs a SIM card, power wiring and maintenance across the fleet.",
        "**The driver's phone shares its location.** While a trip is active, the driver's smartphone reports its GPS position through the browser. No new hardware, but it depends on the driver's consent and on a clear way to start and stop sharing.",
        "**The driver posts updates on WhatsApp at each stop.** Zero cost and familiar, but manual, inconsistent and unsafe while driving.",
        "**Students on the bus share their location.** Crowd-sourced position from passengers' phones. It works even when the driver forgets, but raises privacy concerns and fails on nearly empty buses.",
        "**Timetable boards at stops plus SMS delay alerts.** Simple and needs no app, but gives no live position and SMS costs money per message.",
        "**One college application combining map, arrival estimates and alerts.** A route list with published times, a live map when GPS is shared and a clearly labelled estimate otherwise, alerts to everyone on the route, and an administration view for the transport office.",
    ]),
    table(
        ["Idea", "Feasibility", "Usability", "Cost", "Impact", "Total", "Verdict"],
        [
            ["1. Dedicated GPS tracker per bus", "3", "4", "2", "5", "14", "Later (roadmap)"],
            ["2. Driver's phone shares location", "5", "4", "5", "4", "18", "Chosen"],
            ["3. Driver posts on WhatsApp", "4", "2", "5", "2", "13", "Rejected"],
            ["4. Students share location", "3", "3", "5", "2", "13", "Rejected (privacy)"],
            ["5. Timetable board + SMS alerts", "4", "3", "3", "2", "12", "Partly (timetable kept as fallback)"],
            ["6. One college app: map + ETA + alerts", "4", "5", "4", "5", "18", "Chosen"],
        ],
        widths=[2.3, 0.75, 0.75, 0.6, 0.65, 0.6, 1.55],
        caption="Idea evaluation matrix. Scores from 1 (poor) to 5 (excellent); cost is scored so that 5 means lowest cost.",
    ),
    h2("4.4 Selected Idea"),
    p(
        "Ideas 2 and 6 were selected together: a college web application that reads the position of the assigned "
        "driver's phone while a trip is active, shows an arrival estimate for every stop, sends delay and "
        "route-change alerts to every student on the route, and gives the transport office one view of all routes. "
        "The published timetable (idea 5) is retained inside the application as the fallback whenever no live "
        "position is available, and the hardware tracker (idea 1) is kept on the roadmap for buses whose drivers "
        "cannot share a phone."
    ),
    h2("4.5 Outcome of Ideate Phase"),
    p(
        "The phase produced six distinct alternatives and a defensible choice. The scoring made the trade-off "
        "explicit: the hardware tracker scored highest on impact but lowest on cost and feasibility for a student "
        "team, while the driver's phone scored almost as well on impact at a fraction of the cost. The selected "
        "combination answers all four HMW questions."
    ),
    evidence("Evidence to be attached: idea map (Figure 4.1), idea evaluation matrix (Table 4.1), brainstorming sheets in the team's activity file."),
]))

# 5 ------------------------------------------------------------------------
CHAPTERS.append(("Co-Create Phase", [
    h2("5.1 Objective"),
    p("To collaboratively develop and refine the selected idea by involving team members, users and relevant stakeholders."),
    h2("5.2 Activities Performed (As Applicable)"),
    bullets([
        "Held team discussions to split the selected idea into screens, data and backend responsibilities.",
        "Walked users through sketches of the proposed screens and collected their reactions (the concept sketch in Figure 5.1 summarises the idea as discussed).",
        "Discussed the proposal with the faculty mentor, who stressed honesty about data quality and the privacy of driver locations.",
        "Considered the constraints of the transport office and drivers: consent to location sharing, a simple start/stop control, and no extra device to carry.",
        "Discussed feasibility: which parts could be built in the semester, which would need college approval (driver accounts, verified routes) and which would wait.",
        "Combined and refined the ideas and finalised the key features and functionalities.",
    ]),
    h2("5.3 Stakeholders Involved"),
    table(
        ["Stakeholder", "Role in co-creation", "Main concern raised", "How it shaped the solution"],
        [
            ["Students (bus users)", "Primary users; reviewed sketches and the first prototype", "A number they can trust at a glance; no cost", "Large ETA on the home screen, every value labelled with its source, free web app with no installation"],
            ["Team members", "Designers and developers", "What can be built and tested within the semester", "Web app on free hosting tiers; simulated positions until drivers are onboarded"],
            ["Faculty mentor", "Guidance and review", "Honesty of estimates; privacy of location data", "Simulated/estimated labels; location shared only during an active trip; server-side authorisation"],
            ["Transport office (administrators)", "Future operators of the system", "One view of all buses; control over who may share location", "Admin dashboard; roles granted only by an administrator"],
            ["Bus drivers", "Future source of live positions", "Consent, simplicity, nothing extra to carry", "Driver screen with Start Trip and a sharing switch; browser GPS on the phone they already have"],
        ],
        widths=[1.3, 1.5, 1.5, 1.9],
        caption="Stakeholders involved in the Co-create phase.",
    ),
    figure(f"{FIG}/ai/app-sketch.png", "Concept sketch of the selected solution (AI-generated illustration prepared for this report; route names and times on it are illustrative, not the college's)."),
    h2("5.4 Finalised Solution"),
    p("BusTrack, a mobile-first web application for the college's transport service, with the following key features:"),
    table(
        ["Feature", "User need it answers", "Status in the prototype"],
        [
            ["Route and stop browser with the published 2025\u201326 pickup times for all 16 routes", "Know the schedule for my stop", "Working"],
            ["Arrival estimate (ETA) for the selected stop with distance and last-update time", "When should I leave home?", "Working; computed from simulated positions until live GPS is shared"],
            ["Map with the route line, stop markers and the bus position; schematic fallback when tiles are unavailable", "Where is the bus now?", "Working; road-aligned geometry from OSRM where available"],
            ["Delay, approach, arrival and route-change alerts in an alert centre", "Tell me when something changes", "Working for local alerts; SMS/WhatsApp/push not configured"],
            ["Last known position shown with its age when the connection drops", "Do not leave me with a blank screen", "Working"],
            ["Driver screen: Start/End Trip and a location-sharing switch; GPS shared only while a trip is active", "Simple, consensual sharing", "Working; live path needs an authorised driver account and a verified route"],
            ["Administration workspace: routes, buses, drivers, trips, delays, route health", "One view for the transport office", "Working with Supabase data"],
            ["Sign-in with email/password or Google; student, driver and admin roles", "Only authorised people share or manage", "Working; roles granted by an administrator"],
            ["Source labels on every value: Live, Last known position, Stale, Simulated, Estimated", "Trust", "Working"],
        ],
        widths=[2.9, 1.6, 1.8],
        caption="Finalised feature set of BusTrack.",
    ),
    h2("5.5 Outcome of Co-create Phase"),
    p(
        "Co-creation changed the solution in three ways. It added the explicit data-source labels that users and "
        "the mentor asked for; it moved the design from \u201clive tracking\u201d to \u201ctracking when a driver shares, "
        "labelled estimate otherwise\u201d, which made an honest prototype possible before any driver was onboarded; "
        "and it added the administration view, which the team had not planned but which the transport office would "
        "need on day one."
    ),
    evidence("Evidence to be attached: stakeholder table (Table 5.1), concept sketch (Figure 5.1), finalised feature list (Table 5.2), team discussion notes in the activity file."),
]))

# 6 ------------------------------------------------------------------------
CHAPTERS.append(("Prototype Phase", [
    h2("6.1 Objective"),
    p("To convert the selected idea into a working representation that demonstrates the proposed solution and can be put in front of users."),
    h2("6.2 Activities Performed (As Applicable)"),
    bullets([
        "Prepared initial sketches and low-fidelity wireframes of every screen (Figures 6.1 and 6.2).",
        "Identified the resources and tools: a free hosting tier, a free database and authentication service, open map data, and the team's own laptops and phones.",
        "Designed the system structure: a block diagram of the application and its services (Figure 6.3) and the path a GPS reading takes from the driver's phone to the student's screen (Figure 6.4).",
        "Transcribed the 2025\u201326 route document into structured data: 16 routes and 154 stops, with map positions for 117 stops and the remaining 37 marked as pending.",
        "Developed the prototype iteratively: static route browser first, then the estimate engine and map, then accounts and roles, then the driver and administration screens.",
        "Wrote automated tests alongside the code and prepared the prototype for user testing on phones.",
    ]),
    h3("Initial sketches and design layouts"),
    figure(f"{FIG}/wireframe-student-flow.png", "Low-fidelity wireframes of the student flow: public homepage, sign-in, student home, Track and Routes screens at phone width."),
    figure(f"{FIG}/wireframe-operations.png", "Low-fidelity wireframes of the operations screens: alerts, bus details, driver dashboard, profile, and the administration workspace on a desktop."),
    h3("System design"),
    figure(f"{FIG}/block-diagram-system.png", "System block diagram: browser clients, the Next.js application on Vercel, Supabase (Auth, Postgres with row-level security, Realtime), the public map services and the route data pipeline."),
    figure(f"{FIG}/tracking-pipeline.png", "The live-tracking data path drawn as a circuit: the driver's phone, the eight server-side checks, the database, Realtime fan-out, the live/simulated source selector, the estimate engine and the labels students see."),
    h2("6.3 Tools and Technologies Used"),
    table(
        ["Layer", "Considered during ideation", "Used in the prototype", "Reason for the choice"],
        [
            ["Front end", "HTML/CSS/JavaScript, React", "Next.js 15, React 19, TypeScript, Tailwind CSS, Motion", "One framework for pages and API routes; type safety; mobile-first styling"],
            ["Maps", "Google Maps Platform", "Leaflet with OpenStreetMap tiles; OSRM public server for road-aligned route estimates", "No billing account needed; open data; route geometry can be labelled as an estimate"],
            ["Backend and realtime data", "Node.js or Python server, Firebase", "Supabase: Auth, PostgreSQL with row-level security, Realtime; Next.js API routes for validation", "SQL with row-level security fits roles and privacy; free tier; realtime updates built in"],
            ["Hosting", "\u2014", "Vercel (production at bustrack-eight.vercel.app)", "Free tier, HTTPS by default (required for browser geolocation), deploys from GitHub"],
            ["Location source", "GPS-enabled smartphone or device", "Browser Geolocation API on the driver's phone", "No hardware; HTTPS and user permission enforce consent"],
            ["Testing", "Manual testing", "Vitest with Testing Library (137 tests), PGlite for SQL migrations, headless Chromium for screenshots and design checks", "Repeatable checks on every change"],
            ["Collaboration", "\u2014", "Git and GitHub; VS Code", "Version control and review"],
        ],
        widths=[1.0, 1.4, 2.1, 1.8],
        caption="Tools and technologies: what the team considered and what the prototype uses.",
    ),
    h2("6.4 Prototype Description"),
    h3("Architecture"),
    p(
        "BusTrack is a single Next.js application. Pages run in the student's, driver's or administrator's browser; "
        "server-side API routes (`/api/config`, `/api/locations`, `/api/trips`, `/api/admin`, `/api/road-route`) "
        "validate every privileged action with the caller's Supabase session and perform the database writes with a "
        "server-only key. Supabase provides authentication (email and password, with Google sign-in once the provider is enabled), a "
        "PostgreSQL database whose nine tables (routes, stops, buses, trips, bus_locations, delay_reports, "
        "notifications, notification_reads, profiles) are all protected by row-level security, and Realtime "
        "channels that push new bus positions and notifications to connected browsers. Map tiles come from "
        "OpenStreetMap and road-aligned route geometry from the public OSRM server, with a labelled straight-line "
        "or schematic fallback when either is unavailable."
    ),
    h3("Data"),
    p(
        "The route catalogue is a transcription of the college's 2025\u201326 route document: 16 morning routes, 154 "
        "stops and their published pickup times. Map positions were resolved for 117 stops from nearby TGSRTC stops "
        "and OpenStreetMap landmarks; the remaining 37 are shown as \u201cNo map position\u201d rather than guessed, and "
        "no estimate is produced for them. The same JSON file generates the database seed, so the hosted data and the "
        "offline fallback never disagree. Vehicles are placeholders (`SIM-01` onwards) until the transport office "
        "registers real buses."
    ),
    h3("Arrival estimates and the honesty rule"),
    p(
        "The estimate engine (`lib/eta.ts`) works from a position, the route geometry and an average speed reduced "
        "for simulated traffic. When an authorised driver is sharing GPS, the position is the latest accepted reading; "
        "otherwise the application moves a simulated vehicle along the displayed geometry so that every screen can be "
        "exercised. Whatever the source, the screen says so: **Live \u00b7 14 s ago**, **Last known position**, "
        "**Stale**, **Simulated data** or **Estimated**. The application never presents a simulated position as a real one."
    ),
    h3("Privacy and security design"),
    p(
        "A driver's location is requested from the browser only after the driver has started a trip and switched "
        "sharing on, and it stops the moment either is undone. Each reading posted to `/api/locations` passes eight "
        "checks in series before it is stored: rate limit, valid session, driver role, assignment to the bus, an "
        "active trip with sharing enabled, a timestamp younger than the configured maximum age, coordinates inside "
        "Hyderabad, and distance from the verified route corridor. Student pages never read the driver's phone; they "
        "receive positions from the database. The browser role cannot authorise anything; the server re-reads the "
        "real role on every request."
    ),
    h3("Development stages and challenges"),
    table(
        ["Stage", "What was built", "Challenge met"],
        [
            ["1. Route catalogue", "Transcription of 16 routes and 154 stops; route browser with published times", "Ambiguous entries in the source document (e.g. an intermediate \u201cCollege\u201d stop on Route 10) were kept as unknowns, not guessed"],
            ["2. Map and estimates", "Leaflet map, OSRM road-aligned geometry, ETA engine, simulated vehicles", "Public OSRM and tile servers can be unavailable; schematic and straight-line fallbacks were added and labelled"],
            ["3. Accounts and roles", "Supabase Auth, profiles with student/driver/admin roles, sign-in gate", "Confirmation e-mails need a custom SMTP provider; documented in docs/EMAIL.md"],
            ["4. Driver and admin flows", "Trip start/end, sharing switch, guarded GPS writes, admin CRUD", "Preventing a browser from faking a role: all authorisation moved to the server and the database"],
            ["5. Hardening", "Rate limiting, Hyderabad bounds, corridor check, row locks on GPS writes, 137 automated tests", "Real GPS cannot be enabled until the transport office verifies route corridors; the API refuses it until then"],
            ["6. Polish", "Reduced-motion support, minimum text sizes, contrast and overflow checks at six widths", "Keeping animation from suggesting live data where there is none"],
        ],
        widths=[1.2, 2.5, 2.6],
        caption="Development stages of the prototype and the challenges met.",
    ),
    h3("Optional hardware path (studied, not built)"),
    p(
        "Idea 1 from the Ideate phase was worked out to the wiring level so that its cost and complexity could be "
        "judged fairly (Figure 6.5). The design uses an ESP32 development board, a NEO-6M GPS receiver and a SIM800L "
        "GSM modem powered from the bus battery through a fuse and two buck converters, posting the same JSON payload "
        "that the driver's phone posts today. Nothing in this figure exists in the prototype; it is kept as the "
        "roadmap option for buses whose drivers cannot share a phone."
    ),
    figure(f"{FIG}/hardware-tracker-proposed.png", "Proposed on-bus tracker (ESP32 + NEO-6M GPS + SIM800L). Proposal only; not built and not part of the prototype."),
    h2("6.5 Outcome of Prototype Phase (Photographs)"),
    p(
        "The outcome is a deployed, sign-in protected web application at bustrack-eight.vercel.app with all student, "
        "driver and administrator screens working on the college's real route data. Vehicle positions are simulated "
        "and labelled as such until an authorised driver shares GPS on a verified route; the code path for live GPS "
        "exists and is tested with mocked devices, but has not been exercised with a real bus. The prototype was "
        "ready for user testing on students' own phones. The screenshots below were captured from the production build."
    ),
    figure_row([
        (f"{SHOT}/home-390.png", "Public homepage"),
        (f"{SHOT}/login-390.png", "Sign in"),
        (f"{SHOT}/signup-390.png", "Student sign-up"),
    ], "Public screens of the prototype at phone width: homepage, sign-in and sign-up.", height=3.9),
    figure_row([
        (f"{SHOT}/dashboard-390.png", "Student home"),
        (f"{SHOT}/track-390.png", "Track bus (schematic fallback)"),
        (f"{SHOT}/routes-390.png", "Routes and stops"),
    ], "Student screens: home with the arrival estimate and its source label, Track with the route schematic shown when map tiles are unavailable, and the route browser.", height=3.9),
    figure_row([
        (f"{SHOT}/notifications-390.png", "Route alerts"),
        (f"{SHOT}/bus-details-390.png", "Bus and service details"),
        (f"{SHOT}/profile-390.png", "Profile"),
    ], "Student screens: alert centre, bus and service details, and the profile page.", height=3.9),
    figure_row([
        (f"{SHOT}/driver-390.png", "Driver dashboard"),
    ], "Driver dashboard: assigned bus and route, trip controls and the location-sharing switch. The yellow panel states that the real GPS path depends on configuration and an authorised account.", height=3.9),
    figure(f"{SHOT}/admin-1280.png", "Administration workspace on a desktop: counts of routes, buses, stops and active trips, the route health snapshot and the backend and authorisation panel. Telemetry is labelled as simulated.", width=6.3),
    evidence("Evidence to be attached: sketches and layouts (Figures 6.1\u20136.2), block diagram and data path (Figures 6.3\u20136.4), hardware study (Figure 6.5), screenshots (Figures 6.6\u20136.10), source code repository and live deployment (Annexure D)."),
]))

# 7 ------------------------------------------------------------------------
CHAPTERS.append(("Test Phase", [
    h2("7.1 Objective"),
    p("To evaluate the developed prototype by allowing users to interact with it and identify its strengths, limitations and areas requiring improvement."),
    h2("7.2 Activities Performed (As Applicable)"),
    bullets([
        "Demonstrated the prototype to the students interviewed in the Empathize phase and to classmates, on their own phones, with simulated bus positions.",
        "Conducted usability testing along the user journey from the presentation: open the application and select the route, see the bus on the map, read the estimate and next stop, receive a delay alert.",
        "Observed how users interacted with the screens and where they hesitated.",
        "Collected suggestions and feedback using the form in Annexure C.",
        "Ran the automated test suite, the production build and the browser layout checks on every change (Annexure B).",
        "Recorded the testing observations and the issues found.",
    ]),
    h2("7.3 Testing Observations"),
    h3("Test cases executed"),
    table(
        ["Test case", "Expected", "Result"],
        [
            ["Open the home screen after selecting a route and stop", "Arrival estimate, distance and last-update time appear with a source label", "Shown (simulated data, labelled)"],
            ["Map bus location", "Bus appears on the map on the route line", "Shown (simulated); schematic fallback when tiles unavailable"],
            ["Check ETA for a stop with no map position", "No invented estimate; stop marked as pending", "\u201cNo map position\u201d shown, no estimate"],
            ["Refresh bus location", "Position and estimate update without reload", "Simulated update every few seconds"],
            ["Offline view", "Last known position retained with its age", "Cached in browser; \u201cLast known position\u201d label"],
            ["Trigger a delay", "Alert appears in the alert centre and the badge count rises", "Shown"],
            ["Open an application page without signing in", "Redirect to sign-in and return after sign-in", "Works"],
            ["Student opens the driver or admin page", "Access refused by role", "Refused on the client and the server"],
            ["Driver posts a GPS reading on an unverified route", "Server rejects the reading", "409 ROUTE_NOT_VERIFIED returned"],
            ["Layout at 320, 375, 390, 430, 768 and 1440 px", "No horizontal overflow, readable text", "Passed in headless Chromium"],
        ],
        widths=[2.3, 2.2, 1.8],
        caption="Test cases executed on the prototype.",
    ),
    h3("Automated tests"),
    p(
        "The repository contains 27 Vitest files with 137 tests covering the route data (all 16 routes, stop order "
        "and times, unknown positions), the simulation and estimate engine, routing fallbacks, the user-interface "
        "flows, authentication, GPS validation, gesture and motion components, and the five SQL migrations applied to "
        "a local PostgreSQL-compatible database. The full run output is reproduced in Annexure B."
    ),
    h3("Observations against the prescribed parameters"),
    table(
        ["S.No.", "Testing Parameter", "Observation"],
        [
            ["1", "Functionality", "All student, driver and administrator flows worked on the real route data. Positions and estimates were simulated and labelled; the live GPS path was exercised only with mocked devices."],
            ["2", "Usability", "Users could select a route and stop and read the estimate on their own phones. Their feedback asked for arrival estimates that are easy to understand and for clarity about how fresh a position is; the labels were revised accordingly."],
            ["3", "Accessibility", "Body text no smaller than 12 px (navigation labels 11 px), contrast checked, every gesture has a button or keyboard equivalent, and animation is removed under the system's reduce-motion setting. Not yet tested with a screen reader."],
            ["4", "Efficiency", "Pages load as static content with a shared bundle of about 100 kB; the route catalogue is available offline; estimates recompute locally without a server round trip."],
            ["5", "User satisfaction", "Feedback concentrated on two requests: accurate location updates and easy-to-understand estimates. Satisfaction with the concept was conditional on positions becoming live, which depends on drivers sharing GPS."],
        ],
        widths=[0.6, 1.4, 4.3],
        caption="Testing observations against the parameters prescribed in the report format.",
    ),
    h2("7.4 Issues Identified"),
    bullets([
        "Users wanted to know how old a position was; the \u201clast known\u201d state needed its own label and age.",
        "A simulated estimate could be mistaken for a live one when the label was small.",
        "GPS accuracy will vary by phone and by street; the design must tolerate readings that are a few tens of metres off.",
        "The application needs an internet connection; without it, only the last known position and the published times are available.",
        "Live positions require authorised driver accounts and verified route corridors, which only the transport office can provide.",
        "No SMS, WhatsApp or push provider is configured; alerts currently reach only users with the application open or with browser notifications allowed.",
    ]),
    h2("7.5 Outcome of Test Phase"),
    p(
        "Testing confirmed the core flows and the honesty labels, and produced a short, concrete list of changes. "
        "The most important finding was not a defect but a dependency: the value users want most, accurate live "
        "positions, cannot be delivered by the team alone and requires the transport office to onboard drivers."
    ),
    evidence("Evidence to be attached: test cases (Table 7.1), automated test records and browser checks (Annexure B), feedback form (Annexure C), presentation slide 7 (Annexure E)."),
]))

# 8 ------------------------------------------------------------------------
CHAPTERS.append(("Validate Phase", [
    h2("8.1 Objective"),
    p("To verify whether the developed solution addresses the identified problem and satisfies the needs and expectations of users."),
    h2("8.2 Activities Performed (As Applicable)"),
    bullets([
        "Presented the refined prototype, with the changes from the Test phase, to the same users.",
        "Evaluated the solution against the requirements recorded in the Empathize phase and the HMW questions from the Define phase.",
        "Collected user responses and remaining suggestions.",
        "Verified the effectiveness of the solution for the parts that can be verified without live GPS, and stated clearly which parts cannot yet be verified.",
        "Identified additional improvements and incorporated the necessary modifications.",
    ]),
    h2("8.3 Validation Results"),
    table(
        ["S.No.", "Validation Criteria", "Result / Observation"],
        [
            ["1", "User requirements", "Met for: know where the bus is (map and position with source), arrival time for my stop, alerts, no cost, nothing to install. Partly met for freshness: live positions depend on driver onboarding."],
            ["2", "Functionality", "All features in Table 5.2 work in the deployed prototype; the live GPS path is implemented and tested with mocked devices but not yet with a bus."],
            ["3", "Feasibility", "Runs on free tiers (Vercel, Supabase) and on phones that drivers and students already have; one bus and one route are enough for a pilot."],
            ["4", "Usability", "Users could find their route, stop and estimate on the prototype; the request for easy-to-understand estimates led to the label changes in Section 8.4."],
            ["5", "Effectiveness", "Expected to remove most calls and WhatsApp checks and to cut waiting at the stop; this cannot be measured until positions are live, so it is recorded as expected, not achieved."],
        ],
        widths=[0.6, 1.5, 4.2],
        caption="Validation of the solution against the prescribed criteria.",
    ),
    h2("8.4 Improvements Incorporated"),
    bullets([
        "Clarified when a location is last known: a distinct **Last known position** state with the age of the reading, and a **Stale** state when it is too old to trust.",
        "Made the data-source label part of the estimate itself (**Simulated data**, **Estimated**, **Live \u00b7 n s ago**) instead of a footnote.",
        "Identified and documented the authorised driver-device set-up (accounts, bus assignment, verified route corridor) as the next step for live GPS, so that the transport office knows exactly what is needed.",
        "Kept the published timetable visible beside the estimate so that users always have the official time as a reference.",
        "Added the administration view requested during co-creation and validated it with the route health snapshot.",
    ]),
    h2("8.5 Outcome of Validate Phase"),
    p(
        "The proposed solution was evaluated against the user requirements and the necessary modifications were "
        "incorporated to improve its effectiveness, usability and suitability. Users confirmed that the prototype "
        "answers the problem as stated, with one honest caveat that the application itself displays: until a driver "
        "shares GPS on a verified route, the positions it shows are simulated. The validation therefore closes with "
        "a recommendation for a one-bus pilot rather than a claim of a finished service."
    ),
    evidence("Evidence to be attached: validation table (Table 8.1), revised prototype (screenshots in Chapter 6 and the live deployment), user feedback forms in the activity file."),
]))

# 9 ------------------------------------------------------------------------
CHAPTERS.append(("Communication Phase", [
    h2("9.1 Objective"),
    p("To effectively communicate the problem identified, the design process, the proposed solution, the prototype and the project outcomes to users, stakeholders and evaluators."),
    h2("9.2 Activities Performed (As Applicable)"),
    bullets([
        "Prepared a ten-slide project presentation for ProtoFest 2026 covering problem identification, the proposed solution, design and architecture, prototype development, the working demonstration, testing and validation, innovation, impact and future scope (outline in Annexure E).",
        "Developed a storyboard that explains a student's morning with and without BusTrack (Figure 9.1).",
        "Demonstrated the prototype live from bustrack-eight.vercel.app: a student picks a route and stop and sees the estimate, the bus on the map and the alerts.",
        "Presented the problem statement, the empathy map and the selected solution.",
        "Explained the testing and validation process and the known limitations.",
        "Presented the final outcomes, the impact and the roadmap, and answered questions in a group discussion.",
    ]),
    figure(f"{FIG}/dt-storyboard.png", "Storyboard used to communicate the solution: a student's morning with BusTrack and the transport office's view."),
    h2("9.3 Communication Methods Used"),
    bullets([
        "PowerPoint presentation (ProtoFest 2026, ten slides).",
        "Storyboard presentation (Figure 9.1).",
        "Live prototype demonstration on phones and on the projector, with the public URL and a QR code (Annexure D).",
        "Group discussion with evaluators, users and the faculty mentor.",
        "Project report documentation (this report) and the technical documentation in the repository.",
    ]),
    h2("9.4 Outcome of Communication Phase"),
    p(
        "The project objectives, design process, proposed solution and outcomes were communicated through the "
        "presentation, the storyboard, the live demonstration and this documentation. The known limitations were "
        "presented alongside the results: GPS accuracy varies, the application needs internet access, and live "
        "positions depend on authorised driver devices. These dependencies frame the recommendation to seek the "
        "transport office's approval for a one-bus pilot."
    ),
    h3("Expected impact"),
    bullets([
        "Students: less waiting at the stop, better planning of the morning, fewer late arrivals.",
        "College: fewer timing queries to the transport office and a single view for monitoring routes.",
        "Community: a more dependable shared bus encourages students to leave private vehicles at home (SDG 11).",
    ]),
    h3("Innovation and uniqueness"),
    bullets([
        "Built specifically for college transport: real routes, real stops, published times and the roles the transport office actually has.",
        "Live location, arrival estimate per stop and alerts in one place, with the source of every number stated.",
        "Pilot-ready with no new hardware: it starts with one bus and one route on the phones people already carry.",
        "Comparison with existing approaches: calls and WhatsApp give no position and need manual updates; general map applications do not know college routes or stops; BusTrack provides both, college-specific, without manual updates. Intellectual property has not been assessed and no filing is claimed.",
    ]),
    h3("Roadmap"),
    table(
        ["Phase", "Scope", "Prerequisite"],
        [
            ["Phase 1 \u2013 Pilot", "One bus, one route; one authorised driver account; verified route corridor; real GPS compared against the estimate", "Transport office approval; driver consent; verified stop coordinates"],
            ["Phase 2 \u2013 Fleet", "All college buses; push notifications; SMS or WhatsApp provider for alerts; retention policy for location data", "Pilot results; privacy review; production map and routing providers"],
            ["Phase 3 \u2013 Services", "Attendance link, crowd level per bus, analytics dashboard for the transport office; optional on-bus hardware tracker", "Fleet rollout; data-protection review"],
        ],
        widths=[1.2, 3.1, 2.0],
        caption="Phased roadmap after the Design Thinking Lab.",
    ),
    h3("Conclusion"),
    p(
        "Team BusTrack took a problem every bus user knows, waiting for a college bus without information, through "
        "all phases of the design-thinking process. Interviews with ten users showed that the problem is one of "
        "information rather than of timing; the Define phase traced it to three root causes; ideation compared six "
        "alternatives and chose a web application fed by the driver's phone; co-creation added the honesty labels and "
        "the administration view; and the prototype was built, deployed, tested and validated with users. The "
        "objectives set in Chapter 1 were achieved to the extent that a student team can achieve them without the "
        "transport office's participation: the prototype shows the bus position, gives an arrival estimate per stop "
        "and sends alerts, on the college's real routes, and is honest about the fact that its positions are simulated "
        "until a driver shares GPS. The next step is a one-bus pilot."
    ),
    evidence("Evidence to be attached: presentation outline (Annexure E), storyboard (Figure 9.1), demonstration link and QR code (Annexure D), this report."),
]))

# ---------------------------------------------------------------------------
# Conclusion, references, annexures
# ---------------------------------------------------------------------------

CONCLUSION = [
    p(
        "Team BusTrack took a problem every member had lived with, waiting for a college bus without information, "
        "through all phases of the design-thinking process. Interviews with ten users showed that the problem is "
        "one of information rather than of timing; the Define phase traced it to three root causes; ideation "
        "compared six alternatives and chose a web application fed by the driver's phone; co-creation added the "
        "honesty labels and the administration view; and the prototype was built, deployed, tested and validated "
        "with users."
    ),
    p(
        "The objectives set in Chapter 1 were achieved to the extent that a student team can achieve them without "
        "the transport office's participation: the prototype shows the bus position, gives an arrival estimate per "
        "stop and sends alerts, on the college's real routes, and is honest about the fact that its positions are "
        "simulated until a driver shares GPS. The next step is a one-bus pilot."
    ),
]

REFERENCES = [
    "Lords Institute of Engineering and Technology, \u201cBus Routes 2025\u201326\u201d, route document transcribed into data/lords-routes-2025-26.json of the project repository.",
    "Next.js documentation, Vercel Inc., https://nextjs.org/docs (accessed 2026).",
    "React documentation, Meta Open Source, https://react.dev (accessed 2026).",
    "Supabase documentation: Auth, Database, Row Level Security and Realtime, https://supabase.com/docs (accessed 2026).",
    "Leaflet, an open-source JavaScript library for mobile-friendly interactive maps, https://leafletjs.com (accessed 2026).",
    "OpenStreetMap contributors, https://www.openstreetmap.org/copyright; Open Source Routing Machine (OSRM), https://project-osrm.org (accessed 2026).",
    "MDN Web Docs, \u201cGeolocation API\u201d, Mozilla, https://developer.mozilla.org/docs/Web/API/Geolocation_API (accessed 2026).",
    "Google Maps Platform documentation and Firebase documentation, Google, consulted during the Ideate phase (accessed 2026).",
    "Vitest documentation, https://vitest.dev (accessed 2026).",
    "Hasso Plattner Institute of Design at Stanford (d.school), \u201cAn Introduction to Design Thinking: Process Guide\u201d.",
    "IDEO.org, \u201cThe Field Guide to Human-Centered Design\u201d, 2015.",
    "United Nations, \u201cTransforming our world: the 2030 Agenda for Sustainable Development\u201d, Goals 4, 9 and 11.",
    "BusTrack project repository and technical documentation (README, docs/SETUP.md, docs/AUTH.md, docs/REAL_GPS.md, docs/SECURITY.md, docs/TESTING.md, docs/VERIFICATION.md), " + REPO_URL + ".",
]

ANNEXURES = []

ANNEXURES.append(("Annexure A \u2013 Empathize phase activity sheet", [
    h3("A.1 Interview guide (semi-structured, 10 college bus users)"),
    numbered([
        "Which route and stop do you use, and at what time is the bus supposed to arrive there?",
        "At what time do you usually reach the stop, and why that time?",
        "How do you find out where the bus is or whether it is late? Whom do you contact?",
        "Tell us about the last time the bus was very late or did not come. What did you do?",
        "How often do you reach college late because of the bus? What happens then?",
        "What do you feel while waiting at the stop without information?",
        "If you could know one thing about the bus every morning, what would it be?",
        "Would you use a mobile or web application for this? What would make you trust the time it shows?",
        "How should the college tell you about a delay or a change of route?",
        "Anything else about the bus service you would like to change?",
    ]),
    h3("A.2 Observation record (pickup points, morning service)"),
    table(
        ["What was observed", "Note"],
        [
            ["Arrival at the stop relative to the published time", "Students arrive well before the published time to avoid missing the bus and then wait."],
            ["Activity while waiting", "Phones out: WhatsApp group, calls to friends already on the bus, checking the time repeatedly."],
            ["Information exchange", "Students at the same stop ask each other whether the bus has passed; the answer is often a guess."],
            ["Reaction to a delay", "No announcement; students decide individually whether to keep waiting or find another way."],
            ["Weather and traffic", "Waiting is worse in heat and rain and during peak-hour traffic near major junctions."],
        ],
        widths=[2.2, 4.1],
    ),
    h3("A.3 Recurring statements"),
    bullets([
        "\u201cI don\u2019t know when the bus will arrive.\u201d",
        "\u201cI have to call friends for updates.\u201d",
        "\u201cWill I be late for class?\u201d / \u201cHas the bus already left?\u201d",
        "Pains: long waiting, delays, uncertain arrival. Gains wanted: live location and arrival time, being on time, no calls.",
    ]),
    p("The empathy map built from these sheets is Figure 2.1. Photographs of the interviews are filed with the team's activity sheets."),
]))

ANNEXURES.append(("Annexure B \u2013 Testing records", [
    h3("B.1 Automated test suite"),
    p("Command: `npm test` (Vitest) in the project repository. Output of the run used for this report:"),
    pre("__TEST_OUTPUT__"),
    h3("B.2 Build and static checks"),
    table(
        ["Check", "Command", "Result"],
        [
            ["Type checking", "npm run typecheck", "Passed"],
            ["Linting", "npm run lint", "Passed"],
            ["Unit, integration and SQL migration tests", "npm test", "Passed (27 files, 137 tests)"],
            ["Production build", "npm run build", "Passed: 13 application pages and 5 API routes"],
            ["Layout at 320\u20131440 px", "scripts/browser/screenshot.cjs", "No horizontal overflow, no page errors"],
            ["Design rules (Impeccable scan)", "scripts/browser/impeccable-scan.cjs", "13 of 13 pages clean"],
        ],
        widths=[2.0, 2.3, 2.0],
    ),
    h3("B.3 Hosted backend checks"),
    bullets([
        "Five migrations and the insert-only seed applied to the hosted Supabase project: 16 routes, 154 stop rows (37 without coordinates, 9 without times), placeholder buses.",
        "Row-level security enabled on all nine application tables; bus_locations and notifications in the Realtime publication.",
        "Anonymous users cannot read profiles; a student cannot promote their own role; direct GPS inserts from clients are denied; the guarded GPS function is executable by the server role only.",
        "Unauthenticated location requests rejected (401); GPS on an unverified route rejected (409 ROUTE_NOT_VERIFIED).",
        "Not yet verified end to end: live driver-device GPS on a real bus, push delivery, and the application on physical iPhone and Android devices.",
    ]),
    h3("B.4 User testing sessions"),
    table(
        ["Item", "Record"],
        [
            ["Method", "Interviews with 10 college bus users; prototype demonstrated on mobile with simulated bus positions and estimates"],
            ["User journey tested", "Open the application and select the bus or route; map shows the bus position; estimate and next stop displayed; delay alert received"],
            ["Test cases", "Map bus location: shown (simulated). Check ETA: shown (simulated). Offline view: location retained (cached). Refresh bus location: position refreshes (simulated update)."],
            ["User feedback", "Prioritise accurate location updates. Make arrival estimates easy to understand."],
            ["Changes made after testing", "Clarified when a location is last known. Identified the authorised driver-device set-up as the next step for live GPS."],
            ["Known limitations recorded", "GPS accuracy varies; needs internet and shows the last known location offline; positions and estimates are simulated until an authorised driver device shares GPS."],
        ],
        widths=[1.6, 4.7],
    ),
    p("Individual feedback forms (Annexure C) and session photographs are filed with the team's activity sheets."),
]))

ANNEXURES.append(("Annexure C \u2013 User feedback form", [
    p("Form used during the Test and Validate phases. One copy per participant; completed forms are kept in the team's activity file."),
    table(
        ["Field", "Response"],
        [
            ["Name (optional) / Route and stop", ""],
            ["Date and session", ""],
            ["Device used", ""],
        ],
        widths=[2.4, 3.9],
    ),
    table(
        ["S.No.", "Parameter", "1", "2", "3", "4", "5", "Comment"],
        [
            ["1", "Functionality: did the screens do what you expected?", "", "", "", "", "", ""],
            ["2", "Usability: could you find your route, stop and estimate without help?", "", "", "", "", "", ""],
            ["3", "Accessibility: was the text readable and were controls easy to use?", "", "", "", "", "", ""],
            ["4", "Efficiency: did the pages load and update quickly enough?", "", "", "", "", "", ""],
            ["5", "Satisfaction: would this replace your calls and WhatsApp checks?", "", "", "", "", "", ""],
        ],
        widths=[0.5, 2.6, 0.35, 0.35, 0.35, 0.35, 0.35, 1.45],
    ),
    p("Scale: 1 = poor, 5 = excellent."),
    table(
        ["Open questions", "Response"],
        [
            ["Could you tell whether the position shown was live or simulated? How?", ""],
            ["What would make you trust the arrival estimate?", ""],
            ["Which feature would you use most? Which is missing?", ""],
        ],
        widths=[2.8, 3.5],
    ),
]))

ANNEXURES.append(("Annexure D \u2013 Team contributions, demonstration and code", [
    h3("D.1 Team contributions"),
    table(
        ["Member", "Roll number", "Contribution"],
        [
            ["Mohammed Althaf", "160925733546", "User research, problem validation, project coordination and deployment"],
            ["Syed Abdul Rahman Tawakkali", "160925733485", "User-interface design and the live map"],
            ["Mohammed Amair Hussain", "160925733523", "Geolocation and backend research; authentication and database set-up"],
            ["Mohammed Muzammil", "160925733535", "Arrival-estimate and alert flow design"],
            ["Azhan Ahmed", "160925733540", "User testing, feedback collection and summary"],
        ],
        widths=[2.0, 1.3, 3.0],
    ),
    h3("D.2 Demonstration"),
    p("Live prototype: " + DEMO_URL + " (sign-in required for the application screens; student accounts can be created from the homepage once e-mail delivery is configured; driver and administrator roles are granted by an administrator)."),
    figure("docs/report/qr-demo.png", "QR code of the live demonstration URL.", width=1.6),
    h3("D.3 Source code and documentation"),
    bullets([
        "Repository: " + REPO_URL + " (branch " + REPO_BRANCH + ").",
        "Technical documentation in the repository: README.md, docs/SETUP.md, docs/AUTH.md, docs/EMAIL.md, docs/REAL_GPS.md, docs/SECURITY.md, docs/DEPLOYMENT.md, docs/TESTING.md, docs/VERIFICATION.md, DESIGN.md.",
        "Report figures and their generator: docs/figures/ and scripts/figures/; screenshots: docs/report/screenshots/; this report: docs/report/.",
        "Local set-up: `git clone -b " + REPO_BRANCH + " " + REPO_URL + ".git`, `npm ci`, copy `.env.example` to `.env.local`, `npm run dev`.",
    ]),
]))

ANNEXURES.append(("Annexure E \u2013 Presentation outline (ProtoFest 2026)", [
    p("Slides of \u201cLIET Design Thinking Final Presentation \u2013 Team BusTrack\u201d, presented at ProtoFest 2026 and attached separately."),
    table(
        ["Slide", "Title", "Content"],
        [
            ["1", "Title", "Smart College Bus Tracking System; team, roll numbers, faculty mentor"],
            ["2", "Problem identification", "Problem statement, target users, background, existing challenges, evidence (10 interviews), empathy map"],
            ["3", "Proposed solution", "Overview, objectives, key features, how it addresses the problem"],
            ["4", "Design and architecture", "System architecture and workflow, modules and interactions, wireframe, block diagram"],
            ["5", "Prototype development", "Components, tools and technologies, development stages and challenges"],
            ["6", "Working demonstration", "Demonstration method, user journey, demo link bustrack-eight.vercel.app, status of features"],
            ["7", "Testing and validation", "Methodology, test cases and results, user feedback, changes made, known limitations"],
            ["8", "Innovation and uniqueness", "Novel aspects, advantages, comparison with calls/WhatsApp and general map apps"],
            ["9", "Impact and future scope", "Expected impact, SDGs 11, 9 and 4, scalability, roadmap, adoption"],
            ["10", "Conclusion", "Outcomes against the objectives, roadmap and the one-bus pilot recommendation"],
        ],
        widths=[0.6, 1.8, 3.9],
    ),
]))

ANNEXURES.append(("Annexure F \u2013 References", [
    numbered(REFERENCES),
]))
