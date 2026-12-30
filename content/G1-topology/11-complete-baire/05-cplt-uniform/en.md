---
title: A Strip of Cloth Along the Diagonal
form: 2
---

After eleven years on the road, Baire's coat was washed, and nobody had looked into the pockets first. What came out of the tub besides the coat was a square of cloth, and Baire turned pale when he saw it. It was his chart of distances.

Good road books have such a chart on the last page. The places of the road stand along the lower edge, and the same places stand again along the left edge, from below to above. If you want to know how far it is from the place $x$ to the place $y$, go to the right as far as $x$ and up as far as $y$. There stands the number. On Baire's chart, somebody had also coloured the numbers with care: orange for all distances under $1$ kilometre, a darker orange for all under half a kilometre, and so on. The numbers had gone down the drain. The colours were fast.

Oliver, who had done the washing, asked what the chart was still good for. This is the question that he had asked himself the evening before, only that he had not yet known how one gets rid of the numbers.

## What the colour still knows

Each point of the cloth is a pair of places. Along the diagonal lie the pairs $(x,x)$, each place with itself. The pairs with a distance under $1$ make a strip along the diagonal, and the pairs under $\frac12$ make a strip of half the width inside it.

![Figure 1. The washed chart. The orange strips are the pairs of places that are nearer than 1 and nearer than 1/2. They are open, so their edges are dashed. Above x stand all places that are near to x in the sense of the wide strip.](figs/01-en.svg)

Go up from a place $x$ and look which $y$ are coloured. These are the neighbours of $x$. So every strip gives each place a region around it, and from the regions one knows which sets are open. The open sets have survived the wash.

But the strips know more. A list of open sets can say of one place what it means to come near to it. It cannot say that Alice is as near to Baire here as Oliver is to the post office there, because each place has its own regions, and nothing ties them together. A strip is one single piece of cloth for all places. If two pairs lie in the same strip, they are near in the same sense, wherever they are.

::: {.verse}
**The Chart That Was Washed**

| The numbers all went down the drain,
|     The coloured stripes stayed on.
| I know who's near me, all the same,
|     Although the miles are gone.
|
| And what is near for me, right here,
|     Is near for you, out there.
| One stripe will do for every house
|     And treats them fair and square.
:::

To see that this is really more, one can make a second chart. In the first tale there was a telescope beside the endless road, and the distance of two houses was the angle between them. That ruler had the same open sets as the kilometres. Now look at two houses that are $1$ kilometre apart.

| From house | to house | on the road | with the telescope |
|---:|---:|---:|---:|
| 0 | 1 | 1 km | 45° |
| 1 | 2 | 1 km | 18.4° |
| 2 | 3 | 1 km | 8.1° |
| 5 | 6 | 1 km | 1.8° |
| 10 | 11 | 1 km | 0.52° |
| 100 | 101 | 1 km | 0.0057° |

On the chart of the telescope the strip of all pairs under $10$ degrees is narrow near house $0$ and becomes wider and wider far out. However few degrees you allow, far out on the road there are houses a kilometre apart, and even a thousand kilometres, that count as near. So no strip of the telescope fits into the strip of $1$ kilometre. The two charts have the same open sets and different strips.

![Figure 2. Two charts of the same road. On the left the pairs that are nearer than 1 kilometre, on the right the pairs that are nearer than 10 degrees.](figs/02-en.svg)

## Rules for people without numbers

If there are no numbers any more, how does one know that a coloured cloth is a chart of nearness, and not a tablecloth? Professor Abel asked this from behind the clothes line. Alice wrote down what the strips of a ruler can do, and then she crossed out the ruler. Three rules were left.

1. The diagonal is coloured. Everybody is near to himself.
2. A strip that is folded over the diagonal is a strip again. If $x$ is near to $y$, then $y$ is near to $x$.
3. For each strip there is one that is half of it: two steps in the narrow strip make at most one step in the wide one.

The third rule does the work. With a ruler it is easy to keep. Two steps, each shorter than $\frac12$, are together shorter than $1$, since a detour is never shorter than the direct way. Without a ruler it is all that is left of this law.

![Figure 3. The third rule. From x to y and from y to z are steps in the narrow strip. The pair of x and z then lies in the wide strip.](figs/03-en.svg)

