---
title: How a Mule Measures
form: 2
quote: "I have never argued with a mule. I have only been present while it was right."
by: "Sevlumma the mapmaker"
---

Three bills lay on the table of the customs hut, and they were all for the same road.

The first came from the crow that carries the letters. It had flown from the well to the customs hut and asked to be paid for $5$ squares. The second was for the mule that had brought the onions. The mule goes between stone walls, and there it can only turn to the east, the north, the west or the south. It had gone $3$ squares east and $4$ squares north and asked for $7$. The third came from two men with shovels. One had cleared the part to the east, the other the part to the north. A square takes an hour. They had begun together, and after $4$ hours both parts were clear. They asked for $4$.

The customs officer had a book with one box for the length of each road, and he was a man who filled in boxes. He had sent for Sevlumma, who makes the maps here and draws a thing only after she has stood beside it. She came with Alice and Oliver. Which of the three bills is wrong?

## Three rulers for one walk

Alice was for the crow. A string had been laid along that road, and it was $5$ squares long. Oliver was for the mule. The mule had been there on foot, he said, and the string would not have got through the wall. He was right about the wall.

Look at what each of them does with the walk $(3,4)$. From each number first take the minus sign away, if there is one. Then

- the mule adds: $3+4=7$,
- the crow squares, adds, and takes the root: $\sqrt{9+16}=5$,
- the two men take the larger number: $4$.

![Figure 1. The same road for the crow, for the mule and for two men with shovels. All of them have the walk (3, 4) before them.](figs/01-en.svg)

All three ways work for longer lists too. The sum is called the **1-norm** and written $\lVert\mathbf x\rVert_1$. The largest number is the **max norm**, written $\lVert\mathbf x\rVert_\infty$. The crow's length is the **Euclidean norm** of the last tale, $\lVert\mathbf x\rVert$. The little signs $1$ and $\infty$ are names and not sums. They come from a whole family of rulers: take each number to the power $p$, add, and take the $p$-th root. For $p=1$ this is the mule and for $p=2$ the crow. For $p=10$ the road is about $4.02$ long, and the larger $p$ is, the nearer one comes to the men with the shovels.

Somebody would say now that one can measure as one likes. That is not so. Sevlumma asked what a ruler must do so that one may call its answer a length, and the officer, who liked rules, wrote down three.

1. It says $0$ for staying where one is, and more than $0$ for every other walk.
2. A walk that is stretched by a number $c$ becomes $\lvert c\rvert$ times as long. The way back, with $c=-1$, is as long as the way there.
3. A detour is not shorter: the length of $\mathbf x+\mathbf y$ is at most the length of $\mathbf x$ plus the length of $\mathbf y$.

A ruler that keeps all three is called a **norm**. The crow keeps them; that was the work of the last tale. For the mule it is enough to look at one direction at a time: $\lvert x+y\rvert$ is at most $\lvert x\rvert+\lvert y\rvert$, and so it stays when one adds all directions. For the men, each number of the whole walk is at most the largest number of the first part plus the largest number of the second. So the largest one is too.

Nobody had cheated. The three bills are three honest rulers.

## Two rulers that lie

Oliver saw that one could invent rulers, and he invented two before lunch.

The first counted only the squares to the east. It was quick to use. But from $(4,2)$ straight north to the customs hut it said $0$, and the officer, who had come that way on foot, thought of his knees. This ruler breaks the first rule. It cannot tell two places apart.

The second was the crow's ruler without the root. "The root is the hard part," said Oliver, "and the longer road still gets the larger number." That is true. For the whole road the ruler says $9+16=25$. Now put a stop in the middle, after the walk $(1.5,2)$. For each half the ruler says $2.25+4=6.25$, and for both together $12.5$.

![Figure 2. The ruler without the root. With a stop in the middle the same road becomes half as long, and the third rule is broken.](figs/02-en.svg)

With this ruler each road gets shorter if one stops on the way. There is an inn on runners in this country, called The Short Cut, whose landlord has looked for eleven years for a place where the way through his dining room is shorter. He happened to be at the next table. He bought the ruler at once and did not ask what it cost.

## One from here

How does one show a whole ruler on one sheet of paper? Stand at $(0,0)$ and mark all places that are at most $1$ from here.

| The place | Mule | Crow | Two men |
|---|---:|---:|---:|
| $(1,0)$ | $1$ | $1$ | $1$ |
| $(0.6,0.8)$ | $1.4$ | $1$ | $0.8$ |
| $(0.5,0.5)$ | $1$ | about $0.71$ | $0.5$ |
| $(1,1)$ | $2$ | about $1.41$ | $1$ |

For the crow the places fill a disc. For the mule they fill a square that stands on its corner. Between east and north, for example, its edge is made of the places with $x+y=1$, and that is a straight line from $(1,0)$ to $(0,1)$. For the two men both numbers may be as large as $1$, and the square lies level. This figure is called the **unit ball** of the norm, even when it has corners.

