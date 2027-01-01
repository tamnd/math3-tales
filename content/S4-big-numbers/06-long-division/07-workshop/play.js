// The quay: the child says how many each boat gets, sees it lie in the boats, and opens what is left. Beside it the written division grows.
Tales.start('open-tins', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi';
  const some = (n, k) => vi ? `${n} ${['hộp', 'thỏi', 'viên lẻ'][k]}` : `${n} ${['tin', 'roll', 'single'][k]}${n === 1 ? '' : 's'}`;
  const W = vi ? {
    sum: (n, d) => `${n} : ${d}`, pick: 'Chọn số kẹo và số thuyền', digits: 'Mỗi thuyền được mấy?', next: 'Làm tiếp',
    ask: (now, k, d) => `Trên bến có ${some(now, k)}, và có ${d} thuyền. Mỗi thuyền được mấy ${['hộp', 'thỏi', 'viên'][k]}?`,
    many: (b, n, k) => `Nhiều quá! Đến thuyền số ${b} thì ${n ? `còn có ${some(n, k)}` : 'hết kẹo'}. Em thử số khác nhé.`,
    few: (left, k, d) => `Ít quá! Trên bến vẫn còn ${some(left, k)}, mà có ${d} thuyền. Mỗi thuyền vẫn được thêm nữa. Em thử số khác nhé.`,
    fits: (q, gone, left, k, d) => q ? `Vừa khít. Đã chia ${some(gone, k)}, ${left ? `còn lại ${some(left, k)}, không đủ cho ${d} thuyền.` : 'không còn gì.'}` : `Đúng rồi. Có ${some(left, k)} thì không đủ cho ${d} thuyền. Chẳng ai được, và ta viết số 0.`,
    open: (left, k) => left ? `Mở ${some(left, k)} ra!` : `Chia tiếp ${['', 'các thỏi', 'các viên lẻ'][k + 1]}`,
    done: (n, d, q, r) => ` Chia xong: ${n} : ${d} = ${q}${r ? ` (dư ${r})` : ''}.`, again: 'Giờ em chọn một phép chia khác.', picture: 'Bến thuyền', each: 'mỗi thuyền', left: 'trên bến',
  } : {
    sum: (n, d) => `${n} ÷ ${d}`, pick: 'Choose the peppermints and the boats', digits: 'How many for each boat?', next: 'Go on',
    ask: (now, k, d) => `On the quay there ${now === 1 ? 'is' : 'are'} ${some(now, k)}, and there are ${d} boats. How many ${['tins', 'rolls', 'singles'][k]} does each boat get?`,
    many: (b, n, k) => `Too much! Boat ${b} gets ${n ? `only ${some(n, k)}` : 'nothing'}. Try another number.`,
    few: (left, k, d) => `Too little! On the quay there are still ${some(left, k)}, and there are ${d} boats. Each boat can get more. Try another number.`,
    fits: (q, gone, left, k, d) => q ? `It fits. ${some(gone, k)} handed out, and ${left ? `${some(left, k)} left. That is not enough for ${d} boats.` : 'nothing is left.'}` : `Right. ${some(left, k)} ${left === 1 ? 'is' : 'are'} not enough for ${d} boats. Nobody gets one, and we write 0.`,
    open: (left, k) => left ? `Open ${some(left, k)}!` : `Share the ${['', 'rolls', 'singles'][k + 1]}`,
    done: (n, d, q, r) => ` All is shared: ${n} ÷ ${d} = ${q}${r ? ` remainder ${r}` : ''}.`, again: 'Now choose another one.', picture: 'The quay', each: 'each boat', left: 'on the quay',
  };
  const SUMS = [[738, 6], [785, 5], [428, 4], [871, 7]], COLOURS = ['#cf4a3c', '#3f78b5', '#edc03e', '#f4f1e6', '#8161ab', '#ee9dba', '#5f8f5b', '#d9822b'], INK = '#2b2b2b';
  let n, d, rounds, k, now, given, phase;              // k: 0 tins, 1 rolls, 2 singles. rounds: what is written already. given: the number in the boats, or null.
  const svg = el('svg', { viewBox: `0 0 420 ${vi ? 372 : 474}`, role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' });
  const text = (x, y, words, size = 24, fill = INK, at = 'middle') => { const t = el('text', { x, y, 'font-family': 'Helvetica, Arial, sans-serif', 'font-size': size, 'font-weight': 700, 'text-anchor': at, fill }); t.textContent = words; svg.append(t); };
  const line = (...p) => svg.append(el('path', { d: p.join(' '), fill: 'none', stroke: INK, 'stroke-width': 2 }));

  // One tin, roll or single with its middle at (x, y); w is the room that it has.
  const thing = (kind, x, y, w) => {
    const g = el('g', { transform: `translate(${x} ${y}) scale(${w / 36})`, stroke: '#4a5a55', 'stroke-width': 1.6 });
    if (kind === 0) g.append(el('rect', { x: -13, y: -8, width: 26, height: 19, rx: 2, fill: '#3f8f5b' }), el('rect', { x: -15, y: -13, width: 30, height: 6, rx: 2, fill: '#e3eaed' }));
    if (kind === 1) { g.append(el('rect', { x: -16, y: -6, width: 32, height: 12, rx: 3, fill: '#3f8f5b' })); for (let i = 0; i < 10; i++) g.append(el('rect', { x: -13.6 + 2.75 * i, y: -3.5, width: 2, height: 7, fill: '#fff', stroke: 'none' })); }
    if (kind === 2) g.append(el('circle', { r: 9, fill: '#fff', stroke: '#55806a', 'stroke-width': 2 }));
    svg.append(g);
  };

  const written = top => {
    const C = 26, L = 26, digits = String(n), x0 = vi ? 120 : 176, col = c => x0 + C * (c + .5), put = (last, y, number) => [...String(number)].forEach((t, i, all) => text(col(last - all.length + 1 + i), y, t));
    const y = top + (vi ? 26 : 50), end = x0 + C * digits.length;
    put(digits.length - 1, y, n);
    if (vi) { text(end + 8 + C * .7, y, d); line('M', end + 6, y - 23, 'V', y + 34); line('M', end + 6, y + 8, 'h', C * 3 + 14); }
    else { text(x0 - C * .85, y, d); line('M', x0 - 9, y + 8, 'Q', x0 + 1, y - 8, x0 - 9, y - 23, 'H', end + 6); }
    let at = y;
    rounds.forEach((r, c) => {
      const width = String(r.now).length, quiet = !vi && c && !r.q;
      text(vi ? end + 8 + C * (c + .7) : col(c), vi ? y + 32 : y - 29, r.q);
      if (!vi && !quiet) { at += L; put(c, at, r.q * d); text(col(c - width) + 3, at, '−'); line('M', col(c - width + 1) - 12, at + 6, 'H', col(c) + 12); }
      if (!quiet || c + 1 < digits.length) { at += L + (vi ? 0 : 3); put(c, at, r.now - r.q * d); }      // nobody gets one: the rest stands there once more
      if (c + 1 < digits.length && (rounds.length > c + 1 || phase === 'ask')) text(col(c + 1), at, digits[c + 1], 24, '#256b40');
    });
  };

  const draw = () => {
    const q = given ?? 0, left = Math.max(0, now - q * d), cell = 400 / d;
    svg.replaceChildren(el('rect', { width: 420, height: 142, fill: '#d9cfbd' }), el('rect', { y: 142, width: 420, height: 92, fill: '#9dcbd8' }), el('rect', { y: 234, width: 420, height: 240, fill: '#fffdf4' }));
    for (let i = 0; i < left; i++) thing(k, 30 + 40 * (i % 10), 22 + 27 * Math.floor(i / 10), 36);
    let x = 400;                                       // what nobody has touched yet waits at the right edge
    for (let j = 2; j > k; j--) { for (let i = 0; i < +String(n)[j]; i++) { thing(j, x, 126, j === 1 ? 24 : 20); x -= j === 1 ? 25 : 14; } x -= 14; }
    for (let b = 0; b < d; b++) {
      const mx = 10 + cell * (b + .5), here = Math.max(0, Math.min(q, now - b * q)), step = Math.min(20, cell / 3.1);
      for (let i = 0; i < here; i++) thing(k, mx + step * (i % 3 - 1), 193 - 17 * Math.floor(i / 3), step * .98);
      svg.append(el('path', { d: `M${mx - cell * .45} 204 h${cell * .9} q-4 22 -12 22 h${24 - cell * .9} q-8 0 -12 -22 Z`, fill: COLOURS[b], stroke: '#3b3a36', 'stroke-width': 1.6 }));
      text(mx, 221, b + 1, 15, [2, 3, 5].includes(b) ? INK : '#fff');
    }
    written(238);
    svg.setAttribute('aria-label', `${W.picture}: ${W.sum(n, d)}, ${W.left} ${some(left, k)}, ${W.each} ${some(q, k)}`);
  };
  const button = (words, f) => el('button', { type: 'button', onclick: f }, words);
  const sums = el('div', { class: 'row', role: 'group', 'aria-label': W.pick }, ...SUMS.map(([a, b]) => button(W.sum(a, b), () => begin(a, b, true))));
  const digits = el('div', { class: 'row', role: 'group', 'aria-label': W.digits }, ...Array.from({ length: 10 }, (_, q) => button(q, () => share(q))));
  const go = button('', () => open()), on = el('div', { class: 'row', role: 'group', 'aria-label': W.next }, go);
  const show = (words, move) => {
    draw(); say.textContent = words;
    for (const [row, seen] of [[digits, phase === 'ask'], [on, phase === 'open']]) { row.hidden = !seen; row.style.display = seen ? '' : 'none'; }
    [...sums.children].forEach((b, i) => b.setAttribute('aria-pressed', SUMS[i][0] === n));
    if (move) (phase === 'ask' ? digits.firstChild : phase === 'open' ? go : sums.children[SUMS.findIndex(s => s[0] === n)]).focus({ preventScroll: true });
  };
  const begin = (a, b, move) => { n = a; d = b; rounds = []; k = 0; now = +String(n)[0]; given = null; phase = 'ask'; show(W.ask(now, k, d), move); };
  const share = q => {
    given = q;
    const left = now - q * d;
    if (left < 0) { const b = Math.floor(now / q); return show(W.many(b + 1, now - b * q, k)); }
    if (left >= d) return show(W.few(left, k, d));
    rounds.push({ now, q });
    phase = k === 2 ? 'done' : 'open';
    let words = W.fits(q, q * d, left, k, d);
    if (phase === 'done') words += W.done(n, d, rounds.map(r => r.q).join(''), left) + ' ' + W.again; else go.textContent = W.open(left, k);
    show(words, true);
  };
  const open = () => { const r = rounds.at(-1); k++; now = (r.now - r.q * d) * 10 + +String(n)[k]; given = null; phase = 'ask'; show(W.ask(now, k, d), true); };
  box.append(svg, say, digits, on, sums);
  begin(738, 6);
});
