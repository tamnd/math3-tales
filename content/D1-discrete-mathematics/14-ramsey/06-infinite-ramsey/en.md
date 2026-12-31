---
title: Order Has the Last Word
form: 2
quote: "Perfect disorder takes a whole afternoon, and each candle must stand exactly in its place."
by: "Oliver, from the top of the ladder"
---

Oliver spent the sixth Thursday on a ladder, and by the evening he had eight candles in disorder.

Each week some kind of order had turned up at this table, and he had had enough of it. On the long shelf above the sideboard the candlesticks stand at equal distances and have the numbers 1, 2, 3 and so on. He was going to fill them with red and blue candles in such a way that nobody could find anything regular in the row.

Professor Abel asked what counts as regular. Otherwise one could quarrel until midnight. They agreed on one small and exact thing, and in this story nothing else counts as regular. An **even trio** is three candles of one colour with equal distances: the middle one stands exactly halfway between the other two. The blue candles 2, 5 and 8 would be an even trio, because from 2 to 5 and from 5 to 8 it is three places each. Three neighbours of one colour are one too.

![Figure 1. An even trio at the places 2, 5 and 8. A blue candle has stripes, a red one has none.](figs/01-en.svg)

How long can a row be if it has no even trio?

## Eight candles

Oliver's row was this: red, red, blue, blue, red, red, blue, blue. "But this is as regular as a carpet!" said the dentist, and he was right. Two of each colour in turn is a pattern. Oliver pointed to the agreement. Only an even trio counts, and he said that there was none. Alice tested it in the shortest way. If two candles of an even trio are known, the first and the middle one, then the place of the third is fixed. Red candles stand at 1, 2, 5 and 6, and these make six pairs.

| First and middle | The third would stand at | What is there |
|---|---:|---|
| 1 and 2 | 3 | a blue candle |
| 1 and 5 | 9 | nothing |
| 1 and 6 | 11 | nothing |
| 2 and 5 | 8 | a blue candle |
| 2 and 6 | 10 | nothing |
| 5 and 6 | 7 | a blue candle |

So there is no red even trio. The blue candles stand at 3, 4, 7 and 8, always two places after a red one. For them the third places are 5, 11, 13, 10, 12 and 9, and no blue candle stands there. The row of eight is good, and Oliver reached for the ninth candle.

![Figure 2. The row of eight has no even trio. A red candle at place 9 ends one with 1 and 5, and a blue one ends one with 7 and 8.](figs/02-en.svg)

::: {.verse}
**Candle Number Nine**

| Red, red, blue, blue, red, red, blue, blue,
|     No even trio there.
| "One more," said Oliver, "will do,
|     And I have one to spare."
|
| If it is red, it stands in line
|     With one and five, both red.
| If it is blue, then eight and nine
|     Have seven just ahead.
:::

## Would another row be better?

One bad ninth candle proves only that this row was bad. There are $2^9=512$ rows of nine candles, and one could try them all. But a reason is shorter. We assume that some row of nine has no even trio, and we look at the candles 4 and 6.

**They have the same colour**, say red. Candle 5 stands halfway between them, so it must be blue. Candle 4 stands halfway between 2 and 6, so 2 must be blue. Candle 6 stands halfway between 4 and 8, so 8 must be blue. Now 2, 5 and 8 are blue, and this is the even trio of Figure 1.

**They have different colours.** Then candle 5 agrees with one of the two. If it agrees with 6, we read the row from the other end. Then candle 9 becomes candle 1, candle 6 becomes candle 4, and candle 5 stays in the middle. So we may say that 4 and 5 are alike, for example red, and that 6 is blue. From here on nobody has a choice.

| These two are alike | So this one is different |
|---|---|
| 4 and 5, red | 3 is blue |
| 3 and 6, blue | 9 is red |
| 5 and 9, red | 7 is blue |
| 6 and 7, blue | 8 is red |
| 5 and 8, red | 2 is blue |
| 2 and 3, blue | 1 is red |

Now 1, 5 and 9 are red, and again we have an even trio. So nine candles in two colours always contain one. A longer row does not help, because it begins with nine candles.

![Figure 3. The two cases for nine candles. The candles with a 0 are given. The other small numbers show the order in which the colours are forced, and the frames show the even trio at the end.](figs/03-en.svg)

Can one escape with more colours? Or if one is afraid only of ten candles of one colour at equal distances? The **theorem of van der Waerden** says no. For each number of colours, and for each number of candles that shall stand at equal distances, there is a length from which no row can avoid it. This we take on trust. The proof stands in the books on Ramsey theory.

