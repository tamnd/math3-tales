---
title: The Floor with One Tile Missing
form: 2
quote: "I have decided where the lamp is to stand. I have decided it eleven times."
by: "The keeper of the lamps"
---

Oliver had counted the blocks of the staircase three times, and he had three answers. There is one block at step $1$, there are two at step $2$ and three at step $3$, and so on up to step $100$. At some point he always sneezed. "Then we must count again," he said, and looked up at the cliff without joy.

Alice had stayed in the keeper's kitchen, with a bowl of sugar cubes. She built a small staircase from step $1$ to step $5$, and then a second one just like it. She turned the second one upside down and pushed it against the first.

![Figure 1. Two staircases up to step 5. Together they are a wall without a gap.](figs/01-en.svg)

The two fit. Where the first staircase has one cube, the second has five, where the first has two, the second has four, and each column is six cubes high. The wall is $5$ wide and $6$ high, which makes $30$ cubes, and one staircase is half of it, $15$. For the cliff the wall is $100$ wide and $101$ high. So the staircase has $100\cdot101/2=5050$ blocks, and nobody has to sneeze.

::: {.verse}
**The Staircase Upside Down**

| One staircase has a jagged edge,
|     And counting makes you frown.
| So take a second, just the same,
|     And turn it upside down.
|
| The jagged edges make a wall
|     With neither gap nor crack.
| Take wide times high and cut in half:
|     You have one staircase back.
:::

With a staircase up to step $n$ the wall is $n$ wide and $n+1$ high. The claim is then $1+2+\dots+n=\frac{n(n+1)}2$.

## Only what is new

A picture as good as this one is not always at hand. But there is another way to be sure. The staircase in the cliff has a lamp on each step, and when a lamp is warm, its brass arm lights the next one. So the whole row burns if two things are certain: the first lamp burns, and *if* a lamp burns, so does the next. A proof of this kind is a proof by **induction**.

On step $n$ we hang the claim for a staircase up to step $n$. Up to step $1$ there is one block, and $\frac{1\cdot2}2=1$. The first lamp burns.

For the arm, let us suppose that the claim is right up to step $5$, with $15$ blocks. Must we count the staircase up to step $6$ from the start? No, there is just one new column, with six blocks, and $15+6=21$. The claim promises $\frac{6\cdot7}2=21$ too.

![Figure 2. From step 5 to step 6. The pale blocks are counted already, and only the new column is added.](figs/02-en.svg)

It goes like this from any step $k$. *If* the staircase up to $k$ has $\frac{k(k+1)}2$ blocks, then the new column brings $k+1$ more, and

$$\frac{k(k+1)}2+(k+1)=\frac{k(k+1)+2(k+1)}2=\frac{(k+1)(k+2)}2.$$

This is what the claim says for step $k+1$. So the arm works at every step, and all the lamps burn. In the sum the old part was not touched. The hypothesis, the "if" part, has taken care of it, and the work was only in what is new.

Professor Abel wrote the pattern on the kitchen wall, in four lines.

1. Say the claim for a number $n$, and say from which number on.
2. Test it at the first number.
3. Write down what you may use, the claim for $k$, and what you need, the claim for $k+1$.
4. Get from the one to the other, and say where you have used the claim for $k$.

If line 4 never uses the claim for $k$, either induction was not needed, or something is wrong. They tried the pattern on a sum of doublings.

1. From $n=0$ on, $1+2+4+\dots+2^n=2^{n+1}-1$.
2. At $n=0$ the sum is only $1$, and $2^1-1=1$.
3. We may use $1+2+\dots+2^k=2^{k+1}-1$. We need $2^{k+2}-1$ for the sum that goes one number further.
4. What is new is the number $2^{k+1}$. So the longer sum is $(2^{k+1}-1)+2^{k+1}$. Two times $2^{k+1}$ is $2^{k+2}$, and that leaves $2^{k+2}-1$.

With numbers: $1+2+4+8=15$, the new number is $16$, and $15+16=31=32-1$. Two more claims go the same way.

| Claim, and from where on | First lamp | What is new | Why it fits |
|---|---|---|---|
| From $n=1$ on, the first $n$ odd numbers add up to $n^2$ | $1=1^2$ | the next odd number; after $2k-1$ this is $2k+1$ | $k^2+2k+1=(k+1)^2$ |
| From $n=0$ on, $4^n-1$ is a multiple of $3$ | $4^0-1=1-1=0=3\cdot0$ | $4^{k+1}$ is $4^k$ and $3\cdot4^k$ more | $4^{k+1}-1=(4^k-1)+3\cdot4^k$, and both parts are multiples of $3$ |

