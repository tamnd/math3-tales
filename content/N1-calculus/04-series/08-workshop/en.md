---
title: The Kitchen of the Mason
form: 2
quote: "There is nothing under me. They told me not to look down."
by: "The top one of four books"
---

It had become late, and nobody went home. The floor was paid, the gate was shut, and on Dolsemm's kitchen table lay a cake, a pile of books and all the slips of the bill. One of the books hung out over the edge of the table, and the cat Euclid sat below it and waited.

"Leave it," said Dolsemm. "I have built bridges like that."

So they stayed and tried out everything once more, with things that lie about in a kitchen. You need four equal books, a strip of paper, scissors and a pencil. Most of the rest you have read already.

## The laboratory

### First experiment: a book that stands on nothing

Take four equal books. Lay one at the edge of the table and push it out until it is just about to fall. That is at one half of its length, because then its middle lies over the edge. Now the question: with four books in a pile, can the top one hang in the air with its whole length beyond the edge? Guess first.

Build the pile from the top down. This is the trick, for then you feel at each step where the pile begins to tip. From below you would have to know all the lengths before.

1. Push the top book out over the second one by $\frac12$ of its length.
2. Lay both together on the third one and push them out until they are about to fall. That is at $\frac14$ of a length.
3. Lay all three on the fourth and push again: $\frac16$ of a length. Then lay all four at the edge of the table and push: $\frac18$.

| Books in the pile | The lowest hangs out by | In all | With books of 24 cm |
|---:|---:|---:|---:|
| 1 | 1/2 | 0.500 | 12 cm |
| 2 | 1/4 | 0.750 | 18 cm |
| 3 | 1/6 | 0.917 | 22 cm |
| 4 | 1/8 | 1.042 | 25 cm |

![Figure 1. Four books of 24 cm. They hang out by 12, 6, 4 and 3 cm, and the top one has no table under it.](figs/01-en.svg)

The top book is out by $25$ centimetres, and it is only $24$ long. So yes, it lies wholly beyond the edge. (Push each book back by $2$ millimetres, so that a breath of air does not throw the pile down. Then $24.2$ centimetres are left, and it still works.)

Why $\frac12,\frac14,\frac16,\frac18$? The pile above must have its middle exactly over the edge of the next book. Suppose three books have their middle there, and you lay a fourth one under them. Its own middle lies half a length further in. Four books share this half, so their common middle moves in by $\frac18$, and by so much you may push the whole pile out. These steps are the halves of $1,\frac12,\frac13,\frac14,\ldots$, and their sum passes each number. With enough books you come as far out as you like. But it is slow: two lengths need $31$ books, and three lengths need $227$. A pack of $52$ cards comes to $2.27$ lengths, if nobody coughs.

### Second experiment: a fair share without a ruler

Cut a strip of paper into three equal pieces. (If you roll it and press it flat, you need no ruler.) Give one piece to a friend, keep one, and cut the third again into three. One for the friend, one for you, and cut the rest. Go on until the rest is too small for the scissors.

How much of the strip do you have in the end? Do not calculate. Look at the table and at your friend.

| Round | You have | Your friend has | Rest |
|---:|---:|---:|---:|
| 1 | 1/3 | 1/3 | 1/3 |
| 2 | 4/9 | 4/9 | 1/9 |
| 3 | 13/27 | 13/27 | 1/27 |
| 4 | 40/81 | 40/81 | 1/81 |

