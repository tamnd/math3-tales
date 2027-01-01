---
title: Small Machines on a Shelf
form: 2
quote: "I did not fall over it. I was counting machines, and this one came sooner than I expected."
by: "Professor Abel, from the floor of the passage"
---

May one add machines? Behind the humming door there were many of them, on a shelf and on a workbench, and none was larger than a bread bin. Each had a funnel with two holes on top and three little drawers at the bottom. One put two numbers into the holes, the machine hummed, and then the drawers slid out, with a number in each.

Alice took two from the workbench and called them $S$ and $T$. She put the pair $(1,2)$ into $S$, and the drawers said 1, 4, 6. She put the same pair into $T$, and the drawers said 2, 1 and $-1$. Each machine carried a plate on its back, a table with three rows and two columns:

$$S=\begin{pmatrix}1&0\\2&1\\0&3\end{pmatrix},\qquad T=\begin{pmatrix}0&1\\1&0\\1&-1\end{pmatrix}$$

The first column is the answer to $(1,0)$ and the second is the answer to $(0,1)$. The machines are linear, as in A1: the answer to a sum is the sum of the answers, and a multiple goes in and comes out as the same multiple. So the answer to $(1,2)$ is the first column and twice the second, and the drawers are right.

![Figure 1. The shelf of the small machines. Five of them have been tidied away. The sixth stands in the passage.](figs/01-en.svg)

Forsolk was not at ease with this shelf. Lists can be put together, and recipes too, but a machine is no heap of anything. It *does* something. What should it mean to add one doing to another? And yet a customer had ordered "these two together". In case it was allowed, he had thought about the number for the door as well. The machines swallow pairs, which makes 2, and they give triples, which makes 3. So he had chalked a small 5 on the wood.

Can machines be added, and if they can, is it a 5?

## One pair for two machines

Alice put $S$ and $T$ side by side. Whatever pair came, she gave it to both. Then she poured the drawers together, first to first, second to second and third to third: $(1,4,6)+(2,1,-1)=(3,5,5)$. In the end she turned a crate over the two machines, so that only the holes and the drawers could be seen. From outside it was one machine.

![Figure 2. The same pair goes into both machines, and their answers are added. Whoever sees only the crate sees one machine, S + T.](figs/02-en.svg)

This machine is $S+T$. And $3S$ is the machine that first does what $S$ does and then triples each drawer. In signs, for each pair $v$ and each number $c$:

$$(S+T)v=Sv+Tv,\qquad (cS)v=c(Sv)$$

Is the machine under the crate still linear? If $u+v$ goes in, then $Su+Sv$ and $Tu+Tv$ come out and are added, and in a sum one may change the places. So the same comes out as for $u$ and for $v$ alone, added. Multiples go the same way. And the plate of $S+T$ is the sum of the two plates, place by place, for its columns are again the answers to $(1,0)$ and $(0,1)$.

| Pair | $S$ | $T$ | $S+T$ |
|---|---|---|---|
| $(1,0)$ | $(1,2,0)$ | $(0,1,1)$ | $(1,3,1)$ |
| $(0,1)$ | $(0,1,3)$ | $(1,0,-1)$ | $(1,1,2)$ |
| $(1,2)$ | $(1,4,6)$ | $(2,1,-1)$ | $(3,5,5)$ |

Now somebody had to read out the card with the eight rules, and it was Oliver. But this time it went fast. Two machines are equal if they give the same answer to each pair. The answers are triples, and triples have obeyed the card since tale 1.2. So $(S+T)v=Sv+Tv=Tv+Sv=(T+S)v$, and the first rule holds for machines because it holds for triples. The other seven go in the same way. For rule 5 one looks at $2(S+T)$: its answer to $v$ is $2(Sv+Tv)=2Sv+2Tv$, and that is the answer of $2S+2T$. There is even a machine $\mathbf 0$. It hums like the others, and its drawers always say 0, 0, 0. Forsolk had sent it for repair four times.

So the linear machines that lead from a space $V$ to a space $W$ are vectors themselves, on a shelf of their own. This space is called $\operatorname{Hom}(V,W)$. The three letters are short for "homomorphism", which is a long word for a map that keeps sums and multiples.

## Two answers and all the others

On the workbench lay an order that nobody had been able to fill for three weeks. Wanted was a machine with only one drawer. To $(1,0)$ it should answer 2, to $(0,1)$ it should answer 5, and to $(1,1)$ it should answer 6.

::: {.verse}
**An Order for the Workshop**

| "Two for the first, five for the next,
|     For both together six."
| The smiths were up all night, perplexed,
|     With all their tools and tricks.
|
| They filed the wheels, they bent the tin,
|     They hoped for help from heaven.
| But put the two together in,
|     And what comes out is seven.
:::

The third wish was one too many. Since $(1,1)=(1,0)+(0,1)$, a linear machine has no choice and must answer $2+5$. The same goes for each other pair: to $(3,2)$ it answers $3\cdot2+2\cdot5=16$, whether anybody has asked for it or not.

