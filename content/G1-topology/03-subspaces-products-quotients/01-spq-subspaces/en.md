---
title: A Kingdom inside a Kingdom
form: 2
quote: "Everything is open, sir, if you ask it at home."
by: "The clerk at the registry, after lunch"
---

Other people bring home postcards. Mr Möbius brought home maps, one from every town in which he had ever threaded a needle, and he carried them in a brown leather bag together with a pair of scissors, a pot of glue and a roll of paper. He was a tailor, and he had come to stay with Professor Abel for a few days. At breakfast he moved the butter to one side and unrolled a map of the whole of Topolia.

"This is a handsome country," he said, "but it is too large for me. I only want your garden, Professor." He took his scissors and cut along the hedge. The garden came out neatly, and the rest of the country slid under the table, where the cat sat down on it.

So now the garden lay alone between the cups. Topolia does not measure anything. What makes a world of it is the list of its open sets, and an **open set** is a neighbourhood in which each resident has some room on all sides. But all those neighbourhoods had been drawn for the whole country. Alice looked at the small piece of paper. Who was going to make a list for the garden?

## What the scissors leave

Before he cut, Möbius had coloured one neighbourhood blue. It covered a corner of the garden and three houses in the street behind it. The houses were under the table now. What remained in the garden was a blue corner.

![Figure 1. The blue neighbourhood before and after the cut. In all our pictures, a dashed edge does not belong to the set and a solid edge does.](figs/01-en.svg)

"Then that is a neighbourhood of the garden," said Alice.

That is the whole rule. Call the country $X$ and the garden $A$. Take each open set $U$ of the country, and keep only the part of it that lies in the garden. This part is written $U\cap A$, the points that are in $U$ and also in $A$. All the parts together are the open sets of the garden. The garden with this list is called a **subspace** of $X$, and the list is its **subspace topology**.

Look at a gardener who stands exactly on the hedge, inside the blue corner. In the country he has a street behind him. In the garden there is nothing behind him, not even a hole. So he has all the room that there is, for the street behind the hedge does not belong to his world.

Is this list always a proper one? A topology has rules: the empty set and the whole space are on the list, any number of open sets together make an open set, and two open sets cross in an open set. We can test it on a hamlet with four houses, 1, 2, 3 and 4. There nobody has to look for room. The list is simply given, and it has six open sets. A fence goes round the houses 2, 3 and 4.

| Open set of the hamlet | What remains inside the fence |
|---|---|
| no house | no house |
| 1 | no house |
| 1, 2 | 2 |
| 3, 4 | 3, 4 |
| 1, 3, 4 | 3, 4 |
| 1, 2, 3, 4 | 2, 3, 4 |

![Figure 2. The hamlet, and what is left inside the fence. House 2 alone was not a neighbourhood of the hamlet. Inside the fence it is one.](figs/02-en.svg)

Four different sets are left, and they obey the rules. It has to be so in every world, because it does not matter to the scissors when they are used. You can join two neighbourhoods and then cut, or cut both and then join the pieces, and you hold the same thing in your hand. It is the same when two neighbourhoods cross. So the garden needs no laws of its own.

House 2 has gained something, though. In the hamlet it was never alone, for each neighbourhood of house 2 held house 1 too. Inside the fence, house 1 is gone, and house 2 is a neighbourhood all by itself.

## The same set, twice at the registry

Professor Abel took a piece of string, wrote 0 at one end and 1 at the other, and set an ant on the 0. The numbers are only names for the places, for nobody measures here. Then he coloured the string blue from 0 up to $\frac12$. The point 0 was blue and the point $\frac12$ was not. Is the blue part an open set?

On the endless number line it is not. The point 0 is in it, and just to the left of 0 are numbers that are not in it, so the point 0 has no room on that side. But the ant does not live on the line. The ant lives on the string, and at 0 the string stops. Everything that is near 0 in the ant's world is blue. If you want it with scissors, here it is:

$$\left(-\tfrac12,\ \tfrac12\right)\cap[0,1]=\left[0,\tfrac12\right)$$

A round bracket leaves the end point out, and a square one keeps it. On the left stands an open set of the line, and on the right is what it leaves on the string.

![Figure 3. Above, the point 0 has neighbours on its left that are not blue. Below, it has no neighbours on its left at all.](figs/03-en.svg)

Oliver thought this was an injustice, and in Topolia you report an injustice to the registry. He took the ant's string there before lunch. The clerk looked at the blue part, breathed on his stamp, and stamped it OPEN. After lunch Oliver came back with the very same blue part, drawn on the number line. The clerk looked at it, breathed on his other stamp, and stamped it NOT OPEN. Oliver put the two papers side by side on the counter and asked him politely which one he would like to take back.

