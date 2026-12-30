---
title: The Cloakroom of the Curves
form: 2
quote: "In the rain you may stand under your curve. Standing under your ticket is at your own risk."
by: "Notice at the cloakroom counter"
---

The cloakroom behind the hall takes anything that can be hung on a hook, and on the night of the concert it took curves. Behind the counter the room has no end, and every curve $a+bx+cx^2$ has a hook of its own there, with a spare one on it for bad weather. Edmund hung up what the guests had brought, and each guest received a ticket with three numbers. Professor Abel had come in $2+3x+5x^2$ and got the ticket $(2,3,5)$. The lady behind him had come in $1+4x^2$ and got $(1,0,4)$.

| The curve on the hook | The ticket |
|---|---|
| $2+3x+5x^2$ | $(2,3,5)$ |
| $1+4x^2$ | $(1,0,4)$ |
| $x$ | $(0,1,0)$ |
| the flat curve $0$ | $(0,0,0)$ |

After the concert it was raining, and there was only one cab. The professor and the lady decided to go home under one curve, namely the sum of the two. Edmund did not get up. He added the tickets, $(2,3,5)+(1,0,4)=(3,3,9)$, sent Oliver to the hook with that number, and Oliver came back with the spare curve $3+3x+9x^2$. It was the right one, to the last fold.

How can a man who looks only at tickets know what the curves are doing?

## Coats and tickets

A curve is not a list of three numbers. You can draw a curve, and you can stand under it when it rains. With a list you can do neither. But Edmund only has to add and to stretch, and for that the list will do. If he adds two curves, he gets the curve whose ticket is the sum of the tickets. If he makes a curve twice as high, all numbers on its ticket double.

![Figure 1. Two ways to the sum. One can add the curves and then write the ticket, or add the tickets and then fetch the curve.](figs/01-en.svg)

Giving out tickets is therefore a linear gate, from the space of the curves $a+bx+cx^2$ to the space $\mathbb R^3$ of the lists of three numbers. And it is a gate of a special kind. No two curves have the same ticket, and there is no ticket without a curve. Such a gate is called an **isomorphism**, and two spaces that are joined by one are called **isomorphic**. The sign is $\cong$. For the curves on the hooks and the lists of three numbers one writes $\mathcal P_2\cong\mathbb R^3$. The $2$ stands for the highest power of $x$.

::: {.verse}
**The Cloakroom**

| A coat is no ticket. A ticket's no coat.
| You can't button up what the cloakroom man wrote.
| But add up two tickets and go to the hook,
| And there hangs the sum. There was no need to look.
:::

An isomorphism can also be used in the opposite direction, from the ticket to the curve, since each ticket belongs to exactly one curve. This way back is linear too, and nobody has to test it. Look at the ticket $(3,3,9)$ again. We know which curve gets this ticket: the sum of the two curves gets it, because the way there is linear. So on the way back the sum of the tickets leads to the sum of the curves. With other tickets, and with stretching, it goes in the same way.

## Three bad cloakroom men

On the second evening Edmund had a cold, and three guests helped out at the counter.

The first one wanted to save ink and wrote only the first and the last number. Soon $2+3x+5x^2$ and $2+8x+5x^2$ both had the ticket $(2,5)$, and two gentlemen pulled at the same curve. The second one wrote a fourth number on each ticket, always a $0$, because it looked better. Nobody got a wrong curve. But a joker came to the counter with the ticket $(1,1,1,7)$, and there was no hook for it.

The third one was Oliver. He cubed the last number, so that it made more of an impression. Two different numbers have different cubes, and each number is the cube of some number. So each curve had one ticket and each ticket had one curve. "Nobody can go wrong with that," he said.

Then the professor and the lady came again. Their tickets were $(2,3,125)$ and $(1,0,64)$. Oliver added them to $(3,3,189)$ and fetched the curve that belonged to it. But the sum of the two curves has $9$ at the end, and $9^3$ is $729$. The two went home under a curve that was much too flat, and both got wet.

![Figure 2. Three ways to be a bad cloakroom man: one ticket for two curves, a ticket without a curve, and tickets that do not add up.](figs/02-en.svg)

So three things are needed. The gate has to be linear, or the tickets don't add up. It must lose nothing, so its kernel contains only zero. And it must miss nothing, so each ticket in the target space has to be reached.

## How many worlds are there?

The ceiling of the cloakroom is a leaning plane. It consists of all arrows with $z=x+y$. One of its arrows is $(1,2,3)$. Does this arrow need three numbers on its ticket? Two are enough, because the third can be worked out: $(x,y)$ belongs to $(x,y,x+y)$. The leaning plane is isomorphic to $\mathbb R^2$. You can read the ticket on the floor. It is the place straight under the tip of the arrow, or straight over it if the arrow points down through the floor.

