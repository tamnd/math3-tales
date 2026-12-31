---
title: Slide Down the Tangent
form: 2
quote: "They tell me that I am long. Nobody has asked me how long, and I have come twenty minutes early."
by: "The letter from the Water Office"
---

The letter had been under way for three days, and now it was in a hurry. How deep does your ball float? the Water Office wrote. Ten digits, please, and by noon today. The man with the post bag sat down on the doorstep to wait for the answer. It was twenty to twelve.

The Office makes such balls for all the sluices of the river, and a table was to be printed. On Tuesday they had found the depth to a tenth of a millimetre here, by halving. The depth $d$, in decimetres, is the number between 1 and 2 for which

$$d^2(3-d)-2.4=0$$

Below 0 the ball is not deep enough, and above 0 it is too deep. For ten digits by halving they would need about thirty steps, Alice reckoned. A step takes three minutes, and that is an hour and a half.

At least the keeper had a machine with enough windows. He pulled the blanket off a second brass box in the corner, the big one, which holds twelve digits. It is turned with a crank like the one on a well, and so the keeper turned it himself.

## The curve says more than yes and no

"You ask the curve a question," said Professor Abel, "and then you listen to half of the answer."

What did he mean? In the middle of the first piece, at 1.5, the curve had answered 0.975. From this, halving takes only the word "too deep" and throws the 0.975 away. But a curve that is 0.975 too high has some way to go down to 0, and we can also find out how steep it is there. The left side is $3d^2-d^3-2.4$. The derivative of $d^2$ is $2d$, and that of $d^3$ is $3d^2$, so together it is $6d-3d^2$, and at 1.5 this gives 2.25. So a short way to the left brings the height down by about 2.25 times as much.

If the curve went on straight from here, it would reach 0 further left by

$$\frac{0.975}{2.25}\approx0.4333$$

that is, at the place $1.5-0.4333=1.0667$. The straight line that touches the curve and has its slope is the **tangent**. For a straight line one division tells where it is 0, and for our curve we have no such short way. So we walk down the tangent instead, and see where we arrive.

![Figure 1. The curve and its tangent at 1.5. The tangent reaches 0 at about 1.0667. The curve reaches it a little further to the right.](figs/01-en.svg)

We do not arrive at the zero of the curve, because the curve bends and the tangent does not. But we are nearer than before, and there we can do the same again: a new height, a new slope, a new tangent. This is **Newton's method**:

$$\text{new place}=\text{old place}-\frac{\text{height}}{\text{slope}}$$

The height is the value of the left side, with a minus below 0. The keeper turned the crank, Oliver read the windows aloud, and Alice wrote.

| Slide | Place | Height there | Slope there | Go back by |
|---:|---:|---:|---:|---:|
| 1 | 1.5 | 0.975 | 2.25 | 0.4333333333 |
| 2 | 1.0666666667 | −0.2002962963 | 2.9866666667 | −0.0670634921 |
| 3 | 1.1337301587 | −0.0012011213 | 2.9463487339 | −0.0004076643 |
| 4 | 1.1341378230 | −0.0000000667 | 2.9460211333 | −0.0000000227 |
| 5 | 1.1341378457 | 0.0000000000 | | |

To go back by −0.067 means to go forward by 0.067. After the first slide they stood too far to the left, so the second one went to the right.

It was six minutes to twelve. Four slides of three minutes, and all ten digits stood there. Oliver knocked on the brass, because he thought that something was stuck.

![Figure 2. Three looks at the same zero, each one through a stronger glass: the second shows a piece 100 times shorter than the first, and the third one 20,000 times shorter than the second. The dots are the places after the first, the second and the third slide.](figs/02-en.svg)

::: {.verse}
**The Board**

| The hill was bent, the way was long.
|     I laid a board to slide.
| I slid, and landed slightly wrong,
|     A little to one side.
|
| I laid a second where I stood,
|     And then the miss was small.
| The third one landed where it should:
|     I saw no miss at all.
:::

## Why it gets faster

Halving makes the error half as big each time. The rule on the enamel plate made it about two thirds. Here something else is going on. Look at the errors, which one can write down afterwards, when the depth is known:

| Place after | Error, about | Zeros after the point |
|---|---:|---:|
| 1 slide, 1.0667 | 0.067 | 1 |
| 2 slides, 1.1337 | 0.00041 | 3 |
| 3 slides, 1.1341378230 | 0.000000023 | 7 |

