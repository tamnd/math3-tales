---
title: The Picture in Thin Layers
form: 2
quote: "Please do not correct my mistakes. I am going to paint over them with smaller ones."
by: "Victor, to the manager of the hotel"
---

The hotel at the station had paid for the picture three years ago, and it had already bought the nail. Victor had painted the valley, because he knew the valley, and he had painted the snow, because snow is easy. Between them was a white hole as broad as a tea tray. He had stood in front of it with a full brush on many mornings. Whatever colour he thought of, it was wrong somewhere at the rim, and then he had turned the canvas to the wall again.

"The parts that are ready stay as they are," said the manager on the telephone. The hole has to go, he said, and there must be no edge at its rim.

Can one always complete a picture that is already painted in part?

## Three thirds of the scale

For this picture Professor Abel counted from the middle. Middle grey got the number $0$, black $-1$ and white $1$. The deepest part of the valley was at $-1$, and the highest snow was at $1$. We call the part that is ready $A$, and $u(x)$ is the colour that it has at the place $x$. The set $A$ is **closed**, so it contains all places to which it comes arbitrarily near, and its rim is painted too. On $A$ the colour $u$ is **continuous**: around each place there is some room where it changes by less than one demands, however little that is.

To have fewer things to look at, Alice laid a strip of paper across the canvas, ten decimetres long. From $0$ to $3$ the strip showed the valley, from $7$ to $10$ the snow, and between them nothing.

![Figure 1. The unfinished picture, and the colours along the strip.](figs/01-en.svg)

Oliver needed one look. At the left rim of the hole the strip has the colour $0.1$, at the right rim $0.4$. Draw a straight line from the one to the other, and at the place $5$ the colour is $0.25$. No edge anywhere!

He was right. On a strip this finishes the job. But the canvas is not a strip. Its hole has a rim that runs all the way round, and each place of the rim would like a straight line to each other place. And beyond the canvas there are worlds that are only a list of open sets, like the street of Ann, Ben and Cora. There nobody can say what a straight line is.

There one can only hope for the promise behind yesterday's outlines. The street does not keep it, but many worlds do. A space is **normal** if its single points are closed, and if any two closed sets without a common point lie in two open sets without a common point. Then **Urysohn's lemma** gives a continuous painting for each such pair of closed sets, with $0$ on the first, $1$ on the second and numbers from $0$ to $1$ everywhere else. That makes two colours for two sets, and the valley alone had hundreds.

## A layer that is wrong on purpose

Victor has a trade secret for this. He does not mix the right colour. He takes thin, clear paint, one kind that makes things darker and one that makes them paler, and he lays many coats on top of each other. He did not do it on the picture itself, where the ready parts had to stay as they were. He took a second canvas of the same size, all in middle grey, which is $0$, and stood the old one beside it.

The first coat may be at most $\frac13$ thick. That means it can change a colour by $\frac13$ and no more, upwards with the pale paint and downwards with the dark one. A coat of dark paint gets a minus sign. Professor Abel cut the scale from $-1$ to $1$ into three equal parts, and all places of $A$ fell into three kinds.

| Colour that is wanted | The first coat gives | What is still missing |
|---|---|---|
| from $\frac13$ to $1$ | $\frac13$ | between $0$ and $\frac23$ |
| between $-\frac13$ and $\frac13$ | something from $-\frac13$ to $\frac13$ | less than $\frac23$, up or down |
| from $-1$ to $-\frac13$ | $-\frac13$ | between $0$ and $-\frac23$ |

![Figure 2. The scale in three thirds. The first coat gives the outer thirds the full thickness, and nobody asks what it does in the middle third.](figs/02-en.svg)

The dark places, where $u(x)\le-\frac13$, are a closed set. For if they come arbitrarily near to some place, this place is in $A$ too, since $A$ is closed, and its colour can't be above $-\frac13$, since $u$ has no edge. The pale places, where $u(x)\ge\frac13$, are closed for the same reason, and no place is in both. So the lemma gives a painting of the whole canvas, the hole as well, with $0$ on the dark places and $1$ on the pale ones. Take two thirds of each number and subtract $\frac13$. Now it is a coat, with $-\frac13$ on the dark places, $\frac13$ on the pale ones and nowhere thicker than $\frac13$. In the middle third the coat does what it likes. Say it gives $0.33$ where $-0.3$ is wanted. Even then the error is only $0.63$, less than $\frac23$.

![Figure 3. The first coat on the strip. The dark places and the pale places have their full third, and the coat crosses the hole without an edge. The narrow pale stripe on the right rim of the hole is there because the colour starts at 0.4.](figs/03-en.svg)

An error of $\frac23$ sounds like a bad joke. The snow, which should be $1$, was now a dirty $\frac13$. Worse, there was a small meadow at the place $8$ that wanted the colour $0.1$. Before the first coat the middle grey had been wrong there by $0.1$. After the first coat it was wrong by $0.2$, and after the second by $0.38$. The manager of the hotel chose this moment to come up the stairs. He took the second canvas for his picture, saw the meadow, and had to sit down.

::: {.verse}
**Just a Third**

