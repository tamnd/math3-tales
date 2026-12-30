---
title: A Museum of Jumps
form: 2
quote: "Please do not touch the gaps."
by: "Notice at the door of the museum"
---

Admission to the museum was one coin. Gelsoth had opened it in the loft of the gauge house, because the drawer with the spoiled sheets would not close any more. Now they hung on nails, each with its number, and at the door there was a notice about the gaps.

![Figure 1. The loft on the first Sunday. Five sheets, and each of them is broken somewhere.](figs/01-en.svg)

He was not satisfied, though. A museum should have rooms, one for each kind of thing. But all he could say of his sheets was that they were not continuous, and that is like putting birds and teapots into one room because they are not horses. How many kinds of breaks are there? And how can one tell, standing before a sheet, to which kind it belongs?

## The price of two minutes

Number one was not a sheet of the river at all. It was the price list of the man who hires out boats, drawn as a curve. He takes $2$ coins for each hour that has begun.

![Figure 2. The price of a boat. At each whole hour the price leaps by 2 coins. A full dot belongs to the curve, a ring does not.](figs/02-en.svg)

Whoever comes back after $59$ minutes pays $2$ coins. After $61$ minutes it is $4$. In the last tale a small mistake at the wheel made only a small mistake in the pond. Here a slow watch can cost a whole hour. Look at the curve around $1$. From the left it comes with the price $2$, from the right with the price $4$. Both sides have a limit, only not the same one. We write these two limits as

$$f(1^-)=2\qquad f(1^+)=4$$

with a small minus for the left and a small plus for the right. When both exist and differ, the break is a **jump**, and its size is the difference, here $4-2=2$.

::: {.verse}
**The Man with the Boats**

| For fifty-nine minutes you pay me two,
| For sixty-one I ask for four from you.
| "But just two minutes!" people cry. "Unfair!"
| I say: "Between them, madam, is a stair."
|
| It has no slope on which you slowly climb,
| It does not bargain, and it takes no time.
| You're on the lower step until the bell,
| And then you're on the upper one. Farewell.
:::

## The man with the brush

Alice went from nail to nail and asked every sheet the same two questions. Do you have a limit from the left? Do you have one from the right? She wrote the answers in a table.

| Sheet | From the left | From the right | Value there |
|---|---|---|---|
| 1. The boats, at 1 hour | 2 | 4 | 2 |
| 2. Monday with the old blot, at noon | 240 | 240 | 318 |
| 3. Friday with the weir gate, at noon | 230 | 238 | 238 |
| 4. The quarrel, at noon | none | empty paper | none |
| 5. The basin, at a stream of 0 | empty paper | none | 0 |

The fifth sheet shows how many minutes a stream of $g$ cubic metres a minute needs to fill a basin of $12$ cubic metres. The curve $\frac{12}g$ leaves the paper at the top as $g$ goes to $0$. For a dry stream some tidy person had written $0$ minutes.

Meanwhile Oliver had found a brush and a pot of ink. He thought that a break is a place where ink is missing, or where there is some in the wrong place, so a careful person could repair the whole museum by evening. He began with number two. He painted the blot over with white and put one fine dot at $240$. And the sheet was whole. Value and limit were the same number.

![Figure 3. Number two before and after. The two sides agree, so one drop at the right height is enough.](figs/03-en.svg)

Gelsoth crossed it out of the catalogue with a sigh, and Oliver went on to number three. There the left side comes with $230$ and the right side with $238$. He was fair to both and put his drop in the middle, at $234$.

But $234$ is $4$ centimetres away from all its neighbours on the left and $4$ from all its neighbours on the right. If somebody names a closeness of $3$, there is no window that helps. A higher drop would be nearer to the right side and further from the left, and a lower one the other way round. The two sides are $8$ apart, so at least one of them is always $4$ or more away from the drop. No ink can mend a jump, wherever one puts it.

![Figure 4. Number three. A drop in the middle is too far from both sides.](figs/04-en.svg)

This gave Alice the first room. If there is a limit $L$ and only the value is missing or wrong, the break is **removable**: put the value at $L$, and the function is continuous there. That is also how one fills a hole that arithmetic has made. The function $\frac{t^2-1}{t-1}$ has no value at $t=1$, but for all other $t$ it is $t+1$. Give it the value $2$ at $1$, and it is continuous there.

