---
title: The Three-Point Ruler
form: 2
quote: "I bend, but only as far as three nails can force me, and not one hair further."
by: "The lath"
---

A barrel of water costs one penny, and a barrel that has only been begun costs a penny too. So says the tariff of the Water Office, and by it the keeper had to write his bill on Friday, for the hour from one to two last Sunday.

He had measured well. When the small basin is emptied, the water runs out more and more slowly, and he had written down the flow at each quarter of the hour.

| Time | 1:00 | 1:15 | 1:30 | 1:45 | 2:00 |
|---|---:|---:|---:|---:|---:|
| Flow, in barrels an hour | 1,000 | 800 | 666.7 | 571.4 | 500 |

How many barrels is that for the whole hour? 1,000 would be too many, for the flow was so strong only at the first instant, and 500 too few. If the flow stood still at 800 for a quarter of an hour, 200 barrels would pass. But it never stands still.

Chapter 10 has a picture for this. Draw the time to the right and the flow upwards. A strip a quarter of an hour wide and 800 high has the area 200, and so in this picture an area is a number of barrels. What ran out in the whole hour is the area under the curve of the flow, the **integral**

$$\int_1^2 f(t)\,dt$$

where $f(t)$ is the flow $t$ hours after noon. And of this curve they had five points.

![Figure 1. The five readings and the curve of the flow. The area under it from 1 to 2 is the water of the hour, in barrels.](figs/01-en.svg)

## Planks

The keeper is a man of wood and iron. He drove five nails into the wall of the house, as high as the readings, and laid planks from nail to nail. From here on the curve was a fence, and one could work out its area.

Under a plank lies a strip with a slanting top. Its area is the width times the mean of the two heights. From one o'clock to a quarter past these are 1,000 and 800, the mean is 900, and a quarter of it is 225 barrels. The four strips together gave 697.0. This way of measuring is called the **trapezoidal rule**, after the shape of the strips.

Oliver had used only the first, the middle and the last nail, for two planks are carried sooner than four. He got 708.3. One single plank from the first nail to the last gave 750.

![Figure 2. The same hour under one plank, under two and under four. The planks lie above the curve, and the space between is what they give too much.](figs/02-en.svg)

Which of them is right, and by how much is it wrong? Usually nobody can say, because nobody knows the curve. This once it was different. Professor Abel had seen that all five readings lie on one curve, 1,000 divided by the hours since noon. We believe that it holds between the readings too. Then Chapter 11 has the exact area. It is 1,000 times the natural logarithm of 2, about 693.147 barrels. We take it only for judging the planks. From here on, and in the next tale too, all results are worked out with this curve and rounded only at the end. With the rounded readings of the table the last digit can come out differently.

| Planks | Area | Too much by |
|---:|---:|---:|
| 1 | 750 | 56.9 |
| 2 | 708.3 | 15.2 |
| 4 | 697.0 | 3.9 |
| 8 | 694.1 | 0.97 |

For the last row he had worked out the missing readings from his curve. Two things can be seen here. All the errors lie on the same side. And in each row the error is about a quarter of the one above it.

## Why always too much, and why a quarter?

The curve of the flow sags, like the hanging rope in Chapter 8. Such a curve lies below each straight line between two of its points. A plank is such a straight line, so each plank is too high, and no error can cancel another.

For the quarter, look at one plank and then at two of half its length. Close to a point a curve leaves a straight line about like the square of the distance. We saw this on Thursday with the tangent, and with planks it is the same. If the plank is half as long, the gap under it is about a quarter as high. It is also half as wide, so its area is about an eighth. But now there are two such gaps, and two eighths are a quarter.

![Figure 3. Only the gaps between plank and curve, all in the same scale. Twice as many, half as wide, about a quarter as high.](figs/03-en.svg)

So twice the work gives a quarter of the error. That is not bad, but for one more digit after another it costs a great many nails.

::: {.verse}
**Planks and Laths**

| From nail to nail the planks went straight.
|     The flow sagged down between,
| And so the planks put on the slate
|     More water than had been.
|
| I took two laths that like to bend
|     And pressed them on the nails.
| And what they miss, from end to end,
|     Would hardly fill two pails.
:::

## A lath that bends

"We have enough nails," said Alice. "The wood is too stiff."

She wanted something that bends. The keeper had a thin lath, and it took three people to press it to the first three nails, with the keeper in the middle. Then the cat Euclid walked along the wall, the keeper looked down, and the lath snapped straight and took his cap with it, across the yard and into the basin.

