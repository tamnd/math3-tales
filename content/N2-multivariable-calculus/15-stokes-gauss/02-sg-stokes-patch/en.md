---
title: The Net on the Hoop
form: 2
quote: "I counted thirty-two meshes, and then somebody told me about the hoop."
by: "Oliver, with a net round his ears"
---

Edmund & Sons had sold it as a fishing net, with a guarantee. In nine years it has not caught one fish, since every trout in the stream swims round it. The stream warden keeps it all the same. She catches numbers with it.

The net is sewn on a flat iron hoop, one metre from the middle to the rim. A cork pulls its middle upwards, so that under water it stands over the hoop like a bell, one metre high. Eight ribs run down from the top, four round threads run across them, and the lowest round thread is the hoop itself. That makes $32$ meshes. At each mesh the warden has done what one does at a small square: she went round its threads once and counted how fast the water runs along the way. In the last tale this was called the round sum. The result stands on a label of oiled paper, and beside it is a round arrow for the way in which the water turns there.

Now the net hung by its top from the kitchen beam to dry, with the hoop at the bottom, and the warden wanted the sum of all labels for her book. Oliver put his head into the bell, where he could turn round and read comfortably. Alice put a stool on the table, climbed on it and read from above. A round arrow against the clock counted plus, and one with the clock counted minus. After ten minutes Alice had $+3.10$ and Oliver had $-3.10$.

![Figure 1. Two people count the same labels. The paper is oiled, so each round arrow can be seen from both sides.](figs/01-en.svg)

They compared. The numbers agreed, and all the signs were opposite.

| Mesh | Label | Alice, from above | Oliver, from below |
|---|---|---:|---:|
| lowest ring, first after the east rib | $0.56$, against the clock from above | $+0.56$ | $-0.56$ |
| lowest ring, first after the west rib | $0.21$, with the clock from above | $-0.21$ | $+0.21$ |
| all $32$ | | $+3.10$ | $-3.10$ |

The warden asked only on which side of the net they had had their heads. This has to be said before one counts. So one draws an arrow $\mathbf n$ that stands square on the net, on the side that has been chosen. Then the way round the hoop is fixed as well: walk on the hoop with your head on the side of $\mathbf n$, and keep the net on your left hand. The right hand shows the same thing. If the thumb points along $\mathbf n$, the curved fingers go round the right way. From here on we look from above, as Alice did.

![Figure 2. The net in space, and the same net on a flat map, seen from above. With n upwards the walk on the hoop goes against the clock.](figs/02-en.svg)

## Two walks on one thread

Oliver minded the ten minutes more than the sign. But he saw no shorter way: each label belongs to its own mesh, and if one leaves a single mesh out, something is missing.

![Figure 3. The 32 labels, rounded to hundredths. Each row is a ring of the net, and each column lies between two ribs.](figs/03-en.svg)

Look at two neighbours in the lowest ring, the first two after the east rib. They have one piece of a rib in common. When the warden went round the first mesh, she walked up along this thread, and the water gave $+0.12$, as her book says. When she went round the second mesh, she walked down along the same thread, in the same water, and it gave $-0.12$. In the two labels together this thread is not there any more.

![Figure 4. The first two meshes of the lowest ring. On the common thread the two walks go in opposite directions, and its two parts fall out.](figs/04-en.svg)

And so it is with every thread inside the net. A thread between two meshes belongs to exactly two walks, once up and once down, or once to the left and once to the right. Only the threads on the hoop have a mesh on one side and nothing on the other. So the sum of all $32$ labels is one walk round the hoop.

::: {.verse}
**The Thread Between**

| I walked along the thread at noon
|     And twelve was what I read.
| My neighbour walked it back again
|     And took off twelve instead.
|
| So every thread was walked by two,
|     And nothing had to stay.
| The hoop alone had no one there
|     To walk the other way.
:::

Then one can forget the labels and go round the hoop. To know the water there one needs its field, and at this place of the stream it is $\mathbf F=(z,x,y)$, the field of the slanting stick in the last tale: $x$ is metres to the east, $y$ to the north and $z$ up from the hoop. We can do it for all round threads at once. On the flat map let $s$ be the distance from the middle and $\theta$ the angle, counted from the east against the clock. There the net has the height $1-s^2$, and its place in space is

$$\mathbf r(s,\theta)=(s\cos\theta,\ s\sin\theta,\ 1-s^2).$$

On the round thread at $s$ one walks in the direction $(-\sin\theta,\cos\theta,0)$. The water along the walk is $s\cos^2\theta-(1-s^2)\sin\theta$. All the way round, the average of $\sin\theta$ is $0$. The average of $\cos^2\theta$ is $\frac12$, because $\cos^2\theta$ and $\sin^2\theta$ have the same average and make $1$ together. So the average of the water along the way is $\frac s2$, the way is $2\pi s$ long, and the round sum is $\pi s^2$.

