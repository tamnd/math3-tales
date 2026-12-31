---
title: The Workshop on the Quay
form: 2
quote: The wheel may be pushed by anyone. Ships that come of it must be put back before nine in the evening.
by: Notice on the door of the ferry hut
---

On Monday the ferryman hung the wheel lower, so that everybody could reach it, and went over to the other shore. In the hut one could still hear every word of his. On the table in the hut lay the two sheets from Sunday, a strip of paper, a ruler and a cup. The three experiments may be done in any order. Each one begins with a guess.

## The laboratory

### 1. Two sheets

Each sheet holds 32 rehearsed lamp ships, in the order in which they came. One is from the wheel, pushed 32 times. The other one the boy with the scrubbing brush made up in his head. You need a pencil.

![Figure 1. Two sheets with 32 arrivals each. One of them never saw the wheel.](figs/02-en.svg)

**Which one is made up?** Oliver tried the curve first. On both sheets 8 ships came at 4.10 on the dot, just a quarter. He laid the curves over the true one. For the first sheet the largest gap was 0.05, for the second one 0.08. So, he said, it is the second. Do you agree?

Alice did not. A curve only says how the times are spread, and it forgets the order. So before she looked, she wrote down what she would count. Always four ships make a row. In how many rows is *exactly one* ship on the dot?

If the wheel does not remember its pushes, one can calculate it. One of the four ships must be the punctual one, with the chance $\tfrac14$, and the other three must not, with $\tfrac34$ each. There are four places for it:

$$4\cdot\tfrac14\cdot\left(\tfrac34\right)^3=\tfrac{27}{64}\approx0.42$$

So of 8 rows one expects between 3 and 4 of this kind. Count now, and then read on.

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| First sheet, ships at 4.10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Second sheet, ships at 4.10 | 0 | 3 | 0 | 1 | 0 | 2 | 1 | 1 |

The first sheet has exactly one in each of the 8 rows. The wheel does this with the chance $\left(\tfrac{27}{64}\right)^8$, about 1 in 1,000. That is no proof, but the boy went red up to his ears. He knew that one ship in four is on the dot, and so he had given one to each four. The wheel does not remember what it gave before. In the second row it gave three punctual ships one after the other, and then none among the next seven.

### 2. Which rule makes this heap?

The next one needs the wheel, but not the lamp ship. One pushes, reads a number $u$, applies a rule to it and lays a pea at the result, between 0 and 1. After many pushes the peas make a heap. Here are four rules. The first two need one push, the others need two, $u$ and $v$.

1. $u\cdot u$
2. $\sqrt u$
3. the middle between $u$ and $v$
4. the larger one of $u$ and $v$

