---
title: Small Steps, Wide River
form: 2
quote: "I am not slow. I am merely not finished."
by: "A snail on the ferry rope, third week"
---

Somebody had to carry the bell cord across the river, and Euclid the cat was the only one who did not ask what it was for. Fenoth, the ferrywoman, wanted a bell in the ferry house that people on the other side could ring. So a thin cord had to go along the ferry rope as far as the gate at the landing. She tied one end to the bell and the other end to the cat, and pointed. Euclid set out.

From the start to the gate it is $141$ metres and a bit. A cat who feels that he is being watched takes steps of $25$ centimetres, all exactly alike. After five of them he sat down and looked at the water. After the next three he sat down again. "He will never get there," said Oliver. "The river is far too wide for a step like that."

Is there such a thing as a step that is too short for a river?

## Two shorter steps

Alice did what one does with a cat that sits. She counted on without him.

| Length of one step | Steps until the gate is passed |
|---:|---:|
| 25 cm | 566 |
| 10 cm | 1,415 |
| 1 cm | 14,143 |
| 1 mm | 141,422 |

With $565$ steps of $25$ centimetres he is at $141.25$ metres, and with $566$ he is at $141.50$, and the gate lies between. If the steps are shorter, he needs more of them. But there is always a number that does it. The snail, who had been under way on the same rope for three weeks, could take heart.

![Figure 1. The cat on the rope. Between the 565th print and the 566th lies the gate.](figs/01-en.svg)

Oliver was not satisfied. Four rows prove nothing about a fifth. And how did Alice find her numbers? She divided the way by the step. For $25$ centimetres that gives about $565.7$, and then she took the next whole number. But this uses the very thing that is in doubt. The result of a division is some place on the number line. Who says that there is a whole number beyond it? Perhaps far out on the line there are places that none of the numbers $1,2,3$ and so on ever gets to.

So here is the claim, and it has a name. If $a$ is any length above $0$ and $b$ is any other, then for some whole number $n$ we have $na>b$. This is the **Archimedean property**. In the words of the ferry house: equal steps, however short, pass each place in the end.

## One step more

Suppose the claim is false. Then there is a place that the cat never passes, though he walks for ever with steps of $25$ centimetres. His footprints are at $0.25$, $0.5$, $0.75$ metres and so on, and none of them is beyond this place. So the set of the footprints is not empty, and it has an upper bound.

For exactly this case the ferry house has a rule. It is the twelfth and last one on the wall, the completeness axiom: each set that is not empty and has an upper bound has a least one. So there is a first place that no footprint passes. Oliver was asked to say where it is, and he said at $100$ metres, because it is a tidy number.

"Good," said Alice. "Then $99.75$ is not such a place." It lies before $100$, and $100$ was the first one. So some footprint is beyond $99.75$. And now the cat gets up and takes one more step. A step is $25$ centimetres. He was beyond $99.75$, and so he is now beyond $100$. But no footprint was ever to be beyond $100$.

![Figure 2. If s were the first place that no footprint passes, some print would lie beyond s − a. The next print lies beyond s.](figs/02-en.svg)

The number $100$ did nothing in this. Call the first place that nobody passes $s$, and call the step $a$. Then $s-a$ is before $s$, so it is passed by some footprint: $na>s-a$. The next one is at

$$(n+1)a=na+a>(s-a)+a=s.$$

So $s$ is passed. That cannot be, so the supposition was wrong, and the cat gets past each place.

Oliver looked out. Euclid had, in fact, got up.

## Equal steps

Did we use that the steps are equal? Oliver could answer this from experience. In the morning there had been a pancake, and he had promised to leave some. He ate half of it. Then he ate half of what was left, and then half of what was left of that. He could go on like this all day, he said, and never break his promise.

He was right. After the first helping he has eaten $1/2$ of the pancake, after the second $3/4$, after the third $7/8$. What is left over is halved each time, and so it is never $0$. The helpings have no end, and still they do not get past one pancake.

