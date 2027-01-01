---
title: Three Locks on an Endless Hall
form: 2
quote: "Shelves counted: 41. Shelves left: as many as before. Sent for more chalk."
by: "Oliver, on the door frame of the store, Friday"
---

Three locks on a door, and behind it still no end of room.

This was the store of the boiler gallery, in which all recipes for the fire stand. A recipe is a sum of powers of $x$ with numbers in front, a polynomial, and it says how high the fire should be at $x$ o'clock. On the first shelf stands the recipe $1$, on the next $x$, then $x^2$, then $x^3$, and so on without a last shelf. All other recipes are mixed from these. So the space $V$ of all recipes has no finite dimension.

At one, at two and at three o'clock Gessolk the stoker drinks her tea, and then she wants no fire at all. Therefore the door has three locks. The first turns only for a recipe $p$ with $p(1)=0$, the second needs $p(2)=0$, and the third needs $p(3)=0$. The recipes that turn all three locks form a subspace $W$ of $V$. The recipe $(x-1)(x-2)(x-3)$ passes. So does this recipe times $x$, times $x^2$, and so on. $W$ has no finite dimension either.

![Figure 1. The store and its door. The shelves go on without an end, and the door has three locks.](figs/01-en.svg)

Oliver wanted to know how much the three locks take away. He began to count the shelves with chalk. How much is endless less endless?

## A subtraction with three results

One can take an endless thing from the endless store in several ways.

| One takes away | What stays behind |
|---|---|
| All shelves | $0$ shelves |
| All shelves from $x^3$ on | $3$ shelves: $1$, $x$, $x^2$ |
| All shelves with an even power: $1,x^2,x^4,\dots$ | endlessly many: $x,x^3,x^5,\dots$ |

Each line is "endless less endless", and the results are $0$, $3$ and endless. So this subtraction has no meaning. Oliver put the chalk down at shelf 41.

There is another way. On Tuesday we formed the quotient $V/W$: two recipes count as one if their difference lies in $W$. Its size says how much one still sees if one does not see $W$. For this nobody has to know how large $V$ is.

## Three readings and three keys

Two recipes $p$ and $q$ differ by a recipe of $W$ exactly when $p-q$ is $0$ at $1$, at $2$ and at $3$. That means: both have the same three values there. So the map that matters is

$$T(p)=(p(1),\,p(2),\,p(3)).$$

It takes a recipe to three readings, and its kernel is $W$. The theorem of Wednesday says that $V/W$ is a copy of the image of $T$. Which triples are reached? Here the three keys help that had fallen out of Gessolk's apron. Each key has a recipe engraved on it. Its value is $1$ at one lock and $0$ at the two others. So it turns two locks and sticks in one.

| Key | Recipe | At 1 | At 2 | At 3 |
|---|---|---:|---:|---:|
| First | $\tfrac12(x-2)(x-3)$ | 1 | 0 | 0 |
| Second | $-(x-1)(x-3)$ | 0 | 1 | 0 |
| Third | $\tfrac12(x-1)(x-2)$ | 0 | 0 | 1 |

![Figure 2. The three keys as curves. Each has the height 1 at one of the three places and the height 0 at the two others.](figs/02-en.svg)

With these keys one gets every triple $(a,b,c)$: one takes the first key $a$ times, the second $b$ times and the third $c$ times, and adds. So the image is all of $\mathbb R^3$, and $V/W\cong\mathbb R^3$. The three locks take away three dimensions.

This number is the **codimension** of $W$ in $V$:

$$\operatorname{codim}W=\dim V/W$$

It says how much is missing from $W$ to the whole of $V$. Here the dimension of $W$ is not finite, and the codimension is 3.

::: {.verse}
**Forty-One**

| He chalked his strokes along the floor,
| He came to forty, forty-one,
| And still there stood as many more
| As when the count had just begun.
|
| Then he was shown another way:
| Count up the locks, for they are few.
| It took a breath and not a day.
| One, two and three, and he was through.
:::

## What a lock costs

In a space of finite dimension the new word is quickly explained, because there one may subtract: $\operatorname{codim}W=\dim V-\dim W$. In $\mathbb R^3$ a plane through $0$ has the codimension $3-2=1$, a line has $3-1=2$, and the point $0$ has $3$. The whole space has $0$, for nothing is missing.

![Figure 3. Three subspaces of space. The orange arrows are directions that are missing. A plane needs one, a line two, the point 0 three.](figs/03-en.svg)

A plane is given by one equation, a line by two, the point by three. Does each equation cost one dimension? Oliver, now in love with locks, put a fourth one on the door. It asks for $p(1)+p(2)=0$. But whoever has passed the first two locks has $p(1)=0$ and $p(2)=0$, so the fourth turns by itself. It costs nothing. If he had asked for $p(4)=0$, it would have cost one more: $(x-1)(x-2)(x-3)$ passes the old locks and has the value $3\cdot2\cdot1=6$ at $4$.