![Figure 3. Two answers are chosen, 2 and 5. All the others follow from them. At (1, 1) there is a 7.](figs/03-en.svg)

But the first two wishes were free. Instead of 2 and 5 one could have ordered any two numbers, and there would have been a machine for them. This holds for each basis $v_1,\dots,v_n$ of each space $V$. Choose any answers $w_1,\dots,w_n$ you like in $W$. Each $v$ is a combination $a_1v_1+\dots+a_nv_n$ in exactly one way, so the answer can only be $a_1w_1+\dots+a_nw_n$. And this rule really gives a linear machine, because the amounts of a sum are the sums of the amounts. So **a linear machine knows nothing but its answers on a basis, and these one may choose at will**.

## The one in the passage

Now for the number on the door. Forsolk had already laid out a basis on the shelf. It was a row of small machines, and on the plate of each there was a single 1 and otherwise 0. He had put five of them on the shelf, as $2+3$ demands. There was a sixth one of the same kind left over. It had no place in the count, and so it stood in the passage, where by now everybody had fallen over it, the professor twice.

Oliver rubbed his shin. "It is six," he said. "One for each place on the plate." Alice had some practice with Oliver's numbers, and she began to look for the mistake. She looked for some time. She did not find it, for there was none, but on the way she found the reason.

![Figure 4. The six small machines and their plates. The orange line shows which hole leads to which drawer. The machine at the bottom right is the one from the passage.](figs/04-en.svg)

The small machine $E_{ij}$ takes the number from hole $j$ and puts it into drawer $i$. The other hole it ignores, and the other drawers stay at 0. If one mixes the six, with any amounts, each amount stands alone in its own place on the plate. So each plate can be mixed, and in exactly one way: the amounts are its entries. For instance,

$$S=1E_{11}+2E_{21}+1E_{22}+3E_{32}.$$

Without the one from the passage, $E_{32}$, this does not work. Whatever one mixes from the other five, the number from the second hole never gets to the third drawer, and $S$ wants three times $E_{32}$. So the six are a basis, and 5 is too few.

Why is it a product and not a sum? A machine is fixed by its answers to the 2 members of a basis of $V$, and each answer needs 3 numbers. That makes three numbers, twice:

$$\dim\operatorname{Hom}(V,W)=\dim V\cdot\dim W=2\cdot3=6$$

There is a shelf for the 5 too. It belongs on a shelf with slips on which a pair *and* a triple are written, one behind the other. But a machine is not a pair with a triple. For each hole it has something to say about each drawer.

Where there are two microphones and three loudspeakers, such a machine stands on a table and has six knobs. The singer sings into microphone 1, the trumpet blows into microphone 2. The knob in row $i$ and column $j$ says how much of microphone $j$ is to be heard from loudspeaker $i$. Sound engineers call this a matrix mixer. Who turns only one knob up to 1 has a small machine $E_{ij}$, and each other setting is a mixture of these six.

![Figure 5. The machine S as a matrix mixer. Loudspeaker 3 gets three times as much of the trumpet as loudspeaker 2, and nothing of the singer.](figs/05-en.svg)

A machine whose answers lie in the same space as the things that go in, for example pairs in and pairs out, is called an **operator** on this space. On the clock with two hours a knob has only the settings 0 and 1. An operator on pairs has $2\cdot2=4$ knobs there, and so there are exactly $2^4=16$ operators.

## Too few small ones

The professor had just fallen over the sixth machine again. He stayed on the floor, and from there he asked what happens if the basis of $V$ has no end. Take machines that swallow a recipe and have one drawer. A basis of the recipes is $1,x,x^2,x^3$ and so on, and a machine may answer to these whatever it likes. So each endless list of numbers is a machine, and each machine is an endless list.

| Machine | $1$ | $x$ | $x^2$ | $x^3$ | and so on |
|---|---|---|---|---|---|
| small machine $E_2$ | 0 | 0 | 1 | 0 | only zeros |
| put 0 for $x$ | 1 | 0 | 0 | 0 | only zeros |
| put 1 for $x$ | 1 | 1 | 1 | 1 | only ones |
| slope of the graph at $x=1$ | 0 | 1 | 2 | 3 | 4, 5, 6, ... |

The small machine $E_k$ answers 1 to $x^k$ and 0 to all other powers. There is one for each jar. But from finitely many of them one gets only lists that end in zeros. To put 1 for $x$ is about the simplest thing that one can do with a recipe, and already this machine cannot be mixed. Oliver knew the list 1, 1, 1 and so on. He had carried 43 jars for it.

![Figure 6. The machine "put 1 for x" answers 1 to each power. Each mixture of small machines answers 0 from some place on.](figs/06-en.svg)

So if the basis of $V$ is endless, the small machines are not a basis any more, and our count with the product does not work.

## The road so far

![Figure 7. The road of this tale. The sixth machine is now on the shelf.](figs/07-en.svg)

::: {.verse}
**Six on the Door**

