---
title: The Arrow That Would Not Turn
form: 2
quote: "According to the map this is the bakery. The ducks see it differently."
by: "Oliver, in the pond"
---

The town council had asked for a map that would never tear, so the printer printed one on rubber. Then he hung it up to dry by its top right corner, went away for the winter, and forgot it. All winter the map hung there and thought about nothing, and its own weight pulled it longer and longer from corner to corner. In spring they laid it on a table in Professor Abel's factory, the red brick shed at the end of the lane. It was three times as long from corner to corner as it had been, and the rubber was too old to go back.

Oliver did not know this. He wanted buns. Under the map was printed "One inch is one street", so he laid his ruler on the rubber. From the town hall to the bakery it was two inches east and one inch north. He walked two streets east and one street north, and looked up. He was standing in the duck pond.

Nobody should be met in such trousers, so he decided to go home by train. By his ruler the station was three streets east and three streets north. He set out to the north-east, and came to the station after one third of the way.

Now this was odd. The map was wrong about the bakery, wrong about the post office and very wrong about the pond. It was wrong about the station too, but only about the distance. The direction was perfectly right. How can a map that is stretched out of shape still be right about one street? And is there any other street like it?

## What the winter did to the arrows

Alice put the true map beside the rubber one. On both maps she drew an arrow from the town hall to each place and measured it with the same ruler. An arrow is written with two numbers, the inches to the east and the inches to the north. South counts as minus.