So before one counts, one has to drop a condition that follows from the others. Then one looks at those that remain and drops again, one at a time, until none follows from the rest. What is left are **independent** conditions, and the codimension is their number.

Why? Take three of them. Together they are a linear map to $\mathbb R^3$. If this map did not reach every triple, its image would be a smaller subspace, and all its triples would obey one equation, for example $c=a+b$. Then the third condition would follow from the first two. So three independent conditions reach all of $\mathbb R^3$, as our locks do with the help of the keys. It also works in the other direction. Let $W$ have the codimension $k$ in a space over the field $F$. Then $V/W$ has a basis of $k$ vectors, and with its help each coset becomes a list of $k$ numbers. So the quotient map becomes a map from $V$ onto $F^k$ with the kernel $W$. Each of the $k$ numbers gives one equation "this number is $0$". A subspace of codimension $k$ is what $k$ independent linear equations leave over, however large $V$ is. With one equation, so with codimension 1, the subspace is called a **hyperplane**.

One may also go through the locks one after the other. Let $W_1$ be the recipes that pass the first lock, $W_2$ those that pass the first two, and $W_3=W$. The first lock reads one number, $p(1)$, and so it takes away one dimension of $V$. The second reads $p(2)$, which can still be any number on $W_1$, as multiples of the second key show. It takes away one dimension of $W_1$. The third takes away one of $W_2$ in the same way.

![Figure 4. Four spaces, one inside the other. Each lock takes one dimension away, although each of the spaces is endless.](figs/04-en.svg)

The same holds for any chain $U\subseteq W\subseteq V$. Yesterday's theorem says $(V/U)/(W/U)\cong V/W$. So $\dim V/U$ is $\dim V/W$ and $\dim W/U$ together. Codimensions along a chain add up.

A codimension can also be endless itself. The recipes with even powers alone form a subspace, and a mixture of the shelves $x,x^3,x^5,\dots$ lies in it only if it is $0$. So these shelves have independent cosets, endlessly many. No finite number of locks describes this subspace.

## The remainder is a name

The recipe $x^3$ gives the readings $1,8,27$. With the keys one finds a shorter recipe with the same readings. One key, eight times the second and 27 times the third are together

$$6x^2-11x+6.$$

At $1$ this is $6-11+6=1$, at $2$ it is $24-22+6=8$, at $3$ it is $54-33+6=27$. Whoever reads only at one, two and three o'clock cannot tell the two recipes apart. Their difference passes all the locks:

$$x^3-(6x^2-11x+6)=(x-1)(x-2)(x-3)$$

![Figure 5. The curve of x³ and the curve of 6x² − 11x + 6. They meet at 1, 2 and 3. Between 1 and 3 they run almost together, and outside they part.](figs/05-en.svg)

You have done this at school with numbers. $17$ divided by $5$ is $3$ with the remainder $2$. Here $x^3$, divided by $m=(x-1)(x-2)(x-3)$, is $1$ with the remainder $6x^2-11x+6$. For $x^4$ it takes two steps. The highest power goes first. Written out, $m$ is $x^3-6x^2+11x-6$.

| Step | Take away | What is left |
|---|---|---|
| Start | nothing | $x^4$ |
| First | $x\cdot m=x^4-6x^3+11x^2-6x$ | $6x^3-11x^2+6x$ |
| Second | $6\cdot m=6x^3-36x^2+66x-36$ | $25x^2-60x+36$ |

Now no power from $x^3$ on is left, and $25x^2-60x+36$ is the remainder. Its values at $1$, $2$, $3$ are $1$, $16$, $81$, as for $x^4$. Each recipe $p$ can be divided by $m$ in this way:

$$p=g\cdot m+r,\qquad r=a+bx+cx^2$$

The part $g\cdot m$ passes all locks, so $p$ and its remainder $r$ lie in the same coset. And each coset has only one such $r$. For the difference of two would be $0$ at three places, and a curve $a+bx+cx^2$ that is not $0$ throughout meets the $x$-axis at most twice. So the remainder is a name for the coset, and it consists of three numbers $a,b,c$. This is the codimension 3 once more.

A lock needs a place where $m$ is $0$. The division needs no such place, and so we can now leave out the locks. Let $F$ be any field, and $m$ a polynomial of degree $d\ge1$ with numbers from $F$. We agree not to see the multiples of $m$. They form a subspace, written $(m)$. A remainder has the powers $1,x,\dots,x^{d-1}$, so it has $d$ numbers. No other remainder lies in its coset: the difference would be a multiple of $m$ with a degree below $d$, and only $0$ is that. So

$$\operatorname{codim}(m)=\dim F[x]/(m)=d,$$

where $F[x]$ is the space of all polynomials over $F$.

## A number whose square is minus one

What does one gain without locks? Take $m=x^2+1$ over the real numbers. It is nowhere $0$, so no lock belongs to it. But we may agree not to see its multiples. Then $x^2+1$ counts as $0$, and $x^2$ and $-1$ have one shadow. The remainders are $a+bx$.

