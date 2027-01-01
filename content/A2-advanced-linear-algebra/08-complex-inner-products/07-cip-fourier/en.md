---
title: A Noise Taken Apart
form: 2
quote: "I am one noise. I have always been one noise. Kindly put back whatever you have on that bench."
by: "The noise in the pipes, to the ruler maker"
---

Clack, clack, clack, *clack*. Then a short rest, and again clack, clack, clack, *clack*. Oliver sat under the pipe with a pencil and wrote down how strong the strokes were: $1$, $2$, $3$, $4$. On this bench everything gets a box, and so the noise got one too, with four dials: $x=(1,2,3,4)$.

"You only wrote it down," said the ruler maker. "I want to know what it is made of."

An arrow is made of rods. With the rods $(1,0,0,0)$, $(0,1,0,0)$ and so on one only learns what Oliver had written down already: first stroke $1$, second stroke $2$. But nobody has to take these. Any four rods at right angles will do, and for something that comes again and again Alice wanted rods that come again and again themselves.

## Four rods that turn

She let a hand turn. Before the first stroke it stands at $1$, and after each stroke it turns on by the same angle. So that it is back at $1$ when the noise starts again, the four turns together must be whole rounds. This leaves four speeds: $0$, $1$, $2$ or $3$ quarter turns for each stroke. She wrote down where the hand stands at the four strokes.

| Quarter turns for each stroke | Arrow |
|---|---|
| $0$ | $w_0=(1,\ 1,\ 1,\ 1)$ |
| $1$ | $w_1=(1,\ i,\ -1,\ -i)$ |
| $2$ | $w_2=(1,\ -1,\ 1,\ -1)$ |
| $3$ | $w_3=(1,\ -i,\ -1,\ i)$ |

![Figure 1. The four arrows that turn. In each box the hand goes on from dial to dial by the same angle.](figs/01-en.svg)

Are they at right angles? The ruler mirrors the left numbers and multiplies. If the left hand turns by $j$ quarters and the right one by $k$, then $k-j$ quarters for each stroke are left over. With $q=i^{\,k-j}$ the ruler shows $1+q+q^2+q^3$. Call this sum $S$ and multiply it by $q$: each number moves on by one place, and the last one becomes $q^4=1$ and is back at the front. So $qS=S$. If $q$ is not $1$, only $S=0$ is possible.

In a picture one puts the four hands head to tail. Equal steps that always turn by the same angle, with whole rounds in all, lead back to the start. This works with any number of strokes, and not only with four.

![Figure 2. Equal steps with equal turns lead back to the start: four strokes with one quarter turn, eight strokes with one eighth and with three eighths of a turn.](figs/02-en.svg)

If $j=k$, then $q=1$, and the ruler shows $4$. So each of the four arrows has length $2$, and its half $f_k=\frac12w_k$ is a rod.

## What is in the noise

Now the ruler could work. For the rod $f_1$ it mirrors $(1,i,-1,-i)$ and shows

$$\langle f_1,x\rangle=\tfrac12\,(1-2i-3+4i)=-1+i.$$

Oliver did the other three.

| Rod | Part $X_k=\langle f_k,x\rangle$ | Square of its size |
|---|---|---|
| $f_0$ | $5$ | $25$ |
| $f_1$ | $-1+i$ | $2$ |
| $f_2$ | $-1$ | $1$ |
| $f_3$ | $-1-i$ | $2$ |

The last column adds up to $30$. And the strokes themselves? $1+4+9+16=30$. Oliver looked for the trick, but there is none. The rods stand at right angles, and then, as in 8.2, the square of the length is the sum of the squares of the parts. Nothing was lost and nothing was added. The machine that makes $(X_0,X_1,X_2,X_3)$ of $(x_0,x_1,x_2,x_3)$ is unitary, and its partner from 8.4 puts the noise together again:

$$x=X_0f_0+X_1f_1+X_2f_2+X_3f_3.$$

This change of rods is called the **discrete Fourier transform**. The last two parts of the noise need a word: $X_3$ is the mirror image of $X_1$. This is always so if the strokes are real numbers. The two hands turn in opposite directions, and in the sum the parts with $i$ cancel each other.

![Figure 3. The noise and its parts. The rods that turn by 1 and by 3 quarters belong together, and their sum is real.](figs/03-en.svg)

