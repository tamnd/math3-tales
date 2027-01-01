---
title: Up before Down
form: 2
quote: "I do not complain about the noise. I complain about the word silence, which I have read eleven times since midnight."
by: "The neighbour from the floor below, page two of his letter"
---

The guarantee was printed on strong paper, with a seal and a border of small stairs. "At each beat nine tenths remain," it said, "and a tenth is gone. So there will be silence." The neighbour from the floor below had framed it. Now he brought it back up, frame and all, and a sheet with his own notes.

His is a stair with two steps and the number $0.9$, and it hangs just under his ceiling. In the evening Edmund puts a $1$ on the top step, and then the machine runs through the night. What reaches step 1 can be heard in the neighbour's bedroom. He had written it down beat for beat: $1$, $1.8$, $2.43$. "Nine tenths of what?" he asked.

Edmund had weighed the $0.9$ twice, and it was right. Who has made the mistake, the stair or the paper?

![Figure 1. The stair hangs over the bedroom. What arrives on step 1 is heard below.](figs/01-en.svg)

## What the neighbour heard

Oliver knew at once who it was: the neighbour. "If you take away a tenth each time, it gets less each time," he said. "That is arithmetic. He must have counted in his sleep."

So they let the machine run slowly. The plate of the stair is

$$J=\begin{pmatrix}0.9&1\\0&0.9\end{pmatrix},\qquad (x,\ y)\ \text{becomes}\ (0.9x+y,\ 0.9y).$$

Here $x$ lies on step 1 and $y$ on step 2. The start is $(0,1)$. After one beat there is $(1,\ 0.9)$. After two beats there is $0.9+0.9=1.8$ on step 1, and $0.81$ on step 2. After three there is $1.62+0.81=2.43$ on step 1. The neighbour had been awake.

Oliver's sum is right for each step alone. What lies on a step does lose a tenth at each beat. But step 1 also gets something from above, at each beat, as long as anything is left on step 2. In the first night hours more comes in than goes out.

| Beats | On step 1 | On step 2 |
|---:|---:|---:|
| 1 | $1$ | $0.9$ |
| 2 | $1.8$ | $0.81$ |
| 5 | $3.28$ | $0.59$ |
| 9 | $3.87$ | $0.39$ |
| 10 | $3.87$ | $0.35$ |
| 20 | $2.70$ | $0.12$ |
| 35 | $0.97$ | $0.03$ |
| 50 | $0.29$ | $0.01$ |

Numbers with two digits after the point are rounded from the third line on. The noise grows up to nine beats, stays for one beat where it is, and then goes down. Only after 35 beats is it quieter than it was at the first. So the guarantee and the neighbour are both right. There will be silence, but first it gets worse.

![Figure 2. The noise on step 1, beat by beat. It rises to almost four times the first value. After 35 beats it is below the dashed line, at which it began.](figs/02-en.svg)

## One fall, and many beats for it

Alice wanted to know the number for beat 9 without going through the eight before it. She followed the $1$ from the top step. To be on step 1 in the end, it must fall exactly once. At which beat does it fall? It can be the first, the second, or any other up to the last. In all the other beats it stays where it is and is cut down to nine tenths.

After four beats, for example, there are four ways, one for each beat at which the fall can happen. In each way there are three other beats, and so the factor $0.9^3=0.729$. Together this is $4\cdot0.729=2.916$.

![Figure 3. The four ways to be on step 1 after four beats. Each row has one fall and three times the factor 0.9.](figs/03-en.svg)

After $m$ beats there are $m$ ways, and in each of them $m-1$ beats cost the factor $0.9$. So on step 1 there is

$$m\cdot0.9^{\,m-1}.$$

Two things pull in this product. The number of ways grows, and the factor shrinks. Who wins? Go from $m$ beats to $m+1$. The noise is multiplied by

$$0.9\cdot\frac{m+1}{m}.$$

For $m=1$ that is $1.8$. For $m=9$ it is $0.9\cdot\frac{10}{9}=1$, and this is why the beats 9 and 10 sound the same. After that it is less than $1$. From $m=18$ on it is at most $0.95$, so from there on each beat takes away at least a twentieth of what was there. This brings it below each bound, however small.

