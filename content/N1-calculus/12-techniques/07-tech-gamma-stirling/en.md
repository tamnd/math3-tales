---
title: The Factorial of One Half
form: 2
quote: "Write something. I am only a box, but I have been empty since Tuesday."
by: "Box fourteen, to a pen"
---

Box $14$ of the form was four centimetres wide and stood between "Name of the ladder" and "Colour of the bucket". It said: "In how many orders can the wells of this year be dug?" An example was printed beside it. For three wells there are $1\cdot2\cdot3=6$ orders, for four wells $24$. This is the **factorial**, and one writes $3!=6$ and $4!=24$. The well digger had turned the form upside down, and it had not helped. He had done half a well this year.

He asked at the office of the Lower Village whether he could leave the box empty. The answer came back with three stamps. An empty box was not allowed, a zero was not true, and $\frac12$ was the number of wells and not the number of orders.

::: {.verse}
**Box Fourteen**

| A form came in, and it was proud,
|     With boxes in a row,
| And not one blank would be allowed:
|     The heading told him so.
|
| "How many orders?" asked the box.
|     The digger scratched his head.
| "I've dug one half, and mostly rocks.
|     So half a one?" he said.
:::

There are no orders of half a well, and the professor said so. Nobody can count them. But one can ask something else: is there a number that fits between $0!=1$ and $1!=1$ by the rules of the factorial? For this we need a way to get at $n!$ that does not count.

![Figure 1. The factorials are points. The question is what belongs over one half.](figs/01-en.svg)

## A machine for factorials

The one rule that a factorial follows from step to step is $n!=n\cdot(n-1)!$. A factor comes down, and the number becomes smaller by one. That is just what a power does in integration by parts! Take the area

$$\int_0^\infty t^n\,e^{-t}\,dt .$$

For $n=0$ it is $1$. For $n=3$ we go by parts. The factor $t^3$ is made simpler, and $-e^{-t}$ is the tool for the other one:

$$\int_0^\infty t^3e^{-t}\,dt=\Bigl[-t^3e^{-t}\Bigr]_0^\infty+3\int_0^\infty t^2e^{-t}\,dt .$$

The bracket is $0$ at the lower end. At the far end $e^{-t}$ wins against each power. For $t=5$ the product $t^3e^{-t}$ is still $0.84$, for $t=10$ it is $0.045$, and for $t=20$ only $0.00002$. So the bracket falls away, and the area for $3$ is three times the area for $2$. In the same way that one is twice the area for $1$, and that is once the area for $0$. All together this gives $3\cdot2\cdot1\cdot1=6$, and with $n$ in place of $3$

$$\int_0^\infty t^n\,e^{-t}\,dt=n! .$$

![Figure 2. The areas under t, t² and t³, each times e^(−t), are 1, 2 and 6.](figs/02-en.svg)

An endless area, and out comes a whole number. And now look at the left side once more. Nothing in it says that $n$ has to be a whole number. One can turn the wheel to $\frac12$. The area stays finite, because $\sqrt t$ is never more than $1+t$, and for $1$ and for $t$ the areas are finite.

## The wheel stands at one half

For $x!$ we take from now on the area with $t^x$, for each $x$ for which it is finite. This is not proved, it is agreed. But the agreement keeps the rule: by parts one gets $x!=x\cdot(x-1)!$ again, between the whole numbers too. One could draw other curves through the points, with waves between them. If one asks for the rule and also for a curve that bends upwards in a certain regular way, only this one is left. That is a theorem, and we take it on trust.

So box $14$ needs the area under $\sqrt t\,e^{-t}$. The professor changed the variable, $t=x^2$ and $dt=2x\,dx$. Then $\sqrt t=x$, and

$$\bigl(\tfrac12\bigr)!=\int_0^\infty\sqrt t\,e^{-t}\,dt=\int_0^\infty x\cdot2x\,e^{-x^2}\,dx .$$

The part $2x\,e^{-x^2}$ has the tool $-e^{-x^2}$. By parts the $x$ goes away, the bracket is $0$ at both ends, and what remains is $\int_0^\infty e^{-x^2}\,dx$. This is one half of the bell curve. The area of the whole bell is $\sqrt\pi$, as the last tale found with a hill of sand. So

$$\bigl(\tfrac12\bigr)!=\tfrac12\sqrt\pi\approx0.8862 .$$

![Figure 3. The area under √t times e^(−t) is as large as one half of the bell.](figs/03-en.svg)

