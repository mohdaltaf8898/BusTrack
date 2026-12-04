window.FIGURE = {
  width: 1800,
  height: 1000,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      54,
      "BusTrack — live-tracking data path (the system's signal circuit)",
      "How a driver's position travels to a student's screen. The server behaves like switches in series: every check must close before a report is stored. The student app then picks a source, estimates an arrival and writes the provenance next to the number. When no driver is live, the screen says Simulated.",
      { maxChars: 185 },
    );

    // ---- Row 1: source → gate → store ----
    const phone = L.titledBox(stage, 40, 150, 300, 200, "Driver's phone (signed in as driver)", [
      "GPS receiver → navigator.geolocation",
      ".watchPosition(), started only after",
      "Start trip and Share location = on",
      "",
      "POST /api/locations every few seconds",
      "{ busId, tripId, lat, lng, accuracy,",
      "  recordedAt } + Bearer <Supabase JWT>",
    ], { fill: C.slate50 });

    L.box(stage, 390, 130, 1000, 250, { fill: C.slate50, stroke: C.ink, sw: 1.6, rx: 12 });
    L.text(stage, 410, 158, "Server gate — app/api/locations + lib/server. Every switch must be closed; any open switch returns 4xx and nothing is stored.", {
      size: 13.5,
      weight: 700,
    });

    const store = L.titledBox(stage, 1430, 190, 330, 120, "Store (SQL function, Postgres)", [
      "select … from trips where id = $1 for update",
      "re-check: trip active, sharing on, same bus",
      "insert into bus_locations",
    ], { fill: C.emerald50, stroke: C.emerald, titleColor: C.emerald });

    // main wire with series switches
    const wireY = 250;
    L.arrow(stage, [[phone.right, wireY], [store.x, wireY]], { sw: 2.2 });
    L.text(stage, 365, wireY - 10, "POST", { size: 10.5, color: C.muted, anchor: "middle", weight: 600 });

    const checks = [
      ["1  Rate limit", "per caller (in-memory)"],
      ["2  JWT verified", "with the service-role client"],
      ["3  profiles.role", "= driver"],
      ["4  Driver assigned", "to this bus (buses.driver_id)"],
      ["5  Trip active", "and sharing switched on"],
      ["6  recordedAt fresh", "(≤ MAX_LOCATION_AGE_SECONDS)"],
      ["7  Valid coordinates", "inside the Hyderabad service area"],
      ["8  Within the verified", "route corridor (inferred ≠ verified)"],
    ];
    checks.forEach((lines, i) => {
      const x = 430 + i * 115;
      const above = i % 2 === 0;
      const g = L.group(stage);
      L.el("rect", { x: x - 3, y: wireY - 8, width: 44, height: 16, fill: C.slate50 }, g);
      L.el("path", { d: `M ${x} ${wireY} L ${x + 34} ${wireY - 9}`, stroke: C.ink, "stroke-width": 2.2, "stroke-linecap": "round" }, g);
      L.el("circle", { cx: x, cy: wireY, r: 3.4, fill: C.white, stroke: C.ink, "stroke-width": 1.8 }, g);
      L.el("circle", { cx: x + 38, cy: wireY, r: 3.4, fill: C.white, stroke: C.ink, "stroke-width": 1.8 }, g);
      const ty = above ? wireY - 34 : wireY + 30;
      L.el("path", { d: `M ${x + 19} ${above ? wireY - 14 : wireY + 8} L ${x + 19} ${above ? wireY - 22 : wireY + 16}`, stroke: C.faint, "stroke-width": 1 }, g);
      L.text(g, x + 19, ty, [lines[0], lines[1]], { size: 10.8, anchor: "middle", color: C.ink, weight: 500, lineHeight: 1.25 });
    });
    L.text(stage, 1390 - 16, 365, "closed = check passed", { size: 10.5, color: C.muted, anchor: "end", italic: true });

    // ---- Row 2: fan-out to the student ----
    const table = L.titledBox(stage, 1430, 450, 330, 110, "bus_locations (Postgres table)", [
      "one row per accepted report: bus, trip,",
      "lat, lng, accuracy, recorded_at",
      "RLS: students may read, never write",
    ], { fill: C.emerald50, stroke: C.emerald, titleColor: C.emerald });
    L.arrow(stage, [[store.cx, store.bottom], [table.cx, table.y]], { stroke: C.emerald, color: "emerald", label: "insert", labelSide: "left" });

    const realtime = L.titledBox(stage, 1060, 450, 300, 110, "Supabase Realtime", [
      "change feed for bus_locations",
      "delivered over a WebSocket to",
      "signed-in clients that subscribed",
    ], { fill: C.emerald50, stroke: C.emerald, titleColor: C.emerald });
    L.arrow(stage, [[table.x, 505], [realtime.right, 505]], { stroke: C.emerald, color: "emerald", dash: "6 4", label: "publication" });

    const sync = L.titledBox(stage, 660, 450, 340, 110, "Student app — lib/location-sync", [
      "keeps the latest row per bus",
      "age = now − recorded_at  →  Live (fresh),",
      "Last known position (older), Stale (too old)",
    ]);
    L.arrow(stage, [[realtime.x, 505], [sync.right, 505]], { stroke: C.emerald, color: "emerald", dash: "6 4", label: "push" });

    const eta = L.titledBox(stage, 300, 450, 230, 110, "ETA engine — lib/eta", [
      "project the position onto the",
      "route geometry; remaining",
      "distance ÷ speed → minutes",
    ]);

    const screen = L.titledBox(stage, 40, 450, 220, 110, "Screen (Dashboard, Track)", [
      "minutes to your stop, distance,",
      "last update, map marker, sheet",
      "— each with its source label",
    ], { fill: C.brand50, stroke: C.brand, titleColor: C.brandDark });
    L.arrow(stage, [[eta.x, 505], [screen.right, 505]], { label: "Estimated", labelOffset: -12 });

    // ---- Row 3: simulated fallback, labels, rules ----
    const sim = L.titledBox(stage, 660, 720, 340, 110, "Simulated bus — lib/simulation (browser)", [
      "runs when no live row exists for the",
      "selected route; moves a bus along the route",
      "at a plausible speed; source = simulated",
    ], { fill: C.violet50, stroke: C.violet, titleColor: C.violet });

    // source selector (changeover switch) between sync/sim and the ETA engine
    const pivot = [560, 505];
    const inLive = [636, 480];
    const inSim = [636, 530];
    L.wire(stage, [[sync.x, 480], inLive]);
    L.wire(stage, [[sim.x, 760], [620, 760], [620, 530], inSim], { stroke: C.violet, dash: "8 4" });
    L.wire(stage, [pivot, [eta.right, 505]]);
    L.el("path", { d: `M ${pivot[0]} ${pivot[1]} L ${inLive[0] - 4} ${inLive[1] + 2}`, stroke: C.ink, "stroke-width": 2.2, "stroke-linecap": "round" }, stage);
    L.junction(stage, pivot[0], pivot[1]);
    L.el("circle", { cx: inLive[0], cy: inLive[1], r: 3.4, fill: C.white, stroke: C.ink, "stroke-width": 1.8 }, stage);
    L.el("circle", { cx: inSim[0], cy: inSim[1], r: 3.4, fill: C.white, stroke: C.violet, "stroke-width": 1.8 }, stage);
    L.text(stage, 598, 466, "live or last known", { size: 10.5, anchor: "middle", color: C.muted, weight: 500 });
    L.text(stage, 612, 537, "simulated", { size: 10.5, anchor: "end", color: C.violet, weight: 500 });
    L.text(stage, 415, 600, ["Source selector: a fresh enough live row wins;", "otherwise the simulated bus is used"], {
      size: 10.8,
      anchor: "middle",
      color: C.muted,
      lineHeight: 1.25,
    });

    // provenance labels the student sees
    const labelsBox = L.titledBox(stage, 40, 720, 490, 110, "Labels the student sees (written next to the number, never implied)", [], { fill: C.brand50, stroke: C.brand, titleColor: C.brandDark, titleSize: 13.5 });
    const chips = [
      ["Live · 10 s ago", C.emerald50, C.emerald],
      ["Last known position · 2 min ago", C.amber50, C.amber],
      ["Stale", C.red50, C.red],
      ["Simulated", C.violet50, C.violet],
      ["Estimated", C.white, C.muted],
      ["Inferred geometry", C.white, C.muted],
    ];
    let cx = 56;
    let cy = 770;
    chips.forEach(([label, fill, color]) => {
      const w = Math.round(label.length * 11.5 * 0.56 + 18);
      if (cx + w > labelsBox.right - 12) {
        cx = 56;
        cy += 28;
      }
      L.pill(stage, cx, cy, label, { fill, color, stroke: color, h: 22 });
      cx += w + 8;
    });

    L.titledBox(stage, 1060, 720, 700, 110, "Rules this path enforces", [
      "•  Student pages never call navigator.geolocation; only the driver dashboard asks, and only after a trip starts.",
      "•  A rejected report is stored nowhere; the driver sees the reason in the response.",
      "•  Browsers never insert into bus_locations directly; the legacy RPC is revoked for browser roles.",
      "•  Inferred OSRM geometry can be drawn but cannot validate a corridor; only verified traces count.",
    ], { fill: C.slate50, bodySize: 12 });

    L.text(stage, 1060, 880, "Legend", { size: 13, weight: 700 });
    L.legend(stage, 1060, 906, [
      { label: "HTTPS request", stroke: C.ink },
      { label: "Realtime push (WebSocket)", stroke: C.emerald, color: "emerald", dash: "6 4" },
      { label: "Browser-only fallback", stroke: C.violet, color: "violet", dash: "8 4", head: false },
    ]);
    const sx = 1360;
    L.el("path", { d: `M ${sx} 904 L ${sx + 30} 895`, stroke: C.ink, "stroke-width": 2 }, stage);
    L.el("circle", { cx: sx, cy: 904, r: 3, fill: C.white, stroke: C.ink, "stroke-width": 1.6 }, stage);
    L.el("circle", { cx: sx + 34, cy: 904, r: 3, fill: C.white, stroke: C.ink, "stroke-width": 1.6 }, stage);
    L.text(stage, sx + 46, 908, "validation check (all in series)", { size: 11.5, color: C.muted });
    L.junction(stage, sx + 3, 930);
    L.el("path", { d: `M ${sx + 3} 930 L ${sx + 32} 922`, stroke: C.ink, "stroke-width": 2 }, stage);
    L.text(stage, sx + 46, 934, "source selector (changeover)", { size: 11.5, color: C.muted });

    L.footer(stage, this.width, this.height, "BusTrack · docs/figures/tracking-pipeline · generated by scripts/figures/render.cjs");
  },
};
