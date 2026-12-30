---
title: The Side of the Square Garden
form: 2
quote: "I have nothing against mathematics. I only ask that something is left over."
by: "The goat behind the ferry house"
---

Behind the ferry house lived a goat with a contract. Fenoth, the ferrywoman, had made it in a weak hour, and it was short: whatever turf is left over belongs to the goat.

Now there were two square beds of turf, each with a side of $10$ metres, and Fenoth wanted one square garden instead. All the turf was to go into it. She would cut it into strips and pieces, as fine as necessary, and lay it out again inside a square fence. For the fence she had a sample from the rope makers. It had come in the crate with the new ferry rope: a thin rope of the same kind, a small copy of the large one, mark for mark. On the large rope the $1$ is at $100$ metres, and on the thin one it is at $10$. One piece of it was to be the first side of the fence, and the other three sides would be measured by this piece. She only needed to know at which mark to cut.

Oliver said that this was easy. The goat, who had heard such things before, lay down in the shade and waited. His share would be counted when the garden was finished.

## What the goat gets

Take $10$ metres as the unit of length. Then each bed has the area $1$, and the garden has to have the area $2$. If its side is $s$, its area is $s\cdot s=s^2$. So the fence needs a side with $s^2=2$.

Oliver began with $1.4$, because the square of it is $1.96$, which is nearly right. They marked out the garden with four pegs, and a piece of four square metres would be left over. The goat was pleased. Then Oliver improved his number and moved the pegs.

| Side of the fence | Area of the garden | Left over for the goat |
|---:|---:|---|
| 1.4 | 1.96 | 4 square metres |
| 1.41 | 1.9881 | 1.19 square metres |
| 1.414 | 1.999396 | about 6 square decimetres, a dinner plate |
| 1.4142 | 1.99996164 | about 38 square centimetres, a biscuit |

![Figure 1. Two beds and one garden. Each better fence leaves less for the goat, and each of these fences leaves something.](figs/01-en.svg)

"One more decimal," said Oliver, "and he starves." But he could have written decimals until winter. A number like $1.4142$ is a fraction, and no fraction has the square $2$. With such numbers there is always something for the goat, however little.

You could be clever and cut each bed along its diagonal. The four triangles fit together to a square, and nothing is left. That gives a garden, but Fenoth had asked for a mark. And with three beds the trick does not work.

But the thin rope had one more mark to offer, and everybody knew it from the large rope. It was the mark at which the bolt had caught. The rope makers had set it because of the twelfth rule of the ferry house, the completeness axiom. Take all the numbers above $0$ whose square is less than $2$. The place $s$ is the first one that none of them has passed: their least upper bound. Is this the side of the garden? It sounds likely. But the rule only says that there is such a place. It does not say a word about $s^2$.

If $s^2=2$ for a number $s$ above $0$, then $s$ is called the **square root** of $2$, and it is written $\sqrt2$. For now this is a name without an owner.

From here on we use one thing several times: a longer fence makes a larger garden. If $c$ is above $0$ and $d$ is larger than $c$, then $d^2$ is larger than $c^2$.

There are three possibilities for $s^2$: it is less than $2$, or more, or equal. The goat hoped for the first.

## If the fence is too short

Take any fence that is too short, and call its side $c$. So $c^2$ is less than $2$, and some turf is left over. Alice said that in this case one can make the fence a little wider and still have some left over. Let us see this with $c=1.4$, where $0.04$ is left.

If you widen the fence by a small length $h$, the garden grows by two strips and a small corner. Each strip has the area $c\cdot h$, and the corner has $h\cdot h$.

![Figure 2. A garden that grows by h on two sides. It gets two strips and one small corner.](figs/02-en.svg)

$$(c+h)^2-c^2=2ch+h^2=(2c+h)\,h$$

How large may $h$ be, so that the turf is enough? The side $c$ is less than $2$, because a side of $2$ or more has a square of $4$ or more. And $h$ will be less than $1$. So $2c+h$ is less than $5$, and the garden grows by less than $5h$. Take a fifth of what is left over for $h$. Here that is $0.04:5=0.008$. The new fence has the side $1.408$, and

$$1.408^2=1.982464<2.$$

It works, and it always works in the same way: a fifth of the rest, five times taken, is the rest, and the garden grows by less than that.

But look at what we have done. The number $1.408$ has a square below $2$, and it lies beyond $1.4$. So $1.4$ has been passed by one of these numbers. In the same way each $c$ with $c^2<2$ gets passed. But our mark $s$ is passed by none of them. So $s$ is not such a $c$, and $s^2$ is not less than $2$.

The goat lifted his head.

## If the fence is too long

Now take a fence that is too long. Its side $c$ has $c^2$ more than $2$, so turf is missing, and some earth stays bare. We need only look at sides up to $2$, for our $s$ is not beyond $2$. Take $c=1.5$. The area is $2.25$, and $0.25$ is missing. This time make the fence shorter by $h$. The garden loses two strips of the area $c\cdot h$, which overlap in the corner, and so it loses less than $2ch$. Since $c$ is at most $2$, this is at most $4h$.