At the second try it held. Through three nails that do not stand in a line there goes exactly one parabola, the simplest bent curve. A real lath does not keep to it exactly, but we shall work as if it did. How much area lies under it?

Take the first three nails, 1,000, 800 and 666.7. A plank from the left one to the right one would have the mean height 833.3. But the middle nail is 33.3 lower than that, so the lath sags by 33.3 in the middle. At the ends it does not sag at all. How much does it sag on average? For a parabola it is two thirds of the greatest sag. Take $1-x^2$ from $-1$ to $1$, with the greatest height 1. By Chapter 11 the area under it is $2-\frac23=\frac43$, and divided by the width 2 this is a mean height of $\frac23$. So the lath has the mean height

$$833.3-\frac23\cdot33.3=811.1$$

and in half an hour 405.6 barrels ran out. The half hour after it gives 287.7 in the same way, and together that is 693.25 barrels.

![Figure 4. One lath over three nails. It lies below the plank by 33.3 in the middle, and by two thirds of this on average.](figs/04-en.svg)

From the same five readings, the planks were wrong by 3.9 barrels, and the laths are wrong by 0.11.

One need not go through the sag each time. Put the plank and the two thirds together, and for each lath there remains a short rule:

$$\text{mean height}=\frac{\text{left}+4\cdot\text{middle}+\text{right}}{6}$$

Try it: 1,000 and 3,200 and 666.7 make 4,866.7, and a sixth of it is 811.1. The middle nail counts four times, because that is where the sag is measured. This is **Simpson's rule**.

## More than was promised

| Pieces | Error of the planks | Error of the laths |
|---:|---:|---:|
| 2 | 15.2 | 1.3 |
| 4 | 3.9 | 0.11 |
| 8 | 0.97 | 0.0074 |

The errors of the laths shrink much faster, from the second row to the third by a factor of about 14. If one goes on, the factor comes nearer and nearer to 16. A lath is made for parabolas, so it had to be better than a plank. But why so much better?

The next kind of curve after the parabola is the cubic, with an $x^3$ in it. Take the middle nail as 0. Then $x^3$ is a seesaw: as much as it lies above 0 on the right, it lies below 0 on the left, and its area is 0. The rule asks left, middle and right, gets $-1$, 0 and 1, and also says 0. Each cubic is a parabola plus some number times this seesaw. So the rule is right for cubics without being made for them. The first power for which it is wrong is $x^4$.

![Figure 5. The seesaw of x³. The two areas cancel, and the two outer nails cancel too.](figs/05-en.svg)

How wrong is it there? One lath from $-1$ to $1$ has the heights 1, 0 and 1. The mean is $\frac26$, and with the width 2 the rule gives $\frac23$. The true area under $x^4$ is $\frac25$, so the error is about 0.267. Now a lath half as wide, from $-\frac12$ to $\frac12$. Its outer heights are $\frac1{16}$, the rule gives $\frac1{48}$, the true area is $\frac1{80}$, and the error is about 0.0083.

That is 32 times smaller: 16 times because the heights are, and twice because the width is. But over the old width one needs two such laths, and so 16 remains. The box below gives an exact bound for all smooth curves, and its number 180 we take on trust.

## Where bending does not help

For all this the curve must have a gentle bend everywhere. On Sunday at noon, when the basin was opened, the flow shot up. Suppose it grew in the first hour like $1000\sqrt t$. This curve starts straight upwards, and the parabola of a lath never does that. With four pieces the laths are wrong by 10.1 barrels here, with eight pieces by 3.6. Twice as many readings make the error only about 2.8 times smaller, and for the planks it is no better.

![Figure 6. A steep start. The lath through three nails cannot follow the curve upwards. After the middle nail it lies a little too high.](figs/06-en.svg)

A corner spoils it as well, for example if somebody pushes the gate half shut at twenty past one. Then one must put a nail exactly at the corner and begin a new lath there. At a steep place one sets the nails closer.

## The road so far

![Figure 7. From the same nails go two ways. With twice as many pieces the straight one divides the error by about 4, the bent one by about 16, as long as the curve is gentle.](figs/07-en.svg)

The bill says 694 pennies. With Oliver's two planks it would have been 709, and somebody would have paid for fifteen barrels that never ran.

