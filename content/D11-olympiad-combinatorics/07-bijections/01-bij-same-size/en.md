---
title: Saw or Do Not Saw
form: 2
quote: "The plank is perfectly safe with him. It is the floor that I am worried about."
by: "The mirror cleaner, when Oliver asked for a saw"
---

In the seventh hall of the arcade on the pier, everything happened at least twice. A man who came in alone with a paper bag of fried fish saw three other men with fried fish coming towards him, and he wished all of them a good evening. This was the Hall of Mirrors. Its floor was always wet, partly because the sea lay just below the boards, and partly because the woman who cleaned the mirrors did not believe in half a bucket.

She had trouble with the small children. They could not see themselves in the glass, and they said so, loudly. So a plank six metres long was to lie along the wall for them to stand on. But each night she had to mop below it, and no single woman lifts six metres of wet wood. Sawn into shorter pieces, which lie one after the other, it can be carried away piece by piece. Before she touched the saw, she wished to know in how many ways she could cut it. In the arcade one writes such a wish on a card and pins it up, and anybody may try, for nothing:

**In how many ways can a plank of six metres be cut into pieces of whole metres, if the order of the pieces counts?**

![Figure 1. Three of the ways. The second and the third have the same pieces in another order, so they are two ways.](figs/01-en.svg)

| A question about the card | The rule |
|---|---|
| How long may a piece be? | 1, 2, 3, 4, 5 or 6 metres, and never half a metre |
| Are $1+2+3$ and $3+2+1$ two ways? | Yes. The children walk along the wall from left to right, and they meet other pieces first |
| Does the uncut plank count? | Yes. It is the way with one piece |
| May two pieces be equally long? | Yes, for example $2+2+2$ |

Now would be a good time to close the book for ten minutes. Take a strip of paper with six squares, or write down sums with the result 6. To find some ways is pleasant work. The hard part comes later, when no new way wants to appear and you must decide whether that is the end.

## A list that did not know its end

Oliver began at once, with a pencil behind each ear. First came the uncut plank. Then came two pieces, and there he was very orderly: $1+5$, $2+4$, $3+3$, $4+2$, $5+1$. After that the ways came to him in no order at all, as they pleased, and he wrote down each one that came. At 21 lines nothing new would come, and he laid down the pencil.

The mirror cleaner read the list from her ladder, as slowly as she looked for finger marks on glass. The line $1+2+3$ stood there twice. That left 20. Alice then looked only at the lines with three pieces, and she missed $1+3+2$ and $2+3+1$. And when she wanted to go on to four pieces, there was nothing to go on to. Oliver had not written a single one.

