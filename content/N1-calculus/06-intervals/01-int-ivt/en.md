---
title: The Path Leaves Out No Height
form: 2
quote: "I already have the door that says a thousand metres. All that is missing now is the thousand metres."
by: "Imsoll the guide, with a door on his back"
---

The hut came up from the valley in forty-three pieces, and the only piece that was quite finished was the brass plate on its door. The plate said **1,000 m**. Nobody had asked the mountain first. The mountain club had paid for the brass, letter by letter, and so the rest was a matter for Imsoll the guide: the hut had to stand beside the path, at a height of exactly one thousand metres.

Imsoll was an old man with a grey scarf who did one thing after the other. He put down the door. Then he sat on it. Then he told Alice and Oliver what was known about the path. It began at a bridge, at 800 metres. It ended at a chapel, at 1,300 metres. It was 3,200 metres long on the map, and nobody had ever written down the heights between.

"Eight hundred is too low, and thirteen hundred is too high," said Oliver. "So a thousand must be somewhere on the way."

"Have you seen it there?" asked Imsoll.

Oliver had not. He was only sure of it, as you are sure in the dark that there is one more stair, just before you put your foot down on nothing. Must a path that goes from 800 to 1,300 pass 1,000? Could it not leave out the one height that somebody needs? And if the place is there, how do you find it without measuring the whole path?

## Half the path, and half of that

Let $x$ be the distance from the bridge in metres, measured on the map, and let $h(x)$ be the height of the path at that place. So $h$ is a **function**: it gives one height to each place. We know two of its values, $h(0)=800$ and $h(3200)=1300$.

![Figure 1. All that is known in the morning: two heights. The dashed line is the height on the plate. Does the path have to meet it?](figs/01-en.svg)

Oliver was given the height glass. This is a barometer that has been taught to say metres: the higher you stand, the less air presses on it. He would have liked to look at it at every step. But Imsoll sent him to the middle of the path, to $x=1600$, and there the glass said 993. That is too low.

One reading, and half of the work was gone. The first half of the path runs from too low to too low, so nobody can say what it does. The second half runs from too low to too high, so it is as promising as the whole path was. Oliver kept the second half, walked to *its* middle, and looked at the glass again.

| Piece that is kept | Its middle | Height there | So we keep |
|---|---:|---:|---|
| 0 to 3200 | 1600 | 993, too low | the right half |
| 1600 to 3200 | 2400 | 1,062, too high | the left half |
| 1600 to 2400 | 2000 | 987, too low | the right half |
| 2000 to 2400 | 2200 | 1,014, too high | the left half |
| 2000 to 2200 | 2100 | 996, too low | the right half |
| 2100 to 2200 | 2150 | 1,006, too high | the left half |

This is called **halving**, or bisection, and it has one rule: keep the half whose left end is too low and whose right end is not. There always is one, whatever the middle says. If the middle is too low, it becomes the new left end. If it is not too low, it becomes the new right end.

![Figure 2. The pieces that Oliver keeps. Each is half as long as the one above it, its left end is too low, and its right end is not.](figs/02-en.svg)

Three more readings, at 2125, 2112.5 and 2118.75, gave 1,001, 998.5 and 999.75. The piece now went from 2118.75 to 2125, so it was 6.25 metres long. The hut was 7 metres long. If you put a hut of 7 metres over a piece of 6.25 metres, it covers the right place, wherever in the piece that place may be.

"Then we are finished," said Imsoll, and he stood up from the door.

## Why the place cannot hide

Builders are finished at this point. Alice was not. If the hut covers the right place, then there must *be* a right place. A thousand halvings would give a thousand short pieces, and none of them says that somewhere in it the height is exactly 1,000. A long table is a good reason to hope, and it is not a proof.

So let us go on halving, not with our feet but in our thoughts, and never stop. Each piece lies inside the one before it, and their lengths go down to 0. In tale 1.6 we met such pieces, and there is exactly one place that lies in all of them. Call it $c$. How high is the path at $c$?

Suppose somebody says: "994 metres." That is 6 metres too low. Now we use that the path has no jump, and we remember what this means from Chapter 5. It is a bet. You name an error, as small as you like, and I must answer with a stretch of path around $c$ on which the height differs from $h(c)$ by less than your error. If I can always answer, the function is **continuous** at $c$.

Alice named an error of 5 metres. Since the path is continuous, there is such a stretch, say 20 metres to each side of $c$. On all of it the height is between 989 and 999. So on all of it the path is too low.

![Figure 3. If the height at $c$ were 994, a whole stretch around $c$ would be too low. But a short enough piece lies inside the stretch, and its right end may not be too low.](figs/03-en.svg)

But our pieces close in on $c$. After eight halvings the piece is 12.5 metres long, and $c$ lies in it, so the whole piece lies inside the stretch. Then its right end is too low. And that is impossible, because by our rule no right end is ever too low.

If the stretch is shorter than 20 metres, we need a few more halvings, and there is no shortage of them. If somebody says 999.9 instead of 994, Alice names an error of 0.05 instead of 5. And if somebody says that $c$ is too high, the same thing happens on the other side: then the left end would be too high as well, and no left end ever is. The height at $c$ cannot be below 1,000, and it cannot be above 1,000. Only one number is left.

