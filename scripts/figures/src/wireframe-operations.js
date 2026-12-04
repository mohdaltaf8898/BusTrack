window.FIGURE = {
  width: 1800,
  height: 1500,
  draw(stage, L) {
    const { C } = L;
    L.caption(
      stage,
      40,
      50,
      "BusTrack — app sketch 2 of 2: alerts, bus details, driver, profile and admin",
      "The remaining signed-in screens. Phones are drawn at 390 px; the admin workspace is drawn at desktop width because that is where it is used. Driver and admin screens are only reachable with those roles.",
      { family: "Sketch", titleSize: 26, subSize: 14, maxChars: 150 },
    );

    const NAV = ["Home", "Track", "Routes", "Alerts", "More"];
    const PW = 290;
    const PH = 620;
    const PY = 210;
    const xs = [60, 410, 760, 1110];

    const row = (g, x, y, w, label, value, opts = {}) => {
      L.sText(g, x, y, label, { size: 9.5, color: C.muted });
      L.sText(g, x + w, y, value, { size: 10, anchor: "end", weight: opts.bold ? 700 : 400 });
      L.sLine(g, x, y + 8, x + w, y + 8, { sw: 0.8, stroke: C.hair, roughness: 0.3 });
    };

    // ---------- 1. Notifications ----------
    {
      const s = L.phone(stage, xs[0], PY, PW, PH, { label: "Alerts", route: "/notifications" });
      const g = s.g;
      let y = L.sTopBar(g, s, "Alerts", { right: "Mark all read" });
      L.sText(g, s.x, y + 14, "Route alerts", { size: 14, weight: 700 });
      L.sTag(g, s.x + 96, y + 3, "Simulated alerts");
      L.sText(g, s.x, y + 30, "Delay and arrival alerts for Route 07", { size: 9.5, color: C.muted });
      const rows = [
        ["Route 07 running about 6 min late", "Simulated · 7:58 am · Route 07", true, false],
        ["Bus BT-04 reached Mehdipatnam", "Simulated · 7:52 am · Route 07", true, false],
        ["Stop timing revised for Masab Tank", "Simulated · yesterday", false, false],
        ["Trip ended for Route 07", "Simulated · yesterday", false, true],
        ["Welcome to BusTrack", "System · 2 days ago", false, false],
      ];
      let ry = y + 50;
      rows.forEach(([title, meta, unread, swiped]) => {
        if (swiped) {
          L.sRect(g, s.x + s.w - 110, ry, 54, 52, { fill: C.ink, sw: 1 });
          L.sText(g, s.x + s.w - 83, ry + 30, "Read", { size: 9.5, anchor: "middle", weight: 700, color: C.white });
          L.sRect(g, s.x + s.w - 54, ry, 54, 52, { fill: C.ink, sw: 1 });
          L.sText(g, s.x + s.w - 27, ry + 30, "Delete", { size: 9.5, anchor: "middle", weight: 700, color: C.white });
          L.sCard(g, s.x, ry, s.w - 116, 52, { fill: C.white });
          L.sText(g, s.x + 10, ry + 22, title, { size: 10.5, weight: 400 });
          L.sText(g, s.x + 10, ry + 38, meta, { size: 8.5, color: C.muted });
          L.sText(g, s.x + s.w / 2 - 20, ry + 68, "← swipe row reveals actions", { size: 8.5, color: C.muted, anchor: "middle" });
        } else {
          L.sCircle(g, s.x + 6, ry + 18, 7, { fill: unread ? C.ink : C.white, stroke: unread ? C.ink : C.faint });
          L.sText(g, s.x + 18, ry + 22, title, { size: 10.5, weight: unread ? 700 : 400 });
          L.sText(g, s.x + 18, ry + 38, meta, { size: 8.5, color: C.muted });
          L.sLine(g, s.x, ry + 52, s.x + s.w, ry + 52, { sw: 0.8, stroke: C.hair, roughness: 0.3 });
        }
        ry += swiped ? 78 : 62;
      });
      L.sButton(g, s.x, ry + 10, s.w, 30, "Clear all notifications");
      L.sText(g, s.x + s.w / 2, ry + 58, "Asks for confirmation first", { size: 8.5, anchor: "middle", color: C.muted });
      L.sNav(g, s, NAV, 3);
      L.note(stage, xs[0], 110, ["Rows swipe to mark as read or delete,", "with button equivalents. Every alert is", "labelled Simulated until real trips exist."], [xs[0] + 150, PY + 60], { width: 300 });
    }

    // ---------- 2. Bus details ----------
    {
      const s = L.phone(stage, xs[1], PY, PW, PH, { label: "Bus details", route: "/bus-details" });
      const g = s.g;
      let y = L.sTopBar(g, s, "Bus details");
      L.sText(g, s.x, y + 14, "Bus & service details", { size: 14, weight: 700 });
      L.sText(g, s.x, y + 30, "Route 07 · Mehdipatnam", { size: 9.5, color: C.muted });
      let cy = y + 44;
      L.sCard(g, s.x, cy, s.w, 92);
      L.sText(g, s.x + 10, cy + 18, "Bus BT-04", { size: 12, weight: 700 });
      L.sTag(g, s.x + s.w - 80, cy + 8, "In service");
      row(g, s.x + 10, cy + 42, s.w - 20, "Capacity / model", "52 seats · standard");
      row(g, s.x + 10, cy + 62, s.w - 20, "Driver assignment", "Assigned");
      row(g, s.x + 10, cy + 82, s.w - 20, "Service availability", "Mon–Sat");
      cy += 104;
      L.sCard(g, s.x, cy, s.w, 92);
      L.sText(g, s.x + 10, cy + 18, "Trip & service", { size: 12, weight: 700 });
      row(g, s.x + 10, cy + 42, s.w - 20, "Trip status", "Not started");
      row(g, s.x + 10, cy + 62, s.w - 20, "Location sharing", "Off");
      row(g, s.x + 10, cy + 82, s.w - 20, "Trip started", "—");
      cy += 104;
      L.sCard(g, s.x, cy, s.w, 92);
      L.sText(g, s.x + 10, cy + 18, "Last reported location", { size: 12, weight: 700 });
      L.sTag(g, s.x + s.w - 80, cy + 8, "Simulated");
      L.sText(g, s.x + 10, cy + 40, "Between Mehdipatnam and Masab Tank", { size: 10 });
      L.sText(g, s.x + 10, cy + 56, "updated 10 s ago · accuracy ±25 m", { size: 9, color: C.muted });
      L.sText(g, s.x + 10, cy + 78, ["Becomes “Live” only while an assigned", "driver shares device GPS."], { size: 8.5, color: C.muted, lineHeight: 1.3 });
      cy += 104;
      L.sCard(g, s.x, cy, s.w, 112);
      L.sText(g, s.x + 10, cy + 18, "Contacts", { size: 12, weight: 700 });
      L.sTag(g, s.x + s.w - 116, cy + 8, "Placeholder contacts");
      row(g, s.x + 10, cy + 42, s.w - 20, "Transport office", "transport.office@example.edu");
      row(g, s.x + 10, cy + 62, s.w - 20, "Phone", "+91 XXXXX XXXXX");
      row(g, s.x + 10, cy + 82, s.w - 20, "Hours", "to be confirmed");
      L.sText(g, s.x + 10, cy + 102, "Replaced once the college confirms them", { size: 8.5, color: C.muted });
      L.sNav(g, s, NAV, -1);
      L.note(stage, xs[1], 110, ["Contacts stay placeholders until the", "transport office confirms them. The last", "location always shows its source and age."], [xs[1] + 200, PY + 330], { width: 300 });
    }

    // ---------- 3. Driver dashboard ----------
    {
      const s = L.phone(stage, xs[2], PY, PW, PH, { label: "Driver dashboard", route: "/driver  (role: driver)" });
      const g = s.g;
      let y = L.sTopBar(g, s, "Driver Dashboard", { right: "driver" });
      let cy = y + 6;
      L.sCard(g, s.x, cy, s.w, 150);
      L.sText(g, s.x + 10, cy + 18, "Trip & location sharing", { size: 12, weight: 700 });
      L.sText(g, s.x + 10, cy + 34, "Bus BT-04 · Route 07 · Mehdipatnam", { size: 9.5, color: C.muted });
      L.sButton(g, s.x + 10, cy + 46, (s.w - 28) / 2, 30, "Start trip", { primary: true, size: 11 });
      L.sButton(g, s.x + 18 + (s.w - 28) / 2, cy + 46, (s.w - 28) / 2, 30, "End trip", { size: 11 });
      L.sToggle(g, s.x + 10, cy + 92, false, "Share location (off until a trip starts)");
      L.sText(g, s.x + 10, cy + 128, "No positions have been sent. Sharing stops", { size: 8.5, color: C.muted });
      L.sText(g, s.x + 10, cy + 140, "automatically when the trip ends.", { size: 8.5, color: C.muted });
      cy += 162;
      L.sCard(g, s.x, cy, s.w, 112);
      L.sText(g, s.x + 10, cy + 18, "Current location", { size: 12, weight: 700 });
      L.sTag(g, s.x + s.w - 100, cy + 8, "Simulation mode");
      L.sImage(g, s.x + 10, cy + 30, 70, 70);
      L.sText(g, s.x + 90, cy + 44, "Waiting for device GPS", { size: 10.5, weight: 700 });
      L.sText(g, s.x + 90, cy + 60, ["Appears after Start trip.", "Real GPS mode depends on the", "backend configuration."], { size: 8.5, color: C.muted, lineHeight: 1.3 });
      cy += 124;
      L.sCard(g, s.x, cy, s.w, 112);
      L.sText(g, s.x + 10, cy + 18, "Authorization", { size: 12, weight: 700 });
      row(g, s.x + 10, cy + 42, s.w - 20, "Role", "driver");
      row(g, s.x + 10, cy + 62, s.w - 20, "Assignment", "BT-04 (buses.driver_id)");
      row(g, s.x + 10, cy + 82, s.w - 20, "Provider", "Supabase");
      row(g, s.x + 10, cy + 102, s.w - 20, "Realtime", "connected");
      cy += 124;
      L.sRect(g, s.x, cy, s.w, 56, { fill: C.slate100, sw: 1 });
      L.sText(g, s.x + 10, cy + 18, "Every report is checked on the server:", { size: 9.5, weight: 700 });
      L.sText(g, s.x + 10, cy + 32, ["role, assignment, active trip, timestamp age,", "service area and route corridor. Rejected", "reports are not stored."], { size: 8.5, color: C.muted, lineHeight: 1.3 });
      L.sNav(g, s, NAV, -1);
      L.note(stage, xs[2], 110, ["Only an assigned driver gets here. Nothing", "is sent until Start trip and the toggle;", "the server re-validates every report."], [xs[2] + 60, PY + 160], { width: 300 });
    }

    // ---------- 4. Profile ----------
    {
      const s = L.phone(stage, xs[3], PY, PW, PH, { label: "Profile", route: "/profile" });
      const g = s.g;
      let y = L.sTopBar(g, s, "Profile");
      L.sText(g, s.x, y + 14, "Account & preferences", { size: 14, weight: 700 });
      L.sText(g, s.x, y + 30, "Review your access, selected route and alerts.", { size: 9.5, color: C.muted });
      let cy = y + 44;
      L.sCard(g, s.x, cy, s.w, 78);
      L.sCircle(g, s.x + 28, cy + 30, 36, { fill: C.slate100 });
      L.sText(g, s.x + 28, cy + 34, "S", { size: 14, anchor: "middle", weight: 700 });
      L.sText(g, s.x + 56, cy + 24, "student@example.edu", { size: 10.5, weight: 700 });
      L.sTag(g, s.x + 56, cy + 32, "student");
      L.sText(g, s.x + 56, cy + 66, "Role comes from the profiles table", { size: 8.5, color: C.muted });
      L.sButton(g, s.x + s.w - 70, cy + 44, 60, 24, "Sign out", { size: 9.5 });
      cy += 90;
      L.sCard(g, s.x, cy, s.w, 66);
      L.sText(g, s.x + 10, cy + 18, "Selected route", { size: 12, weight: 700 });
      L.sText(g, s.x + 10, cy + 38, "Route 07 · Mehdipatnam", { size: 10.5 });
      L.sText(g, s.x + 10, cy + 54, "Stop: Masab Tank · published 8:10 am", { size: 8.5, color: C.muted });
      L.sButton(g, s.x + s.w - 70, cy + 20, 60, 24, "Change", { size: 9.5 });
      cy += 78;
      L.sCard(g, s.x, cy, s.w, 118);
      L.sText(g, s.x + 10, cy + 18, "Preferences", { size: 12, weight: 700 });
      L.sToggle(g, s.x + 10, cy + 30, true, "Arrival alerts");
      L.sToggle(g, s.x + 10, cy + 56, true, "Delay alerts");
      L.sToggle(g, s.x + 10, cy + 82, false, "Sound");
      L.sText(g, s.x + 10, cy + 112, "Reduced motion follows the system setting", { size: 8.5, color: C.muted });
      cy += 130;
      L.sCard(g, s.x, cy, s.w, 56);
      L.sText(g, s.x + 10, cy + 18, "Backend", { size: 12, weight: 700 });
      row(g, s.x + 10, cy + 42, s.w - 20, "Supabase", "configured · Realtime connected");
      cy += 68;
      L.sCard(g, s.x, cy, s.w, 78);
      L.sText(g, s.x + 10, cy + 18, "Cached browser data", { size: 12, weight: 700 });
      L.sText(g, s.x + 10, cy + 34, ["Route selection and cached data live in", "this browser only (bustrack:app-state:v2)."], { size: 8.5, color: C.muted, lineHeight: 1.3 });
      L.sButton(g, s.x + 10, cy + 50, s.w - 20, 22, "Reset cached browser state", { size: 9.5 });
      L.sNav(g, s, NAV, -1);
      L.note(stage, xs[3], 110, ["Role is read from the profiles table and", "cannot be changed here. Reset clears only", "this browser's cached state, not the account."], [xs[3] + 120, PY + 118], { width: 300 });
    }

    // ---------- 5. Admin workspace (desktop) ----------
    {
      const WX = 60;
      const WY = 920;
      const WW = 1100;
      const WH = 440;
      const s = L.windowFrame(stage, WX, WY, WW, WH, { label: "Admin dashboard (desktop)", route: "/admin  (role: admin)", url: "bustrack-eight.vercel.app/admin" });
      const g = s.g;
      // sidebar
      const sbW = 190;
      L.sLine(g, s.x + sbW, s.y - 10, s.x + sbW, s.y + s.h + 10, { sw: 1, stroke: C.line });
      L.sText(g, s.x, s.y + 14, "BusTrack workspace", { size: 12, weight: 700 });
      ["Dashboard", "Track bus", "Routes & Stops", "Notifications", "Bus Details", "Driver Dashboard", "Admin Dashboard", "Profile"].forEach((item, i) => {
        const iy = s.y + 40 + i * 28;
        const active = item === "Admin Dashboard";
        if (active) L.sRect(g, s.x - 4, iy - 15, sbW - 10, 24, { fill: C.slate100, sw: 1, roughness: 0.5 });
        L.sIcon(g, s.x + 2, iy - 11, 12);
        L.sText(g, s.x + 22, iy, item, { size: 10.5, weight: active ? 700 : 400 });
      });
      L.sText(g, s.x, s.y + s.h - 6, "admin@example.edu · admin", { size: 8.5, color: C.muted });
      // main
      const mx = s.x + sbW + 20;
      const mw = s.w - sbW - 20;
      L.sText(g, mx, s.y + 16, "Admin Dashboard", { size: 16, weight: 700 });
      L.sText(g, mx + mw, s.y + 16, "Signed-in role: admin · Realtime: connected", { size: 9.5, anchor: "end", color: C.muted });
      L.sText(g, mx, s.y + 44, "Route health snapshot", { size: 12, weight: 700 });
      L.sTag(g, mx + 140, s.y + 33, "Simulated telemetry");
      const statW = (mw - 30) / 4;
      [
        ["Routes", "16", "2025–26 published list"],
        ["Stops", "154", "117 located · 37 pending"],
        ["Buses", "4", "3 in service"],
        ["Active trips", "0", "no live GPS yet"],
      ].forEach(([k, v, sub], i) => {
        const x = mx + i * (statW + 10);
        L.sCard(g, x, s.y + 54, statW, 56);
        L.sText(g, x + 10, s.y + 70, k, { size: 9.5, color: C.muted });
        L.sText(g, x + 10, s.y + 94, v, { size: 18, weight: 700 });
        L.sText(g, x + 46, s.y + 94, sub, { size: 8.5, color: C.muted });
      });
      // tabs
      const ty = s.y + 136;
      L.sText(g, mx, ty, "Quick management", { size: 12, weight: 700 });
      let tx = mx;
      ["Buses", "Routes", "Stops", "Driver assignments", "Trip status"].forEach((t, i) => {
        const w = t.length * 6.2 + 20;
        if (i === 0) L.sRect(g, tx, ty + 10, w, 22, { fill: C.ink, sw: 1, roughness: 0.5 });
        L.sText(g, tx + w / 2, ty + 25, t, { size: 10, anchor: "middle", weight: i === 0 ? 700 : 400, color: i === 0 ? C.white : C.ink });
        tx += w + 6;
      });
      // table
      const tableX = mx;
      const tableY = ty + 44;
      const tableW = mw - 290;
      L.sCard(g, tableX, tableY, tableW, 168);
      const cols = [
        ["Bus number", 0],
        ["Assigned route", 80],
        ["Assigned driver", 230],
        ["Capacity", 340],
        ["Operating status", 400],
        ["", 490],
      ];
      cols.forEach(([c, dx]) => L.sText(g, tableX + 10 + dx, tableY + 18, c, { size: 9, color: C.muted, weight: 700 }));
      L.sLine(g, tableX, tableY + 26, tableX + tableW, tableY + 26, { sw: 1, stroke: C.line });
      [
        ["BT-01", "Route 02 · Tolichowki", "assigned", "52", "In service"],
        ["BT-04", "Route 07 · Mehdipatnam", "assigned", "52", "In service"],
        ["BT-07", "Route 11 · Attapur", "unassigned", "40", "Maintenance"],
        ["BT-09", "—", "unassigned", "52", "Spare"],
      ].forEach((r, i) => {
        const ry = tableY + 48 + i * 32;
        r.forEach((cell, j) => L.sText(g, tableX + 10 + cols[j][1], ry, cell, { size: 10, weight: j === 0 ? 700 : 400 }));
        L.sText(g, tableX + 10 + 490, ry, "Edit", { size: 9.5, weight: 700 });
        L.sText(g, tableX + 10 + 522, ry, "Delete", { size: 9.5, color: C.muted });
        if (i < 3) L.sLine(g, tableX, ry + 12, tableX + tableW, ry + 12, { sw: 0.8, stroke: C.hair, roughness: 0.3 });
      });
      // form
      const fx = tableX + tableW + 20;
      const fw = 270;
      L.sCard(g, fx, tableY, fw, 168);
      L.sText(g, fx + 10, tableY + 18, "Add or edit bus", { size: 11.5, weight: 700 });
      L.sField(g, fx + 10, tableY + 38, 110, 22, null, { value: "Bus number  BT-04", size: 9 });
      L.sField(g, fx + 130, tableY + 38, fw - 140, 22, null, { value: "Capacity (optional)", size: 9 });
      L.sField(g, fx + 10, tableY + 68, fw - 20, 22, null, { value: "Assigned route  ▾", size: 9 });
      L.sField(g, fx + 10, tableY + 98, fw - 20, 22, null, { value: "Assigned driver  ▾", size: 9 });
      L.sField(g, fx + 10, tableY + 128, 120, 22, null, { value: "Operating status  ▾", size: 9 });
      L.sButton(g, fx + 140, tableY + 128, fw - 150, 24, "Save bus", { primary: true, size: 10 });

      // notes beside the window
      const nx = WX + WW + 50;
      L.note(stage, nx, WY + 60, ["Health numbers are simulated telemetry", "until drivers share GPS; the tag at the", "top of the panel says so."], [WX + WW - 8, WY + 120], { width: 300 });
      L.note(stage, nx, WY + 300, ["Every write goes through /api/admin;", "the server re-reads the caller's role", "before touching buses, routes or stops."], [WX + WW - 8, WY + 358], { width: 300 });
      L.note(stage, WX, WY + WH + 64, ["Desktop-first: a sidebar replaces the phone", "navigation. The same shell collapses to the", "bottom bar on phones."], [WX + 110, WY + WH - 90], { width: 320 });
    }

    L.footer(stage, this.width, this.height, "BusTrack · docs/figures/wireframe-operations · generated by scripts/figures/render.cjs", { family: "Sketch" });
  },
};
