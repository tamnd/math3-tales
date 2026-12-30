---
title: The Boat between Two Boats
form: 2
quote: "In fog I play the wrong notes too. They are easier to find."
by: "The first trombone, on the way home"
---

Nobody saw the mail boat that night, but everybody could hear where she was not.

She was not on the left, because on the left there was a boat with forty geese. The geese were on their way to a market and did not agree with it. She was not on the right, because on the right went the boat with one of the brass bands, on its way home. The first trombone blew all the time, so that no one would run into him. Between the two, without a light, went the mail boat. Palsev stood at the helm in her yellow oilskin and steered by ear: never to the left of the geese, never to the right of the trombone.

On the bank stood the landlady with a pot lid and a spoon. "Where is she going?" she called into the fog. "Forty geese," said Oliver, who had counted voices. This was no answer yet. But the geese are one of two neighbours, and two neighbours will be enough.

![Figure 1. Three boats in the fog. One looks along the river, so one sees only what is left and what is right, and not which boat goes first.](figs/01-en.svg)

## What the ears know

The boats went one behind the other, and each had its own distance from the bank of the inn. For us only this distance counts, in metres. The bank is on the left. Even a wrong note tells the ear where it comes from, and so Alice wrote down the places of both outer boats every minute. At minute $n$ the geese were at $20-\frac6n$ and the trombone at $20+\frac4n$.

| Minute | 1 | 2 | 5 | 10 | 40 |
|---|---|---|---|---|---|
| Geese | 14 | 17 | 18.8 | 19.4 | 19.85 |
| Mail boat | ? | ? | ? | ? | ? |
| Trombone | 24 | 22 | 20.8 | 20.4 | 20.1 |
| Space between them | 10 | 5 | 2 | 1 | 0.25 |

Both outer boats go to 20. Down the river there is an old bridge with only one gap for boats, 20 metres from the bank, and everybody has to go through it.

The row of the mail boat is empty. She may do what she likes, as long as she stays between. And yet the space for what she likes gets smaller and smaller. It is $\frac{10}n$ metres at minute $n$.

## Who is on the left stays on the left

First take one neighbour only. The geese are always to the left of the mail boat. Suppose that the mail boat goes to some place at last. Can the place of the geese be further to the right than hers?

Let us try it with numbers. Say the geese go to 21 and the mail boat to 20. The point in the middle is 20.5. From some minute on, the geese are nearer to 21 than half a metre, so they are above 20.5. From some minute on, the mail boat is nearer to 20 than half a metre, so she is below 20.5. From the later of the two minutes on, the geese are on her right. But they were on her left the whole night. So the geese cannot go to 21 if the mail boat goes to 20.

![Figure 2. If the geese went to 21 and the mail boat to 20, the geese would be on the wrong side from some minute on.](figs/02-en.svg)

The same works for any two places in the wrong order, with the point in the middle. So **limits keep the order**: if $a_n\le b_n$ for all $n$, and both sequences have a limit, then $\lim a_n\le\lim b_n$.

## The little line under the sign

Why does the rule say $\le$, "at most", and not $<$? The geese show it. They are to the left of the bridge gap each minute: 14, 17, 18, 18.5, .... Each of these numbers is less than 20, and none is equal to 20. But their limit is 20. A distance that is never zero can go to zero.

![Figure 3. All places of the geese are below 20. The limit is on the line itself.](figs/03-en.svg)

So in the limit the sign $<$ becomes $\le$. Who writes "each term is less than 20, so the limit is less than 20" has promised too much. "At most 20" is true.

## Between geese and trombone

Now take both neighbours, and let the landlady play the bet. She names half a metre. From minute 13 on the geese are above 19.5, because $\frac6n$ is then less than $\frac12$. From minute 9 on the trombone is below 20.5. So from minute 13 on both are inside the band from 19.5 to 20.5. And the mail boat? She is right of something above 19.5 and left of something below 20.5. She has no choice. She is in the band as well.

![Figure 4. From minute 13 on both outer boats are inside the band of half a metre, and all that is between them is inside too. At the minutes 1 and 2 the geese are still below the picture.](figs/04-en.svg)

If the landlady names a centimetre, one waits longer, and then the same happens. For each $\varepsilon$ the two outer boats name a minute, and the mail boat keeps their promise without having heard of it. So she goes to 20.