![Figure 3. The leaning plane and the floor. Under the arrow (1, 2, 3) lies its ticket, the arrow (1, 2).](figs/03-en.svg)

But the plane is not equal to $\mathbb R^2$. Its arrows are lists of three numbers, they stand up in the room, and most of them are longer than the arrows on their tickets. The tickets know nothing about length. An isomorphism carries over what has to do with adding and stretching, and what follows from that. Everything else stays on the hook.

When does a pair of spaces allow such tickets? For this there is an answer that is short enough for a door plate, as long as both have a finite dimension: exactly when the two **dimensions are equal**.

The account book shows that they have to be. Of the directions that go in, none vanishes, and all directions of the far side come out. So $\dim V=0+\dim W$. And if the dimensions are equal, one can always make a gate to order: the first vector of a basis here goes to the first vector of a basis there, the second to the second, and so on. Each vector of the far side is a mixture of the basis there. The same mixture of the basis here is sent to it, so nothing is missed, and the rank is $\dim W$. The account book then says that the nullity is $\dim V-\dim W=0$, so nothing is lost either.

| World | One thing in it | Its ticket |
|---|---|---|
| Lists of four numbers | $(5,0,2,7)$ | $(5,0,2,7)$ |
| Curves up to $x^3$ | $5+2x^2+7x^3$ | $(5,0,2,7)$ |
| Matrices with $2$ rows and $2$ columns | $\begin{pmatrix}5&0\\2&7\end{pmatrix}$ | $(5,0,2,7)$ |
| Cash books with four accounts, debts allowed | $5$, $0$, $2$ and $7$ crowns | $(5,0,2,7)$ |

![Figure 4. Four worlds of dimension 4 at one counter. All four things have the same ticket.](figs/04-en.svg)

For each finite number of dimensions there is, from the point of view of the cloakroom, only one space, and $\mathbb R^n$ is its list of tickets.

That is why one learns to calculate with lists and can then calculate everywhere. Is one of the curves $1+2x$, $x+x^2$ and $1+3x+x^2$ a mixture of the others? Look at the tickets $(1,2,0)$, $(0,1,1)$ and $(1,3,1)$. The third is the sum of the first two, so the same is true of the curves.

There is no single right system of tickets. Another cloakroom man may begin with $x^2$ and write $(5,3,2)$ for the professor's curve. Each basis gives its own tickets, and all of them work. But nobody should change the system in the middle of an evening, or old tickets lead to wrong hooks.

## Seven bells on one rope

An isomorphism from $\mathbb R^n$ to itself has a square matrix. For such a matrix Edmund has hung seven bells above the counter. They hang on one rope, and so either all of them ring or none.

| Bell | What it says about a matrix $A$ with $n$ rows and $n$ columns |
|---|---|
| 1 | The gate is an isomorphism |
| 2 | There is an inverse matrix $A^{-1}$ |
| 3 | Only the zero vector vanishes |
| 4 | No column is a mixture of the others |
| 5 | The columns together reach every place |
| 6 | The rank is $n$ |
| 7 | For each $\mathbf b$, $A\mathbf x=\mathbf b$ has exactly one solution |

Why do they ring together? What comes out of the gate is always a mixture of the columns, and the arrow that went in says how much of each. Suppose that an arrow other than zero vanishes. Then a mixture of the columns is zero although not all its numbers are $0$, and one column can be built from the others: from $2\,\mathbf a+3\,\mathbf b=\mathbf 0$ you get $\mathbf b=-\frac23\,\mathbf a$. The same steps lead back. So bells 3 and 4 say the same thing.

Bells 5 and 6 are a pair too. The mixtures of the columns are the image, and they reach every place exactly when the image has all $n$ directions, which means that the rank is $n$.

The rope between the two pairs is the account book, $n=\text{nullity}+\text{rank}$. The nullity is $0$ exactly when the rank is $n$. In that case nothing is lost and nothing is missed. This is bell 1, there is a way back, which is bell 2, and each $\mathbf b$ is reached exactly once, which is bell 7. If the rank is smaller than $n$, something has vanished and some place is not reached, and all seven are silent. So it is enough to test one bell, and you may take the one that is easiest to reach.

The matrix $\begin{pmatrix}1&3\\2&1\end{pmatrix}$ makes all seven ring. Its two columns do not lie on one line, and that is bell 4. The gate at the window, $\begin{pmatrix}1&1\\2&2\end{pmatrix}$, has two equal columns, and not one bell moves.

![Figure 5. Seven bells, and the orange rope that ties them together. Pull at one and you hear them all.](figs/05-en.svg)

The rope is there only when as many directions go in as there are on the far side, and only when there are finitely many. If the matrix is not square, some of the bells can ring without the others. The queue without an end, in which each person took one step back, also lost nobody and still had a free place at the front.

