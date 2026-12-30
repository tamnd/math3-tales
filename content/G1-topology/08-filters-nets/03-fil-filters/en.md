---
title: The Painter Who Only Asked Where
form: 2
quote: "Let me in, and you will have an answer to every question, and its opposite thrown in free."
by: "The empty sheet, from under the table"
---

Victor the painter owns no watch, and he is proud of it. He had come to borrow a sieve, because he wanted to sift blue stone powder. But the sight of Mr Moore's page numbers had upset him so much that he forgot the powder and sat down at the kitchen table.

There the tired ant was still on her way to the sugar, each second half of what was left. Oliver was about to tell Victor at which second she had been where. The painter held his ears. When, he said, was a thing for railway people. A picture has a left and a right, but no half past four.

So Alice asked him what he did want to know about the ant. Victor took a sheet of paper, drew a frame on it and held it over the table. He wanted to know only this: is she inside the frame in the end, and for good? And does one still know where the trip leads, if one is given nothing but the answers to this question?

## Sheets with a frame

A frame stands for a set of places. Let the sugar be at $0$, and let the ant come from the right through $1,\frac12,\frac14,\frac18,\ldots$ Victor drew, and Alice answered.

| Inside the frame | Is she in it for good in the end? | Why |
|---|---|---|
| all places from $0$ to $1$ | yes | she never leaves it |
| the ring from $-\frac1{10}$ to $\frac1{10}$ | yes | from the fourth second on |
| all places between $0$ and $\frac1{10}$, without the ends | yes | she never gets to $0$ |
| only the place $0$ | no | she is never there |
| the places of the even seconds, $1,\frac14,\frac1{16},\ldots$ | no | she is in and out, in and out |
| all places except those | no | the same again |

Where the answer was yes, he put the sheet into the sieve. The others he let fall under the table. The last two lines are worth a second look. Neither a frame nor everything outside it has to be kept. It may be that the question has no settled answer.

![Figure 1. The ant and the first five of the six frames. A dashed end does not belong to the frame, and a solid end does. The first three are kept.](figs/01-en.svg)

::: {.verse}
**Victor's Question**

| I never ask you when she came,
|     I only ask you where.
| I take a sheet and draw a frame,
|     And is she always there?
|
| If yes, I keep it in my sieve
|     With every wider sheet,
| And any two I keep will give
|     The part in which they meet.
:::

## The three rules of the sieve

Whatever trip one takes, the sheets in the sieve obey three rules. The first rule says that the sheet with everything on it is kept, and the empty sheet is not. The second one says that with two sheets their overlap is kept too. For if she stays in the first one from page $\alpha$ on and in the second one from page $\beta$ on, she stays in both from a common later page on. The third one says that with a sheet each wider sheet is kept. A collection of sets with these three rules is called a **filter**.

Like a sieve in a kitchen, this one keeps some things and lets the others fall. But the one in the kitchen goes by size and holds back what is big, and Victor's must not do that. Suppose there are three stones $a,b,c$, and Victor keeps each set of at least two stones. All wider sets are kept too, so far so good. But $\{a,b\}$ and $\{b,c\}$ are in the sieve, and their overlap $\{b\}$ is only one stone and has fallen through. The second rule is broken. So size is the wrong test. In a filter are the things that are certain, and if two things are certain, they are certain together.

![Figure 2. All eight sets of three stones. On the left Victor keeps the sets that contain a and b, and this is a filter. On the right he keeps the sets with two stones or more, and the overlaps {a}, {b} and {c} of kept sets are missing.](figs/02-en.svg)

Oliver was sorry for the empty sheet under the table. He thought that a sieve with more in it must be a better sieve, and he put the sheet in while nobody was looking. The consequences were dreadful. Every sheet is wider than the empty one, so by the third rule every sheet had to go in. Now the ant was certainly in the jam. She was also certainly not in the jam. Oliver could answer yes to each question, and after ten minutes he noticed that he knew nothing at all.

::: {.verse}
**The Empty Sheet**

| He kept the sheet with nothing on,
|     And all the rest came after:
| The ant is here, the ant is gone,
|     In jam, and on the rafter.
|
| Whatever place you named, he'd nod.
|     He had no doubt, no sorrow.
| "Then tell us where she is!" How odd:
|     He'd let us know tomorrow.
:::

## A few sheets are enough

A sieve is usually full to the brim, since each kept sheet brings all wider ones with it. So one writes down only a few small sheets and says: keep everything that contains one of them. Such a heap is a **filter base**. No sheet in it may be empty, and in the overlap of each two there must lie a sheet of the heap.

With three stones, the single set $\{a,b\}$ is a base. It gives the filter with $\{a,b\}$ and $\{a,b,c\}$, and this filter says: it is $a$ or $b$, more I do not know. The heap of $\{a\}$ and $\{b\}$ is no base, because their overlap is empty, and we have seen what comes of that. A base with a smaller sheet keeps more, because more sets contain the small sheet.

