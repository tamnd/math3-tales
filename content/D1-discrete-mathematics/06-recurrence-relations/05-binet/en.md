---
title: Whole Numbers out of a Crooked One
form: 2
quote: "The length goes on behind the point, sir, and it does not stop. I charge for that by the digit."
by: "The stone cutter, in a letter to City Hall"
---

The stone cutter had seen many orders, but never an equation. One stone was wanted, $x$ metres long, and for the $x$ the paper said $x^2=x+1$, exactly, please. She read it twice. Then she took her longest saw and an empty box for the crumbs, and went over to the Paving Branch to find out who had written it.

It had been Oliver. The old letter from City Hall lay on the table and asked for the number of paths of a hundred metres, laid with plain short and long stones. The rule was $p_n=p_{n-1}+p_{n-2}$, there was nothing extra in it, and so one could guess a power and divide, as with the painted stones. That had given him $x^2=x+1$.

Oliver had tried all whole numbers that he liked. With 1 the left side is 1 and the right side 2. With 2 the left side is 4 and the right side 3. So the root had to lie in between, and there he had got stuck. That was when he had sent for a specialist.

## The two roots

The word root has two meanings here. A root of the equation is a solution of it, and the root of 5 is the number whose square is 5. The first is found with the help of the second. Take $x$ away on both sides, and $x^2-x$ is on the left. That is nearly the square of $x-\frac12$, which is $x^2-x+\frac14$. Only the $\frac14$ is missing, so it is added on both sides:

$$\begin{aligned}x^2-x&=1\\x^2-x+\tfrac14&=1+\tfrac14\\\bigl(x-\tfrac12\bigr)^2&=\tfrac54\end{aligned}$$

So $x-\frac12$ is $\frac{\sqrt5}2$ or $-\frac{\sqrt5}2$. The larger solution is called $\varphi$ and the other one $\psi$. These are the Greek letters phi and psi.

$$\begin{gathered}\varphi=\frac{1+\sqrt5}2=1{.}61803\ldots\\\psi=\frac{1-\sqrt5}2=-0{.}61803\ldots\end{gathered}$$

![Figure 1. The curve of $x^2$ and the line of $x+1$. They meet at two places, and neither of them is a whole number.](figs/01-en.svg)

Both are crooked numbers. By this Oliver meant a number whose digits behind the point go on for ever and never fall into a pattern that repeats. (That the root of 5 is such a number, we take on trust here.) And their powers looked no better: $1{.}618$, $2{.}618$, $4{.}236$, $6{.}854$, $11{.}090$, all of them cut off after three digits. Out of such rows one was now to mix the numbers of the paths, 1, 2, 3, 5, 8. Oliver could not believe it. If one mixes two endless tails, he said, one gets a third one. Nobody has ever laid half a path, and certainly not one with a root in it.

The stone cutter put her box on the floor. There would be crumbs, that was clear to her.

## Nothing falls into the box

She cut a stone of $\varphi$ metres, as well as one can. For a stone of $\varphi^2$ metres she already had the saw in her hand when Alice stopped her. One does not have to cut that one at all. The order itself said so, for the square of this number is the number and 1 more:

$$\varphi^2=\varphi+1.$$

So one takes a stone of $\varphi$ metres and a short stone of one metre, puts them end to end, and has $\varphi^2$ metres, exactly and without a crumb. And the next power? Multiply by $\varphi$ once more, and exchange the square again when it turns up:

$$\varphi^3=\varphi^2+\varphi=(\varphi+1)+\varphi=2\varphi+1.$$

That is two stones of $\varphi$ metres and one of one metre. In the same way it goes on.

![Figure 2. The powers of phi, laid with whole stones of two kinds: some of length phi and some of one metre.](figs/02-en.svg)

| Power | Stones of $\varphi$ metres | Stones of one metre |
|---|---:|---:|
| $\varphi^1$ | 1 | 0 |
| $\varphi^2$ | 1 | 1 |
| $\varphi^3$ | 2 | 1 |
| $\varphi^4$ | 3 | 2 |
| $\varphi^5$ | 5 | 3 |
| $\varphi^6$ | 8 | 5 |

Oliver ran his finger down the columns. There were the paths. All the crookedness is in the one stone, $\varphi$, and one only counts how often it is needed.

It must go on like that. If a power needs, say, 8 stones of $\varphi$ metres and 5 of one metre, then multiplying by $\varphi$ turns the eight into eight squares, that is into 8 stones of $\varphi$ and 8 of one metre. The five turn into 5 stones of $\varphi$. Together that is $8+5=13$ and 8. So the first number of the new line is the sum of the two old ones, $8+5$, and the second is the old first one, 8. The second column always follows one line behind the first.

The first column, 1, 1, 2, 3, 5, 8, is the row of the **Fibonacci numbers** $F_n$, with $F_0=0$ and $F_1=1$. It is the row of the paths with one more 1 in front, so $p_n=F_{n+1}$. For each $n$ from 1 on, the table says

