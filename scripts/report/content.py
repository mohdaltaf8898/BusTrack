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
        "also carries the expected impact, the roadmap and the conclusion."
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
        "Conducted interviews with ten college bus users using a short interview guide (route and stop, how they decide when to leave, how they learn about delays, what they would change).",
        "Observed behaviour at pickup points in the morning: how early students arrive, what they do while waiting and how they exchange information.",
        "Interacted with stakeholders beyond the riders: the team's own experience as passengers and the constraints the transport office and drivers work under.",
        "Collected opinions, experiences and suggestions, transcribed the recurring phrases and prepared an empathy map from them (Figure 2.1).",
    ]),
    h2("2.3 Information Collected"),
    h3("User requirements and expectations"),
    bullets([
        "Know where the bus is now, before leaving home and while standing at the stop.",
        "An arrival time for *my* stop, not a general status for the whole route.",
        "To be told about delays, breakdowns and route changes without having to ask; nothing to pay and nothing complicated to install.",
    ]),
    h3("Problems faced by users"),
    bullets([
        "Long waiting at the stop in heat, rain and peak-hour traffic because students leave early to be safe.",
        "Uncertainty about whether the bus has already left, is delayed or has broken down; late arrival at the first class on delayed days.",
        "Repeated calls and messages to friends on the bus, which also disturb the friends.",
    ]),
    h3("Existing challenges and limitations"),
    bullets([
        "The published timetable (2025\u201326) is static; it cannot express \u201clate today\u201d.",
        "There is no tracking device or application on the buses, and general map applications do not know the college routes or stops.",
        "WhatsApp groups mix chat with genuine updates, and the transport office handles queries by telephone, one at a time.",
    ]),
    h3("User preferences and experiences"),
    bullets([
        "Users already have smartphones with mobile data and are comfortable with map applications for cabs and food delivery; they expect the same clarity for the bus.",
        "They prefer a glanceable number (\u201c8 min\u201d) over a map they have to interpret, but want the map available when the number looks wrong, and they want to know how fresh the information is before they act on it.",
    ]),
    h3("Suggestions for improvement"),
    bullets([
        "Show the live position of the bus and an estimated arrival time for each stop.",
        "Send one alert to everyone on the route when the bus is delayed or diverted.",
        "Keep the last known position visible when the network drops, and give the transport office a single view of all buses.",
    ]),
    figure(f"{FIG}/dt-empathy-map.png", "Empathy map of the college bus user prepared from the ten interviews and the observations at stops.", width=5.6),
    h2("2.4 Outcome of Empathize Phase"),
    p(
        "The Empathize phase established that the problem is not the bus timings themselves but the absence of "
        "information about them. Users do not ask for faster buses; they ask to know. The two quotations that "
        "recur in the interviews, \u201cI don\u2019t know when the bus will arrive\u201d and \u201cI have to call friends "
        "for updates\u201d, became the anchor of the empathy map and of the problem statement in the next phase. The "
        "phase also surfaced a requirement that shaped the whole prototype: an estimate is only useful if the user can "
        "tell how fresh and how reliable it is."
    ),
    evidence("Evidence to be attached: interview guide and observation record, empathy map (Figure 2.1), and photographs of the interview sessions (team activity file)."),
]))