For a trip the **tails** are a base: all places from the first second on, all places from the second second on, and so on. For the numbers $1,2,3,\ldots$ themselves the tails give the **Fréchet filter**. It keeps a set when only finitely many numbers are missing. All numbers except $1$, $3$ and $7$ are kept, the even numbers are not. Each single number can be left out, so there is no number that lies in all sets of this filter. It is certain that one gets far, and yet it points at no number.

## When a sieve has arrived

A place has a sieve too, even if nobody is travelling. Let $p$ be the place, and take as a heap all open sets with $p$ in them. This is a base, and what it keeps are exactly the neighbourhoods of $p$. This filter is called the **neighbourhood filter** of $p$, written $\mathcal N(p)$. In a world with a ruler the rings round $p$ are enough as a base. A square is kept, because it contains a ring, and so is a disc with a cut that does not reach $p$.

![Figure 3. The dashed ring round p is a sheet of the base. The square and the disc with the cut contain it, so they are kept. The third set has p on its edge and is not kept.](figs/03-en.svg)

A filter $\mathcal F$ **converges** to $p$ if it keeps each neighbourhood of $p$, in signs $\mathcal N(p)\subseteq\mathcal F$. (Read this as "$\mathcal N(p)$ is contained in $\mathcal F$".) Victor was content, for no clock is needed to say it. The ant's filter keeps each ring round $0$, so it converges to $0$. That is the whole answer to Victor's question.

One should not think that there is always just one such $p$. Take a house with three rooms $a,b,c$, one inside the other. The open sets are the empty set $\varnothing$, then $\{a\}$, $\{a,b\}$ and the whole house $X$.

| Filter: all sets that contain | It keeps | It converges to |
|---|---|---|
| $\{a\}$ | $\{a\},\{a,b\},\{a,c\},X$ | $a$, $b$ and $c$ |
| $\{b\}$ | $\{b\},\{a,b\},\{b,c\},X$ | $b$ and $c$ |
| $X$ | only $X$ | only $c$ |

The innermost room $a$ has the most neighbourhoods, so it asks the most. (The set $\{a,c\}$ is not open, but it is a neighbourhood of $a$, because it contains the open set $\{a\}$.) The only neighbourhood of $c$ is the whole house, and each filter keeps that one. In a Hausdorff space such a thing cannot happen: two limits would have two neighbourhoods with no common point, both would be kept, and so would their overlap, the empty sheet. Conversely, if two points have no such neighbourhoods, the overlaps of their neighbourhoods are a base, and its filter goes to both.

![Figure 4. The house with its rooms, and three filters. Each filter goes to all rooms whose neighbourhoods it keeps.](figs/04-en.svg)

## To know more is to be somewhere

The forgetful ant, who runs back to $1$ each second time, has a filter as well. Each sheet that it keeps contains the place $1$ and places as near to $0$ as you like. It converges to nothing, because it is not certain enough. But each ring round $0$ meets each kept sheet. Such a point is a **cluster point** of the filter, and $1$ is another one.

Oliver thought that one could spoil a limit by adding certainties, but never win one. It is the other way round. Take the ant's sheets and add the rings round $0$, with all overlaps. No overlap is empty, for that is just what "cluster point" says. So a new filter comes out, which keeps everything that the old one kept, and more. One calls it **finer**. It converges to $0$. And if a finer filter converges to a point, that point is a cluster point of the old one. So the cluster points of a filter are exactly the limits of its finer filters. A finer filter does the work of the subnet, and nobody has to number pages for it.

