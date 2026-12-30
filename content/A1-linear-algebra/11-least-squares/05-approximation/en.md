---
title: A Roof for Three Pence
form: 2
quote: "I advise against right angles. The customers who use them never have to buy the same number twice."
by: "The telegraph clerk, who is paid by the number"
---

A telegram to the toymaker costs a penny for each number, and a roof has a great many of them. Henry found this out in the week in which the observatory became thirty years old. He wanted a small wooden model of it for the party, and the only toymaker who could be trusted with it lives where the telegraph wire ends. Two things must be right about the model. The observatory has a round roof, which opens for the telescope. And it has a wall with battlements, which goes up, along, down and along again, for a reason that nobody remembers.

![Figure 1. The observatory with its round roof and its battlements, and the telegram form.](figs/01-en.svg)

Oliver climbed up with a ruler and began to write down the height of the roof for every centimetre. He had filled three forms before Professor Abel asked him who would pay. How few numbers are enough, if the toymaker is to build something that everybody recognizes?

## A roof made of blocks

Alice measured the roof at five places only. The unit is half its width, and $x$ says how far a place is from the middle. (Here $x$ is known. The unknowns will get the letter $c$.)

| Place $x$ | −1 | −0.5 | 0 | 0.5 | 1 |
|---|---:|---:|---:|---:|---:|
| Height | 0 | 0.866 | 1 | 0.866 | 0 |

The roof is half a circle, so the heights are $\sqrt{1-x^2}$. But nobody needs the formula. Five heights read from a ruler are a list of five numbers, and such a list is an arrow, as before.

A toymaker saws simple shapes. Let us give him three: the flat board $1$, the slope $x$ and the bowl $x^2$. Measured at the same five places, each shape becomes a column. To **approximate** the roof means to mix the shapes, $c_0+c_1x+c_2x^2$, so that the sum of the squared misses is as small as possible:

$$\begin{bmatrix}1&-1&1\\1&-0.5&0.25\\1&0&0\\1&0.5&0.25\\1&1&1\end{bmatrix}\begin{bmatrix}c_0\\c_1\\c_2\end{bmatrix}\approx\begin{bmatrix}0\\0.866\\1\\0.866\\0\end{bmatrix}$$

From here on it is the problem of the apple tree. The curve has become a column, the shapes have become columns too, and the unknown amounts, the **coefficients**, are found from the normal equations.

The roof is the same on the left and on the right, and the slope is not. Its dot product with the roof is $0$, and also with the board and the bowl, so $c_1=0$. Two normal equations are left:

$$\begin{aligned}5c_0+2.5c_2&=2.732\\2.5c_0+2.125c_2&=0.433\end{aligned}$$

The second minus half the first is $0.875c_2=-0.933$. So $c_2=-1.07$, and then $c_0=1.08$. The telegram read "1.08, 0, −1.07" and cost three pence. The clerk charged for the $0$ as well. Nothing, he said, is also a number.

![Figure 2. The three shapes and their amounts. The bowl is turned upside down by the minus sign.](figs/02-en.svg)

| Place | −1 | −0.5 | 0 | 0.5 | 1 |
|---|---:|---:|---:|---:|---:|
| Roof | 0 | 0.866 | 1 | 0.866 | 0 |
| $1.08-1.07x^2$ | 0.013 | 0.813 | 1.080 | 0.813 | 0.013 |
| Miss | −0.013 | 0.053 | −0.080 | 0.053 | −0.013 |

## Near, but where?

Those were five places. Nobody had asked what the new roof does between them, and between them it is too narrow at the shoulders. If the whole roof matters, one must measure at more and more places, and count each square with the width of its slice. When the slices become as thin as one likes, such a sum is called an integral, and it is written with a long S:

$$\int_{-1}^{1}\bigl(\text{roof}-\text{mixture}\bigr)^2\,dx$$

The normal equations stay as they were, with integrals in place of sums. But they have another answer, $1.03-0.74x^2$.

