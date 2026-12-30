---
title: Six Painters and One Wall
form: 2
quote: "A good painter begins with nothing and stops with nothing. The trouble is in the middle, where I have colleagues."
by: "Painter 3, on a ladder tied to pillar 5"
---

At noon on Saturday the ballroom of the hotel held six painters, five of whom Victor had borrowed, and six ladders on wheels. The wall was thirty-six metres long, with thirteen flat pillars numbered from $0$ to $12$. A river was to run along all of it. Painters 1, 2 and 3 had started at the left end, 4, 5 and 6 at the right end, and by four o'clock the two halves met at pillar $6$. The left half of the river was blue. The right half was green. Nobody had done anything wrong, for the order said only "water".

Then the shouting began. Whose colour goes over whose, and up to where?

How can six people paint one wall, so that nobody sees where one stops and the next begins?

## Where each one can reach

Professor Abel first wanted to know who can work where. Each ladder was tied with a rope to the foot of its own pillar, so that nobody could roll away with the wrong colour. Painter 1 stood at pillar $1$, painter 2 at pillar $3$, and so on up to painter 6 at pillar $11$. The rope let each of them work a little less than $2.8$ to each side, counted in pillars. So painter 3, at pillar $5$, reaches all places from $2.2$ to $7.8$, without the two ends. This is his **region**, and since the ends are missing it is **open**: around each place in it there is some room that also belongs to it. (The regions of painters 1 and 6 end with the wall itself. Behind that there is no wall, so nothing is missing there.) We call the regions $U_1,U_2,\dots,U_6$. Together they cover the wall.

![Figure 1. The wall with its pillars, the six regions, and the seam of the river at pillar 6. A place with an empty ring does not belong to the region.](figs/01-en.svg)

The regions overlap. At each place of the wall there are one, two or three painters who can reach it, and that was why they were shouting. Each of them wanted one line on the wall, with himself on one side of it. But wherever such a line runs, blue meets green there.

Oliver wanted to be fair. At each place all painters who reach it should mix their paint in equal parts. Two painters take a half each, three take a third each. Alice wrote down how much green there would be.

| Place | 4.1 | 4.3 | 5.7 | 5.9 | 6.1 | 6.3 | 7.7 | 7.9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Painters | 2, 3 | 2, 3, 4 | 2, 3, 4 | 3, 4 | 3, 4 | 3, 4, 5 | 3, 4, 5 | 4, 5 |
| Green part | 0 | 1/3 | 1/3 | 1/2 | 1/2 | 2/3 | 2/3 | 1 |

At $4.2$ painter 4 comes in, and he comes in with a full third. So the river leaps there from no green to a third, and it leaps again at $5.8$, at $6.2$ and at $7.8$. Instead of one edge it has four. What is fair to the painters is not good for the water.

![Figure 2. The green part with equal shares. It leaps each time a painter comes in or goes out.](figs/02-en.svg)

## Come in with nothing

It was the piano player who helped, without meaning to. He was practising for the evening, and he let one song die away while the next one grew. Alice listened. She could not say when the new song had begun. It must have begun with nothing.

So each painter $i$ gets a **share** $\varphi_i(x)$ at each place $x$, a number from $0$ to $1$ that says how much of the paint there is his. The shares may change from place to place, but without an edge, and they obey two rules. At each place the six shares add up to $1$:

$$\varphi_1(x)+\varphi_2(x)+\varphi_3(x)+\varphi_4(x)+\varphi_5(x)+\varphi_6(x)=1.$$

And the share of a painter is $0$ already before his region ends. Such a family of shares is called a **partition of unity**. Unity is an old word for the number $1$, and at each place the $1$ is cut into parts.

But how does one find six functions that add up to exactly $1$ everywhere? One doesn't, at first. One takes six functions that do not fit and mends them afterwards.

