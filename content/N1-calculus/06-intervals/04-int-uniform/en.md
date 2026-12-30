---
title: One Rope Length for the Whole Slope
form: 2
quote: "We sell one length to each customer. Which length it is to be, the customer has to know."
by: "The rope shop, in answer to three letters"
---

The order form had twelve boxes, and Imsoll had filled in eleven of them. They were about his name and his street. In the twelfth stood "Length", and under it in small print: "One length per order."

Imsoll wanted the rope for height signs. A walker who knows his height can find his place on the map, even when he cannot see his feet. So each sign shall bear the height of the place where it stands, and the signs stand one rope apart: a sign, one rope of path, a sign, one rope of path. The walker reads the last sign that he has passed. The mountain club had written how good that must be: the number on it must differ from the walker's own height by less than 10 metres. This must be so *everywhere*.

## Each place has its own rope

It is the path of tale 6.1, from 800 metres at the bridge to 1,300 metres at the chapel. Alice looked at one place first. She called a rope *good* at this place if each point of the path that is less than one rope away differs in height by less than 10 metres. Then she wrote down the longest good rope at four places.

| Place (m from the bridge) | What the path does there | Longest good rope |
|---:|---|---:|
| 1300 | The top of the hump, almost level | 133 m |
| 1600 | Goes down, 7 m on 50 m | 71 m |
| 2200 | Goes up, and soon more steeply | 45 m |
| 2800 | Goes up, 16 m on 50 m | 31.25 m |

This is the bet of Chapter 5 with a rope in it. An error is named, here 10 metres, and I must answer with a stretch around the place in which the height stays within the error. If I can do this for each error, the height is continuous at this place. Because the path has no jump, each place has a good rope. But the ropes are not the same.

![Figure 1. Three places of the path, drawn to the same scale. Each box is 10 metres up and down from the place, and it is as wide as the longest good rope allows.](figs/01-en.svg)

The form wants one rope for all. On this path that is easy. A shorter rope than the longest good one is good too, so the steepest place decides. The path is nowhere steeper than 16 metres on 50, and on such a piece you need 31.25 metres to gain 10. So a rope of 30 metres is good at every place at the same time, and 107 signs are enough. Imsoll wrote a neat "30" in the box.

The shop counted in centimetres.

## The fence

The rope that came by post was as long as a ruler, and with it came the boards, 107 of them, each 30 centimetres wide. Imsoll was surprised. But he did one thing after the other. He set a sign, laid the rope, set a sign, laid the rope, and each board touched the one before it. By noon he had a fence of 32 metres. The first seventeen boards all said "800 m". The last one said "803 m".

![Figure 2. The first boards of the row. Each number is right, and each board touches the next.](figs/02-en.svg)

It must be said that no sign was wrong. The rope was good, too, at every place. A shorter rope is never worse for the error. It only costs more signs, and here all the signs were used up when the path had hardly begun.

::: {.verse}
**The Fence**

| The rope they sent was one foot long.
|     He laid it, set a sign,
| And laid it, set a sign, and so
|     He built a wooden line.
|
| "Eight hundred metres," said the first.
|     The second said the same.
| The third, the fourth, the fifth agreed,
|     And nobody to blame.
|
| A goat came by and read the row,
|     As goats have time to do.
| It knew its height at every step,
|     And could not wander through.
:::

The next day Imsoll pulled all the boards out again and laid the little rope a hundred times for each sign.

## A wall that asks for less and less

Then Professor Abel asked for signs as well. We know his wall from tale 6.3. It is drawn on a paper napkin, it is $100/x$ metres high at $x$ kilometres from its end, and the end itself is missing. It has no jump anywhere. Again the error shall be less than 10 metres.

| Distance from the end | Height there | Longest good rope |
|---:|---:|---:|
| 1 km | 100 m | 91 m |
| 0.5 km | 200 m | 24 m |
| 0.3 km | 333 m | 8.7 m |
| 0.1 km | 1,000 m | 1 m |
| 0.01 km | 10,000 m | 1 cm |

