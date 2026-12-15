// Communication phase: six-panel storyboard of a student's morning with
// BusTrack. Labels on the drawn phones match the prototype's wording.
window.FIGURE = {
  width: 1800,
  height: 1040,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      50,
      "Storyboard — a morning with BusTrack",
      "How the proposed solution changes the daily journey. Times are illustrative; the screens are the prototype's Home, Track and Alerts pages.",
      { family: "Sketch", titleSize: 27, subSize: 15, maxChars: 150 },
    );

    const PW = 540;
    const PH = 330;
    const GX = 40;
    const GY = 140;
    const gapX = 30;
    const gapY = 96;

    // --- small drawing helpers (sketch style) ---
    const person = (g, x, y, opts = {}) => {
      const { scale = 1, walking = false } = opts;
      const s = scale;
      L.sCircle(g, x, y, 22 * s, { fill: C.white, sw: 1.6 });
      L.sLine(g, x, y + 11 * s, x, y + 52 * s, { sw: 1.6 });
      if (walking) {
        L.sLine(g, x, y + 52 * s, x - 16 * s, y + 84 * s, { sw: 1.6 });
        L.sLine(g, x, y + 52 * s, x + 18 * s, y + 80 * s, { sw: 1.6 });
        L.sLine(g, x, y + 24 * s, x - 18 * s, y + 40 * s, { sw: 1.6 });
        L.sLine(g, x, y + 24 * s, x + 16 * s, y + 18 * s, { sw: 1.6 });
      } else {
        L.sLine(g, x, y + 52 * s, x - 10 * s, y + 84 * s, { sw: 1.6 });
        L.sLine(g, x, y + 52 * s, x + 10 * s, y + 84 * s, { sw: 1.6 });
        L.sLine(g, x, y + 24 * s, x - 18 * s, y + 44 * s, { sw: 1.6 });
        L.sLine(g, x, y + 24 * s, x + 14 * s, y + 20 * s, { sw: 1.6 });
      }
    };
    const smallPhone = (g, x, y, w, h) => {
      L.sRect(g, x, y, w, h, { fill: C.white, sw: 1.6, roughness: 0.8 });
      L.sLine(g, x + w / 2 - 10, y + h - 6, x + w / 2 + 10, y + h - 6, { sw: 1.6, roughness: 0.4 });
      return { x: x + 8, y: y + 12, w: w - 16, h: h - 26 };
    };
    const bus = (g, x, y, w = 150, h = 62) => {
      L.sRect(g, x, y, w, h, { fill: C.brand50, fillStyle: "solid", sw: 1.8, roughness: 0.9 });
      [0, 1, 2, 3].forEach((i) => L.sRect(g, x + 10 + i * (w - 20) / 4, y + 10, (w - 20) / 4 - 8, 22, { fill: C.white, sw: 1.1, roughness: 0.6 }));
      L.sCircle(g, x + 32, y + h + 2, 24, { fill: C.ink, fillStyle: "solid", sw: 1.2 });
      L.sCircle(g, x + w - 32, y + h + 2, 24, { fill: C.ink, fillStyle: "solid", sw: 1.2 });
      L.sText(g, x + w / 2, y + h - 10, "LIET", { size: 11, weight: 700, anchor: "middle" });
    };
    const house = (g, x, y) => {
      L.sRect(g, x, y + 40, 110, 80, { fill: C.white, sw: 1.6 });
      L.sPolyline(g, [[x - 8, y + 40], [x + 55, y - 6], [x + 118, y + 40]], { sw: 1.6 });
      L.sRect(g, x + 42, y + 78, 26, 42, { fill: C.slate100, sw: 1.2 });
    };
    const stopSign = (g, x, y) => {
      L.sLine(g, x, y, x, y + 120, { sw: 2 });
      L.sRect(g, x - 26, y - 6, 52, 30, { fill: C.white, sw: 1.4 });
      L.sText(g, x, y + 14, "BUS", { size: 11, weight: 700, anchor: "middle" });
    };
    const panel = (i, title, time, caption) => {
      const col = i % 3;
      const row = Math.floor(i / 3);
      const x = GX + col * (PW + gapX);
      const y = GY + row * (PH + gapY);
      const g = L.group(stage);
      L.sRect(g, x, y, PW, PH, { fill: C.white, sw: 2, roughness: 1 });
      L.sCircle(g, x + 26, y + 26, 32, { fill: C.ink, fillStyle: "solid", sw: 1 });
      L.sText(g, x + 26, y + 32, String(i + 1), { size: 16, weight: 700, anchor: "middle", color: C.white });
      L.sText(g, x + 56, y + 31, title, { size: 16, weight: 700 });
      L.sText(g, x + PW - 14, y + 31, time, { size: 13, anchor: "end", color: C.muted });
      L.sText(g, x + 6, y + PH + 24, L.wrap(caption, 66), { size: 13.5, color: C.ink, lineHeight: 1.3 });
      return { g, x, y };
    };

    // 1 — at home
    {
      const p = panel(0, "Before leaving home", "7:20 am", "A student opens BusTrack over breakfast. The home screen shows the selected stop, the arrival estimate and where the number comes from.");
      house(p.g, p.x + 40, p.y + 110);
      person(p.g, p.x + 210, p.y + 160);
      const s = smallPhone(p.g, p.x + 300, p.y + 70, 200, 230);
      L.sText(p.g, s.x, s.y + 12, "Your route \u00b7 Route 01", { size: 10, color: C.muted });
      L.sText(p.g, s.x, s.y + 34, "Asif Nagar \u2192 Lords College", { size: 11.5, weight: 700 });
      L.sText(p.g, s.x, s.y + 62, "Estimated arrival", { size: 10, color: C.muted });
      L.sText(p.g, s.x, s.y + 102, "12 min", { size: 34, weight: 700 });
      L.sTag(p.g, s.x, s.y + 118, "Simulated data");
      L.sText(p.g, s.x, s.y + 158, "Distance to stop  1.2 km", { size: 10, color: C.muted });
      L.sText(p.g, s.x, s.y + 176, "Last update  just now", { size: 10, color: C.muted });
    }
    // 2 — walks to the stop
    {
      const p = panel(1, "Leaves at the right time", "7:28 am", "Instead of waiting at the stop for twenty minutes, the student leaves when the bus is a few minutes away.");
      house(p.g, p.x + 30, p.y + 120);
      person(p.g, p.x + 250, p.y + 150, { walking: true });
      L.sArrow(p.g, p.x + 300, p.y + 190, p.x + 420, p.y + 190, { sw: 1.4, stroke: C.muted });
      stopSign(p.g, p.x + 470, p.y + 120);
      L.sText(p.g, p.x + 180, p.y + 290, "no more guessing when to leave", { size: 12, color: C.muted });
    }
    // 3 — at the stop, track screen
    {
      const p = panel(2, "At the stop", "7:31 am", "The Track screen shows the bus two stops away on the route line, with the time of the last position update.");
      stopSign(p.g, p.x + 70, p.y + 110);
      person(p.g, p.x + 140, p.y + 150);
      const s = smallPhone(p.g, p.x + 230, p.y + 70, 270, 230);
      L.sText(p.g, s.x, s.y + 12, "Track bus", { size: 12, weight: 700 });
      L.sRect(p.g, s.x, s.y + 22, s.w, 95, { fill: C.slate100, sw: 1 });
      L.sCurve(p.g, [[s.x + 10, s.y + 105], [s.x + 70, s.y + 80], [s.x + 130, s.y + 62], [s.x + 200, s.y + 40], [s.x + s.w - 10, s.y + 30]], { sw: 2.2, stroke: C.brand });
      [[s.x + 10, s.y + 105], [s.x + 70, s.y + 80], [s.x + 130, s.y + 62], [s.x + 200, s.y + 40]].forEach(([px, py], i) => L.sCircle(p.g, px, py, 9, { fill: i < 2 ? C.ink : C.white, fillStyle: "solid", sw: 1.1 }));
      L.sCircle(p.g, s.x + 100, s.y + 70, 18, { fill: C.brand, fillStyle: "solid", sw: 1 });
      L.sText(p.g, s.x + 118, s.y + 74, "bus", { size: 9, color: C.brand });
      L.sText(p.g, s.x, s.y + 140, "Route progress", { size: 11, weight: 700 });
      L.sText(p.g, s.x, s.y + 158, "2 stops to Humayun Nagar PS", { size: 10, color: C.muted });
      L.sText(p.g, s.x, s.y + 176, "Live \u00b7 14 s ago", { size: 10, color: C.emerald, weight: 700 });
    }
    // 4 — delay alert
    {
      const p = panel(3, "A delay happens", "7:33 am", "Traffic holds the bus. Every student on the route gets the same alert at the same moment; nobody has to phone a friend.");
      const s = smallPhone(p.g, p.x + 60, p.y + 70, 220, 230);
      L.sText(p.g, s.x, s.y + 12, "Route alerts", { size: 12, weight: 700 });
      L.sRect(p.g, s.x, s.y + 24, s.w, 64, { fill: C.amber50, fillStyle: "solid", sw: 1.2, stroke: C.amber });
      L.sText(p.g, s.x + 8, s.y + 44, "Delay \u00b7 Route 01", { size: 10.5, weight: 700, color: C.amber });
      L.sText(p.g, s.x + 8, s.y + 60, "Running about 6 min late", { size: 10, color: C.ink });
      L.sText(p.g, s.x + 8, s.y + 76, "near Mehdipatnam \u00b7 just now", { size: 9, color: C.muted });
      L.sRect(p.g, s.x, s.y + 98, s.w, 40, { fill: C.white, sw: 1 });
      L.sText(p.g, s.x + 8, s.y + 122, "Approaching your stop", { size: 10, color: C.muted });
      person(p.g, p.x + 370, p.y + 150);
      L.sText(p.g, p.x + 330, p.y + 290, "\u201cok, 6 more minutes\u201d", { size: 12, color: C.muted });
      // ripple to other students
      [430, 470, 510].forEach((dx, i) => L.sCircle(p.g, p.x + dx, p.y + 110 - i * 10, 14 + i * 4, { fill: C.white, sw: 1 }));
      L.sText(p.g, p.x + 330, p.y + 70, "same alert to everyone on the route", { size: 10, color: C.muted });
    }
    // 5 — boards the bus
    {
      const p = panel(4, "The bus arrives", "7:41 am", "The bus reaches the stop close to the updated estimate. The student boards without having waited in the sun.");
      bus(p.g, p.x + 60, p.y + 150, 230, 70);
      stopSign(p.g, p.x + 360, p.y + 110);
      person(p.g, p.x + 420, p.y + 150, { walking: true });
      L.sText(p.g, p.x + 60, p.y + 290, "arrival within a few minutes of the estimate", { size: 12, color: C.muted });
    }
    // 6 — transport office
    {
      const p = panel(5, "Transport office view", "all day", "On a desktop the administrator sees every route's status, which buses are on a trip and whether positions are live or simulated.");
      const w = L.windowFrame(p.g, p.x + 40, p.y + 60, 460, 240, { url: "bustrack-eight.vercel.app/admin" });
      L.sText(p.g, w.x, w.y + 14, "Transport operations", { size: 13, weight: 700 });
      const cards = [["Routes", "16"], ["Buses", "4"], ["Stops", "154"], ["Active trips", "2"]];
      cards.forEach(([k, v], i) => {
        const cxx = w.x + i * 110;
        L.sRect(p.g, cxx, w.y + 26, 100, 48, { fill: C.white, sw: 1 });
        L.sText(p.g, cxx + 8, w.y + 42, k, { size: 9, color: C.muted });
        L.sText(p.g, cxx + 8, w.y + 66, v, { size: 16, weight: 700 });
      });
      L.sText(p.g, w.x, w.y + 100, "Route health snapshot", { size: 11, weight: 700 });
      [["Route 01 \u00b7 SIM-01", "On time"], ["Route 02 \u00b7 SIM-02", "Delayed"], ["Route 03 \u00b7 SIM-03", "Offline"]].forEach(([r, st], i) => {
        L.sText(p.g, w.x, w.y + 124 + i * 22, r, { size: 10 });
        L.sTag(p.g, w.x + 300, w.y + 112 + i * 22, st);
      });
    }

    L.footer(stage, this.width, this.height, "Team BusTrack \u00b7 Design Thinking Lab \u00b7 Communication phase", { family: "Sketch" });
  },
};