This is the **squeeze theorem**. One part of it is easy to miss. In the tale of the washing line we needed to know beforehand that each part had a limit. Here nobody promised that the mail boat had one. The two neighbours prove both things at once: that she has a limit, and which number it is.

::: {.verse}
**Fog Song**

| The fog came down, the lamp went out,
| The geese began to scold and shout.
| The trombone on the other side
| Played half a march, and sometimes lied.
|
| The boat between them kept her way,
| Not left of goose, not right of bray,
| And where the goose and trombone met
| The mail came too, a little wet.
:::

When the fog lifted, Palsev showed her log. At minute $n$ the mail boat had been at

$$b_n=20+\frac{3\sin n}{n}.$$

The sine, $\sin n$, is the height of a point that has walked the way $n$ along a circle of radius 1. So it is always between $-1$ and 1. It goes up and down again and again and has no limit. (That is true, but it is not proved here.) So the rule for products cannot say what $\sin n\cdot\frac1n$ does. The neighbours can. The term $\frac{3\sin n}n$ is between $-\frac3n$ and $\frac3n$, and both of these go to 0.

![Figure 5. The log of the mail boat, with a point for each minute. The line only joins the points. It says nothing about the time between two minutes.](figs/05-en.svg)

## A free lane

Oliver liked the theorem so much that he wanted to use it at once. Next to the inn lay two boats at anchor, one at 14 metres and one at 26. "Between them all must be quiet," he said, "because both neighbours are."

Between them was a rowing boat with two cousins who could not agree. She was at 15, then at 25, then at 15 again. Both neighbours have a limit, but not the **same** one. There are 12 metres between them, and that is room enough to quarrel for ever.

![Figure 6. The outer boats rest at 14 and at 26. A boat between them may jump from 15 to 25 and back without end.](figs/06-en.svg)

It does not need 12 metres. If a hand's breadth stays free for ever, a boat can still jump inside this hand's breadth. Only when the space goes to 0 is nothing left to choose.

## How wrong tonight?

A limit speaks about the end, and the landlady wanted to put the soup on the stove now. It was minute 40. Where is the mail boat?

The neighbours answer this as well. She is between 19.85 and 20.1. Nobody knows where exactly, but whoever says "at 20" is wrong by at most 0.15 metres, and that is good enough for soup.

![Figure 7. Minute 40. The mail boat is somewhere on the piece between her neighbours, which is 25 centimetres long.](figs/07-en.svg)

So two neighbours give more than a limit. They give an **error bound** for each single minute, a number that the error cannot exceed. Who knows the limit 20 takes the distance from 20 to the farther neighbour, here $20-19.85=0.15$. Who does not know it names any place between the two neighbours. Then the error is at most the whole space between them, here 0.25. In this way one can calculate even an unknown number, and one knows at each step how good the calculation is.

## Neighbours for a formula

In a calculation one has to find the neighbours oneself. Take

$$b_n=\frac{n}{n^2+1}.$$

It is above 0. For the other side we make the denominator smaller, which makes the fraction larger: $\frac n{n^2+1}<\frac n{n^2}=\frac1n$. So $b_n$ is between 0 and $\frac1n$. The left neighbour stays at 0 and the right one goes to 0. So $b_n$ goes to 0.

| $n$ | 1 | 2 | 3 | 10 |
|---|---|---|---|---|
| left neighbour | 0 | 0 | 0 | 0 |
| $\frac n{n^2+1}$ | 0.5 | 0.4 | 0.3 | about 0.099 |
| right neighbour $\frac1n$ | 1 | 0.5 | about 0.333 | 0.1 |

The trick is to throw away what disturbs, here the $+1$. The neighbour may be a rough estimate. But it must be on the correct side, and we must know where it goes.

## The road so far

![Figure 8. From two noisy neighbours to a limit that nobody has seen.](figs/08-en.svg)

Order survives in the limit, but $<$ becomes $\le$. If both neighbours go to the same place, all that is between them goes there too, even if nobody knew that it would go anywhere. And at each moment the space between them says how wrong we can be at most.

Palsev came into the kitchen with a goose under her arm that belonged to nobody. The theorem was good, she said, but one had to know the neighbours. She did not trust a stranger in the fog. She only steered by boats whose goal she knew, and she kept a list of them. Then she took a very small, very wet book out of her oilskin. Who is in it?

