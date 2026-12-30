---
title: The Lamp That Goes Away
form: 2
quote: "I sold them four metres of string. They come back every week for more."
by: "The string merchant of the river"
---

The kite was made of the landlady's second-best tablecloth, and there was still a gravy stain on it, by which one could recognize it from far away.

Palsev had hung a lamp on it. She had her reasons. All lamps on the channel go to some place, she said, and that is what lamps are for. But a pilot wants to have one friend who is going nowhere. Every evening she let out some string. On evening $n$ the lamp was $\sqrt n$ metres above the bank: one metre on the first evening, two on the fourth, three on the ninth.

![Figure 1. The lamp on the kite. On evening n it is as many metres high as the square root of n.](figs/01-en.svg)

The landlady looked up with a cold eye. She had sent the bill for the tablecloth to the kite. "Such small steps," she said. "It will come to a stop soon, and then I shall have it back."

Was she right? Between evening 100 and evening 101 the lamp rises by 5 centimetres. Between evening 10,000 and evening 10,001 it rises by half a centimetre. The steps get smaller than anything. The geese in the fog had taken smaller and smaller steps too, and they had never passed 20 metres.

## Name how high

The card with the bet still hung on the wall, but with this lamp it was of no use. Nobody could name a place, so nobody could ask how near. Alice crossed out one word and wrote another above it: *Name how **high**, and I name the day from which I am always higher.*

The landlady said 3 metres. The lamp is above 3 when $\sqrt n$ is more than 3, so when $n$ is more than 9. From evening 10 on it is higher, and always, because it never comes down again.

![Figure 2. The height 3 is passed on evening 10, and all later points stay above it.](figs/02-en.svg)

She said 100 metres. Then $n$ must be more than 10,000, so it is evening 10,001. This is a bit more than 27 years from now. The landlady said that she would write it in her diary.

| Named height $M$ | 3 | 10 | 100 | 1,000 |
|---|---|---|---|---|
| Higher from evening | 10 | 101 | 10,001 | 1,000,001 |

For each height $M$ there is an answer: any evening after $M^2$. So there is no ceiling, not even a very high one. We say that the sequence **tends to infinity**, and we write

$$a_n\to\infty.$$

The small steps do slow the lamp down. The first metre took one evening, the second took 3 more, the third 5 more, then 7, then 9. But each metre is paid for with a finite number of evenings, and there is no lack of evenings. The geese were different. For them there was one height, 20, for which no day could be named.

![Figure 3. How many evenings each new metre takes. Each one is more expensive than the last, but each one has a price.](figs/03-en.svg)

::: {.verse}
**The Kite**

| "Just name a height," the pilot said,
| "And I will name a day instead."
| I named a hundred. "Very well:
| In twenty-seven years. I'll yell."
|
| I grew a beard, I lost a hat.
| The lamp went past, and that was that.
| I named a thousand. She said: "Dear,
| Bring sandwiches and stay right here."
:::

## The kite that came down for tea

Oliver built a kite of his own from a pillowcase. It was much faster. On evening 2 it was 2 metres high, on evening 4 it was 4 metres high, on evening 100 it was 100 metres high. But on odd evenings there was tea with plum cake, and then the kite lay on the grass beside him:

$$0,\ 2,\ 0,\ 4,\ 0,\ 6,\ 0,\ 8,\ \ldots$$

Does it tend to infinity? It passes each height. If somebody says 10 metres, it is higher on evening 12. No carpet is long enough for this sequence, so it is unbounded. But the bet does not say "higher at some time". It says "from that day on always". On evening 13 there is tea.

![Figure 4. The kite of Oliver. It gets above every height again and again, and comes back to the grass each time.](figs/04-en.svg)

So **unbounded** and **tends to infinity** are not the same. A sequence that tends to infinity is unbounded, but the other direction is false. We know this difference already from the lamps that jump. To visit is not to stay, and that holds for heights as well.

## A harbour without a quay

Oliver then asked how far it is to infinity. One cannot say. If it were a place at some distance, the lamp could get near to it, and we could play the old bet: "nearer than 1 metre". But the lamp is no nearer to infinity on evening 10,000 than on evening 1. There is always the same amount of sky above it, namely all of it.

