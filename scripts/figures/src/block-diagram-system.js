window.FIGURE = {
  width: 1800,
  height: 1040,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      54,
      "BusTrack — system block diagram",
      "Browser clients talk to a Next.js application hosted on Vercel. The application uses Supabase for accounts, data, row-level security and realtime updates, and two public map services with no service guarantee. Route data comes from the published 2025–26 pickup list.",
      { maxChars: 175 },
    );

    // ---- Users ----
    const userOpts = { fill: C.slate50, stroke: C.ink };
    const student = L.titledBox(stage, 40, 175, 240, 120, "Student", [
      "Phone browser (Safari, Chrome)",
      "Picks a route and stop, reads",
      "estimates, alerts and bus details",
    ], userOpts);
    const driver = L.titledBox(stage, 40, 330, 240, 120, "Driver", [
      "Phone browser with device GPS",
      "Starts a trip, switches location",
      "sharing on and off",
    ], userOpts);
    const admin = L.titledBox(stage, 40, 485, 240, 120, "Administrator", [
      "Desktop browser",
      "Buses, routes, stops, driver",
      "assignments, trips, notifications",
    ], userOpts);

    // ---- Application container ----
    L.box(stage, 330, 130, 650, 660, { fill: C.brand50, stroke: C.brand, sw: 1.8, rx: 12 });
    L.text(stage, 350, 158, "Next.js 15 application (App Router, React 19, TypeScript) · hosted on Vercel", { size: 14.5, weight: 700, color: C.brandDark });

    const pub = L.titledBox(stage, 350, 175, 300, 105, "Public pages", [
      "/  homepage: routes, how it works,",
      "what is estimated, placeholder contacts",
      "No data behind the gate is shown here",
    ]);
    const auth = L.titledBox(stage, 660, 175, 300, 105, "Auth screens", [
      "/login, /signup, /auth/callback,",
      "/auth/set-password",
      "Email + password (confirmation on), Google",
    ]);
    const shell = L.titledBox(stage, 350, 300, 610, 150, "Signed-in app shell  (RequireAuth, role guard, bottom navigation)", [
      "Dashboard  ·  Track (Leaflet map, drag sheet)  ·  Routes & stops  ·  Notifications  ·  Bus details  ·  Profile",
      "Driver dashboard (trip controls, location sharing)  ·  Admin dashboard (data tables, forms)",
      "",
      "Numbers are always labelled: Simulated, Estimated, Inferred geometry, Last known position.",
    ], { bodySize: 12.5 });
    const client = L.titledBox(stage, 350, 470, 610, 140, "Client state and estimation  (runs in the browser)", [
      "AppProvider + reducer  ·  selectors  ·  localStorage cache (bustrack:app-state:v2)",
      "lib/eta: distance along the route ÷ speed  ·  lib/simulation: simulated bus tick when no driver is live",
      "lib/geo: haversine, corridor distance  ·  lib/location-sync: latest row per bus, age → live / last known / stale",
    ]);
    const handlers = L.titledBox(stage, 350, 630, 610, 140, "Route handlers  (server only, service-role key never reaches the browser)", [
      "/api/locations  GPS validation: role, assignment, trip, timestamp age, service area, verified corridor",
      "/api/trips  start / end  ·  /api/admin  buses, routes, stops, assignments, notifications, users",
      "/api/road-route  OSRM proxy with cache  ·  /api/config  reports whether the backend is configured",
    ], { fill: C.slate100 });

    // ---- Supabase container ----
    L.box(stage, 1060, 130, 400, 660, { fill: C.emerald50, stroke: C.emerald, sw: 1.8, rx: 12 });
    L.text(stage, 1080, 158, "Supabase (managed Postgres platform)", { size: 14.5, weight: 700, color: C.emerald });
    const sbAuth = L.titledBox(stage, 1080, 175, 360, 150, "Auth (GoTrue)", [
      "Email + password, confirmation email required",
      "Google OAuth provider",
      "JWT session held by the browser client",
      "handle_new_user trigger → profiles row, role student",
    ]);
    const realtime = L.titledBox(stage, 1080, 345, 360, 110, "Realtime", [
      "Postgres changes published for",
      "bus_locations and notifications",
      "WebSocket subscription from the client",
    ]);
    const pg = L.titledBox(stage, 1080, 485, 360, 285, "Postgres + row-level security", [
      "profiles · routes · stops · buses · trips",
      "bus_locations · delay_reports · notifications",
      "notification_reads",
      "",
      "RLS: students read; drivers write only their bus;",
      "admins manage. SQL functions re-check trip state",
      "under row locks before a location is stored.",
      "",
      "5 migrations in supabase/migrations/, seed.sql",
    ]);
    L.arrow(stage, [[1260, 485], [1260, 455]], { stroke: C.emerald, color: "emerald", sw: 1.4 });
    L.text(stage, 1270, 474, "change feed", { size: 10.5, color: C.muted });

    // ---- Right column: identity and mail providers, legend ----
    const extOpts = { fill: C.amber50, stroke: C.amber, titleColor: C.amber };
    const google = L.titledBox(stage, 1520, 175, 240, 70, "Google OAuth", ["Optional sign-in provider"], extOpts);
    const brevo = L.titledBox(stage, 1520, 265, 240, 70, "Brevo SMTP relay", ["Confirmation and reset mail"], extOpts);

    L.text(stage, 1520, 420, "Legend", { size: 13, weight: 700 });
    L.legend(stage, 1520, 448, [
      { label: "HTTPS request / response", stroke: C.ink },
      { label: "Realtime push (WebSocket)", stroke: C.emerald, color: "emerald", dash: "6 4" },
      { label: "Build-time or one-time data", stroke: C.violet, color: "violet", dash: "2 4" },
      { swatch: C.white, stroke: C.ink, label: "Runs in the browser" },
      { swatch: C.slate100, stroke: C.ink, label: "Runs on the server" },
      { swatch: C.emerald50, stroke: C.emerald, label: "Managed by Supabase" },
      { swatch: C.amber50, stroke: C.amber, label: "External, no service guarantee" },
      { swatch: C.violet50, stroke: C.violet, label: "Static route data" },
    ]);

    // ---- Bottom row: map services and route data ----
    const osm = L.titledBox(stage, 40, 840, 250, 95, "OpenStreetMap tiles", [
      "Fetched by the browser",
      "Schematic fallback when tiles fail",
    ], extOpts);
    const osrm = L.titledBox(stage, 620, 840, 250, 95, "OSRM public router", [
      "Road geometry between stops,",
      "labelled “Inferred geometry”",
    ], extOpts);
    const data = L.titledBox(stage, 1060, 840, 400, 95, "Route data: published pickup list 2025–26", [
      "data/lords-routes-2025-26.json → data/routes.ts (bundled, 16 routes, 154 stops)",
      "scripts/generate_seed.py → supabase/seed.sql (applied once)",
    ], { fill: C.violet50, stroke: C.violet, titleColor: C.violet, bodySize: 11.5 });

    // ---- Connections ----
    // users → application
    L.arrow(stage, [[student.right, student.cy], [330, student.cy]], { label: "HTTPS" });
    L.arrow(stage, [[driver.right, driver.cy], [330, driver.cy]], { label: "HTTPS" });
    L.arrow(stage, [[admin.right, admin.cy], [330, admin.cy]], { label: "HTTPS" });

    // auth screens ↔ Supabase Auth
    L.arrow(stage, [[auth.right, 228], [sbAuth.x, 228]], { head: "both", label: ["sign in, sign up,", "password reset"] });
    // client ↔ postgres (anon key, RLS)
    L.arrow(stage, [[client.right, 545], [pg.x, 545]], { head: "both", label: ["anon key + user JWT", "reads filtered by RLS"] });
    // realtime → client (dashed)
    L.arrow(stage, [[realtime.x, 420], [1020, 420], [1020, 500], [client.right, 500]], {
      stroke: C.emerald,
      color: "emerald",
      dash: "6 4",
      label: "push",
      labelAt: 0.5,
    });
    // handlers → postgres (service role)
    L.arrow(stage, [[handlers.right, 705], [pg.x, 705]], { head: "both", label: ["service-role key,", "server only"] });
    // Supabase Auth ↔ Google / Brevo
    L.arrow(stage, [[sbAuth.right, 210], [google.x, 210]], { head: "both", stroke: C.amber, color: "amber", label: "OAuth redirect" });
    L.arrow(stage, [[sbAuth.right, 300], [brevo.x, 300]], { stroke: C.amber, color: "amber", label: "SMTP" });
    // client → OSM tiles, handlers → OSRM
    L.arrow(stage, [[client.x, 585], [310, 585], [310, 887], [osm.right, 887]], { stroke: C.amber, color: "amber" });
    L.text(stage, 302, 745, "tile requests", { size: 11.5, color: C.muted, anchor: "end", weight: 500 });
    L.arrow(stage, [[745, handlers.bottom], [745, osrm.y]], { stroke: C.amber, color: "amber", label: "route requests", labelOffset: -4 });
    // data → postgres (seed) and → app bundle
    L.arrow(stage, [[1260, data.y], [1260, pg.bottom]], { stroke: C.violet, color: "violet", dash: "2 4", label: "seed.sql", labelOffset: 0 });
    L.arrow(stage, [[data.x, 887], [940, 887], [940, 790]], { stroke: C.violet, color: "violet", dash: "2 4", label: "bundled catalogue" });

    L.footer(stage, this.width, this.height, "BusTrack · docs/figures/block-diagram-system · generated by scripts/figures/render.cjs");
  },
};
