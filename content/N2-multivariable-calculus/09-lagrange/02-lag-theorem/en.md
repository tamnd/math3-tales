---
title: The Price of One Kilometre
form: 2
quote: "Paths moved while you wait. Please do not wait on the path."
by: "Sign on the cart of the mender of paths"
---

"Dear Madam," wrote the Society for Higher Benches, "we have sat on your bench, and we should like to sit higher. Please move the path towards the summit. We pay for each metre of height that the best place gains." The letter had four signatures and a stain of tea, which ran to one side.

The mender of paths does not calculate prices gladly. Oliver does. Since the day of the bench he had carried a number about with him, and he did not know what it was good for.

The path now obeys the rule $x+y=1$: it crosses the map of the hut from the northwest to the southeast, and it passes the east axis $1$ kilometre from the hut. Its best place is $(\frac12,\frac12)$ with $1475$ metres, and there the arrow of the height is $225$ times the arrow $(1,1)$ of the path. That was Oliver's number. If the path is moved, it gets the rule $x+y=c$, and it passes the east axis $c$ kilometres from the hut. We shall measure the moving along this axis. Straight across, from one path to the other, it is less, about $0.71$ kilometres for each kilometre on the axis. For $c=2$ it goes over the summit at $(1,1)$.

What does the best place gain, if $c$ grows a little?

## The bill

"Two hundred and twenty-five metres for a kilometre," said Oliver. He wrote a bill for one whole kilometre and $225$ metres, and the Society paid. Then the path was moved to $c=2$, and the Society went up with a measuring staff.

On the path $x+y=c$ the height depends only on the product $x(c-x)$. If one puts $c-x$ for $y$, one gets

$$h=1200+100\,\big(3c-c^3+3c\,x(c-x)\big)$$

and the product is greatest in the middle, at $x=\frac c2$. So for each $c$ above $0$ and up to $2$ the best place is $(\frac c2,\frac c2)$, and its height is $1200+200\left(3\cdot\frac c2-\left(\frac c2\right)^3\right)$.

| Rule $c$ of the path | Height of the best place | Gain since $c=1$ | Gain for each kilometre on the axis |
|---:|---:|---:|---:|
| 1.01 | 1477.242 | 2.242 | 224.2 |
| 1.1 | 1496.725 | 21.725 | 217.25 |
| 1.5 | 1565.625 | 90.625 | 181.25 |
| 2 | 1600 | **125** | 125 |

![Figure 1. The path is moved towards the summit. The best place wanders along the dashed line.](figs/01-en.svg)

For the whole kilometre the Society had received $125$ metres. It wanted $100$ metres back, and Oliver went very quiet.

But look at the last column from the bottom to the top. The smaller the move, the nearer the gain comes to $225$ metres for a kilometre. Oliver's number is right as the price of the **first** small piece. After half a kilometre the arrow at the best place, $(\frac34,\frac34)$, is only $131.25$ times $(1,1)$, and at the summit the number is $0$. A train that runs at $100$ kilometres an hour now need not be $100$ kilometres away in an hour.

