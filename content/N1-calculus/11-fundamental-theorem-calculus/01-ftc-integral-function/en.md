---
title: What Has Gone By until Now
form: 2
quote: "Your now has arrived. Please let us know which one it was."
by: "The clerk of the archive, to the lock"
---

The letter was one line long, and it had no date. *How much water has gone by until now?* it asked. It came from the lock, where people are always in a hurry, and it was meant for the clerk of the archive.

The clerk had what he needed. In the east room of the archive lies the book **How Fast**. Beside it a pen on a float writes, day and night, how fast the river flows. In the west room lies the book **How Much**. It is for the water that has gone by, and it was still empty. The clerk is the head of both rooms, and he has a hat for each. So he had put on the first hat, cut the river of the first days of March into strips, as in Chapter 10, and added them up. Then he had changed his hat, written down the sum, and sent it to the lock. He had guessed that now was Monday at noon, and he had put that beside the sum. The card came back with one word across it: *No.* He tried Tuesday. *No.* When Alice and Oliver came in to get warm, he was cutting strips for the fourth now, and the other three lay beside him.

Can you answer a question if you do not know where it ends?

## A page of How Fast

The book counts the time in days from the first midnight of March, and the **flow** in million cubic metres a day. One million a day is about 12 cubic metres each second, so this is not a brook. The days were warm, and snow melted in the mountains. In the first four days the flow rose evenly from 1 to 3. At the time $t$ it was

$$f(t)=1+\frac t2$$

If a river flowed evenly at 2 million a day, 6 million would go by in 3 days: height times width, the area of a rectangle. Our river does not flow evenly. But in a thin strip of time it almost does, and all the strips together fill the land under the curve. So the area of this land is the amount of water. For the first two days it is written $\int_0^2 f(t)\,dt$, and this is read "the integral of $f$ from 0 to 2". The numbers 0 and 2 are the two **ends** of the integral. Schoolbooks call them its limits.

![Figure 1. The book How Fast. The height of the line is the flow. The land under it, from 0 to 2, is the water of the first two days.](figs/01-en.svg)

The upper edge is straight here, so we need no thin strips. We take the width of the land times its mean height, which lies halfway between the height at the left and the height at the right. Why halfway? Draw a level line at that height. Above it, at the right, a small triangle sticks out. Below it, at the left, an equal triangle is missing. Cut off the first, turn it round, and it fills the gap. Now the land is a rectangle.

| Until the end of day | Height at the left | Height at the right | Mean height | Amount |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1.5 | 1.25 | 1.25 |
| 2 | 1 | 2 | 1.5 | 3 |
| 3 | 1 | 2.5 | 1.75 | 5.25 |
| 4 | 1 | 3 | 2 | 8 |

When the table had two rows, Oliver ran ahead. Two days give 3 million, so four days give 6. It was a reasonable guess for a river that flows evenly. But the land of the third and fourth day is higher than the land of the first two, and so it holds 5 million, not 3.

## The end gets a letter

Nothing in the table needs the end to be midnight. Let the end be any time $x$ in these four days. Then the land is $x$ wide, its height is 1 at the left and $1+\frac x2$ at the right, and so its mean height is $1+\frac x4$:

$$F(x)=\int_0^x f(t)\,dt=x\Bigl(1+\frac x4\Bigr)=x+\frac{x^2}4$$

For $x=2$ this gives 3, as in the table. For noon on the third day, $x=2.5$, it gives $2.5+1.5625$, which is 4.0625. And $F(0)=0$, because in no time no water goes by.

This is what the clerk had been missing. He had looked for one number, and the question asks for a number for *each* end. That is a **function**. We call $F$ the **integral function** of $f$: put in the end, and it gives the amount up to that end.

There are two letters under the sign, and they have two jobs. The letter $t$ walks from 0 to the end and says at each step how high the land is. The letter $x$ is the end, and it stands still while $t$ is walking. If you write $x$ for both and then put in 2, the 2 goes to both places. The height is then 2 on both days, and the amount is 4. The right amount is 3.

