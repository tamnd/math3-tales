---
title: The Letter That Came Too Early
form: 2
quote: "Mr. Pell is not at home. He is not anywhere yet."
by: "The young woman at number 5"
---

The letter had come to the right street and to the right house, and it was forty years too early.

It was for a Mr. Barnaby Pell. The people at number $5$ had never heard of him. They were a young couple, and it was only at the door, while the postman was already going down the steps, that the young woman turned to her husband and said that Barnaby was not a bad name.

::: {.verse}
**To Mr. Pell**

| "Dear Mr. Pell," the letter said,
|     "I hope your knee is well."
| They looked for him beneath the bed.
|     There was no Mr. Pell.
|
| "Dear Mr. Pell, you owe me ten.
|     I'd like it back by June."
| He could not pay it there and then.
|     The bill had come too soon.
|
| The street was right, so was the door,
|     The number and the name.
| The post was early, nothing more:
|     It came before he came.
:::

So an address in Topolia must say when as well as where. Edmund, the postmaster, sighed and drew a second line on his map. Alice and Oliver held a straight piece of wood, which nobody was allowed to call a ruler, and Professor Abel held the ink.

## A town of pairs

A new address is a pair $(x,y)$. The first part $x$ is a house in the town $X$, and the second part $y$ is a moment in the town $Y$ of all moments. All these pairs together are the **product** $X\times Y$.

And what is an open district now? In a town, a district is open if each resident can take a small step to any side and is still inside. Take an open district $U$ of houses and an open district $V$ of moments. All pairs with $x$ in $U$ and $y$ in $V$ are a rectangle, written $U\times V$. Edmund called it a stamp, because it says "these houses, during this time". A set of pairs is open if it is a union of stamps: around each of its pairs there is a stamp that stays inside.

![Figure 1. Houses run to the right and time runs upwards. The stamp U × V holds all pairs with a house in U and a moment in V. Its edge is dashed, because it is open.](figs/01-en.svg)

Edmund had worked hard for his ladder, on which $T_0$, $T_1$, Hausdorff, regular and normal stand one above the other. He now wanted to know which steps would survive the second line on the map.

## One difference is enough

Two letters lay before them. Both were for number $5$, one for today and one for forty years from now. Are there two districts around these two pairs that do not meet?

"The house is the same," said Oliver, "so leave the houses alone. The moments are different. Part the moments, and let each side have the whole street."

Everybody waited for the professor to find the mistake. There was none. If two pairs are different, then they differ in the house or in the moment, and one of the two is enough. Here the moments $y_1$ and $y_2$ have districts $V_1$ and $V_2$ that do not meet. So the strips $X\times V_1$ and $X\times V_2$ do not meet either. The product of two Hausdorff spaces is Hausdorff.

![Figure 2. The same house at two moments. The two strips are as long as the whole street, and they do not meet, because their moments do not.](figs/02-en.svg)

In the same way $T_0$ and $T_1$ pass from two towns to their product. For regular one fits a smaller stamp into a stamp, first in the houses and then in the moments. It even works for an address with infinitely many parts, since a stamp for such addresses says something about only finitely many parts, and leaves all the others free.

The books pass too. If the houses have a book with pages $1,2,3$ and so on, and the moments have another one, then the stamps "page $m$ with page $n$" make a book for all pairs. Is that still one list? Yes: go through the pairs diagonal by diagonal, and each has its number.

![Figure 3. One list for all pairs of pages. Page 3 of the one book with page 2 of the other gets the number 8.](figs/03-en.svg)

Oliver was so pleased with all this that he painted "ALL STEPS ALLOWED" on a board and hung it above the counter.

## Take a man out of the queue

A town can also lose a part. A part of a town keeps the districts of the town, as far as they reach into it. Two people who had districts that did not meet still have them, only smaller. So $T_0$, $T_1$, Hausdorff, regular and both kinds of countable lists pass to every part.

Normal and Lindelöf are more careful. Take the endless queue of the last tale and put one last man behind everybody. Now the queue is compact, and so it is Lindelöf. Some lamp lights the last man, and with him everybody behind a certain person. Choose the next lamp for this person. It lights him, and with him everybody back to somebody who stands further to the front, and so on. In a well-ordered queue no walk to the front goes on without end, so finitely many lamps are enough. Then the last man goes home. What is left is a part of the queue, and it is not Lindelöf any more. (It is still normal. A part can lose that too, but only in a stranger town than this one.) But the part is not closed, because he was in its closure. A **closed** part of a Lindelöf space is Lindelöf, and a closed part of a normal space is normal. A group that is closed in a closed part is also closed in the whole town, so the fence of the town will do for it.

Edmund wrote "closed parts only" next to the two of them. The board stayed where it was.

## Two clocks

On the roof of the post office is a clock that goes forward. In the Lost Letters office is a clock that goes backwards, since everything in there is looked for in the past. At noon both show $0$. Three hours later the one on the roof shows $3$, and the other one shows $-3$. Each clock works with slots: a slot $[a,b)$ holds its smallest number $a$ and all numbers up to $b$, but not $b$. The town of the slots is Lindelöf, which tale 6.1 asked you to believe, and it is normal, which the last tale has shown.