The reason is the way in which a curve leaves its tangent. At the point where they touch, both have the same height and the same slope. So close to it they hardly differ, and the gap between them begins very slowly. The simplest example is the curve $y=x^2$ at 0, where its tangent is the level line. At the distance 0.1 the curve is 0.01 above it, and at the distance 0.01 only 0.0001. Ten times nearer, and the gap is a hundred times smaller. It grows like the square of the distance, and with our curve it is about the same.

Try it at the second slide. The place 1.0667 is 0.0675 away from the zero. On this way the tangent climbs by $2.9867\cdot0.06747$, about 0.2015. It began at the height −0.2003, so at the zero it stands at 0.0012, while the curve is at 0 there. This is the gap, and it is about a quarter of the square of 0.0675, which is 0.0046. It rises with a slope of about 3, so it reaches 0 at a place that is wrong by $0.0012:3$, and that is 0.0004. The table says the same.

![Figure 3. The gap between the curve and its tangent at 1.5. Half the distance leaves less than a third of the gap here, and closer to the point about a quarter.](figs/03-en.svg)

The same happens at each slide. The new error is the square of the old one, times a number that hardly changes any more once we are near. Here it is about 0.14. So an error below one hundredth becomes one below a ten-thousandth, and this becomes one below a hundred-millionth. Two zeros after the point become at least four, and four become at least eight. The good digits roughly double with each slide.

That is also why the man on the doorstep need not wait for a sixth line. The last move was 0.0000000227, and what is still missing is about the square of this. That is far behind the last window.

## Oliver starts with care

There were six minutes left. A number that one has found twice is worth more, said Oliver, so he would find it again from another side. And he would do it with more care. The first time they had begun at 1.5, with the ball three quarters under the water. He would begin where it hardly dips in, at 0.1.

At 0.1 the curve is 2.371 too low, and its slope is 0.57. So go forward by $2.371:0.57$. The keeper turned, and in the windows stood

$$4.2596491228$$

The ball is 2 decimetres thick. By Oliver's number it would float with its top more than 22 centimetres under the water.

"Then it isn't floating," said the keeper. "I know that sort."

![Figure 4. The start at 0.1. The curve is nearly flat there, so its tangent goes a long way before it reaches 0. The ball ends at 2.](figs/04-en.svg)

Nobody had turned the crank wrongly. Near 0 the curve is almost flat, and an almost flat line needs a long way for a small rise. At 0 itself the slope is 0. There the tangent is level, it does not reach the height 0 at all, and the rule asks for a division by 0. At 2 it is the same. The new error is about the square of the old one only when the slope is not close to 0 and the start is already near. The square of a big error can be bigger still.

Oliver was stubborn, and in the afternoon the keeper had to go on turning for him. The places came down in good order: 3.3850, 2.9007, 2.7011, 2.6625, 2.6611. Then they stood still, and the last digits came as fast as before. He had found a zero. The equation has three, and one of them is near 2.6611. The equation does not know that there is no ball up there. We had said it at the beginning, with the words "between 1 and 2", and the slide does not listen to such words.

![Figure 5. The curve has three zeros. The ball knows only the part between 0 and 2, and in it there is one.](figs/05-en.svg)

## First the ladder, then the slide

So we have a slow method and a fast one. The slow one keeps the zero between two posts, and the fast one may run away from it.

"I have a ladder and I have a slide," said the keeper. "I don't ask which is better."

First halve, until the zero is caught in a short piece where the curve is steep all the way. Then slide. On Tuesday the tenth middle was 1.1337890625. One slide from there gives 1.1341378291, and a second one gives all ten digits. That makes ten steps on the ladder and two on the slide. If a slide should lead out of the piece all the same, one throws it away and halves once more.

And how short is short enough? For our curve this can be said. Between 0.77 and 1.5 the slope is nowhere below 2.25, and the curve bends so little that the new error is at most two thirds of the square of the old one. The box below shows where the two thirds come from. From each start in this piece, the slide comes to the ball.

## The road so far

![Figure 6. Two roads from the same equation. A good start and a steep curve lead to the zero, and a flat place leads away. The ladder leads to the good start. The dashed arrow says that one can also reach it without the ladder, by luck.](figs/06-en.svg)

At noon the bell rang. On the paper stood 1.134137846, that is one digit before the point and nine after it, and the man put it into his bag and went off with it. Oliver kept the number 2.6611. He said that somewhere there might be a ball for it.

