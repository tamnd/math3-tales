---
title: The Belt Runs Backwards
form: 2
quote: "Lost property: one cap. Put in at the exit, handed over at the entrance, eleven minutes before its owner."
by: "Shelf label, lost property office"
---

The machine with the two handles is longer than one thinks. Behind the wall a gallery begins, and only at its far end does one see what comes out. Oliver wanted to see it. He walked for a quarter of an hour, and there he found three pointers and a brass gauge. He hung his cap on one of the hooks of the belt to scratch his head. The belt goes round a drum at that end: on its upper side it runs from the entrance to the exit, on its lower side it runs back. The cap went round the drum and was gone.

Fifteen minutes later he was at the entrance again. The meter reader stood there and held out the cap to him. It had needed four minutes. But Oliver looked at the book. There stood the reading of the gauge at the exit, for each push of this evening, and the man had never left his place.

"I don't go there," said the meter reader. "I read it here."

But no such gauge hangs at the entrance. What does he read?

## What comes out at the end

The three pointers at the exit are called $p$, $q$ and $r$. When the handles make the push $(x,y)$, they move by

$$p=x+y,\qquad q=2y,\qquad r=x$$

Each number at the exit is a sum of multiples of the numbers at the entrance. So the machine is a linear map $T$ from the space $V$ of the pushes to the space $W$ of the places of the pointers. (This $W$ is a space of its own. The narrow room of the last tale has nothing to do with it.) The gauge at the exit hangs at $W$: it takes a place of the pointers and gives a number, so it is an element of $W^{*}$. It shows the first pointer less the third, $\psi=p-r$ (say "psi").

![Figure 1. Above, the belt carries the pushes to the exit. Below, it runs back to the entrance, now with a cap on a hook.](figs/01-en.svg)

| Push $(x,y)$ | Pointers $(p,q,r)$ | Exit gauge $p-r$ |
|---|---|---:|
| $(1,1)$ | $(2,2,1)$ | 1 |
| $(3,0)$ | $(3,0,3)$ | 0 |
| $(2,-1)$ | $(1,-2,2)$ | $-1$ |

Alice laid the first column beside the last one and began to laugh. The exit gauge shows each time what the *second handle* does. One can also calculate it. For $p$ put $x+y$, and for $r$ put $x$. Then $p-r=(x+y)-x=y$.

So the meter reader needs no legs. He looks at the right handle. A gauge at the exit, together with the machine before it, *is* a gauge at the entrance: first the machine, then the gauge, and in the end a push has become a number. One writes this new gauge $\psi\circ T$, "psi after T". The rule that takes each gauge $\psi$ at the exit to its gauge $\psi\circ T$ at the entrance is called the **dual map** of $T$. It is written $T'$ (say "T prime"):

$$T'(\psi)=\psi\circ T,\qquad T:V\to W,\qquad T':W^{*}\to V^{*}$$

Look at the arrows. $T$ takes pushes forward from $V$ to $W$. $T'$ takes gauges back from $W^{*}$ to $V^{*}$.

![Figure 2. The way of a push goes from left to right. The lower arrow is the gauge of the entrance: it does in one step what the two upper arrows do in two.](figs/02-en.svg)

## Back is not undo

Oliver had his own idea about the lower belt. "It runs back, so it undoes everything," he said. "I put a 1 on it at the exit, and at the entrance falls out the push that made it."

But which push? $(1,1)$ makes the gauge show 1, and $(3,1)$ does so too: the pointers go to $(4,2,3)$, and $4-3=1$. From the 1 nobody finds out which push it was. The lower belt brings home no push, only a question. At the exit it says "How much is $p-r$?", and at the entrance it says "How much is $y$?". For each push both have the same answer.

::: {.verse}
**Two Belts**

| The upper belt takes pushes out,
| The lower brings none back.
| It carries questions, one by one,
| Along the homeward track.
|
| A question asked about the end
| Comes in, and here it stands
| As one about the start, and asks
| For nothing but your hands.
:::

## The plate, read from the left

The machine has a plate, a matrix $A$ with one row for each pointer. The gauge $\psi=p-r$ is the row $(1\ \ 0\ \ {-1})$. In $\psi\circ T$ the row meets the plate, and this product can be done before any push is there:

$$\begin{pmatrix}1&0&-1\end{pmatrix}\begin{pmatrix}1&1\\0&2\\1&0\end{pmatrix}=\begin{pmatrix}0&1\end{pmatrix}$$

The row $(0\ \ 1)$ is the gauge $y$. The meter reader calls this "taking the gauge home", and he does it once for each gauge. After that he needs only the handles.

| Gauge at the exit | Row | Comes home as |
|---|---|---|
| $p$ | $(1\ \ 0\ \ 0)$ | $x+y$, the row $(1\ \ 1)$ |
| $q$ | $(0\ \ 1\ \ 0)$ | $2y$, the row $(0\ \ 2)$ |
| $r$ | $(0\ \ 0\ \ 1)$ | $x$, the row $(1\ \ 0)$ |
| $p-r$ | $(1\ \ 0\ \ {-1})$ | $y$, the row $(0\ \ 1)$ |

