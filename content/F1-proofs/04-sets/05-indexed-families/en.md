---
title: The Shelf without an End
form: 2
quote: "Dear customer, your parcel is in the next box."
by: "Notice on every box of the shelf"
---

On Wednesday morning Alice was found at the long shelf in the corridor, at the end by the wall. She stood on tiptoe with a magnifying glass and had got to box number $1000$. "It is not the last one," she said without looking up.

The shelf was one metre long and began at the wall. On it stood boxes without a floor, one inside the other, and all of them began at the wall too. Box $1$ reached one metre along the shelf, box $2$ half a metre, box $3$ a third of a metre, and box $n$ reached $\frac1n$ of a metre. Box $40$ was $2.5$ centimetres long. Box $1000$ was as long as a grain of sand is wide, one millimetre. After it came box $1001$.

On the wall hung a sheet from Quonna: "What lies in *all* boxes is to be packed first." Oliver had already prepared a red label for it. What do you stick it on?

![Figure 1. The first boxes on the shelf. Each one begins at the wall and is shorter than the one before. Alice is looking for the last one.](figs/01-en.svg)

## Three evenings

Quonna did not think much of counting boxes before breakfast. She took down the visitors' book of the house. In it stood the guests of the last three evenings.

| Evening | Guests |
|---|---|
| Sunday | baker, postman |
| Monday | postman, piano tuner, aunt |
| Tuesday | piano tuner, aunt, gardener, chimney sweep |

Everybody who had been there on *at least one* evening was to get a farewell card. That is the union of the three sets, and it needs six cards. Everybody who had been there on *each* evening was to get a cake. That is the intersection.

Oliver looked at the book and ordered one cake. Sunday and Monday had a guest in common, he said, and Monday and Tuesday even had two. So the evenings held together like the links of a chain, and somebody had to be in all three.

Who? The postman was not there on Tuesday. The tuner and the aunt were not there on Sunday. Nobody was there each time. The cake came all the same, and it was eaten before anyone could ask further questions.

![Figure 2. Three evenings and six guests. Neighbouring evenings share guests, but no column is full.](figs/02-en.svg)

Whoever has tried to find an evening for three friends knows this. The first can come on Monday or Tuesday, the second on Tuesday or Wednesday, the third on Monday or Wednesday. Each two of them could meet. All three together cannot.

## A box for each number

Often we have many sets and want to say which one we mean. The name tag of a set is then called its **index**. When each index has its own set, we speak of a **family of sets**. In the visitors' book the index was a day: Sunday had one set of guests, Monday another. On the shelf it is a number: the family is $A_1,A_2,A_3,\ldots$, and $A_n$ holds all places that are less than $\frac1n$ metre away from the wall. For now the wall itself does not count. So $A_n=(0,\frac1n)$.

Union and intersection can now work on endlessly many boxes at once:

$$
\begin{aligned}
x\in\bigcup_{n}A_n&\iff x\text{ is in at least one }A_n\\
x\in\bigcap_{n}A_n&\iff x\text{ is in each }A_n
\end{aligned}
$$

The union is quickly found. All boxes lie inside box $1$, so together they hold just what box $1$ holds. The red label is about the intersection.

Oliver had a reason to be full of hope. There is room in every box. The first ten boxes have something in common, namely all that lies in box $10$. The first thousand have something in common, namely all that lies in box $1000$. However far you go, there is always something left. "So there is also something that is in all of them," he said.

![Figure 3. The boxes one below the other. The dashed line shows the bead at 0.3 metre: it is in three boxes, and box 4 is too short for it.](figs/03-en.svg)

## The bead moves

Professor Abel gave him a glass bead and asked him to put it there.

Oliver put it down at $0.3$ metre. Box $1$ held it, box $2$ held it, and so did box $3$ with its $0.333$ metre. Box $4$ is only $0.25$ metre long, and the bead lay outside. He pushed it nearer, to a finger's breadth from the wall, one centimetre. Now it lay in ninety-nine boxes. Box $100$ is exactly one centimetre long, and its end does not belong to it. Out again.

