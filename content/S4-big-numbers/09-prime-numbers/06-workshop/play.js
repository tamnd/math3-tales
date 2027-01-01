// Four moths on a blanket: the child bets which of four numbers stay whole, sends the moths of 2, 3, 5 and 7 in any order, and sees each jump. The same 25 patches are always left.
Tales.start('moth-jumps', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi';
  const W = vi ? {
    title: 'Tấm chăn có các số từ 2 đến 100', bets: 'Em cược số nào còn nguyên?', moths: 'Thả con nhậy số', pace: 'Nhảy', paces: ['từng bước một', 'chậm', 'nhanh'], jump: 'Nhảy một bước', again: 'Trải tấm chăn mới',
    start: 'Em chọn những số mà em tin là còn nguyên đến cuối. Rồi em thả một con nhậy.', on: m => `Con nhậy số ${m} nằm ở ô ${m}. Mỗi lần nó nhảy tới ${m} ô.`,
    fresh: n => `Ô ${n}: thêm một lỗ thủng mới.`, old: n => `Ô ${n}: chỗ này thủng từ trước rồi.`,
    done: (m, a, b) => `Con nhậy số ${m} xong rồi: ${a} lỗ mới, ${b} chỗ đã thủng từ trước.`, left: n => `Trên chăn còn ${n} ô nguyên.`,
    mine: b => b.length ? `Em đã cược: ${b.join(', ')}.` : 'Em đã cược là cả bốn số đều thủng.', end: 'Số 53 và số 97 còn nguyên. Ô 51 thủng vì 51 = 3 × 17, ô 91 thủng vì 91 = 7 × 13.',
    label: (a, b) => `${W.title}. Còn nguyên ${a} ô.${b.length ? ` Đã bay: con nhậy số ${b.join(', ')}.` : ''}`,
  } : {
    title: 'The blanket with the numbers 2 to 100', bets: 'Which ones will stay whole?', moths: 'Send the moth of', pace: 'It jumps', paces: ['one by one', 'slowly', 'quickly'], jump: 'One jump', again: 'A new blanket',
    start: 'Choose the numbers that will still be whole at the end, as you think. Then send a moth.', on: m => `The moth of ${m} sits on patch ${m}. It jumps ${m} patches on each time.`,
    fresh: n => `Patch ${n}: a new hole.`, old: n => `Patch ${n}: there was a hole already.`,
    done: (m, a, b) => `The moth of ${m} has finished: ${a} new holes, and ${b} ${b === 1 ? 'place was' : 'places were'} empty already.`, left: n => `There are ${n} whole patches on the blanket.`,
    mine: b => b.length ? `Your bet was: ${b.join(', ')}.` : 'Your bet was that all four get a hole.', end: '53 and 97 are whole. At 51 there is a hole, because 51 = 3 × 17, and at 91, because 91 = 7 × 13.',
    label: (a, b) => `${W.title}. ${a} patches are whole.${b.length ? ` These moths have been there: ${b.join(', ')}.` : ''}`,
  };
  const SIZE = 100, MOTHS = [2, 3, 5, 7], BETS = [51, 53, 91, 97], A = 41, X = 5, Y = 14, CLOTH = ['#f0b9b4', '#b5d2e6', '#f4dd98', '#bfe0c8', '#d5c5e4'];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const svg = el('svg', { viewBox: '0 0 420 430', role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' });
  const place = n => [X + (n - 1) % 10 * A, Y + Math.floor((n - 1) / 10) * A];
  let patches, flier, holes, out, bets, now, pace = 1, timer = 0;

  const moth = () => {
    const g = el('g', { stroke: '#2b2b2b', 'stroke-width': 1.3, 'stroke-linejoin': 'round' });
    g.append(el('path', { d: 'M-2 -8 Q-6 -14 -9 -13 M2 -8 Q6 -14 9 -13', fill: 'none' }), el('path', { d: 'M0 -6 Q-16 -3 -14 10 Q-6 11 0 4 Q6 11 14 10 Q16 -3 0 -6 Z', fill: '#a9a59f' }), el('ellipse', { cx: 0, cy: 1, rx: 3.4, ry: 8, fill: '#86827c' }));
    return g;
  };
  const sit = (g, n, bed) => { const [x, y] = place(n); g.style.transform = `translate(${x + A / 2}px, ${y + (bed ? A * .76 : A / 2)}px)${bed ? ' scale(.72)' : ''}`; };
  const button = (words, f) => el('button', { type: 'button', onclick: f }, words);
  const row = (words, ...buttons) => el('div', { class: 'row', role: 'group', 'aria-label': words }, el('span', {}, words), ...buttons);
  const betRow = row(W.bets, ...BETS.map(n => button(String(n), () => { bets.has(n) ? bets.delete(n) : bets.add(n); paint(); })));
  const mothRow = row(W.moths, ...MOTHS.map(m => button(String(m), () => send(m))));
  const paceRow = row(W.pace, ...W.paces.map((words, i) => button(words, () => { pace = i; if (now) { clearTimeout(timer); if (i) go(); } paint(); })));
  const step = button(W.jump, () => hop(true)), again = button(W.again, () => { fresh(); betRow.querySelector('button').focus({ preventScroll: true }); });
  const last = el('div', { class: 'row' }, step, again);
  const whole = () => SIZE - holes.size;

  const paint = () => {                                       // what can be pressed now, and what it says about itself
    betRow.querySelectorAll('button').forEach((b, i) => { b.setAttribute('aria-pressed', bets.has(BETS[i])); b.disabled = Boolean(out.length || now); });
    mothRow.querySelectorAll('button').forEach((b, i) => { b.disabled = Boolean(now) || out.includes(MOTHS[i]); });
    paceRow.querySelectorAll('button').forEach((b, i) => b.setAttribute('aria-pressed', pace === i));
    step.style.display = now && pace === 0 ? '' : 'none'; again.style.display = out.length || now ? '' : 'none';
    svg.setAttribute('aria-label', W.label(whole(), out));
  };
  const fresh = () => {
    clearTimeout(timer); holes = new Set([1]); out = []; bets = new Set(); now = null; patches = {};
    svg.replaceChildren(el('rect', { x: 0, y: 0, width: 420, height: 430, rx: 6, fill: '#2c3654' }), el('path', { d: 'M0 7 H420', stroke: '#cfc6b2', 'stroke-width': 3 }));
    for (let n = 2; n <= SIZE; n++) {
      const [x, y] = place(n), g = el('g'), text = el('text', { x: x + A / 2, y: y + 27, 'text-anchor': 'middle', 'font-size': 19, 'font-weight': 'bold', fill: '#2b2b2b' }, String(n));
      g.append(el('rect', { x: x + .6, y: y + .6, width: A - 1.2, height: A - 1.2, fill: CLOTH[((n - 1) % 10 + 2 * Math.floor((n - 1) / 10)) % 5], stroke: '#2b2b2b', 'stroke-width': 1.2 }), text);
      svg.append(el('rect', { x, y, width: A, height: A, fill: 'none', stroke: '#a39a8c', 'stroke-width': 1.4 }), g);
      patches[n] = g;
    }
    say.textContent = W.start; paint();
  };
  const send = m => {
    now = { m, at: m, fresh: 0, old: 0 };
    flier = moth(); flier.style.transition = calm ? 'none' : 'transform .2s ease-in-out'; svg.append(flier); sit(flier, m);
    say.textContent = W.on(m); paint();
    if (pace) go(); else step.focus({ preventScroll: true });
  };
  const hop = aloud => {
    const k = now, n = k.at + k.m;
    if (n > SIZE) return finish();
    k.at = n; sit(flier, n);
    const empty = holes.has(n);
    empty ? k.old++ : k.fresh++;
    if (!empty) { holes.add(n); patches[n].style.display = 'none'; }
    if (aloud) say.textContent = (empty ? W.old : W.fresh)(n);
    if (n + k.m > SIZE) finish(aloud ? say.textContent : '');
  };
  const go = () => {
    if (calm) { while (now) hop(false); return; }
    timer = setTimeout(() => { hop(false); if (now && pace) go(); }, pace === 1 ? 700 : 240);
  };
  const finish = (before = '') => {
    const { m, fresh: a, old: b } = now;
    out.push(m); now = null; sit(flier, m, true); patches[m].querySelector('text').setAttribute('y', place(m)[1] + 19);
    const ready = out.length === MOTHS.length;
    say.textContent = [before, W.done(m, a, b), W.left(whole()), ...(ready ? [W.mine([...bets].sort((u, v) => u - v)), W.end] : [])].filter(Boolean).join(' ');
    paint();
    const next = ready ? again : [...mothRow.querySelectorAll('button')].find(x => !x.disabled);
    if (pace === 0) next.focus({ preventScroll: true });
  };
  box.append(svg, say, betRow, mothRow, paceRow, last);
  fresh();
});