Then Alice saw that the letter had a back. Last Sunday at noon you began to empty the small basin, it said there. How many barrels of water ran out between one o'clock and two? By tomorrow noon. The keeper had measured the flow five times in that hour, and it had been weaker each time. How does one get a whole hour out of five moments?

## The mathematical secret

> **Newton's method.** For $f(x)=0$, choose a start $x_0$ and put
> $$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}$$
> as long as $f'(x_n)$ is not 0.
>
> **The errors are squared.** Let $f(p)=0$, and let $I$ be the interval of all points at most $r$ away from $p$. On $I$ let $f$ be twice differentiable, with $\lvert f'(x)\rvert\ge m>0$ and $\lvert f''(x)\rvert\le M$. Put $K=\dfrac{M}{2m}$. If $x_0$ is in $I$ and $K\lvert x_0-p\rvert<1$, then all $x_n$ stay in $I$, they tend to $p$, and
> $$\lvert x_{n+1}-p\rvert\le K\,\lvert x_n-p\rvert^2$$

How to read the signs: $x_n$ is the place after $n$ slides. $f'$ is the slope, and $f''$ is the slope of the slope. It tells how strongly the curve bends. The number $m$ is a bound below which the slope does not fall, and $M$ is one that the bend does not exceed.

Where does the square come from? The theorem of Taylor from Chapter 9 says for the point $x_n$ and the goal $p$:

$$0=f(p)=f(x_n)+f'(x_n)(p-x_n)+\frac{f''(c)}2(p-x_n)^2$$

with some $c$ between $x_n$ and $p$. The first two parts are the height of the tangent at $p$, and the last one is the gap. Divide by $f'(x_n)$ and use the rule of the method. What remains is

$$x_{n+1}-p=\frac{f''(c)}{2f'(x_n)}\,(x_n-p)^2$$

The fraction in front has at most the size $K$. If $K$ times the old error is below 1, the new error is smaller than the old one, so the next place is in $I$ again.

For the ball, take $r=0.366$. Then $I$ is from about 0.768 to 1.5001. There the slope $6d-3d^2$ is at least 2.249 and the size of $6-6d$ is at most 3.001, so $K<0.67$, and $K$ times the first error is below 0.25.

If the slope at the zero is itself 0, the squaring is lost. For $(x-1)^2$ each slide only halves the error, and the fast method is no better than the ladder.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Newton's method | A board laid on the hill | Find a zero with one division each time |
| Height over slope | How high, and how steep | Tells how far to go back |
| Error squared | One zero, three, seven | Many digits in a few slides |
| The gap | The curve leaves its board slowly | The reason for the square |
| Bad start | Water above the ball | Check that the slope is not near 0 |
| Another zero | A ball that nobody has | Say in which piece you look |
| First halve, then slide | Ladder and slide | Safe and fast |

## Think about it

1. Look for $\sqrt2$ as a zero of $x^2-2$. Start at 1 and do two slides, with fractions. How far is the second result from 1.41421?
2. Start at 0 with $x^3-2x+2$. Where do the slides lead?
3. An error is 0.1, and each new error is at most 2 times the square of the old one. What is certain after three slides?

::: {.answers}
**Answers.** 1. At 1 the height is $-1$ and the slope 2, so the next place is $\frac32$. There the height is $\frac14$ and the slope 3, so we go back by $\frac1{12}$ and come to $\frac{17}{12}$, about 1.41667. That is about 0.0025 too much. 2. At 0 the height is 2 and the slope $-2$, so we go to 1. At 1 the height is 1 and the slope 1, so we go to 0. The slides go to and fro for ever and meet no zero. 3. After one slide at most $2\cdot0.01=0.02$, after two at most $2\cdot0.0004=0.0008$, after three at most $2\cdot0.00000064$, and that is 0.00000128.
:::

## History notes

**Doubling at each operation.** On 17 December 1690 the minutes of the Royal Society in London said that Joseph Raphson had a rule for solving equations, which "doubles the known figures of the Root known by each Operation". By repeating three or four times, it said, he finds them true to numbers of 8 or 10 places. His book came out in the same year. Newton had written down his own version in 1671, with the example $x^3-2x-5=0$, but it was printed only in 1736. The form that is taught today, with a slope in it, is due to Thomas Simpson, who published it in 1740.

*Source: J. J. O'Connor and E. F. Robertson, "Joseph Raphson" and "Thomas Simpson", MacTutor History of Mathematics Archive, University of St Andrews.*