![Figure 3. A garden that shrinks by h on two sides. The two strips overlap in the corner, so less than 2ch is lost.](figs/03-en.svg)

Take a quarter of what is missing for $h$. Here that is $0.25:4=0.0625$. The new fence has the side $1.4375$, and its square is about $2.066$, still more than $2$. A number beyond $1.4375$ has a still larger square. So no number with a square below $2$ passes $1.4375$. But then $1.5$ is not the *first* place that they do not pass. There is an earlier one.

In the same way there is an earlier place for each $c$ with $c^2>2$. But our $s$ is the first. So $s^2$ is not more than $2$.

Not less and not more: then only one possibility is left.

$$s^2=2$$

Each half of the least upper bound has done its work. "Nobody passes it" rules out a fence that is too short. "It is the first one" rules out a fence that is too long.

They cut the thin rope at this mark and set the fence. They laid the turf, and there was not a blade too much and not a gap to be seen.

Oliver walked round the garden twice. The mark on the thin rope is the mark on the large one, he said, only ten times smaller. So the place where the bolt had caught has the square $2$, and that is the place of the gate. It was no longer a maybe.

The goat's share came to nothing. How he bore it is told by a witness.

::: {.verse}
**What Was Left for the Goat**

| On Monday there was grass to spare,
| A salad for him, over there.
| On Tuesday someone moved a post:
| A slice, not thicker than his toast.
| On Wednesday they were more exact.
| One blade remained, and that was cracked.
| On Thursday Alice did a sum,
| And after that there was no crumb.
|
| He looked at her. He looked at me.
| He thought it over. Meanwhile we
| Had left the proof upon a chair.
| On Friday it was no more there.
:::

![Figure 4. The curve of the squares. The numbers whose square is below 2 end at one place, and there the curve is at the height 2.](figs/04-en.svg)

## Three beds, and a box of tea

Fortunately the proof can be written down again, and the second time one sees that it did not need the $2$. Three beds need a side whose square is $3$. Take the numbers whose square is below $3$, go to the first place that none of them passes, and show with strips that the square there can be neither too small nor too large. It works for any number $x$ above $0$.

It works for boxes, too. Fenoth had a tea chest in the shape of a cube, and she wanted a cube that holds twice as much. A side twice as long would hold eight times as much. She needs a side with $s\cdot s\cdot s=s^3=2$. If a cube with the side $c$ grows by $h$, it gets three slabs, three rods and one small dice, together $3c^2h+3ch^2+h^3$. For $c$ up to $2$ and $h$ below $1$ this is less than $12h+6h+h=19h$. So take a nineteenth of the rest instead of a fifth, and the first half of the proof goes through as before. For a cube that is too large, a twelfth of what is missing does it.

![Figure 5. A cube that grows by h gets three slabs, three rods and one dice.](figs/05-en.svg)

So there is a **cube root** of $2$, about $1.26$, and for each whole number $n$ from $1$ on there is an **$n$-th root**. The piano needs the twelfth one. From one key to the next, a tuner lets the frequency grow by the same factor each time, and after twelve keys it must have doubled. The factor is the number whose twelfth power is $2$, about $1.0595$.

Could there be two different roots of the same number? Two gardens with different sides have different areas, for the longer fence has the larger garden. So there is just one above $0$. The number $-\sqrt2$ has the square $2$ as well, but nobody sells a fence of that length, and the sign $\sqrt2$ always means the one above $0$.

And is a root always smaller than its number? Oliver thought so, because $\sqrt9=3$ and $\sqrt4=2$. Test it with a quarter of a bed.

| The number | 4 | 2 | 1 | 1/4 | 0.01 |
|---|---:|---:|---:|---:|---:|
| Its square root | 2 | about 1.414 | 1 | 1/2 | 0.1 |

A square with the area $\frac14$ has the side $\frac12$, and that is more. For a number between $0$ and $1$ the root is larger than the number.

![Figure 6. From each number an arrow leads to its square root. All arrows point towards 1.](figs/06-en.svg)

## Where is it?

Fenoth still held the scissors. She had cut at the mark because the mark was there. But a friend at the third landing wanted a garden of the same kind, and one cannot send a mark by post. "How many metres is it?" she asked. The proof was silent. It says that the number exists, and it does not give a single digit.

For digits there is a plain method, called **halving**. The side is between $1$ and $2$, because $1^2<2$ and $2^2>2$. Try the middle, $1.5$. Its square is more than $2$, so the side is between $1$ and $1.5$. Try the middle again.

| Step | Too short | Too long | Distance |
|---:|---:|---:|---:|
| 0 | 1 | 2 | 1 |
| 1 | 1 | 1.5 | 1/2 |
| 2 | 1.25 | 1.5 | 1/4 |
| 3 | 1.375 | 1.5 | 1/8 |
| 7 | about 1.4141 | about 1.4219 | 1/128 |

![Figure 7. Halving. In each row the side of the garden lies in the thick piece, and the next piece is half as long.](figs/07-en.svg)

