---
title: Six Exams, Few Mornings
form: 2
quote: "Quiet, please. People are thinking in here. Paint comes in when they have finished."
by: "Notice on the door of the great room"
---

There is no name on the door of the painter's house. There used to be one, but he paints the door every spring, and he paints whatever is in front of him. By now the name lies under forty coats of paint, and the whole town on the islands calls him the painter of the islands, or, when something is dripping, just "Painter!"

On this Friday he was standing at the door of the great room of the school with five buckets and nothing to do. He had the order to paint the room, but from Monday on it belonged to the exams. There were six of them, and the list on the door gave each one a morning of its own. As long as there is an exam in the room, no bucket may be opened next to it.

Alice, who likes to draw maps, and her friend Oliver stood there too. They were looking after Euclid, the cat of Professor Abel, while the professor went back for his glasses. The painter pointed at the list. The room is large enough for two exams at once, he said, or for three. So did it really have to be six mornings? How few would do?

![Figure 1. The painter with his buckets in front of the great room. The list on the door has six exams and six mornings.](figs/01-en.svg)

## Nobody can sit on two chairs

Oliver had the answer at once. Six exams, two each morning, so three mornings. He had divided six by two, and he was already looking round for the next question.

But the exams are written by pupils. A boy who writes physics and also chemistry cannot do both on Monday, because he would have to sit on two chairs. Two exams with a common pupil need two different mornings. Alice went to the school office and came back with a list of who writes what. All that matters in it is which exams have a pupil in common.

| Exam | Has a pupil in common with |
|---|---|
| Mathematics | all the other five |
| Physics | mathematics, chemistry, drawing |
| Chemistry | mathematics, physics, biology |
| Biology | mathematics, chemistry, history |
| History | mathematics, biology, drawing |
| Drawing | mathematics, history, physics |

The painter does not like tables. He took a board and made a dot for each exam, and where two exams have a common pupil he drew a line between the dots. This is a map of the kind that we met in Chapter 9, a **graph**: dots and lines, and nothing else counts. Where a dot sits and how long a line is does not matter. He could have put mathematics at the edge, and the picture would have been uglier, but it would have been the same graph.

![Figure 2. Six dots for the six exams. A line means that at least one pupil writes both. There are ten lines.](figs/02-en.svg)

## A paint for each morning

Then he did what he does with everything. He gave each morning a paint: Monday is red, Tuesday white, Wednesday blue, Thursday yellow, Friday pink. An exam on Monday gets a red dot. So a timetable is now a painting of the dots, and there is one rule for it. Two dots with a line between them must not have the same paint.

A painting that keeps this rule is called a **colouring** of the graph. Two red dots are two exams on the same morning, so between two red dots there is no line, and between two white ones there is none either. Dots without a line between them may have the same paint, but they need not.

He tried it first on small maps, at the edge of the board. For a square he took red, red, white, white, going round, and it was wrong, because the first two corners have a line between them. Red, white, red, white is right.

![Figure 3. Small maps with the fewest paints. R is red, W is white, B is blue. The square on the right breaks the rule twice, at the thick lines.](figs/03-en.svg)

| Map | Fewest paints | Why no fewer |
|---|---|---|
| Dots without any line | $1$ | one paint is needed for the first dot |
| Two dots with a line | $2$ | the two ends must differ |
| Three dots, all joined | $3$ | each dot has a line to the other two |
| A square | $2$ | it has a line, so one paint fails |
| $n$ dots, all joined | $n$ | no two of them can share a paint |

The smallest number of paints with which a graph $G$ can be coloured is called its **chromatic number**. One writes $\chi(G)$ and reads it "chi of G"; the letter is Greek, and it sounds like the beginning of "kite". For the square the number is $2$, and for four dots that are all joined to one another it is $4$. So the painter's question has a shorter form now. How much is $\chi$ of the exams?

## Four mornings are enough

Physics and biology have no line between them, so both became red. Chemistry and history have none either, and they became white. Drawing took blue. Mathematics was left, with a line to everybody, and it took yellow.

![Figure 4. The exams with four paints. No line has the same letter at both ends.](figs/04-en.svg)

