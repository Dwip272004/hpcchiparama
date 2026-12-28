// Hand-drawn (in code) chip graphics. No stock renders.
(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const NAVY = '#081d36', GOLD = '#d89c10', PAPER = '#f2eee4';
  const rand = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const hash = s => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 2147483646, 7) + 1;
  const fit = cv => {
    const d = Math.min(devicePixelRatio || 1, 2), w = cv.clientWidth, h = cv.clientHeight;
    if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = w * d; cv.height = h * d; }
    const g = cv.getContext('2d'); g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h);
    return [g, w, h];
  };

  /* ---------- hero floorplan (SVG, blocks are links) ---------- */
  const die = document.getElementById('die');
  if (die) {
    const r = rand(41), NS = 'http://www.w3.org/2000/svg';
    const el = (tag, attrs, parent) => { const n = document.createElementNS(NS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); parent.appendChild(n); return n; };
    const svg = el('svg', { viewBox: '0 0 600 600', role: 'group', 'aria-label': 'Chip floorplan with links to services' }, die);
    let order = 0;
    const draw = (tag, attrs, parent = svg) => { const n = el(tag, { ...attrs, pathLength: 1, class: (attrs.class || '') + ' ink' }, parent); n.style.setProperty('--d', `${(order++ % 140) * 14}ms`); return n; };

    draw('rect', { x: 30, y: 30, width: 540, height: 540 });
    draw('rect', { x: 66, y: 66, width: 468, height: 468 });
    for (let i = 0; i < 17; i++) {
      const p = 78 + i * 27;
      [[p, 38, 15, 20], [p, 542, 15, 20], [38, p, 20, 15], [542, p, 20, 15]].forEach(([x, y, w, h]) => draw('rect', { x, y, width: w, height: h, class: 'pad' }));
    }
    const blocks = [
      ['RTL', 'rtl-architecture', 80, 80, 200, 150, 'rows'], ['VERIFY', 'verification', 292, 80, 122, 150, 'grid'],
      ['SRAM', 'physical-design', 426, 80, 94, 224, 'mem'], ['ANALOG', 'analog-mixed-signal', 80, 242, 132, 160, 'coil'],
      ['DFT', 'dft', 224, 242, 190, 100, 'chain'], ['FPGA', 'fpga-emulation', 224, 354, 112, 166, 'grid'],
      ['EMBEDDED', 'silicon-embedded', 348, 316, 172, 204, 'rows'], ['SERDES', 'analog-mixed-signal', 80, 414, 132, 106, 'lanes'],
    ];
    blocks.forEach(([name, page, x, y, w, h, kind]) => {
      const a = el('a', { href: `${page}.html`, class: 'blk', 'aria-label': `${name}: open the page` }, svg);
      draw('rect', { x, y, width: w, height: h, class: 'body' }, a);
      const g = el('g', { class: 'fill' }, a);
      if (kind === 'rows') for (let yy = y + 30; yy < y + h - 8; yy += 9) for (let xx = x + 8; xx < x + w - 14;) { const cw = 5 + r() * 16; el('rect', { x: xx, y: yy, width: Math.min(cw, x + w - 8 - xx), height: 6, opacity: .25 + r() * .55 }, g); xx += cw + 2; }
      if (kind === 'grid') for (let yy = y + 30; yy < y + h - 14; yy += 18) for (let xx = x + 10; xx < x + w - 16; xx += 18) el('rect', { x: xx, y: yy, width: 12, height: 12, opacity: r() > .6 ? .8 : .2 }, g);
      if (kind === 'mem') for (let yy = y + 30; yy < y + h - 10; yy += 6) el('rect', { x: x + 10, y: yy, width: w - 20, height: 2.5, opacity: .5 }, g);
      if (kind === 'coil') for (let i = 0; i < 6; i++) draw('rect', { x: x + 16 + i * 9, y: y + 36 + i * 9, width: w - 32 - i * 18, height: h - 52 - i * 18, class: 'wire' }, a);
      if (kind === 'chain') { let d = `M${x + 10} ${y + 34}`; for (let i = 0; i < 6; i++) d += `H${i % 2 ? x + 10 : x + w - 10}v11`; draw('path', { d, class: 'wire' }, a); }
      if (kind === 'lanes') for (let i = 0; i < 4; i++) draw('path', { d: `M${x + 10} ${y + 36 + i * 18}h24l10 ${-8}h30l10 8h${w - 94}`, class: 'wire' }, a);
      el('text', { x: x + 9, y: y + 19 }, a).textContent = name;
    });
    for (let i = 0; i < 26; i++) {
      const x = 80 + r() * 440, y = [236, 348, 408, 310][i % 4] + r() * 4;
      draw('path', { d: `M${x} ${y}h${(r() - .5) * 120}v${(r() - .5) * 46}`, class: 'route' });
    }
    const hair = el('path', { class: 'hair', d: '' }, svg), xy = document.getElementById('xy');
    svg.addEventListener('pointermove', e => {
      const b = svg.getBoundingClientRect(), x = (e.clientX - b.left) / b.width * 600, y = (e.clientY - b.top) / b.height * 600;
      hair.setAttribute('d', `M0 ${y}H600M${x} 0V600`);
      xy.textContent = `x ${String(Math.round(x * 8)).padStart(4, '0')} · y ${String(Math.round(y * 8)).padStart(4, '0')}`;
    });
    svg.addEventListener('pointerleave', () => hair.setAttribute('d', ''));
  }

  /* ---------- analog + digital = mixed signal ---------- */
  const waves = document.getElementById('waves');
  if (waves) {
    let px = .5;
    const paint = () => {
      const [g, w, h] = fit(waves), b = waves.getBoundingClientRect();
      const k = calm ? 1 : Math.min(1, Math.max(0, (innerHeight - b.top) / (innerHeight * .75)));
      g.strokeStyle = 'rgba(8,29,54,.1)'; g.lineWidth = 1;
      for (let x = 0; x <= w; x += 32) { g.beginPath(); g.moveTo(x + .5, 0); g.lineTo(x + .5, h); g.stroke(); }
      const cycles = 4 + px * 4;
      const line = (fn, color, width) => { g.strokeStyle = color; g.lineWidth = width; g.beginPath(); for (let x = 0; x <= w; x++) { const y = fn(x / w); x ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); };
      const sine = t => Math.sin(t * cycles * Math.PI * 2), square = t => sine(t) >= 0 ? 1 : -1;
      const gap = (1 - k) * h * .27, amp = h * .15;
      g.globalAlpha = 1 - k * .75;
      line(t => h / 2 - gap - sine(t) * amp, GOLD, 2.5);
      line(t => h / 2 + gap - square(t) * amp, NAVY, 2.5);
      g.globalAlpha = k;
      line(t => h / 2 - (Math.floor((sine(t) + 1) * 4.999) / 4.999 - 1) * h * .3, NAVY, 3);
      line(t => h / 2 - sine(t) * h * .3, GOLD, 1.5);
      g.globalAlpha = 1;
      g.fillStyle = NAVY; g.font = '12px "IBM Plex Mono", monospace';
      if (k < .5) { g.fillText('analog', 8, h / 2 - gap - amp - 8); g.fillText('digital', 8, h / 2 + gap + amp + 18); }
      else g.fillText('mixed signal', 8, 16);
    };
    waves.addEventListener('pointermove', e => { px = (e.clientX - waves.getBoundingClientRect().left) / waves.clientWidth; paint(); });
    addEventListener('scroll', paint, { passive: true }); addEventListener('resize', paint); paint();
  }

  /* ---------- scroll-driven design flow ---------- */
  const stage = document.getElementById('stage');
  if (stage) {
    const mono = (g, s) => g.font = `${s}px "IBM Plex Mono", monospace`;
    const dim = 'rgba(242,238,228,.22)';
    const scenes = [
      (g, w, h, p) => { // specification
        const lines = ['1.  SCOPE', 'clk        500 MHz target', 'power      < 250 mW', 'interfaces SPI · I2C · LPDDR', 'temp       -40 … 125 °C', 'test       scan + MBIST', 'signoff    agreed ▮'];
        mono(g, Math.max(12, w / 34)); let n = Math.floor(p * lines.join('').length);
        lines.forEach((l, i) => { g.fillStyle = i ? PAPER : GOLD; g.fillText(l.slice(0, Math.max(0, n)), w * .1, h * .2 + i * h * .1); n -= l.length; g.fillStyle = dim; g.fillRect(w * .1, h * .2 + i * h * .1 + 9, w * .8, 1); });
      },
      (g, w, h, p) => { // RTL
        const code = ['module pulse_sync (', '  input  logic clk, rst_n, d,', '  output logic pulse', ');', '  logic [2:0] q;', '  always_ff @(posedge clk or negedge rst_n)', "    if (!rst_n) q <= '0;", '    else        q <= {q[1:0], d};', '  assign pulse = q[1] & ~q[2];', 'endmodule'];
        mono(g, Math.max(10, w / 44)); let n = Math.floor(p * code.join('').length);
        code.forEach((l, i) => { const y = h * .14 + i * h * .078; g.fillStyle = dim; g.fillText(String(i + 1).padStart(2), w * .05, y); g.fillStyle = /module|logic|always|assign|if|else/.test(l) ? GOLD : PAPER; g.fillText(l.slice(0, Math.max(0, n)), w * .13, y); n -= l.length; });
      },
      (g, w, h, p) => { // verification waveform + coverage
        const names = ['clk', 'rst_n', 'req', 'ack', 'data']; const r = rand(9);
        mono(g, 12);
        names.forEach((nm, i) => {
          const y = h * .14 + i * h * .12; g.fillStyle = PAPER; g.fillText(nm, w * .04, y);
          g.strokeStyle = i ? PAPER : GOLD; g.lineWidth = 1.6; g.beginPath(); let x = w * .18, v = 0; g.moveTo(x, y);
          while (x < w * .18 + w * .76 * p) { const step = i ? 18 + r() * 46 : 14; const nv = i === 1 ? 1 : v ^ 1; g.lineTo(x, y - nv * h * .06); x = Math.min(x + step, w * .94); g.lineTo(x, y - nv * h * .06); v = nv; if (x >= w * .94) break; }
          g.stroke();
        });
        g.strokeStyle = dim; g.strokeRect(w * .04, h * .8, w * .9, h * .07); g.fillStyle = GOLD; g.fillRect(w * .04, h * .8, w * .9 * p, h * .07);
        g.fillStyle = PAPER; g.fillText(`coverage ${Math.round(p * 100)}%`, w * .04, h * .94);
      },
      (g, w, h, p) => { // scan chain
        const cols = 8, rows = 6, cw = w * .84 / cols, ch = h * .76 / rows, total = cols * rows, lit = Math.floor(p * total);
        for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
          const n = j * cols + (j % 2 ? cols - 1 - i : i), x = w * .08 + i * cw, y = h * .12 + j * ch;
          g.strokeStyle = n < lit ? GOLD : dim; g.lineWidth = 1.4; g.strokeRect(x + cw * .2, y + ch * .22, cw * .6, ch * .56);
          if (n < lit) { g.fillStyle = 'rgba(216,156,16,.28)'; g.fillRect(x + cw * .2, y + ch * .22, cw * .6, ch * .56); }
        }
        g.strokeStyle = GOLD; g.lineWidth = 2; g.beginPath();
        for (let n = 0; n < lit; n++) { const j = Math.floor(n / cols), i = j % 2 ? cols - 1 - n % cols : n % cols; const x = w * .08 + i * cw + cw / 2, y = h * .12 + j * ch + ch / 2; n ? g.lineTo(x, y) : g.moveTo(x, y); }
        g.stroke(); mono(g, 12); g.fillStyle = PAPER; g.fillText('scan_in → scan_out', w * .08, h * .95);
      },
      (g, w, h, p) => { // placement and routing
        const r = rand(77), e = 1 - (1 - p) ** 3; const cells = [];
        for (let row = 0; row < 13; row++) for (let x = w * .08; x < w * .9;) { const cw = 10 + r() * 34; const tx = x, ty = h * .1 + row * h * .062, sx = r() * w, sy = r() * h; const X = sx + (tx - sx) * e, Y = sy + (ty - sy) * e; g.fillStyle = r() > .82 ? GOLD : 'rgba(242,238,228,.5)'; g.fillRect(X, Y, Math.min(cw, w * .92 - tx), h * .04); cells.push([tx, ty]); x += cw + 3; }
        if (p > .7) { g.strokeStyle = GOLD; g.lineWidth = 1; g.globalAlpha = (p - .7) / .3; for (let i = 0; i < 34; i++) { const a = cells[Math.floor(r() * cells.length)], b = cells[Math.floor(r() * cells.length)]; g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); } g.globalAlpha = 1; }
      },
      (g, w, h, p) => { // FPGA fabric configuring
        const r = rand(5), n = 9, s = Math.min(w, h) * .8 / n, ox = (w - s * n) / 2, oy = (h - s * n) / 2;
        for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const t = r(); g.strokeStyle = dim; g.lineWidth = 1; g.strokeRect(ox + i * s + 5, oy + j * s + 5, s - 10, s - 10); if (t < p * .65) { g.fillStyle = t < p * .2 ? GOLD : 'rgba(242,238,228,.45)'; g.fillRect(ox + i * s + 9, oy + j * s + 9, s - 18, s - 18); } }
        mono(g, 12); g.fillStyle = PAPER; g.fillText(p < 1 ? 'loading bitstream…' : 'software running on prototype', ox, oy + s * n + 20);
      },
      (g, w, h, p) => { // oscilloscope
        g.strokeStyle = dim; g.lineWidth = 1;
        for (let i = 0; i <= 10; i++) { g.beginPath(); g.moveTo(w * .06 + i * w * .088, h * .1); g.lineTo(w * .06 + i * w * .088, h * .82); g.stroke(); }
        for (let j = 0; j <= 8; j++) { g.beginPath(); g.moveTo(w * .06, h * .1 + j * h * .09); g.lineTo(w * .94, h * .1 + j * h * .09); g.stroke(); }
        g.strokeStyle = GOLD; g.lineWidth = 2.5; g.beginPath();
        for (let x = 0; x <= w * .88 * p; x++) { const t = x / (w * .88), up = t > .18, y = h * .66 - (up ? h * .4 * (1 - Math.exp(-(t - .18) * 14) * Math.cos((t - .18) * 70)) : 0); x ? g.lineTo(w * .06 + x, y) : g.moveTo(w * .06 + x, y); }
        g.stroke(); mono(g, 12); g.fillStyle = PAPER; g.fillText(p < 1 ? 'CH1 power-on…' : 'CH1 rail settled — first silicon alive', w * .06, h * .92);
      },
    ];
    const steps = [...document.querySelectorAll('.steps li')];
    let current = -1, start = 0, raf = 0;
    const frame = now => {
      const [g, w, h] = fit(stage), p = calm ? 1 : Math.min(1, (now - start) / 1900);
      scenes[current](g, w, h, p);
      if (p < 1) raf = requestAnimationFrame(frame);
    };
    const show = i => {
      if (i === current) return;
      current = i; start = performance.now(); cancelAnimationFrame(raf); raf = requestAnimationFrame(frame);
      steps.forEach((s, n) => s.classList.toggle('now', n === i));
      document.getElementById('stageNo').textContent = `0${i + 1}`;
      document.getElementById('stageName').textContent = steps[i].querySelector('h3').textContent;
    };
    const pick = () => {
      const line = innerHeight * (innerWidth > 900 ? .5 : .72);
      let best = 0;
      steps.forEach((s, i) => { if (s.getBoundingClientRect().top < line) best = i; });
      show(best);
    };
    addEventListener('scroll', pick, { passive: true });
    addEventListener('resize', () => { current = -1; pick(); });
    pick();
  }

  /* ---------- small drawings for the service rows ---------- */
  document.querySelectorAll('canvas[data-art]').forEach(cv => {
    const paint = () => {
      const [g, w, h] = fit(cv); if (!w) return;
      const r = rand(hash(cv.dataset.art));
      g.strokeStyle = GOLD; g.fillStyle = GOLD; g.lineWidth = 1.2;
      for (let i = 0; i < 22; i++) { let x = r() * w, y = Math.round(r() * h / 8) * 8; g.beginPath(); g.moveTo(x, y); x += 20 + r() * 60; g.lineTo(x, y); const dy = (r() > .5 ? 1 : -1) * 16; g.lineTo(x + 16, y + dy); g.lineTo(x + 40, y + dy); g.stroke(); g.fillRect(x + 39, y + dy - 2.5, 5, 5); }
    };
    paint(); addEventListener('resize', paint);
    cv.closest('a').addEventListener('pointerenter', paint);
  });

  /* ---------- ownership slider ---------- */
  const own = document.getElementById('own');
  own?.addEventListener('input', () => document.querySelectorAll('[data-model]').forEach(d => d.hidden = d.dataset.model !== own.value));
})();