## The list without an end

Oliver came down from the ladder with one last hope. So far order had come because a party was large enough. Perhaps it gets lost again if the party has no end at all?

A list for this case was at hand. Since noon a guest list had been coming through the letter box, with the numbers 1, 2, 3 and so on, and it did not stop. The hostess thought of her six chairs.

In such an endless list there are three of a kind, and four, and a million, since its beginning is a party that is large enough. But we want more now: one **endless group of a kind**, that is, endlessly many guests who all know each other, or endlessly many who are all strangers. The first does not give the second. Imagine that the guests belong to clubs, that all people of one club know each other, and that people of different clubs are strangers. Guest 1 forms the first club, 2 and 3 the second, 4, 5 and 6 the third, and each club has one guest more than the one before.

![Figure 4. Clubs with 1, 2, 3 and more guests. In each club all know each other, but each club has an end. The first guests of all clubs are strangers.](figs/04-en.svg)

Here there are groups of friends of any size, but each of them has an end. An endless group exists all the same, on the other side: take one guest from each club, for example 1, 2, 4, 7, 11 and so on. They are all strangers. Must one of the two kinds always have an endless group?

## One guest at a time

Alice took the beginning of the list into her hand and worked as on the second Thursday. She picks the first guest. The rest falls into two sides, the ones he knows and the ones who are strangers to him. If both sides had an end, the whole list would have one too. So at least one side is endless. This is the pigeonhole principle of Chapter 4, for endlessly many things in two places.

Alice keeps an endless side and crosses out the other one. Behind the guest she writes a letter, which says which side she kept: R for the ones he knows, B for the strangers. Then she picks the first guest who is left, and does the same with the rest. What is left is endless each time, so she never runs out of guests.

Let us try it with a rule that everybody can check. Two guests know each other if the smaller number divides the larger one, and otherwise they are strangers.

| Picked | Kept side | Letter | Still on the list |
|---:|---|---|---|
| 1 | the ones he knows, which is everybody | R | 2, 3, 4, 5, 6, 7 and so on |
| 2 | the strangers | B | 3, 5, 7, 9, 11, 13 and so on |
| 3 | the strangers | B | 5, 7, 11, 13, 17, 19 and so on |
| 5 | the strangers | B | 7, 11, 13, 17, 19, 23 and so on |

At guest 2 both sides are endless, and she could have kept the other one. And is the list after guest 5 still endless? Yes. For example 31, 61, 91 and so on stay there. They are one more than a multiple of $2\cdot3\cdot5=30$, so neither 2 nor 3 nor 5 divides them. After guest 7 we take the multiples of $30\cdot7=210$ in the same way, and so on at each step.

![Figure 5. The first four steps on the numbers 1 to 24. The picked guest is in a ring. The others are kept or crossed out.](figs/05-en.svg)

What is the letter good for? It speaks for all guests who are picked later, because they all come from the kept side. Guest 3 has the letter B, so he is a stranger to 5, to 7 and to everybody who is picked after him. If we take any two picked guests, the letter of the earlier one tells us the colour of their line.

Now there are endlessly many letters, but only two kinds of them. So one kind occurs endlessly often, by the pigeonhole principle again. Take all guests with this letter. Any two of them have the same colour of line, and the group is endless. This is **Ramsey's theorem** for a list without an end, and we have used nothing about the rule of our example.

In the example the letter is B, and the group is 2, 3, 5, 7, 11 and so on. These are the prime numbers. At guest 2 all larger even numbers are crossed out, at guest 3 all multiples of 3 that are left, and so on. So the next picked guest is always the smallest number that has no smaller divisor except 1. No prime number divides another one, so these guests are strangers. If Alice always keeps the ones whom a guest knows, she picks 1, 2, 4, 8, 16 and so on, and they all know each other. So this list has endless groups of both kinds. The theorem promises only one of them.

![Figure 6. The picked guests and their letters. All lines that go from a guest to the right have the colour of his letter.](figs/06-en.svg)

## The last page of the guest book

The endless theorem does not say how many guests are enough for five of a kind. It has no numbers in it. The other evenings had, and the hostess wrote them on the last page of her guest book.

| What gets one of two colours | What always appears | Large enough |
|---|---|---|
| the lines between guests | a trio | 6 guests |
| the plates | $a$, $b$ and $a+b$ | 5 plates |
| the candles | an even trio | 9 candles |
| the lines of an endless list | an endless group of a kind | no number |

