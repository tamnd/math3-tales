---
title: The Largest Piece First
form: 2
quote: "I still owe you one hundred-and-twentieth of a loaf. Here it is. Please do not sneeze."
by: "The baker of the arcade, on payday"
---

On Saturdays the Contest Arcade pays its people in bread. The baker comes with a loaf, a long knife and a box of flags, and he is the most exact man on the pier.

This week Nolbren had to get $\frac{7}{15}$ of a loaf. "Then make fifteen slices and give him seven," said Oliver. But that is not how the baker cuts. Each piece that leaves his table must carry a flag, and a flag says what part of the whole loaf the piece is. There are only flags with a $1$ on top: $\frac12$, $\frac13$, $\frac14$, $\frac15$ and so on, as far as anybody can count. Of each kind there is exactly one in the box, because in the evening the flags are counted, and a second $\frac15$ would confuse him.

So seven pieces with $\frac1{15}$ are not allowed. Nolbren's share must be made from pieces with different flags, and together they must be exactly $\frac{7}{15}$, not a crumb more and not a crumb less.

![Figure 1. The loaf weighs 1,200 grams, and the coloured part is the share of Nolbren. In the box lies one flag of each kind.](figs/01-en.svg)

A loaf weighs $1{,}200$ grams. One fifteenth is $80$ grams, so seven fifteenths are $560$ grams. Can you put them together? Take a strip of paper fifteen squares long, colour seven squares, and try to fill the coloured part with a half, a third, a quarter, each at most once.

## Half, and half again

Oliver likes to cut things in two, because one needs no ruler for it. Half a loaf is $600$ grams, and that is too much. A quarter is $300$ grams and fits. Half of that is an eighth, $150$ grams, and it fits too. Then came a sixteenth with $75$ grams. Now $525$ grams lay on the plate, and $35$ grams were still missing.

He picked up the flag with $\frac1{32}$, put it back, because that would be $37.5$ grams, and became thoughtful. "Thirty-five," he said. "And at the beginning it was five hundred and sixty." He divided. It was exactly sixteen times as much.

![Figure 2. Three halvings fill the share up to a rest of 35 grams. The rest, drawn sixteen times larger, is the same task again.](figs/02-en.svg)

So after three cuts he stood before the same task as in the beginning, only sixteen times smaller. The next three cuts will leave it once more, again sixteen times smaller, and so on for ever. The rest gets less and less, and it is never nothing.

So "there is less each time" is not enough to show that something must come to an end. Here there is less each time, and it goes on for ever.

## The largest that fits

Nolbren has his own habit at the bench. When he has to fill a gap with boards, he first takes the largest board that fits into it, and then he looks at the gap that is left. He does not think further ahead than this. A rule of this kind is called **greedy**.

They tried it with the bread. One half is $600$ grams, too much. One third is $400$ grams and fits, and $160$ grams are missing. For these, a quarter is too large, and so are a fifth, a sixth and a seventh, for a seventh of the loaf is more than $171$ grams. An eighth is $150$ grams and fits. Now $10$ grams are missing, and $10$ is exactly $1{,}200$ divided by $120$. There is a flag for that.

![Figure 3. The share with the flags 1/3, 1/8 and 1/120. They fill it exactly.](figs/03-en.svg)

| Flag | Weight | Rest in grams | Rest as part of the loaf |
|---|---:|---:|---:|
| before the first cut | | $560$ | $\frac{7}{15}$ |
| $\frac13$ | $400$ | $160$ | $\frac{2}{15}$ |
| $\frac18$ | $150$ | $10$ | $\frac{1}{120}$ |
| $\frac1{120}$ | $10$ | $0$ | $0$ |

The last piece was hardly more than a crumb, and its flag was larger than the bread.

::: {.verse}
**Payday**

| "A third for you," the baker said,
| "An eighth comes after that,
| And here's the last of all your bread.
| Please keep it from the cat."
|
| The crumb was small, the flag was tall,
| The wind came from the sea.
| They bent above it, one and all,
| And breathed most carefully.
:::

"Was that luck?" asked Alice. Next Saturday it will be another share. Halving did not end, and this did. What is the difference between the two?

## What falls, and why

Look at the last column of the table once more, and only at the upper numbers, the **numerators**: $7$, then $2$, then $1$, then $0$. Each is a whole number, and each is smaller than the one before. A weight can become smaller for ever. A whole number that is not below zero cannot. From $7$ it can go down at most seven times.

With halving, $35$ of the $1{,}200$ grams were missing after three cuts. That is $\frac{35}{1200}=\frac{7}{240}$ of the loaf, so the numerator had come back to $7$. That is the difference. But does the greedy rule lower the numerator each time, or only in this case?

