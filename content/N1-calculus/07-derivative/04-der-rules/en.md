---
title: The Wheels That Drive Wheels
form: 2
quote: "I turn because he turns. He turns because she turns. Ask the river, I'm only small."
by: "A cogwheel with twelve teeth, when asked who was in charge"
---

The dough had reached Oliver's shoes. A minute before, it had been a neat rectangle on the kitchen table, $40$ centimetres wide and $30$ long, and nobody had thought it capable of such a thing. The miller had hooked it to a frame that the new wheel pulled apart, one centimetre a second in the width and two in the length. It was to be a strudel for the whole village. Oliver's task was the flour: he had to sprinkle each bit of table that the dough was about to reach. So he wanted to know how fast its area grows.

He had the two speeds, and an area is width times length. So he multiplied. $1\cdot2=2$, two square centimetres a second, a pinch of flour. The dough stuck to the table, then to the chair, and then it found the shoes. *Where was the mistake?*

## Two strips and a corner

Let us stop the dough at the beginning. It has $40\cdot30=1200$ square centimetres. A second later it is $41$ by $32$, and that is $1312$. It has grown by $112$ and not by $2$. The picture shows where all this comes from.

![Figure 1. What the dough gains in a short time: a strip at the side, a strip along the other side, and a small corner. The corner is drawn too large.](figs/01-en.svg)

After $h$ seconds the width has $h$ centimetres more. This gives a strip that is $30$ long and $h$ wide. The length has $2h$ more, and this gives a strip of $40$ by $2h$. In the corner between them a small rectangle remains, $h$ by $2h$. Oliver had calculated the corner and forgotten the strips.

| Time $h$ | First strip | Second strip | Corner | All, divided by $h$ |
|---|---:|---:|---:|---:|
| 1 second | 30 | 80 | 2 | 112 |
| 1 tenth | 3 | 8 | 0.02 | 110.2 |
| 1 hundredth | 0.3 | 0.8 | 0.0002 | 110.02 |

The strips get ten times smaller when $h$ does, but the corner gets a hundred times smaller. So in the limit the corner is gone, and the strips stay: $30\cdot1+40\cdot2=110$ square centimetres a second. This is the **product rule**. Each side grows along the whole of the other side:

$$(f\cdot g)'=f'\cdot g+f\cdot g'.$$

It is true for any two functions that have a derivative at $a$. The two strips, divided by $h$, are $\frac{f(a+h)-f(a)}h\cdot g(a)$ and $f(a)\cdot\frac{g(a+h)-g(a)}h$, and they go to the two terms of the rule. The corner, divided by $h$, is the first quotient times the change $g(a+h)-g(a)$. The quotient goes to $f'(a)$, and the change goes to $0$, because by Chapter 7.3 a function with a derivative is continuous. So the corner goes to $0$. If one side shrinks, its derivative is negative, and its strip is taken away.

A sum is easier. If two hoppers pour flour into one tub, the speeds are added: $(f+g)'=f'+g'$. If one hopper is made three times as strong, the speed is three times as large: $(c\,f)'=c\,f'$ for each constant $c$.

::: {.verse}
**A Little Flour**

| "The one side grows by one," said he,
| "The other grows by two.
| So once times two is all I see,
| A little flour will do."
|
| The dough grew wide, the dough grew long.
| It gained a hundred more.
| It took a shoe to prove him wrong,
| Stuck firmly to the floor.
:::

## The dough gets thin

There were $2400$ cubic centimetres of dough, and this did not change. Spread over $1200$ square centimetres it was $2$ centimetres thick. How fast does it get thinner? The thickness is $\frac{2400}g$, where $g$ is the area. So we need the derivative of $\frac1g$. Its change can be put over one denominator:

$$\frac1{g(a+h)}-\frac1{g(a)}=-\frac{g(a+h)-g(a)}{g(a+h)\,g(a)}.$$

Divide by $h$. At the top the difference quotient of $g$ appears, and at the bottom $g(a+h)$ goes to $g(a)$, again because $g$ is continuous. So

$$\left(\frac1g\right)'=-\frac{g'}{g^2}.$$

For the dough this gives $-2400\cdot\frac{110}{1200^2}$, about $-0.18$. It loses nearly two millimetres a second. The minus sign says that it gets less, and the square at the bottom says that a dough that is already wide gets thin more slowly.

![Figure 2. The thickness of 2400 cubic centimetres of dough, depending on its area. The slope at 1200 is −1/600: so much thickness in centimetres for one square centimetre more. With 110 square centimetres more in each second this gives the −0.18 centimetres a second of the text.](figs/02-en.svg)

If the upper number changes too, because somebody throws in more dough, then $\frac fg$ is the product of $f$ and $\frac1g$, and we use the product rule:

