---
title: The Contest of the Two Calculators
form: 2
quote: "I am nothing already. Please go and subtract from somebody else."
by: "A nought in the engineer's table"
---

Oliver thought that twice as much work took twice as long, and he was a generous boy. So he offered Alice exactly twice the time.

The professor had prepared two piles of equations for them. Oliver's pile had ten equations with ten unknowns. Alice's pile had twenty equations with twenty unknowns. In every place there was a number, and none of the numbers was friendly. In those days a **calculator** was a person who calculated, and each of the two got a sharp pencil and a plate of biscuits.

The rules were quickly made. One **step** is one addition, one subtraction, one multiplication or one division. Each of them does ten steps in a minute. When Oliver is ready, the clock is read. Alice wins if she needs no more than twice as long.

## Counting before calculating

Alice did not begin at once. She counted first, and she began with a very small pile: two equations with two unknowns.

To make one nought she needs one division, which gives the multiplier. Then come one multiplication and one subtraction for the next number in the row, and the same again for the right side. That is $5$ steps. Back substitution takes $4$ more. In total this is $9$.

With three equations it is $28$. For the first unknown there are now two rows to clean, and each of the rows is longer. One more equation had already tripled the work.

| Equations | Elimination | Back substitution | Together | At 10 steps a minute |
|---:|---:|---:|---:|---|
| 2 | 5 | 4 | 9 | not quite a minute |
| 3 | 19 | 9 | 28 | about 3 minutes |
| 10 | 705 | 100 | 805 | 80 and a half minutes |
| 20 | 5,510 | 400 | 5,910 | 9 hours and 51 minutes |

![Figure 1. The steps for 10 and for 20 equations. The narrow part at the end of each bar is the back substitution.](figs/01-en.svg)

Alice looked at the last line, and then she looked at the biscuits. Twice Oliver's time was $161$ minutes. She would need almost ten hours.

## The tower of tiles

Why does it grow so fast? The professor had no blackboard with him, but the kitchen had a box of tiles.

With ten equations, the first pivot changes all the rows below it, and in each of them all the numbers to the right. That is a square of nine by nine numbers. So he laid a square of $9\times9$ tiles. The second pivot has one row less and one column less, so a square of $8\times8$ tiles came on top. Then came $7\times7$, and so on, up to a single tile. The work of the elimination is a tower.

![Figure 2. Each pivot changes a square of numbers, and each square is smaller than the one before. Together they are a tower.](figs/02-en.svg)

If the tower is large and we do not mind the small stairs, it is a pyramid. We borrow one fact from geometry without a proof: a pyramid fills one third of the box with the same base and the same height. The box is $n$ long, $n$ wide and $n$ high, so it holds $n^3=n\cdot n\cdot n$ tiles, and the tower has about $\tfrac13n^3$. Every tile costs two steps, one multiplication and one subtraction. Therefore elimination needs about

$$\tfrac23\,n^3\ \text{steps}.$$

What we have left out are the divisions, the right side and the back substitution. All of these are only flat layers, about as large as a square. For large $n$ they hardly count.

Now we see what doubling does. The box around the tower becomes twice as long, twice as wide and twice as high. So it holds not twice as many tiles, but $2\cdot2\cdot2=8$ times as many, and the tower is still one third of its box. For small piles the factor is a little smaller, because there the flat layers still count: from $805$ to $5{,}910$ it is about $7.3$.

![Figure 3. The box around the tower. Double its length, width and height, and eight small boxes fit into the large one.](figs/03-en.svg)

::: {.verse}
**Twice as Many**

| For twice the guests bake twice the bread:
|     That's how a kitchen's run.
| Take twice the unknowns, though, instead,
|     And eight times must be done.
|
| There's twice the rows from top to floor,
|     And twice the length of each,
| And twice the rounds. The pencil's sore,
|     The end is out of reach.
:::

## The second pile is cheap

After eighty minutes Oliver was still calculating, and Alice had only just cleared away her first unknown. The professor came in with a new sheet for her. The twenty equations on it were the same, only the numbers on the right side were others. Perhaps, he said, she would like to do this one as well.

She did not throw the biscuits at him, because she had understood the tower. The tower belongs to the left side. Whoever has written down the multipliers does not have to build it again. For a new right side we only repeat what happens to the *one* column on the right, and then we substitute back. For $20$ equations there are $19+18+\dots+1=190$ multipliers, and each of them now costs one multiplication and one subtraction. That makes $380$ steps.

