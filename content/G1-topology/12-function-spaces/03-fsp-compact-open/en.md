---
title: The Map of the Endless Road
form: 2
quote: "I am to stand where the map is wrong by one degree. So far I have seen a great deal of the country."
by: "A red flag, on Oliver's bicycle"
---

The order was written on a strip of paper. It had come in eleven parcels, and the twelfth was still in the post. It came from a country that has one road. The road begins at mile $0$, runs straight ahead and never ends, and the people there do not like to waste paper on anything short.

They wanted a machine that gives the temperature at each mile. Ascoli built one, and then a better one, and so on. The errors were easy to describe. At mile $x$ map number $n$ was wrong by $\frac xn$ degrees. So map $10$ was perfect at the start, wrong by half a degree at mile $5$ and wrong by a whole degree at mile $10$.

"One degree is too much," said Ascoli, and he sent Oliver with a bicycle to find the place where the map was wrong by one degree and to put a red flag there. Oliver rode $20$ miles a day. Ascoli made $30$ maps a day and sent each one after him. The place that Oliver was looking for lay at mile $10$ on map $10$, at mile $30$ on map $30$, and at mile $60$ on map $60$. The faster Ascoli worked, the faster it ran away.

If there is always a place on the road where the map is bad, must we throw all these maps away?

![Figure 1. Oliver on the evening of the second day, just before mile 40. By now map 60 has come, so the red flag belongs at mile 60.](figs/01-en.svg)

::: {.verse}
**Oliver Rides After the Error**

| I pedalled hard from mile to mile
|     To catch the bad degree.
| It waited for a little while
|     And then ran on from me.
|
| Each time the postman rang his bell
|     He brought a better sheet.
| The bad mile moved ahead as well,
|     And I had weary feet.
|
| I met a goat, a cart, a nun,
|     A lady with a flute.
| The bad mile was the only one
|     That gave me no salute.
:::

## Nobody walks the whole road

Ascoli counted by the second decree of the King from Tale 12.2: one number for all inputs, or nothing. He looked for the largest error on the whole road, and there was none, because $\frac xn$ grows above every bound. So he picked up a box and began to throw maps into it.

On the third evening Oliver came back with a sunburnt nose and stopped him. He had met many people on the road, and not one of them was going to its end. The baker drove from mile $2$ to mile $9$. A pedlar walked up to mile $100$ and turned round. Each of them needed a map for one stretch with a first mile and a last one. Alice worked it out for two such stretches.

| Map | Wrong by one degree at | Largest error up to mile 10 | Largest error up to mile 100 | Largest error on the whole road |
|---:|---:|---:|---:|---|
| 10 | mile 10 | 1 degree | 10 degrees | no bound |
| 100 | mile 100 | 0.1 degree | 1 degree | no bound |
| 1000 | mile 1000 | 0.01 degree | 0.1 degree | no bound |

In the third column the errors go to $0$, and in the fourth as well. The pedlar has to order a later map than the baker, but he gets one. Oliver was right, and Ascoli took the maps out of the box again.

![Figure 2. The errors of the maps 10, 20, 50 and 100. Each line reaches one degree sooner or later. On the grey stretch up to mile 10 they all go down to 0 together.](figs/02-en.svg)

## Three inspectors

So there are three ways to inspect a row of machines. The first inspector chooses single inputs, as the slips of Tale 12.1 do. The third one demands one number for the whole library of inputs. Between them stands a new one. He chooses a stretch and demands one number for the whole stretch.

What is a stretch if the inputs are not on a road? Chapter 5 had the word for it. A set is compact if, from any collection of open rugs that covers it, finitely many rugs already cover it. On a road each piece with both its ends is compact. The endless road is not. Lay one rug from the start to mile $1$, one to mile $2$, one to mile $3$ and so on. Together they cover the road, but any finitely many of them come to an end somewhere. So the second inspector chooses any compact set $K$ of inputs. A row of functions **converges compactly** to $f$ if on each compact $K$ the largest gap between $f_n$ and $f$ goes to $0$.

