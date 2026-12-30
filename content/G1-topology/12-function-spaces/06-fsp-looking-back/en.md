---
title: The Last Train from Topolia
form: 2
quote: "Height: none of our business. Number of pieces: one. Fits into a suitcase: yes."
by: "Passport of a ring, issued on the last evening"
---

Edmund's endless directory took up a table of its own, and when the letter B did not fit on it, a second one.

The King had invited everybody to the square for the last evening. The train was to leave at nine. Each guest laid one thing from his trade on the long table, and Edmund laid a single volume there. Oliver put his ruler beside them. In this country it had been a peg for the cat, it had lain in a locked drawer, stirred a painter's tea and stood in a shop window as a pledge, and now and then it had even measured something. Then the King took up the question with which everything had begun, in a shop that sold forty kinds of string: if nobody has a ruler, what can one still say about the shape of a place?

![Figure 1. The long table on the last evening. From left to right lie the things of the twelve chapters.](figs/01-en.svg)

::: {.verse}
**The Long Table**

| A tile, a ring, a pot of glue,
|     A map that no one folds,
| A suitcase with a lock or two
|     For all the worlds it holds.
|
| The postman's book, the painter's black
|     That slowly turns to white,
| A sieve, a journal in a sack,
|     Some keys, a box shut tight.
|
| Fine threads, and last a small machine
|     That hums when it's been fed.
| The ruler lies there, short and clean,
|     And waits to go to bed.
:::

## Twelve things and what they say

They walked along the table from the first thing to the last, and each guest said in one sentence what one can do with his.

| | Guest | On the table | What it says about a place |
|---:|---|---|---|
| 1 | the builder with the cart | a round tile and a list | A place is known when one knows which sets are open |
| 2 | Weyla, the architect | a clay cup and a clay ring | Two places are the same if one can go there and back without a tear |
| 3 | Möbius, the tailor | scissors and glue | New places come from cutting out, multiplying and gluing |
| 4 | the King | a crumpled map | One can ask how many pieces a place has |
| 5 | Bernard, the librarian | the leather suitcase | One can ask whether finitely many of the rugs always suffice |
| 6 | Edmund, the postmaster | the endless directory | One can ask how well points are kept apart, and how long a list of open sets must be |
| 7 | Victor, the painter | a picture from black to white | Between two separate closed lands one can often paint without a jump |
| 8 | Moore and Cartan | a journal and a sieve | Some places lie beyond every walk with steps 1, 2, 3, and a journal or a sieve still leads there |
| 9 | Alexander, the keeper of the keys | three keys | Compact rooms make a compact palace, however many they are |
| 10 | Nagata, the ruler maker | a box with a new label | Some places can have a ruler and some cannot |
| 11 | Baire, the traveller | a map with thin threads | No list of thin threads can cover a whole map from which no point is missing |
| 12 | Ascoli | a brass machine | A function can be a point, and two rules decide which crowds can be packed |

Behind the word "often" in line 7 there is a condition. The place must be normal, as Chapter 6 called it: separate closed sets have separate neighbourhoods. The evening was too short for all the conditions, but Victor did not want his to be forgotten.

## Passports for places

Professor Abel, in whose house the children had stayed, had brought a stack of passports. In a passport there is usually a line for the height. He had crossed it out, because it needs a ruler, and had written four questions instead. Is the place in **one piece**, or can one divide it into two open parts that have no common point, with neither of them empty? Is it **compact**, like a suitcase that closes? Is it **Hausdorff**, so that any two points have neighbourhoods that do not meet? And is it **metrizable**, so that some ruler gives exactly its open sets?

| Place | One piece | Compact | Hausdorff | Metrizable |
|---|---|---|---|---|
| the segment from 0 to 1, with its ends | yes | yes | yes | yes |
| the same segment without its ends | yes | no | yes | yes |
| a ring | yes | yes | yes | yes |
| the Kingdom of Fractions | no | no | yes | yes |
| a place with only two points $a$ and $b$ | yes | yes | no | no |
| a cube with one direction for each real number | yes | yes | yes | no |
| the library of machines from 0 to 1 | yes | no | yes | yes |

Some of the entries can be read off at once. The fractions fall apart at the root of $2$: some lie below it, the others above it, and no fraction lies on the border. The library has the largest gap of Tale 12.2 as its ruler. It is in one piece, because each machine can be turned slowly into each other one, and it is not compact, as the lamp of Tale 12.5 knows.

The two points are the smallest odd case. In this place, as in Tale 12.3, the open sets are the empty set, the set $\{a\}$ and the whole. Each neighbourhood of $b$ contains $a$ too. So nobody can keep the two apart, and no ruler fits, because a ruler would give them a distance and with it separate neighbourhoods. The cube is the opposite case, so large that no ruler can manage it. It is compact by Tychonoff's theorem. But each neighbourhood in it speaks of finitely many directions only, as the postman of Chapter 9 said, so a list $1,2,3$ of neighbourhoods never speaks of them all. With a ruler, the rooms of radius $1,\frac12,\frac13$ and so on round a point would be a list that forgets nothing.

