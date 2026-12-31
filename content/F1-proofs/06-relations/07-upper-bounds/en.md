---
title: The Lowest of the High Steps
form: 2
quote: "I am nearly there. I have been nearly there since Easter."
by: "A snail, on its way up the first step"
---

The wreath hung so high that the night watchman took it for an owl.

It was Sunday. The four guilds had hung their banners on the cliff behind the town, and a staircase is cut into this cliff. The mayor had asked for a wreath, and it should hang *so high that no banner reaches higher*. The chimney sweep likes to do things thoroughly. He had carried it up to step $40$. One could no longer see from the square that there were flowers in it.

"Is that wrong?" asked the sweep. It was not wrong, and that was the trouble.

## Fifteen

Alice walked along the foot of the cliff and counted. The banners reached with their upper edges to the steps $12$, $9$, $15$ and $11$. She tried a few steps for the wreath:

| Wreath on step | 12 | 9 | 15 | 11 |
| --- | --- | --- | --- | --- |
| 14 | not lower | not lower | lower | not lower |
| 15 | not lower | not lower | not lower | not lower |
| 16 | not lower | not lower | not lower | not lower |
| 40 | not lower | not lower | not lower | not lower |

A step that is not lower than any of the four is called an **upper bound** of the four numbers. Step $14$ fails because of one banner. Step $40$ is an upper bound, and so are $16$ and $15$ and all the others from $15$ on. There are many upper bounds, and the sweep had chosen one of them with a clear conscience.

The mayor had wanted something else and not said it: the lowest of these high steps. It is called the **least upper bound**. It has to do two things. It must itself be an upper bound, and it must come before each other upper bound. For the four banners it is $15$. The sweep sighed, climbed up again and hung the wreath on step $15$.

![Figure 1. The cliff with the four banners. The wreath belongs on step 15. Each higher step would be allowed too.](figs/01-en.svg)

![Figure 2. The four numbers as dots, and all their upper bounds as an orange ray. The least of them is 15.](figs/02-en.svg)

## Three last people

When the sweep was down again, the mayor went up to see with his own eyes that nothing hung on step $40$ any more. So the procession below had to get ready without him. Seven places were left, for the smith and the miller share one, and at once there was a quarrel. On Saturday they had learned who goes first. Now it was about the last place.

The teacher said that she would go last, because nobody had to walk behind her. That was true. Nobody but the mayor has a key, a lamp and one more badge. But the gardener said the same of himself with his key and his broom, and the watchman of himself with lamp and broom. All three were right.

Two things must be kept apart here. Somebody is **maximal** in a group if nobody in the group comes after him. Somebody is the **greatest** in the group if all the others come before him. The teacher is maximal among the seven. But she is not the greatest, because the watchman does not come before her: he has a broom, and she has none. Among the seven there are three maximal people and no greatest one. When the mayor is there, he is the greatest, and then the three are no longer maximal.

In the picture whoever comes later is drawn higher. So from now on "above" means the same as "after", and "below" the same as "before".

![Figure 3. On the left the seven without the mayor: three of them have nobody above. On the right all eight: only the mayor has nobody above, and all the others are below him.](figs/03-en.svg)

There cannot be two greatest ones. If $g$ and $h$ were both the greatest, $g$ would come before $h$, and $h$ before $g$. By antisymmetry they are the same. And if there is a greatest one, no other can be maximal, because the greatest comes after him. With plain numbers one does not notice the difference between the two words. There any two are comparable, so whoever has nobody above him has all the others below him.

::: {.verse}
**The Quarrel for the End**

| "There's nobody behind me here,
|     So I'm the last," said one.
| "Behind me too the road is clear,"
|     Two others had begun.
|
| All three were right, and none could be
|     The one behind them all.
| For he who stands there has to see
|     The others, great and small.
:::

## The snail

On the first step sat Oliver and watched a snail. It wanted to go from the ground up to the edge of the step. Each hour it did half of the way that was still left. After the first hour it was at $\frac12$ of the height, then at $\frac34$, then at $\frac78$. "How far does it get?" he asked.

It never reaches the edge, because half of the way that is left always remains. All its stops lie below $1$. So the edge, at height $1$, is an upper bound.

Now take more than the stops. Take *all* heights below $1$, also those at which the snail never rests, and call this set $S$. Which height in $S$ is the greatest? Suppose that somebody says: "This one, $u$." Then one puts the snail there. An hour later it sits in the middle between $u$ and $1$, and that is at

$$\frac{u+1}{2}.$$