## The mathematical secret

> **Order.** If $a_n\to a$, $b_n\to b$ and $a_n\le b_n$ for all $n$ from some index on, then $a\le b$. From $a_n<b_n$ one also gets only $a\le b$.
>
> **Squeeze theorem.** If
>
> $$a_n\le b_n\le c_n\quad\text{for all }n\text{ from some index on},$$
>
> and $a_n\to L$ and $c_n\to L$, then $b_n\to L$.
>
> **With an error bound.** If $|b_n-L|\le d_n$ from some index on and $d_n\to0$, then $b_n\to L$.

How to read the signs: $a_n\le b_n\le c_n$ is two statements in one, $a_n\le b_n$ and $b_n\le c_n$. The letters are the geese, the mail boat and the trombone. "From some index on" is allowed, because a limit depends only on the tail. The number $d_n$ is a bound for the error of term $n$.

**Proof for the order.** Suppose $a>b$, and let $\varepsilon=\frac{a-b}2$. Then $a-\varepsilon$ and $b+\varepsilon$ are the same number, the point in the middle. For all large $n$ we have $a_n>a-\varepsilon=b+\varepsilon>b_n$. This is against $a_n\le b_n$.

**Proof of the squeeze theorem.** Let $\varepsilon>0$. From some index on $L-\varepsilon<a_n$, from some index on $c_n<L+\varepsilon$, and from some index on the order holds. From the largest of the three on,

$$L-\varepsilon<a_n\le b_n\le c_n<L+\varepsilon,$$

so $|b_n-L|<\varepsilon$. The last statement is the squeeze theorem with the neighbours $L-d_n$ and $L+d_n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limits keep the order | The geese stay on the left | Compare limits that one cannot calculate |
| $<$ becomes $\le$ | The geese below 20 and their limit 20 | Not to promise too much |
| Squeeze theorem | Geese, mail boat, trombone | Get a limit, and also that there is one |
| The same limit on both sides | A free lane of 12 metres | Know when the theorem says nothing |
| Error bound | 15 centimetres at minute 40 | Say how wrong one can be today |
| Rough neighbours | $\frac n{n^2+1}<\frac1n$ | Throw away what disturbs |

## Think about it

1. The cosine, like the sine, is always between $-1$ and 1. Where does $\frac{\cos(n^2)}n$ go? From which $n$ on is it certainly nearer to its limit than 0.01?
2. All terms of a sequence are less than 5, and it has a limit. Can the limit be 5? Can it be 5.001?
3. The left neighbour is $3-\frac1n$, the right one is $3.1+\frac1n$. What is certain about a sequence between them?

::: {.answers}
**Answers.** 1. The term is between $-\frac1n$ and $\frac1n$, and it goes to 0. For $n\ge101$ the bound $\frac1n$ is less than 0.01. 2. It can be 5, as for $5-\frac1n$. It cannot be 5.001, because the limit is at most 5. 3. It need not have a limit, since 0.1 stays free. But if it has one, the limit is at least 3 and at most 3.1. This is the order rule, used twice.
:::

## History notes

**A circle between two fences.** Archimedes wanted to know how many times the diameter fits into the circumference of a circle. He drew a polygon inside the circle and one outside, first with 6 sides, then with 12, 24, 48 and at last 96. The circle is longer than the inner fence and shorter than the outer one. So he found that the number is less than $3\frac17$ and greater than $3\frac{10}{71}$. The space between these two numbers is about 0.002. Today this number is called $\pi$, and one still gives it in this way, by two neighbours, because nobody can write down all its digits.

*Source: Archimedes, "Measurement of a Circle", Proposition 3, as told by T. L. Heath, "Archimedes", 1920, Project Gutenberg.*

**A theorem with police.** In French schools the squeeze theorem is called "théorème des gendarmes", the theorem of the policemen. Two policemen walk with a prisoner between them. If both policemen go to the station, the prisoner arrives there as well, whatever he had planned for the day. An Italian encyclopedia has it under "teorema del confronto", the theorem of comparison. The policemen also show the condition of the theorem. If they go to two different stations, one learns very little about the prisoner, as Oliver did with the two boats at anchor.

*Source: "Théorème des gendarmes", dictionary of Bibm@th.net; "Confronto, teorema del", Enciclopedia della Matematica, Treccani, 2013.*
