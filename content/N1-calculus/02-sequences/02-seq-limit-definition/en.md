---
title: Name How Near
form: 2
quote: "In forty years I have not bought one plate. They only get cleaner."
by: "The landlady, when she was asked about her costs"
---

The card in the frame had been on the wall for forty years, and in that time none of the guests had won. One could see this from the plates. The card said:

*Name how near, and I name the day from which I am always nearer than that. The loser washes the dishes. The Walker.*

Alice asked who the Walker was. Nobody knew exactly. Forty years ago he had hung up the card and left on foot, with a promise to come back. Now he seemed to be on his way: since the winter a postcard had come each Monday. The first had been posted 64 kilometres from the inn, the second 32 kilometres, and the third 16. They lay in a drawer, and each came from half as far away as the one before.

But Palsev had come for the lamps. In the last tale each lamp was nearer to the mark 20 than the lamp before, but it was also nearer to the inn, so "nearer" did not say where the row goes. The card asks a better question: how near? She took the side of the Walker, and Oliver rolled up his sleeves. He did not mean it as a sign of what was to come.

## The first rounds

The game was about the new channel. Lamp $n$ is lit on day $n$, at $a_n=20+\frac{20}{n}$ metres, and Palsev claimed that the row goes to 20. The distance from lamp $n$ to the mark 20 is

$$|a_n-20|=\frac{20}{n}.$$

The two upright strokes mean the size of a difference without its sign, and that is a distance.

"Five metres," said Oliver. "From day 5," said Palsev. He checked. Lamp 4 is exactly 5 metres away, and that is not nearer than 5. Lamp 5 is 4 metres away, lamp 6 is 3.3, and all later ones are nearer still, because 20 is divided by more and more. She had won.

![Figure 1. Oliver names how near, and Palsev names the day. The boot on the table is his second try.](figs/01-en.svg)

A picture shows what she had promised. Draw a band round the mark 20, five metres to each side. The first lamps hang outside the band. From day 5 on, every new lamp is hung inside.

![Figure 2. The band reaches 5 metres to each side of the mark 20. From day 5 on each lamp hangs inside.](figs/02-en.svg)

Oliver understood that he had been generous. He took off a boot and laid it on the table: 30 centimetres. Then he took a spoon, which was 4 centimetres wide. Then he pulled out one of his own hairs and put it down beside the spoon.

| What Oliver laid down | How near, in metres | Palsev's day |
|---|---|---|
| five metres of rope | 5 | 5 |
| a boot | 0.3 | 67 |
| the width of a spoon | 0.04 | 501 |
| the width of a hair | 0.0001 | 200,001 |

Day 200,001 is more than 547 years away. Oliver asked who was going to wait for it. Nobody had to, because Palsev did not need the lamps to find her days. She divided.

## One answer for all of them

To make $\frac{20}{n}$ less than 0.04, the number $n$ must be more than $\frac{20}{0.04}=500$. So she said 501. To make it less than 0.0001, $n$ must be more than 200,000. It is the same step each time, whatever lies on the table.

Only one thing may not be put there: nothing. "Nearer than 0 metres" is a wish that no lamp can grant, not even one that hangs exactly on the mark, for its distance is 0, and 0 is not less than 0. So the distance that is named must be positive. It may be as small as Oliver likes.

Mathematicians write $\varepsilon$ for the distance that is named. It is a Greek letter and is called epsilon. They write $N$ for the day in the answer. For any $\varepsilon$ above 0 we have

$$\frac{20}{n}<\varepsilon\qquad\text{when}\qquad n>\frac{20}{\varepsilon}.$$

So $N$ can be any whole number above $\frac{20}{\varepsilon}$. There always is one: in Chapter 1 we saw that no real number is larger than all whole numbers. And for each $n$ from $N$ on, the fraction $\frac{20}{n}$ is as small as it was at $N$, or smaller. That is why the lamps stay in the band.

![Figure 3. A smaller distance gives a narrower band and a later day. The rule for the day stays the same.](figs/03-en.svg)

A table with four lines, or with four thousand, shows that Oliver has lost so far. The rule shows that he can never win, because it has an answer for every distance, also for those that he has not thought of yet. Such a rule, with the reason why it works, is a **proof**.

Now the word can be fixed. The number 20 is the **limit** of the sequence, and the sequence **converges** to 20, when for each $\varepsilon$ there is such a day $N$. One writes

$$a_n\to20.$$

