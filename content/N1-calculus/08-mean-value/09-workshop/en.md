---
title: The Court Is Closed on Sunday
form: 2
quote: "Closed. The cat is in charge. He does not take complaints."
by: "Card on the door of the court, Sunday"
---

On Sunday nobody is fined. The judge had hung her gown behind the door and left the key with Alice, for somebody had to feed the cat. On the long table in the court room lay a ruler, a round bottle, a sheet of paper and half a bag of popcorn. Alice and Oliver had until supper to find out what these things could prove.

## The laboratory

### 1. A ride without an eighteen

Oliver still thought about his three crowns. He had driven nine kilometres in thirty minutes, and that is eighteen kilometres an hour on the mean. For that reason, the judge had said, he had driven exactly eighteen at some instant. The word "exactly" annoyed him. He wanted to find a ride of nine kilometres in thirty minutes on which it was false. He could choose where he would be after ten minutes and after twenty minutes.

::: {.play #better-ride}
![](figs/01-en.svg)

**Can you find a ride on which the speed is never exactly 18?** Say first whether you think that it can be done. Then move the two places. The machine always joins the places by the same rule, with three pieces of curves that meet without a corner. In the end, try the second button. It joins the places with straight lines, and there the ride has corners.

On paper you need no machine. Draw a square of nine boxes by nine. From left to right it is thirty minutes, from bottom to top it is nine kilometres. Draw any smooth line from the lower left corner to the upper right one, without lifting the pencil and without a corner. Lay a ruler from corner to corner. Then push it, without turning it, to a side on which there is some of your line. Just before it leaves the line for good, it touches it. At that place the line is exactly as steep as the ruler.
:::

This is what comes out in the machine. Read it after your guess. Your own line on paper has other speeds, but it can't avoid the $18$ either.

| After 10 min | After 20 min | The line | Speeds (km/h) | Exactly 18 |
|---:|---:|---|---|---|
| 5 km | 8 km | smooth | 3.6 to 32.4 | once, after 15 min |
| 2 km | 7 km | smooth | 6 to 33 | twice, after 8.2 and 21.8 min |
| 6 km | 3 km | smooth | $-27$ to $54$ | twice, after 8.2 and 21.8 min |
| 3 km | 6 km | smooth | 18 | the whole time |
| 4 km | 8 km | with corners | 24, 24 and 6 | **never** |
| 5 km | 8 km | with corners | 30, 18 and 6 | for ten minutes |

With a smooth line it can't be done, however wildly Oliver drove. In the third row he even turns round and drives back for a while, which is what the minus means. With corners it can be done, because at a corner the speed springs from $24$ to $6$ and passes over everything between. But no pony can do that. This is why the mean value theorem asks for a slope at each instant on the way.

Would the ride with corners have saved the three crowns? No. On it Oliver goes at $24$ for twenty minutes, and only $15$ is allowed. Who never goes faster than $15$ comes at most $7.5$ kilometres in half an hour. The corners take away the exact $18$, but not the proof that he was too fast.

![Figure 1. The ruler is pushed upwards from the corners. Where it touches the line last, it is a tangent.](figs/02-en.svg)

### 2. The bottle with a belly

You need a bottle or a vase with a round belly, a small cup and a felt pen. Pour in one cup of water after another, and after each cup mark on the glass how high the water stands. Guess first: will the marks be evenly spaced?

The bottle on the table of the court was a round flask, a glass ball with a short neck, twelve centimetres across on the inside. A cup held $100$ millilitres.

| Cups | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Height (cm) | 2.5 | 3.6 | 4.6 | 5.5 | 6.4 | 7.3 | 8.3 | 9.5 | 11.5 |
| It rose by (cm) | 2.5 | 1.1 | 1.0 | 0.9 | 0.9 | 0.9 | 1.0 | 1.2 | 2.0 |

At the narrow bottom one cup lifts the water a lot. The wider the glass becomes, the less it lifts it, and towards the neck the steps become larger again. If you draw the height over the number of cups, you get a curve whose slope first falls and then grows. So it is concave as long as the glass gets wider, and convex as soon as it gets narrower. (Convex means that it hangs below its chords like a washing line, and concave is the opposite.) The inflection point sits at the widest place of the belly.

![Figure 2. The flask with a mark for each cup, and the curve of the marks. In the middle of the belly the curve changes its bend.](figs/03-en.svg)

This also works the other way round. If you know that the bottle is round, the curve alone tells you how wide it is at each height. Try it with a friend. One of you pours behind a book and calls out the heights, and the other draws the bottle.

### 3. The popcorn box

Take a sheet of ordinary paper of the size A4, $21$ by $29.7$ centimetres. Cut a square of the side $x$ from each corner, fold up the sides, and stick them together with tape. Now pour in the popcorn. The question is the same as with the tin in the first tale: for which $x$ does the box hold the most?

| $x$ (cm) | 2 | 3 | 3.5 | 4 | 4.5 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Volume (cm³) | 874 | 1067 | 1112 | 1128 | 1118 | 1084 | 956 |

The volume is $V(x)=x(21-2x)(29.7-2x)$, and its slope is $V'(x)=12x^2-202.8x+623.7$. Between $0$ and $10.5$ this has one zero, at about $4.04$. There the box holds $1128$ cubic centimetres, more than a litre of popcorn.

Now look at the neighbours. Oliver cut badly and came to $4.5$ instead of $4$. That cost him $10.6$ cubic centimetres, less than one hundredth. From $2$ to $2.5$ the same half centimetre brings $114$. Near the top the curve is level, and so a small mistake costs hardly anything there. **When you are close to the best, you needn't measure to the hair.**

![Figure 3. The volume of the paper box. At the top, half a centimetre hardly matters. On the slope it matters a lot.](figs/04-en.svg)

## Puzzles

The first five need little more than the pictures of this chapter. For the last three take a chair and more time.

1. How many solutions has $x^3-3x=1$? And how many has $x^3-3x=3$? You needn't find them.
2. Where does $\dfrac{x^3-1}{x^2-1}$ go when $x$ goes to $1$?
3. Is the sum of two convex functions convex? And their product?
4. A function has $f'>0$ and $f''<0$ on the whole piece $x>0$. Must it climb above every number?
5. Three positive numbers have the sum $1$. Show that $\dfrac1a+\dfrac1b+\dfrac1c\ge9$.
6. Alice ran ten kilometres in fifty minutes. Show that there was a stretch of exactly twenty-five minutes in which she ran exactly five kilometres.
7. For a function $f$ on the whole line we know that $\lvert f(x)-f(y)\rvert\le(x-y)^2$ for all $x$ and $y$. Which functions can do that? (Begin with the chord between $x$ and $y$. How steep can it be?)
8. Oliver says: if $f'(0)>0$, then $f$ increases on some small piece around $0$. Take $f(x)=x+2x^2\sin\frac1x$ with $f(0)=0$, and show that he is wrong. (The sine is the wave from the tale of the needle. Trust for now that its slope is the cosine, and look at the places $\frac1{2\pi}$, $\frac1{4\pi}$, $\frac1{6\pi}$ and so on.)

::: {.answers}
**Answers.**

1. Three and one. The portrait of $x^3-3x$ has its top at $2$ and its bottom at $-2$. The level line at height $1$ cuts it once on each of the three stretches. The line at height $3$ passes above the top and meets the curve only on the last stretch.
2. To $\frac32$. Top and bottom both go to $0$, an indeterminate form. So we ask the slopes: $\frac{3x^2}{2x}$ goes to $\frac32$.
3. The sum is, for one can add the two inequalities. The product needn't be. $x$ and $x^2$ are both convex, and $x^3$ isn't.
4. No. $1-\frac1{1+x}$ climbs, its slope $\frac1{(1+x)^2}$ gets smaller and smaller, and it stays below $1$.
5. The function $\frac1x$ is convex for $x>0$. The mean of the three numbers is $\frac13$, and there its value is $3$. By Jensen's inequality the mean of the three values is at least $3$, so their sum is at least $9$.
6. Let $g(t)$ be the way that she ran in the twenty-five minutes after the minute $t$. Then $g(0)+g(25)=10$. If one of the two is $5$, we are done. If not, one is below $5$ and the other above. As $g$ has no jumps, it is $5$ somewhere between.
7. Only the constant ones. The chord between $x$ and $y$ has at most the slope $\lvert x-y\rvert$, in size. If $y$ goes to $x$, that goes to $0$. So $f'=0$ on the whole line, and a function on an interval with slope $0$ everywhere is constant.
8. At $0$ the quotient is $1+2x\sin\frac1x$, and it goes to $1$, so $f'(0)=1$. For $x\ne0$ we have $f'(x)=1+4x\sin\frac1x-2\cos\frac1x$. At $x=\frac1{2\pi n}$, with $n=1,2,3$ and so on, the sine is $0$ and the cosine is $1$, so the slope is $-1$ there. Such places lie as near to $0$ as one likes. A positive slope at one point says only that the curve is higher shortly after it than at the point, and lower shortly before it. For "increasing" one needs $f'\ge0$ on a whole piece.
:::

## The notebook of the chapter

Before supper Alice wrote the whole chapter on one page.

| The idea | In one sentence | What to watch out for |
|---|---|---|
| Fermat | At a highest or lowest place inside, the slope is $0$, if there is one. | Level isn't yet a top. Ends and corners are to be compared as well. |
| Rolle | Equal heights at both ends, and somewhere between it is level. | No jump, and a slope at each place inside. |
| Mean value theorem | Somewhere the slope is the same as that of the chord. | It says that there is such a place, not where. |
| Slope $0$ everywhere | Then the function is constant, and with $f'\ge0$ it never falls. | The domain must be one piece. |
| Darboux | A slope leaves out no value between two of its values. | The slope may still swing near a point without coming to rest. |
| L'Hôpital | If top and bottom go to $0$, ask the slopes. | Check first that it is $0/0$ and that the new limit exists. |
| Convex | Below the chords, above the tangents, $f''\ge0$. | It doesn't mean "going up". |
| Jensen | The value at the mean is at most the mean of the values. | For a concave function it is the other way round. |
| Portrait | Six questions, and then draw. | $f''=0$ isn't yet an inflection point. |

The third row stands in the middle. Fermat and Rolle lead up to it, and the rules about constant, rising and convex functions come down from it. L'Hôpital's rule comes from Cauchy's form of it, and Darboux straight from Fermat. We mostly know the slope at single points, and we want to know what happens between two. This theorem leads from the one to the other.

::: {.verse}
**Sunday in the Court**

| The judge has hung her gown away,
| And I have got the key.
| The things that lie about today
| Give evidence to me.
|
| The ruler said: Just push me in,
| I'll touch the curve at last.
| The bottle said: My neck is thin,
| So there I fill up fast.
|
| The box said: Near my very best
| A slip is hardly seen.
| The cat lay down to take a rest
| And licked his whiskers clean.
:::

## The next door

When they locked up, a light was on across the yard. There was a narrow door that they had never noticed, and on it a brass plate: *Copies of curves. One point is enough.* Oliver thought of his portraits, which had cost him two days and a table full of signs.

He knocked, and a man with ink on both sleeves opened. Oliver held out the drawing of a curve. The man didn't want to see it. He asked for one place on it, and at this place for the height. Then he asked for the slope there. Then he asked for the slope of the slope, and wrote each number down. "Go on," he said. "The more you tell me about this one point, the farther my copy will hold."

![Figure 4. Three copies of the root of x, all made at the place 1. The first knows the height, the second also the slope, the third also the bend.](figs/05-en.svg)

The level tangent at the top of the popcorn box had already been such a copy. How can one point know so much about a whole curve, and at what distance does the copy begin to lie?