| I could not find the colour, so
| I gave it just a third.
| "That's wrong," said everyone who came.
| I smiled and took their word.
|
| I painted what was wrong with it,
| A third, and then once more,
| And every time what still was wrong
| Was smaller than before.
:::

## The error is a new picture

What is still missing after the first coat has a colour at each place of $A$. It changes without an edge there, since the wanted colour and the coat both do. And it is nowhere larger than $\frac23$. So it is a picture on $A$ again, the same kind of task as before, only fainter.

And the same step helps again. The second coat may be a third of $\frac23$ thick, which is $\frac29$. The missing part is cut into three thirds, the lemma gives a coat, and the error that remains is at most two thirds of $\frac23$, which is $\frac49$. Each coat leaves at most two thirds of the error that it finds.

| Coat | Thickness at most | Error on $A$ at most |
|---:|---:|---:|
| 1 | $\frac13\approx0.333$ | $\frac23\approx0.667$ |
| 2 | $\frac29\approx0.222$ | $\frac49\approx0.444$ |
| 3 | $\frac4{27}\approx0.148$ | $\frac8{27}\approx0.296$ |
| 4 | $\frac8{81}\approx0.099$ | $\frac{16}{81}\approx0.198$ |
| 10 | $\frac13\cdot(\frac23)^9\approx0.009$ | $(\frac23)^{10}\approx0.017$ |

After ten coats no place of the valley or the snow is wrong by more than $\frac1{50}$. This is not only a bound on paper. Alice worked out the coats for the strip. For the two closed sets of each coat she used distances, which a strip has:

| Place on the strip | Wanted | After 1 | After 2 | After 3 | After 6 | After 10 |
|---|---:|---:|---:|---:|---:|---:|
| 0, valley | -1 | -0.33 | -0.56 | -0.70 | -0.91 | -0.98 |
| 5, in the hole | | 0.08 | 0.14 | 0.10 | 0.12 | 0.13 |
| 8, meadow | 0.1 | 0.30 | 0.48 | 0.33 | 0.12 | 0.11 |

The deepest valley gets in each coat exactly what the first table allows, and so does the highest snow on the other side. The meadow goes the wrong way twice and then comes home. In the hole nobody asked for anything, and yet a colour settles there, near $0.13$. Oliver's line had $0.25$ at this place. Both pictures are complete and have no edge, so the answer is not the only one.

![Figure 4. The colour along the strip after 1, 3 and 10 coats. The thick grey line is the part that was ready.](figs/04-en.svg)

## Can endless coats make an edge?

Each coat is without an edge, and so is each pile of finitely many coats. But the full picture needs infinitely many coats, and with infinitely many things one should be careful. How do we know that they do not climb on each other and make an edge in the end?

It is the thinness that decides. All coats together have the thickness

$$\frac13+\frac29+\frac4{27}+\frac8{81}+\dots=1,$$

and after nine coats only $(\frac23)^9$ is left for all the others together, less than $0.027$. This holds at each place, in the hole just as on the snow. Now somebody lays a finger on the canvas and allows a change of $\frac1{10}$. The first nine coats are a finite pile, so there is some room around the finger where they change by less than $0.04$ together. The endless rest is less than $0.027$ under the finger and less than $0.027$ at each other place in that room. So the full picture changes there by less than

$$0.04+0.027+0.027=0.094.$$

That is allowed. For a smaller demand one counts more coats to the finite pile. So the full picture is continuous on the whole canvas, and on $A$ the error is $0$, because it is smaller than each of the numbers $(\frac23)^n$. This is the **Tietze extension theorem**: in a normal space each continuous picture on a closed set, with values from $-1$ to $1$, can be completed.

![Figure 5. The thickness of the coats. Together they are 1, and what comes after a coat is twice as thick as this coat itself.](figs/05-en.svg)

## Where it does not work

Victor, who was in a very good mood now, asked for harder holes. Professor Abel gave him an easy one. A strip is black on the left of the place $1$ and white on the right of it, and only the place $1$ itself is empty. The part that is ready is nearly everything! But whatever colour goes into this last place, on one side of it there is black as near as one likes, and on the other side white. The ready part comes arbitrarily near to the place $1$ and does not contain it, so it is not closed. A large hole with a painted rim can be filled. A hole of one point without a rim can be hopeless.

![Figure 6. On the left all but one point is ready, and no colour fits there. On the right the rim of the disc carries the colour wheel once round.](figs/06-en.svg)

The second task came from the hotel. For a round table it wanted the pure colours of the colour wheel on the rim, red, yellow, green, blue and back to red, and inside only pure colours too, no grey and no white. The rim is closed, and a disc is a normal space. Still it can't be done. A pure colour is not a number between two ends but a place on a circle, and on a circle there is no third in the middle. One can see why in the picture. A slightly smaller ring must carry the whole wheel too, and so must the next one, down to tiny rings around the centre, but the centre has only one colour. That a ring cannot lose the wheel on its way inwards needs a real proof, and it belongs to another part of topology.