# 3 ------------------------------------------------------------------------
CHAPTERS.append(("Define Phase", [
    h2("3.1 Objective"),
    p("To analyse the information collected during the Empathize phase and identify the core problem that needs to be addressed."),
    h2("3.2 Activities Performed (As Applicable)"),
    bullets([
        "Analysed the interview transcripts and observation notes, grouped the statements by theme and ranked the problems by how many users raised them and how strongly (Table 3.1).",
        "Categorised the causes into people, process, technology and environment and prepared a cause-and-effect (fishbone) diagram (Figure 3.1), tracing each symptom back to its root cause with repeated \u201cwhy\u201d questions.",
        "Wrote a clear and specific problem statement and framed How-Might-We (HMW) questions to guide the Ideate phase.",
    ]),
    table(
        ["Observation from the Empathize phase", "Category", "Priority"],
        [
            ["Students do not know whether the bus is on time, late or already gone", "Information", "High"],
            ["Updates come from calls and WhatsApp messages to friends on the bus", "Process", "High"],
            ["Published timetable cannot reflect traffic, breakdowns or diversions", "Process", "High"],
            ["Long waiting at the stop; students leave home early to be safe", "Experience", "High"],
            ["No single view of all buses for the transport office; no alert channel that reaches every student on a route", "Operations", "Medium"],
            ["Distrust of any estimate whose freshness is not shown", "Trust", "Medium"],
        ],
        widths=[4.0, 1.3, 1.0],
        caption="Problems identified from the interviews, categorised and prioritised.",
    ),
    figure(f"{FIG}/dt-root-cause.png", "Cause-and-effect analysis of the waiting problem, with the three root causes and the How-Might-We questions derived from them.", width=6.0),
    p(
        "**Root causes:** (1) there is no shared, live source of the bus position, so everyone guesses from the "
        "timetable or from calls; (2) there is no arrival estimate per stop, so even a known position does not answer "
        "\u201cwhen should I leave?\u201d; (3) there is no channel that reaches every student on a route at the same "
        "moment, so delays spread one message at a time, if at all."
    ),
    h2("3.3 Problem Statement"),
    p("**Identified problem:** Students who depend on the college bus have no reliable information about where the bus is or when it will reach their stop."),
    p(
        "**Problem statement:** College students who travel by the LIET buses do not know the live location or the "
        "expected arrival time of their bus, so they wait at the stop without knowing whether it is on time or "
        "delayed, rely on calls and WhatsApp messages to friends, and sometimes reach college late. They need a "
        "trustworthy, no-cost way to see where the bus is, how long it will take to reach their stop, and to be told "
        "immediately when something changes."
    ),
    p(
        "**How Might We questions:** How might we show students where their bus is before they leave home? How might we "
        "give a trustworthy arrival estimate for each individual stop? How might we tell every student on a route "
        "about a delay at the same moment? How might we do all of this without new hardware and without cost to the students?"
    ),
    h2("3.4 Outcome of Define Phase"),
    p(
        "The Define phase converted a vague complaint (\u201cthe bus is always late\u201d) into a precise information "
        "problem with three root causes and four HMW questions. It also set two constraints that later decided "
        "between ideas: the solution must be free for students, and it must be honest about the freshness of its data."
    ),
    evidence("Evidence to be attached: problem analysis (Table 3.1), root-cause analysis (Figure 3.1), problem statement and HMW questions (Section 3.3)."),
]))

