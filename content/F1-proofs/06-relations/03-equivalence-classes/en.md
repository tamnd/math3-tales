---
title: The Twin Who Was Forgotten
form: 2
quote: "They greet me every morning. I should like it better if they meant me."
by: "The other baker"
---

Every evening the smoke of a thirteenth chimney rose above a street of twelve houses. Nobody mentioned it. People see what stands in their lists, and in all the lists of this town there were twelve houses and twelve people.

On Wednesday morning the mayor was in high spirits. The month rule of the clockmaker had passed all three questions on Tuesday, but it could make up to twelve guilds, and in the cupboard of the town hall lay only four banners. Now he had a rule for four guilds. It was as old as the lane, and the children used it for a game:

*Two people belong together if one can walk from the door of the one to the door of the other in steps of four houses.*

## Steps of four houses

Alice and Oliver tried it out with Professor Abel, up and down the lane. One may walk in both directions, and one may also take no step at all.

| From | To | Walk | Difference of the numbers |
| --- | --- | --- | --- |
| 1 | 9 | two steps forward | $8=4\cdot2$ |
| 9 | 5 | one step back | $-4=4\cdot(-1)$ |
| 7 | 7 | no step | $0=4\cdot0$ |
| 1 | 5 | one step forward | $4=4\cdot1$ |
| 2 | 5 | impossible | $3$ is not a multiple of $4$ |

Then they put the three questions of Tuesday, and each got its answer with the feet. Does each one belong with himself? Yes, he takes no step and is already there. Does it hold both ways? Yes, whoever can walk there can walk back. Does it pass on? If a walk leads from $1$ to $9$ and another from $9$ to $5$, one can put them together, and the whole walk leads from $1$ to $5$.

![Figure 1. The three yes answers. No step, the way back, and two walks that are joined to one.](figs/01-en.svg)

Feet show what one should write down. $a$ belongs with $b$ if the difference $b-a$ is $4$ times a whole number. That number may be $0$ or below $0$. For $a$ and $a$ the difference is $4\cdot0$. If $b-a=4k$, then the way back is $a-b=4\cdot(-k)$. And if $b-a=4k$ and $c-b=4m$, then

$$c-a=(b-a)+(c-b)=4k+4m=4(k+m).$$

This holds for all whole numbers, also for houses that have not been built. A relation that is reflexive, symmetric and transitive is called an **equivalence relation**, and one often writes it with a wave, $a\sim b$. This one is so useful that it has a name of its own: $a$ and $b$ are **congruent modulo** $4$. With another number in place of $4$ it works in the same way. A clock does it with $12$: three o'clock and fifteen o'clock stand at the same place.

::: {.verse}
**Steps of Four**

| I stood quite still and met a friend.
|     The friend I met was me.
| I went to yours, and in the end
|     Back home in time for tea.
|
| From mine to yours, from yours to eight:
|     Two walks, and both are right.
| I join them, passing by your gate,
|     And knock at eight tonight.
:::

## The class of a person

Now take one person and collect everybody who belongs with him. This collection is called his **class**, and for the person $a$ one writes $[a]$. The baker in number $1$ gets number $5$ and number $9$, and himself, because he can reach himself with no step:

$$[1]=\{1,5,9\}.$$

The mayor had bought a book for each of the twelve houses. On the cover of the first it said *The Guild of Number 1*, on the second *The Guild of Number 2*, and so on, and in each book he had written the class of that house. It took the whole of Tuesday evening. By Wednesday noon there was a line of angry people in the hall. The goose woman from number $11$ was in the guild of number $3$, in the guild of number $7$ and in her own, and all three had sent her a bill for the banner.

Oliver would have liked to look into this at once. But Alice stood at the window and counted chimneys.

## The house before the first

"There are thirteen," she said.

At the lower end of the lane, before number $1$, there was one more house. It had no number, because the town had begun to count at the next. In it lived the baker's twin brother. He baked at night, and in the morning he carried the bread round and was greeted by everybody, always with his brother's name. He had grown used to it. He had not been invited to the feast, and he had never been in a list.