![Figure 2. Six of the places from the table. A dashed end does not belong to the place. The fractions from 1 to 2 are drawn in rows, and the number at the left is the denominator. The cube is missing, because it has too many directions for a sheet of paper.](figs/02-en.svg)

**None of these entries changes when a place is bent.** All four questions speak only of open sets, and a homeomorphism carries open sets to open sets, there and back.

## Two places with the same passport

Oliver was content. So the passport says which place it is, and one only has to look it up. Then he saw that the segment and the ring have the same four entries.

Are they perhaps the same place? Take a point out. If it lies inside the segment, two pieces remain. From the ring one may take any point, and the rest is still in one piece, like a necklace with an open clasp. Now suppose that a homeomorphism led from the segment to the ring. It would carry the segment without a point to the ring without a point, and two pieces would become one. This is impossible. So the two places are different, and the passport had not noticed it.

![Figure 3. Without one point the segment has two pieces. The ring still has one.](figs/03-en.svg)

So equal passports prove nothing, and different passports prove that two places are different. Alice wanted to know how many lines a passport would need to be perfect. Nobody at the table could tell her.

## What only the ruler knows

Oliver felt sorry for his ruler. What does it know that all the others do not?

It knows lengths, angles and areas. But two more words belong to it, and they sound as if they belonged to the place. Take a short road from $-1$ to $1$ without its ends, and send the point $x$ to $\frac{x}{1-|x|}$.

| Point on the short road | 0 | 0.5 | 0.9 | 0.99 | 0.999 |
|---|---:|---:|---:|---:|---:|
| Point on the endless road | 0 | 1 | 9 | 99 | 999 |

This goes to every point of the endless road, and there is a way back without a tear. So for Topolia the short road and the endless road are the same place. Yet the short one is **bounded** and the endless one is not. And the steps $0.9$, $0.99$, $0.999$ crowd together on the short road and arrive nowhere, because $1$ is not a part of it. On the endless road each row that crowds together does arrive, so the endless one is **complete** and the short one is not. Both words are about the ruler. The place does not know them.

![Figure 4. The short road above, the endless road below. The points near the end are carried away further and further.](figs/04-en.svg)

| The place decides | The ruler decides |
|---|---|
| how many pieces there are | how long, how wide, how large |
| whether it is compact | whether it is bounded |
| where a given row of points arrives, if it arrives | whether every row that crowds together has to arrive |
| whether some ruler can fit | which of these rulers one takes |

## A ball of string

Alice had a ball of string. Whenever the reason for one thing on the table used another thing, she tied the two together.

She began with Ascoli's machine. The suitcase of machines closes because a palace of compact rooms is compact, so a string goes to the keys. For the keys one must know how to multiply places, and a string goes to the scissors. One must know the suitcase. And one must have a sieve, since the shortest proof of Tychonoff's theorem catches each trip in the finest sieves, the ultrafilters. If you cut one of these strings, the theorem is still true, but this proof of it falls down and one must look for another. For the machines from 0 to 1, Tale 12.5 has one that needs no keys, only squared paper.

Nagata's box also had a string. A ruler can be put together from many of Victor's pictures, and Victor can paint because separate closed lands have the neighbourhoods that Chapter 6 checks. Baire's map got two strings, because his theorem has two proofs, one with a ruler and one with compact rooms. And the King's map was tied to the machine, since in Tale 12.4 a road between two machines is a curve that bends into another. The tile and the clay were not tied to anything on the table, because everything else stands on them.

