# How to write a tale

One section of the Math 3.0 handbook becomes one tale. This page says what a tale has in it, how it sounds and which files it needs. The page [chapter.md](chapter.md) says how to write a whole chapter. The page [quality.md](quality.md) says when a tale is done.

Read the model first: [A1 14.1, The Notebook of a Thousand Flowers](../content/A1-linear-algebra/14-data-pca/01-data-matrix/en.md), and its [Vietnamese text](../content/A1-linear-algebra/14-data-pca/01-data-matrix/vi.md).

The tales are being written again. A new tale has the line `form: 2` in its front matter, and this page is about these tales only. The older tales have another order of parts. They stay in the books until a new tale takes their place.

## The first rule

**The story is the explanation.** A reader who has read only the story can say what the idea is, why it is true and what it is for. If a sentence helps nobody to see or to understand, cut it.

- A tale teaches all the ideas of its section, not one trick from it.
- A tale stands alone. If it needs an earlier idea, it says that idea again in one sentence.
- A tale has Alice, Oliver, Professor Abel and at most one guest. The cat Euclid can be there.
- The concept gets its name and its notation in the first third of the story.

## The reader

The reader is afraid of formal mathematics, or left it at school and was glad to go. The level of the volume says what the reader already knows.

| Level | The reader | Words of story |
| --- | --- | --- |
| Elementary, S1 to S8 | A child of 5 to 11, and an adult who reads aloud. These tales have a form of their own: [young.md](young.md) | 250 to 800 |
| Middle, S9 to S14 | A pupil of 11 to 14 | 600 to 1,000 |
| High, S15 to S24 | A pupil of 15 to 18 | 900 to 1,400 |
| Undergraduate and later | An adult who finished school | 1,200 to 1,800 |

The story is the part before "The mathematical secret". A hard theorem can take 2,200 words. A longer tale needs a cut and not an excuse.

## The order of a tale

| Part | What it does |
| --- | --- |
| A scene | Three to eight sentences with a problem that everybody can picture. It ends with the question of the tale |
| The thing itself | The object or the data, with a picture and a table |
| A wrong expectation | What most people would say, usually told by the narrator about Oliver in one or two sentences |
| The idea and its name | What happens in fact, with a picture. Then the word and the notation |
| The idea grows | The other ideas of the section, one after the other: a second example, the case that fails, and the reason why each condition is there |
| A true use | Where people need this |
| The road so far | A picture with the steps of the tale, the second poem, and the door to the next tale |
| The mathematical secret | The exact definitions and theorems, short. The reader already knows what they say |
| Alice's notebook | A table: the idea, the picture to remember, what it is for |
| Think about it | Three questions about the idea, with answers |
| History notes | One or two true notes with a source. They are always last. See [history.md](history.md) |

The last five headings are fixed. In English they are "The road so far", "The mathematical secret", "Alice's notebook", "Think about it" and "History notes". In Vietnamese they are "Con đường đã đi", "Bí mật toán học", "Sổ tay của Alice", "Thử nghĩ xem" and "Ghi chú lịch sử". The headings of the story are free. A heading says what comes, in the voice of the tale.

A question in "Think about it" asks why, or changes one thing in the story and asks what happens. "Would he reach the oak if he rowed twice as fast?" is a good question. "Calculate these six sums" is not.

For a theorem, the tale gives the true reason and not only a check with numbers. If the full proof is too long, the tale says which step it leaves out.

## The quotation under the title

Each tale and each workshop starts with one or two short sentences of somebody in it, printed under the title. They are in the front matter of both files:

```yaml
title: The Notebook of a Thousand Flowers
form: 2
quote: "The average flower was charming, and it was a great pity that she did not exist."
by: "Alice, on the first page of the notebook"
```

- It is funny or strange, and it touches the idea of the tale without giving away the end. The joke is on the idea, and never on somebody who does not understand it.
- The speaker is a person, an animal or a thing of the tales. Do not put words into the mouth of a real person. If you want a true quotation, it needs a source that you have opened, and then it belongs in the history notes.
- It is not a sentence of the text. The line `by` says who speaks, and it can carry a second small joke: "Oliver, wet to the knees".
- The quotation has at most 170 letters and `by` has at most 70. Do not write quotation marks, because the books add them.
- The Vietnamese one is written new when a joke does not work in translation.

## Show and describe

