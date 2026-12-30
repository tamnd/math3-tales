---
title: The Pen That Went Mad
form: 2
quote: "If the pen begins to hum, leave the room. If it begins to sing, leave the house."
by: "Booklet of the new pen, page 31"
---

The new pen arrived with a booklet of forty pages, thirty-nine of which were warnings. It was a perfect pen. It needed no float, no river and no hand. One wrote a rule on a card, pushed the card into a slot, and the pen drew what the rule said, every single point of it, for all times from $0$ to $1$.

"A function is a curve," said Oliver, and he was already rubbing his hands. "So let's have curves." He tried $t^2$ and got a fine one. He tried the price of a boat and got a stair. For an hour the pen did all that a well-behaved pen should do.

But one nail was still free in the third room of the museum, and Gelsoth had not forgotten his question. Can a curve be broken at every place it has? The card needs no curve, thought Alice. It needs only a rule that gives one height for each time. Must such a rule have a drawing at all? She wrote on a card: *Height $1$ if the time is a fraction of two whole numbers. Height $0$ if it is not.* Then she pushed it in, and the pen began to hum.

## Two bottles of ink

It raced up and down so fast that one saw nothing but a blue mist. It emptied one bottle of ink and then a second. When the mist had settled, there lay on the paper two straight lines, one at the bottom and one at the top, as if drawn with a ruler.

![Figure 1. The new pen, two empty bottles and the sheet. It looks like two lines, and it is one function.](figs/01-en.svg)

Oliver was disappointed. So much ink, and then two lines! And he was sure that a function may not have two heights at once. That is so, and it has not. At each time there is only one point, either at the top or at the bottom. Through a magnifying glass one could see it: both lines are full of gaps, and wherever one has a gap, the other has a point.

| Time $t$ | Is it a fraction? | Height $D(t)$ |
|---|---|---:|
| $\frac12$ | yes | 1 |
| $0.7071$ | yes, $\frac{7071}{10000}$ | 1 |
| $\frac{\sqrt2}2\approx0.70711$ | no | 0 |
| $\frac{\sqrt2}{1000}$ | no | 0 |
| $\frac{17}{1000}$ | yes | 1 |

How closely are the two kinds mixed? Take any window, for example the one between $0.3$ and $0.301$. Walk from $0$ in steps of $\frac1{1001}$. These steps are shorter than the window, so one of them must land inside, and it lands on a fraction. Now walk in steps of $\frac{\sqrt2}{2000}$. They are shorter than the window too, and no step lands on a fraction, because otherwise $\sqrt2$ would be a fraction. For a smaller window take smaller steps. So **every window holds times of both kinds**, however small it is.

This is the end of every bet. Let somebody claim that the limit at some place is $L$. We name the closeness $\frac12$. In each window there are points at height $1$ and points at height $0$. If $L$ were less than $\frac12$ away from both, $0$ and $1$ would be less than $1$ apart. So there is no limit at any place, not even from one side. The curve is broken everywhere, and each break is of the third kind.

Gelsoth hung it on the free nail. He stepped back, and from there it was two straight lines, and the visitors asked why this one was in the museum.

::: {.verse}
**What the Pen Said**

| "Go up for this, go down for that!"
|     I went, and there was always more.
| Between two ups a down there sat,
|     Between two downs were ups galore.
|
| I've drawn you roofs, I've drawn you hills,
|     I've drawn the sea without a break.
| But this, kind sir, is how one spills
|     Two bottles for a straight line's sake.
:::

## One quiet place

Can one calm such a creature? Alice wrote a second card: *Height $t$ if the time is a fraction. Height $0$ if it is not.* This is the first rule multiplied by $t$. Now the upper line leans, and at $0$ it comes down to the lower one.

![Figure 2. The first rule multiplied by the time. Only at 0 do the two lines meet.](figs/02-en.svg)

At $0$ the value is $0$. All other values near it lie between $0$ and $t$, and these two banks meet at $0$. By the squeeze the limit there is $0$, so the function is continuous at $0$. At every other place there are still two heights in every window, and no limit. One function can therefore be continuous at one single place and at no other. This is hard to believe as long as one thinks of continuity as something that a whole curve has. But the bet was always played at one place at a time.

## The rain of points

Now Oliver wanted to write a card himself. He was tired of two heights and thought of a fairer rule. Every fraction can be written in lowest terms, as $\frac pq$ with no common factor. Let it stand at the height $\frac1q$. All other times stay at $0$.

So $\frac12$ stands at $\frac12$, both $\frac13$ and $\frac23$ stand at $\frac13$, and $\frac7{10}$ stands at $\frac1{10}$. The numbers $0=\frac01$ and $1=\frac11$ stand at $1$. The pen hummed, but it did not sing. On the paper hung a rain of points, a few large drops high up, and further down more and more of them, finer and finer.

