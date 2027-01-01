---
title: One Set-up for the Whole Box
form: 2
quote: "They gave us one box, one lid and one label, and then they were surprised that we wanted one opinion."
by: "Three castings, to the customs officer"
---

The tin had TEA written on it, but when the turner held it upside down, only the smell came out, and three leaves.

He made his count. One clamping costs one mug of tea, for it takes as long as the mug, and he had never got the one without the other. There was one mug left, and it was full. In the box there were three castings.

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix},\quad B=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad C=\begin{pmatrix}5&3\\3&5\end{pmatrix}$$

All three are symmetric, so by the spectral theorem each has a good set-up, rods at right angles on lines that it keeps. Whether it is the same set-up for all, the theorem does not say.

## One cross for three

Alice tried it with chalk before anybody touched the lathe. A push $(1,1)$ becomes $(3,3)$ in the first machine, $(1,1)$ in the second and $(8,8)$ in the third. And the push $(1,-1)$, at a right angle to it, stays on its line in all three as well.

| Rod | Number of $A$ | Number of $B$ | Number of $C$ |
|---|---:|---:|---:|
| along (1, 1) | 3 | 1 | 8 |
| along (1, −1) | 1 | −1 | 2 |

![Figure 1. One pair of rods for three machines. The blue arrow is (1, 1) and the orange one (1, −1). For example, "A: 3" is the place to which A brings (1, 1), three times as far out.](figs/01-en.svg)

The turner clamped once, exchanged only the castings, and drank slowly. The tea was flat three times.

"It works because all of them have the mark," said Oliver. There was still room in the box, and he put a fourth casting into it, with a mark as well.

$$D=\begin{pmatrix}1&0\\0&3\end{pmatrix}$$

It keeps the lines of the two old dials. But on these rods it made $(1,3)$ out of $(1,1)$, and that is not on the line. The tea got rings at once. The rods stood at a right angle, but that is only half of what the tea tests: the machine must also keep each rod, and $D$ keeps neither of these two. The turner saved the tea by drinking it.

## Chalk is cheaper than tea

Now there was no tea left, and they had to know before the clamping whether machines go together. Let two machines have a set-up in common, for example $A$ and $C$. Then on each rod they only multiply by a number. First by $3$ and then by $8$, or first by $8$ and then by $3$: the push becomes $24$ times as long both ways. If this is so on each rod, it is so for each push, since each push is a sum of pieces on the rods. So for machines with a common set-up the order in which one uses them does not matter.

This can be tested on the old dials, without any rods.

| Two machines, push (1, 0) | The first one first | The other one first |
|---|---|---|
| $A$ and $B$ | (2, 1), then (1, 2) | (0, 1), then (1, 2) |
| $A$ and $C$ | (2, 1), then (13, 11) | (5, 3), then (13, 11) |
| $B$ and $C$ | (0, 1), then (3, 5) | (5, 3), then (3, 5) |
| $B$ and $D$ | (0, 1), then (0, 3) | (1, 0), then (0, 1) |

![Figure 2. The machine B exchanges the two dials, and D makes the second number three times as large. The order matters.](figs/02-en.svg)

In the last line the ends are different. So $B$ and $D$ have no set-up in common, and nobody has to look for one. For the first three pairs the push $(0,1)$ gives equal ends as well, and then it is so for all pushes. Two machines for which the order does not matter are said to **commute**.

::: {.verse}
**The Fourth Casting**

| I have the mark, I have my rods,
|     I run as smooth as cream.
| They put me in, against all odds,
|     To make a perfect team.
|
| The three stood slanting in a row,
|     And I stood straight and plain.
| We tried it once; the tea said no,
|     And I went home again.
|
| Now I am good, and they are good,
|     And nobody's to blame.
| But change our order, and you would
|     Not find the end the same.
:::

## The other way round

So a common set-up gives the free order. Does the free order also give a common set-up? Oliver found two castings with three dials that seemed to say no.

$$E=\begin{pmatrix}3&0&0\\0&3&0\\0&0&1\end{pmatrix},\qquad F=\begin{pmatrix}0&1&0\\1&0&0\\0&0&5\end{pmatrix}$$

They commute: whether $F$ exchanges the first two numbers before they become three times as large or after it, is all the same. Oliver put the rods for $E$ on the three dials, which is right, and laid $F$ on the same rods. But $F$ sends $(1,0,0)$ to $(0,1,0)$, clean off its rod.

"They fit on paper," he said, "but not on the lathe."

