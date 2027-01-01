---
title: The Last One on a Stool
form: 2
quote: "We have four legs each, and we never ran."
by: "Ten stools, after closing time"
---

Oliver sat down on stool number five, because number five had just won. The game is simple. Children sit in a ring, the host goes round, and each second child has to leave, until only one is left. Ten had played while Oliver looked on. Now he had the place of the girl from number five, who was still bowing. But the moment the bell rang for the next game, a boy got up to fetch an ice cream, and so there were only nine. Number three won. Oliver moved to number three. The bell rang, a girl went out for an ice cream, and with eight children number one won. He sat on number one, and with seven children it was number seven. He sat on number seven, and with six it was number five.

"Every loser gets a handshake!" shouted the host, and Oliver had his hand shaken for the fourth time. Talbrisk leads this game himself. He walks round inside the ring, raises his hat to one child and taps the next on the shoulder, and whoever is tapped has to go.

*Children sit in a ring on stools with the numbers 1, 2, 3 and so on. The host goes round. He passes stool 1, sends away the child on 2, passes 3, sends away 4, and so on. He never stops at the end of the ring but goes on in the same way, round after round, past those who are still there. The last child stays and may ring the bell. On which stool must you sit?*

![Figure 1. Ten stools. The host begins at stool 1 and passes it, and stool 2 is the first to become empty.](figs/01-en.svg)

You can play it at home with ten coins in a ring and a slip of paper with a number under each of them. The place of the coin that stays is what counts. Before you begin, choose one.

## Four lost games

Oliver had taken the stool that had won, and that is what most people do. Alice had written his games down.

| Children | The stool Oliver had taken | The stool that won |
|---:|---:|---:|
| 10 | none, he looked on | 5 |
| 9 | 5 | 3 |
| 8 | 3 | 1 |
| 7 | 1 | 7 |
| 6 | 7 | 5 |

Before each bell somebody had left for an ice cream. Which stool wins depends on the number of children, and Oliver always sat on the winning stool of the game before, which had had one child more.

In the last column you see $5$, $3$, $1$, so perhaps it is always two less? Then a stool with the number minus one would have had to come next, and no carpenter makes one. Instead the number jumped up to $7$, and from there it went down by two again.

::: {.verse}
**Last Time's Stool**

| He took the stool that had won last.
| A boy for ice cream hurried past.
| The stool that won was somewhere new.
| He moved to it. One more withdrew.
| He chased the luck around the ring
| And missed it every time, poor thing.
| He knew each stool that won a game,
| But no two games had been the same.
:::

## A table that begins again and again

Abel took a handful of coins, and the three of them played all games from one coin to sixteen on a window sill. We write $J(10)=5$ for "with ten children stool 5 wins". The $J$ comes from the name of a man who stands in the history notes.

![Figure 2. Ten children. The small number beside a stool says when the child had to go: first, second, third and so on. Number 5 stays.](figs/02-en.svg)

Alice did not write the winners in one long line. She began a new line each time a $1$ came.

| Children | Winning stool |
|---|---|
| 1 | 1 |
| 2, 3 | 1, 3 |
| 4, 5, 6, 7 | 1, 3, 5, 7 |
| 8, 9, 10, 11, 12, 13, 14, 15 | 1, 3, 5, 7, 9, 11, 13, 15 |
| 16 | 1 |

The table starts at $1$ when there are $1$, $2$, $4$, $8$ or $16$ children. Each of these numbers is twice the one before, and they are called the **powers of two**. From there the winning stool goes up by two with each child more, until the next power of two comes.

So here is a guess: take away the largest power of two that fits into the number of children. Double what is left over, and add one. For ten children this is $10-8=2$, and $2\cdot2+1=5$.

![Figure 3. The winning stool for 1 to 16 children. It climbs by two and falls back to 1. Only the dots count, the lines just join them.](figs/03-en.svg)

It was right sixteen times. Oliver was already running to the stools. But Alice thought of the wooden hoop on the other side of the street, where a pattern had been right five times and then wrong. Was this pattern true, or had it only been lucky so far?

## What does one round do?

The table says which stool wins, and it does not say why. So they looked at the game, and asked what one single round makes of it.

Take ten children. In the first round $2$, $4$, $6$, $8$ and $10$ go. Five are left, and the host stands at stool $1$ again, which he passes. So he stands at the beginning of a game with five children! Only the numbers on the stools are wrong for it. Abel wrote new ones and pinned them on their backs.