![Figure 2. The lane in the evening, with the steps of four houses. Thirteen chimneys smoke, but only twelve houses have a number. The house on the left is number 0.](figs/02-en.svg)

One house before number $1$ is number $0$. Can the rule do something with him, although nobody thought of him when it was made? It can. From $0$ it is one step to $4$, two steps to $8$ and three steps to $12$. So he belongs with the watchman, the miller and the mayor:

$$[0]=\{0,4,8,12\}.$$

The mayor wrote a thirteenth book for him. And because whoever can walk there can walk back, the $0$ had to go into the books of $4$, of $8$ and of $12$ as well.

It was not luck that the rule had a place for him. It says yes to the first question, so *each* element is in its own class. No class is empty, and nobody is left over, as soon as the town admits that he lives there.

## Two books want the same man

The ink was hardly dry when two people wanted to have him. The watchman came with his book, *The Guild of Number 4*, and said that the twin was in it. The mayor took his own, *The Guild of Number 12*, and said that he was in this one. Each held him by a sleeve. A person cannot be in two guilds, said the watchman, and the mayor agreed, and they were not far from blows.

![Figure 3. Two books that both want the twin. When they are open side by side, they have the same four names.](figs/03-en.svg)

Alice took both books and opened them side by side. In the one stood $0$, $4$, $8$ and $12$. In the other stood $0$, $4$, $8$ and $12$. It was one guild, and it had two names.

Was this an accident? Suppose that some person $x$ is in the book of $a$ and also in the book of $b$. Then $x$ can walk to $a$ and to $b$. The rule holds both ways, so $a$ can also walk to $x$. And the rule passes on, so $a$ can walk to $b$, by way of $x$. Now take anybody else, $y$, from the book of $a$. He can walk to $a$, and from there to $b$. So he is in the book of $b$ as well. In the same way everybody from the book of $b$ is in the book of $a$. The two books are the same.

![Figure 4. The classes of a and b, drawn as if they were different, with one common person x. But then there is a walk from a to b, and everybody in the one class can reach the other. So the two clouds are really one.](figs/04-en.svg)

So two classes either have the same people in them, or they have nobody in common. A little overlap does not exist. This also tells us when two names stand for the same class. If $a$ belongs with $b$, then $a$ is in the book of $b$ and in his own. The books have a common person, so they are the same. And if the books of $a$ and $b$ are the same, then $a$, who is in his own, is in that of $b$, so he belongs with $b$. In short, $[a]=[b]$ exactly when $a\sim b$.

This is not so with every relation. Take instead the rule "at most one house apart", which does not pass on. Around number $1$ it collects $0$, $1$ and $2$, and around number $2$ it collects $1$, $2$ and $3$. The two groups overlap, and they are not the same.

![Figure 5. On the left, the rule of the four steps: books that overlap are the same book. On the right, "at most one house apart": two groups that overlap and are different.](figs/05-en.svg)

The mayor laid equal books on one another.

| On the cover | In the book |
| --- | --- |
| guild of 0, of 4, of 8, of 12 | 0, 4, 8, 12 |
| guild of 1, of 5, of 9 | 1, 5, 9 |
| guild of 2, of 6, of 10 | 2, 6, 10 |
| guild of 3, of 7, of 11 | 3, 7, 11 |

Thirteen names, and four guilds. A person whose name one uses for the guild is called a **representative**, and each member will do. The goose woman got two of her three payments back. It is the same with fractions: $\frac12$, $\frac24$ and $\frac36$ are three names for one number. Whoever buys $\frac24$ of a pound of sugar gets as much as with $\frac12$, and pays the same.

## The road so far

![Figure 6. What lies on what. The first property makes sure that nobody is left out. The other two make sure that no two guilds overlap. Together: each person is in exactly one guild.](figs/06-en.svg)

::: {.verse}
**Two Books**

| Two masters pulled him by the sleeve,
|     And each one had a book.
| "He's ours!" they cried. You'd not believe
|     How late they came to look.
|
| For when they laid them side by side,
|     Each name was in both lists.
| One guild, and many names. They'd tried
|     To settle it with fists.
:::