The first of them can also be seen. An odd number of small squares makes an L that fits round a square and turns it into the next one.

![Figure 3. The first five odd numbers as L shapes: 1, 3, 5, 7 and 9 small squares make a square of 5 by 5.](figs/03-en.svg)

## All hats have the same colour

Now Oliver wanted to prove something of his own. *In each heap of hats all the hats have the same colour.* In a heap of one hat this is true, so the first lamp burns. Suppose that it is true for heaps of $k$ hats, and take a heap of $k+1$. Put the first hat aside. The others are $k$ hats, so they have one colour. Put the first hat back and the last one aside. Again there are $k$ hats of one colour. The hats in the middle were there both times, so the first and the last hat have the colour of the middle ones, and all are the same.

On the hook hung the keeper's brown hat, and beside it Oliver's blue one. One of the lines above must be false. Which one?

The lines speak of the hats in the middle. In a heap of three there is one, and the reason is good. In a heap of two hats there is none. Without the first hat only the last is left, without the last only the first, and nothing joins the two.

![Figure 4. By the supposition each marked heap has one colour. With three hats the middle one is in both heaps, so all have its colour. With two hats no hat is in both heaps, and they can be brown and blue.](figs/04-en.svg)

So the arm from lamp $1$ to lamp $2$ is broken, and all the arms after it are in order. This is enough to leave everything dark from $2$ on. The step must hold for every $k$ from the first lamp on, and it is the smallest $k$ that one should try.

## The floor that is never the same

High up in the staircase there is a landing with a floor of $8$ by $8$ squares. On one of the squares a lamp post shall stand. The other $63$ were to be covered with tiles, and the keeper had only one kind: L-tiles, each made of three squares. He had $21$ of them, and $3\cdot21=63$.

He had also decided where the lamp should stand. In the evening he decided it again, and it was another square.

That the number fits does not mean that the tiles fit. Oliver tried it with the lamp in one place. In the end three squares were left, each in a different corner of the floor, and he held a tile for which there was no room. After that the keeper came by and had changed his mind.

![Figure 5. The landing, the post, and one L-tile. The post may stand on any of the 64 squares.](figs/05-en.svg)

Trying is no help: there are $64$ places for the post. Alice began with a floor so small that nothing can go wrong. On a floor of $2$ by $2$ with a post three squares are left, and they form an L. One tile, and it is done, wherever the post is.

Next, a floor of $4$ by $4$. She cut it into four quarters of $2$ by $2$. In one of them stands the post, so this quarter is already a small floor with one square missing. The other three are whole. How can one square be missing from each of them too? *Think for a moment before you look at the picture.*

![Figure 6. One L-tile round the middle takes one square from each of the three whole quarters. Now one square is missing in all four.](figs/06-en.svg)

One tile is laid round the middle, so that it covers one square of each whole quarter. Then there are four floors of $2$ by $2$, each with one square missing, and we know how to do those. This makes $1+4\cdot1=5$ tiles.

The floor of $8$ by $8$ is cut in the same way into four quarters of $4$ by $4$. One tile goes round the middle, and each quarter is a floor that we can do with $5$ tiles. Together that is $1+4\cdot5=21$. This is the arm: *if* one can do each floor whose side is $2^k$, with the missing square anywhere, then one can do each floor with twice this side. The sides are $2$, $4$, $8$, $16$ and so on, the powers of $2$, because we always double, starting with $2$. About a floor with side $6$ or $10$ this proof says nothing.

| Side of the floor | Squares to cover | Tiles |
|---:|---:|---:|
| $2$ | $4-1=3$ | $1$ |
| $4$ | $16-1=15$ | $1+4\cdot1=5$ |
| $8$ | $64-1=63$ | $1+4\cdot5=21$ |
| $16$ | $256-1=255$ | $1+4\cdot21=85$ |

![Figure 7. The whole landing with its 21 tiles, laid by the rule. The darkest tile was laid first.](figs/07-en.svg)

## Promise more

At the beginning Oliver had wanted to promise less. He would only say that it works if the post stands in the middle, on one of the four squares there. That sounds easier. But look at the quarters after the first cut. In each of them the missing square is in a corner, and about corners his promise says nothing, so he would have nothing to use.

Alice had promised it for *every* place. So she could use it for a missing square in a corner too. In induction a larger claim can be the easier one, because the claim for $k$ is what one works with.

## The road so far