Here the place was at $x=2120$. No halving ever lands on it, because 2120 is not reached by cutting 3,200 into halves, quarters, eighths and so on. The pieces only close in on it from both sides. That was enough to prove that it is there.

Nothing in this reason has to do with a mountain. It works for each function without a jump on a piece with two ends, and for each value between the two end values. This is the **intermediate value theorem**. "Intermediate" means between, and the promise is that no value between is left out.

## Three paths that do leave it out

The reason used three things, and if you take away one of them, the promise is empty.

| We used | Without it | What goes wrong |
|---|---|---|
| The height has no jump | At one place the path steps from 996 to 1,010 | Around $c$ there is no stretch where all heights are close to $h(c)$ |
| The path is in one piece | A piece of it is closed | $c$ can lie in the closed piece |
| Each point of the line is there | Somebody allows only fractions as distances | The pieces close in on a point that is not there |

![Figure 4. Three ways to miss a height: a jump, a missing piece, and a line that has only fractions.](figs/04-en.svg)

The third one looks far-fetched, but it is the oldest of them. Take the function $x^2$ from $x=1$ to $x=2$. It goes from 1 to 4, so 2 lies between. If only fractions were allowed, the curve would pass from below 2 to above 2 and would never be equal to 2, because no fraction has the square 2. This is why Chapter 1 took so much trouble to fill the holes in the line. The path of a walker is safe because the holes are filled.

## Two better places

On the first evening the hut stood, all forty-three pieces of it, with its plate on its door. The wind had found it at once. There was no spring near it either, and Oliver was sent down the path to fetch water. He took the height glass with him, because he had got used to it.

::: {.verse}
**The Plate on the Door**

| They bought a plate, they paid for brass,
|     They screwed it on the door.
| It said the hut was standing at
|     One thousand, and no more.
|
| They cut the path to half and half,
|     They worked till it was late,
| And built it, board by numbered board,
|     To satisfy a plate.
|
| Then down went Oliver to look
|     For water, found a spring,
| And read "One thousand" on the glass,
|     And did not say a thing.
|
| And lower down he found a third,
|     With sun and berries too.
| "One place at least," the rule had said.
|     It had not mentioned two.
:::

The path is not a ladder. It climbs over a hump of 1,026 metres, goes down into a hollow of 974 metres, and climbs again. So it is at 1,000 metres three times: at about 1056, at 1550 and at 2120 metres from the bridge.

![Figure 5. The whole path. It meets the height of the plate three times, and the halving found only one of the places. Up to the grey line both ends are too low.](figs/05-en.svg)

This is worth a careful look, because it shows what the theorem does not say. It says that there is *at least one* place. It does not say how many there are, and it does not say which one you will find.

And look at the first 1,800 metres of the path, up to the grey line. They begin at 800 and end at 974. Both ends are too low, so the theorem is silent, and Oliver was right not to trust the first half that he threw away in the morning. "Silent" is not the same as "no". In those 1,800 metres the path is at 1,000 twice.

## An equation climbs the same path

What does somebody want with this who has no hut to build? Here is an equation that no trick from school will open:

$$x^3-x-1=0$$

Call the left side $p(x)$. Then $p(1)=-1$ is too low, $p(2)=5$ is too high, and a polynomial, which is only made of multiplying and adding, has no jumps. So somewhere between 1 and 2 it is exactly 0. We know this before we have found anything. And halving finds it as closely as we want:

| Piece that is kept | Its middle | $p$ there, about |
|---|---:|---:|
| 1 to 2 | 1.5 | 0.875 |
| 1 to 1.5 | 1.25 | −0.297 |
| 1.25 to 1.5 | 1.375 | 0.225 |
| 1.25 to 1.375 | 1.3125 | −0.052 |
| 1.3125 to 1.375 | 1.34375 | 0.083 |
| 1.3125 to 1.34375 | 1.328125 | 0.015 |

After six steps the answer is between 1.3125 and 1.328125. It is about 1.3247. A number at which a function is 0 is called a **root**, or a zero, of the function.

![Figure 6. The curve of $x^3-x-1$ goes from below 0 to above 0. It has no jump, so it meets the axis between 1 and 2.](figs/06-en.svg)

Twenty halvings make a piece of length 1 shorter than a millionth, because $2^{20}$ is more than a million. Many computer programs work in this way, or start in this way. They have only one weakness, and Oliver knew it from the height glass. Near the goal the reading is almost 1,000, and then a small error of the instrument decides whether it says "too low" or "too high". When the readings are smaller than the errors, more halving is only more walking.

## The road so far

![Figure 7. From two readings to a certain place. The last box is what the theorem leaves open.](figs/07-en.svg)

In the evening Imsoll read the instructions once more, to see whether they said anything about water. They did not. Alice wrote on the back of the page:

::: {.verse}
**Half and Half**

