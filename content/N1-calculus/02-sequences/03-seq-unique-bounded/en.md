---
title: You Cannot Land in Two Harbours
form: 2
quote: "We have not spoken to the other harbour for sixty years. We only play louder."
by: "The trombone player of the west harbour"
---

There were two harbours at the inn, six metres apart, and each had a red carpet, a flag and a brass band. The west harbour was at 12 metres along the quay, measured from the door of the inn. The east harbour was at 18 metres. A goat lived in a shed between them and had an opinion on trombones.

Both harbours were waiting for the mail boat. She hung on a long rope in the current and swung along the quay, and each evening one could write down the place of her mast. The harbour master in the west had already painted a sign: *She comes to us.* The harbour master in the east had painted the same sign, larger.

Oliver had washed forty plates because of the bet on the wall, so he knew what such a sign means. Somebody names a distance, however small. Then there is an evening from which the boat is always nearer to the harbour than that. The harbour in the west says this about 12, and the harbour in the east says it about 18. Can both be right?

![Figure 1. Two harbours, 12 and 18 metres along the quay. The mast of the boat is what we measure.](figs/01-en.svg)

He thought it could, if the boat was long enough, with the bow in one harbour and the stern in the other. But the bet speaks of the mast, and she had only one.

## What each of them had seen

Each of the harbour masters kept a list, and both lists were correct.

| Evening | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Place of the mast | 2 | 20 | 10 | 17 | 11.6 | 16 | 12.3 | 15.5 |

The man in the west came to the quay on odd evenings only, because on even evenings he played cards. He had seen 2, 10, 11.6, 12.3. The last number was a little past his flagpole, and he put it down to the current. The woman in the east came on even evenings. She had seen 20, 17, 16, 15.5, and she was not worried yet.

![Figure 2. The place of the mast on the first evenings. The two harbour masters each saw half of the points.](figs/02-en.svg)

We could now wait and see. But the evenings have no end, and Alice did not want to wait. She wanted to know whether two such promises can live together at all, for any boat and any quay.

## The later day

She took the two promises seriously and named the same distance to both of them: 3 metres. That is half of the way from one harbour to the other.

The west harbour had to name a day. "From day 100," said the harbour master. The east harbour had to name one too. "From day 130," said his neighbour. They were very proud of these numbers. (The mast is looked at once a day, in the evening, so each day has one place of the mast.)

What must be true on day 130? The promise of the west holds from day 100 on, so it holds on day 130 as well. The mast is less than 3 metres from 12, so it is **below 15**. The promise of the east begins on day 130. The mast is less than 3 metres from 18, so it is **above 15**. A mast that is below 15 and above 15 on the same evening does not exist. At least one of the signs is wrong.

![Figure 3. Each promise has its own first day. From the later one on, both have to hold.](figs/03-en.svg)

The argument does not need the numbers 100 and 130. If the harbour masters had said 7 and 9 million, we would look at day 9 million. On the **later** of the two days both promises have begun. But it does need the 3 metres. With 5 metres nothing would follow, because a mast at 15 is less than 5 metres from both harbours. The bands have to be so narrow that no point is in both.

![Figure 4. The two bands, 3 metres to each side. The edges do not belong to them, so they share no point, not even 15. From the later day on, the mast would have to be in both.](figs/04-en.svg)

So take any two different places $L$ and $M$. The distance between them is $|L-M|$, and half of it is our $\varepsilon$. The bands round $L$ and round $M$ then have no point in common. If a sequence went to both, there would be a day from which it is in the first band and a day from which it is in the second, and on the later one it would have to be in both. That cannot be. This proves:

**A sequence has at most one limit.**

Because of this we may say **the** limit, as one says "the" harbour, and give it a name of its own:

$$\lim_{n\to\infty}a_n=L.$$

It is read "the limit of $a_n$, as $n$ goes to infinity, is $L$". Without the theorem this name would be a risk, because one could not calculate with a name that may belong to two numbers.

## The goat wins

At most one of the two harbours can be right, and perhaps none is. Alice wrote the list as a formula. On evening $n$ the mast is at

$$a_n=14+\frac{12\cdot(-1)^n}{n}.$$