| Each small one knows one thing to do:
|     One hole and then one drawer.
| With three such drawers and holes but two
|     It's six upon the door.
|
| Take some of each, or more, or none,
|     And add them as you please:
| Of all such machines there is not one
|     That is not mixed from these.
:::

Oliver was allowed to paint the 6 on the door himself, and he took his time over it. On the way back he passed a door that he had passed in the morning. In the morning a card with a 2 had hung there. Now it was a 1, and nobody had carried anything out. Can a space shrink over lunch?

## The mathematical secret

> Let $V$ and $W$ be vector spaces over the same field $F$.
>
> **Linear map:** a map $T\colon V\to W$ with $T(u+v)=Tu+Tv$ and $T(cv)=c(Tv)$.
>
> **Operator** on $V$: a linear map $T\colon V\to V$.
>
> **The space $\operatorname{Hom}(V,W)$:** all linear maps from $V$ to $W$, with $(S+T)v=Sv+Tv$ and $(cT)v=c(Tv)$. It is a vector space over $F$.
>
> **Theorem.** If $v_1,\dots,v_n$ is a basis of $V$ and $w_1,\dots,w_n$ are any vectors of $W$, then there is exactly one linear map $T$ with $Tv_j=w_j$ for all $j$. The same holds for an infinite basis, with one $w$ for each member.
>
> **Dimension:** if $V$ and $W$ are finite-dimensional, then $\dim\operatorname{Hom}(V,W)=\dim V\cdot\dim W$. If $w_1,\dots,w_m$ is a basis of $W$, then the maps $E_{ij}$ are a basis, with $E_{ij}v_j=w_i$ and $E_{ij}v_k=\mathbf 0$ for $k\ne j$.
>
> **Warning:** $\operatorname{Hom}(F[x],F)$ is a copy of the space of all endless lists, and there the maps with a single 1 are not a basis.

How to read the signs: $T\colon V\to W$ says where the machine takes its things from and where it puts them. In $E_{ij}$ the first number is the row, where something comes out, and the second is the column, where it went in. $F[x]$ is the space of all polynomials, which are called recipes in the store.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $S+T$ | Two machines under one crate | To calculate with machines as with lists |
| $\operatorname{Hom}(V,W)$ | The humming shelf | To treat all machines from $V$ to $W$ as one space |
| Free on a basis | 2 and 5 may be ordered, 6 may not | To make a machine from a few answers |
| $E_{ij}$ | One hole, one drawer | To take a machine apart into its entries |
| $\dim V\cdot\dim W$ | Six knobs for two microphones and three loudspeakers | To know how many numbers a machine needs |

## Think about it

1. A linear machine with one drawer answers 3 to $(1,1)$ and 1 to $(1,-1)$. Is there such a machine for the usual numbers, and what does it answer to $(1,0)$ and to $(0,1)$?
2. Of the 16 operators on pairs over the clock with two hours, how many can be undone?
3. Dials 7 and 8 of Number Eight work with the operator $T=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}$. Let $I$ be the operator that changes nothing. Why must $I,T,T^2,T^3,T^4$ be dependent? Show that already $I+T+T^2=\mathbf 0$.

::: {.answers}
**Answers.** 1. Yes. $(1,1)$ and $(1,-1)$ are a basis, and so the two answers may be chosen. Since $(1,0)$ is half of the sum of both, the answer is $\tfrac12(3+1)=2$. Since $(0,1)$ is half of the difference, the answer is $\tfrac12(3-1)=1$. 2. An operator can be undone if its two columns are a basis. For the first column there are 3 choices, all but $(0,0)$. The second must be neither $(0,0)$ nor the first, which leaves 2. So there are $3\cdot2=6$. 3. The operators on pairs are a space of dimension $2\cdot2=4$, and five vectors in it are never independent. We have $T^2=\begin{pmatrix}-1&1\\-1&0\end{pmatrix}$, and if one adds $T$ and $I$ to it, each place becomes 0.
:::

## History notes

**A letter for a whole table.** In 1867 Edmond Laguerre wrote a letter to Charles Hermite about calculating with linear systems. He took the table of the coefficients of such a system and wrote for it one single capital letter. Then he explained how to add, subtract and multiply these letters. He wanted to bring together things that had looked different until then, such as the complex numbers and the quaternions of Hamilton. Whoever writes $S+T$ for two tables with six numbers each does what stood in this letter.

**No pictures, please.** Olga Taussky-Todd, born in Austria, worked from 1943 to 1946 on the theory of flight at the National Physical Laboratory near London. There, she said, she learned a lot of matrix theory, and later it became the field for which she is best known. She had firm ideas about how one writes mathematics. One of her students reported that pictures were not allowed. For the size of a matrix he had to write "n-by-n" with words between the letters, and he and his own students still do so. This tale has broken the first rule seven times.

*Source: J. J. O'Connor and E. F. Robertson, "Abstract linear spaces" and "Olga Taussky-Todd", MacTutor, University of St Andrews.*