$$\varphi^n=F_n\,\varphi+F_{n-1}.$$

::: {.verse}
**The Box for the Crumbs**

| The cutter came with saw and box
|     To cut a root in two.
| She looked at it from left and right
|     And found no work to do.
|
| She laid two kinds of stone in line,
|     And none of them was cracked.
| The box went home with nothing in,
|     But it was neatly packed.
:::

## The other root helps

Still there was a $\varphi$ in each line, and nobody can lay $F_n\varphi$ paths. Here the other root is needed. The stone cutter could not cut it, as it is less than nothing. But one can calculate with it. In the whole table only one thing was used, namely that the square of the number is the number and 1 more. That is true for $\psi$ as well, and so the same table belongs to it, with the same whole numbers. Take the two lines for the fifth power:

$$\begin{aligned}\varphi^5&=5\varphi+3\\\psi^5&=5\psi+3\end{aligned}$$

Take the second from the first. The 3 drops out, and $5(\varphi-\psi)$ is left. But the difference of the two roots is $\sqrt5$, since one of them has half a $\sqrt5$ more than $\frac12$ and the other has half a $\sqrt5$ less. So the difference of the fifth powers is exactly $5$ times $\sqrt5$. At place $n$ it is $F_n$ times $\sqrt5$, and therefore

$$F_n=\frac{\varphi^n-\psi^n}{\sqrt5}.$$

![Figure 3. The two lines for the fifth power. What is the same in both drops out, and a whole number of times the root of 5 remains. The boxes only count. They do not show how long a stone is, for $\psi$ is less than nothing.](figs/03-en.svg)

That is why the formula full of roots gives whole numbers. The difference of the powers contains the root of 5 a whole number of times, and one divides by the root of 5. Up to here nothing has been rounded. In the words of the painted stones, the amounts are $\frac1{\sqrt5}$ and $-\frac1{\sqrt5}$.

## Seventeen

The number $\psi$ lies between $-1$ and 0, so its powers come closer and closer to 0. Divided by $\sqrt5$, the first of them is $-0{.}276$, and all later ones are smaller than that in size. If one leaves them out, one misses the right number by less than a half, and the nearest whole number is the right one.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $\varphi^n:\sqrt5$ | $0{.}724$ | $1{.}171$ | $1{.}894$ | $3{.}065$ | $4{.}960$ | $8{.}025$ |
| $F_n$ | 1 | 1 | 2 | 3 | 5 | 8 |

![Figure 4. How far the quotient lies from the Fibonacci number. It lies by turns below and above it, and it never leaves the band of a half.](figs/04-en.svg)

Oliver was reconciled at once and wanted to calculate the hundred metres, with $1{.}618$ for $\varphi$. It went well for a long time. But for $n=17$ he got $1596{.}43$, and so 1596, and the rule says 1597. He had cut off the tail after three digits, and with each multiplication the small error had grown. For a hundred metres one would need more than twenty digits of $\varphi$. For an exact count the stone cutter knew something better.

She cuts long pieces in the middle, she said. So look at the middle of a path of ten metres. Either there is a joint, and then there are any 5 metres before it and any 5 metres behind it, which makes $8\cdot8$ paths. Or a long stone lies across the middle, with 4 metres before it and 4 metres behind it, and that makes $5\cdot5$. Together it is $64+25=89$, the number from the first letter. The cut need not be in the middle. After $m$ metres of a path of $m+n$ metres there is again a joint or a long stone across. So for any two lengths from two metres on,

$$p_{m+n}=p_m\,p_n+p_{m-1}\,p_{n-1}.$$

![Figure 5. A path of ten metres, cut in the middle. Either there is a joint, or a long stone lies across.](figs/05-en.svg)

The rule gave them $p_{10}$ to $p_{13}$, which are 89, 144, 233 and 377. From there they jumped.

| Metres | How it is cut | Paths |
|---:|---|---:|
| 23 | $144\cdot233+89\cdot144$ | 46 368 |
| 24 | $233\cdot233+144\cdot144$ | 75 025 |
| 25 | $233\cdot377+144\cdot233$ | 121 393 |

Three more cuts were enough: 49 metres into 24 and 25, then 50 into 25 and 25, and 100 into 50 and 50.

$$\begin{aligned}p_{49}&=p_{24}\,p_{25}+p_{23}\,p_{24}\\&=75\,025\cdot121\,393+46\,368\cdot75\,025\\&=12\,586\,269\,025\\[4pt]p_{50}&=p_{25}\,p_{25}+p_{24}\,p_{24}\\&=121\,393^2+75\,025^2\\&=20\,365\,011\,074\\[4pt]p_{100}&=p_{50}\,p_{50}+p_{49}\,p_{49}\\&=20\,365\,011\,074^2+12\,586\,269\,025^2\\&=573\,147\,844\,013\,817\,084\,101\end{aligned}$$