On odd evenings something is taken away from 14, and on even evenings something is added. The distance to 14 is $\frac{12}{n}$ each time, and we know from the lamps that such a fraction gets below each $\varepsilon$: take $n$ above $\frac{12}{\varepsilon}$. So the boat goes to 14, and 14 metres along the quay is the shed of the goat.

Both harbour masters had written a speech of welcome and had laid it ready on a barrel. The goat looked at the mail boat for a while. Then it ate the nearer speech, and after that the other one.

::: {.verse}
**Two Harbours**

| Two harbours had a carpet each,
| A band, a flag, a printed speech.
| "She comes to twelve!" "She comes to me!"
| It stood on signs for all to see.
|
| But when the later day was due,
| She could not keep so near the two.
| She lay between them, by the goat,
| Who ate the speeches, not the boat.
:::

## One carpet for all evenings

It is hard to be angry with a goat, so the harbour masters became angry with the costs. If the boat was going to swing in front of the quay for ever, they could at least share a carpet. It should be so long that the mast is in front of it on each evening, the first, the hundredth, and all others. How long is that?

Oliver was afraid of an endless carpet. There are endlessly many evenings, and who knows what the boat will do on evening 5,000? The limit tells us something about it. Name a distance of 1 metre. Since $\frac{12}{n}$ is less than 1 for $n$ above 12, the mast is between 13 and 15 from evening 13 on. That is 2 metres of carpet for endlessly many evenings.

What is left? The evenings 1 to 12. The boat went far on them, but there are only twelve. Among twelve numbers there is a smallest and a largest, and one finds them by looking: 2 on evening 1, and 20 on evening 2. So a carpet from 2 to 20 is enough for all evenings together.

![Figure 5. Twelve evenings, one by one, and then the band for all the rest. A carpet from 2 to 20 is long enough for ever.](figs/05-en.svg)

A sequence that has such a carpet is called **bounded**. This means that there are two numbers with all terms between them. The argument did not need the number 12, or the boat. Each sequence with a limit stays within 1 of the limit from some day $N$ on, and before $N$ there are only finitely many terms. Therefore:

**A sequence that converges is bounded.**

The important word is "finitely". A finite list has a largest number, but an endless list need not have one. The list 1, 2, 3, ... has none. Even the list $\frac12,\frac23,\frac34,\ldots$ has none, although all its numbers are less than 1: after each of them comes a larger one. That is why we could not say at once "take the largest of all places".

## The carpet does not make a harbour

Oliver asked whether it works the other way round. If the carpet is long enough for ever, does the boat come to rest somewhere? He could answer this himself. The jumping lamps 12, 28, 12, 28, ... have a carpet from 12 to 28, and they have no limit. A fence keeps a goat in, but it does not make the goat lie down.

But the sentence has another use: without a carpet there is no limit. One morning a raft came down the river without a rope. It drifted 2 metres along the quay each day: 2, 4, 6, 8, .... If somebody lays out 1,000 metres of carpet, the raft is beyond the end on day 501. If somebody lays out $B$ metres, it is beyond the end as soon as $n$ is more than half of $B$. So no carpet is long enough. If the raft had a limit, it would have a carpet. Therefore it has no limit, and we do not have to try one place after the other.

| Sequence | Is there a carpet? | Is there a limit? |
|---|---|---|
| the mail boat, $14+\frac{12\cdot(-1)^n}{n}$ | yes, from 2 to 20 | yes, 14 |
| the jumping lamps, 12, 28, 12, 28, ... | yes, from 12 to 28 | no |
| the raft, 2, 4, 6, 8, ... | no | no, and this follows at once |

The fourth case is missing in the table, and it always will be: a limit without a carpet.

![Figure 6. Three sequences and their carpets. Only the first one has a limit. The raft leaves every carpet, so it cannot have one.](figs/06-en.svg)

## The road so far

![Figure 7. From two promises to one limit, and from the limit to the carpet.](figs/07-en.svg)

From the later of two days both promises must hold, so no sequence goes to two places. From some day on all terms are nearer than 1 to the limit, and only finitely many come before that day, so a sequence with a limit is bounded.

The bands were paid and went home, in opposite directions. The harbour masters rolled up one carpet each. But the mail in the boat was too heavy for the shallow water by the goat's shed, and half of it had to go into a second boat. A rope was tied between the two, and the landlady looked at the rope and thought of her washing. If each of two boats comes to rest, what does the rope between them do?