$$\left(\frac fg\right)'=f'\cdot\frac1g+f\cdot\left(-\frac{g'}{g^2}\right)=\frac{f'g-fg'}{g^2}.$$

In the last step the first piece got $g$ at the top and at the bottom. At the place itself $g$ must not be $0$.

## One more factor

The product rule can also be used again and again. $x^2$ is $x\cdot x$, and each factor has the derivative $1$, so we get $1\cdot x+x\cdot1=2x$. For $x^3$ we take one more factor: $(x^2\cdot x)'=2x\cdot x+x^2\cdot1=3x^2$. With the next factor it is $4x^3$. Each time all the old terms get one more $x$, and one new term comes in. So for each whole number $n\ge1$

$$(x^n)'=n\,x^{n-1}.$$

![Figure 3. A cube grows on three faces at once. Each face has the area x², so the derivative of x³ is 3x².](figs/03-en.svg)

With sums and constant factors this gives the derivative of every polynomial, term by term. For example, $x^3-5x^2+7x$ has the derivative $3x^2-10x+7$. For a polynomial nobody needs a table of short times any more.

## Four times three

On the other side of the kitchen wall stand the gears. On the axle of the water wheel sits a wheel with $48$ teeth. It drives a small one with $12$ teeth, and so this turns $4$ times as fast. On the axle of the small one sits a wheel with $36$ teeth, and that drives another one with $12$, on which the millstone sits. This turns $3$ times as fast again. Euclid lay on the wooden box above the stone. For one turn of the water wheel the stone under him made $4\cdot3=12$ turns.

![Figure 4. From the water wheel to the stone. The numbers on the wheels count their teeth. The factors 4 and 3 are multiplied.](figs/04-en.svg)

It could not be $4+3$, for the second pair takes *each* of the four turns and makes three of it. On a bicycle it is the same: $44$ teeth in front and $11$ behind make $4$ turns of the wheel for each turn of the pedals, and with $2.1$ metres for each turn of the wheel that is $8.4$ metres.

With round wheels the factor is the same everywhere. But the miller also has two pairs of wheels for the sieve that are shaped like the shell of a snail, narrow at one place and wide at another. Each of the three shafts carries a hand on a dial, like a clock, and the dial shows how far the shaft has turned. When the first hand points to $x$, the second points to $y=x^2$. When the second points to $y$, the third points to $y^3$. The factor now depends on the place. When the first hand points to $1$, the first pair has the factor $2x=2$. The second hand then points to $1$ too, and there the second pair has the factor $3y^2=3$. Does the whole have the factor $6$?

| First dial | Second dial | Third dial | Change of the third, divided by that of the first |
|---:|---:|---:|---:|
| 1.1 | 1.21 | 1.771561 | 7.716 |
| 1.01 | 1.0201 | 1.061520 | 6.152 |
| 1.001 | 1.002001 | 1.006015 | 6.015 |

![Figure 5. A piece of one tenth is stretched twice. It gets 2.1 times as long, and then 3.7 times as long again. For shorter pieces the two numbers come nearer to 2 and 3.](figs/05-en.svg)

The last column goes to $6$. This is the **chain rule**: for a function in a function the factors are multiplied. But look at the place. Oliver tried it at $x=2$, took both factors there, $2\cdot2=4$ and $3\cdot2^2=12$, and got $48$. But the third hand points to $(x^2)^3=x^6$, and this has the derivative $6\cdot2^5=192$. What went wrong? When the first hand points to $2$, the second one points to $4$. There the second pair has the factor $3\cdot4^2=48$, and $4\cdot48=192$. Each factor is taken where its own hand points:

$$\bigl(f(g(x))\bigr)'=f'(g(x))\cdot g'(x).$$

## When the middle wheel stands still

Why is it always so? One would like to write the quotient of the whole as a product of two quotients and to cancel the change of the middle wheel. But the middle wheel may stand still while the first one turns. Then its change is $0$, and one has divided by $0$. The trembling line of Chapter 7.3 even crosses its level again and again on the way to the nail.

Here the thread of Chapter 7.2 helps. Let the middle hand point to $b=g(a)$. Put a pin into the graph of the outer function $f$ at $b$, and let $q(y)$ be the slope of the thread from there to the point $y$. Then

$$f(y)-f(b)=q(y)\,(y-b).$$

When $y$ goes to $b$, these slopes go to $f'(b)$, because that is what a derivative is. So we set $q(b)=f'(b)$, and then $q$ is continuous at $b$. The equation holds for $y=b$ too, for then both sides are $0$. Now put $y=g(x)$ and divide by $x-a$, which is not $0$:

$$\frac{f(g(x))-f(g(a))}{x-a}=q(g(x))\cdot\frac{g(x)-g(a)}{x-a}.$$

When $x$ goes to $a$, then $g(x)$ goes to $b$, because $g$ is continuous. So the first factor goes to $q(b)=f'(b)$, and the second goes to $g'(a)$. Nothing was cancelled, and the middle wheel may stand as long as it likes.

What is it good for? The function $(1+x^2)^{10}$ is a polynomial with eleven terms if one multiplies it out. With the chain rule one looks at it from the outside: a tenth power, and in it $1+x^2$. So its derivative is $10\,(1+x^2)^9\cdot2x$.

## The road so far

![Figure 6. The rules of the kitchen and of the gears.](figs/06-en.svg)

::: {.verse}
**Beneath the Cat**

| The water turns the wheel outside,
| The wheel turns something small,
| And that takes others for a ride.
| The stone comes last of all.
|
| The small one turns four times for one,
| The stone three times for that.
| So when the wheel's one turn is done,
| It's twelve beneath the cat.
:::

Oliver was cut out of the dough, and the strudel was eaten without his shoes. Only the miller was not content yet. "Now I know how many turns of the stone I get for one turn of the wheel," she said. "But I sell flour. I know how much I want, and I want to know what it costs me in time." That is the same machine, read from the other end. What happens to a speed when one reads it backwards?

## The mathematical secret

> **Rules.** Let $f$ and $g$ be differentiable at $a$, and let $c$ be a number. Then at $a$
> $$(f+g)'=f'+g',\qquad(c\,f)'=c\,f',\qquad(f\,g)'=f'g+f\,g',$$
> and if $g(a)\ne0$,
> $$\left(\frac fg\right)'=\frac{f'g-f\,g'}{g^2}.$$
>
> **Power rule.** $(x^n)'=n\,x^{n-1}$ for each whole number $n\ge1$.
>
> **Chain rule.** If $g$ is differentiable at $a$ and $f$ is differentiable at $g(a)$, then $f(g(x))$ is differentiable at $a$, with
> $$\bigl(f\circ g\bigr)'(a)=f'\bigl(g(a)\bigr)\cdot g'(a).$$

The sign $f\circ g$ means "first $g$, then $f$", so it is read from the right. With $u=g(x)$ and $y=f(u)$ one also writes $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$. It looks as if $du$ were cancelled. That helps the memory, but the proof goes another way.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product rule | Two strips, and a corner that disappears | Areas, and everything that is "this times that" |
| $\left(\frac1g\right)'$ | The dough that gets thin | Quotients, "this per that" |
| Power rule | The cube with three growing faces | All polynomials, term by term |
| Chain rule | The gears under the cat | A function in a function |
| Its proof | The middle wheel that stands still | A warning not to cancel a zero |

## Think about it

1. For $f\cdot g$ Oliver now says: "The corner is not $0$ after one second, so the product rule is only nearly right." What do you answer?
2. Find the derivative of $\frac{x^2}{x+1}$. How large is it at $1$?
3. Find the derivative of $(2x+1)^5$ at $1$. At which place is the outer derivative taken?

::: {.answers}
**Answers.** 1. The derivative is not the gain in one second. It is the limit of the quotients, and in it the corner has the share $2h$, which goes to $0$. The rule is exact for the speed at the instant. For the gain in a whole second it is an estimate, as in Chapter 7.2. 2. $\frac{2x\,(x+1)-x^2\cdot1}{(x+1)^2}=\frac{x^2+2x}{(x+1)^2}$, and at $1$ this is $\frac34$. The place $-1$ is excluded. 3. The inner function has the value $3$ at $1$, so the outer derivative is taken at $3$: $5\cdot3^4\cdot2=810$.
:::

## History notes

**The mill of Vitruvius.** In the tenth of his books on architecture the Roman Vitruvius describes a water mill. The river drives the paddles of a wheel. On the axle of this wheel sits a drum with teeth, upright like the wheel itself. Beside it lies a second, smaller drum with teeth, and this one is joined to the millstone. Above it hangs a hopper that feeds the grain. So the turning of the river passes through teeth from one drum to the next until it reaches the flour. Each such pair of drums gives one factor, and it is found by counting teeth.

*Source: Vitruvius, "The Ten Books on Architecture", translated by M. H. Morgan, Book X, Chapter V, Project Gutenberg.*

**Rules without reasons.** In a manuscript of 21 November 1675 Gottfried Wilhelm Leibniz wrote down the rule for the derivative of a product. In the autumn of the next year he had the rule for powers, also for exponents that are fractions. He printed the rules in 1684 in the journal Acta Eruditorum, for powers, products and quotients, but without proofs. Jacob Bernoulli called the paper an enigma rather than an explanation. The sign $d$ in it is still in use, as in $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$.

*Source: J. J. O'Connor and E. F. Robertson, "Gottfried Wilhelm von Leibniz", MacTutor.*
