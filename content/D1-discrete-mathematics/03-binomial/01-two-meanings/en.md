---
title: The Number on Each Stone
form: 2
quote: "Please carve no names into the stair. Each stone already knows what it has to say."
by: "Sign at the top of the harbour stair"
---

One night in autumn the sea took a number away from the harbour stair. Alice and Oliver saw the bare stone in the morning, when they came down from the Office of Flags with Professor Abel. In front of it stood the keeper of the stair, an old woman with a broom in one hand and a chisel in the other. She did not know what to carve.

The harbour stair of the City of Bridges begins at the upper street with one single stone. The next step has two stones, the next one three, and so it grows wider all the way down to the water. From every stone you can hop to two stones of the next step, one to the left and one to the right. And each stone has a number.

![Figure 1. The first six steps of the harbour stair. The orange stone has lost its number. The pale zeros at the sides are only imagined.](figs/01-en.svg)

Oliver soon had the pattern. Below the top, each number is the sum of the two numbers above it, so $1+3=4$ and $3+3=6$. A stone at the edge has only one stone above it. On the other side one can imagine a zero, and then the rule holds there too: $0+1=1$. Above the bare stone lie $4$ and $6$. "Ten," he said, and the keeper put the chisel to the stone.

"Ten what?" asked Alice.

The keeper put the chisel down again. She had never yet carved a number without knowing what it counts.

## Ten ways down

Mathematicians call this stair **Pascal's triangle**, and its numbers are the **binomial coefficients**. In F1 Chapter 7 the two had met the top of it, as a small triangle of stones on a landing. The cat Euclid went down over it every evening, and each number counted his ways. "It is no different here," said the keeper. "The number says how many ways lead down to the stone. I sweep them all."

A **way** starts on the top stone. It goes down with one hop from each step to the next, and never up. The keeper calls the top step number $0$, because you stand there after $0$ hops. The bare stone is on step $5$, so each way to it has five hops. She counts the places on a step from the left, and she begins with $0$ here too. Then the place tells you how many of your hops went to the right. The bare stone is at place $2$.

So a way to this stone is a list of five hops, and two of them go to the right. The order is free. Here are all of them, with R for right and L for left.

![Figure 2. All ten ways to the bare stone. In the upper row the last hop goes to the left, in the lower row to the right.](figs/02-en.svg)

There are ten. But why does adding give the same number? Look only at the last hop. Whoever arrives comes from one of the two stones above. Four ways lead to the stone with the $4$, and then the last hop goes to the right. Six ways lead to the stone with the $6$, and then it goes to the left. No way is in both groups, and no way is left out. So there are $4+6=10$ ways, and the same reason works for every stone that has two others above it.

Oliver had counted in another way. Each hop has two directions, there are five hops, and $2\cdot2\cdot2\cdot2\cdot2=32$. This sum is right, but it answers another question. These $32$ ways end somewhere on step $5$, and only ten of them end on the bare stone. Together all the stones of the step must give $32$, and they do:

$$1+5+10+10+5+1=32.$$

With each hop the number of ways doubles. That gives the sum of a whole step without adding.

| Step | Its stones | Sum |
|---|---|---|
| $0$ | $1$ | $1$ |
| $1$ | $1,\ 1$ | $2$ |
| $2$ | $1,\ 2,\ 1$ | $4$ |
| $3$ | $1,\ 3,\ 3,\ 1$ | $8$ |
| $4$ | $1,\ 4,\ 6,\ 4,\ 1$ | $16$ |
| $5$ | $1,\ 5,\ 10,\ 10,\ 5,\ 1$ | $32$ |

## Two rowers out of five

The keeper also has a boat for two, and on the quay sat five rowers who wanted to go. They had the letters A, B, C, D and E on their caps. How many crews of two can one make? A crew has no order: A with B is the same crew as B with A. Alice wrote them all down.

$$\text{AB, AC, AD, AE, BC, BD, BE, CD, CE, DE}$$

Ten again. That could be an accident, because two equal numbers are not yet a reason. Alice wanted to see for each crew which way it was.

She let the five rowers answer one after the other: do you go in the boat? Yes means a hop to the right, and no means a hop to the left. For the crew BD the answers are no, yes, no, yes, no. That is the way L R L R L, and it ends on the bare stone, because it has two hops to the right.

