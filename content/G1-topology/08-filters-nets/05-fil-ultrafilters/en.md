---
title: The Empty Glass Case
form: 2
quote: "Saturday: dusted. The sieve was not seen. All is in order."
by: "The cleaning book of the glass case"
---

The glass case in the hall of the club has three locks, and there is nothing in it. On a red cushion one sees no dent. Below it hangs a label with a golden rim: "Decisive sieve, not built on any stone. Exists."

Oliver ran to the secretary to report a theft. But nothing was missing. Every Saturday Mr Cartan came, the sieve maker from whom the club bought all its sieves, unlocked the three locks, dusted the cushion and locked up again. He did it with great care, and he did not smile.

He would gladly show them the other decisive sieves, he said, the small ones. He had a whole suitcase of them. As for this one, he was quite sure that it existed. But how can a man be sure of a sieve that he has never seen, and why does he need it so badly that he dusts its place each week?

## A sieve that never shrugs

From the suitcase Cartan took a small sieve, and on the table he laid five stones $a,b,c,d,e$. Alice was to divide them into two heaps, in any way she liked. The sieve would keep one of the two, never both and never neither.

| One heap | The other heap | The sieve keeps |
|---|---|---|
| $\{a,b,c\}$ | $\{d,e\}$ | the first |
| $\{a,b\}$ | $\{c,d,e\}$ | the second |
| $\{c\}$ | $\{a,b,d,e\}$ | the first |
| nothing | $\{a,b,c,d,e\}$ | the second |

There are $32$ sets of stones, so $16$ divisions, and the sieve keeps $16$ sets. A filter that keeps, for each set $A$, either $A$ or everything outside $A$ is called an **ultrafilter**. Victor's sieve with the ant was none: to "places of the even seconds" it could only shrug.

Oliver believed that he had seen through it. The sieve took a vote, and the larger heap won! With five stones there is never a tie. But then $\{a,b,c\}$ would be kept and $\{c,d,e\}$ too, and by the rule of the overlap also $\{c\}$. One stone against four has not won any vote. Alice looked at the table again. In each heap that was kept there lay the stone $c$. This sieve is **built on one stone**, and it asks only where $c$ is.

![Figure 1. Three divisions of five stones. The kept heap is blue, and the stone c is always in it. Below, a vote would keep two heaps whose overlap is only one stone.](figs/01-en.svg)

This is also the answer to the question from the library. To a decisive sieve nothing can be added. A set $A$ that it does not keep lies outside a kept one, so if one added $A$, the empty sheet would come in as well. And if a filter does *not* decide about $A$, there is room: $A$ meets each kept set, for otherwise some kept set would lie outside $A$, and "outside $A$" would be kept. So one can add $A$ and all overlaps. The filters with no room left are exactly the decisive ones.

One can also cut into more than two parts. Paint the stones red, white and blue. If red is not kept, "white or blue" is kept. If white is not kept either, "red or blue" is, and the overlap is blue. So of finitely many parts exactly one is kept. Now cut the five stones into five heaps of one stone each. Exactly one of them is kept, so a decisive sieve on five stones is always built on a stone. There are five such sieves, and Cartan had them all in his suitcase.

::: {.verse}
**The Decisive Sieve**

| Divide the world in here and there,
|     In odd and even, left and right:
| My sieve will never split a hair,
|     It keeps one half and holds it tight.
|
| With five small stones I'll show you why:
|     One stone is in each half I take.
| With all the numbers, you and I
|     Must trust a sieve that none can make.
:::

## Oliver finishes the list

Now take all numbers $1,2,3,\ldots$ and Fréchet's filter, which keeps a set when only finitely many numbers are missing. It is built on no number, for each single number may be missing. And it leaves much open. Even or odd? It shrugs.

Oliver offered to decide what was still open, one question after the other. He kept the even numbers. That was allowed, since they meet each kept set. Then he kept the multiples of $4$, then those of $8$, then those of $16$.