Again each place has a good rope. (At $a$ kilometres it is $\frac{a^2}{10+a}$ kilometres long.) But nearer to the end there is always a place that needs a still shorter one. On the path of the hut you can take the smallest of all ropes. Here there is no smallest. The ropes go down toward 0, and with a rope of length 0 you do not get from sign to sign.

![Figure 3. The longest good rope at each place. On the path of the hut it never falls below 31.25 metres. On the wall it goes down toward 0 at the missing end.](figs/03-en.svg)

## Who speaks first

So there are two games, and they differ only in the order. In both, Oliver names an error first.

In the first game Oliver then names a place, and *after* that Alice cuts her rope. She may look at the place first. On the wall she wins each time.

In the second game Alice has to cut her rope at once, and only *after* that does Oliver name a place. This is the game with the order form. If Alice can win it for each error, the function is called **uniformly continuous**. "Uniform" means that one and the same rope serves everywhere. On the path of the hut Alice wins the second game too. On the wall she loses.

The order matters outside of mathematics as well. "For each door there is a key" is true in every decent town. "There is one key for all doors" would be a matter for the police.

How does Oliver win on the wall, whatever Alice cuts? He need not look for one bad place. He sends two walkers. They come nearer and nearer to one another, but their heights do not:

| $n$ | First walker, $\frac1n$ km | Second walker, $\frac{1}{n+1}$ km | Apart on the ground | Apart in height |
|---:|---:|---:|---:|---:|
| 1 | 1,000 m | 500 m | 500 m | 100 m |
| 10 | 100 m | 90.9 m | 9.1 m | 100 m |
| 32 | 31.25 m | 30.30 m | 0.95 m | 100 m |
| 100 | 10 m | 9.90 m | 0.10 m | 100 m |

The heights are $100n$ and $100(n+1)$ metres, so they differ by exactly 100 metres in each row. If Alice cuts a rope of 1 metre, Oliver takes row 32. If she cuts 1 centimetre, he takes row 316. No rope is short enough for all rows, and so no rope is good for the whole wall. Two walkers who meet on the ground and not in height are a proof that there is no rope.

![Figure 4. Three pairs of walkers on the wall. The steps up are all 100 metres, but the steps to the side become shorter and shorter.](figs/04-en.svg)

## Steep is not the same as bad

It looks as if the steepness were guilty. Look at two more slopes before you say so.

The first has the height $\sqrt x$, for $x$ from 0 to 1. At 0 it goes up vertically, and no number says how steep it is there. Still, one rope is enough. The difference of two roots, multiplied by itself, is at most the difference of the two numbers:

$$(\sqrt x-\sqrt y)^2\le|\sqrt x-\sqrt y|\,(\sqrt x+\sqrt y)=|x-y|$$

If the numbers are less than 0.01 apart, the roots are less than 0.1 apart. For the error 0.1 the rope 0.01 is good everywhere, and for the error $\varepsilon$ the rope $\varepsilon^2$. The slope is steep, but only for a short way, and it does not get far there.

The second has the height $x^2$, and it has no end at all. At each place its steepness can be measured, and there is no wall. But let the walkers stand at $n$ and at $n+\frac1n$. Their distance $\frac1n$ goes to 0, and their heights differ by $2+\frac1{n^2}$, so always by more than 2. Far out each rope is too long.

![Figure 5. Equal boxes on each slope. On the left the curve leaves each box through its sides, even at 0. On the right, far out, it leaves through the top and the bottom.](figs/05-en.svg)

| Slope | Steep? | Both ends there? | One rope? |
|---|---|---|---|
| The path of the hut | At most 16 m on 50 m | Yes | Yes |
| $\sqrt x$ from 0 to 1 | Without measure at 0 | Yes | Yes |
| The wall $100/x$ up to 1 | Without measure toward the end | One end is missing | No |
| $x^2$ without an end | More and more, but never without measure | One side has no end | No |