| | Squares at the five places | Squares over the whole roof |
|---|---:|---:|
| $1.08-1.07x^2$ | **0.012** | 0.030 |
| $1.03-0.74x^2$ | 0.175 | **0.003** |

Each roof is the best one under its own rule. At five places the two feet of the roof have two votes out of five. In the whole roof they are two points without any width, and so the second roof may end $0.29$ above its seat. So one must decide first where the model has to be like the real roof. Henry wanted no gap under the edge of the model, and he kept the first roof.

![Figure 3. The roof and its two approximations. One is best at the five dots, the other over the whole width.](figs/03-en.svg)

## The clerk grows rich

There had been an earlier telegram. Henry is thrifty, and first he had sent only one number. The best flat board has the mean height, $0.55$, and the toymaker had answered with a sketch of a hatbox. Then came the bowl. Now Oliver wished to add $x^4$ as well, because with it the misses at the five places become $0$. But look at the numbers:

| Shapes | Amounts (the zeros left out) | Which old numbers can stay? |
|---|---|---|
| $1$ | $0.55$ | there are none yet |
| $1$ and $x^2$ | $1.08$ and $-1.07$ | none |
| $1$, $x^2$ and $x^4$ | $1.00$, $-0.38$ and $-0.62$ | none |

With each new shape all the old amounts were wrong. The toymaker threw his work away, and the clerk sold every number again. This happens because the shapes are not at right angles. The board and the bowl have something in common, the flat part, and when the bowl comes in, the board has to give way to it.

If the columns stood at right angles, each amount would be found alone. And a new column at a right angle to all of them could not disturb the old ones, as we saw in the tale of the machine.

## Waves along the wall

For the wall Professor Abel chose other shapes, and he took them from Oliver's bath: a sung tone is a wave of the air. The battlements repeat, so one piece is enough, from the foot of one tooth to the foot of the next. Call this piece one full turn, $t$ from $0$ to $2\pi$, because the rim of a wheel with the radius $1$ is $2\pi$ long. In the first half the wall is up, $1$, and in the second half it is down, $-1$. The shapes are made with such a wheel. A child sits on its rim, starts at the right and rides round against the clock. After the turn $t$ the **sine**, $\sin t$, says how high the child is above the middle, and the cosine, $\cos t$, how far to the right of it. For $\sin 3t$ and $\sin 5t$ the wheel turns three times and five times as fast. So the three waves swing once, three times and five times in this piece.

They measured at twelve places in equal steps. The first place lies half a step after the beginning, so that no place falls on a jump of the wall. Here are the first six. In the other six both waves change their sign, and the products are the same again.

| Place | 1 | 2 | 3 | 4 | 5 | 6 | Sum |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\sin t$ | 0.26 | 0.71 | 0.97 | 0.97 | 0.71 | 0.26 | |
| $\sin 3t$ | 0.71 | 0.71 | −0.71 | −0.71 | 0.71 | 0.71 | |
| Product | 0.18 | 0.50 | −0.68 | −0.68 | 0.50 | 0.18 | **0** |

The dot product is $0$, and it is $0$ for any two of the three waves. This has a reason. A rule of trigonometry, which we borrow here without a proof, says that $\sin t\cdot\sin3t$ is half the difference of two other waves, $\cos2t$ and $\cos4t$. So it is enough to know that each of these has the sum $0$.

Think of twelve children who stand at equal distances around the wheel and pull outwards with equal strength. The wheel does not move, for it would not know in which direction. The pull of each child has two parts, one upwards, which is as large as the child's height above the middle, and one to the right, which is as large as the distance to the right. So the heights add up to $0$, those below the middle with a minus, and so do the distances to the right. The twelve numbers of a wave are such heights or distances. A quicker wave visits the places on the rim in another order, or only some of them and each more often: $\cos4t$ visits three places, four times each. The sum fails to be $0$ only if the wave makes twelve whole swings, or a multiple of twelve, because then it comes back to the same place at every step.

