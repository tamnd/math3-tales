---
title: The Library Without a Single Book
form: 2
---

Nobody had ever fallen asleep over a book in Ascoli's library, because there was not a single book in it. The shelves held machines. They were made of brass, each about as large as a teapot, and each had a slot on the left for a number, a crank, and a small window on the right where the answer came up. Instead of a reading lamp, every table had an oil can.

Ascoli, the librarian, wore felt slippers and a hat, and in the band of the hat he kept the catalogue cards that he had not yet put away. He led Alice and Oliver to a long shelf. On it stood a row of machines that never came to an end. The first one answered with the number that you gave it. The second multiplied the number by itself. The third used it three times as a factor, and so on: $x$, $x^2$, $x^3$.

Each of them was as smooth as butter. If you changed the number a little, the answer changed a little. A machine that never jumps is called **continuous**. But at the place where the row was heading there was a hook with a label, and the machine on the label did have a jump.

How can a row of smooth machines lead to a machine that jumps?

## One card for two machines

First Oliver wanted to know how anybody finds a machine in such a library. He had noticed two of them on the lowest shelf. One had a single gear. The other had eleven hundred gears, a whistle and a bell. It added $1$ to your number, multiplied the result by itself, took away your number twice, took away $1$, rang the bell and gave the answer. Oliver was sure that they stood at opposite ends of the catalogue.

They had the same card. For $3$ the small machine says $9$, and the large one goes from $4$ to $16$ to $10$ to $9$. For each number that you put in, both give its square. Ascoli files a machine by its answers and by nothing else, and mathematics does the same: such a machine is called a **function**, and two functions are equal when they give the same answer for each input.

| Input | One gear | Eleven hundred gears and a bell | The doubling machine |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 2 |
| 2 | 4 | 4 | 4 |
| 3 | 9 | 9 | 6 |

The doubling machine agrees with the other two at $0$ and at $2$. That does not help it. It gives a different answer at $1$, so it has a card of its own.

![Figure 1. A machine of the library. A number goes in on the left, and the answer comes up in the window on the right. Only the answers decide which card a machine gets.](figs/01-en.svg)

::: {.verse}
**The Catalogue**

| One engine has a thousand wheels,
|     A whistle and a bell.
| It hums a tune, it rings, it squeals,
|     And smokes a bit as well.
|
| One engine has a single gear,
|     No whistle and no light.
| It gives its answer, plain and clear,
|     And then it says good night.
|
| But give them two, and give them three,
|     And leave no number out:
| If all their answers still agree,
|     It's one machine, no doubt.
:::

## A whole machine becomes one point

Suppose that a machine has only two inputs, $1$ and $2$. Then its two answers say everything about it. The square machine is the pair $(1,4)$, and the doubling machine is the pair $(2,4)$. But a pair of numbers is a point of the plane. So Alice drew two axes, one for the answer to $1$ and one for the answer to $2$, and each machine became one dot.

![Figure 2. On the left two machines are drawn as answers above their inputs 1 and 2. On the right each whole machine is one point.](figs/02-en.svg)

With three inputs a machine is a point in space. With all the numbers from $0$ to $1$ as inputs it is still one point, but the space has one direction for each input, and nobody can draw it. If $X$ is the set of inputs and $Y$ is the set of possible answers, the set of all functions from $X$ to $Y$ is written $Y^X$. The sign looks like a power for a good reason. Two possible answers for each of three inputs make $2^3=8$ functions. The continuous functions among them have their own name, $C(X,Y)$.

In Topolia a set becomes a place when we say which sets are its neighbourhoods. So Alice asked what it means for two machines to be near each other.

## A card with a last line

Ascoli took a card out of his hat. On it he wrote a few inputs, and beside each of them a window for the answer: at $0.2$ the answer must be close to $0.75$, at $0.45$ close to $0.3$, at $0.8$ close to $0.6$. All machines that pass these tests are on the card, and they make up one neighbourhood. What a machine does at the other inputs is its own affair.

![Figure 3. A card with three tests. The calm blue machine and the wild orange one both pass, so this card cannot tell them apart.](figs/03-en.svg)

A card can have as many tests as you like, but it has a last line. The number of tests is finite. The places that we get from these cards form the **topology of pointwise convergence** on $Y^X$. We met it in Chapter 9 under another name. There a point of a product chose one present in each room of a palace, and a neighbourhood gave orders to finitely many rooms. A function chooses one answer for each input. So the inputs are the rooms, and this is the product topology.