The three simplest gauges come home as the three rows of the plate. And $p-r$ comes home as the first row less the third. So $T'$ is linear itself: sums of gauges come home as sums, multiples as multiples. That means that $T'$ has a plate too. In the plate of a map the images stand as columns. So we must write the rows of $A$ as columns, and that gives the **transpose** $A^{\mathsf T}$:

$$A=\begin{pmatrix}1&1\\0&2\\1&0\end{pmatrix},\qquad A^{\mathsf T}=\begin{pmatrix}1&0&1\\1&2&0\end{pmatrix}$$

![Figure 3. The 2 in both plates is one and the same reading: how far pointer q goes when the right handle moves one notch.](figs/03-en.svg)

In a school exercise the transpose looks like a game: tip the table over, nobody knows why. Here is the reason. Each number in the plate belongs to one handle and one pointer. Whoever comes from the handles finds it in the column of the handle. Whoever comes home with a gauge finds it in the row of the pointer. This holds for each basis of $V$ and each basis of $W$, if one takes the dual bases for the gauges.

## Two machines in one row

Behind the exit stands a second machine $S$. It takes the places of the three pointers and moves two others, $s=p+q+r$ and $t=q$. At its end hangs the gauge $s-t$. What is this gauge at the handles?

One goes home step by step. First through $S$: $s-t=(p+q+r)-q=p+r$. Then through $T$: $p+r=(x+y)+x=2x+y$. For a check, one can also join the two machines first. Together they give $s=2x+3y$ and $t=2y$, and $s-t$ is again $2x+y$.

![Figure 4. The pushes pass T first and S second. The gauge comes home through S first and through T second.](figs/04-en.svg)

On the way home the last machine comes first, as with every journey. The two machines together are written $ST$, first $T$ and then $S$, and so

$$(ST)'=T'S'$$

For the plates $B$ of $S$ and $A$ of $T$ this is the old rule $(BA)^{\mathsf T}=A^{\mathsf T}B^{\mathsf T}$. Many people have learned it by heart. Here one sees where it comes from.

## Gauges that come home as nothing

Not each gauge brings something home. Take $2p-q-2r$. At the entrance it is $2(x+y)-2y-2x=0$, a gauge nailed at 0. The gauge itself is quite healthy. If somebody moves the third pointer alone by hand, to $(0,0,1)$, it shows $-2$. But no push does that. The pointers have three dimensions, and two handles reach only a plane of them, the image of $T$.

![Figure 5. The places which the pushes reach form a plane. The gauge 2p − q − 2r shows 0 on the whole plane. The place (0, 0, 1) lies outside, and there it shows −2.](figs/05-en.svg)

A gauge comes home as 0 exactly when it shows 0 at all places which the pushes can reach. We know this list from the last tale. It is the annihilator of a room, and the room is the image:

$$\ker T'=(\operatorname{im}T)^0$$

So one can see from the entrance whether something is out of reach at the exit. If the pushes reach all of $W$, only the nailed gauge comes home as 0. If they miss a place, there is a gauge that shows 0 on the image and not at this place, and it comes home as 0. In short: $T$ is onto exactly when $T'$ loses nothing.

## The area under a slope

The machine may also work on polynomials. $D$ takes the height $h$ of a road, a polynomial of degree 2 at most, and gives its steepness, the derivative. For the road $h=t^2+3t$ the steepness is $2t+3$.

At the exit hangs a gauge that measures an area, the area under the steepness from $t=0$ to $t=1$. The steepness climbs there in a straight line from 3 to 5. The area is as large as that of a rectangle with the middle height 4, so it is 4. What is this gauge at the entrance, for the road itself? Take $h=at^2+bt+c$. The steepness $2at+b$ goes from $b$ to $2a+b$, the middle height is $a+b$, and that is $h(1)-h(0)$. The gauge "area" comes home as the gauge "height at the end less height at the start".

![Figure 6. Left: the road climbs from 0 to 4. Right: the area under its steepness is 4.](figs/06-en.svg)

It holds not only for these roads. It is the fundamental theorem of calculus, and here it is a sentence about a gauge on its way home.

## A thousand handles

A program that learns has a great many handles, and at its end one gauge that says how wrong the answer was. Which handles should be turned, and how far? One could try each handle alone. Or one takes the gauge home once, and its row at the entrance has a number for each handle. For $\psi$ the row was $(0\ \ 1)$: one notch more at the right handle changes the reading by 1, and the left handle changes nothing. In the same way the numbers of the long row say how strongly each handle acts on the error, and in which direction. So one turns every handle a little against its number, and a handle with a large number more than the others.

Let two plates with 1,000 rows and 1,000 columns stand between the handles and the gauge. A row times such a plate costs a million multiplications, a plate times a plate costs a thousand million.