| Ring of the net | Its outer thread | Its inner thread, walked back | Together |
|---|---:|---:|---:|
| top, $s$ from $0$ to $\frac14$ | $\frac1{16}\pi$ | $0$ | $\frac1{16}\pi$ |
| second, to $\frac12$ | $\frac4{16}\pi$ | $-\frac1{16}\pi$ | $\frac3{16}\pi$ |
| third, to $\frac34$ | $\frac9{16}\pi$ | $-\frac4{16}\pi$ | $\frac5{16}\pi$ |
| lowest, to $1$ | $\frac{16}{16}\pi$ | $-\frac9{16}\pi$ | $\frac7{16}\pi$ |
| all four | | | $\pi$ |

![Figure 5. Each ring is its outer walk and its inner walk back. Put together, the inner walks are gone.](figs/05-en.svg)

The hoop says $\pi$, about $3.14$, and the labels said $3.10$. The labels were rounded, each by up to half a hundredth, and $32$ such faults can make $0.16$ together. So the one walk is shorter than the counting, and here it is also more exact.

## The bell laid flat

Is the net rule only true for this net and this water? The meshes say no. In a finer and finer net, each label comes near to the curl along $\mathbf n$ times the area of the mesh, as the last tale showed. So the sum of the labels comes near to an integral over the net, the flow of the curl through it, and the sum along the hoop has stayed the same all the time.

"Comes near" can be made exact. Cut the bell open along the east rib and lay it flat, as a rectangle with $s$ to the right and $\theta$ upwards. Write $\mathbf r_s$ and $\mathbf r_\theta$ for the partial derivatives of $\mathbf r$: these are the arrows along a rib and along a round thread. Now put the water of each place on the flat rectangle as well, as the flat field $(p,q)$ with $p=\mathbf F\cdot\mathbf r_s$ and $q=\mathbf F\cdot\mathbf r_\theta$. A small step $ds$ to the right on the rectangle is the step $\mathbf r_s\,ds$ on the net, and both give $\mathbf F\cdot\mathbf r_s\,ds=p\,ds$. So a walk on the rectangle gives the same sum as the walk on the net.

![Figure 6. The bell as a rectangle. The left side is only the top point. The lower and the upper side are the same rib, walked in two directions. The hoop remains.](figs/06-en.svg)

For a flat rectangle Chapter 13 has the theorem already, Green's theorem: the walk round it is the integral of $\partial q/\partial s-\partial p/\partial\theta$ over the inside. What is this number here?

A small letter below now means a partial derivative. So $x_s$ is the derivative of $x$ by $s$, and $\mathbf r_{\theta s}$ is the derivative of $\mathbf r$ first by $\theta$ and then by $s$. Let $\mathbf F=(P,Q,R)$. Then $q=P\,x_\theta+Q\,y_\theta+R\,z_\theta$ and $p=P\,x_s+Q\,y_s+R\,z_s$. In each product either the arrow changes or the water:

$$\begin{aligned}\frac{\partial q}{\partial s}&=\mathbf F\cdot\mathbf r_{\theta s}+P_s\,x_\theta+Q_s\,y_\theta+R_s\,z_\theta,\\ \frac{\partial p}{\partial\theta}&=\mathbf F\cdot\mathbf r_{s\theta}+P_\theta\,x_s+Q_\theta\,y_s+R_\theta\,z_s.\end{aligned}$$

Subtract the second line from the first. By Chapter 6 the order of two partial derivatives does not matter if they are continuous. So the first parts are equal and fall out, and no second derivative of the net is left. In the other parts the chain rule gives $P_s=P_x\,x_s+P_y\,y_s+P_z\,z_s$, and the same for the others. The part $P_x\,x_s\,x_\theta$ stands in both lines and falls out too. Now collect what has $Q_x$ or $P_y$ in it. The first line has $Q_x\,x_s\,y_\theta$ and $P_y\,y_s\,x_\theta$, the second has $Q_x\,x_\theta\,y_s$ and $P_y\,y_\theta\,x_s$. The difference is

$$(Q_x-P_y)\,(x_s\,y_\theta-y_s\,x_\theta).$$

The first bracket is the third number of the curl. The second is the third number of the cross product $\mathbf r_s\times\mathbf r_\theta$, the arrow that stands square on the net and is as long as the area of its little mesh (Chapter 14). The other parts give the first and the second number in the same way. So

$$\frac{\partial q}{\partial s}-\frac{\partial p}{\partial\theta}=\operatorname{curl}\mathbf F\cdot(\mathbf r_s\times\mathbf r_\theta).$$

For our net the curl is $(1,1,1)$ everywhere, and $\mathbf r_s\times\mathbf r_\theta=(2s^2\cos\theta,\,2s^2\sin\theta,\,s)$. The product is $2s^2(\cos\theta+\sin\theta)+s$. All the way round, $\cos\theta$ and $\sin\theta$ give $0$, and $s$ from $0$ to $1$ gives $\frac12$. That is $2\pi\cdot\frac12=\pi$ again, and this time we have not used the hoop.

This is **Stokes's theorem**. The hoop has a sign of its own in it. If $S$ is the net, one writes $\partial S$ for its edge. So the round $\partial$ has two jobs in this chapter: before a surface or a solid it means the edge, and in a fraction it means a partial derivative.

