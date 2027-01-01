---
title: Start from the Top Step
form: 2
quote: "Should a step be left over at the end, it is yours. We congratulate you. Do not send it back."
by: "The leaflet Build Your Own Stair, page 11, small print"
---

The lid of the flat box promised that one needs no tools, no help and no talent. In the box lay a plate, a bag of screws and the leaflet in eleven languages. In the first ten of them the maker only explained what he does not pay for. The eleventh was Latin, so Professor Abel took the leaflet to the stove and asked not to be disturbed. Oliver began without it. He began where one begins with a house, on the ground.

An hour later he had two low steps, a full bag of screws, and no stair. Is there a step too few in the box? Or does one have to begin somewhere else?

## From the ground

The plate in the box was this one:

$$N=\begin{pmatrix}0&1&0\\0&0&0\\0&1&0\end{pmatrix},\qquad N\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}y\\0\\y\end{pmatrix}$$

Only the middle dial counts for this machine. Its number $y$ goes to the first and to the third dial, and all else is lost. After the first beat the middle dial shows $0$, so after the second beat everything is $0$. So $N^2=0$, and the machine is nilpotent, as in the last tale.

![Figure 1. One beat of the machine in the box. Read from left to right: the number y of the middle dial goes to the first and the third dial. The numbers x and z go nowhere.](figs/01-en.svg)

We also know what a stair is: a chain of vectors, each of which falls onto the one below it, and the lowest one falls to $0$. So for the lowest step Oliver looked for something that falls to $0$ at once. He had plenty to choose from, for every push with $y=0$ does so. He took $(1,0,0)$ and screwed it to the floor. Then he looked for the push that falls onto it. It would have to give $(y,0,y)=(1,0,0)$, and for that $y$ must be $1$ and $0$ at the same time. There is no such push. He took $(0,0,1)$, and that was no better.