![Figure 3. All places at most one from here, for the mule, the crow and the two men. The four marked places are those of the table; an empty ring is too far away.](figs/03-en.svg)

::: {.verse}
**Three Bills**

| "It's five," remarked the crow. "I flew."
|     "It's seven," said the mule.
| "It's four," the men with shovels said,
|     "And we were both at school."
|
| So each one drew the places which
|     Were one from where they sat:
| A disc, a diamond and a box,
|     And home they went with that.
|
| The officer, who had one box
|     For putting down how far,
| Ruled two more boxes in his book
|     And left things as they are.
:::

The rules can be seen in the figure. By the second rule it looks the same from the other end: with a place $\mathbf x$ it contains $-\mathbf x$. By the third it has no dents. If two places are at most $1$ from here, the place in the middle between them is at most $\frac12+\frac12=1$ from here. So no honest ruler has a star for its figure.

In space there are three numbers, and the same three rules for the numbers give three solid bodies.

![Figure 4. One from here in space: an eight-sided body for the sum, a ball for the crow, a cube for the largest number.](figs/04-en.svg)

Which ruler should one take? The question is what the number is for.

| Ruler | It answers | It is good when |
|---|---|---|
| Sum | How much is it altogether? | Each part is paid for, like the loads of four mules |
| Euclidean | How long is the string? | No direction is special |
| Largest number | How bad is the worst part? | Each single part must stay within a limit |

Turn the map until the road lies straight to the east, and the walk $(3,4)$ becomes $(5,0)$. The crow still says $5$. The mule now says $5$ as well, if the walls are turned too. Of the three, only the crow's ruler does not notice how the map lies on the table.

## How far can they quarrel?

The three rulers say different numbers. But they cannot say just anything. The officer wrote the three bills in a row, and behind them twice the smallest:

$$4\le5\le7\le2\cdot4.$$

It is so for every list $\mathbf x$ with $n$ numbers:

$$\lVert\mathbf x\rVert_\infty\le\lVert\mathbf x\rVert\le\lVert\mathbf x\rVert_1\le n\,\lVert\mathbf x\rVert_\infty.$$

First, the square of the largest number is one of the squares under the crow's root. Second, whoever squares the mule's sum gets all the squares of the crow, and products that are not below $0$ besides. Third, each of the $n$ numbers is at most the largest.