![Figure 3. The crew BD becomes a way. Rower A gives the first hop, rower E the last one.](figs/03-en.svg)

You can also read it backwards. Take any way to the bare stone, and it says who sits in the boat: exactly two people. So each crew has its own way, each way has its own crew, and nobody is left over on either side. When two heaps can be matched like this, they are equally large, and one does not even need to count them. Chapter 1 calls such a matching a bijection.

::: {.verse}
**Five on the Quay**

| Five sat waiting on the quay.
| "In the boat?" "Not I," said he.
| "You?" "I'm coming!" "You?" "I'm not."
| "You?" "With pleasure!" "You?" "Too hot."
|
| Left and right and left they said,
| Right and left, and off they sped:
| Two went rowing out to sea,
| And the hops said who they'd be.
:::

## Ask the last one

There is a second reason, and it does not need the stair at all. Ask only rower E.

If E goes, one seat is still free, and one of the other four gets it. That makes $4$ crews: AE, BE, CE, DE. If E does not go, both seats are for the other four, and that makes $6$ crews: AB, AC, AD, BC, BD, CD. Together there are $4+6=10$.

![Figure 4. The ten crews in two heaps. Rower E is in all crews on the left and in none on the right.](figs/04-en.svg)

So the crews follow the same rule as the stones. Mathematicians call it **Pascal's rule**. The edges agree too: a boat without seats can be filled in one way, with nobody, and a boat with a seat for everyone in one way too. These are the ones at the edges.

Now go down step by step. On step $0$ the stones and the crews agree. Step $1$ is made from step $0$ by the same rule on both sides, so they agree there. Then they agree on step $2$, and so on, as far as the stair goes. The stone on step $n$ at place $k$ has the number of crews of $k$ out of $n$ rowers.

This number is written $\binom nk$, and one says "$n$ choose $k$". For the bare stone

$$\binom52=\binom41+\binom42=4+6=10.$$

If the boat has more seats than there are rowers, no crew can fill it. So $\binom56=0$, and this is the first zero to the right of step $5$ in Figure 1. The zeros on the left say that there is no crew with fewer than nobody.

## A stone under water

In the afternoon the keeper pointed to the harbour with her broom. The stair goes on below the water. What does the stone on step $10$ at place $4$ say?

With the rule one has to add up all the steps above it. With crews there is a shorter way, and it was found in Chapter 2. Put four rowers out of ten on four seats that have numbers. There are ten people for the first seat, nine for the second, then eight, then seven, and $10\cdot9\cdot8\cdot7=5040$. But a crew has no numbered seats. Four people can sit down in $4\cdot3\cdot2\cdot1=24$ orders, so each crew was counted $24$ times.

$$\binom{10}4=\frac{10\cdot9\cdot8\cdot7}{4\cdot3\cdot2\cdot1}=\frac{5040}{24}=210$$

| The question | How one finds the number | The answer |
|---|---|---|
| How many ways lead to this stone? | Add the two stones above, step by step | $210$ |
| How many crews of four are there out of ten? | Choose in order, then divide by $24$ | $210$ |

![Figure 5. The step 10 under water. Its number comes from the crews, so nobody has to dive.](figs/05-en.svg)

Both rows give the same number, because both count the same crews.

The stones also turn up when one multiplies brackets. Take only two brackets first:

$$(1+x)(1+x)=1\cdot1+1\cdot x+x\cdot1+x\cdot x=1+2x+x^2.$$

From each bracket one takes the $1$ or the $x$. The $2$ in front of $x$ is there because the $x$ can come from the first bracket or from the second. The numbers $1$, $2$, $1$ are step $2$. With five brackets, the number in front of $x^2$ says in how many ways one can take the $x$ from exactly two of the five. Those are the ten crews again, with brackets in place of rowers.

## The road so far

The keeper carved the $10$, blew the dust away and swept it down to the water. Alice sat a little higher and looked along a slanting line of stones: $1$, $3$, $6$, $10$. The next stone on this line is on step $6$, and it says $15$. She added up all five and got $35$. "On step $7$ there is a $35$," said the keeper, who knew the stones under water by heart.

