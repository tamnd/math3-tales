---
title: A Coin That Never Has to Stop
form: 2
quote: "Please do not hurry the coin. It has all the time there is, and you have a train."
by: "Card in the pocket of the hotel porter"
---

The porter of the hotel had never refused to carry a suitcase. He only asked his coin first. With a head he carried, with a tail he threw again, and guests who were in a hurry had sometimes been seen to walk off with their own luggage, looking at nobody.

Now he stood at the counter of the customs house, and before him lay the form. *What can happen?* He had written a number on each line, the number of the throw that brings the first head: $1$, $2$, $3$, $4$. He was at $41$ already. The officer looked at the paper, then at the clock, then at the cupboard where he kept the rest of the paper.

"Throw," said Alice to the porter. "We can think at the same time."

He threw. It was a tail.

## Half, and half of the rest

A form needs weights, and weights need a reason. Alice wrote it down first: *a good coin, and no throw remembers the one before.* Then every row of three throws is as heavy as every other row of three. There are eight such rows, with H for a head and T for a tail, so one may count.

| First head | The rows of three throws | How many | Weight |
|---|---|---:|---:|
| at throw 1 | HHH, HHT, HTH, HTT | 4 | 1/2 |
| at throw 2 | THH, THT | 2 | 1/4 |
| at throw 3 | TTH | 1 | 1/8 |
| not yet | TTT | 1 | 1/8 |

With each further throw the part *not yet* is cut in two, and one half of it becomes a new line of the form. So the line $n$ has the weight $\tfrac1{2^n}$. Whoever wants to know this for the line $41$ halves one more time than for the line $40$, and there is no need to fetch any paper.

Oliver was worried all the same. Endlessly many lines, and on each line a weight that is more than $0$. Must they not weigh endlessly much together?

Alice cut a strip of paper that was exactly $1$ long. She gave half of it to the line $1$. She gave half of the rest to the line $2$, and half of the new rest to the line $3$.

![Figure 1. Each line takes half of what is still there. The strip gets full, and it never runs over.](figs/01-en.svg)

After $n$ lines the strip is used up to a rest of $\tfrac1{2^n}$. No line ever takes more than the rest, so the lines together never weigh more than $1$. And the rest gets smaller than any scrap that you can name. This is what we mean when we write that an endless sum is $1$: one adds one line after another, and what one has comes as near to $1$ as one likes, and stays there.

The officer read the form with his finger. "And if it shows tails all evening, and all night, and never anything else? Then no hand goes up on this list."

He was right. The list needed one more line, *never*. But what should it weigh? The strip gave the answer. For *never* to happen, the coin must first show $n$ tails, so *never* cannot weigh more than the rest after $n$ lines. This holds for each $n$, and only the number $0$ is as small as that. So the last line of the form says: *never, weight* $0$.

The coin had shown a second tail in the meantime.

## The officer's bet

The officer liked to bet, as we know, and there were still saucers to wash. If the first head comes at an even throw, at the second, the fourth, the sixth and so on, he will wash. If it comes at an odd throw, Oliver will. There are as many even numbers as odd ones, said the officer. So it is fair.

![Figure 2. The odd lines are blue, the even lines are orange.](figs/02-en.svg)

Alice looked at the strip and coloured it. Beside each blue piece lies an orange one that is half as long. So it looks as if the orange together is half as long as the blue together. Blue and orange fill the strip, and this would leave $\tfrac13$ for the even throws and $\tfrac23$ for the odd ones. For the moment this was only a guess from a picture, because she had put endlessly many pieces together without asking if one may. Oliver put the towel back on its hook all the same.

Then she added the orange pieces one after another.

| Even throws up to | Sum of the weights | Below 1/3 by |
|---|---:|---:|
| 2 | 1/4 | 1/12 |
| 4 | 5/16 | 1/48 |
| 6 | 21/64 | 1/192 |
| 8 | 85/256 | 1/768 |

The numbers come as near to $\tfrac13$ as one likes. But here she stopped, with her pencil in the air. In the customs house she had learned that the chances of disjoint events may be added. She had learned it for *two* events. With three it goes too, because one can take the first two together and then add the third. With four, with a thousand, with any number at which one can arrive, it goes in the same way.

The event "an even throw" is made of endlessly many pieces. Whoever adds them two by two is never finished, and nobody can promise from the rule for two what holds when there is no last piece. So the old rule does not make her guess certain.