| Work for 20 equations | First sheet | Second sheet |
|---|---:|---:|
| The tower on the left | 5,130 | 0 |
| The column on the right | 380 | 380 |
| Back substitution | 400 | 400 |
| Together | 5,910 | 780 |

This is useful wherever only the right side changes. In the equations for a bridge, the left side says how the bridge is built, and the right side says which loads stand on it. The bridge stays the same, and each day brings other lorries.

## Leave the noughts in peace

And what about the engineer with her hundred thousand pipes? By the tower this gives about $667$ million million steps. Even a machine that does a thousand million steps per second would need more than seven days.

But the engineer's table is nearly empty. Each square of the city meets only a few pipes. All other places in its row are $0$, and a nought below the pivot costs nothing, because it is a nought already. Such a table is called **sparse**. Take a long street, in which each house is connected only with its two neighbours. Each pivot meets just one row below it, and in that row only one number and the right side change. This takes $5$ steps, and back substitution takes $3$ more. A hundred thousand houses then need about $800{,}000$ steps, and the machine does this in less than a thousandth of a second.

There is one danger. During the elimination, a nought may be filled by a number. This is called **fill-in**. Suppose that one house in the middle of a star is connected with all the others. If we begin with this house, a multiple of its row is taken away from every other row, and the whole table is filled. If we take it last, every nought stays a nought. The equations are the same both times.

![Figure 4. The same star with six unknowns. Middle first: all 36 places are filled. Middle last: 16 places remain.](figs/04-en.svg)

## Three digits

Then the professor wanted to see how careful they were, and he gave Oliver two small equations in between.

$$0.0001\,x+y=1,\qquad x+y=2.$$

Oliver was in a hurry, so he rounded every number to three digits. **Rounding** means that we take the nearest number which has only three digits, not counting the noughts before or after them. So $1{,}234$ becomes $1{,}230$, and $9{,}999$ becomes $10{,}000$, because this is nearer than $9{,}990$. Every machine rounds too, only with more digits. The pivot is $0.0001$, so the multiplier is $10{,}000$. In the second row he got $-9{,}999\,y=-9{,}998$. Rounded, both numbers are $-10{,}000$. So $y=1$. From the first equation he then got $0.0001\,x=0$, and thus $x=0$. But in the second equation this gives $0+1$, and not $2$.

Alice changed the two rows first. Now the pivot is $1$ and the multiplier is only $0.0001$. In the second row she got $0.9999\,y=0.9998$, rounded $1.00\,y=1.00$, and so $y=1$ and $x=1$. The exact answer is $x=1.00010\ldots$ and $y=0.99989\ldots$ To three digits she was right.

![Figure 5. A small pivot gives a large multiplier, and the small numbers of the other row are lost in the rounding.](figs/05-en.svg)

Both had rounded in the same way. When Oliver multiplied by $10{,}000$, the first row became so large that the numbers of the second row were lost beside it. The $2$ on the right was simply gone. It is as if one weighed a letter together with a horse.

A pivot must not be $0$, this we know. It should also not be tiny when a larger one stands below it. Before we clear a column, we look down it, take the number that is farthest from $0$, and swap its row to the top. Then no multiplier is greater than $1$ or smaller than $-1$. This is called **pivoting**.

This does not help against everything. The system $x+y=2$, $x+1.01\,y=2.01$ has the answer $x=1$, $y=1$. Change the last number to $2.02$, and the answer is $x=0$, $y=2$. The two equations are two lines that run almost side by side, so when one of them moves a little, their crossing point runs far away. Such a system is called **ill-conditioned**. No swap helps here. We need another weighing, with quite different amounts in the sacks.

## The road so far

![Figure 6. What to think of before a large calculation.](figs/06-en.svg)

::: {.verse}
**Advice to a Pivot**

| A pivot tiny as a flea
|     Makes multipliers tall,
| And smaller numbers cease to be:
|     They are not seen at all.
|
| So look below you for a row
|     With something bigger there,
| And swap the two before you go.
|     It costs a little care.
:::

After $80$ and a half minutes Oliver put down his pencil. All ten unknowns were $1$. He bowed, took the last biscuit, and offered Alice a cushion for the remaining eight and a half hours.

