---
title: Three Lookouts
form: 2
quote: "Paint for the long wall, please. I have seen it in three places and I feel I know it."
by: "Order slip, paint store"
---

"Five," called Professor Abel in the dark, "and a bat."

He was standing under the third lamp. Alice stood under the first one, Oliver under the second. The upper edge of the long wall is curved, and the boilerman wants the wall painted from the first lamp to the third. But most of the lamps in the hall were out. Only these three burned, and each of them lit a strip as wide as a hand. So each of the three called out how many ladders high the wall is at his own lamp. The meter reader wrote *1, 2, 5, bat*.

Then he filled in the order slip for the paint. He did not ask for a fourth lamp, and he did not wait for the light. How can he know how much wall there is in the dark?

## What the builder promised

We count along the wall in pieces of ten steps. The lamps hang at $x=0$, $x=1$ and $x=2$. Behind the third lamp the wall goes on, but there the coal store begins, and nobody paints a wall there. The height $p(x)$ we count in ladders. So we know $p(0)=1$, $p(1)=2$, $p(2)=5$.

![Figure 1. Three lamps, three lit strips, three heights. Everything else is dark.](figs/01-en.svg)

Oliver didn't like the order slip. Between two lamps the wall can do what it wants, he said. It can have towers there, or a hole.

He is right, if nobody has promised anything. But in the book of the meter reader lies the old plan, and on it the builder has written that the edge is a curve of degree 2 at most. This means $p(x)=ax^2+bx+c$ with three fixed numbers. Such curves can be added and stretched, so they form a vector space, and its dimension is 3. That changes everything. The question is no longer "What does the wall do in the dark?" but "Which three numbers are these?"

![Figure 2. Many curves pass through the three heights. Only one of them has degree 2 at most, the thick one.](figs/02-en.svg)

## What each lamp takes away

A lamp is a gauge. It takes a curve and shows one number, the height at its place, and for sums and multiples it is fair. Let us see what the three lamps leave open. For this we look at the curves which have the height 0 under a lamp, that is, at what the lamp can't see.

| Lamps that show 0 | Curves that remain | Dimension |
|---|---|---:|
| none | $ax^2+bx+c$ | 3 |
| $x=0$ | $ax^2+bx$ | 2 |
| $x=0$ and $x=1$ | $a\,x(x-1)$ | 1 |
| all three | only $0$ | 0 |

Each lamp takes one dimension away. A gauge that is not nailed can take no more than that, because it shows only one number. So the curves for which one such gauge shows 0 always form a subspace with one dimension less than the whole space. It is called a **hyperplane**. For the lamp at $x=0$ it is the second row, $ax^2+bx$. A gauge that shows twice as much has the same hyperplane. In the third row, $x(x-1)$ has the height 2 at the third lamp, so there $a$ must be 0, and nothing is left.

Now let two curves of the promised kind have the same three heights. Their difference shows 0 at all three lamps, so it is 0. So there is at most one such curve. But is there one? And how does one find it without trying?

## One curve for each lookout

In the second tale of this chapter each gauge got a rod of its own, which only this gauge saw. Here the gauges are given, the three lamps. We look for the rods that belong to them, and in this space a rod is a curve. Alice's curve must have the height 1 at her lamp and 0 at the two others. A product that is 0 at 1 and at 2 is quickly written down, $(x-1)(x-2)$. At 0 it is 2, so one halves it. The other two are made in the same way:

$$l_0=\frac{(x-1)(x-2)}{2},\qquad l_1=x(2-x),\qquad l_2=\frac{x(x-1)}{2}$$

![Figure 3. Each lookout has a curve of his own. It is 1 at his lamp and 0 at the two others.](figs/03-en.svg)

None of the three is a mixture of the two others, for it is 1 at its own lamp, and there the two others are 0. So they are three independent curves in a space of dimension 3, and that makes a basis. The lamps are its dual basis. One calls it the **Lagrange basis**. With it the wall needs no trying any more. Each lookout stretches his curve by the height that he sees, and the three curves are added:

$$p=1\cdot l_0+2\cdot l_1+5\cdot l_2=x^2+1$$

At Alice's lamp only Alice's curve counts, because the two others are 0 there. At the other lamps it is the same, so the sum has the right heights. If one multiplies it out, the terms with $x$ cancel, and $x^2+1$ remains. At 0, 1, 2 it has the heights 1, 2, 5.

![Figure 4. The three stretched curves and, thick, their sum: the edge of the wall.](figs/04-en.svg)

