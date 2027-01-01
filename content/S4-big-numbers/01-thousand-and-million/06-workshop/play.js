// The rope with ten spaces: the card at the top goes from 100 up to 1 000 000, and the peg stays where it is. The child says its number first, and then the rope tells it.
Tales.start('top-card', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi';
  const big = n => n < 10000 ? String(n) : String(n).replace(/\B(?=(\d{3})+$)/g, '\u2009');
  const W = vi ? {
    title: 'Sợi dây có mười khoảng', cards: 'Thẻ trên cùng', peg: 'Chiếc kẹp đỏ', up: 'Lên nửa khoảng', down: 'Xuống nửa khoảng', picks: 'Chiếc kẹp ở số nào?', card: 'Thẻ', shows: 'Chiếc kẹp',
    place: (w, h) => [w ? `${w} khoảng` : '', h ? (w ? 'rưỡi' : 'nửa khoảng') : ''].filter(Boolean).join(' '),
    ask: (top, p) => `Tấm thẻ trên cùng ghi ${big(top)}. Chiếc kẹp ở phía trên số 0 đúng ${p}. Đó là số nào?`,
    yes: 'Đúng rồi.', no: n => `Em nói ${n}. Mình cùng tính nhé.`, why: (top, one, p, n) => `Mười khoảng là ${big(top)}, nên mỗi khoảng là ${big(one)}. Chiếc kẹp ở ${p}: ${big(n)}.`,
    same: 'Chiếc kẹp không nhúc nhích, mà con số đã khác.', next: 'Em thay thẻ khác, hoặc dời chiếc kẹp.', unknown: 'chưa biết',
  } : {
    title: 'The rope with ten spaces', cards: 'Card at the top', peg: 'The red peg', up: 'Half a space up', down: 'Half a space down', picks: 'What does the peg show?', card: 'Card', shows: 'Peg',
    place: (w, h) => w ? `${w} ${w === 1 && !h ? 'space' : 'spaces'}${h ? ' and a half' : ''}` : 'half a space',
    ask: (top, p) => `The card at the top says ${big(top)}. The peg is ${p} above the 0. What does it show?`,
    yes: 'Yes.', no: n => `You said ${n}. Let us work it out.`, why: (top, one, p, n) => `Ten spaces are ${big(top)}, so one space is worth ${big(one)}. The peg is at ${p}: ${big(n)}.`,
    same: 'The peg has not moved, and yet it has another number.', next: 'Take another card, or move the peg.', unknown: 'not yet known',
  };
  const TOPS = [100, 1000, 10000, 100000, 1000000], X = 110, LOW = 420, STEP = 36;
  let card = 0, half = 7, known = {}, open = false;           // half: the height of the peg in half spaces
  const svg = el('svg', { viewBox: '0 0 520 470', role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' });
  const value = (i = card) => TOPS[i] / 20 * half, place = () => W.place(Math.floor(half / 2), half % 2);
  const text = (x, y, words, size = 26, at = 'start', fill = '#2b2b2b') => el('text', { x, y, 'font-size': size, 'font-weight': 600, 'text-anchor': at, fill }, words);
  const label = (x, y, words, fill) => {
    const w = words.length * 15 + 24;
    return [el('rect', { x, y: y - 21, width: w, height: 42, rx: 6, fill, stroke: '#2b2b2b', 'stroke-width': 2 }), text(x + w / 2, y + 9, words, 26, 'middle')];
  };
  const draw = () => {
    const at = h => LOW - h * STEP / 2;
    svg.replaceChildren(el('rect', { x: 0, y: 0, width: 520, height: 470, rx: 8, fill: '#fffaf0' }), el('path', { d: `M${X} 8 V456`, stroke: '#7a5a2c', 'stroke-width': 9 }), el('path', { d: `M${X} 8 V456`, stroke: '#e9cf97', 'stroke-width': 5 }));
    for (let i = 0; i <= 10; i++) svg.append(el('ellipse', { cx: X, cy: at(2 * i), rx: 11, ry: 8, fill: '#e9cf97', stroke: '#7a5a2c', 'stroke-width': 2 }));
    svg.append(...label(X + 24, at(20), big(TOPS[card]), '#fbdc86'), ...label(X + 24, at(0), '0', '#fff'));
    svg.append(el('path', { d: `M${X + 12} ${at(half) - 8} H${X - 34} L${X - 62} ${at(half) - 13} V${at(half) + 13} L${X - 34} ${at(half) + 8} H${X + 12} Z M${X - 34} ${at(half)} H${X + 12}`, fill: '#d3493d', stroke: '#2b2b2b', 'stroke-width': 2 }));
    if (half < 18 && half > 2) svg.append(text(X + 24, at(half) + 9, open ? big(value()) : '?', 28, 'start', '#a8330a'));
    svg.append(el('path', { d: 'M312 76 H508', stroke: '#2b2b2b', 'stroke-width': 2 }), text(398, 66, W.card, 20, 'end'), text(508, 66, W.shows, 20, 'end'));
    TOPS.forEach((top, i) => { if (known[i]) svg.append(text(398, 112 + i * 40, big(top), 22, 'end'), text(508, 112 + i * 40, big(value(i)), 22, 'end', '#a8330a')); });
    svg.setAttribute('aria-label', `${W.title}. ${W.card}: ${big(TOPS[card])}. ${W.shows}: ${place()}, ${open ? big(value()) : W.unknown}.`);
  };
  const button = (words, f) => el('button', { type: 'button', onclick: f }, words);
  const row = (words, ...buttons) => el('div', { class: 'row', role: 'group', 'aria-label': words }, el('span', {}, words), ...buttons);
  const cards = row(W.cards, ...TOPS.map((top, i) => button(big(top), () => { card = i; ask(); })));
  const move = by => () => { half = Math.max(1, Math.min(19, half + by)); known = {}; ask(); };
  const up = button(W.up, move(1)), down = button(W.down, move(-1)), pegs = row(W.peg, up, down), picks = row(W.picks);
  const choices = () => {                                     // the right number, and two that have a 0 too many or too few
    const v = value(), all = [v / 100, v / 10, v, v * 10, v * 100].filter(n => Number.isInteger(n) && n <= 1000000), here = all.indexOf(v);
    const from = Math.max(0, Math.min(all.length - 3, here - (half + card) % 3)), three = all.slice(from, from + 3), turn = (half * 2 + card) % three.length;
    return [...three.slice(turn), ...three.slice(0, turn)];
  };
  const ask = () => {
    open = false; say.textContent = W.ask(TOPS[card], place());
    cards.querySelectorAll('button').forEach((b, i) => b.setAttribute('aria-pressed', String(i === card)));
    up.disabled = half === 19; down.disabled = half === 1;
    picks.replaceChildren(picks.firstChild, ...choices().map(n => button(big(n), () => tell(n)))); picks.style.display = '';
    draw();
  };
  const tell = n => {
    const others = Object.keys(known).some(i => +i !== card);
    open = true; known[card] = true; picks.style.display = 'none';
    say.textContent = [n === value() ? W.yes : W.no(big(n)), W.why(TOPS[card], TOPS[card] / 10, place(), value()), others ? W.same : '', W.next].filter(Boolean).join(' ');
    draw(); cards.querySelectorAll('button')[(card + 1) % TOPS.length].focus({ preventScroll: true });
  };
  box.append(svg, say, picks, cards, pegs);
  ask();
});