::: {.verse}
**The Noise Apart**

| One part stood still and was the most,
| One changed its sign each beat,
| Two turned against each other's way
| And on the line would meet.
|
| The noise lay there in four small heaps,
| And nothing fell away.
| We added up: clack, clack, clack, *clack*,
| As loud as yesterday.
:::

## One part less

What is the good of it? One can take out a part. The rod $f_2$ changes its sign at each stroke, and it gives the noise its rattle. Alice left out its part $-1$ and put the rest together. The result was

$$(1.5,\ 1.5,\ 3.5,\ 3.5).$$

Two soft strokes, two loud ones. The square of the distance from the old noise is $4\cdot\frac14=1$, exactly the square of the part that is missing. Whoever wants to send a noise and has little room keeps the large parts and drops the small ones. The squares tell beforehand what the saving costs.

![Figure 4. The noise and the noise without its smallest part. Each stroke has moved by one half.](figs/04-en.svg)

For real noises there are more strokes to measure. One second of music can have more than forty thousand numbers. With $1024$ strokes each of the $1024$ parts needs $1024$ products, which makes $1\,048\,576$. If one orders the work cleverly, about $1024\cdot10=10\,240$ are enough. The order is called the fast Fourier transform, and we take its number on trust here.

## A hum without gaps

The next pipe did not clack, it hummed, and a hum has no single strokes. Its strength is a function $f(x)$ that repeats after one full round, from $0$ to $2\pi$. For functions the ruler takes an average, as in 8.1: conjugate the first function, multiply by the second one, and take the average over the round. Rods that turn are there too. Let $e_k(x)=e^{ikx}$ be the number of size $1$ whose hand stands at the angle $kx$, that is $\cos kx+i\sin kx$. This hand makes $k$ rounds while $x$ makes one, and $k$ may be any whole number, also a negative one, for turning the other way. The average of a hand that makes whole rounds is $0$, so these rods are at right angles to each other, and now there are infinitely many of them.

The hum of the pipe was a saw: between $0$ and $2\pi$ it falls evenly, $f(x)=\frac{\pi-x}2$, and then it jumps up again. The ruler shows $0$ for $k=0$, and $c_k=-\frac i{2k}$ for all others; the integral for this is a short exercise in calculus. If the parts for $k$ and $-k$ are added, the $i$ cancels, and $\frac{\sin kx}k$ is left. The saw consists of waves:

$$\sin x+\frac{\sin2x}2+\frac{\sin3x}3+\dots$$

![Figure 5. The saw over two rounds, and the sums of its first 1, 3 and 10 waves.](figs/05-en.svg)

Each sum with finitely many waves is a projection as in 8.2, a shadow of the saw, and the best that can be made of these rods. Between the jumps the sums come as close to the saw as you like; this we believe here without proof. Next to the jump, though, they overshoot the saw by about nine percent of the jump, and more waves only make the place narrower. The computer shows it in our picture, and it can be proved.

And the squares? The squares of the parts for $k$ and $-k$ together are $\frac1{2k^2}$. The average of $f(x)^2$ is $\frac{\pi^2}{12}$, about $0.8225$. With finitely many parts one always stays below, because a shadow is never longer than its arrow.

![Figure 6. The squares of the parts of the saw, added up to k = 1, 2, 3 and so on. They stay below the dashed line and come closer and closer to it.](figs/06-en.svg)

That they reach it in the limit is Parseval's identity for infinitely many rods, and we take it on trust. Double the sums, and you have a number that nobody would look for in a humming pipe:

$$1+\frac14+\frac19+\frac1{16}+\dots=\frac{\pi^2}6.$$

## The road so far

![Figure 7. From four strokes to infinitely many waves.](figs/07-en.svg)

The ruler maker lifted the part $5$ out of the box, held it to her ear and heard nothing at all. Without its turning brothers it was only a push that never stops. She put it back, and the pipe went on with its clacking, whole as before.

::: {.verse}
**For the Ruler Maker**

| You had an arrow without length,
| A drawer that would not close.
| You mirrored what was on the left,
| And up the number rose.
|
| You planed a shadow off the rest,
| You sent machines both ways,
| And now a noise lies on the bench
| In parts, on four small trays.
:::