| Morning | Paint | Exams |
|---|---|---|
| Monday | red | physics, biology |
| Tuesday | white | chemistry, history |
| Wednesday | blue | drawing |
| Thursday | yellow | mathematics |

The painter checked all ten lines with his thumb, and Friday was his. He already had a brush in his hand when Professor Abel came round the corner with his glasses on his nose.

"And three mornings?" asked the professor.

"I have tried," said the painter. "I can't do it."

"That tells me something about you," said the professor in a friendly voice, "and I should like to know something about the exams."

## Why not three?

He was right to ask. A plan with four mornings shows that four are enough. It does not show that three are too few, and neither does a painter who gives up. For that one needs a reason that holds for every plan, also for the plans that nobody has tried.

Alice looked for it at the dot with the most lines. Mathematics has a line to each other exam, so whatever plan somebody makes, mathematics is alone on its morning. That leaves two mornings for the other five exams. Five exams on two mornings means that on one of the two there are three or more.

Now these five stand in a ring: physics, chemistry, biology, history, drawing, and back to physics, each with a line to the next. Can one choose three of them so that no two are neighbours? Go round the ring from one chosen dot to the next. In between there must be at least one dot that is not chosen. This happens three times on the way round, so one needs three chosen dots and three others, and that makes six. The ring has only five.

![Figure 5. Two dots of the ring can stay clear of each other. With a third one, two neighbours are always chosen.](figs/05-en.svg)

So among any three of the five there are two with a common pupil, and three mornings are not enough, for the painter or for anybody else. Now two things are known, that four mornings work and that three cannot. Only the two together give the number:

$$\chi(\text{exams})=4$$

::: {.verse}
**Monday Is Red**

| Monday is red, and two can write.
| Tuesday has two more, in white.
| Wednesday is blue, for drawing alone.
| Thursday is yellow, for maths on its own.
|
| "Take one day less!" the people say.
| Then two joined dots must share a day,
| And somebody sits there in despair
| With half of himself on either chair.
:::

## What Oliver had divided

And the three of Oliver? Alice did not want to throw it away. Mathematics is alone on its morning, and of the five exams in the ring no three can be written together, as we have just seen. So on each morning there are at most two exams. Two are possible, for example physics and biology. With three mornings one can place at most $3\cdot2=6$ exams, and with two mornings at most $4$. So the six exams need at least $6:2=3$ mornings. Oliver's division was correct. It answers another question, namely which number one can certainly not get below.

There is a second quick test of this kind. Look for dots that are all joined to one another. Mathematics, physics and chemistry are three such dots, so they need three paints between them. A group of four does not exist here. It would contain three exams of the ring that are all joined. But in the ring each exam is joined only to its two neighbours, and these two have no line between them.

![Figure 6. Two quick tests. On the left three dots that are all joined. On the right two dots without a line, and no larger group is without one.](figs/06-en.svg)

Each test says "at least three", and the truth is four. Such tests are often a help, because they take a minute. If a plan with three mornings had turned up, the test would have shown that it was the best one. Here it left a gap, and Alice had to close it by thinking about the ring.

The painter's board can be used for more than schools. Two radio stations that can be heard in the same place must not send on the same frequency. Draw a dot for each station and a line for each such pair, and the paints are the frequencies.

## The road so far

![Figure 7. The way from the list on the door to the number four.](figs/07-en.svg)

On the next Friday the great room had its first coat. In the afternoon the painter got a letter from the town hall, and he read it twice. All the houses of the town were to be painted, each island in one paint, and two islands with a bridge between them in two different ones. In the fog people had crossed a bridge and not noticed it, and had sat down to supper at the wrong table.

The painter looked at his five buckets. Nobody had given him a map of the whole town, and he did not want to wait for one. What happens if a man just begins, at any island, and always takes the first bucket that is allowed?

## The mathematical secret

