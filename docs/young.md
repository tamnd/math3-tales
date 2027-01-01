# How to write a tale for a child

The tales of S1 to S8 are for a child of 5 to 11 and an adult who sits beside. In S1 and S2 the adult reads aloud and the child looks at the pictures. From S3 on many children read by themselves. The other rules are in [writing.md](writing.md) and [chapter.md](chapter.md). This page says what is different.

## The first rule

**The child finds the idea before anybody says it.** The pictures show something that is odd. The child sees it, says it aloud, and then the story says the same thing in one short sentence.

- One tale has one idea, the idea of its section, with its reason. The reason is a thing that one can do with the hands: push the bowls together, turn the tray, tie ten sticks.
- The idea stands in one sentence that the child can say. It comes two or three times in the story, as the line of a song does.
- Oliver makes the mistake that children make at this age. Nobody laughs at him. Alice does not correct him, but moves a bean or asks something. Sometimes Oliver is right, and Alice has made the mistake.
- A tale is complete in itself. A child can hear it on any evening.

## The size

| Volumes | The child | Words of story in English | Numbers and signs |
| --- | --- | --- | --- |
| S1, S2 | 5 to 7, listens | 250 to 450 | Words and digits. The signs `=`, `+`, `−`, `<` and `>` only after the tale has shown what they mean |
| S3, S4 | 7 to 9, listens or reads | 350 to 600 | One calculation on a line, and a small table if the idea needs it |
| S5 to S8 | 9 to 11, reads | 500 to 800 | Fractions, decimals, a letter for a number in S8. One or two small tables |

The program takes 900 words as the upper limit for all of them. The words of the poem and of the captions do not count as story. The sentences are short: one sentence has one thing in it. For S1 and S2 most sentences have less than twelve words.

## The order of a tale

| Part | What it does |
| --- | --- |
| The story | Starts at once with a thing that one can see and a small trouble. There are no headings in the story of S1 and S2. Later there can be one or two |
| The stop | One or two times the story stops and asks the child: "How many boats do you see?" The answer is in the picture and not in the next line |
| The poem | One short poem, four to eight lines, that a child can learn by heart. No line has more than 44 characters, so that it fits on one line in the large print. It carries the idea. Its title is bold, as in each other tale |
| Now you | The child does the thing, with objects from the kitchen: beans, buttons, spoons, a strip of paper. The part says what to take, what to do and what to look for |
| The mathematical secret | One or two sentences in a quotation block that a child can understand, and under it one sentence with the school word or the sign |
| Think about it | Three questions to ask aloud. One is easy, one asks "how do you know?", and one is strange. The answers stand in the block `answers` |
| For the grown-up | Three short paragraphs: **The idea** and why it matters later. **If it goes wrong**, the usual mistake and a question that helps. **Tomorrow**, a thing to do on the way to school |
| History notes | One true short story of people or things, with a source. The adult can read it aloud, so its sentences are short too |

The five last headings are fixed. In English they are "Now you", "The mathematical secret", "Think about it", "For the grown-up" and "History notes". In Vietnamese they are "Đến lượt em", "Bí mật toán học", "Thử nghĩ xem", "Dành cho người lớn" and "Ghi chú lịch sử".

The quotation under the title is the same as in all tales. An animal or a thing can say it.

## The pictures

- Four to nine pictures, large and calm. A child reads the picture first.
- A count in a picture is exact. The program `figs.py` draws the things from a number, and it stops with `assert` if the number is not the number of the text.
- Things that the child counts do not touch each other, unless the tale is about things that hide.
- One picture has one question. The caption asks it or says where to look. The book prints it as large as the story, so that the child sees that it belongs to it.
- No letters smaller than 18 in the drawing. Few words in the picture, and none in most pictures of S1.

## The voice

- The narrator speaks to the child and is serious about small things. In Vietnamese the narrator says "em" to the child, and in the story Alice and Oliver say "tớ" and "cậu".
- What happens is funny because it is odd. Nobody is stupid, nobody is punished, and nobody is clever.
- Say the real word: "seven", "triangle", "remainder". Do not use baby words.
- Do not praise the child in the text and do not promise that something is easy.
- At most eight pieces of speech.
- Each thing is safe to copy. No fire, no knife, no small objects in the mouth, no water without an adult.

## The world

Everything happens in Red Roof Village and its fields: the landing, the bakery, the school, the clock tower, the market, the mill and the old oak. Oliver and Alice are small. Euclid the cat does what cats do, at the moment at which it makes trouble. Professor Abel is an old man who fishes and seldom catches anything. He asks, and he does not explain.

## The workshop

Each chapter ends with a workshop. It has the same headings as in the other volumes.

- **The laboratory:** one play on the screen that also works with things on a table, one game for two, and one thing to make.
- **Puzzles:** five to eight, many of them as pictures, from easy to hard, with answers.
- **The notebook of the chapter:** a small table with a picture word for each tale, and one poem.
- **The next door:** two to four lines.

## Checks

`check` knows this form for the volumes with the level `elementary`. A `sums.py` is needed from S3 on. In S1 and S2 the counts are checked in `figs.py`.