The clerk looked from one to the other for a long time. Then he went into the back room, and there was a sound of filing.

::: {.verse}
**The Clerk's New Stamp**

| A small piece of string was brought in to be seen.
| "It is OPEN," he stamped, in his very best green.
| Then the same piece came back on a line without end,
| And the stamp said NOT OPEN. "Explain that, my friend!"
|
| "Did it grow? Did it shrink? Did it change on the way?
| Is it open or not, sir? Which one do you say?"
| The clerk took both stamps, and he filed and he frowned,
| And he brought back a new one, much longer, and round.
|
| "OPEN IN," it began, and then came a white space,
| Where the person who asks has to write down the place.
| For open means room for each one all around,
| And what lies around them depends on the ground.
:::

![Figure 4. The two old stamps and the new one. Nobody gets a stamp now before the line is filled in.](figs/04-en.svg)

So "open" is not a colour that a set has. You must know the set, and also the world that it lies in. With the new stamp, the clerk soon had a tidy page:

| Set | Open in the line? | Open in the string $[0,1]$? |
|---|---|---|
| $[0,\frac12)$ | no | yes |
| $(\frac14,\frac34)$ | yes | yes |
| $[0,\frac12]$ | no | no, there is no room to the right of $\frac12$ |
| $[0,1]$ | no | yes, it is the whole world |

There is one case in which you may forget the stamp. Suppose that the garden has no hedge, so that the garden $A$ is itself an open set of the country. Then $U\cap A$ is a crossing of two open sets of the country, and so it is open in the country as well. The open sets of such a garden are just the open sets of the country that lie in it. With the hedge this fails: the blue corner of Figure 1 is open in the garden and not in the country.

Closed sets go through the scissors in the same way. A **closed set** is the part that an open set leaves over. So the closed sets of the garden are the closed sets of the country, cut along the hedge. The same holds for a **closure**, a set together with all the points that it comes as near as you like to. The closure of $(0,\frac12)$ in the line is $[0,\frac12]$. In a string $(0,1]$ that has lost its point 0, it is $(0,\frac12]$, because a point that is not in the world cannot be added.

## A bead and a crowd

Now the professor laid a single bead at the number 2, and declared that the world was the string and the bead: $[0,1]$ together with $2$. The neighbourhood $(1.5,\ 2.5)$ of the line catches the bead and nothing else. So the bead is an open set, all alone. The string is one too, for $(-0.5,\ 1.5)$ catches all of it and nothing of the bead. In this world the string is open, and what it leaves over, the bead, is open. Each of the two is therefore both open and closed. On the whole line, only the empty set and the line itself are both, and the reason has to wait for the next chapter.

Does a world of separate beads always fall apart like this? Oliver was sure of it. The professor threaded beads at $1,\ \frac12,\ \frac13,\ \frac14$ and so on without end, and one last bead at $0$.

![Figure 5. Above, a bead that stands alone. Below, each bead except 0 has a neighbourhood for itself, and each neighbourhood of 0 holds a crowd.](figs/05-en.svg)

The bead $\frac13$ has a gap on both sides, so it is a neighbourhood by itself. But take any neighbourhood of $0$, however short. It reaches some small distance to the right, and all the beads from some number on are already there. No bead touches the bead 0. But the others come nearer to it than any distance that you can name, and so it can never be alone.

## A string round a ring

"One more," said Möbius, "because it has cost me a customer." He laid the string in a wavy line on the tablecloth. The string has its own open sets. But the wavy line is also a piece of the tablecloth, and it gets open sets with the scissors. The two lists agree. Remember that a map is **continuous** if the points that land in an open set always form an open set. A map that puts a space one to one and continuously into a larger one, so that these two lists agree, is an **embedding**. The larger world then holds a true copy of the smaller.

Then he cut off the last point of a string, the 1, and laid what was left, $[0,1)$, once round a brass ring. Every place on the ring got exactly one point of the string. No point of the string was torn from its neighbours: whatever lands in an open set of the cloth is open on the string, so the map is continuous. It looks like a perfect fit.

The ant did not think so. On the string, the part $[0,\frac14)$ is a neighbourhood of 0. On the ring, every open set of the tablecloth that catches the point 0 also catches a whole last piece of the string, all from 0.95 on perhaps, or only from 0.999 on. Those points have come round from the other end. No open set leaves only $[0,\frac14)$.

![Figure 6. One to one, continuous, and still not an embedding. On the string, 0 and 0.95 are far apart. On the ring they are neighbours.](figs/06-en.svg)

So the ring is not a copy of that string. The points are all there, but the neighbours are different. And a customer does not count the points of his coat. He notices where it pinches.