| The bead lies at | In the boxes | First box without it |
|---|---|---|
| $0.3$ m | $1$ to $3$ | $4$ |
| $0.01$ m | $1$ to $99$ | $100$ |
| $0.000\,001$ m | $1$ to $999\,999$ | $1\,000\,000$ |

![Figure 4. Very close to the bead at one centimetre. Box 99 still goes past it, and box 100 ends just there. At the two slashes a long piece of each box is left out.](figs/04-en.svg)

::: {.verse}
**The Bead on the Shelf**

| The bead lay on the shelf and said,
|     "I lie in one, two, three.
| But number four stops short of here
|     And has no room for me."
|
| They pushed it on, it came to rest
|     A finger from the wall.
| It lay in ninety-nine of them,
|     And still not in them all.
:::

Three beads that fail are only three examples. But one can see what happens each time. If the bead lies at the fraction $\frac pq$ of a metre, then box $q$ throws it out: this box reaches only to $\frac1q$, and $\frac1q\le\frac pq$. And for *each* place $x>0$, whether it is a fraction or not, there is a box that is too short. Take a whole number $n$ with $n>\frac1x$. Then $n\cdot x>1$, and so $x>\frac1n$. For $x=0.3$ this is $\frac1x=3.33\ldots$, so $n=4$ will do, and $\frac14$ is less than $0.3$. Why is there always such an $n$? It says that the length $x$, taken often enough, gets longer than one metre. We take that on trust here. It is called the **property of Archimedes**, and the volume about the real numbers will prove it.

So each place is thrown out by some box, and nothing lies in all of them:

$$\bigcap_{n}\left(0,\tfrac1n\right)=\varnothing$$

Quonna took the red label and put it back into the drawer.

## Where the hope was wrong

Each step of Oliver was right up to the word "so". "Each box has a bead" allows a different bead for each box. "One bead is in each box" needs one and the same bead for all of them. In Chapter 2 you saw that "for each" and "there is" must not change places, and here endlessly many boxes hang on it.

![Figure 5. On the left each box has its own bead. On the right one bead would have to lie in each box, and it fails.](figs/05-en.svg)

For the first ten boxes the hope was right, because there is a *last* box there. It lies in all the others, and what it holds, they all hold. The whole shelf has no last box. That was what Alice had been looking for with the magnifying glass.

## A nail in the wall

There was one thing after all. In the wall, just where the shelf began, there was a small brass nail. If the wall counts too, box $n$ is the interval $[0,\frac1n]$, and the nail at the place $0$ lies in each of them. What about a bead at $\frac12$? Box $2$ now holds its end, so it no longer throws this bead out. But box $3$ does, because $\frac13<\frac12$. It is the same for each place $x>0$: there is an $n$ with $\frac1n<x$, and then $x$ is outside box $n$, with or without its end. So this time the intersection is not empty:

$$\bigcap_{n}\left[0,\tfrac1n\right]=\{0\}$$

Alice held the red label over the nail. Quonna told her to leave the nail where it was. It was holding up the shelf.

![Figure 6. With the wall, the nail at 0 lies in each box. It is the only place that does.](figs/06-en.svg)

At noon a cloth had to go over the shelf against the dust. Quonna pulled it from the right towards the wall. At step $n$ a piece of $\frac1n$ metre was still open, so the cloth covered $B_n=(\frac1n,1]$. At step $1$ nothing was covered yet, at step $2$ the right half, and no step covers everything. But each place $x>0$ gets covered at *some* step, as soon as $\frac1n<x$. The union of all steps is therefore $(0,1]$. The nail is never covered.

![Figure 7. The cloth at steps 2 to 6, and at the bottom the union of all steps. The wall stays open.](figs/07-en.svg)

De Morgan's laws hold here too. Go back to the visitors' book. The milkman never came. He is outside the union, and that means outside *each* of the three sets. The postman is outside the intersection, and for that one evening is enough: he is outside *at least one* of the sets, the one for Tuesday. The "not" goes in, and the big sign turns over.

## The road so far

![Figure 8. Two old words, a box for each index, and what the shelf teaches.](figs/08-en.svg)