Alice asked why he had chosen these three rods. The machine $E$ makes each push $(a,b,0)$ three times as long, whatever $a$ and $b$ are. The whole plane of the first two dials is its room for the number $3$. Professor Abel calls such a room the **eigenspace** for the number $3$: all pushes that the machine multiplies by $3$, together with the vector $0$. In this room all rods suit $E$, and Oliver had taken the first two that he saw.

And $F$ never leads out of this room. It makes $(b,a,0)$ out of $(a,b,0)$. This has a reason that one can read off from the free order. If $E$ makes the push $\mathbf v$ three times as long, then

$$E(F\mathbf v)=F(E\mathbf v)=F(3\mathbf v)=3\,F\mathbf v.$$

So $E$ also makes $F\mathbf v$ three times as long, and $F\mathbf v$ is in the room again. Therefore one may close the door and look for the lines of $F$ inside. They are $(1,1,0)$, with the number $1$, and $(1,-1,0)$, with the number $-1$. The third rod stays on $(0,0,1)$, and now the set-up is right for both.

![Figure 3. The room of E for the number 3, seen from above. Each pair of rods suits E here, but only the blue pair suits F as well.](figs/03-en.svg)

It goes like this for each box of marked machines in which any two commute. There are three steps.

First one takes a machine that has more than one number. It divides the space into its rooms, one for each number, and by the spectral theorem the rooms stand at right angles to each other. The rooms of $E$ are the plane for $3$ and the line of $(0,0,1)$ for $1$.

Then one looks at the other machines. By the calculation above they keep these rooms, so on rods that lie in the rooms their plates fall apart into blocks. The plate of $F$ has the block $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ for the plane and the block $5$ for the line. Each block has the mark again. For plates made of blocks are multiplied block by block, and if the whole machine commutes with its partner, each block commutes with its own partner.

So in each room there is again a box of marked machines that commute, but with fewer dials, and one begins again with the first step. If all machines in a room only multiply by numbers, any rods at right angles will do there. As there are fewer dials each time, this must end, however many machines are in the box.

## One look for all

The turner wanted to know if one could spare even the going from room to room. Alice let two machines run at the same time and added their answers.

$$E+F=\begin{pmatrix}3&1&0\\1&3&0\\0&0&6\end{pmatrix}$$

On the common rods it has the numbers $3+1=4$, $3-1=2$ and $1+5=6$. They are all different, so the sum keeps only these three lines, and one cannot take a wrong pair of rods as Oliver did with $E$. Whoever finds the lines of the sum has the rods for both.

Oliver took the difference of $A$ and $B$, because it has smaller numbers. It was $\begin{pmatrix}2&0\\0&2\end{pmatrix}$. He clamped it in all directions, and each time it ran smoothly. So it could not tell him which rods were right for $A$ and $B$. On the first line the numbers $3$ and $1$ have the difference $2$, and on the second line $1$ and $-1$ have it too, and so the two lines had been mixed into a plane.

![Figure 4. The numbers of E + cF on the three common rods. Where two lines cross, the mixture hides something. That happens for c = 0, 1/3 and 1/2.](figs/04-en.svg)

Such bad mixtures are rare. Let us add not $F$ itself but $c$ times $F$, where $c$ is any real number. In the mixture $E+cF$ the three numbers are $3+c$, $3-c$ and $1+5c$, and two of them are equal only for $c=0$, $c=\frac13$ and $c=\frac12$. All other values of $c$ are good. It is like this for any two such machines: as $c$ changes, each number moves along a straight line, and two different straight lines meet at most once.

## A hundred plates and three leaves

Then the big crate came, from a maker of merry-go-rounds. It held a hundred plates for four stools in a ring, and in all of them each stool was treated like the others. For example each stool gets its own number and twice the number of the next one.

$$R=\begin{pmatrix}1&2&0&0\\0&1&2&0\\0&0&1&2\\2&0&0&1\end{pmatrix}$$

The turner looked at the empty tin. But Alice saw that all hundred were made from one movement, the step by one stool. Two steps are this part used twice, and three steps used three times. Uses of one and the same machine commute, and so do their sums. So one set-up is enough for the crate, and the rods are those of the step alone. If it multiplies each number by $z$, then after four stools one is back again, and $z^4=1$. So $z$ is $1$, $-1$, $i$ or $-i$.

![Figure 5. The four rods for four stools. From each stool to the next the number is multiplied by z.](figs/05-en.svg)

| Rod | The step gives | $R$ gives |
|---|---:|---:|
| (1, 1, 1, 1) | $1$ | $1+2=3$ |
| (1, −1, 1, −1) | $-1$ | $1-2=-1$ |
| (1, i, −1, −i) | $i$ | $1+2i$ |
| (1, −i, −1, i) | $-i$ | $1-2i$ |