So $\infty$ is not a number. It is a harbour without a quay, and nobody can land there. When one writes $\lim a_n=\infty$, this is a short way to say: *for each height there is a day from which the sequence is above it, always.* The sequence still has no limit in the sense of the first bet. It diverges. But it diverges in an orderly way, and one can work with that.

## How big the lamp looks

From below the lamp looks smaller and smaller. At double the distance it looks half as big. So at the height $a_n$ it looks like $\frac1{a_n}$ of what it was at one metre. (Oliver lies in the grass exactly below it.)

| Evening | 1 | 4 | 100 | 10,000 |
|---|---|---|---|---|
| Height $\sqrt n$ | 1 | 2 | 10 | 100 |
| Seen size $\frac1{\sqrt n}$ | 1 | 0.5 | 0.1 | 0.01 |

If the height tends to infinity, the seen size goes to 0. The two bets are one bet: to have $\frac1{a_n}$ less than $\varepsilon$, name the height $\frac1\varepsilon$.

And back? If something looks smaller and smaller and goes to 0, is it going away upwards? Take $b_n=\frac{(-1)^n}n$, which goes to 0. One divided by it is

$$-1,\ 2,\ -3,\ 4,\ -5,\ \ldots$$

![Figure 5. One divided by a sequence that goes to 0 but changes its sign. It goes away in two directions by turns.](figs/05-en.svg)

That is something that hangs on a kite on even evenings and on an anchor on odd ones. It tends neither to $\infty$ nor to $-\infty$. The way back is open only if all $b_n$ are **positive**. Then small $b_n$ do mean large $\frac1{b_n}$.

## What a lamp like this survives

It is not easy to stop a sequence that tends to infinity. If the wind pushes the lamp down each evening, but never by more than 5 metres, it tends to infinity all the same: for the height $M$ take the day for $M+5$. If one measures in other units and multiplies all by $\frac1{10}$, it helps nothing: take the day for $10M$. Any factor will do that stays above some fixed positive number.

And for the squeeze one neighbour is enough, from **below**. What is above a lamp that goes away must go away too. Take

$$\frac{n^2+1}{n+5}.$$

For $n\ge5$ the denominator is at most $2n$. So the fraction is more than $\frac{n^2}{2n}=\frac n2$, and $\frac n2$ passes each height. That is all.

![Figure 6. The fraction stays above n/2 from n = 5 on, and n/2 tends to infinity.](figs/06-en.svg)

## Two kites

Now both kites went up on the same evening, the tablecloth and a new one without a taste for tea, and both tended to infinity. "Then the difference of the heights is infinity minus infinity," Oliver said, "and that is 0. It is the same thing twice."

Alice took three pairs of kites.

| First kite | Second kite | Difference |
|---|---|---|
| $n+3$ | $n$ | always 3 |
| $n^2$ | $n$ | $n^2-n\to\infty$ |
| $n$ | $n^2$ | $n-n^2\to-\infty$ |

![Figure 7. Three pairs of kites. In each pair both go up without end, and the gap between them does what it likes.](figs/07-en.svg)

Each kite goes to infinity, and the difference can be anything. In place of 3 one can put any number. So "infinity minus infinity" is not a sum with a result. It is a question, and one has to look at the kites. Here $-\infty$ means that for each depth there is a day from which the sequence is always below it.

The same is true for $0\cdot\infty$. We met the strip of width $\frac1n$ and length $n$, whose area is always 1. With the length $n^2$ its area is $\frac1n\cdot n^2=n$, which tends to infinity. With the width $\frac1{n^2}$ and the length $n$ it is $\frac1n$, which goes to 0. Such forms are called **indeterminate**: the limits of the parts do not decide the limit of the whole. One divides, or takes out a factor, and then the old friends help. For the second pair, $n^2-n=n(n-1)$, and nobody asks any more.

## The road so far

![Figure 8. From one crossed-out word to the two kites.](figs/08-en.svg)

To tend to infinity means to be above each named height from some day on, for ever. That is more than to be unbounded. It gives rules for sums, products and reciprocals, but none for $\infty-\infty$ and $0\cdot\infty$.

The next morning was a Monday. Palsev brought the postcard of the Walker, as on every Monday, and laid it on the table beside the bread. She did not take the pipe out of her mouth. The ink on the card was not dry yet. From how far away can a card come that is still wet?

