---
title: One Square Metre Too Many
form: 2
quote: "The deceased was of sound mind. His arithmetic has not yet been examined."
by: "The notary, between the first reading and the second"
---

The will was two sentences long, and the notary read each of them twice, because in her experience a word that has been read only once may still change its mind. She was a small woman with a green umbrella and an alarm clock. For the reading she stood on a milking stool under the pear tree, so that everybody could see her lips move.

The old farmer had left a hill behind him. On the hill there were a barn, a pear tree and sixty-one square fields, each exactly as large as its neighbour. The will said who was to have them all: *The farm goes to the one who finds a square field that is exactly one square metre larger than sixty-one equal square fields together. All sides are whole metres.*

Three cousins had come, and each had brought what he trusted most. The eldest had a chain. The middle one had a wheel on a stick that clicked at every metre. The youngest measured in steps, in boots that had been bought for somebody larger. Oliver and Alice had only come to look at the pears, so they were given the chalk.

Is there such a field at all? And if there is, how does one look for it?

## Nine is twice four and one more

Alice wished to meet the question first when it was small. So she crossed out the sixty-one and wrote a two. Two equal fields with sides of $2$ metres have $4+4=8$ square metres together. A field with sides of $3$ metres has $9$. That is one square metre too many, exactly as the old man wanted it.

![Figure 1. Two small fields and one large one. The orange tile is the square metre that is too many.](figs/01-en.svg)

Oliver found the next ones in the time that it takes to eat a pear.

| Small fields | Side of each | All together | One more | Side of the large field |
|---:|---:|---:|---:|---:|
| 2 | 2 | 8 | 9 | 3 |
| 3 | 1 | 3 | 4 | 2 |
| 5 | 4 | 80 | 81 | 9 |
| 6 | 2 | 24 | 25 | 5 |
| 7 | 3 | 63 | 64 | 8 |

Three letters say the whole table in one line. Let $d$ be the number of small fields, $y$ the side of each small field, and $x$ the side of the large one. Then

$$x^2-d\,y^2=1$$

This is **Pell's equation**. The will gives us $d$, and we must find $x$ and $y$. From now on we write an answer as a pair with the large side first, so the answer for two fields is $(3,\ 2)$.

One answer is there for every $d$, and nobody had to stand up for it: $x=1$ and $y=0$, which is sixty-one fields of the side nothing, and one paving stone. It is called the **trivial** solution. The notary read both sentences of the will again and ruled that a field of nothing is not a field.

The middle cousin had another way out. He made the small fields one metre wide. The large field then needs $62$ square metres, so he gave it sides of $\sqrt{62}$ metres, about $7.87$, and asked for the key of the barn. The notary said nothing. She laid the tip of her umbrella on the words "whole metres". Those two words carry the riddle. Without them it is a question for a calculator, and with them it is a question about whole numbers, which have gaps between them where one can fall through.

## A stone with nowhere to live

The eldest cousin wanted to practise on four fields, since four seemed to him a friendlier number than sixty-one. He laid four equal squares against each other, two and two, and they made a large square by themselves, without a gap. Now there was only the one paving stone to add. He put it on his back and walked round the square to see where it should go.

He was still walking at noon.

![Figure 2. Four fields with sides of 3 metres make a square of 6 by 6. The next larger square needs a whole border of 13 tiles.](figs/02-en.svg)

A square cannot grow by one stone. If its side is $s$, the next square has the side $s+1$, and the border between them has $s$ tiles on one side, $s$ tiles on the other side and one in the corner, which makes $2s+1$. For a side of $6$ that is $13$. Only the square with the side $0$ is content with a single tile. So two squares never stand one apart, except $0$ and $1$.

That settles four fields, and it settles more than four. If $d$ is itself a square, say $d=c^2$, then the small fields can always be pushed together into a square with the side $c\,y$. So for $4$, $9$, $16$ and all their relatives there is only the trivial answer. Pell's equation is interesting only if **$d$ is not a square**. Sixty-one is safe, because it lies between $49$ and $64$.

::: {.verse}
**The Paving Stone**

| Four equal fields lay side by side
|     And made a perfect square.
| He had one stone, and how he tried
|     To find it lodging there!
|
| "I will not do beside the gate,
|     I will not do the wall.
| With twelve like me the edge lies straight,
|     And one's no edge at all."
|
| So round he went from morn till night,
|     The stone upon his back,
| And where he walked, to left and right,
|     There ran a little track.
:::

## The smallest miss there is

Why should anybody want one square metre too many? Oliver thought that the farmer had made a mistake and had wanted sixty-one fields that make one square exactly. So the two of them tried that first.

