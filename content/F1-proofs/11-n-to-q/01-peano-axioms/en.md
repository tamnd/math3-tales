---
title: Nothing, and the Next
form: 2
quote: "I delivered nothing, on time and in good condition, and I want a signature for it."
by: "The driver of the cart, at the gate of the plain"
---

On Monday morning a cart stopped at a gate in the Kingdom of Why, and the driver unloaded one wooden box. It was empty, and it was the whole delivery. Behind the gate lay a plain without a house or a path or a tree. In the middle of the plain stood a board: HERE A CITY OF NUMBERS WILL STAND. The clerk of the works, a thin woman with a pencil behind each ear, wrote down "one box, contents none", and signed.

Alice and Oliver had come through the gate with a question from Chapter 10. There they had counted hotel rooms and drum patterns without an end, and at the last door somebody had asked what a number is, and who made the first one. The clerk of the works had the same question in her order: *Build the numbers. Use nothing until you can say what it is made of.*

Oliver wanted to help, so he offered her a 3. She asked him what it was made of. He opened his mouth, and shut it again. What can one build from an empty box?

## One box for each house

Alice looked into the box. An empty box has one great advantage: nobody needs to ask what is in it. She wrote $0$ on the lid.

The clerk of the works allowed a new box as soon as somebody could say exactly what belonged in it. Alice could say it now. In the next box she put a copy of box $0$, and she wrote $1$ on the lid. In the one after that she put copies of box $0$ and box $1$. Her recipe was the same each time: **the next box holds all that the last box holds, and also the last box itself.**

![Figure 1. Four boxes, made from nothing but boxes. Each next box holds copies of all the boxes before it.](figs/01-en.svg)

| Box | What is in it | How many things, counted as at school |
|---|---|---:|
| $0$ | nothing | 0 |
| $1$ | box $0$ | 1 |
| $2$ | box $0$, box $1$ | 2 |
| $3$ | box $0$, box $1$, box $2$ | 3 |
| $4$ | box $0$, box $1$, box $2$, box $3$ | 4 |

So here was a $3$, and Alice could say what it was made of. They set the boxes on the plain in a row, put a roof on each one, and called them houses. From each house they drew an arrow to the next one. The house at the tip of the arrow is the **successor** of the house where the arrow starts, which is a learned word for "the next one".

## Three streets that went wrong

Oliver took a sheet of paper and wrote the plan for the whole street: *There is a house 0. Each house has exactly one next house.* He thought that this was all, and he was ready to sign. The clerk of the works asked him to draw a street that obeys his plan. He drew three of them, to be generous. Then the cat Euclid went out and walked them, always along the arrows.