![Figure 3. The rain of points. Each fraction hangs at one over its denominator. The points down to a denominator of 60 are drawn.](figs/03-en.svg)

"Broken everywhere," said Oliver with satisfaction. The fractions are everywhere, and at each of them a drop hangs above the ground. How could there be a quiet place between them?

Alice counted the drops, starting from the top.

| Height | Fractions between 0 and 1 | How many |
|---:|---|---:|
| 1 | $0,\ 1$ | 2 |
| 1/2 | $\frac12$ | 1 |
| 1/3 | $\frac13,\ \frac23$ | 2 |
| 1/4 | $\frac14,\ \frac34$ | 2 |
| 1/5 | $\frac15,\ \frac25,\ \frac35,\ \frac45$ | 4 |

There are eleven drops with a height of $\frac15$ or more. There are infinitely many fractions, but above each height there are only finitely many, since there are only finitely many denominators and each has only a few numerators.

Now play the bet at a time that is not a fraction, for example at $a=\frac{\sqrt2}2$, which is about $0.7071$. The value there is $0$. Gelsoth names the closeness $\frac15$. Only the eleven large drops could spoil it, and eleven drops cannot be everywhere. The nearest of them hangs above $\frac23$, about $0.0404$ away. So Alice names $0.04$, and in her window every point is lower than $\frac15$.

![Figure 4. The bet at half the root of 2. The eleven drops that are too high are all outside the window.](figs/04-en.svg)

| Closeness | Drops that are too high | The nearest | Alice names |
|---:|---:|---:|---:|
| 1/5 | 11 | 2/3, at 0.0404 | 0.04 |
| 1/10 | 33 | 7/10, at 0.0071 | 0.007 |
| 1/100 | 3045 | 70/99, at 0.000036 | 0.00003 |

It always goes like this. For a closeness $\varepsilon$ take all fractions with $\frac1q\ge\varepsilon$. There are finitely many of them between $0$ and $1$. One of them, other than $a$ itself, is the nearest to $a$, and the window ends before it. **So the limit of the rain is $0$ at every place.** At a time that is not a fraction, the value is $0$ as well. There the function is continuous. At a fraction the value is $\frac1q$, and this is not $0$. There it is broken, and the break is removable.

So Oliver was right about the fractions and wrong about all the rest. The function is continuous at $\frac{\sqrt2}2$ and has breaks as near to it as one likes. He fetched the brush once more, because removable breaks can be mended with a drop of ink. He would need one drop for each fraction. After the first page of his list he put the brush away and declared that the principle was clear.

May one turn it round and find a function that is continuous at all fractions and broken at all other times? No, there is none. The proof needs more than we have here, and the handbook has it among its hard exercises.

## What the pen can and cannot tell

When we began to speak of continuity, there was a picture that helps nearly everybody: a curve is continuous if one can draw it without lifting the pen. The rain of points has places of continuity, and no pen can draw even a short piece of it. That is a warning. Two old sheets show the rest.

![Figure 5. On the left a continuous function that no hand can draw to the end. On the right a continuous function that needs two strokes.](figs/05-en.svg)

The first is the sheet of the tired waves. Before noon the water goes up and down faster and faster, but its waves become lower and lower between two banks, and at noon we give it the value $240$. By the squeeze it is continuous at noon. Try to draw it! Before noon come infinitely many waves. The crests and valleys are $\frac{20}3$, $\frac{20}5$, $\frac{20}7$ centimetres from the middle, and so on. Let us add these ways up. $\frac{20}5+\frac{20}7$ is more than two times $\frac{20}8$, and that is $5$. The next four, from $\frac{20}9$ to $\frac{20}{15}$, are more than four times $\frac{20}{16}$, which is $5$ again. The next eight give more than $5$ once more, and it never ends. So the pen would have to travel farther than any number of centimetres in the last hour. The curve is continuous, and nobody gets to its end.

The second is $\frac1t$, for all $t$ other than $0$. It needs two strokes, so the pen must be lifted. But continuity is asked only where the function has a value. At each such place $\frac1t$ is continuous, by the rule for quotients. At $0$ there is nothing that could be broken. One lifts the pen because of a gap in the domain.

| Rule | Continuous at | Can one draw it? |
|---|---|---|
| Fraction 1, else 0 | no place | no, it looks like two lines |
| Fraction $t$, else 0 | only 0 | no |
| The rain of points | all times that are not fractions | no |
| The tired waves, 240 at noon | every place | not to the end |
| $1/t$ | every place of its domain | yes, in two strokes |

So the pen that never lifts is a good friend and a bad judge. In case of doubt the bet decides, with $\varepsilon$ and $\delta$, place by place.

