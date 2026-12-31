---
title: A Power That Is Not Whole
form: 2
quote: "I ordered a square. What came has a hole in one corner and a very long letter about it."
by: "A customer of the carpet weaver"
---

The slip of paper came from a carpet weaver. All her carpets are square. The smallest one has the side $1$ and the area $1$, and people order by area: a little more, please, the area $1+x$. Then she stands before her loom and must know the side. She wished for a lamp that shows it. At mark $x$ the point of light should stand exactly as high as the side of a square with the area $1+x$.

"So that is your half," said Alice to Oliver. Two sides multiplied make the area. If the power $\frac12$ is to follow the rule of the other powers, then $(1+x)^{\frac12}$ times itself must be $(1+x)^{\frac12+\frac12}=1+x$. Half a time is the side of the square, the square root of $1+x$. The question that remained was how a lamp can do this, for a lamp can only add shares of the form $c_nx^n$.

## Two strips and a hole

The weaver laid out the small carpet and next to it a rest of cloth with the area $x$. "I would cut it into two strips," she said, "and sew one on at the right and one at the top." Each strip is $1$ long, so it is $\frac x2$ wide. The side is now $1+\frac x2$. But a square with this side has the area

$$\left(1+\frac x2\right)^2=1+x+\frac{x^2}4,$$

and that is more cloth than there is. In the top right corner a small square is missing, with the side $\frac x2$.

![Figure 1. The carpet with two strips. The rest of the cloth is used up, and in the corner a small square is missing.](figs/01-en.svg)

The side must be a little shorter. Cut the missing area $\frac{x^2}4$ off again, and once more as two strips of length $1$, each $\frac{x^2}8$ wide. Now the side is $1+\frac x2-\frac{x^2}8$, and its square is

$$\left(1+\frac x2-\frac{x^2}8\right)^2=1+x-\frac{x^3}8+\frac{x^4}{64}.$$

The $x^2$ is gone. This time a little too much was cut off, for the two cuts also meet in corners. What is wrong now begins with $x^3$, so the next strips are $\frac{x^3}{16}$ wide, and they are sewn on. After them the error begins with $x^4$.

Oliver followed with the numbers for $x=0.2$, a carpet with the area $1.2$.

| After wick | Side | Its square | Too large or too small |
|---:|---:|---:|---|
| 0 | 1.000000 | 1.000000 | too small |
| 1 | 1.100000 | 1.210000 | too large |
| 2 | 1.095000 | 1.199025 | too small |
| 3 | 1.095500 | 1.200120 | too large |
| 4 | 1.095438 | 1.199983 | too small |

The weaver has long stopped cutting; the last strips are thinner than a thread. But each step of this game hangs one label on one wick. If the error begins with $e\,x^n$, two strips of width $\frac e2x^n$ put it right, and the new error begins later. In this way each label can be found, and at no step is there a choice.

::: {.verse}
**The Corner**

| A strip on the side and a strip on the top,
|     And a hole in the corner, square.
| So cut something off again. When may I stop?
|     There will still be a corner there.
|
| The corners grow small, and the seams grow thin,
|     And no weaver will sew the last.
| But the sum of the strips, going out, coming in,
|     Holds the side of the carpet fast.
:::

## The row that forgets to stop

Sewing is slow. Alice remembered a faster way for powers that are whole. The labels of $(1+x)^3=1+3x+3x^2+x^3$ come one from the other. From label $n$ to the next one, multiply by $\frac{3-n}{n+1}$:

$$1\;\xrightarrow{\times\frac31}\;3\;\xrightarrow{\times\frac22}\;3\;\xrightarrow{\times\frac13}\;1\;\xrightarrow{\times\frac04}\;0.$$

At $n=3$ the factor is $0$, and then all is $0$. That is why a whole power has only finitely many labels. Now she wrote $\frac12$ in the place of the $3$ and did not ask for permission.

| From label | Factor | New label |
|---:|---|---|
| 0 to 1 | $\frac{1/2}1$ | $\frac12$ |
| 1 to 2 | $-\frac{1/2}2$ | $-\frac18$ |
| 2 to 3 | $-\frac{3/2}3$ | $\frac1{16}$ |
| 3 to 4 | $-\frac{5/2}4$ | $-\frac5{128}$ |
| 4 to 5 | $-\frac{7/2}5$ | $\frac7{256}$ |

The first three are the strips of the weaver. And the row never ends, for $\frac12$ minus a whole number is never $0$.

![Figure 2. The labels for the exponent 3 and for the exponent one half. The first row reaches the factor 0 and stops. The second never meets it.](figs/02-en.svg)

