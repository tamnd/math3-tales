// Two plays: three boards of rice, and hooks for the letters.
Tales.start('three-boards', (box, lang) => {
  const { el, num } = Tales, vi = lang === 'vi', INK = '#3b3a36', EMPTY = '#f3d9a8', NAMES = ['A', 'B', 'C'];
  // the boards of the picture: two digits for each place, in tenths of a square
  const FIRST = {
    A: '443444354536454544454743550655075706241526172414252424222622143317351433340235043402542655245624241426142314150313031304522452235423053003310634264326422742164714471745442344264224013802390437472848274826223522342336',
    B: '050513062304220832064308540507160511161416142315371742125316022703241626162425232226312343214828522754250132053517371234253533363636443756310747134323412444334235434841474653475646045406561553265732563354445547535352',
    C: '323929062104382254334420345222525719431056460139134733321815400218305204052053054654341757260753130525425311225919025433424406290338572134335221131737241151433509454003090901260457251616364418290025040636080258042601',
  };
  const read = s => s.match(/.{4}/g).map(p => [(+p.slice(0, 2) + 0.5) / 10, (+p.slice(2) + 0.5) / 10]);
  const rnd = (a, b) => a + (b - a) * Math.random();
  const mix = v => { for (let i = v.length - 1; i > 0; i--) { const j = Math.floor(rnd(0, i + 1)); [v[i], v[j]] = [v[j], v[i]]; } return v; };
  const MAKE = {
    chance: () => Array.from({ length: 54 }, () => [rnd(0, 6), rnd(0, 6)]),
    hand: () => mix(Array.from({ length: 36 }, (_, i) => i % 2)).flatMap((two, i) => mix([[0.28, 0.3], [0.7, 0.3], [0.3, 0.7], [0.7, 0.7], [0.5, 0.5]]).slice(0, 1 + two).map(([u, v]) => [i % 6 + u + rnd(-0.13, 0.13), Math.floor(i / 6) + v + rnd(-0.13, 0.13)])),
    wet: () => Array.from({ length: 18 }, () => [Math.floor(rnd(0, 6)) + rnd(0.25, 0.75), Math.floor(rnd(0, 6)) + rnd(0.25, 0.75)]).flatMap(([x, y]) => [0, 1, 2].map(() => [x + rnd(-0.2, 0.2), y + rnd(-0.2, 0.2)])),
  };
  const HOW = vi ? { chance: 'từng hạt rơi ngẫu nhiên', hand: 'xếp bằng tay', wet: 'gạo ướt, rơi từng cụm' } : { chance: 'grain by grain and by chance', hand: 'laid by hand', wet: 'wet rice in lumps' };
  let kinds = ['wet', 'hand', 'chance'], boards = NAMES.map(n => read(FIRST[n])), pick = -1, right = 0, tries = 0;
  const count = grains => { const c = Array(36).fill(0); grains.forEach(([x, y]) => c[Math.floor(y) * 6 + Math.floor(x)]++); return c; };
  const spread = c => c.reduce((s, v) => s + (v - 1.5) ** 2, 0) / 36;
  const svg = el('svg', { viewBox: '0 0 640 236', role: 'img', 'aria-label': vi ? 'Ba bảng A, B, C, mỗi bảng sáu nhân sáu ô với 54 hạt gạo.' : 'Three boards A, B and C with six by six squares and 54 grains each.' });
  const say = el('p', { class: 'say', 'aria-live': 'polite' });
  function draw() {
    const kids = [], U = 32;
    boards.forEach((grains, k) => {
      const X = 8 + k * 216, Y = 34, c = count(grains);
      kids.push(el('text', { x: X + 96, y: 24, 'text-anchor': 'middle', 'font-size': 22, 'font-weight': 700, fill: INK }, NAMES[k]));
      c.forEach((n, i) => kids.push(el('rect', { x: X + i % 6 * U, y: Y + Math.floor(i / 6) * U, width: U, height: U, fill: pick >= 0 && !n ? EMPTY : '#fff', stroke: '#9a9a9a' })));
      kids.push(el('rect', { x: X, y: Y, width: 6 * U, height: 6 * U, fill: 'none', stroke: INK, 'stroke-width': pick >= 0 && kinds[k] === 'chance' ? 5 : 2 }));
      grains.forEach(([x, y], j) => { const a = X + x * U, b = Y + y * U; kids.push(el('ellipse', { cx: a, cy: b, rx: 4.8, ry: 2.8, fill: INK, transform: `rotate(${j * 67 % 180} ${a} ${b})` })); });
    });
    svg.replaceChildren(...kids);
  }
  function tell() {
    if (pick < 0) { say.textContent = vi ? 'Bảng nào có từng hạt rơi ngẫu nhiên? Hãy đoán bằng mắt, đừng đếm vội.' : 'Which board was filled grain by grain and by chance? Decide with your eye, before you count.'; return; }
    const good = kinds[pick] === 'chance';
    const rows = boards.map((g, k) => { const c = count(g); return vi ? `${NAMES[k]}: ${HOW[kinds[k]]}, ${c.filter(n => !n).length} ô trống, phương sai ${num(spread(c), 2)}.` : `${NAMES[k]}: ${HOW[kinds[k]]}, ${c.filter(n => !n).length} empty squares, variance ${num(spread(c), 2)}.`; }).join(' ');
    say.textContent = (good ? (vi ? 'Đúng rồi. ' : 'Right. ') : (vi ? 'Không phải bảng ấy. ' : 'Not that one. ')) + rows
      + (vi ? ' Theo phân phối thì khoảng 8 ô trống, phương sai khoảng 1,46.' : ' The law gives about 8 empty squares and a variance of about 1.46.') + (vi ? ` Đoán đúng ${right} trên ${tries} lần.` : ` Right so far: ${right} of ${tries}.`);
  }
  const button = (label, name, f) => el('button', { type: 'button', 'aria-label': name, onclick: f }, label);
  const picks = NAMES.map((n, k) => button(vi ? `Bảng ${n}` : `Board ${n}`, vi ? `Tôi đoán bảng ${n} là ngẫu nhiên` : `I say board ${n} was by chance`, () => { if (pick >= 0) return; pick = k; tries++; if (kinds[k] === 'chance') right++; show(); }));
  function show() { picks.forEach(b => { b.disabled = pick >= 0; }); draw(); tell(); }
  box.append(svg, say, el('div', { class: 'row' }, ...picks,
    button(vi ? 'Ba bảng mới' : 'New boards', vi ? 'Làm ba bảng mới' : 'Fill three new boards', () => { kinds = mix(['wet', 'hand', 'chance']); boards = kinds.map(k => MAKE[k]()); pick = -1; show(); })));
  show();
});