| After decision | Smallest number still in it | Fallen out |
|---:|---:|---|
| $1$ | $2$ | all odd numbers |
| $2$ | $4$ | also $2,6,10,\ldots$ |
| $3$ | $8$ | also $4,12,20,\ldots$ |
| $10$ | $1024$ | each number below $1024$ |

After infinitely many decisions each number has fallen out, as it should be, for the sieve is not to be built on any number. Is he finished? Alice asked about the heap $2,8,32,128,\ldots$, where one always multiplies by $4$. Infinitely many of its numbers are multiples of $8$, but infinitely many multiples of $8$ are outside it, for instance $16,64,256,\ldots$ It is the same with $16$, with $32$ and with each later decision. So this question was still open.

![Figure 2. The first five decisions of Oliver. Each row keeps fewer numbers. Two dots stand where numbers are left out. In each row the orange heap 2, 8, 32, 128 has numbers, but there are also numbers outside it, for instance 16 and 64 in the row of 8.](figs/02-en.svg)

That was no bad luck. Whatever list of decisions somebody makes, one can always find such a question. One picks a number from the first kept set, a larger one from the overlap of the first two, a still larger one from the overlap of the first three, and so on. One puts the first, third, fifth of these numbers into the heap and leaves out the second, fourth, sixth. The list has said nothing about this heap. All questions about all sets of numbers do not fit on a list 1, 2, 3.

## What the label means

So nobody will ever finish such a sieve step by step. And still the label says "exists". This word is easily misunderstood. It does not say that somebody has seen the thing or could build it. It says that one can prove it, from the principles that mathematics has agreed on.

The principle needed here is the **axiom of choice**, which already helped to fill the pages of the journal for the red card. In a form that suits our case, called Zorn's lemma, it runs like this: take a collection of filters, and in it a chain, which means filters of which each two lie one inside the other. If for each chain the collection has a filter that contains the whole chain, then the collection has a filter to which nothing can be added. Take the collection of all filters that contain a given one. For a chain one throws all its filters together. The three rules still hold, and the result contains the given filter, so it belongs to the collection. So each filter lies in an ultrafilter. Fréchet's filter does too, and this ultrafilter is built on no number, because Fréchet's filter can do without each single one. Such a sieve is called **free**.

Which one? The proof does not say. If you want the even numbers to be kept, you may settle that first, as Oliver did, and let the lemma begin there. But this is one question, and for all of them together the proof gives no rule. Without any form of choice the proof cannot be done at all: the usual other axioms do not suffice. So the case stays empty. Cartan does not mind. He takes the label at its word, and he dusts the cushion.

![Figure 3. On the left the small sieve that is built on the stone c. On the right the glass case. What is in it can be proved and cannot be shown.](figs/03-en.svg)

::: {.verse}
**In the Hall**

| A cushion, red, without a dent,
|     A label with a golden rim.
| The boy took off his cap and bent:
|     But nothing there looked back at him.
|
| The man who dusted shook his head.
|     He had the proof, he had the key.
| "That it exists is what I said,
|     And not that there is one to see."
:::

## It always arrives where it can

What is such a sieve good for? Let it sit on a space, and let $p$ be a cluster point of it. An ordinary filter need not go there. The decisive one must. Let $N$ be a neighbourhood of $p$. If it were not kept, then everything outside $N$ would be kept, and this set does not meet $N$. But $N$ meets each kept set. So $N$ is kept, and the sieve goes to $p$. An ultrafilter converges to each of its cluster points.

A machine cannot make it undecided either: the image of an ultrafilter is an ultrafilter, since for each set $B$ of results either the inputs that lead into $B$ are kept or the others. Take a free sieve on the evenings $1,2,3,\ldots$ of Mr Moore, who still goes to and fro between his two huts. Its image on the two huts is decisive, and on two points this means that it is built on one of them. It is hut $0$ if the odd evenings are kept, and hut $1$ if the even ones are. So the sieve has arrived, though the label does not say where. Moore has not. He kept his key, walked on to the other hut, and only asked in which of the two the sieve would like to find his slippers.