The jumps have the second room. What remains goes into the third. There at least one side has no limit at all, because the curve trembles like number four or runs away like number five. Such a break is called **essential**. Oliver looked at number four for a while with the brush in his hand, and then he washed the brush.

![Figure 5. Three questions. Only a sheet that gets a yes each time is continuous there. If there is paper on one side only, ask that side alone.](figs/05-en.svg)

## A barrel that only fills

Under a hole in the roof stood a rain barrel, $100$ centimetres deep, and a pen kept its level too. From morning to evening rain fell into it, sometimes a few drops, sometimes hard, and now and then somebody emptied a bucket into it. Nobody ever took anything out. So its curve never sinks: a later level is at least as high as an earlier one. Such a function is called **increasing**, even if it has level pieces.

"This one will be terrible," said Oliver. "So many splashes, and all at different times!" He expected to find every kind of break in it, and perhaps a new one. Alice hung the sheet up and asked it her two questions.

![Figure 6. The barrel around noon. The levels before noon crowd below 40, and after the bucket they start from 52.](figs/06-en.svg)

At noon somebody had poured in a bucket. Consider the levels before noon. They never went above the level at noon, so they have an upper bound. By the completeness axiom of Chapter 1 there is a smallest one among all upper bounds, the **least upper bound**. On this sheet it is $40$. Now somebody names a closeness of $1$. Is $39$ an upper bound too? No, since $40$ is the smallest. So at some time before noon the level was above $39$, here twelve minutes before. From then on it could not go back below $39$, because the barrel never loses water, and it could not go above $40$. It was caught in the band until noon.

The same words work for every closeness and at every time that has levels before it and after it. The left side always has a limit, the least upper bound of the levels before. The right side always has one as well, the greatest lower bound of the levels after. **An increasing function on an open interval has a limit from each side at every place, so the third room is closed to it.** The first room is closed too. The value lies between the two limits, and if they are equal, it is equal to them. What is left is the jump.

A curve that only decreases, like the height of a burning candle, has the same property. Turn the sheet upside down.

## The list of the leaps

But there may be many jumps. How many can one barrel hold? Two jumps never share a piece of the height, because the later one starts at least as high as the earlier one ended. They lie on top of each other like books in a pile, and the pile is not higher than $100$ centimetres.

![Figure 7. Each jump of the curve is a book in the pile at the left. The books never overlap.](figs/07-en.svg)

| Jumps larger than | How many at most |
|---:|---:|
| 10 cm | 9 |
| 1 cm | 99 |
| 1/2 cm | 199 |
| 1/1000 cm | 99,999 |

Ten jumps of more than $10$ centimetres would need more than $100$ centimetres, so there are at most $9$. In the same way, $100n$ jumps of more than $\frac1n$ of a centimetre would need more than $100n\cdot\frac1n=100$ centimetres. So there are always fewer than $100n$ of them.

This does not mean that there are only finitely many jumps of all sizes together. Oliver made a plan for a dry day and an empty barrel. At one o'clock one fills half of it, $50$ centimetres in one splash. At half past one one fills half of the rest, $25$ centimetres. A quarter of an hour later comes $12.5$, then after half of that time $6.25$, and so on. No hand is quick enough for this. But on paper there are infinitely many jumps before two o'clock, and the barrel does not run over.

