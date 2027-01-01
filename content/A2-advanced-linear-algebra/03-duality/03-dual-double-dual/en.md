---
title: Who Reads Whom?
form: 2
quote: "The gauge says it has read the push. The push says the same about the gauge. Overtime was paid to both."
by: "Wage slip at the Dark Works"
---

The book of the meter reader weighs as much as a paving stone, and it has fallen from the ladder only once. That was on the third evening after Oliver's first push. It turned over twice in the air and came down flat on Oliver's sandwich.

Oliver pulled it off and began to wipe the butter from the page. He held the book on its side, for the sandwich was still sticking to one corner, and so he read the page on its side too. "Here it says that a push went along the wall and looked at the gauges," he said.

"The gauges look at the pushes," said the meter reader from above. He has done this work for thirty years.

But it was written there, and the numbers were all in their places. Who had read whom?

## The page on its side

This is the page as the meter reader wrote it. Each row belongs to a gauge, and each column to a push that somebody made on that day.

| Gauge | $(1,1)$ | $(3,1)$ | $(2,-1)$ |
|---|---:|---:|---:|
| $x+2y$ | 3 | 5 | 0 |
| $x-y$ | 0 | 2 | 3 |
| $x$ | 1 | 3 | 2 |

Read a row, and a gauge stands still while the pushes pass by. That is the work of a gauge. But now read a column, for example the one in the middle. There the push $(3,1)$ stands still, and the gauges pass by: 5, 2, 3. For each gauge there is one number.

![Figure 1. The same nine numbers. Left, a row belongs to a gauge. Right, rows and columns are exchanged, and a row belongs to a push.](figs/01-en.svg)

Think of an inspector who goes along the wall with one push in his pocket. At each gauge he makes his push, writes down the number, and goes on. Then *he* is an instrument. One puts in a gauge, and a number comes out. The inspector with the push $v$ is called the **evaluation** at $v$, and one writes

$$\operatorname{ev}_v(\varphi)=\varphi(v)$$

It is the same number on both sides. Only the instrument and the thing that it reads have changed places.

Is the inspector also fair to sums? In the first tale two gauges were wired to one dial. From $x+2y$ and $x-y$ comes $2x+y$. For his push $(3,1)$ the inspector finds $6+1=7$ there, and this is $5+2$. It had to be so, because the wired dial shows the sum by its construction. In the same way he finds three times the number at a gauge that is geared up three times. So an inspector is a linear functional too. He only doesn't live on the space of the pushes. He lives on the space of the gauges.

The functionals on $V$ form the dual space $V^{*}$. This is a vector space like any other, so it has a dual space again. It is called the **double dual** and written $V^{**}$. The inspectors live there.

One can draw an inspector exactly as we drew a gauge. We need a plane in which each *point* is a gauge: the gauge $ax+by$ stands at the point $(a,b)$. The inspector with the push $(3,1)$ finds the number $3a+b$ there. So he is a stack of parallel lines, and this time the gauges lie on them.

![Figure 2. In this plane each point is a gauge. The push (3, 1) has become a stack of lines: gauge x + 2y lies on line 5, gauge x − y on line 2 and gauge x on line 3.](figs/02-en.svg)

::: {.verse}
**Two in a Mirror**

| "I measured that," the gauge explained.
| The push replied, "I measured you."
| They laid their notebooks side by side,
| And each had written down a two.
:::

## Does an inspector ever lose his push?

Two different pushes make two different inspectors. For our machine this is quickly seen. If two pushes give the same number at every gauge, then also at the gauges $x$ and $y$, and those show the two handles themselves. In any other space one can argue like this. Let $u$ and $v$ be different. Then $u-v$ is not the vector 0, so one can take it as the first vector of a basis. The first gauge of the dual basis shows 1 for it. This gauge tells $u$ and $v$ apart, because its two readings differ by 1.

The other question is harder. Is there perhaps an inspector who carries no push at all and still gives fair answers? Suppose that a stranger comes along the wall. We can ask him about each gauge, but we can't look into his pocket. We ask about $x$, and he says 5. We ask about $y$, and he says 1. Then we know the rest, because he is fair: about $ax+by$ he must say $5a+b$. But that is exactly what the push $(5,1)$ says. So this is the push in his pocket.

It works like this in every space of finite dimension. There, $V$ and $V^{*}$ have the same dimension, and so have $V^{*}$ and $V^{**}$. The inspectors need no more room than the pushes, different pushes make different inspectors, and so no inspector is left over. Each one has a push in his pocket.

