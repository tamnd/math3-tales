---
title: The Shop That Sold No Ruler
form: 2
quote: "A ruler? With pleasure, sir. And how long would you like your metre to be?"
by: "The shopkeeper beside the station"
---

The shop beside the station sold forty kinds of string, and no ruler. Alice and Oliver had come to Topolia for the summer, and their train had just left again without them. Professor Abel had written that he had taken a house in the garden district. Oliver wanted to know how far that was, and for this he needed a map and a ruler.

A map was there. The shopkeeper laid it on the counter, and while she looked for a paper bag she leaned on it with her elbow. The garden slid away from the harbour by the width of a hand. The map was printed on rubber.

Oliver waited until it was flat again, and asked once more for the ruler. She took the map by two corners. "Which length do you want to measure," she asked, "this one, or this one?" Between the two she had pulled. It was the custom of the country, she explained. Here one might bend and stretch a thing as one liked, if one did not tear it. A ruler would only have started quarrels. But what can a map still say, if nobody may ask it how far something is?

## What the rubber does not change

There were four houses on the map, A, B, C and D. The children were expected in house A. Round A and B ran a dashed line with the word "garden", and round C and D another one with the word "harbour". Oliver used his thumb as a ruler and asked the map a few questions, and then the shopkeeper pulled and he asked them again.

| Question | The map at rest | The map pulled |
|---|---|---|
| How far is it from A to B? | 2 thumbs | 5 thumbs |
| How far is it from B to C? | 3 thumbs | 3 thumbs |
| Which house is nearer to B? | A | C |
| Are A and B in one district? | yes | yes |
| Is C in the garden district? | no | no |

![Figure 1. The map at rest and the map pulled. The lengths change. The dashed line goes along with the houses inside it.](figs/01-en.svg)

Even the word "nearer" depends on the hand that pulls. The last two answers do not, because the dashed lines are printed on the same rubber as the houses, and they go where the houses go. So on the back of the map the shopkeeper had printed only what is always true. It was a list of all districts, and it was short:

$$\varnothing,\qquad\{A,B\},\qquad\{C,D\},\qquad\{A,B,C,D\}.$$

The curly brackets hold the houses of a district. The sign $\varnothing$ is the empty district, in which nobody lives. She was fond of it, because it had never made a complaint.

In Topolia such a list *is* the town. The set of all houses is called $X$. The list is called a **topology** on $X$ and is written $\mathcal T$, and $X$ together with its list is a **topological space**. Each district on the list is called an **open set**. Nothing else is told about a place, and this book shows how much one can find out from it.

## Room on all sides

Not every list will do. There are three laws, and to see where they come from, we leave the four houses for a moment and go out to the road in front of the shop. It was straight and had no end, and at each number somebody lived: at $1$, at $2$, at one half, at $0.99$. The numbers say who lives between whom, and we need no more from them.

Take as a district all numbers between $0$ and $1$, without $0$ and $1$ themselves. The person at $0.9$ has some room there. Everybody between $0.8$ and $0.95$ belongs to the district too, so he can take a small step to the left or to the right and is still at home. The person at $0.99$ has less room, but he has some, for example from $0.98$ to $0.995$. Oliver looked for the last house, the one with a wall. There is none, because between each number and $1$ there is one more.

Now let the person at $1$ join. He takes one step to the right, as small as he likes, and he is out. He has no room on this side, and with him the district is not open any more.

![Figure 2. Above: each resident between 0 and 1 has room on both sides. Below: the person at 1 has none on the right. In all pictures a dashed edge does not belong to the set, and a solid edge does.](figs/02-en.svg)

So this is what "open" means on the road, and it has nothing to do with doors: **each resident has some room on all sides, and all of this room belongs to the district.** How much room it is plays no part.

What can one do with districts of this kind? The whole road is one, and the empty district is one too, because nobody lives there who could lack room. If one puts districts together, two or a thousand or infinitely many, each resident keeps the room that he had in his own. And if two districts cross, look at a person who lives in both. He has a room from the first and a room from the second. From the two left ends he takes the nearer one, and from the two right ends also. This smaller room lies in both districts, so the part that they share is open again.

Oliver wished to cross more than two. At the number $0$ there stood a lamp post, and it had many lamps. The first one lit the road from $-1$ to $1$, the second from $-\frac12$ to $\frac12$, the third from $-\frac13$ to $\frac13$, and so on, each time without the ends. Each lit piece is a district. Which places are in the light of every lamp? The place $0$ is. The place $0.01$ is not, for it is dark under lamp number $100$, and in the same way each other place is dark under some lamp. Only the post itself is left, and a post alone has no room. From two rooms, or from seven, one can take the smallest. From infinitely many one may look for the smallest and not find it.

![Figure 3. Left: a person in two districts takes the nearer end on each side. Right: the lamps at the post light shorter and shorter pieces, and only the post is lit by all of them.](figs/03-en.svg)