No lamp has to hang at 20 for this, and none does. At the start of the chapter Alice had asked how something can come nearer and nearer without a last step. The bet answers her: for each distance that anybody can name there is a day, and nobody needs a last lamp.

::: {.verse}
**Oliver at the Sink**

| I named a boot, she named a day.
| I named a spoon, she did the same.
| A hair! The day was far away,
| But still a day, and still her game.
|
| Whatever I may find that's thin,
| She finds a later calendar date.
| I've named and named, and cannot win.
| I've washed the pattern off the plate.
:::

## A lazy day is as good

The landlady played too, when she had a minute. She had no patience with fractions. To the boot, to the spoon and to the hair she gave the same answer: day one million. And she won each time.

The card asks for some day from which the lamps are always near enough, and it need not be the first such day. If day 501 is right, day one million is right too. This is a great help when a row is crooked. The river has an older channel with a longer formula. It looks unfriendly, but it needs only one subtraction and one lazy step. There lamp $n$ hangs at

$$b_n=\frac{30n+10}{n+2}\ \text{ metres:}\qquad13.3,\quad17.5,\quad20,\quad21.7,\quad\ldots$$

Palsev says it goes to 30. How far is lamp $n$ from there?

$$30-\frac{30n+10}{n+2}=\frac{30n+60-30n-10}{n+2}=\frac{50}{n+2}.$$

Now be lazy and leave out the 2 below the line. Then 50 is divided by less, and dividing by less gives more. So the distance is less than $\frac{50}{n}$. To make $\frac{50}{n}$ less than 1 metre, take $n$ above 50, so day 51 is an answer. The exact first day is 49, and nobody pays Palsev for the two days.

![Figure 4. All days from 49 on are right answers for one metre in the old channel. The lazy sum gives day 51, and the landlady says one million.](figs/04-en.svg)

These three moves work for a great many rows: write down the distance, replace it by something simple that is larger, and read off the day.

## A row that wins only sometimes

Oliver wanted to see the Walker's side lose for once. So he took the north arm of the last tale, where the lamps jump: 12, 28, 12, 28, .... Does this row go to 28? "Lamp 2 is there," he said, "and lamp 4, and lamp 1,000." It is true. Lamps hang at 28 again and again, at distance 0.

He then named one metre, and Palsev had no day. Whichever day she takes, a later lamp with an odd number hangs at 12, which is 16 metres off. The important word on the card is "always". A row that only visits a place, even endlessly often, does not go there.

![Figure 5. The jumping row. The band round 28 catches every second lamp, and the band round 20 catches none.](figs/05-en.svg)

| Place to try | Distance to lamps 1, 3, 5, ... | Distance to lamps 2, 4, 6, ... | A distance that wins for Oliver |
|---|---|---|---|
| 28 | 16 | 0 | 1 |
| 20 | 8 | 8 | 8 |
| 14 | 2 | 14 | 8 |

In the last line the lamps with even numbers are 14 metres away. That is not nearer than 8, so 8 metres wins there too.

Is there any place that works? The marks 12 and 28 are 16 metres apart. From any place, the way to 12 and the way to 28 together are at least 16 metres. So one of the two is at least 8. If Oliver names 8 metres, then at least every second lamp is too far away, whatever the place is. The row has no limit at all, and one says that it **diverges**.

## The back of the card

Oliver had now won a round, and this went to his head. He took the frame from the wall and turned it round. Why should he always speak first? "You name the day," he told Palsev, "and then I name how near. One day that is good for everything!"

She said day 1,000. That lamp is 2 centimetres from the mark 20. Oliver said one centimetre, and won. She said day one million. That lamp is 0.02 millimetres off. He said half of that, and won again. He would win against every day of the calendar. If a lamp has any distance to 20 at all, half of this distance beats it.

![Figure 6. The wrong order. The day comes first, and Oliver names half of the distance that is left.](figs/06-en.svg)

Has he now shown that the lamps do not go to 20? He has played another game. To win on this side of the card, all lamps from some day on would have to hang exactly at 20. That would be a last step, and the river has none.

| Who speaks first | What the lamps must do | $20+\frac{20}{n}$ |
|---|---|---|
| the distance, then the day | come as near as anybody asks, and stay | wins |
| the day, then the distance | hang exactly at the place from that day on | loses |

The same two questions in the other order are another question. It is easy to mix them up, and the Walker had known it. On the back of the card, in small letters, stood a line that no guest had read in forty years: *Wrong side. The dishes are in the kitchen.*

## The road so far

![Figure 7. The way of the bet, from the named distance to the word "limit".](figs/07-en.svg)