![Figure 2. Oliver's work after an hour. Two low steps stand on the floor, and nothing falls onto either of them.](figs/02-en.svg)

"Then this machine has no stair," said Oliver, "and besides, there is a step missing." Two steps he had, and the space has three dimensions. But look at what he may choose from:

| Lowest step | What $y$ must be | Does something fall onto it? |
|---|---|---|
| $(1,0,0)$ | $1$ and $0$ | no |
| $(0,0,1)$ | $0$ and $1$ | no |
| $(2,0,3)$ | $2$ and $3$ | no |
| $(1,0,1)$ | $1$ | yes, for example $(0,1,0)$ |

All four fall to $0$, and on the ground they look alike. Only a step with two equal numbers at its ends has something above it. So the ground does not tell you where a stair can stand.

## From the top

Alice turned the matter round. She took a push that is *not* gone after one beat, and let the machine itself say what lies below:

$$(0,1,0)\ \to\ (1,0,1)\ \to\ (0,0,0)$$

That is a stair with two steps, and she had to look for one of them only. The other one was laid by the beat.

The space has three dimensions, so one step is still missing. All that falls to $0$ at once is a plane, the pushes $(x,0,z)$. One direction of it is in use, namely $(1,0,1)$. A plane has room for a second one, and there Oliver's $(1,0,0)$ came in useful. It is a single step beside the stair. Do the three hide something twice? A mixture of them is

$$a\,(1,0,1)+b\,(0,1,0)+c\,(1,0,0)=(a+c,\ b,\ a),$$

and this is $0$ only if $a$, $b$ and $c$ are all $0$. So the three steps form a basis. The plate, written in this basis, shows the set at a glance. In its columns stands what becomes of each step: the first falls to $0$, the second falls onto the first, the third falls to $0$.

$$\begin{pmatrix}0&1&0\\0&0&0\\0&0&0\end{pmatrix}$$

Now Oliver built a stair from the top too, but he took another push, $(2,1,0)$. It falls to $(1,0,1)$ and then to $0$. As the single step he used his $(0,0,1)$. This works just as well, and the plate in *his* basis is the same.

![Figure 3. Two builders, one machine. The vectors on the steps are different, but both have a stair with two steps and a single step.](figs/03-en.svg)

::: {.verse}
**Build Your Own Stair**

| Take a push that lasts for long,
| Set it high, where tops belong.
| Let it fall, and every beat
| Lays a step beneath its feet.
|
| If at last you still have space,
| Put a single step in place.
| Screws left over, one or two?
| Every builder has a few.
:::

## A large set

In a large box there may be several stairs, and if one takes the tops as one likes, two of them may fall onto the same step. One needs an order of work that cannot fail.

Edmund had one, though he did not know it. When he sends out stairs, he unscrews the top steps first, because they stick out of the box. Then the next ones, until the box can be closed.

![Figure 4. The set 4, 2 and 1. Each time the top steps (dashed) are taken off, and the stairs that are left are a smaller set. In the end one step is left, and it goes next.](figs/04-en.svg)

On a set of stairs a beat lets everything fall one step, and nothing falls onto a top step. So what can come out of the machine, the **image** of $N$, is the same set without its top steps. In tale 6.3 each stair lost a coin at the bottom. Here it loses a place at the top. That is the same beat: one coin falls out below, all others move down, and the top step is empty.

Now read this backwards. Let $N$ be any nilpotent machine on a space with $n$ dimensions, of which we do not know yet whether it has stairs. Look at its image. It is a smaller space. For if nothing were lost at the first beat, everything would come out again, nothing would be lost at the second beat either, and the machine would never be silent. The machine works inside this smaller space as well, for whatever goes in, the result lies in the image. So look at the image of the image, and go on until the space has dimension $0$. There is nothing to build there. From there we go back, one space after the other, and each time we have the stairs of the image already and add two things:

1. **Top steps.** The highest step $w$ of a stair in the image has come out of the machine. So there is a vector $u$ with $Nu=w$. Put $u$ on top of the stair. Oliver looked upwards too, but nobody had told him that his low steps had come out of the machine, and they had not.
2. **Single steps.** The lowest steps all fall to $0$. If the vectors that fall to $0$ have more dimensions than there are stairs, add single steps until these dimensions are used up.

![Figure 5. From the image to the whole space. The image has the stairs 2 and 1 (brown). Each gets a top step (orange), and two single steps (blue) fill what is left of the kernel. That makes 3 + 2 + 2 = 7 steps.](figs/05-en.svg)

Here is the whole way once, for the machine that makes $(b+d,\ c,\ 0,\ 0)$ of $(a,b,c,d)$. Two beats make $(c,0,0,0)$, and three make $0$.

| Space | What lies in it | What is added | Stairs |
|---|---|---|---|
| image of the image | $(p,0,0,0)$ | single step $(1,0,0,0)$ | 1 |
| image | $(p,q,0,0)$ | top step $(0,1,0,0)$ | 2 |
| whole space | $(a,b,c,d)$ | top step $(0,0,1,0)$, single step $(0,1,0,-1)$ | 3 and 1 |

So is it "from the top" or not? For one stair it is: take a push that lasts, and the beats lay the rest. For many stairs one begins with what lasts longest, the smallest image, because above its steps there is sure to be something. Then each round puts on the next tops.

Is the number of steps right? Let the image have $r$ dimensions and $s$ stairs. The top steps are $s$ more. What falls to $0$, the kernel, has $n-r$ dimensions, because what a map loses and what it keeps add up to $n$ (A1, Chapter 6). The $s$ lowest steps use up $s$ of them, so $n-r-s$ single steps are added:

$$r+s+(n-r-s)=n.$$

In Oliver's box it is $1+1+1=3$. And no step is a mixture of the others. Suppose that some mixture of all steps gives $0$, and let one beat pass. The lowest and the single steps are gone. Every other step now lies one step lower, on a step of the image. Two different steps never meet there, for each stair falls down along itself. And the steps of the image are independent. So the numbers in front of all these must have been $0$. What remains is a mixture of the lowest and the single steps, and we have chosen those so that they are independent. So all numbers are $0$.

So each nilpotent machine on a space of finite dimension comes apart into stairs, over any field.

## Put the stretching back

Until now everything only falls. But the machine of tale 6.2 had two doors, and behind door $2$ it doubled things. There we took the doubling away, and what was left was nilpotent: $P-2I$ takes $(0,1,0)$ to $(1,1,0)$ and this to $0$. A stair with two steps! If the doubling is put back, each step is doubled *and* falls:

$$\begin{gathered}P\,(1,1,0)=2\,(1,1,0),\\P\,(0,1,0)=2\,(0,1,0)+(1,1,0).\end{gathered}$$

In the plate the falling is a $1$ just above the main diagonal, and the stretching is a $2$ on it. One stair with $k$ steps for the number $\lambda$ gives in this way a square plate that is called the **Jordan block** $J_k(\lambda)$. With three steps, and here with two:

$$J_3(\lambda)=\begin{pmatrix}\lambda&1&0\\0&\lambda&1\\0&0&\lambda\end{pmatrix},\qquad J_2(2)=\begin{pmatrix}2&1\\0&2\end{pmatrix}$$

By tale 6.2 the generalized eigenspaces together fill the space, if the characteristic polynomial splits into factors $t-\lambda$ over the field. In each of them stand stairs, as we now know. So there is a basis in which the plate has Jordan blocks along the main diagonal and $0$ everywhere else. This is the **Jordan form** of the machine. Over the complex numbers each polynomial splits, so there each square plate has one. Over the real numbers the quarter turn has none, because it has no real eigenvalue. We have only chosen better vectors to describe the same machine.

Often one can read off the form before one has built anything. A customer had lost his plate and still knew two things about it: the characteristic polynomial $\chi=(t-1)^3(t+2)^2$ and the minimal polynomial $m=(t-1)^2(t+2)$. In tale 6.2 we saw what they tell. The exponent in $\chi$ is the dimension of the room, so it counts the steps. The exponent in $m$ says how many weighings empty the room, and that is the longest stair.

| Number | Steps in all | Longest stair | Set |
|---|---|---|---|
| $1$ | 3 | 2 | 2 and 1 |
| $-2$ | 2 | 1 | 1 and 1 |

![Figure 6. The customer's machine in its Jordan form. Each coloured square is a stair: one with two steps and one with one step for the number 1, and two single steps for the number −2.](figs/06-en.svg)

The number of stairs for $\lambda$ stands there as well. Each stair has exactly one lowest step, and the lowest steps span the eigenspace $E_\lambda$. So there are $\dim E_\lambda$ stairs, here two for each number. But the two polynomials do not always settle the matter. With four steps and a longest stair of two it could be 2 and 2, or 2 and 1 and 1.

When the lamps were lit, Professor Abel came back from the stove. He had translated the Latin. Apart from the small print it was a single sentence, and it said that one should begin with the top step.

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

Alice and Oliver took different vectors, and yet both ended with a stair of two and a single step. Was that luck? Edmund says no. He says that the set is settled before anybody opens the box, and that he can name it with a cloth over his eyes. How can one know the stairs of a machine that one does not see?

## The mathematical secret

> **Stairs always exist.** Let $N$ be nilpotent on a space $V$ of finite dimension. Then $V$ has a basis that is made of chains of $N$.
>
> **Jordan block.** $J_k(\lambda)$ is the plate of size $k\times k$ with $\lambda$ in each place of the main diagonal, $1$ directly above it, and $0$ elsewhere.
>
> **Jordan form.** Let $V\neq\{0\}$ have finite dimension, and let $\chi_T$ split into factors $t-\lambda$ over the field $F$. Then $V$ has a basis in which the plate of $T$ consists of Jordan blocks along the main diagonal. Over the complex numbers this is so for each $T$.
>
> **To read it.** For each eigenvalue $\lambda$: the sizes of its blocks add up to its multiplicity in $\chi_T$, the number of its blocks is $\dim E_\lambda$, and the largest one has the exponent of $t-\lambda$ in $m_T$ as its size.

$T$ is the machine, $\chi_T$ its characteristic and $m_T$ its minimal polynomial, and $E_\lambda$ holds the vectors $v$ with $Tv=\lambda v$. A chain is written from its lowest step to its top, and then the ones stand *above* the diagonal. Some books write it the other way round and have the ones below.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Begin at the top | The beat lays the lower steps itself | It finds a chain without guessing |
| The image of $N$ | The set without its top steps | It makes the problem smaller, until nothing is left of it |
| Jordan block $J_k(\lambda)$ | A stair on which each step is also stretched | All that a machine can do in one room is made of such pieces |
| Jordan form | Stairs side by side along the diagonal | One reads the steps in it, even if the machine is not diagonalizable |

## Think about it

1. A machine makes $(x-y,\ x-y,\ 0)$ of $(x,y,z)$. Build its stairs.
2. A machine makes $(b,0,d,0)$ of $(a,b,c,d)$. A builder takes the tops $(0,1,0,0)$ and $(1,1,0,0)$. What goes wrong, and which second top is better?
3. A plate of size 3 has the characteristic polynomial $(t-5)^3$, and its eigenspace for $5$ is a plane. What is its Jordan form?

::: {.answers}
**Answers.**

1. $(1,0,0)$ falls to $(1,1,0)$, and this falls to $0$. The vector $(0,0,1)$ falls to $0$ at once and is not a multiple of $(1,1,0)$. So there is a stair with two steps and a single step.
2. Both tops fall onto the same step $(1,0,0,0)$. So there are only three different vectors, and $(1,1,0,0)$ is the sum of the other two. Take $(0,0,0,1)$ as the second top. It falls to $(0,0,1,0)$, and there are two stairs with two steps each.
3. The plane has two dimensions, so there are two stairs, and they have three steps together. They are 2 and 1. The form has the blocks $J_2(5)$ and $J_1(5)$.
:::

## History notes

**Not over the complex numbers.** In 1870 Camille Jordan published his "Traité des substitutions et des équations algébriques", the first book about groups. On page 114 begins the section "Réduction d'une substitution linéaire à sa forme canonique", and there stands the form that has his name today. Jordan did not calculate with complex numbers there, but over a finite field, with only finitely many numbers. Karl Weierstrass had found an equivalent theorem in 1868, in another language, and Jordan appears not to have known it. All through the year 1874 Jordan and Leopold Kronecker quarrelled over the two theorems. In English the name "Jordan's canonical form" is found in 1889.

*Source: "Marie Ennemond Camille Jordan", MacTutor, University of St Andrews; Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (J)"; F. Brechenmacher, "Algebraic generality vs arithmetic generality in the controversy between C. Jordan and L. Kronecker (1874)", arXiv 0712.2566.*