![Figure 5. Above, a sheet that the forgetful ant's filter keeps, and a ring round 0. Below, their overlap, which is kept by the finer filter. It has lost the place 1.](figs/05-en.svg)

In the same way one gets to the red card in the box. Moore had to choose one white card for each page. Victor chooses nothing. He takes for each neighbourhood *all* white cards that are in it, and these sheets are a base. In each space a point lies in the closure of $A$ exactly when a filter that keeps $A$ converges to it, and this time nothing has to be borrowed.

## A stencil for all limits

A machine $f$ takes a filter along. A set $B$ of results is kept when the old sieve keeps the set of all inputs that lead into $B$. The sets $B$ kept in this way are again a filter, the **image** $f(\mathcal F)$. The machine is continuous at $p$ exactly when $f(\mathcal N(p))$ converges to $f(p)$. For both say the same: whatever neighbourhood $V$ of $f(p)$ you name, the inputs that lead into $V$ make up a neighbourhood of $p$.

![Figure 6. The machine 1/x and the filter with the base of all rays to the right. All inputs beyond 10 give results between 0 and 1/10. This strip lies in the ring round 0 with the radius 1/10, so the ring is kept.](figs/06-en.svg)

Try it with $f(x)=\frac1x$. Let the filter on the inputs keep all sets that contain a ray $(r,\infty)$, which means all numbers beyond $r$. This filter converges to no number, and it has not even a cluster point, because it runs away from each. But the inputs beyond $10$ give results smaller than $\frac1{10}$, those beyond $1000$ results smaller than $\frac1{1000}$. So the image converges to $0$. In school one says that $\frac1x$ goes to $0$ as $x$ goes to infinity. One can read this "infinity" as a filter, and then nobody has to say where it is.

And now it turned out why a painter likes this. A stencil is cut once, and one paints many walls with it. "The image of the filter converges to the limit $q$" is the only sentence one needs. For another kind of limit one lays another filter under it.

| Limit | Filter base on the inputs |
|---|---|
| of a sequence | all numbers from $n$ on |
| of a net | all pages later than $\alpha$ |
| of $f(x)$ as $x$ goes to infinity | all rays $(r,\infty)$ |
| of $f(x)$ as $x$ goes to $a$, with $x\ne a$ | all rings round $a$ without $a$ |
| the same, only from the right | all numbers between $a$ and $a+r$, for each $r>0$ |
| of a sum without an order | all heaps that contain the heap $K$ |

## The road so far

![Figure 7. From a frame over the table to one rule for all limits.](figs/07-en.svg)

Victor got his sieve and left with it, very pleased, through the pantry. On the table lay two reports on one and the same ant. Moore's report was a journal full of page numbers. Victor's was a heap of sheets, in no order at all. The secretary of the club looked at them with a frown, for each journey may be entered in the books only once. Do the two reports say the same thing, and can one make either of them from the other?

## The mathematical secret

> **Filter.** A filter on a set $X$ is a collection $\mathcal F$ of subsets of $X$ with $X\in\mathcal F$ and $\varnothing\notin\mathcal F$, such that $A,B\in\mathcal F$ gives $A\cap B\in\mathcal F$, and such that $A\in\mathcal F$ and $A\subseteq B\subseteq X$ give $B\in\mathcal F$.
>
> **Base.** A filter base is a collection of sets that is not empty, with no empty set in it, such that the overlap of each two of its sets contains a set of the collection. The sets that contain a set of the base form a filter.
>
> **Convergence.** $\mathcal F\to p$ means $\mathcal N(p)\subseteq\mathcal F$. The point $p$ is a cluster point if each neighbourhood of $p$ meets each set of $\mathcal F$, and this holds exactly when a finer filter $\mathcal G\supseteq\mathcal F$ converges to $p$.
>
> **Closure, continuity, limits.** $p\in\overline A$ exactly when a filter with $A\in\mathcal F$ converges to $p$. The map $f$ is continuous at $p$ exactly when $f(\mathcal N(p))\to f(p)$. A space is Hausdorff exactly when each filter has at most one limit.

The sign $\varnothing$ is the empty set, $A\cap B$ is the overlap of $A$ and $B$, and $A\subseteq B$ says that $B$ contains all of $A$. The image is $f(\mathcal F)=\{B:f^{-1}(B)\in\mathcal F\}$, where $f^{-1}(B)$ is the set of all inputs that lead into $B$. A round letter such as $\mathcal F$ stands for a collection of sets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Filter | The sheets in which the ant is in the end for good | Speak of a journey without a clock |
| The empty sheet | Oliver, who is sure of everything | Know why a filter must not keep it |
| Filter base | A few small sheets | Write down a filter that nobody could list |
| Convergence | Each neighbourhood of $p$ is in the sieve | Say where the trip leads |
| Finer filter | More certainty | Go to a cluster point without a choice |
| Image of a filter | A stencil | One rule for all limits |

## Think about it

1. A filter on three stones keeps $\{a,b\}$ and $\{b,c\}$. Which sets must it keep as well?
2. The tired ant's filter keeps the ring round $0$ without its centre. Why? Does it follow that she avoids the sugar?
3. In the house with three rooms, which cluster points has the filter that keeps only $X$?

::: {.answers}
**Answers.** 1. The overlap $\{b\}$, and then each set with $b$ in it: $\{b\}$, $\{a,b\}$, $\{b,c\}$ and $\{a,b,c\}$. 2. From some second on she is in the ring, and she is never at $0$. The filter knows this, but it converges to $0$ all the same, because it keeps each whole ring too. One can converge to a place without being there. 3. All three. Each neighbourhood of $a$ contains $a$, so it meets $X$, and the same holds for $b$ and $c$. Its only limit is $c$, but the finer filter that is built on $a$ goes to all three rooms.
:::

## History notes

**Five hundred and twelve sentences.** Schoolbooks have many kinds of limits: from the left, from the right, with or without the point, towards infinity. The authors of "Mathematics in Lean", a book about proofs that a computer checks, counted. They took eight ways for $x$ to go somewhere and eight ways for $f(x)$, which makes 64 kinds of limits. If one limit is followed by another one, there are already $8\cdot8\cdot8=512$ rules to prove. In a lecture one proves two or three and says that the rest goes the same way. A computer wants to know what "the same way" means. The authors answer with the theory of filters, in the form that Bourbaki gave to it. Then one proof is enough for all 512 rules, as with Victor's stencil: if one machine takes the first filter to the second, and another machine takes the second to the third, then both machines, one after the other, take the first to the third.

*Source: J. Avigad and P. Massot, "Mathematics in Lean", Chapter 11, Topology.*