Give each painter a brush with a strength $\psi_i(x)$. It is $1$ near his pillar, up to a distance of $1$. Then it becomes weaker evenly, and from the distance $2.5$ on it is $0$. That is before his region ends at $2.8$. Of course these strengths don't add up to $1$. At pillar $3$ painter 2 has $1$, painters 1 and 3 have $\frac13$ each, and the sum is $\frac53$. So divide each strength by the sum:

$$\varphi_i(x)=\frac{\psi_i(x)}{\psi_1(x)+\dots+\psi_6(x)}.$$

At pillar $3$ this gives $\frac15$, $\frac35$ and $\frac15$, and these add up to $1$. They must, because a sum that is divided by itself is $1$. And the shares have no edge. The brushes have none, so their sum has none either. Where such a sum is not $0$, a small change of the brush and of the sum makes only a small change of the quotient.

| Place | Brushes 1, 2, 3 | Sum | Share 1 | Share 2 | Share 3 |
|---:|---|---:|---:|---:|---:|
| 1 | 1, 1/3, 0 | 4/3 | 3/4 | 1/4 | 0 |
| 2 | 1, 1, 0 | 2 | 1/2 | 1/2 | 0 |
| 2.5 | 2/3, 1, 0 | 5/3 | 2/5 | 3/5 | 0 |
| 3 | 1/3, 1, 1/3 | 5/3 | 1/5 | 3/5 | 1/5 |
| 3.5 | 0, 1, 2/3 | 5/3 | 0 | 3/5 | 2/5 |

![Figure 3. Above, the six brushes. Below, the six shares on top of each other. At each place they fill the height 1.](figs/03-en.svg)

So the sum must be nowhere $0$. At each place at least one brush has to be at work.

::: {.verse}
**Wet with Paint**

| Six painters stood and shouted loud
| Who was to stop, and where.
| "The wall," said one, "is mine to here."
| "No," said another, "there."
|
| The piano played one song away
| And let the next one in.
| It didn't start with half the noise.
| It started soft and thin.
:::

Now the river. Painters 1, 2 and 3 mix blue, painters 4, 5 and 6 mix green, and each of them puts on only his share. So the green part is $\varphi_4+\varphi_5+\varphi_6$.

| Place | 4.5 | 5 | 5.5 | 6 | 6.5 | 7 | 7.5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Green part | 0 | 1/5 | 2/5 | 1/2 | 3/5 | 4/5 | 1 |

![Figure 4. The river with shares. It needs three pillar widths to turn from blue to green, and there is no edge.](figs/04-en.svg)

The painters stopped shouting. Each could work with his own paint in his own region and forget the others. In general painter $i$ may have a whole picture $f_i$ of his own, on his region only. The picture on the wall is then

$$g(x)=\varphi_1(x)f_1(x)+\dots+\varphi_6(x)f_6(x),$$

where a painter who cannot reach $x$ counts as $0$. At each place $g(x)$ is a mixture of the pictures that exist there. If two of them agree, $0.7$ and $0.7$ for example, the mixture agrees with them: $\frac25\cdot0.7+\frac35\cdot0.7=0.7$.

## Stop before the edge

"And if my share is $0$ just at the end of my region?" asked painter 5, who did not like to waste wall. Why must it be $0$ some way before?

Because a painter knows his picture only inside his region, and near its edge anything may happen to it. Say that painter 5 is at a small distance $t$ from the end of his region. His share there is $t$, which goes nicely to $0$. But he paints more and more strongly towards the edge, with the strength $\frac1t$. At $t=\frac1{10}$ his part in the picture is $\frac1{10}\cdot10=1$, at $t=\frac1{100}$ it is $\frac1{100}\cdot100=1$, and so on up to the edge. Behind the edge it is $0$. That is a leap from $1$ to $0$, although his share had no edge at all.

![Figure 5. On the left the share is 0 only at the edge, and share times picture leaps. On the right the share stops earlier, and the leap is gone.](figs/05-en.svg)