::: {.verse}
**Each Has One**

| Each box has got a bead inside,
|     I looked, and it is so.
| Each bead has got a box as well
|     That tells the bead to go.
|
| Each king has got a crown to wear,
|     And that is not the same
| As having one enormous crown
|     With every royal name.
|
| But let the wall itself come in,
|     And something will be there:
| The nail is at the place of nought,
|     And nought fits everywhere.
:::

Quonna wrote on the shelf: "Goes as a whole." On the stairs to the attic stood a gentleman with three hats on his head, one on top of the other. He wanted to take some of them on a journey, perhaps all, perhaps none, and he asked for one box for each possibility. How many boxes does he need?

## The mathematical secret

> Let $I$ be a set, and for each $i\in I$ let $A_i$ be a set. This is a **family of sets** with the index set $I$.
>
> **Union:** $x\in\bigcup_{i\in I}A_i$ exactly when $x\in A_i$ for at least one $i\in I$.
>
> **Intersection**, for $I\neq\varnothing$: $x\in\bigcap_{i\in I}A_i$ exactly when $x\in A_i$ for each $i\in I$.
>
> **De Morgan**, for subsets of $U$ and $I\neq\varnothing$: $\left(\bigcup A_i\right)^c=\bigcap A_i^c$ and $\left(\bigcap A_i\right)^c=\bigcup A_i^c$.
>
> **The shelf**, with $n=1,2,3,\ldots$: $\bigcap(0,\frac1n)=\varnothing$, $\bigcap[0,\frac1n]=\{0\}$, $\bigcup(\frac1n,1]=(0,1]$.

The big signs $\bigcup$ and $\bigcap$ are the small ones for many sets at once, and below them stands which indices take part. The union belongs to "there is", the intersection to "for all". Why must $I$ not be empty for the intersection? A thing is outside the intersection only if some box throws it out. With no box at all, nothing is ever thrown out, and the intersection would have to hold everything. In 4.7 you will see that no set holds everything.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\bigcup A_i$ | A card for each guest who came at least once | "In at least one" |
| $\bigcap A_i$ | The cake for nobody | "In each one" |
| $\bigcap(0,\frac1n)=\varnothing$ | The bead that is pushed on and on | Finitely many boxes are not all boxes |
| $\bigcap[0,\frac1n]=\{0\}$ | The brass nail | The end point decides |
| "Each has one" and "one for all" | Crowns for kings | Keep "for each" and "there is" in order |

## Think about it

1. For $n\in\mathbb N$ let $C_n=\{n,n+1\}$. What are $C_3\cap C_4$, the union of all $C_n$, and their intersection?
2. What are the union and the intersection of the intervals $[0,n]$ for $n=1,2,3,\ldots$?
3. A bead lies at $0.07$ metre. In how many boxes $(0,\frac1n)$ does it lie?

::: {.answers}
**Answers.** 1. $C_3\cap C_4=\{4\}$. The union is $\mathbb N$, since each $n$ is in $C_n$. The intersection is empty, for $C_0=\{0,1\}$ and $C_2=\{2,3\}$ already have nothing in common. 2. The union holds all real numbers $x\ge0$, because for each $x$ there is an $n\ge x$. The intersection is the smallest one, $[0,1]$, since it lies in all the others. 3. In $14$. It lies in box $n$ exactly when $0.07<\frac1n$, that is, when $n<\frac1{0.07}=14.28\ldots$
:::

## History notes

**The property has another father.** That one can take a length so many times that it becomes longer than any other given length is named after Archimedes. The thought is older than he is and can be traced back to Eudoxus. The name was given by the Austrian mathematician Otto Stolz in 1882, more than two thousand years later.

*Source: biography of Otto Stolz, MacTutor, University of St Andrews.*

**A number for the sand.** Archimedes liked large numbers. In his work *The Sandreckoner* he built names for numbers up to $8\cdot10^{63}$. He argued that this was enough to count the grains of sand that would fit into the universe.

*Source: biography of Archimedes, MacTutor, University of St Andrews.*
