---
title: The Stair in Winter Light
form: 2
quote: "Wet paint on the odd stones. Cats are asked to use the even ones."
by: "Notice on the harbour stair in December"
---

One tin of white paint was left, and on its lid stood "enough for 250 stones". Every December the harbour basin is pumped dry for repairs. Then the stair stands free down to step $31$, and the keeper paints its odd stones white, so that the boats find it in the early dark. But is one tin enough? The top $32$ steps have $1+2+3+\dots+32=528$ stones.

"I never write down how many are odd," she said. "I only see at the end that the paint is gone."

Alice had asked herself already which stones are odd. Oliver sharpened a pencil and wanted to calculate all $528$ numbers. The numbers on step $31$ have up to nine digits.

## The rule of adding for lazy people

One need not know the numbers. Each stone is the sum of the two above it, and for a sum one can tell odd from even without calculating. Odd and odd make even, even and even make even, and only an odd and an even one make odd. The stones at the edge are $1$, so they are odd. This is called calculating **modulo 2**: of each number one keeps only the remainder on division by $2$, which is $1$ for an odd and $0$ for an even number.

![Figure 1. The first eight steps. White stones are odd, dark stones are even.](figs/01-en.svg)

So they went down with brush and pencil. Step $3$ is all white. Step $4$ is almost all dark, because odd next to odd makes even everywhere, and only the two ends are white. Then the white grows again from both ends, until step $7$ is all white. And step $8$ has two white stones and seven dark ones.

## A stair that copies itself

"It begins again," said Alice, and she meant this quite exactly. Look at step $4$. Its two white ends stand far apart, with dark stones between them. Below each of them the rule of adding has the same start as at the top of the stair: a single odd stone with nothing but even ones around it. So below each of the two ends the top four steps must grow once more. The two copies do not touch each other before step $7$. There they stand side by side, and each is as wide as step $3$, which is all white.

![Figure 2. Steps 4 to 7 hold two copies of steps 0 to 3, with a dark triangle between them.](figs/02-en.svg)

This reason can be used again. Step $7$ is all white, so step $8$ is dark but for its ends. So the top eight steps grow twice below it, side by side, until step $15$ is all white. Then come sixteen steps, then thirty-two. Every time the stair doubles its height, it has the same picture three times: once at the top and twice below, round a dark triangle standing on its tip.

Now the paint can be counted. The top two steps have $3$ white stones. The top four have $3\cdot3=9$, the top eight $27$, the top sixteen $81$.

| Steps | All stones | White stones |
|---|---|---|
| top $2$ | $3$ | $3$ |
| top $4$ | $10$ | $9$ |
| top $8$ | $36$ | $27$ |
| top $16$ | $136$ | $81$ |
| top $32$ | $528$ | $243$ |

There are $243$ white stones. The tin is enough, and paint for seven stones is left.

![Figure 3. The top 32 steps from above. Only the 243 odd stones are drawn.](figs/03-en.svg)

When the last stone was dry, they climbed up again. The sun stood low over the harbour, and from the top the stair lay below them as you see it here, a triangle of triangles of triangles. It is known as the **Sierpiński triangle**. The professor had gone up and down here for years and had never looked at the right time of day.

::: {.verse}
**White Paint**

| Odd and odd is even: dark.
| Odd and even leaves a mark.
| One white stone begins to grow
| Till a step is white as snow.
| Then all fades but at the ends,
| And from two the white descends.
| Three times what we had before,
| Then three times that, and then once more.
:::

## Which stones of step 10?

Step $10$ has four white stones: $1$, $45$, $45$ and $1$, at places $0$, $2$, $8$ and $10$. Can one see that in the number ten itself?

Step $10$ lies in the copies that begin at step $8$, and there it is the second step below the start. So it holds step $2$ twice. Step $2$ holds step $0$ twice, because $2$ is a doubling number itself. Each doubling makes two white stones out of one. So take from $10$ the largest number out of $1,2,4,8,16,\dots$ that fits, and go on with what is left:

$$10=8+2.$$

There are two parts, so one doubles two times and has $4$ white stones. For step $31=16+8+4+2+1$ there are five parts and $32$ white stones, so it is all white. Step $32$ has one part and two white stones. A computer writes numbers in just this way, with a $1$ for each part that is there: $10$ is $1010$ in **binary**.

The parts even tell the places. At each doubling one goes to the left copy or to the right one. The right copy starts as many places further on as the part says. So the white places on step $10$ are the sums that can be made out of $8$ and $2$: $0$, $2$, $8$ and $8+2=10$.

![Figure 4. Two doublings lead to the four white places of step 10.](figs/04-en.svg)

"Step 100, place 37," said the keeper. It is a number with $28$ digits, and nobody wrote it down. We have $100=64+32+4$ and $37=32+4+1$. The $1$ is not among the parts of $100$, so $37$ cannot be made of them. The stone is even. Its neighbour at place $36=32+4$ is odd.

## Other remainders

Must it be two? One can also ask which stones are divisible by $3$, or by $7$. Step $7$ is a pleasure:

$$1,\ 7,\ 21,\ 35,\ 35,\ 21,\ 7,\ 1.$$

Everything between the two ends is divisible by $7$. Oliver guessed that each step is divisible inside by its own number. But step $4$ has a $6$ in the middle, and $4$ does not divide $6$.

The helmsman from the quay knows the difference. One can choose a crew of three out of seven and then a helmsman, or first the helmsman and then two others. So $3\cdot35=7\cdot15$. The $7$ divides the right side, and so it divides $3\cdot35$. Now $7$ is a **prime number**, and a prime that divides a product must divide one of the factors (F1 Chapter 9). It does not divide $3$, so it divides $35$. For step $4$ the same count gives $2\cdot6=4\cdot3$. But $4=2\cdot2$ is no prime. One $2$ goes into the $2$, the other into the $6$, and neither factor needs to be divisible by $4$.

