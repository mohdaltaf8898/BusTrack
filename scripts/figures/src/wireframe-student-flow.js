window.FIGURE = {
  width: 1800,
  height: 930,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      50,
      "BusTrack — app sketch 1 of 2: student flow",
      "Low-fidelity wireframes at phone width (390 px). Boxes with hatching stand for images and maps; wavy lines stand for text. Labels in the sketch are the ones the finished screens use.",
      { family: "Sketch", titleSize: 26, subSize: 14, maxChars: 150 },
    );

    const NAV = ["Home", "Track", "Routes", "Alerts", "More"];
    const PW = 290;
    const PH = 620;
    const PY = 210;
    const xs = [60, 410, 760, 1110, 1460];

    // ---------- 1. Homepage ----------
    {
      const s = L.phone(stage, xs[0], PY, PW, PH, { label: "Homepage (public)", route: "/" });
      const g = s.g;
      let y = L.sTopBar(g, s, "BusTrack", { right: "Sign in" });
      L.sText(g, s.x, y + 18, ["Know which bus", "is coming, and", "roughly when"], { size: 19, weight: 700, lineHeight: 1.15 });
      y = L.squiggle(g, s.x, y + 78, s.w, { lines: 3, gap: 9 });
      L.sButton(g, s.x, y + 8, s.w, 30, "Create a student account", { primary: true });
      L.sButton(g, s.x, y + 46, s.w, 30, "Sign in");
      // schematic route line
      const cardY = y + 90;
      L.sCard(g, s.x, cardY, s.w, 72);
      L.sText(g, s.x + 10, cardY + 16, "Route 07, stop by stop", { size: 11, weight: 700 });
      const lineY = cardY + 40;
      L.sLine(g, s.x + 16, lineY, s.x + s.w - 16, lineY, { sw: 2 });
      [0, 1, 2, 3, 4].forEach((i) => {
        const cx = s.x + 16 + i * ((s.w - 32) / 4);
        L.sCircle(g, cx, lineY, 9, { fill: i === 4 ? C.ink : C.white, fillStyle: i === 4 ? "solid" : "solid" });
        L.sText(g, cx, lineY + 20, i === 4 ? "College" : ["7:40", "7:52", "8:05", "8:20"][i], { size: 8.5, anchor: "middle", color: C.muted });
      });
      L.sText(g, s.x + s.w - 10, cardY + 16, "Schematic, not to scale", { size: 8.5, anchor: "end", color: C.muted });
      // what you get
      let yy = cardY + 96;
      L.sText(g, s.x, yy, "What you get", { size: 13, weight: 700 });
      [0, 1, 2].forEach((i) => {
        const ry = yy + 12 + i * 30;
        L.sIcon(g, s.x, ry, 16);
        L.squiggle(g, s.x + 26, ry + 5, s.w - 26, { lines: 2, gap: 9, last: 0.7 });
      });
      yy += 112;
      L.sText(g, s.x, yy, "How it works", { size: 13, weight: 700 });
      ["Create an account", "Confirm your email", "Pick your route and stop"].forEach((t, i) => {
        const ry = yy + 22 + i * 22;
        L.sCircle(g, s.x + 8, ry - 4, 16, { fill: C.white });
        L.sText(g, s.x + 8, ry, String(i + 1), { size: 9.5, anchor: "middle", weight: 700 });
        L.sText(g, s.x + 26, ry, t, { size: 11 });
      });
      yy += 84;
      L.sText(g, s.x, yy, "What is estimated", { size: 13, weight: 700 });
      L.squiggle(g, s.x, yy + 12, s.w, { lines: 2, gap: 9, last: 0.5 });
      L.sLine(g, s.x, s.y + s.h - 36, s.x + s.w, s.y + s.h - 36, { sw: 1, stroke: C.line });
      L.sText(g, s.x, s.y + s.h - 20, "Transport office: placeholder contacts until confirmed", { size: 8.5, color: C.muted });
      L.note(stage, xs[0], 110, ["Only this page is public. It shows the", "published route list and how estimates", "work, never positions from the app."], [xs[0] + 120, PY + 66], { width: 300 });
    }

    // ---------- 2. Login ----------
    {
      const s = L.phone(stage, xs[1], PY, PW, PH, { label: "Sign in", route: "/login  (also /signup)" });
      const g = s.g;
      L.sText(g, s.x + s.w / 2, s.y + 44, "BusTrack", { size: 15, weight: 700, anchor: "middle" });
      L.sText(g, s.x + s.w / 2, s.y + 76, "Sign in", { size: 20, weight: 700, anchor: "middle" });
      L.sText(g, s.x + s.w / 2, s.y + 94, "to see routes, stops and estimates", { size: 10.5, anchor: "middle", color: C.muted });
      const cy = s.y + 112;
      L.sCard(g, s.x, cy, s.w, 344);
      L.sButton(g, s.x + 14, cy + 16, s.w - 28, 30, "Continue with Google");
      L.sIcon(g, s.x + 24, cy + 24, 14);
      L.sLine(g, s.x + 14, cy + 66, s.x + 70, cy + 66, { sw: 1, stroke: C.line });
      L.sText(g, s.x + s.w / 2, cy + 70, "or use email and password", { size: 9.5, anchor: "middle", color: C.muted });
      L.sLine(g, s.x + s.w - 70, cy + 66, s.x + s.w - 14, cy + 66, { sw: 1, stroke: C.line });
      L.sField(g, s.x + 14, cy + 102, s.w - 28, 30, "Email", { value: "you@example.edu" });
      L.sField(g, s.x + 14, cy + 158, s.w - 28, 30, "Password", { value: "••••••••" });
      L.sButton(g, s.x + 14, cy + 206, s.w - 28, 32, "Sign in", { primary: true });
      L.sText(g, s.x + 14, cy + 262, "Create a student account", { size: 10.5, weight: 700 });
      L.sLine(g, s.x + 14, cy + 265, s.x + 140, cy + 265, { sw: 1, roughness: 0.4 });
      L.sText(g, s.x + s.w - 14, cy + 262, "Reset your password", { size: 10.5, anchor: "end", color: C.muted });
      L.sText(g, s.x + 14, cy + 296, ["Confirm your email before the first", "sign in. New accounts are students;", "roles are set by an administrator."], { size: 9.5, color: C.muted, lineHeight: 1.3 });
      L.sText(g, s.x + s.w / 2, s.y + s.h - 22, "Back to the homepage", { size: 10, anchor: "middle", color: C.muted });
      L.note(stage, xs[1], 110, ["Email and password with confirmation,", "or Google. Sign-up can only create a", "student account, never a role."], [xs[1] + 150, PY + 150], { width: 300 });
    }

    // ---------- 3. Dashboard ----------
    {
      const s = L.phone(stage, xs[2], PY, PW, PH, { label: "Student home", route: "/dashboard" });
      const g = s.g;
      let y = L.sTopBar(g, s, "Good morning", { right: "Profile" });
      L.sText(g, s.x, y + 12, "Route 07 · Mehdipatnam", { size: 13, weight: 700 });
      L.sText(g, s.x, y + 27, "Your stop: Masab Tank · published pickup 8:10 am", { size: 9, color: C.muted });
      const cy = y + 40;
      L.sCard(g, s.x, cy, s.w, 118);
      L.sText(g, s.x + 12, cy + 18, "Next bus", { size: 10, color: C.muted });
      L.sTag(g, s.x + s.w - 78, cy + 10, "Simulated", { filled: false });
      L.sText(g, s.x + 12, cy + 56, "8 min", { size: 30, weight: 700 });
      L.sText(g, s.x + 96, cy + 56, "Estimated 8:12 am", { size: 10.5, color: C.muted });
      L.sLine(g, s.x + 12, cy + 70, s.x + s.w - 12, cy + 70, { sw: 1, stroke: C.line });
      L.sText(g, s.x + 12, cy + 88, "Distance to stop", { size: 9, color: C.muted });
      L.sText(g, s.x + 12, cy + 104, "2.1 km", { size: 12, weight: 700 });
      L.sText(g, s.x + s.w / 2 + 6, cy + 88, "Last update", { size: 9, color: C.muted });
      L.sText(g, s.x + s.w / 2 + 6, cy + 104, "10 s ago", { size: 12, weight: 700 });
      // quick actions
      const qy = cy + 132;
      const tileW = (s.w - 18) / 4;
      ["Full map", "Select stop", "Routes", "Bus details"].forEach((t, i) => {
        const tx = s.x + i * (tileW + 6);
        L.sCard(g, tx, qy, tileW, 46);
        L.sIcon(g, tx + tileW / 2 - 7, qy + 7, 14);
        L.sText(g, tx + tileW / 2, qy + 38, t, { size: 8.5, anchor: "middle" });
      });
      // upcoming stops
      let uy = qy + 72;
      L.sText(g, s.x, uy, "Upcoming stops", { size: 12.5, weight: 700 });
      [
        ["Mehdipatnam", "Passed"],
        ["Masab Tank (your stop)", "8 min · 8:12 am"],
        ["Lakdikapul", "15 min · 8:19 am"],
      ].forEach(([name, eta], i) => {
        const ry = uy + 22 + i * 26;
        L.sCircle(g, s.x + 6, ry - 4, 9, { fill: i === 0 ? C.ink : C.white });
        if (i < 2) L.sLine(g, s.x + 6, ry + 2, s.x + 6, ry + 18, { sw: 1.2, stroke: C.faint });
        L.sText(g, s.x + 20, ry, name, { size: 10.5, weight: i === 1 ? 700 : 400 });
        L.sText(g, s.x + s.w, ry, eta, { size: 9.5, anchor: "end", color: C.muted });
      });
      L.sText(g, s.x + 20, uy + 98, "Simulated · estimates, not promises", { size: 8.5, color: C.muted });
      // notification centre
      uy += 118;
      L.sText(g, s.x, uy, "Notification center", { size: 12.5, weight: 700 });
      L.sTag(g, s.x + s.w - 54, uy - 11, "2 new", { filled: true });
      [
        ["Route 07 running about 6 min late", "Simulated · 7:58 am"],
        ["Stop timing revised for Masab Tank", "Simulated · yesterday"],
      ].forEach(([t, m], i) => {
        const ry = uy + 20 + i * 34;
        L.sCircle(g, s.x + 4, ry - 4, 6, { fill: C.ink });
        L.sText(g, s.x + 14, ry, t, { size: 10 });
        L.sText(g, s.x + 14, ry + 12, m, { size: 8.5, color: C.muted });
        L.sLine(g, s.x, ry + 20, s.x + s.w, ry + 20, { sw: 0.8, stroke: C.hair, roughness: 0.3 });
      });
      L.sNav(g, s, NAV, 0);
      L.note(stage, xs[2], 110, ["The arrival number never appears", "without its source: Simulated here,", "Live only when a driver shares GPS."], [xs[2] + 232, PY + 114], { width: 300 });
    }

    // ---------- 4. Track ----------
    {
      const s = L.phone(stage, xs[3], PY, PW, PH, { label: "Track bus", route: "/track" });
      const g = s.g;
      const y = L.sTopBar(g, s, "Track bus", { right: "Route 07 ▾" });
      const mapY = y;
      const mapH = 300;
      L.sRect(g, s.x, mapY, s.w, mapH, { fill: C.slate100, fillStyle: "hachure", hachureGap: 10, fillWeight: 0.6, stroke: C.ink, sw: 1.2 });
      // road line (inferred geometry)
      const pts = [
        [s.x + 24, mapY + 250],
        [s.x + 70, mapY + 200],
        [s.x + 110, mapY + 212],
        [s.x + 150, mapY + 140],
        [s.x + 200, mapY + 110],
        [s.x + 240, mapY + 50],
      ];
      L.sCurve(g, pts, { sw: 3, stroke: C.ink, roughness: 0.6 });
      pts.forEach((p, i) => {
        if (i === pts.length - 1) {
          L.sRect(g, p[0] - 8, p[1] - 8, 16, 16, { fill: C.ink, sw: 1 });
          L.sText(g, p[0], p[1] - 14, "College", { size: 8.5, anchor: "middle", weight: 700 });
        } else {
          L.sCircle(g, p[0], p[1], 16, { fill: C.white, sw: 1.4 });
          L.sText(g, p[0], p[1] + 3.5, String(i + 1), { size: 9, anchor: "middle", weight: 700 });
        }
      });
      // bus marker between 2 and 3
      const bx = s.x + 128;
      const by = mapY + 180;
      L.sCircle(g, bx, by, 22, { fill: C.ink, sw: 1.4 });
      L.sText(g, bx, by + 3.5, "BUS", { size: 7.5, anchor: "middle", weight: 700, color: C.white });
      L.sTag(g, s.x + 8, mapY + 8, "Simulated position", { filled: true });
      L.sTag(g, s.x + 8, mapY + 28, "Inferred geometry (OSRM)");
      L.sRect(g, s.x + s.w - 30, mapY + mapH - 70, 20, 40, { fill: C.white, sw: 1 });
      L.sText(g, s.x + s.w - 20, mapY + mapH - 55, "+", { size: 12, anchor: "middle", weight: 700 });
      L.sText(g, s.x + s.w - 20, mapY + mapH - 37, "−", { size: 12, anchor: "middle", weight: 700 });
      L.sText(g, s.x + s.w - 6, mapY + mapH - 6, "© OpenStreetMap contributors", { size: 7, anchor: "end", color: C.muted });
      // drag sheet
      const shY = mapY + mapH - 40;
      L.sCard(g, s.x - 6, shY, s.w + 12, s.y + s.h - 46 - shY + 4, { fill: C.white });
      L.sLine(g, s.x + s.w / 2 - 20, shY + 8, s.x + s.w / 2 + 20, shY + 8, { sw: 3, roughness: 0.4 });
      L.sText(g, s.x + 6, shY + 30, "Your stop · Masab Tank", { size: 12.5, weight: 700 });
      L.sText(g, s.x + 6, shY + 46, "ETA estimate", { size: 9.5, color: C.muted });
      L.sText(g, s.x + 6, shY + 76, "8 min", { size: 26, weight: 700 });
      L.sText(g, s.x + 84, shY + 76, "Estimated 8:12 am · 2.1 km", { size: 9.5, color: C.muted });
      L.sTag(g, s.x + s.w - 72, shY + 24, "Simulated");
      L.sLine(g, s.x + 6, shY + 90, s.x + s.w - 6, shY + 90, { sw: 1, stroke: C.line });
      L.sText(g, s.x + 6, shY + 108, "Route progress", { size: 11.5, weight: 700 });
      [
        ["2", "Mehdipatnam", "Passed"],
        ["3", "Masab Tank · your stop", "8 min"],
        ["4", "Lakdikapul", "15 min"],
        ["5", "Nampally", "22 min"],
      ].forEach(([n, name, eta], i) => {
        const ry = shY + 128 + i * 22;
        L.sCircle(g, s.x + 14, ry - 4, 13, { fill: i === 0 ? C.ink : C.white });
        L.sText(g, s.x + 14, ry - 1, n, { size: 7.5, anchor: "middle", weight: 700, color: i === 0 ? C.white : C.ink });
        L.sText(g, s.x + 30, ry, name, { size: 10, weight: i === 1 ? 700 : 400 });
        L.sText(g, s.x + s.w - 6, ry, eta, { size: 9.5, anchor: "end", color: C.muted });
      });
      L.sNav(g, s, NAV, 1);
      L.note(stage, xs[3], 110, ["Map is an inset panel; the stop list", "lives in a drag sheet. The bus marker", "and the road line both carry labels."], [xs[3] + 80, PY + 62], { width: 300 });
    }

    // ---------- 5. Routes ----------
    {
      const s = L.phone(stage, xs[4], PY, PW, PH, { label: "Routes & stops", route: "/routes" });
      const g = s.g;
      let y = L.sTopBar(g, s, "Routes & stops");
      L.sText(g, s.x, y + 14, "Choose your route", { size: 14, weight: 700 });
      L.sField(g, s.x, y + 26, s.w, 30, null, { value: "Search routes or stops" });
      L.sCircle(g, s.x + s.w - 18, y + 41, 10, { fill: C.white, sw: 1.1 });
      // collapsed card
      let cy = y + 70;
      L.sCard(g, s.x, cy, s.w, 54);
      L.sText(g, s.x + 10, cy + 20, "Route 02 · Tolichowki", { size: 11.5, weight: 700 });
      L.sText(g, s.x + 10, cy + 36, "12 stops · 2 pending · first pickup 7:20 am", { size: 8.5, color: C.muted });
      L.sButton(g, s.x + s.w - 64, cy + 14, 54, 24, "Select", { size: 9.5 });
      // expanded, selected card
      cy += 64;
      L.sCard(g, s.x, cy, s.w, 262);
      L.sText(g, s.x + 10, cy + 20, "Route 07 · Mehdipatnam", { size: 11.5, weight: 700 });
      L.sTag(g, s.x + s.w - 70, cy + 9, "Selected", { filled: true });
      L.sText(g, s.x + 10, cy + 36, "9 stops · 1 pending · published 2025–26", { size: 8.5, color: C.muted });
      const tlx = s.x + 22;
      L.sLine(g, tlx, cy + 54, tlx, cy + 214, { sw: 2, stroke: C.faint });
      [
        ["7:40 am", "Langar Houz", false, false],
        ["7:52 am", "Mehdipatnam", false, false],
        ["8:05 am", "Masab Tank · your stop", true, false],
        ["—", "Golconda X Roads · No map position", false, true],
        ["8:20 am", "Lakdikapul", false, false],
        ["8:40 am", "College, arrival", false, false],
      ].forEach(([time, name, mine, pending], i) => {
        const ry = cy + 60 + i * 30;
        L.sCircle(g, tlx, ry - 4, pending ? 10 : 12, { fill: mine ? C.ink : C.white, sw: pending ? 1 : 1.4, stroke: pending ? C.faint : C.ink });
        L.sText(g, tlx + 16, ry, time, { size: 9.5, color: C.muted, mono: true });
        L.sText(g, tlx + 64, ry, name, { size: 10, weight: mine ? 700 : 400, color: pending ? C.muted : C.ink });
      });
      L.sButton(g, s.x + 10, cy + 226, s.w - 20, 26, "Track this route", { size: 10, primary: true });
      // another collapsed card
      cy += 272;
      L.sCard(g, s.x, cy, s.w, 54);
      L.sText(g, s.x + 10, cy + 20, "Route 11 · Attapur", { size: 11.5, weight: 700 });
      L.sText(g, s.x + 10, cy + 36, "10 stops · 3 pending · first pickup 7:30 am", { size: 8.5, color: C.muted });
      L.sButton(g, s.x + s.w - 64, cy + 14, 54, 24, "Select", { size: 9.5 });
      L.sText(g, s.x, cy + 74, ["Map accuracy: road lines are inferred", "from OpenStreetMap, not an official path."], { size: 8.5, color: C.muted, lineHeight: 1.3 });
      L.sNav(g, s, NAV, 2);
      L.note(stage, xs[4], 110, ["Stops without verified coordinates read", "“No map position”. Times are the", "published 2025–26 list, not a promise."], [xs[4] + 200, PY + 232], { width: 300 });
    }

    // flow arrows between phones
    const ay = PY + 300;
    [["Sign in", 0], ["session", 1], ["Full map", 2], ["Routes tab", 3]].forEach(([label, i]) => {
      L.sArrow(stage, xs[i] + PW + 6, ay, xs[i + 1] - 6, ay, { sw: 1.6, stroke: C.navy });
      L.sText(stage, (xs[i] + PW + xs[i + 1]) / 2, ay - 10, label, { size: 10.5, anchor: "middle", color: C.navy });
    });

    L.footer(stage, this.width, this.height, "BusTrack · docs/figures/wireframe-student-flow · generated by scripts/figures/render.cjs", { family: "Sketch" });
  },
};