![Figure 5. The mule's square lies in the crow's disc, the disc lies in the level square, and this lies in the mule's square for two from here.](figs/05-en.svg)

In the picture each figure lies in the next one. Now suppose that somebody comes nearer and nearer to the customs hut. These are the walks that he still has before him:

| Still to go | Two men | Crow | Mule |
|---|---:|---:|---:|
| $(3,4)$ | $4$ | $5$ | $7$ |
| $(1,1)$ | $1$ | about $1.41$ | $2$ |
| $(0.5,0)$ | $0.5$ | $0.5$ | $0.5$ |
| $(0.1,0.1)$ | $0.1$ | about $0.14$ | $0.2$ |

If one column goes to $0$, the others must go to $0$ with it, because each is at most twice each other one. So the rulers quarrel about "how far", but they agree about "nearer and nearer". Whoever wants to show that something comes near may take the ruler with which it is done soonest.

This is true for more than three rulers. For any two norms on $\mathbb R^n$, the lists of $n$ numbers, there is a number $C$ so that neither is ever more than $C$ times the other. One calls them **equivalent**. Half of it we can see. Call a norm $N$, and go to $\mathbf x$ one direction at a time. By the second and third rule, $N(\mathbf x)$ is at most $\lvert x_1\rvert N(\mathbf e_1)+\dots+\lvert x_n\rvert N(\mathbf e_n)$, where $\mathbf e_1$ is the walk with $1$ in the first place and $0$ elsewhere, and so on. So no norm is larger than a fixed number of times the mule's. That it also cannot be as small as it likes beside the mule's, we take on trust here. The handbook proves it with the theorem that endlessly many points in a box must crowd somewhere.

The number $C$ depends on $n$. If a thousand mules each get one sack more, the largest number is $1$, the Euclidean length is about $31.6$, and the sum is $1000$. And where there is no end to the directions, the theorem fails. A snow drift along a wall has a height at each place, so it is a list without end. Let the drift be $x^k$ high at the place $x$, from $0$ to $1$. Its highest point is always $1$. All its snow, the area under the curve, is $\frac1{k+1}$: for $k=1$ it is $\frac12$, for $k=4$ it is $\frac15$, for $k=20$ it is $\frac1{21}$. By the ruler "all the snow" the drift comes nearer and nearer to nothing. By the ruler "the highest point" it does not move at all.

![Figure 6. Three drifts of the same height. The snow in them becomes less and less.](figs/06-en.svg)

## The road so far

![Figure 7. From three bills to one idea of near. The question "what is the number for?" chooses the ruler.](figs/07-en.svg)

The officer ruled two more boxes into his book and paid all three. Under the third bill, which was a little damp, Professor Abel wrote:

::: {.verse}
**An Honest Ruler**

| An honest ruler must say nought
|     For staying where you are,
| And more for every other place,
|     However near or far.
|
| It doubles when the walk is twice,
|     It halves when it is half,
| And never lets a detour win,
|     Or else the inn would laugh.
|
| And two such rulers may dispute
|     A hundred miles, or ten.
| But come in close, and closer still,
|     And they are friends again.
:::

Somebody had put his soup down on Sevlumma's map, which is made of cloth, and now there was a round spot on it. She took it home to wash it. A wet cloth on a line is pulled to one side, and all the arrows on it are pulled along. By how much can one pull make an arrow longer?

## The mathematical secret

> **Norm** on $\mathbb R^n$: a rule $N$ that gives each list $\mathbf x$ a number, so that for all $\mathbf x$, $\mathbf y$ and each number $c$
>
> 1. $N(\mathbf x)\ge0$, and $N(\mathbf x)=0$ only for $\mathbf x=\mathbf 0$;
> 2. $N(c\,\mathbf x)=\lvert c\rvert\,N(\mathbf x)$;
> 3. $N(\mathbf x+\mathbf y)\le N(\mathbf x)+N(\mathbf y)$.
>
> The distance of $\mathbf p$ and $\mathbf q$ in this norm is $N(\mathbf q-\mathbf p)$.
>
> **1-norm:** $\lVert\mathbf x\rVert_1=\lvert x_1\rvert+\dots+\lvert x_n\rvert$. **Max norm:** $\lVert\mathbf x\rVert_\infty=\max(\lvert x_1\rvert,\dots,\lvert x_n\rvert)$.
>
> **Unit ball** of $N$: the set of all $\mathbf x$ with $N(\mathbf x)\le1$.
>
> **Comparison:** $\lVert\mathbf x\rVert_\infty\le\lVert\mathbf x\rVert\le\lVert\mathbf x\rVert_1\le n\,\lVert\mathbf x\rVert_\infty$.
>
> **All norms on $\mathbb R^n$ are equivalent:** for two norms $N$ and $M$ there are numbers $c>0$ and $C>0$ with $c\,M(\mathbf x)\le N(\mathbf x)\le C\,M(\mathbf x)$ for all $\mathbf x$.

The bars $\lvert c\rvert$ take the minus sign away, and $\max$ means "the largest of". The sign $\infty$ is read "infinity". In the last line the numbers $c$ and $C$ do not depend on $\mathbf x$, but they may depend on the two norms and on $n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Norm | Three bills for one road | Measure with a ruler that keeps three rules |
| A ruler that lies | The landlord buys the one without the root | See what each rule is good for |
| Unit ball | Disc, square on its corner, level square | See a whole norm at once |
| Comparison | Each figure lies in the next one | Know that "nearer and nearer" means the same |
| Equivalent norms | Three columns that go to $0$ together | Choose the norm that makes the work short |
| Endless directions | A drift that gets thin and stays high | Know where the theorem ends |

## Think about it

1. Measure $(2,-1,0,2)$ with the three rulers, and check the comparison.
2. On a slope, a step to the east costs twice as much strength as a step to the north, and two people share the work like the men with the shovels. So the ruler is the larger of $2\lvert x\rvert$ and $\lvert y\rvert$. Is it a norm, and what does its unit ball look like?
3. Is there a walk for which mule, crow and men all say the same number?

::: {.answers}
**Answers.** 1. The largest number is $2$, the Euclidean length is $\sqrt{4+1+0+4}=3$, and the sum is $5$. Indeed $2\le3\le5\le4\cdot2$. 2. Yes. It is the ruler of the two men after the first number has been doubled, and doubling disturbs none of the three rules. Its unit ball is the level rectangle from $-\frac12$ to $\frac12$ in the east direction and from $-1$ to $1$ in the north direction. 3. Yes, each walk straight along one direction, such as $(0,4)$. As soon as two numbers are not $0$, the sum is larger than the largest.
:::

## History notes

**The same number, called a name.** In his dissertation of 1906 in Paris, Maurice Fréchet looked for what all ideas of distance have in common. He wanted to speak about points, curves and functions with the same words, and so he asked only for a few rules that a distance must keep. The name "metric space" for such a collection is not his. It was given later by Felix Hausdorff. What the customs officer wrote into his book in this tale is a list of the same kind.

*Source: J. J. O'Connor and E. F. Robertson, "Maurice René Fréchet", MacTutor History of Mathematics.*

**Shapes without dents.** From about 1890 Hermann Minkowski answered questions about whole numbers with the help of figures, and he called this the geometry of numbers. The first part of his book about it came out in 1896. It led him to study bodies without dents for their own sake. These are the bodies that appear in our tale as "one from here".

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Minkowski", MacTutor History of Mathematics.*