Now a letter to the Lost Letters office is stamped by both clocks. A stamp is a slot of the roof clock and a slot of the other one, so it is a square with its lower and its left edge, and without the other two. A letter that comes in at the moment $x$ gets the pair $(x,-x)$. All these pairs lie on one falling line $L$.

Take the letter that comes at $3$, and the stamp $[3,4)\times[-3,-2)$. Which other letters fit it?

| Moment of the letter | Roof clock | In $[3,4)$? | The other clock | In $[-3,-2)$? |
|---:|---:|---|---:|---|
| $2.5$ | $2.5$ | no | $-2.5$ | yes |
| $2.9$ | $2.9$ | no | $-2.9$ | yes |
| $3$ | $3$ | **yes** | $-3$ | **yes** |
| $3.1$ | $3.1$ | yes | $-3.1$ | no |
| $3.5$ | $3.5$ | yes | $-3.5$ | no |

![Figure 4. The line L of the pairs that the two clocks can show at the same time. The square of the moment 3 meets L only in its corner. The same is true for every other moment.](figs/04-en.svg)

None. Whoever comes later is too early on the second clock, and whoever comes earlier is too early on the first. Each moment has a stamp that it shares with no other moment. On the line $L$ everybody lives like a hermit, and there are as many hermits there as real numbers.

Such a crowd can be divided in any way you like. Take any group $A$ of moments. Whoever is not in it has a stamp without anybody from $A$: a pair beside the line has some room beside the line, and a pair on the line is alone in its square. So the pairs of $A$ are a closed set in the town of the two clocks, and the pairs of all the other moments are another one, with no common point. If the town were normal, each division of the moments into two groups would have its fence.

## A note for each division

How many fences would that be? Edmund began to feel unwell, and Professor Abel asked the representatives to come in.

The town of the two clocks has a countable list of them: all pairs of two fractions. There is one in every stamp. Suppose that each group $A$ has a fence. Choose one fence for each group and keep it, with the open district $U_A$ on the side of $A$ and the open district $V_A$ on the side of the others. Then each representative $q$ can say whether he lives in $U_A$. Going through the list, we get a note for the group $A$: yes, no, no, yes, and so on.

Can two different groups have the same note? Say the moment $a$ is in $A$ and not in $B$. Then the pair of $a$ lies in $U_A$, and it lies in $V_B$. The common part of these two is open, so it holds a whole stamp, and in it lives a representative $q$. In the note of $A$ he says yes, and in the note of $B$ he says no.

![Figure 5. A is the group of the moments from 0 to 1, and B the group from 0.5 to 1.5. The two bands are their districts, and whoever lives in the band of a group says yes. Right: the moment 0.25 is in A and not in B. Its small stamp lies in the band of A and outside the band of B, and q₁ lives in it.](figs/05-en.svg)

| Representative | In the note of $A$ | In the note of $B$ |
|---|---|---|
| $(0.3,\ -0.2)$ | yes | **no** |
| $(0.8,\ -0.7)$ | yes | yes |
| $(1.3,\ -1.2)$ | no | yes |
| $(2.3,\ -2.2)$ | no | no |

So there would be at least as many notes as groups. But write $1$ for yes and $0$ for no, one after the other behind a point, and a note becomes a real number. There are only as many notes as real numbers, which means as many as moments. And there are more groups than moments. Three moments already make eight groups. With infinitely many it is no better, for suppose that each group could be named after a moment. Form the group of all the moments that are not in the group named after them. Which moment is this group named after? If that moment is in it, it is not, and if it is not, it is.

The notes are too few. Somewhere there is a division of the moments with no fence at all, and no gardener is to blame.

Alice asked which one it was. The notes do not tell, said the professor, they only say that one is missing.

This is **Jones's lemma**: in a separable normal space, no closed set of hermits has as many members as there are real numbers.

So the town of the two clocks is regular, and it is not normal. It cannot be Lindelöf either, or the two foremen with their shears would have fenced it. Two towns that are both normal and Lindelöf can have a product that is neither. Oliver took his board down, and wrote "UP TO REGULAR" on the back.

## The road so far

![Figure 6. The road of this tale. After the stamps come two stations where things pass to the product, and then three where something is lost.](figs/06-en.svg)

| Property | A part of the town | The product of two towns |
|---|---|---|
| $T_0$, $T_1$, Hausdorff, regular | passes to every part | passes |
| First and second countable | passes to every part | passes |
| Separable | not always: the line $L$ is a part | passes |
| Lindelöf | passes to closed parts | **not always**: the two clocks |
| Normal | passes to closed parts | **not always**: the two clocks |