| Order of work | Multiplications |
|---|---:|
| gauge through $B$, then through $A$ | 2,000,000 |
| first $BA$, then the gauge | 1,001,000,000 |

The steps of a real program are not linear. But for very small turns of the handles each step behaves almost like a linear map, and it is these maps that the gauge passes on its way home. The method is called back-propagation. Large language models are trained with it.

## The road so far

![Figure 7. From a cap on the lower belt to a map that goes the other way.](figs/07-en.svg)

Oliver now sends everything back that he does not want to carry. The lost property office has asked him to write his name in his gloves.

::: {.verse}
**Lost Property**

| One cap, one glove, one wooden spoon
| Came back beneath the floor.
| The pushes that went out at noon
| Are not behind this door.
:::

The plate of a machine hangs in a hole in the wall, so that one can see it from both sides. Oliver counted in front of the wall how many of its columns say something new. The meter reader stood behind the wall and counted the rows, the gauges that come home. They had not agreed on anything. Do they find the same number?

## The mathematical secret

> **Dual map.** Let $T:V\to W$ be a linear map between vector spaces over $F$. Its dual map is $T':W^{*}\to V^{*}$ with $T'(\psi)=\psi\circ T$. It is linear.
>
> **Matrix.** If $V$ and $W$ have finite dimension and $T$ has the matrix $A$ in a basis of $V$ and a basis of $W$, then $T'$ has the matrix $A^{\mathsf T}$ in the two dual bases.
>
> **Two maps.** For $T:U\to V$ and $S:V\to W$ one has $(ST)'=T'S'$. If $T$ is an isomorphism, so is $T'$, and $(T^{-1})'=(T')^{-1}$.
>
> **What is lost.** In every dimension, $\ker T'=(\operatorname{im}T)^0$. So $T$ is onto exactly when $\ker T'=\{0\}$.

Read $\psi\circ T$ from right to left: first $T$, then $\psi$. The dash in $T'$ has nothing to do with a derivative. Many books write $T^{*}$ or $T^{t}$ for the dual map. In this volume the star is kept for another map in Chapter 8.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dual map $T'$ | The exit gauge, read at the handles | To answer a question about the end at the start |
| Back is not undo | A question comes home, no push | Not to take $T'$ for the inverse of $T$ |
| Transpose | One number, found from two sides | To take gauges home by calculation |
| $(ST)'=T'S'$ | Home through the last room first | To go back through many steps |
| $\ker T'=(\operatorname{im}T)^0$ | $2p-q-2r$ comes home as 0 | To see what no push can reach |
| Back-propagation | One trip home for a thousand handles | To train programs that learn |

## Think about it

1. A machine makes $(2x-y,\ x+3y)$ from $(x,y)$, and its exit gauge shows the sum of both numbers. What is this gauge at the entrance? Check it with the push $(1,1)$.
2. The matrix $A$ has 3 rows and 5 columns. How many handles and how many pointers has the machine? How long is a row at the exit, and how long is it when it comes home?
3. A machine makes $(x+y,\ 2x+2y)$ from $(x,y)$. Find a gauge at the exit that is not nailed but comes home as 0. What does it say about the machine?

::: {.answers}
**Answers.** 1. $(2x-y)+(x+3y)=3x+2y$. For $(1,1)$ the machine gives $(1,4)$ with the sum 5, and $3+2=5$. 2. It has 5 handles and 3 pointers. A row at the exit has 3 numbers, and at the entrance it has 5. 3. Twice the first pointer less the second one: $2(x+y)-(2x+2y)=0$. So the machine is not onto. It reaches only places whose second number is twice the first.
:::

## History notes

**An afternoon in a park.** Who first had the idea of taking a gauge home through a long calculation is hard to say, because several people had it. The Finn Seppo Linnainmaa told that it came to him in 1970, on a sunny afternoon in a park in Copenhagen. He wanted to know how the small rounding errors of a computer add up in a result, so each step of the calculation was one of his handles. The mathematician Andreas Griewank, who collected such stories, reports that Gerardi Ostrowski had used the same idea some five years earlier in chemical engineering. Neither of them was thinking of programs that learn.

*Source: Andreas Griewank, "Who Invented the Reverse Mode of Differentiation?", Documenta Mathematica, Extra Volume ISMP, 2012.*

**The transposed table.** In 1858 Arthur Cayley wrote a long paper about matrices, and in it one finds the "transposed matrix". One sentence there says that a matrix joined with its transposed matrix gives a symmetrical matrix, one that stays the same when it is tipped over. The short noun "transpose" is much younger. The historical dictionaries give 1937 for it, in an algebra book by A. A. Albert, with a sentence that sounds like a riddle: every square matrix is similar to its transpose. For Cayley the word named a table with its rows and columns exchanged. That such a table belongs to a map of its own, between spaces of functionals, is a later way of seeing it.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter T.*