![Figure 3. What each inspector looks at: single inputs, one stretch as a whole, or everything.](figs/03-en.svg)

| Row of machines | Limit | At single inputs | On each compact stretch | On the whole library |
|---|---|:---:|:---:|:---:|
| the mountain of Tale 12.2 | 0 | yes | no | no |
| $\frac xn$ on the endless road | 0 | yes | yes | no |
| $\frac{\sin x}n$ on the endless road | 0 | yes | yes | yes |

In the last row $\sin x$ swings between $-1$ and $1$ all along the road, so machine $n$ is nowhere wrong by more than $\frac1n$. The mountain fails with the second inspector because he can choose the whole day from midnight to midnight, and there it keeps its height of $1$. A row that passes the third inspector also passes the second, and one that passes the second also passes the first, since a single input is a compact set. If the whole library of inputs is compact, the second inspector can choose all of it, and then he and the third are equally strict.

Continuity is safe with the second inspector. On each stretch the convergence is uniform, so by the three planks the limit has no jump there. Each mile of the road lies inside some stretch that reaches a little further, so the limit has no jump anywhere.

## A gate instead of a ruler

Up to now each inspector has carried a ruler, because "wrong by one degree" is a distance between two answers. But this is Topolia. There are machines whose answers lie in a place where nobody has a ruler, and such a place has nothing but its list of open sets. Can one still say that two of these machines are near each other?

Ascoli took a new kind of slip out of his pocket. The old slip had tests at single inputs: the answer at $x$ must lie in the open set $U$. The new one has a test for a whole compact set $K$: all answers on $K$ must lie in $U$. In a picture this is a gate. It stands over the stretch $K$, its opening is $U$, and the graph has to go through without touching the beam above or the sill below.

![Figure 4. A gate over the stretch K with the opening U. The blue graph passes. The orange one is inside at both ends of K, but it leaves the opening in between.](figs/04-en.svg)

The set of all continuous machines that pass is written $V(K,U)$. A slip may have several gates, but again only finitely many. The topology that we get is called the **compact-open topology**, because each gate has a compact set below and an open set at the side. No distance occurs in it.

## Why the stretch must be compact

Take the row $\frac1x-\frac1n$ for the miles $x$ from $1$ on. It converges to $\frac1x$ in the strictest way, since the gap is $\frac1n$ at each mile. Now put up an unlawful gate: "on the whole road from mile $1$ on, the answers must be above $0$." The machine $\frac1x$ passes. Machine $100$ of the row fails, because at mile $200$ it says $\frac1{200}-\frac1{100}=-\frac1{200}$. Machine $n$ fails at mile $2n$ in the same way. This gate would send away a row that satisfies even the King.

![Figure 5. The curve 1/x stays above 0, but the room under it shrinks to nothing. Up to mile 10 the grey strip of height 1/10 fits under it. Machine 5 of the row is the same curve, moved down by one fifth, and it goes below 0 after mile 5.](figs/05-en.svg)

On the stretch from $1$ to $10$ this cannot happen. There $\frac1x$ has a smallest value, $\frac1{10}$. So there is some room below the graph, and from machine $11$ on the whole row passes.

This is what compactness does for us, and not only for $\frac1x$. Let any continuous graph go through a gate over a compact $K$. At each input it has some room to the beam and the sill. The graph does not jump, so on a small rug round this input at least half of that room is left. Finitely many of these rugs cover $K$, and the smallest of their finitely many rooms is there over the whole of $K$ at the same time.

## Two descriptions, one topology

Now suppose that the answers do have a ruler. Then we have two ways to speak about nearness: the largest gap on $K$, or gates. **They give the same open sets.** One half we have just seen. A graph in a gate has some room, and a machine with a smaller gap than this room passes too.

For the other half Alice had to build gates that force a small gap. She took ten miles of road and wanted every machine that passes to be within one degree of the true temperature. She cut the stretch into pieces so short that on each of them the temperature stays inside a window one degree high, and she made each window into a gate.