![Figure 2. Oliver's list, sorted by the number of pieces. One way stands there twice, and the line for four pieces is empty.](figs/02-en.svg)

There is nothing silly in such a list. It fails at a point where every list of this kind fails: each line says that it is there itself, and no line says that another one is missing. Oliver wrote "21 lines, 20 ways, nothing with four pieces" under it and pinned it to the wall beside many others.

Alice took shorter planks, because with those one can really come to an end.

| Length of the plank | All the ways | Number |
|---:|---|---:|
| 1 | $1$ | 1 |
| 2 | $2$; $1+1$ | 2 |
| 3 | $3$; $2+1$; $1+2$; $1+1+1$ | 4 |
| 4 | $4$; $3+1$; $1+3$; $2+2$; $2+1+1$; $1+2+1$; $1+1+2$; $1+1+1+1$ | 8 |

The number doubles with each metre: 1, 2, 4, 8. That would make 16 for five metres and 32 for six. But four short planks are only a reason to guess. Nobody had yet said why a longer plank should go on in the same way.

## Five marks of chalk

The mirror cleaner came down from her ladder with a piece of chalk. She did not look at the pieces at all. She drew a mark after each metre of the plank, and that made five marks. Then she went to the first mark, lifted the saw, and asked: "Saw, or do not saw?" She went to the second mark and asked it again.

![Figure 3. The five marks and the answers for 2 + 1 + 3. Two answers "saw" cut the plank into three pieces.](figs/03-en.svg)

::: {.verse}
**Five Questions**

| She stopped at every mark of chalk
|     And asked it, saw or no?
| The first one said, "No saw for me."
|     The second one said, "Go!"
|
| The third said "Go!", the fourth said "No!",
|     The fifth said "No!" as well,
| And two and one and three were cut,
|     And off the pieces fell.
:::

Five questions, and each of them has two answers that do not care about the others. Two ways to answer the first. For each of these, two ways to answer the second, which makes 4. Then 8, then 16, then

$$2\cdot2\cdot2\cdot2\cdot2=32$$

rows of five answers. But the card asked for planks, and we have counted rows of answers. Why should there be as many of the one as of the other?

## The way there and the way back

With a plank in your hand, you can walk along it and read its answers: at each mark there is a cut, or there is none. This is the way there. With a row of answers in your hand, you can take an uncut plank and do what the row says. This is the way back. Now try the round trip, first from one side and then from the other.

| Start with | Go to the other side | Come back | Home again? |
|---|---|---|---|
| the plank $2+1+3$ | no, saw, saw, no, no | $2+1+3$ | yes |
| the plank $6$ | no, no, no, no, no | $6$ | yes |
| saw, saw, saw, saw, saw | $1+1+1+1+1+1$ | saw, saw, saw, saw, saw | yes |
| no, no, saw, no, no | $3+3$ | no, no, saw, no, no | yes |

These are four examples, but the reason is the same for every plank and every row. The cuts of a plank are exactly the places where its row says "saw". So whoever follows the row makes the same cuts again, and whoever reads the new plank finds the same answers again.

From these two round trips everything follows. Could two different planks have the same row? No, because the way back from that row would then have to end at both of them, and it ends at one. Could a row be left over without a plank? No, because the row itself tells us how to saw its plank. So each plank has one row for itself, and each row has one plank for itself. Like the man with the fried fish and his image in the glass, they can only come in together.

Such a pairing of two lists, with a way there and a way back that always bring you home, is called a **bijection**. Two lists with a bijection between them are equally long, and one need not count either of them to know it. For the plank of six metres, the list of rows is the easy one. It has 32 lines, so there are 32 ways to cut the plank.

![Figure 4. The eight ways to cut a plank of four metres and the eight rows of answers at its three marks. You can follow each line in both directions.](figs/04-en.svg)

The guess of Alice has its reason now too. One metre more is one mark more, and one mark more is one question with two answers. A plank of ten metres has nine marks, so there are $2^9=512$ ways to cut it. Nobody will ever want to see that list.

## The pairing answers more than it was asked

Suppose the mirror cleaner wants exactly three pieces. For three pieces one saws twice. So we look for rows with exactly two answers "saw", and that means: choose two of the five marks. There are 5 possibilities for one mark and 4 for the other. This counts each pair of marks twice, once in each order, so there are $5\cdot4\div2=10$.

![Figure 5. All ten ways with three pieces. Each one is a choice of two marks out of five. The two with a dark frame were missing in Oliver's list.](figs/05-en.svg)

The same can be done for each number of pieces. To choose the marks where one saws is the same work as to choose the marks where one does not, so the numbers read the same from both ends.

| Number of pieces | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Cuts | 0 | 1 | 2 | 3 | 4 | 5 |
| Ways | 1 | 5 | 10 | 10 | 5 | 1 |
| In Oliver's list | 1 | 5 | 8 | 0 | 5 | 1 |

The numbers in the line "Ways" add up to 32, as they must. The last line shows where the 12 missing ways were.

By what can you recognise a problem of this kind? By small cases that double: 1, 2, 4, 8. Then look for questions with two answers that do not disturb each other. Somebody who writes a tune of six equal beats and lets each note last for one or more whole beats stands in front of the same five marks. After each beat there is a new note, or the old one goes on.

## Into the box

When the plank was sawn, Oliver threw the pieces into a box, as one does, and asked how many different boxes there could be. He had his answer ready: 32, by the same five marks. But in a box no piece comes first. The planks $1+2+3$, $3+2+1$ and four more all end as the same box with a 1, a 2 and a 3 in it. Whoever looks into that box cannot say which of the six planks it was. There is a way there, and there is no way back.

![Figure 6. Planks of four metres go into boxes. Three planks end in one box, and no box can say from which plank it came.](figs/06-en.svg)

The method breaks down here, and dividing does not help either, because the boxes do not get equally many planks. The box with 1, 2 and 3 gets six, and the box with 2, 2 and 2 gets one. Alice wrote down all the boxes, from the largest piece to the smallest, and found 11.

Is the way there worth nothing, then? It still says something. Each box gets at least one plank, so there cannot be more boxes than planks. Before anybody has counted boxes, one knows that there are at most 32. So even a pairing without a way back can give a limit.

## The road so far

![Figure 7. The road of the plank 2 + 1 + 3. The arrow back makes the count of rows a count of planks.](figs/07-en.svg)

::: {.verse}
**There and Back**

| Ask any plank, and it will say
|     What all five marks were told.
| Ask any row the other way:
|     One plank is what you hold.
|
| So every plank has got its mate,
|     And no row has got two.
| Now let the saw and timber wait:
|     To count the rows will do.
:::

The chalk marks had been very obliging. Whatever the first one said, the second one was still free to say what it liked. On the next mirror somebody had drawn a little man on a ladder, who goes up and down and must never touch the ground. There, one answer forbids another. Can one still count rows when their answers quarrel?

## The mathematical secret

> **Bijection.** Let $A$ and $B$ be two lists without repetition. A rule $f$ leads from each thing in $A$ to one thing in $B$, and a rule $g$ leads from each thing in $B$ to one thing in $A$. If $g(f(a))=a$ for each $a$ in $A$, and $f(g(b))=b$ for each $b$ in $B$, then $f$ is a **bijection**, and $A$ and $B$ have equally many things.
>
> **Ordered cuts.** A plank of $n$ metres can be cut into pieces of whole metres, where the order counts, in $2^{n-1}$ ways. In $\binom{n-1}{k-1}$ of them there are exactly $k$ pieces.

How to read the signs: $f(a)$ is the place where the way there ends if it begins at $a$, and $g(b)$ is the place where the way back ends if it begins at $b$. In our case $f(2+1+3)$ is the row "no, saw, saw, no, no". The plank of $n$ metres has $n-1$ marks, because there is none at its two ends. And $\binom{n-1}{k-1}$ is the number of ways to choose $k-1$ things out of $n-1$. For $n=6$ and $k=3$ it is $\binom52=10$.

Both conditions are needed. The first one alone says that no two things of $A$ come to the same place, so $A$ is not longer than $B$. The second one alone says that each thing of $B$ is reached, so $B$ is not longer than $A$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A list by hand | 21 lines, one of them twice, and no four pieces | Know why one looks for a pairing |
| The easy list | Five marks of chalk, saw or do not saw | Turn a hard count into a product |
| Bijection | The round trip that comes home, from both sides | Know that two lists are equally long |
| A part of the list | Two cuts for three pieces | Count with the same pairing again |
| No way back | The box in which the order is lost | Know when only "at most" is left |

## Think about it

1. A plank of five metres is to have exactly three pieces. How many ways are there?
2. In how many ways can one cut the plank of six metres if the first piece must be one metre long?
3. Somebody pairs each plank of six metres with the number of its pieces. Is that a bijection with the numbers 1 to 6?

::: {.answers}
**Answers.** 1. Six. Five metres have four marks, and one chooses two of them: $4\cdot3\div2=6$. 2. Sixteen. The first mark must say "saw", and the other four are free, so there are $2^4=16$. 3. No. There is a way there, but the number 2 cannot say which of its five planks is meant. There are 32 planks and only 6 numbers.
:::

## History notes

**Three words from one book.** The words injection, surjection and bijection came into mathematics as a family in 1954, on page 80 of a French book on the theory of sets by Nicolas Bourbaki. In 1959 R. O. Gandy reviewed the book. He wrote that standard terms were badly needed for "one-to-one", "onto" and "one-to-one onto", and he asked whether the three new words would prove acceptable. They did, even to those who wrote in English. In this tale a rule is "one-to-one" if no two planks get the same row, and "onto" if no row is left over.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, University of St Andrews.*

**The lamps of Madrid.** In 2008 a problem of the International Mathematical Olympiad asked about two kinds of plans for switching $2n$ lamps. At the start all the lamps are off. All plans have equally many switchings, and at the end the first $n$ lamps are on and the others are off. One kind of plan may touch all the lamps, and the other kind may touch only the first $n$. The question was how many times as many plans the first kind has. One can answer it with a way there: each time a plan switches one of the last $n$ lamps, switch its partner among the first $n$ instead. Here several plans of the first kind end at the same plan of the second kind, and always equally many. Puzzle 7 in the workshop of this chapter shows why, with four playing cards. So one divides. The next tale does this too, with a wheel.

*Source: 49th International Mathematical Olympiad, Madrid 2008, Problem 5, official paper in English.*