![Figure 2. Three streets that obey Oliver's plan. In the third one, the row behind has no first house, and it goes on in both directions.](figs/02-en.svg)

In the ring, Euclid was back at house $0$ after three steps. In the loop, he never saw house $0$ again, but he passed house $1$ a second time, and then a third time. In the third street, he walked along the front row and never came to the row behind, although a smell of mice came from it.

Each street breaks one thing that we silently expect of the numbers. So the clerk of the works wrote down three rules, one against each street.

| Rule | In words | The street that it forbids |
|---|---|---|
| 1 | Two different houses never have the same next house | the loop: houses $0$ and $3$ both lead to $1$ |
| 2 | House $0$ is not the next house of any house | the ring: house $2$ leads to $0$ |
| 3 | A collection that holds house $0$, and with each house also the next one, holds every house | the row behind: the front row is such a collection, and it is not everything |

Rule 3 sounds strange at first, but we know it from Chapter 7, where lamps stood on a staircase. If the first lamp burns, and each burning lamp lights the next one, then all lamps burn. The rule says that there are no other houses than those that this fire reaches. It is the rule of **induction**.

None of the three can be left out. The loop keeps rules 2 and 3, the ring keeps rules 1 and 3, and the street with the row behind keeps rules 1 and 2. While the others drew, Alice wrote on the back of the delivery note:

::: {.verse}
**The Cat Inspects the Streets**

| The cat set out along the ring.
|     Three steps, and he was back.
| He did not care for such a thing,
|     This walking on a track.
|
| The second street began all right,
|     Then one, two, three came round,
| And one, two, three, till late at night,
|     And no new door was found.
|
| The third one had a row behind
|     With mice on every floor.
| He walked and walked, and did not find
|     A way to one back door.
|
| The good street starts, and does not end,
|     And no door comes up twice.
| No secret row is round the bend,
|     And not a trace of mice.
:::

## Will four houses do?

The order did not say how many houses the city needs. Oliver proposed four. Four houses, one arrow from each of them, and all three rules: can you draw the arrows? *Try to keep all three rules at the same time, and guess first whether it can be done.*

::: {.play #four-doors}
![Figure 3. Four houses. From each of them one arrow must start, and it may end at any of the four.](figs/03-en.svg)

On paper: write one number after each house, the house where its arrow ends. Then test the rules. The arrows from 0, 1, 2 and 3 to 1, 2, 3 and 0 break rule 2. The arrows to 1, 2, 3 and 1 break rule 1. Try two more plans of your own before you read on.
:::

It cannot be done, and the reason is short. Four houses have four arrows. By rule 1, the four arrows end at four different houses. By rule 2, none of them ends at house $0$. So four arrows need four different places, and there are only three places left: $1$, $2$ and $3$.

![Figure 4. Four arrows, and three places where they may end. With more arrows than places, two arrows must share a place, like the thirteen umbrellas in twelve stands of Chapter 10.](figs/04-en.svg)

Nothing in this reason needs the number four. With ten houses there are ten arrows and nine places. Whatever number Oliver proposes, the places are one short. So a street that keeps rules 1 and 2 never has a finite number of houses. We call it endless.

One thing she could not get from the rules. They say how such a street behaves. They do not say that there is one, with all its houses at once. She wrote on the order: "One endless street, received on trust." In this book we do the same. Set theory also has it among its first assumptions.

## The plates may be changed

A painter had put the wrong plates on the houses: $0$, $2$, $4$, $6$ and so on. Must the street be pulled down? The first house has the plate $0$, and "next" now means two more on the plate. All three rules still hold. Even a street that starts with the plate $1$ keeps them, if we read "house $0$" in the rules as "the first house".

![Figure 5. One street with three sets of plates. Each house has a next one, and the rules see no difference.](figs/05-en.svg)

So the rules do not care about plates or about what is in the boxes. They describe the pattern: a first one, and always a next one. Whatever we prove from the three rules alone is true for each street that keeps them. Such a street is called a **Peano system**, and the rules are the **Peano axioms**. An axiom is a sentence with which we agree to start.

## Bread for an endless street

The builders needed bread. House $0$ was to get one loaf, and each next house twice as many as the house before. (The loaves too are counted as at school. On the plain nobody has built "twice" yet.) An endless street would need an endless list, but two lines are enough: *House 0 gets 1. The next house gets double.*

| House | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Loaves | 1 | $2\cdot1=2$ | $2\cdot2=4$ | $2\cdot4=8$ | $2\cdot8=16$ |

A rule of this kind is a **recursion**: it says what happens at the start, and how each value comes from the one before. On our street the two lines give each house one number of loaves and never two. On Oliver's streets they do not.

![Figure 6. The same two lines on the good street and on the ring. The ring asks house 0 to take 1 loaf and also 8.](figs/06-en.svg)

On the ring, house $2$ gets 4 loaves, so its next house gets 8. But this is house $0$, and it already has 1. On the loop, house $1$ gets 2 loaves from house $0$ and 16 from house $3$, which has 8. And in the row behind, no house ever hears how much it gets. So each of the three rules is needed again. The full proof that one answer exists for each house, and only one, needs all three rules and a page of patience. It is in Section 11.1 of the handbook, and here we take it on trust.

## The road so far

![Figure 7. What lies on what. The street lies on the box, on the word "next" and on trust. The three rules say how it behaves, and the recursion needs all three of them.](figs/07-en.svg)

In the evening the clerk of the works counted her materials: one empty box, and the word "next". Oliver walked along the new street from house $3$, and he stopped two doors further on, at house $5$. He said that he had just done $3+2$.

She turned the delivery note over and read both sides, and she did not find a "plus" on it.

::: {.verse}
**The Delivery Note**

| One box, with nothing in it: here.
| One word, for "next", in ink, and clear.
| One street, on trust, without an end.
| No plus was sent, and none to lend.
| If anybody wants to add,
| Let them build plus from what we had.
:::

What is plus made of?

## The mathematical secret

> A **Peano system** is a set $P$ with an element $0$ and a function $s\colon P\to P$, the successor, such that
>
> 1. if $s(m)=s(n)$, then $m=n$,
> 2. $s(n)\ne0$ for each $n$ in $P$,
> 3. if a set $S\subset P$ contains $0$, and contains $s(n)$ whenever it contains $n$, then $S$ is all of $P$.
>
> We take one such system and call it $\mathbb N$. We write $1=s(0)$, $2=s(1)$, $3=s(2)$ and so on.
>
> **Recursion theorem.** Let $X$ be a set, $a$ an element of $X$, and $g\colon X\to X$ a function. Then exactly one function $f\colon\mathbb N\to X$ has $f(0)=a$ and $f(s(n))=g(f(n))$ for each $n$.

How to read the signs: $\mathbb N$ is the set of the natural numbers, and in this book $0$ is one of them. The letter $s$ stands for "successor", and $s(n)$ is read as "the next one after $n$". The line $s\colon P\to P$ says that $s$ takes a member of $P$ and gives a member of $P$ back. The sign $S\subset P$ says that each member of $S$ is in $P$, and $S$ may be all of $P$. In the bread rule, $a$ is $1$, $g$ is "take the double", and $f(n)$ is the number of loaves of house $n$, so $f(3)=8$.

The boxes of the tale are one way to have such a system: $0$ is the empty set, and $s(n)$ is the set $n$ with the set $n$ itself as one more element. Rule 3 has a first use at once: each number is $0$ or a successor. Collect house $0$ and all houses at which an arrow ends. This collection holds house $0$, and with each house also the next one, because an arrow ends there. So by rule 3 it holds every house.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Zero | The empty box | Start with something that needs no material |
| Successor | The arrow to the next house | Make all the other numbers |
| Three rules | The loop, the ring, the row behind | Forbid each wrong street |
| Never a finite number of houses | Four arrows, three places | Know that the street is endless |
| Peano system | One street, other plates | Prove a thing once for all such streets |
| Recursion | Two lines for the bread | Tell an endless street what to do |

## Think about it

1. A street has only one house, and its arrow leads back to it. Which of the three rules does it break?
2. Take the houses with the plates $1,2,3$ and so on, and call house $1$ the start. Now somebody builds a house $0$ in front of it, with an arrow to $1$, but the start is still $1$. Which rules break now?
3. House $0$ gets 5 loaves, and each next house gets 3 more than the house before. How many loaves does house $4$ get?

::: {.answers}
**Answers.** 1. Only rule 2, because the start is the next house of itself. Rule 1 holds, since there are no two different houses. Rule 3 holds, since a collection with house $0$ is already everything. 2. Rule 2 breaks, because the start $1$ is now the next house of $0$. Rule 3 breaks too: the houses from $1$ on are a collection that holds the start and always the next house, and house $0$ is not in it. 3. The houses get $5$, $8$, $11$, $14$ and $17$ loaves, so house $4$ gets $17$.
:::

## History notes

**A booklet in Latin.** In 1889 Giuseppe Peano, who was born at Cuneo in Italy, published his rules for the natural numbers in a small book with the title *Arithmetices principia, nova methodo exposita*. That means "The principles of arithmetic, set out by a new method". He wrote it in Latin. The biography that we used says that nobody has found a good reason for this, and it quotes a scholar who calls it perhaps the only romantic act in his scientific career. Later Peano went further and proposed a language of his own, which was Latin without its grammar. The last edition of his great collection of formulas was printed in it, and few people used the book. The rules for the numbers are still in use, under his name.

*Source: J. J. O'Connor and E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics, University of St Andrews.*