![Figure 6. Ten miles in six pieces, each with a window one degree high. A graph that goes through all six gates is nowhere wrong by a degree.](figs/06-en.svg)

If a machine passes all the gates, then at each mile its answer and the true temperature lie in the same window. So they differ by less than one degree. Six gates were enough here, and for any continuous temperature on any compact set finitely many are enough. That is the rule of the rugs again: round each mile there is a rug on which the temperature stays in one window, and finitely many rugs cover $K$.

There is a present inside this theorem. The gates do not know which ruler we use. In Chapter 10 a long ruler was cut off at $1$, and the short one had the same open sets as the long one. Then both have the same gates too. So a row of machines that arrives on each compact stretch by one of these rulers arrives by the other as well.

## A library with three machines

The gates were made for places without a ruler, and so far we have not used them in any. The smallest such place has a library that fits on a postcard. It has only two points $a$ and $b$, and its open sets are $\varnothing$, $\{a\}$ and $\{a,b\}$. A ruler would give $a$ and $b$ a distance, and then each of them would have a small neighbourhood without the other. But here every neighbourhood of $b$ contains $a$.

A machine takes $a$ or $b$ and answers $a$ or $b$. Machine A always answers $a$, machine B always answers $b$, and machine I gives back what it was given. When is such a machine continuous? Without a ruler we use the test of Tale 2.1: for each open set of answers, the inputs that get an answer in it must form an open set. For $\varnothing$ and $\{a,b\}$ this is always so. There remains the open set $\{a\}$.

| Machine | Answer to $a$ | Answer to $b$ | Inputs with the answer $a$ | Continuous? |
|---|:---:|:---:|:---:|---|
| A | $a$ | $a$ | $\{a,b\}$, open | yes |
| I | $a$ | $b$ | $\{a\}$, open | yes |
| B | $b$ | $b$ | $\varnothing$, open | yes |
| the swap | $b$ | $a$ | $\{b\}$, not open | no |

So the library holds three machines. The gate "$a$ must get the answer $a$" lets A and I pass. The gate "$b$ must get the answer $a$" lets only A pass, and so does the gate that asks this of both. A gate with the opening $\{a,b\}$ lets everybody pass, and one with the opening $\varnothing$ nobody. There are no others, and the open sets of the library are $\varnothing$, $\{A\}$, $\{A,I\}$ and $\{A,I,B\}$.

![Figure 7. The whole library of the place with two points. Each frame is an open set. The empty set is open too, but there is nothing in it to draw. The only open set with B in it contains all three machines.](figs/07-en.svg)

We have a sense of near and far among machines, and no number was used.

Engineers live with the second inspector. The function $e^x$, which describes growth, is often replaced by the sum $1+x+\frac{x^2}2+\frac{x^3}6$ and so on, cut off somewhere. Cut off after $x^{10}$, it is wrong by less than $0.00000003$ for all $x$ from $0$ to $1$. At $x=10$ the same sum is wrong by about $9184$. With the terms up to $x^{30}$ the error at $10$ is about $0.002$, and at $100$ it is still gigantic. Each stretch gets a good sum, and no sum is good for the whole line. So an honest handbook prints beside each formula the stretch on which it may be used.

## The road so far

![Figure 8. From the bad mile that runs away to a topology without a ruler.](figs/08-en.svg)

Ascoli bought a rubber stamp. Since that day each map for the endless road carries the words "Which stretch, please?", and the country pays by return of post, although each banknote arrives in pieces.

::: {.verse}
**The Three Inspectors**

| One man looks at a stone or two
|     And stamps the paper: good.
| One wants it right the whole road through,
|     As no map ever could.
|
| The new one says: "Give me a stretch
|     With both its ends in view.
| The gate stands open. If your sketch
|     Stays in it, you are through."
|
| He has no ruler in his coat,
|     No number in his book.
| If all goes through, he makes a note,
|     And that is all it took.
:::

We can now say of a whole machine that it lies in an open set, just as we say it of a point on a road. Oliver looked at the machine in his hands, and then at the slot of the next one. If a machine is a point, can one put it into the slot of another machine?