How far does this lamp shine? From share $n$ to the next one the size changes by the factor $\frac{|\frac12-n|}{n+1}\,|x|$. For large $n$ the fraction is close to $1$, so the ratio goes to $|x|$. The ring goes from mark $-1$ to mark $1$. The left edge fits the weaver well, for there her carpet has the area $0$.

## Is it the side?

Three labels agree with the strips. That all of them do, and that the lamp then shows the side, is so far only a hope. After the valley of Professor Abel nobody in the rope walk trusts a lamp just because it can be read.

Call the curve of the lamp $B(x)$, with the labels $c_n$ from Alice's rule. We must show that $B(x)^2=1+x$. The proof goes through the slope, and we may take the slope wick by wick. Multiply the slope lamp $B'(x)$ by $1+x$ and look at the label that stands before $x^n$. The slope lamp gives $(n+1)c_{n+1}$, and $x$ times the slope lamp gives $nc_n$. Alice's rule says $(n+1)c_{n+1}=\left(\frac12-n\right)c_n$. So the two together are

$$\left(\tfrac12-n\right)c_n+n\,c_n=\tfrac12\,c_n.$$

This holds for each $n$, and therefore

$$(1+x)\,B'(x)=\tfrac12\,B(x).$$

Now compare the square of the light with the area that it should have. Let $u(x)=\frac{B(x)^2}{1+x}$. If the lamp is right, $u$ is $1$ everywhere. The rule for the slope of a fraction gives

$$u'(x)=\frac{2B(x)B'(x)(1+x)-B(x)^2}{(1+x)^2}=\frac{B(x)^2-B(x)^2}{(1+x)^2}=0.$$

A curve that has the slope $0$ at each mark of an interval is flat, as an earlier chapter has shown. At mark $0$ only wick $0$ burns, so $u(0)=1$. So $u$ is $1$ in the whole ring, and $B(x)^2=1+x$.

![Figure 3. The light, its square, and the square divided by the area 1 + x. The last line is flat.](figs/03-en.svg)

One thing is left. The number $-1.1$ also has the square $1.21$. Could the light somewhere be the negative root? Inside the ring $1+x$ is not $0$, so $B(x)$ is not $0$ there. The curve of a lamp is continuous, and at mark $0$ it has the height $1$. To get below the floor it would have to go through $0$, and it never does. So the light is the side of the carpet, at each mark of the ring.

![Figure 4. The side of the carpet and the lamp after the wicks 1, 2, 5 and 10. Near mark −1, where the side is vertical, the light needs many wicks. Beyond mark 1 the lamp is dark.](figs/04-en.svg)

## Other halves, thirds and minus signs

Nothing in Alice's rule needs the $\frac12$. Put another exponent $a$ in its place.

| Exponent | First labels | What it makes |
|---|---|---|
| $3$ | $1,\;3,\;3,\;1,\;0$ | $(1+x)^3$, at each mark |
| $-1$ | $1,\;-1,\;1,\;-1$ | $\frac1{1+x}$, a geometric series |
| $\frac12$ | $1,\;\frac12,\;-\frac18,\;\frac1{16}$ | the side of a square with the area $1+x$ |
| $\frac13$ | $1,\;\frac13,\;-\frac19,\;\frac5{81}$ | the edge of a cube with the volume $1+x$ |
| $-\frac12$ | $1,\;-\frac12,\;\frac38,\;-\frac5{16}$ | $1$ divided by the side |

For each fraction $\frac pq$ the same three steps work: $(1+x)B'=\frac pqB$, then a flat curve, then the sign. The flat curve is now $B^q$ divided by $(1+x)^p$. We leave out this calculation. For an exponent such as $\sqrt2$ one must first say what the power is at all. The next chapter does that, and until then we take on trust that the rule holds there too.

## A carpet of area ten

The weaver was pleased and asked at once for the area $10$. That is mark $9$. The keeper turned up the wicks: $1$, then $5.5$, then $-4.6$, then $40.9$, then $-215.4$. Mark $9$ lies deep in the dark.

"Do not go to the mark," said Alice. "Bring the carpet to the lamp." A carpet with the area $10$ is one with the area $\frac{10}9$, made three times as wide and three times as long, for $10=9\cdot\frac{10}9$. So its side is $3\sqrt{1+\frac19}$, and mark $\frac19$ is well lit. Four wicks after wick $0$ give $3.162276$, and the true side is $3.162278$.

For the area $2$ there is a still better place. The square of $\frac75$ is $\frac{49}{25}$, nearly $2$, and $2=\frac{49}{25}\cdot\frac{50}{49}$. So the side is $\frac75\sqrt{1+\frac1{49}}$, and we read it at the mark $\frac1{49}$, almost under the lamp.