## The suitcase and the rugs

Bernard's suitcase from Chapter 5 stood in the hall as well. A space was compact when one could choose finitely many from any rugs (open sets) that cover its floor, and the floor was still covered. The numbers from $0$ to $1$ with both ends are such a floor. Without the end $1$ they are not: rugs from $0$ to $\frac12$, to $\frac34$, to $\frac78$ and so on cover everything, but finitely many of them always leave a piece bare. Cartan claimed that this can be said with his sieves, without a single rug: **a space is compact exactly when each ultrafilter on it converges.**

In plain words: a sieve that goes nowhere has slipped away through a hole, and a compact floor has none. First let the floor be compact. Suppose that a decisive sieve goes to no point. Then each point $p$ has a neighbourhood that is not kept, and in it lies an open rug with $p$ on it, which is not kept either. All these rugs cover the floor, so finitely many of them do. None is kept, so the floor outside each one is kept. Then the overlap of these finitely many sets is kept. But no point lies outside all of these rugs. So the empty sheet is in the sieve, and that is forbidden.

Now the other way round. Suppose that some rugs cover the floor, but finitely many of them never do. For each finite choice a piece of floor stays bare. The bare piece of two choices together lies in both bare pieces. So the bare pieces are a filter base, and none is empty. Now Cartan went to the glass case. He needs a decisive sieve that keeps all these pieces, and only the label promises him one. If it went to a point $p$, there would be a rug on which $p$ lies. The rug is open, so it would be kept. But the floor outside the rug is one of the bare pieces, and is kept as well. That cannot be. So this sieve goes nowhere.

![Figure 4. Above, finitely many rugs cover the floor. If all sets outside them are kept, nothing remains for the overlap. Below, finitely many rugs always leave a bare piece, and the bare pieces are a filter base. The dashed right end does not belong to the floor.](figs/04-en.svg)

## The square is cut in four

Try it on a square with side $1$. Cut it into four squares of side $\frac12$, and give each point on a cut to just one of them. Exactly one quarter is kept. This one we cut in four again, and so on. After $k$ cuts the side is $\frac1{2^k}$, and the diagonal is $\frac{\sqrt2}{2^k}$. The kept squares lie one inside the other, and together with their edges they have a common point $p$. Now draw a ring of radius $\frac1{10}$ round $p$.

| After cut | Side | Diagonal | Surely inside the ring? |
|---:|---:|---:|---|
| $1$ | $0.5$ | $0.707$ | no |
| $2$ | $0.25$ | $0.354$ | no |
| $3$ | $0.125$ | $0.177$ | no |
| $4$ | $0.0625$ | $0.088$ | yes |

The fourth square is kept and lies in the ring, so the ring is kept. A smaller ring only needs more cuts. So each decisive sieve on the square goes to a point, and the square is compact.

![Figure 5. The kept quarter after one, two, three and four cuts. After the fourth cut it lies in the dashed ring round p.](figs/05-en.svg)

It fails when there are holes to escape through. On the whole line the rays $(r,\infty)$ are a filter base, and so, by the label, there is a decisive sieve that keeps them all. It goes to no number, and the line is not compact. On the long road without its gate, sequences notice nothing. No list gets to the end of this road, so each sequence stays on a piece with two ends, and there it has a subsequence with a limit. But the journal that notes all milestones has no cluster point, and the road is not compact. With journals it is right again, for the sieve of a net lies in a decisive one, and where that one goes, a subnet goes too: **a space is compact exactly when each net in it has a subnet with a limit.**

## The road so far

![Figure 6. From five stones to the square, by way of an empty glass case.](figs/06-en.svg)

