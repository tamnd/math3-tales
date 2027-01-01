---
title: The Lever and the Crank
form: 2
quote: "We settled who was first by going through the door together. The door did not survive."
by: "Oliver, to the carpenter"
---

The second machine stood beside the first, and now two machines worked on the same mark. Oliver had the lever. The lever leaves the first two numbers alone and doubles the third. Alice had the crank. The crank changes the first two numbers over and trebles the third.

They had put a mark at $(1,0,1)$, and both had set to work. When the steam was gone, the mark stood at $(0,1,6)$.

"I was first," said Oliver.

"You were not," said Alice. "I had turned before you pulled."

Each of them was quite sure, and there was no witness except the mark. A mark cannot talk. But it has three numbers, and a good detective reads from the end what happened at the beginning. So let us question it. Who was first?

## Two stories, one end

Suppose that Oliver was first. Then the lever made $(1,0,2)$ out of $(1,0,1)$, and after that the crank made $(0,1,6)$.

Suppose that Alice was first. Then the crank made $(0,1,3)$, and the lever made $(0,1,6)$ out of it.

![Figure 1. Two ways from (1, 0, 1). One begins with the lever, the other with the crank, and they end at the same place.](figs/01-en.svg)

The two stories have the same end, and the mark cannot help. Perhaps another mark would have helped? For a mark $(x,y,z)$ the lever and then the crank give $(y,x,6z)$, and the crank and then the lever give $(y,x,6z)$ as well. No mark in the whole space can settle this quarrel.

It is different with other machines. Here are two for the plane. One pushes, it sends $(x,y)$ to $(x+y,\,y)$. The other stretches, it sends $(x,y)$ to $(x,\,2y)$. A mark at $(0,1)$ gives them away at once:

| Machines | Start | One order | The other order | Does the end tell who was first? |
|---|---|---|---|---|
| Lever and crank | $(1,0,1)$ | $(1,0,2)$, then $(0,1,6)$ | $(0,1,3)$, then $(0,1,6)$ | no |
| Push and stretch | $(0,1)$ | $(1,1)$, then $(1,2)$ | $(0,2)$, then $(2,2)$ | yes |

![Figure 2. Push and stretch. From the mark (0, 1) the two orders lead to two different places.](figs/02-en.svg)

If two machines $S$ and $T$ give the same end in both orders for every mark, they **commute**. One writes $ST=TS$. Here $ST$ means: first $T$, then $S$, because the machine next to the mark works first, as in $S(T\mathbf v)$.

::: {.verse}
**Who Was First?**

| The Left Boot said, "I went on first."
|     The Right Boot said, "Not you."
| They asked the foot, they asked the floor,
|     And neither of them knew.
|
| The Sock was silent. Well it knew
|     That nobody can say
| Which boot was first, when both are on
|     And walk the selfsame way.
|
| But if the Sock had gone on last,
|     Outside the boot, on view,
| The whole long street would stop and stare
|     And tell you who was who.
:::

## The crank keeps what belongs to the lever

From two machines that commute one also learns something about their rooms.

From now on let $S$ be the lever and $T$ the crank. Take the marks that the lever leaves alone. Their third number is 0, so they fill the floor. Now forget what the crank does, and remember only that it commutes with the lever. Where can it send a mark $\mathbf u$ of the floor?

$$S(T\mathbf u)=T(S\mathbf u)=T\mathbf u$$

The first step changes the order, and the second holds because the lever leaves $\mathbf u$ alone: $S\mathbf u=\mathbf u$. Now read only the two ends. They say that the lever leaves $T\mathbf u$ alone too, so $T\mathbf u$ lies on the floor. The crank must keep the floor, and we know it without a look at its plate.

![Figure 3. The lever leaves every mark on the floor alone. The crank may move such a mark u, but only to another mark of the floor.](figs/03-en.svg)

Nothing depends on the number 1. If the lever stretches $\mathbf u$ by $\lambda$, then $S(T\mathbf u)=T(\lambda\mathbf u)=\lambda\,T\mathbf u$, so it stretches $T\mathbf u$ by the same $\lambda$. In words: *every eigenspace of one machine is a room of the other*. The kernel is the case $\lambda=0$. The image is a room too, since $T(S\mathbf x)=S(T\mathbf x)$ is again something that comes out of $S$.