Two more rules are for the housekeeping. A set of pairs that contains a strip counts as a strip too, and the common part of two strips is a strip. We know this from the sieves of Chapter 8: the strips form a **filter**. A collection of sets of pairs that keeps all these rules is called a **uniform structure**, and a land with one is a **uniform space**. The sets of pairs in it are called **entourages**, a French word for the people around somebody.

"Strip" is only our picture. Because of the first rule of housekeeping, the set of all pairs with $|x-y|<1+|x|$ is an entourage of the road too, though it gapes like the mouth of a crocodile. It contains the strip $|x-y|<1$, and that is enough.

## Four houses

Do the rules mean anything if there are only four houses, with the numbers $1,2,3,4$? Oliver coloured a chart with sixteen squares. Two houses should be near if they stand side by side, or if they are the same. He knew this from every village.

The diagonal is coloured, and the chart can be folded. But Oliver's chart has no half. House $1$ is near to $2$, and $2$ is near to $3$, so with two steps one gets to $3$, and house $3$ is not near to $1$. If this chart is the narrowest strip that one has, the third rule is broken. In everyday life we live with this and call it a neighbourhood. In a uniform space it is not allowed.

Alice coloured another chart. She put $1$ and $2$ in one block, $3$ and $4$ in another, and called two houses near if they are in the same block. Two steps, or a hundred, do not lead out of a block. This strip is its own half.

![Figure 4. Two charts of four houses. On the left, two steps lead from house 1 to house 3, which is not coloured. On the right, nobody leaves the block.](figs/04-en.svg)

| Chart of four houses | 1 diagonal | 2 fold | 3 half |
|---|---|---|---|
| side by side | yes | yes | no |
| blocks $\{1,2\}$ and $\{3,4\}$ | yes | yes | yes |
| only the diagonal | yes | yes | yes |
| all sixteen squares | yes | yes | yes |

For finitely many houses there is nothing else. The common part of all strips is then a strip itself, the narrowest one, so it has to be its own half. Whoever can be reached by steps is then near already, and the houses fall into blocks. Four houses can be put into blocks in $15$ ways, so there are $15$ uniform structures. On the endless road it is different, because there each strip has a narrower one, for ever.

::: {.verse}
**Next Door to Next Door**

| "I'm near to you, you're near to him,
|     So he is near to me."
| Say this a thousand times or so,
|     And you are in the sea.
|
| So if you want to take two steps
|     And still be by my side,
| Then ask for nearness of a kind
|     That is but half as wide.
:::

## What one can do with a washed chart

Baire had calmed down a little. He asked for three things that he used to do with the numbers, and it turned out that he had never needed them.

The first was a promise that holds everywhere. A machine that turns $x$ into $f(x)$ is continuous if near places go to near places, but how near is near enough may be different at each place. It is **uniformly continuous** if one strip is enough for all: for each strip $V$ at the exit there is a strip $U$ at the entrance, and all pairs in $U$ go to pairs in $V$. The machine that doubles is of this kind. The machine $x^2$ on the endless road is not, as a step of $0.1$ shows.

| Step | from 1 to 1.1 | from 10 to 10.1 | from 100 to 100.1 |
|---|---:|---:|---:|
| what $x^2$ makes of it | 0.21 | 2.01 | 20.01 |

The second was the test for a walk. In a Cauchy walk, all stops from some stop on are near to each other. Call these stops $A$. Then all pairs of two stops from $A$ are a set $A\times A$, and on the chart they lie in a square on the diagonal. So the test says: for each strip, some square of late stops fits into it. If one has no list of stops, one takes a filter as in Chapter 8, a sieve with finer and finer meshes. It is a **Cauchy filter** if for each strip it has a set $A$ such that $A\times A$ fits into the strip.

![Figure 5. The test for a walk. The stops 1/2, 3/4, 7/8 and so on. The square of all stops from the first one on does not fit into the strip of all pairs that are nearer than 0.2, but the square of all stops from the third one on does.](figs/05-en.svg)

The third was completeness: each Cauchy filter arrives at a place. For the strips of a ruler this is the same as before with walks. So we can correct what we said in the first tale. Completeness does not belong to the open sets, but it does not need the kilometres either. It belongs to the strips. The road of the kilometres and the road of the telescope have the same open sets, and only the first one is complete.

| | Ruler | Strips | Open sets |
|---|---|---|---|
| How far is it from $x$ to $y$? | yes | no | no |
| Are the pair $x,y$ here and the pair $u,v$ there near in the same sense? | yes | yes | no |
| Uniformly continuous, Cauchy, complete | yes | yes | no |
| Continuous, arriving, connected, compact | yes | yes | yes |