The column that agrees with the last one is not the steepness. It is the ends. (A missing end is a danger and does not always do harm: if you take away the point 0 from $\sqrt x$, the rope stays good.)

## Why both ends are enough

Take a path with both its ends and without a jump, and suppose that *no* rope is good for the error 10 metres. We follow Oliver and see what he would need.

The rope of 1 metre fails, so there are two walkers less than 1 metre apart, with heights that differ by 10 metres or more. The rope of half a metre fails too, and there is a pair for it, and so on: pair number $n$ stands less than $\frac1n$ of a metre apart, and its heights still differ by 10 metres or more. This is an endless list of bad pairs on a path with two ends.

In tale 6.3 we saw what an endless supply of pebbles must do on such a path: infinitely many of them crowd at some place $c$. The first walkers of the pairs do it too. The second walkers have to come along, because they stand less and less far from the first. And $c$ is on the path, because the path has both its ends.

But at $c$ the path has no jump, so $c$ has a rope of its own. Name an error of 5 metres. There is a stretch around $c$ in which each height differs from the height at $c$ by less than 5 metres. A late pair stands in this stretch with all four boots. Then the first walker is less than 5 metres from the height at $c$, and so is the second. So the two differ from one another by less than 10 metres. But they are a bad pair. That cannot be, and so there is a rope that is good everywhere.

![Figure 6. A late pair near $c$. Both walkers are inside the band of 5 metres up and down, so their heights cannot differ by 10.](figs/06-en.svg)

The proof works for each error in the same way, with half of the error at $c$. And it shows where Oliver's pairs go when he wins. On the wall they crowd at the end that is missing, and there nobody has a rope. On the endless $x^2$ they do not crowd at all. They walk away.

## What one rope buys

Somebody wants to print a table of $x^2$ for $x$ from 0 to 1, and each reader shall take the nearest entry and be wrong by less than 0.01. How many entries? Between two numbers of this piece we have $|x^2-y^2|=(x+y)|x-y|\le2|x-y|$. So the rope 0.005 is good everywhere, and 201 entries do it for all readers, also for those who come later with numbers that nobody thought of.

This is the use of it. With one rope you can replace an endless curve by a finite list, and you know beforehand how large the error can be. In Chapter 10 we shall cut an area under a curve into thin strips and treat each strip as if its top were level. That this is allowed rests on one rope for all strips.

## The road so far

![Figure 7. From the order form to the pairs that crowd. The last box is what the theorem does not tell.](figs/07-en.svg)

On the back of the order form Alice wrote:

::: {.verse}
**Who Goes First**

| If you must name the place, and then
| I cut the rope, I win again,
| For where a path has got no jump
| Each place has rope, each dip, each hump.
| But if I have to cut it first
| And you may look where it is worst,
| I'm safe on paths with both their ends.
| Beside the wall it all depends
| On you. You step up very near,
| And every rope's too long, I fear.
:::

On Saturday the fog came, so thick that the signs were needed at once. Somebody shouted from below. It was Professor Abel, who had come to look at the signs and had walked past all of them. But he had the height glass. "I am at one thousand metres!" he called. "Exactly! Bring soup!" Imsoll took the pot. Then he stood still at the door. The glass gives a height to each place. Does it also give a place to each height? That is the next story.

## The mathematical secret

> **Uniformly continuous.** A function $f$ is uniformly continuous on a set $D$ if for each $\varepsilon>0$ there is a $\delta>0$ such that $|f(x)-f(y)|<\varepsilon$ for all $x,y\in D$ with $|x-y|<\delta$.
>
> **How to show that it is not.** Find an $\varepsilon>0$ and points $x_n,y_n\in D$ with $x_n-y_n\to0$ and $|f(x_n)-f(y_n)|\ge\varepsilon$ for all $n$.
>
> **Theorem of Heine and Cantor.** If $f$ is continuous on a closed interval $[a,b]$, then $f$ is uniformly continuous on $[a,b]$.