A new rule had to be written down: if events are disjoint and stand in an endless list, the chance that one of them happens is the endless sum of their chances. Alice wrote it on the back of the form. She put a question mark beside it, because she needed this rule and did not know yet if she was allowed to use it.

## The book of all evenings

At this point the door opened, and a tall man came in with a sad face and a very thick book. It was Bodmur, keeper of the hotel, which has endlessly many rooms, numbered $1$, $2$, $3$ and so on. He had come to see what had become of his guests. When he had heard about the coin he was pleased, as far as this could be seen.

For Bodmur had thought about his porter for years. Suppose the man does not stop at the first head. Suppose he throws on and on, an evening without an end. Then the whole evening is one outcome: an endless row of heads and tails. Bodmur wanted to have all possible evenings in one book, one on each line, and the book had endlessly many lines.

Alice asked to see the first six lines.

![Figure 3. The first six evenings in the book. Alice reads the cells on the slanted line and turns each one over. The evening below is not on any line.](figs/03-en.svg)

She did not look at the whole evenings. From line $1$ she took only the throw $1$, from line $2$ only the throw $2$, and so she went down the slanted line. It said T, T, H, T, T, H. Then she turned each letter over and wrote H, H, T, H, H, T, and so on through the whole book.

Is this evening in the book? It is not on line $1$, for it differs from line $1$ at the throw $1$. It is not on line $2$, for it differs at the throw $2$. It cannot stand on the line $578$, because there the throw $578$ is wrong. The evening is possible, and the book does not have it.

Bodmur nodded slowly and wrote the missing evening at the top of the first page. Everything else moved down by one line. Then he looked at Alice, and Alice looked at the slanted line of the new book.

This did not depend on the order of Bodmur, or on his care. Whatever endless list anybody makes, there is an evening that is not on it. So there are at least two kinds of endless. The lines of the porter can be counted off, first, second, third, and each has its turn. The evenings cannot.

## What a single evening weighs

If no list holds all the evenings, one cannot write a weight beside each of them. But one can still ask what one evening weighs, for example the one that Alice had found.

In ten throws there are $2^{10}=1024$ rows, all equally heavy. Her evening begins with one of them, so it weighs at most $\tfrac1{1024}$. In twenty throws it weighs at most a millionth. And so it goes on, as with the line *never*. Its chance is $0$. The same holds for every other evening.

