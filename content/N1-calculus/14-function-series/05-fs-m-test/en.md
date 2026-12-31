---
title: The Budget of the Model Makers
form: 2
quote: "A museum may order without an end. It may not pay without an end."
by: "Vessolm, on the first page of her account book"
---

Vessolm the model maker had an account book with a string, so that no wind could turn its pages. On the newest page stood the order of the museum: *One hill, one metre long. Made of thin layers. Each evening one more layer. There is no last one.* The museum wanted a promise in writing that this would become a proper hill, without a jump, and it wanted the promise before the first evening.

The layers were made with combs. On the first evening Vessolm pulled a comb with one wide tooth through the plaster of a thick slab, on the second evening one with two teeth, on evening $k$ one with $k$ teeth. A comb adds no plaster. It takes plaster away in one place and piles it up beside it. So what we call a *layer* is the change that one evening makes, up in some places and down in others. At the place $x$, measured in metres, evening $k$ changes the height by

$$\frac{10}{k^2}\,\sin(2\pi kx)\ \text{centimetres}.$$

Where this is above 0, the height goes up, where it is below 0, it goes down. A sine is never more than 1 and never less than $-1$. So evening 1 changes the height nowhere by more than 10 centimetres, evening 2 by no more than 2.5, evening 3 by no more than about 1.11, and evening 10 by no more than a millimetre.

![Figure 1. What the evenings 1, 2, 3 and 4 change. The waves get finer and lower.](figs/01-en.svg)

| After evening | Height at 0.1 (cm) | at 0.25 | at 0.4 |
|---:|---:|---:|---:|
| 1 | 5.88 | 10.00 | 5.88 |
| 5 | 9.68 | 9.29 | 4.19 |
| 10 | 9.10 | 9.21 | 4.23 |
| 100 | 9.24 | 9.16 | 4.25 |

## A hill that nobody has seen

Oliver wanted to go along the board with a pin. "At each place we have an endless sum of numbers," he said. "We learned in Chapter 4 how to test such a sum. We test one place after the other, and if it works everywhere, the hill is a proper hill."

Even if he could finish with infinitely many places, it would not be enough. We have seen smooth models that settled at each place, and the plan had a cliff (Tale 14.1). For a plan without a jump the models need a common day: for each width one day from which on the gap to the plan is less than this width at all places at once. In the language of the books, the convergence must be **uniform** (Tale 14.2).

But how does one measure the gap to a plan that nobody has? All we know are the layers. So Vessolm turned the page and wrote, for each evening, only one number: the *largest* change that this evening can make anywhere on the board. The place does not go into the book. This is the **budget** of the layer.

| Evening | Budget (cm) | Budget used so far | What is still to come, all together |
|---:|---:|---:|---:|
| 1 | 10 | 10.00 | less than 10 |
| 5 | 0.4 | 14.64 | less than 2 |
| 10 | 0.1 | 15.50 | less than 1 |
| 100 | 0.001 | 16.35 | less than 0.1 |

The last column needs a reason, because infinitely many numbers are still to come. For $k\ge2$ the product $k\cdot k$ is larger than $(k-1)\cdot k$, and so

$$\frac{10}{k^2}<\frac{10}{(k-1)k}=\frac{10}{k-1}-\frac{10}k.$$

Write out the right sides from evening 6 on:

$$\Big(\frac{10}5-\frac{10}6\Big)+\Big(\frac{10}6-\frac{10}7\Big)+\Big(\frac{10}7-\frac{10}8\Big)+\cdots$$

What one bracket takes away the next one gives back. However far one adds, at most the first number remains, $\frac{10}5=2$. So after evening 5 less than 2 centimetres are still to come, and in the same way less than $\frac{10}n$ after evening $n$. The whole budget has a total.

![Figure 2. The budget of the evenings, one beside the other. After evening 5 less than 2 centimetres are still to come.](figs/02-en.svg)

## The same rest for all places

Now go to any place $x$ and look only at the changes there. Each of them is at most as large as its budget. The budget has a total. So the sum of the changes at this place converges, by the comparison test of Chapter 4. It would converge even if all of them went up. The books call this absolute convergence. This is so at each place, and therefore there is a plan.

