---
title: One Sock from Every Pair
form: 2
quote: "Which of us is the left one? Madam, we were hoping that you would tell us."
by: "A pair of socks, at half past two in the night"
---

To find out who chooses in infinitely many foggy rooms, Bernard ordered presents for the whole palace. They came on two sledges, one parcel for each door. The old lady was to keep one thing out of each parcel and to send back the rest.

In the parcels from the first sledge there were shoes, a pair behind every door. The old lady was up early, because she was still waiting for her slippers. She said that she would take the left one everywhere, and went back to bed. With one short sentence she had chosen infinitely many times.

In the parcels from the second sledge there were socks, again a pair behind every door. The two socks of a pair were alike in colour, in wool and in length, and they differed only in being two. Now she could say "the left one" as often as she liked, and it was no help to the servant, since no sock is a left sock. She had to go herself. At door 1 she took one, just so. At door 2 she took one. At door 19 it was half past two in the night, and the corridor was not one door shorter.

![Figure 1. For the shoes one rule is enough. For the socks nobody has a rule.](figs/01-en.svg)

::: {.verse}
**Left and Right**

| "The left one, please," the lady said,
|     "At each and every door."
| She drew the curtains, went to bed,
|     And shoes came by the score.
|
| With socks she stood at door nineteen
|     At half past two that night.
| There was no left one to be seen,
|     And none of them was right.
:::

## An address is a choice

What had she wanted? One thing out of each parcel, written down in one list: at door 1 this one, at door 2 that one, and so on for all doors. Such a list is called a **choice function**. We know it already under another name. Let $X_i$ be what lies in the parcel at door $i$. A list with one place $x_i$ out of each $X_i$ is an address, and all addresses together are the palace $\prod_iX_i$. To choose one sock from every pair and to find somebody at home in the palace of socks is the same thing. (The two armchairs in the fog were such a pair as well.)

In the first tale we saw that a palace with one empty room is empty. Is the opposite true too? If no room is empty, is somebody at home? It sounds as if nobody could doubt it. But *in each parcel there is something* is a statement about each parcel by itself, and *there is one list for all parcels* is a statement about them all at once. The step from the first to the second is an axiom, that is, a sentence which one accepts and does not prove:

$$\text{if every }X_i\text{ is nonempty, then }\prod_iX_i\text{ is nonempty.}$$

This is the **axiom of choice**. The other axioms on which mathematics is commonly built do not prove it, and they do not refute it either.

![Figure 2. One thing out of each parcel is a choice. It is also an address in the palace of parcels.](figs/02-en.svg)

It is worth knowing when one can do without it.

| In the parcels | How many parcels | How to choose | Is the axiom needed? |
|---|---|---|---|
| shoes | infinitely many | the left one | no |
| cards with whole numbers $1,2,3,\dots$ | infinitely many | the smallest number | no |
| pieces of string with both ends | infinitely many | the middle of the piece | no |
| socks | ten | by hand, one after the other | no |
| socks | infinitely many | nobody has a rule | yes, or a weaker form of it |

The number of parcels alone does not call for the axiom, as the shoes show. It is needed when infinitely many choices have to be made and no rule makes them. Oliver remarked that one of his own socks always has a hole. Then there is a rule for his socks, and he is a lucky man. What the tale of the socks shows is only that a rule is missing. It does not show that a list is impossible.

## A slip of paper on the door

In the proof with the voice somebody had to choose twice. Perhaps there was a cheaper proof? Alexander had left for his mountain at five in the morning, and on the door of the house he had pinned a slip of paper. On it stood: *Try only the rugs that name one door.*

A rug that names one door has the form *at door $i$ in this patch, at all other doors anything.* The slip is **Alexander's subbase lemma**. It says that a palace is already compact if each cover by such simple rugs has a finite part that covers it. One need not test the others. The proof takes a page and uses one more tool of the same kind as the axiom of choice. We leave it out, and trust the keeper.

With the slip in his hand Oliver spread four rugs, each of which named one door.

| Door | The room | What the rugs there allow | A place that they miss |
|---:|---|---|---|
| 1 | a string from $0$ to $1$ | below $0.4$, and above $0.6$ | $\frac12$ |
| 2 | a lamp | dark | burning |
| 3 | a chair and a bed | the chair | the bed |
| 4 and on | anything | no rug names these doors | any place |

At no door do the patches cover the room, and so one can write down a missed place for each door: $(\frac12,\text{burning},\text{bed},\dots)$. This is an address. Is the person who lives there on a rug? A rug asks at one door only, and just there this person is in the wrong place. So this resident has bare feet.

![Figure 3. Another palace, with a string behind each of its two doors, seen from above. A rug that names one door is a strip. If the strips leave a gap in each direction, the gaps cross, and there somebody has bare feet.](figs/03-en.svg)