Tales.start('enough-hooks', (box, lang) => {
  const { el, num } = Tales, vi = lang === 'vi', INK = '#3b3a36', BLUE = '#2a6fbb', ORANGE = '#d9730d', LAST = 24;
  let m = 2.5, h = 6;
  const law = () => { const p = [Math.exp(-m)]; for (let k = 1; k <= 60; k++) p.push(p[k - 1] * m / k); return p; };
  const over = (p, n) => 1000 * p.slice(n + 1).reduce((s, v) => s + v, 0);
  const svg = el('svg', { viewBox: '0 0 640 290', role: 'img', 'aria-label': vi ? 'Các cột cho xác suất của từng số thư. Từ chỗ hết móc, cột có màu cam.' : 'Bars for the chance of each number of letters. The bars beyond the last hook are orange.' });
  const say = el('p', { class: 'say', 'aria-live': 'polite' });
  const text = (x, y, s, at, fill = INK) => el('text', { x, y, 'text-anchor': at, 'font-size': 18, fill }, s);
  function show() {
    const p = law(), up = 190 / Math.max(0.28, ...p), W = 24.6, cut = 12 + (h + 1) * W, kids = [];
    for (let k = 0; k <= LAST; k++) {
      kids.push(el('rect', { x: 14 + k * W, y: 240 - p[k] * up, width: W - 4, height: Math.max(p[k] * up, 1), fill: k > h ? ORANGE : BLUE, opacity: k > h ? 1 : 0.45 }));
      if (k % 2 === 0) kids.push(text(14 + k * W + W / 2 - 2, 262, String(k), 'middle'));
    }
    kids.push(el('line', { x1: 10, x2: 630, y1: 240, y2: 240, stroke: INK }), el('line', { x1: cut, x2: cut, y1: 34, y2: 240, stroke: INK, 'stroke-width': 2.5, 'stroke-dasharray': '7 5' }),
      text(cut < 160 ? cut + 8 : cut - 8, 26, vi ? `${h} cái móc` : h === 1 ? '1 hook' : `${h} hooks`, cut < 160 ? 'start' : 'end'), text(630, 284, vi ? 'số thư' : 'letters', 'end'));
    svg.replaceChildren(...kids);
    const now = over(p, h), less = h ? over(p, h - 1) : 1000;
    let s = vi ? `Trung bình ${num(m, 1)} bức thư, ${h} cái móc: trong 1000 buổi sáng có trung bình ${num(now, 1)} buổi có thư rơi xuống sàn. ` : `Mean ${num(m, 1)}, ${h} ${h === 1 ? 'hook' : 'hooks'}: on ${num(now, 1)} mornings of 1000, on average, a letter lies on the floor. `;
    if (now > 10) s += vi ? 'Nhiều hơn 10. Còn thiếu móc.' : 'That is more than 10. There are too few hooks.';
    else if (less <= 10) s += vi ? 'Đạt rồi, nhưng bớt một cái móc vẫn được.' : 'That is good enough, but one hook less would do as well.';
    else s += vi ? 'Vừa đủ, không thừa cái móc nào. Hãy đoán số móc cho một trung bình khác rồi thử lại.' : 'Enough, and no hook more than needed. Guess the number for another mean, and then try it.';
    say.textContent = s;
  }
  const slider = (label, name, min, max, step, value, d, set) => {
    const out = el('span', {}, num(value, d));
    const input = el('input', { type: 'range', name: label, min, max, step, value, 'aria-label': name, oninput: e => { const v = +e.target.value; set(v); out.textContent = num(v, d); show(); } });
    return el('label', {}, label + ' ', input, ' ', out);
  };
  box.append(svg, say, el('div', { class: 'row' },
    slider(vi ? 'trung bình' : 'mean', vi ? 'Số thư trung bình mỗi buổi sáng' : 'The mean number of letters in a morning', 0.5, 10, 0.5, m, 1, v => { m = v; }),
    slider(vi ? 'số móc' : 'hooks', vi ? 'Số móc trên tường' : 'The number of hooks on the wall', 0, 20, 1, h, 0, v => { h = v; })));
  show();
});
