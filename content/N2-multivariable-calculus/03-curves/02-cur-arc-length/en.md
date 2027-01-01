---
title: The Rope and the Chalk Line
form: 2
quote: "Seven and a half metres is enough for anybody."
by: "Oliver, on his first visit to the shop"
---

A nail stuck out of the left wheel of the cart, right on the rim, and it wrote on walls. Barsev, the mule driver, who starts each step from where he is, had known this for years and thought nothing of it. But today the cart rolled past the long stable, which was freshly whitewashed, and when it had passed there was a grey arch on the wall, as fine as the door of a cathedral.

Perhaps, his mule, looked back at it once and walked on. Barsev looked longer. The arch should stay, he said, with an orange rope nailed along the line, from one foot to the other. "How much rope does one buy for that?"

The wheel had a radius of exactly one metre. So in one turn it rolls $2\pi\approx6.28$ metres along the ground, and that is how far apart the two feet of the arch stand. Its top is two metres high. Oliver, who wanted to be back before lunch, drove three nails, one into each foot and one into the top, and pulled a string tight from nail to nail.

![Figure 1. The nail in the wheel draws an arch. With a nail in each foot and one in the top, a straight string leaves the chalk line twice.](figs/01-en.svg)

Each half goes $\pi$ metres across and $2$ metres up, so it is $\sqrt{\pi^2+2^2}\approx3.72$ metres long. That makes $7.45$ metres together. Oliver bought them, came back, and nailed the rope to the three nails. It was perfectly straight on both sides of the top. The chalk line beside it was not.

## Oliver goes to the shop

So he drove two more nails, in the middle of each side by the clock of the wheel, after a quarter of a turn and after three quarters. Now the rope had to go round by way of them, and it was too short. He went back to the shop.

Why must it be too short? Between two nails the string goes straight. If a third nail is driven between them, a little to the side, the string makes a detour by it. And a detour is never shorter than the straight way. That is the triangle inequality of Chapter 1. So a new nail can only ask for more rope, never for less.

| Straight pieces | Metres of rope | More than before |
|---:|---:|---:|
| 1 | 6.283 | |
| 2 | 7.448 | 1.165 |
| 4 | 7.820 | 0.371 |
| 8 | 7.951 | 0.131 |
| 16 | 7.987 | 0.037 |
| 32 | 7.997 | 0.010 |

The nails stand at equal parts of the turn. The numbers are calculated, each one from Pythagoras, in the same way as the second line above.

![Figure 2. The same arch with 1, 2, 4 and 8 straight pieces. The gap between rope and chalk gets narrow very quickly.](figs/02-en.svg)

On his fourth visit the shopkeeper asked whether Oliver would like to sit down. Oliver said that he did not understand it. The rope always grows. Why does he not have to buy the whole shop?

Look at the last column. Each addition is smaller than the one before, soon only about a quarter of it. Professor Abel, who had come to look at the wall, asked what number of metres would be enough for every rope that Oliver could ever nail. Ten, said Oliver. Would nine do? Eight and a half? They went down together, and at 8 it seemed to stop. With 8 metres each rope in the table can be made. With 7.99 metres the last one cannot.

This gives the meaning of the word. The **length** of a curved path is the smallest number that no rope, stretched straight from place to place along the path, ever exceeds. The ropes are straight, and a ruler can measure them. The path is not, and it gets its length from them.

::: {.verse}
**The Rope**

| He bought a rope. It was too short.
|     He hammered in a nail.
| He bought a longer of the sort
|     And told the same old tale.
|
| He hammered nails, he bought again,
|     And never rope too long.
| A string that cuts a corner, then,
|     Is short, but never wrong.
|
| The shop has rope for forty miles,
|     And now the rest can wait:
| However many nails he files,
|     He won't need more than eight.
:::

## The same number from the speed

So far it only seems to be 8. To be sure, Alice asked not the wall, but the nail. How fast does it go?

Let the time $t$ be the angle by which the wheel has turned, so a whole turn is $t=2\pi$. The nail was at the bottom when the turn began. Its place is $(t-\sin t,\ 1-\cos t)$: the hub has rolled on by $t$ and is one metre high, and the nail goes round the hub. By the last section the velocity has one derivative in each coordinate. It is $(1-\cos t,\ \sin t)$.

| Turn of the wheel | none | a quarter | a half | three quarters | whole |
|---|---:|---:|---:|---:|---:|
| Velocity | $(0,0)$ | $(1,1)$ | $(2,0)$ | $(1,-1)$ | $(0,0)$ |
| Speed | 0 | 1.41 | 2 | 1.41 | 0 |

