// Two drawers: one for the kilograms and one for at most 999 grams. Begin with 1 kg 600 g of nails, add bags of nails until the card is right, and say each time first if a thousand moves out.
Tales.start('two-drawers', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi', INK = '#3b3a36', DARK = '#8a6238', WOOD = '#efd9ab', IN = '#f3e3c2', NAILS = '#9aa7ad', PACK = '#c79a62', NEW = '#f2c230', RED = '#c8452f', CREAM = '#fffaf0';
  const START = 1600, FULL = 1000, MOST = 5000, BAGS = [5, 100, 250, 500, 750], CARDS = [2600, 3200, 3050, 2005, 3000];
  let want = CARDS[0], now = START, bag = 0, moved = 0, taken = [], news = '';
  const both = g => [Math.floor(g / FULL) ? `${Math.floor(g / FULL)} kg` : '', g % FULL ? `${g % FULL} g` : ''].filter(Boolean).join(' ');
  const fewest = goal => {                                     // the smallest number of bags from the start to the goal
    const best = [0];
    for (let g = 5; g <= goal - START; g += 5) best[g] = 1 + Math.min(...BAGS.filter(b => b <= g).map(b => best[g - b]));
    return best[goal - START];
  };
  const svg = el('svg', { viewBox: '0 0 640 400', role: 'img' });
  const say = el('p', { class: 'say', 'aria-live': 'polite' }), list = el('p', {});
  const text = (x, y, words, size, fill = INK, anchor = 'middle') => el('text', { x, y, 'text-anchor': anchor, 'font-size': size, 'font-weight': 700, fill }, words);
  const rect = (x, y, width, height, fill, stroke = DARK, rx = 4) => el('rect', { x, y, width, height, rx, fill, stroke, 'stroke-width': 2.5 });

  function draw() {
    const kg = Math.floor(now / FULL), g = now % FULL;
    const kids = [el('rect', { width: 640, height: 400, rx: 10, fill: WOOD }),
      rect(20, 16, 290, 64, CREAM), text(165, 60, `${vi ? 'cần' : 'wanted'}: ${both(want)}`, 27),
      rect(20, 104, 290, 220, '#a97c45'), rect(28, 112, 274, 204, IN), rect(12, 316, 306, 62, DARK, '#5e4226'), text(165, 358, `${kg} kg`, 32, '#fff'),
      rect(352, 104, 268, 220, '#a97c45'), rect(360, 112, 252, 204, IN), rect(344, 316, 284, 62, DARK, '#5e4226'), text(486, 358, `${g} g`, 32, '#fff')];
    for (let i = 0; i < kg; i++) {
      const x = 40 + (i % 2) * 130, y = 122 + Math.floor(i / 2) * 96;
      kids.push(rect(x, y, 120, 86, moved > 0 && i >= kg - moved ? NEW : PACK), el('path', { d: `M${x} ${y + 20} h120 M${x + 24} ${y} v86`, stroke: RED, 'stroke-width': 4, fill: 'none' }), text(x + 70, y + 63, '1 kg', 29));
    }
    for (let i = 0; i < 10; i++) {                              // ten places of 100 g; a place is filled as high as its grams say
      const x = 366 + (i % 5) * 48.5, y = 120 + Math.floor(i / 5) * 97, part = Math.max(0, Math.min(100, g - i * 100)) / 100;
      if (part) kids.push(el('rect', { x, y: y + 91 * (1 - part), width: 45, height: 91 * part, fill: NAILS }));
      kids.push(el('rect', { x, y, width: 45, height: 91, fill: 'none', stroke: '#b89a66', 'stroke-width': 1.6, 'stroke-dasharray': '5 4' }));
    }
    if (bag) kids.push(el('path', { d: 'M404 22 l16 -12 l18 9 l18 -9 l18 9 l18 -9 l18 9 l18 -9 l18 9 l14 -8 l12 11 l8 70 H396 Z', fill: '#dcb98a', stroke: DARK, 'stroke-width': 2.5 }), text(486, 68, `+ ${bag} g`, 31));
    svg.replaceChildren(...kids);
    svg.setAttribute('aria-label', (vi ? `Ngăn lớn có ${kg} ki-lô-gam, ngăn nhỏ có ${g} gam.` : `The large drawer holds ${kg} ${kg === 1 ? 'kilogram' : 'kilograms'}, the small one ${g} grams.`) + (bag ? (vi ? ` Thêm một túi ${bag} gam.` : ` ${bag} grams more are coming.`) : ''));
  }
  function tell() {
    const n = taken.length, g = now % FULL;
    if (bag) say.textContent = vi ? `Ngăn nhỏ đang có ${g} g, bây giờ thêm ${bag} g. Ngăn vẫn đóng được, hay một nghìn phải dọn đi? Em nói trước nhé.` : `The small drawer holds ${g} g, and now ${bag} g more come. Does it still shut, or does a thousand move out? Say it first.`;
    else if (now === want) {
      const less = fewest(want) < n;
      say.textContent = news + (vi ? ` Đúng như tấm thẻ: ${both(want)}. Em đã thêm ${n} lần. ${less ? 'Còn cách khác ít lần hơn nữa đấy.' : 'Không có cách nào ít lần hơn.'}`
        : ` That is what the card says: ${both(want)}. You added something ${n} times. ${less ? 'It can be done with fewer.' : 'Nobody can do it with fewer.'}`);
    } else if (now > want) say.textContent = news + (vi ? ` Thế là nhiều hơn số trên thẻ, ${both(want)}. Em lấy bớt ra nhé.` : ` That is more than the card says, ${both(want)}. Take something out again.`);
    else if (!news) say.textContent = vi ? `Hai ngăn có ${both(now)}. Thẻ ghi ${both(want)}. Em thêm gì trước?` : `There are ${both(now)} in the two drawers. The card says ${both(want)}. What do you add first?`;
    else say.textContent = news + (vi ? ' Thêm gì nữa nào?' : ' What comes next?');
    list.textContent = n ? (vi ? 'Đã thêm: ' : 'Added: ') + taken.map(b => `${b} g`).join(', ') + '.' : '';
  }
  const button = (words, label, f) => el('button', { type: 'button', 'aria-label': label, onclick: f }, words);
  const total = () => vi ? ` Cả hai ngăn có ${both(now)}, tức là ${now} g.` : ` Together it is ${both(now)}, and that is ${now} g.`;
  const answer = out => {
    if (!bag) return;
    const sum = now % FULL + bag, over = sum >= FULL, right = out === over;
    news = (vi ? (right ? 'Đúng rồi. ' : 'Em xem lại nhé. ') : right ? 'Yes. ' : 'Look again. ') + `${sum - bag} g + ${bag} g = ${sum} g. `
      + (!over ? (vi ? 'Chưa đủ 1000 g, ngăn nhỏ vẫn đóng được.' : 'That is less than 1000 g, so the small drawer shuts.')
        : sum === FULL ? (vi ? 'Vừa đúng một nghìn dọn đi, ngăn nhỏ trống trơn.' : 'That is exactly a thousand. It moves out, and the small drawer is empty.')
          : vi ? `Một nghìn dọn đi, ${sum - FULL} g ở lại.` : `A thousand moves out, and ${sum - FULL} g stay.`);
    now += bag; taken = [...taken, bag]; bag = 0; moved = over ? 1 : 0;
    news += total(); show();
  };
  const fits = button(vi ? 'Vẫn đóng được' : 'It still shuts', vi ? 'Ngăn nhỏ vẫn đóng được' : 'The small drawer still shuts', () => answer(false));
  const moves = button(vi ? 'Một nghìn dọn đi' : 'A thousand moves out', vi ? 'Một nghìn gam dọn sang ngăn lớn' : 'A thousand grams move into the large drawer', () => answer(true));
  const adds = BAGS.map(b => button(`+ ${b} g`, vi ? `Thêm ${b} gam` : `Add ${b} grams`, () => { bag = b; moved = 0; show(); }));
  const back = button(vi ? 'Lấy lần cuối ra' : 'Take the last one out', vi ? 'Lấy ra phần vừa thêm sau cùng' : 'Take out again what was added last', () => {
    if (bag || !taken.length) return;
    const last = taken[taken.length - 1], g = now % FULL;
    news = last > g ? (vi ? `Lấy ra ${last} g mà ngăn nhỏ chỉ có ${g} g. Một ki-lô-gam phải dọn về: ${g + FULL} g − ${last} g = ${g + FULL - last} g.` : `${last} g must come out, but the small drawer has only ${g} g. So a kilogram is opened and comes back: ${g + FULL} g − ${last} g = ${g + FULL - last} g.`)
      : vi ? `Lấy ra ${last} g: ${g} g − ${last} g = ${g - last} g.` : `${last} g come out: ${g} g − ${last} g = ${g - last} g.`;
    now -= last; taken = taken.slice(0, -1); moved = 0;
    news += total(); show();
  });
  const again = () => { now = START; bag = 0; moved = 0; taken = []; news = ''; show(); };
  const reset = button(vi ? 'Làm lại' : 'Begin again', vi ? 'Làm lại với cùng tấm thẻ' : 'Begin again with the same card', again);
  const card = button(vi ? 'Thẻ khác' : 'Another card', vi ? 'Lấy một tấm thẻ khác' : 'Take another card', () => { want = CARDS[(CARDS.indexOf(want) + 1) % CARDS.length]; again(); });
  function show() {
    fits.disabled = moves.disabled = !bag;
    adds.forEach((b, i) => { b.disabled = Boolean(bag) || now >= want || now + BAGS[i] >= MOST; });
    back.disabled = Boolean(bag) || !taken.length;
    draw(); tell();
  }
  box.append(svg, say, el('div', { class: 'row' }, fits, moves), el('div', { class: 'row' }, ...adds), el('div', { class: 'row' }, back, reset, card), list);
  show();
});