![Figure 8. What rests on what. Two of the ideas of this tale are about the step, and one is about the claim.](figs/08-en.svg)

::: {.verse}
**Any Square**

| The keeper wants the lamp post here,
|     And then he wants it there.
| We cut the floor in four each time
|     And leave him any square.
|
| One tile laid at the crossing point
|     Takes one from three, and then
| Each quarter has its own free square,
|     And we begin again.
:::

There were not quite enough tiles after all, because Oliver had sat on one. The keeper wrote a letter to the tile maker. The postage was $23$ pence, and in his drawer lay a heap of stamps, of four pence and of five pence and of nothing else. Can one pay $23$ with those? And which amounts can one never pay?

## The mathematical secret

> **How to write a proof by induction.** Say $P(n)$ and the first number $m$. Show $P(m)$. Then take any $k\ge m$, suppose $P(k)$, and show $P(k+1)$ from it. Then $P(n)$ holds for all $n\ge m$.
>
> **Three sums.** For each whole number $n\ge1$
> $$\begin{gathered}1+2+3+\dots+n=\frac{n(n+1)}2,\\ 1+3+5+\dots+(2n-1)=n^2,\\ 1+2+4+\dots+2^n=2^{n+1}-1.\end{gathered}$$
>
> **The floor.** For each $n\ge1$ a floor of $2^n$ by $2^n$ squares from which any one square is missing can be covered with L-tiles of three squares. It takes $\frac{4^n-1}3$ of them.

The dots mean "and so on in the same way". $2n-1$ is the odd number with the number $n$: for $n=1$ it is $1$, for $n=5$ it is $9$. $4^n$ is the number of squares of the whole floor, because $2^n\cdot2^n=4^n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two staircases | A wall of $n$ by $n+1$ | The sum of the numbers from $1$ to $n$ |
| Only what is new | One more column of blocks | The step uses the old result and does not repeat it |
| Four lines | The pattern on the kitchen wall | A proof that others can check |
| Try the smallest step | Two hats without a middle one | It finds an arm that is broken |
| One tile round the middle | Four quarters, each with one square missing | One large problem becomes four small ones of the same kind |
| Promise more | The post on any square | A stronger claim gives a stronger hypothesis |

## Think about it

1. How many tiles does a floor of $32$ by $32$ with one missing square need? Use the last line of the table.
2. Show by induction that $(1+x)^n$ is at least $1+nx$, if $x$ is a number with $1+x\ge0$. Where do you need $1+x\ge0$?
3. For each $n\ge1$, let the claim be $1+2+\dots+n=\frac{n(n+1)}2+7$. Test the arm and the first lamp. What do you notice?

::: {.answers}
**Answers.** 1. It is cut into four floors of $16$ by $16$, and one tile lies round the middle: $1+4\cdot85=341$. 2. For $n=0$ both sides are $1$. In the step one multiplies by $1+x$, and the "at least" stays, because $1+x$ is not negative. So $(1+x)^{k+1}$ is at least $(1+kx)(1+x)=1+(k+1)x+kx^2$, and $kx^2$ is not negative. For $x=-3$ and $n=5$ the claim is false: $-32$ is less than $-14$. 3. The arm works: on both sides $k+1$ is added, and the $7$ stays. But the first lamp is dark, because $1$ is not $8$. A good arm alone proves nothing.
:::

## History notes

**The monk and the odd numbers.** Francesco Maurolico was a mathematician in Sicily and, from 1550 on, a Benedictine. In 1557 he wrote two books on arithmetic, which were printed later, and in the first of them he goes from one numbered statement to the next. Number XIII says that a square number plus the odd number that comes after it makes the next square. Number XV says that the first $n$ odd numbers together make the square number of $n$. He tests a few cases, and then he uses number XIII to go from each case to the next. This has been called the first real proof by induction. The odd number that he adds in each step is one of our L shapes.

*Source: J. J. O'Connor and E. F. Robertson, "Francesco Maurolico", MacTutor History of Mathematics Archive.*

**Their care and feeding.** Solomon Golomb liked puzzles, and one of them was about dominoes on a checkerboard. A domino covers two squares. What if a piece covers three squares, or four, or five? He called such pieces polyominoes. In November 1953 he gave a talk about them at the Harvard Mathematics Club, and then he wrote his first research paper on them. Later he said that he had found himself "irrevocably committed to their care and feeding". The pieces of four squares inspired the game Tetris. The keeper's L-tile is one of the pieces of three.

*Source: Stephen Wolfram, "Solomon Golomb (1932-2016)", 25 May 2016, writings.stephenwolfram.com.*