A nail on a rolling wheel stands still when it touches the ground, and at the top it goes twice as fast as the cart. The length of the velocity is $\sqrt{(1-\cos t)^2+\sin^2t}=\sqrt{2-2\cos t}$, and this is the same as $2\sin\frac t2$, by the double angle of N1.

What does a speed have to do with a length? In a short time $\Delta t$ the nail goes about as far as its speed times $\Delta t$. That is the area of a thin board, as high as the speed and $\Delta t$ wide. All the boards side by side make the area under the curve of the speed, which is an integral, as in N1 Chapter 9. Here it can be done exactly:

$$\int_0^{2\pi}2\sin\frac t2\,dt=\Bigl[-4\cos\frac t2\Bigr]_0^{2\pi}=4+4=8.$$

![Figure 3. The speed of the nail during one turn, with boards under it. Each board is as wide as Δt and as high as the speed. The whole area under the curve is 8.](figs/03-en.svg)

Eight metres exactly, four times the height of the wheel, for a curve drawn by a circle, and no $\pi$ in it anywhere.

## Why the two numbers agree

The ropes say how the length is meant. The speed says how it is calculated. Somebody has to check that they speak of the same number, and there are two halves to it.

**No rope is longer than the integral.** Take one straight piece, from nail to nail. The nail on the wheel went from the one to the other too, in many little steps. All its little steps laid end to end make the same gain as the straight piece, only with bends. So the straight piece is at most as long as all the little steps together, and these are what the integral adds up.

**Good ropes come as close as one likes.** Now make the pieces of time so short that in none of them does the velocity change by more than a tiny number $\varepsilon$. That one shortness serves for the whole path at once is uniform continuity, from Chapter 2. During such a piece the nail goes nearly straight ahead. So the straight piece of rope misses at most about $2\varepsilon$ for each unit of time, once for the changing velocity and once more for the changing speed. In the whole turn the ropes miss at most $2\varepsilon\cdot2\pi$. Choose $\varepsilon$ as small as you like, and so is the loss.

![Figure 4. Three pieces of one path, in shorter and shorter time. The shorter the piece, the less its arrows turn, and the less the straight rope misses.](figs/04-en.svg)

Two conditions were used: the velocity exists, and it has no jumps, up to both ends. If a path has a few corners, one measures the pieces between the corners and adds.

## Hills that are graphs

For a path that is the graph of a function $f$, one walks east with the speed $1$ and up with the speed $f'(x)$. So the integrand is $\sqrt{1+f'(x)^2}$. Barsev had such a ramp behind the stable, with the height $\frac23x^{3/2}$ at the distance $x$, from $0$ to $3$ metres. Its slope is $\sqrt x$, and so the length is the integral of $\sqrt{1+x}$:

$$\int_0^3\sqrt{1+x}\,dx=\tfrac23\bigl(4^{3/2}-1\bigr)=\tfrac{14}3\approx4.67.$$

The straight string from the bottom to the top is $\sqrt{3^2+(2\sqrt3)^2}=\sqrt{21}\approx4.58$ metres long. It is shorter, as it must be, but not by much.

One should not get used to such luck. Under the root there is usually something for which no antiderivative can be written with the known functions. For the oval race track $(2\cos t,\ \sin t)$ it is so, and one round of it is about $9.69$. That number comes from thin boards, added by a machine.

## A path that no shop can serve

"Then each path has a length," said Oliver. He had begun to like the number 8. The professor drew something between two boards that come together in a point, and did not say a word.

![Figure 5. The path t·sin(1/t) goes up and down between two straight lines. It is drawn much wider than it is. Near 0 there is no room in the picture for all its tops.](figs/05-en.svg)

It is the graph of $t\sin\frac1t$ for $t$ from $0$ to $1$, with the value $0$ at $0$. It has no jump, and the whole drawing fits on a sheet of paper. It touches the two boards again and again. Touch number $k$ is at $t=\frac2{(2k+1)\pi}$, and there the path is just that far above or below the middle line. To get from the middle line to the board and back, the path needs more than twice this height. So its length is more than the sum of all the heights. And these behave like $\frac13+\frac15+\frac17+\dots$, which N1 Chapter 3 showed to grow beyond every number.

| Sum of the heights exceeds | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| after this many touches | 23 | 555 | 12,852 | 297,408 |