From left to right one can always go. The ruler makes its strips, and the strips make their open sets. Something is forgotten in each step, and there is no way back that one could rely on.

## Strips where no ruler has ever been

Some lands get their strips for nothing. If one can add and subtract in a land, and both are continuous, one needs only the regions around $0$. Take such a region $V$ and call $x$ and $y$ near if $y-x$ lies in $V$. One region at one place is carried to all places. Each topological group has strips in this way, and so it also has Cauchy filters and a completion.

What the completion looks like depends on the strips. In the Kingdom of Fractions one can add and subtract. With the usual regions around $0$ one gets the usual strips, and their completion is the real line. But here is another chart of the same kingdom. Choose the number $5$. Two fractions are near if their difference is $5$ times a fraction without the factor $5$ below the line, nearer if it is $25$ times such a fraction, then $125$ times, and so on. On this chart $7$ and $132$ are near neighbours, because their difference is $125$, and $7$ and $8$ are strangers.

![Figure 6. The chart for 5, for the houses 0 to 49. Light orange are the pairs whose difference can be divided by 5, and dark those whose difference can be divided by 25. The diagonal is there, but nothing looks like a strip any more.](figs/06-en.svg)

The three rules are kept, and the third one costs nothing: if two differences can be divided by $25$, their sum can be too. A fraction was never so far from a kilometre, and still it makes sense to ask which walks arrive. Look at this one.

| Stop $x$ | difference to the stop before | $x^2+1$ |
|---:|---:|---|
| 2 | | $5$ |
| 7 | $5$ | $50=25\cdot2$ |
| 57 | $50=25\cdot2$ | $3250=125\cdot26$ |
| 182 | $125$ | $33125=625\cdot53$ |
| 2057 | $1875=625\cdot3$ | $4231250=3125\cdot1354$ |

One can go on like this for ever, with at least one more factor $5$ in each line. (That there is always a next number needs a proof, which we leave out.) So it is a Cauchy walk of the chart for $5$. It would have to arrive at a house whose number has the square $-1$, and no fraction is like that. Again there is an empty place at the end of a perfectly good walk. The completion that fills these places is called the **5-adic numbers**. It is a different land from the real line, though it was made from the same fractions, by the same method. Only the strips were different.

Which lands can have strips at all? If a Hausdorff land has a uniform structure, one can paint in it: for each closed set and each place outside there is a continuous function that is $0$ at the place and $1$ on the set. Such lands are called completely regular. The other direction is also true. If there are enough such paintings, each painting $f$ gives strips, all pairs with $|f(x)-f(y)|<\varepsilon$, and these strips and their common parts give back the open sets. The first direction has a longer proof, and we leave it out.

And there are lands with strips for which no ruler can ever be made. Take one light switch for each real number. A point of the land says for each switch whether it is on or off. Two points are near if they agree at some finite list of switches, and each finite list gives a strip. Suppose that a ruler had the same open sets. Look at the point where all switches are off, and at the region of all points nearer than $1$ to it, then nearer than $\frac12$, than $\frac13$, and so on. For each region there is a finite list of switches, and whoever has these off is inside. Put the lists one behind the other. They make one long list, and no list contains all real numbers, so some switch is on none of them. Turn on this switch and no other. The new point lies in every region. Its distance from the first point would be smaller than each $\frac1n$, so it would be $0$, although they are two different points. No ruler says that. This land is written $\{0,1\}^{\mathbb R}$.

![Figure 7. The switches. The lists for the regions 1, 1/2, 1/3 and so on leave out a switch. The point with only this switch on lies in all the regions.](figs/07-en.svg)

## The road so far

![Figure 8. From the ruler to the strips, and from the strips to the open sets. The words in the middle box are the ones of this chapter, and they do not need the numbers.](figs/08-en.svg)

Baire folded the chart along the diagonal, where the second rule makes both halves fit, and put it back into the clean pocket. With the ordinary strips the fractions now had their real line, and on it, at $1.41421\ldots$, stood a house with a lamp in the window. He came eleven years late for tea. He knocked, the door was opened, and he wrote his second line under *Arrivals*. Oliver was thinking of the tub. If one can wash the numbers out of a chart, what else of this chapter can one do at a kitchen table, with paper, scissors and a piece of string?