Before she went to sleep Alice let all the strokes of $w_1$ move up by one place, the first one to the end. She got $(i,-1,-i,1)$, and this is $i$ times $w_1$. With $w_2$ she got $-1$ times $w_2$. "Move up by one" is a machine, and all four rods are its eigenvectors! Which machines have such a set of rods, all at right angles?

## The mathematical secret

> **Fourier basis.** Let $N\ge1$ and $\omega=e^{2\pi i/N}$. The vectors
>
> $$f_k=\frac1{\sqrt N}\,(1,\omega^k,\omega^{2k},\dots,\omega^{(N-1)k}),\qquad k=0,\dots,N-1,$$
>
> form an orthonormal basis of $\mathbb C^N$.
>
> **Discrete Fourier transform.** For $x=(x_0,\dots,x_{N-1})$ it gives the coordinates
>
> $$X_k=\langle f_k,x\rangle=\frac1{\sqrt N}\sum_{j=0}^{N-1}e^{-2\pi ijk/N}x_j.$$
>
> It is unitary. So $x=\sum_kX_kf_k$ and $\sum_k|X_k|^2=\sum_j|x_j|^2$.
>
> **Functions.** With $\langle f,g\rangle=\frac1{2\pi}\int_0^{2\pi}\overline{f(x)}\,g(x)\,dx$ the functions $e^{ikx}$, for all integers $k$, are orthonormal. The numbers $c_k=\langle e^{ikx},f\rangle$ are called the Fourier coefficients of $f$, and for each $n$
>
> $$\sum_{k=-n}^{n}|c_k|^2\le\lVert f\rVert^2.$$

$\omega$ is the Greek letter omega. It is the number of size $1$ whose hand stands at one $N$-th of a full turn. For $N=4$ it is $i$. The proof that the vectors are orthonormal is the sum $S=qS$ from the story with $q=\omega^{k-j}$. The sign $\sum$ tells us to add over all the numbers written under and over it, and $\int$ divided by $2\pi$ is the average over a round. The minus sign in the exponent comes from the mirror on the left. Many computer programs leave out the factor $\frac1{\sqrt N}$ and put $\frac1N$ in the way back.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fourier basis | A hand that turns on by the same angle at each stroke | Rods for all that repeats |
| $S=qS$, so $S=0$ | Equal steps, equal turns, a closed ring | Right angles without calculating |
| Transform | The same noise, other rods | See what it is made of |
| $25+2+1+2=30$ | Nothing lost, nothing added | Know what it costs to leave out a part |
| Fourier sum | The shadow of the saw on finitely many waves | Build a function from waves |

## Think about it

1. Four equally strong strokes, $x=(1,1,1,1)$: what are the four parts?
2. One single stroke, $x=(1,0,0,0)$: what are the four parts now?
3. Six strokes, and a hand that turns by a third of a round for each stroke. What is the sum of its six positions, and why?

::: {.answers}
**Answers.** 1. $X=(2,0,0,0)$. Only the rod that stands still is in it, and $|2|^2=4$ is the sum of the squares of the strokes. 2. $X=(\frac12,\frac12,\frac12,\frac12)$. All four rods are in it equally, and $4\cdot\frac14=1$. 3. The sum is $0$. With $q=e^{2\pi i/3}$ we have $q^6=1$, so $qS=S$, and $q\ne1$. In the picture one walks twice round a triangle.
:::

## History notes

**A paper that did not convince.** On 21 December 1807 Joseph Fourier's memoir on the propagation of heat was read to the Paris Institute. Lagrange, Laplace, Monge and Lacroix were to report on it. In 1808 Lagrange and Laplace objected to the very thing that carries his name today, the expansion of functions in series of sines and cosines, and his explanations did not convince them. His book on the theory of heat appeared in 1822.

*Source: J. J. O'Connor and E. F. Robertson, "Joseph Fourier", MacTutor History of Mathematics Archive.*

**Gauss was faster.** The fast Fourier transform became known through a paper of Cooley and Tukey in 1965. But Carl Friedrich Gauss had such a method in a treatise that he wrote, as far as one can tell, in October and November 1805. He tried it on the orbit of the asteroid Pallas with twelve numbers, and remarked that the method greatly reduces the tediousness of mechanical calculations. The treatise was printed only in 1866, after his death.

*Source: M. T. Heideman, D. H. Johnson and C. S. Burrus, "Gauss and the History of the Fast Fourier Transform", IEEE ASSP Magazine, October 1984.*