There is a second town of this kind, by the sea. Over the water the open districts are as you know them. But a house on the beach has as its districts the round ponds that touch the beach exactly at its door, each with the house added. No pond reaches the door of a neighbour, so the whole beach is a closed line of hermits. The pairs of two fractions over the water are a countable list of representatives, and so Jones's lemma shuts this town out as well. It is called the **Moore plane**.

![Figure 7. The Moore plane. A house on the beach has ponds that touch the beach only at its door. A point over the water has small discs around it.](figs/07-en.svg)

::: {.verse}
**Two Clocks**

| One clock goes up, one clock goes down,
|     And both of them are right.
| Alone, each keeps a tidy town
|     With hedges trim and tight.
|
| But let them stamp it side by side,
|     The hour that both have shown:
| Whoever comes, at any tide,
|     Will find he comes alone.
|
| So many quarrels can be had,
|     So few notes, great or small,
| That one at least must stay, how sad,
|     Without a hedge at all.
:::

The letter for Mr. Pell went into a drawer with a stamp of its own, forty years to the right. By now Edmund had a whole shelf of towns in which something went wrong, and people came in just to look at them. He began to think of selling tickets. But what can one learn from a collection of failures?

## The mathematical secret

> **Theorem.** 1. $T_0$, $T_1$, Hausdorff, regular, first countable and second countable pass to each subspace. Normal and Lindelöf pass to each closed subspace.
>
> 2. $T_0$, $T_1$, Hausdorff and regular pass to each product. First countable, second countable and separable pass to each product of countably many spaces.
>
> **Theorem (Jones's lemma).** Let $X$ be separable and normal, and let $D\subseteq X$ be closed and discrete. Then $D$ has at most as many subsets as there are real numbers. So $D$ itself has fewer points than there are real numbers.
>
> **Theorem.** The product of two copies of the slot line is separable and regular, and neither normal nor Lindelöf. The same is true for the Moore plane.

How to read the signs: $X\times Y$ is the set of all pairs $(x,y)$ with $x$ in $X$ and $y$ in $Y$. A subspace $D$ is discrete if each of its points has an open set of $X$ that holds no other point of $D$. This is what the story calls hermits. In other books the slot line is called the Sorgenfrey line, and its product with itself is the Sorgenfrey plane.

The closed set $L$ is closed in the ordinary plane, and the town of the clocks has all the open sets of the ordinary plane and more. So $L$ is still closed there. The lemma does not name the division that fails. It only counts, and finds that not all of them can succeed.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product | A stamp: these houses, during this time | Put two spaces into one |
| Hausdorff passes to products | Two strips as long as the street | One different coordinate is enough |
| Countable lists pass | Counting pairs along the diagonals | One book for all pairs |
| Closed parts | The last man goes home | Know when normal and Lindelöf survive |
| The two clocks | A square that meets $L$ in its corner | A regular space that is not normal |
| Jones's lemma | A note of yes and no for each division | Show that some fence is missing |

## Think about it

1. Suppose that both clocks go forward, so that each letter gets the pair $(x,x)$. Is each moment still alone in some stamp?
2. In the Moore plane, only the houses $1,2,3,\ldots$ on the beach quarrel, the even ones against the odd ones. Does Jones's lemma forbid a fence? Can you build one?
3. The town of the clocks is separable. Why can its line $L$ not be separable?

::: {.answers}
**Answers.** 1. No. A stamp around $(3,3)$ holds a square $[3,b)\times[3,b)$, and all later moments before $b$ lie in it. Now the same moments fit both slots. 2. It forbids nothing, since the lemma speaks only of sets with as many points as there are real numbers. And there is a fence: give each house a pond of radius $\frac14$. The centres are at least $1$ apart, so no two ponds meet. 3. On $L$ each single pair is an open set of its own. A list of representatives would have to hold every pair of $L$, and no list holds as many moments as there are real numbers.
:::

## History notes

**A lawyer lost to topology.** Floyd Burton Jones grew up in Texas and wanted to be a lawyer, but he found that he could not learn large amounts by heart. He changed to chemistry, had to take mathematics for it, and stayed there. His paper of 1937 about normal spaces contains the lemma that counts the notes. Later he was famous as a teacher. He liked to give his students false statements as if they were true, and ask for a proof, and he told them to change a theorem until they could prove it. Oliver's board would have made a good exercise for his class.

*Source: J. J. O'Connor and E. F. Robertson, "Floyd Burton Jones", MacTutor History of Mathematics; Math 3.0 Handbook, G1, notes to Chapter 6.*

**Two pages.** The two clocks come from a note of 1947 by Robert Sorgenfrey. It stands on pages 631 and 632 of an American journal. Jean Dieudonné had asked whether a certain property, which stands between compact and normal, passes from two spaces to their product. Sorgenfrey took the line with the slots $[a,b)$ and multiplied it by itself, and the answer was no. The Encyclopedia of Mathematics still introduces his line as a counterexample to several properties. So a town in which something goes wrong can make its builder famous.

*Source: Math 3.0 Handbook, G1, notes to Chapter 6; Encyclopedia of Mathematics, "Sorgenfrey topology".*