> **Colouring:** let $G$ be a graph with a finite set $V$ of dots. A colouring with $k$ colours gives each dot $v$ one of the colours $1,\dots,k$, written $c(v)$, so that $c(u)\ne c(v)$ whenever there is a line between $u$ and $v$. It need not use all $k$ colours.
>
> **Chromatic number:** $\chi(G)$ is the smallest $k$ for which there is a colouring with $k$ colours. To prove $\chi(G)=k$ one needs a colouring with $k$ colours and a reason why $k-1$ colours are not enough.
>
> **Small cases:** a graph with at least one dot and no line has $\chi=1$. A graph with a line has $\chi\ge2$. If all $n$ dots are joined to one another, the graph is called $K_n$, and $\chi(K_n)=n$.
>
> **Two lower limits:** let $\omega(G)$ be the size of a largest group of dots that are all joined to one another, and $\alpha(G)$ the size of a largest group without a line. If $G$ has $n\ge1$ dots, then
>
> $$\chi(G)\ge\omega(G),\qquad \chi(G)\ge\frac{n}{\alpha(G)}$$

The signs $\omega$ and $\alpha$ are the Greek letters omega and alpha. The first limit holds because the dots of a joined group all have different colours. For the second, each colour has at most $\alpha$ dots, so $k$ colours have at most $k\alpha$ dots, and $n\le k\alpha$. For the exams $\omega=3$, $n=6$, $\alpha=2$, and both limits are $3$. The gap can be much larger. There are graphs without three joined dots that need as many colours as you like. This we take on trust here. If one takes some dots and lines away from a graph, $\chi$ never becomes larger, since the old colouring still keeps the rule.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A line | One pupil and two chairs | Say which two must be kept apart |
| Colouring | A paint for each morning | Turn a plan into a picture |
| $\chi(G)$ | The fewest buckets | Ask for the best plan |
| $\omega(G)$ | Three exams, all joined to one another | A quick lower limit |
| $n/\alpha(G)$ | Oliver's division | Another lower limit |
| "Four, and not three" | A plan, and a reason | Prove that a plan is the best one |

## Think about it

1. A seventh exam, geography, has a pupil in common with mathematics and with drawing, and with no other. Does it need a fifth morning?
2. The only pupil who writes both mathematics and physics gives up physics, so one line disappears. How many mornings are needed now?
3. Six exams stand in a ring, and mathematics has a line to all six. How many mornings do these seven exams need?

::: {.answers}
**Answers.** 1. No. It can be written on Monday with physics and biology, because it has no line to either of them. Fewer than four are still impossible, because the old six exams are all still there. 2. Three. Mathematics and physics on Monday, chemistry and history on Tuesday, biology and drawing on Wednesday. Two are too few, because mathematics, chemistry and biology are all joined. 3. Three. Round a ring of six, white and blue can take turns, and mathematics is red. Mathematics and two neighbours in the ring are all joined, so two mornings are too few. The ring of six is easier than the ring of five.
:::

## History notes

**A bound with a timetable in its title.** In January 1967 *The Computer Journal* printed two pages by D. J. A. Welsh and M. B. Powell. The title is "An upper bound for the chromatic number of a graph and its application to timetabling problems". So the exams on the painter's board are an old use of colours. What the painter tries in the next tale, dot by dot and in a good order, is their subject.

*Source: D. J. A. Welsh and M. B. Powell, "An upper bound for the chromatic number of a graph and its application to timetabling problems", The Computer Journal 10, 1967, pages 85-86 (record at Crossref).*

**When the quick test tells the truth.** For some graphs the largest group of dots that are all joined gives the chromatic number exactly, and this stays true if one takes some dots away, whichever they are. Claude Berge called them perfect, and in 1961 he guessed which graphs these are: an odd ring of five or more dots must always have a line that cuts across it. The same must hold in the graph of the missing lines, where two dots are joined exactly when they are not joined in the first graph. For about forty years nobody could prove it. Maria Chudnovsky grew up in Haifa and wrote her doctoral thesis in Princeton, and there she worked on it with Neil Robertson, Paul Seymour and Robin Thomas. They announced the proof in May 2002, one month before Berge died. In print it has 179 pages.

*Source: J. J. O'Connor and E. F. Robertson, "Maria Chudnovsky", MacTutor.*
