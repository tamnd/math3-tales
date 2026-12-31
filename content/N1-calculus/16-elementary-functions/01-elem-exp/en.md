---
title: The Tap That Grows
form: 2
quote: "The bath is ready. Kindly leave by the window."
by: "Notice on the door of the big room"
---

On the wheel of the first tap hung a label with two words on it. The second word was *please*. The first one had been washed away.

The label belonged to the old bath house on the Long River, which was to open again after many years. A plumber had come to look at it. She was a small woman with a pencil behind each ear, one for sums and one for corrections, and she believed nothing about a tap until she had seen the pipes behind it. In the tiled wall of the big room there were four taps in a row. Their names had stood on four brass plates, but the plumber had unscrewed all four and thrown them into a bucket. "A name is put on last," she said.

Oliver cannot pass a wheel without turning it. He opened the first tap.

## Ten minutes

There was one litre in the tub below the tap, and it had been there for years. Oliver looked at his watch, and Alice wrote down what she saw. For the first three minutes it was a friendly tap. After five minutes she moved her chair. After ten minutes the plumber waded through the room and closed it, while a wooden stool drifted past. The water stood above Oliver's knees, and he believed that he now knew the first word on the label.

| Minutes since the start | Litres in the tub | Flow at this moment, in litres per minute |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 2.72 | 2.72 |
| 2 | 7.39 | 7.39 |
| 3 | 20.09 | 20.09 |
| 5 | 148.41 | 148.41 |
| 10 | 22,026 | 22,026 |

An honest tap gives the same amount in each minute. This one gives more and more, and Alice's last two columns say how much more: they are the same column. *At each moment the tap gives as many litres per minute as there are in the tub.* It looks into the tub, so to speak, and brings as much again. After twenty minutes there would have been 485 million litres. That is a lake.

![Figure 1. The litres in the tub. A straight line that touches the curve shows the flow of that moment. In one minute the flow brings as much as there is, so each of these lines, followed backwards, reaches the height 0 exactly one minute earlier.](figs/01-en.svg)

How can one work out such an amount? To know how much is in the tub, one has to know the flow. To know the flow, one has to know how much is in the tub. Each waits for the other. Oliver suggested turning the wheel again to see. The plumber took a hammer and opened the wall.

## Behind the wall

Behind the tiles lay a row of pipes, and the row had no end. She put a number on each of them, beginning with 0, and explained them one after the other.

*Pipe 0* is the litre that was there at the start. It asks for something: as long as this litre is in the tub, the tap must give 1 litre per minute.

*Pipe 1* pays for that. It gives 1 litre per minute, so after $x$ minutes it has brought $x$ litres. But now these $x$ litres are in the tub too, and they ask for a flow of their own: $x$ litres per minute.

*Pipe 2* pays for pipe 1. Which amount grows with the speed $x$? In Chapter 7 the slope of $x^2$ was $2x$, so half of it has the slope $x$. Pipe 2 has brought $\frac{x^2}{2}$ litres after $x$ minutes. These ask again.

*Pipe 3* pays for pipe 2. It has to grow with the speed $\frac{x^2}{2}$. The slope of $x^3$ is $3x^2$, so a sixth of it is right: $\frac{x^3}{6}$.

So it goes on. Pipe 4 brings $\frac{x^4}{24}$, and pipe $n$ brings $\frac{x^n}{n!}$, where $n!$ is short for $1\cdot2\cdot3\cdots n$, and $0!$ is 1 by agreement. Each pipe pays for the one before it. Together they bring

$$
\exp x=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\cdots
$$

This endless sum is the **exponential function**, and $\exp x$ is read "exp of x". Here is what the pipes have brought after 1 minute and after 3 minutes, in litres:

| Pipe | 0 | 1 | 2 | 3 | 4 | 5 | 6 | all others | together |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 minute | 1 | 1 | 0.5 | 0.167 | 0.042 | 0.008 | 0.001 | 0.0002 | 2.718 |
| 3 minutes | 1 | 3 | 4.5 | 4.5 | 3.375 | 2.025 | 1.013 | 0.673 | 20.086 |

![Figure 2. The pipes after 3 minutes. The first ones bring more and more, but from pipe 6 on each brings at most half of the one before.](figs/02-en.svg)

::: {.verse}
**The Pipes**

| Pipe nought had brought a litre in
|     And asked to have it paid.
| Pipe one paid up, but what it brought
|     Was one more debt it made.
|
| Pipe two came in and paid for one,
|     Pipe three then paid for two,
| And every pipe, when it was done,
|     Had left a new bill due.
:::

## Two worries about an endless row

