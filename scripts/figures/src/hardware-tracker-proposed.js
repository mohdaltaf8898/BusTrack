window.FIGURE = {
  width: 1600,
  height: 940,
  draw(stage, L) {
    const { C } = L;
    const RED = "#dc2626";
    const ORANGE = "#ea580c";
    const AMBER = "#b45309";
    const BLUE = "#1c5ff0";

    L.caption(
      stage,
      40,
      54,
      "Proposed on-bus GPS tracker — optional hardware, not part of the current prototype",
      "BusTrack takes positions from the assigned driver's phone today. If the college later wants a fixed unit on each bus, this is the reference wiring: an ESP32 reads a GPS module and sends the same POST /api/locations over the mobile network. It would also need a device-credential path on the server, which does not exist yet.",
      { maxChars: 165 },
    );
    const stamp = L.group(stage);
    L.el("rect", { x: 1330, y: 30, width: 230, height: 36, rx: 6, fill: C.red50, stroke: RED, "stroke-width": 2 }, stamp);
    L.text(stamp, 1445, 54, "PROPOSAL · NOT BUILT", { size: 14, weight: 800, anchor: "middle", color: RED, letterSpacing: 1 });

    // ---------- modules ----------
    // Module boxes: bold title at the top, descriptive text at the bottom, so
    // pin labels along the sides never collide with either.
    const module = (x, y, w, h, title, body) => {
      const g = L.group(stage);
      L.box(g, x, y, w, h, { fill: C.slate50, stroke: C.ink, sw: 1.6, rx: 10 });
      L.text(g, x + 16, y + 28, title, { size: 15, weight: 650 });
      L.text(g, x + 16, y + h - 12 - (body.length - 1) * 14, body, { size: 11, color: C.muted, lineHeight: 1.27 });
      return { x, y, w, h, right: x + w, bottom: y + h, cx: x + w / 2 };
    };
    const esp = module(560, 140, 220, 400, "ESP32 DevKit V1", ["3.3 V logic, Wi-Fi/BLE, 240 MHz", "two hardware UARTs used"]);
    const gps = module(1000, 140, 220, 150, "u-blox NEO-6M GPS", ["NMEA at 9600 baud, 1 Hz", "ceramic patch antenna"]);
    const gsm = module(1000, 330, 220, 190, "SIM800L GSM/GPRS (2G)", ["HTTPS over GPRS, 2.8 V logic,", "2 A bursts while transmitting,", "micro-SIM with a data plan"]);
    const buck = (x, y, title, body) => {
      const g = L.group(stage);
      L.box(g, x, y, 170, 70, { fill: C.white, stroke: C.ink, sw: 1.4, rx: 8 });
      L.text(g, x + 12, y + 22, title, { size: 13, weight: 650 });
      L.text(g, x + 12, y + 38, body, { size: 10.5, color: C.muted });
      return { x, y, right: x + 170, bottom: y + 70, pinY: y + 56 };
    };
    const buck1 = buck(280, 150, "Buck converter 1", "LM2596 · 12–24 V in → 5.0 V out");
    const buck2 = buck(280, 260, "Buck converter 2", "LM2596 · 12–24 V in → 4.0 V, 2 A");
    const Y5 = buck1.pinY; // 206
    const Y4 = buck2.pinY; // 316

    // antennas
    const antenna = (x, y) => {
      L.el("path", { d: `M ${x} ${y} L ${x} ${y - 22} M ${x - 10} ${y - 22} L ${x + 10} ${y - 22} L ${x} ${y - 8} z`, stroke: C.ink, "stroke-width": 1.6, fill: C.white }, stage);
    };
    antenna(1195, 140);
    antenna(1195, 330);
    L.text(stage, 1195, 108, "antenna", { size: 9.5, color: C.muted, anchor: "middle" });

    // ---------- pins ----------
    L.pin(stage, esp.x, Y5, "VIN (5 V)", { side: "left" });
    L.pin(stage, esp.right, 160, "3V3", { side: "right" });
    L.pin(stage, esp.right, 190, "GPIO16 · RX2", { side: "right" });
    L.pin(stage, esp.right, 220, "GPIO17 · TX2", { side: "right" });
    L.pin(stage, esp.right, 300, "GPIO26 · RX1", { side: "right" });
    L.pin(stage, esp.right, 330, "GPIO27 · TX1", { side: "right" });
    L.pin(stage, esp.right, 470, "GPIO2 · LED", { side: "right" });
    L.pin(stage, 670, esp.bottom, "", {});
    L.text(stage, 680, esp.bottom + 16, "GND", { size: 10.5, color: C.muted, weight: 500 });
    L.pin(stage, gps.x, 180, "VCC 3.3 V", { side: "left" });
    L.pin(stage, gps.x, 215, "TX", { side: "left" });
    L.pin(stage, gps.x, 240, "RX", { side: "left" });
    L.pin(stage, gps.right, 205, "GND", { side: "right" });
    L.pin(stage, gsm.x, 400, "TXD", { side: "left" });
    L.pin(stage, gsm.x, 425, "RXD", { side: "left" });
    L.pin(stage, gsm.right, 370, "VCC 4.0 V", { side: "right" });
    L.pin(stage, 1110, gsm.bottom, "", {});
    L.text(stage, 1120, gsm.bottom + 16, "GND", { size: 10.5, color: C.muted, weight: 500 });
    L.pin(stage, buck1.x, Y5, "IN+", { side: "left" });
    L.pin(stage, buck1.right, Y5, "OUT+", { side: "right" });
    L.pin(stage, buck2.x, Y4, "IN+", { side: "left" });
    L.pin(stage, buck2.right, Y4, "OUT+", { side: "right" });

    // ---------- power ----------
    L.battery(stage, 90, 250, "");
    L.text(stage, 108, 253, ["Bus battery", "12 V or 24 V"], { size: 10.5, color: C.muted, lineHeight: 1.25 });
    L.wire(stage, [[90, 236], [90, Y5], [134, Y5]], { stroke: RED });
    L.fuse(stage, 150, Y5, "fuse 2 A");
    L.wire(stage, [[166, Y5], [buck1.x, Y5]], { stroke: RED });
    L.junction(stage, 230, Y5, RED);
    L.wire(stage, [[230, Y5], [230, Y4], [buck2.x, Y4]], { stroke: RED });
    L.wire(stage, [[90, 257], [90, 276]]);
    L.ground(stage, 90, 276);
    L.text(stage, 112, 290, "chassis / battery −", { size: 9.5, color: C.muted });
    L.wire(stage, [[365, buck1.bottom], [365, 232]]);
    L.ground(stage, 365, 232);
    L.wire(stage, [[365, buck2.bottom], [365, 342]]);
    L.ground(stage, 365, 342);
    L.wire(stage, [[buck1.right, Y5], [esp.x, Y5]], { stroke: RED });
    L.text(stage, 505, Y5 - 8, "5 V", { size: 10.5, anchor: "middle", color: RED, weight: 600 });
    L.wire(stage, [[buck2.right, Y4], [470, Y4], [470, 640], [1400, 640], [1400, 370], [gsm.right, 370]], { stroke: ORANGE });
    L.text(stage, 880, 632, "4.0 V rail, sized for 2 A bursts; keep the run short and thick", { size: 10.5, anchor: "middle", color: ORANGE, weight: 600 });
    L.junction(stage, 1320, 370, ORANGE);
    L.wire(stage, [[1320, 370], [1320, 404]], { stroke: ORANGE });
    L.capacitor(stage, 1320, 420, "");
    L.wire(stage, [[1320, 436], [1320, 452]]);
    L.ground(stage, 1320, 452);
    L.text(stage, 1320, 488, ["1000 µF 16 V", "close to the module"], { size: 9.5, color: C.muted, anchor: "middle", lineHeight: 1.25 });
    L.wire(stage, [[670, esp.bottom], [670, 562]]);
    L.ground(stage, 670, 562);
    L.wire(stage, [[1110, gsm.bottom], [1110, 542]]);
    L.ground(stage, 1110, 542);
    L.wire(stage, [[gps.right, 205], [1250, 205], [1250, 215]]);
    L.ground(stage, 1250, 215);
    L.wire(stage, [[esp.right, 160], [900, 160], [900, 180], [gps.x, 180]], { stroke: AMBER });
    L.text(stage, 840, 152, "3.3 V", { size: 10.5, anchor: "middle", color: AMBER, weight: 600 });

    // ---------- data ----------
    L.wire(stage, [[gps.x, 215], [860, 215], [860, 190], [esp.right, 190]], { stroke: BLUE });
    L.wire(stage, [[esp.right, 220], [840, 220], [840, 240], [gps.x, 240]], { stroke: BLUE });
    L.text(stage, 930, 209, "GPS → MCU", { size: 9.5, anchor: "middle", color: BLUE });
    L.text(stage, 930, 254, "MCU → GPS (optional config)", { size: 9.5, anchor: "middle", color: BLUE });
    L.wire(stage, [[gsm.x, 400], [860, 400], [860, 300], [esp.right, 300]], { stroke: BLUE });
    L.text(stage, 930, 394, "modem → MCU (direct)", { size: 9.5, anchor: "middle", color: BLUE });
    L.wire(stage, [[esp.right, 330], [830, 330], [830, 425], [873, 425]], { stroke: BLUE });
    L.resistor(stage, 890, 425, "10 kΩ");
    L.wire(stage, [[907, 425], [gsm.x, 425]], { stroke: BLUE });
    L.junction(stage, 948, 425, BLUE);
    L.wire(stage, [[948, 425], [948, 453]], { stroke: BLUE });
    L.resistor(stage, 948, 470, "20 kΩ", { vertical: true });
    L.wire(stage, [[948, 487], [948, 502]]);
    L.ground(stage, 948, 502);
    L.text(stage, 1000, 582, ["divider: 3.3 V → 2.2 V", "for the 2.8 V RXD input"], { size: 9.5, color: C.muted, lineHeight: 1.25, anchor: "middle" });

    L.wire(stage, [[esp.right, 470], [813, 470]], { stroke: BLUE });
    L.resistor(stage, 830, 470, "330 Ω");
    L.wire(stage, [[847, 470], [880, 470], [880, 530]], { stroke: BLUE });
    L.led(stage, 880, 540, "status");
    L.wire(stage, [[880, 546], [880, 560]]);
    L.ground(stage, 880, 560);

    // ---------- notes ----------
    L.titledBox(stage, 40, 720, 500, 150, "Firmware sketch (ESP32, Arduino core)", [
      "•  read NMEA from the GPS at 1 Hz; keep the last valid fix and its time",
      "•  every 10 s: HTTPS POST /api/locations over GPRS with",
      "   { busId, lat, lng, accuracy, recordedAt }",
      "•  back off when there is no fix or no network; never resend an old fix",
      "   as if it were new",
      "•  LED: one blink = fix, two = sent, fast = error; watchdog resets a hung modem",
    ], { fill: C.white, bodySize: 12 });
    L.titledBox(stage, 570, 720, 520, 150, "Server change required before this unit can post anything", [
      "The current API accepts only a signed-in driver's JWT. A fixed unit needs",
      "a per-bus device credential (stored hashed, revocable, mapped to buses.id)",
      "and must pass the same gates as a phone: active trip, timestamp age,",
      "Hyderabad service area, verified route corridor, rate limit.",
      "",
      "None of this exists today, so this page is a proposal, not a feature.",
    ], { fill: C.amber50, stroke: AMBER, titleColor: AMBER, bodySize: 12 });
    L.titledBox(stage, 1120, 720, 440, 150, "Indicative parts, per bus", [
      "ESP32 DevKit V1  ×1",
      "u-blox NEO-6M module with patch antenna  ×1",
      "SIM800L + GSM antenna + data SIM  ×1",
      "   (use a 4G Cat-1 module where 2G is switched off)",
      "LM2596 buck converter  ×2  (5.0 V and 4.0 V)",
      "1000 µF 16 V, 10 kΩ, 20 kΩ, 330 Ω, 3 mm LED",
      "2 A blade fuse + holder, IP54 enclosure, wiring",
    ], { fill: C.white, bodySize: 11.5 });

    L.text(stage, 1120, 900, "Legend:", { size: 11, weight: 700 });
    [
      ["5 V", RED],
      ["4.0 V", ORANGE],
      ["3.3 V", AMBER],
      ["data (UART, GPIO)", BLUE],
      ["ground", C.ink],
    ].reduce((x, [label, color]) => {
      L.el("path", { d: `M ${x} 896 L ${x + 20} 896`, stroke: color, "stroke-width": 2.4 }, stage);
      L.text(stage, x + 25, 900, label, { size: 10.5, color: C.muted });
      return x + 25 + label.length * 6 + 16;
    }, 1175);
    L.text(stage, 40, 900, "Indicative wiring for a report. Verify pin functions, current limits and the modem's supply voltage against the module datasheets before building.", { size: 11, color: C.muted, italic: true });

    L.footer(stage, this.width, this.height, "BusTrack · docs/figures/hardware-tracker-proposed · generated by scripts/figures/render.cjs");
  },
};