![Figure 4. Ten children before and after the first round. The second row of numbers is the new one, on their backs.](figs/04-en.svg)

The child with $1$ on the back sits on stool $1$, the $2$ on stool $3$, the $3$ on stool $5$. In each case the stool is twice the number on the back, minus one. Now the game with five is played, and there the $3$ wins. It sits on stool $2\cdot3-1=5$. That is why it is $5$.

With an odd number of children the end of the round is a little different. Take five. Stools $2$ and $4$ go, the host passes $5$, and so he has to send away number $1$. Only after that does a new game begin, with the two children on $3$ and $5$.

![Figure 5. Five children. Stool 1 goes too, and the new numbers begin at stool 3.](figs/05-en.svg)

Here the stool is twice the number on the back, *plus* one. With two children the first one wins, and it sits on stool $2\cdot1+1=3$.

The same happens with other numbers. An even number of children $2k$ leaves $k$, and an odd number $2k+1$ leaves $k$ as well. So

$$\begin{aligned} J(2k)&=2\cdot J(k)-1,\\ J(2k+1)&=2\cdot J(k)+1. \end{aligned}$$

Such a rule, which gives a large case from a smaller one, is called a **recursion**. With $J(1)=1$ it gives the winner for each number, for example by way of $1$, $2$, $5$ and $10$: $J(2)=2\cdot1-1=1$, then $J(5)=2\cdot1+1=3$, and $J(10)=2\cdot3-1=5$.

## From line to line

Now the guess can be tested for all numbers at once. Suppose that it is right for one line of Alice's table, for example for $4$ to $7$ children. Is it then right for the next line, $8$ to $15$?

Take a number $n$ from the next line. It is a power of two plus a rest, and we call the rest $l$. For $13=8+5$ the rest is $l=5$. We want to see that stool $2l+1$ wins.

Two small facts help. First, one round takes us back to the line before: from $8$ to $15$ children there are $4$ to $7$ left. Secondly, the power of two is even, so $l$ is even when $n$ is even, and odd when $n$ is odd. When the round halves the ring, it halves the power of two and the rest as well, and when $l$ is odd, one child more has gone before.

| | $n$ is even | $n$ is odd |
|---|---|---|
| The rest after one round | $l:2$ | $(l-1):2$ |
| The winner there: double the rest and add one | $l+1$ | $l$ |
| Back to the old stools | $2(l+1)-1=2l+1$ | $2l+1$ |
| Example | $12=8+4$. There are $6=4+2$ left, where $5$ wins, and $2\cdot5-1=9$ | $13=8+5$. There are $6=4+2$ left, where $5$ wins, and $2\cdot5+1=11$ |

In both cases $2l+1$ comes out, as it should. So if a line of the table is right, the next one is right too. And the first line is right, because a child who sits alone stays. From the first line it goes to the second, from the second to the third, and so to each line of the table, however long the table is.

![Figure 6. Each game leads back to a game of half the size. Under the number of children stands the winner. On a line to the left you double the winner and take one away, on a line to the right you double it and add one.](figs/06-en.svg)

This way of giving reasons is called **induction**. It has two parts: a *base case*, where you simply look, and an *induction step*, which hands the claim on from one line to the next. Without the base there is nothing to hand on, and without the step the claim stays in the first line.

::: {.verse}
**From One Stool**

| The game with one is won by One,
|     And that is where it starts.
| A larger game, when one round's done,
|     Has lost its even parts.
|
| What stays is half, and half we know,
|     New numbers tell us where.
| And so the rule has room to grow
|     From one stool standing there.
:::

## A hundred children

A ship had landed, and a hundred children came down the street. Now Oliver wanted the stool, and quickly.

There is a short way, and you see it only when you know the reason. If the number of children is a power of two, each round halves the ring without a rest, and the host comes back to the child with whom he began. So that child stays. With a hundred children you only have to wait until $64$ are left. For this $36$ must go, and these are the children on $2$, $4$, $6$ and so on up to $72$. Now there are $64$, and the next child, whom the host passes, is the one on $73$.

Oliver sat down on $73$. The bell was about to ring. Then he saw a small girl get up and go to the door, because there was still raspberry. He counted, $99=64+35$, moved two stools down to $71$, and stayed until the end.

## When this does not help

If a table starts again and again from the beginning, ask what a single step makes of the problem. If it makes the same problem with a smaller number, you have a recursion, and induction does the rest.