So one looks at the places where a share is not $0$, together with all places to which they come arbitrarily near. This closed set is the **support** of the share. It has to lie inside the region, with its edge. For painter 3 the support goes from $2.5$ to $7.5$, both ends with it, and the region from $2.2$ to $7.8$. Between the two there is some room in which he does nothing, and nothing can happen there.

## The same thing without a ruler

On the wall the distances from the pillars gave us the brushes. In a world where nobody can measure, one needs another way, and Victor saw it before the professor did. It is his pile of clear sheets.

The world must be **normal**: single points are closed, and two closed sets without a common point always lie in two open sets without a common point. Then between a closed set and an open set round it there is always room for one more outline, and Urysohn's lemma gives a function that is $1$ on the closed set and $0$ outside the open one. That is a brush. What it needs is a closed piece inside each region, and these pieces must still cover the wall.

One can't let all painters draw back at once, each to the places that only he can reach. Painter 1 would keep the wall from $0$ to $0.2$, and right after it there would be a hole. They must do it one after the other. Painter 1 looks at the places that no other region contains. They go from $0$ to $0.2$, a closed set inside $U_1$. Between this set and $U_1$ there is room for an outline, and he draws it, say at $2$. That is his smaller region, and the wall is still covered. Now painter 2 does the same, with the smaller region of painter 1 already in place. The places from $2$ to $2.2$ are reached by nobody but him, so he must keep these, and the rest is up to him. After six turns each one has a smaller region, its edge lies inside the old one, and no hole has opened at any moment.

![Figure 6. Drawing back in turns. Orange is what only one painter reaches at his turn. He must keep it. Below, painter 2 after both rounds, with his three regions and his brush.](figs/06-en.svg)

They do all this twice. Now each painter has three regions, one inside the other: the large old one, a middle one and a small one. In the small region, with its edge, his brush has the strength $1$. Outside the middle one it is $0$. The small regions cover the wall, so at each place some brush is at work, and the division gives the shares.

With only two painters this is an old friend. Let painter 1 reach everything except a black island $A$, and painter 2 everything except a white island $B$. On $A$ painter 1 has the share $0$. On $B$ painter 2 can't work, so painter 1 is alone there and has the share $1$. So his share is a painting from black to white without an edge. The shares give Urysohn's lemma back.

## A globe from two maps

Professor Abel had brought a globe. No flat map can show all of it without a tear, he said, but two maps do it: one for everything except the south pole, one for everything except the north pole. Each map has a region that is open, and the two cover the globe. Now somebody wants a rule that says how long each small step on the globe is. Each map has such a rule, read off from the squared paper on which it is drawn. But a flat map shows some lengths wrongly, and where the two maps overlap, their rules do not agree. Mixed with two shares they become one rule for the whole globe, without a seam. Geometers use partitions of unity for work of this kind.

![Figure 7. Two maps, two shares. The darker a map is drawn, the larger its share. At each place of the globe the shares add up to 1.](figs/07-en.svg)

Many programs that join photographs into one wide picture do the same. In the overlap they let one photograph fade while the other grows, with weights that add up to $1$.

And if a wall needs infinitely many painters? Then a sum of infinitely many shares has to make sense, and one asks for more: around each place there must be some room in which only finitely many of them work. A wall without an end, with a painter at every second pillar, is of this kind, for no place has more than three painters. Which other worlds allow it is a question for another day.

## The road so far

![Figure 8. The road from a seam to shares that add up to one.](figs/08-en.svg)

::: {.verse}
**The Shares**

| One half and one half make a whole,
| Two fifths and three fifths too.
| Wherever on the wall you stand,
| The shares add up for you.
|
| And no one sees where I begin
| Or where my neighbours end.
| We each had but a piece to do.
| We did the wall, my friend.
:::

On Sunday evening the hotel danced along thirty-six metres of water. Only one guest did not dance. Edmund, the postmaster of Topolia, stood in front of the river with a letter in his hand and looked from the letter to the wall and back. The envelope had no street on it and no number. Where the address should be, somebody had painted three small squares, one black, one middle grey and one white. Can a painting say where a house is?

