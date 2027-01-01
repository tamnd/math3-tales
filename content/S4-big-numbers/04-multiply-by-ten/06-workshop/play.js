// Yola's hatch: the child chooses a way, says what will come out, and then each piece becomes the next bigger or the next smaller one.
Tales.start('yola-hatch', (box, lang) => {
  const { el, arrow } = Tales, vi = lang === 'vi';
  const W = vi ? {
    kinds: ['thùng', 'hộp', 'thỏi', 'viên'], from: n => `Hàng trên: ${n} viên kẹo.`, to: n => `Hàng dưới: ${n} viên kẹo.`, closed: 'Hàng dưới: chưa biết.',
    starts: 'Chọn số kẹo lúc đầu', start: n => `Đặt ${n}`, ways: 'Chọn chiều đi qua ô cửa', on: 'Đi tới: gấp lên mười lần', back: 'Đi lui: chia cho 10', picks: 'Bao nhiêu viên đi ra?',
    begin: n => `Trên bàn có ${n} viên kẹo. Em cho kẹo đi qua ô cửa theo chiều nào?`,
    askOn: n => `${n} viên kẹo đi tới. Món nào sẽ thành món gì? Bao nhiêu viên đi ra?`, askBack: n => `${n} viên kẹo đi lui. Món nào sẽ thành món gì? Bao nhiêu viên đi ra?`,
    yes: 'Đúng như em nói.', no: 'Lần này khác với em nói.', out: n => `${n} viên đi ra.`,
    big: 'Món nào cũng lớn lên một bậc.', small: 'Món nào cũng nhỏ đi một bậc.', left: n => `Còn ${n} viên rời không nhỏ đi được nữa, nên phải nằm lại trước ô cửa.`,
    crate: 'Thùng to quá, không chui lọt ô cửa. Em thử đi lui xem.', single: 'Trên bàn chỉ có viên rời. Viên rời không nhỏ đi được, nên chẳng có gì đi ra. Em thử đi tới xem.', next: 'Bây giờ đi tới hay đi lui?',
  } : {
    kinds: ['crate', 'tin', 'roll', 'single'], from: n => `Above: ${n} peppermints.`, to: n => `Below: ${n} peppermints.`, closed: 'Below: not known yet.',
    starts: 'Choose the peppermints', start: n => `Take ${n}`, ways: 'Choose the way through the hatch', on: 'Forwards: ten times as many', back: 'Backwards: divided by 10', picks: 'How many come out?',
    begin: n => `There are ${n} peppermints on the table. Which way shall they go through the hatch?`,
    askOn: n => `${n} peppermints go forwards. What will each piece become? How many peppermints come out?`, askBack: n => `${n} peppermints go backwards. What will each piece become? How many peppermints come out?`,
    yes: 'It is as you said.', no: 'This time it is not as you said.', out: n => `${n} come out.`,
    big: 'Each piece has become the next bigger one.', small: 'Each piece has become the next smaller one.', left: n => n === 1 ? 'One single cannot get smaller. It has to stay in front of the hatch.' : `The ${n} singles cannot get smaller. They have to stay in front of the hatch.`,
    crate: 'A crate is too big for the hatch. Try it backwards.', single: 'There are only singles on the table. A single cannot get smaller, so nothing comes out. Try it forwards.', next: 'Forwards or backwards now?',
  };
  const INK = '#2c2a26', DARK = '#8a6238', LEAF = '#2f8f57', X = c => 54 + 104 * c;
  const digits = n => [1000, 100, 10, 1].map(k => Math.floor(n / k) % 10);
  let above = 36, below = null, way = 0;
  const svg = el('svg', { viewBox: '0 0 420 420', role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' });
  const text = (x, y, words, size, fill = INK) => {
    const t = el('text', { x, y, 'font-family': 'Helvetica, Arial, sans-serif', 'font-size': size, 'font-weight': 700, 'text-anchor': 'middle', fill });
    t.textContent = words; svg.append(t);
  };
  const things = [
    (x, y) => [el('rect', { x: x - 14, y: y - 23, width: 28, height: 23, rx: 1.5, fill: '#dcbb8c', stroke: DARK, 'stroke-width': 2 }), el('circle', { cx: x, cy: y - 11.5, r: 6, fill: '#fff', stroke: LEAF, 'stroke-width': 2 })],
    (x, y) => [el('rect', { x: x - 11, y: y - 20, width: 22, height: 20, rx: 3, fill: LEAF, stroke: '#4d5b62', 'stroke-width': 1.6 }), el('rect', { x: x - 13, y: y - 23, width: 26, height: 6, rx: 2, fill: '#dfe7ea', stroke: '#4d5b62', 'stroke-width': 1.6 })],
    (x, y) => [el('path', { d: `M${x - 12} ${y - 6} L${x - 15} ${y - 13} V${y + 1} Z M${x + 12} ${y - 6} L${x + 15} ${y - 13} V${y + 1} Z`, fill: LEAF }), el('rect', { x: x - 12, y: y - 12, width: 24, height: 12, rx: 3, fill: LEAF, stroke: '#1f5c38', 'stroke-width': 1.4 }), el('rect', { x: x - 7, y: y - 9, width: 14, height: 6, fill: '#fff' })],
    (x, y) => [el('circle', { cx: x, cy: y - 9, r: 8, fill: '#fff', stroke: '#5c8a72', 'stroke-width': 2.2 })],
  ];
  const row = (n, top, hidden) => digits(n).forEach((d, c) => {
    svg.append(el('rect', { x: X(c) - 49, y: top, width: 98, height: 92, rx: 7, fill: hidden ? '#fffdf7' : '#fff3da', stroke: hidden ? LEAF : '#c9b88f', 'stroke-width': 2 }));
    if (hidden) return text(X(c), top + 58, '?', 34);
    for (let i = 0; i < d; i++) svg.append(...things[c](X(c) + 31 * (i % 3 - (Math.min(3, d - 3 * Math.floor(i / 3)) - 1) / 2), top + 86 - 28 * Math.floor(i / 3)));
    if (n >= [1000, 100, 10, 1][c]) text(X(c), top + 122, d, 28);
  });
  const draw = () => {
    svg.replaceChildren();
    W.kinds.forEach((k, c) => text(X(c), 24, k, 20));
    row(above, 36, false); row(below ?? 0, 248, below === null);
    if (below !== null) digits(above).forEach((d, c) => { if (d && c - way >= 0 && c - way < 4) svg.append(arrow(X(c) - way * 22, 172, X(c - way) + way * 22, 238, '#b3431e', 4)); });
    svg.setAttribute('aria-label', `${W.from(above)} ${below === null ? W.closed : W.to(below)}`);
  };
  const button = (words, f) => el('button', { type: 'button', onclick: f }, words);
  const group = (name, ...kids) => el('div', { class: 'row', role: 'group', 'aria-label': name }, ...kids);
  const ways = group(W.ways, button(W.on, () => ask(1)), button(W.back, () => ask(-1))), picks = group(W.picks);
  const starts = group(W.starts, ...[36, 405, 2700].map(n => button(W.start(n), () => { above = n; below = null; show(W.begin(n), false); })));
  const show = (words, asking, first) => {
    draw(); say.textContent = words;
    for (const [g, off] of [[ways, asking], [starts, asking], [picks, !asking]]) { g.hidden = off; g.style.display = off ? 'none' : ''; }
    if (first) first.focus({ preventScroll: true });
  };
  // Three different numbers: the right one, the one with ten more or less, and the one of somebody who only thinks of zeros.
  const offers = (n, right) => {
    const s = String(n), list = [right], no = way > 0 ? [n + 10, +(s[0] + '0' + s.slice(1)), n + 100] : [+s.replaceAll('0', ''), n - 10, n, n + 10];
    for (const m of no) if (list.length < 3 && m >= 0 && !list.includes(m)) list.push(m);
    return list.sort((a, b) => a - b);
  };
  const ask = w => {
    const n = below ?? above; above = n; below = null; way = w;
    if (w > 0 && n >= 1000) return show(W.crate, false);
    if (w < 0 && n < 10) return show(W.single, false);
    const right = w > 0 ? n * 10 : Math.floor(n / 10);
    picks.replaceChildren(...offers(n, right).map(m => button(String(m), () => open(m, right))));
    show(w > 0 ? W.askOn(n) : W.askBack(n), true, picks.firstChild);
  };
  const open = (pick, right) => {
    below = right; const left = way < 0 ? above % 10 : 0;
    show([pick === right ? W.yes : W.no, W.out(right), left ? W.left(left) : way > 0 ? W.big : W.small, W.next].join(' '), false, ways.children[way > 0 ? 0 : 1]);
  };
  show(W.begin(above), false);
  box.append(svg, say, ways, picks, starts);
});
