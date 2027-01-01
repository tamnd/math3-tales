// Lay the brackets in one of three places of a line with a plus and a times, say how many cups that is, and then the cups appear: loose ones and trays.
Tales.start('cups-brackets', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi', INK = '#3b3a36', RUST = '#b5452c', WOOD = '#b98a55';
  // a, b, c, whether the plus comes before the times, and four numbers to choose from
  const LINES = [[2, 3, 4, true, [9, 14, 20, 24]], [2, 3, 4, false, [9, 10, 14, 24]], [5, 2, 3, true, [10, 11, 21, 30]], [4, 2, 1, false, [7, 8, 9, 12]]];
  let at = 0, place = 0, guess = null;
  const svg = el('svg', { viewBox: '0 0 640 370', role: 'img' });
  const say = el('p', { class: 'say', 'aria-live': 'polite' });
  const places = el('div', { class: 'row', role: 'group', 'aria-label': vi ? 'Đặt ngoặc ở đâu' : 'Where the brackets lie' });
  const numbers = el('div', { class: 'row', role: 'group', 'aria-label': vi ? 'Em đoán mấy cái chén' : 'How many cups you say' });
  const signs = () => LINES[at][3] ? ['+', '×'] : ['×', '+'];
  // place 0: no brackets, 1: round the first two numbers, 2: round the last two
  function words(where = place) {
    const [a, b, c] = LINES[at], [p, q] = signs();
    return where === 1 ? `(${a} ${p} ${b}) ${q} ${c}` : where === 2 ? `${a} ${p} (${b} ${q} ${c})` : `${a} ${p} ${b} ${q} ${c}`;
  }
  // what stands on the table: trays, cups on each tray, loose cups, and the line with the first step done
  function table() {
    const [a, b, c, plus] = LINES[at];
    if (plus) return place === 1 ? { trays: a + b, each: c, loose: 0, step: `${a + b} × ${c}` } : { trays: b, each: c, loose: a, step: `${a} + ${b * c}` };
    return place === 2 ? { trays: a, each: b + c, loose: 0, step: `${a} × ${b + c}` } : { trays: a, each: b, loose: c, step: `${a * b} + ${c}` };
  }
  const total = () => { const t = table(); return t.trays * t.each + t.loose; };
  const idle = () => place === (LINES[at][3] ? 2 : 1);
  const cup = (x, y) => el('g', { transform: `translate(${x} ${y})`, stroke: INK, 'stroke-width': 1.8 },
    el('path', { d: 'M12 -17 q10 0 8 7 q-3 6 -10 5', fill: 'none', 'stroke-width': 3 }), el('path', { d: 'M-13 -20 H13 Q13 -2 6 0 H-6 Q-13 -2 -13 -20 Z', fill: '#fff' }),
    el('path', { d: 'M-12 -11 Q0 -8 12 -11', fill: 'none', stroke: '#2f6f8f', 'stroke-width': 2.4 }));
  function draw() {
    const kids = [el('rect', { x: 0, y: 0, width: 640, height: 370, rx: 8, fill: '#f7e3c4' })];
    const wide = c => c === ' ' ? 15 : /[()]/.test(c) ? 20 : 33;
    let x = 320 - [...words()].reduce((sum, c) => sum + wide(c), 0) / 2;
    for (const c of words()) {
      if (c !== ' ') kids.push(el('text', { x: x + wide(c) / 2, y: 66, 'text-anchor': 'middle', 'font-size': 56, 'font-weight': 700, fill: /[()]/.test(c) ? RUST : INK }, c));
      x += wide(c);
    }
    if (guess === null) {
      // the cloth: it hangs over the cups, with folds, a stripe and a wavy hem
      const fold = d => el('path', { d, fill: 'none', stroke: '#7ba9bf', 'stroke-width': 3 });
      kids.push(el('path', { d: `M604 344 C586 300 596 124 556 112 C520 100 496 120 462 106 C420 90 392 116 350 102 C310 90 284 114 242 102 C200 92 176 116 130 108 C92 104 82 108 74 124 C48 176 54 300 36 344 ${'q14.2 16 28.4 0 '.repeat(20)}Z`, fill: '#bcd9e6', stroke: INK, 'stroke-width': 2.2 }),
        el('path', { d: 'M41 326 Q320 344 599 326', fill: 'none', stroke: '#f4f7f9', 'stroke-width': 6 }),
        ...['M84 140 Q74 240 64 322', 'M130 110 Q128 200 120 326', 'M242 104 Q246 130 242 160', 'M350 104 Q352 130 350 158', 'M462 108 Q466 210 474 326', 'M552 130 Q566 230 574 322'].map(fold),
        el('text', { x: 320, y: 264, 'text-anchor': 'middle', 'font-size': 110, 'font-weight': 700, fill: RUST }, '?'));
    } else {
      // everything is as large as it fits: two trays side by side, and the loose cups in two columns at the left
      const { trays, each, loose } = table(), left = loose ? 128 : 10, wide = (630 - left) / 2, w = 36 * each + 14, rows = Math.max(Math.ceil(trays / 2), Math.ceil(loose / 2));
      const k = Math.min(1.5, (wide - 8) / (w + 20), 262 / (rows * 44)), high = Math.min(262 / rows, 46 * k + 26), line = i => 98 + high * i + 32 * k;
      const big = (x, y, size, ...parts) => el('g', { transform: `translate(${x} ${y}) scale(${size})` }, ...parts);
      for (let i = 0; i < loose; i++) kids.push(big(30 + 58 * (i % 2), line(Math.floor(i / 2)), k, cup(0, 0)));
      for (let i = 0; i < trays; i++) {
        kids.push(big(left + wide * (i % 2 + .5), line(Math.floor(i / 2)), k, ...[...Array(each).keys()].map(j => cup(36 * (j - (each - 1) / 2) - 3, -6)),
          el('path', { d: `M${-w / 2 - 8} -12 L${-w / 2} 3 H${w / 2} L${w / 2 + 8} -12 L${w / 2 + 2} -5 H${-w / 2 - 2} Z`, fill: WOOD, stroke: INK, 'stroke-width': 1.8 })));
      }
    }
    svg.replaceChildren(...kids);
    const t = table();
    svg.setAttribute('aria-label', guess === null ? (vi ? `Dòng tính ${words()}. Chén còn phủ khăn.` : `The line ${words()}. The cups are still under a cloth.`)
      : vi ? `Dòng tính ${words()}. Số khay: ${t.trays}, số chén trên mỗi khay: ${t.each}, số chén để rời: ${t.loose}.` : `The line ${words()}. Trays: ${t.trays}, cups on each tray: ${t.each}, loose cups: ${t.loose}.`);
  }
  const tie = s => s.replace(/ ([+×]) /g, '\u00a0$1\u00a0');  // a line of signs stays together on a narrow screen
  function tell() {
    if (guess === null) {
      say.textContent = tie(vi ? `${words()}: có tất cả mấy cái chén? Em chọn một số.` : `${words()}: how many cups is that? Choose a number.`);
      return;
    }
    const n = total(), { trays, each, loose, step } = table();
    let s = guess === n ? (vi ? 'Đúng rồi. ' : 'That is right. ') : vi ? `Em đoán ${guess}. Em thử đếm số chén nhé. ` : `You said ${guess}. Count the cups. `;
    s += `${words()} = ${step} = ${n}. `;
    s += loose ? (vi ? `Số khay: ${trays}, mỗi khay ${each} cái chén. Để rời: ${loose}. ` : `Trays: ${trays}, with ${each} cups on each. Loose cups: ${loose}. `) : vi ? `Số khay: ${trays}, mỗi khay ${each} cái chén, không có chén nào để rời. ` : `Trays: ${trays}, with ${each} cups on each, and no loose cups. `;
    if (idle()) s += vi ? 'Ngoặc ở chỗ này chẳng thay đổi gì, vì phép nhân vốn được tính trước phép cộng.' : 'In this place the brackets change nothing, because the times comes before the plus anyway.';
    else s += vi ? 'Bây giờ em đặt ngoặc vào chỗ khác xem.' : 'Now lay the brackets in another place.';
    say.textContent = tie(s);
  }
  const button = (label, name, f) => el('button', { type: 'button', 'aria-label': name, onclick: f }, label);
  const placed = [0, 1, 2].map(i => button('', '', () => { place = i; guess = null; show(); }));
  const guesses = [0, 1, 2, 3].map(i => button('', '', () => { if (guess === null) { guess = LINES[at][4][i]; show(); } }));
  function show() {
    draw(); tell();
    placed.forEach((b, i) => {
      b.textContent = words(i);
      b.setAttribute('aria-label', vi ? `Chọn dòng ${words(i)}` : `Take the line ${words(i)}`);
      b.setAttribute('aria-pressed', i === place);
    });
    guesses.forEach((b, i) => {
      const n = LINES[at][4][i];
      b.textContent = n;
      b.setAttribute('aria-label', vi ? `Em đoán ${n} cái chén` : `I say ${n} cups`);
      b.setAttribute('aria-pressed', guess === n);
    });
  }
  places.append(...placed);
  numbers.append(...guesses);
  box.append(svg, places, numbers, say, el('div', { class: 'row' }, button(vi ? 'Dòng khác' : 'Another line', vi ? 'Lấy một dòng tính khác' : 'Take another line', () => { at = (at + 1) % LINES.length; place = 0; guess = null; show(); })));
  show();
});
