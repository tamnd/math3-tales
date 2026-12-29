# The plays

A play is a small machine in the web edition that the reader moves with a finger. It lets a reader try an idea by hand. Each [workshop](chapter.md) has at least one. A tale can have one too, if moving the thing explains more than a picture does. The old tales have a play in each tale. Many of them can move to a workshop.

## A good play

- **It has a goal in one sentence.** "Find an arrow that the machine cannot turn." A slider without a question is decoration.
- **The reader can be wrong.** They guess first and move the slider after that.
- **It has one surprise.**
- **It says its state in words and numbers**, so that a person who cannot see the picture can play too.
- **It works with a finger, a mouse and the keyboard.** Each thing that you can drag also has a slider or a button.
- **It starts in a state that means something.**
- **It uses a thing from the tales of the chapter.** The reader already knows the boat or the garden.
- **It needs no network, stores nothing and counts no readers.**

Write the paper version first: a bean on each boat, a pile of cards, a game for two with a pencil. The PDF and the EPUB show a still picture and this paper version. If there is no paper version, the play is often only a toy.

## The families

Most plays belong to a family. Look at an earlier play of the same family before you write a new one.

| Family | What the hand does | First tales |
| --- | --- | --- |
| The machine of the plane | Changes four numbers or an arrow, and the sheet moves | A1 3.1, 7.8, 8.1 |
| Two arrows make a third | Stretches, moves and adds arrows until they reach a goal | A1 1.1, 1.2, 4.4, 5.1 |
| The shadow | Turns a line and watches the shadow | A1 10.4, 14.3 |
| Step by step | Presses "one more step" and guesses the end | A1 8.7, 8.8, 9.1 |
| The mixer | Mixes light, sound or weights | A1 1.3, 4.2 |
| The scales | Changes the parts until both sides agree | A1 2.1, 2.4 |
| The builder of roads | Adds or removes a road, a bridge or a vote | A1 3.8, 9.2 |
| The line through the errors | Moves a line and watches the sum of the errors | A1 11.3 |
| The shape from its numbers | Turns the numbers and gets a bowl, a saddle or an egg | A1 12.3, 12.4 |
| The bill | Makes the problem larger and sees the cost | A1 2.7, 3.7 |
| The covering | Lays rugs, or makes a neighbourhood smaller | G1 1.6, 5.1 |
| The glued map | Leaves on one side and comes back on another | G1 3.2, 3.4 |
| Cut for ever | Takes out the middle again and again | G1 4.8 |
| Swap and sort | Changes places, or answers yes or no | A1 7.4, G1 5.6 |
| The bargain | The page names a closeness, and the hand must answer it | N1, N3, G1 2.1 |
| The address book | Opens finitely many boxes and sees what is still free | G1 9.2 |
| The hedges | Makes a clearing smaller, for ever | G1 11.4 |
| The swarm | Changes a hundred curves with one slider | G1 12.2 |

## The file

A play is the file `play.js` in the folder of the tale. In the text it is a block with a name, a still picture and a caption with the paper version. Without JavaScript, the still picture stays on the page.

```
Tales.start('rubber-sheet', (box, lang) => {
  const { el, num, arrow } = Tales, vi = lang === 'vi';
  // make the picture, the line that says the state, and the controls
  box.append(svg, say, controls);
});
```

`web/tales.js` has the shared parts: `el` makes an HTML or SVG element, `num` writes a number in the manner of the language, and `arrow` draws an arrow. The line that says the state is `el('p', { class: 'say', 'aria-live': 'polite' })`, and a row of controls is `el('div', { class: 'row' }, ...)`. Each control has a name.

The name of the play, here `rubber-sheet`, is its id in the book. It has two words, because one word is often also the id that pandoc makes from a heading of the tale: the heading "Rows" gets the id `rows`. Two equal ids on one page stop the EPUB. `tales.py check` reports a play with the id of a heading, in English and in Vietnamese.

`scripts/ci.sh --build` opens each page in Chrome and checks that the play starts without an error and that the page is not wider than a phone. It does not move the controls. Do that yourself: move each control from its first value to its last.
