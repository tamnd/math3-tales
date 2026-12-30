---
title: Two Boats on One Rope
form: 2
quote: "A sock knows only two states. I have spent my life between them."
by: "The landlady, with a clothes peg in her mouth"
---

The landlady had tied the rope between the masts in the morning, and by noon there were twenty-three socks on it. They belonged to the two brass bands. Why the number was odd is a question that no harbour master could answer.

The rope went from the mail boat to a second boat, which had taken half of the letters. Both boats still moved a little along the quay, each evening less than before. And here was the trouble. If the masts came too near to each other, the rope hung down and the socks went into the river. If they moved apart, there was a noise, and then all the socks went into the river.

"I don't care where the boats are," said the landlady. "I want to know what the rope does."

![Figure 1. The washing line hangs between two boats. Its length is the distance from one mast to the other.](figs/01-en.svg)

The evenings are counted from the day of the rope. Palsev had written down both boats, in metres along the quay:

$$a_n=14+\frac2n,\qquad b_n=26-\frac3n.$$

| Evening | 1 | 2 | 5 | 10 | 100 |
|---|---|---|---|---|---|
| Mail boat | 16 | 15 | 14.4 | 14.2 | 14.02 |
| Second boat | 23 | 24.5 | 25.4 | 25.7 | 25.97 |
| Rope | 7 | 9.5 | 11 | 11.5 | 11.95 |

The mail boat goes to 14, and the second boat goes to 26. The rope seems to go to $26-14=12$. But "seems" is a word from a table, and the landlady had wet socks before her eyes. Is it always so?

## Half for each boat

She was ready to play the bet of the inn. A rope of 12 metres may miss its length by 10 centimetres, no more. From which evening on is that certain?

Alice did not calculate the rope. She went to each boat and asked for half: "Can you stay within 5 centimetres of your place?" Both boats have a limit, so both must answer. The mail boat misses its place by $\frac2n$, and this is less than 0.05 metres from evening 41 on. The second boat misses its place by $\frac3n$, and this is less than 0.05 from evening 61 on. In the last tale we learned to use the later of two days. From evening 61 on both promises hold.

And then the rope is right too. In the worst case one mast is almost 5 centimetres off to one side, and the other is almost 5 centimetres off to the other side. Together this is still less than 10. It cannot get worse than that.

![Figure 2. The two boats and the rope between them. When both masts are in their narrow bands, the length of the rope is almost fixed.](figs/02-en.svg)

If the landlady wants 1 centimetre, each boat gets half a centimetre. If she names $\varepsilon$, each gets $\frac\varepsilon2$. Each boat has an answer to every number, so it has one to this number as well.

![Figure 3. The allowed error is shared: half for each boat. From the later of the two days on, the rope holds what it promised.](figs/03-en.svg)

If one calculates the rope itself, its error is $\frac5n$, and evening 51 is early enough. So Alice's way is not the sharpest. But it has a great advantage. It never used the formulas of the boats. It used only that each of them has a limit. So it is true for all pairs of boats, and we never have to do it again:

$$\lim(b_n-a_n)=\lim b_n-\lim a_n,\qquad\lim(a_n+b_n)=\lim a_n+\lim b_n.$$

With three boats, each gets a third. Only the number of boats must be fixed. If there is one boat on day 1, two on day 2, and $n$ boats on day $n$, each with an error of $\frac1n$ metres, then each error goes to 0, and all together are $n\cdot\frac1n=1$ metre, every day.

::: {.verse}
**The Washing Line**

| "Ten centimetres," said the socks,
| "Is how much slack a line may get."
| One boat lay east, one by the docks,
| And neither wished the socks were wet.
|
| "Then five for you, and five for me."
| They kept their shares, and since that night
| The socks hang dry, all twenty-three,
| And some of them are nearly white.
:::

## The tarpaulin

Letters like water as little as socks do, so a tarpaulin was stretched over the mail on the second boat. It was a rectangle, and it was held by poles that were still being moved. In the end it would be 2 metres wide and 1.5 metres long, which makes 3 square metres. Today it was 2.3 metres wide and 1.7 metres long.

Oliver worked out the error in his head. The width was wrong by 0.3 and the length by 0.2, so the area was wrong by $0.3\cdot0.2=0.06$ square metres. This was almost nothing. Then he multiplied $2.3\cdot1.7=3.91$. The area was wrong by 0.91.

