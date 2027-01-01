---
title: Too Tidy for Chance
form: 2
quote: "Chance may stay out as long as it likes, but it has to be in before the gong."
by: "House rules in the hotel of Bodmur"
---

"Ten heads in a row," said Oliver and pushed the first page away. "Nobody throws that. This one is made up." On both pages the heads were blue and the tails were pale, and each had two hundred little squares. The first page had $104$ heads. The second had exactly $100$, and nowhere were there more than four alike in a row. The guest who had brought them stirred his tea and swore that he had thrown both. Before you read on, choose the page that you would believe.

![Figure 1. Two hundred throws on each page, to be read line by line. Blue is heads. The frames mark the ten heads in a row, which run on into the next line.](figs/01-en.svg)

## Four boxes

A single throw says nothing. So Alice cut each page into $100$ pairs, the first throw with the second, the third with the fourth, and so on. If the coin is fair and the throws are independent, the four kinds of pairs are equally likely, and of each kind one expects $25$.

| Pair | First page | Second page | Expected |
|---|---:|---:|---:|
| heads, heads | 27 | 16 | 25 |
| heads, tails | 27 | 34 | 25 |
| tails, heads | 23 | 34 | 25 |
| tails, tails | 23 | 16 | 25 |

Nobody will get $25$ four times. But how far off is a whole page? The gaps themselves add up to zero, so one takes their squares. And a gap of $9$ is a lot where $25$ are expected, and hardly worth a word where one expects $2500$. With a hundred times as many throws the usual gap is ten times as large, and its square a hundred times, just like the expected number. So each square is divided by the expected number. Then one adds up. For the second page this is

$$ \frac{9^2}{25}+\frac{9^2}{25}+\frac{9^2}{25}+\frac{9^2}{25}=12.96, $$

and for the first page, where each gap is $2$, it is only $0.64$.

## How much is much?

Without a comparison, $12.96$ is just a number. What does an honest page usually have? In each box one counts $100$ independent trials with the chance $\frac14$. By Chapter 5 the variance of such a count is $100\cdot\frac14\cdot\frac34=18.75$, and that is the mean of the squared gap. Divided by $25$ it gives $\frac34$. Four boxes give $4\cdot\frac34=3$. Each box gives $1$ less its own chance, and the chances together are $1$. So the mean is one less than the number of boxes.

Then Alice let the machine throw coins, with heads for each fair number below one half. She took $200\,000$ numbers and made $1000$ pages out of them. Their sums had the mean $2.89$. Most were small, some were large, and $47$ of them were above $7.81$.

![Figure 2. The sums of 1000 honest pages. The arrows show where the two pages of the guest lie.](figs/02-en.svg)

The number $7.81$ comes from a table in the professor's book. For four boxes about $5$ of $100$ honest pages lie above it, if one expects enough in each box, and here we take this on trust. A sum as large as $12.96$ comes only in about $5$ of $1000$ honest pages. Among Alice's thousand there were two.

So it is the second page that chance does not like to write. Is it false, then? The sum cannot say that. It says only how seldom an honest page is so far off. Whoever throws out every page above $7.81$ also throws out one honest page in twenty.

## What inventors are afraid of

Two more things can be counted. From one throw to the next the side changes or it does not. There are $199$ such places, and each has the chance $\frac12$. One expects $99.5$ changes, and the standard deviation is $\sqrt{199\cdot\frac14}=7.05$. The first page had $99$ changes. The second had $125$, more than three standard deviations too many.

And the ten heads in a row? Of the $1000$ honest pages, $962$ had somewhere at least six alike in a row. On none of them was the longest row only four. Whoever invents throws becomes nervous after three heads, and gives a tail for the sake of justice. The coin does not know what justice is, and it does not remember the last throw.

![Figure 3. The longest row of alike throws on each of the 1000 honest pages. No page has a longest row of four.](figs/03-en.svg)

The guest put down his spoon. The first page he had thrown, he said, on the carpet of room $4$. But then the coin had rolled under the wardrobe, and he had written the second one in the bath, as fairly as he could.

Here we owe you a word too. Only the guest in the story has thrown a coin. The first page printed here comes from the machine in the hall: it is its first $200$ numbers from the start $2100$. Alice's thousand pages begin with the next number, so that no throw is counted twice.

::: {.verse}
**The Invented Page**

| He wrote a head, he wrote a tail,
|     He wrote them fair and square.
| When three alike had come along
|     He thought it hardly fair.
|
| He gave to every side its turn,
|     And neither got ahead.
| "A coin would never be so kind,"
|     Was all that Alice said.
|
| For chance will stumble, chance will pile
|     Ten heads upon the floor.
| It never tidies up behind
|     And never keeps the score.
:::

