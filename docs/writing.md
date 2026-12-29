# How to write a tale

One section of the Math 3.0 handbook becomes one tale. This page says how to find the idea of a tale, how to write it, and which files it has. The page [quality.md](quality.md) says when a tale is done.

Read one finished tale first: [A1 8.1, The Arrow That Would Not Turn](../content/A1-linear-algebra/08-eigenvalues/01-eigenvectors/en.md). It has all the parts that this page names.

## The reader

The reader is afraid of formal mathematics, or left it at school and was glad to go. The level of the volume says who the reader is and what the reader already knows.

| Level | The reader | Words in the English file, without the cards |
| --- | --- | --- |
| Elementary, S1 to S8 | A child of 5 to 10, and an adult who reads aloud | 250 to 500 |
| Middle, S9 to S14 | A pupil of 11 to 14 | 500 to 900 |
| High, S15 to S24 | A pupil of 15 to 18 | 800 to 1,300 |
| Undergraduate | An adult who finished school | 1,500 to 3,000 |
| Graduate | A reader of the undergraduate volumes | 1,500 to 3,000 |
| Research | A reader who wants to see the edge of the map | 1,500 to 3,000 |

The numbers are a guide. No program checks them. The tales of the pilot chapters have 2,300 to 4,500 words in the whole file. Read them for the parts and not for the length. If a tale is longer than 3,000 words, look for the scene that you can cut.

## The idea

A tale has one idea. To find it, read the section of the handbook and finish this sentence without a technical word:

> People expect that ..., but in fact ..., because ...

For A1 8.1: people expect that every arrow turns when you pull the whole sheet, but in fact some arrows keep their road, because the machine only stretches them.

Good places to look are the first theorem that surprised you, a condition that looks unnecessary, and the counterexample. If two ideas compete, take the one with the better wrong guess.

## The idea card

Fill in this card before you write the story. Put it in the pull request or in the plan of the chapter.

| Line | Question | A1 8.1 |
| --- | --- | --- |
| True | What is the exact statement, with its label in the handbook? | `def:eigenvector`: a vector that is not zero, with $A\mathbf v=\lambda\mathbf v$ |
| Idea | What is it in everyday words? | Some arrows keep their road |
| Law | What is the rule of this place? | The crank pulls the whole sheet in the same way each time |
| Wish | Who wants what, and why today? | Oliver wants to win a bet |
| Guess | What does the reader try too? | If you pull the whole sheet, everything on it turns |
| Price | What does the wrong guess cost? | A week of washing-up |
| Turn | What does somebody notice? | The direction goes towards 45 degrees and never arrives, so start there |
| Reason | Why does it always work? | The pull has the same direction as the arrow |
| Bend | Where is the story not the mathematics? | Real rubber gets narrower when it is pulled |
| Baton | What does this tale hand to the next one? | How do you find the arrows without a cat? |
| Verse | Which words must be remembered exactly? | Two roads, and four arrows on them |
| Cards | Which true history belongs to this idea? | The word "eigen", and the real Abel |

## Four tests of the idea card

1. **The swap test.** Replace the theorem by its opposite. If the plot still works, the mathematics is only decoration, and you need another plot.
2. **The retelling test.** Tell the plot to somebody in four sentences. If you can leave out the mathematical point and nobody notices, the point is not in the plot.
3. **The condition test.** Remove one condition of the theorem. Somebody in the tale should fail for exactly this reason.
4. **The numbers test.** Compute each number of the tale with a program before you write the story.

## The draft of the author

The author of the handbook wrote drafts for A1 and G1. For these volumes, the draft is the lowest level of quality that we accept. Keep its title, its place and its people. Then add what the draft does not have: a clock, a wrong guess with a price, a reason that a reader can see, a verse, cards, and a link to the other tales. If the mathematics of the draft has an error, correct it and say so in the pull request.

## The story

- Start with a fact or a small trouble. Do not start with a definition or with the weather.
- Use objects that a reader can hold: a crank, a boat, a key.
- Let a child find the idea with hands and eyes. The professor gives the name of the idea after the child has it.
- Let people want different things. Delete a line of speech that only says "What does that mean?".
- Humour comes from people who are serious about odd things.
- Say a hard thing once, in a short sentence. Do not explain it a second time.
- Do not tell the reader what to feel about a thing. Show the thing and go on.
- Do not say that a child is clever. Say what the child did.
- Do not end with a moral. End with a thing, a question or a change in the world.
- The reader works too. Stop once and ask before the tale tells the answer.

Each formula comes after the story has shown what it means. In an elementary tale there are only numbers. In a middle or high tale one formula is often enough.