How to read the signs: $\varepsilon$, read "epsilon", is the error that is named. $\delta$, read "delta", is the rope. $D$ is the set on which the function has its values, here the path. In the first definition $\delta$ comes before $x$ and $y$, so it may depend on $\varepsilon$ and on nothing else. For plain continuity the order is: for each place $x$ and each $\varepsilon$ there is a $\delta$. There $\delta$ may depend on $x$ too.

A function that is uniformly continuous is also continuous: a rope that is good everywhere is good at each single place. The other way round is only true with a condition on the path, and the closed interval is such a condition.

One warning. For $x^2$ from $-R$ to $R$ the rope $\frac{\varepsilon}{2R}$ is good. So $x^2$ is uniformly continuous on each of these pieces, however large $R$ is. It does not follow that it is so on the whole line, which is made of all these pieces. The ropes $\frac{\varepsilon}{2R}$ go to 0.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Continuous | First the place, then the rope | Know the function near one place |
| Uniformly continuous | The order form with one box | One rope for all places at once |
| Shorter is good too | The fence with "800 m" on it | Take the smallest rope, if there is one |
| Two walkers | Together on the ground, 100 m apart in height | Prove that there is no rope |
| Steep is not bad | $\sqrt x$ at 0 | Do not judge by the look of the curve |
| Heine and Cantor | Bad pairs crowd at a place that has a rope | On $[a,b]$, continuous is enough |

## Think about it

1. Find one rope for $x^3$ from $-1$ to 1 and the error 0.03. Here $x^3-y^3=(x-y)(x^2+xy+y^2)$ helps.
2. Professor Abel gives up the last ten metres of his wall. It now goes from 0.01 kilometres to 1 kilometre, with both ends. Is there one rope for the error 10 metres?
3. Alice's proof says that there is a good rope for each path with both ends and no jump. Can Imsoll read from it which number to write in the box?

::: {.answers}
**Answers.** 1. From $-1$ to 1 each of the three parts $x^2$, $xy$, $y^2$ is at most 1. So $|x^3-y^3|\le3|x-y|$, and the rope 0.01 is good everywhere. 2. Yes. The wall has no jump and now has both its ends. The worst place is the new end, and there a rope of 9 millimetres is just good enough. It is one rope, but the shop will be pleased about the number of signs. 3. No. The proof only shows that it cannot be true that all ropes fail. To find the number he must know more, for example how steep the path is at most.
:::

## History notes

**Said early, printed late.** The theorem has the names of Heine and Cantor. Eduard Heine, a professor in Halle, proved it in print in 1872. But Peter Gustav Lejeune Dirichlet had already proved it in his lectures. One history gives the year 1852 for these lectures. Another gives 1862, and this must be a slip, because Dirichlet died in 1859. His lectures were not printed before 1904, 45 years after his death. Whoever had sat in the lecture room knew the theorem. All the others had to wait for Heine. Even a sentence that is true for all places at once can reach them at very different times.

*Source: M. Raman-Sundström, "A pedagogical history of compactness", 2010, arXiv 1006.4131, and J. J. O'Connor and E. F. Robertson, "Eduard Heine" and "Johann Peter Gustav Lejeune Dirichlet", MacTutor.*

**One length, fixed before the walk.** People who measure heights for maps walk along a line with a level and a staff with numbers. They look through the level at the staff, and write down how much higher or lower it stands. How far away may the staff be? A rule book of the United States answers before anybody knows the hill: at most 50 metres in the best class of work, 60 or 70 in the next ones, and 90 in the lowest class. A smaller error is asked for, and so a shorter distance is allowed. First the error, then the length, and only then the place. This is the order of the second game.

*Source: Federal Geodetic Control Subcommittee, "Specifications and Procedures to Incorporate Electronic Digital/Bar-Code Leveling Systems", version 4.1.*