## The perfect page

Half an hour later the guest came back with a third page, and he looked pleased. Now each kind of pair was there exactly $25$ times. The sum was $0$. Oliver wanted to shake his hand.

But an honest page has this sum only about once in a thousand times; a computer has counted all the cases. The usual value is about $3$, not $0$, and below $0.35$ there are again only about $5$ of $100$ honest pages. A sum near zero says that somebody has helped. In this way the measure works at both ends: too far from the law, and too near to it. But one has to say beforehand which end one will look at. If one waits until one has seen the page, one always finds something odd.

## The tea without boxes

What about waiting times for tea? They do not come in boxes, and if one makes boxes, one can quarrel about where to cut. So they took the staircase instead. For the first $100$ fair numbers of the machine it climbs at each waiting time by $0.01$, and beside it stands the curve of the law, which says what share of the guests has tea after $x$ minutes. Alice looked for the place where the two are farthest apart, and she measured the gap upright.

![Figure 4. The curve of the tea and two staircases of 100 guests. The dark strokes show the largest gap.](figs/04-en.svg)

For the times that were read backwards from the curve the largest gap was $0.100$. For Oliver's times from the first tea evening, twenty times the fair number, it was $0.161$. The professor's book allows $\frac{1.36}{\sqrt{100}}=0.136$, with the same promise as before: about $95$ of $100$ honest rows stay below it. This one bound serves for every law whose curve has no jumps. For if one reads at each waiting time how high the curve is there, one gets a fair number back, as in the second tale. The gaps are differences of height, so they stay as they were. In the end one always asks only how evenly $100$ fair numbers lie between $0$ and $1$.

## The fifteen floors

The guest went to look for his coin. But in the hall stood a machine without any chance in it, and nobody had asked it for its papers. "Let us first take one that I know," said Professor Abel. He had found it in the cellar. It multiplies by $65\,539$, its wheel has $2\,147\,483\,648$ teeth, and it must start with an odd number. So they took $2101$.

| Test | Bound | Machine from the cellar | Our machine |
|---|---:|---:|---:|
| 1000 numbers in 10 boxes | 16.92 | 10.78 | 14.12 |
| 1000 pairs in 100 boxes | 123.2 | 100.4 | 82.0 |
| a new page of 200 coins, 4 boxes | 7.81 | 0.72 | 3.36 |

It passed everywhere. Then the professor took three numbers in a row and calculated: nine times the first, minus six times the second, plus the third.

| Three numbers in a row | Nine times the first | Six times the second | The result |
|---|---:|---:|---:|
| 0.0641, 0.3847, 0.7312 | 0.5771 | 2.3083 | $-1$ |
| 0.3847, 0.7312, 0.9248 | 3.4624 | 4.3872 | 0 |
| 0.7312, 0.9248, 0.9678 | 6.5808 | 5.5486 | 2 |
| 0.9248, 0.9678, 0.4839 | 8.3229 | 5.8068 | 3 |

It is always a whole number. For fair numbers such a result would come within $0.01$ of a whole number only in about $2$ of $100$ cases. It is no accident either. The wheel begins at $2101$. After one turn of the crank it stands at $137\,697\,439$, after two at $826\,165\,725$. And this is exactly

$$ 6\cdot137\,697\,439-9\cdot2101. $$

In this way one gets each position from the two before it. If the result is below $0$ or larger than the wheel, one adds or takes away whole turns of the wheel. The reason is one line: $65\,539\cdot65\,539=2\cdot2\,147\,483\,648+6\cdot65\,539-9$, and the two whole turns do not count. In fair numbers a whole turn is $1$. So the third number, minus six times the second, plus nine times the first, is a whole number.

What does that mean for a picture? If one takes the three numbers as length, width and height in a box, the dots should fill the box like snow in the air. But the result lies between $-6$ and $10$, so there are only the whole numbers from $-5$ to $9$. That makes $15$ slanting floors, and between them the box is empty.

![Figure 5. On the left two neighbours of the old machine. On the right three numbers in a row, seen from the side: 15 floors. Each floor begins at the bottom at its whole number, from $-5$ to $9$.](figs/05-en.svg)

"And ours?" asked Oliver. It does not have these floors. On the first evening they had seen that it has other patterns, and very fine ones. A test can only ask one question. Whoever passes has not been caught at this question, and nobody can ask them all. So one proves what one can, tests the rest, and writes down what was only assumed.

## The road so far

![Figure 6. From two pages to a machine that has to answer questions.](figs/06-en.svg)