It can never be done, and the reason is in the primes. Take a square, such as $36=2\cdot2\cdot3\cdot3$, and pull it apart into primes. Each prime appears an even number of times, because the side brings it along twice. In $61\,y^2$ the square $y^2$ brings an even number of sixty-ones, and the $61$ in front adds one more. That makes an odd number. So $61\,y^2$ is never a square, whatever $y$ may be. The same happens for every $d$ that is not a square, because then some prime stands in $d$ an odd number of times.

Let us call the number $x^2-d\,y^2$ the **miss** of the pair $(x,\ y)$. For a $d$ that is not a square, the miss is a whole number and is never $0$. Then the nearest that it can come is $1$ above or $1$ below. The old farmer had made no mistake. He had asked for the best fit that whole numbers allow, on the side where there is a little too much.

Such a fit has a use. If $x^2$ is almost $d\,y^2$, then $x/y$ is almost $\sqrt d$. For two fields this gives fractions for $\sqrt2=1.414214$, and Alice had found two larger answers besides the first one:

| Answer for $d=2$ | Fraction | As a decimal | Too large by |
|---|---|---:|---:|
| $(3,\ 2)$ | 3/2 | 1.500000 | 0.085786 |
| $(17,\ 12)$ | 17/12 | 1.416667 | 0.002453 |
| $(99,\ 70)$ | 99/70 | 1.414286 | 0.000072 |

One can even say how large the error is. The left side of the equation is a difference of two squares, and it splits as $(x-y\sqrt d)(x+y\sqrt d)=1$. Divide by $y$ and by the second bracket:

$$\frac xy-\sqrt d=\frac1{y\,(x+y\sqrt d)}$$

If $x$ and $y$ are large, the right side is tiny. A carpenter who needs a diagonal and owns no calculator can work with $99/70$ for the rest of his life. A solution of Pell's equation is a fraction that lies closer to the root than most fractions of its size ever get.

![Figure 3. Each grid point is a pair. On the slanted line the miss would be 0, and no grid point lies there except the corner. The blue points have the miss 1, and the grey ones the miss −1.](figs/03-en.svg)

## Forty tries for sixty-one

Now the real will. Nobody needs to guess two numbers at once. Choose $y$, work out $61\,y^2$, and look for the nearest square. If the miss is $1$, the farm is yours.

| Side $y$ | 61 fields together | Nearest square | Miss |
|---:|---:|---:|---:|
| 1 | 61 | 64 | +3 |
| 2 | 244 | 256 | +12 |
| 3 | 549 | 529 | −20 |
| 4 | 976 | 961 | −15 |
| 5 | 1525 | 1521 | −4 |

The cousins called out squares, Alice wrote, and Oliver looked for a rule. By lunch they had reached $y=40$.

![Figure 4. The misses of 61 for the sides 1 to 40, as far as they lie between −20 and 20. The other sides miss by more. The orange line is the place of the miss 1, and no point is on it.](figs/04-en.svg)

The misses jump about like peas on a drum. Three times they come near. The side $1$ misses by $3$, the side $5$ by $-4$, the side $21$ by $-5$. The orange line stays empty. By evening they had tried a thousand sides, and it was still empty. Does that mean that there is no such field? It does not. A thousand wrong answers say nothing at all about the next one. If there is an answer, it lies further up the road, and if there is none, one would need a reason and not a list.

## Do not ask the neighbours

Oliver had had enough of the road. He had looked at the numbers beside sixty-one, and both of them gave in at once. For sixty fields the answer is $(31,\ 4)$, since $961=960+1$. For sixty-two it is $(63,\ 8)$, since $3969=3968+1$. Sixty-one lies in the middle, he said, so its answer must lie in the middle, at about $(47,\ 6)$. He bet his share of the pears on it.

It was a good thought, and it lost him the pears. The square of $47$ is $2209$, and sixty-one fields with the side $6$ have $2196$. That is thirteen square metres too many.

Alice drew the smallest answers for the first numbers, to see how neighbours behave in this family.

![Figure 5. The smallest side y that works, for d from 2 to 15. The bar of 13 would go up to 180, through the ceiling of the page.](figs/05-en.svg)

Twelve is content with $y=2$, and fourteen with $y=4$. Between them stands thirteen, and its smallest answer is $(649,\ 180)$. A hundred and eighty is nine score, for one step to the right. So the size of $d$ tells us almost nothing. What counts is how $\sqrt d$ lies among the fractions, and $\sqrt{13}$ lies in a place where small fractions do not come near.

