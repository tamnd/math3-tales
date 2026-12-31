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

| The digger had a form to write,
|     With boxes in a row,
| And none of them could stay all white:
|     The office told him so.
|
| "How many orders?" asked the box.
|     He sat and scratched his head.
| "I've dug one half, and mostly rocks.
|     So half a one?" he said.
:::

There are no orders of half a well, and the professor said so. Nobody can count them. But one can ask something else. Walk down the factorials: $4!=24$, divided by $4$ this is $3!=6$, divided by $3$ it is $2!=2$, and divided by $2$ it is $1!=1$. One step more, divided by $1$, and one gets $0!=1$. So this is the value that one gives to $0!$. Is there also a number for $\frac12$, between $0!$ and $1!$, that follows the same rule? For this we need a way to get at $n!$ that does not count.

![Figure 1. The factorials are points. The question is what belongs over one half.](figs/01-en.svg)

## A machine for factorials

The rule of the walk is $n!=n\cdot(n-1)!$. A factor comes down, and the number becomes smaller by one. A power does the same when one takes its derivative: $t^3$ becomes $3t^2$. So let us look for the factorial in an area with a power:

$$\int_0^\infty t^n\,e^{-t}\,dt .$$

For $n=0$ it is $1$. For $n=3$ we go by parts, that is, we read the product rule backwards. We take the derivative of $t^3$, and for the other factor $e^{-t}$ the tool $-e^{-t}$:

$$\int_0^\infty t^3e^{-t}\,dt=\Bigl[-t^3e^{-t}\Bigr]_0^\infty+3\int_0^\infty t^2e^{-t}\,dt .$$

The bracket means the value at the upper end minus the value at the lower end. At the lower end it is $0$. At the far end $e^{-t}$ wins against each power. For $t=5$ the product $t^3e^{-t}$ is still $0.84$, for $t=10$ it is $0.045$, and for $t=20$ only $0.00002$. So the bracket falls away, and the area for $3$ is three times the area for $2$. In the same way that one is twice the area for $1$, and that is once the area for $0$. All together this gives $3\cdot2\cdot1\cdot1=6$, and with $n$ in place of $3$

$$\int_0^\infty t^n\,e^{-t}\,dt=n! .$$

![Figure 2. The areas under t, t² and t³, each times e^(−t), are 1, 2 and 6.](figs/02-en.svg)

Now look at the left side once more. Nothing in it says that $n$ has to be a whole number. It is as if the machine had a wheel for $n$, and one can turn the wheel to $\frac12$. The area stays finite, because $\sqrt t$ is never more than $1+t$, and for $1$ and for $t$ the areas are finite.

## The wheel stands at one half

For $x!$ we take from now on the area with $t^x$, for each $x$ for which it is finite. This is an agreement, and nobody has to prove it. It is a good one, because it keeps the rule: by parts one gets $x!=x\cdot(x-1)!$ again, between the whole numbers too. One could draw other curves through the points that keep the rule, with waves between them. But if one also asks that the curve of $\ln(x!)$ never bends downwards, only ours is left. That is a theorem, and we take it on trust.

So box $14$ needs the area under $\sqrt t\,e^{-t}$. The professor changed the variable, $t=x^2$ and $dt=2x\,dx$. Then $\sqrt t=x$, and

$$\bigl(\tfrac12\bigr)!=\int_0^\infty\sqrt t\,e^{-t}\,dt=\int_0^\infty x\cdot2x\,e^{-x^2}\,dx .$$

Once more we go by parts. The factor $2x\,e^{-x^2}$ has the tool $-e^{-x^2}$, and the factor $x$ has the derivative $1$:

$$\int_0^\infty x\cdot2x\,e^{-x^2}\,dx=\Bigl[-x\,e^{-x^2}\Bigr]_0^\infty+\int_0^\infty e^{-x^2}\,dx .$$

The bracket is $0$ at both ends. What remains is one half of the bell curve. The area of the whole bell is $\sqrt\pi$, as the last tale found with a hill of sand. So

$$\bigl(\tfrac12\bigr)!=\tfrac12\sqrt\pi\approx0.8862 .$$

![Figure 3. The area under √t times e^(−t) is as large as one half of the bell.](figs/03-en.svg)

The digger wrote "$\frac12\sqrt\pi$" in box $14$, and it just fitted. From this one value the rule gives the next ones.

| $x$ | $0$ | $\frac12$ | $1$ | $\frac32$ | $2$ | $\frac52$ | $3$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $x!$ | 1 | 0.8862 | 1 | 1.3293 | 2 | 3.3234 | 6 |