"It goes to 20" now has a meaning that one can lose money on. Somebody names a distance, however small. If the row goes to 20, there is a day from which all its lamps are nearer than that. The distance comes first, and the day may depend on it.

Oliver dried his hands. Through the window came the sound of a brass band, and a little later the sound of a second one, from farther down the bank. Two harbours were waiting for the mail boat, and each of them said that she was coming to it. Can a row go to two places?

## The mathematical secret

> A sequence $(a_n)$ **converges** to the number $L$ when for every $\varepsilon>0$ there is an index $N$ so that
>
> $$|a_n-L|<\varepsilon\qquad\text{for all }n\ge N.$$
>
> Then $L$ is a **limit** of the sequence, and one writes $a_n\to L$.
>
> A sequence that converges to no number **diverges**.

How to read the signs: $|a_n-L|$ is the distance between $a_n$ and $L$. The letter $\varepsilon$ is the distance that the first player names, and it must be positive, because no distance is less than 0. $N$ is the day that the second player names. "For all $n\ge N$" is the word "always" of the card. The arrow is read "goes to", or "tends to".

The band round $L$ reaches from $L-\varepsilon$ to $L+\varepsilon$. So the box says: each band round $L$, however narrow, contains all terms from some index on. Only finitely many may be outside.

The order of the words counts: "for every $\varepsilon$ there is an $N$" lets $N$ depend on $\varepsilon$. "There is one $N$ that works for all $\varepsilon$" is the back of the card.

Here is a proof in full. Claim: $\frac1n\to0$. Let $\varepsilon>0$. Choose a whole number $N>\frac1\varepsilon$. For all $n\ge N$ we have $\left|\frac1n-0\right|=\frac1n\le\frac1N<\varepsilon$. The last step is the choice of $N$: from $N>\frac1\varepsilon$ it follows that $\frac1N<\varepsilon$. This is the end of the proof.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limit | A bet: first the hair, then the day | Say "it goes there" without a last step |
| $\varepsilon$ and $N$ | Half the width of the band, and the day it starts to hold | Write the bet down in letters |
| Proof | A rule that answers before the thing lies on the table | Win against all distances at one time |
| Any later $N$ | The landlady's day one million | Use simple, generous estimates |
| "Always" | A band that catches every second lamp | See that visits are not enough |
| Order of the questions | The back of the card | Not to ask for a last step by mistake |

## Think about it

1. In a row, all lamps hang exactly at 7. Does it have a limit? What does the second player answer?
2. Oliver writes a program that looks at lamps 1 to 50 of the jumping row and asks: "From which day on are they within 1 metre of 28?" It answers: from day 50. What went wrong?
3. Must a lamp of a row that goes to 20 always be nearer to 20 than the lamp before?

::: {.answers}
**Answers.** 1. Yes, 7. All distances are 0, so day 1 is an answer to every $\varepsilon$. 2. Lamp 50 hangs at 28 and is the last one that the program sees. "From day 50 on" was tested on one lamp. The definition speaks about all later lamps, and no program can look at all of them. 3. No. Hang the odd lamps at $20+\frac1n$ and the even ones at $20+\frac2n$. Lamp 3 is $\frac13$ of a metre away and lamp 4 is $\frac12$, so it steps back a little. Still each distance is at most $\frac2n$, and the row goes to 20.
:::

## History notes

**Ghosts.** For a long time people calculated with changes that were "vanishing", without a clear bet behind the word. In 1734 the bishop George Berkeley wrote a book against this. He did not say that the results were wrong. He said that nobody knew what these vanishing things were: neither finite quantities, nor infinitely small ones, nor yet nothing. "May we not call them ghosts of departed quantities?" he asked. The definition of this tale has no ghosts in it. All that it needs is a distance, a day, and all the days after that.

*Source: J. J. O'Connor and E. F. Robertson, "George Berkeley", MacTutor History of Mathematics Archive, University of St Andrews.*

**As little as one could wish.** In 1821 Augustin-Louis Cauchy printed his lectures for the École Polytechnique in Paris. There the limit is a fixed value that a variable approaches so that it differs from it in the end "by as little as one could wish". Here somebody wishes, and the variable has to obey: this is close to our bet. But even with good words one can slip. In the same book Cauchy gave a false proof about endless sums of functions, and Niels Henrik Abel later found an example that broke it.

*Source: J. J. O'Connor and E. F. Robertson, "Cauchy's Calculus", MacTutor History of Mathematics Archive, University of St Andrews.*