And how far is the model of evening $n$ from this plan at the place $x$? What is missing are the later changes. All together they are at most as large as the rest of the budget, less than $\frac{10}n$ centimetres. In this number there is no $x$. The rest of the budget is the same for all places, and it goes to 0. So there is a common day: from evening 10 on the model is nowhere a centimetre or more away from the plan, from evening 100 on nowhere a millimetre. Vessolm knows this before she has touched the first comb.

This is the **test of Weierstrass**, often called the M-test. If each layer has a largest thickness, and if all these largest thicknesses together have a total, then the sum of the layers converges uniformly.

![Figure 3. The hill after evening 5 and a strip of 2 centimetres on each side. All later hills, and the plan too, stay in the strip.](figs/03-en.svg)

::: {.verse}
**The Account Book**

| One number for each comb I write,
|     The most that it can change.
| If these add up, the rest is slight,
|     However far you range.
|
| Nobody saw the hill as yet,
|     It still has far to go.
| But for each place one bound is set:
|     The rest. And that I know.
:::

## What the museum gets for it

Each layer is a sine without a jump, and a finite sum of such layers has none either. With the common day the plan has no jump (Tale 14.3). The first promise could be written.

The museum also asked for the weight, for the floor under the hill. With a common day one may weigh the plan by weighing the layers one after the other (Tale 14.4). With Vessolm's walls one metre times one centimetre weighs one kilogram. On the whole board each comb only moves plaster, so the slab stays as heavy as it was. But the floor must know how much of it goes to the left half, from 0 to 0.5. If $k$ is even, the comb has made as many piles there as hollows, all alike, and the layer adds 0. If $k$ is odd, one pile is left over. It is $\frac1{2k}$ metre wide and $\frac{10}{k^2}$ centimetres high, and its integral is $\frac{10}{\pi k^3}$ kilograms. The first of these numbers are 3.183, then 0.118, 0.025 and 0.009. All together the left half gets about 3.35 kilograms heavier, and the right half as much lighter.

![Figure 4. The left half of the hill, weighed layer by layer. Even layers add nothing.](figs/04-en.svg)

## What the budget does not pay

The museum's last question was about slopes. The slope of layer $k$ is

$$\frac{20\pi}{k}\,\cos(2\pi kx)$$

centimetres for each metre. Its largest size is about $\frac{62.8}k$. The numbers $1+\frac12+\frac13+\cdots$ have no total (Chapter 4). So the budget for the slopes is without end, and the test gives no promise. At $x=0$ all cosines are 1, and there the sum of the slopes does grow beyond every number. If Vessolm had combed only $\frac{10}{k^3}$ deep, the slopes would have the budget $\frac{62.8}{k^2}$, which has a total, and the hill would have a slope everywhere.

There are two more traps. The first is a budget that changes with the place. Take layers of thickness $x^k$ centimetres, for $k=0,1,2,\ldots$, on the board from 0 up to, but not including, 1. At each single place the layers have a total: 2 centimetres at 0.5, 10 at 0.9, 100 at 0.99. But close to the end each layer comes as near to 1 as one likes. Its budget is 1, and $1+1+1+\cdots$ has no total. On the shorter piece from 0 to 0.9 the budget of layer $k$ is $0.9^k$, and there all is well.

![Figure 5. The layers x to the power k. On the whole board each one needs the budget 1, on the piece up to 0.9 the budgets shrink. The open ring says that the end does not belong to the board.](figs/05-en.svg)

The second trap is to read the test backwards. Lay flat layers, equally thick everywhere: put on 1 centimetre, take off $\frac12$, put on $\frac13$, take off $\frac14$. The height settles (Chapter 4), and because all places are alike, there is a common day. But the budget $1+\frac12+\frac13+\cdots$ has no total. The budget counts each layer at its full size and knows nothing of layers that work against each other. So a budget without a total does not say that the hill is bad. It says nothing.

## The road so far