::: {.play #pea-heap}
![](figs/01-en.svg)

**Which rule makes a heap that climbs evenly from left to right, like the line in the picture?** Choose before you push. Is there only one?

On paper it goes like this. Draw ten boxes from 0 to 1. Take ten slips with the numbers 0.05, 0.15 and so on up to 0.95, and put them in a cup. Draw one, or two with the first one put back in between, use your rule and make a dot above the box. A number on the border of two boxes goes to the right one. Thirty dots show the shape.
:::

Here are the results. Read them only after your guess.

![Figure 2. The four heaps after very many pushes. The dashed line is the slope that was wanted.](figs/05-en.svg)

The last two columns say how likely the lowest and the highest of the ten boxes is.

| Rule | Chance of at most $x$ | Lowest box | Highest box |
|---|---|---:|---:|
| $u\cdot u$ | $\sqrt x$ | 0.32 | 0.05 |
| $\sqrt u$ | $x^2$ | 0.01 | 0.19 |
| middle of $u$ and $v$ | $2x^2$ up to $\tfrac12$, then $1-2(1-x)^2$ | 0.02 | 0.02 |
| the larger one | $x^2$ | 0.01 | 0.19 |

The even slope begins at 0 and is a triangle over the way from 0 to 1. Its area must be 1, so its height at the end is 2, and the thickness at $x$ is $2x$. Up to $x$ lies a smaller triangle, $x$ wide and $2x$ high, with the area $x^2$. This is the curve $F$. Read backwards, it gives $\sqrt u$, as in tale 3.7.

But the fourth rule makes the same heap. The larger number is at most $x$ if *both* are, and for two independent pushes this has the chance $x\cdot x$.

The first rule is the salt fee, thick at the left. The third one makes a roof. All pairs $u$, $v$ fill a square with the side 1, and equal areas are equally likely. For $x$ up to $\tfrac12$, the middle is at most $x$ if $u+v$ is at most $2x$. This cuts off a corner of the square, a triangle with two sides of the length $2x$ and the area $2x^2$. For $x$ over $\tfrac12$ one takes away the opposite corner.

### 3. The strip in the kitchen

Cut a strip of paper 20 centimetres long. Put 20 slips with the numbers 1 to 20 into a cup. Draw one and take away a half: the slip with the number 7 means the place 6.5 centimetres from the left end. There you fold the strip. Measure the shorter piece and the longer one, put the slip back, and do it 20 times.

What part of the longer piece is the shorter one? Guess a number so that about half of your folds give a larger part, and the other half a smaller one.

![Figure 3. If the fold lies in the blue middle, the shorter piece is at least a third of the longer one.](figs/03-en.svg)

| Shorter piece, as a part of the longer one | at most 1/3 | at most 1/2 | at most 1 |
|---|---:|---:|---:|
| Chance | 1/2 | 2/3 | 1 |

The median is one third. The safe way of tale 3.6 shows it. Let the strip have the length 1 and the shorter piece the length $s$. It lies evenly between 0 and $\tfrac12$, so at most $s$ has the chance $2s$. The longer piece has the length $1-s$, and the part is $\tfrac s{1-s}$. When is this at most $r$? Multiply by $1-s$ and collect what has an $s$:

$$s\le r-rs,\qquad s(1+r)\le r,\qquad s\le\frac r{1+r}$$

So the chance is $\tfrac{2r}{1+r}$, and for $r=\tfrac13$ this is $\tfrac{2/3}{4/3}=\tfrac12$. Of your 20 slips, 10 give more than a third: the numbers 6 to 15.

## Puzzles

1. Which of these are distribution functions? (a) 0 up to $x=0$, then $x^2$ up to 1, then 1. (b) 0 for $x\le0$ and 1 for $x>0$. (c) 0 for $x<0$, then $\tfrac{1+x}3$ for $0\le x<1$, then 1.
2. A density is $c\,x^2$ from 0 to 2 and 0 elsewhere. What is $c$? What is the chance of more than 1, and where is the median? The area under $x^2$ from 0 to $x$ is $\tfrac{x^3}3$.
3. At $k=1,2,3,\ldots$ stand bars with the heights $\tfrac c{k(k+1)}$. What is $c$? How likely is at least $n$? Use $\tfrac1{k(k+1)}=\tfrac1k-\tfrac1{k+1}$.
4. A fair die shows $X$. Which bars does the distance $|X-3|$ have?
5. You push the wheel ten times. How likely is it that the largest number is over 0.9? And that the smallest is over 0.1?
6. A fair coin gives $X=0$ or $X=1$. Which values does $F(X)$ take? Is it a fair number between 0 and 1?
7. On Sundays each of the eight ticket holders comes with the chance $\tfrac12$, independent of the others. How many cushions must the ferryman have so that they are enough with a chance of at least 0.9? Of the 256 Sunday stories, 163 have at most 4 passengers, 56 have 5 and 28 have 6.
8. Let $X$ be the delay of the mail boat. Do $X$ and $-X$ have the same distribution? How likely is it that they are equal?
9. How many jumps larger than $\tfrac1{10}$ can a distribution function have? And how many larger than $\tfrac1{100}$?

::: {.answers}
**Answers.**

1. (a) and (c). In (b) the value at 0 is the lower one, and the curve is not continuous from the right there. (c) jumps by $\tfrac13$ at 0 and by $\tfrac13$ at 1, and that is allowed.
2. The area is $c\cdot\tfrac83$, so $c=\tfrac38$. Then $F(x)=\tfrac{x^3}8$ for $x$ from 0 to 2. More than 1 has the chance $\tfrac78$. The median is the number with $x^3=4$, about 1.59.
3. The first $n$ differences add up to $1-\tfrac1{n+1}$, because the rest cancels. This goes to 1, so $c=1$. At least $n$ means not at most $n-1$, so the chance is $\tfrac1n$.
4. The numbers 1 to 6 have the distances 2, 1, 0, 1, 2, 3. So the bars are $\tfrac16$ at 0, $\tfrac26$ at 1, $\tfrac26$ at 2 and $\tfrac16$ at 3.
5. The largest is at most 0.9 if all ten are, and this has the chance $0{.}9^{10}\approx0.35$. So it is over 0.9 with the chance 0.65. The smallest is over 0.1 if all ten are, again about 0.35.
6. $F(0)=\tfrac12$ and $F(1)=1$, each with the chance $\tfrac12$. It is not fair, because a fair number has no such lumps. $F$ has jumps, and then the way back to the wheel fails.
7. Six. Five are enough with the chance $\tfrac{219}{256}\approx0.86$, six with $\tfrac{247}{256}\approx0.96$. Six is the 0.9 quantile.
8. Yes, because its density $\tfrac32-6x^2$ is the same on the left and on the right. They are equal only for $X=0$, and that has the chance 0.
9. At most nine, because ten of them would add up to more than 1. In the same way there are at most 99 jumps larger than $\tfrac1{100}$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How does a story become a number? | By a rule. "At most $x$" must be something one can ask about (3.1) | The rule is fixed, only the story is random |
| What is left if one forgets the stories? | The distribution: how much chance lies where (3.2) | Same distribution does not mean same number |
| What holds all of it in one line? | $F(x)=\mathbb P(X\le x)$ (3.3) | At a jump, "before" and "by" differ |
| What if there are only single values? | Bars, added one by one (3.4) | There may be infinitely many |
| What if no single value has a chance? | Often there is a density, and a chance is an area (3.5) | The height is no chance and can be over 1. Cantor's curve has no density |
| What does a calculation do to it? | Ask $F$ again: which $x$ give at most $y$? (3.6) | Do not forget the stretching and the second way back |
| How does one make such a number? | $F^{-1}(U)$, one fair number, read backwards (3.7) | For a second number, push the wheel again |

::: {.verse}
**What the Quay Knows**

| A tale goes in, and a number comes out,
| And nobody asks what the tale was about.
| The curve counts the ships that are in by and by:
| At the left it lies low, at the right it stands high.
|
| It leaps at the minute that many ships keep,
| And where jam is thick, there the curve will be steep.
| Then push the old wheel, read the curve from the side,
| And a ship that was nowhere comes in with the tide.
:::

## The next door

In the evening the ferryman came back with a letter from the harbour master. The harbour wanted to buy the noon ferry from him. So far each passenger pays him one coin, and at noon nobody knows if that makes 0, 1, 2 or 3. In future he shall get the same sum each noon, whoever comes, and the coins go to the harbour. "HOW MUCH?" the ferryman asked, and out on the water a buoy moved.

"One," said Oliver, because one passenger is as likely as any other number. Alice said that two is exactly as likely. The median did not help them either, because each number from 1 to 2 is one. With 1 the harbour seemed to be too lucky, and with 2 the ferryman.

![Figure 4. The bars of the noon ferry, and a sum that is still missing.](figs/04-en.svg)

A number that nobody knows yet can have many values, each with its chance. If one must name one price for it, which one?
