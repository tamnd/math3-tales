// The cut: five paper cakes with eight letters on the edge. Two letters make a straight cut, and then one piece is turned and flipped until it covers the other one.
Tales.start('halve-it', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi', INK = '#2b2a33', L = 'ABCDEFGH';
  // the corners and the eight marks of each cake; sums.py tests every cut of them
  const CAKES = [
    { en: 'The oblong cake', vi: 'Chiếc bánh chữ nhật', edge: [[0, 0], [240, 0], [240, 120], [0, 120]], at: [[60, 0], [120, 0], [180, 0], [240, 60], [180, 120], [120, 120], [60, 120], [0, 60]] },
    { en: 'The square cake', vi: 'Chiếc bánh vuông', edge: [[0, 0], [180, 0], [180, 180], [0, 180]], at: [[0, 0], [90, 0], [180, 0], [180, 90], [180, 180], [90, 180], [0, 180], [0, 90]] },
    { en: 'The leaning cake', vi: 'Chiếc bánh xiêu', edge: [[60, 0], [240, 0], [180, 120], [0, 120]], at: [[60, 0], [150, 0], [240, 0], [210, 60], [180, 120], [90, 120], [0, 120], [30, 60]] },
    { en: 'The triangle', vi: 'Chiếc bánh tam giác', edge: [[120, 0], [240, 180], [0, 180]], at: [[120, 0], [180, 90], [240, 180], [180, 180], [120, 180], [60, 180], [0, 180], [60, 90]] },
    { en: 'The house', vi: 'Chiếc bánh ngôi nhà', edge: [[90, 0], [180, 60], [180, 180], [0, 180], [0, 60]], at: [[90, 0], [180, 60], [180, 120], [180, 180], [90, 180], [0, 180], [0, 120], [0, 60]] }];
  // halves that do not cover each other: one more cut shows that they are equal [the corner of the piece, from, to]
  const MORE = { BG: ['C', 'B', 'E'], CH: ['G', 'H', 'E'] };
  let k = 0, one = -1, two = -1, guess = null, turn = 0, flip = 0, end = '', note = '';
  const svg = el('svg', { viewBox: '0 0 700 330', role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' });
  const letters = el('div', { class: 'row' }), lay = el('div', { class: 'row' }), more = el('div', { class: 'row' });

  const side = p => { const e = CAKES[k].edge; for (let i = 0; i < e.length; i++) { const a = e[i], b = e[(i + 1) % e.length], dx = b[0] - a[0], dy = b[1] - a[1], t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy); if (dx * (p[1] - a[1]) === dy * (p[0] - a[0]) && t >= 0 && t < 1) return i + t; } };
  const walk = (p, q) => { const e = CAKES[k].edge, n = e.length, s = side(p), far = (side(q) - s + n) % n, out = [p]; for (let i = Math.floor(s) + 1; i - s < far; i++) out.push(e[i % n]); return [...out, q]; };
  const sum = (p, f) => p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + f(a, b) * (a[0] * b[1] - b[0] * a[1]); }, 0);
  const size = p => Math.abs(sum(p, () => 1)) / 2;
  const middle = p => { const w = sum(p, () => 1); return [sum(p, (a, b) => a[0] + b[0]) / (3 * w), sum(p, (a, b) => a[1] + b[1]) / (3 * w)]; };
  const parts = () => { const at = CAKES[k].at, a = at[one], b = at[two]; return [walk(a, b), walk(b, a)]; };
  const centred = (p, t = 0, f = 0) => { const [x, y] = middle(p); return p.map(a => [(a[0] - x) * (t !== f ? -1 : 1), (a[1] - y) * (t ? -1 : 1)]); };
  const covers = (t, f) => { const [a, b] = parts(), x = centred(a), y = centred(b, t, f); return x.length === y.length && x.every(p => y.some(q => Math.hypot(p[0] - q[0], p[1] - q[1]) < .01)); };
  const canCover = () => [0, 1].some(t => [0, 1].some(f => covers(t, f)));

  const shape = (p, x, y, s, fill, extra = {}) => el('polygon', { points: p.map(a => `${(x + a[0] * s).toFixed(1)},${(y + a[1] * s).toFixed(1)}`).join(' '), fill, stroke: '#452a16', 'stroke-width': 3, 'stroke-linejoin': 'round', ...extra });
  function draw() {
    const c = CAKES[k], w = Math.max(...c.edge.map(p => p[0])), h = Math.max(...c.edge.map(p => p[1])), s = 1.08, x = 176 - w * s / 2, y = 165 - h * s / 2, at = i => [x + c.at[i][0] * s, y + c.at[i][1] * s];
    const kids = [el('rect', { width: 700, height: 330, fill: '#e3bd86' }), el('rect', { x: 362, y: 14, width: 326, height: 302, rx: 16, fill: '#dfe6e8', stroke: '#5d6a71', 'stroke-width': 3 })];
    if (two < 0) kids.push(shape(c.edge, x, y, s, '#fff3cf'));
    else {
      const [a, b] = parts();
      kids.push(shape(a, x, y, s, '#fff3cf'), shape(b, x, y, s, '#f3a9b8'));
      if (guess !== null) kids.push(shape(centred(a), 525, 165, .92, '#fff3cf'), shape(centred(b, turn, flip), 525, 165, .92, '#f3a9b8', { 'fill-opacity': .72 }));
      if (end === 'same') { const m = MORE[L[one] + L[two]], p = at(L.indexOf(m[1])), q = at(L.indexOf(m[2])); kids.push(el('line', { x1: p[0], y1: p[1], x2: q[0], y2: q[1], stroke: INK, 'stroke-width': 4, 'stroke-dasharray': '9 7' })); }
    }
    c.at.forEach((p, i) => {
      const [px, py] = at(i), dx = p[0] - w / 2, dy = p[1] - h / 2, d = Math.hypot(dx, dy), on = i === one || i === two;
      kids.push(el('circle', { cx: px, cy: py, r: on ? 9 : 6, fill: on ? '#a8492e' : INK }), el('text', { x: px + dx / d * 24, y: py + dy / d * 24 + 10, 'text-anchor': 'middle', 'font-size': 29, 'font-weight': 700, fill: INK }, L[i]));
    });
    svg.replaceChildren(...kids);
    svg.setAttribute('aria-label', (vi ? c.vi + ' với tám chữ từ A đến H quanh mép.' : c.en + ' with eight letters from A to H on its edge.') + (two < 0 ? '' : vi ? ` Đường cắt đi từ ${L[one]} đến ${L[two]}.` : ` The cut goes from ${L[one]} to ${L[two]}.`)
      + (guess === null ? '' : end === 'cover' ? (vi ? ' Hai miếng phủ kín nhau.' : ' One piece covers the other.') : vi ? ' Một miếng nằm trên miếng kia, và có chỗ thừa ra.' : ' One piece lies on the other, and something sticks out.'));
  }
  function press(i) {
    note = '';
    if (one === i) one = -1;
    else if (one < 0) one = i;
    else {
      const a = Math.min(one, i), b = Math.max(one, i); one = a; two = b;
      const [p, q] = parts();
      if (size(p) < 1 || size(q) < 1) { note = vi ? `Từ ${L[a]} đến ${L[b]} thì chỉ đi dọc theo mép bánh, chẳng cắt được gì. Em chọn hai chữ khác nhé.` : `From ${L[a]} to ${L[b]} the line only runs along the edge, and nothing is cut. Take two other letters.`; one = two = -1; }
    }
    show();
  }
  function move(t, f) { if (t) turn = 1 - turn; if (f) flip = 1 - flip; note = ''; if (covers(turn, flip)) end = 'cover'; show(); }
  function stop() {
    const [a, b] = parts();
    if (canCover()) note = vi ? 'Có một cách đấy. Em xoay hoặc lật thêm lần nữa xem.' : 'There is a way. Turn it or flip it once more.';
    else end = Math.abs(size(a) - size(b)) < .01 ? 'same' : 'other';
    show();
  }
  function tell() {
    const c = CAKES[k], said = guess ? (vi ? 'Em đã đoán là phủ kín.' : 'You guessed that it would cover.') : vi ? 'Em đã đoán là có chỗ thừa ra.' : 'You guessed that something would stick out.';
    if (note) say.textContent = note;
    else if (one < 0) say.textContent = vi ? `${c.vi}. Em muốn cắt từ chữ nào đến chữ nào? Bấm hai chữ.` : `${c.en}. From which letter to which letter do you want to cut? Press two letters.`;
    else if (two < 0) say.textContent = vi ? `Đường cắt bắt đầu ở ${L[one]}. Đến chữ nào?` : `The cut begins at ${L[one]}. Where does it end?`;
    else if (guess === null) say.textContent = vi ? `Cắt từ ${L[one]} đến ${L[two]}. Em đoán xem: miếng này có phủ kín miếng kia không?` : `Cut from ${L[one]} to ${L[two]}. Guess first: will one piece cover the other?`;
    else if (!end) say.textContent = vi ? 'Miếng hồng đang nằm trên miếng kia. Còn chỗ thừa ra. Em xoay hoặc lật miếng ấy thử xem.' : 'The pink piece lies on the other one. Something sticks out. Turn it or flip it.';
    else if (end === 'cover') say.textContent = (vi ? 'Chẳng chỗ nào thừa ra. Đây là hai nửa. ' : 'Nothing sticks out. These are two halves. ') + said;
    else if (end === 'other') say.textContent = (vi ? 'Không cách nào vừa, vì một miếng to hơn miếng kia. Đây không phải là hai nửa. ' : 'No way fits, for one piece is bigger than the other. These are not halves. ') + said;
    else { const m = MORE[L[one] + L[two]]; say.textContent = vi ? `Không cách nào vừa, thế mà hai miếng vẫn bằng nhau! Cắt miếng có góc ${m[0]} thêm một lần nữa, từ ${m[1]} đến ${m[2]}, rồi xoay mảnh nhỏ nửa vòng. Khi ấy sẽ vừa. Đây là hai nửa trông khác nhau.` : `No way fits, and still both are equal! Cut the piece with the corner ${m[0]} once more, from ${m[1]} to ${m[2]}, and turn the small bit half round. Then it fits. These are two halves that do not look alike.`; }
  }
  const button = (key, text, label, f, on) => { const b = el('button', { type: 'button', 'aria-label': label, 'data-k': key, onclick: f }, text); if (on !== undefined) b.setAttribute('aria-pressed', on); return b; };
  function start(n) { k = n; one = two = -1; guess = null; turn = flip = 0; end = note = ''; show(); }
  function show() {
    const had = box.contains(document.activeElement) ? document.activeElement.getAttribute('data-k') : null;
    letters.replaceChildren(...(two >= 0 ? [] : [...L].map((c, i) => button(c, c, vi ? `Chữ ${c}` : `Letter ${c}`, () => press(i), i === one))));
    lay.replaceChildren(...(two < 0 || end ? [] : guess === null ? [
      button('yes', vi ? 'Phủ kín' : 'It will cover', vi ? 'Em đoán miếng này phủ kín miếng kia' : 'I guess that one piece will cover the other', () => { guess = true; move(0, 0); }),
      button('no', vi ? 'Có chỗ thừa ra' : 'Something will stick out', vi ? 'Em đoán có chỗ thừa ra' : 'I guess that something will stick out', () => { guess = false; move(0, 0); })] : [
      button('turn', vi ? 'Xoay nửa vòng' : 'Turn it half round', vi ? 'Xoay miếng hồng nửa vòng' : 'Turn the pink piece half round', () => move(1, 0)),
      button('flip', vi ? 'Lật lại' : 'Flip it over', vi ? 'Lật miếng hồng lại' : 'Flip the pink piece over', () => move(0, 1)),
      button('stop', vi ? 'Không cách nào vừa' : 'No way fits', vi ? 'Em nghĩ không cách nào vừa' : 'I think that no way fits', stop)]));
    more.replaceChildren(button('cut', vi ? 'Cắt lại' : 'Another cut', vi ? 'Cắt lại chiếc bánh này theo đường khác' : 'Cut the same cake in another way', () => start(k)),
      button('cake', vi ? 'Bánh khác' : 'Another cake', vi ? 'Lấy chiếc bánh có hình khác' : 'Take a cake of another shape', () => start((k + 1) % CAKES.length)));
    draw(); tell();
    if (had) (box.querySelector(`[data-k="${had}"]`) || lay.firstChild || letters.firstChild || more.firstChild).focus({ preventScroll: true });
  }
  box.append(svg, say, letters, lay, more);
  show();
});