It works with any number of lamps. Through $n+1$ heights at different places passes exactly one curve of degree $n$ at most, over every field.

The professor had found a fourth lamp at $x=3$, in the coal store, and wanted to light it and read the height there as well. He didn't need to, for the plan goes on to there, and the edge is the same curve. What do the three curves of the lookouts show at 3? One puts in the number: $l_0(3)=1$, $l_1(3)=-3$, $l_2(3)=3$. So for each promised curve

$$p(3)=1\cdot p(0)-3\cdot p(1)+3\cdot p(2),$$

and for the wall this is $1-6+15=10$. The fourth lamp is a mixture of the first three. It takes no dimension away, because none is left.

::: {.verse}
**The Lookouts**

| I call the height beneath my light,
| The only one I see.
| The rest of it is in the night,
| And yet it's known to three.
|
| For each one keeps a curve in store:
| It's one where he must stand,
| And at the others' lamps, the floor
| Is where it comes to land.
:::

## How much paint?

The area of the wall is a number for each curve, and areas add up. So the area is a gauge too. In the space of the promised curves the three lamps are a basis of all gauges. So the area *must* be a mixture of the three heights, with fixed amounts that do for every wall of this kind. Such amounts are also called **weights**.

Which amounts? "Fair shares," said Oliver. The wall is 2 pieces long and there are three lookouts, so each gets $\frac23$. That makes $\frac23(1+2+5)=\frac{16}{3}$.

But we know better how to find the amounts of a mixture. One reads the gauge on the rods. Here this means that the amount of a lookout is the area under his own curve. Oliver's curve stands like a hill over the whole length. The two others go below the floor for half of the way, and this part counts with a minus sign. The areas are $\frac13$, $\frac43$ and $\frac13$:

$$\int_0^2p(x)\,dx=\frac{p(0)+4\,p(1)+p(2)}{3}$$

| Lookout | Height | Fair shares | Area under his curve |
|---|---:|---:|---:|
| Alice, $x=0$ | 1 | $\frac23$ | $\frac13$ |
| Oliver, $x=1$ | 2 | $\frac23$ | $\frac43$ |
| the professor, $x=2$ | 5 | $\frac23$ | $\frac13$ |
| the wall | | $\frac{16}{3}$ | $\frac{14}{3}$ |

The area of $x^2+1$ from 0 to 2 is $\frac83+2=\frac{14}{3}$. So fair shares would have bought too much paint. The lookout in the middle counts four times as much as each of the two at the ends. This formula is called **Simpson's rule**.

## A present, and its end

Three heights at different places fix a curve of degree 2. For degree 3 they are too few. The curve $c(x)=x(x-1)(x-2)$ is 0 under each lamp, and so the lookouts never see it. But look at its area. From 0 to 1 it forms a hill of $\frac14$, and from 1 to 2 a pit of $\frac14$. Together this is 0, and that is exactly what the rule says. Each curve of degree 3 is a multiple of $c$ plus a curve of degree 2 at most. The rule is right for both parts, and so it is right for the sum. The three heights no longer fix the curve, but they still give its area.

![Figure 5. The curve x(x − 1)(x − 2) is 0 under each lamp. Its hill and its pit are equally large.](figs/05-en.svg)

With degree 4 this is over. For $x^4$ the rule gives $\frac{0+4+16}{3}=\frac{20}{3}$, and the true area is $\frac{32}{5}$.

## More lamps?

Then take more lamps on the same stretch from 0 to 2. The amounts are made as before: each lamp gets its own curve, now of a higher degree, and the area under it is the amount. With 4 to 8 lamps at equal distances that goes well. With 9 lamps some amounts are negative. These curves swing up and down between the lamps, and for the third lamp the parts below the floor are larger than those above it. If the lookout there sees a higher wall, less paint is ordered.

![Figure 6. Nine lamps at equal distances from 0 to 2, and the amount of each one. Three of them count with a minus sign.](figs/06-en.svg)

The formula is still exact for curves of degree 8 at most. But with 21 lamps the height of one lookout is already multiplied by about 166 and that of another one by about $-180$, where a fair share would be less than 0.1. If such a lookout is wrong by the breadth of a finger, the error on the slip is that of a whole house wall. So for long walls one takes the small rule and uses it piece by piece. For $x^4$, two pieces of half the length give $\frac{77}{12}$, and the error is only a sixteenth of what it was.


## The road so far

![Figure 7. From three heights in the dark to an order slip for paint.](figs/07-en.svg)

The meter reader wrote $\frac{14}{3}$ on the slip. One bucket is enough for one ladder by ten steps. The store sent five buckets, and with them a letter. Paint could be had at any time, it said, but for the bat they would have to wait.