## The road so far

![Figure 7. From the map on the breakfast table to the string round the ring.](figs/07-en.svg)

Who makes the list for the garden? Nobody has to. You take the list of the country and cut. While the others looked for the lid of the butter, Möbius sang what every tailor's apprentice learns in the first week:

::: {.verse}
**The First Lesson of Scissors**

| Cut out a garden from a town:
| You need not write a new law down.
| What open sets have left inside
| Is open there on every side.
|
| What closed sets leave is closed there too,
| And joins and crossings all come through.
| But when you ask, your cap in hand,
| If it is open, name the land.
:::

To cut a small world out of a large one takes a pair of scissors. Oliver wanted to know if it also works the other way, and one can make a large world out of two small ones. Möbius pulled a loose thread from his sleeve and then another, and held one across the other. "How does a weaver do it?" he asked. And as nobody thinks well about weaving on a hot day, he proposed that they should think about it over an ice cream.

## The mathematical secret

> Let $X$ be a space with the topology $\mathcal T$, and let $A\subseteq X$.
>
> **Subspace topology:** $\mathcal T_A=\{\,U\cap A : U\in\mathcal T\,\}$. It is a topology on $A$.
>
> **Closed sets and closures:** the closed sets of $A$ are the sets $F\cap A$ with $F$ closed in $X$. For $B\subseteq A$, the closure of $B$ in $A$ is $\overline B\cap A$.
>
> **An open piece:** if $A$ is open in $X$, the open sets of $A$ are exactly the open sets of $X$ that lie in $A$. If $A$ is closed in $X$, the same holds for closed sets.
>
> **Maps into a piece:** let $\iota:A\to X$ be the inclusion, which sends each point to itself. A map $g:Z\to A$ is continuous if and only if $\iota\circ g:Z\to X$ is continuous.
>
> **Embedding:** a map $f:Z\to X$ that is a homeomorphism from $Z$ onto the subspace $f(Z)$ of $X$.

How to read the signs: $A\subseteq X$ says that each point of $A$ is a point of $X$, and $U\in\mathcal T$ says that $U$ is on the list of open sets. The curly brackets collect all the sets that the line describes. $\overline B$ is the closure of $B$ in $X$. A homeomorphism is a one-to-one map onto, continuous in both directions, so it carries one list of open sets exactly to the other. The sign $\iota\circ g$ is read from the right: first $g$, then $\iota$.

The line about maps says that a walk in the garden is without jumps exactly when it is a walk without jumps in the country. The reason is short. The points of $Z$ that $g$ sends into $U\cap A$ are the same points that $g$ sends into $U$, since $g$ never leaves $A$. It follows that $\mathcal T_A$ is the shortest list for which the inclusion is continuous.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Subspace | The blue corner that stays after the cut | Give a piece its own open sets |
| Open in what? | The long stamp with a white space | Avoid a quarrel about nothing |
| Open piece | A garden without a hedge | Know when the two lists agree |
| Closed set and closure | The same scissors | Move facts from the large world to the small one |
| A point that is open alone | The bead at 2, and never the bead at 0 | See if a world falls into parts |
| Embedding | The string on the cloth, not round the ring | Know if a copy is a true copy |

## Think about it

1. In the hamlet of Figure 2, the fence goes round the houses 1 and 3 only. Which sets are open inside the fence?
2. There is a pond in the garden. You can cut the pond out of the map of the country, or first cut out the garden and then the pond. Do you get the same open sets for the pond?
3. The world is the interval $(0,2)$ without its two end points. Is $(0,1]$ open in it? Is it closed in it?

::: {.answers}
**Answers.** 1. All four: no house, 1, 3, and both. The set of house 3 alone is what is left of 3, 4. 2. Yes. The points that are in $U$, in the garden and in the pond are the points that are in $U$ and in the pond, because the pond lies in the garden. 3. It is not open: at 1 there is no room on the right. It is closed, for it is what the closed set $[0,1]$ of the line leaves in $(0,2)$. The point 0 is missing, but it does not live in this world.
:::

## History notes

**The real Möbius.** Our tailor is invented, and his name is borrowed. August Ferdinand Möbius was born in 1790 and was a professor in Leipzig. By profession he was an astronomer, and in 1848 he became the director of the observatory there. In 1840 he posed a small problem. A king with five sons leaves a will: the kingdom must be divided into five regions, and each region must share a border with all the other four. It cannot be done if each region is to be in one piece. No region has a size in this problem. Only the borders count, and so the question belongs to Topolia, like the cut along our hedge.

*Source: MacTutor History of Mathematics, "August Ferdinand Möbius".*
