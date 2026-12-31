---
title: The Fine without a Witness
form: 2
quote: "I wasn't fast. I was early, several times."
by: "A coachman, before he was told to sit down"
---

The letter came from the court. The post at the upper end of the lake had stamped Oliver's card at ten o'clock. The post at the lower end had stamped it at half past ten. Between the two lie nine kilometres, and on the lake road a sledge may go fifteen kilometres an hour. So he had to pay three crowns. Oliver put on his good coat and went to the judge. Nobody had seen him drive, he said, neither at the bend nor in the wood. Who then could say that he had been too fast?

"Nobody saw you," said the judge. "Good. Then we'll do without."

Can she prove what nobody saw?

## The number that nobody drove

The judge was a woman who wanted a reason for every sentence, and for her own too. She began with a division. Nine kilometres in half an hour make eighteen kilometres in an hour.

| | Upper post | Lower post | Between them |
|---|---:|---:|---:|
| Time | 10:00 | 10:30 | half an hour |
| Place on the road (km) | 0 | 9 | 9 km |
| Mean speed | | | **18 km/h** |

![Figure 1. Two stamps and nine kilometres. What the sledge did between the two posts isn't on the card.](figs/01-en.svg)

Oliver had expected that. Eighteen, he said, was a mean. A mean is made with a pencil, after the journey. Perhaps he had stood still for a while and flown for a while, and had never in his life gone eighteen. If every second house in a street has two cats and the others have none, the mean is one cat, and not one house has it. That was a good answer, and the judge wrote it down. Then she asked for a second sledge.

## The sledge that wasn't there

This second sledge exists only in the head. It leaves the upper post at ten o'clock together with Oliver and goes at an even eighteen kilometres an hour, no faster and no slower, the whole way. That is $300$ metres in each minute. At half past ten it is at the lower post, and Oliver is there as well.

Now look at the gap between the two, how many metres Oliver is ahead. If he is behind, the gap is below $0$. We don't know it at five past ten, nor at twenty past. But we know it twice. At ten o'clock it is $0$, because they start together. At half past ten it is $0$, because they arrive together.

For such a thing there is Rolle's theorem. What begins and ends at the same height, has no jump and has a slope at each instant between, is level at least once on the way. The gap is $0$ at both ends. It has no jumps, since no sledge disappears here and turns up over there. It changes at some rate at each instant, since both sledges have a speed at each instant. So at some instant on the way the gap was neither growing nor shrinking.

And when does the gap between two sledges stop changing? When both go equally fast. The one in the head always goes eighteen. So at that instant Oliver went eighteen too, not on the average but on the road, with the pony and the bells. Eighteen is more than fifteen. That was the proof, and it took the judge four minutes.

![Figure 2. All that is known of the gap: it is 0 at ten and 0 at half past ten. However the line runs between them, without a jump and without a corner, it is level somewhere.](figs/02-en.svg)

::: {.verse}
**The Other Sledge**

| It has no bells, it has no horse,
| It leaves no track behind.
| It keeps an even, honest course
| And runs inside the mind.
|
| You may be first, you may be last,
| You start and finish level.
| So once, at least, you went as fast
| As that unhurried devil.
:::

## What Oliver had really done

Oliver was offended. If it was to be done like this, he said, then please with the truth. He hadn't driven like a pencil line at all! He had gone at twenty-seven, had lost his hat at the bend, had stopped, had gone back for it, and had then gone at twenty-seven again. The judge thanked him. The clerk wrote it all down, and this is what it looks like. Between the times of the table the speed changed evenly. A speed below $0$ means that he was driving back.

| Minute after ten | 0 | 4 | 10 | 13 | 14 | 15 | 19 | 26 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Speed (km/h) | 0 | 27 | 27 | 0 | −13.5 | 0 | 27 | 27 | 0 |
| Oliver (m) | 0 | 900 | 3600 | 4275 | 4162.5 | 4050 | 4950 | 8100 | 9000 |
| The sledge in the head (m) | 0 | 1200 | 3000 | 3900 | 4200 | 4500 | 5700 | 7800 | 9000 |
| Gap (m) | **0** | −300 | 600 | 375 | −37.5 | −450 | −750 | 300 | **0** |

Between the minutes $13$ and $15$ he went $225$ metres back for the hat. So he had been behind, ahead, behind again and ahead again. And how often was he going exactly eighteen? Four times: after $2$ minutes and $40$ seconds, after $11$ minutes, after $17$ minutes and $40$ seconds, and after $27$ minutes and $20$ seconds. Each time he was passing through eighteen, on his way up or down, and each time the gap was just turning. The judge had promised one such instant at least. She hadn't known when it was, and she hadn't said that she did.

![Figure 3. Above, Oliver's speed, which is exactly 18 at four instants. Below, the gap, which turns at the same four instants.](figs/03-en.svg)

## The picture without sledges

Take the sledges away. A curve $f$ runs from the place $a$ to the place $b$. Draw the straight line from its beginning to its end. This line is called the **chord**. It climbs evenly, with the slope

$$m=\frac{f(b)-f(a)}{b-a}.$$

The chord is the sledge in the head. The gap between the curve and the chord is $g(x)=f(x)-f(a)-m(x-a)$. At $a$ it is $0$, and at $b$ it is $f(b)-f(a)-m(b-a)=0$. So there is a place $c$ inside with $g'(c)=0$. And $g'(c)=f'(c)-m$, therefore $f'(c)=m$. This is the **mean value theorem**: somewhere between the ends the tangent, the straight line that touches the curve there, has the same slope as the chord. If the chord is level, this is Rolle's theorem. If it isn't, we take away its even climb, and Rolle's theorem does the rest.

![Figure 4. The curve √x from 0 to 4. The chord has the slope 1/2, and at the place 1 the tangent has the same slope.](figs/04-en.svg)

For $f(x)=\sqrt x$ from $0$ to $4$ the chord climbs from $0$ to $2$, and its slope is $\frac12$. The slope of the curve is $\frac1{2\sqrt x}$, and that is $\frac12$ at $1$. At the very beginning this curve goes straight up and has no slope. It does no harm, for the slope is needed only at the places inside.

Inside, however, it is needed everywhere. Think of a cart that goes at $10$ kilometres an hour for a quarter of an hour, gets a push, and at once goes at $26$ for another quarter. Its mean speed is $18$, and it never went at $18$, for the push made a corner in its curve. Such a push takes away the exact $18$. It wouldn't have saved Oliver from the fine. With no more than $15$ at every instant, pushes or not, he would have come at most $7.5$ kilometres in half an hour, and not nine.

## A number without a calculator

The theorem says that there's an instant, but not which one. For the fine that was enough. It is also enough for an estimate. We write it as

$$f(b)-f(a)=f'(c)\,(b-a).$$

The distance is the speed at some instant, times the time. If we know between which limits all the speeds lie, we know between which limits the distance lies.

After the trial Alice wanted to know how long the side of a square garden is that has $101$ square metres. With $100$ it would be ten metres. So how much does $\sqrt x$ grow from $100$ to $101$? The step has the length $1$, so it grows by $\frac1{2\sqrt c}$, with some $c$ between $100$ and $101$. Nobody knows this $c$. But its root is more than $10$, and it is less than $11$. So the growth lies between $\frac1{22}$ and $\frac1{20}$, and the side is longer than $10.045$ and shorter than $10.05$ metres. The calculator says $10.04988$. Chapter 7 would have taken the slope at $100$ and answered "about $10.05$". Now we also know how wrong that can be: less than half a centimetre.

## One instant for two

On Sunday the judge walked round the end of the lake. After $t$ hours she was $f(t)=3t-t^2$ kilometres east and $g(t)=t$ kilometres north of her door. After two and a half hours she sat on a bench, $1.25$ kilometres east and $2.5$ north. A crow flies there in a straight line, two kilometres north for each kilometre east.

Did the judge ever walk exactly in the direction of the crow? Oliver wanted to use the theorem twice, once for the east and once for the north. But that gives two instants, and nobody says that they are the same. The judge took one gap again, $2f(t)-g(t)$. On the line of the crow north is twice as much as east, so there this gap is $0$. At her door it is $0$, and on the bench it is $0$. So at some instant $c$ in between its slope is $0$, that is, $2f'(c)-g'(c)=0$. At that instant she goes north twice as fast as east, just like the crow. In numbers: $f'(t)=3-2t$ and $g'(t)=1$, and $2(3-2t)=1$ at $t=1.25$.

![Figure 5. The walk of the judge on the map, seen from above. After one hour and a quarter she is farthest from the line of the crow and walks in its direction.](figs/05-en.svg)

This is **Cauchy's form** of the theorem. North by east for the whole walk is $\frac{2.5}{1.25}=2$, and at one instant north by east for the two speeds is also $2$. So we have two functions and one instant for both of them. We shall need it when two numbers that both shrink to $0$ are divided by each other.

## The road so far

![Figure 6. From the two stamps to one instant for two functions.](figs/06-en.svg)

Oliver paid three crowns. For twenty-seven kilometres an hour it would have been twelve, but the letter said three, and the judge left it at that. He got a receipt with a stamp on it. The time was on it as well, and he put it away carefully, far from any other piece of paper with a time.

::: {.verse}
**The Receipt**

| Two stamps, a road, a clock, a pen,
| And nobody to see.
| The mean was eighteen there and then,
| The fine for that was three.
|
| "But no one drives a mean!" I cried.
| She said, "You did, you know.
| No sledge can leap a gap, or slide
| At once from fast to slow."
|
| A drive that has no gap, no knock,
| Has one time, on its way,
| Exactly what the road and clock,
| When you divide them, say.
:::

While the judge was locking the court, she missed something. On the window sill there had been a sausage. Now there was a plate there, and on the mat before the stove lay Euclid, who had been in the room the whole morning. He wears a bell. Alice had been listening for it and could swear that at each instant his speed had been $0$. Is that enough to say that he never left the mat?

## The mathematical secret

> **Mean value theorem.** Let $f$ be continuous on $[a,b]$ and differentiable in $(a,b)$, with $a<b$. Then there is a $c$ in $(a,b)$ with $f(b)-f(a)=f'(c)\,(b-a)$.
>
> **With a step.** If $f$ is differentiable on an interval that contains $a$ and $a+h$, then $f(a+h)=f(a)+f'(a+\theta h)\,h$ for some $\theta$ with $0<\theta<1$. Here $h$ may also be negative.
>
> **Cauchy's form.** Let $f$ and $g$ be continuous on $[a,b]$ and differentiable in $(a,b)$, with $a<b$. Then there is a $c$ in $(a,b)$ with
>
> $$\big(f(b)-f(a)\big)\,g'(c)=\big(g(b)-g(a)\big)\,f'(c).$$
>
> If $g'$ is nowhere $0$ in $(a,b)$, then one may divide: $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f'(c)}{g'(c)}$.

The Greek letter $\theta$, read "theta", is the part of the step after which the place $c$ comes, for example $\theta=\frac12$ for half way. This form is handy when the step $h$ gets small, because $a+\theta h$ is then squeezed towards $a$. One may divide in the last line because $g(b)=g(a)$ would give a place with $g'=0$, by Rolle's theorem.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Mean value theorem | Two stamps on Oliver's card | Go from two ends to one instant between them |
| Subtract the even drive | The sledge without bells | Turn each case into Rolle's theorem |
| Chord and tangent | The root and its chord from $0$ to $4$ | See the theorem on a graph |
| No push and no jump | The cart that never went at 18 | Know when it fails |
| Limits for the slope | The garden of 101 square metres | Estimate, and know how wrong it can be |
| Cauchy's form | The judge beside the line of the crow | One instant for two functions |

## Think about it

1. Which place $c$ does the theorem promise for $f(x)=x^3$ from $0$ to $3$?
2. A car needs $70$ minutes for $100$ kilometres. Prove that it once went faster than $85$ kilometres an hour.
3. Take $f(x)=x^2$ and $g(x)=x^3$ from $0$ to $1$. Find the place for $f$ alone, the place for $g$ alone, and the place of Cauchy's form.

::: {.answers}
**Answers.** 1. The chord has the slope $\frac{27}3=9$. From $3c^2=9$ we get $c=\sqrt3$. 2. The mean speed is $\frac{100}{70}\cdot60$, that is about $85.7$ kilometres an hour. At some instant the car went exactly at this speed, and it is more than $85$. 3. For $f$ alone $2c=1$, so $c=\frac12$. For $g$ alone $3c^2=1$, so $c\approx0.58$. In Cauchy's form both differences are $1$, so $3c^2=2c$, and $c=\frac23$. These are three different places.
:::

## History notes

**The theorem on the motorway.** On Italian motorways there is a system called Tutor. It notes when a car passes a first gate and when it passes a second one, and from the distance and the time it calculates the mean speed. In 2026 the Italian police named 204 stretches with this control, altogether about 1,987 kilometres. A driver who brakes only at the two gates gains little by it. The law there looks at the mean speed itself and needs no theorem. But a driver who says that he never went so fast is contradicted by one: at some instant between the gates his speed was equal to the mean.

*Source: Polizia di Stato, "Sistema Tutor", www.poliziadistato.it, page of 3 August 2026.*

**A late name.** The theorem is much older than its English name. Jeff Miller, who collects the earliest uses of mathematical words, found "theorem of mean value" in 1889, in a life of the Irish mathematician William Rowan Hamilton. The word "mean" is the one in "mean speed". It says what the theorem compares: a slope at one place with the mean slope of the whole way.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry "Mean value theorem".*