In the evening the painter climbed up to the sign of the station, painted out the $12$ and wrote *13 inhabitants*. The twin stood below and read it several times. He asked if he might have the old rule in writing, and the mayor copied it for him on a sheet of thin paper, the only copy in the town, since the children knew it by heart.

Four guilds, each person in one of them, and a rule on a sheet of paper. And if the sheet were lost, and one had only the four groups? Could one find a rule again?

## The mathematical secret

> **Equivalence relation.** A relation $\sim$ on a set $A$ that is reflexive, symmetric and transitive.
>
> **Class.** For $a\in A$ the class of $a$ is $[a]=\{x\in A : x\sim a\}$. Each element of a class is a representative of it.
>
> **Nobody is left out.** $a\in[a]$ for each $a\in A$, so no class is empty. This uses "reflexive".
>
> **Same or separate.** $[a]=[b]$ exactly when $a\sim b$. If $[a]$ and $[b]$ have a common element, then $[a]=[b]$. This uses "symmetric" and "transitive".
>
> **Congruence.** Let $n$ be a whole number with $n\geq1$. For whole numbers, $a\equiv b\pmod n$ means that $n$ divides $b-a$. This is an equivalence relation.

Read $a\sim b$ as "$a$ is equivalent to $b$", $[a]$ as "the class of $a$", and $a\equiv b\pmod n$ as "$a$ is congruent to $b$ modulo $n$".

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Equivalence relation | No step, the way back, two walks joined | To say "the same in this way" |
| Class $[a]$ | The book with one name on the cover and all the names inside | To make one thing out of many |
| No class is empty | The twin finds his guild | Nobody is forgotten |
| Same or separate | The watchman and the mayor with equal books | No person in two guilds |
| Representative | Any name on the cover | To speak about a class |
| Congruence modulo $n$ | Steps of $n$ houses | To calculate with remainders, as on a clock |

## Think about it

1. The lane gets four new houses, $13$ to $16$. In which guilds are they? Does a fifth guild come into being?
2. Take a school class and the rule "born in the same month". What is your class? Can there be fewer than twelve classes? Can one of them be empty?
3. Write fractions as pairs, for example $(1,2)$ for $\frac12$. Two pairs $(a,b)$ and $(c,d)$, with $b$ and $d$ not $0$, are equivalent if $a\cdot d=b\cdot c$. Which of the pairs $(1,2)$, $(2,4)$, $(2,3)$, $(3,6)$, $(4,6)$ are in one class?

::: {.answers}
**Answers.** 1. $13$ goes with $1$, $14$ with $2$, $15$ with $3$ and $16$ with $4$, because one step of four leads back. There are still four guilds. Any four houses in a row are in four different guilds. 2. Everybody who was born in your month, and you are one of them. There can be fewer, if there is a month in which nobody of the school class was born. That month then has no class at all. A class is always the class of somebody, so it is never empty. 3. $(1,2)$, $(2,4)$ and $(3,6)$ are in one class, because $1\cdot4=2\cdot2$ and $1\cdot6=2\cdot3$. The pairs $(2,3)$ and $(4,6)$ are in another, because $2\cdot6=3\cdot4$.
:::

## History notes

**The word "congruent".** Carl Friedrich Gauss put the idea at the beginning of his book on whole numbers, which came out in 1801. A journal in London described it in 1808 in these words: "If a number *a* divides the difference of *b* and *c*, then *b* and *c* are said to be congruous according to *a*, which is called the modulus." The steps of four houses are the case in which *a* is 4.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*

**One knot with two names.** Two knots count as the same if one can be moved into the other without cutting the string. In the nineteenth century Charles Little made a table of knots, and in it stood two pictures with ten crossings as two different knots. They stayed two for about 75 years. In 1973 Kenneth Perko, who is now a lawyer, saw that they are the same. He says that he did it with diagrams on a yellow pad. They are now called the Perko pair: two names, and one class.

*Source: R. Elwes, "The revenge of the Perko pair", 2013, with comments by K. Perko.*