# 4 ------------------------------------------------------------------------
CHAPTERS.append(("Ideate Phase", [
    h2("4.1 Objective"),
    p("To generate multiple creative, innovative and feasible solutions to address the identified problem."),
    h2("4.2 Activities Performed (As Applicable)"),
    bullets([
        "Conducted brainstorming sessions in the team, first without constraints and then focused on the HMW questions; each member wrote ideas on separate sheets before they were combined as a group.",
        "Prepared a mind map of the alternatives, including non-software ones, around the central question.",
        "Evaluated each idea on feasibility, usability, cost and impact using a scoring matrix (Table 4.1) and shortlisted the most suitable combination.",
    ]),
    h2("4.3 Ideas Generated"),
    numbered([
        "**Dedicated GPS tracker on every bus.** An ESP32 microcontroller with a GPS receiver and a GSM modem fixed in each bus. Most accurate and independent of the driver, but each unit needs a SIM card, power wiring and maintenance across the fleet.",
        "**The driver's phone shares its location.** While a trip is active, the driver's smartphone reports its GPS position through the browser. No new hardware, but it depends on the driver's consent and on a clear way to start and stop sharing.",
        "**The driver posts updates on WhatsApp at each stop.** Zero cost and familiar, but manual, inconsistent and unsafe while driving.",
        "**Students on the bus share their location.** Works even when the driver forgets, but raises privacy concerns and fails on nearly empty buses.",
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
    evidence("Evidence to be attached: idea evaluation matrix (Table 4.1), mind map and brainstorming sheets (team activity file)."),
]))

# 5 ------------------------------------------------------------------------
CHAPTERS.append(("Co-Create Phase", [
    h2("5.1 Objective"),
    p("To collaboratively develop and refine the selected idea by involving team members, users and relevant stakeholders."),
    h2("5.2 Activities Performed (As Applicable)"),
    bullets([
        "Held team discussions to split the selected idea into screens, data and backend responsibilities.",
        "Walked users through sketches of the proposed screens and collected their reactions.",
        "Discussed the proposal with the faculty mentor, who stressed honesty about data quality and the privacy of driver locations.",
        "Considered the constraints of the transport office and drivers: consent to location sharing, a simple start/stop control, and no extra device to carry.",
        "Discussed feasibility (what could be built in the semester, what needs college approval, what would wait), then combined and refined the ideas and finalised the key features.",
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
            ["Sign-in with email/password or Google; student, driver and admin roles; source labels on every value (Live, Last known, Stale, Simulated, Estimated)", "Only authorised people share or manage; trust", "Working; roles granted by an administrator"],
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
    evidence("Evidence to be attached: stakeholder table (Table 5.1), finalised feature list (Table 5.2), screen sketches and team discussion notes (activity file)."),
]))

# 6 ------------------------------------------------------------------------
CHAPTERS.append(("Prototype Phase", [
    h2("6.1 Objective"),
    p("To convert the selected idea into a working representation that demonstrates the proposed solution and can be put in front of users."),
    h2("6.2 Activities Performed (As Applicable)"),
    bullets([
        "Prepared initial sketches and low-fidelity wireframes of every screen (Figure 6.1) and a block diagram of the application and its services (Figure 6.2).",
        "Identified the resources and tools: a free hosting tier, a free database and authentication service, open map data, and the team's own laptops and phones.",
        "Transcribed the 2025\u201326 route document into structured data: 16 routes and 154 stops, with map positions for 117 stops and the remaining 37 marked as pending.",
        "Developed the prototype iteratively: static route browser first, then the estimate engine and map, then accounts and roles, then the driver and administration screens; wrote automated tests alongside the code.",
    ]),
    h3("Initial sketches and design layouts"),
    figure(f"{FIG}/wireframe-student-flow.png", "Low-fidelity wireframes of the student flow: public homepage, sign-in, student home, Track and Routes screens at phone width.", width=6.2),
    h3("System design"),
    figure(f"{FIG}/block-diagram-system.png", "System block diagram: browser clients, the Next.js application on Vercel, Supabase (Auth, Postgres with row-level security, Realtime), the public map services and the route data pipeline.", width=6.2),
    h2("6.3 Tools and Technologies Used"),
    table(
        ["Layer", "Considered during ideation", "Used in the prototype", "Reason for the choice"],
        [
            ["Front end", "HTML/CSS/JavaScript, React", "Next.js 15, React 19, TypeScript, Tailwind CSS", "One framework for pages and API routes; type safety; mobile-first styling"],
            ["Maps", "Google Maps Platform", "Leaflet with OpenStreetMap tiles; public OSRM server for road-aligned routes", "No billing account needed; open data"],
            ["Backend and realtime data", "Node.js or Python server, Firebase", "Supabase: Auth, PostgreSQL with row-level security, Realtime; Next.js API routes for validation", "SQL with row-level security fits roles and privacy; free tier; realtime built in"],
            ["Hosting", "\u2014", "Vercel (bustrack-eight.vercel.app)", "Free tier, HTTPS by default (needed for browser geolocation)"],
            ["Location source", "GPS-enabled smartphone or device", "Browser Geolocation API on the driver's phone", "No hardware; HTTPS and user permission enforce consent"],
            ["Testing", "Manual testing", "Vitest with Testing Library (137 tests), PGlite for SQL migrations, headless Chromium for layout checks", "Repeatable checks on every change"],
        ],
        widths=[1.0, 1.4, 2.1, 1.8],
        caption="Tools and technologies: what the team considered and what the prototype uses.",
    ),
    h2("6.4 Prototype Description"),
    p(
        "**Architecture.** BusTrack is a single Next.js application. Pages run in the student's, driver's or administrator's browser; "
        "server-side API routes (`/api/config`, `/api/locations`, `/api/trips`, `/api/admin`, `/api/road-route`) "
        "validate every privileged action with the caller's Supabase session and perform the database writes with a "
        "server-only key. Supabase provides authentication (email and password, with Google sign-in), a "
        "PostgreSQL database whose nine tables (routes, stops, buses, trips, bus_locations, delay_reports, "
        "notifications, notification_reads, profiles) are all protected by row-level security, and Realtime "
        "channels that push new bus positions and notifications to connected browsers. Map tiles come from "
        "OpenStreetMap and road-aligned route geometry from the public OSRM server, with a labelled straight-line "
        "or schematic fallback when either is unavailable."
    ),
    p(
        "**Data.** The route catalogue is a transcription of the college's 2025\u201326 route document: 16 morning routes, 154 "
        "stops and their published pickup times. Map positions were resolved for 117 stops from nearby TGSRTC stops "
        "and OpenStreetMap landmarks; the remaining 37 are shown as \u201cNo map position\u201d rather than guessed, and "
        "no estimate is produced for them. Vehicles are placeholders (`SIM-01` onwards) until the transport office "
        "registers real buses."
    ),
    p(
        "**Arrival estimates and the honesty rule.** The estimate engine works from a position, the route geometry and an average speed reduced "
        "for simulated traffic. When an authorised driver is sharing GPS, the position is the latest accepted reading; "
        "otherwise the application moves a simulated vehicle along the displayed geometry so that every screen can be "
        "exercised. Whatever the source, the screen says so: **Live \u00b7 14 s ago**, **Last known position**, "
        "**Stale**, **Simulated data** or **Estimated**. The application never presents a simulated position as a real one."
    ),
    p(
        "**Privacy and security.** A driver's location is requested from the browser only after the driver has started a trip and switched "
        "sharing on, and it stops the moment either is undone. Each reading posted to `/api/locations` passes eight "
        "checks in series before it is stored: rate limit, valid session, driver role, assignment to the bus, an "
        "active trip with sharing enabled, a timestamp younger than the configured maximum age, coordinates inside "
        "Hyderabad, and distance from the verified route corridor. Student pages never read the driver's phone; they "
        "receive positions from the database, and the server re-reads the real role on every request."
    ),
    p(
        "**Development stages and challenges.** The prototype grew in five stages: route catalogue, map and estimates, accounts and roles, "
        "driver and administration flows, and hardening. The main challenges were ambiguous entries in the source route "
        "document (kept as unknowns, not guessed), public map and routing servers that can be unavailable (labelled "
        "fallbacks were added), confirmation e-mails that need a custom SMTP provider, keeping all authorisation on the "
        "server so that a browser cannot fake a role, and the fact that real GPS cannot be enabled until the transport "
        "office verifies route corridors. The dedicated on-bus tracker (idea 1) was studied at the component level "
        "(ESP32, GPS receiver, GSM modem) but not built; it remains the roadmap option for buses whose drivers cannot share a phone."
    ),
    h2("6.5 Outcome of Prototype Phase (Photographs)"),
    p(
        "The outcome is a deployed, sign-in protected web application at bustrack-eight.vercel.app with all student, "
        "driver and administrator screens working on the college's real route data. Vehicle positions are simulated "
        "and labelled as such until an authorised driver shares GPS on a verified route; the code path for live GPS "
        "exists and is tested with mocked devices, but has not been exercised with a real bus. The screenshots below "
        "were captured from the production build."
    ),
    figure_row([
        (f"{SHOT}/home-390.png", "Public homepage"),
        (f"{SHOT}/login-390.png", "Sign in"),
        (f"{SHOT}/signup-390.png", "Student sign-up"),
    ], "Public screens of the prototype at phone width: homepage, sign-in and sign-up.", height=3.6),
    figure_row([
        (f"{SHOT}/dashboard-390.png", "Student home"),
        (f"{SHOT}/track-390.png", "Track bus (schematic fallback)"),
        (f"{SHOT}/routes-390.png", "Routes and stops"),
    ], "Student screens: home with the arrival estimate and its source label, Track with the route schematic shown when map tiles are unavailable, and the route browser.", height=3.6),
    figure_row([
        (f"{SHOT}/notifications-390.png", "Route alerts"),
        (f"{SHOT}/bus-details-390.png", "Bus and service details"),
        (f"{SHOT}/profile-390.png", "Profile"),
    ], "Student screens: alert centre, bus and service details, and the profile page.", height=3.6),
    figure_row([
        (f"{SHOT}/driver-390.png", "Driver dashboard"),
    ], "Driver dashboard: assigned bus and route, trip controls and the location-sharing switch. The yellow panel states that the real GPS path depends on configuration and an authorised account.", height=3.6),
    figure(f"{SHOT}/admin-1280.png", "Administration workspace on a desktop: counts of routes, buses, stops and active trips, the route health snapshot and the backend and authorisation panel. Telemetry is labelled as simulated.", width=6.0),
    evidence("Evidence to be attached: wireframes (Figure 6.1), block diagram (Figure 6.2), screenshots (Figures 6.3\u20136.7), source code repository (github.com/mohdaltaf8898/BusTrack) and live deployment (bustrack-eight.vercel.app)."),
]))

# 7 ------------------------------------------------------------------------
CHAPTERS.append(("Test Phase", [
    h2("7.1 Objective"),
    p("To evaluate the developed prototype by allowing users to interact with it and identify its strengths, limitations and areas requiring improvement."),
    h2("7.2 Activities Performed (As Applicable)"),
    bullets([
        "Demonstrated the prototype to the students interviewed in the Empathize phase and to classmates, on their own phones, with simulated bus positions.",
        "Conducted usability testing along the user journey: open the application and select the route, see the bus on the map, read the estimate and next stop, receive a delay alert; observed where users hesitated.",
        "Collected suggestions and feedback with a short feedback form (five-point ratings and open questions).",
        "Ran the automated test suite (27 Vitest files, 137 tests covering route data, the estimate engine, routing fallbacks, interface flows, authentication, GPS validation and the SQL migrations), the production build and the browser layout checks on every change.",
    ]),
    h2("7.3 Testing Observations"),
    table(
        ["Test case", "Expected", "Result"],
        [
            ["Open the home screen after selecting a route and stop", "Arrival estimate, distance and last-update time appear with a source label", "Shown (simulated data, labelled)"],
            ["Map bus location", "Bus appears on the map on the route line", "Shown (simulated); schematic fallback when tiles unavailable"],
            ["Check ETA for a stop with no map position", "No invented estimate; stop marked as pending", "\u201cNo map position\u201d shown, no estimate"],
            ["Offline view", "Last known position retained with its age", "Cached in browser; \u201cLast known position\u201d label"],
            ["Trigger a delay", "Alert appears in the alert centre and the badge count rises", "Shown"],
            ["Student opens the driver or admin page", "Access refused by role", "Refused on the client and the server"],
            ["Driver posts a GPS reading on an unverified route", "Server rejects the reading", "409 ROUTE_NOT_VERIFIED returned"],
            ["Layout at 320, 375, 390, 430, 768 and 1440 px", "No horizontal overflow, readable text", "Passed in headless Chromium"],
        ],
        widths=[2.3, 2.2, 1.8],
        caption="Test cases executed on the prototype.",
    ),
    table(
        ["S.No.", "Testing Parameter", "Observation"],
        [
            ["1", "Functionality", "All student, driver and administrator flows worked on the real route data. Positions and estimates were simulated and labelled; the live GPS path was exercised only with mocked devices."],
            ["2", "Usability", "Users could select a route and stop and read the estimate on their own phones. Their feedback asked for arrival estimates that are easy to understand and for clarity about how fresh a position is; the labels were revised accordingly."],
            ["3", "Accessibility", "Body text no smaller than 12 px, contrast checked, every gesture has a button or keyboard equivalent, and animation is removed under the system's reduce-motion setting. Not yet tested with a screen reader."],
            ["4", "Efficiency", "Pages load as static content with a shared bundle of about 100 kB; the route catalogue is available offline; estimates recompute locally without a server round trip."],
            ["5", "User satisfaction", "Feedback concentrated on two requests: accurate location updates and easy-to-understand estimates. Satisfaction with the concept was conditional on positions becoming live, which depends on drivers sharing GPS."],
        ],
        widths=[0.6, 1.4, 4.3],
        caption="Testing observations against the parameters prescribed in the report format.",
    ),
    h2("7.4 Issues Identified"),
    bullets([
        "Users wanted to know how old a position was; the \u201clast known\u201d state needed its own label and age, and a simulated estimate could be mistaken for a live one when the label was small.",
        "GPS accuracy will vary by phone and by street, and the application needs an internet connection; without it, only the last known position and the published times are available.",
        "Live positions require authorised driver accounts and verified route corridors, which only the transport office can provide.",
        "No SMS, WhatsApp or push provider is configured; alerts currently reach only users with the application open or with browser notifications allowed.",
    ]),
    h2("7.5 Outcome of Test Phase"),
    p(
        "Testing confirmed the core flows and the honesty labels, and produced a short, concrete list of changes. "
        "The most important finding was not a defect but a dependency: the value users want most, accurate live "
        "positions, cannot be delivered by the team alone and requires the transport office to onboard drivers."
    ),
    evidence("Evidence to be attached: test cases (Table 7.1), testing observations (Table 7.2), automated test output and completed feedback forms (team activity file)."),
]))

# 8 ------------------------------------------------------------------------
CHAPTERS.append(("Validate Phase", [
    h2("8.1 Objective"),
    p("To verify whether the developed solution addresses the identified problem and satisfies the needs and expectations of users."),
    h2("8.2 Activities Performed (As Applicable)"),
    bullets([
        "Presented the refined prototype, with the changes from the Test phase, to the same users and collected their responses and remaining suggestions.",
        "Evaluated the solution against the requirements recorded in the Empathize phase and the HMW questions from the Define phase.",
        "Verified the effectiveness of the solution for the parts that can be verified without live GPS, stated clearly which parts cannot yet be verified, and incorporated the necessary modifications.",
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
        "Made the data-source label part of the estimate itself (**Simulated data**, **Estimated**, **Live \u00b7 n s ago**) instead of a footnote, and kept the published timetable visible beside the estimate as the official reference.",
        "Documented the authorised driver-device set-up (accounts, bus assignment, verified route corridor) as the next step for live GPS, so that the transport office knows exactly what is needed.",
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
    evidence("Evidence to be attached: validation table (Table 8.1), revised prototype (screenshots in Chapter 6 and the live deployment), user feedback forms (team activity file)."),
]))

# 9 ------------------------------------------------------------------------
CHAPTERS.append(("Communication Phase", [
    h2("9.1 Objective"),
    p("To effectively communicate the problem identified, the design process, the proposed solution, the prototype and the project outcomes to users, stakeholders and evaluators."),
    h2("9.2 Activities Performed (As Applicable)"),
    bullets([
        "Prepared a ten-slide project presentation for ProtoFest 2026 covering problem identification, the proposed solution, design and architecture, prototype development, the working demonstration, testing and validation, innovation, impact and future scope.",
        "Developed a storyboard that explains a student's morning with and without BusTrack.",
        "Demonstrated the prototype live from bustrack-eight.vercel.app: a student picks a route and stop and sees the estimate, the bus on the map and the alerts.",
        "Presented the problem statement, the empathy map, the selected solution, the testing and validation process and the known limitations, and answered questions in a group discussion.",
    ]),
    h2("9.3 Communication Methods Used"),
    bullets([
        "PowerPoint presentation (ProtoFest 2026, ten slides) and storyboard presentation.",
        "Live prototype demonstration on phones and on the projector, with the public URL and a QR code.",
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
    p(
        "**Expected impact.** Students: less waiting at the stop, better planning of the morning, fewer late arrivals. "
        "College: fewer timing queries to the transport office and a single view for monitoring routes. Community: a "
        "more dependable shared bus encourages students to leave private vehicles at home (SDG 11)."
    ),
    p(
        "**Innovation and uniqueness.** Built specifically for college transport (real routes, real stops, published times "
        "and the roles the transport office actually has); live location, arrival estimate per stop and alerts in one "
        "place, with the source of every number stated; pilot-ready with no new hardware. Calls and WhatsApp give no "
        "position and need manual updates, and general map applications do not know college routes or stops; BusTrack "
        "provides both without manual updates."
    ),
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
    p(
        "**Conclusion.** Team BusTrack took a problem every bus user knows, waiting for a college bus without information, through "
        "all phases of the design-thinking process. Interviews with ten users showed that the problem is one of "
        "information rather than of timing; the Define phase traced it to three root causes; ideation compared six "
        "alternatives and chose a web application fed by the driver's phone; co-creation added the honesty labels and "
        "the administration view; and the prototype was built, deployed, tested and validated with users. The "
        "objectives set in Chapter 1 were achieved to the extent that a student team can achieve them without the "
        "transport office's participation: the prototype shows the bus position, gives an arrival estimate per stop "
        "and sends alerts, on the college's real routes, and is honest about the fact that its positions are simulated "
        "until a driver shares GPS. The next step is a one-bus pilot."
    ),
    evidence("Evidence to be attached: presentation slides, storyboard, demonstration link and QR code, this report."),
]))