Where does so much area come from? One has to draw it. When the tarpaulin gets longer and wider, two **strips** are added, and each of them is long.

![Figure 4. The tarpaulin of today and the one of the end. The error is two long strips, and not the little corner of 0.06.](figs/04-en.svg)

The strip at the upper edge is as wide as the tarpaulin of today and 0.2 high: $2.3\cdot0.2=0.46$. The strip at the side is as long as in the end and 0.3 wide: $1.5\cdot0.3=0.45$. Together they are 0.91. With letters this reads

$$a_nb_n-ab=a_n(b_n-b)+b(a_n-a).$$

Now let $a_n$ go to $a$ and $b_n$ to $b$. Do both strips disappear? The second one has a fixed side $b$ and another side that shrinks to 0, so it does. The first one is more delicate. Its short side shrinks, but its long side $a_n$ changes from day to day. Could it grow so fast that the strip never gets smaller?

Here the carpet from the last tale helps. A sequence with a limit is bounded, so $a_n$ stays below some fixed number, for ever. A strip that is never longer than 5 metres, and whose other side goes to 0, goes to 0 itself. So the area goes to the area:

$$\lim(a_nb_n)=\lim a_n\cdot\lim b_n.$$

Without the carpet it goes wrong. Take a strip that is $n$ metres long and $\frac1n$ metres wide. It gets as thin as you like, and its area is 1, each day.

![Figure 5. Strips that get thinner and longer. The width goes to 0, the length has no bound, and the area stays 1.](figs/05-en.svg)

## Dividing the soup

At lunch there were 12 litres of soup. The ladle holds $b_n$ litres, because the cook was still hammering at it. With a ladle of half a litre there are $\frac{12}{0.5}=24$ portions. If the ladle holds a bit less than that, 0.4, there are 30 portions.

But if the ladle shrinks towards nothing, the number of portions runs away. With 0.01 litres there are 1,200 of them, and each guest gets a wet spoon.

![Figure 6. How many portions 12 litres make. Near 0.5 litres the curve is calm. Near 0 it runs out of the picture.](figs/06-en.svg)

So for a quotient there is a condition: the limit of the denominator must **not be 0**. Then it helps us by itself. If $b_n$ goes to 0.5, then from some day on it is nearer to 0.5 than 0.25, and so it is above 0.25. It keeps away from the dangerous place. From that day on the division is harmless, and

$$\lim\frac{a_n}{b_n}=\frac{\lim a_n}{\lim b_n},\qquad\text{if }\lim b_n\ne0.$$

## What one gets for it

With these rules one can put the bet back on the wall for most of the day. Palsev had a row in her papers that looked bad:

$$c_n=\frac{3n^2+n}{n^2+5}.$$

Top and bottom both grow without a carpet, so the rule for quotients cannot be used like this. Palsev divides both by $n^2$, which does not change the fraction:

$$c_n=\frac{3+\frac1n}{1+\frac5{n^2}}.$$

Now everything has a limit. The fraction $\frac1n$ goes to 0. So does $\frac5{n^2}=5\cdot\frac1n\cdot\frac1n$, by the rule for products. So the top goes to 3, the bottom goes to 1, and 1 is not 0. The row goes to $\frac31=3$.

| $n$ | 1 | 10 | 100 | 1,000 |
|---|---|---|---|---|
| $c_n$, rounded | 0.67 | 2.952 | 3.0085 | 3.001 |

There was no $\varepsilon$ in this and no $N$. They are still there, but they are inside the rules, like the poles under a tarpaulin.

## The rules read in one direction

Next morning both boats swung in the wake of a steamer. The mail boat jumped between 12 and 16, and the second boat between 24 and 28, in the same rhythm. Oliver looked at the socks. They hung quite still.

![Figure 7. Both boats jump, and the rope is 12 metres long each time. The rope has a limit, and the boats have none.](figs/07-en.svg)

So a rope at rest does not prove that the boats are at rest. The rule says: **if** both parts have a limit, the whole has one. It does not say anything about the other direction. Before one writes $\lim a_n+\lim b_n$, one must know that both limits exist, or one adds two things that are not there.

## The road so far

![Figure 8. From half an error to the rules for calculating with limits.](figs/08-en.svg)

If each boat comes to rest, the rope does too, because the allowed error can be shared. Products work as well, because a sequence with a limit cannot run away. Quotients work when the denominator does not go to 0.