The digger wrote "$\frac12\sqrt\pi$" in box $14$, and it just fitted. With the rule one gets the next values for nothing.

| $x$ | $0$ | $\frac12$ | $1$ | $\frac32$ | $2$ | $\frac52$ | $3$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $x!$ | 1 | 0.8862 | 1 | 1.3293 | 2 | 3.3234 | 6 |

For example $\frac32!=\frac32\cdot0.8862\approx1.3293$. Between $0$ and $1$ the curve sags a little. Its lowest point is near $0.46$, with the height $0.8856$. And to the left it ends at a wall. At $-1$ the area would be that under $\frac{e^{-t}}t$, and near $0$ this is as endless as the area under $\frac1t$. So $(-1)!$ has no value.

![Figure 4. The curve of x!. It goes through all the points, sags between 0 and 1, and climbs up a wall at −1.](figs/04-en.svg)

## The hump at ten

On Friday the form came back. The office had no objection to $\pi$. But now it wished to plan ahead, and it asked for the orders of $100$ wells. This is a number with $158$ digits, and the box had room for eight.

The same machine helps, if one looks at the shape of the area. Let us begin with $10!$, the area under $t^{10}e^{-t}$. The derivative is $t^9e^{-t}(10-t)$. So the curve goes up as far as $t=10$ and down after that. It is a hump, and its top has the height $10^{10}e^{-10}=\bigl(\frac{10}e\bigr)^{10}\approx453\,999$. For each $n$ the top is at $t=n$ and $\bigl(\frac ne\bigr)^n$ high.

How wide is the hump? Go a distance $u$ from the top, to $t=n+u$, and divide by the height of the top. What remains is $\bigl(1+\frac un\bigr)^ne^{-u}$. Its logarithm is $n\ln\bigl(1+\frac un\bigr)-u$. For a small $h$ one has $\ln(1+h)\approx h-\frac{h^2}2$. With $h=\frac un$ this gives $u-\frac{u^2}{2n}-u$, and the two $u$ cancel. So near the top the hump looks like

$$e^{-u^2/(2n)} .$$

That is a bell! For $n=100$ one can compare them.

| Distance $u$ from the top | $-20$ | $-10$ | $0$ | $10$ | $20$ |
|---|---:|---:|---:|---:|---:|
| Hump divided by its height | 0.099 | 0.585 | 1 | 0.626 | 0.171 |
| Bell $e^{-u^2/200}$ | 0.135 | 0.607 | 1 | 0.607 | 0.135 |

It is not the same, but near the top it is close, and it gets better as $n$ grows. The bell $e^{-u^2/(2n)}$ is the bell $e^{-x^2}$ stretched by $\sqrt{2n}$, so its area is $\sqrt{2n}\cdot\sqrt\pi=\sqrt{2\pi n}$. Times the height of the top this makes

$$n!\approx\sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n .$$

![Figure 5. The hump for 10, divided by its height, and the bell beside it. The hump leans a little to the right.](figs/05-en.svg)

This is **Stirling's formula**. That the sides of the hump do no harm needs a proof with bounds, and we leave it out and trust it. Here one can at least see how good the formula is.

| $n$ | $1$ | $2$ | $5$ | $10$ |
|---|---:|---:|---:|---:|
| $n!$ | 1 | 2 | 120 | 3 628 800 |
| Formula | 0.922 | 1.919 | 118.02 | 3 598 696 |
| $n!$ divided by the formula | 1.0844 | 1.0422 | 1.0168 | 1.0084 |

At $10$ it is too small by $30\,104$. This difference even grows with $n$. But compared with $n!$ it gets smaller and smaller, and the quotient in the last line goes to $1$. The sign $\sim$ means just this. For $100$ wells the formula gives $9.32\cdot10^{157}$, and the true number begins with $9.33\cdot10^{157}$. The error is less than one in a thousand, and it fits into the box.

## The road so far

![Figure 6. One area, and three ways to turn the wheel.](figs/06-en.svg)

::: {.verse}
**The Machine**

| I turned the wheel to three: out came
|     A six, as I had guessed.
| I turned to four, and just the same
|     The number stood the test.
|
| I turned it to a half, and then
|     There came the root of π.
| I turned it up to ten times ten:
|     A bell, a mountain high.
:::

The office thanked him and sent the last page. There one had to fill in the price of a well for which nobody had a formula. There was only a list of measured prices, one for each metre, and a note in red: "The sum is needed today before noon." The digger looked at the box with the tools, and then at the clock. What does one do if there is no formula at all?

## The mathematical secret