In each row something gets two colours, as wildly as you like, and a certain piece of order appears all the same. But not all kinds of order can be forced. In the row red, blue, red, blue and so on there are never two neighbours of one colour, however long it is. So each row of the table needed a proof of its own. Oliver read the page twice and lit the candles.

## The road so far

![Figure 7. From eight candles to a list without an end.](figs/07-en.svg)

That was the last dinner. The guests went home, and the list was still coming through the letter box. Only the kitchen was left, with a drawer full of forks and spoons, a pile of cards with numbers, and nobody who had made any order there yet. Can you do with a drawer what Oliver could not do with a ladder?

## The mathematical secret

> **Definition.** A set is **infinite** if one never comes to an end when one picks its members one after the other.
>
> **Theorem (Ramsey, for an infinite list).** Each pair of positive whole numbers gets one of two colours. Then there is an infinite set $H$ of numbers such that all pairs from $H$ have the same colour.
>
> **Proof.** Pick the smallest number $v_1$. The pairs $\{v_1,x\}$ have two colours, so the numbers $x$ fall into two parts. One part is infinite. Keep it, call its colour $c_1$, and pick its smallest number $v_2$. Go on in this way. For $i<j$ the pair $\{v_i,v_j\}$ has the colour $c_i$. One of the two colours occurs infinitely often among $c_1,c_2,c_3,\dots$, and $H$ is the set of all $v_i$ with this colour.
>
> **Theorem (van der Waerden, on trust).** For each number of colours and each $k$ there is a number $N$ such that each colouring of $1,\dots,N$ has $k$ numbers with one colour and equal distances. For two colours and $k=3$ the smallest $N$ is 9.

How to read the signs: $\{v_i,v_j\}$ is the pair of the two numbers, without an order. The small $i$ says that $v_i$ was picked at step $i$, and $c_i$ is the letter that Alice wrote behind it. Numbers at equal distances, such as 2, 5, 8, are called an arithmetic progression.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Even trio | Candles 2, 5 and 8 | Say what "regular" shall mean |
| Two fix the third | Candles 1 and 5 point at 9 | Test a row in a few lines |
| Any size is not endless | Clubs that grow, each with an end | Do not mix up two claims |
| A letter for each guest | R or B behind the name | One mark speaks for all who come later |
| Pigeonhole twice | First the sides, then the letters | Prove the theorem for an endless list |

## Think about it

1. Is there an even trio in the row red, blue, blue, red, red, blue, blue, red?
2. Two guests on the endless list know each other if the sum of their numbers is even. Find an endless group of friends. Why are there no three strangers?
3. Alice must always keep an endless side. What goes wrong if she keeps the side of the ones he knows at guest 2 of the clubs in Figure 4?

::: {.answers}
**Answers.** 1. No. The red candles stand at 1, 4, 5 and 8. The pairs 1 and 4, 1 and 5, 4 and 5 point at 7, 9 and 6, and there is no red candle. The other pairs point past the end of the row. The blue ones stand at 2, 3, 6 and 7, and their pairs point at 4, 10, 12, 9, 11 and 8. 2. All even numbers, or all odd numbers. Among three numbers there are always two even ones or two odd ones, and these two have an even sum, so they know each other. 3. Guest 2 knows only guest 3. Then only guest 3 is left, and after him the list is empty.
:::

## History notes

**A theorem that he did not need.** Frank Ramsey was 25 when his paper "On a problem of formal logic" was read to the London Mathematical Society on 13 December 1928. He wanted a method that decides whether a sentence of logic can be true, and on the way he proved his theorem on groups of a kind. Later it became known that his case has a shorter proof without the theorem, and that the general question has no method at all. Ramsey died on 19 January 1930, after an operation, at the age of 26.

*Source: J. J. O'Connor and E. F. Robertson, "Frank Plumpton Ramsey", MacTutor History of Mathematics.*

**Three men at a blackboard.** In 1926 Bartel van der Waerden worked on the problem of the numbers in two colours, and he asked two colleagues for help. He went with Emil Artin and Otto Schreier into Artin's office at the University of Hamburg. They drew on the blackboard, and he later wrote about "sudden ideas that flash into one's mind". One of these ideas led to the proof. It also showed that one cannot do two colours alone with this method. One must prove the theorem for all numbers of colours together.

*Source: R. L. Graham and J. H. Spencer, "Ramsey Theory", Scientific American, July 1990, p. 116.*