This is higher than $u$ and still below $1$. So $u$ was not the greatest. The same works with each height in $S$ that somebody may name. **The set of all heights below $1$ has no greatest element.**

It has a least upper bound all the same. A height $u$ below $1$ is no upper bound, since the snail finds a higher one that is in $S$. The first one that will do is $1$. It does not belong to $S$, but it is exactly at the end of $S$. One writes $\sup S$ for the least upper bound of a set $S$, so here $\sup S=1$. A greatest element is always in the set, and a least upper bound may lie outside. So it can say where a set ends even if the set has no greatest element.

![Figure 4. The snail on the first step, drawn large. Each stop halves the way that is left, and each piece of the coloured bar is the way of one hour. The edge at height 1 is above all stops and is none of them.](figs/04-en.svg)

If a set does have a greatest element, that element is also the least upper bound. It is an upper bound because it is the greatest. And no upper bound can be smaller, because each of them is at least as high as this element. So it was with the $15$.

## Without height

So far everything was about height. But the definition only needs an order. When the doctor with the key and the smith with the lamp ask for somebody who comes after both of them, he must wear a key and a lamp. The teacher does, and the mayor does. The teacher comes before the mayor, so she is the least upper bound. For collections it is the union: everything that is in one of the two, and nothing more.

And in the order "divides"? An upper bound of $4$ and $6$ is a number that is divided by both: $12$, $24$, $36$ and so on. Go through the multiples of $6$, that is $6,12,18,24,30,36$ and so on. Only every second one is divided by $4$ too, and these are the multiples of $12$. So $12$ divides each upper bound, and it is the least one, the least common multiple. If one turns the order round, one gets **lower bounds** and the *greatest* lower bound. For $4$ and $6$ the lower bounds are $1$ and $2$, and the greatest is $2$.

![Figure 5. Two times the same question. The lowest thing above the key and the lamp is the pair of both. The lowest number above 4 and 6 is 12.](figs/05-en.svg)

There can be only one least upper bound. If there were two, each would come before the other, and antisymmetry makes them one. That is the proof from the quarrel once more.

## When there is none

But is there always one? Three things can go wrong.

The first: there is no upper bound at all. If the staircase had a step for each natural number, there would be no place for a wreath above all steps. After each step $n$ comes the step $n+1$.

The second: there are upper bounds, and none of them is the least. For next year the mayor planned a fourth badge, a bell. On his list the doctor had the key and the smith had the lamp. The teacher now had key, lamp and broom, the watchman had key, lamp and bell, and the mayor had all four. Who comes after both the doctor and the smith? The teacher, the watchman and the mayor. The mayor is not the least of the three, for the other two come before him. But of these two neither comes before the other. And nobody on the list has only key and lamp. So there is no least one.

![Figure 6. The plan for next year. Three people are above the doctor and the smith. The mayor is above the other two, and between these two there is no order. So none of the three is the least.](figs/06-en.svg)

The third is the strangest, because it happens among plain numbers in a row. Take all fractions $x$ for which $x\leq0$ or $x^2<2$. The part $x\leq0$ is there for the negative fractions. The square of $-2$ is $4$, but $-2$ lies far to the left and should be in the set. The number $2$ is an upper bound. So is $1.5$, because $1.5^2=2.25$. So is $1.42$, because $1.42^2=2.0164$, and so is $1.415$. The bounds come down, but among the fractions there is no least one. For that two reasons are needed. A least one would have to have exactly the square $2$. We take this on trust here, the volume on calculus proves it. And there is no fraction with the square $2$, as Chapter 3 shows. **At the place where the wreath belongs, the fractions have a hole.** To close such holes, one needs the real numbers.

![Figure 7. A very small piece of the number line, drawn large. The upper bounds come down from the right, 1.42 and then 1.415. The bound 1.5 is far outside the picture. The place they come down to is not a fraction.](figs/07-en.svg)

And if the wind takes all the banners? Then each step is an upper bound, down to the ground, for nobody can show a banner that reaches higher.

## The road so far

| Set | Order | Greatest element | Least upper bound |
| --- | --- | --- | --- |
| $9,11,12,15$ | by size | $15$ | $15$ |
| all heights below $1$ | by size | none | $1$ |
| all natural numbers | by size | none | none |
| key, lamp | badges | none | key and lamp |
| $4,6$ | "divides" | none | $12$ |
| fractions with $x\leq0$ or $x^2<2$ | by size, only fractions | none | none |