![Figure 3. Helpings that are halved never get past 1. Equal helpings do, even if each is only a tenth.](figs/03-en.svg)

In the proof, too, this is the weak spot. From $s-a$ the next step had to carry the cat beyond $s$, and for that it had to be a whole step $a$. If the next step may be shorter, it can fall short of $s$. The first step may be as short as you like, but the steps must not go on shrinking.

And was the twelfth rule necessary? One might think that something so plain must follow from the ordinary rules of adding, multiplying and comparing. Professor Abel knew a land where it does not. Its numbers are walkers, and some of them only stand. The number $3$ is a man who stands for ever at the mark $3$. The number $t$ is a woman who walks, and at the time $t$ she is at the mark $t$. Of two walkers, the larger one is the one who is ahead in the end, that is, from some moment on and for good.

![Figure 4. The land of the walkers. The one who walks gets ahead of 1, of 2 and of 3, and so of each one who stands still.](figs/04-en.svg)

Let $t$ race against the man at $1000$. For a long time he is ahead. But at each time after $1000$ she is ahead, and she never comes back. So $t>1000$, and with a later moment she beats the man at a million too. Now take the walker $\frac1t$. It starts far out and comes in. At the time $1000$ it is at the mark $\frac1{1000}$, and at each later time it is nearer to $0$ than that, but never at $0$. So $\frac1t$ is smaller than $\frac1{1000}$ and still larger than $0$. At the time $0$ it has no place at all, but this does no harm, because only the end of the race counts.

You can add walkers, subtract, multiply and divide them. Allow only those whose place can be worked out from $t$ with these operations, like $t^2+1$ or $\frac1t$. Must one of two such walkers be ahead for good? Yes. Their difference is one polynomial over another, and a polynomial has only so many zeros. After the last zero of the top and of the bottom the difference never changes its sign again. So this land has an order, and all the first eleven rules hold. But $t$ gets ahead of $1$, of $2$, of $3$ and of each other whole number. In this land the steps $1,2,3$ and so on never pass $t$.

## No number is too small

On our rope it is different, and a bet shows what that is good for. Oliver names a number above $0$, as small as he likes. Alice has to answer with a whole number $n$ for which $\frac1n$ is even smaller.

| Oliver says | Alice answers | Because |
|---:|---:|---|
| 0.3 | 4 | 1/4 = 0.25 |
| 0.01 | 101 | 1/101 is about 0.0099 |
| 0.003 | 334 | 1/334 is about 0.00299 |

She can always do it. Call Oliver's number $\varepsilon$. This is a Greek e, read "epsilon", and it is the usual name for a number above $0$ that somebody else may choose as small as he likes. Now $n$ steps of length $\varepsilon$ pass $1$ if $n$ is large enough. Divide $n\varepsilon>1$ by $n$, and it says $\frac1n<\varepsilon$. So on the rope there is no number above $0$ that is smaller than all the fractions $1,\frac12,\frac13$ and so on. Among the walkers there is one, namely $\frac1t$. Our rope has no infinitely small numbers.