Turn this round, and it is a proof. Suppose that rugs of this kind cover *everybody*. Then there is a door at which the patches cover the whole room, for if each room had a missed place, the missed places together would be an address with bare feet. The room behind that door is compact, so finitely many of its patches are enough. And the rugs with these patches cover the whole palace, because everybody has a place in that room. In Oliver's case one more rug is enough, *at door 3 on the bed*. Together with *at door 3 on the chair* it covers everybody, and the other three go back to the cupboard.

This second proof of Tychonoff's theorem has no voice in it. But at one point it takes a missed place out of each room, in infinitely many rooms at once and without a rule. There is the old lady again at door 19. (A third proof uses nets, which are sequences with a more general kind of step. It costs the same.)

## The card that says "sold out"

At this point Professor Abel, who teaches mathematics in Topolia and had come up on the second sledge, asked for a pencil. He said that no proof could be cheaper, and that he could show why. If somebody gives you Tychonoff's theorem for nothing, you can make the axiom of choice out of it.

He laid one more thing into every parcel, a card with the words "sold out". The card is the same everywhere, and so there is a rule for it. *The card at every door* is an address, and the new palace has at least one resident, without any axiom.

Now each parcel becomes a compact room. For this one has to say which sets are open: nothing at all, the card alone, and each set that leaves out only finitely many things. Is this room compact? Cover it with open patches, and look at one that has a present in it, not only the card. It leaves out finitely many things. Take one more patch for each of these, and the room is covered.

![Figure 4. The open sets of a parcel with the card. A patch that contains a present leaves out only finitely many things.](figs/04-en.svg)

By Tychonoff's theorem the palace of these rooms is compact. Let $F_i$ be the set of all residents who have a real present at door $i$, and not the card. A set is closed if what lies outside it is open. Outside $F_i$ are the residents with the card at door $i$. They fill a rug that names one door, since the card alone is an open set. So $F_i$ is closed.

Take three of these sets, for example $F_1$, $F_3$ and $F_7$. Does one resident belong to all three? Yes: choose by hand at doors 1, 3 and 7, and at all other doors take the card. With any finite number of doors one does the same.

Now comes a rule about closed sets from Chapter 5. *In a compact world, if any finitely many of some closed sets have a common point, then all of them together have one.* The pieces of string from $0$ to $1$, from $0$ to $\frac12$, from $0$ to $\frac13$ and so on are an example, and the end $0$ is in them all. The reason is the suitcase. If no point were in all the closed sets, then each point would be outside one of them, and the outsides would be open rugs that cover everybody. Finitely many of these rugs would be enough, and so finitely many of the closed sets would have no common point.

So there is a resident who belongs to every $F_i$. This one has a present at every door and no card anywhere. That is a choice from all the parcels, and it came out of the theorem without the axiom.

![Figure 5. The dashed line takes presents at three doors and cards elsewhere. Compactness gives a line without a card.](figs/05-en.svg)

Which socks are they? The theorem does not say, and neither does the axiom.

## Bernard's bill

So Tychonoff's theorem and the axiom of choice are worth the same: from each one gets the other. But the theorem was needed there for rooms of a special kind. In a parcel with infinitely many presents two presents can never be parted by open patches that do not meet, because each of the two patches leaves out only finitely many things. Such a room is not Hausdorff. Those who only pack strings, lamps and balls pay less. Their limits are unique, as in the last tale, and nobody has to choose in the fog. All that they need is that a list of answers can be completed to a voice. That sentence is called the **ultrafilter lemma**. It follows from the axiom of choice, but the axiom does not follow from it.

| What is to be packed | The price |
|---|---|
| finitely many compact rooms | nothing |
| any number of compact Hausdorff rooms | the ultrafilter lemma |
| any number of compact rooms of every kind | the axiom of choice |

No line can be had for less, because from the packing one can prove the very sentence that is its price. We have seen this for the last line. For the middle line it is true too, but we do not prove it here.

![Figure 6. Three prices. An arrow in both directions means that each side gives the other.](figs/06-en.svg)

In books the axiom also goes under two other names. One is **Zorn's lemma**, which stands in the mathematical secret below. The other, the **well-ordering theorem**, promises for each set an order in which every nonempty part has a first member. If all the socks in the world stand in such an order, the old lady can say "the first one" and go back to bed. From each of these three sentences one can prove the other two.

## The road so far

![Figure 7. From the shoes to the bill.](figs/07-en.svg)

::: {.verse}
**The Bill**