![Figure 5. The strings on the table. The orange ones hold up Ascoli's theorem, and the dotted ones hang over the edge.](figs/05-en.svg)

You have seen a drawing of this kind before, in every underground station. A map of the underground does not show how far it is from one station to the next, and its lines are much straighter than the tunnels. And still nobody gets lost. A traveller wants to know which station follows which and where the lines meet, and this has survived the bending.

![Figure 6. Seven stations as they lie under the town, and the same seven on the map in the station.](figs/06-en.svg)

Some strings were longer than the table. Alice looked for the edge of her map and did not find one.

| From here | the string leads to | where one asks |
|---|---|---|
| Edmund's and Victor's things | manifolds | What can one do in a world that looks like a plane near each point? |
| the King's map and the rope round the post | algebraic topology | How does one count holes? |
| the builder's list of open sets | measure theory | Which sets can be given a size? |
| Ascoli's machine | functional analysis | What is geometry in a space of functions? |

## The road so far

![Figure 7. The volume in six steps.](figs/07-en.svg)

It was a quarter to nine, and the King had still not had his answer. In the end Oliver gave it, and he forgot to look at his ruler. One can say how many pieces the place has, and how many are left without a point. One can say whether it can be packed, whether its points can be kept apart, where its roads arrive, and whether a ruler could live there at all. One cannot say how big it is. And whoever bends it changes none of these answers.

The King asked him to say it once more, more slowly, because he was writing it down.

Then everybody walked to the station. Möbius had tied a paper band round the luggage, and it had only one side. The cat Euclid lay asleep in the basket on top and said goodbye to nobody. The window of the compartment fell shut each time it was opened, until Oliver put his ruler under it. It had exactly the right length.

They leaned out and waved. The builder was the first who could not be seen any more, then Weyla, then the keys of Alexander, which had glittered longest. The square became as small as a stamp. But "small" is a word for rulers. What the children knew about the square was still true, all of it. It was in one piece. It would have gone into the suitcase. And any two people who stood in it could have kept apart, but nobody did.

![Figure 8. The ruler holds the window open. Far behind lies the square with its lamps.](figs/08-en.svg)

::: {.verse}
**From the Window**

| The square grew smaller in the night,
|     A plate, a coin, a pea.
| The King was just a dot of light,
|     And still he waved at me.
|
| A ruler says, "It shrinks, it shrinks,
|     It's nearly gone by now."
| But no road breaks, no island sinks,
|     No leaf falls from its bough.
|
| One piece it was, one piece it stays,
|     However far we ride,
| With all its roads and crooked ways
|     Still joined up side by side.
:::

On the seat by the window lay a parcel in brown paper. On it stood in Ascoli's handwriting: "For the tunnel." What does a librarian of machines give to people who have a long night before them?

## The mathematical secret

> **Definition.** A property of spaces is a **topological property** if a space that is homeomorphic to a space with the property has it too.
>
> **Proposition.** Connected, compact, Hausdorff and metrizable are topological properties.
>
> **Proposition.** The spaces $(-1,1)$ and $\mathbb R$ are homeomorphic, by $h(x)=\dfrac{x}{1-|x|}$ with the inverse $h^{-1}(y)=\dfrac{y}{1+|y|}$. So bounded and complete, for the usual distance, are not topological properties.
>
> **Proposition.** The segment $[0,1]$ and the circle are connected compact metrizable spaces, and they are not homeomorphic.

How to read the signs: $(-1,1)$ is the set of all $x$ with $-1<x<1$, and $\mathbb R$ is the whole number line. In $h$ the denominator $1-|x|$ is the distance to the nearer end. It becomes small there, and so the fraction becomes large.

The reason for the first proposition is one sentence: each of the four words is defined by open sets only, and a homeomorphism carries the open sets of one space exactly to those of the other. For the last one, take away the point $\frac12$. The set $[0,\frac12)\cup(\frac12,1]$ is not connected, and the circle without a point is connected, since it is homeomorphic to $\mathbb R$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Topological property | A passport without a line for the height | Say what stays true after bending |
| Different entries | Two passports side by side | Prove that two places are different |
| Taking a point out | The cut segment and the open necklace | Find a difference that the passport missed |
| Bounded, complete | The short road that became endless | Remember which words need a ruler |
| Strings between ideas | The map of the underground | See what a proof rests on |

## Think about it

1. Fill in the passport of the whole numbers $1,2,3,\dots$, if each set of them is open. Compare it with the passport of the fractions. Are the two the same place?
2. A figure of eight is made of two rings that touch in one point. Is it the same place as a ring?
3. Can you tell a line from a plane by taking out one point? And a plane from the space in which we live?

::: {.answers}
**Answers.** 1. One piece: no, each number is a piece of its own. Compact: no, since one may cover each number with its own small rug, and then none can be spared. Hausdorff: yes. Metrizable: yes, with the usual distance. The entries are those of the fractions. But among the whole numbers a single point is an open set, and among the fractions it is not, because other fractions are always near. So they are different places. 2. No. If you take out the point in which the two rings touch, two pieces remain. No point of a ring does that. 3. The line falls into two pieces, and the plane without a point is still in one piece, so they are different. The space without a point is also in one piece, so for the plane and the space the trick fails. They are different too, but for this one needs the loops of algebraic topology and their relatives in higher dimensions.
:::

## History notes

**The word topology travelled to Sicily.** Johann Benedict Listing had been a student of Gauss in Göttingen. After his doctorate he went to Sicily as the assistant of a friend who studied volcanoes. In his spare time he thought about shapes and their connections, a subject that Gauss had suggested. He wrote a long letter about it to Müller, his old teacher at school, and in this letter of 1836 the word "topology" appears for the first time. In 1847 he used it in the title of a book. There he says that this science looks at connection, position and order "always without regard to matters of measure or quantity". It is the same demand with which the King's guests began: put the ruler away and see what is left.

*Source: J. J. O'Connor and E. F. Robertson, "Johann Benedict Listing", MacTutor History of Mathematics Archive.*