- **Little speech.** A tale has at most six short pieces of speech. Keep them for the question that starts the story and for a sentence that the reader must remember. The narrator tells the rest.
- **Six to ten pictures.** Each picture shows one idea with the real numbers of the story, and the text says what to look at.
- **Two to four tables** before the mathematical secret: the data of the story, a calculation step by step, or other places where the idea works.
- **One example with small numbers** comes before the general sentence.

Good kinds of picture: the object with its measurements, things drawn to scale, a matrix in colour, before and after, bars, a balance, and the map of the steps at the end.

## The voice

The narrator is friendly, a little absurd and serious about small things. We learn this manner from *Alice's Adventures in Wonderland*. We do not copy its scenes, its people or its verses.

- An odd image must carry the idea. In A1 14.1 a newspaper slides into the shade with all its numbers, and this shows why centring keeps the distances.
- A sentence that states a fact or a definition stays plain. The image stands before it or after it, never inside it.
- Say who does what. Put one new thing into one sentence.
- "It" and "this" point to something in the same sentence or in the one before.
- Do not hint. Do not end a paragraph with a clever last line. Do not tell the reader what to feel.
- A child does not speak in sayings, and nobody says that a child is clever.
- An undergraduate tale has one or two poems. See [verses.md](verses.md).

## The two languages

The Vietnamese tale is written from the scene and the ideas, and not from the English sentences. The facts, the numbers, the pictures, the tables and the formulas are the same. The sentences, the jokes and the poems can be different. The names Oliver, Alice, Abel and Euclid stay the same.

- Use the words that a Vietnamese teacher uses in front of a class. Read each sentence aloud. If nobody would say it, write it again.
- The mathematical words are those of the Vietnamese handbook where it has them.
- Vietnamese writes 26,6 where English writes 26.6. In a formula, write `26{,}6`.
- The labels in the pictures are in the language of the text.

## The files

```
content/A1-linear-algebra/
  volume.yaml                    title, level, colour, one paragraph about the volume
  plan.md                        the place, the guest and the question of each chapter
  14-data-pca/
    chapter.yaml                 title of the chapter
    plan.md                      the knowledge list of the chapter
    01-data-matrix/
      en.md  vi.md               the tale in English and in Vietnamese
      sums.py                    checks each number of the tale
      figs.py                    draws the pictures
      figs/01-en.svg 01-vi.svg   one picture in each language
    07-workshop/                 the page at the end of the chapter
      en.md  vi.md  figs.py  sums.py  play.js
```

When all chapters of a volume have new tales, add the line `front: finished` to its `volume.yaml`. The volume then opens with the page in `content/front/finished/`, which does not speak of older tales.

The names of the folders are the names in the handbook. The file `handbook/sections.tsv` has the full list. The number of the workshop is the number of the last section plus one.

## The text

A tale is Markdown for pandoc. One paragraph is one line. The title has no number. A picture has a caption that says what to look at.

```
---
title: The Notebook of a Thousand Flowers
form: 2
quote: "What somebody in the tale says, funny or strange."
by: "Who says it"
---

The story starts here.

![Figure 1. What to look at.](figs/01-en.svg)

::: {.verse}
**The title of the poem**

| A line of the poem
| and the next line

| The second stanza
:::

## The road so far

## The mathematical secret

> **Definition.** ...

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |

## Think about it

1. ...
2. ...

::: {.answers}
**Answers.** 1. ... 2. ...
:::

## History notes

**The first words of the note.** The text of the note.

*Source: where a reader can check it.*
```

The build finds the fixed headings and gives each part its own look in the PDF, the EPUB and the web edition. Write only the text. Do not add colours, boxes or bold text to change the look.

- The answers can stand in one paragraph, as in the example, or in a numbered list. In one paragraph, each number comes after the end of a sentence. Then the build makes a list of it.
- A line that starts with `*Source:` or `*Nguồn:` ends a note. It becomes small text under the note.
- The first column of the notebook table is the name of the idea. The build makes it bold.
- A poem can have a title. It is a line of bold text before the first stanza.

## The pictures

The kit `figs/sheet.py` draws diagrams with labels, and `figs/kit.py` has the people, the cat and the boats. The programs of A1 14.1 show how to use them.

- A program draws each picture from the numbers in `sums.py`. The function `both` draws it one time for each language.
- The label stands beside the thing, so that the reader does not need to search the text. No line crosses a label.
- Colour is never the only difference. A thing in another colour also has a label or another shape.
- Each picture has a title that says in words what it shows. A reader who cannot see it needs these words.
- Run `uv run tools/tales.py look A1/08-01` and open the file that it names. It has all the pictures of the tale side by side. Compare each one with the text. If the text says seven apples, count seven.
