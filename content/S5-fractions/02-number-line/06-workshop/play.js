// The rolling wheel: the child chooses a wheel and the turns, says where it stops, and then it rolls and prints a star at each turn.
Tales.start('roll-the-wheel', (box, lang) => {
  const { el } = Tales, vi = lang === 'vi';
  const W = vi ? {
    title: 'Bánh xe trên quầy', wheels: 'Một vòng là', turns: 'Lăn', name: { 2: 'một phần hai', 3: 'một phần ba', 4: 'một phần tư' }, turn: k => `${k} vòng`,
    picks: ['Giữa đinh 0 và đinh 1', 'Đúng đinh 1', 'Giữa đinh 1 và đinh 2', 'Đúng đinh 2'], places: ['giữa đinh 0 và đinh 1', 'đúng đinh 1', 'giữa đinh 1 và đinh 2', 'đúng đinh 2'],
    now: n => `Một vòng là ${W.name[n]} chiếc bánh. Cho bánh xe lăn mấy vòng?`, ask: (n, k) => `Một vòng là ${W.name[n]} chiếc bánh, lăn ${k} vòng. Bánh xe sẽ dừng ở đâu?`,
    yes: 'Đúng như em nói.', no: 'Lần này khác với em nói.', stop: (n, k, p) => `Bánh xe dừng ở ${k}/${n}, ${W.places[p]}.`, why: n => `Cứ ${n} vòng thì được một chiếc bánh.`, stars: k => `Trên giấy có ${k + 1} ngôi sao, vì ngôi sao đầu tiên ở số 0.`, start: 'Bánh xe ở đinh 0',
  } : {
    title: 'The wheel on the counter', wheels: 'One turn is', turns: 'Roll it', name: { 2: 'one half', 3: 'one third', 4: 'one quarter' }, turn: k => k === 1 ? '1 turn' : `${k} turns`,
    picks: ['Between nail 0 and nail 1', 'On nail 1', 'Between nail 1 and nail 2', 'On nail 2'], places: ['between nail 0 and nail 1', 'on nail 1', 'between nail 1 and nail 2', 'on nail 2'],
    now: n => `One turn is ${W.name[n]} of a cake. How many turns shall the wheel make?`, ask: (n, k) => `One turn is ${W.name[n]} of a cake, and the wheel makes ${W.turn(k)}. Where will it stop?`,
    yes: 'It is as you said.', no: 'This time it is not as you said.', stop: (n, k, p) => `The wheel stops at ${k}/${n}, ${W.places[p]}.`, why: n => `${{ 2: 'Two', 3: 'Three', 4: 'Four' }[n]} turns make one cake.`, stars: k => `There are ${k + 1} stars on the paper, because the first one is at nought.`, start: 'The wheel is at nail 0',
  };
  const WHEELS = [3, 2, 4], X0 = 26, UNIT = 182, TOP = 96, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const at = (k, n) => X0 + UNIT * k / n, INK = '#2b2b2b', DARK = '#6b4a2b', RED = '#c03d0a';
  let n = WHEELS[0], k = 0, run = 0;
  const svg = el('svg', { viewBox: '0 0 420 236', role: 'img' }), say = el('p', { class: 'say', 'aria-live': 'polite' });
  const label = (x, y, words, size, fill = INK) => el('text', { x, y, 'font-size': size, 'font-weight': 700, 'text-anchor': 'middle', fill }, words);
  const star = (x, y, r, fill, line = fill) => el('polygon', { points: [...Array(10).keys()].map(i => `${(x + r * (i % 2 ? .45 : 1) * Math.sin(Math.PI * i / 5)).toFixed(1)},${(y - r * (i % 2 ? .45 : 1) * Math.cos(Math.PI * i / 5)).toFixed(1)}`).join(' '), fill, stroke: line, 'stroke-width': 1 });

  let wheel, hub, prints;
  const build = () => {                                       // the counter, the paper on it, and a wheel whose rim is exactly one turn long
    const r = UNIT / n / (2 * Math.PI), nails = [0, 1, 2].flatMap(i => [
      el('circle', { cx: at(i, 1), cy: TOP + 42, r: 6, fill: '#f2c230', stroke: DARK, 'stroke-width': 1.8 }),
      el('rect', { x: at(i, 1) - 14, y: TOP + 56, width: 28, height: 31, rx: 4, fill: '#fffdf4', stroke: DARK, 'stroke-width': 1.5 }), label(at(i, 1), TOP + 80, String(i), 24)]);
    hub = el('g'); hub.style.transformOrigin = '0 0';
    hub.append(el('circle', { r: r - 1, fill: '#c89a63', stroke: DARK, 'stroke-width': 2 }), star(0, r * .58, r * .4, RED, '#fffdf4'));
    wheel = el('g');
    const up = el('g', { transform: `translate(0 ${-r})` }); up.append(hub);
    wheel.append(el('path', { d: `M0 ${-r} L-19 -78`, stroke: DARK, 'stroke-width': 5, 'stroke-linecap': 'round' }), el('path', { d: 'M-14 -60 L-19 -78', stroke: RED, 'stroke-width': 10, 'stroke-linecap': 'round' }), up);
    prints = el('g');
    svg.replaceChildren(el('rect', { x: 0, y: 0, width: 420, height: 236, fill: '#f8ead0' }), el('rect', { x: 18, y: TOP + 50, width: 410, height: 92, fill: '#c89a63', stroke: DARK, 'stroke-width': 1.8 }),
      el('rect', { x: 10, y: TOP + 29, width: 418, height: 23, fill: '#e3bd86', stroke: DARK, 'stroke-width': 1.8 }), el('rect', { x: 10, y: TOP, width: 418, height: 30, fill: '#cfe2ea', stroke: DARK, 'stroke-width': 1.8 }), ...nails, prints, wheel);
    place(0);
  };
  const place = t => {                                        // t is in turns, and after each full turn the star is at the bottom again
    wheel.style.transform = `translate(${at(t, n)}px, ${TOP}px)`; hub.style.transform = `rotate(${360 * t}deg)`;
    while (prints.childElementCount <= Math.floor(t + 1e-6)) prints.append(star(at(prints.childElementCount, n), TOP + 15, 9, RED));
  };
  const button = (words, f) => el('button', { type: 'button', onclick: f }, words);
  const row = (words, ...buttons) => el('div', { class: 'row', role: 'group', ...(words ? { 'aria-label': words } : {}) }, ...(words ? [el('span', {}, words)] : []), ...buttons);
  const wheels = row(W.wheels, ...WHEELS.map(m => button(W.name[m], () => take(m))));
  const moves = row(W.turns, ...[1, 2, 3, 4, 5, 6, 7, 8].map(i => button(W.turn(i), () => ask(i))));
  const picks = row('', ...W.picks.map((words, i) => button(words, () => roll(i))));
  const show = (words, where, first) => {
    say.textContent = words; svg.setAttribute('aria-label', `${W.title}. ${where}`);
    moves.style.display = k ? 'none' : ''; picks.style.display = k ? '' : 'none';
    [...moves.querySelectorAll('button')].forEach((b, i) => { b.style.display = i < 2 * n ? '' : 'none'; });
    [...wheels.querySelectorAll('button')].forEach((b, i) => b.setAttribute('aria-pressed', WHEELS[i] === n));
    if (first) first.focus({ preventScroll: true });
  };
  const take = m => { cancelAnimationFrame(run); n = m; k = 0; build(); show(W.now(n), W.start); };
  const ask = i => { cancelAnimationFrame(run); k = i; build(); show(W.ask(n, k), W.start, picks.firstChild); };
  const roll = said => {
    const turns = k, part = turns % n ? 2 * Math.floor(turns / n) : 2 * turns / n - 1, began = performance.now(), time = calm ? 1 : 700 * turns;
    k = 0;
    const end = () => {
      const x = at(turns, n), nail = turns % n === 0, y = TOP + (nail ? 89 : 58);
      prints.append(el('rect', { x: x - 15, y, width: 30, height: 46, rx: 4, fill: '#f2c230', stroke: DARK, 'stroke-width': 1.5 }), label(x, y + 19, String(turns), 19), el('line', { x1: x - 9, x2: x + 9, y1: y + 23, y2: y + 23, stroke: INK, 'stroke-width': 2 }), label(x, y + 41, String(n), 19));
      show([said === part ? W.yes : W.no, W.stop(n, turns, part), W.why(n), W.stars(turns)].join(' '), W.stop(n, turns, part), moves.querySelectorAll('button')[turns - 1]);
    };
    const step = now => {
      const t = Math.min(1, (now - began) / time); place(turns * t);
      if (t < 1) run = requestAnimationFrame(step); else end();
    };
    picks.style.display = 'none'; run = requestAnimationFrame(step);
  };
  box.append(svg, say, moves, picks, wheels);
  take(WHEELS[0]);
});