| After wick | Side of the carpet with area 2 | Error at most |
|---:|---:|---:|
| 1 | 1.41428571 | 0.00008 |
| 2 | 1.41421283 | 0.0000008 |
| 3 | 1.41421357 | 0.00000001 |
| 4 | 1.41421356 | 0.0000000002 |

From wick $1$ on, the shares change their sign and get smaller, so the error is at most the next share. Each wick brings about two more digits.

![Figure 5. The marks 9 and 1 are not needed. The areas 10 and 2 are read at marks near the lamp.](figs/05-en.svg)

## The road so far

![Figure 6. The strips and the rule give the labels. That the light is the side follows from a line that is flat and a curve that never crosses the floor.](figs/06-en.svg)

The weaver rolled up her cloth. "For the area $2$ I would have gone to mark $1$," she said, "and not to such a crooked fraction." Alice looked along the floor. The area $1+x$ is $2$ at mark $1$, and mark $1$ is the edge of the ring. One can test whether the lamp can be read there. But nobody has said yet that it shows the right side there. "Someone should sit down there," said Oliver, "and wait."

## The mathematical secret

> For each fraction $a$ and $-1<x<1$:
>
> $$(1+x)^a=\sum_{n\ge0}\binom an x^n,\qquad\binom an=\frac{a(a-1)\cdots(a-n+1)}{n!},\quad\binom a0=1.$$
>
> If $a$ is one of the numbers $0,1,2,\ldots$, the series stops and holds for each $x$. If not, its radius is $1$.

This is the **binomial series**. The sign $\binom an$ is read "$a$ over $n$". For a whole number $a$ it counts choices of $n$ things from $a$ things. For other $a$ it counts nothing and can be negative; one calculates it from the one before, times $\frac{a-n}{n+1}$. The power $(1+x)^{\frac pq}$ with $q\ge1$ is the positive number whose $q$-th power is $(1+x)^p$. For a root of a large number, first take out a factor whose root is known, so that the rest is near $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The power one half | The side of a square carpet | Give fractions a place among the exponents |
| Label after label | Two strips, and a corner that is wrong | See that there is only one possible lamp |
| The rule of the factors | $\frac{a-n}{n+1}$, and it stops only at $0$ | Write down the labels at once |
| The flat line | The square of the light divided by the area | Prove that the lamp is right |
| Continuous and never $0$ | The light does not cross the floor | Choose the positive root |
| Scaling | Bring the carpet to the lamp | Roots with many digits from few wicks |

## Think about it

1. Which three labels does the lamp for $(1+x)^{\frac23}$ begin with? Test them: what must come out if you multiply this lamp by the one for $(1+x)^{\frac13}$?
2. Find the first three labels that are not $0$ of the lamp for $\frac1{\sqrt{1-x^2}}$.
3. The number $\frac54$ has the cube $\frac{125}{64}$, almost $2$. Use this to find the edge of a cube with the volume $2$, with two wicks after wick $0$.

::: {.answers}
**Answers.** 1. $1,\ \frac23,\ -\frac19$, because $\frac23\cdot\frac{-1/3}2=-\frac19$. The product must be $1+x$. Up to $x^2$: $1+\left(\frac23+\frac13\right)x+\left(-\frac19+\frac29-\frac19\right)x^2=1+x$. 2. Put $-x^2$ into the lamp for the exponent $-\frac12$: $1+\frac12x^2+\frac38x^4+\cdots$, so the labels are $1,\frac12,\frac38$. 3. $2=\frac{125}{64}\cdot\frac{128}{125}$, so the edge is $\frac54\left(1+\frac3{125}\right)^{\frac13}\approx\frac54\left(1+\frac1{125}-\frac1{15625}\right)=1.25992$.
:::

## History notes

**He multiplied it by itself.** In his long letter of October 1676 Isaac Newton told how he had found this series as a young man. He had been looking for areas, and he guessed the rule from the whole powers. To test it he took $1-\frac12x^2-\frac18x^4-\frac1{16}x^6$ and so on, and multiplied it by itself. It became $1-x^2$, and the other terms vanished as the series went on. After that he left the guessing aside. Then the plague came, and he wrote that it forced him to flee and to think of other things.

*Source: "Copy of a letter from Newton to Henry Oldenburg, dated 24 October 1676" (in Latin), The Newton Project.*

**A word for the space between.** Newton had started from a book by John Wallis, the *Arithmetica infinitorum* of 1656. Wallis wished to find the area of a circle. He could find the areas under $(1-x^2)^n$ for whole numbers $n$, but the circle needs the exponent $\frac12$, and that lies between $0$ and $1$. So he worked out what must stand between the known values. For this step he introduced the word interpolation, and it is still in use.

*Source: "John Wallis", MacTutor, University of St Andrews.*