The gong had sounded long ago. In the hall stood the pheasant, the umbrellas and a machine that had never held a coin. For eight evenings it had played tea, tiger, hot-water bottles and saucers, and they had always written down how wrong it might be. "Tomorrow you can use the kitchen," said Bodmur. "Real peas. Real coins. And somebody could look under the wardrobe."

## The mathematical secret

There are $k$ boxes with the chances $p_1,\dots,p_k$, all larger than $0$, and $n$ independent values. In box $i$ one finds $O_i$ values, and one expects $E_i=n\,p_i$.

> **With boxes** (chi-square test): the measure
>
> $$ X^2=\frac{(O_1-E_1)^2}{E_1}+\dots+\frac{(O_k-E_k)^2}{E_k} $$
>
> has the mean $k-1$.
>
> **Without boxes** (Kolmogorov-Smirnov test): $D$ is the largest upright gap between the staircase of the values and the curve $F$ of the law. For all laws without jumps $D$ has the same law.
>
> **The bounds:** for large $n$ about $5$ of $100$ honest rows lie above $7.81$ with $4$ boxes, above $16.92$ with $10$ boxes, and above $\frac{1.36}{\sqrt n}$ with $D$.

Read $O$ as "observed" and $E$ as "expected". The mean of $X^2$ is exact for each $n$, since box $i$ contributes $\frac{n\,p_i(1-p_i)}{n\,p_i}=1-p_i$, and all these together are $k-1$. The bounds are nearly right if each $E_i$ is at least about $5$. They are taken on trust here, and so is the bound for $D$. They hold for a law that one had before looking. If one fits the law to the same values first, the gaps become smaller, and other bounds are needed.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Squared gaps | Four boxes with 25 | To measure how far a page is from the law |
| Boxes less one | A mean of 3 for four boxes | To know what is usual |
| Too tidy | The page from the bath, and the perfect page | To be careful with both ends |
| Largest gap | A staircase beside a curve | To test waiting times without boxes |
| Fifteen floors | The machine from the cellar | To know that to pass is no proof |

## Think about it

1. A die was thrown $60$ times and showed the six numbers $8$, $12$, $9$, $11$, $14$ and $6$ times. How large is $X^2$, and what would one expect? For six boxes the bound is $11.07$.
2. Of $1000$ pages $100$ are invented, and suppose that the test catches all of these. Of the honest ones it catches $5$ of $100$. Oliver says: "If a page is caught, it is false with $95$ percent." What is right?
3. With $10\,000$ numbers in ten boxes the machine from the cellar has $18.19$, and with $100\,000$ it has $11.56$. Oliver wants to throw it out because of the $18.19$. Is this his best reason?

::: {.answers}
**Answers.** 1. One expects $10$ in each box. $X^2=\frac{4+4+1+1+16+16}{10}=4.2$, and the mean is $5$. The die is not suspicious. 2. Of the $900$ honest pages about $45$ are caught, so $145$ are caught in all, and $\frac{100}{145}=0.69$ of them are invented. The $5$ percent speak about honest pages, not about caught ones. That is the question of Chapter 2. 3. No. A value above the bound comes in one of twenty cases with an honest machine too, and with more numbers it was gone. The $15$ floors are the better reason, because they are there in every row and one can prove them.
:::

## History notes

**The peas of the monk.** In 1866 Gregor Mendel published his experiments with garden peas, from which he found the laws of heredity. In 1936 the statistician Ronald Fisher took his numbers and added up the squared gaps for all experiments. He expected about $84$ and got $41.6$. By chance alone, so good a result or a better one would come only about $7$ times in $100\,000$. Fisher suspected an assistant who knew too well what was expected. The quarrel has gone on for a long time. Two statisticians from Lisbon showed in 2010 that nobody need have cheated: it is enough to suppose that some experiments with a bad fit were made a second time, and that the better result was kept.

*Source: Ana M. Pires and João A. Branco, A Statistical Model to Explain the Mendel-Fisher Controversy, Statistical Science 25 (4), 2010, pages 545 to 565, arxiv.org.*

**The machine from the cellar.** It is called RANDU, and it came with large computers of the 1960s. The multiplier was chosen because $65\,539$ is $2^{16}+3$, which makes the multiplication simple for a machine that counts in twos. Stephen Park and Keith Miller wrote in 1988 that RANDU had been a mistake, and they quoted Donald Knuth, who called it "really horrible". They also reported that textbooks of the 1980s still recommended it.

*Source: Stephen K. Park and Keith W. Miller, Random Number Generators: Good Ones Are Hard to Find, Communications of the ACM 31 (10), 1988, pages 1192 to 1201.*