What the theorem does promise is worth a lot. On a map of heights, clouds may have covered a valley when the photographs were taken. The heights around it are known, the rim is known, and there is always a completion without an edge. It only doesn't tell which hill was really there.

## The road so far

![Figure 7. The road from a white hole to the full picture.](figs/07-en.svg)

::: {.verse}
**In the Gap Between**

| Don't ask the brush for all at once,
| It never was so clever.
| Ask for a third of what is left,
| And go on so for ever.
|
| The snow is white, the valley dark,
| And in the gap between
| The woods look down so quietly
| As if they'd always been.
:::

Victor stopped after twenty coats, when the error was less than $\frac1{3000}$ and nobody could see it any more. Then he copied the hole, and only the hole, onto the old canvas. The picture went to the hotel on a Friday, on Oliver's shoulder and Victor's, and it hung on its nail before supper. The manager looked for the hole and could not find it. He was so pleased that he ordered the wall of the ballroom as well. It is thirty-six metres long, and it has to be ready on Sunday. For one painter that is not possible. What happens if six people paint at the same time?

## The mathematical secret

> **Tietze extension theorem.** Let $A$ be a closed set in a normal space $X$, and let $u:A\to[-1,1]$ be continuous. Then there is a continuous function $g:X\to[-1,1]$ with $g(x)=u(x)$ for all $x$ in $A$.
>
> The proof gives continuous functions $h_1,h_2,h_3,\dots$ on $X$ with
>
> $$|h_n|\le\frac13\Bigl(\frac23\Bigr)^{n-1}\qquad\text{and}\qquad|u-(h_1+\dots+h_n)|\le\Bigl(\frac23\Bigr)^n\ \text{ on }A,$$
>
> and $g=h_1+h_2+h_3+\dots$

How to read the signs. $u:A\to[-1,1]$ says that $u$ gives each point of $A$ a number from $-1$ to $1$. The function $h_n$ is the coat with the number $n$. The bars mean the size of a number without its sign, so $|-0.2|=0.2$. The first formula says that the coat is thin at each point of $X$. The second says that after $n$ coats the error on $A$ is at most $(\frac23)^n$. If one of the two sets for a coat is empty, for example when no place is dark, the coat is one constant colour, and the bounds still hold. The theorem is also true for continuous functions $u:A\to\mathbb R$ whose values are not kept between two bounds, where $\mathbb R$ is the line of all numbers. One first squeezes the whole line into the interval from $-1$ to $1$ without its ends. We leave this part of the proof out.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cut the scale into three thirds | Dark places, pale places, and the rest | Two closed sets for Urysohn's lemma |
| The error is a new picture | The meadow that goes wrong and comes home | One may repeat the step |
| Error at most $(\frac23)^n$ | The snow: 1/3, 5/9, 19/27 | On $A$ the picture is reached |
| Thickness $\frac13(\frac23)^{n-1}$ | A pile of coats that is 1 thick | No edge, even after endless coats |
| $A$ must be closed, the values must be numbers | One missing point, and the colour wheel | To know when to stop hoping |

## Think about it

1. After how many coats is the error on $A$ certainly less than $\frac1{10}$?
2. On a line the colour is $0.2$ at all places up to $1$, and $0.8$ at all places from $4$ on. Which colour has Oliver's straight line at the place $3$? What does he do if the picture is ready only up to the place $1$ and nothing at all is known on the right?
3. On the interval from $0$ to $1$ everything is ready except the place $0$. The colour is $1$ at the places $1,\frac13,\frac15,\dots$, it is $-1$ at $\frac12,\frac14,\frac16,\dots$, and between them it runs in straight lines. Can one paint the place $0$ without an edge?

::: {.answers}
**Answers.**

1. After six coats, for $(\frac23)^6$ is about $0.088$. After five coats it may still be $0.132$.
2. From $1$ to $4$ the colour climbs by $0.6$ over a length of $3$, so at $3$ it is $0.2+0.4=0.6$. If nothing is known on the right, he goes on with $0.2$ for ever. That is a complete picture too.
3. No. In each room around $0$, however small, there are places with the colour $1$ and places with the colour $-1$. No colour at $0$ is near to both. The part that is ready is not closed, since it comes arbitrarily near to $0$ and does not contain it, so the theorem is not hurt.
:::

## History notes

**A paper in the middle of a war.** Heinrich Tietze was professor in Brünn, which is Brno today. When the First World War began in 1914, he was called up to the Austrian army, and he served until the war was over. His paper about functions that are continuous on a closed set was printed in 1915. It completed them in spaces with a distance. For all normal spaces the theorem stands in a paper of Pavel Urysohn, which came out in 1925, a year after his death. So one often finds both names on it. The paper of 1915 has six pages, and they are enough for every world in which one can measure.

*Source: J J O'Connor and E F Robertson, Heinrich Franz Friedrich Tietze, MacTutor History of Mathematics Archive, University of St Andrews. H. Tietze, Über Funktionen, die auf einer abgeschlossenen Menge stetig sind, Journal für die reine und angewandte Mathematik 145 (1915), pages 9 to 14. Encyclopedia of Mathematics, Urysohn-Brouwer lemma, encyclopediaofmath.org.*
