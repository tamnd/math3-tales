---
title: The Last Evening in the Fog
form: 2
quote: "I covered this meadow for a week, and I can tell you nothing about it."
by: "The fog, on leaving"
---

On the last evening there was nothing left to measure outside. The fog stood at the windows of the shepherd's house, the seventeen sheep were in the barn, and the goat lay under the kitchen table, because nobody had been able to prove to her that she was outside. The shepherd put the soup on the stove. He warned his guests that it would take a while.

Oliver took down the frame with the grandfather's rule, for he wanted a copy of it. On the back of the paper there were two more rules, in the same careful hand. One said "behind the barn", and the other said "at the well".

"Do they end as badly as the first one?" asked Alice. "And can one find that out at a kitchen table?"

The shepherd wiped the table. Then he brought out what he had: a bag of rice, a baking dish, and a pencil. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: rice that wants room

In tale 2.3 the shepherd dreamed of a herd in which no sheep would stand nearer than one step to another. You need a square sheet of paper with sides of $16$ centimetres, a ruler, and some rice. A grain of rice is a white sheep that stays where you put it.

1. Lay one grain on the sheet. The edge of the sheet is allowed.
2. Lay down the next grain, and then another. Each must be at least $8$ centimetres from all the others.
3. Go on until there is no room. Count.
4. Begin again with $4$ centimetres, and then with $2$.

Before you start, guess two things. How many grains find room at $8$ centimetres? And if the distance is halved, will it be twice as many?

Alice laid her first grain in the middle of the sheet. She put six more round it, and then she was stuck at seven. Oliver began in a corner and went along in rows. He found room for nine. With $4$ centimetres his rows had $25$ grains, and with $2$ centimetres $81$. So it was not twice as many, but about three times as many. For smaller distances it comes near to four times, because a long row then takes nearly twice as many grains, and there are nearly twice as many rows.