The pushing machine cannot do this. The stretching machine has the line along $(0,1)$ as an eigenspace, and the push sends $(0,1)$ to $(1,1)$, out of the line. This is one more proof that they do not commute.

## Rods that suit both

The lever is content with the three rods $(1,0,0)$, $(0,1,0)$ and $(0,0,1)$. Each of them stays on its line. Is the crank content with them as well?

It is not. It sends $(1,0,0)$ to $(0,1,0)$. An eigenvector of one machine need not be an eigenvector of the other. But the floor is a room of the crank, and so the crank is a small machine on the floor, one that changes two numbers over. In this room we may look for its lines. The mark $(1,1,0)$ stays, and $(1,-1,0)$ goes to $(-1,1,0)$. For the lever all marks of the floor are equally good, so it does not mind.

| Rod | Lever | Crank |
|---|---|---|
| $(1,1,0)$ | stretched by 1 | stretched by 1 |
| $(1,-1,0)$ | stretched by 1 | stretched by $-1$ |
| $(0,0,1)$ | stretched by 2 | stretched by 3 |

![Figure 4. The floor from above. Full arrows are rods, and dashed arrows show where the crank sends them. The rod (1, 0) goes to (0, 1), off its line. The rod (1, −1) goes to (−1, 1), on its line, and (1, 1) stays.](figs/04-en.svg)

With these rods both plates are diagonal, one with $1,1,2$ and one with $1,-1,3$. And now one *sees* why the order does not matter. Each rod is only multiplied, once by one number and once by another, and numbers may be multiplied in any order.

## One set of cupboards

Does this way of searching always succeed? Let us repeat it with two machines $S$ and $T$ that commute, and allow complex numbers. $S$ has an eigenvalue, so it has an eigenspace. $T$ keeps this room, and as a machine in the room it has an eigenvector there. That rod suits both. So over $\mathbb C$, in a space of finite size, two commuting machines always have a common eigenvector.

Now one goes on as in tale 4.5. Close the common line. Two smaller machines are left, and they move whole slats. They commute again: a mark $\mathbf v$ goes to one and the same place $ST\mathbf v=TS\mathbf v$ in both orders, so its slat goes to one and the same slat. Therefore the smaller machines have a common line too. Close it, and go on. At the end there is *one* set of nested cupboards for both machines. With the rods in this order both plates are triangular.

Can one always put the cupboards side by side? No, and the reason is simple: perhaps one of the machines does not allow it even when it is alone. The push and the double push, with the rows $1\ 2$ and $0\ 1$, commute, since both orders give the triple push. But each of them has only one line.

If each machine alone has enough eigenvectors for a basis, however, then there is a basis that suits both. Only one point needs care. We know that $T$ has enough eigenvectors in the whole space. Has it enough of them *in the room*, an eigenspace of $S$?

Try it on the floor first. The mark $\mathbf u=(1,0,0)$ is the sum of two parts that the crank stretches by 1 and by $-1$: $(\frac12,\frac12,0)$ and $(\frac12,-\frac12,0)$. Both parts lie on the floor as well. This is no accident. Let $\mathbf u=\mathbf x_1+\mathbf x_2$ be any mark of the room, and let $T$ stretch the two parts by different numbers $\mu_1$ and $\mu_2$. Then $T\mathbf u-\mu_2\mathbf u=(\mu_1-\mu_2)\mathbf x_1$. The left side lies in the room, so $\mathbf x_1$ lies in it as well, and then $\mathbf x_2$ too. With more than two parts one removes them one after the other. So the eigenvectors of $T$ in the room are enough for the whole room. One takes such rods in every eigenspace of $S$, and together they suit both machines.

![Figure 5. Three pairs of machines and the cupboards that they share. The second pair and the third share the same nested set, but only the second pair commutes.](figs/05-en.svg)

A warning about the third pair. Push and stretch share the line along $(1,0)$, and around it the whole plane. That is a complete nested set. With the ordinary rods both plates are triangular, one with the rows $1\ 1$ and $0\ 1$, the other with the rows $1\ 0$ and $0\ 2$. And yet they do not commute. So two machines that commute share a nested set, but two machines that share a nested set need not commute. A whole basis of common eigenvectors is enough, because then each rod is only multiplied.