::: {.verse}
**From the Floor Below**

| One beat: one. I turned to sleep.
| Nine beats: nearly four.
| Then I started counting sheep,
| And I heard them snore.
|
| Thirty-five: the worst is done.
| Fifty: hardly there.
| Ninety: not a sound, not one.
| Now I miss the stair.
:::

## More steps, more noise

"Then I shall sell him one with three steps," said Edmund. "It has more wood."

Let us see first. On three steps the $1$ must fall twice before it is on step 1. From $m$ beats one has to choose the two for the falls. We write the number of choices $\binom m2$, and it is $\frac{m(m-1)}2$. The other $m-2$ beats each cost $0.9$. So step 1 has $\binom m2\cdot0.9^{m-2}$. With 19 beats this is $171\cdot0.9^{17}$, about $28.5$. That is more than seven times as much as with two steps, and only after 78 beats is it below $1$.

![Figure 4. The noise with two steps (blue) and with three steps (orange), both with the number 0.9. Both end in silence.](figs/04-en.svg)

For each block the same count holds. The entry $j$ places to the right of the diagonal tells how much comes down from a step to the one that lies $j$ steps lower. For that the push must fall $j$ times, and one chooses $j$ beats out of $m$. So with any number $\lambda$ in place of $0.9$:

$$J_3(\lambda)^m=\begin{pmatrix}\lambda^m&m\lambda^{m-1}&\binom m2\lambda^{m-2}\\0&\lambda^m&m\lambda^{m-1}\\0&0&\lambda^m\end{pmatrix}$$

If $m$ is smaller than $j$, there is no way to choose, and the entry is $0$.

Now we can judge a whole machine, whatever basis it is written in. Its Jordan form is a set of stairs, and each stair goes its own way. If all eigenvalues have $|\lambda|<1$, then the powers of $\lambda$ win on each stair, as they did for $0.9$. The counts $m$ and $\binom m2$ and all the others grow, but more and more slowly for their size. From beat 100 to beat 101 the number $m$ gains only a hundredth, and the power of $0.9$ still loses a tenth. So everything goes to $0$. In A1, Chapter 9, this could only be shown for machines with a whole basis of eigenvectors. With the stairs it holds for all.

And if one eigenvalue has $|\lambda|\geq1$? Then its eigenvector is multiplied by $\lambda$ at each beat and does not go to $0$.

## Exactly one

Between silence and uproar there is the number $1$. Here it is not enough to know the eigenvalue. A single step with the number $1$ keeps what it has, for ever. On a stair with two steps the corner is $m\cdot1^{m-1}=m$, so it shows $1,2,3,4$ and never stops growing. For $-1$ it is $1,-2,3,-4$.

| $\lvert\lambda\rvert$ | Single step | Stair with two or more steps |
|---|---|---|
| less than $1$ | goes to $0$, less at each beat | goes to $0$, but it can grow first |
| exactly $1$ | keeps its size | grows without end |
| more than $1$ | grows without end | grows without end |

The table is for a push that fills the top step. If a stair with the number $1$ has something only on its lowest step, nothing falls, and nothing grows.

![Figure 5. Two stairs with the number 1, each with a 1 on its top step at the start. Above, a single step: it keeps its 1. Below, a stair with two steps: step 1 gets one more at each beat.](figs/05-en.svg)

The neighbour asked what the stair with the number $1$ costs. He wanted to be sure that he would never get it.

Some machines do not beat but run without a break, like the professor's old clock in A1, Chapter 9. There one does not count beats but measures the time $t$, and in place of the powers stands the matrix exponential $e^{tJ}$. Again a push must fall once to come from step 2 to step 1. It can do so at any moment between $0$ and $t$, and these moments fill the length $t$. Before the fall and after it the push shrinks in the same way, and together that is the factor $e^{\lambda t}$. So the corner is $t\,e^{\lambda t}$. For $\lambda=-0.1$ it rises until $t=10$, where it is about $3.68$, and then falls to $0$. For silence one now needs that the real part of each $\lambda$ is negative.

Edmund took the guarantee out of its frame. He crossed nothing out. He only wrote three words in front of the last sentence, "In the end", and then, because he is honest, he wrapped up the stair carpet of the Thursday show and sent it down with it. It went by post and arrived two weeks later, on the roof.