## The mathematical secret

> A sequence $(a_n)$ **tends to infinity** when for each number $M$ there is an index $N$ with
>
> $$a_n>M\quad\text{for all }n\ge N.$$
>
> We write $a_n\to\infty$ or $\lim a_n=\infty$. The sequence tends to $-\infty$ when $-a_n\to\infty$.
>
> **Reciprocals.** If $a_n\to\infty$, then $\frac1{a_n}\to0$. If $b_n\to0$ and all $b_n>0$, then $\frac1{b_n}\to\infty$.
>
> **Rules.** Let $a_n\to\infty$. Then $a_n+b_n\to\infty$ if $(b_n)$ is bounded below. And $a_nb_n\to\infty$ if $b_n\ge c$ for a fixed $c>0$. And $b_n\to\infty$ if $b_n\ge a_n$ for all $n$.

How to read the signs: $M$ is the named height, and $N$ is the day. "Bounded below" means that there is a number $K$ with $b_n\ge K$ for all $n$. The sign $\infty$ stands for no number, and one may not calculate with it.

**Proofs.** For the first reciprocal, let $\varepsilon>0$ and take the day for the height $\frac1\varepsilon$. From then on $0<\frac1{a_n}<\varepsilon$. For the second one, let $M>0$. From some day on $0<b_n<\frac1M$, and so $\frac1{b_n}>M$. For the sum, take the day on which $a_n>M-K$ begins. For the product, let $M>0$ and take the day for $\frac Mc$: then $a_nb_n>\frac Mc\cdot c=M$. For the comparison, the day of $(a_n)$ is good for $(b_n)$ too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $a_n\to\infty$ | The lamp on the kite, and a named height | Say exactly what "without end" means |
| Unbounded is less | The kite that comes down for tea | Check "from that day on always" |
| $\infty$ is no number | A harbour without a quay | Not to calculate with it |
| Reciprocals | A lamp that looks smaller and smaller | Change between "very large" and "near 0" |
| One neighbour from below | The fraction above $\frac n2$ | Prove $a_n\to\infty$ in one line |
| $\infty-\infty$ and $0\cdot\infty$ | Two kites, a strip | Know when one has to look more closely |

## Think about it

1. Show that $n^2-10n$ tends to infinity, although it starts with $-9,-16,-21$.
2. Find two sequences that tend to infinity and whose difference has no limit, and does not tend to $\infty$ or $-\infty$ either.
3. Must a sequence that tends to infinity grow at each step?

::: {.answers}
**Answers.** 1. It is $n(n-10)$. For $n\ge11$ the second factor is at least 1, so the term is at least $n$, and $n$ passes each height. 2. For example $n+(-1)^n$ and $n$. The difference jumps between $-1$ and 1. 3. No. Take $n+2\cdot(-1)^n$, which is $-1,4,1,6,3,8,\ldots$. It goes down at every second step, but it is at least $n-2$, and so it tends to infinity.
:::

## History notes

**The lying eight.** The sign $\infty$ was brought into mathematics by John Wallis in 1655, in a book on conic sections. He cut a surface into infinitely many thin strips and gave each of them $\frac1\infty$ of the whole height. Today one would mark this in red, because it calculates with $\infty$. But with such strips he found true results, long before anybody had written the bet with $N$ and $\varepsilon$. He is said to have chosen the sign because one can run along its curve infinitely many times. A kite could do that too, if the string is long enough.

*Source: J. Miller, "Earliest Uses of Symbols of Calculus" and J. J. O'Connor and E. F. Robertson, "John Wallis", MacTutor History of Mathematics Archive, University of St Andrews.*

**A letter at supper.** Wallis was no mathematician at first, but a clergyman. One evening during the English Civil War, somebody showed him a letter in cipher at supper. It was about the capture of the town of Chichester, on 27 December 1642. He deciphered it in two hours, at a time when hardly anybody knew this art. From then on he read secret letters for the side of Parliament, and in 1649 he became professor of geometry in Oxford. He held this post for more than fifty years. A long sequence can hang on one evening.

*Source: J. J. O'Connor and E. F. Robertson, "John Wallis", MacTutor History of Mathematics Archive, University of St Andrews.*