| One end too low, one not too low:
| Look in the middle, and you know
| Which half has two such ends again.
| Keep that one, and go on. And then
| The halves close in upon a place
| And leave its height no other space.
| But if the path has made a jump,
| Or both your ends lie by a hump,
| The rule has nothing more to say.
| So take your boots, and walk the way.
:::

"Tomorrow I go down again," said Imsoll. He had left the bridge at eight o'clock and had reached the chapel at four. He would leave the chapel at eight o'clock, too, and he walks down faster than he walks up. Would there be a place where he comes past at the same hour on both days? Oliver said no, and he put his breakfast egg on it. That is the next story.

## The mathematical secret

> **Intermediate value theorem.** Let $f$ be continuous on $[a,b]$, and let $y$ be a number between $f(a)$ and $f(b)$. Then there is a $c\in[a,b]$ with $f(c)=y$.
>
> **Special case.** If $f$ is continuous on $[a,b]$ and $f(a)<0<f(b)$, or $f(a)>0>f(b)$, then $f$ has a root in $[a,b]$.
>
> **Bisection.** After $n$ halvings the piece has the length $\dfrac{b-a}{2^n}$. It is at most $\tau$ as soon as $2^n\ge\dfrac{b-a}{\tau}$.
>
> **Intervals go to intervals.** If $f$ is continuous on an interval $I$, then all its values together are again an interval, or a single point.

How to read the signs: $[a,b]$ is the closed interval, which means all numbers from $a$ to $b$ with both ends. The sign $\in$ says "is in". The Greek letter $\tau$, read "tau", is the error that you allow. An **interval** is a piece of the line without a hole. It can be closed, open, or endless.

The last statement is the theorem said once more. If two values are taken, each value between them is taken too, so the set of all values has no hole. If $f(a)$ is larger than $f(b)$, the proof is the same with "too low" and "too high" exchanged. And the proof ends as in the tale. Let $c$ be the point that lies in all pieces. If $f(c)<y$, then $f$ is below $y$ on a whole stretch around $c$, and a short enough piece with its right end lies in that stretch. If $f(c)>y$, the left end does the same. Both are impossible, so $f(c)=y$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Intermediate value | From 800 to 1,300 the path has to meet the height on the plate | Know that a place or a root exists before you look for it |
| Halving | Each kept piece has one end too low and one end not | Find it as closely as you want |
| Why there is a place | A too low place would bring its whole stretch with it | Trust the promise, not only the table |
| The three conditions | A step, a closed piece, a line of fractions | Know when there is no promise |
| At least one | The spring and the berries lie at 1,000 too | Do not stop thinking after the first one |
| Two low ends | A hump between 800 and 974 | "Silent" does not mean "no" |

## Think about it

1. In the spring you were smaller than your friend, and in the autumn you are taller. Was there a day on which you were exactly equally tall? What did you use?
2. The function $x^5-3x+1$ has the values $-25$, $3$, $1$, $-1$, $27$ at $x=-2,-1,0,1,2$. How many roots can you be sure of?
3. The height glass can be wrong by half a metre. Oliver reads 999.75 and says "too low". What can go wrong, and why does it not matter for the hut?

::: {.answers}
**Answers.** 1. Yes, if we say that people grow without a jump. Take your height minus the height of your friend. It is below 0 in the spring and above 0 in the autumn, and it is continuous, so on the way it is 0. 2. Three. The sign changes between $-2$ and $-1$, between $0$ and $1$, and between $1$ and $2$, and each change needs a root. The theorem says nothing about the pieces without a change, so from this table alone you can only say "at least three". 3. The true height may already be a little more than 1,000. Then he keeps the wrong half, and the place that he looks for is just outside it. But he goes wrong only where the height is within half a metre of 1,000. So the hut stands at most a little beside the exact place, and its height is wrong by about half a metre. No visitor will see it.
:::

## History notes

**The priest who proved what everybody knew.** Bernard Bolzano, a priest in Prague, wanted to be better known among scholars. So he decided to publish some papers "which, by their titles, would be more suited to arouse attention". One of them came out in 1817, and its title starts with the words "Pure analytic proof". In it he proves the intermediate value theorem with numbers alone, and does not lean on a picture of a line that crosses another line. He even had to ask first what a number is. The plan with the title did not work. His ideas became well known only after his death in 1848. He would have liked Imsoll, who did not believe in a place that nobody could give a reason for.

*Source: J. J. O'Connor and E. F. Robertson, "Bernard Bolzano", MacTutor History of Mathematics, University of St Andrews.*

**A height glass of 1648.** On 19 September 1648, Florin Périer carried a glass tube with mercury up the Puy de Dôme, a mountain in France. His brother-in-law, Blaise Pascal, had asked him to. In the valley the mercury stood 26 inches and three and a half lines high, and an inch has twelve lines. At the top it stood at 23 inches and 2 lines. Périer wrote that this "ravished us with admiration and astonishment". A second tube stayed in the valley, and a priest watched it during the day. If the mercury falls without a jump on the way up, there was a place on the mountain where it stood at exactly 25 inches. Nobody has to have looked at it there.

*Source: F. Cajori, "History of Determinations of the Heights of Mountains", Isis 12, 1929.*