## The road so far

![Figure 6. What follows from ST = TS.](figs/06-en.svg)

Dunmirra listened to both, looked at the mark, and had a brass plate made for the wall between the two machines: *Any order.* That ended the quarrel about the lever and the crank. The quarrel about who should be first through the door to supper lasted longer, and the carpenter sent a bill for it. At table Oliver took a slice of buttered toast, gave it a quarter turn, and flipped it over. Then he did the same with another slice, but flipped first. He looked at the two slices for a long time. Did they lie in the same way?

## The mathematical secret

> **Rooms.** Let $S$ and $T$ be operators on $V$ with $ST=TS$. Then $\ker S$, $\operatorname{im}S$ and every eigenspace of $S$ are invariant under $T$.
>
> **A common line and a common flag.** Let $ST=TS$ and $1\le\dim V<\infty$, and let the characteristic polynomials of $S$ and $T$ be products of factors $x-\lambda$ over $F$. Over $\mathbb C$ this is always so. Then $S$ and $T$ have a common eigenvector, and one basis makes the matrices of both upper triangular.
>
> **A common basis of eigenvectors.** Let $S$ and $T$ be any two *diagonalizable* operators on a finite-dimensional space. There is a basis of eigenvectors of both if and only if $ST=TS$.

$ST$ is the product: first $T$, then $S$. The first statement needs no condition on the dimension or the field. All of it holds also for a whole family of operators, if every two of them commute. We take this on trust here, and the handbook treats it in an exercise.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Commute | No mark can tell who was first | To allow any order |
| Eigenspaces as rooms | The crank keeps the floor of the lever | To find rooms of $T$ with the help of $S$ |
| Common eigenvector | Search inside the eigenspace | The first cupboard for two machines |
| Common flag | One set of nested cupboards | Two triangular plates at once |
| Common basis of eigenvectors | Every rod is only multiplied | Two diagonal plates at once |
| A shared flag is not enough | Push and stretch share the line of $(1,0)$ and the plane | To avoid a wrong conclusion |

## Think about it

1. Which plates with two rows commute with the stretching machine, whose rows are $1\ 0$ and $0\ 2$? Use its eigenspaces.
2. The plates with the rows $0\ 1$, $1\ 0$ and with the rows $3\ 5$, $5\ 3$ commute. Find two rods that suit both, and the four eigenvalues.
3. Oliver says: "If $S$ and $T$ commute, every eigenvector of $S$ is one of $T$." Find a counterexample in this tale. When is he right about an eigenvector?

::: {.answers}
**Answers.** 1. A machine that commutes must keep the lines along $(1,0)$ and $(0,1)$. So its plate is diagonal, with the rows $a\ 0$ and $0\ d$, and every such plate commutes. 2. $(1,1)$ and $(1,-1)$. The first plate has the eigenvalues 1 and $-1$ on them, the second 8 and $-2$. 3. $(1,0,0)$ is an eigenvector of the lever but not of the crank. He is right if this eigenspace of $S$ is only a line. Then $T$ keeps this line, and its vectors other than $\mathbf 0$ are eigenvectors of $T$.
:::

## History notes

**An officer finds the word.** François-Joseph Servois was ordained a priest at Besançon, but in 1793 he left the Church for the army. Later he taught mathematics at schools for artillery officers. In a paper of 1814 about operators he needed names for two properties, and he introduced *commutative* and *distributive*, in French. He also gave a pair that does not commute. To multiply by a number and then take the sine is not the same as to take the sine and then multiply.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)"; J. J. O'Connor and E. F. Robertson, "François-Joseph Servois", MacTutor, University of St Andrews.*

**Arrays from Göttingen.** In 1925 Werner Heisenberg calculated with quantities for which the order of a product matters. He did not think of them as matrices. Max Born and Pascual Jordan in Göttingen recognised what they were, and the three wrote a paper on them together, which appeared in 1926. In this theory every quantity that one can measure belongs to an operator. The operators of the position and the momentum of a particle do not commute, and no state of the particle gives exact values to both at once.

*Source: J. J. O'Connor and E. F. Robertson, "Werner Karl Heisenberg" and "Max Born", MacTutor, University of St Andrews.*