At noon the man with the post bag came to fetch it. He looked at the wall for a while. Then he took out the rules of the Office and read aloud from them: bent rulers are not allowed. He wanted a number that had been measured straight, and right to a tenth of a barrel, and he would come again tomorrow at noon. Behind him the lath snapped once more, and this time it broke.

So on Friday evening there was no lath left, and two people had one straight number each, 708.3 and 697.0. Both were wrong. Can one make a better number out of two wrong ones?

## The mathematical secret

> **The trapezoidal rule.** Divide $[a,b]$ into $n$ equal pieces of width $h$, with the heights $f_0,f_1,\ldots,f_n$ at the ends of the pieces. Then
> $$T_n=h\Bigl(\frac{f_0}2+f_1+f_2+\cdots+f_{n-1}+\frac{f_n}2\Bigr)$$
>
> **Its error.** If $\lvert f''(x)\rvert\le M$ on $[a,b]$ and $f''$ is continuous, then $T_n$ is wrong by at most $\dfrac{(b-a)h^2}{12}M$. If $f''\ge0$, then $T_n$ is not too small.
>
> **Simpson's rule.** Let $n$ be even. Then
> $$S_n=\frac h3\bigl(f_0+4f_1+2f_2+4f_3+\cdots+4f_{n-1}+f_n\bigr)$$
>
> **Its error.** If $f$ has four derivatives and $\lvert f''''(x)\rvert\le M$ on $[a,b]$, then $S_n$ is wrong by at most $\dfrac{(b-a)h^4}{180}M$. It is exact for each polynomial of degree at most 3.

How to read the signs: $f''$ is the second derivative, which tells how strongly the curve bends, and $f''''$ is the fourth. The number $M$ is a bound for the size, and each of the two rules has its own. The weight 2 in $S_n$ belongs to the nails where one lath ends and the next one begins, for they count once for each.

Where does the quarter come from? For one piece from $c$ to $d$, integrate by parts twice. The strip under the plank differs from the integral by

$$\int_c^d\frac{(t-c)(d-t)}2\,f''(t)\,dt$$

The factor before $f''$ is 0 at both ends and nowhere below 0, and its area is $\dfrac{h^3}{12}$. There are $n$ pieces, and $n\cdot h=b-a$. What remains is $h^2$, and also the sign: if $f''\ge0$, no piece is too small.

For Simpson's rule the calculation is longer, with three integrations one after another, and we take the number 180 on trust. That $h^4$ stands there and not $h^3$ comes from the seesaw, which has no error.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Area for an amount | A strip of flow and time | Get an hour out of moments |
| Trapezoidal rule | Planks on nails | A first number, and the side of the error |
| A quarter each time | Two gaps, each an eighth | See how far to go |
| Simpson's rule | 1, 4, 1 | The same readings, a much smaller error |
| Seesaw | $x^3$ cancels itself | The reason for the 16 |
| Steep place or corner | The lath cannot follow | Put a nail there, or set them closer |

## Think about it

1. Work out $T_2$ and $S_2$ for $x^3$ from 0 to 2. The true area is 4. Which one is exact, and why?
2. A curve is arched like a bridge, so it lies above its chords. On which side are the planks wrong?
3. A hill is 0 at the left, 9 in the middle and 36 at the right, and it is 6 wide. What do the planks say, and what does the lath say? The curve is $x^2$.

::: {.answers}
**Answers.** 1. The heights are 0, 1 and 8, and $h=1$. $T_2=0+1+4=5$ and $S_2=\frac13(0+4+8)=4$. The lath is exact, because the rule is right for cubics. 2. The planks lie below the curve, so they give too little. 3. Here $h=3$. The planks give $3\cdot(0+9+18)=81$, and the lath gives $\frac33(0+36+36)=72$. The true area is $\frac{6^3}3=72$, and the lath is exact, because $x^2$ is a parabola.
:::

## History notes

**A rod through the bung-hole.** In 1613 Johannes Kepler married for the second time. At the wedding he noticed how the wine barrels were measured: a rod was pushed in at a slant through the bung-hole, and the volume was read from it. He began to wonder how that could work. In 1615 a book by him about the volume of wine barrels came out in Linz, and in it he built on the work of Archimedes. The rule 1, 4, 1 has the name of Thomas Simpson, the son of a weaver from England. He had learned it from Newton, as he said himself.

*Source: J. V. Field, "Johannes Kepler"; J. J. O'Connor and E. F. Robertson, "Thomas Simpson", MacTutor History of Mathematics Archive, University of St Andrews.*