| Step | Stones between the ends | Divided by the number of the step |
|---|---|---|
| $5$ | $5,\ 10,\ 10,\ 5$ | $1,\ 2,\ 2,\ 1$ |
| $7$ | $7,\ 21,\ 35,\ 35,\ 21,\ 7$ | $1,\ 3,\ 5,\ 5,\ 3,\ 1$ |
| $4$ | $4,\ 6,\ 4$ | $1$, not possible, $1$ |

So for each prime $p$ step $p$ is empty inside, if one counts only remainders on division by $p$. And below its two ends the copying begins again. With $3$ there is a triangle of triangles too, only with six parts instead of three.

![Figure 5. The top 27 steps with the remainders on division by 3. The empty places are divisible by 3.](figs/05-en.svg)

## The road so far

![Figure 6. From a tin of paint to one stone on step 100.](figs/06-en.svg)

The keeper closed the tin. With the paint for the last seven stones she painted her front door, which is neither odd nor even, and hung up the notice for the cats. Euclid read it by walking over it.

It got dark, and the white stones were still to be seen for a long time. So one can put a question to a stone without knowing its number, and it will answer. Alice took a piece of chalk and sat down on an even stone. Which question would you ask next?

## The mathematical secret

> **Modulo.** Two whole numbers are **congruent modulo** $p$ if they leave the same remainder on division by $p$. One writes $a\equiv b\pmod p$.
>
> **The step of a prime.** If $p$ is a prime number and $0<k<p$, then $p$ divides $\binom pk$. So for each whole number $x$ we have
>
> $$(1+x)^p\equiv1+x^p\pmod p.$$
>
> **Two copies.** Let $0\le r<2^m$. On step $2^m+r$ the odd stones stand at the places $k$ and $2^m+k$, where $k$ runs through the places of the odd stones on step $r$.
>
> **Number of odd stones.** If the binary form of $n$ has $s$ ones, then exactly $2^s$ stones on step $n$ are odd.
>
> **Which stones are odd?** The number $\binom nk$ is odd if and only if $n$ has a one in its binary form at each place where $k$ has one.
>
> **Lucas's theorem.** Let $p$ be a prime number. Write $n$ and $k$ in base $p$ with the digits $n_0,n_1,\dots,n_m$ and $k_0,k_1,\dots,k_m$. Then
>
> $$\binom nk\equiv\binom{n_0}{k_0}\binom{n_1}{k_1}\cdots\binom{n_m}{k_m}\pmod p.$$
>
> The sign $a\equiv b\pmod p$ is read "$a$ is congruent to $b$ modulo $p$". In base $p$ one uses the digits $0$ to $p-1$, and the places are worth $1,p,p^2,\dots$. If a digit of $k$ is larger than the digit of $n$ at the same place, then this factor is $0$, and $p$ divides $\binom nk$. For example $10=9+1$ has the digits $1,0,1$ in base $3$, and $4=3+1$ has $0,1,1$. In the middle $1$ is larger than $0$. So $3$ divides $\binom{10}4=210$. The story shows Lucas's theorem for $p=2$. For the other primes it is taken on trust here, and the proof runs along the same lines, with $(1+x)^p\equiv1+x^p$ as the first step.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Calculating modulo $2$ | White stones and dark stones | It colours the stair without its numbers |
| Two copies | Two ends, two new stairs | It explains the pattern for all steps |
| Binary form | $10=8+2$, two doublings | It counts the odd stones of a step |
| Step of a prime | Step $7$ is empty inside | It finds numbers divisible by a prime |
| Lucas's theorem | Compare digit by digit | It gives the remainder of one stone without the stone |

## Think about it

1. How many stones on step $12$ are odd, and at which places are they?
2. Are more or fewer than half of the stones white if the stair gets longer and longer? Look at the top $32$ steps, and then at the top $64$.
3. Why is $2^7-2$ divisible by $7$? Add up step $7$.

::: {.answers}
**Answers.** 1. We have $12=8+4$, and that is two parts. So four stones are odd, at places $0$, $4$, $8$ and $12$. 2. In the top $32$ steps it is $243$ of $528$, already fewer than half. In the top $64$ there are $3\cdot243=729$ white stones among $64\cdot65:2=2080$, which is about a third. With each doubling the white stones become three times as many, but all stones become nearly four times as many. So the white share falls below every limit. 3. The sum of step $7$ is $2^7=128$. The two ends give $2$, and everything between them is divisible by $7$. So $128-2=126=7\cdot18$. This works for each prime.
:::

## History notes

**Digits and carries.** In 1852 Ernst Kummer found out how often a prime number $p$ can be divided out of a stone. One writes $k$ and $n-k$ in base $p$, adds them as at school, and counts how often one has to carry. That many times $p$ is contained in $\binom nk$. Édouard Lucas gave his rule with the digits in 1878. In 1899 James Glaisher counted the odd stones of a step and found the doubling with each one in the binary form.

*Source: Andrew Granville, "Arithmetic Properties of Binomial Coefficients", https://dms.umontreal.ca/~andrew/Binomial/intro.html, and OEIS A001316, https://oeis.org/A001316*

**A triangle in old art.** Wacław Sierpiński described the triangle of triangles in 1915 in a paper of four pages. He was interested in it as a curve with a branch at every point. Patterns of this kind are much older. They can be found in Italian art of the 13th century, with the few sizes that fit into one work, and not with infinitely many.

*Source: MathWorld, "Sierpiński Sieve", https://mathworld.wolfram.com/SierpinskiSieve.html*
