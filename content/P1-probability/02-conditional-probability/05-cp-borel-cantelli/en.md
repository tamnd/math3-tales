---
title: Some Time or Never Again
form: 2
quote: "Closed. Closed. Closed. Not closed. I have stopped sharpening the pencil for that one."
by: "The clerk of the court, on the shelf marked R to Z"
---

What goes down to the cellar of the court never comes up again, and so the clerk sends nothing down before he is sure. On Wednesday he had the file of the dice under his arm. That one was easy. The hotel had sent the dice away on a holiday, and in their place hung a notice.

*New from tonight: two games without dice. Every evening, for ever. Whoever finds the gold has breakfast. Whoever does not dries one cup.*

On the first evening the left game has a bowl with one ball in it, and the ball is golden. On the second evening there are two balls, one of them golden, on the third evening three. The player draws one ball with closed eyes. The right game has a board. On the first evening it has one square, and the square is golden. On the second evening it has two rows of two squares, on the third three rows of three, and one square is always golden. The player draws a row and a column by lot. By the twentieth evening the board would have $400$ squares, and the hotel had already asked the neighbour for his wall.

![Figure 1. The two games on the evenings 1, 2, 3 and 10. There is always one piece of gold.](figs/01-en.svg)

The judge meant to play both games every evening. The clerk took two new files, wrote "Bowl" on one and "Board" on the other, and stopped. When could he close them? He needed an evening after which the judge would never win again.

| Evening | 1 | 2 | 10 | 100 | n |
|---|---:|---:|---:|---:|---:|
| Chance at the bowl | 1 | 1/2 | 1/10 | 1/100 | 1/n |
| Chance at the board | 1 | 1/4 | 1/100 | 1/10 000 | 1/n² |

Both chances shrink towards $0$. What do you expect? Oliver said that both games run dry some day, and that the board only does it sooner. Then he played both games in advance, with lots from a hat, for $200$ evenings, and began again twelve times.

![Figure 2. Twelve trials of 200 evenings with each game. Each dot is a win. For the picture a computer drew the lots. It is an example, and it proves nothing.](figs/02-en.svg)

At the board most rows stop early, though one still has a win on evening $79$. At the bowl they get thinner, but here and there one still comes, once even on evening $196$. Does it stop later? No picture can say that, because each picture ends somewhere.

## What does "again and again" mean?

First the clerk needs a proper sentence for his label. "The judge wins often" is no use. A thousand wins are many, and yet there can be a last one, and after it the file is closed.

Alice suggested to think of a book with one page for each evening. The wins happen **infinitely often** if you may open the book at any page you like, and further on there is always still another win. The opposite is: there is a page after which no win comes. Then there are only finitely many wins, perhaps two, perhaps a million, and one of them is the last.

![Figure 3. Two books of evenings. In the upper one a win comes after each page. In the lower one there is a last win.](figs/03-en.svg)

If $A_n$ is the event "win on evening $n$", then one writes "infinitely often" like this:

$$\bigcap_{m\ge1}\,\bigcup_{n\ge m}A_n.$$

Read it from the inside to the outside. First choose one page $m$. The large cup $\bigcup$ takes the events $A_m$, $A_{m+1}$, $A_{m+2}$ and so on together into one event: at least one of them happens. In our words, there is a win on evening $m$ or later. The large cap $\bigcap$ stands outside and says that this holds for each $m$, so for each page.

::: {.verse}
**Again**

| A thousand wins can have a last,
|     And so can ten times ten.
| When once that final page is turned,
|     There is no win again.
|
| But "without end" says: choose a page,
|     As far on as you will.
| Look through the pages after it:
|     There is a winner still.
:::

## The board

Let us take the board first and ask on evening $100$: how likely is it that the judge ever wins there again? He could win on evening $101$, or on $102$, or on both. If we simply add the chances of all later evenings, we count some cases double. So the sum is perhaps too large, but never too small:

$$\mathbb P(\text{a win after evening }100)\le\frac1{101^2}+\frac1{102^2}+\frac1{103^2}+\cdots$$

How large is this sum without an end? A small trick measures it. In $\frac1{101^2}$ we make one factor below the line a little smaller, and the fraction becomes a little larger:

$$\frac1{101\cdot101}<\frac1{100\cdot101}=\frac1{100}-\frac1{101}.$$

The next one is smaller than $\frac1{101}-\frac1{102}$, the one after that smaller than $\frac1{102}-\frac1{103}$. If one adds, each piece that was taken away is given back at once. However long one adds, one stays below $\frac1{100}$.

![Figure 4. The pieces between 1, 1/2, 1/3, 1/4 fill a strip of length 1. In each piece the chance of one evening at the board has room. In the same way the evenings from 101 on find room between 0 and 1/100.](figs/04-en.svg)