::: {.verse}
**In the Middle**

| The two who stand at either end
| Each count for only one.
| The one between has four to spend,
| And most of it is done.
:::

Now the chapter has all its gauges together, and there is a workshop where one can turn them by hand. Can you set a gauge so that it shows 1 for one rod and 0 for the other?

## The mathematical secret

> **Hyperplanes.** A subspace $H$ of $V$ has codimension 1 exactly when it is the kernel of a functional $\varphi\ne0$. Two functionals, both not 0, have the same kernel exactly when one is a multiple of the other.
>
> **Conditions.** Let $\dim V=n$, and let $r$ be the largest number of independent functionals that one can choose from $\varphi_1,\dots,\varphi_m$. Then the $v$ with $\varphi_1(v)=\dots=\varphi_m(v)=0$ form a subspace of dimension $n-r$.
>
> **Interpolation.** Let $t_0,\dots,t_n$ be different elements of the field $F$. In the space of the polynomials of degree at most $n$, $l_i(x)=\prod_{k\ne i}\frac{x-t_k}{t_i-t_k}$ form a basis, and the values at $t_0,\dots,t_n$ are its dual basis. So $p=\sum_i p(t_i)\,l_i$ for each such $p$.
>
> **All functionals.** Each functional $\Lambda$ on this space is $\Lambda(p)=\sum_i\Lambda(l_i)\,p(t_i)$. For the area and three places at equal distances this is Simpson's rule, which is exact for degree 3 as well.

The sign $\prod$ is for products what $\sum$ is for sums. Here one multiplies a factor for each place except the $i$-th. At $t_i$ each factor is 1, and at every other place one factor is 0. $\Lambda$ is the Greek capital letter "lambda".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One gauge, one dimension | The lamps leave 3, 2, 1, 0 | To count how many conditions are needed |
| Lagrange basis | Each lookout has his own curve | To find a curve from single values |
| The fourth lamp | The professor walks for nothing | To see when a measurement adds nothing |
| Simpson's rule | One, four, one, divided by three | To find areas from three heights |
| Exact for degree 3 | A hill and a pit of equal size | To know how far the rule can be trusted |
| Many short pieces | No negative lookouts | To calculate long areas safely |

## Think about it

1. A wall has a straight edge, so $p(x)=ax+b$. At $x=0$ it is 3 high and at $x=1$ it is 8 high. Write down the two curves of the lookouts and find $p$.
2. What does the paint rule look like for a straight edge with two lamps, at the two ends of a wall from 0 to 1?
3. On the clock with five hours one knows of a polynomial $p(x)=a+bx$ that $p(1)=4$ and $p(2)=2$. Find $p(0)$.

::: {.answers}
**Answers.** 1. The curves are $1-x$ and $x$. So $p=3(1-x)+8x=3+5x$. 2. The area under $1-x$ is $\frac12$, and that under $x$ too. So the area is $\frac12p(0)+\frac12p(1)$. Here fair shares are right. 3. For degree 1, $p(0)=2p(1)-p(2)=8-2=6$, and that is 1 on the clock. Indeed $p(x)=1+3x$ gives $p(1)=4$ and $p(2)=7$, and 7 is 2.
:::

## History notes

**Lectures for a penny.** Thomas Simpson was the son of a weaver, began as a weaver himself and learned mathematics without a teacher. In 1733 he had to leave the town of Nuneaton in a hurry, because he or his assistant had dressed up as a devil at an astrology session and frightened a girl. Later he taught in the coffee houses of London. One paid a penny at the door, drank coffee and listened, and the houses were sometimes called Penny Universities. The rule that bears his name he had from Newton, and he said so himself. In return, the method that is called Newton's today for solving equations step by step owes its present form to Simpson.

*Source: MacTutor History of Mathematics, "Thomas Simpson".*

**A wedding with barrels.** In 1613 Johannes Kepler married for the second time. At the feast he saw how the wine merchant found the contents of a barrel: he pushed a rod through the bung-hole, aslant to the far edge, and read one single number. Kepler began to wonder how this could work, since barrels have different shapes. Two years later his book on the volumes of wine barrels was printed in Linz. He thought of the barrels as cut into very thin slices. This way of calculating was developed further by others, and it is one of the sources of the calculus of areas and volumes. The rule of this tale needs only three cuts, at the two ends and in the middle. In the workshop it measures an orange in this way.

*Source: MacTutor History of Mathematics, "Johannes Kepler".*