It was the last evening of the winter. The explorers were packing. Oliver had seen lists that were too short, a book with two clocks, a sieve for certainties and a sieve that one may not see. He was tired of looking, he said, he wanted to do something himself. On the kitchen table there still lay three stones, a sheet of paper and the page numbers of two clocks. What can one try with them?

## The mathematical secret

> **Ultrafilter.** A filter $\mathcal U$ on $X$ is an ultrafilter if for each $A\subseteq X$ either $A\in\mathcal U$ or $X\setminus A\in\mathcal U$. These are exactly the filters that lie in no larger filter. If $X=A_1\cup\cdots\cup A_k$ is cut into $k$ parts without common points, exactly one part is in $\mathcal U$.
>
> **Existence.** For a point $c$ the sets that contain $c$ form an ultrafilter. On a finite set there are no others. With the axiom of choice each filter lies in an ultrafilter, and so on each infinite set there are ultrafilters that are not built on a point.
>
> **Limits.** An ultrafilter converges to each of its cluster points. The image of an ultrafilter is an ultrafilter.
>
> **Compactness.** For a space $X$ it is the same to say: $X$ is compact, each filter on $X$ has a cluster point, each ultrafilter on $X$ converges, each net in $X$ has a subnet that converges.

The sign $X\setminus A$ stands for all points of $X$ that are not in $A$, and $A\cup B$ for the points that are in $A$ or in $B$. For "each filter lies in an ultrafilter" one needs less than the full axiom of choice, but one does need something of the kind.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ultrafilter | A sieve that keeps one heap of each division | Never remain undecided |
| Built on one stone | The stone $c$ in each kept heap | Know all decisive sieves on a finite set |
| Free ultrafilter | The empty glass case with its label | Use what is proved, and not claim to show it |
| Cluster points | It arrives where it can | Get a limit from a cluster point |
| Compactness | Bare floor, and a sieve that keeps the bare pieces | Speak of rugs with limits, and of limits with rugs |

## Think about it

1. How many sets of six stones are there, and how many of them does a decisive sieve keep? How many decisive sieves are there?
2. A free sieve on $1,2,3,\ldots$ cuts the numbers into the parts $\{1\},\{2\},\{3\},\ldots$ Which of them does it keep? Why does this not contradict the rule about parts?
3. How many cuts of the square are needed if the ring has the radius $\frac1{100}$?

::: {.answers}
**Answers.** 1. There are $64$ sets, in $32$ divisions, so it keeps $32$. There are six decisive sieves, one for each stone. 2. None, since it is built on no number. The rule speaks of finitely many parts, and here there are infinitely many. 3. We need $\frac{\sqrt2}{2^k}<\frac1{100}$, so $2^k>141.4\ldots$ Since $2^7=128$ is too small and $2^8=256$ is enough, eight cuts do it.
:::

## History notes

**The man behind the sieve.** The real Henri Cartan made no kitchen tools. In 1935 he was one of the founders of the group that wrote under the invented name Bourbaki. In 1937 he published two short notes in Paris, "Théorie des filtres" and "Filtres et ultrafiltres", the first of which has only four pages. In 1940 Bourbaki's volume on topology followed, in which limits are treated with filters. Cartan told later how such books came about: a draft was read aloud and taken apart, up to nine drafts for one chapter, "but we remained good friends". In the end everybody was tired. A sieve that decides each question at once would have been welcome there.

**How much choice?** Does one get the whole axiom of choice back, if one only believes that each filter lies in an ultrafilter? J. D. Halpern and A. Levy proved that one does not. Their paper of 1971 states the principle in other words, those of algebra. So for the label on the glass case one has to believe less than the full axiom, but one does have to believe something.

*Source: J. J. O'Connor and E. F. Robertson, "Henri Paul Cartan" and "Bourbaki: the pre-war years", MacTutor History of Mathematics Archive; H. Cartan, Comptes Rendus de l'Académie des Sciences 205 (1937), pp. 595 to 598 and 777 to 779; J. L. Bell, "The Axiom of Choice", Stanford Encyclopedia of Philosophy.*
