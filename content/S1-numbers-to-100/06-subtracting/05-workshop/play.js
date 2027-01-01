// The line of flags: take some flags down, choose the end with fewer words, and look at both ways.
Tales.start('flag-line', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi', INK = '#3b3a36', RUST = '#b4532a', BLUE = '#1f5fa8', TINT = ['#f0b3a8', '#f7dd86', '#b9d3ea'];
  const words = vi ? ['', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín'] : ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'];
  const upper = s => s[0].toUpperCase() + s.slice(1), X = n => 64 + 64 * (n - 1);
  let gone = 2, guess = '';
  const svg = el('svg', { viewBox: '0 0 640 330', role: 'img', 'aria-label': vi ? 'Dây cờ ghi số từ 1 đến 9' : 'A line of flags with the numbers 1 to 9' });
  const say = el('p', { class: 'say', 'aria-live': 'polite' });
  const press = (word, act) => el('button', { type: 'button', onclick: act }, word);
  const fewer = press(vi ? 'Bớt một lá' : 'One flag fewer', () => { gone = Math.max(1, gone - 1); guess = ''; draw(); });
  const more = press(vi ? 'Thêm một lá' : 'One flag more', () => { gone = Math.min(8, gone + 1); guess = ''; draw(); });
  const ends = [['nine', vi ? 'Gỡ từ số 9' : 'Begin at the 9'], ['one', vi ? 'Gỡ từ số 1' : 'Begin at the 1']].map(([key, word]) => ({ key, button: press(word, () => { guess = key; draw(); }) }));
  function row(y, away, dots, colour) {
    const kids = [el('line', { x1: 14, y1: y, x2: 626, y2: y, stroke: '#7a5a2c', 'stroke-width': 4 })];
    for (let n = 1; n <= 9; n++) {
      const d = `M${X(n) - 23} ${y} H${X(n) + 23} V${y + 66} L${X(n)} ${y + 54} L${X(n) - 23} ${y + 66} Z`;
      if (away(n)) { kids.push(el('path', { d, fill: 'none', stroke: '#8a8a8a', 'stroke-width': 2, 'stroke-dasharray': '5 5' })); continue; }
      kids.push(el('path', { d, fill: TINT[n % 3], stroke: INK, 'stroke-width': 2, 'stroke-linejoin': 'round' }),
        el('text', { x: X(n), y: y + 42, 'font-size': 34, 'font-weight': 700, 'text-anchor': 'middle', fill: INK }, String(n)),
        el('rect', { x: X(n) - 4, y: y - 9, width: 8, height: 18, rx: 2, fill: '#c79a2b', stroke: INK, 'stroke-width': 1.5 }));
    }
    dots.forEach(n => kids.push(el('circle', { cx: X(n), cy: y + 90, r: 9, fill: colour })));
    return kids;
  }
  function draw() {
    const left = 9 - gone, back = [], hang = [], count = [];
    for (let n = 8; n >= left; n--) back.push(n);
    for (let n = gone + 1; n <= 9; n++) { hang.push(n); count.push(n - gone); }
    svg.replaceChildren(...(guess ? [...row(24, n => n > left, back, RUST), ...row(196, n => n <= gone, hang, BLUE)] : row(110, () => false, [], INK)));
    fewer.disabled = gone === 1; more.disabled = gone === 8;
    ends.forEach(e => e.button.setAttribute('aria-pressed', e.key === guess));
    const list = a => a.map(n => words[n]).join(', '), short = gone < left ? 'nine' : 'one';
    const w = n => vi ? `${upper(words[n])} tiếng.` : `${upper(words[n])} ${n === 1 ? 'word' : 'words'}.`;
    if (!guess) { say.textContent = vi ? `${upper(words[gone])} lá cờ phải xuống. Em gỡ từ đầu nào thì nói ít tiếng hơn?` : `${upper(words[gone])} ${gone === 1 ? 'flag has' : 'flags have'} to come down. At which end will you say fewer words?`; return; }
    say.textContent = vi
      ? `Từ số 9, em đếm lùi: ${list(back)}. ${w(gone)} Từ số 1, em đếm những lá còn treo: ${list(count)}. ${w(left)} Đường từ số ${short === 'nine' ? 9 : 1} ngắn hơn. Đường nào cũng còn ${words[left]} lá.`
      : `From the 9 you count back: ${list(back)}. ${w(gone)} From the 1 you count the flags that hang: ${list(count)}. ${w(left)} The way from the ${short === 'nine' ? 9 : 1} is shorter. Both ways end at ${words[left]}.`;
  }
  box.append(svg, say, el('div', { class: 'row' }, fewer, more), el('div', { class: 'row' }, ...ends.map(e => e.button)));
  draw();
});
