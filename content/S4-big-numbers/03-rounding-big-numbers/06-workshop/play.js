// One, two or three whistles: choose a step, guess where the goat rests, and then see every step from which she would have come to the same place.
Tales.start('goat-whistle', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi', INK = '#3b3a36', DARK = '#6b4a2c', MOST = 9999;
  const big = m => (m < 10000 ? String(m) : String(m).replace(/\B(?=(\d{3})+$)/g, '\u202f'));
  const PLACES = [
    { step: 10, name: vi ? 'cửa sổ' : 'window', call: vi ? '1 hồi còi' : '1 whistle' },
    { step: 100, name: vi ? 'cửa' : 'door', call: vi ? '2 hồi còi' : '2 whistles' },
    { step: 1000, name: vi ? 'hòn đá' : 'stone', call: vi ? '3 hồi còi' : '3 whistles' }];
  let n = 3449, which = 1, rest = null, chalk = false, note = '';
  const svg = el('svg', { viewBox: '0 0 640 290', role: 'img' });
  const say = el('p', { class: 'say', 'aria-live': 'polite' });
  const step = () => PLACES[which].step;
  const low = () => Math.floor(n / step()) * step();
  const high = () => low() + step();
  const near = () => Math.floor((n + step() / 2) / step()) * step();
  // the piece of stairs from half a step below the lower place to half a step above the higher one
  const x = m => 50 + (m - low() + step() / 2) * 540 / (2 * step());
  const y = m => 232 - (x(m) - 50) * 0.16;
  const path = (d, fill, more = {}) => el('path', { d, fill, ...more });
  const words = (u, v, t, size = 24, fill = INK) => el('text', { x: u, y: v, 'font-size': size, 'font-weight': 600, 'text-anchor': 'middle', fill }, String(t));

  function place(m) {
    const u = x(m), v = y(m), line = { stroke: DARK, 'stroke-width': 3, 'stroke-linejoin': 'round' };
    if (which === 0) return el('g', {}, el('rect', { x: u - 19, y: v - 104, width: 38, height: 46, rx: 3, fill: '#bfe3ee', ...line }), path(`M${u} ${v - 104} v46 M${u - 19} ${v - 81} h38`, 'none', { stroke: DARK, 'stroke-width': 2 }));
    if (which === 1) return el('g', {}, path(`M${u - 27} ${v} V${v - 72} Q${u - 27} ${v - 100} ${u} ${v - 100} Q${u + 27} ${v - 100} ${u + 27} ${v - 72} V${v} Z`, '#3f78b5', line), el('circle', { cx: u + 17, cy: v - 38, r: 3.6, fill: '#e2b13c' }));
    return path(`M${u - 30} ${v} Q${u - 32} ${v - 54} ${u} ${v - 56} Q${u + 32} ${v - 54} ${u + 30} ${v} Z`, '#fff', line);
  }
  // the tip of the front hoof is at 0, 0; a goat that rests has her legs under her
  function goat(u, v, look, lies) {
    const body = lies
      ? 'M-70 -46 L-20 -48 L-8 -64 Q-12 -76 -24 -78 L-22 -82 Q-6 -82 -2 -66 L10 -56 L8 -48 L-2 -48 L-2 -40 L-5 -34 L-7 -46 Q-8 -34 -14 -28 L-2 -25 L-2 -20 H-62 Q-74 -30 -72 -44 L-82 -50 L-79 -54 Z'
      : 'M-70 -46 L-20 -48 L-8 -64 Q-12 -76 -24 -78 L-22 -82 Q-6 -82 -2 -66 L10 -56 L8 -48 L-2 -48 L-2 -40 L-5 -34 L-7 -46 Q-8 -34 -14 -28 L0 0 L-8 0 L-22 -24 L-52 -24 L-56 0 L-64 0 L-66 -26 Q-74 -34 -72 -44 L-82 -50 L-79 -54 Z';
    const inner = el('g', { transform: `translate(0 ${lies ? 20 * .8 : 0}) scale(${.8 * look} .8)`, stroke: INK, 'stroke-width': 2.4, 'stroke-linejoin': 'round' },
      path(body, '#fffdf7'), path('M-52 -47 H-32 L-34 -32 H-50 Z', '#c98f4e'), el('circle', { cx: -3, cy: -57, r: 2.4, fill: INK, stroke: 'none' }));
    return el('g', { transform: `translate(${u} ${v})` }, inner);
  }
  const first = () => Math.max(0, rest - step() / 2), last = () => rest + step() / 2 - 1;

  function draw(moved) {
    const from = Math.max(0, low() - step() / 2), to = high() + step() / 2, a = x(from), b = x(to), parts = [
      el('rect', { x: 0, y: 0, width: 640, height: 290, fill: '#f3ead4' }),
      path(`M${a} ${y(from)} L${b} ${y(to)} V290 H${a} Z`, '#c99a62', { stroke: DARK, 'stroke-width': 2.4 })];
    for (let m = from; m <= to; m += step() / 10) parts.push(el('line', { x1: x(m), y1: y(m), x2: x(m), y2: y(m) + 9, stroke: DARK, 'stroke-width': 1.8 }));
    if (chalk) {
      const u = x(first()), v = x(last() + 1);                               // one step is as wide as the way to the next one
      parts.push(path(`M${u} ${y(first()) - 2} L${v} ${y(last() + 1) - 2} v12 L${u} ${y(first()) + 10} Z`, '#fff', { stroke: '#8a7f6a', 'stroke-width': 1.4 }));
    }
    for (const m of [low(), high()]) parts.push(place(m), words(x(m), y(m) + 36, big(m)));
    parts.push(el('circle', { cx: x(n), cy: y(n), r: 5, fill: '#c2410c' }));
    const here = rest ?? n, beast = goat(x(here), y(here), rest !== null && rest < n ? -1 : 1, rest !== null);
    parts.push(beast);
    svg.replaceChildren(...parts);
    svg.setAttribute('aria-label', vi ? `Cầu thang từ ${big(low())} đến ${big(high())}. Cô dê đang ở ${big(here)}.` : `The stairs from ${big(low())} to ${big(high())}. The goat is at ${big(here)}.`);
    if (moved && rest !== n && beast.animate && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      beast.animate([{ transform: `translate(${x(n)}px, ${y(n)}px)` }, { transform: `translate(${x(rest)}px, ${y(rest)}px)` }], { duration: 900, easing: 'ease-in-out' });
    }
  }
  function ask() {
    rest = null; chalk = false;
    draw(false);
    const p = PLACES[which], there = n % step() === 0;
    say.textContent = note + (there
      ? (vi ? `Cô dê ở bậc ${big(n)}, mà ở đó có sẵn ${p.name}. Cô nghỉ luôn tại chỗ. Em chọn bậc khác đi.` : `The goat is on step ${big(n)}, and there is a ${p.name} already. She can rest where she is. Choose another step.`)
      : (vi ? `Cô dê ở bậc ${big(n)}. ${p.call}: hãy nghỉ ở ${p.name} gần nhất. Cô sẽ đi đâu? Em đoán trước nhé.` : `The goat is on step ${big(n)}. ${p.call}: rest at the nearest ${p.name}. Where will she go? Guess first.`));
    note = '';
    down.textContent = `↓ ${big(low())}`; up.textContent = `${big(high())} ↑`;
    down.setAttribute('aria-label', vi ? `Đoán: cô dê đi xuống ${big(low())}` : `Guess: she goes down to ${big(low())}`);
    up.setAttribute('aria-label', vi ? `Đoán: cô dê đi lên ${big(high())}` : `Guess: she goes up to ${big(high())}`);
    down.disabled = up.disabled = there; where.disabled = true;
    number.textContent = big(n);
    calls.forEach((c, i) => c.setAttribute('aria-pressed', String(i === which)));
    calls.forEach((c, i) => { c.style.outline = i === which ? `3px solid ${INK}` : 'none'; });
  }
  const many = k => (vi ? `${k} bậc` : `${k} step${k === 1 ? '' : 's'}`);
  function go(guess) {
    if (rest !== null) return;
    rest = near();
    const a = n - low(), b = high() - n;
    draw(true);
    const tie = a === b ? (vi ? ' Đúng chính giữa thì đi lên.' : ' In the exact middle one goes up.') : '';
    const you = guess === rest ? (vi ? 'Em đoán đúng như thế.' : 'That is what you said.') : (vi ? 'Em đã đoán khác.' : 'You said something else.');
    say.textContent = vi ? `Xuống ${big(low())} là ${many(a)}, lên ${big(high())} là ${many(b)}.${tie} Vậy ${big(n)} ≈ ${big(rest)}. ${you} Cô dê còn có thể đi từ những bậc nào tới đây?`
      : `Down to ${big(low())} it is ${many(a)}, and up to ${big(high())} it is ${many(b)}.${tie} So ${big(n)} ≈ ${big(rest)}. ${you} From which other steps could she have come here?`;
    down.disabled = up.disabled = true; where.disabled = false;
  }
  function show() {
    chalk = true;
    draw(false);
    const k = last() - first() + 1;
    say.textContent = vi ? `Từ bậc ${big(first())} đến bậc ${big(last())}. Đó là ${k} bậc, và bậc nào cũng dẫn tới ${big(rest)}.` : `From step ${big(first())} to step ${big(last())}. These are ${k} steps, and each of them leads to ${big(rest)}.`;
    if (!first()) say.textContent += vi ? ' Ở đây chỉ có một nửa dải phấn, vì cầu thang bắt đầu từ 0.' : ' This is only half a band, because the stairs begin at 0.';
    where.disabled = true;
  }
  const button = (label, title, f, size = '1.15rem') => el('button', { type: 'button', 'aria-label': title, onclick: f, style: `font-size:${size};min-width:3.2rem;min-height:3rem` }, label);
  const by = d => button(`${d < 0 ? '−' : '+'}${Math.abs(d)}`, vi ? `${d < 0 ? 'Bớt' : 'Thêm'} ${Math.abs(d)}` : `${Math.abs(d)} ${d < 0 ? 'less' : 'more'}`, () => {
    if (n + d < 0 || n + d > MOST) note = vi ? 'Cô dê đi từ bậc 0 đến bậc 9999 thôi. ' : 'The goat walks from step 0 to step 9999. ';
    else n += d;
    ask();
  });
  const down = button('', '', () => go(low())), up = button('', '', () => go(high()));
  const where = button(vi ? 'Xem các bậc ấy' : 'Show these steps', vi ? 'Bôi phấn lên mọi bậc dẫn tới chỗ này' : 'Chalk every step that leads here', show);
  const number = el('span', { style: 'font-size:1.3rem;font-weight:600;min-width:4rem;text-align:center' });
  const calls = PLACES.map((p, i) => button(`${p.call}: ${p.name}`, vi ? `${p.call}: ${p.name} gần nhất` : `${p.call}: the nearest ${p.name}`, () => { which = i; ask(); }, '1.05rem'));
  box.append(svg, say, el('div', { class: 'row' }, down, up, where), el('div', { class: 'row' }, ...calls),
    el('div', { class: 'row' }, number), el('div', { class: 'row' }, ...[-1000, -100, -10, -1].map(by)), el('div', { class: 'row' }, ...[1, 10, 100, 1000].map(by)));
  ask();
});