## The road so far

![Figure 6. The road so far.](figs/06-en.svg)

That was the last stair in the catalogue. Alice took one of them home with her, a small one with three steps, and put it on the kitchen table. There were coins there, a few books and a bag of beans, and nobody was using them. What can one find out about a machine with things like these?

## The mathematical secret

> **Powers of a block.** For $m\geq0$ the entry of $J_k(\lambda)^m$ that lies $j$ places to the right of the diagonal is $\binom mj\lambda^{m-j}$. It is $0$ for $j>m$, and below the diagonal all entries are $0$.
>
> **Silence in the end.** For a real or complex square matrix $A$ we have $A^m\to0$ if and only if each complex eigenvalue has $|\lambda|<1$.
>
> **The border.** If all $|\lambda|\leq1$, then the powers of $A$ stay bounded if and only if all blocks for the $\lambda$ with $|\lambda|=1$ have size $1$.
>
> **Without beats.** The entry of $e^{tJ_k(\lambda)}$ that lies $j$ places to the right of the diagonal is $e^{\lambda t}\,t^j/j!$. We have $e^{tA}\to0$ for large $t$ if and only if each complex eigenvalue has a negative real part.

$\binom mj$ is the number of ways to choose $j$ beats out of $m$. The arrow in $A^m\to0$ says that each entry comes as near to $0$ as you like and stays there. Bounded means that no entry ever goes beyond some fixed size. $j!$ is the product $1\cdot2\cdots j$, and $0!$ is $1$. The change of basis, $A^m=SJ^mS^{-1}$, only mixes the entries of $J^m$ with fixed numbers, so it does not alter what goes to $0$ or stays bounded.

A real matrix can have eigenvalues that are not real. The quarter turn $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ has $i$ and $-i$. To stay with real numbers, one puts a turn and stretch $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ on each step for the pair $a+bi$ and $a-bi$, and the unit matrix with two rows in place of each $1$ above the diagonal. This is the **real Jordan form**.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $m\cdot0.9^{m-1}$ | One fall, and $m$ beats at which it can happen | It says how loud step 1 is |
| $\binom mj\lambda^{m-j}$ | Choose the beats for $j$ falls | All powers of a block at once |
| All $\lvert\lambda\rvert<1$ | Up first, and then silence | The test for the long run, for each machine |
| $\lvert\lambda\rvert=1$ | A single step keeps, a stair grows | Here the sizes of the blocks decide |

## Think about it

1. A stair with two steps has the number $\frac12$, and at the start there is a $1$ on its top step. What does step 1 show after 1, 2, 3 and 4 beats?
2. Compute $J_2(2)^5$ without multiplying plates.
3. A machine has the eigenvalues $1$, $1$ and $0.5$, and its powers stay bounded. What is its Jordan form?

::: {.answers}
**Answers.**

1. $m\cdot(\frac12)^{m-1}$ gives $1$, $1$, $\frac34$ and $\frac12$. It does not grow, for already from beat 1 to beat 2 the factor is $\frac12\cdot2=1$.
2. The diagonal has $2^5=32$, and the corner has $5\cdot2^4=80$. So it is $\begin{pmatrix}32&80\\0&32\end{pmatrix}$.
3. For $1$ there are only single steps, since a stair with two steps would grow. So it is the diagonal matrix with $1$, $1$ and $0.5$.
:::

## History notes

**Louder before it is quiet.** When water flows slowly through a pipe, it flows smoothly, and when it flows fast, it becomes turbulent. For a long time one looked for the reason in the eigenvalues, and the results often did not agree with the experiments. In 1993 Lloyd Trefethen, Anne Trefethen, Satish Reddy and Tobin Driscoll wrote in the journal Science that the eigenvalues alone do not tell enough. Small disturbances of a smooth flow can grow by a factor of about 100,000, although each single eigenvector part only gets weaker. In their article this does not come from stairs but from eigenvectors that are far from standing at right angles.

*Source: L. N. Trefethen, A. E. Trefethen, S. C. Reddy and T. A. Driscoll, Science 261 (1993), pages 578 to 584, abstract.*
