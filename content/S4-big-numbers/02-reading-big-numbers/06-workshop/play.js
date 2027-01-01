// One strip, two folds: guess how a long number begins, fold it after three digits and after four, and see that no digit moves.
Tales.start('fold-strip', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi', INK = '#3b3a36', DARK = '#8a6238', RUST = '#c2410c', GOLD = '#f2b632', CREAM = '#fffaf0', SHADE = '#eadfc6';
  const ROUNDS = [18020350, 70015, 806000, 2000090, 45600700, 10000000, 300040005];                     // the same as in sums.py
  const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
  const TENS = '- - twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
  const CHU = 'không một hai ba bốn năm sáu bảy tám chín'.split(' ');
  const NAMES = vi ? ['triệu', 'nghìn', ''] : ['million', 'thousand', ''], SIGNS = ['億', '万', ''], SAID = vi ? ['ức', 'vạn', ''] : ['yi', 'wan', ''];        // the signs stand on the cards, and the words in the text
  let round = 0, size = 0, guess = 0;                          // size: 0 is the flat strip, else the digits between two folds
  const groups = (n, k) => { const d = String(n), first = d.length % k, out = first ? [d.slice(0, first)] : []; for (let i = first; i < d.length; i += k) out.push(d.slice(i, i + k)); return out; };
  const named = (g, names) => g.map((t, i) => [Number(t), names.slice(-g.length)[i]]);

  // the same words as in sums.py
  function smallEn(n) {
    const r = n % 100, low = r < 20 ? ONES[r] : TENS[Math.floor(r / 10)] + (r % 10 ? '-' + ONES[r % 10] : '');
    return n < 100 ? low : `${ONES[Math.floor(n / 100)]} hundred${r ? ' and ' + low : ''}`;
  }
  function english(n) {
    const parts = named(groups(n, 3), NAMES), last = parts[parts.length - 1][0], said = parts.filter(p => p[0]);
    return said.map(([v, name], i) => (i === 0 ? '' : i === said.length - 1 && last && v < 100 ? ' and ' : ', ') + smallEn(v) + (name ? ' ' + name : '')).join('');
  }
  function smallVi(n, full) {
    const h = Math.floor(n / 100), t = Math.floor(n / 10) % 10, u = n % 10, out = h || full ? [CHU[h], 'trăm'] : [];
    if (t > 1) out.push(CHU[t], 'mươi'); else if (t === 1) out.push('mười'); else if (u && out.length) out.push('linh');
    if (u) out.push(u === 1 && t > 1 ? 'mốt' : u === 4 && t > 1 ? 'tư' : u === 5 && t ? 'lăm' : CHU[u]);
    return out.join(' ');
  }
  function vietnamese(n) {
    const parts = named(groups(n, 3), NAMES), out = [];
    parts.forEach(([v, name], i) => { if (v) out.push(smallVi(v, i > 0), name); else if (name && parts.slice(i + 1).some(p => p[0])) out.push('không', name); });
    return out.filter(Boolean).join(' ');
  }
  const read = n => vi ? vietnamese(n) : english(n);
  const spaced = n => groups(n, 3).join('\u202f');
  // how the number begins: the left group, and its name
  const left = n => groups(n, 3)[0], unit = n => NAMES.slice(-groups(n, 3).length)[0];
  const signed = n => named(groups(n, 4), SAID).map(([, word], i) => `${groups(n, 4)[i]} ${word}`.trim()).join(' ');
  function byFour(n) {
    const words = vi ? { '億': v => `${v} trăm triệu`, '万': v => `${v} vạn`, '': String } : { '億': v => `${v} times a hundred million`, '万': v => `${v} times ten thousand`, '': String };
    const said = named(groups(n, 4), SIGNS).filter(p => p[0]).map(([v, sign]) => words[sign](v));
    return said.length < 2 ? said[0] : said.slice(0, -1).join(', ') + (vi ? ' và ' : ', and ') + said[said.length - 1];
  }

  const svg = el('svg', { viewBox: '0 0 700 230', role: 'img' });
  const say = el('p', { class: 'say', 'aria-live': 'polite' });
  const guesses = el('div', { class: 'row' }), folds = el('div', { class: 'row' }), more = el('div', { class: 'row' });
  function draw() {
    const n = ROUNDS[round], digits = String(n), W = 70, x0 = 350 - digits.length * W / 2, y = 96, H = 108, T = size ? 12 : 0;
    const parts = size ? groups(n, size) : [digits], names = (size === 4 ? SIGNS : NAMES).slice(-parts.length), kids = [el('rect', { width: 700, height: 230, fill: '#dfeaea' })];
    let at = 0;
    parts.forEach((part, i) => {
      const a = x0 + at * W - (i ? 0 : 12), b = x0 + (at + part.length) * W + (i === parts.length - 1 ? 12 : 0), up = (parts.length - 1 - i) % 2, p = up ? y : y + T, q = up ? y + T : y;
      kids.push(el('polygon', { points: `${a},${p} ${b},${q} ${b},${q + H} ${a},${p + H}`, fill: up ? SHADE : CREAM, stroke: DARK, 'stroke-width': 3, 'stroke-linejoin': 'round' }));
      [...part].forEach((d, j) => {
        const x = x0 + (at + j + .5) * W, top = p + (q - p) * (x - a) / (b - a);
        kids.push(el('text', { x, y: top + 82, 'text-anchor': 'middle', 'font-size': 76, 'font-weight': 700, 'font-family': 'Helvetica, Arial, sans-serif', fill: INK }, d));
      });
      at += part.length;
      if (i < parts.length - 1) {
        const x = x0 + at * W, wide = size === 4 ? 64 : 166;
        kids.push(el('line', { x1: x, y1: 62, x2: x, y2: y + 4, stroke: RUST, 'stroke-width': 4 }), el('rect', { x: x - wide / 2, y: 14, width: wide, height: 50, rx: 9, fill: GOLD, stroke: INK, 'stroke-width': 2.4 }),
          el('text', { x, y: 51, 'text-anchor': 'middle', 'font-size': 34, 'font-weight': 700, fill: INK }, names[i]));
      }
    });
    svg.replaceChildren(...kids);
    svg.setAttribute('aria-label', !size ? (vi ? `Một dải giấy phẳng ghi ${digits}.` : `A flat strip with the digits ${digits}.`)
      : vi ? `Dải giấy gấp ${parts.length - 1} lần, các mảnh ghi: ${parts.join(', ')}.` : `The strip with ${parts.length === 2 ? '1 fold' : `${parts.length - 1} folds`}. On its pieces: ${parts.join(', ')}.`);
  }
  function tell() {
    const n = ROUNDS[round], g = left(n), u = unit(n), k = g.length;
    if (!guess) { say.textContent = vi ? 'Dải giấy chưa gấp. Đọc số này, em nói gì trước tiên? Em đoán trước đi.' : 'The strip is flat. How does this number begin when you read it aloud? Guess first.'; return; }
    if (!size) { say.textContent = vi ? `Dải giấy lại phẳng: ${n}. Em gấp cách nào?` : `The strip is flat again: ${n}. Which fold do you choose?`; return; }
    if (size === 4) {
      say.textContent = vi ? `Gấp theo bốn chữ số, như ở Trung Quốc và Nhật Bản: ${signed(n)}. Nghĩa là ${byFour(n)}. Nếp gấp dời chỗ. Có chữ số nào đổi chỗ không?`
        : `Folded after four digits, as in China and Japan: ${signed(n)}. That is ${byFour(n)}. The fold has moved. Has any digit moved?`;
      return;
    }
    const hit = guess === k;
    const first = vi ? (hit ? `Em đoán đúng: ${g} ${u}.` : `Em đoán ${String(n).slice(0, guess)} ${u}. Nhưng đếm từ hàng đơn vị thì mảnh bên trái có ${k} chữ số: ${g} ${u}.`)
      : (hit ? `Your guess is right: ${g} ${u}.` : `Your guess was ${String(n).slice(0, guess)} ${u}. But count from the ones: the left piece has ${k === 1 ? 'one digit' : k === 2 ? 'two digits' : 'three digits'}, so it is ${g} ${u}.`);
    say.textContent = vi ? `${first} Gấp theo ba chữ số: ${spaced(n)}. Đọc là: ${read(n)}.` : `${first} Folded after three digits: ${spaced(n)}. Read it: ${read(n)}.`;
  }
  const button = (k, text, label, f, off = false) => { const b = el('button', { type: 'button', 'aria-label': label, 'data-k': k, onclick: f }, text); b.disabled = off; return b; };
  function start(k) { round = k; size = 0; guess = 0; show(); }
  function show() {
    const had = box.contains(document.activeElement) ? document.activeElement.getAttribute('data-k') : null, n = ROUNDS[round];
    guesses.replaceChildren(...(guess ? [] : [1, 2, 3].map(k => { const t = `${String(n).slice(0, k)} ${unit(n)}`; return button(`g${k}`, t, vi ? `Em đoán số này bắt đầu bằng ${t}` : `I guess that it begins with ${t}`, () => { guess = k; size = 3; show(); }); })));
    folds.replaceChildren(...(guess ? [[3, vi ? 'Gấp theo ba' : 'Fold by threes', vi ? 'Gấp theo ba chữ số, tính từ hàng đơn vị' : 'Fold after each three digits, from the ones'],
      [4, vi ? 'Gấp theo bốn' : 'Fold by fours', vi ? 'Gấp theo bốn chữ số, tính từ hàng đơn vị' : 'Fold after each four digits, from the ones'], [0, vi ? 'Để phẳng' : 'Flat', vi ? 'Mở phẳng dải giấy' : 'Pull the strip flat']]
      .map(([k, t, label]) => button(`f${k}`, t, label, () => { size = k; show(); }, size === k)) : []));
    more.replaceChildren(button('again', vi ? 'Làm lại' : 'Once more', vi ? 'Làm lại số này từ đầu' : 'Begin once more with this number', () => start(round)),
      button('next', vi ? 'Số khác' : 'Another number', vi ? 'Sang số tiếp theo' : 'Go to the next number', () => start((round + 1) % ROUNDS.length)));
    draw(); tell();
    if (had) (box.querySelector(`[data-k="${had}"]:not([disabled])`) || folds.querySelector('button:not([disabled])') || guesses.firstChild).focus({ preventScroll: true });
  }
  box.append(svg, say, guesses, folds, more);
  start(0);
});