Why does anybody keep such creatures? Whoever builds a bridge drives a load over it that is heavier than any carriage. In the same way one tests a sentence about functions with the rain of points before one trusts it. If the sentence is true only for curves that one can draw, it breaks here, and it is better that it breaks in the museum. And one more warning: a machine that calculates with a fixed number of decimals knows only fractions. Ask Gelsoth's brass machine for the first card, and it will answer $1$ each time. It would take the mad curve for a single line at the top, and it would have no doubts about it.

## The road so far

![Figure 6. How one tests a rule that nobody can draw.](figs/06-en.svg)

It was Oliver's card, and so he was allowed to write the verse for the frame.

::: {.verse}
**The Rain of Points**

| The halves hang high, the thirds hang under,
|     The fifths are lower still, and then
| Come tenths and twentieths, and no wonder
|     That after them it rains again.
|
| Stand where you like, but not upon
|     A drop, and name a height to fear.
| The drops above that height are gone
|     If you look near enough, look near.
:::

Late in the evening somebody read the last page of the booklet. It was the only one without a warning. *Now let the pen draw something calm*, it said. So Alice asked for the path that goes from the village at $800$ metres up to the pass at $1300$, without a single jump, and nobody watched it, because by now they had learned to distrust their eyes. But she stopped at the door. If it is true that one cannot rely on the drawing, how does one know that such a path ever comes past $1000$ metres?

## The mathematical secret

> The three functions of the cards, for real $x$:
>
> $$\begin{gathered}D(x)=\begin{cases}1&x\text{ rational}\\0&x\text{ irrational}\end{cases}\\T(x)=\begin{cases}\frac1q&x=\frac pq\text{ in lowest terms, }q\ge1\\0&x\text{ irrational}\end{cases}\end{gathered}$$
>
> - $D$, the **Dirichlet function**, has no limit at any place and is continuous nowhere.
> - $x\,D(x)$ is continuous at $0$ and nowhere else.
> - $T$, **Thomae's function**, has the limit $0$ at every place. It is continuous at each irrational number and has a removable discontinuity at each rational number.
>
> **Why the limit of $T$ is $0$:** let $\varepsilon>0$. In the interval from $a-1$ to $a+1$ there are only finitely many fractions $\frac pq$ with $\frac1q\ge\varepsilon$. Let $\delta\le1$ be the distance from $a$ to the nearest of them that is not $a$. Then
>
> $$0<|x-a|<\delta\quad\Rightarrow\quad0\le T(x)<\varepsilon$$

How to read the signs: rational numbers are the fractions of whole numbers, and irrational numbers are all other real numbers. The brace gives the two cases of a rule, and beside each value stands its condition. The arrow $\Rightarrow$ means "then". If there is no such fraction in the interval, take $\delta=1$. The tired waves are, apart from the scale, the function $x\sin\frac1x$ with the value $0$ at $0$. It lies between $-|x|$ and $|x|$, so it is continuous at $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A function is a rule | A card in a slot | Not to expect a drawing |
| Broken everywhere | Two lines full of gaps | Know how bad it can be |
| Continuous at one place | Two lines that meet at 0 | See that continuity belongs to a place |
| Rain of points | Few drops above each height | Find a window by counting the high ones |
| The limits of the pen | Waves without end, two strokes | Trust the bet more than the drawing |
| Machine numbers | One single line at the top | Remember that a machine sees only fractions |

## Think about it

1. What are the heights of $0.75$, of $\frac69$ and of $\sqrt2-1$ in the rain of points?
2. Alice stands at $\frac12$, and Gelsoth names $\frac15$. Which drops are too high, and which window can she name for the limit $0$?
3. A card says: *Height $t^2$ if the time is a fraction, else height $0$*. Where is this function continuous?

::: {.answers}
**Answers.** 1. $0.75=\frac34$ hangs at $\frac14$, and $\frac69=\frac23$ hangs at $\frac13$. The number $\sqrt2-1$ is not a fraction, so its height is $0$. 2. The eleven with a denominator of at most $5$. The place $\frac12$ itself is not looked at when one asks for a limit. The nearest of the others are $\frac25$ and $\frac35$, at a distance of $0.1$. So she names $0.1$. 3. Only at $0$. There it lies between $0$ and $t^2$. At every other place $a$, each window has heights near $a^2$ and heights $0$.
:::

## History notes

**The first function without a picture.** In the first half of the 19th century many mathematicians still thought of a function as a formula, or as a curve that a hand could draw. Peter Gustav Lejeune Dirichlet took the word more widely: to each $x$ belongs one value, and no common law is needed. As an example he gave a rule with one value at all rational numbers and another at all irrational numbers. It is discontinuous at every point. It was not there to calculate anything. It showed how much room there is inside the word function, and since then nobody can say "every function" and think only of curves.

*Source: J. J. O'Connor and E. F. Robertson, "The function concept", MacTutor, University of St Andrews.*