For example $\bigl(\frac32\bigr)!=\frac32\cdot0.8862\approx1.3293$. Between $0$ and $1$ the curve sags a little. Its lowest point is near $0.46$, with the height $0.8856$. And to the left it ends at a wall. At $-1$ the area would be that under $\frac{e^{-t}}t$, and near $0$ this is as endless as the area under $\frac1t$. So $(-1)!$ has no value.

![Figure 4. The curve of x!. It goes through all the points, sags between 0 and 1, and climbs up a wall at −1.](figs/04-en.svg)

## The hump at ten

On Friday the form came back. The office had no objection to $\pi$. But now it wished to plan ahead, and it asked for the orders of $100$ wells. This is a number with $158$ digits, and the box had room for eight.

The same machine helps, if one looks at the shape of the area. Let us begin with $10!$, the area under $t^{10}e^{-t}$. The derivative is $t^9e^{-t}(10-t)$. So the curve goes up as far as $t=10$ and down after that. It is a hump, and its top has the height $10^{10}e^{-10}=\bigl(\frac{10}e\bigr)^{10}\approx453\,999$. For each $n$ the top is at $t=n$ and $\bigl(\frac ne\bigr)^n$ high.

How wide is the hump? We stay with $10!$ and go $2$ to the right of the top, to $t=12$. The height there, divided by the height of the top, is

$$\frac{12^{10}\,e^{-12}}{10^{10}\,e^{-10}}=\Bigl(1+\frac2{10}\Bigr)^{10}e^{-2}\approx0.838 .$$

In the same way one gets $\bigl(1+\frac un\bigr)^ne^{-u}$ for $n!$ and the place $t=n+u$. To see what this is, take the logarithm. It is $n\ln\bigl(1+\frac un\bigr)-u$.

For a small $h$ the number $\ln(1+h)$ is nearly $h-\frac{h^2}2$. For $h=0.1$ the two are $0.0953$ and $0.0950$. (Their derivatives $\frac1{1+h}$ and $1-h$ are nearly the same too.) We put in $h=\frac un$:

$$n\Bigl(\frac un-\frac{u^2}{2n^2}\Bigr)-u=-\frac{u^2}{2n} .$$

This was the logarithm. So near the top the hump looks like

$$e^{-u^2/(2n)} .$$

That is a bell! For $n=10$ one can compare them.

| Place $u$, counted from the top | $-4$ | $-2$ | $0$ | $2$ | $4$ |
|---|---:|---:|---:|---:|---:|
| Hump divided by its height | 0.330 | 0.793 | 1 | 0.838 | 0.530 |
| Bell $e^{-u^2/20}$ | 0.449 | 0.819 | 1 | 0.819 | 0.449 |

Near the top the two are close, and they get closer as $n$ grows. For $n=10$ the hump is about half as high as its top at $u=4$, with $0.530$ against $0.449$. For $n=100$ this happens at $u=12$, and there it is $0.513$ against $0.487$.

![Figure 5. The hump for 10, divided by its height, and the bell beside it. The hump leans a little to the right.](figs/05-en.svg)

The bell $e^{-u^2/(2n)}$ is the bell $e^{-x^2}$ stretched by $\sqrt{2n}$, so its area is $\sqrt{2n}\cdot\sqrt\pi=\sqrt{2\pi n}$. Times the height of the top this makes

$$n!\sim\sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n .$$

This is **Stirling's formula**. The sign $\sim$ says: divide the left side by the right side, and the quotient goes to $1$ as $n$ grows. That the sides of the hump do no harm, where it does not look like a bell, needs a proof with bounds. We leave it out and take it on trust. But one can calculate how good the formula is.

| $n$ | $1$ | $2$ | $5$ | $10$ |
|---|---:|---:|---:|---:|
| $n!$ | 1 | 2 | 120 | 3 628 800 |
| Formula | 0.922 | 1.919 | 118.02 | 3 598 696 |
| $n!$ divided by the formula | 1.0844 | 1.0422 | 1.0168 | 1.0084 |

At $10$ it is too small by $30\,104$. This difference even grows with $n$. But compared with $n!$ it gets smaller and smaller, and the quotient in the last line goes to $1$. For $100$ wells the formula gives $9.32\cdot10^{157}$, and the true number begins with $9.33\cdot10^{157}$. The error is less than one in a thousand, and it fits into the box.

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
|     A bell stood broad and high.
:::