Nobody under the pear tree could say how high the bar of sixty-one is. Perhaps it had no top. Whether every $d$ that is not a square has an answer is a serious question, and two tales from here we shall see why the answer is yes.

## The road so far

![Figure 6. From the will to the question that is still open.](figs/06-en.svg)

The notary wound up her alarm clock, for she meant to be back in the morning. On the milking stool she had left the will, and somebody had written underneath it in chalk:

::: {.verse}
**The Will, Read a Third Time**

| If d is square, go home and rest:
| The single stone will find no nest.
| If d is not, you need not try
| To make it fit. The primes know why.
|
| The smallest miss of all is one,
| And when a pair like that is done,
| Its fraction, x by y, will stand
| As near the root as glove to hand.
|
| So choose a y, and count, and see
| If one tile more will set you free.
| But never ask the folk next door:
| Twelve needs just two, thirteen nine score.
:::

One thing went home with Alice. For two fields she had three answers in her book, $(3,\ 2)$ and $(17,\ 12)$ and $(99,\ 70)$, and she had measured only the first. The others had come by themselves when she played with it. Can one answer give birth to another?

## The mathematical secret

> **Pell's equation.** Let $d$ be a positive whole number that is not a square. We look for whole numbers $x$ and $y$ with $x^2-d\,y^2=1$.
>
> The solutions $(1,\ 0)$ and $(-1,\ 0)$ are called **trivial**.
>
> **If $d=c^2$ is a square,** there are only the trivial solutions.
>
> **If $x,y>0$ is a solution,** then $0<\dfrac xy-\sqrt d=\dfrac1{y\,(x+y\sqrt d)}<\dfrac1{2\sqrt d\;y^2}$.

How to read the signs: $d$ is given, and $x$ and $y$ are wanted. The chain in the last line says that the fraction $x/y$ is a little larger than the root, and by less than one part in $2\sqrt d\;y^2$. The last step holds because $x$ is larger than $y\sqrt d$, so the bracket $x+y\sqrt d$ is larger than $2y\sqrt d$. In this equation $x$ and $y$ may also be negative, but their squares do not notice it, so it is enough to know the positive solutions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pell's equation | One large field, $d$ small ones, one tile too many | Ask for squares that almost fit |
| $d$ must not be a square | A stone that is carried round a square | Know when there is nothing to find |
| The miss | A number that is never 0 | Say how near a pair comes |
| A fraction near the root | Points that hug a slanted line | Work with $\sqrt d$ in whole numbers |
| The least answer | A bar that goes through the ceiling | Do not judge $d$ by its neighbours |

## Think about it

1. Another farmer leaves sixteen equal fields and the same will. What will the cousins find?
2. For $99$ fields nobody has to search. Why?
3. Oliver makes every side of the solution $(3,\ 2)$ ten times as long. Is $(30,\ 20)$ still a solution for two fields?

::: {.answers}
**Answers.** 1. Nothing but the trivial answer. Sixteen equal squares make one square with four times the side, and no square is one larger than another one, apart from $1$ and $0$. 2. Because $99$ is $100-1$. Take small fields with the side $1$: together they have $99$ square metres, and one more makes $10^2$. For each $d=c^2-1$, with $c$ at least $2$, the smallest answer is $(c,\ 1)$. 3. No. The miss is made of squares, so it becomes a hundred times as large: $900-800=100$. One square metre does not grow with the sides, and this is why the will is about whole numbers and not about shapes.
:::

## History notes

**The man who had nothing to do with it.** John Pell was an English mathematician of the seventeenth century, and the equation has his name by mistake. Leonhard Euler thought that a method for it was Pell's. The method had been found by another Englishman, William Brouncker. The mathematician Hendrik Lenstra writes that attempts to change the name "have always proved futile". An algebra book by Johann Rahn, which Pell helped to write, does contain the equation, so perhaps Euler was not quite wrong. The name stayed, like a stone that nobody has found a place for.

*Source: H. W. Lenstra, "Solving the Pell equation", in Algorithmic Number Theory, MSRI Publications 44, 2008; MacTutor, "Pell's equation" and "John Pell".*

**Sixty-one is no accident.** In 1657 Pierre de Fermat, who lived in the south of France, sent a challenge to the mathematicians of England and of other countries. One of his examples was Pell's equation for $61$. He wrote: "We await these solutions, which, if England or Belgic or Celtic Gaul do not produce, then Narbonese Gaul will." Narbonese Gaul was his own corner of the country. For $60$ the answer $(31,\ 4)$ would have been on the table by lunch. He asked for the neighbour.

*Source: MacTutor, "Pell's equation".*