![Figure 2. The height of the best place for each rule c. The straight line is Oliver's bill, and it is right only at its beginning.](figs/02-en.svg)

The number between the two arrows is called the **Lagrange multiplier**, and it is written $\lambda$, a Greek letter with the name lambda. At the bench $\lambda=225$. It says how fast the best height grows when the rule of the path is loosened.

## Why the number is a price

It looks like a lucky chance that a number between two arrows knows what moving costs. Alice took a small step from the bench to the path with the rule $1.01$. Such a step goes $u$ kilometres east and $v$ kilometres north, and $u+v=0.01$. The mountain lifts her by about

$$225u+225v=225\,(u+v)=225\cdot0.01=2.25$$

metres. She may step to the east, to the north or in between. Whatever small step brings her to the new path, the gain is the same, because the arrow of the mountain is a multiple of the arrow of the rule. The step has to raise $x+y$ by $0.01$, and the height follows with $225$ times that.

![Figure 3. Three steps from the bench to the moved path, much enlarged. Each of them lifts by about 2.25 metres.](figs/03-en.svg)

At $(\frac14,\frac34)$ this would not be so. There a step to the east gains more than a step to the north, and no single number could be the price.

We have left out small rests: the table says $2.242$ and not $2.25$. And for a general rule we assume that the best place itself moves smoothly when the path moves. Here we can see that it does, since it is $(\frac c2,\frac c2)$.

## Four steps for a farthest place

Paths are not always so friendly that one can put $c-x$ for $y$. The next order came from a market square with round corners. In units of $10$ metres from the well in its middle, its edge is

$$x^4+y^4=1$$

and the town wants to know how long a rope must be that reaches from the well to every place on the edge. So let us look for the greatest value of $f=x^2+y^2$, the square of the distance.

![Figure 4. The edge of the square, and circles round the well. They touch the edge at the middles of the sides and in the corners.](figs/04-en.svg)

First, is there a farthest place at all? The edge lies inside a bounded field and contains all its border places. On such a set every continuous function has a greatest value. In Chapter 2 such a set was called compact: it is like a meadow together with its fence.

Second, are there places where the arrow of the rule is $0$? It is $(4x^3,4y^3)$, and it is $0$ only at the well, which does not lie on the edge.

Third, at every other best place the arrow of $f$ must be $\lambda$ times the arrow of the rule. Together with the rule these are three equations for the three unknowns $x$, $y$ and $\lambda$:

$$2x=4\lambda x^3\qquad 2y=4\lambda y^3\qquad x^4+y^4=1$$

If neither $x$ nor $y$ is $0$, the first two give $x^2=\frac1{2\lambda}$ and $y^2=\frac1{2\lambda}$. So $x^2=y^2$, and the rule makes $x^4=\frac12$. If $x=0$, the first equation says only $0=0$. Then the rule makes $y$ equal to $1$ or $-1$, and the second equation gives $\lambda=\frac12$. With $y=0$ it is the same the other way round.

Fourth, compare.

| Places | $\lambda$ | $f=x^2+y^2$ | Distance from the well |
|---|---:|---:|---:|
| middles of the sides, like $(1,0)$ | $\frac12$ | 1 | 10 m |
| corners, like $(0.841,\,0.841)$ | $\frac{\sqrt2}2\approx0.707$ | $\sqrt2\approx1.414$ | about 11.9 m |

The corners are the farthest places and the middles of the sides the nearest. A rope of $12$ metres will do. The multiplier did not have to be known beforehand. It is an unknown like the others, and at the end it can be read as a price: if the edge were $x^4+y^4=1.01$, the greatest $f$ would grow by about $0.707\cdot0.01$.

Many books pack the three equations into one function, the **Lagrange function** $L=f-\lambda(g-c)$, where $g=c$ is the rule. Its slopes for $x$, $y$ and $\lambda$ are all $0$ exactly at our solutions. But one should not look for the highest place of $L$. Our solutions are only level places of $L$. From such a place $L$ usually goes up in some directions and down in others, as the ground does at a pass.

## The path with a tip

Why the second step? Once a railway left the mender a path with the rule $y^2=x^3$. It comes in from the east, runs out to a sharp tip at $(0,0)$ and goes back east on the other side. Which place on it lies farthest west?

![Figure 5. The path with a sharp tip. Away from the tip the rule has an arrow square to the path, at the tip it has none.](figs/05-en.svg)

A square is never negative, so $x^3$ is not negative either, and the tip with $x=0$ is the westernmost place. Now the equations. The place is measured by $f=x$, whose arrow is $(1,0)$ everywhere. The rule is $y^2-x^3=0$, and its arrow is $(-3x^2,2y)$. At the tip this is $(0,0)$, and no multiple of $(0,0)$ is $(1,0)$. The equations have no solution here, although the lowest value of $f$ is there. At such a place the rule has no direction that could be compared. So the places with arrow $0$ go on the list by hand, and then they are compared with the others.

Where such numbers are used, the name **shadow price** is common. A bakery wants to earn as much as possible with the flour, the time and the oven that it has. Each of these limits has a multiplier, and it tells how much more money one more kilogram of flour or one more minute would bring. Say that it is $3$ coins for a kilogram of flour. If the baker in the next street sells a kilogram for $2$ coins, it is worth buying some, until the multiplier has fallen to $2$. (Such limits say "at most". The fifth tale is about them.)

## The road so far

![Figure 6. From a letter to a method, and back to the price.](figs/06-en.svg)

The Society got its money back and kept the path. The mender of paths nailed a new sign to her cart.

::: {.verse}
**Small Print**

| The first small step is bought with ease,
| The price is on the door.
| But do not say: "A thousand, please,
| The same as that, and more."
|
| The next step lifts you less than that,
| The third one less again,
| And on the summit, where it's flat,
| The price is nothing then.
:::

On the next morning a second letter lay under the door. Somebody has sawed off a round tower along a slanted board, and now the highest place of its edge is wanted. That edge obeys two rules at the same time. Which of them gets the number?

## The mathematical secret

> **The multiplier rule.** Let $f$ and $g$ have continuous partial derivatives. Let $f$ have a local maximum or minimum on the set $g=c$ at $\mathbf a$, and let $\nabla g(\mathbf a)\neq\mathbf 0$. Then there is exactly one number $\lambda$ with
> $$\nabla f(\mathbf a)=\lambda\,\nabla g(\mathbf a).$$
>
> **The method.** Make sure that there is a best place, for example because the set $g=c$ is compact. List the places of the set with $\nabla g=\mathbf 0$. Solve $\nabla f=\lambda\nabla g$ together with $g=c$. Compare the values of $f$ at all places found.
>
> **The price.** Let $\mathbf a(c)$ be a best place for the rule $g=c$, let it depend differentiably on $c$, and let $M(c)=f(\mathbf a(c))$. Where the multiplier rule holds with the number $\lambda(c)$,
> $$M'(c)=\lambda(c).$$

How to read the signs: $\mathbf a$ is a place with the coordinates $(x,y)$ or with more of them. A compact set is bounded and contains all its border places, like a field together with its fence. $M(c)$ is the best value that the rule $c$ allows, and $M'(c)$ is its derivative. There is at most one $\lambda$, because two different multiples of an arrow that is not $0$ are different. The price follows from the chain rule: $M'(c)=\nabla f\cdot\mathbf a'(c)=\lambda\,\nabla g\cdot\mathbf a'(c)$, and since $g(\mathbf a(c))=c$ holds for all $c$, the last dot product is $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lagrange multiplier $\lambda$ | The number between two arrows | Turn the touching into equations |
| $\lambda$ as a price | 2.25 metres for the first 10 metres of moving | Know what it brings to loosen a rule |
| Price of the first piece | Oliver's bill | Not to multiply a price by a whole kilometre |
| Four steps | The rope from the well | Find the best place and prove it |
| Lagrange function | Three equations in one pocket | Remember the equations |
| Places with arrow 0 | The path with a tip | Not to lose a best place |

## Think about it

1. The path has reached $c=1.5$, and the best place is $(0.75,0.75)$ at $1565.625$ metres. About how much does the best height gain if $c$ grows by $0.02$? Why would it be careless to multiply by $0.5$?
2. Find the greatest and the lowest value of $f=x+y$ on the circle $x^2+y^2=2$ with the four steps.
3. Somebody writes the rule $x+y=1$ as $2x+2y=2$. The best place stays the same. What happens to $\lambda$?

::: {.answers}
**Answers.** 1. The price there is $131.25$ metres for a kilometre, so about $131.25\cdot0.02=2.625$ metres. For $0.5$ we would get more than $65$ metres, but only $1600-1565.625=34.375$ metres are left to the summit. 2. The circle is compact, and its arrow $(2x,2y)$ is not $0$ on it. From $1=2\lambda x$ and $1=2\lambda y$ follows $x=y$, so the places are $(1,1)$ with $\lambda=\frac12$ and the value $2$, and $(-1,-1)$ with $\lambda=-\frac12$ and the value $-2$. 3. The arrow of the rule becomes $(2,2)$, so $\lambda=112.5$. It is now the price for each unit of the number on the right, when one begins to raise it from $2$. One unit there moves the path only half as far as before, so the price is half as high.
:::

## History notes

**Prices for a plywood trust.** In 1938 a plywood trust in Leningrad asked the mathematician Leonid Kantorovich for help. Eight lathes were to make five sorts of plywood in given shares, and the laboratory of the trust could not find the schedule that gives the most. In July 1939 he published a pamphlet on the organizing and planning of production. In later work he showed how the sharing out of scarce things and their prices belong together. Among the ideas named in praise of him is the meaning of multipliers in economics: a multiplier tells what one more hour on a lathe would be worth.

*Source: "Leonid Vitalyevich Kantorovich", MacTutor History of Mathematics Archive.*