For the first cut, Alice laid three portions of $\frac{7}{15}$ end to end. She took three, because the flag was $\frac13$. Two portions are shorter than a loaf, because $\frac12$ was too large. Three portions are at least as long as a loaf, because $\frac13$ did fit.

![Figure 4. Two portions are shorter than the loaf, and here three are longer. The part that sticks out is less than one portion: 6 fifteenths, and not 7.](figs/04-en.svg)

Three portions are $21$ fifteenths, and a loaf is $15$ of them, so $6$ fifteenths stick out. This is less than one portion, because after two portions we were still inside the loaf. So $6$ is smaller than $7$, and this is the whole reason.

What has the part that sticks out to do with the rest? Cut a third of a loaf from each of the three portions. The three thirds are exactly one loaf, so the three rests together are the part that sticks out. One rest is a third of $\frac{6}{15}$:

$$\frac{7}{15}-\frac13=\frac{3\cdot7-15}{3\cdot15}=\frac{6}{45}=\frac{2}{15}.$$

The numerator was $7$, became $6$, and when the fraction was made simpler, it even fell to $2$. Making a fraction simpler never makes the numerator larger.

The numbers $7$, $15$ and $3$ play no special part in this. If $\frac1n$ is the largest flag that fits, then $n-1$ portions are shorter than a loaf, and $n$ portions reach its end or stick out. What sticks out is less than one portion. So the numerator falls at each greedy cut, with any share that is less than a whole loaf. And there is always a flag that fits. If something like $\frac{2}{15}$ is left, then at least $\frac1{15}$ fits into it. The cutting can stop only when nothing is left.

Here is another share, $\frac{4}{13}$. The numerators are $4$, $3$, $1$, $0$.

| Largest flag that fits | Rest | Numerator |
|---|---:|---:|
| before the first cut | $\frac{4}{13}$ | $4$ |
| $\frac14$ | $\frac{3}{52}$ | $3$ |
| $\frac1{18}$ | $\frac{1}{468}$ | $1$ |
| $\frac1{468}$ | $0$ | $0$ |

![Figure 5. The numerators for the two shares. Each is a whole number, and each step goes down, so the steps come to an end.](figs/05-en.svg)

## Does the baker need a flag twice?

Nobody had thought of the rule with the different flags while they were cutting. Was it luck that it was kept?

If $\frac13$ is the largest flag that fits, the share is smaller than $\frac12$. So the rest is smaller than the step from $\frac13$ to $\frac12$, and this step is $\frac12-\frac13=\frac16$. A rest below $\frac16$ has no room for a second $\frac13$.

![Figure 6. The flags on the edge of the loaf. The step from one flag to the next larger one is never longer than the flag itself.](figs/06-en.svg)

In the same way, a rest after $\frac14$ is smaller than $\frac13-\frac14=\frac1{12}$, and after $\frac15$ it is smaller than $\frac14-\frac15=\frac1{20}$. In general it is smaller than

$$\frac1{n-1}-\frac1n=\frac1{n(n-1)},$$

and this is never more than $\frac1n$. So the next flag is always a smaller one, and the baker needs none of them twice.

## An end, but a good one?

The baker looked at the crumb with $\frac1{120}$ and was not happy. He had another way: $\frac13+\frac1{10}+\frac1{30}$. That is $400$ and $120$ and $40$ grams, also three pieces and also exactly $560$, and one can eat them all. The greedy rule had not seen this way, because it never looks ahead.

With other shares it is worse. For $\frac{5}{121}$ the greedy rule needs five pieces, and a program has worked them out. The flag of the last one has a $1$ on top and a number with $25$ digits below. The piece would be lighter than two molecules of sugar. Yet three pieces do it as well:

$$\frac{5}{121}=\frac1{33}+\frac1{121}+\frac1{363}.$$

With coins one sees it at one look. In one game of the arcade there are wooden coins with the values $1$, $3$ and $4$, and somebody wants to pay $6$ with as few coins as possible. The greedy rule takes the $4$, and then it has to take $1$ and $1$. That makes three coins, and $3+3$ needs only two. If the coins with $1$ have run out, the greedy rule takes the $4$ and is stuck, with $2$ still to pay and nothing that fits.

![Figure 7. The amount 6. Greedy takes the 4 first and needs three coins. Two coins are enough. Without the coin 1, greedy gets stuck.](figs/07-en.svg)

So there are three questions about a greedy rule, and each needs its own answer. Does it ever get stuck? Does it come to an end? Is the result the best one? For the loaf the answers are no, yes and no: it never gets stuck, it ends, and another way can be better. With the coins $1$, $3$ and $4$ the three answers are the same. With the coins $1$, $2$, $5$ and $10$ the greedy way is always the one with the fewest coins. This needs a proof of its own, and here we take it on trust.