Does so much water add up to a finite amount at all? After 3 minutes, pipes 2 and 3 bring more than pipe 1. But look at how one pipe follows from the other: pipe $n+1$ brings $\frac{x}{n+1}$ times as much as pipe $n$. For $x=3$ this is $\frac36$ from pipe 5 to pipe 6, and later it is less. So everything after pipe 5 is less than $\frac12+\frac14+\frac18+\cdots$ of pipe 5, which is one pipe 5 at most. At minute 100 the pipes grow for a long time, but after pipe 199 the same halving begins. *At every minute the row has a finite total*, because sooner or later $n$ is larger than $2x$. It is the ratio test of Chapter 4.

And does the whole sum obey the law of the tap? Chapter 15 allows us to take the slope of such a sum term by term. The slope of pipe 0 is 0, because its litre does not change. The slope of pipe 1 is pipe 0, the slope of pipe 2 is pipe 1, and so on. Put all these slopes in a row, and it is the old row again. As the row has no end, no pipe is missing in it:

$$
\exp' x=\exp x .
$$

If somebody closed all pipes after number 5, the slope would have only the pipes 0 to 4. A row that starts with a litre and stops somewhere is never its own slope.

![Figure 3. One pipe after the other is opened. With pipes 0 and 1 the sum is a straight line and leaves the tap soon. With pipes 0 to 3 it follows the tap for about one minute, with pipes 0 to 6 for more than two.](figs/03-en.svg)

## Adding becomes multiplying

After 2 minutes there are 7.389 litres in the tub. Wait one minute more. The tap treats each of these litres as it treated the first one, and makes 2.718 litres out of it in that minute. So there should be $7.389\cdot2.718$ litres, and that is 20.086, the amount at minute 3. *Adding minutes is multiplying litres:*

$$
\exp(x+y)=\exp x\cdot\exp y .
$$

"Each litre for itself" is a picture, though, and the plumber wanted to see it in the pipes. So let us multiply the pipes of minute 2 by the pipes of minute 1, each with each, and lay the products out in a table. (That endless sums may be multiplied in this way was shown in Chapter 4.) Take the products whose pipe numbers add up to 2:

$$
\frac{2^2}{2}\cdot1+2\cdot1+1\cdot\frac{1^2}{2}=2+2+0.5=4.5 .
$$

That is exactly what pipe 2 brings at minute 3. With letters it is $\frac{x^2}{2}+xy+\frac{y^2}{2}=\frac{(x+y)^2}{2}$. The products whose numbers add up to 3 give $\frac{(x+y)^3}{6}$, and so it goes for each pipe, by the binomial theorem. So the products of the two rows, sorted in this way, are the row of minute $x+y$.

![Figure 4. The table of products for minutes 2 and 1. Each slanted strip adds up to one pipe of minute 3.](figs/04-en.svg)

## Before the start

When was the tub empty? Oliver put the wheel at $-1$, one minute before the start. The table of products did not ask whether a time lies after the start or before it, so the rule for adding holds here too, and it answers at once: $\exp(-1)\cdot\exp1=\exp0=1$. So one minute earlier there was $\frac1{2.718}$, or about 0.37 of a litre. At minute $-4$ the pipes look alarming. The ones with odd numbers now take water away, and the sums jump about like this: 1, −3, 5, −5.67, 5, −3.53, 2.16. A tub with less than nothing in it! But then the jumps get smaller, and the total is $\frac1{\exp4}$, about 0.018 litres, not quite four teaspoons.

![Figure 5. Minute −4, pipe by pipe. The sums jump above and below 0, and the total is a small positive number.](figs/05-en.svg)

So the tub was never empty. For each $x$ the product $\exp x\cdot\exp(-x)$ is 1, so neither of the two can be 0. For $x$ from 0 on, all pipes bring water, so $\exp x$ is at least 1, and before minute 0 it is 1 divided by such a number. The amount is always positive. As it is also the flow, the water always rises.

One number is left over from the first minute. The amount at $x=1$ is called $e$:

$$
e=\exp1=2.71828\ldots
$$

By the rule, $\exp3=e\cdot e\cdot e=e^3$. And $\exp\frac12$, multiplied by itself, is $e$, so it is $\sqrt e$. In the same way the tap agrees with the powers from school for each whole number and each fraction. That is why one writes $e^x$ instead of $\exp x$. For a number like $\sqrt2$, where nobody can say what "multiplied by itself root two times" means, the pipes *decide* what $e^x$ is.

Whatever grows in proportion to its own size follows this tap, only with another clock: money that earns interest at each moment, or yeast in warm dough as long as it has enough sugar.

## The road so far

![Figure 6. The law gives the pipes. From the pipes two roads go out: one to the slope, one to the rule for adding.](figs/06-en.svg)

::: {.verse}
**The Tub**

| The tub said, "I haven't much.
|     One litre, and it's old."
| "I'll bring one litre," said the tap,
|     "A minute, fresh and cold."
|
| "Now I have more," replied the tub.
|     "Then I bring more," it said.
| "Who turned that wheel?" the plumber asked,
|     And Oliver turned red.
|
| Turn back the clock. The water sinks,
|     A cup, a spoon, a stain,
| But never to an empty tub,
|     And that stain grows again.
:::

