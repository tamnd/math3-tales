---
title: Sort the Two Sides
form: 2
quote: "Nobody tells me anything. I had to work it out."
by: "Professor Abel, on being asked whether he had heard"
---

Two sheets of paper hung on the door of the wash house. Over the left one Professor Abel had written "What the snow does", and over the right one "What the day does". There was nothing on them yet. The door was there because of the second heap, the one on the southern side, and because of a calculation of Oliver's that lay in pieces in the stove.

This heap also weighed 1,000 tonnes. But on the southern side the sun came over the ridge for the first time on day 0, and since then it has stood higher every day. The stream below the snow showed that on day 5 the heap was losing a tenth of itself per day, and on day 10 a fifth. The part that goes per day is the number of the day divided by 50. With $t$ in days and $y$ in tonnes that is

$$y'=-\frac{t}{50}\,y.$$

Oliver knew what to do with a rule like that. In 17.2 the part was a tenth, and the curve was $1000e^{-t/10}$. So he took the part of today and put it in the same place: $1000e^{-\frac{t}{50}\cdot t}$. For day 10 this gave him 135 tonnes. There were 368.

| Day | Part that goes per day | Oliver's formula | The heap (tonnes) |
|---:|---:|---:|---:|
| 0 | 0 | 1,000 | 1,000 |
| 5 | 0.1 | 607 | 779 |
| 10 | 0.2 | 135 | 368 |
| 15 | 0.3 | 11 | 105 |