## Two clerks in the office

Oliver was pleased, and he went one step further. "The gauges have the same dimension as the pushes," he said, "so the gauges are just pushes too."

He had said that before, with a piece of chalk. Now the professor sent him to the office, where two clerks sit back to back. The first one has a list of rods, and the second one has another. The task was the same for both: "Please write down the gauge that belongs to the push $(1,0)$."

The first clerk uses the plain rods $(1,0)$ and $(0,1)$. Their dual basis is $x$ and $y$. Our push is his first rod, so he wrote the first gauge: $x$.

The second clerk uses the rods $b_1=(2,1)$ and $b_2=(1,1)$ with the gauges $\varphi_1=x-y$ and $\varphi_2=-x+2y$. For him the push is $b_1-b_2$. So he wrote $\varphi_1-\varphi_2=(x-y)-(-x+2y)=2x-3y$.

![Figure 3. Two clerks, one push, two answers. Each one worked without a mistake.](figs/03-en.svg)

The clerks compared their papers and turned pale. They asked for the right answer. But there isn't one. Each choice of a basis gives a match between $V$ and $V^{*}$ that loses nothing, but different bases can give different matches. Nobody can say which gauge belongs to a push as long as nobody says which basis is meant. Equal dimensions are not enough.

Then the professor gave them the second task: "Write down the inspector who belongs to the push $(1,0)$." Both wrote the same line: he says $a$ for the gauge $ax+by$. For the inspector is made by the rule "take the reading at this push", and in this rule no rod occurs. Everybody who follows it comes to the same inspector. That is why one need not keep a push and its inspector apart, and writes $V^{**}=V$.

| From | To | Same dimension? | Does one need a basis for the match? |
|---|---|---|---|
| pushes $V$ | gauges $V^{*}$ | yes | yes, and different bases can give different matches |
| pushes $V$ | inspectors $V^{**}$ | yes | no, the rule is $\operatorname{ev}_v(\varphi)=\varphi(v)$ |

Mathematicians call a match of the second kind **natural**: its rule asks for no choice.

![Figure 4. The road from V to its dual space needs a basis, and so does the next one. The road at the bottom goes straight to the double dual and needs none.](figs/04-en.svg)

Do the two roads in Figure 4 arrive at the same inspector? That depends on the bases. The first clerk takes $(1,0)$ to the gauge $x$. If he stays with his basis $x$, $y$, the next step takes him to the inspector who says 1 for $x$ and 0 for $y$. That is the one with the push $(1,0)$, and the lower road ends there too. But suppose that the second clerk does the next step, with the basis $\varphi_1$, $\varphi_2$. For him $x$ is $2\varphi_1+\varphi_2$, so he comes to the inspector who says 2 for $\varphi_1$ and 1 for $\varphi_2$. That one has the push $2b_1+b_2=(5,3)$ in his pocket.

## A film and a spectator

A table that one can read in both ways stands behind many recommendations. Describe a film by two numbers, for example 3 good jokes and 1 chase. Describe a spectator by two numbers too: he gives 2 points for each joke and 1 for each chase. Then this film gets $2\cdot3+1\cdot1=7$ points from him.

For the cinema the spectators are gauges, and the films pass by. For the maker of the film, the film is the inspector, and it goes past the spectators to find out who would like it. Programs that suggest films can work with such lists, only longer ones. They guess the numbers from old votes.

## An inspector without a push

On the endless shelf the story has another end. Here $V$ is the space of all polynomials. In the last tale we met its coefficient gauges, one for each power, and the gauge $\sigma$ that shows the sum of all coefficients. No mixture of the others makes $\sigma$. So the coefficient gauges and $\sigma$ together are independent, and they are part of a basis of $V^{*}$. This last step we take on trust. It is the promise from Chapter 1 that each independent family can be extended to a basis.

Now one may choose the answers of an inspector freely on such a basis. Let $\theta$ (say "theta") say 0 for each coefficient gauge, 1 for $\sigma$, and 0 for every other member of the chosen basis. Which polynomial does he have in his pocket? All its coefficients must be 0, because he says so. So it is the polynomial 0. But then the sum of the coefficients is 0 too, and he says 1.

![Figure 5. The inspector says 0 for each single coefficient and 1 for their sum. No polynomial can do that.](figs/05-en.svg)