![Figure 1. The true map and the rubber map, at the same scale. The dotted squares are one inch wide on both, because Oliver's ruler did not stretch. The square town has become a long diamond.](figs/01-en.svg)

| Place | True arrow | Arrow on the rubber map | What happened |
|---|---:|---:|---|
| Bakery | (1, 0) | (2, 1) | It turned |
| Post office | (0, 1) | (1, 2) | It turned |
| Duck pond | (2, 1) | (5, 4) | It turned |
| Station | (1, 1) | (3, 3) | 3 times as long, same direction |
| Old bridge | (1, −1) | (1, −1) | Nothing at all |

There was the reason for the wet trousers. The rubber bakery was at $(2,1)$, and in the true town that is the place of the pond.

The rubber had stretched evenly, so the first two lines of the table decide all the others. A place that is $x$ inches east and $y$ inches north goes to $x$ times $(2,1)$ plus $y$ times $(1,2)$. Written as a **matrix**, a table whose columns say where $(1,0)$ and $(0,1)$ land (see tale 3.1), it looks like this:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x+y\\x+2y\end{pmatrix}$$

Alice called the winter a machine: you put in the true arrow $\mathbf v$, and the rubber arrow $A\mathbf v$ comes out.

::: {.verse}
**The Boy Who Trusted Rubber**

| He had a map, he had a hat,
|     He had a bag for bread,
| And all he got in place of that
|     Was pondweed on his head.
|
| "The baker's shop," he told a drake,
|     "Is written here, you see."
| The drake replied, "There's some mistake.
|     There's no one here but me."
|
| "Then not one street," the boy complained,
|     "On all this map is true!"
| "There's one," the dripping drake explained.
|     "The station's. Off with you!"
:::

## An arrow that keeps to its line

The pull went from corner to corner, and that is why most streets turned. Take the way to the pond. It runs partly along the pull and partly across it. The part along the pull became three times as long, and the part across stayed as it was, because this rubber grew longer without growing thinner. When one part of an arrow grows and the other does not, the arrow leans over towards the part that grows.

The street to the station has no part across. It runs straight along the pull, so there is nothing to make it lean. The street to the bridge has no part along the pull. It was not touched.

![Figure 2. Each true arrow is dashed, and its rubber arrow is orange. Three of them lean towards the pull. Two stay on their own lines.](figs/02-en.svg)

An arrow like the last two is called an **eigenvector** of the machine. After the machine it lies on the same line as before, and only its length has been multiplied by a number. This number is called the **eigenvalue** and is written $\lambda$, the Greek letter lambda:

$$A\mathbf v=\lambda\mathbf v$$

The left side is a machine with four numbers at work. The right side is one multiplication. For this one arrow they do the same thing. For the station $\lambda=3$, and for the bridge $\lambda=1$. "Eigen" is a German word that means "own", so these are the machine's own arrows.

To test an arrow you need not measure any angle. Put it through the machine once, and see whether both entries were multiplied by the same number. For the pond, $(2,1)$ went to $(5,4)$. The first entry became $2.5$ times as large and the second $4$ times, so the way to the pond is not an eigenvector. If an entry is $0$, it must stay $0$, because every multiple of $0$ is $0$, and then the other entry gives the factor. The bakery fails here: $(1,0)$ went to $(2,1)$, and its $0$ became $1$.

Oliver went round the whole circle to look for more. He put in arrow after arrow, all of the same length.

![Figure 3. Twelve arrows of the same length, before and after. The circle becomes a long ellipse, and only the arrows on the two dashed lines keep their line.](figs/03-en.svg)

Every other arrow has some part along the pull and some part across, so it turned a little. This machine has two such lines and no more.

## What the number says

The number $\lambda$ tells you what happens to life in that street. If $\lambda$ is greater than $1$, everything in it moves farther out. If $\lambda=1$, nobody notices anything. If $\lambda$ is between $0$ and $1$, the street gets shorter. The other two cases are less polite. If $\lambda=0$, the whole street is squashed into the town hall. If $\lambda$ is negative, each house lands on the opposite side of the town hall. Such an arrow points backwards, but it is still on its own line, so we count it as an eigenvector.

![Figure 4. One arrow and six eigenvalues. The blue arrow goes in, and the orange one comes out on the same line.](figs/04-en.svg)

Oliver had more good arrows than he thought. The station is at $(1,1)$, but there is also a hatter at $(2,2)$, and he went to $(6,6)$, three times as far out. A machine of this kind treats a long arrow and a short one alike: if $\mathbf v$ is made $c$ times as long before the machine, the result is $c$ times as long after it. The reason is in the formula: if $x$ and $y$ are both $c$ times as large, then so are $2x+y$ and $x+2y$.

$$A(c\mathbf v)=c\,A\mathbf v=c\lambda\mathbf v=\lambda(c\mathbf v)$$

So every multiple of an eigenvector, except the one with $0$, is an eigenvector with the same $\lambda$, and one good arrow gives us its whole street.

![Figure 5. The street to the station. Every house in it has the same eigenvalue 3, also the houses on the other side of the town hall.](figs/05-en.svg)

There is one arrow that we must send away, and it is the arrow of length zero. A man who never leaves the town hall finds every map correct, and for the same reason he can tell you nothing about maps. For the zero vector $A\mathbf 0=\lambda\mathbf 0$ is true with every $\lambda$ you like, so it would make every number an eigenvalue. Therefore an eigenvector must not be zero. The *number* $\lambda$, however, may well be $0$, as we saw in the squashed street.

## Do all machines have such a street?

By now Oliver was sure that every machine hides two good streets. The professor put four more machines on the table.

![Figure 6. Four machines. The dashed lines are the lines that stay. A quarter turn has none.](figs/06-en.svg)

| Machine | Lines that stay | Eigenvalues |
|---|---|---|
| Mirror in the floor | The floor, and the line straight up | 1 and −1 |
| Shadow at noon | The floor, and the line straight up | 1 and 0 |
| Sideways push of a pile of paper | The bottom edge | 1 |
| Quarter turn | None | None among the ordinary numbers |

In the mirror a pole that stands up hangs down, so its $\lambda$ is $-1$. At noon, on a day when the sun stands straight overhead, the shadow of that pole is one point, so its $\lambda$ is $0$. That machine can never be undone, because nobody can tell from one point how high the pole was. In general, a square matrix, that is, one with as many rows as columns, has the eigenvalue $0$ exactly when it has no **inverse**, no machine that undoes it (see tale 3.3). If some arrow lands on zero, where the zero arrow lands too, nobody can send both back. That nothing else spoils the way back comes out in tale 8.2.

A pile of paper that is pushed sideways keeps only its bottom edge, since every other line leans over. A quarter turn swings every arrow through a right angle, so no arrow stays on its line.

## Why anybody looks for them

When you know such an arrow, you know it in many machines at once. Suppose the rubber map is stretched a second time in the same way. The station street is made $3$ times as long, and then $3$ times as long again. In the table $A^2$ means that the machine $A$ is used twice, and $I$ is the machine that changes nothing.

| Machine | What it does to the station arrow | Its eigenvalue |
|---|---|---:|
| $A$, one winter | (1, 1) → (3, 3) | 3 |
| $A^2$, two winters | (1, 1) → (3, 3) → (9, 9) | 9 |
| $A+I$, the rubber arrow plus the true one | (1, 1) → (3, 3) + (1, 1) = (4, 4) | 4 |
| $A^{-1}$, the winter undone | (3, 3) → (1, 1) | 1/3 |

After a hundred winters the arrow is $3^{100}$ times as long, and nobody has to multiply a hundred matrices to know it. This works because the arrow stays on its line, where a machine is only a number.

Take a globe and turn it about its axle. The towns are carried round, but the arrow from the centre to the North Pole stays exactly where it is. It is an eigenvector with $\lambda=1$. So when we have the matrix of a turn in space and want to find the axle, we look for the arrow with the eigenvalue $1$.

![Figure 7. A turn of a globe. The arrow to the town moves, and the arrow along the axle has the eigenvalue 1.](figs/07-en.svg)

Engineers ask the same question about a loaded beam of concrete. In most directions a small piece of it is pulled askew by its neighbours. The directions in which it is pulled straight apart are the eigenvectors of a matrix that describes the forces there. Concrete tears easily, so steel bars should run along the strongest of these pulls.

## The road so far

![Figure 8. From an arrow to its eigenvalue.](figs/08-en.svg)

The council decided to keep the rubber map, since it was right about two streets: the one to the station and the one to the bridge. A line of small print was added in the corner:

::: {.verse}
**Small Print for a Rubber Map**

| Pull at a map: most arrows swing,
| But some just lengthen, like a string.
| One number tells you what was done:
| It's more than one, or less than one,
| Or nothing left, or facing back,
| But always on the selfsame track.
| If one holds straight, then all the rest
| Along its street will stand the test.
| A quarter turn, though, you will find,
| Leaves no such street of any kind.
:::

Alice was not content. They had found the good streets only because Oliver had been in a hurry to leave the town. A new machine has no railway station. Must we try every direction round the circle, one by one, or is there a way to make the arrows give themselves up?

## The mathematical secret

> Let $A$ be a square matrix. A vector $\mathbf v\ne\mathbf 0$ with $A\mathbf v=\lambda\mathbf v$ is an **eigenvector** of $A$, and the number $\lambda$ is its **eigenvalue**.
>
> **Multiples:** if $c\ne0$, then $c\mathbf v$ is an eigenvector with the same $\lambda$.
>
> **Zero:** the vector $\mathbf v$ must not be $\mathbf 0$. The number $\lambda$ may be $0$, and this happens exactly when $A$ has no inverse.
>
> **Related machines:** if $A\mathbf v=\lambda\mathbf v$, then $A^k\mathbf v=\lambda^k\mathbf v$ and $(A+cI)\mathbf v=(\lambda+c)\mathbf v$. If $A$ has an inverse, then $A^{-1}\mathbf v=\dfrac1\lambda\mathbf v$.

Read $A\mathbf v=\lambda\mathbf v$ aloud as "the machine $A$ does to $\mathbf v$ what the number $\lambda$ does". As before, $I$ changes nothing, and $A^k$ means that $A$ is used $k$ times. The matrix must be square, because an arrow can only be compared with its result if both have the same number of entries.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Eigenvector | The street to the station | Find a line where the machine is only a number |
| Eigenvalue | A street made 3 times as long | Say what happens on that line |
| The test | (2, 1) goes to (5, 4), and 2.5 is not 4 | Check an arrow in one pass, without measuring angles |
| Multiples | All the houses in one street | Think of lines and not of single arrows |
| The zero vector is not counted | The man who never leaves the town hall | Otherwise every number would be an eigenvalue |
| Eigenvalue 0 | The noon shadow of a pole | See that a machine cannot be undone |
| No such line | The quarter turn | Do not expect that every machine has one |

## Think about it

1. A machine makes every arrow $5$ times as long and turns none. Which arrows are eigenvectors?
2. The rubber map hangs for a second winter and is stretched again in the same way. Where is the old bridge now?
3. Oliver claims that $(1,1)$ and $(1,-1)$ are eigenvectors of $A$, so their sum $(2,0)$ is one as well. Test his claim.

::: {.answers}
**Answers.** 1. All of them except the zero vector. Each arrow stays on its line, and the eigenvalue is $5$. 2. Still at $(1,-1)$. Its eigenvalue is $1$, and $1^2=1$. 3. The machine sends $(2,0)$ to $(4,2)$, which is not on the same line. The two arrows have different eigenvalues, so one part grew more than the other and the sum leaned over.
:::

## History notes

**Smoke in a tobacco leaf.** In 1883 the English mathematician James Joseph Sylvester called these numbers the latent roots of a matrix. "Latent" means hidden, and he explained that they are latent as vapour is in water, or smoke in a tobacco leaf. In 1904 David Hilbert used the German word *Eigenwerte*, which means "own values". For many years English writers could not agree, and they wrote proper, latent, characteristic and secular values. In the end, English kept one half of the German word and translated the other half. All the names speak of the same thing: a number that is in the machine all the time, and that shows itself only when you find the right arrow.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter E, MacTutor.*