So after evening $100$ the judge ever wins at the board again with a chance below $\frac1{100}$. In the same way it is below $\frac1{1000}$ after evening $1000$, and below $\frac1m$ after evening $m$. Now to "infinitely often". For that a win would have to come after evening $100$, and after evening $1000$, and after each evening. So this event is less likely than $\frac1{100}$, less likely than $\frac1{1000}$, less likely than each $\frac1m$. Only $0$ is left for it. **Almost surely**, that is with the chance $1$, there is a last win at the board.

We have used only that the chances of all evenings together have a finite sum. For then what is still to come after evening $m$ becomes as small as one likes. N1 calls this the tail of a sum. This is the **first lemma of Borel and Cantelli**: if the sum of the chances is finite, then almost surely only finitely many of the events happen. Nobody asked whether the evenings are independent, because adding cases double only makes our upper limit larger, never wrong.

## The bowl

At the bowl the same sum gives nothing. The evenings $101$ to $200$ are a hundred evenings, and each has at least the chance $\frac1{200}$. Together that is at least $\frac12$. The two hundred evenings after that bring at least $\frac12$ again, and so do the next four hundred. The sum $1+\frac12+\frac13+\frac14+\cdots$ climbs above every number.

But an infinite sum is not yet a win. A chance is never more than $1$, so the sum only says: this way of estimating is too coarse. We need another way, and we know it from the robe with the buttons. Count the losers.

For that we must assume something. Each evening the balls are mixed anew, and no evening knows of another. The evenings are independent, and we may multiply. The judge loses on evening $101$ with the chance $\frac{100}{101}$, on evening $102$ with $\frac{101}{102}$, and so on. He loses on all evenings from $101$ to $N$ with the chance

$$\frac{100}{101}\cdot\frac{101}{102}\cdot\frac{102}{103}\cdots\frac{N-1}{N}=\frac{100}{N}.$$

Each number above the line finds itself again below the line, one fraction earlier. Only the first and the last are left.

| No win from evening 101 to evening | 200 | 1000 | 10 000 | 1 000 000 |
|---|---:|---:|---:|---:|
| Chance | 1/2 | 1/10 | 1/100 | 1/10 000 |

![Figure 5. The chance that the bowl has given no win after evening 100, up to the evening named. Each time the number of the evening doubles, the chance halves.](figs/05-en.svg)

"Never again after evening $100$" is less likely than each of these numbers, so it has the chance $0$. The same sum with any other evening $m$ instead of $100$ gives $\frac mN$, and this goes to $0$ as well. Now if there were a last win, it would be on evening $1$, or on evening $2$, or on some other one. For each evening the chance that it brings the last win is $0$, because nothing would come after it. So the chance that there is a last win at all is at most the sum of all these zeros, and that is $0$. Almost surely the wins at the bowl never end. They only let one wait longer and longer.

## When does this work?

With other chances the fractions do not cancel so nicely. Then there is a short proof with the curve $e^{-x}$ from N1. If you have not met this curve, skip to the words **second lemma** below. The number $e$ is about $2.718$, and $e^{-x}$ is $1$ divided by $e^x$. If one multiplies such powers, the exponents are added: $e^{-a}\cdot e^{-b}=e^{-(a+b)}$. And the straight line $1-x$ touches the curve at $0$. Everywhere else it runs below, because the curve always bends upwards. So

$$1-x\le e^{-x}\quad\text{for each number }x.$$

If the events have the chances $p_1,p_2,p_3$ and so on and are independent, then we may multiply the chances that they fail. Each factor $1-p$ is at most $e^{-p}$. So none of the events from $m+1$ to $N$ happens with the chance

$$(1-p_{m+1})\cdots(1-p_N)\le e^{-(p_{m+1}+\cdots+p_N)}.$$

If the sum in the exponent grows above every number, the right side goes to $0$. That is the **second lemma of Borel and Cantelli**: if the events are independent and the sum of their chances is infinite, then almost surely infinitely many of them happen.

![Figure 6. The line 1 - x never rises above the curve of e to the power -x. They touch at 0.](figs/06-en.svg)

::: {.verse}
**Add Them Up**

| Each evening's chance is smaller still,
|     And yet you cannot say
| From that alone if wins go on
|     Or stop for good one day.
|
| So add the chances, one by one,
|     And see how far they climb.
| If there's a top they never pass,
|     The wins run out in time.
|
| But if they climb past every mark
|     And each draw stands alone,
| Then after every win there comes
|     Another, date unknown.
:::

Is "independent" only there to please Professor Abel? The hotel gave the answer itself. It has a lazy waiter who does not like to count balls. He wanted to save work. On the first evening he draws one single number between $0$ and $1$, all places alike, and puts the slip in his pocket. On evening $n$ the player wins if the number on the slip is smaller than $\frac1n$.

