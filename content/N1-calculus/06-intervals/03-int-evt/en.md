---
title: The Highest Point Exists
form: 2
quote: "At two o'clock I was nearly finished. At five I was much more nearly finished."
by: "Oliver, lying on his stomach with a flag"
---

The flag was red, it had a pole of two metres, and it had come with one line of instruction: "To be put up at the highest point of the ridge." The mountain club had even underlined the word "highest". It had not said which ridge, because it did not know that there were several.

Behind the hut there are three. Oliver took the nearest one, because the hammer was heavy.

This ridge is 100 metres long. It begins at a height of 1,200 metres and rises evenly, half a metre for each metre, up to an edge at 1,250 metres. Beyond the edge there is only air. So the highest point had to be the last stone. But the last stone had fallen into the valley in spring. It had been as small as a point, and nothing else was missing.

## An afternoon with a flag

Well, then the flag goes beside the place where the stone had been. At two o'clock Oliver hammered it in, one metre from the edge. He took a step back to look at it, and saw that the ridge was higher just behind it, nearer to the edge. He pulled the flag out.

| Hour | Distance of the flag from the edge | Height of the place |
|---:|---:|---:|
| 2 | 1 m | 1,249.5 m |
| 3 | 50 cm | 1,249.75 m |
| 4 | 10 cm | 1,249.95 m |
| 5 | 1 mm | 1,249.9995 m |

At five he lay on his stomach and measured with a ruler. Whatever place he chose, there was still a little bit of ridge between it and the edge, and half-way along this bit the ridge was higher. So this ridge has no highest place, and Oliver could not find what is not there.

