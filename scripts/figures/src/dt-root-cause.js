// Define phase: cause-and-effect (fishbone) analysis of the waiting problem,
// with the root causes and the How-Might-We questions that came out of it.
window.FIGURE = {
  width: 1800,
  height: 1060,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      50,
      "Root-cause analysis — why students wait without information",
      "Cause-and-effect diagram prepared in the Define phase from the interview notes. The three root causes at the bottom lead directly to the How-Might-We questions.",
      { titleSize: 26, subSize: 14, maxChars: 150 },
    );

    // Head (the problem)
    const head = L.titledBox(stage, 1410, 360, 350, 130, "Problem", [
      ...L.wrap("Students wait at the stop without knowing whether their college bus is on time, delayed or already gone.", 36),
    ], { fill: C.red50, stroke: C.red, titleColor: C.red, bodyColor: C.ink, bodySize: 14, titleSize: 16 });

    // Spine
    const spineY = head.cy;
    const spineX0 = 120;
    L.arrow(stage, [[spineX0, spineY], [head.x - 4, spineY]], { sw: 2.4 });

    // Bones: [label, x at spine, direction (-1 up / +1 down), causes]
    const bones = [
      {
        label: "People",
        x: 520,
        dir: -1,
        fill: C.brand50,
        stroke: C.brand,
        causes: [
          "Driver has no way to share where the bus is",
          "Students rely on friends already on the bus",
          "Transport office answers queries one call at a time",
        ],
      },
      {
        label: "Process",
        x: 1060,
        dir: -1,
        fill: C.violet50,
        stroke: C.violet,
        causes: [
          "Printed 2025\u201326 timetable is fixed; it cannot say \u201clate today\u201d",
          "Delays and route changes travel by word of mouth",
          "No arrival estimate exists per stop",
        ],
      },
      {
        label: "Technology",
        x: 520,
        dir: 1,
        fill: C.emerald50,
        stroke: C.emerald,
        causes: [
          "No tracking device or app on the college buses",
          "General map apps do not know college routes or stops",
          "WhatsApp groups mix chat with the real updates",
        ],
      },
      {
        label: "Environment",
        x: 1060,
        dir: 1,
        fill: C.amber50,
        stroke: C.amber,
        causes: [
          "Hyderabad traffic shifts timings from day to day",
          "Breakdowns, diversions and rain",
          "Peak-hour crowding at the same stops",
        ],
      },
    ];

    const boneLen = 250; // vertical reach
    bones.forEach((bone) => {
      const tipX = bone.x;
      const tipY = spineY;
      const baseX = bone.x - 190;
      const baseY = spineY + bone.dir * boneLen;
      L.arrow(stage, [[baseX, baseY], [tipX, tipY]], { sw: 2, color: "ink" });
      // category label
      const lw = 150;
      const lx = baseX - lw / 2;
      const ly = bone.dir < 0 ? baseY - 46 : baseY + 10;
      L.box(stage, lx, ly, lw, 36, { fill: bone.fill, stroke: bone.stroke, sw: 1.6, rx: 18 });
      L.text(stage, baseX, ly + 24, bone.label, { size: 15, weight: 700, anchor: "middle", color: bone.stroke });
      // causes as ribs along the bone
      bone.causes.forEach((cause, i) => {
        const t = 0.22 + i * 0.27; // position along bone from base to tip
        const rx = baseX + (tipX - baseX) * t;
        const ry = baseY + (tipY - baseY) * t;
        const ribLen = 200;
        const ex = rx + ribLen;
        L.el("line", { x1: rx, y1: ry, x2: ex, y2: ry, stroke: C.line, "stroke-width": 1.4 }, stage);
        L.el("circle", { cx: rx, cy: ry, r: 4, fill: bone.stroke }, stage);
        const lines = L.wrap(cause, 34);
        const ty = bone.dir < 0 ? ry - 8 - (lines.length - 1) * 15 : ry + 17;
        L.text(stage, rx + 10, ty, lines, { size: 12.5, color: C.ink, lineHeight: 1.2 });
      });
    });

    // Root causes
    const RY = 840;
    L.text(stage, 60, RY - 22, "Root causes (where the bones meet)", { size: 15, weight: 700, color: C.ink });
    const roots = [
      ["No shared, live source of the bus position", "Everyone guesses from the timetable or from calls."],
      ["No arrival estimate per stop", "Even a known position is not an answer to \u201cwhen do I leave?\u201d"],
      ["No channel that reaches every student at once", "Delays spread one message at a time, if at all."],
    ];
    roots.forEach(([title, body], i) => {
      const x = 60 + i * 400;
      L.titledBox(stage, x, RY, 380, 96, `${i + 1}. ${title}`, L.wrap(body, 52), { fill: C.slate50, stroke: C.ink, titleSize: 13.5, bodySize: 12, pad: 12 });
    });

    // HMW
    const HX = 1290;
    L.titledBox(stage, HX, RY - 40, 470, 160, "How might we \u2026", [
      "\u2026 show students where the bus is before they leave home?",
      "\u2026 give a trustworthy arrival estimate for each stop?",
      "\u2026 tell every student about a delay at the same moment?",
      "\u2026 do it without new hardware or cost to students?",
    ].map((s) => L.wrap(s, 56)).flat(), { fill: C.brand50, stroke: C.brand, titleColor: C.brandDark, bodyColor: C.ink, titleSize: 15, bodySize: 12.5, pad: 14 });

    L.footer(stage, this.width, this.height, "Team BusTrack \u00b7 Design Thinking Lab \u00b7 Define phase");
  },
};