![Figure 1. Alice's seven grains, Oliver's nine, and Oliver's rows with 4 centimetres. The dashed lines are two folds each way.](figs/01-en.svg)

Could somebody cleverer find a place for a tenth grain? Fold the sheet in three, like a letter, and then in three the other way. Now it has nine small squares with sides of $5.33$ centimetres. The longest line in such a square is its diagonal, and it has $5.33\cdot\sqrt2\approx7.54$ centimetres. So two grains in the same small square are always nearer than $8$ centimetres. Each small square takes one grain at most, and nine is the end.

| Distance | Oliver's rows | Strips each way | Diagonal of a small square | Never more than |
|---:|---:|---:|---:|---:|
| 8 | 9 | 3 | 7.54 | 9 |
| 4 | 25 | 6 | 3.77 | 36 |
| 2 | 81 | 12 | 1.89 | 144 |
| 1 | 289 | 23 | 0.98 | 529 |

For $4$ centimetres the folds say only that the best number lies somewhere from $25$ to $36$. But they say one thing for every distance, however small: there is a last grain. Endlessly many grains on this sheet can keep no distance at all.

Now close your eyes and drop rice on the folded sheet until sixty grains lie on it. However they fall, one of the nine squares has at least seven. If each had six or fewer, there would be at most $54$. In tale 2.3 we chose one of four quarters with endlessly many dots. Here we choose, from nine squares, the one with the most grains. Fold this square in the same way, and go on. With sixty grains the game is soon over. With endlessly many it never ends, and the squares close in on one place.

![Figure 2. Sixty grains on the folded sheet, and beside it the number of grains in each square. For this picture a computer threw the rice, with random numbers.](figs/02-en.svg)

### Second experiment: two lakes in a baking dish

You need a baking dish, kitchen foil, water, a spoon and a peppercorn.

1. Press the foil into the dish so that it has two hollows, side by side, and a low pass between them. The pass must lie lower than the rim.
2. Spoon water into both hollows until it stands equally high in both. Put the peppercorn on the left lake. It is a sheep that can swim.
3. Let the water rise, a spoonful here and a spoonful there. Try to blow the peppercorn across to the right lake.

Before the water reaches the pass, guess. When it stands exactly as high as the pass, is that one lake or two?

On paper the foil can have the height

$$f(x,y)=(x^2-1)^2+y^2$$

The deepest places are $(-1,0)$ and $(1,0)$, with the height $0$. Between them, at $(0,0)$, is the pass with the height $1$. If the water stands at the height $c$, then all places lower than $c$ are wet, and the places at the height $c$ are the shore.

| Water at $c$ | Lakes without their shore, $f<c$ | Lakes with their shore, $f\le c$ |
|---:|---|---|
| $0$ | nothing | two single places |
| $\frac12$ | two pieces | two pieces |
| $1$ | two pieces | one piece |
| $\frac54$ | one piece | one piece |

![Figure 3. The foil in a cut, and the lakes from above, for three heights of the water. In the middle the two lakes touch in one place.](figs/03-en.svg)

So both guesses can be right, and the shore decides. Without the shore there are two lakes. On the line $x=0$ the height is $1+y^2$, and this is nowhere less than $1$, so the whole line is dry. A path from the left lake to the right one would have to meet $x=0$, as at the brook in tale 2.6. With the shore the pass itself belongs to the lake, and a path can slip through this one place.

(In your dish the water will not stop there. Water holds together as if it had a skin. It bulges a little above the pass and then runs over all at once, and the peppercorn goes with it.)

One more question before you dry up. Has your foil a highest place? It has, by tale 2.5. The rim belongs to the foil, the foil has no gap, and its height makes no jump. In most dishes the highest place is somewhere on the rim, where a goat would sit.

### Third experiment: the back of the frame

The third experiment needs only a pencil. These are the two rules from the back of the frame. In both of them $x$ and $y$ count the steps to the east and to the north of a post, and the post itself has the height $0$.

$$p(x,y)=\frac{xy^3}{x^2+y^6}\qquad q(x,y)=\frac{x^2y^2}{x^2+y^4}$$

The ground behind the barn has the height $p$, and the ground at the well has the height $q$. The shepherd's demand was the old one: under his table the height must differ from $0$ by less than a tenth of a step. At one of the two posts there is a table small enough. At the other there is none.

Oliver tried the straight way $y=x$. At $y=\frac12$ the heights are $0.235$ behind the barn and $0.2$ at the well. At $y=\frac1{20}$ both are about $0.0025$. That looked like two tables. Under the table something rang.

Guess which post will spill the soup. Then look for the proof. *Find a way to one of the posts on which the goat breaks the demand again and again, however near she comes.*

::: {.play #goat-way}
![Figure 4. On the left four ways to a post, each more bent than the one before. On the right the heights on the straight way, over the distance y to the north. The blue strip is the demand, less than a tenth up or down.](figs/04-en.svg)

On paper: choose one of the ways $x=y$, $x=y^2$, $x=y^3$, $x=y^4$ and put it into both rules. Work out the heights at $y=\frac12$ and at $y=\frac1{20}$. One hint for $p$: for a fixed $y$, this fraction is largest when the two parts of its lower number are equal. For $q$ the hint is false, and your numbers will show it. If all four ways are harmless at one of the posts, this proves nothing yet. Then look for a bound, as Alice did in tale 2.4.
:::

The answer stands at the end of the puzzles. By then the soup will be ready.

## Puzzles

1. Ring $k$ of a bell comes from the place $\left(\frac1k,\ \frac1{k+1}\right)$. To which place does the bell come nearer and nearer? From which ring on are all rings nearer to it than a tenth of a step?
2. Take all places with $y>x^2$. Is this set open? Is it convex? And what about the places with $y<x^2$: are they convex, or at least path-connected?
3. In the plane all places with $x^2=y^2$ are under water. Can two sheep always meet on the rest? If not, how many pieces are there?
4. Which of these sets are compact? The curve $y=x^2$ for $0\le x\le1$. The curve $y=\frac1x$ for $0<x\le1$. The places $\left(\frac1k,0\right)$ for $k=1,2,3,\ldots$. The same places together with $(0,0)$.
5. Which of these rules have a limit at $(0,0)$? $\dfrac{x^3-y^3}{x^2+y^2}$ and $\dfrac{x+y}{x-y}$.
6. Take a closed set $F$ and an open set $U$, and take the places of $U$ that do not lie in $F$. Is this set open?
7. The height $\dfrac1{1+x^2+y^2}$ belongs to a country without an end. Has it a highest place? Has it a lowest place?
8. In another country without an end the height is $\sin(x+y)$. Is there one table for all places, if the demand is a tenth of a step? (If a number changes by $d$, its sine changes by at most $d$.)
9. On Monday the goat walks from the house to the top of the ridge. She leaves at six and arrives at noon. On Tuesday she walks back on the same path, again from six to noon, and she rests wherever she likes. Is there a place on the path where she was at the same time of day on both days?

::: {.answers}
**Answers.**

1. Both coordinates go to $0$, so the bell comes to $(0,0)$. Ring $13$ is still about $0.105$ away, and ring $14$ is about $0.098$ away. The distances only get smaller, so the answer is ring $14$.
2. The set $y>x^2$ is open, because it contains exactly the places where the continuous function $x^2-y$ is less than $0$. It is also convex. Take two places $(a,b)$ and $(c,d)$ of the set. A place between them has the first number $(1-t)a+tc$ with $0\le t\le1$, and its second number $(1-t)b+td$ is greater than $(1-t)a^2+tc^2$. This is not less than the square of the first number, because the difference is $t(1-t)(a-c)^2$. The places with $y<x^2$ are not convex, since the way from $(-1,0)$ to $(1,0)$ leads through $(0,0)$, which is not one of them. But they are path-connected. Go straight down until you are below $0$, then sideways, then straight up.
3. No. The water is made of the two lines $y=x$ and $y=-x$, and they divide the dry ground into four pieces. Each piece is a quarter of the plane and convex, so two sheep in the same piece can meet. The function $x-y$ shows that nobody crosses the first line, for it would have to take the value $0$. The function $x+y$ does the same for the second line.
4. The first is compact, since it is closed and lies in a square. The second has no bound, because $\frac1x$ grows without an end. The third is not closed, for its places go to $(0,0)$, which is missing. With $(0,0)$ it is compact.
5. The first has the limit $0$. It is $x\cdot\frac{x^2}{x^2+y^2}-y\cdot\frac{y^2}{x^2+y^2}$, so its size is at most $\lvert x\rvert+\lvert y\rvert$, and that is at most twice the distance. The second has none. On the way $y=0$ it is always $1$, and on the way $x=0$ always $-1$.
6. Yes. Take a place of this set. It lies in the open set $U$, so it has a rope for $U$. It also lies in the outside of $F$, which is open, so it has a rope for that. The shorter of the two ropes is good for both.
7. The highest place is $(0,0)$, with the height $1$. There is no lowest place. The height comes as near to $0$ as you like and never reaches it. The set is not compact, so tale 2.5 promises nothing. It does not forbid anything either.
8. Yes. If you move by a distance $r$, then $x$ and $y$ change by at most $r$ each, so $x+y$ changes by at most $2r$, and so does the height at most. A table with the radius $0.05$ is good everywhere. The ground $\frac{xy}{100}$ of tale 2.5, without an end, had no such table. So both are possible in a country without an end.
9. Yes. Count the steps from the house along the path, and take Monday's number minus Tuesday's number at the same time of day. At six this is less than $0$, and at noon it is greater than $0$. It changes without a jump, so at some moment it is $0$. Or think of two goats that walk on the same day, one up and one down. They must meet.

*The goat at the two posts.* These are the heights, rounded:

| The way | Behind the barn, $y=\frac12$ | Behind the barn, $y=\frac1{20}$ | At the well, $y=\frac12$ | At the well, $y=\frac1{20}$ |
|---|---:|---:|---:|---:|
| $x=y$ | 0.235 | 0.0025 | 0.2 | 0.0025 |
| $x=y^2$ | 0.4 | 0.050 | 0.125 | 0.0013 |
| $x=y^3$ | 0.5 | 0.5 | 0.05 | 0.00001 |
| $x=y^4$ | 0.4 | 0.050 | 0.015 | 0.00000 |

Behind the barn the goat takes $x=y^3$. There the height is $\frac{y^6}{2y^6}=\frac12$ all the way, so no table is small enough. Her old way $x=y^2$ would have found nothing here. At the well no way breaks the demand for ever. The fraction $\frac{x^2}{x^2+y^4}$ lies between $0$ and $1$, so the height is at most $y^2$. Within $0.3$ steps of the post it is at most $0.09$. There the shepherd can have his table.
:::

## The notebook of the chapter

After the soup Alice ruled a page into six lines. Oliver dictated, and the shepherd put in a word whenever a sheep had been forgotten.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The fence | Is this place inside? | A circle round the place | In an open set each place has one | Open and closed are not opposites |
| The bell | Does it come here? | For each circle a ring number | Two coordinates come, so the place comes | Nearer each time is not enough |
| The herd | Must they crowd somewhere? | The busy quarter, again and again | In a compact set a crowd at a place of the set | Closed and bounded, both are needed |
| The goat | Does every way give the same? | $\lvert f(x)-L\rvert<\varepsilon$ for $0<\lVert x-a\rVert<\delta$ | A bound by the distance settles all ways | Some good ways prove nothing. One bad way shows that $L$ is not the limit |
| The bell for the highest | Is there a highest place? | A continuous function on a compact set | It has a largest and a smallest value | Without the fence it can fail |
| The meeting | Can they meet? | A path $\gamma$ from $0$ to $1$ | Every value between is met | If you find no way, there may still be one |

Under the table she wrote what the six tales have in common. Somebody names a circle, and somebody else must have an answer. Whoever has an answer for every circle needs no clear weather.

::: {.verse}
**The Fog Goes Home**

| The fog got up at half past five
|     And folded up its grey.
| It found the sheep were all alive
|     And rather in the way.
|
| "I hid the fence, I hid the slope,
|     The thistles and the tree,
| And still two people with a rope
|     Found out much more than me.
|
| They asked how near, they asked how far,
|     And what an edge might be.
| But no one asked me: 'Fog, you are
|     All over. What d'you see?'"
:::

## The next door

In the morning there was a meadow in front of the window. It had been there all the time.

They went out. There lay the round fence, and it was round. There stood the middle post among its thistles, and the brook ran past it. Oliver ran to the garden post to see the grandfather's wall at last. He saw it well enough from a few steps away. Close to the post it became too thin for any eye, sun or no sun. Alice looked at the fence for a long time. She could see every knot in the wood. She could not see whether the fence belonged to the meadow, and no weather would ever show her that.

![Figure 5. The meadow without the fog. Everything stands where the map had it.](figs/05-en.svg)

"So we have seen it now," said Oliver. "And what do we know that we did not know before?" Nobody could think of anything except the colour of the door.

At nine a mule came round the last bend from the valley, and behind her a man who was in no hurry. This was Barsev, who leads people and loads over the mountain, and who begins each step from where he is. The mule is called Perhaps. He had come for Alice and Oliver, and he pointed to the other side of the valley. There the path went on. It ran down in zigzags, disappeared behind a rock, and came out again high above.

Alice followed it with her finger. It had no gap. At each moment of the morning the mule would be at one place on it, and never would she jump.

![Figure 6. The path on the other side of the valley, in one piece.](figs/06-en.svg)

The shepherd gave them a cheese and counted his sheep once more, because he could. The goat had put her foot on the rope of the baggage and was looking at the zigzags with interest. Two long poles were tied to the saddle, and in the sharpest corner they would have to get round somehow.

A path stays in one piece. But how long is it, and how sharp are its bends?