The office thanked him and sent the last page. There one had to fill in the total for a well whose price followed no formula. There was only a list of measured prices, one for each metre, and a note in red: "The total is needed today before noon." The digger looked at the box with the tools, and then at the clock. What does one do if there is no formula at all?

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

$\Gamma$ is the Greek capital letter gamma. It is shifted by $1$ against the factorial. The sign $\sim$ speaks only of the quotient. The difference of both sides may grow. The letter $t$ is the variable under the integral, and $x$ stands still while one adds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $n!=\int_0^\infty t^ne^{-t}\,dt$ | A machine with a wheel for $n$ | A factorial without counting |
| $\bigl(\frac12\bigr)!=\frac12\sqrt\pi$ | Box fourteen | One half of the bell comes back |
| The rule $x!=x\cdot(x-1)!$ | Integration by parts | From one value all others a whole step away |
| The hump at $t=n$ | A hill that looks like a bell | The size of $n!$ |
| Stirling's formula | $158$ digits in a small box | Large factorials with a small relative error |

## Think about it

1. What is $\int_0^\infty t^4e^{-t}\,dt$, and what is $\bigl(\frac72\bigr)!$? You may use $\bigl(\frac52\bigr)!\approx3.3234$.
2. Why is $\bigl(-\frac12\bigr)!=\sqrt\pi$? Use the rule with $x=\frac12$. Is the area finite, although $\frac1{\sqrt t}$ is endlessly high at $0$?
3. From $n!$ to $(n+1)!$ one multiplies by $n+1$. Make this step in two halves, with $\bigl(n+\frac12\bigr)!$ in the middle. For a large $n$ both halves multiply by nearly the same number, so each by about $\sqrt n$. (For $n=100$ the first half multiplies by $10.037$.) Write $n!$ and $\bigl(n+\frac12\bigr)!$ as products and find what this says about $\frac21\cdot\frac23\cdot\frac43\cdot\frac45\cdot\frac65\cdot\frac67\cdots$

::: {.answers}
**Answers.** 1. $4!=24$. And $\frac72\cdot3.3234\approx11.632$. 2. $\bigl(\frac12\bigr)!=\frac12\cdot\bigl(-\frac12\bigr)!$, so it is $2\cdot\frac12\sqrt\pi=\sqrt\pi\approx1.772$. Yes: near $0$ the area under $\frac1{\sqrt t}$ is finite, and far out $e^{-t}$ takes care of it. 3. By whole steps up from $\frac12$ one gets $\bigl(n+\frac12\bigr)!=\bigl(\frac12\bigr)!\cdot\frac32\cdot\frac52\cdots\frac{2n+1}2$. The half step says that this is about $\sqrt n\cdot n!$, and $n!=\frac22\cdot\frac42\cdots\frac{2n}2$. Divide, and all the twos below cancel: $\bigl(\frac12\bigr)!\approx\sqrt n\cdot\frac23\cdot\frac45\cdots\frac{2n}{2n+1}$. Now square both sides. On the left stands $\frac\pi4$. On the right stands our product up to $\frac{2n}{2n+1}$, times $\frac n{2n+1}$. For $n=2$ one can see it: $2\cdot\bigl(\frac23\cdot\frac45\bigr)^2=\bigl(\frac21\cdot\frac23\cdot\frac43\cdot\frac45\bigr)\cdot\frac25$. The last factor goes to $\frac12$. So $\frac\pi4$ is half of the endless product, and the product goes to $\frac\pi2$. It is slow: after $20$ factors it is $1.534$ in place of $1.571$. This is the **product of Wallis**.
:::

## History notes

**Stirling filled in the box.** In 1730 James Stirling published a book about series and about values between the terms of a sequence. One of his examples is a sequence in which each term is the one before, multiplied by the number of its place, so the terms are the factorials. He asked for the value halfway between the first two, and calculated it to ten decimal places. It is our $\frac12\sqrt\pi$. The same book holds the formula for large factorials that has his name today.

*Source: J. J. O'Connor and E. F. Robertson, "James Stirling", MacTutor.*

**A friend helps out.** In the same year Abraham de Moivre knew that $n!$ grows like $\sqrt n\,\bigl(\frac ne\bigr)^n$ times a fixed number, but he did not know which number it is. Stirling wrote to him about his own work. De Moivre said later that he had gone no further until his "worthy and learned friend" found it: the number is $\sqrt{2\pi}$, the area of a bell.

*Source: J. J. O'Connor and E. F. Robertson, "Abraham de Moivre", MacTutor, and K. Conrad, "The Gaussian integral", University of Connecticut.*