After ten steps the two ends are less than a centimetre apart in the real garden, and after twenty steps less than a hundredth of a millimetre. No goat can live on that. The proof and the halving are good for different things. The proof tells you that there is something to look for, and the halving finds as many digits as you have patience.

## The road so far

![Figure 8. From leftover turf to a root for each number.](figs/08-en.svg)

The letter to the third landing said "14.142 metres, and a goat, if you have one". Before it was closed, Alice added a few lines for the friend, who was said to like things settled:

::: {.verse}
**Neither, Nor**

| Too small, and someone gets ahead.
| Too big, and you will find
| An earlier place will do instead,
| With all of them behind.
|
| So neither small nor big remains,
| And what is left is true.
| It took two beds, a goat, two brains
| To find the root of two.
:::

Alice kept looking at the picture of the halving. Each piece lies inside the one before, and each is half as long. We knew beforehand that $\sqrt2$ is in all of them. But suppose that somebody gives you such pieces, one inside the other without an end, and does not tell you what they are closing in on. Is there always something in all of them?

## The mathematical secret

> **Theorem.** Let $x>0$ be a real number and $n\ge1$ a whole number. Then there is exactly one real number $y>0$ with $y^n=x$. It is called the **$n$-th root** of $x$ and is written $\sqrt[n]{x}$, and for $n=2$ simply $\sqrt x$.
>
> **Where it is.** $y=\sup A$, where $A$ is the set of all $t>0$ with $t^n<x$.
>
> **Why.** If $y^n<x$, then $(y+h)^n<x$ for some small $h>0$, so $y$ is not an upper bound of $A$. If $y^n>x$, then for some small $h>0$ the number $y-h$ is also an upper bound of $A$, so $y$ is not the least one. Therefore $y^n=x$.
>
> **Halving.** If $a^n<x\le b^n$ with $0\le a<b$, let $m=\frac{a+b}2$. Keep $[m,b]$ if $m^n<x$, and $[a,m]$ if not. After $k$ steps the root is known up to $\frac{b-a}{2^k}$.

How to read the signs: $y^n$ is $y\cdot y\cdots y$ with $n$ factors. $[a,b]$ is the piece of the line from $a$ to $b$ with both ends. The sign $\sup$ means the least upper bound.

The strips, slabs and rods are all in one inequality. For $0\le a<b$ we have

$$b^n-a^n\le n\,b^{n-1}(b-a).$$

It says that a power grows by at most $n\,b^{n-1}$ times as much as its side. For $n=2$ it is $b^2-a^2=(b+a)(b-a)\le2b(b-a)$, the two strips. For $n=3$ the bracket is $b^2+ba+a^2$, which has three terms, and none is larger than $b^2$. In general the bracket has the $n$ terms $b^{n-1}$, $b^{n-2}a$ and so on down to $a^{n-1}$, and none of them is larger than $b^{n-1}$. To use the axiom one must also know that $A$ is not empty and has an upper bound. It contains $\frac{x}{1+x}$, and it does not pass $1+x$.

So $\sqrt2$ is a real number, and it is not a fraction. The real numbers have more in them than the fractions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\sqrt2=\sup A$ | The first fence that is not too short | Prove that the root exists |
| Too small is impossible | Wider by a fifth of the rest, and still turf left | Use "nobody passes it" |
| Too large is impossible | Shorter by a quarter of what is missing | Use "it is the first one" |
| Roots below $1$ | A quarter of a bed has half a side | Not to trust "smaller" |
| Halving | Pieces in pieces | Get digits |

## Think about it

1. A garden has the side $1.2$, and the area should be $1.5$. How much is left over? Widen the fence by a fifth of the rest and check that it is still too short.
2. Do two steps of the halving for $\sqrt3$, starting with $1$ and $2$.
3. For which numbers $x\ge0$ is $\sqrt x$ equal to $x$?

::: {.answers}
**Answers.** 1. $1.2^2=1.44$, so $0.06$ is left. A fifth of it is $0.012$, and $1.212^2=1.468944$, which is less than $1.5$. 2. $1.5^2=2.25<3$, so keep $1.5$ and $2$. Then $1.75^2=3.0625>3$, so keep $1.5$ and $1.75$. 3. For $0$ and $1$ only. If $x>0$ and $\sqrt x=x$, then $x=x^2$, and dividing by $x$ gives $x=1$.
:::

## History notes

**No number is absurd.** The root of eight used to have a bad name. In 1585 Simon Stevin complained in his book L'Arithmétique that authors call such numbers "absurd, irrational, irregular, inexplicable or surds". He set four theses against this. The third says "That any given root is a number", and the fourth begins "That there are no absurd" and goes through the whole list again. In his time people treated different kinds of numbers separately, and he wanted one kind for all of them: a number. He did not prove that the root is there. That needs a rule for the end of a set, and nobody wrote one down for another two hundred years. But he was sure that the fence could be cut.

*Source: J. J. O'Connor and E. F. Robertson, "The real numbers: Pythagoras to Stevin", MacTutor History of Mathematics Archive.*