The last number has twenty-one digits, and all of them are right. Alice wrote them in the box of City Hall, which was still very small. The last nine went on the back.

## The road so far

![Figure 6. From an order for $x$ metres to a whole number.](figs/06-en.svg)

::: {.verse}
**Two Crooked Numbers**

| Two crooked numbers kept one rule,
|     And neither could be laid.
| A square is worth the number and one:
|     Of this the rest is made.
|
| So count how often each is used:
|     As often here as there.
| Take line from line, and all the ones
|     Have vanished from the pair.
|
| Now only roots of five remain,
|     A whole amount, no less.
| Divide them out, and you have all
|     The paths, without a guess.
:::

The stone cutter took her empty box home. In the last lines, Oliver had noticed, they had almost only multiplied numbers by themselves. That had been fast. What happens if a rule does nothing else, and each new number is the old one times itself?

## The mathematical secret

> The equation $x^2=x+1$ has the roots $\varphi=\frac{1+\sqrt5}2$, the **golden ratio**, and $\psi=\frac{1-\sqrt5}2$. For the **Fibonacci numbers** $F_0=0$, $F_1=1$, $F_n=F_{n-1}+F_{n-2}$ and for each $n\ge1$,
>
> $$\begin{gathered}\varphi^n=F_n\,\varphi+F_{n-1},\qquad\psi^n=F_n\,\psi+F_{n-1}\\F_n=\frac{\varphi^n-\psi^n}{\sqrt5}\end{gathered}$$
>
> The last line is **Binet's formula**. $F_n$ is the whole number nearest to $\varphi^n:\sqrt5$. The number of paths of $n$ metres is $p_n=F_{n+1}$.

A number whose digits go on without end and without a pattern that repeats is called **irrational**. The three dots behind $1{.}61803$ stand for such a tail. In the first line of formulas $F_n$ and $F_{n-1}$ are whole numbers. All that is not whole is in $\varphi$ and $\psi$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Exchange the square | $\varphi^2$ is a stone of $\varphi$ and a stone of 1 | To keep high powers simple |
| Both roots obey the same rule | Two lines with the same 5 and 3 | To subtract, and the whole part goes |
| Binet's formula | The box for crumbs stays empty | To see how the row grows |
| The small root | $1596{.}43$ and the 1597 | The nearest number is right, if $\varphi$ is exact enough |
| Cut in the middle | A joint, or a stone across | To jump with whole numbers |

## Think about it

1. The row 1, 3, 4, 7, 11, 18 has the same rule but other first numbers. Which amounts of $\varphi^n$ and $\psi^n$ does it need? A hint: calculate $\varphi+\psi$ and $\varphi^2+\psi^2$.
2. Divide each number of paths by the one before: $\frac32,\frac53,\frac85,\frac{13}8$. To which number do these quotients come closer and closer, and why do they lie by turns below and above it?
3. Why does the formula $p_{m+n}=p_mp_n+p_{m-1}p_{n-1}$ count no path twice, and why does it forget none?

::: {.answers}
**Answers.** 1. In $\varphi+\psi$ the roots cancel, and the sum is 1. With $\varphi^2=\varphi+1$ and $\psi^2=\psi+1$ the squares add up to $1+2=3$. So both amounts are 1, and the row is $\varphi^n+\psi^n$. These are the Lucas numbers. 2. They come closer and closer to $\varphi$. For large $n$ the power of $\psi$ hardly counts, and the number is nearly $\varphi^{n+1}:\sqrt5$, so from one place to the next the factor is nearly $\varphi$. Since $\psi$ is negative, its power is by turns added and taken away. So the quotients are $1{.}5$, then $1{.}667$, then $1{.}6$, then $1{.}625$. 3. After $m$ metres there is either a joint or there is none, and never both, so no path is in both groups. If there is none, the stone that covers this place must be a long one, with one metre on each side. So $m-1$ metres remain before it and $n-1$ metres behind it, and each path is in one of the groups.
:::

## History notes

**Whose formula?** It is called after Jacques Binet, who wrote it down in 1843. But he was not the first. Abraham de Moivre had found it long before, in 1718. So the formula waited 125 years for its name. In the same year 1843 Binet was elected to the Academy of Sciences in Paris, and in 1856 he became its president.

*Source: J. J. O'Connor and E. F. Robertson, "Jacques Philippe Marie Binet", MacTutor History of Mathematics.*

**Counting sunflowers.** In the head of a sunflower the seeds stand in spirals, some to the left and some to the right. It is often said that their numbers are always Fibonacci numbers. In 2016 a paper appeared about an experiment with volunteers, who had brought together 657 sunflowers. Of 768 counts that were clear enough, 565 were Fibonacci numbers, which is about three quarters. In 49 further cases there was one spiral too few, and in 17 cases one too many.

*Source: J. Swinton, E. Ochu and others, "Novel Fibonacci and non-Fibonacci structure in the sunflower", Royal Society Open Science 3 (2016).*