Nolbren carried his bread home in three pieces. The crumb travelled in a matchbox, under its flag.

## The road so far

![Figure 8. From halving to a rule that comes to an end.](figs/08-en.svg)

::: {.verse}
**Seven, Two, One**

| Halve what is missing, halve again,
| From morning until night.
| There's always something missing then,
| However small and slight.
|
| But watch the number on the top:
| From seven down to two,
| From two to one, and then a stop,
| For nothing more is due.
:::

A greedy builder never gives anything away. On Nolbren's shelf stand four boxes with coins, and whoever plays with them in a greedy way ends with $15$. Is there a loss that pays?

## The mathematical secret

> **The greedy rule.** Let $0<\frac pq<1$ with whole numbers $p$ and $q$. Take the largest $\frac1n$ with $\frac1n\le\frac pq$, subtract it, and go on with the rest until nothing is left.
>
> **It ends.** Since $\frac1{n-1}$ is too large, $(n-1)p<q$, so $np-q<p$. The rest is $\frac pq-\frac1n=\frac{np-q}{nq}$. Its numerator is a whole number, not below zero and smaller than $p$. So there are at most $p$ steps.
>
> **All flags are different.** The rest is smaller than $\frac1{n-1}-\frac1n=\frac1{n(n-1)}\le\frac1n$. So each next flag is smaller than the one before.
>
> **No promise.** A greedy rule that ends need not give the fewest pieces. With coins $1,3,4$ it pays $6$ as $4+1+1$, and $3+3$ is shorter.

How to read the signs: $\frac pq$ is $p$ parts of a loaf that was cut into $q$ equal parts. Here $p$ is the numerator, the number on top. The sign $\le$ means "is less than or equal to". Since $\frac pq<1$, the first flag has $n\ge2$, and so $n-1$ is at least $1$. A fraction with $1$ on top is called a unit fraction.

In tale 3.2 the same two processes stood side by side: a cake of which one always takes half goes on for ever, and a whole number that falls at each step soon comes to its floor.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Less each time is not enough | The same task, sixteen times smaller | Do not trust a process only because its rest shrinks |
| Greedy rule | The largest board for the gap | Build something without thinking far ahead |
| The numerator falls | Three portions stick out over one loaf | Prove that the cutting ends |
| The next flag is smaller | The steps between the flags | Prove that no flag comes twice |
| An end is not yet the best end | Two coins with $3$ for the amount $6$ | Ask separately whether the result is the best |

## Think about it

1. What does the greedy rule do with the share $\frac37$? Write down the numerators too.
2. Somebody's share is $\frac{4}{q}$ for some number $q$ larger than $4$. What is the largest number of pieces that he can get by the greedy rule?
3. Could Nolbren's $\frac{7}{15}$ also be made from only two pieces?

::: {.answers}
**Answers.** 1. $\frac37=\frac13+\frac1{11}+\frac1{231}$. The rest after $\frac13$ is $\frac2{21}$, and after $\frac1{11}$ it is $\frac1{231}$. The numerators are $3,2,1,0$. 2. Four, because the numerator falls at each cut. It can really be four: $\frac4{17}=\frac15+\frac1{29}+\frac1{1233}+\frac1{3039345}$, with the numerators $4,3,2,1,0$. 3. No. The larger of two pieces would have to be at least half of the share. Two fifths of the loaf would be $\frac25=\frac6{15}$, less than $\frac7{15}$, so the larger piece is $\frac13$ or $\frac14$. Then $\frac2{15}$ or $\frac{13}{60}$ is left, and neither is a flag.
:::

## History notes

**Flags on papyrus.** The scribes of ancient Egypt wrote parts of a whole almost only as sums of different unit fractions. On the Rhind papyrus, copied by the scribe Ahmes around 1650 BC, a long table says how to write twice a unit fraction. Twice one fifth, for example, is written as $\frac13+\frac1{15}$. The table runs through the odd numbers up to $101$. Twice one seventeenth is there $\frac1{12}+\frac1{51}+\frac1{68}$, and the greedy rule would give $\frac19+\frac1{153}$. How the scribes chose their sums is still disputed.

*Source: MacTutor History of Mathematics Archive, University of St Andrews, [Egyptian papyri](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_papyri/).*

**A rule found twice.** Leonardo of Pisa, who is also called Fibonacci, described the greedy rule for unit fractions in a book of 1202. Nearly seven hundred years later the English mathematician James Joseph Sylvester found it again, and in 1880 he wrote about it. That the numerator falls at each step is the reason why the rule works for each fraction between $0$ and $1$. The sum with the fewest pieces is another matter. To find it, one has to search through finitely many cases.

*Source: E. W. Weisstein, MathWorld, [Egyptian Fraction](https://mathworld.wolfram.com/EgyptianFraction.html).*