![Figure 4. Twelve equal pulls around a circle cancel. So the heights add up to 0, and the distances to the right too.](figs/04-en.svg)

So the waves stand at right angles, and each amount is one dot product, divided by the dot product of the wave with itself. That is $6$, for the squares of the first line are $0.07$, $0.50$ and $0.93$, and each of them comes four times. For the first wave this is $7.73/6=1.29$. Such an amount is called a **Fourier coefficient**. The waves that swing twice or four times, and the cosines, all get the amount $0$ on this wall.

| Telegram | New number | Squares that are left | Old numbers |
|---|---:|---:|---|
| nothing yet | | 12 | |
| $\sin t$ | 1.29 | 2.05 | |
| $\sin3t$ | 0.47 | 0.71 | stay |
| $\sin5t$ | 0.35 | 0 | stay |

The $12$ is again a ribbon, the squared length of the wall. Each wave cuts its own piece from it and leaves the other pieces alone: $12-6\cdot1.29^2$ is about $2$. The toymaker could begin to saw after the first penny.

![Figure 5. One, two and three waves. The twelve dots are the measured places.](figs/05-en.svg)

::: {.verse}
**Building by Wire**

| The first word said the roof was flat.
| He sawed it, plain and true.
| The second said, "Forget all that,
| Three others now will do."
|
| "Forget it all," the third word said.
| He swept the chips away,
| Put down his saw and went to bed
| At half past ten that day.
|
| Then came a wave, and then one more,
| And each new wave that came
| Found all the others as before
| And left them all the same.
:::

## Horns and wheels

At twelve places the error was $0$, but between the places the wall still rolled like the sea. So take more places and more waves. (The first amount then changes a little, from $1.29$ to $4/\pi=1.27$, because it now belongs to the whole wall.) The squares over the whole wall, measured with the integral, then become as small as one likes. One thing does not go away. Beside every jump the sum of the waves shoots over the top, and with ever more waves the highest point stays near $1.18$, where the wall has $1$. We take this number from the books. A wave has no jump in it. A sum of waves can run up a cliff only at great speed, and it cannot stop at once. The horns become narrower and narrower and keep their height. Least squares does not mind them, because it counts areas and a thin horn has almost none. The toymaker took sandpaper.

![Figure 6. Three waves and twenty-five waves. The horns become narrow, but they stay high.](figs/06-en.svg)

The other trouble was Oliver's. To save time he had looked at the wave $\sin3t$ only four times in a turn, and he wrote down $0,-1,0,1$. These are also the numbers of $-\sin t$, a slow wave that runs the other way. From four looks nobody can tell them apart. In the same way the wheel of a cart in a film seems to turn backwards, when it makes three quarters of a turn between two pictures and the eye believes in one quarter back. This is called **aliasing**: the quick wave travels under a false name. The cure is to look more than twice in each swing of the quickest wave. That is why the twelve places could carry waves up to five swings, and not six.

![Figure 7. Four looks in a turn. The quick wave and the slow one go through the same dots.](figs/07-en.svg)

In much the same way a song is made small enough to be kept in a telephone. The sound is measured about forty-four thousand times in a second, which is more than twice for each swing of the quickest wave that an ear can hear. Then the amounts of the waves are calculated, the large ones are kept, and the small ones are left out. As long as the waves stand at right angles, the ribbon says how large the lost squares are.

## The road so far

![Figure 8. From a curve to a few numbers.](figs/08-en.svg)

::: {.verse}
**The Penny Rule**

| Look at the curve from place to place
| And mix some shapes to match its face.
| If they stand square, then each may say
| Alone how much it has to pay.
| A jump will wear its horns for good,
| However long you saw the wood.
| Look more than twice in every swing,
| Or you will hear the wrong wave sing.
:::

