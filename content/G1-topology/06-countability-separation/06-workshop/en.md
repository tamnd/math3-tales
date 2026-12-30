---
title: Three Matchboxes and a Pencil
form: 2
quote: "Wanted: one more open district. It must get on with the ones we have."
by: "Card on a town of three matchboxes"
---

On Monday the towns went home, each on its own cart, and only number 2 was left on its pedestal. It was so small that the carter had overlooked it.

Edmund swept the sorting hall. Alice took three empty matchboxes out of the paper basket, drew a door on each, and wrote $a$, $b$ and $c$ over the doors. Oliver was at once in favour of founding a town. Professor Abel sat down on the free cart and asked what it was going to be good for, and they told him that they would know that afterwards.

You can do everything on this page yourself. It takes three matchboxes, nine dried beans, a card, scissors, squared paper, a pencil and a coloured one.

## The laboratory

### First experiment: a town of three houses

A town is its houses and a list of its open districts. Nobody and everybody are always on the list. There are six other groups of houses: $\{a\}$, $\{b\}$, $\{c\}$, $\{a,b\}$, $\{a,c\}$ and $\{b,c\}$. For each of them you may say yes or no. But the list must hold together: if two districts are on it, then what they have together is on it, and so is what they have in common.

The goal: **climb as high as you can on the ladder with as few open districts as you can.** Before you begin, guess three things. How many extra districts does $T_0$ need? How many does $T_1$ need? And can you build a town that stops exactly on $T_1$? Write your guesses down.