![Figure 5. The points 1/n for n from 1 to 20. Oliver's line is at 0.3, and from n = 4 on all points are below it.](figs/05-en.svg)

There is a second thing in it. The whole numbers $1,2,3$ and so on pass each place ahead, and $-1,-2,-3$ and so on, walking the other way, pass each place behind. So each $x$ on the line lies between two neighbours among them. The one on the left, or $x$ itself if it is a whole number, is the **whole part** of $x$, written $\lfloor x\rfloor$. So $\lfloor2.7\rfloor=2$. Behind the start one has to take care: $\lfloor-2.7\rfloor=-3$, because $-2$ is already to the right of $-2.7$.

![Figure 6. The whole part is the neighbour on the left, on both sides of 0.](figs/06-en.svg)

## A patch of tar

About half way across there was a patch of fresh tar on the rope. It went from $71.10$ to $71.40$ metres, which makes it $30$ centimetres long, about the length of a shoe. Alice called out, but it is not easy to call a cat. And there was nothing that Euclid could have done. His prints are $25$ centimetres apart. If one is before the tar, then the next one cannot be behind it. **Whoever takes steps shorter than the puddle has to step into it.**

| | Last print before the tar | Print in the tar | Next print |
|---|---:|---:|---:|
| Going, from the start | 71.00 | 71.25 | 71.50 |
| Coming back, from the gate | about 71.42 | about 71.17 | about 70.92 |

On the way home he set out from the gate, which gave him other places for his paws, and he had some hopes of it.

::: {.verse}
**A Patch of Tar**

| A patch of black tar and a cat on a line:
| The weather was fair and his footing was fine.
| The tar was as long as the sole of a shoe,
| His step, sad to say, was the shorter of two.
|
| He could not step over, he could not go round,
| For under the rope there was nothing like ground.
| He put down a paw, and it stuck, and came free,
| And did it again on the way home for tea.
|
| You cannot see tar on a cat who is black.
| You see it on tables. We followed the track.
| It went by the butter, it went by the bread,
| And ended, still sticky, on somebody's bed.
:::

![Figure 7. The tar from 71.10 to 71.40 metres, the prints on the way there and the prints on the way back.](figs/07-en.svg)

Now forget the cat for a moment and look at his prints. In lengths of the river, one step is $\frac1{400}$, and so on the way there each print is at a fraction. The print in the tar is at $\frac{285}{400}$. The same works for any patch from $x$ to $y$, however short. By the bet there is an $n$ with $\frac1n$ smaller than the length $y-x$. Walk from $0$ with steps of $\frac1n$, and you will step into the patch. So **between any two places on the rope there is a fraction**. One says that the fractions are **dense**. Cut the patch in two, or in a hundred, and you find one in each piece, so there is no end to them.

On the way back he started from the gate, and the gate is not a fraction. Let $g$ be its place. The print in the tar is at $g-\frac{281}{400}$, and this cannot be a fraction, for then you could add $\frac{281}{400}$ and $g$ would be one. For a shorter patch, take shorter steps. Choose $n$ so that $\frac1n$ is shorter than the patch, and walk with steps of $\frac1n$ again, but now from the gate, back or forward as the patch lies. One print must fall into the patch. It is at $g-\frac mn$ or at $g+\frac mn$, and it is no fraction, for the same reason as before. So in each patch there is also a place that is not a fraction. On this rope the two kinds are never apart.

A ruler makes use of the first half of this. It has marks at each tenth of a millimetre, and so it has no mark for most lengths, and still it is never wrong by more than a tenth. Whoever wants a smaller error takes finer marks, and there are fractions as fine as he likes.

## The road so far

![Figure 8. From one step to two kinds of numbers in each patch.](figs/08-en.svg)

In the evening the cord hung where it should, and nobody needed to ask who had walked across the table. Alice thought that a cat who has been right about a theorem should have a second poem, without tar:

::: {.verse}
**One More**

| There was a wall, so people said,
| That lay for ever just ahead.
| Nobody knew just where it stood,
| But no one passed it. No one could.
|
| But one came near it, very near,
| Less than a step. And now, look here:
| He raised a foot and set it down,
| And left the wall, and went to town.
|
| So let the step be short and small,
| No wall is there to stop them all.
| One thing alone you have to do:
| Make number ten like number two.
:::

Oliver had been watching the gate. On the old rope it still has no mark. On the new rope in the crate, which was made after the twelfth rule, there is a mark at the first place that no fraction with a square below $2$ has passed. But what is the square of that place itself? Fenoth said that she did not know, but that there was somebody behind the ferry house who had taken an interest in square things, and that he had horns.

## The mathematical secret

> **Archimedean property.** Let $a>0$ and $b$ be real numbers. Then there is a whole number $n$ with $na>b$. In particular, for each real $x$ there is a whole number $n>x$.
>
> **Small fractions.** For each $\varepsilon>0$ there is a whole number $n\ge1$ with $\frac1n<\varepsilon$. Then $\frac1m<\varepsilon$ for all $m\ge n$ too.
>
> **Whole part.** For each real $x$ there is exactly one whole number $\lfloor x\rfloor$ with $\lfloor x\rfloor\le x<\lfloor x\rfloor+1$.
>
> **Density.** Between any two real numbers $x<y$ there is a rational number and an irrational number, and so there are infinitely many of each.
>
> The Archimedean property does not follow from the rules of an ordered field alone. The proof uses the completeness axiom.

How to read the signs: $na$ means $n$ steps of length $a$. The brackets $\lfloor\ \rfloor$ have their hooks at the bottom, because they round downwards. A **rational** number is a fraction, and an **irrational** number is a real number that is not one.

The recipe for a fraction between $x$ and $y$ is the walk of the cat: choose $n$ with $\frac1n<y-x$, and let $m=\lfloor nx\rfloor+1$, the number of the first print beyond $x$. Then the print before it is not beyond $x$, and so

$$x<\frac mn\le x+\frac1n<y.$$

In the fractions alone the Archimedean property holds too, and there one needs no twelfth rule: a fraction $\frac pq$ with $p,q>0$ is at most $p$, and so $p+1$ is beyond it. The land of the walkers obeys the eleven rules, but not the twelfth. There the set $1,2,3$ and so on has the upper bound $t$, but also $t-1$ and $t-2$, and no least one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Archimedean property | The cat gets up once more | Know that equal steps arrive |
| Shrinking steps | Half of what is left of the pancake | See why "equal" is in the rule |
| $\frac1n<\varepsilon$ | Dots that sink below each line | Win bets about small numbers |
| $\lfloor x\rfloor$ | The neighbour on the left | Count full steps |
| Dense | A step shorter than the puddle | Find a fraction in each gap |

## Think about it

1. Oliver names $0.0007$. What is the smallest $n$ with which Alice can answer?
2. A patch goes from $0.20$ to $0.25$ lengths. Which fraction does the cat's recipe give, if you take the smallest $n$ that works? Is there a simpler fraction in the patch?
3. A snail creeps $1$ metre on the first day, half a metre on the second, a quarter on the third, and so on. A second snail creeps $1$ centimetre each day. Which of them gets past the mark at $3$ metres, and on which day?

::: {.answers}
**Answers.** 1. $1/0.0007$ is about $1428.6$, so $n=1429$. 2. The patch is $0.05=\frac1{20}$ long, and the step must be shorter, so $n=21$. Then $21\cdot0.20=4.2$, the next whole number is $5$, and the print is at $\frac5{21}$, about $0.238$. A simpler one is $\frac29$, about $0.222$. The recipe gives a fraction, not the simplest one. 3. The first snail never gets there. She stays below $2$ metres, because each day halves what is missing to $2$. The second one is at $3$ metres after $300$ days and past it on day $301$.
:::

## History notes

**More than all the sand.** Archimedes, who lived in Syracuse, wrote a small work called The Sandreckoner and dedicated it to Gelon, the son of King Hieron. He made up a way to name numbers as large as $8\times10^{63}$, and argued that this is more than the grains of sand that would fill the whole universe. The property in this tale has his name, but he gave the credit to an older man, Eudoxus. In Euclid's Elements it is found in Book V: two magnitudes "are said to have a ratio to one another which is capable, when a multiple of either may exceed the other". A grain of sand and a universe have such a ratio. One only has to go on putting down grains, all of the same size.

*Source: J. J. O'Connor and E. F. Robertson, "Archimedes of Syracuse" and "Eudoxus of Cnidus", MacTutor History of Mathematics Archive.*