So his pocket is empty. On an endless shelf the vectors are still inspectors, and different ones are different, but some inspectors have no vector. Every space of infinite dimension has such an inspector, and one finds him in the same way: take a basis, its coordinate gauges, and for $\sigma$ the gauge that shows 1 for each member of the basis. Each time we lean on the promise about bases. It says that $\theta$ exists, but it does not tell us his answers for all gauges.

## The road so far

![Figure 6. From a book on its side to an inspector with an empty pocket.](figs/06-en.svg)

The professor paid for a new sandwich. The meter reader took his book back, looked for a long time at the turned page, and then drew a small arrow in each of its two margins.

::: {.verse}
**Overtime**

| The rows had orders: read across.
| The columns: read straight down.
| Both found the same nine numbers there,
| And each one got a crown.
:::

One page of the book has almost nothing but zeros. Oliver wanted to tear it out, since it says nothing. "Leave it," said the meter reader. "That one describes a place where I have never been." What can one learn from gauges that show nothing at all?

## The mathematical secret

> **Double dual.** Let $V$ be a vector space over a field $F$. Its double dual is $V^{**}=(V^{*})^{*}$, the space of the linear functionals on $V^{*}$.
>
> **Evaluation.** For $v$ in $V$, the map $\operatorname{ev}_v:V^{*}\to F$, $\operatorname{ev}_v(\varphi)=\varphi(v)$, is linear, so it lies in $V^{**}$. The map $E:V\to V^{**}$, $E(v)=\operatorname{ev}_v$, is linear too.
>
> **One to one.** For each $V$ the map $E$ is one to one: for each $v\neq0$ there is a $\varphi$ in $V^{*}$ with $\varphi(v)\neq0$.
>
> **Finite dimension.** If $V$ has finite dimension, then $E$ is an isomorphism. It is defined without a basis, and one writes $V^{**}=V$.
>
> **Infinite dimension.** If $V$ has infinite dimension, then $E$ is not onto. (The proof uses that each independent family can be extended to a basis.)

The two stars in $V^{**}$ say: take the dual space, and then the dual space of that. $\operatorname{ev}_v(\varphi)$ is read "evaluation at $v$, applied to phi".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Evaluation at $v$ | An inspector with one push in his pocket | To turn a vector into a functional |
| Double dual | The book on its side | To exchange the parts of gauge and push |
| One to one | Some gauge always sees the difference | To test whether two vectors are equal |
| $V^{**}=V$ | The pocket is never empty | To read a theorem again with $V$ and $V^{*}$ exchanged |
| $V$ and $V^{*}$ | Two clerks with two answers | Not to match them without naming a basis |
| Endless shelf | The inspector with an empty pocket | To know where the equality ends |

## Think about it

1. The inspector with the push $(1,2)$ comes to the gauge $3x-y$. What does he write? Name another gauge for which he writes the same.
2. A stranger says 4 about the gauge $x+y$ and 2 about the gauge $x-y$. Which push does he carry?
3. A third clerk uses the rods $(1,0)$ and $(0,-1)$. Which gauge does he write for $(1,0)$, and which one for $(0,1)$? With which clerk does he agree?

::: {.answers}
**Answers.** 1. He writes $3\cdot1-2=1$. The gauge $x$ also gives him 1, and so does each gauge $ax+by$ with $a+2b=1$. 2. The two gauges add up to $2x$, so $2x=6$ and $x=3$. Their difference is $2y=2$, so $y=1$. He carries $(3,1)$. 3. His dual basis is $x$ and $-y$. For $(1,0)$ he writes $x$. The push $(0,1)$ is $-1$ times his second rod, so he writes $-1\cdot(-y)=y$. He agrees with the first clerk on all pushes, although his rods are different. So different bases may give the same match, but they need not.
:::

## History notes

**The professor of the art trade.** People could see that a construction does not depend on a choice long before they had a word for it. In 1942 Samuel Eilenberg and Saunders Mac Lane gave a meaning to "natural isomorphism", and in 1945 they published the general theory of categories. MacTutor reports that Eilenberg had a second life as a collector and dealer of art from South and Southeast Asia, and that people in that trade knew him as "Professor". In 1987 he gave a large part of his collection to the Metropolitan Museum in New York. The museum in turn gave money for a visiting professorship in mathematics at Columbia University.

*Source: MacTutor History of Mathematics Archive, "Samuel Eilenberg".*