It does not always fit so well. Let the host send away each *third* child. With ten children $3$, $6$ and $9$ go in the first round. He has passed number $10$ and is in the middle of counting when he comes to number $1$. Seven children are left, and seven is not half of ten. The winner is number $4$, and our rule with the powers of two says $5$. Another game needs another recursion.

## The road so far

![Figure 7. From a stool that wins once to the stool that wins each time.](figs/07-en.svg)

Oliver rang the bell for a long time. When he had finished, Talbrisk was sitting at a small table by the window and took his hat off the second chair. "We only count up to fifty," he said, and this time he said it in a low voice. "My guest may begin." Here nobody would leave the room for an ice cream, and nothing would become half as large. You cannot send anybody home from a number. Where do you begin if the beginning shows nothing?

## The mathematical secret

> **Recursion:** a rule that gives the answer for a large case from the answer for a smaller one. It comes from a look at the problem: what does one step leave over?
>
> **The stools:** in a ring of $n$ children each second one goes, and stool $2$ is the first. If $J(n)$ is the stool of the last child, then $J(1)=1$, and for $k\ge1$
>
> $$J(2k)=2J(k)-1,\qquad J(2k+1)=2J(k)+1.$$
>
> Write $n=2^m+l$ with $0\le l<2^m$, so that $2^m$ is the largest power of two that is not larger than $n$. Then $J(n)=2l+1$.
>
> **Induction:** show that a claim is right at the beginning (*base case*). Show that it is right in the next place if it is right up to here (*induction step*). Then it is right everywhere.

In $n=2^m+l$ the letter $m$ says how often the $1$ has been doubled, and $l$ is the number of children who have to go before a power of two is left. For $n=100$ this is $100=2^6+36$, so $m=6$, $l=36$ and $J(100)=73$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Number the games by their size | Oliver on last time's stool | Not to mix up different cases |
| A new line at each 1 | The table in steps | Make a pattern easy to see |
| Recursion | New numbers on the backs | Lead a large case back to a small one |
| Base and step | One line hands the rule to the next | A reason for all cases at once |
| Wait for a power of two | 36 go, and the next one is 73 | A short way, found after the reason |
| A step that does not fit | Each third child, ten become seven | Notice that you need another recursion |

## Think about it

1. Which stool wins with $25$ children? Do it with the recursion and with the short way.
2. For which numbers of children does the last stool of the ring win?
3. Somebody claims: "If the number of children is a power of two, the winner sits on the stool whose number is larger by one than the number of children." Check with $J(2k)=2J(k)-1$ that the induction step works for this claim. What is wrong all the same?

::: {.answers}
**Answers.** 1. $25=16+9$, so $2\cdot9+1=19$. With the recursion: $J(3)=3$, $J(6)=5$, $J(12)=9$, $J(25)=2\cdot9+1=19$. 2. For $1$, $3$, $7$, $15$ and so on, which is one less than a power of two: then $l$ is as large as it can be. 3. If $J(k)=k+1$, then $J(2k)=2(k+1)-1=2k+1$, so the step works. But the base case is false: with one child stool $1$ wins and not stool $2$. The false claim could be handed on from line to line, but there is no line where it begins.
:::

## History notes

**A cave and a lot.** In the first century the historian Josephus was hiding in a cave with other Jewish fighters while the Romans stood outside. They would rather die by each other's hands than be taken, and the order was decided by lot. Josephus tells this himself in his book on the Jewish War. In the end he and one other were left, and he writes that one may call it chance or the providence of God. There is no ring in his report, and no counting of each second or third man.

*Source: [Josephus, The Wars of the Jews, book III, chapter 8](https://www.gutenberg.org/ebooks/2850).*

**How it became a puzzle.** In the year 1612 a book with number puzzles by Claude Gaspard Bachet appeared in France, and the problem that carries the name of Josephus is among them. In the version that W. W. Rouse Ball tells in his book of mathematical recreations there are forty-one men in a ring, and each third one has to die. Then the places $31$ and $16$ are the two that remain to the end. We have played it through with forty-one numbers, and it is so.

*Source: [MacTutor, Claude Gaspard Bachet](https://mathshistory.st-andrews.ac.uk/Biographies/Bachet/) and [W. W. Rouse Ball, Mathematical Recreations and Essays](https://www.gutenberg.org/ebooks/26839).*