![Figure 4. All evenings with the same beginning as Alice's. Each further throw keeps one half of them, and her evening lies in all the blue boxes. In each box the left half belongs to a head and the right half to a tail.](figs/04-en.svg)

Oliver protested. Some evening will come! And then a thing has happened that had the chance $0$.

Yes, and nothing is wrong with that. **Chance $0$ and impossible are two different things.** An impossible event has no outcome at all, so it cannot come, and its chance is $0$. But an event with the chance $0$ may have an outcome. Each single evening is one. The line *never* is another: a coin may show tails and nothing but tails, this row is as possible as any other, and it weighs $0$ too. Chance $0$ says only this much: the event weighs less than every scrap of the strip that one can cut.

::: {.verse}
**The Evening That Came**

| Each evening weighs precisely nought,
|     Whichever one you name.
| The scales stood still for all of them,
|     And yet an evening came.
|
| It hung its coat beside the door
|     And sat down by the fire.
| "My chance was nought," it said, "but then
|     No other chance was higher."
:::

And where is the weight, if no evening has any? In the great sets. "The first throw is a head" holds for a whole half of all evenings, and it weighs $\tfrac12$, although each of its evenings weighs nothing.

The officer showed the same with his tea tray. It was square, one foot long and one foot wide, and in the middle stood a round plate with a radius of $0.3$ feet. A crumb of cake falls on the tray, and no place is more likely than another. How likely does it land on the plate? One compares areas: the tray has the area $1$, the plate has $\pi\cdot0.3^2\approx0.283$, and that is the chance.

![Figure 5. A computer let 400 crumbs fall. Its random numbers start from the number 7, so anybody can make the same ones again. On the plate lie 105. By the area one expects about 113.](figs/05-en.svg)

And the exact point under a crumb? Around it one can draw a small square, then a smaller one. The chance of the point is at most the area of each of them, so it is $0$.

## The road so far

![Figure 6. How the chance leaves the lines and moves into the sets.](figs/06-en.svg)

At his fifth throw the porter had a head. He put the coin away, took all three suitcases at once and went out into the fog.

So the officer gave the form a new last page. There, chances are given to sets of outcomes, and nobody has to write down what a single outcome weighs. But then who takes care that the numbers fit together? Bodmur knew of a rule or two. They hang on a wall in his hotel, he said, and he has never got around to taking them down. How many are there, if they have to do for everything?

## The mathematical secret

> **The first head.** For a fair coin whose throws do not depend on each other, let $n$ be the number of the throw with the first head. Then
>
> $$\mathbb P(\{n\})=\frac1{2^n},\qquad \sum_{n=1}^{\infty}\frac1{2^n}=1,\qquad \mathbb P(\text{never})=0 .$$
>
> The first head comes at an even throw with the chance $\dfrac14+\dfrac1{16}+\dfrac1{64}+\cdots=\dfrac13$.
>
> **What is needed.** For an endless list $A_1,A_2,\dots$ of disjoint events one wants
>
> $$\mathbb P(A_1\cup A_2\cup\cdots)=\mathbb P(A_1)+\mathbb P(A_2)+\cdots .$$
>
> The rule for two events does not give this.
>
> **Endless rows.** The set of all endless rows of heads and tails cannot be written as a list. In the model of the fair coin each single row has the chance $0$, because $0\le p\le\dfrac1{2^n}$ for each $n$ leaves only $p=0$.
>
> **A square of area $1$.** If all places are alike, $\mathbb P(A)$ is the area of $A$, and each single point has the chance $0$.

How to read the signs: $\{n\}$ is the set whose only member is $n$. The sign $\infty$ over $\sum$ says that there is no last line. It is not a number at which one arrives. The three dots at the end of a sum say the same. A set whose members can be put in a list, even an endless one, is called **countable**. The lines of the porter are countable, the evenings are not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| An endless list with the sum 1 | A strip that gets full and never runs over | Give weights without a last line |
| The rule for endless lists | Orange pieces that nobody can add to the end | Ask "at an even throw" and get an answer |
| Not countable | The evening on the slanted line, turned over | Know when a list cannot work |
| Chance 0 | The evening that sat down by the fire | Do not mix it up with the impossible |
| Weight of a set | Crumbs on a plate | Give chances where single points have none |

## Think about it

1. The first head comes at the throw $3$, $6$, $9$ or another multiple of $3$. How likely is that? Colour a strip.
2. Bodmur makes a second book. In it he wants only the evenings that show tails from some throw on, for ever. Can this book be complete?
3. The crumb falls on the left half of the tray, with the middle line or without it. Does this change the chance?

::: {.answers}
**Answers.** 1. In each group of three lines the pieces are as $4$ to $2$ to $1$, and the third takes $1$ of $7$ parts. So the chance is $\tfrac17$. 2. Yes. First come the evenings with tails from the first throw on, then those from the second on, from the third on, and so on. For each $n$ there are only finitely many, because only the first $n-1$ throws are free, and so each evening gets its line. 3. No. Around the middle line lies a strip of any small width that you like, and its area is that small. So the line has the chance $0$, and the half has $\tfrac12$ in both cases.
:::

## History notes

**2048 games.** Georges-Louis Leclerc, Count of Buffon, reported in 1777 on $2048$ games in which a coin is thrown until the first head. In only $6$ of them the coin had to be thrown nine times, and no game was longer. By the weights of the porter the line $9$ has the chance $\tfrac1{512}$, which would be about $4$ games of $2048$. The historian Oscar Sheynin calls this the first statistical study of a game of chance.

*Source: Oscar Sheynin, "Theory of Probability. An Elementary Treatise against a Historical Background", arXiv 1802.03485, on Buffon's "Essai d'arithmétique morale" of 1777, section 18.*

**December 1873.** Georg Cantor could already count off the fractions, and he wanted to know whether all numbers of the line can be counted off as well. He discussed it in letters with Richard Dedekind. By December 1873 he had a proof that they cannot, and in 1874 it was printed. So there are endless collections of different sizes, like the lines of the porter and the evenings of Bodmur.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Ferdinand Ludwig Philipp Cantor", MacTutor History of Mathematics, University of St Andrews.*