It grows slowly, but it does not stop. For each number somebody names there is a rope along this little drawing that is longer. Such a path has no length. Its velocity has no limit as $t$ comes to $0$, and so the condition of the last section is broken at just this one end.

## The road so far

![Figure 6. Straight ropes give the meaning, the speed gives the calculation.](figs/06-en.svg)

At noon the orange rope hung on the wall, eight metres of it, with so many nails that the stable looked like a hedgehog along one line. Barsev walked along it slowly and wanted to know where he would be after exactly one metre. After two. Can one put the milestones on a path that has no hours on it at all?

## The mathematical secret

> Let $\boldsymbol\gamma:[a,b]\to\mathbb R^n$ be a curve. For times $a=t_0<t_1<\dots<t_m=b$ the rope through their places has the length
>
> $$\sum_{k=1}^m\lVert\boldsymbol\gamma(t_k)-\boldsymbol\gamma(t_{k-1})\rVert.$$
>
> The **length** $L(\boldsymbol\gamma)$ is the smallest number that is at least as large as each of these sums, for all choices of times. If there is no such number, the length is infinite.
>
> **Theorem.** If the velocity $\boldsymbol\gamma'$ exists and is continuous on the whole of $[a,b]$, then the length is finite and
>
> $$L(\boldsymbol\gamma)=\int_a^b\lVert\boldsymbol\gamma'(t)\rVert\,dt.$$
>
> **For a graph** $y=f(x)$ over $[a,b]$ with continuous $f'$ this is $\int_a^b\sqrt{1+f'(x)^2}\,dx$.

How to read the signs: $t_0$ to $t_m$ are the times of the nails, and $m$ is the number of straight pieces. The double bars around a difference of two places are the straight distance between them. $\sum$ adds these distances. In the integral the bars stand around the velocity, so there they are the speed, and $\lVert\boldsymbol\gamma'(t)\rVert\,dt$ is the area of one very thin board.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rope on nails | A new nail asks for more rope | Get numbers that are surely not too large |
| Length | The smallest number that no rope exceeds | Say what the length of a bent path means |
| Speed added up | Thin boards under the curve of the speed | Calculate the length |
| Uniform continuity | One shortness for the whole path | Be sure that both numbers are the same |
| Graph | East with speed 1, up with speed $f'$ | Measure a hill |
| $t\sin\frac1t$ | A path between two closing boards | Remember that a length may be missing |

## Think about it

1. A straight path goes by $(3t,\ 4t)$ for $t$ from $0$ to $2$. Find its length from the speed, and check it with Pythagoras.
2. Oliver says: "With more nails the rope may also become shorter, if I put them badly." Is he right?
3. The path with the thorn, $(t^2,\ t^3)$ for $t$ from $0$ to $1$, has the speed $t\sqrt{4+9t^2}$. How long is it, and how long is the straight string from its start to its end?

::: {.answers}
**Answers.** 1. The velocity is $(3,4)$, so the speed is always $5$, and $5\cdot2=10$. The end is $(6,8)$, and $\sqrt{36+64}=10$. 2. No. If a nail is added and no other is pulled out, the string has to go by one more place, and a detour is never shorter. If the new nail is on the straight string already, the length stays the same. 3. An antiderivative of $t\sqrt{4+9t^2}$ is $\frac1{27}(4+9t^2)^{3/2}$. So the length is $\frac1{27}(13\sqrt{13}-8)\approx1.44$. The string is $\sqrt2\approx1.41$ long.
:::

## History notes

**A curve weighed with a balance.** The arch of the nail is called the cycloid. Galileo gave it this name in 1599, and forty years later he was still thinking about it. He could not calculate the area under it, so he cut the shape out of metal and weighed it against the circle that makes it. The ratio came out near 3 to 1, and he guessed that it was not a fraction at all. Roberval showed in 1634 that it is exactly 3. The length was found by Christopher Wren in 1658: eight times the radius.

*Source: J. J. O'Connor and E. F. Robertson, "Cycloid", MacTutor History of Mathematics Archive.*

**A student was first.** In 1657 William Neile, still a student at Oxford, found the length of the curve $y^3=ax^2$, which has a thorn at $0$. He was the first who found the arc length of a curve of this kind, one that is given by an equation between powers of $x$ and $y$. John Wallis printed the work in 1659 in a book about the cycloid. Hendrik van Heuraet in the Netherlands had found a method of his own at about the same time. Turned on its side, Neile's curve is the curve of the third question.

*Source: J. J. O'Connor and E. F. Robertson, "William Neile", MacTutor History of Mathematics Archive.*
