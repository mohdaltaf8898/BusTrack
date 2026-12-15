// Ideate phase: mind map of the alternatives the team weighed, with the verdict
// on each. The chosen combination is the one the prototype implements.
window.FIGURE = {
  width: 1800,
  height: 1060,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      50,
      "Idea map — how might students know when the bus will come?",
      "Brainstorming output from the Ideate phase. Each branch is one way to answer the question; the tags record the team's verdict after scoring feasibility, usability, cost and impact.",
      { family: "Sketch", titleSize: 27, subSize: 15, maxChars: 150 },
    );

    const cx = 900;
    const cy = 560;

    // Central idea
    L.sCircle(stage, cx, cy, 250, { fill: C.brand50, fillStyle: "solid", sw: 2.4, roughness: 1.1, stroke: C.brand });
    L.sText(stage, cx, cy - 22, ["Know when the", "college bus", "will come"], { size: 22, weight: 700, anchor: "middle", lineHeight: 1.15 });
    L.sText(stage, cx, cy + 62, "(central question)", { size: 12, anchor: "middle", color: C.muted });

    const ideas = [
      {
        title: "Dedicated GPS tracker on every bus",
        x: 330, y: 200, w: 330, h: 150,
        notes: ["ESP32 + GPS + GSM module per bus", "Most accurate, works without a driver phone", "Cost, SIM data and maintenance for each vehicle"],
        verdict: "LATER", verdictFill: C.amber50, verdictStroke: C.amber,
      },
      {
        title: "Driver's phone shares its location",
        x: 1130, y: 200, w: 340, h: 150,
        notes: ["Browser geolocation while a trip is active", "No new hardware; drivers already carry phones", "Needs driver consent and a sharing switch"],
        verdict: "CHOSEN", verdictFill: C.emerald50, verdictStroke: C.emerald,
      },
      {
        title: "Driver posts updates on WhatsApp",
        x: 150, y: 470, w: 330, h: 150,
        notes: ["Message at every stop", "Zero cost, familiar to everyone", "Manual, inconsistent, unsafe while driving"],
        verdict: "NO", verdictFill: C.red50, verdictStroke: C.red,
      },
      {
        title: "Students on the bus share location",
        x: 1320, y: 470, w: 330, h: 150,
        notes: ["Crowd-sourced position from passengers", "Works even if the driver forgets", "Privacy concerns, unreliable on empty buses"],
        verdict: "NO", verdictFill: C.red50, verdictStroke: C.red,
      },
      {
        title: "Timetable board + SMS delay alerts",
        x: 330, y: 760, w: 330, h: 150,
        notes: ["Published times at every stop", "Simple, no app needed", "No live position; SMS costs money per message"],
        verdict: "PARTLY", verdictFill: C.violet50, verdictStroke: C.violet,
      },
      {
        title: "One college app: map + ETA + alerts",
        x: 1100, y: 760, w: 390, h: 150,
        notes: ["Live map when GPS is shared, labelled estimate otherwise", "Route list, stop times and alerts in one place", "Admin view for the transport office"],
        verdict: "CHOSEN", verdictFill: C.emerald50, verdictStroke: C.emerald,
      },
    ];

    ideas.forEach((idea) => {
      const g = L.group(stage);
      // connector to the centre
      const ix = idea.x + idea.w / 2;
      const iy = idea.y + idea.h / 2;
      const dx = ix - cx;
      const dy = iy - cy;
      const len = Math.hypot(dx, dy);
      const sx = cx + (dx / len) * 126;
      const sy = cy + (dy / len) * 126;
      const ex = ix - (dx / len) * Math.min(idea.w, idea.h) * 0.62;
      const ey = iy - (dy / len) * Math.min(idea.w, idea.h) * 0.62;
      L.sLine(g, sx, sy, ex, ey, { sw: 1.8, roughness: 1 });
      // card
      L.sRect(g, idea.x, idea.y, idea.w, idea.h, { fill: C.white, sw: 1.8, roughness: 1 });
      L.sText(g, idea.x + 16, idea.y + 30, idea.title, { size: 16, weight: 700 });
      idea.notes.forEach((n, i) => {
        L.sText(g, idea.x + 16, idea.y + 58 + i * 24, "\u2013 " + n, { size: 12.5, color: i === idea.notes.length - 1 ? C.muted : C.ink });
      });
      // verdict tag
      const tw = idea.verdict.length * 9 + 22;
      L.sRect(g, idea.x + idea.w - tw - 12, idea.y - 13, tw, 26, { fill: idea.verdictFill, fillStyle: "solid", sw: 1.4, stroke: idea.verdictStroke, roughness: 0.8 });
      L.sText(g, idea.x + idea.w - 12 - tw / 2, idea.y + 5, idea.verdict, { size: 12, weight: 700, anchor: "middle", color: idea.verdictStroke });
    });

    // How the chosen ideas combine
    L.note(stage, 640, 930, [
      "Selected: one web app that reads the driver's phone position, shows an ETA per stop and",
      "sends alerts. The tracker hardware stays on the roadmap as an optional add-on for buses",
      "without a driver phone; the published timetable remains the fallback data.",
    ], null, { size: 13.5 });

    L.footer(stage, this.width, this.height, "Team BusTrack \u00b7 Design Thinking Lab \u00b7 Ideate phase", { family: "Sketch" });
  },
};
