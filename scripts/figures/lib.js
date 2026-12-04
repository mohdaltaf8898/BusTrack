/* Drawing helpers shared by the figure sources. Runs inside the headless page
   (see render.cjs). Two vocabularies:
   - technical: crisp boxes, orthogonal arrows, Overpass ("Tech" font family)
   - sketch: rough.js strokes with Balsamiq Sans ("Sketch" font family) for
     low-fidelity wireframes. */
window.FigureLib = (() => {
  const NS = "http://www.w3.org/2000/svg";
  const C = {
    ink: "#111827",
    muted: "#5f6e84",
    faint: "#94a3b8",
    line: "#cbd5e1",
    hair: "#e5e7eb",
    canvas: "#f7f8fa",
    brand: "#1c5ff0",
    brandDark: "#164bdc",
    brand50: "#eef6ff",
    brand100: "#d9eaff",
    brand200: "#bcdaff",
    navy: "#1a388c",
    emerald: "#047857",
    emerald50: "#ecfdf5",
    amber: "#b45309",
    amber50: "#fffbeb",
    red: "#dc2626",
    red50: "#fef2f2",
    violet: "#6d28d9",
    violet50: "#f5f3ff",
    slate50: "#f8fafc",
    slate100: "#f1f5f9",
    slate200: "#e2e8f0",
    white: "#ffffff",
  };

  let seedCounter = 1;
  const nextSeed = () => seedCounter++;

  function el(name, attrs = {}, parent = null) {
    const node = document.createElementNS(NS, name);
    for (const [key, value] of Object.entries(attrs)) {
      if (value === undefined || value === null) continue;
      node.setAttribute(key, String(value));
    }
    if (parent) parent.appendChild(node);
    return node;
  }

  function makeStage(width, height) {
    const svg = el("svg", {
      id: "stage",
      xmlns: NS,
      width,
      height,
      viewBox: `0 0 ${width} ${height}`,
      "font-family": "Tech, system-ui, sans-serif",
    });
    const defs = el("defs", {}, svg);
    for (const [id, color] of Object.entries({
      ink: C.ink,
      muted: C.muted,
      brand: C.brand,
      emerald: C.emerald,
      amber: C.amber,
      red: C.red,
      violet: C.violet,
      faint: C.faint,
    })) {
      const marker = el(
        "marker",
        {
          id: `arrow-${id}`,
          viewBox: "0 0 10 10",
          refX: 9,
          refY: 5,
          markerWidth: 9,
          markerHeight: 9,
          markerUnits: "userSpaceOnUse",
          orient: "auto-start-reverse",
        },
        defs,
      );
      el("path", { d: "M 0 0 L 10 5 L 0 10 z", fill: color }, marker);
    }
    el("rect", { x: 0, y: 0, width, height, fill: C.white }, svg);
    svg.__rough = window.rough.svg(svg);
    return svg;
  }

  function group(parent, attrs = {}) {
    return el("g", attrs, parent);
  }

  // ---------- text ----------
  function text(parent, x, y, content, opts = {}) {
    const {
      size = 14,
      weight = 400,
      family = "Tech",
      anchor = "start",
      color = C.ink,
      lineHeight = 1.3,
      italic = false,
      letterSpacing,
      baseline = "auto",
      opacity,
      mono = false,
    } = opts;
    const lines = Array.isArray(content) ? content : String(content).split("\n");
    const node = el(
      "text",
      {
        x,
        y,
        "font-family": mono ? "ui-monospace, Menlo, Consolas, monospace" : family,
        "font-size": size,
        "font-weight": weight,
        "font-style": italic ? "italic" : undefined,
        fill: color,
        "text-anchor": anchor,
        "dominant-baseline": baseline === "auto" ? undefined : baseline,
        "letter-spacing": letterSpacing,
        opacity,
      },
      parent,
    );
    lines.forEach((line, index) => {
      const span = el("tspan", { x, dy: index === 0 ? 0 : size * lineHeight }, node);
      span.textContent = line === "" ? "\u00a0" : line;
    });
    return node;
  }

  function wrap(str, maxChars) {
    const words = String(str).split(/\s+/);
    const lines = [];
    let current = "";
    for (const word of words) {
      if ((current + " " + word).trim().length > maxChars && current) {
        lines.push(current);
        current = word;
      } else {
        current = (current + " " + word).trim();
      }
    }
    if (current) lines.push(current);
    return lines;
  }

  // ---------- technical primitives ----------
  function box(parent, x, y, w, h, opts = {}) {
    const { fill = C.white, stroke = C.ink, sw = 1.4, rx = 8, dash, opacity } = opts;
    return el(
      "rect",
      { x, y, width: w, height: h, rx, ry: rx, fill, stroke, "stroke-width": sw, "stroke-dasharray": dash, opacity },
      parent,
    );
  }

  // Box with a bold title and optional body lines. Returns geometry for wiring.
  function titledBox(parent, x, y, w, h, title, body = [], opts = {}) {
    const {
      fill = C.white,
      stroke = C.ink,
      sw = 1.4,
      titleSize = 15,
      bodySize = 12.5,
      titleColor = C.ink,
      bodyColor = C.muted,
      pad = 14,
      dash,
      rx = 8,
      align = "start",
      icon,
      mono = false,
    } = opts;
    const g = group(parent);
    box(g, x, y, w, h, { fill, stroke, sw, dash, rx });
    const tx = align === "middle" ? x + w / 2 : x + pad;
    text(g, tx, y + pad + titleSize * 0.8, title, { size: titleSize, weight: 650, color: titleColor, anchor: align });
    if (icon) icon(g, x + w - pad - 18, y + pad);
    if (body.length) {
      text(g, tx, y + pad + titleSize * 0.8 + titleSize * 1.25, body, {
        size: bodySize,
        color: bodyColor,
        anchor: align,
        lineHeight: 1.32,
        mono,
      });
    }
    return { x, y, w, h, cx: x + w / 2, cy: y + h / 2, right: x + w, bottom: y + h, g };
  }

  function pill(parent, x, y, label, opts = {}) {
    const { fill = C.brand50, color = C.brandDark, size = 11.5, weight = 600, stroke = "none", padX = 9, h = 20 } = opts;
    const w = Math.round(label.length * size * 0.56 + padX * 2);
    const g = group(parent);
    el("rect", { x, y, width: w, height: h, rx: h / 2, fill, stroke, "stroke-width": 1 }, g);
    text(g, x + w / 2, y + h / 2 + size * 0.36, label, { size, weight, color, anchor: "middle" });
    return { w, h, right: x + w };
  }

  function pathFromPoints(points) {
    return points.map((p, i) => `${i === 0 ? "M" : "L"} ${p[0]} ${p[1]}`).join(" ");
  }

  // Polyline arrow. opts.head: "end" | "start" | "both" | "none".
  function arrow(parent, points, opts = {}) {
    const { stroke = C.ink, sw = 1.6, dash, head = "end", color = "ink", label, labelAt = 0.5, labelOffset = -7, labelSize = 11.5, labelColor = C.muted, labelBg = true, labelSegment, labelSide = "right" } = opts;
    const g = group(parent);
    const d = pathFromPoints(points);
    el(
      "path",
      {
        d,
        fill: "none",
        stroke,
        "stroke-width": sw,
        "stroke-dasharray": dash,
        "stroke-linejoin": "round",
        "marker-end": head === "end" || head === "both" ? `url(#arrow-${color})` : undefined,
        "marker-start": head === "start" || head === "both" ? `url(#arrow-${color})` : undefined,
      },
      g,
    );
    if (label) {
      // place the label along the longest segment
      let best = null;
      for (let i = 1; i < points.length; i++) {
        const len = Math.hypot(points[i][0] - points[i - 1][0], points[i][1] - points[i - 1][1]);
        if (labelSegment !== undefined ? i - 1 === labelSegment : !best || len > best.len) best = { len, a: points[i - 1], b: points[i] };
      }
      const lx = best.a[0] + (best.b[0] - best.a[0]) * labelAt;
      const ly = best.a[1] + (best.b[1] - best.a[1]) * labelAt;
      const horizontal = Math.abs(best.b[1] - best.a[1]) < Math.abs(best.b[0] - best.a[0]);
      const lines = Array.isArray(label) ? label : [label];
      const widest = Math.max(...lines.map((l) => l.length)) * labelSize * 0.55 + 8;
      const height = lines.length * labelSize * 1.25 + 4;
      const tx = horizontal ? lx : labelSide === "left" ? lx - 8 - widest + 8 : lx + 8;
      const ty = horizontal ? ly + labelOffset - (lines.length - 1) * labelSize * 1.25 : ly - height / 2 + labelSize;
      if (labelBg) {
        el(
          "rect",
          {
            x: horizontal ? tx - widest / 2 : tx - 4,
            y: ty - labelSize,
            width: widest,
            height,
            fill: C.white,
            opacity: 0.92,
            rx: 3,
          },
          g,
        );
      }
      text(g, tx, ty, lines, { size: labelSize, color: labelColor, anchor: horizontal ? "middle" : "start", weight: 500 });
    }
    return g;
  }

  // Orthogonal connector between two points with one bend ("h": horizontal first).
  function elbow(parent, from, to, opts = {}) {
    const { via = "h", mid } = opts;
    let points;
    if (via === "h") {
      const m = mid ?? (from[0] + to[0]) / 2;
      points = [from, [m, from[1]], [m, to[1]], to];
    } else {
      const m = mid ?? (from[1] + to[1]) / 2;
      points = [from, [from[0], m], [to[0], m], to];
    }
    // drop zero-length middle segments
    const cleaned = points.filter((p, i) => i === 0 || p[0] !== points[i - 1][0] || p[1] !== points[i - 1][1]);
    return arrow(parent, cleaned, opts);
  }

  function legend(parent, x, y, items, opts = {}) {
    const { size = 11.5, gap = 22 } = opts;
    const g = group(parent);
    items.forEach((item, i) => {
      const yy = y + i * gap;
      if (item.swatch) {
        el("rect", { x, y: yy - 9, width: 26, height: 14, rx: 3, fill: item.swatch, stroke: item.stroke || C.line }, g);
      } else {
        el("path", {
          d: `M ${x} ${yy - 2} L ${x + 26} ${yy - 2}`,
          stroke: item.stroke || C.ink,
          "stroke-width": item.sw || 1.6,
          "stroke-dasharray": item.dash,
          "marker-end": item.head === false ? undefined : `url(#arrow-${item.color || "ink"})`,
          fill: "none",
        }, g);
      }
      text(g, x + 34, yy + 2, item.label, { size, color: C.muted });
    });
    return g;
  }

  function caption(parent, x, y, title, subtitle, opts = {}) {
    const { family = "Tech", titleSize = 24, subSize = 13, color = C.ink, maxChars = 150 } = opts;
    const g = group(parent);
    text(g, x, y, title, { size: titleSize, weight: 700, family, color });
    if (subtitle) {
      text(g, x, y + titleSize * 1.15, wrap(subtitle, maxChars), { size: subSize, color: C.muted, family, lineHeight: 1.35 });
    }
    return g;
  }

  function footer(parent, width, height, label, opts = {}) {
    const { family = "Tech" } = opts;
    text(parent, width - 28, height - 18, label, { size: 10.5, color: C.faint, anchor: "end", family });
  }

  // ---------- circuit symbols (technical) ----------
  function wire(parent, points, opts = {}) {
    const { stroke = C.ink, sw = 1.8, dash } = opts;
    return el("path", { d: pathFromPoints(points), fill: "none", stroke, "stroke-width": sw, "stroke-dasharray": dash, "stroke-linejoin": "round" }, parent);
  }

  function junction(parent, x, y, color = C.ink) {
    return el("circle", { cx: x, cy: y, r: 3.2, fill: color }, parent);
  }

  function pin(parent, x, y, label, opts = {}) {
    const { side = "right", color = C.ink, size = 10.5 } = opts;
    const g = group(parent);
    el("circle", { cx: x, cy: y, r: 2.6, fill: C.white, stroke: color, "stroke-width": 1.4 }, g);
    text(g, side === "right" ? x - 7 : x + 7, y + size * 0.36, label, { size, anchor: side === "right" ? "end" : "start", color: C.muted, weight: 500 });
    return g;
  }

  // IEC resistor box along a horizontal or vertical run centred at (x, y)
  function resistor(parent, x, y, label, opts = {}) {
    const { vertical = false, len = 34, thick = 11, color = C.ink } = opts;
    const g = group(parent);
    if (vertical) {
      el("rect", { x: x - thick / 2, y: y - len / 2, width: thick, height: len, fill: C.white, stroke: color, "stroke-width": 1.6 }, g);
      text(g, x + thick / 2 + 6, y + 4, label, { size: 10.5, color: C.muted });
    } else {
      el("rect", { x: x - len / 2, y: y - thick / 2, width: len, height: thick, fill: C.white, stroke: color, "stroke-width": 1.6 }, g);
      text(g, x, y - thick / 2 - 5, label, { size: 10.5, color: C.muted, anchor: "middle" });
    }
    return g;
  }

  function capacitor(parent, x, y, label, opts = {}) {
    const { color = C.ink, labelSide = "right" } = opts;
    const g = group(parent);
    el("path", { d: `M ${x - 12} ${y - 4} L ${x + 12} ${y - 4} M ${x - 12} ${y + 4} L ${x + 12} ${y + 4}`, stroke: color, "stroke-width": 2.2, fill: "none" }, g);
    el("path", { d: `M ${x} ${y - 16} L ${x} ${y - 4} M ${x} ${y + 4} L ${x} ${y + 16}`, stroke: color, "stroke-width": 1.8 }, g);
    text(g, labelSide === "right" ? x + 16 : x - 16, y + 4, label, { size: 10.5, color: C.muted, anchor: labelSide === "right" ? "start" : "end" });
    return g;
  }

  function ground(parent, x, y, color = C.ink) {
    const g = group(parent);
    el("path", { d: `M ${x} ${y} L ${x} ${y + 8} M ${x - 11} ${y + 8} L ${x + 11} ${y + 8} M ${x - 7} ${y + 13} L ${x + 7} ${y + 13} M ${x - 3} ${y + 18} L ${x + 3} ${y + 18}`, stroke: color, "stroke-width": 1.8, fill: "none" }, g);
    return g;
  }

  function led(parent, x, y, label, opts = {}) {
    const { color = C.ink } = opts;
    const g = group(parent);
    // triangle pointing down with bar, two emission arrows
    el("path", { d: `M ${x - 8} ${y - 8} L ${x + 8} ${y - 8} L ${x} ${y + 6} z`, fill: C.white, stroke: color, "stroke-width": 1.6 }, g);
    el("path", { d: `M ${x - 8} ${y + 6} L ${x + 8} ${y + 6}`, stroke: color, "stroke-width": 1.8 }, g);
    el("path", { d: `M ${x + 9} ${y - 4} l 8 -6 M ${x + 9} ${y + 2} l 8 -6`, stroke: color, "stroke-width": 1.3, "marker-end": "url(#arrow-ink)" }, g);
    text(g, x + 22, y + 4, label, { size: 10.5, color: C.muted });
    return g;
  }

  function fuse(parent, x, y, label) {
    const g = group(parent);
    el("rect", { x: x - 16, y: y - 6, width: 32, height: 12, fill: C.white, stroke: C.ink, "stroke-width": 1.6 }, g);
    el("path", { d: `M ${x - 16} ${y} L ${x + 16} ${y}`, stroke: C.ink, "stroke-width": 1.2 }, g);
    text(g, x, y - 11, label, { size: 10.5, color: C.muted, anchor: "middle" });
    return g;
  }

  function battery(parent, x, y, label) {
    const g = group(parent);
    el("path", { d: `M ${x - 10} ${y - 14} L ${x + 10} ${y - 14} M ${x - 5} ${y - 7} L ${x + 5} ${y - 7} M ${x - 10} ${y} L ${x + 10} ${y} M ${x - 5} ${y + 7} L ${x + 5} ${y + 7}`, stroke: C.ink, "stroke-width": 2.4, fill: "none" }, g);
    text(g, x + 16, y - 1, label, { size: 10.5, color: C.muted });
    return g;
  }

  // ---------- sketch primitives (rough.js) ----------
  function roughOf(parent) {
    let node = parent;
    while (node && !node.__rough) node = node.parentNode;
    return node.__rough;
  }

  function sRect(parent, x, y, w, h, opts = {}) {
    const rc = roughOf(parent);
    const { fill, fillStyle = "solid", roughness = 0.9, stroke = C.ink, sw = 1.5, hachureGap = 7, fillWeight = 0.8, bowing = 0.8 } = opts;
    const node = rc.rectangle(x, y, w, h, {
      fill,
      fillStyle,
      roughness,
      bowing,
      stroke,
      strokeWidth: sw,
      hachureGap,
      fillWeight,
      seed: nextSeed(),
      hachureAngle: -41,
    });
    parent.appendChild(node);
    return node;
  }

  function sLine(parent, x1, y1, x2, y2, opts = {}) {
    const rc = roughOf(parent);
    const { roughness = 0.8, stroke = C.ink, sw = 1.4, bowing = 0.8 } = opts;
    const node = rc.line(x1, y1, x2, y2, { roughness, stroke, strokeWidth: sw, bowing, seed: nextSeed() });
    parent.appendChild(node);
    return node;
  }

  function sPolyline(parent, points, opts = {}) {
    const rc = roughOf(parent);
    const { roughness = 0.8, stroke = C.ink, sw = 1.4 } = opts;
    const node = rc.linearPath(points, { roughness, stroke, strokeWidth: sw, seed: nextSeed() });
    parent.appendChild(node);
    return node;
  }

  function sCurve(parent, points, opts = {}) {
    const rc = roughOf(parent);
    const { roughness = 0.8, stroke = C.ink, sw = 1.6 } = opts;
    const node = rc.curve(points, { roughness, stroke, strokeWidth: sw, seed: nextSeed() });
    parent.appendChild(node);
    return node;
  }

  function sCircle(parent, cx, cy, d, opts = {}) {
    const rc = roughOf(parent);
    const { fill, fillStyle = "solid", roughness = 0.9, stroke = C.ink, sw = 1.4 } = opts;
    const node = rc.circle(cx, cy, d, { fill, fillStyle, roughness, stroke, strokeWidth: sw, seed: nextSeed(), hachureGap: 4, fillWeight: 1 });
    parent.appendChild(node);
    return node;
  }

  function sText(parent, x, y, content, opts = {}) {
    return text(parent, x, y, content, { family: "Sketch", ...opts });
  }

  // Hand-drawn arrow from (x1,y1) to (x2,y2) with an optional label.
  function sArrow(parent, x1, y1, x2, y2, opts = {}) {
    const { stroke = C.ink, sw = 1.5, label, labelSize = 13, curve = 0 } = opts;
    const g = group(parent);
    if (curve) {
      const mx = (x1 + x2) / 2;
      const my = (y1 + y2) / 2;
      const dx = x2 - x1;
      const dy = y2 - y1;
      const len = Math.hypot(dx, dy) || 1;
      const cx = mx - (dy / len) * curve;
      const cy = my + (dx / len) * curve;
      sCurve(g, [
        [x1, y1],
        [cx, cy],
        [x2, y2],
      ], { stroke, sw });
      const angle = Math.atan2(y2 - cy, x2 - cx);
      sArrowHead(g, x2, y2, angle, { stroke, sw });
    } else {
      sLine(g, x1, y1, x2, y2, { stroke, sw });
      sArrowHead(g, x2, y2, Math.atan2(y2 - y1, x2 - x1), { stroke, sw });
    }
    if (label) {
      sText(g, (x1 + x2) / 2, (y1 + y2) / 2 - 9, label, { size: labelSize, anchor: "middle", color: C.muted });
    }
    return g;
  }

  function sArrowHead(parent, x, y, angle, opts = {}) {
    const { stroke = C.ink, sw = 1.5, size = 11 } = opts;
    const a1 = angle + Math.PI * 0.8;
    const a2 = angle - Math.PI * 0.8;
    sLine(parent, x, y, x + Math.cos(a1) * size, y + Math.sin(a1) * size, { stroke, sw });
    sLine(parent, x, y, x + Math.cos(a2) * size, y + Math.sin(a2) * size, { stroke, sw });
  }

  // Placeholder text lines ("greeking")
  function squiggle(parent, x, y, w, opts = {}) {
    const { lines = 3, gap = 9, last = 0.6, stroke = C.faint, sw = 1.3 } = opts;
    for (let i = 0; i < lines; i++) {
      const width = i === lines - 1 ? w * last : w;
      sLine(parent, x, y + i * gap, x + width, y + i * gap, { stroke, sw, roughness: 0.6 });
    }
    return y + lines * gap;
  }

  function sButton(parent, x, y, w, h, label, opts = {}) {
    const { primary = false, size = 12 } = opts;
    const g = group(parent);
    sRect(g, x, y, w, h, { fill: primary ? C.ink : C.white, fillStyle: "solid", sw: 1.4 });
    sText(g, x + w / 2, y + h / 2 + size * 0.36, label, { size, anchor: "middle", weight: 700, color: primary ? C.white : C.ink });
    return g;
  }

  function sField(parent, x, y, w, h, label, opts = {}) {
    const { value, size = 11.5 } = opts;
    const g = group(parent);
    if (label) sText(g, x, y - 5, label, { size: size - 0.5, color: C.muted });
    sRect(g, x, y, w, h, { fill: C.white, sw: 1.2, roughness: 0.7 });
    if (value) sText(g, x + 9, y + h / 2 + size * 0.36, value, { size, color: C.faint });
    return g;
  }

  function sToggle(parent, x, y, on, label) {
    const g = group(parent);
    sRect(g, x, y, 30, 16, { fill: on ? C.ink : C.white, fillStyle: "solid", sw: 1.2, roughness: 0.6 });
    sCircle(g, on ? x + 22 : x + 8, y + 8, 11, { fill: C.white, sw: 1.2 });
    if (label) sText(g, x + 38, y + 12, label, { size: 11.5, color: C.ink });
    return g;
  }

  function sIcon(parent, x, y, s = 14) {
    // generic icon placeholder: square with a diagonal cross
    const g = group(parent);
    sRect(g, x, y, s, s, { fill: C.white, sw: 1.1, roughness: 0.6 });
    sLine(g, x, y, x + s, y + s, { sw: 1, stroke: C.faint, roughness: 0.4 });
    sLine(g, x + s, y, x, y + s, { sw: 1, stroke: C.faint, roughness: 0.4 });
    return g;
  }

  function sImage(parent, x, y, w, h, opts = {}) {
    const g = group(parent);
    sRect(g, x, y, w, h, { fill: C.slate100, sw: 1.2, ...opts });
    sLine(g, x, y, x + w, y + h, { sw: 1, stroke: C.faint, roughness: 0.5 });
    sLine(g, x + w, y, x, y + h, { sw: 1, stroke: C.faint, roughness: 0.5 });
    return g;
  }

  // A phone frame. Returns the screen rect and a cursor helper.
  function phone(parent, x, y, w, h, opts = {}) {
    const { label, route, notch = true } = opts;
    const g = group(parent);
    sRect(g, x, y, w, h, { fill: C.white, sw: 2.2, roughness: 1.1 });
    if (notch) sRect(g, x + w / 2 - 28, y + 8, 56, 7, { fill: C.ink, fillStyle: "solid", sw: 1, roughness: 0.6 });
    // home indicator
    sLine(g, x + w / 2 - 30, y + h - 9, x + w / 2 + 30, y + h - 9, { sw: 2.2, roughness: 0.5 });
    if (label) {
      sText(g, x + w / 2, y + h + 26, label, { size: 15, weight: 700, anchor: "middle" });
      if (route) sText(g, x + w / 2, y + h + 44, route, { size: 12.5, anchor: "middle", color: C.muted, mono: true });
    }
    const screen = { x: x + 12, y: y + 24, w: w - 24, h: h - 44, g };
    return screen;
  }

  // Desktop/tablet window frame
  function windowFrame(parent, x, y, w, h, opts = {}) {
    const { label, route, url } = opts;
    const g = group(parent);
    sRect(g, x, y, w, h, { fill: C.white, sw: 2, roughness: 1 });
    sLine(g, x, y + 26, x + w, y + 26, { sw: 1.2, roughness: 0.6 });
    [0, 1, 2].forEach((i) => sCircle(g, x + 16 + i * 16, y + 13, 8, { fill: C.white, sw: 1.1 }));
    sRect(g, x + 70, y + 7, w * 0.45, 13, { fill: C.slate50, sw: 1, roughness: 0.5 });
    if (url) sText(g, x + 78, y + 17, url, { size: 10, color: C.faint, mono: true });
    if (label) {
      sText(g, x + w / 2, y + h + 26, label, { size: 15, weight: 700, anchor: "middle" });
      if (route) sText(g, x + w / 2, y + h + 44, route, { size: 12.5, anchor: "middle", color: C.muted, mono: true });
    }
    return { x: x + 12, y: y + 38, w: w - 24, h: h - 50, g };
  }

  // Bottom navigation inside a phone screen
  function sNav(parent, screen, items, activeIndex = 0) {
    const g = group(parent);
    const h = 46;
    const y = screen.y + screen.h - h;
    sLine(g, screen.x - 6, y, screen.x + screen.w + 6, y, { sw: 1.2, roughness: 0.5 });
    const cell = screen.w / items.length;
    items.forEach((item, i) => {
      const cx = screen.x + cell * i + cell / 2;
      sIcon(g, cx - 7, y + 7, 14);
      sText(g, cx, y + 36, item, { size: 9.5, anchor: "middle", color: i === activeIndex ? C.ink : C.muted, weight: i === activeIndex ? 700 : 400 });
      if (i === activeIndex) sLine(g, cx - 12, y + 42, cx + 12, y + 42, { sw: 2, roughness: 0.4 });
    });
    return y;
  }

  // Top app bar inside a phone screen
  function sTopBar(parent, screen, title, opts = {}) {
    const { right, size = 14 } = opts;
    const g = group(parent);
    sText(g, screen.x, screen.y + 16, title, { size, weight: 700 });
    if (right) sText(g, screen.x + screen.w, screen.y + 16, right, { size: 11, anchor: "end", color: C.muted });
    sLine(g, screen.x - 6, screen.y + 26, screen.x + screen.w + 6, screen.y + 26, { sw: 1, roughness: 0.5, stroke: C.line });
    return screen.y + 36;
  }

  function sCard(parent, x, y, w, h, opts = {}) {
    return sRect(parent, x, y, w, h, { fill: C.white, sw: 1.2, roughness: 0.8, ...opts });
  }

  function sTag(parent, x, y, label, opts = {}) {
    const { size = 9.5, filled = false } = opts;
    const w = label.length * size * 0.58 + 12;
    const g = group(parent);
    sRect(g, x, y, w, 15, { fill: filled ? C.ink : C.white, fillStyle: "solid", sw: 1, roughness: 0.6 });
    sText(g, x + w / 2, y + 11, label, { size, anchor: "middle", weight: 700, color: filled ? C.white : C.ink });
    return { w, right: x + w };
  }

  // Handwritten callout note with a leader line to a target point.
  function note(parent, x, y, lines, target, opts = {}) {
    const { size = 13, width, color = C.navy } = opts;
    const g = group(parent);
    const arr = Array.isArray(lines) ? lines : wrap(lines, 30);
    const w = width || Math.max(...arr.map((l) => l.length)) * size * 0.54 + 20;
    const h = arr.length * size * 1.3 + 16;
    sRect(g, x, y, w, h, { fill: C.amber50, sw: 1.2, roughness: 1, stroke: color });
    sText(g, x + 10, y + 8 + size, arr, { size, color, lineHeight: 1.3 });
    if (target) {
      // start at the side closest to target
      const sx = target[0] < x ? x : target[0] > x + w ? x + w : x + w / 2;
      const sy = target[1] < y ? y : target[1] > y + h ? y + h : y + h / 2;
      sArrow(g, sx, sy, target[0], target[1], { stroke: color, sw: 1.3, curve: 14 });
    }
    return { x, y, w, h };
  }

  return {
    C,
    el,
    group,
    makeStage,
    text,
    wrap,
    box,
    titledBox,
    pill,
    arrow,
    elbow,
    legend,
    caption,
    footer,
    wire,
    junction,
    pin,
    resistor,
    capacitor,
    ground,
    led,
    fuse,
    battery,
    sRect,
    sLine,
    sPolyline,
    sCurve,
    sCircle,
    sText,
    sArrow,
    squiggle,
    sButton,
    sField,
    sToggle,
    sIcon,
    sImage,
    phone,
    windowFrame,
    sNav,
    sTopBar,
    sCard,
    sTag,
    note,
  };
})();