| A rule can choose at every door
|     While we are fast asleep.
| Without a rule, for socks galore,
|     The choosing is not cheap.
|
| With cards for most and socks for few
|     An address soon is made.
| The theorem finds the others too,
|     And so the bill is paid.
|
| Whoever packs the whole long hall
|     Has picked a sock throughout.
| Whoever picks no sock at all
|     Must leave the palace out.
:::

The old lady put on one sock and looked at the bill for a long time. It was a very large price for a suitcase. What can one do with a theorem that cost so much?

## The mathematical secret

> **Axiom of choice.** If $X_i\ne\varnothing$ for each $i\in I$, then $\prod_{i\in I}X_i\ne\varnothing$. A point $x$ of this product is a choice function, $i\mapsto x_i\in X_i$.
>
> **Zorn's lemma.** Let a set be partly ordered. If each chain in it, a part in which any two members can be compared, has an upper bound in the set, then some member of the set has nothing above it. (An upper bound of a chain is a member that no member of the chain exceeds.)
>
> **Alexander's subbase lemma.** Let $\mathcal S$ be a subbasis of the topology of $X$. If each cover of $X$ by sets of $\mathcal S$ has a finite subcover, then $X$ is compact.
>
> **Kelley's theorem.** If each product of compact spaces is compact, then the axiom of choice holds. The proof uses $Y_i=X_i\cup\{\infty\}$, whose open sets are $\varnothing$, $\{\infty\}$ and all sets with a finite complement.
>
> **The price.** In ZF, Tychonoff's theorem is equivalent to the axiom of choice. For compact Hausdorff spaces it is equivalent to the ultrafilter lemma, which is weaker.

The sign $\varnothing$ is the empty set and $\ne$ is "is not equal to". A subbasis is a family of open sets from which finite intersections, and then unions, make all open sets. For a product, the sets $p_i^{-1}(U)$ form one, where $p_i^{-1}(U)$ contains all addresses whose line $i$ is in the open set $U\subseteq X_i$. They are the rugs that name one door. The point $\infty$ is the card. ZF is the usual list of axioms of set theory without the axiom of choice. "Equivalent in ZF" means that each statement can be proved from the other and these axioms. Without proof we have used Alexander's lemma, the equivalence for Hausdorff spaces, and the statement that the ultrafilter lemma is weaker.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Axiom of choice | Socks behind infinitely many doors | Say that somebody is at home if no room is empty |
| Choice by a rule | The left shoe, while the old lady sleeps | Know when the axiom is not needed |
| Subbase lemma | Strips on the floor, each of which names one door | Test compactness with the simplest covers only |
| Kelley's card | A card "sold out" in every parcel | Get the axiom of choice out of Tychonoff's theorem |
| The price list | A bill with three lines | Know what a proof has used |

## Think about it

1. Behind each door there is a parcel with finitely many whole numbers, and none of the parcels is empty. Does one need the axiom of choice to take one number out of each?
2. In Abel's proof somebody chooses by hand at doors 1, 3 and 7. Why does this not use the axiom of choice?
3. A parcel contains one pair of socks and the card. List its open sets by Abel's rule. Is this room Hausdorff?

::: {.answers}
**Answers.** 1. No. Take the smallest number of each parcel. This is a rule.

2. These are three choices, and three choices can be made one after the other. For all other doors there is a rule, namely the card.

3. The room has three things, so each set leaves out finitely many, and all $2^3=8$ sets are open. Each thing has a patch to itself, and so the room is Hausdorff. Only a parcel with infinitely many presents gives a room that is not. (So for pairs of socks the ultrafilter lemma is enough. That is the "weaker form" in the table of the tale.)
:::

## History notes

**Russell's millionaire bought boots.** The socks come from Bertrand Russell. In his "Introduction to Mathematical Philosophy" of 1919 there is a millionaire who buys a pair of socks whenever he buys a pair of boots, until he has infinitely many pairs of each. Among boots, says Russell, one can choose all the right ones or all the left ones, but with socks "no such principle of selection suggests itself". He adds that for socks in the real world some principle can always be found, as Oliver finds one here. He does not speak of the axiom of choice. His name for it is the multiplicative axiom, and it is what the old lady needs at door 19.

*Source: Bertrand Russell, "Introduction to Mathematical Philosophy", Chapter 12, Project Gutenberg.*

**Two pages that closed the circle.** Every proof of Tychonoff's theorem in this chapter spends some choice. In 1950 John L. Kelley showed the way back, in a paper of two pages in the journal "Fundamenta Mathematicae". Its title says it all: "The Tychonoff product theorem implies the axiom of choice". The Stanford Encyclopedia of Philosophy lists the theorem among the equivalents of the axiom, and adds that for compact Hausdorff spaces it is weaker. The card "sold out" is his additional point in the clothes of this tale.

*Source: Stanford Encyclopedia of Philosophy, "The Axiom of Choice".*