![Figure 8. Oliver's plan. Each bucket fills half of what is still empty, and each pause is half as long as the one before.](figs/08-en.svg)

Even so, all the jumps can be written in one list. On the first page put the jumps larger than $1$ centimetre. There are at most $99$, so the page comes to an end. On the second page put the new ones larger than $\frac12$, on the third those larger than $\frac13$, and so on. Every page ends, and every jump finds its page. One of $0.3$ centimetres stands on the fourth page, because $0.3$ is greater than $\frac14$ and not greater than $\frac13$. Things that can be written in one list like this are called **countable**. The list may go on for ever, but each thing has its number in it. So a curve that never sinks is broken at a countable number of places at most, and everywhere else it is continuous.

What is this good for? Postage goes up with the weight of a parcel, and a fare goes up with the distance. If a price never goes down, one knows beforehand that the only breaks in it are steps, and that all of them can stand in one list.

## The road so far

![Figure 9. What to ask a sheet in the museum.](figs/09-en.svg)

In the evening the rain stopped, and the barrel had time for a song.

::: {.verse}
**The Barrel**

| I only take, I never give,
|     And what I have, I keep.
| I am no spout, I am no sieve,
|     But now and then I leap.
|
| My leaps lie each upon the last
|     Like plates upon a shelf.
| The great ones can be counted fast,
|     The small ones count yourself.
:::

The museum now has three rooms, and Gelsoth has written the names on the doors himself. In the third room one nail is still free. All his sheets are broken at single places, with good paper in between, and he sometimes stands before the nail and thinks about it. Could there be a curve that is broken at every place it has?

## The mathematical secret

> Let $f$ have values as near to $a$ as we like, on both sides of $a$ or on one side only, and write
>
> $$f(a^-)=\lim_{x\to a^-}f(x)\qquad f(a^+)=\lim_{x\to a^+}f(x)$$
>
> if these limits exist. If $f$ has values near $a$ on one side only, we ask only for the limit from that side. A place $a$ of the domain where $f$ is not continuous is called a **discontinuity**. It is
>
> - **removable** if $f(a^-)=f(a^+)$ (or the only limit we ask for exists), but $f(a)$ is another number,
> - a **jump** if both limits exist and $f(a^-)\ne f(a^+)$; the size of the jump is $|f(a^+)-f(a^-)|$,
> - **essential** if at least one limit that we ask for does not exist.
>
> **Increasing functions.** Let $f$ be increasing on an open interval, so that $f(x)\le f(y)$ whenever $x<y$. Then at each $a$ of the interval both limits exist, and
>
> $$f(a^-)=\sup_{x<a}f(x)\le f(a)\le\inf_{x>a}f(x)=f(a^+)$$
>
> So each discontinuity of $f$ is a jump, and there are at most countably many. The same holds for decreasing functions, with the order turned round.

How to read the signs: $\sup\limits_{x<a}f(x)$ is the least upper bound of all values to the left of $a$, and $\inf\limits_{x>a}f(x)$ is the greatest lower bound of all values to the right. A place where $f$ has no value is no discontinuity in the strict sense. It is a gap in the domain. If there is a limit $L$, one can fill the gap with $L$. At noon on sheet number four there is no limit, so whatever number we write there, the break is essential. If the values of an increasing $f$ are not bounded, take a piece of the interval together with its two ends. On this piece the count works as for the barrel. Then take larger and larger pieces that fill the interval. From all these lists one list can be made.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two questions | Ask the left side, then the right side | Sort every break |
| Removable | One drop of ink on Monday | Know when a new value is enough |
| Jump | The stair of the boat hire | Beware of small mistakes near a step |
| Essential | The brush that was washed | Stop trying to mend |
| Increasing function | A barrel that only fills | Know that nothing worse than a jump can come |
| Countable | Pages of jumps, the large ones first | Put infinitely many jumps in order |

## Think about it

1. For $f(x)=\frac x{|x|}$ with $f(0)=0$: which kind of break is there at $0$, and how large is it?
2. Can a barrel that only fills have a removable break?
3. A barrel of $100$ centimetres has jumped $30$ times, each time by the same amount. How large can this amount be at most?

::: {.answers}
**Answers.** 1. To the left of $0$ the value is $-1$, to the right it is $1$. Both limits exist and differ, so it is a jump, of size $2$. The value $0$ in the middle does not mend it. 2. No. The value lies between the limit from the left and the limit from the right. If these are equal, the value is equal to them. 3. Thirty equal books in a pile of at most $100$ centimetres: $\frac{100}{30}=3\frac13$ centimetres.
:::

## History notes

**When a curve was called continuous because of its formula.** For Leonhard Euler, in 1748, a function was continuous if one single expression gave the whole of it. A curve put together from two formulas was not, even if one could see no seam. In 1844 Augustin-Louis Cauchy showed with a small example that this division makes no sense. Take the function that is $x$ for $x\ge0$ and $-x$ for $x<0$. It has two formulas. But it is also $\sqrt{x^2}$, and that is one. So the same curve would be continuous and not continuous. Cauchy himself had asked since 1821 what the values do near a place, as we did in the museum, and there it does not matter how the formula is written.

*Source: J. J. O'Connor and E. F. Robertson, "The function concept", MacTutor, University of St Andrews.*