![Figure 6. Alice's line goes down to the left. From its last stone one hop to the right leads to the 35.](figs/06-en.svg)

Is that an accident, or is there a crew behind it?

## The mathematical secret

> **Definition.** Let $n$ and $k$ be whole numbers from $0$ on. The **binomial coefficient** $\binom nk$ is the number of ways to choose $k$ things out of $n$ different things when the order does not count.
>
> **Pascal's rule.** For $n\ge1$ and $k\ge1$ we have
>
> $$\binom nk=\binom{n-1}{k-1}+\binom{n-1}k.$$
>
> **Edges.** For each $n$ we have $\binom n0=\binom nn=1$. If $k>n$, then $\binom nk=0$.
>
> **Formula.** For $0\le k\le n$ we have
>
> $$\binom nk=\frac{n!}{k!\,(n-k)!}.$$
>
> **Ways.** Exactly $\binom nk$ lists of $n$ hops have $k$ hops to the right and $n-k$ hops to the left.
>
> **A whole step.** For each $n$ we have
>
> $$\binom n0+\binom n1+\dots+\binom nn=2^n.$$
>
> The sign $\binom nk$ is read "$n$ choose $k$". The sign $n!$ is the product of all whole numbers from $1$ to $n$, for example $4!=24$, and $0!$ is $1$. The formula is the calculation of the story in another form: in $\frac{10!}{4!\,6!}$ the $6!$ cancels the factors from $6$ down to $1$, and $\frac{10\cdot9\cdot8\cdot7}{4!}$ is left. In Pascal's rule the first number on the right counts the choices that contain one certain thing, and the second counts those that do not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Binomial coefficient | The number on step $n$ at place $k$ | It counts the choices of $k$ out of $n$ |
| Way down | A list of hops to the left and to the right | It turns a choice into a line that one can draw |
| Matching | Each crew has its own way | It shows that two numbers are equal without counting |
| Pascal's rule | Ask one rower: in or out? | It builds a whole step from the step above |
| Formula | A stone under water | One number, without the steps above it |

## Think about it

1. Rower E is ill and stays at home. How many crews of two are left, and where on the stair do you find this number?
2. Suppose that you do not know a single stone on step $5$. How can you still be sure that no number there is larger than $32$?
3. The stones at place $2$ on the steps $5$ and $6$ have the numbers $10$ and $15$. Their sum is $25=5\cdot5$. Why is that no accident? Hint: a table with five rows and five columns has $25$ cells.

::: {.answers}
**Answers.** 1. Six, because both rowers now come from the other four. It is the stone on step $4$ at place $2$, the upper right neighbour of the stone with the $10$. 2. The numbers of the step count ways, and each of the $32$ ways ends on one stone only. So all the numbers together are $32$, and none of them can be larger. 3. Look at a cell in row $i$ and column $j$. If $i<j$, the two numbers are a choice of two out of five, and there are $10$ such cells. Below the diagonal there are $10$ as well, and with the $5$ cells on the diagonal that makes $15$. This is also $\binom62=15$, by Pascal's rule: $\binom62=\binom51+\binom52=5+10$. The table has no other cells, so $10+15=25$. With $n$ rows it goes in the same way, and $\binom n2+\binom{n+1}2=n^2$.
:::

## History notes

**The triangle before Pascal.** In 1261 the Chinese teacher Yang Hui wrote a book on an old collection of problems, the Nine Chapters. In it he shows the triangle up to its sixth row, 1, 6, 15, 20, 15, 6, 1. He says that he learned it from a treatise by Jia Xian, who lived about two hundred years before him and whose own notes are lost. Blaise Pascal wrote his Treatise on the Arithmetical Triangle about four hundred years after Yang Hui. The historians of MacTutor say that he was not the first to study the triangle, and that his work on it was the most important. Today the triangle has his name in many languages, and each new row still comes from the row above by adding.

*Source: MacTutor, "Yang Hui", "Jia Xian" and "Blaise Pascal", https://mathshistory.st-andrews.ac.uk/Biographies/Yang_Hui/, https://mathshistory.st-andrews.ac.uk/Biographies/Jia_Xian/ and https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/*