Alice looked at his ten ones for a while. A person who thinks up ten equations with the answer $1,1,1,\dots$, so that he can check them comfortably, might well have thought up twenty in the same way. To test an answer is only a flat square and not a tower. She put a $1$ in place of each unknown, and then nothing had to be multiplied: in each row she added twenty numbers and compared the sum with the right side. This took $38$ minutes. All the twenty sums were right. The professor confirmed that there was a pivot for each unknown, so there was no second answer. Alice had needed $118$ and a half minutes, and $161$ were allowed. She had won.

"But she didn't calculate it!" said Oliver. "She only guessed it."

"She guessed for a second and tested for thirty-eight minutes," said the professor. "I have known people who did it the other way round."

On the way out they passed the laboratory. The door stood open, and on the table there were kitchen scales with nothing on them yet.

## The mathematical secret

> **Steps.** Elimination with $n$ equations and $n$ unknowns, all places filled, needs about $\tfrac23n^3$ steps. With the right side and the back substitution it is exactly the following number. We give it without a proof, but you can compare it with the table.
>
> $$\frac{(n-1)\,n\,(4n+7)}{6}+n^2.$$
>
> **Doubling.** For large $n$, twice as many unknowns need about $8$ times as many steps.
>
> **New right side.** With the multipliers kept, each further right side needs only $n(n-1)$ steps for the column and $n^2$ steps for the back substitution, together $2n^2-n$.
>
> **Sparse systems** need far fewer steps, if the order of the unknowns keeps the noughts.
>
> **Pivoting.** In each column, take the entry with the largest distance from $0$ as the pivot. This keeps the rounding errors small in most cases.
>
> **Conditioning.** If a small change of the numbers changes the solution a lot, no way of calculating can repair it.

The sign $n^3$ means $n\cdot n\cdot n$, a cube of tiles, and $n^2$ means $n\cdot n$, a flat square. The first formula counts each addition, subtraction, multiplication and division as one step.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\tfrac23n^3$ steps | A tower of square layers of tiles | Know beforehand how long it takes |
| Doubling | Eight small boxes in a large one | Not promise anybody only twice the time |
| New right side | The tower stands, only one column changes | Solve many orders with the same scales |
| Sparse system | A street in which only neighbours meet | Calculate with a hundred thousand unknowns |
| Pivoting | Bring the largest number of the column to the top | Do not lose small numbers when rounding |
| Ill-conditioned system | Two pencil lines, almost side by side | Notice that another weighing is needed |

## Think about it

1. A machine needs $2$ seconds for a large system in which all places are filled. About how long does it need for twice as many unknowns, and for ten times as many?
2. Solve $0.001x+y=2$, $x+y=3$ with three digits, once without swapping and once with swapping. Which answer fits both equations?
3. A hundred equations with a hundred unknowns have been eliminated, and the multipliers were kept. What does one more right side cost?

::: {.answers}
**Answers.** 1. About $8\cdot2=16$ seconds, and about $1{,}000\cdot2=2{,}000$ seconds, which is more than half an hour. 2. Without swapping, the multiplier is $1{,}000$, and $-999y=-1{,}997$ becomes $-999y=-2{,}000$, so $y=2.00$ and $x=0$. This does not fit, for $0+2$ is not $3$. With swapping we get $y=2.00$ and $x=1.00$, and this fits, up to the rounding. 3. $2\cdot100^2-100=19{,}900$ steps, instead of $681{,}550$.
:::

## History notes

**One man, one week, 41 equations.** From 1873 to 1911, Myrick Hascall Doolittle calculated for the United States Coast and Geodetic Survey. In 1878 he reported that he had solved a system of $41$ equations in one week, with paper and pencil. For comparison: in 1946 four mathematicians, one of them Alan Turing, needed about two weeks for $18$ equations, with calculating machines on their desks. Doolittle was not a wonder at mental arithmetic. A colleague did the same calculation in the same time, as a check. Grcar explains the speed by the way in which Doolittle had arranged the work for calculation by hand.

*Source: J. F. Grcar, "How ordinary elimination became Gaussian elimination", Historia Mathematica 38 (2011).*

**Can it be done with fewer steps?** For a long time the tower seemed to be the least that is possible. In 1969 Volker Strassen found a new way to multiply two tables of numbers, and with it he showed that elimination is not the best possible method. For very large full tables one can manage with fewer steps.

*Source: J. J. O'Connor and E. F. Robertson, "Volker Strassen", MacTutor.*
