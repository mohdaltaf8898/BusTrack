// Empathy map from the Empathize phase. Statements are the ones recorded in
// the team's presentation (10 college bus users interviewed); nothing here is
// taken from the application code.
window.FIGURE = {
  width: 1800,
  height: 1080,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      50,
      "Empathy map — college bus user",
      "Built from interviews with 10 students who travel by college bus. Quotes are the users' own words; the pains and gains summarise what the whole group told us.",
      { family: "Sketch", titleSize: 28, subSize: 15, maxChars: 140 },
    );

    const X = 60;
    const Y = 150;
    const W = 1680;
    const H = 620;
    const cx = X + W / 2;
    const cy = Y + H / 2;

    // Four quadrants
    L.sRect(stage, X, Y, W, H, { fill: C.white, sw: 2, roughness: 1 });
    L.sLine(stage, cx, Y, cx, Y + H, { sw: 1.6, roughness: 0.9 });
    L.sLine(stage, X, cy, X + W, cy, { sw: 1.6, roughness: 0.9 });

    const quadrant = (qx, qy, title, lines, anchor) => {
      const tx = anchor === "end" ? qx + W / 2 - 24 : qx + 24;
      L.sText(stage, tx, qy + 40, title, { size: 22, weight: 700, anchor });
      L.sLine(stage, anchor === "end" ? tx - title.length * 12.5 : tx, qy + 48, anchor === "end" ? tx : tx + title.length * 12.5, qy + 48, { sw: 2, roughness: 0.8, stroke: C.brand });
      lines.forEach((line, i) => {
        const yy = qy + 92 + i * 56;
        const bx = anchor === "end" ? tx - 6 : tx;
        L.sText(stage, bx, yy, line, { size: 19, anchor, color: C.ink, lineHeight: 1.25 });
      });
    };

    quadrant(X, Y, "SAYS", [
      "\u201cI don\u2019t know when the bus will arrive.\u201d",
      "\u201cI have to call friends for updates.\u201d",
      "\u201cNobody tells us when it is running late.\u201d",
    ], "start");
    quadrant(cx, Y, "THINKS", [
      "Will I be late for class?",
      "Has the bus already left my stop?",
      "Should I leave now or wait at home?",
    ], "end");
    quadrant(X, cy, "DOES", [
      "Reaches the stop early and waits",
      "Checks the WhatsApp group, calls friends",
      "Asks others at the stop whether the bus passed",
    ], "start");
    quadrant(cx, cy, "FEELS", [
      "Frustrated by long waiting",
      "Anxious about an uncertain arrival",
      "Helpless when the bus is delayed or breaks down",
    ], "end");

    // Centre: the user
    L.sCircle(stage, cx, cy, 250, { fill: C.amber50, fillStyle: "solid", sw: 2, roughness: 1 });
    // simple head and shoulders
    L.sCircle(stage, cx, cy - 48, 48, { fill: C.white, sw: 1.8 });
    L.sCurve(stage, [[cx - 56, cy + 36], [cx - 32, cy - 10], [cx, cy - 16], [cx + 32, cy - 10], [cx + 56, cy + 36]], { sw: 1.8 });
    L.sText(stage, cx, cy + 66, "College bus user", { size: 16, weight: 700, anchor: "middle" });
    L.sText(stage, cx, cy + 88, "student, commutes daily", { size: 12.5, anchor: "middle", color: C.muted });

    // Pains and gains
    const PY = Y + H + 40;
    const half = (W - 30) / 2;
    const strip = (sx, title, items, fill, stroke) => {
      L.sRect(stage, sx, PY, half, 190, { fill, fillStyle: "solid", sw: 1.6, roughness: 0.9, stroke });
      L.sText(stage, sx + 24, PY + 38, title, { size: 21, weight: 700, color: stroke });
      items.forEach((item, i) => {
        L.sText(stage, sx + 24, PY + 76 + i * 34, "\u2022  " + item, { size: 16, color: C.ink });
      });
    };
    strip(X, "PAINS", [
      "Long waiting at the stop in heat, rain and peak traffic",
      "Delays and breakdowns nobody announces",
      "Uncertain arrival \u2192 late for the first class",
    ], C.red50, C.red);
    strip(X + half + 30, "GAINS", [
      "See the bus position and an arrival estimate before leaving home",
      "Arrive on time without a round of calls",
      "One place for delay and route-change alerts",
    ], C.emerald50, C.emerald);

    L.footer(stage, this.width, this.height, "Team BusTrack \u00b7 Design Thinking Lab \u00b7 Empathize phase", { family: "Sketch" });
  },
};