The rods stand at right angles too. For the last two the ruler conjugates the first list and gives $1\cdot1+(-i)(-i)+(-1)(-1)+i\cdot i=1-1+1-1=0$, and the other pairs are checked in the same way.

The turner clamped once and turned a hundred plates. For this he had put the three leaves into hot water.

## The road so far

![Figure 6. Why the free order is enough.](figs/06-en.svg)

At the bottom of the crate lay an order for one more casting. It should make $(1,1)$ nine times as long and leave $(1,-1)$ alone. The turner shook his head. A stretch by nine was too much for the old belt in one go, and it would have to be done in two goes, both the same. How much does one do in half of a stretch by nine?

## The mathematical secret

> **Commuting normal operators:** let $V$ be a complex inner product space of finite dimension and $\mathcal F$ a set of normal operators on $V$. There is one orthonormal basis of vectors that are eigenvectors of all operators in $\mathcal F$ if and only if $ST=TS$ for each two of them. For self-adjoint operators this is also true over the real numbers.
>
> **The room is kept:** if $ST=TS$ and $S\mathbf v=\lambda\mathbf v$, then $S(T\mathbf v)=\lambda\,T\mathbf v$. So $T$ maps each eigenspace of $S$ into itself.
>
> **Sum and product:** if two normal operators commute, their sum and their product are normal.
>
> **Mixtures:** let $S$ and $T$ be commuting self-adjoint operators. For all real $c$ but finitely many, each eigenvector of $S+cT$ is an eigenvector of both $S$ and $T$.
>
> **Circulant matrices:** a matrix in which each row is the row above, moved one place to the right in a ring, is $c_0I+c_1P+c_2P^2+\dots$ with the step $P$. All circulant matrices of one size have the common eigenvectors $(1,z,z^2,\dots,z^{n-1})$ with $z^n=1$, and there the eigenvalue is $c_0+c_1z+\dots+c_{n-1}z^{n-1}$.

How to read the signs: $\mathcal F$ is the box, and it may contain infinitely many operators. $\lambda$ is an eigenvalue of $S$. Sum and product of two commuting normal operators have only diagonal numbers on the common rods, and so they are normal by the spectral theorem. In the step $P$ each stool gets the number of the next one. Without the word normal the first statement is false: $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ commutes with itself and has no basis of eigenvectors at all. The two parts of a normal operator $T=A+iB$, with $A$ and $B$ self-adjoint, commute, so one good mixture $A+cB$ is enough to find the axes of $T$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Common rods give a free order | 3 times 8 is 8 times 3 | Test with chalk, before any clamping |
| A free order keeps the rooms | F stays in the plane of E | Look for the common rods inside the rooms |
| Equal numbers leave a choice | Oliver took the first two rods | Do not decide too early |
| One mixture shows all | E + F with 4, 2 and 6 | One look instead of many |
| Everything is made from one step | Four stools and a hundred plates | One set-up for all of them |

## Think about it

1. Do $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ and $A$ commute? If yes, find common rods and the numbers.
2. The sum of $A$ and $B$ has the numbers $4$ and $0$. Why are its lines good for both, although one of the numbers is $0$?
3. In the ring of four stools, each stool gets the sum of its two neighbours. Which numbers does this machine have on the four rods? In which plane has one a free choice?

::: {.answers}
**Answers.** 1. Yes, in both orders the product is $\begin{pmatrix}3&3\\3&3\end{pmatrix}$. The rods are $(1,1)$ and $(1,-1)$, each divided by $\sqrt2$. The first plate has the numbers $2$ and $0$, and $A$ has $3$ and $1$. 2. What counts is only that the numbers are different, and $0$ is a number like the others. 3. The neighbours are one step and three steps away, so the number is $z+z^3$. That is $2$, $-2$, $0$ and $0$. In the plane of the last two rods the machine sends all pushes to the vector $0$, so there one may also take the real rods $(1,0,-1,0)$ and $(0,1,0,-1)$.
:::

## History notes

**Each bolt with its own nut.** James Nasmyth, who worked for the engineer Henry Maudslay as a young man, wrote about the time before him. There was no system for the threads of screws. Every bolt and nut was "a speciality in itself", and neither had "any community with its neighbours". So bolts and nuts had to be marked as belonging to each other, and if they were mixed, this "led to endless trouble and expense". Maudslay made his own taps and dies with great care, kept them in drawers near his bench, a place for each one, and cut screws with them by one system. Nasmyth called it almost a revolution.

*Source: James Nasmyth, "James Nasmyth, Engineer: An Autobiography", chapter on his time with Maudslay. Project Gutenberg, text 476.*