| Recipe | How one shortens it | Remainder |
|---|---|---|
| $x^2$ | $x^2=(x^2+1)-1$ | $-1$ |
| $x^3$ | $x\cdot x^2$, so $x\cdot(-1)$ | $-x$ |
| $x^4$ | $x^2\cdot x^2$, so $(-1)(-1)$ | $1$ |
| $(1+x)^2$ | $1+2x+x^2$, so $1+2x-1$ | $2x$ |

Here we have multiplied cosets. May one do this? Two people ask. One takes $p$ and $q$, the other $p+g\cdot m$ and $q+h\cdot m$. The products are $pq$ and $pq+(ph+gq+gh\cdot m)\cdot m$. The difference is again a multiple of $m$, so both get the same coset.

![Figure 6. The remainders a + bx as points. Multiplying by x turns 1 into x, then into −1, then into −x, and back to 1. The recipe (1 + x)² has the remainder 2x, so it lands on this point.](figs/06-en.svg)

Perhaps you know the letter $i$, with $i^2=-1$, and were told to believe in it. The coset of $x$ does what $i$ does. Each remainder $a+bx$ stands for the number $a+bi$, and no complex number is left out. One adds and multiplies both kinds by the same rules, with $-1$ for $x^2$ and for $i^2$. So $\mathbb R[x]/(x^2+1)$ is a copy of the complex numbers. To build them, we only had to agree not to see the multiples of $x^2+1$.

## The road so far

![Figure 7. From the count of endless shelves to a new kind of numbers.](figs/07-en.svg)

Towards evening Oliver found that the store has a back door without a lock. It leads into a small room with nothing in it. After this come three halls in a row, and then again a small room with nothing in it.

What do the halls on both sides know of the hall in the middle?

## The mathematical secret

> **Definition.** The codimension of a subspace $W$ of $V$ is $\operatorname{codim}W=\dim V/W$. A subspace of codimension $1$ is called a hyperplane.
>
> **Equations.** A subspace has the codimension $k$ exactly when it is the kernel of a linear map from $V$ onto $F^k$. For $U\subseteq W\subseteq V$ we have $\dim V/U=\dim V/W+\dim W/U$.
>
> **Remainders.** Let $m$ be a polynomial of degree $d\ge1$ over the field $F$. Then the cosets of $1,x,\dots,x^{d-1}$ are a basis of $F[x]/(m)$, so $\operatorname{codim}(m)=d$.

Here $V$ is a vector space over the field $F$, with finite dimension or without. $F^k$ is the space of lists of $k$ numbers from $F$, and $k$ is a whole number, $0$ allowed. $F[x]$ is the space of all polynomials, and $(m)$ is the subspace of all multiples of $m$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Endless less endless | Three subtractions, three results | Do not subtract such sizes |
| $\operatorname{codim}W=\dim V/W$ | Three locks on the store | Measure what is missing |
| Independent conditions | The fourth lock turns by itself | See what an equation costs |
| Hyperplane | One lock | One equation, in any dimension |
| $1+1+1=3$ | One lock after the other | Add codimensions along a chain |
| Remainder | $x^3$ and $6x^2-11x+6$ | A name for each coset of $(m)$ |
| $\mathbb R[x]/(x^2+1)$ | $x^2$ and $-1$ have one shadow | Build the complex numbers |

## Think about it

1. A door has the three locks $p(1)=p(2)$, $p(2)=p(3)$ and $p(1)=p(3)$. What is the codimension of the recipes that pass?
2. Find the remainder of $x^4+x+1$ if one divides by $x^2+1$.
3. Which recipes $a+bx+cx^2+\dots$ have a graph that at $x=0$ goes through $0$ and is level there, so that $a=0$ and $b=0$? What is the codimension?

::: {.answers}
**Answers.** 1. It is 2. The third condition follows from the first two, so we drop it. The two that remain are independent: the first key passes the second lock and not the first, and the third key passes the first and not the second. 2. $x^4$ has the remainder $1$, so one gets $1+x+1=2+x$. Test: $(x^2+1)(x^2-1)=x^4-1$, and $x^4-1+2+x=x^4+x+1$. 3. They are the multiples of $x^2$. The two numbers $a$ and $b$ can have any values, so the map $p\mapsto(a,b)$ is onto $\mathbb R^2$, and the codimension is 2.
:::

## History notes

**Nine points for two curves.** In a book of 1750 on curves, Gabriel Cramer counted how many points fix a curve of degree $n$. His formula $\tfrac12n^2+\tfrac32n$ gives 9 for a curve of degree 3. But two such curves can meet in 9 points, as he knew from a theorem of Maclaurin. So 9 points should fix one curve, and yet two go through them. The puzzle is called Cramer's paradox, and his own explanation was not correct. In our words: nine conditions need not be independent, and then one of them is a lock that costs nothing. At the end of 1751 Cramer, ill from overwork and a fall from his carriage, left Geneva for the south of France, and he died on the way.

*Source: J. J. O'Connor and E. F. Robertson, "Gabriel Cramer", MacTutor History of Mathematics Archive.*