## The parts of a tale

The order can change if the story needs it, but a reader must find all the parts.

| Part | Elementary | All other levels |
| --- | --- | --- |
| Door riddle, a block `riddle` | No | In the first tale of a chapter |
| The story so far, a block `sofar` | No | Yes, 2 to 4 sentences |
| The story, with pictures | Yes | Yes |
| The play, a block `play` | Yes | Yes |
| The mathematical secret | No | Yes. Each sentence is true as it stands |
| Something to try at home | Yes | If there is a good one |
| Puzzles and answers | One question | Yes. The answers are in a block `answers` |
| Where the story is not quite true | No | Yes |
| On the landing | No | Yes. The last scene hands over the baton |
| Verse, a block `verse` | Yes | Yes, inside the story |
| Cards, blocks `card` | One, for the adult | One to three |
| Links, a block `links` | Yes | Yes |

## The files

```
content/
  series.yaml                      the volumes that have tales, in the order of the books
  A1-linear-algebra/
    volume.yaml                    title, level, colour, one paragraph about the volume
    08-eigenvalues/
      chapter.yaml                 title of the adventure
      plan.md                      the adventure card of the chapter
      01-eigenvectors/
        en.md  vi.md               the tale in English and in Vietnamese
        figs.py                    draws the pictures in figs/
        figs/*.svg                 the pictures
        sums.py                    checks each number of the tale
        play.js                    the play
```

The names of the folders are the names in the handbook. The file `handbook/sections.tsv` has the full list.

## The text

A tale is Markdown for pandoc. The front matter has only the title. One paragraph is one line. A picture has a caption that says what to look at.

```
---
title: The Arrow That Would Not Turn
---

::: riddle
| When all the land is pushed and pulled
| I keep the road I know.

*Chapter 8. The Week after the Storm*
:::

::: sofar
**The story so far.** ...
:::

The story starts here.

![Figure 1. What to look at.](figs/1-frame.svg)

::: {.play #rubber-sheet}
![](figs/play-still.svg)

**Professor Abel's laboratory.** Drag the dark arrow. On paper, use Figure 3 and a protractor.
:::

## The mathematical secret

## Puzzles

::: answers
**1.** ...
:::

## Where the story is not quite true

## On the landing

::: verse
| A line of the verse
| and the next line
:::

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Where the word comes from · Why "eigen"?**

The text of the card.

*Source: where a reader can check it.*
:::

::: links
**Next tale:** 8.2, *The Equation That Finds the Special Arrows*.

**Look back:** 3.1, *The Box with Four Numbers*.

**In the Math3 Handbook:** A1, section 8.1, definition `def:eigenvector`.
:::
```

The headings "The mathematical secret", "Puzzles", "Where the story is not quite true" and "On the landing" are fixed, and so is the rule above the cards. In Vietnamese they are "Bí mật toán học", "Câu đố", "Chỗ câu chuyện nói chưa thật", "Trên bến tàu" and "*Điều gì viết trên thẻ đều có thật. Còn lại là truyện.*".

## The pictures

- An undergraduate tale has at least three pictures: the people in a place, the thing that the hero sees, and the picture that shows the reason. An elementary tale has a picture for each scene.
- A program draws each picture from the numbers of the tale. The people, the cat and the boats are in `figs/kit.py`, so Alice has the same dress in each tale.
- Each picture has a title that says in words what it shows. A reader who cannot see it needs these words.
- Colour is never the only difference. The blue arrow is also the long one.
- No line crosses a label. Text in a picture is short: numbers and single letters are best, because one picture serves all languages.
- Open each picture and compare it with the text. If the text says seven paw prints, count seven.

## The two languages

The Vietnamese tale is told again. It is not a translation of the sentences. The idea, the numbers, the pictures, the order of the parts and the truth of the cards stay the same. The jokes, the proverbs and the verse can be different. The names Oliver, Alice, Abel and Euclid stay the same in each language.

The mathematical words are those of the Vietnamese handbook where it has them. Vietnamese writes 26,6 where English writes 26.6.

## The order of work

1. Read the section of the handbook, with its definitions, its main theorem and its history notes.
2. Read the plan of the chapter and the tale before yours.
3. Fill in the idea card. Do the four tests.
4. Write `sums.py`.
5. Write the English tale without stopping. Read it aloud. Cut what explains the turn a second time.
6. Draw the pictures and open them.
7. Write the play, and play it with the mouse and with the keyboard.
8. Open the source of each card.
9. Tell the tale again in Vietnamese.
10. Run `scripts/ci.sh --build`, and read the page from start to end.