## The mathematical secret

> **Partition of unity.** Let $X$ be a normal space, and let $U_1,\dots,U_n$ be open sets that cover $X$. Then there are continuous functions $\varphi_1,\dots,\varphi_n:X\to[0,1]$ with
>
> $$\operatorname{supp}\varphi_i\subseteq U_i\qquad\text{and}\qquad\varphi_1(x)+\dots+\varphi_n(x)=1\ \text{ for all }x\in X.$$
>
> If $f_i:U_i\to\mathbb R$ is continuous for each $i$, then $g=\varphi_1f_1+\dots+\varphi_nf_n$ is continuous on $X$, where $\varphi_if_i$ counts as $0$ outside $U_i$.

How to read the signs. $\varphi$ is the Greek letter phi, and $\psi$ in the story is psi. The small number below says which painter is meant, and $n$ is the number of painters. $\varphi_i:X\to[0,1]$ says that the function gives each point of $X$ a number from $0$ to $1$. $\operatorname{supp}\varphi_i$ is the support, the closure of the set of all $x$ with $\varphi_i(x)\ne0$. The sign $\subseteq$ means "lies in", and $x\in X$ means that $x$ is a point of $X$. $\mathbb R$ is the line of all numbers. Why is $g$ continuous? Near a point of $U_i$ the product $\varphi_if_i$ is made of two continuous functions. A point outside $U_i$ is not in the support, and since the support is closed, there is some room around it in which the product is $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Shares that add up to $1$ | Six painters, one river | Many local pictures become one |
| Make brushes, then divide by the sum | $1$, $\frac13$, $\frac13$ become $\frac35$, $\frac15$, $\frac15$ | It is easy to get a sum of exactly $1$ |
| The support lies in the region | Painter 5 stops before the edge | No leap at the edge |
| Smaller regions, one after the other | What only one painter can reach | No hole opens |
| Two painters | A black and a white island | Urysohn's lemma comes back |

## Think about it

1. A wall goes from $0$ to $3$. Painter 1 reaches all places below $2$, painter 2 all places above $1$. The share of painter 1 is $1$ up to $\frac54$, then $\frac72-2x$ up to $\frac74$, and then $0$. What are the two shares at the place $\frac32$? Do both supports lie in their regions?
2. Three brushes have the strengths $0.8$, $0.4$ and $0.4$ at some place. What are the shares? At the same place the three painters have the shades $0.1$, $0.5$ and $0.9$. What shade does the wall get?
3. Why can nobody on this wall have the share $\frac12$ at the place $0$?

::: {.answers}
**Answers.**

1. At $\frac32$ the share of painter 1 is $\frac72-3=\frac12$, so painter 2 has $\frac12$ too. The first support goes from $0$ to $\frac74$ and lies below $2$. The second goes from $\frac54$ to $3$ and lies above $1$. So both are in order.
2. The sum is $1.6$, and the shares are $\frac12$, $\frac14$ and $\frac14$. The wall gets $\frac12\cdot0.1+\frac14\cdot0.5+\frac14\cdot0.9=0.4$.
3. Only painter 1 can reach the place $0$. All other shares are $0$ there, and the sum is $1$, so painter 1 has the share $1$.
:::

## History notes

**Fifteen years alone.** Isaac Schoenberg was born in Romania and became a mathematician in America. In the Second World War he worked for the Ballistic Research Laboratory of the army, from 1943 to 1945, and there he began with splines. These are smooth curves that are put together from simple pieces. His two basic papers appeared in 1946, and for about fifteen years he had the subject almost to himself. Then computers came, and splines were used everywhere to draw curves and to fit them to data. The simplest building pieces of splines are brushes in a row, like those of the six painters: each one grows and fades again, and at each place they add up to $1$.

*Source: J J O'Connor and E F Robertson, Isaac Jacob Schoenberg, MacTutor History of Mathematics Archive, University of St Andrews, mathshistory.st-andrews.ac.uk.*