![Figure 2. The strip after three rounds. Blue is yours, orange is your friend's, and the white piece is still to be cut.](figs/02-en.svg)

You both have the same, and the rest goes to $0$. So each of you has one half:

$$\frac13+\frac19+\frac1{27}+\frac1{81}+\cdots=\frac12$$

This is a geometric series, and you have added it without a formula. Now invite more friends. For three people, cut into four pieces each time and leave one over. Then each gets $\frac14+\frac1{16}+\frac1{64}+\cdots$, and this must be $\frac13$. With nine people and ten pieces each gets $\frac1{10}+\frac1{100}+\cdots$, that is $0.111\ldots=\frac19$. Which series belongs to one person who cuts in halves?

### Third experiment: steer the bill

Take the slips of the gate. The charges are $1,\frac13,\frac15,\frac17,\ldots$, the refunds $\frac12,\frac14,\frac16,\ldots$. They lie in two piles, and you always take the top slip of one of the piles. You decide which pile. *Bring the total closer than $\frac1{50}$ to $1\frac12$, and use at least three refunds on the way.* Before you begin, guess: how many slips will you need?

On a screen there is one button for each pile: it takes the top slip. A third button takes ten charges at once. When you have reached the goal, begin again, press this one first, and see if you can still get there. On paper use the lines under the picture.

::: {.play #ordered-bill}
![Figure 3. The first ten slips by Oliver's rule. The dashed line is at 1.5. Orange steps are charges, blue steps are refunds.](figs/03-en.svg)

On paper: draw a line at $1.5$ on squared paper. The rule of Oliver was: take a charge while you are not above the line, and else a refund. This gives $1$, $1.333$, $1.533$ (now you are above), then the refund $\frac12$ and $1.033$, then $1.176$, $1.287$, $1.378$, $1.455$, $1.522$ (above again), and then the refund $\frac14$ and $1.272$. Go on with $\frac1{17}$ until you have reached the goal. Then try another way and compare the number of slips.
:::

The answer stands under the puzzles, and there is a surprise in it.

## Puzzles

Numbers 1, 2 and 5 repeat the tales. Numbers 4, 7 and 9 need one idea. Numbers 3, 6 and 8 are hard.

1. Four bills are pinned to the wall. On line $n$ they ask for: $\frac1{n+10}$, and $\frac1{n(n+1)}$, and $\frac n{3^n}$, and $\frac n{n+1}$. Which of them have a total? One reason for each will do. (Tales 1 to 4.)
2. A calculator shows $0.272727\ldots$. Which fraction did somebody type in? Write the number as a geometric series. (Tale 1.)
3. An ant walks on a rubber band that is $1$ metre long. In each second it walks $1$ centimetre. After each second somebody stretches the whole band by $1$ metre, and the ant is carried along. Does it ever reach the end? (Tale 2.)
4. On a stall one throws a coin until heads comes. If it comes with throw number $n$, one gets $n$ coins. The mean win is $\frac12+\frac24+\frac38+\frac4{16}+\cdots$. How much is this? (Question 3 of tale 7 gave $1+2x+3x^2+\cdots=\frac1{(1-x)^2}$.)
5. The series $1-\frac13+\frac15-\frac17+\cdots$ has the sum $\frac\pi4$. How many terms are enough, by the bound of the gate, for an error of at most $\frac1{1000}$? (Tale 5.)
6. The bill $1-1+\frac12-\frac12+\frac13-\frac13+\cdots$ has the total $0$. Somebody takes two charges and then one refund, again and again: $1+\frac12-1+\frac13+\frac14-\frac12+\cdots$. Is the total still $0$? (Tale 6.)
7. Add $\frac1{1\cdot3}+\frac1{3\cdot5}+\frac1{5\cdot7}+\cdots$. (Tale 1. What is $\frac11-\frac13$?)
8. Oliver says: if $\sum a_n$ converges, then $\sum a_n^2$ converges too, because squares of small numbers are still smaller. Is he right if no $a_n$ is negative? Is he right in general? (Tales 3 and 5.)
9. For the series $E(x)=1+x+\frac{x^2}2+\frac{x^3}6+\cdots$ tale 7 gave $E(x)E(y)=E(x+y)$. How large is $E(1)\cdot E(-1)$? And so $E(-1)$, if $E(1)=2.718\ldots$?

::: {.answers}
**Answers.**

1. The first has none: it is the bill $1,\frac12,\frac13,\ldots$ without its first ten lines. The second has the total $1$, because $\frac1{n(n+1)}=\frac1n-\frac1{n+1}$. The third has one, by the ratio test: each line is about one third of the line before, if $n$ is large. The fourth has none, because its lines go to $1$ and not to $0$.
2. $\frac{27}{100}+\frac{27}{100^2}+\cdots=\frac{27}{100}\cdot\frac1{1-\frac1{100}}=\frac{27}{99}=\frac3{11}$.
3. Yes. Count which part of the band it walks. In the first second this is $\frac1{100}$, in the next $\frac1{200}$, then $\frac1{300}$. The stretching does not change the part that lies behind it. The sum is $\frac1{100}$ of $1+\frac12+\frac13+\cdots$, and that passes $100$ at some time. But the ant should bring something to eat: it needs more than $10^{43}$ seconds.
4. Take $x=\frac12$: $1+\frac22+\frac34+\cdots=4$. The mean win is one half of this, so it is $2$ coins.
5. The first term that is left out must be at most $\frac1{1000}$. After $n$ terms this is $\frac1{2n+1}$. So $n=500$ is enough, and $499$ is not enough by this bound.
6. No. After three slips the total is $\frac12$, after six it is $0.583$. After $m$ rounds of three slips the charges $1,\frac12,\ldots,\frac1{2m}$ and the refunds $1,\frac12,\ldots,\frac1m$ are used. The refunds cancel the first $m$ charges. The charges $\frac1{m+1},\ldots,\frac1{2m}$ are left. These are $m$ slips of at least $\frac1{2m}$ each, so together they make at least $\frac12$. During a round the total stands higher, so it never falls below $\frac12$. (It goes to $0.693\ldots$, the resting place of the gate.)
7. $\frac1{1\cdot3}=\frac12\big(\frac11-\frac13\big)$, and so on. All but the first and the last part cancel, so the total goes to $\frac12$.
8. If no $a_n$ is negative he is right: from some line on $a_n<1$, and then $a_n^2\le a_n$. In general he is wrong. Take $a_n=\frac{(-1)^n}{\sqrt n}$. It is a gate that comes to rest, but $a_n^2=\frac1n$.
9. It is $E(0)=1$. So $E(-1)=\frac1{E(1)}$, about $0.368$.

*One person who cuts in halves* gets $\frac12+\frac14+\frac18+\cdots=1$, the whole strip.

*The steered bill.* By the rule of Oliver you take refunds as the slips number $4$, $10$ and $16$, and after slip $20$ you stand at $1.482$. From slip $11$ on the totals are $1.331$, $1.383$, $1.431$, $1.474$, $1.514$, then with the refund $1.348$, and then $1.385$, $1.419$, $1.451$, $1.482$. The surprise: no way needs fewer than $20$ slips. With exactly three refunds you need $17$ charges, and in which order you take these $20$ slips makes no difference at all. The ten charges at the beginning do no harm either. As long as the pile is finite the order does not matter. It begins to matter only when you never stop.
:::

## The notebook of the chapter

While the others counted books, Alice wrote the chapter on one page.

| Tale | The question | What one looks at | What comes out | Take care |
|---|---|---|---|---|
| The walker | Does a sum without an end have a value? | The totals $s_n$ on the way | The number to which they go | The sum is a limit, not a last total |
| The flat stones | Is it enough if the steps go to $0$? | Bundles of steps | $1+\frac12+\frac13+\cdots$ passes each number | "To $0$" is needed, but it is not enough |
| The neighbour | Has a bill without minus a total? | A larger bill that has one | Yes, if there is a ceiling | Compare from some line on |
| The masons | And without a neighbour? | $\frac{a_{n+1}}{a_n}$ or $\sqrt[n]{a_n}$ | Below $1$ yes, above $1$ no | At $1$ the test says nothing |
| The gate | What if plus and minus take turns? | The last two turning points | The error is at most the next swing | Shorter each time, and to $0$ |
| The bill | May one change the order? | The sum of the sizes | If it is finite, any order will do | If only the bill itself converges, each total can be ordered |
| The floor | How does one multiply two of them? | The slanted lines $c_n$ | The sum is $A\cdot B$ | One of the two must converge absolutely |

::: {.verse}
**What the Kitchen Knows**

| Some have a total, some have none,
|     And looking will not tell.
| Is there a larger bill with one?
|     Then this has one as well.
|
| Do plus and minus take their turn
|     And shrink to nothing? Fine.
| But add the sizes first, and learn
|     If you may break the line.
|
| The top book lies beyond the edge,
|     The cat looks up and waits.
| The cake is safer from the ledge:
|     It lies upon the plates.
:::

## The next door

Alice drew a line under the page, and there it happened. For one instant the pen gave no ink. Then the ink came again. But in the line there was a hole, so small that one could not measure it: a single point was missing.

![Figure 4. The line that Alice drew. The ring marks the place where one point is missing.](figs/04-en.svg)

Dolsemm held the paper against the lamp. "Bad ink," she said. Oliver found that it did not matter, for everybody could see where the line would have gone. It came from the left to one height, it left to the right from the same height, and nobody at the table doubted what belonged between.

But could one say this exactly? At that point there is nothing, and one may look only at the places beside it, nearer and nearer. Alice had done such a thing for seven tales with the numbers $1,2,3,\ldots$, which come one after the other. On a line there is no next point.

Professor Abel, who travels with Alice and Oliver and had come in late for the cake, took the pen and shook it. If a pen has no ink for one instant, can one still say what it would have written?