These are the three laws of the land:

1. The whole town $X$ and the empty district $\varnothing$ are on the list.
2. If one puts together districts of the list, as many as one likes, the result is on the list. It is called their **union**.
3. If two districts of the list cross, the part that they share is on the list. It is called their **intersection**.

For three districts one uses the third law twice, and so on for each finite number. Once the laws were found, Topolia needed nothing more from the road, no numbers, no left and no right. A list that obeys the three laws is a topology, wherever it comes from.

::: {.verse}
**The Shopkeeper's Rhyme**

| I sell you string, I sell you glue,
|     A kite, a bell, a broom.
| A ruler is no use to you
|     Where all you need is room.
|
| So pull the town from here to Spain
|     And let it go once more:
| Who shared a fence will still remain
|     Good neighbours as before.
:::

## Oliver founds a town

A list was something that Oliver could write too. On the back of his ticket he founded a town with the same four houses. House A should be a district, because the children would live there, and house B as well, out of kindness. Then he added everybody and nobody, as the first law demands.

The shopkeeper read it with one finger. A is a district and B is a district, so by the second law $\{A,B\}$ must be one, and it was missing. Oliver crossed out the two single houses and wrote $\{A,B\}$ and $\{B,C\}$ instead. The finger stopped again. These two share the house B, so the third law wants $\{B\}$. Together they are $\{A,B,C\}$, and the second law wants that. With these two on the ticket the list was at last a town:

$$\varnothing,\quad\{B\},\quad\{A,B\},\quad\{B,C\},\quad\{A,B,C\},\quad\{A,B,C,D\}.$$