Why does Ascoli not allow a card with infinitely many tests? Oliver wrote one: "At each input $x$ above $0$, the answer must be closer to $0$ than $x^2$." The machine that always says $0$ passes. Now look at the machines $x$, $\frac x2$, $\frac x3$ and so on. Anybody would say that this row goes down to the machine $0$. But machine number $n$ divides by $n$, and at the input $\frac1n$ it says $\frac1n\cdot\frac1n$, which is exactly $x^2$ and not less. It fails. Each machine of the row fails, so on this card the row never arrives anywhere. A finite card is modest, and that is why a row of machines can pass it.

## Each input waits for its own time

Now Oliver put numbers into the row on the long shelf. He turned cranks until his arm hurt.

| Machine | $x=0.5$ | $x=0.9$ | $x=0.99$ | $x=1$ |
|---|---:|---:|---:|---:|
| $x$ | 0.500 | 0.900 | 0.990 | 1.000 |
| $x^2$ | 0.250 | 0.810 | 0.980 | 1.000 |
| $x^{10}$ | 0.001 | 0.349 | 0.904 | 1.000 |
| $x^{100}$ | 0.000 | 0.000 | 0.366 | 1.000 |
| $x^{1000}$ | 0.000 | 0.000 | 0.000 | 1.000 |

The answers in the first three columns go down to $0$. (The table shows three decimals. None of these answers is exactly $0$.) The last column does not move at all, because $1$ times $1$ is $1$, however often you do it. So we can write the label for the hook at the end. It has the answer $0$ for each input below $1$, and the answer $1$ for the input $1$.

![Figure 4. Some machines of the row. Below 1 every curve sinks, but all of them end in the same corner.](figs/04-en.svg)

![Figure 5. The machine on the hook. The empty circle says that the value 0 is not taken at the input 1. The value there is 1.](figs/05-en.svg)

A row of functions $f_1$, $f_2$, $f_3$ and so on **converges pointwise** to $f$ if, for each single input $x$, the numbers $f_1(x)$, $f_2(x)$, $f_3(x)$ and so on go to the number $f(x)$. This is the same as convergence with Ascoli's cards. Take a card. Each of its tests is passed from some machine on. There are finitely many tests, so one of these numbers is the largest, and from there on every machine passes the whole card.

But different inputs keep us waiting for very different times. Alice counted how many machines go by until the answer is below $\frac1{100}$.

![Figure 6. How long an input must wait until the answer is below one hundredth. The bar for 0.999 would be ten times as long as the last one here.](figs/06-en.svg)

The input $0.5$ is content with machine $7$. The input $0.9$ waits for number $44$, $0.99$ for number $459$, and $0.999$ for number $4603$. The nearer to $1$, the longer the wait, and there is no longest one. This is how the jump gets in. In each machine there is a steep but smooth climb from low to high. In the next machines the climb is squeezed into a narrower strip beside $1$. In the limit no strip is left for it.

So a pointwise limit of continuous functions need not be continuous. In the language of places: $C(X,Y)$ is not closed in $Y^X$. A row can walk out of it.

## What a card cannot see

It is even worse. Oliver invented the most nervous machine that he could think of. For a fraction it says $1$, and for any other number, such as half the root of $2$, it says $0$. Between any two numbers there are numbers of both kinds, so this machine jumps everywhere.

"That one I shall catch," he said, and he wrote a card with five tests.

![Figure 7. Five tests of the machine that knows the fractions. A smooth machine, drawn as a line through the five points, passes all of them.](figs/07-en.svg)

Alice joined the five points with straight lines, and she had a continuous machine that passed. With a hundred tests she would need a longer pencil and nothing else. So in each neighbourhood of any function from $[0,1]$ to the real numbers, however wild it is, there is a continuous one. A finite card sees points. It does not see what happens between them.

People who make weather maps live with this. A model of the temperature is compared with the thermometers of finitely many stations. If it agrees with all of them, we know something about the stations. Whether the valley between two of them is warm, no station has said.

## The road so far

![Figure 8. From a machine to a limit with a jump.](figs/08-en.svg)

Ascoli wiped the oil from Oliver's hands and hung a small sign on the long shelf, so that the next visitor would not have to turn so many cranks.

::: {.verse}
**The Sign on the Shelf**

| One half is down in seven steps,
|     Nine tenths in forty-four,
| And numbers closer still to one
|     Need hundreds, and then more.
|
| But one itself will never move,
|     However long we wait,
| And so the limit has a jump
|     Where neighbours came down late.
|
| A card can ask you here and there,
|     However sharp its eye.
| Between two questions on the card
|     A mountain can go by.
:::