The notice stays true. The numbers below $\frac1n$ fill exactly the $n$th part of the way from $0$ to $1$, so on evening $n$ the chance is $\frac1n$ as at the bowl, and the sum is infinite. But suppose that the slip says $0.03$. Then the player wins on the evenings $1$ to $33$, because $\frac1{33}$ is still larger than $0.03$. On evening $34$ he loses, and after that he loses for ever, because $\frac1n$ only becomes smaller. It is like this with every number on the slip except $0$, and exactly $0$ has the chance $0$. Almost surely there is a last win.

![Figure 7. One slip decides all evenings. With 0.03 the wins end after evening 33. The first six dots lie higher than the picture.](figs/07-en.svg)

| Game | Sum of the chances | Evenings independent? | Wins |
|---|---|---|---|
| Board | finite | does not matter | almost surely a last one |
| Bowl, mixed each evening | infinite | yes | almost surely again and again |
| Slip of the lazy waiter | infinite | no | almost surely a last one |

## The road so far

![Figure 8. From a file that cannot be closed to a sum that decides.](figs/08-en.svg)

The clerk now knew what to write. On the board: "To be closed after evening $100$. Chance of a mistake below $\frac1{100}$." On the bowl he wrote nothing, and he put the file beside the ink, where it will stay.

He thought longest about the slip. Bowl and slip had shown the same chance on every evening, and yet one ends and the other does not. The chance of each single evening is not enough. One must also ask whether the evenings depend on each other. While he was writing this down, somebody knocked with a new matter. It was about a breakfast and three doors, and two people were both completely sure. What had they forgotten to ask?

## The mathematical secret

> **Infinitely often:** the events $A_1,A_2,\dots$ happen infinitely often if after each $m$ there is still an $n\ge m$ for which $A_n$ happens. In signs $\bigcap_{m\ge1}\bigcup_{n\ge m}A_n$. The opposite is that only finitely many happen.
>
> **First lemma of Borel and Cantelli:** if $\sum_{n}\mathbb P(A_n)$ is finite, then almost surely only finitely many $A_n$ happen.
>
> **Second lemma of Borel and Cantelli:** if the $A_n$ are independent and $\sum_{n}\mathbb P(A_n)$ is infinite, then almost surely infinitely many $A_n$ happen.

Read $\sum_n\mathbb P(A_n)$ as "the chances of all evenings, added". The first lemma needs no independence. The second one does, as the slip shows. "Almost surely" means "with the chance $1$", and neither lemma tells you the evening of the last win or of the next one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Infinitely often | A book, and after each page one more win | To say "again and again" exactly |
| Finite sum | The board, and a tail below 1/m | To close a file |
| Infinite sum and independent | The bowl, and 100/N | To know that something always comes back |
| Without independence | One slip for all evenings | To check the second lemma before using it |

## Think about it

1. In a third game the chance on evening $n$ is $\frac1{2^n}$. How likely is it at most that one wins after evening $10$? Do the wins stop?
2. In a fourth game the chance on evening $n$ is $\frac1{\sqrt n}$, and the evenings are independent. Do the wins stop?
3. A monkey hits a typewriter with $26$ letters. Each letter has the same chance, and no hit knows of another. Cut the row of letters into groups of four. With what chance is a group the word MATH? Will it come again and again?

::: {.answers}
**Answers.** 1. At most $\frac1{2^{11}}+\frac1{2^{12}}+\cdots=\frac1{2^{10}}=\frac1{1024}$. The sum is finite, so almost surely there is a last win. 2. No. $\frac1{\sqrt n}$ is at least $\frac1n$, so the sum is infinite as well, and the evenings are independent. Almost surely the wins never end. 3. There are $26^4=456{,}976$ words of four letters, so each group is MATH with the chance $\frac1{456{,}976}$. This number does not shrink, and if one adds it without an end, one gets above every number. The groups are independent. So almost surely MATH comes again and again. One only needs a patient monkey.
:::

## History notes

**The man who looked up Dante's stars.** Francesco Paolo Cantelli, after whom the two lemmas are named together with Émile Borel, did not begin with chance. He first worked at the observatory in Palermo. There he examined the positions of the stars that Dante mentions in the *Divine Comedy*, and asked whether they fit the year 1300 or the year 1301. His investigation spoke for 1301. Later he turned to statistics and to the mathematics of insurance.

*Source: J. J. O'Connor and E. F. Robertson, "Francesco Paolo Cantelli", MacTutor History of Mathematics, University of St Andrews.*

**What real monkeys type.** In 2003 students and lecturers from Plymouth put a computer into the enclosure of six macaques at Paignton Zoo. Elmo, Gum, Heather, Holly, Mistletoe and Rowan had it for a month. They partly destroyed the machine and produced five pages, mostly with the letter s. Towards the end the letters A, J, L and M appeared as well. No word was found. So in question 3 the assumption "each letter has the same chance" is about a monkey on paper.

*Source: "No words to describe monkeys' play", BBC News, 9 May 2003.*
