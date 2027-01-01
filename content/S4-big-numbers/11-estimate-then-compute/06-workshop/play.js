// Two rugs over a field of chairs. The small one must lie on chairs everywhere, and the big one must cover them all. Both grow by tens.
Tales.start('two-rugs', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi', INK = '#3b3a36', BLUE = '#2f78b7', YELLOW = '#eebb2d', A = 10, X = 20, Y = 16;
  const FIELDS = [[28, 43], [32, 57], [17, 36], [23, 52], [30, 50]], MOST = [40, 60];
  let at = 0, small = [10, 10], big = [40, 60], now = 'small', exact = false;
  const svg = el('svg', { viewBox: '0 0 640 432', role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' });
  const times = ([r, c]) => vi ? `${c} × ${r}` : `${r} × ${c}`, size = ([r, c]) => r * c;
  const chairs = ([r, c]) => el('g', {}, ...Array.from({ length: r }, (_, i) => el('path', { d: `M${X + 1.5} ${Y + A * (i + .5)}h${c * A - 3.05}`, stroke: '#7b5530', 'stroke-width': 7, 'stroke-dasharray': '7 3' })));
  const rug = ([r, c], colour, opacity, on) => el('rect', { x: X, y: Y, width: c * A, height: r * A, fill: colour, 'fill-opacity': opacity, stroke: on ? INK : colour, 'stroke-width': on ? 4 : 3 });
  const lies = () => small[0] <= FIELDS[at][0] && small[1] <= FIELDS[at][1];
  const covers = () => big[0] >= FIELDS[at][0] && big[1] >= FIELDS[at][1];
  function best() {
    const [r, c] = FIELDS[at], d = n => Math.floor(n / 10) * 10, u = n => Math.ceil(n / 10) * 10;
    return [small[0] === d(r) && small[1] === d(c), big[0] === u(r) && big[1] === u(c)];
  }
  function show(extra = '') {
    const f = FIELDS[at], [s, b] = [size(small), size(big)], ok = [lies(), covers()], [x, y] = best();
    svg.replaceChildren(el('rect', { x: 0, y: 0, width: 640, height: 432, rx: 8, fill: '#f3ecdf' }), rug(big, YELLOW, .5, now === 'big'), chairs(f), rug(small, BLUE, .42, now === 'small'));
    let t = vi ? `Tấm bé: ${times(small)} = ${s}. Tấm lớn: ${times(big)} = ${b}. ` : `Small rug: ${times(small)} = ${s}. Big rug: ${times(big)} = ${b}. `;
    if (!ok[0]) t += vi ? 'Tấm bé trùm ra ngoài hàng ghế, nên chưa được nói "ít nhất". ' : 'The small rug hangs over the edge, so it cannot say "at least". ';
    if (!ok[1]) t += vi ? 'Còn ghế hở ra khỏi tấm lớn, nên chưa được nói "nhiều nhất". ' : 'Some chairs look out from under the big rug, so it cannot say "at most". ';
    if (ok[0] && ok[1]) t += vi ? `Vậy có ít nhất ${s} và nhiều nhất ${b} ghế. ` : `So there are at least ${s} and at most ${b} chairs. `;
    if (ok[0] && ok[1]) {
      if (s === b) t += vi ? 'Hai tấm bằng nhau, và cả hai đều vừa khít! ' : 'Both rugs are equally large, and both fit exactly! ';
      else if (x && y) t += vi ? 'Với số tròn chục thì không có hai tấm nào sát hơn nữa. ' : 'With whole tens no two rugs come closer. ';
      else t += vi ? 'Em làm cho hai tấm sát nhau hơn được không? ' : 'Can you bring the two rugs closer together? ';
    }
    if (exact) t += vi ? `Chính xác: ${times(f)} = ${size(f)}.` : `Exactly: ${times(f)} = ${size(f)}.`;
    say.textContent = extra + t;
    svg.setAttribute('aria-label', vi ? `${f[0]} hàng, mỗi hàng ${f[1]} ghế. Tấm thảm xanh dương che ${small[0]} hàng, mỗi hàng ${small[1]} ghế. Tấm thảm vàng che ${big[0]} hàng, mỗi hàng ${big[1]} ghế.`
      : `${f[0]} rows of ${f[1]} chairs. The blue rug is ${small[0]} rows by ${small[1]} chairs, and the yellow rug is ${big[0]} rows by ${big[1]} chairs.`);
    field.textContent = vi ? `Sân này có ${f[0]} hàng, mỗi hàng ${f[1]} ghế.` : `This field has ${f[0]} rows of ${f[1]} chairs.`;
    pick.forEach(([b2, name]) => b2.setAttribute('aria-pressed', now === name));
    reveal.setAttribute('aria-pressed', exact);
  }
  const pull = (i, by) => () => {
    const rugNow = now === 'small' ? small : big, to = rugNow[i] + by;
    if (to < 10) return show(vi ? 'Tấm thảm không bé hơn được nữa. ' : 'The rug cannot get smaller. ');
    if (to > MOST[i]) return show(vi ? 'Cuộn thảm hết rồi. ' : 'The roll has no more rug on it. ');
    rugNow[i] = to; show();
  };
  const button = (words, name, f) => el('button', { type: 'button', 'aria-label': name, onclick: f }, words);
  const choose = name => () => { now = name; show(); };
  const pick = [[button(vi ? 'Tấm bé, xanh dương' : 'Small rug, blue', vi ? 'Kéo tấm thảm bé' : 'Pull the small rug', choose('small')), 'small'], [button(vi ? 'Tấm lớn, vàng' : 'Big rug, yellow', vi ? 'Kéo tấm thảm lớn' : 'Pull the big rug', choose('big')), 'big']];
  const field = el('p', {});
  const reveal = button(vi ? 'Số chính xác' : 'The exact number', vi ? 'Hiện hoặc giấu số ghế chính xác' : 'Show or hide the exact number of chairs', () => { exact = !exact; show(); });
  const next = button(vi ? 'Sân khác' : 'Another field', vi ? 'Đổi sang một sân ghế khác' : 'Take another field of chairs', () => { at = (at + 1) % FIELDS.length; small = [10, 10]; big = [40, 60]; now = 'small'; exact = false; show(); });
  box.append(field, svg, say, el('div', { class: 'row' }, ...pick.map(p => p[0])),
    el('div', { class: 'row' }, button(vi ? 'Thêm 10 hàng' : '10 rows more', vi ? 'Kéo dài thêm 10 hàng' : 'Make the rug 10 rows longer', pull(0, 10)), button(vi ? 'Bớt 10 hàng' : '10 rows fewer', vi ? 'Cuộn bớt 10 hàng' : 'Make the rug 10 rows shorter', pull(0, -10))),
    el('div', { class: 'row' }, button(vi ? 'Rộng thêm 10 ghế' : '10 chairs wider', vi ? 'Kéo rộng thêm 10 ghế' : 'Make the rug 10 chairs wider', pull(1, 10)), button(vi ? 'Hẹp bớt 10 ghế' : '10 chairs narrower', vi ? 'Thu hẹp bớt 10 ghế' : 'Make the rug 10 chairs narrower', pull(1, -10))),
    el('div', { class: 'row' }, reveal, next));
  show();
});