The model came on the morning of the party. The roof had no gap that anybody could see, the horns had been sanded away, and Euclid was the first to sit on it. In the same post there was a letter for Henry from a friend beyond the mountains. He held it by one corner, as one holds a crab. It contained only one small error, he said, and that was what frightened him. But do small errors not stay small?

## The mathematical secret

> **Approximation at given places.** Measure a curve $f$ and the shapes $\varphi_1,\dots,\varphi_n$ at the same places. The measured shapes are the columns of $A$, and the measured curve is $\mathbf f$. If the columns are independent, there is exactly one best list of amounts, the solution of $A^{\mathsf T}A\hat{\mathbf c}=A^{\mathsf T}\mathbf f$. For a whole curve over $[a,b]$, put $\int_a^bf(x)g(x)\,dx$ in place of each dot product.
>
> **Shapes at right angles.** If the columns $\mathbf a_1,\dots,\mathbf a_n$ are at right angles to each other and not zero, then
> $$\hat c_j=\frac{\mathbf a_j\cdot\mathbf f}{\mathbf a_j\cdot\mathbf a_j},$$
> and no amount changes when a new column at a right angle to all of them is added.
>
> **Waves.** Let $N\ge3$ places divide a full turn into equal steps. Then $1$, $\cos jt$ and $\sin jt$ for all whole numbers $j$ with $1\le j<N/2$ give columns at right angles. The dot product of such a column with itself is $N$ for the $1$ and $N/2$ for each wave.

The letter $\varphi$ is a Greek f and stands for a shape. $[a,b]$ means all places from $a$ to $b$. The last line says how the amount of a wave is found: multiply curve and wave place by place, add up, and divide by $N/2$. The amount of the $1$ is the mean of $\mathbf f$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A curve as a column | Five heights read from a ruler | Use least squares for shapes |
| Building shapes | Board, slope and bowl on the bench | Say much with few numbers |
| Near, but where? | The feet of the roof with two votes out of five | Decide what must fit before you calculate |
| Shapes that lean on each other | The clerk who sells every number again | Know why old amounts change |
| Waves at right angles | Children who pull on a merry-go-round | Find each amount with one dot product |
| Horns at a jump | A wave that cannot stop at once on the cliff | Not expect a perfect corner |
| Aliasing | A wheel that turns back in a film | Look more than twice in each swing |

## Think about it

1. A curve is measured at four places in equal steps of a turn, $t=0$, a quarter, a half and three quarters, and it has the heights $1,2,3,2$. Find the amounts of $1$, $\cos t$ and $\sin t$.
2. The toymaker loses the end of a telegram. Which of the two is still useful to him: the beginning "1.29" of the wall, or the beginning "1.08" of the roof?
3. A film shows $24$ pictures in a second. A wheel with one white spoke turns $23$ times in a second. What does one see?

::: {.answers}
**Answers.** 1. The mean is $2$. At the four places $\cos t$ is $1,0,-1,0$, so its amount is $(1-3)/2=-1$. $\sin t$ is $0,1,0,-1$, so its amount is $(2-2)/2=0$. The curve $2-\cos t$ goes through all four points. 2. The "1.29". It is the best amount of the first wave, whether others follow or not. A flat board of the height $1.08$ is higher than the whole roof; alone, the best board is $0.55$. 3. In each picture the spoke is $1/24$ of a turn behind its last place. The wheel seems to turn backwards, once in a second.
:::

## History notes

**A committee that was not happy.** Joseph Fourier wrote about the propagation of heat, and in his work he built up functions out of sines and cosines. His memoir was read to the Paris Institute on 21 December 1807. A committee was to judge it: Lagrange, Laplace, Monge and Lacroix. In 1808 Lagrange and Laplace objected to these very sums of waves, and further explanations by Fourier did not convince them. When the Institute chose the propagation of heat as the subject of its prize for 1811, Fourier sent in the memoir with additions and won, though the report still had complaints. Today such a sum is called a Fourier series, and each of its amounts is one dot product.

*Source: MacTutor History of Mathematics, "Jean Baptiste Joseph Fourier".*