In the evening, when the floor was dry again, the first order came in. A guest wanted a bath with exactly 100 litres in it. The tap can say how many litres there are after so many minutes. But this guest asks the other way round: after how many minutes must one close it?

## The mathematical secret

> **Definition.** For each real number $x$, the series $\exp x=\sum_{n=0}^{\infty}\dfrac{x^n}{n!}$ converges. Its sum is the exponential function, and $e=\exp1$.
>
> **Slope.** $\exp'x=\exp x$ and $\exp0=1$.
>
> **Rule for adding.** $\exp(x+y)=\exp x\cdot\exp y$ for all real $x$ and $y$.
>
> **What follows.** $\exp(-x)=\dfrac1{\exp x}$. The function is positive everywhere and strictly increasing. For each fraction $r$ we have $\exp r=e^r$, and for each other $x$ the number $e^x$ is *defined* as $\exp x$.

How to read the signs: $\sum_{n=0}^{\infty}$ says "add up for $n=0,1,2,\ldots$ without end". $n!$ is read "n factorial", and $0!=1$. The dash in $\exp'$ means the slope, the derivative of Chapter 7.

Why the row converges: the quotient of two neighbouring terms is $\frac{|x|}{n+1}$, and this goes to 0 for each fixed $x$. So for each $x$ the halving begins at some pipe, and there is no $x$ for which the sum fails. In the words of Chapter 15, the radius of convergence is infinite.

The number $e$ has been in this book before. In Chapter 3 it was the limit of $\left(1+\frac1n\right)^n$, which is about 2.7169 for $n=1000$. It is the same number. If one multiplies the bracket out, the first terms are $1+1+\frac12\left(1-\frac1n\right)+\cdots$, and each term tends to the pipe with the same number at minute 1. That all of them may do so at the same time needs a proof, which is not hard. Here we take it on trust.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\exp'=\exp$ | A tap that brings as much as is there | Everything that grows in proportion to its size |
| $\sum\frac{x^n}{n!}$ | Each pipe pays for the one before | Working out the number, term by term |
| Convergence for each $x$ | The pipes grow, and then they halve | The sum is allowed at every minute |
| $\exp(x+y)=\exp x\exp y$ | Each litre is a first litre | Adding turns into multiplying |
| $\exp x>0$ | A tub that was never empty | One may always divide by $e^x$ |
| $e^x$ for each real $x$ | The pipes decide | A power with the exponent $\sqrt2$ |

## Think about it

1. After 2 minutes there are 7.389 litres. How many are there after 4 minutes, and how many were there at minute $-2$? You need no pipes.
2. Another tub begins with 5 litres and has the same kind of tap. How many litres does it hold after $x$ minutes? What does its pipe 0 look like?
3. Oliver finds a tap that always gives *twice* as many litres per minute as there are in the tub. Which pipes 1, 2 and 3 does it need?

::: {.answers}
**Answers.** 1. After 4 minutes there are $7.389\cdot7.389$, about 54.6 litres. At minute $-2$ it was $\frac1{7.389}$, about 0.135 litres. 2. It holds $5\exp x$, because each of the 5 litres is treated as a first litre. Pipe 0 is 5, and all other pipes are 5 times as thick too. The slope of $5\exp x$ is again $5\exp x$, so the law holds. 3. Pipe 0 asks for 2 litres per minute, so pipe 1 brings $2x$. That asks for $4x$, so pipe 2 brings $2x^2$. That asks for $4x^2$, so pipe 3 brings $\frac43x^3$. These are $\frac{(2x)^n}{n!}$: the tap is $\exp(2x)$, the same tub with a clock that runs twice as fast.
:::

## History notes

**A year of interest.** Jacob Bernoulli met the number $e$ in 1683, and it was about money. He asked what happens if interest is added not once a year but at each moment. So he looked for the limit of $\left(1+\frac1n\right)^n$. With the binomial theorem he showed that it lies between 2 and 3. If a bank pays 100 percent a year and adds it at each moment, one coin becomes about 2.72 coins, and never 3. He gave the number no name, and he did not say that it had anything to do with logarithms.

*Source: J. J. O'Connor and E. F. Robertson, "The number e", MacTutor History of Mathematics, University of St Andrews.*

**Not after himself.** In 1690 Leibniz called the number $b$ in a letter to Huygens. The letter $e$ first appears in a letter that Euler wrote to Goldbach in 1731. Some say that he took it because his own name begins with it, and the historians O'Connor and Robertson call this claim ridiculous. Perhaps it was only the next vowel, because Euler already used $a$ for something else. In his book of 1748 he gave the endless sum of this tale and 18 decimal places of $e$. About twenty terms of the sum are enough for that.

*Source: J. J. O'Connor and E. F. Robertson, "The number e", MacTutor History of Mathematics, University of St Andrews.*