Oliver read the sign twice. A good row of machines, he thought, should not let each input wait for its own private hour. What would we win if one hour had to be enough for all of them?

## The mathematical secret

> **Definition.** Let $X$ be a set and $Y$ a space. $Y^X$ is the set of all functions $f\colon X\to Y$, and $C(X,Y)$ is the set of the continuous ones, if $X$ is a space too.
>
> For $x\in X$ and an open set $U\subseteq Y$ let $S(x,U)=\{f : f(x)\in U\}$. The **topology of pointwise convergence** has the sets $S(x,U)$ as a subbasis. Its basic open sets are the finite intersections $S(x_1,U_1)\cap\dots\cap S(x_k,U_k)$. It is the product topology on $Y^X=\prod_{x\in X}Y$.
>
> **Proposition.** A sequence, or a net, $f_i$ converges to $f$ in this topology exactly when $f_i(x)\to f(x)$ for each $x\in X$.
>
> **Example.** On $[0,1]$ the functions $f_n(x)=x^n$ converge pointwise to $f$ with $f(x)=0$ for $x<1$ and $f(1)=1$. So $C([0,1],\mathbb R)$ is not closed in $\mathbb R^{[0,1]}$. Its closure is all of $\mathbb R^{[0,1]}$.

How to read the signs: $S(x,U)$ is a card with one test, "the answer at $x$ lies in $U$". The sign $\cap$ joins several tests to one card. The sign $\prod$ is the product of Chapter 9, here with one factor $Y$ for each input. A net is a row that may be longer and more branched than $1,2,3$ and so on (Chapter 8).

There is one trap. The machine that knows the fractions has continuous functions in each of its neighbourhoods, and so some net of continuous functions converges to it. But no ordinary sequence of continuous functions does. This follows from a theorem of Baire, and we do not prove it here. It shows that sequences are not enough in this space.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Function | One card for two machines with the same answers | Say when two functions are equal |
| Function as a point | A dot whose coordinates are the answers | Speak of near functions |
| Pointwise topology | A card with a last line | Test finitely many inputs |
| Pointwise convergence | Each input waits for its own time | The weakest kind of limit in this chapter |
| Limit with a jump | All curves of the row end in one corner | See that continuity can get lost |
| Dense | A line through five points | Know what a card cannot see |

## Think about it

1. Oliver takes the input $1$ out of the library, so that $x^n$ only gets numbers from $0$ up to but not including $1$. Is the pointwise limit continuous now?
2. A card has a million tests with inputs below $1$. Is there a machine $x^n$ in the row that passes the test "the answer is below $\frac1{100}$" at each of them?
3. Take a library with finitely many inputs, each at a distance from the others, and with numbers as answers. Can a row of continuous machines have a pointwise limit that is not continuous?

::: {.answers}
**Answers.** 1. Yes. The limit has the answer $0$ for each input that is left, and a constant function is continuous. The inputs near $1$ still have to wait for as long as before, so the limit alone does not tell us how the row arrives. 2. Yes. Each of the million inputs has its own waiting number, and one of these numbers is the largest. For all inputs below $1$ together there is no largest one. 3. No. An input that stands apart has no other inputs near it, so there is nothing that could jump. Each function on such a library is continuous.
:::

## History notes

**The boy who asked which limits there are.** René Baire was the son of a tailor, and a scholarship sent him to school at twelve. In the oral part of a teaching examination he was asked about the continuity of a function, and the examiners did not like his answer, because it did not go back to the definition. As a young teacher at the lycée of Bar-le-Duc, far from any university, he worked on limits. He found out which functions are limits of a sequence of continuous functions. His thesis on discontinuous functions was examined on 24 March 1899. Oliver's nervous machine fails the test that Baire found.

*Source: J. J. O'Connor and E. F. Robertson, "René-Louis Baire", MacTutor History of Mathematics Archive.*

**A function without a formula.** For a long time many people thought of a function as a formula. In 1837 Dirichlet described a function that has one value at the rational numbers, which are the fractions, and another value at all other numbers. It is not continuous at any point. No crank and no curve comes with it. There is only a rule that gives an answer for each input, and that is all that Ascoli writes on his cards.

*Source: J. J. O'Connor and E. F. Robertson, "The function concept", MacTutor History of Mathematics Archive.*