## The mathematical secret

> **The limit is unique.** If $a_n\to L$ and $a_n\to M$, then $L=M$. The limit is written $\displaystyle\lim_{n\to\infty}a_n$.
>
> A sequence is **bounded** when there is a number $B$ with $|a_n|\le B$ for all $n$.
>
> **Each convergent sequence is bounded.** So a sequence that is not bounded diverges. A bounded sequence can diverge too.

How to read the signs: $\lim$ is short for "limit". The words $n\to\infty$ below it say that $n$ runs through 1, 2, 3, ... without end. The sign $\infty$ is no number here, and lamp $\infty$ does not exist. The number $B$ is a carpet from $-B$ to $B$. If all terms are between two numbers, such a $B$ exists: for the boat, $B=20$.

**Proof that the limit is unique.** Suppose $L\ne M$, and let $\varepsilon=\frac12|L-M|$. From some $N_1$ on we have $|a_n-L|<\varepsilon$, and from some $N_2$ on we have $|a_n-M|<\varepsilon$. Let $n$ be the larger of $N_1$ and $N_2$. The way from $L$ to $M$ is not longer than the way from $L$ over $a_n$ to $M$, so

$$|L-M|\le|L-a_n|+|a_n-M|<\varepsilon+\varepsilon=|L-M|.$$

A number is not less than itself. So $L\ne M$ was wrong.

**Proof that $(a_n)$ is bounded when $a_n\to L$.** Take $\varepsilon=1$ and its index $N$. For $n\ge N$ the term $a_n$ is less than 1 away from $L$, so it is less than 1 farther from 0 than $L$ is. This says $|a_n|<|L|+1$. So the largest of the numbers $|a_1|,\ |a_2|,\ \ldots,\ |a_{N-1}|$ and $|L|+1$ is a $B$ that works. There is a largest one, because the list is finite.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| At most one limit | Two harbours and one mast | Say "the limit" and calculate with it |
| The later of two days | Day 130, when both signs must be true | Use two promises at the same time |
| Half of the distance | Two bands that do not meet | Keep two places apart |
| Bounded | A carpet that is long enough for ever | Know that no term runs away |
| Finite and endless lists | Twelve evenings, and then the band | Know when there is a largest number |
| Unbounded | The raft without a rope | See at once that there is no limit |

## Think about it

1. A third harbour opens at 14.1 metres. Which distance shows that the boat does not go there, and from which evening on?
2. The first twelve evenings of the boat are changed: on evening 7 she is suddenly 3,000 metres away. Is the sequence still bounded? Does it still go to 14?
3. A sequence is not bounded, but every second term is 5. Can it have a limit?

::: {.answers}
**Answers.** 1. The two places are 0.1 metres apart, so take half of this, 0.05. The boat is within 0.05 of 14 when $\frac{12}{n}<0.05$, which is from evening 241 on. From then on she is never within 0.05 of 14.1. 2. Yes, and yes. The carpet must now reach to 3,000, but it still has an end. The limit does not care about finitely many terms. 3. No. A sequence with a limit is bounded, so this one has none. The fives do not help: they are only visits.
:::

## History notes

**A buoy has a carpet and no fixed place.** On a sea chart a buoy is printed as one point. The rules of the United States say that this point is only approximate. A buoy hangs on a mooring line, and it moves with the wind and the current. The length of the line gives a "watch circle", and the buoy can be expected to move within this circle. So its place is bounded, and nobody promises a limit. A careful sailor does not rely on the buoy alone and also takes bearings from beacons or landmarks on shore.

*Source: Code of Federal Regulations, Title 33, § 62.23, "Beacons and buoys", Legal Information Institute, Cornell Law School.*

**Who drew the arrow?** Karl Weierstrass wrote $\lim$ in the 1850s, but with $x=c$ below it, and not with an arrow. The arrow came with John Gaston Leathem, in a small book on integrals in physics from 1905. Three years later two well-known textbooks, by Bromwich and by Hardy, used it, and it spread. In 1925 Leathem complained in a preface that the arrow had been credited to another writer, who had used it without saying where it came from.

*Source: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics Archive, University of St Andrews.*