## The mathematical secret

> **Uniform structure:** a filter $\mathcal U$ on the set $X\times X$ such that
>
> 1. each $U\in\mathcal U$ contains the diagonal $\Delta=\{(x,x):x\in X\}$,
> 2. if $U\in\mathcal U$, then $U^{-1}=\{(y,x):(x,y)\in U\}\in\mathcal U$,
> 3. for each $U\in\mathcal U$ there is a $V\in\mathcal U$ with $V\circ V\subseteq U$.
>
> **Open sets:** $N$ is a neighbourhood of $x$ if it contains a set $U[x]=\{y:(x,y)\in U\}$ with $U\in\mathcal U$.
>
> **From a metric:** all sets that contain one of the sets $U_\varepsilon=\{(x,y):d(x,y)<\varepsilon\}$ with $\varepsilon>0$. **From a topological group:** all sets that contain one of the sets $\{(x,y):x^{-1}y\in V\}$ with a neighbourhood $V$ of the neutral element.
>
> **Cauchy filter:** a filter $\mathcal F$ on $X$ such that for each $U\in\mathcal U$ there is an $A\in\mathcal F$ with $A\times A\subseteq U$. $X$ is **complete** if each Cauchy filter converges. For a metric space this is the same as completeness with sequences.
>
> **Theorem.** The topology of a Hausdorff space comes from a uniform structure exactly when the space is completely regular.

How to read the signs: $X\times X$ is the set of all pairs. $V\circ V$ is the set of all pairs $(x,z)$ for which there is a $y$ with $(x,y)\in V$ and $(y,z)\in V$, so two steps of $V$. In a group written with $+$, $x^{-1}y$ is $y-x$, and the neutral element is $0$. A filter on $X\times X$ is a collection of sets of pairs, not containing the empty set, in which each larger set and each common part of two sets is a member too.

If the common part of all entourages is only the diagonal, any two places can be told apart, and the space is Hausdorff. Alice's blocks of houses are an example where this fails.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Entourage | A strip along the diagonal of the chart | Near in the same sense for all places |
| Three rules | Diagonal, fold, half | Nearness without numbers |
| Slice $U[x]$ | Go up from $x$ and look at the colour | Get the open sets back |
| Uniformly continuous | One strip for the whole road | A promise that holds everywhere |
| Cauchy filter | A square that fits into the strip | Walks and more, without a ruler |
| Completion | Two charts of the fractions | Real numbers and 5-adic numbers |
| Completely regular | Enough paintings | Exactly the lands that can have strips |

## Think about it

1. In a village of five houses in a row, two houses are near if at most one house stands between them. Which of the three rules is broken, if this is the narrowest strip?
2. On the chart for $5$, which of the numbers $1$, $27$, $52$ and $627$ is nearest to $2$?
3. The machine $f(x)=\frac1x$ works on the road from $0$ to $1$, without the ends. Find for each strip at the entrance, however narrow, two places in it whose results are more than $1$ apart.

::: {.answers}
**Answers.** 1. The third one. From house $1$ to $3$ and from $3$ to $5$ are two steps, and between $1$ and $5$ there are three houses. The first two rules are kept. 2. The differences are $-1$, $25$, $50$ and $625$. The last one can be divided by $5$ four times, so $627$ is nearest. $27$ and $52$ are equally near, with $25$, and $1$ is a stranger. 3. Take $\frac1n$ and $\frac1{n+2}$. Their results are $n$ and $n+2$, so they are $2$ apart. The places themselves are nearer to each other than $\frac1n$, and for large $n$ this fits into each strip. So $\frac1x$ is continuous on this road, but not uniformly.
:::

## History notes

**Uniformity without distance.** Strips along the diagonal come from a book that André Weil published in 1937, with a title that already names both things: "On spaces with a uniform structure and on general topology". J. H. C. Whitehead reviewed it two years later. He writes that its object is to separate the idea of uniformity, in continuity and in convergence, from the idea of distance, and that it is a restriction if a topology has to be given by a metric. Weil belonged to the group that signed its books with the name Nicolas Bourbaki. Henri Cartan, another member, later described how they made the real numbers from the fractions: as one case of the completion of a topological group, and this one as a case of the completion of a uniform space. So they had only one post office for all addresses.

*Source: MacTutor History of Mathematics, "André Weil's books" (with the review by J. H. C. Whitehead) and "Bourbaki: the pre-war years".*