> **The factorial as an area.** For $x>-1$ one sets
>
> $$x!=\int_0^\infty t^x\,e^{-t}\,dt .$$
>
> Then $x!=x\cdot(x-1)!$ for $x>0$, and for whole numbers it is the usual factorial. Also $\bigl(\frac12\bigr)!=\frac12\sqrt\pi$.
>
> **The usual letter.** In most books one writes $\Gamma(x)=\int_0^\infty t^{x-1}e^{-t}\,dt$ for $x>0$. This is the gamma function. So $\Gamma(n+1)=n!$, and $\Gamma\bigl(\frac12\bigr)=\sqrt\pi$.
>
> **Stirling's formula.** For large $n$ one has
>
> $$n!\sim\sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n .$$

$\Gamma$ is the Greek capital letter gamma. It is shifted by $1$ against the factorial. The sign $\sim$ means that the quotient of both sides goes to $1$, and not that the difference goes to $0$. The letter $t$ is the variable under the integral, and $x$ stands still while one adds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $n!=\int_0^\infty t^ne^{-t}\,dt$ | A machine with a wheel for $n$ | A factorial without counting |
| $\bigl(\frac12\bigr)!=\frac12\sqrt\pi$ | Box fourteen | One half of the bell comes back |
| The rule $x!=x\cdot(x-1)!$ | Integration by parts | From one value all others a whole step away |
| The hump at $t=n$ | A hill that looks like a bell | The size of $n!$ |
| Stirling's formula | $158$ digits in a small box | Large factorials with a small relative error |

## Think about it

1. What is $\int_0^\infty t^4e^{-t}\,dt$, and what is $\bigl(\frac72\bigr)!$? You may use $\frac52!\approx3.3234$.
2. Why is $\bigl(-\frac12\bigr)!=\sqrt\pi$? Use the rule with $x=\frac12$. Is the area finite, although $\frac1{\sqrt t}$ is endlessly high at $0$?
3. Two half steps, from $n!$ over $\bigl(n+\frac12\bigr)!$ to $(n+1)!$, multiply by $n+1$. Far out both are nearly equal, so each is about $\sqrt n$. (For $n=100$ the first one is $10.037$.) Write $n!$ and $\bigl(n+\frac12\bigr)!$ as products and find what this says about $\frac21\cdot\frac23\cdot\frac43\cdot\frac45\cdot\frac65\cdot\frac67\cdots$

::: {.answers}
**Answers.** 1. $4!=24$. And $\frac72\cdot3.3234\approx11.632$. 2. $\frac12!=\frac12\cdot\bigl(-\frac12\bigr)!$, so it is $2\cdot\frac12\sqrt\pi=\sqrt\pi\approx1.772$. Yes: near $0$ the area under $\frac1{\sqrt t}$ is finite, and far out $e^{-t}$ takes care of it. 3. One has $\bigl(n+\frac12\bigr)!=\frac12!\cdot\frac32\cdot\frac52\cdots\frac{2n+1}2$, and this is about $n!\sqrt n$. So $\frac12!\approx\sqrt n\cdot\frac{2\cdot4\cdots2n}{3\cdot5\cdots(2n+1)}$. The square of this is the product up to $\frac{2n}{2n+1}$, times $\frac n{2n+1}$, and the last factor goes to $\frac12$. So $\frac\pi4$ is half of the product, and the product goes to $\frac\pi2$. It is slow: after $20$ factors it is $1.534$ in place of $1.571$. This is the **product of Wallis**.
:::

## History notes

**Stirling filled in the box.** In 1730 James Stirling published a book about series and about values between the terms of a sequence. One of his examples is a sequence in which each term is the one before, multiplied by the number of its place, so the terms are the factorials. He asked for the value halfway between the first two, and calculated it to ten decimal places. It is our $\frac12\sqrt\pi$. The same book holds the formula for large factorials that has his name today. Both ends of the machine are in it, the half and the large number.

*Source: J. J. O'Connor and E. F. Robertson, "James Stirling", MacTutor.*

**A friend helps out.** In the same year Abraham de Moivre knew that $n!$ grows like $\sqrt n\,\bigl(\frac ne\bigr)^n$ times a fixed number, but he did not know which number it is. Stirling wrote to him about his own work. De Moivre said later that he had gone no further until his "worthy and learned friend" found it: the number is $\sqrt{2\pi}$, the area of a bell.

*Source: J. J. O'Connor and E. F. Robertson, "Abraham de Moivre", MacTutor, and K. Conrad, "The Gaussian integral", University of Connecticut.*
