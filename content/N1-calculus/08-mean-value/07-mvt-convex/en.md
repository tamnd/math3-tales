---
title: The Rope That Sags
form: 2
quote: "I can hang straight. I just don't want to be alone up there."
by: "A washing line, when asked about its posture"
---

The trousers had been clean until Oliver hung them up. He had even calculated first. With the waistband pegged to the line, they reach down one metre and ten centimetres. The left hook in the yard is one metre above the ground and the right one a metre and three quarters, and between the hooks it is three metres. So the line climbs evenly by three quarters of a metre, and two metres from the left hook it hangs at a height of $1.5$ metres. That leaves forty centimetres of air under the legs. Then he let go. The last ten centimetres of both legs lay in the mud.

What went wrong, if he knew both ends exactly?

![Figure 1. The yard. The dashed line is Oliver's calculation. The real line hangs lower, and the trousers have reached the ground.](figs/01-en.svg)

## Pull harder

Oliver blamed the knot. A rope that is tight enough is straight, he said, and pulled until the left hook groaned. The line came up by a hand, and it still hung. Then the knot slipped, and all was as before. Alice took a long stick, laid it from hook to hook and measured the height of both.

| Metres from the left hook | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Height of the stick (m) | 1 | 1.25 | 1.5 | 1.75 |
| Height of the line (m) | 1 | 0.75 | 1 | 1.75 |

These heights fit the formula $f(x)=\frac14x^2-\frac12x+1$, and we stay with it. (A real rope follows another formula, and wet trousers pull it down a little more. The numbers would be different, but the ideas of this tale stay true.) Oliver had calculated the stick. It is the chord from one end to the other, and the line lies below it.

How does one get the height of the stick two metres along? The right hook is one metre away, and the left hook two. So the right hook should count twice as much as the left one: two thirds against one third. Such shares are called **weights**. They give the place, $\frac13\cdot0+\frac23\cdot3=2$, and they give the height of the stick there, $\frac13\cdot1+\frac23\cdot1.75=1.5$. This is a **weighted mean**. The line is at $1$ there.

And it isn't only so from hook to hook. Alice put two clothes pegs on the line, anywhere, and held a shorter stick from peg to peg. The line between them was again below the stick. A function whose graph lies nowhere above any of its chords is called **convex**. In symbols: for any two places $x$ and $y$ and any weight $t$ from $0$ to $1$

$$f\big(tx+(1-t)y\big)\le t\,f(x)+(1-t)\,f(y).$$

The place $x$ has the weight $t$, and $y$ has the rest, $1-t$. On the left stands the height of the line, on the right the height of the stick above the same place. With $x=0$, $y=3$ and $t=\frac13$ this says $1\le1.5$, as we have just seen. If the graph lies nowhere below its chords, the function is **concave**. A bridge that is arched upwards is an example. A straight line is both.

![Figure 2. The line and its chord. Two metres along, the left hook has the weight one third and the right hook two thirds. The chord is at 1.5 there and the line at 1.](figs/02-en.svg)

::: {.verse}
**The Washing Line**

| I pulled the line from hook to hook
| And tied it with a bow.
| I laid a stick along to look:
| The line still hung below.
|
| Between two pegs, wherever set,
| It won't come up to meet
| The stick. So that is how they met,
| The mud and trouser feet.
:::

## The slope can only grow

"Convex" doesn't mean "going up". Coming from the left, the line first goes down. So what is it that all sagging curves do? An ant walked along the line from left to right, and Alice wrote down the slopes of the chords, metre by metre.

| Piece | 0 to 1 | 1 to 2 | 2 to 3 | 0 to 3 |
|---|---:|---:|---:|---:|
| Slope of the chord | $-0.25$ | $0.25$ | $0.75$ | $0.25$ |

The slope grows from piece to piece. It can't be otherwise. The stick has the slope $0.25$. At two metres the ant is below the stick, so up to there it has climbed less than the stick. It is just as high as at the left hook, and that is the slope $0$. But at the right hook ant and stick must meet again. So in the last metre the ant has to climb more than the stick, with the slope $0.75$. **On a convex curve the chord of a later piece is never less steep than the chord of an earlier one**, where "steep" counts with its sign, so that down is less than up.

If the pieces are made shorter and shorter, the chords become tangents, and the same holds for the derivative: it grows from left to right, or at least it never falls. On our line it is $f'(x)=\frac12x-\frac12$, from $-\frac12$ at the left hook to $1$ at the right one.

And it works backwards too. Suppose we know only that $f'$ never falls. Take a peg in the middle between two others. By the mean value theorem the left chord has the slope $f'(c)$ at some place $c$ to the left of the peg, and the right chord has the slope $f'(d)$ at some $d$ to the right of it. As $c<d$, the left chord isn't the steeper one. Now suppose that the middle peg were above the stick. Then one would climb to it more steeply than the stick and go on from it less steeply, and the left chord would be the steeper one. So the middle peg isn't above the stick, and the curve is convex.

Whether $f'$ grows is a question that we know already. It grows or stays as it is exactly when its own slope, $f''$, is nowhere below $0$. So **if there is a second derivative, convex means $f''\ge0$ everywhere, and concave means $f''\le0$ everywhere.** Then one line of calculation is enough, and nobody has to try all the pegs.

| Function | $f''$ | The curve |
|---|---|---|
| $x^2$ and $x^4$ | $2$ and $12x^2$, never negative | convex |
| $\frac1x$ for $x>0$ | $\frac2{x^3}$, positive | convex, although it falls |
| $\sqrt x$ for $x>0$ | $-\frac1{4x\sqrt x}$, negative | concave, although it climbs |
| $x^3$ | $6x$, changes its sign at $0$ | concave on the left, convex on the right |
| $\lvert x\rvert$ | none at $0$ | convex all the same |

![Figure 3. Convex, concave, and one after the other. The dashed chord lies above the curve, below it, or changes sides.](figs/03-en.svg)

The last row shows why the definition speaks of chords. The graph of $\lvert x\rvert$ is a V, two sticks that meet in a corner at the bottom. It has no slope there, but it lies below all its chords. Turned over, like a roof, it is concave.

## A broom from below

Oliver wanted to save the trousers and pushed the line up with the handle of a broom. Where the handle touched the line, it lay along it like a tangent. Everywhere else there was air between them, and the line was above. A convex curve lies above each of its tangents:

$$f(x)\ge f(c)+f'(c)\,(x-c).$$

Why? Take $c=2$. There both have the height $1$ and the slope $\frac12$. To the right the slope of the curve is at least $\frac12$. So in the metre up to the right hook it climbs at least half a metre, and the tangent climbs exactly half a metre: $1.75$ against $1.5$. Now walk to the left. There the slope of the curve is at most $\frac12$. So one metre back the tangent has come down by half a metre, and the curve by no more than that: $0.75$ against $0.5$. On both sides the curve stays above.

That is good for two things. Whoever reckons with a tangent instead of a convex curve knows on which side the mistake lies: his result is never too big. And where the tangent is level, the whole curve lies above it. **So on a convex curve a level place is a lowest place, and not only near by.** For our line this is at $x=1$. No other place has to be compared.

![Figure 4. The line with three of its tangents. It lies above all of them.](figs/04-en.svg)

## Two cakes

After so much work there was cake. There were two square ones of the same height, one with sides of $20$ centimetres and one of $40$. Oliver offered Alice a fair exchange, two cakes of $30$. That was the mean, he said, so it was the same. Alice calculated. The small one and the large one have $400+1600=2000$ square centimetres. The two middle ones have $900+900=1800$. She kept hers.

The curve $x^2$ is convex, and that is the reason. Over the middle of $20$ and $40$ the chord is at the mean of the squares, $1000$. The curve is at the square of the mean, $900$. It hangs below, like the washing line. And it isn't about two cakes only. **For a convex function the value at the mean is at most the mean of the values, for any number of places.** This is **Jensen's inequality**. For a concave function it is the other way round.

How does one get from two cakes to three? Take the sides $10$, $20$ and $60$, with the mean $30$. Begin with the two small ones. Their mean is $15$, and $15^2=225$ is at most the mean of $100$ and $400$, which is $250$. Then take the $15$ and the $60$. The $15$ stands for two cakes, so it has the weight two thirds and the $60$ one third, and $\frac23\cdot15+\frac13\cdot60=30$. So

$$30^2=900\ \le\ \tfrac23\cdot225+\tfrac13\cdot3600=1350\ \le\ \tfrac23\cdot250+\tfrac13\cdot3600\approx1367.$$

At the end stands the mean of the three squares. A fourth cake would come in just like the third. The weights needn't be equal either, as long as none is negative and together they make $1$.

![Figure 5. The curve of the cakes. The mean of the two areas is 1000. The area for the mean side is only 900.](figs/05-en.svg)

## The road so far

![Figure 6. From wet trousers to a rule about means.](figs/06-en.svg)

Oliver washed the trousers again. This time he hung them half a metre from the right hook. There the line is at $1.31$ metres, and under the legs there are twenty-one centimetres of air. Euclid checked this. He lay down underneath, exactly where it was dripping, and he blamed Oliver for it.

::: {.verse}
**Two Cakes**

| One little cake, one giant cake,
| Or two of middle size:
| The small one and the large one make
| More cake, to your surprise.
|
| The curve of squares hangs down between
| The cakes at either end.
| So squares with sides that are the mean
| Give less to you, my friend.
:::

Two ends don't tell where a line runs between them. Oliver took this to heart, in his own way. Whoever knows three points of a curve, he decided, surely knows the curve. On the door of the court hung a poster that would show him otherwise. On it there was a formula, and above it stood in big letters: WANTED. What must one ask a formula until one can draw its face?

## The mathematical secret

> **Convex.** A function $f$ is convex on an interval $I$ if $f\big(tx+(1-t)y\big)\le t\,f(x)+(1-t)\,f(y)$ for all $x$ and $y$ in $I$ and all $t$ in $[0,1]$. It is concave if $-f$ is convex.
>
> **Three chords.** Let $f$ be convex, and let $s(x,y)$ be the slope of the chord from $x$ to $y$. For $x<z<y$ we have $s(x,z)\le s(x,y)\le s(z,y)$.
>
> **With derivatives.** Let $f$ be differentiable on an open interval $I$. Then $f$ is convex if and only if $f'$ is increasing. If $f$ is twice differentiable, it is convex if and only if $f''\ge0$ on $I$.
>
> **Tangents.** If $f$ is convex and differentiable on an open interval, then $f(x)\ge f(c)+f'(c)(x-c)$ for all $x$ and $c$ in it.
>
> **Jensen's inequality.** Let $f$ be convex on $I$, let $x_1,\dots,x_n$ be in $I$, and let $t_1,\dots,t_n\ge0$ with $t_1+\dots+t_n=1$. Then
>
> $$f(t_1x_1+\dots+t_nx_n)\le t_1f(x_1)+\dots+t_nf(x_n).$$

The numbers $t$ are the weights. The small numbers below only count: $x_1$ is the first place, $x_2$ the second, and $x_n$ the last. If all weights are $\frac1n$, one gets the usual mean. "Increasing" here allows that $f'$ stays the same for a while.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Convex: below each chord | The stick from peg to peg | Know on which side of a chord the curve runs |
| The slope never falls | The ant on the line | Test it with $f''\ge0$ |
| Above each tangent | The broom from below | Estimate and know the side of the mistake |
| Level means lowest | The deepest place of the line | Find the smallest value of all at once |
| Jensen's inequality | Two cakes against two cakes | Not mix up two kinds of mean |

## Think about it

1. Is $x^4-x$ convex on the whole line?
2. Where is $x^3-3x$ convex, and where is it concave?
3. Show that $(a+b+c)^2\le3(a^2+b^2+c^2)$ for all numbers $a$, $b$ and $c$.
4. Oliver walks three kilometres uphill at $2$ kilometres an hour and the same way back at $6$. He says that this is $4$ an hour on the mean. Is he right?

::: {.answers}
**Answers.** 1. Yes. The second derivative is $12x^2$, and it is nowhere negative. 2. The second derivative is $6x$. So the function is concave for $x\le0$ and convex for $x\ge0$. 3. The function $x^2$ is convex. With three weights of one third Jensen's inequality says $\big(\frac{a+b+c}3\big)^2\le\frac{a^2+b^2+c^2}3$. Multiply both sides by $9$. 4. No. He needs one and a half hours up and half an hour down. That is six kilometres in two hours, at $3$ an hour. The hours for one kilometre are $\frac1x$ at the speed $x$, and $\frac1x$ is convex. So the mean of the hours, $\frac13$, is more than the $\frac14$ of an hour at the mean speed.
:::

## History notes

**The curve that isn't a parabola.** Galileo thought that a hanging chain forms a parabola. Joachim Jungius showed that this is wrong, and his result was printed in 1669, after his death. The true curve was found in 1691, when Jacob Bernoulli had set the problem as a challenge. Leibniz, Huygens and Johann Bernoulli each sent an answer. Huygens had called it "catenary", from the Latin word for a chain. The two curves are easy to confuse, for both of them lie below all their chords.

*Source: J. J. O'Connor and E. F. Robertson, "Catenary", MacTutor, Famous Curves.*

**An inequality from the telephone company.** Johan Jensen never had a post at a university. He worked for the telephone company in Copenhagen until 1924, from 1890 as head of the technical department, and did mathematics in his free time. In 1906 he published the inequality for convex functions that is named after him. Many inequalities that had been proved one at a time turned out to be special cases of it. The one about the square of a mean, which Alice used for the cakes, is among the simplest of them.

*Source: J. J. O'Connor and E. F. Robertson, "Johan Ludwig William Valdemar Jensen", MacTutor.*