![Figure 6. One number for each layer. With a total the hill gets its promises, without one the test is silent.](figs/06-en.svg)

The museum signed. A week later it sent a second order, with a drawing of the layers: no waves this time, only zigzags, the first half a metre high, each following one half as high as the one before and twice as fine. Vessolm added $\frac12+\frac14+\frac18+\cdots$ in her head and wrote "no jump, I promise". Then she looked at the drawing for a long time. Would there be a single place on this hill where one could lay a ruler against it?

## The mathematical secret

> **Weierstrass M-test.** Let $u_k$ be functions on a set $D$, and let $M_k$ be numbers with $|u_k(x)|\le M_k$ for all $x$ in $D$. If $\sum M_k$ converges, then $\sum u_k(x)$ converges absolutely and uniformly on $D$.
>
> **Reason.** For $m>n$ and all $x$ in $D$: $\Big|\sum_{k=n+1}^m u_k(x)\Big|\le\sum_{k=n+1}^m M_k$. The right side does not depend on $x$, and it gets as small as one likes when $n$ is large.
>
> **What follows.** If all $u_k$ are continuous, the sum is continuous. On an interval $[a,b]$ one may integrate term by term: $\int_a^b\sum u_k=\sum\int_a^b u_k$.
>
> **For the slope.** If the $u_k$ have continuous derivatives on $[a,b]$, if $\sum u_k$ converges at one place of $[a,b]$ and $\sum u_k'$ converges uniformly on $[a,b]$, for example by the M-test, then $\big(\sum u_k\big)'=\sum u_k'$.

The function $u_k$ is layer $k$, and $M_k$ is its budget, one number for all places. The model of evening $n$ is the partial sum $u_1(x)+\cdots+u_n(x)$, and that a *series* converges uniformly means that these partial sums do. The best choice for $M_k$ is $\sup|u_k|$, but each larger number is allowed too, as long as the total stays finite. The test is a sufficient condition, not a necessary one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The budget of a layer | One number in the account book, without a place | Replace infinitely many sums by a single one |
| The rest of the budget | A strip that is equally wide everywhere | See the common day without knowing the plan |
| Layer by layer | Kilograms in a list | Integrate a sum term by term |
| Slopes have their own budget | $\frac{62.8}k$ has no total | Ask again before one takes slopes term by term |
| One number for all places | $x^k$ next to the end | Notice a budget that changes with the place |
| Enough, not necessary | On, off, on, off with flat layers | Do not call a sum bad because the test is silent |

## Think about it

1. Layer $k$ is $\frac{3}{2^k}\cos(kx)$ centimetres thick, for $k=1,2,3,\ldots$ and all $x$. What is the budget, what is its total, and does the sum have a jump anywhere?
2. After how many evenings is the hill of the museum certainly less than 0.05 centimetre away from the plan everywhere?
3. Oliver finds for each place $x$ a budget $M_k(x)$ with a finite total. May he use the test?

::: {.answers}
**Answers.** 1. The budget is $\frac3{2^k}$, because a cosine is at most 1 in size. The total is $\frac32+\frac34+\frac38+\cdots=3$. The sum converges uniformly, all layers are continuous, and so it has no jump. 2. After 200 evenings, because less than $\frac{10}{200}=0.05$ is still to come then. 3. No. The test needs one number for all places. With $M_k(x)=x^k$ on the board without its end each place has a finite total, and still there is no common day.
:::

## History notes

**A teacher far from any library.** Karl Weierstrass, whose name the test bears, taught at a school in Deutsch Krone from 1842 and in Braunsberg from 1848. Besides mathematics he had to teach physics, botany, geography, history, German, handwriting and even gymnastics. Later he spoke of the "unending dreariness and boredom" of these years, in which he had no colleague for mathematics and no library. In 1854 a paper of his in Crelle's Journal made him known at once, and the university of Königsberg gave him an honorary doctorate. In his lectures in Berlin he later developed tests for the convergence of series.

*Source: "Karl Theodor Wilhelm Weierstrass", MacTutor History of Mathematics Archive.*
