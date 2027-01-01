// The frame: the child chooses a row, says if the frame will close, and then the mirrors are laid. "No more frames" is checked, and the reason is told.
// A frame on its side is the same frame, so each one is kept by its short side.
Tales.start('close-the-frame', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi';
  const HEAPS = [12, 16, 20, 30, 36], FIRST = 20, SIZE = 410;
  const list = (words, and) => words.length < 2 ? words.join('') : `${words.slice(0, -1).join(', ')} ${and} ${words.at(-1)}`;
  const W = vi ? {
    title: 'Gương trên sàn', heaps: 'Số gương', heap: n => `${n} tấm`, row: 'Mỗi hàng', picks: ['Khung sẽ khép kín', 'Sẽ còn thừa gương'], less: 'Bớt một tấm', more: 'Thêm một tấm', none: 'Hết khung rồi',
    rest: k => `còn ${k} tấm`, left: k => `thừa ${k} tấm`, frame: (a, b) => `${b} × ${a}`, size: c => `${c} tấm`,
    ask: (n, c) => `Có ${n} tấm gương, mỗi hàng ${c} tấm. Khung có khép kín không?`, yes: 'Đúng như em đoán.', no: 'Lần này khác với em đoán.',
    closed: (r, c) => `Được ${r} hàng đủ, không thừa tấm nào. Khung khép kín.`, open: (r, c, k) => `Được ${r} hàng đủ, còn thừa ${k} tấm. Khung không khép kín.`, fresh: 'Khung này mới, em ghi lại nhé.', known: 'Khung này em đã có rồi.', lying: 'Đây là một khung em đã có, chỉ nằm nghiêng đi.',
    found: w => w.length ? `Các khung đã tìm được: ${w.join(', ')}.` : 'Em chưa tìm được khung nào.', still: 'Chưa hết đâu, vẫn còn khung em chưa ghi. Em thử lần lượt từ 1 xem.',
    all: (s, m, n, gaps) => `Đúng, hết khung rồi. Cạnh ngắn có thể là ${list(s, 'hoặc')}.${gaps.length ? ` Cạnh ngắn là ${list(gaps, 'hoặc')} thì thừa gương.` : ''} Nếu cạnh ngắn là ${m} thì phải có ít nhất ${m} hàng, mỗi hàng ${m} tấm, tức là ${m * m} tấm. Mà em chỉ có ${n}.`,
  } : {
    title: 'The mirrors on the floor', heaps: 'How many mirrors', heap: n => `${n} mirrors`, row: 'In each row', picks: ['The frame will close', 'Some will be left over'], less: 'One less', more: 'One more', none: 'There are no more frames',
    rest: k => `${k} more`, left: k => `${k} left over`, frame: (a, b) => `${a} × ${b}`, size: c => `${c}`,
    ask: (n, c) => `There are ${n} mirrors, and ${c} ${c === 1 ? 'goes' : 'go'} in each row. Will the frame close?`, yes: 'It is as you said.', no: 'This time it is not as you said.',
    closed: r => `${r} full ${r === 1 ? 'row' : 'rows'}, and nothing is left over. The frame closes.`, open: (r, c, k) => `${r} full ${r === 1 ? 'row' : 'rows'}, and ${k} ${k === 1 ? 'mirror is' : 'mirrors are'} left over. The frame does not close.`, fresh: 'This frame is new, and it goes on your list.', known: 'You have this frame already.', lying: 'You have this frame already, and now it lies on its side.',
    found: w => w.length ? `Your frames: ${w.join(', ')}.` : 'You have no frame yet.', still: 'Not yet. There is a frame that is not on your list. Try the rows in order, from 1 on.',
    all: (s, m, n, gaps) => `Right, you have them all. The short side can be ${list(s, 'or')}.${gaps.length ? ` With ${list(gaps, 'or')} some mirrors are left over.` : ''} A short side of ${m} needs at least ${m} rows of ${m}, and that is ${m * m} mirrors. You have only ${n}.`,
  };
  let n = FIRST, c = 6, laid = false, mine = new Map();          // mine: the short side of each frame, and the row with which it was found
  const svg = el('svg', { viewBox: `0 0 ${SIZE} ${SIZE}`, role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' }), sheet = el('p');
  const button = (words, f) => el('button', { type: 'button', onclick: f }, words);
  const row = (words, ...buttons) => el('div', { class: 'row', role: 'group', ...(words ? { 'aria-label': words } : {}) }, ...(words ? [el('span', {}, words)] : []), ...buttons);
  const write = (x, y, words) => el('text', { x, y, 'text-anchor': 'middle', 'font-size': 24, 'font-weight': 600, fill: '#2b2b2b' }, words);

  const draw = () => {                                            // before the answer one row lies there, and the others are a number below
    const full = Math.floor(n / c), over = n % c, rows = Math.ceil(n / c), a = Math.min(370 / c, 330 / rows, 62);
    const x0 = (SIZE - c * a) / 2, y0 = Math.max(18, (350 - rows * a) / 2);
    svg.replaceChildren(el('rect', { x: 0, y: 0, width: SIZE, height: SIZE, rx: 10, fill: '#dcb98a' }));
    for (let i = 0; i < (laid ? n : c); i++) {
      const x = x0 + (i % c) * a, y = y0 + Math.floor(i / c) * a, loose = i >= full * c;
      svg.append(el('rect', { x: x + a * .04, y: y + a * .04, width: a * .92, height: a * .92, rx: a * .05, fill: loose ? '#f2c9b8' : '#d3e6ee', stroke: loose ? '#a33b1f' : '#8a6a24', 'stroke-width': a < 16 ? 1 : 2 }));
      if (a > 16) svg.append(el('path', { d: `M${x + a * .24} ${y + a * .56} l${a * .3} ${-a * .3} M${x + a * .36} ${y + a * .76} l${a * .38} ${-a * .38}`, stroke: '#fff', 'stroke-width': 2, fill: 'none' }));
    }
    if (laid && !over) svg.append(el('rect', { x: x0 - 6, y: y0 - 6, width: c * a + 12, height: rows * a + 12, rx: 4, fill: 'none', stroke: '#6b3d12', 'stroke-width': 9 }));
    const words = laid ? (over ? W.left(over) : W.frame(rows, c)) : n > c ? W.rest(n - c) : '';
    if (words) svg.append(write(SIZE / 2, 394, words));
  };
  const show = words => {
    draw();
    say.textContent = words; svg.setAttribute('aria-label', `${W.title}. ${laid ? '' : W.ask(n, c)}${laid ? (n % c ? W.open(Math.floor(n / c), c, n % c) : W.closed(n / c, c)) : ''}`);
    sheet.textContent = W.found([...mine.keys()].sort((p, q) => p - q).map(s => W.frame(s, n / s)));
    size.textContent = W.size(c); less.disabled = c === 1; more.disabled = c === n;
    picks.style.display = laid ? 'none' : '';
    [...heaps.querySelectorAll('button')].forEach((b, i) => b.setAttribute('aria-pressed', HEAPS[i] === n));
  };
  const choose = k => { c = k; laid = false; show(W.ask(n, c)); };
  const guess = closes => {
    const over = n % c, full = Math.floor(n / c), side = Math.min(c, full), old = mine.get(side);
    laid = true;
    if (!over && !old) mine.set(side, c);
    show([closes === !over ? W.yes : W.no, over ? W.open(full, c, over) : W.closed(full, c), over ? '' : !old ? W.fresh : old === c ? W.known : W.lying].filter(Boolean).join(' '));
    (c < n ? more : less).focus({ preventScroll: true });
  };
  const stop = () => {
    const sides = [], gaps = [];
    let m = 1;
    for (; m * m <= n; m++) (n % m ? gaps : sides).push(m);
    show(sides.every(s => mine.has(s)) ? W.all(sides, m, n, gaps) : W.still);
  };
  const size = el('strong', { style: 'min-width: 3.2em; text-align: center' }), less = button('−', () => choose(c - 1)), more = button('+', () => choose(c + 1));
  less.setAttribute('aria-label', W.less); more.setAttribute('aria-label', W.more);
  const lengths = row(W.row, less, size, more), picks = row('', ...W.picks.map((words, i) => button(words, () => guess(i === 0))));
  const end = row('', button(W.none, stop));
  const heaps = row(W.heaps, ...HEAPS.map(k => button(W.heap(k), () => { n = k; mine = new Map(); choose(Math.min(c, 6)); })));
  box.append(svg, say, lengths, picks, sheet, end, heaps);
  choose(6);
});