In the evening the fog came down. It was so thick that Oliver could not see his own spoon, which he had just washed. Somewhere out there the mail boat went up the channel without a light, between two others. The rules of this tale need the limit of each part, and nobody could say anything about a boat that nobody saw. Or could one?

## The mathematical secret

> Let $a_n\to a$ and $b_n\to b$, and let $c$ be a fixed number. Then
>
> $$a_n+b_n\to a+b,\qquad a_n-b_n\to a-b,$$
>
> $$c\,a_n\to c\,a,\qquad a_nb_n\to ab,$$
>
> $$\frac{a_n}{b_n}\to\frac ab,\qquad\text{if }b\ne0\text{ and }b_n\ne0\text{ for all }n.$$

How to read the signs: $a_n\to a$ is the same as $\lim a_n=a$. The letter $a$ without a number below it is the limit, a fixed number. The sign $\ne$ is read "is not equal to".

**Proof for the sum.** Let $\varepsilon>0$. From some $N_1$ on, $|a_n-a|<\frac\varepsilon2$. From some $N_2$ on, $|b_n-b|<\frac\varepsilon2$. From the larger of the two on,

$$|(a_n+b_n)-(a+b)|\le|a_n-a|+|b_n-b|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon.$$

**Proof for the product.** The sequence $(a_n)$ is bounded, so $|a_n|\le B$ for some $B>0$. The two strips give

$$|a_nb_n-ab|\le B\,|b_n-b|+|b|\,|a_n-a|.$$

Ask the second sequence for the nearness $\frac{\varepsilon}{2B}$ and the first one for $\frac{\varepsilon}{2|b|+1}$. Then each strip is less than $\frac\varepsilon2$ from some day on.

**The quotient.** It is enough to look at $\frac1{b_n}$, because $\frac{a_n}{b_n}=a_n\cdot\frac1{b_n}$. From some day on $|b_n|>\frac{|b|}2$, and then

$$\left|\frac1{b_n}-\frac1b\right|=\frac{|b_n-b|}{|b_n|\,|b|}\le\frac{2}{|b|^2}\,|b_n-b|.$$

The factor in front is a fixed number, so the whole goes to 0.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limit of a sum or difference | Half of the error for each boat | Calculate with parts, one at a time |
| Limit of a product | Two strips at the edge of the tarpaulin | See where the error of a product is |
| The carpet in the product | A strip of length $n$ and width $\frac1n$ | Know why both limits must exist |
| Limit of a quotient | A ladle that must not shrink to nothing | Check the denominator first |
| Divide by the highest power | $\frac{3+1/n}{1+5/n^2}$ | Turn a fraction that runs away into calm parts |
| One direction only | Two boats that jump, and a quiet rope | Not to split a limit that has no parts |

## Think about it

1. The rope goes to 12 and the mail boat goes to 14. Must the second boat have a limit?
2. Where does $\frac{5n+1}{n^2}$ go? And what can one say about $\frac{n^2}{5n+1}$ with the test of the last tale?
3. Oliver splits $n\cdot\frac1n$ into "the limit of $n$ times 0, so 0". What is wrong?

::: {.answers}
**Answers.** 1. Yes. The second boat is the mail boat plus the rope, $b_n=a_n+(b_n-a_n)$. Both parts have a limit, so the sum has one: $14+12=26$. 2. Divide by $n^2$: $\frac{5/n+1/n^2}{1}\to\frac01=0$. The other fraction is not bounded: since $5n+1\le6n$, it is at least $\frac n6$. So it has no limit. 3. The sequence $n$ has no limit, so the rule for products cannot be used. The true answer is 1, because each term is 1.
:::

## History notes

**A rich relative and a prize.** Simon Lhuilier was born in Geneva in 1750. A relative offered to leave him a large fortune if he would follow a career in the church. He refused, because he wanted to do mathematics. Later he was a tutor in Poland. In 1784 the Academy in Berlin asked for a clear theory of the infinite in mathematics, and Lhuilier won the prize. In his essay, printed in 1786, the rules for limits stand almost as in a textbook of today. There one also finds, on page 31, the sign "lim." with a full stop behind it.

*Source: J. J. O'Connor and E. F. Robertson, "Simon Antoine Jean Lhuilier", and J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics Archive, University of St Andrews.*