![Figure 4. Oliver's two lists. The dashed lines in orange are districts that the laws demand and that were missing.](figs/04-en.svg)

It is not only Oliver. With two houses there are four sets of houses, and each of them is on the list or not, which makes $2\cdot2\cdot2\cdot2=16$ lists. One can try them all, and with more houses a machine can.

| Houses | All lists | Lists that obey the three laws |
|---:|---:|---:|
| 1 | 4 | 1 |
| 2 | 16 | 4 |
| 3 | 256 | 29 |
| 4 | 65,536 | 355 |

So with four houses there are already $355$ lists. Here each house keeps its name: a list that gives only A a district of its own and the same list with B in place of A count as two. The houses are the same in all of them, and only the lists differ. The shortest and the longest list have names. If the list has only $\varnothing$ and $X$, it is the **indiscrete topology**. No district tells one house from another. If each set of houses is on the list, it is the **discrete topology**, and each house is a district for itself.

![Figure 5. Three towns with the same four houses. On the left the only district with residents is the whole town. On the right each house is a district.](figs/05-en.svg)

## The house with the trumpeter

Of the four towns with two houses, two are these ends. The other two are the same town with the names exchanged, and it is a strange one. Call the houses $0$ and $1$. The districts are $\varnothing$, $\{1\}$ and $\{0,1\}$. In house $1$ there lives a man who plays the trumpet. He has a district for himself. A district *round* a house is a district that has this house in it. The house need not stand in the middle. The only district round house $0$ is the whole town, so whoever lives there has the trumpeter in each of his districts. House $0$ has no district without the trumpeter, but the trumpeter has one without house $0$.

This town is called the **Sierpiński space**. Is there a ruler that gives such a list? A ruler makes districts as on the road: a set is a district if each house in it has some room, that is, if all houses nearer to it than some length belong to the set too. Suppose that somebody measured the distance $r$ from house $0$ to house $1$, and that it is more than nothing. Which houses are nearer to $0$ than half of $r$? Only house $0$ itself. So $\{0\}$ has all the room that it needs and would be a district, and it is not on the list.

The same thought works in each finite town. Take the smallest distance between two houses, and half of it. Then each house has a room with nobody else in it, so each house is a district, and by the second law each set of houses is. A ruler can give a finite town only the discrete topology. Of the $355$ towns with four houses, $354$ have no ruler that fits.

![Figure 6. The town with the trumpeter. On the left its two districts with residents. On the right the room that a ruler would give to house 0.](figs/06-en.svg)

One might think that this happens because such towns are small. So the shopkeeper told them about a street with the houses $1,2,3$ and so on without end. There a district is either empty, or it leaves out only finitely many houses. The laws hold. If one district leaves out the houses $3$ and $5$ and another one leaves out $1$, then their shared part leaves out $1$, $3$ and $5$, which is still finitely many, and their union leaves out nobody. This is the **cofinite topology**.

In it, any two districts with residents have infinitely many houses in common, because together they leave out only finitely many. With a ruler it would be otherwise. Two houses at the distance $r$ would have rooms that share nobody: the houses nearer than half of $r$ to the first, and those nearer than half of $r$ to the second. If somebody lived in both, the way past his house would be shorter than $r$, and no way is shorter than the distance. So no ruler fits this street, although it has houses enough.

![Figure 7. The street without end. The first district leaves out 3 and 5, the second leaves out 1. All the other houses are in both.](figs/07-en.svg)

## Why nobody bought one

Oliver counted what he had lost. In this shop he could not ask how long, how large or how far. The bread from the baker gets cold on the way, and no list of districts says after how many steps.

But what is said with districts alone stays true when somebody pulls. The map of an underground railway is made in this way. Its lengths are wrong, and everybody finds the right station, because it shows which stations belong to one line, and between which others each of them lies. There is more. Whatever one can prove from the three laws holds in each town at once, on the road, in the street without end and beside the trumpeter. And there are more towns than rulers can make.

So the children asked another question: how would they know that they had arrived? "When you smell roses," said the shopkeeper, "and one step more in any direction still smells of roses." That is a district round house A, and nobody has to measure it. They bought the map and six yards of string, which was measured against the shopkeeper's arm.

## The road so far

![Figure 8. From the rubber map to the towns without a ruler.](figs/08-en.svg)

The three laws were printed on the paper bag, in the shopkeeper's own words.

::: {.verse}
**On the Paper Bag**

| All houses, and no house at all,
|     Stand first on every sheet.
| Join districts, many, large or small:
|     The list is still complete.
|
| Where two of them may cross, they share
|     A part that we can write.
| Cross endlessly, and nothing's there
|     But one post in the night.
:::

Behind the last house of the station road it began to smell of roses. There was a wall with a gate in it, and on the gate there was a sign. One hand had painted on it OPEN, and another hand CLOSED, and both words were in fresh paint. Which of the two was right?

## The mathematical secret

> **Topology:** a topology on a set $X$ is a family $\mathcal T$ of subsets of $X$ with three laws. (1) $\varnothing\in\mathcal T$ and $X\in\mathcal T$. (2) The union of any members of $\mathcal T$ is in $\mathcal T$. (3) If $U,V\in\mathcal T$, then $U\cap V\in\mathcal T$.
>
> **Open set:** a member of $\mathcal T$. The pair $(X,\mathcal T)$ is a **topological space**.
>
> **On the line:** $U\subseteq\mathbb R$ is open if each $x\in U$ has numbers $a<x<b$ such that all numbers between $a$ and $b$ are in $U$.
>
> **Examples:** $\{\varnothing,X\}$ is the indiscrete topology, the family of all subsets the discrete one. In the cofinite topology $U$ is open if $U=\varnothing$ or $X$ without $U$ is finite.
>
> **From a ruler:** a topology that comes from a distance is called **metrizable**. On a finite set only the discrete topology is metrizable.

The sign $\in$ says that something belongs to a set, and $\subseteq$ that each member of the first set is in the second one. The union is written $U\cup V$ and the intersection $U\cap V$. A subset is a set made of some, all or none of the points of $X$. The letter $\mathbb R$ stands for all numbers of the line.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A topology is a list | The back of a rubber map | To describe a place without lengths |
| Open | Room on all sides | To know which sets belong on the list |
| Only two may cross | Lamps at one post | To remember why law 3 stops at finitely many |
| Discrete, indiscrete | Everyone a district, or all in one | The largest and the smallest list |
| Sierpiński space | The house that always hears the trumpet | A place that no ruler can make |
| Cofinite topology | A street where all districts cross | An infinite place that no ruler can make |

## Think about it

1. A town has the houses A, B and C, and the districts $\{A,B\}$ and $\{A,C\}$ are on the list. What else must be on it? Are you finished then?
2. On the road, take all numbers with the exception of the whole numbers. Is this set open? Are the whole numbers open?
3. On the street without end, take for each even number the district that leaves out only this house. What do all these districts share, and is it a district?

::: {.answers}
**Answers.** 1. $\{A\}$ by the third law, $\{A,B,C\}$ by the second and the first, and $\varnothing$ by the first. Then all three laws hold with five districts. 2. The first set is open. Each number that is not whole lies between two whole numbers next to each other, and everybody between them belongs to the set. The whole numbers are not open: next to $3$, on both sides, there are numbers that are not whole. 3. They share the odd houses. This set leaves out infinitely many houses, so it is not a district. It is the lamp post again: the third law is good for finitely many.
:::

## History notes

**The word and the millionth of a metre.** Johann Benedict Listing had written his thesis under Gauss, and in 1834 he went to Sicily with a friend who studied volcanoes. On the way he thought about shapes, and in a long letter to his old schoolteacher, in 1836, the word "topology" appears for the first time. In 1847 he used it in the title of a book. It should be, he wrote there, about laws of position "without regard to matters of measure or quantity". The same Listing also gave a name to the millionth of a metre. He called it one micron.

*Source: J. J. O'Connor and E. F. Robertson, "Johann Benedict Listing", MacTutor.*