## The road so far

![Figure 6. From the coats to the seven bells.](figs/06-en.svg)

Edmund can stay in his chair because tickets add up exactly as curves do. What he does with the tickets really happens to the curves, as long as it is only adding and stretching.

::: {.verse}
**Seven Bells**

| Seven bells hang in a row.
| One long rope runs to and fro.
| Anyone who pulls at one
| Hears the seven, or hears none.
| Nothing vanished? Every place
| Then is reached in all the space.
| If the matrix is not square,
| Look for the rope: it isn't there.
:::

Late at night Alice still sat at the counter and thought about her village, Red Roof Village, with its bell tower and its crooked lane. Each corner of a house is a place, and a place is a list of numbers. If curves can be hung on hooks and handled by their tickets, what could you do with a whole village of which you hold every ticket in your hand?

## The mathematical secret

> **Isomorphism.** A linear map $T:V\to W$ is an isomorphism if it is injective and surjective. Then it has an inverse $T^{-1}:W\to V$, and $T^{-1}$ is linear too. If there is such a map, $V$ and $W$ are isomorphic, $V\cong W$.
>
> **One number decides.** Two vector spaces of finite dimension are isomorphic exactly when $\dim V=\dim W$. In particular each space of dimension $n$ is isomorphic to $\mathbb R^n$: choose a basis and send each vector to its list of coordinates.
>
> **Square matrices.** For an $n\times n$ matrix $A$ these are equivalent: $A$ is invertible; $A\mathbf x=\mathbf 0$ only for $\mathbf x=\mathbf 0$; the columns are linearly independent; the columns span $\mathbb R^n$; the rank is $n$; $A\mathbf x=\mathbf b$ has exactly one solution for each $\mathbf b$.

The box has six sentences and Edmund has seven bells, because "invertible" stands for bells 1 and 2 together. Injective means that two different things never come out as the same thing. Surjective means that each thing in $W$ comes out. The columns are linearly independent if none is a mixture of the others, and they span the space if every vector is a mixture of them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Isomorphism | Curves on hooks, and tickets that add up in the same way | Work in the easier of two worlds |
| Injective | No ticket for two curves | Nothing gets lost |
| Surjective | No ticket without a curve | Nothing is missed |
| Way back | From the ticket to the hook | Bring the answer home |
| Equal dimension | One counter for four worlds | See at once whether two spaces are isomorphic |
| Square matrix | Seven bells on one rope | Test one sentence and know seven |

## Think about it

1. Which of these are isomorphic: $\mathbb R^6$, the curves up to $x^5$, the curves up to $x^6$, the matrices with $2$ rows and $3$ columns?
2. The gate $(x,y)\mapsto(x+y,\ x-y)$ is an isomorphism of the plane. What is its way back?
3. The gate $(x,y)\mapsto(x,y,0)$ loses nothing. Why is it not an isomorphism from $\mathbb R^2$ to $\mathbb R^3$, and with which target space would it become one?

::: {.answers}
**Answers.** 1. The dimensions are $6$, $6$, $7$ and $6$. The curves up to $x^5$ need six numbers, since the number in front of $x^0=1$ counts too. So all are isomorphic to each other except the curves up to $x^6$. 2. If $(a,b)$ came out, then $a+b=2x$ and $a-b=2y$. So the way back is $(a,b)\mapsto\left(\frac{a+b}{2},\frac{a-b}{2}\right)$. For example $(3,2)$ goes to $(5,1)$, and from there back to $(3,2)$. 3. It misses everything that is not on the floor, for example $(0,0,1)$. If the target space is only the floor, that is the plane $z=0$, nothing is missed any more, and it is an isomorphism.
:::

## History notes

**Crystals of the same form.** Eilhard Mitscherlich had studied Persian and wanted to go to Persia with an embassy of Napoleon. The events of 1814 put an end to that plan. So he began to study medicine, because physicians could travel freely in the East, and during these studies chemistry took hold of him. In Berlin he found that certain phosphates and arsenates crystallize in the same form, although different elements are in them. In December 1819 the Berlin Academy heard of his theory of isomorphism, a word made from the Greek for "equal" and "form".

*Source: "Mitscherlich, Eilhardt", Encyclopædia Britannica, 11th edition, volume 18, 1911.*

**Two coats on one ticket.** The word belonged to the crystals first. When mathematicians used it, they did not at once mean by it what we mean today. In 1870 Camille Jordan called one group isomorphic to another if products match, and he allowed several elements of the one to belong to a single element of the other. In his cloakroom two coats could hang on one ticket. Today the word is stricter, and it means exactly one ticket for each coat and one coat for each ticket.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor History of Mathematics Archive.*