::: {.play #three-houses}
![Figure 1. A town with three houses. Each row is an open district, and a filled circle is a house in it. This town is T0, and it has one district more than it needs for that.](figs/01-en.svg)

On paper: draw three circles for each district and fill those that belong to it. Take two districts and check what they have together and in common. Then go up the ladder and ask of each two houses whether a district holds one and not the other.
:::

Stop here until you have tried a few towns. What follows gives the answers away.

There are $2^6=64$ ways to answer yes or no six times. Only $29$ of them hold together. If you do not care which matchbox is called $a$, there are nine kinds of town.

| Open besides nobody and everybody | How many namings | Highest step | Can each house be parted from each closed set without it? |
|---|---:|---|---|
| none | 1 | none | yes, there is nothing to part |
| $\{a\}$ | 3 | none | no |
| $\{a,b\}$ | 3 | none | no |
| $\{a\}$, $\{b,c\}$ | 3 | none | **yes** |
| $\{a\}$, $\{a,b\}$ | 6 | $T_0$ | no |
| $\{a\}$, $\{b\}$, $\{a,b\}$ | 3 | $T_0$ | no |
| $\{a\}$, $\{a,b\}$, $\{a,c\}$ | 3 | $T_0$ | no |
| $\{a\}$, $\{b\}$, $\{a,b\}$, $\{a,c\}$ | 6 | $T_0$ | no |
| all six | 1 | normal | yes |

So $T_0$ needs two extra districts, one inside the other. And $T_1$ needs all six, for in a $T_1$ town each house alone is closed. Then each two houses together are closed as well, and so each group is open. The matchboxes jump from $T_0$ to normal and touch no step between. A town that stops on $T_1$ cannot be made of matchboxes, not even of a thousand of them. That is why the suburb had to have infinitely many houses.

Look at the fourth row again. It passes the test for a point and a closed set, and it is not even $T_0$, because nobody can tell $b$ from $c$. If regular did not contain $T_1$, this town would have to be called regular.

### Second experiment: a card on nine beans

This one is for the kitchen table. Take squared paper and lay nine beans on crossings of the lines, bean number $k$ exactly $k$ squares to the right and $k$ squares down. That is the falling line of the two clocks. Cut a card of $3$ by $3$ squares. Colour its left edge and its lower edge. The coloured edges belong to the card, and the two others do not: a stamp begins at its corner and ends just before the other sides.

Put the corner of the card with the two coloured edges on bean 5, with the rest of the card up and to the right. How many beans does it cover? Then lay the beans on a rising line, $k$ to the right and $k$ up, and put the card on bean 5 in the same way.

| Line of the beans | Where bean 5 lies on the card | Beans on the card |
|---|---|---|
| falling | lower left corner | 5 |
| rising | lower left corner | 5, 6, 7 |
| falling | lower right corner, after a quarter turn of the card, so that the coloured edges meet there | 3, 4, 5 |

![Figure 2. The card on the falling line, on the rising line, and with another corner on the bean. The solid edges belong to the card, the dashed ones do not. Filled beans are on the card.](figs/02-en.svg)

On the falling line, each bean has a place for the card where it is the only bean. Try it with bean 1 and bean 9 too. Now let somebody paint some of the beans black, in any way he likes. Each black bean can have a card that touches no white one.

So where is the quarrel for which there is no fence? Not here. With nine beans, cut small cards of half a square, one for each bean. No two of them meet, and every painting has its fence. The trouble of tale 6.4 needs as many beans as there are real numbers, and no kitchen has them. Your table can show you why each bean is alone. That some painting has no fence comes from counting the notes, as Edmund had to do.

### Third experiment: Oliver's fence, once more

The road is $y=0$ and the canal is $y=\frac1x$, from mile $1$ on. At mile $x$ the gap between them is $\frac1x$ miles. We measure the gap and the strips straight up, from the road to the canal. Oliver still wants two strips of one width.

The goal: **choose a width so that the two strips do not meet at any mile up to 1000.** On the screen, the play tells you where they meet. On paper, the table below does.

::: {.play #two-fences}
![Figure 3. The gap at mile 20, seen through a glass that always makes the gap equally tall. Two strips of width 0.04 need more room than there is.](figs/03-en.svg)

On paper: two strips of width $w$ need $2w$ miles, and the gap at mile $x$ is $\frac1x$. They meet as soon as $\frac1x<2w$, that is, after mile $\frac1{2w}$.
:::

| Width of each strip | 0.2 | 0.04 | 0.01 | 0.0005 |
|---|---:|---:|---:|---:|
| The strips meet after mile | 2.5 | 12.5 | 50 | 1000 |

With $0.0005$ you have reached the goal, and at mile $1001$ the strips meet all the same. (The slider on the screen ends there. The road goes on.) Now let each side take a third of the gap, wherever it stands. On the screen, there is a button for this. Then a third is always left in the middle, at mile $20$ and at mile $20$ million. The width of this fence is no number any more. It is a rule that gives each mile its own number.

## Puzzles

The last three are harder, and each of them has a hint.

1. In Fog Street with one plate, Alfred has a district of his own and Wilfred has not. The postman stands at Alfred's door and does not move. To whom does his walk $A,A,A,\ldots$ converge?
2. A letter goes to the house $\sqrt3=1.73205\ldots$ on Long Street, with the district $V=(1.73,\ 1.74)$. Find a page with fractions as ends that holds the house and stays inside $V$. Which is the first district $\left(\sqrt3-\frac1n,\ \sqrt3+\frac1n\right)$ on the house's own list that will do?
3. A letter without a sender says: *Each of us has a list, a list of lamps is enough for us, and we are not compact.* Which of the twelve towns may have written it? Which two questions from the card will settle it?
4. The trombonist cannot be parted from the whole guild of the sleepers at $1,\frac12,\frac13,\ldots$ Can he be parted from the first hundred of them?
5. A town with five houses is $T_1$. How many open districts has it?
6. The town of the two clocks is not normal. Is the falling line $L$, taken as a town of its own, normal? Does that contradict what the chapter says about parts? (Hint: which groups of pairs are open on $L$?)
7. The last man of the long queue would like a visit. Show that he is in the closure of all the others, and that no walk past the others converges to him. (Hint: a walk visits only a list of people. Who stands behind them all?)
8. Take a town $X$, and in the product $X\times X$ the set $D$ of all pairs $(x,x)$. Show that $X$ is Hausdorff exactly when $D$ is closed. (Hint: what does it mean for a stamp $U\times V$ that it holds no pair of $D$?)

::: {.answers}

1. To both. Each open district around Alfred holds Alfred, and the only open district around Wilfred is the whole street, which holds Alfred as well. The postman stands still and arrives at two men. In a Hausdorff town this cannot happen.
2. For example $(1.731,\ 1.733)$. For the own list, $\frac1n$ must be at most $\sqrt3-1.73=0.00205\ldots$, and the first such number is $n=488$. On the right side there is more room, $0.00794\ldots$, so the left side decides.
3. Numbers 5, 7 and 8: the street of the trombone, the slots and Long Street. Ask whether there is one book for the whole town. If not, it is 7. If there is one, ask for the highest step: Hausdorff is 5, and normal is 8.
4. Yes. The nearest of them lives at $\frac1{100}$. Give the trombonist all houses between $-\frac1{200}$ and $\frac1{200}$, and give each of the hundred an interval around his house that stays to the right of $\frac1{200}$. The union of these is open and does not meet the first district. It is the endless guild that leaves him no room.
5. $2^5=32$, which is all groups of houses. In a $T_1$ town each single house is closed. The union of finitely many closed sets is closed, so with five houses each group is closed. The others of each group are then open, and these are again all groups.
6. Yes. On $L$ each pair alone is open, so each group is open, and two groups without a common point are their own fence. There is no contradiction. A closed part of a normal town is normal, but a normal part does not make the whole town normal.
7. Each open district around him holds a stretch in front of him, beginning behind some person. That person has somebody directly behind him who is not the last man, so there is somebody else in the stretch. Now take a walk past the others. It visits a list of people, and in this queue some person $p$, not the last, stands behind all of them. The district of everybody behind $p$ holds the last man, and the walk never enters it.
8. Suppose that $X$ is Hausdorff and $x\neq y$. Take $U$ around $x$ and $V$ around $y$ that do not meet. The stamp $U\times V$ holds $(x,y)$ and no pair of the form $(z,z)$. So each pair outside $D$ has a stamp that stays outside $D$, and $D$ is closed. Now suppose that $D$ is closed and $x\neq y$. Then $(x,y)$ has a stamp $U\times V$ without pairs of $D$. If some $z$ were in both $U$ and $V$, then $(z,z)$ would be in the stamp. So $U$ and $V$ do not meet.
:::

## The notebook of the chapter

Alice had brought two sheets for her notes, one for "how many districts" and one for "how far apart". In the end she pasted them together.

| Tale | The question | What one writes down | What stops it | Take care |
|---|---|---|---|---|
| The eleven carts | How few pages will do? | First and second countable, separable, Lindelöf | The slots, Upper Topolia | One list for each house is not yet one book |
| Fog Street | Whom can one tell apart? | $T_0$, $T_1$, Hausdorff, regular, normal | A town on each step | Regular and normal contain $T_1$ |
| The brick | When is there a fence? | A ruler, two folds, two foremen, a well-ordered queue | Groups that are not closed | Distance $0$ does not mean a common point |
| The early letter | What passes to pairs and to parts? | Stamps $U\times V$, Jones's lemma | The two clocks, the last man | Normal passes to closed parts, not to products |
| The exhibition | What does an example prove? | One step and five answers | The dictionary town | One example refutes, no number of them proves |

::: {.verse}
**The Closing of the Post Office**

| The book is thin, the carts are gone,
|     The brick lies on the shelf.
| The queue goes on, and on, and on.
|     The last man counts himself.
|
| The smiths may hammer, if they must,
|     The others watch the skies.
| There is a fence that both can trust:
|     Each mile has its own size.
|
| And if your claim looks trim and neat,
|     First send it out by post
| To Alfred in his foggy street.
|     The small towns bite the most.
:::

## The next door

There is one more floor over the post office. Until now nobody had asked who lived up there, although it sometimes dripped through the ceiling, and never twice in the same colour. On Monday evening it dripped grey.

They went up the stairs. The room at the top was a studio, and in it stood a man called Victor with a brush in his hand. In front of him, almost from wall to wall, stood a map of Topolia. The blacksmiths' part was painted black, and the astronomers' part was painted white. Both parts were closed, and they had no common point. Everything in between was bare paper.

He had an order from the council, he said. Black was to pass into white through all the greys. No house was to be so placed that a small step from its door meant a leap in the colour. He had asked for a ruler, so that he could mix the grey by the distance. They had looked at him in the way one looks at people who ask for a ruler in Topolia.

![Figure 4. Victor's map. The one closed set is black, the other is white, and the paper between them is still bare.](figs/04-en.svg)

Edmund told him about the fence. A fence, Victor said politely, was a beginning: it parted the darker half from the lighter one. But then he would need another fence between the black and the first one, and another between that one and the white. He looked at the paper, on which there was room for very many fences. Can one paint from black to white without a jump, if nobody can measure how far it is?