![Figure 8. What lies on what. First one asks for upper bounds, then for the least among them. Antisymmetry says that there is at most one. That there is one, nobody promises.](figs/08-en.svg)

::: {.verse}
**The Wreath**

| Hang it on forty, hang it high,
|     No banner comes so far.
| But then it's only for the sky,
|     And not for where we are.
|
| On fourteen one flag tops it yet,
|     So one step more, and stay.
| On fifteen now the wreath is set,
|     And there it hangs today.
:::

At noon the wreath hung on step $15$, and one could see from the square that it was made of asters. The procession began. The twin went first, and this time nobody had to call him. Behind him came the others, then the three who had all been last, and at the very end the mayor. He had climbed up and down $40$ steps after a good breakfast, and on the way the top button had jumped off his coat. All evening he looked for one that went with the others. Professor Abel said that he had a whole drawer of them in his kitchen. The mayor grew quiet. Can one do all this with a drawer of buttons?

## The mathematical secret

> Let $\preceq$ be a partial order on $A$, and let $S$ be a subset of $A$.
>
> **Greatest, maximal.** An element $g\in S$ is the greatest element of $S$ if $x\preceq g$ for each $x\in S$. An element $m\in S$ is maximal if there is no $x\in S$ with $m\prec x$. A greatest element is the only maximal one.
>
> **Upper bound.** An element $u\in A$ is an upper bound of $S$ if $s\preceq u$ for each $s\in S$. It need not be in $S$.
>
> **Least upper bound.** An element $b\in A$ is a least upper bound of $S$ if it is an upper bound of $S$ and $b\preceq u$ for each upper bound $u$ of $S$. There is at most one, and it is called $\sup S$. There may be none.
>
> **Two examples.** For the order $\subseteq$ the least upper bound of two sets is their union. For the order "divides" on the numbers $1,2,3,\dots$ it is the least common multiple.

Read $\sup S$ as "supremum of $S$". Turn the order round, and you get lower bounds and the greatest lower bound, $\inf S$, the "infimum".

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Upper bound | The wreath on step 40 | To say that something does not go higher |
| Least upper bound | The wreath on step 15 | To say it as exactly as possible |
| Maximal, not greatest | Three last people | Not to take "nobody above" for "above all" |
| No greatest element | The snail below the edge | To describe the end of a set that does not reach it |
| No least upper bound | A row of fractions with a hole | To see why one needs more numbers |

## Think about it

1. Take the numbers $1-\frac1n$ for $n=1,2,3,\dots$, thus $0,\frac12,\frac23,\frac34$ and so on. Find the least upper bound. Is there a greatest element?
2. Among the divisors of $12$, ordered by "divides", find the least upper bound and the greatest lower bound of $2$ and $3$.
3. Look at the eight people of the procession. Who is the least upper bound of the smith (lamp) and the sweep (broom)? Who is the greatest lower bound of the teacher (key, lamp) and the gardener (key, broom)?

::: {.answers}
**Answers.** 1. It is $1$. All the numbers are below $1$. A number $u<1$ is no upper bound: choose $n$ so large that $\frac1n$ is smaller than the gap $1-u$, then $1-\frac1n$ is greater than $u$. There is no greatest element, because after $1-\frac1n$ comes $1-\frac1{n+1}$. 2. The upper bounds are $6$ and $12$, so the least is $6$. The only lower bound is $1$. 3. The watchman wears a lamp and a broom and nothing more, so he is the least upper bound. The doctor wears only the key, which both of them have, so he is the greatest lower bound.
:::

## History notes

**A hole in the lecture.** In the autumn of 1858 Richard Dedekind had to lecture on calculus for the first time, at the Polytechnic School in Zürich. He used pictures of growing quantities that come close to a limit, and felt that a real foundation was missing. On 24 November he found one. He cut the number line into a left and a right part and asked whether a number sits at the cut. Among the fractions there are cuts where none sits, and there he created a new one. He published it only in 1872, and thought that many readers would find it very commonplace.

*Source: Richard Dedekind, "Continuity and Irrational Numbers", in Essays on the Theory of Numbers, Project Gutenberg. MacTutor History of Mathematics Archive, "Richard Dedekind".*

**The top step.** Beside the railway up the Niesen, a mountain in Switzerland, there is a staircase with $11{,}674$ steps. The railway calls it the longest staircase in the world. A race is run on it, and the next one, the 24th, is planned for Saturday, 12 June 2027. So its steps are a set with a greatest element, and that is also its least upper bound.

*Source: Niesenlauf, niesenlauf.ch, read in December 2026.*