![Figure 1. The heap on the southern side, and dashed Oliver's formula. It melts the snow with the sun of today on all earlier days too.](figs/01-en.svg)

His formula reckons on day 10 as if the snow had lost a fifth per day since day 0. But on the days before, the sun was weaker. The old sun has to go into the calculation with its own strength, day by day.

## Two lists

So they sorted. Everything that has to do with the snow goes to the left sheet, everything that has to do with the day to the right one. In the rule the snow $y$ stands on the right side as a factor. We divide by it, and this is allowed because the heap is not 0:

$$\frac{y'}{y}=-\frac{t}{50}.$$

Now the right sheet knows nothing about the snow. And the left one? By the chain rule $\frac{y'}{y}$ is the slope of $\ln y$. On the right stands the slope of $-\frac{t^2}{100}$. So we have two functions with the same slope at each moment. Then their difference does not change (Chapter 8), and from the start we know how large it is: at $t=0$ the left function is $\ln1000$ and the right one is 0. Therefore

$$\ln y=\ln1000-\frac{t^2}{100},\qquad\text{that is}\qquad y=1000\,e^{-t^2/100}.$$

On day 10 this is $1000e^{-1}\approx368$. This is called **separating the variables**.

![Figure 2. The two sheets on the door. On each side stands a slope that needs only its own letter.](figs/02-en.svg)

The professor also writes it in a shorter way: $\frac{dy}{y}=-\frac{t}{50}\,dt$, with a sum sign in front of each side. That looks as if $dy$ and $dt$ were two numbers that one may carry from one sheet to the other. They are not. The line is a shorthand for what we have just done with the chain rule, and it gives the right result for this reason. On the left one adds up over the snow, from 1,000 down to 368. On the right one adds up over the days, from 0 to 10.

![Figure 3. On day 10 both areas have the size 1. On the left the sum runs over the snow, on the right over the days.](figs/03-en.svg)

## The snowball that has no tomorrow

Now that the door was there, Oliver wanted to know what else could be sorted. He took a snowball that rolls down a mountain. A larger one is wider and it is also faster, so for both reasons it picks up more. He put down $y'=y^2$, with $y$ in tonnes and $t$ in days, and let it start at midnight with 1 tonne. That is a rule from paper, not from a mountain.

Dividing by $y^2$ gives $\frac{y'}{y^2}=1$. The left side is the slope of $-\frac1y$, the right side the slope of $t$. At the start $-\frac1y$ is $-1$, so $-\frac1y=t-1$, and

$$y=\frac{1}{1-t}.$$

At noon the ball weighs 2 tonnes, at six in the evening 4. At 21:36 it is 10 tonnes, and a quarter of an hour before midnight it passes 100. And at midnight? There stands $\frac10$. As the hour comes closer, the weight goes beyond each number, and the solution ends. It does not end because somebody stops it. The rule has no gap anywhere, it is as harmless as before, and still there is no value for the next day.

![Figure 4. The snowball reaches each weight before the first day is over. With the rule y' = y it would have 2.7 tonnes at midnight. Below: the snowball that nobody rolls.](figs/04-en.svg)

If it starts with 2 tonnes, the end comes after half a day, and in general after $\frac1{\text{start}}$ days. On a real mountain the snow would run out before that. The rule fails long before midnight, and that is a judgment on the rule. It is not a fault of the calculation.

Lummane had listened from the stove. They asked about the snowball that nobody rolls. It weighs 0 tonnes, and it stays at 0, so it obeys the rule $y'=y^2$ too. But no formula of this kind contains it. Other starts give $\frac{1}{C-t}$ with another number $C$, and a fraction with a 1 on top is never 0. It got lost when we divided by $y^2$, for with $y=0$ one must not divide. So before one divides, one looks for the values at which the snow side is 0. Each of them gives a solution that stands still, and one writes it down first.

## How a village finds out

Oliver had fastened his sheet to the outside of the door as well. In large letters it said: SNOWBALL, INFINITE AT MIDNIGHT. At noon 50 people came past from the market, read it and went home to the village. The village has 500 people.

Professor Abel was delighted, because a rumour also grows by its size. Let $y$ be the part of the village that knows. If each knower told a new person per hour, the rule would be $y'=y$, and after three hours 1,004 of the 500 inhabitants would know. The trouble is that a knower often meets somebody who knows it already. If people meet at random, only the part $1-y$ of the meetings brings something new:

$$y'=y\,(1-y).$$

| Hours after noon | With $y'=y$ | With $y'=y(1-y)$ |
|---:|---:|---:|
| 0 | 50 | 50 |
| 1 | 136 | 116 |
| 2 | 369 | 225 |
| 3 | 1,004 | 345 |
| 4 | 2,730 | 429 |
| 6 | | 489 |

![Figure 5. Dashed: the rumour if each story found a new ear. Solid: in a village of 500 people it bends and levels off.](figs/05-en.svg)

Can this be sorted? We divide by $y(1-y)$. At 0 and at 1 this is not allowed, and these are the two villages where nothing happens: nobody knows, or everybody does. In between, partial fractions help (Chapter 12), for $\frac{1}{y(1-y)}=\frac1y+\frac1{1-y}$. That is the slope side of $\ln y-\ln(1-y)$, or in one piece $\ln\frac{y}{1-y}$.

Behind the logarithm stands something that one can count: how many knowers there are for each person who does not know. At noon that was 50 to 450, or $\frac19$. The logarithm of this ratio has the slope 1, so the ratio is $\frac19e^t$. It grows like capital with interest and never bends. The curve bends only because we look at the part $y$ and not at the ratio:

$$\frac{y}{1-y}=\frac{e^t}{9},\qquad\text{and so}\qquad y=\frac{1}{1+9e^{-t}}.$$

This S is called the **logistic curve**. When does the rumour run fastest? The speed is $y(1-y)$, a product of two numbers with the sum 1, and it is largest when both are $\frac12$, for $(\frac12+d)(\frac12-d)=\frac14-d^2$. That was the case when the ratio was 1, after $\ln9\approx2.2$ hours. A little after two, half of the village knew it, and the rumour ran at a speed of 125 people per hour.

![Figure 6. The speed of the rumour against the part that knows. With few knowers there are few who tell it, with many there are few who can still hear it.](figs/06-en.svg)

::: {.verse}
**The Rumour**

| At noon it was a word or two,
|     At one it filled the square.
| By two o'clock near half of you
|     Had heard it everywhere.
|
| At six it ran from door to door
|     And wore its story thin,
| For those it told had known before
|     And yawned, and asked it in.
:::

The professor calculated until the evening. According to his curve, exactly one person would be left at 20:24 who did not know. He had just begun to wonder who that could be when the baker's boy tore open the door and shouted that a snowball was coming.

## The road so far

![Figure 7. One sorting, three different ends. The solutions that stand still must be found before one divides.](figs/07-en.svg)

It did not come, although all of them looked up at midnight. What came was a cloud. Until now the snow only got less, by its own size and by the sun, and that could be sorted. But when it rains on the heap, something is added that does not ask how much snow is lying there. Under which of the two sheets does one hang the rain?

## The mathematical secret

> **Separable equation.** An equation $y'=g(x)\,h(y)$ with continuous functions $g$ and $h$ is called separable.
>
> **Theorem.** Let $h(y_0)\ne0$. Let $H$ be an antiderivative of $\frac1h$ near $y_0$ with $H(y_0)=0$, and $G$ an antiderivative of $g$ with $G(x_0)=0$. As long as $h(y)$ does not become 0, a function $y$ with $y(x_0)=y_0$ is a solution if and only if
> $$H(y(x))=G(x).$$
> On an interval around $x_0$ there is exactly one such solution.
>
> **Constant solutions.** If $h(c)=0$, then $y=c$ is a solution. The formula does not show it.
>
> **Logistic equation.** For $r,K>0$ and $0<y_0<K$, the equation $y'=ry\left(1-\frac yK\right)$ with $y(0)=y_0$ has the solution
> $$y=\frac{K}{1+\left(\frac K{y_0}-1\right)e^{-rt}}.$$

How to read the signs: $g$ belongs to the right sheet and $h$ to the left one. For the southern heap $g(t)=-\frac t{50}$ and $h(y)=y$. $K$ is the level at which growth stops, for the village the part 1, and $r$ says how fast it starts.

*Proof.* The chain rule gives $\bigl(H(y(x))\bigr)'=\frac{y'(x)}{h(y(x))}$. For a solution this is $g(x)=G'(x)$. So $H(y(x))$ and $G(x)$ have the same slope and the same value 0 at $x_0$, and they are equal. Near $y_0$ the function $h$ has one sign, so $H$ is strictly monotone and can be undone. Therefore the equation fixes $y(x)$ for each $x$ near $x_0$. Going backwards, one gets a solution by the rule for the slope of an inverse function.

The formula of the logistic equation follows as in the village, with the ratio $\frac{y}{K-y}$ instead of $\frac{y}{1-y}$. It is steepest at $y=\frac K2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Separating | Two sheets on a door | Rules that are a product of time and amount |
| Why it works | Two functions with the same slope | Read $\frac{dy}{y}$ as a shorthand for the chain rule |
| $y'=y^2$ | A snowball that ends at midnight | A solution can stop although the rule does not |
| Lost solutions | The snowball that nobody rolls | Look for the zeros before dividing |
| Logistic curve | A rumour in a village of 500 | Growth with a limit |
| The ratio | Knowers for each ignorant person | Turn the S into plain exponential growth |

## Think about it

1. Solve $y'=e^{-y}$ with $y(0)=0$. For which $x$ does the solution exist?
2. Solve $y'=\frac xy$ with $y(0)=1$. Why must we not start with $y(0)=0$?
3. In a pond there is room for 100 fish. At first there are 10, and $r=0.5$ per year. When are there 50? How many are added per year at that moment?

::: {.answers}
**Answers.** 1. Sorting gives $e^yy'=1$, so $e^y=x+1$, for at the start both sides are 1. Thus $y=\ln(1+x)$, and this exists only for $x>-1$. 2. $yy'=x$ gives $\frac{y^2}2=\frac{x^2}2+\frac12$, so $y=\sqrt{1+x^2}$. With $y(0)=0$ the rule would have a division by 0 at the start, so it does not say in which direction to go. 3. The ratio $\frac{y}{100-y}$ is $\frac19$ at first and has the factor $e^{0.5t}$. It is 1 after $2\ln9\approx4.4$ years. The speed there is $0.5\cdot50\cdot\frac12=12.5$ fish per year.
:::

## History notes

**A question about a falling body, May 1690.** Jacob Bernoulli looked for a curve for falling bodies that is called the isochrone. In May 1690 he published his work on it in the *Acta Eruditorum*. He showed that the problem leads to a differential equation, and he solved it by the method that we now call separation of variables. The word "integral" appears there for the first time in the sense of calculus. Six years later he solved a whole family of further equations, and they still bear his name.

*Source: J. J. O'Connor and E. F. Robertson, "Jacob (Jacques) Bernoulli", MacTutor History of Mathematics, University of St Andrews.*

**A curve that nobody asked for.** Pierre François Verhulst, born in Brussels in 1804, published the equation of growth with a limit in 1838. In 1844 he gave the curve the name "logistique" and did not say why. He used it to work out how many people Belgium could have at most, and his answer was 9,400,000. In 1994 there were 10,118,000. His work was forgotten until Raymond Pearl and Lowell Reed came to the same curve in 1920.

*Source: J. J. O'Connor and E. F. Robertson, "Pierre François Verhulst", MacTutor History of Mathematics, University of St Andrews.*