![Figure 2. The first page of the book How Much. The dots are the four rows of the table. The dashed line is Oliver's guess.](figs/02-en.svg)

::: {.verse}
**Which Now?**

| "How much until now?" asked the man at the lock.
| We answered for nine and for ten by the clock,
| For Monday, for Tuesday, for noon and for night,
| And each one came back, for the time wasn't right.
|
| So send him no number, but send him a line
| With room for the evening, for noon and for nine.
| He looks for his now on the scale down below
| And reads from the curve what he wanted to know.
:::

## Two books, one river

After day 4 it became cold. The flow fell evenly from 3 back to 1, and this took until day 8. Now the amount will go down too, thought Oliver.

It did not. There was less water each day, but it still went by in the same direction. On the fifth day the flow fell from 3 to 2.5. Its mean was 2.75, so 2.75 million were added to the 8. At the ends of the days 5, 6, 7 and 8 the amount was 10.75, then 13, then 14.75, then 16. The curve of How Much goes on climbing, each day a little less steeply.

On the ninth day something odd happened. A little below the archive our river joins a larger one, and the larger one was in flood. It pushed the water back, up past the archive, at 1 million a day. The pen wrote $-1$. Land below the axis is counted as a debt, as in tale 10.5, and at the end of that day the amount was 15.

![Figure 3. The two books, one above the other, for the same nine days. How Fast is highest at day 4. How Much is highest at day 8, where the water turns back.](figs/03-en.svg)

| If How Fast | then How Much |
|---|---|
| is above 0 and rises | climbs, and gets steeper |
| is above 0 and falls | climbs, and gets less steep |
| is 0 for a while | stays level |
| is below 0 | goes down |

## The jump that did not arrive

At the start of the ninth day the water turned so suddenly that the pen jumped, from 1 to $-1$. Does How Much jump there as well?

In these nine days the flow was never more than 3, in either direction. So in five minutes only a little water goes by. The strip for a time $h$ is not larger than a rectangle that is $h$ wide and 3 high, and this rectangle holds $3h$. Now we can bet, as in Chapter 5. You name an error, as small as you like. I must answer with a time so short that the amount changes by less than your error. Say you name a hundredth of a million. I answer with $\frac1{300}$ of a day, because $3\cdot\frac1{300}=\frac1{100}$. That is 4.8 minutes. If two ends are less than 4.8 minutes apart, their amounts differ by less than your hundredth. For an error a thousand times smaller I take a time that is a thousand times shorter. I always have an answer, so $F$ is **continuous** at each place, also at day 8. The jump of How Fast becomes only a corner in How Much.

![Figure 4. The half days before and after day 8. At the left How Fast jumps. At the right How Much has a corner, but no jump.](figs/04-en.svg)

We used one thing: there is a bound that the flow does not pass. For a jump of How Much, some water would have to go by in no time at all, and no bounded flow can do that.

## Since when?

One thing was still open, and Oliver found it. On the back of the third card the keeper of the lock had written a line that nobody had read: *I came here at the end of the second day, and I count from then.* Until then 3 million had gone by, and he had not seen them. So for him each sum of the clerk was too large by 3, and it would have been so on the right day too. His amount is $F(x)-3$. This is the same curve, moved down by 3. At the end of day 8 he has 13, and the archive has 16. Whoever starts at another time gets the same shape at another height.

![Figure 5. One river and two starts. The curve of the lock is the curve of the archive, moved down by 3.](figs/05-en.svg)

So the clerk threw no more numbers at the lock. He drew the curve of nine days on a clean sheet and wrote below it: *Dear Sir, you know when you wrote, and we do not. Find your now on the lower line, and look up. If you count from a later day, take away the amount of that day.* He changed his hat twice, once for each signature.

The next morning there was a card from the lock. It said: *Thank you. And now?*

## The road so far

![Figure 6. From one question to a function. Below are the three things that this function does with a change in How Fast or in the start.](figs/06-en.svg)

::: {.verse}
**Two Books**

| How Fast is plus, and grows: How Much
|     Climbs steeper all the while.
| How Fast is plus, and shrinks: How Much
|     Climbs on in gentler style.
|
| How Fast is nought: How Much lies flat
|     As long as nothing flows.
| How Fast is minus: water turns,
|     And down the How Much goes.
|
| How Fast may make a sudden jump.
|     How Much will only bend,
| For in no time no water comes
|     To add on at the end.
:::

Professor Abel copied the two curves on thin paper and held them against the window, one over the other. How Fast is highest at day 4, and at day 4 How Much is steepest. He asked nobody in particular whether that was an accident.

## The mathematical secret

> **Integral function.** Let $f$ be integrable on $[a,b]$. The integral function of $f$ is $\displaystyle F(x)=\int_a^x f(t)\,dt$ for $a\le x\le b$. In particular $F(a)=0$.
>
> **It is continuous.** If $|f(t)|\le B$ for all $t$ in $[a,b]$, then $|F(y)-F(x)|\le B\,|y-x|$ for all $x$ and $y$ in $[a,b]$.
>
> **Another start.** For each $c$ in $[a,b]$ we have $\displaystyle\int_c^x f(t)\,dt=F(x)-F(c)$.

How to read the signs: **integrable** means that the strips that stay inside the land and the strips that cover it close in on one number, as the boards and the cloth did in Chapter 10. The sign $[a,b]$ means all numbers from $a$ to $b$, with both ends. The letter $B$ is a bound for the size of $f$, and it was 3 in the tale. The bars mean the size without the sign.

Why this is true: pieces of land add up. For $x<y$ the land from $a$ to $y$ is the land from $a$ to $x$ and the land from $x$ to $y$. So $F(y)-F(x)=\int_x^y f$. This piece has the width $y-x$, and its height lies between $-B$ and $B$. So its area lies between $-B(y-x)$ and $B(y-x)$. The answer in the bet is the time $\varepsilon/B$ for the error $\varepsilon$, if $B$ is not 0. This $\varepsilon$, read "epsilon", is the usual letter for the error. The same time is good at each place. In tale 6.4 this was called uniformly continuous.

A function that is integrable has a bound, because the boards and the cloth need one. But a function with a bound need not be integrable. The function that is 1 at each fraction and 0 at all other numbers has no integral, as tale 10.8 shows, and so it has no integral function.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Integral function | A letter without a date, and a curve with all the nows | Answer "how much until $x$" for each $x$ at once |
| Two letters | The walker $t$, and the end $x$ that stands still | Read $\int_a^x f(t)\,dt$ without confusion |
| How Much climbs while How Fast is above 0 | Four cold days on which the amount still grew | Do not take "less" for "back" |
| Below 0 is a debt | The river that was pushed back | See where the amount is highest |
| No jump | In 4.8 minutes at most a hundredth of a million | Know that an integral function is always continuous |
| Another start | The curve of the lock, 3 lower | Compare two books with different beginnings |

## Think about it

1. A tap gives 2 litres a minute for 3 minutes. Then it is closed for 2 minutes. Then somebody takes out 1 litre a minute for 2 minutes. Describe the curve of How Much. Where is it level, and where does it have a corner?
2. At which times had exactly 15 million gone by in the tale? What must a flow do, so that the same amount comes twice?
3. Let $f$ be $-1$ for $t<0$ and $1$ for $t\ge0$, and start at $-1$. Show that $F(x)=|x|-1$ for $x$ from $-1$ to $1$. What has become of the jump?

::: {.answers}
**Answers.** 1. It climbs in a straight line from 0 to 6, stays at 6 from minute 3 to minute 5, and goes down in a straight line to 4 at minute 7. The corners are at the minutes 3 and 5, where the flow jumps. 2. Once on the way up, on the eighth day: $8+3s-\frac{s^2}4=15$ for $s\approx3.17$ days after day 4, so $x\approx7.17$. And once at the end of day 9. Between two times with the same amount, the flow cannot be above 0 all the time. It is below 0 for a while, or it is 0 all the way. 3. For $x\le0$ the land has the width $x+1$ and the height $-1$, so $F(x)=-x-1$. At $0$ this is $-1$. After that $x$ is added, so $F(x)=x-1$. Both together are $|x|-1$. The jump has become the corner at $0$.
:::

## History notes

**The mean height of a speed.** Nicole Oresme lived in the 14th century. He drew one quantity over another, long before Descartes, and he proved a rule about bodies whose speed grows evenly. Such a body goes as far as a body that moves the whole time at one speed, the speed at the middle of the time. Our table uses the same rule: when the flow grows evenly, the amount is the time multiplied by the flow at the middle of the time.

*Source: J. J. O'Connor and E. F. Robertson, "Nicole Oresme", MacTutor History of Mathematics, University of St Andrews.*

**A long S with two ends.** On 29 October 1675 Gottfried Wilhelm Leibniz wrote that it would be useful to put $\int$ in place of "omn.", which was short for the Latin word for "all". The sign is a long letter S, for "summa". Its two ends came much later. For a long time they were only said in words. Leonhard Euler wrote them in brackets beside the sign. The small letters below and above it, as in $\int_a^b$, come from Joseph Fourier, who used them in his book about heat in 1822.

*Source: "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics, University of St Andrews.*