## Where the net has no label

There is one place where the warden does not use the net. In the second pond, the one with the hole in the floor, she once laid a flat hoop round the hole, one metre from it, and stretched a flat net over it. The water there does not turn the small wheel anywhere. So each mesh got the label $0$. But the walk round the hoop gave $2\pi$, about $6.28$.

![Figure 7. The pond with the hole. Round every mesh that does not hold the hole the sum is 0. In the middle mesh the water is not given by any arrow.](figs/07-en.svg)

The missing number belongs to the mesh in the middle. There, over the hole, the field has no value, and so no curl and no honest label. A bell would not help: the field is the same at each height, so there is a whole upright line without values, and every net on this hoop is crossed by it. The theorem asks for a good field on the entire net, and not only on its hoop.

And the hoop tells only the sum. That four meshes near the south-west have negative labels, one cannot learn from the $3.14$.

## The road so far

![Figure 8. From the quarrel in the kitchen to the theorem of the hoop.](figs/08-en.svg)

Towards evening the knot at the beam gave way. The hoop now lay across the wash tub, and the net no longer stood over it. It hung down through it like a wet sock, and Euclid was sitting in it. The hoop was as round as before. Oliver looked at his page with the $32$ numbers. Is it still good for anything, if the same hoop now carries a net of quite another shape?

## The mathematical secret

> Let $\mathbf r(s,\theta)$ map a rectangle into space, with continuous second partial derivatives, and let $S$ be its image. No place of $S$ may be covered twice, except by points on the sides of the rectangle. Let $\mathbf F$ be a vector field with continuous first partial derivatives on an open region that contains all of $S$.
>
> **Stokes's theorem for one piece of net:** if the edge $\partial S$ is walked with the head on the side of $\mathbf n$ and $S$ on the left, then
> $$\oint_{\partial S}\mathbf F\cdot d\mathbf r=\iint_S\operatorname{curl}\mathbf F\cdot\mathbf n\,dS.$$
>
> The arrow $\mathbf n$ has the direction of $\mathbf r_s\times\mathbf r_\theta$, which may be $0$ only on the sides of the rectangle, and $\mathbf n\,dS$ stands for $(\mathbf r_s\times\mathbf r_\theta)\,ds\,d\theta$.
>
> A side of the rectangle that becomes one point gives $0$. Two sides that become the same thread, walked in opposite directions, fall out.

On the left the sign $\oint$ is the sum along a closed walk, and $\mathbf F\cdot d\mathbf r$ is the field along a small step times the length of the step. On the right the double sign is the sum over the net, and $\operatorname{curl}\mathbf F\cdot\mathbf n$ is the turning round a stick that stands square on it. If one chooses the other side of the net, both sides of the equation change their sign.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| First the side, then the sign | Oliver's head in the bell | Not to quarrel about plus and minus |
| Inner threads fall out | A thread walked by two neighbours | Replace $32$ labels by one walk |
| Stokes's theorem | The bell over its hoop | Change a sum over a net into a sum along its edge, and back |
| The bell laid flat | A rectangle with four sides | See why the shape of the net does no harm |
| A hole spoils it | The mesh without a label | Look for bad places on the net first |

## Think about it

1. The round thread at $s=\frac12$ is made into a hoop of its own, and the net below it is cut off. What is the sum along this hoop, and what do the labels of the two rings inside it give?
2. The field $(-y,x,0)$ of the wooden vat has the curl $(0,0,2)$. What does the walk round our hoop give? And what does one get for a flat net in the hoop?
3. In the pond with the hole one sews a net between the ring at $1$ metre and a ring at $2$ metres round the hole. The hole is not in this net. What does Stokes's theorem say about the two rings?

::: {.answers}
**Answers.** 1. The walk gives $\pi s^2=\frac\pi4$. The two rings give $\frac1{16}\pi+\frac3{16}\pi=\frac4{16}\pi$, the same. 2. On the hoop the water runs along the walk with the speed $1$, and the way is $2\pi$ long, so the sum is $2\pi$. In the flat net the curl along $\mathbf n$ is $2$ everywhere and the area is $\pi$: again $2\pi$. 3. The curl is $0$ on the whole net, so the two edges together give $0$. With the net on the left, the outer ring is walked against the clock and the inner ring with the clock. They give $2\pi-2\pi=0$.
:::

## History notes

**Question 8.** In 1854 the candidates for the Smith's Prize at Cambridge found a theorem about the edge of a surface on their examination paper. It was question 8, and George Gabriel Stokes had set it. One of the candidates was James Clerk Maxwell. Nineteen years later he used the theorem in his great book on electricity and magnetism and wrote that it had been given by Professor Stokes, in that examination, as question 8. So it got its name. But Stokes had not found it himself. William Thomson, who later became Lord Kelvin, had written it to him in a letter in July 1850.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (S)", MacTutor History of Mathematics, after M. J. Crowe, A History of Vector Analysis.*