## The mathematical secret

> **Definition.** Let $X$ and $Y$ be topological spaces. For $K\subseteq X$ compact and $U\subseteq Y$ open let $V(K,U)=\{f\in C(X,Y) : f(K)\subseteq U\}$. The **compact-open topology** on $C(X,Y)$ is the topology with these sets as a subbasis.
>
> **Definition.** Let $(Y,d)$ be a metric space. In the topology of **compact convergence** the sets $\{g : \sup_{x\in K}d(f(x),g(x))<\varepsilon\}$ with $K$ compact and $\varepsilon>0$ form a neighbourhood basis of $f$.
>
> **Theorem.** If $Y$ is a metric space, these two topologies on $C(X,Y)$ are equal.
>
> **Comparison.** On $C(X,Y)$ the pointwise topology is contained in the topology of compact convergence, and this one is contained in the topology of the uniform metric. If $X$ is compact, the last two are equal. If $X$ is discrete, the first two are equal.
>
> **Proposition.** If $Y$ is Hausdorff, so is $C(X,Y)$. If $X$ is locally compact and continuous $f_n$ converge compactly to $f$, then $f$ is continuous.

How to read the signs: $f(K)\subseteq U$ says that all answers on $K$ lie in $U$. The gate over a single input, $V(\{x\},U)$, is the old slip with one test. A subbasis is the stock of single gates from which the slips are made. A neighbourhood basis of $f$ is a collection of neighbourhoods of $f$ such that each neighbourhood of $f$ contains one of them. A space is discrete if each single point is an open set. Hausdorff means that two different points have neighbourhoods without a common point (Chapter 6). Locally compact means that each point has a compact set round it with room on all sides (Chapter 5).

The proof of the theorem is the one in the story, with one more step: from each piece one takes its closed part inside $K$, so that the piece is compact and may carry a gate.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Compact convergence | A good map for each stretch | Accept rows that are never good everywhere at the same time |
| Gate $V(K,U)$ | A graph goes through an opening over $K$ | Compare machines without a ruler |
| Compact below | A smallest value, so some room | Make sure that near machines pass the gate too |
| Two descriptions | Six windows along ten miles | Change between distances and open sets |
| Finite library | Three machines, four open sets | Check a definition by hand |

## Think about it

1. The country builds a wall at mile $500$, and the road ends there. Which inspectors are satisfied with the row $\frac xn$ now?
2. In the compact-open topology, why may a slip have only finitely many gates? Try the row $\frac xn$ with one gate for each mile $1$, $2$, $3$ and so on.
3. In the library with three machines, the row I, I, I and so on converges to I. Does it converge to another machine as well?

::: {.answers}
**Answers.** 1. All three. The largest error on the whole road is now $\frac{500}n$ degrees, and it goes to $0$. With both ends in place the whole road is compact, so the second and the third inspector ask for the same thing. 2. With infinitely many gates one could write a slip that no machine of the row passes. For example, let the gate over mile $k$ demand an answer between $-\frac1k$ and $\frac1k$. The machine $0$ passes. Machine $n$ says $\frac nn=1$ at mile $n$, which is not below $\frac1n$. So each machine fails somewhere, although the maps get better on every stretch. 3. Yes, it converges to B. The only open set that contains B is the whole library, and I lies in it. A row can have two limits here because the place $\{a,b\}$ is not Hausdorff.
:::

## History notes

**A distance between anything and anything.** Maurice Fréchet was taught at school by Jacques Hadamard, who went on setting him problems by letter and corrected them so severely that the pupil lived in fear of them. In the thesis that he submitted on 2 April 1906 Fréchet studied operations that can be applied to objects of any kind: points, lines, functions, numbers, surfaces. For this he introduced spaces in which any two objects have a distance. The name metric space came later, from Hausdorff. In such a space a whole function is one point, as in Ascoli's library. This tale took the next step and put the ruler away.

*Source: J. J. O'Connor and E. F. Robertson, "Maurice René Fréchet", MacTutor History of Mathematics Archive.*