![Figure 1. The first ridge, whose end point is missing. On the right stand the flags of two, three and four o'clock. To the right of each flag there is a place that is higher.](figs/01-en.svg)

There is a number that no place exceeds: 1,250. There are many such numbers, for example 1,300 or 2,000, but 1,250 is the smallest of them. In Chapter 1 we called it the **supremum**, and here you may call it the lowest ceiling. The heights come as near to it as you like, but no place *has* the height 1,250.

A **maximum** is more than a ceiling. It is a height that some place has, and that no place exceeds. It is a ceiling that somebody's head touches. A set of heights can have a lowest ceiling and no maximum, and then you can work for a whole afternoon and be nearly finished all the time.

::: {.verse}
**Nearly at the Top**

| He put the flag up near the edge
|     And wiped his brow, and then
| He saw a higher bit of ledge
|     And pulled it out again.
|
| He set it up a foot from there,
|     And then an inch, and then
| Within the thickness of a hair,
|     And pulled it out again.
|
| There was a top, a year ago.
|     It fell, and it was small.
| The ridge goes up to it, although
|     It is not there at all.
:::

## Two more ridges without a top

The second ridge has the form of a roof. It goes up to its peak at 1,250 metres and down again, and both its ends are there. But the stone at the peak, this one stone alone, has sunk by ten metres. Stand in the hole, and you are at 1,240. Stand beside the hole, and there is a higher place still nearer to the hole. Again the lowest ceiling is 1,250, and again nobody has this height.

The third one came by post. Professor Abel had heard of the flag and had drawn a wall for it on a paper napkin. At a distance of $x$ kilometres from its end the wall has the height $100/x$ metres. So it is 100 metres high at a distance of 1 kilometre, and 100,000 metres high at 1 metre. A quarter of a millimetre from the end it is 400,000 kilometres high, which is about as far as the Moon. The end itself is missing, because nobody can divide by 0. This wall has no ceiling at all. Professor Abel asked to be told where the flag was.

![Figure 2. The peak that has sunk, and the wall on the napkin. An empty ring is a point that is missing in the line, and a full dot is a point that is there.](figs/02-en.svg)

Now lay the three failures side by side, and ask each time where the flag wants to go.

| Ridge | Where the flag is drawn to | What is wrong there |
|---|---|---|
| The fallen stone | To the edge | The place does not belong to the ridge |
| The sunk stone | To the peak | The place is there, but the height jumps |
| The wall on the napkin | To the end of the wall | The place is missing, and near it the heights have no ceiling |

Each time the flag is drawn to *one* place, and each time the trouble is at this place. What could go wrong if the place is there and the height does not jump?

## Pebbles

The fourth ridge lies behind the hut again, and it is a proper one. It is 4 kilometres long, both its ends are there, and it has no jump. Let $h(x)$ be its height in metres at $x$ kilometres from its beginning. How do we show that it has a highest place, without walking on all of it?

Suppose first that the heights have a lowest ceiling. We call it $M$. (Whether there is one, we shall ask at the end.) And we take a bag of pebbles, numbered 1, 2, 3 and so on without end.

Pebble 1 is put down at a place that is less than 1 metre below $M$. Pebble 2 is put at a place less than half a metre below $M$, pebble 3 less than a third of a metre, and pebble $n$ less than $\frac1n$ of a metre. Can we always find such a place? Yes. If all places were $\frac1n$ of a metre or more below $M$, then $M-\frac1n$ would be a ceiling too, and a lower one. But $M$ is the lowest.

Let us look at an example. Suppose that $M$ is 1,300 metres. (On this ridge it is, but the proof will not use the number.) Alice put the first six pebbles here:

| Pebble | Place (km) | Height (m) | Below $M$ by | Allowed |
|---:|---:|---:|---:|---:|
| 1 | 0.95 | 1,299.62 | 0.38 | 1 |
| 2 | 3.999 | 1,299.55 | 0.45 | 0.5 |
| 3 | 0.97 | 1,299.86 | 0.14 | 0.33 |
| 4 | 3.9995 | 1,299.78 | 0.22 | 0.25 |
| 5 | 0.98 | 1,299.94 | 0.06 | 0.2 |
| 6 | 3.9997 | 1,299.87 | 0.13 | 0.17 |

The places jump to and fro. But the path is only 4 kilometres long, and the pebbles never end. Cut the path in the middle: in one of the halves there are infinitely many pebbles. Cut this half again, and take a part with infinitely many, and go on. The parts close in on one place, and in each part, however short, there are infinitely many pebbles. In Chapter 3 we said that a bounded sequence has a **subsequence** with a limit. For pebbles this means: *infinitely many pebbles on a path with two ends must crowd at some place.* We call it $c$. If Alice goes on as she began, the odd pebbles crowd at 1 kilometre, and the even ones at 4. Then there are two such places, and we may take either of them.

![Figure 3. The first six pebbles on the fourth ridge. The odd ones close in on 1 km, the even ones on 4 km.](figs/03-en.svg)

The place $c$ is on the ridge, because the ridge has both its ends. Even if the pebbles crowd at the edge, there is a stone at the edge. This is where the first ridge failed.

And how high is $c$? Suppose somebody says that it is 4 metres below the ceiling. We play the bet of Chapter 5: we name an error of 2 metres. The height has no jump at $c$, so there is a stretch around $c$ in which each height differs from $h(c)$ by less than 2 metres. So in the whole stretch the path is more than 2 metres below the ceiling. But the pebbles crowd at $c$, so infinitely many of them lie in this stretch, and no pebble at all is more than 1 metre below the ceiling. That cannot be.

If somebody says a tenth of a metre instead of 4 metres, we name an error of a twentieth, and the pebbles from number 20 on are too high for the stretch. The same thing works for each gap, however small. So there is no gap. The height at $c$ is the ceiling itself, $h(c)=M$, and $c$ is a highest place.

![Figure 4. If $c$ were below the ceiling, a whole stretch around $c$ would be too low for all the late pebbles. But they lie in it.](figs/04-en.svg)

And must there be a ceiling at all? If not, we could put pebble $n$ at a place higher than $n$ metres, for each $n$. Again the pebbles crowd at some $c$. But close to $c$ all heights are close to the one number $h(c)$, and the late pebbles are far above it. That cannot be, so there is a ceiling.

This is the **extreme value theorem**: a function without a jump, on a piece of the line with both its ends, has a highest place. It has a lowest place too: turn the picture upside down.

## One flag and two tops

So Imsoll went out with the flag to the fourth ridge. After an hour he came back and asked for a pair of scissors.

The ridge rises from 1,100 metres to a rounded top at 1 kilometre, which is 1,300 metres high. It goes down to 1,100 at 3 kilometres. Then it climbs steeply to its last stone at 4 kilometres, and this stone is at 1,300 metres too. The theorem promises a highest place, but not only one, and it gives no address. The club had written "*the* highest point", as if there could not be two.

![Figure 5. The whole fourth ridge. The height 1,300 is taken twice, once on a rounded top and once at the end. The lowest height 1,100 is taken twice as well.](figs/05-en.svg)

On the first top a glass of water would stand, because it is level there. On the second it would slide, because the ridge is steep up to its last stone. If you look for highest places only where the path is level, you miss it. In Chapter 8 we shall learn to search for level places, and then we must look at sharp corners and at the ends as well.

## From the lowest to the highest

With tale 6.1 we now know the whole *set* of the heights. There is a lowest height $m$ and a highest height $M$, both are taken, and a path without a jump leaves out no height between them. Alice painted a line on the wall of the hut at each height that the ridge takes, and it became one strip of paint, from 1,100 to 1,300, without a hole and with both its ends. Such a strip is again a closed interval, $[m,M]$.

![Figure 6. All heights of the fourth ridge together make one strip without a hole.](figs/06-en.svg)

What is it for to know that a highest place exists, if you do not know where it is? You have 40 metres of fence for a garden with four right angles. If one side is $x$ metres long, the side next to it has $20-x$ metres, and the area is $x(20-x)$ square metres. The number $x$ goes from 0 to 20, with both ends, and the area has no jump. So there is a best garden, and it is worth looking for. Here it is found at once, because $x(20-x)=100-(x-10)^2$. Only at $x=10$ nothing is taken away from 100, and so the best garden is a square. But if you allow only gardens with $x$ below 10, there is no best one, and you can spend an afternoon like Oliver's.

## The road so far

![Figure 7. How the pebbles find the highest place.](figs/07-en.svg)

In the evening Alice wrote on the back of the napkin:

::: {.verse}
**The Pebbles**

| Put down a pebble near the best,
| A better one, and then the rest,
| Each nearer to the ceiling. Then,
| As there are more of them than ten,
| Or than a million, they must crowd
| About one place. You are allowed
| To plant your flag there, if you've got
| No jump in it, and if the spot
| Is there to stand on. If it fell,
| Then plant the flag near by. Don't tell.
:::

On Friday Imsoll wanted to put height signs along the path of the hut. From one sign to the next the height should change only a little. Where the path is gentle, the signs can stand far apart, and where it is steep, they must stand close together. But Imsoll wanted to measure each distance with the same rope, and the order form of the shop had one empty box for its length. Is there one length that is short enough for every place of the path? And is there one for each path? That is the next story.

## The mathematical secret

> **Maximum and minimum.** A function $f$ has a maximum at $c$ if $f(x)\le f(c)$ for all $x$ in its domain. It has a minimum at $d$ if $f(d)\le f(x)$ for all $x$ in its domain.
>
> **Continuous functions are bounded on closed intervals.** If $f$ is continuous on $[a,b]$, then there is a number $K$ with $|f(x)|\le K$ for all $x\in[a,b]$.
>
> **Extreme value theorem.** If $f$ is continuous on $[a,b]$, then $f$ has a maximum and a minimum on $[a,b]$.
>
> **All values together.** If $m$ is the smallest value and $M$ is the largest, then the values of $f$ on $[a,b]$ are exactly the interval $[m,M]$.

How to read the signs: $[a,b]$ is the piece of the line from $a$ to $b$ with both ends. The domain is the set of all $x$ for which the function has a value. $|f(x)|\le K$ means that $f(x)$ lies between $-K$ and $K$.

The proof in one line for each step: the ceiling $M$ is the supremum of the values, pebble $n$ is a point $x_n$ with $M-\frac1n<f(x_n)\le M$, a subsequence of the $x_n$ has a limit $c$, this $c$ lies in $[a,b]$, and because $f$ is continuous at $c$, the values along the subsequence go to $f(c)$. They also go to $M$. So $f(c)=M$. For the minimum, take $-f$ instead of $f$.

The path must have an end, and this end must belong to the path. On the endless piece from 0 to the right, the function $x$ has no maximum, because it climbs for ever. And $\dfrac{1}{1+x^2}$ has the maximum 1 at 0, but no minimum: its values come near to 0 and never are 0.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Supremum | The edge at 1,250, where the stone has fallen | The lowest ceiling, even if nobody touches it |
| Maximum | A ceiling that a head touches | A height that some place has |
| Crowding | Endless pebbles on a path with two ends | Get one place out of infinitely many attempts |
| Extreme value theorem | Both ends, no jump, so there is a place for the flag | Search only for things that exist |
| Not the address, not the number | The flag that was cut in two | Look at level places, corners and ends |
| All values | One strip of paint with both ends | Know the whole set of the heights |

## Think about it

1. Does $x^2$ have a maximum for $x$ from $-1$ to 2, if the left end $-1$ is missing and the right end is there? Does it have a minimum? Does our theorem say so?
2. The six pebbles jump to and fro. Alice says: "Then pebble 100 can lie anywhere." Is she right?
3. In the proof the height had to be without a jump at only one place. Which one, and why can we not test only this place before we begin?

::: {.answers}
**Answers.** 1. The maximum is 4, at $x=2$, and the minimum is 0, at $x=0$. The theorem does not say so, because one end is missing. It is silent, and here we were lucky. 2. No. Pebble 100 must lie less than a hundredth of a metre below 1,300. Such places are only found close to 1 kilometre and close to 4 kilometres. So it can choose between two places, but not more. 3. At $c$, the place where the pebbles crowd. We do not know this place before the proof has found it. So we ask that the function has no jump anywhere, and then we are safe wherever $c$ turns out to be.
:::

## History notes

**The largest number is 1.** The mathematician Oskar Perron, who lived from 1880 to 1975, gave a short proof that the largest whole number is 1. Let $N$ be the largest whole number. If $N$ is greater than 1, then $N^2$ is greater than $N$, and so $N$ was not the largest. Therefore $N=1$. Each step is right, except for the first word: "Let". There is no largest whole number, and from a thing that does not exist you can prove what you like. Perron meant the joke seriously. He told it when he wrote about Jakob Steiner, who had tried to prove which closed line, among all lines of the same length, has the largest area inside it. It is dangerous to begin with the best one, as long as nobody has shown that there is a best one.

*Source: J. J. O'Connor and E. F. Robertson, "Oskar Perron", MacTutor History of Mathematics, University of St Andrews.*

**Three highest mountains.** Which mountain is the highest? The answer depends on where you begin to measure. From the level of the sea it is Mount Everest, with 8,848 metres. From the centre of the Earth it is Chimborazo in Ecuador. It is only 6,268 metres above the sea, but the Earth is a little thicker at the equator, and so its summit is more than 2,000 metres farther from the centre than that of Everest. And from foot to top it is Mauna Kea in Hawaii, with more than 10,000 metres, because its foot stands deep in the Pacific Ocean. Each of the three functions has its maximum at another place, and the mountain club would have to send two more flags.

*Source: NOAA, "What is the highest point on Earth as measured from Earth's center?", oceanservice.noaa.gov.*
