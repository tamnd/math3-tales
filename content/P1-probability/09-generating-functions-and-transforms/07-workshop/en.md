---
title: The Baker Gets Eight Cards
form: 2
quote: "Dice from yesterday, half price. The faces are a little hard."
by: "Sign in the window of the baker, on Saturday"
---

On Friday the archivist did not wait for the evening. He began with the new letters after breakfast, and before tea all hundred were answered, $47$ with "probably" and $53$ with "probably not". After tea the baker came into the archive. He carried a loaf under one arm and a picture frame under the other, and in the frame hung his own answer: "probably". He wanted to know if it was still valid.

The archivist said that it was, and the baker hung the frame on the wall for the evening. Alice had been waiting for somebody like the baker. He had not been there on Thursday, when the door fell off, and he had not yet read the new plate on it. So Oliver placed himself in front of the plate, with both arms spread out, and Alice laid eight cards on the table and showed the baker how to multiply them.

They stayed until midnight. This page tells what they did, so that you can do it too.

![Figure 1. Eight cards, a loaf and a framed answer. Oliver covers the plate with the faces of the dice.](figs/01-en.svg)

## The laboratory

### First experiment: dice out of paper

You need paper, scissors, a pen and two cups. Write each of these factors on two cards, so that you have eight:

$$s\qquad 1+s\qquad 1+s+s^2\qquad 1-s+s^2$$

In tale 9.5 all eight together were the hanger of the sum of two usual dice, if one leaves out the factor $\frac1{36}$. Each die needs one card $s$, because no face shows $0$. The other six cards you may share between the two dice as you like. The product of a heap is the hanger of its die, and the tickets count the faces.

This time we drop a rule. In tale 9.5 each die had to have six faces. Now a die may have any number of faces, as long as they are equally likely. A die with nine faces is hard to carve, but a cup with nine slips of paper does the same work.

Multiplying is done with rows of numbers. Begin with the card $s$: a $1$ on peg $1$. For the card $1+s$ write your row, write it once more one peg further to the right, and add. For $1+s+s^2$ write it three times, each time one peg further. For $1-s+s^2$ write it three times too, but subtract the middle row. Here are two ways of sharing, worked out for you:

| Cards of die 1, besides $s$ | Its tickets, from peg 1 on | What it is |
|---|---|---|
| $1+s$ | 1, 1 | A die with the faces $1$ and $2$ |
| $1+s$, and twice $1-s+s^2$ | 1, −1, 1, 1, −1, 1 | No die: the face $2$ would stand there $-1$ times, and the face $5$ too |

In the first line all the other cards belong to die 2. Its tickets are $1,1,2,2,3,3,2,2,1,1$ on the pegs $1$ to $10$. These are $18$ faces, and $2\cdot18=36$ pairs, as many as with usual dice. The sum $7$ comes from $1+6$ in three ways and from $2+5$ in three ways, and that makes six, as it should.

Now it is your turn. Can one of the dice have exactly four faces? And how many different pairs of dice are there altogether, if each die has at least two faces? Guess a number first, and write it down.

::: {.play #factor-cards}
![Figure 2. The first line of the table: die 1 has the faces 1 and 2, and die 2 has 18 faces.](figs/02-en.svg)

On paper: the value of a card at $s=1$ tells how many times more faces it brings. For $1+s$ it is $2$, for $1+s+s^2$ it is $3$, and for $1-s+s^2$ it is $1$. So first choose the numbers of faces, then try the cards $1-s+s^2$ in each place, and see if a minus is left. The two dice of a pair can change places, and this counts as the same pair.
:::

When you have a pair, write the faces of each die on slips and put them into the two cups. Then draw one slip from each cup, add, and put them back. Nobody who hears only the sums can tell your cups from two usual dice.

### Second experiment: twenty families of beans

You need two coins, a bag of beans and a patient evening. One bean is the first person of a family book. Toss two coins for it. Two heads mean that it has no child with the name, two tails mean one, and one of each means two. This is the table $\frac14$, $\frac14$, $\frac12$ of the Quinces from tale 9.3. Lay as many beans on the next page, and toss for each of them.

Go on until a page is empty, or until a page has more than ten beans. Then you may stop: a family with $11$ names dies out only with the chance $\left(\frac12\right)^{11}$, less than one in two thousand. Do this for twenty families. Before you begin, guess on how many books you will tie a ribbon.

The second column of the table comes from the staircase of tale 9.3, multiplied by $20$. The third column is one evening.

| Pages after the first | Ended families, by calculation | One evening |
|---:|---:|---:|
| 1 | 5.0 | 5 |
| 2 | 6.9 | 7 |
| 3 | 7.9 | 8 |
| 4 | 8.5 | 10 |
| 5 | 9.0 | 10 |
| 6 | 9.2 | 11 |
| in the end | 10 | 11 |

(On this page a machine tossed the coins, with random numbers. It played eleven such evenings, and the table shows one of them. In the others the last number lay between $5$ and $15$, so do not be surprised by yours.)

![Figure 3. The twenty families of that evening. Each row is a book, each square a page with its number of names, and a black square is an empty page.](figs/03-en.svg)

The figure shows why the danger is nearly over after a few pages. Families that end mostly end early, while they are small. The others have grown, and their pages are full.

Then the archivist asked for another family. *The chance that its name ends shall be exactly one third. Which table must it have?* You can choose the chance of no child and the chance of two children, and the rest is the chance of one child. Guess first what matters more for this: many people with one child, or few?

::: {.play #family-curve}
![Figure 4. The curve of the Quinces, the line, and the staircase to the first meeting.](figs/04-en.svg)

On paper: choose a table and calculate $G(s)$ at $s=\frac13$. If the result is $\frac13$ again, the curve meets the line there. If you use only steps of $0.05$, there are exactly five such tables. Find two, and compare them.
:::

### Third experiment: a calculator as a wardrobe

You need a calculator that shows twelve digits, and somebody who likes to keep a secret.

At $s=100$ the hanger $1+s$ of a coin, without its factor $\frac12$, is $101$. Its powers count the ways of several coins:

| Coins | Type | Display | Two digits for each peg |
|---:|---|---:|---|
| 2 | $101\cdot101$ | 10 201 | 1, 2, 1 |
| 3 | $101\cdot101\cdot101$ | 1 030 301 | 1, 3, 3, 1 |
| 4 | $101\cdot101\cdot101\cdot101$ | 104 060 401 | 1, 4, 6, 4, 1 |

![Figure 5. The display for four coins is a rail with five pegs, and each peg has two places. A 0 in front is not shown, so the first peg has 1 and not 01.](figs/05-en.svg)

Why $101$ and not $11$? For four coins $11$ would do, since $11^4=14{,}641$. Try $11^5$. What went wrong there, and what are the right numbers for five coins?

The second half is a trick for two. You put three slips with the numbers $1,1,2$ into a cup. Your friend puts four slips into a second cup, with numbers from $1$ to $4$, and does not show them. One can form $3\cdot4=12$ pairs, one slip from each cup. Your friend tells you only how often each sum comes among them:

| Sum | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Pairs | 2 | 5 | 2 | 2 | 1 |

Write the numbers of pairs as digits, from the sum $6$ down to the sum $2$: $12252$. Write your own cup in the same way, from the $2$ down to the $1$. You have one slip with $2$ and two with $1$, and that gives $12$. What is in the other cup? The hanger of the sum is a product, so one single division tells you.

Why do the places fit, although the slips begin at $1$ and the sums at $2$? The last digit of each cup belongs to the $1$, and the last digit of the sums belongs to $1+1$. One place further to the left means one more, for the slips and for the sums. In a written multiplication the places add up, as the slips do. The trick works as long as no number in the table is greater than $9$. For greater numbers, give each peg two places.

## Puzzles

1. Oliver wants to load two dice so that each sum from $2$ to $12$ has the same chance $\frac1{11}$. Each die may have its own six chances. Why does he never get there? (Look at the sums $2$, $12$ and $7$.)
2. A count $X$ has the hanger $G(s)$. What are the hangers of $2X$ and of $X+3$?
3. Put $s=-1$ into a hanger. Which tickets get a minus? Use this to find the chance of an even number of umbrellas from $0.2$, $0.4$, $0.1$, $0.3$, and the chance that $100$ fair coins show an even number of heads.
4. A usual die says how many coins one tosses. What is the hanger of the number of heads? How likely is it that there is no head?
5. In a family each person has no child with the chance $0.1$ and one child with the chance $0.9$, and never two. Does the name end for sure? How likely is it that there is still a name ten pages after the first?
6. A law has $M(t)=\frac12e^{-t}+\frac14+\frac14e^{2t}$. Which values does it have, and with which chances? What are the mean and the variance?
7. The error of a scale has $M(t)=e^{2t^2}$. Which law is it? Four such errors are independent and are added. Which law does the sum have?
8. Only $20$ letters come one evening. Bound the chance of $15$ or more times "probably" with $s=3$, and compare with the promise of chapter 4. Why is this chance so much larger than for $75$ of $100$, although it is three quarters both times?

::: {.answers}
**Answers.**

1. Let $a$ and $b$ be the chances of a $1$ on the two dice, and $c$ and $d$ the chances of a $6$. The sums $2$ and $12$ demand $ab=\frac1{11}$ and $cd=\frac1{11}$. The sum $7$ contains the pairs $1+6$ and $6+1$ with the chances $ad$ and $cb$. The product of these two numbers is $ab\cdot cd=\frac1{121}$, and two positive numbers with this product have at least the sum $\frac2{11}$. So the $7$ comes at least twice as often as he wants.
2. The value $2k$ hangs on the peg with $s^{2k}$, so $2X$ has the hanger $G(s^2)$. For $X+3$ all tickets move three pegs to the right, and the hanger is $s^3G(s)$.
3. The odd pegs get a minus. So $G(-1)$ is the chance of "even" minus the chance of "odd". Both together are $1$, and the chance of "even" is $\frac{1+G(-1)}2$. For the umbrellas $G(-1)=0.2-0.4+0.1-0.3=-0.4$, which gives $0.3$, and that is $0.2+0.1$. For the coins $G(-1)=\left(\frac{1-1}2\right)^{100}=0$, so the chance is exactly $\frac12$.
4. With $k$ coins the hanger is $\left(\frac{1+s}2\right)^k$, and each $k$ from $1$ to $6$ has the chance $\frac16$. That is the hanger of the die with $\frac{1+s}2$ in the place of $s$, a function in a function as in tale 9.3. At $s=0$ it is $\frac16\left(\frac12+\frac14+\dots+\frac1{64}\right)=\frac16\cdot\frac{63}{64}\approx0.16$.
5. Yes. Such a family always has one name or none. The chance that there is still a name after ten pages is $0.9^{10}\approx0.35$, and after fifty pages it is about $0.005$. It goes to $0$. The mean $0.9$ is less than $1$, so this agrees with tale 9.3.
6. The exponents show the values: $-1$ with $\frac12$, $0$ with $\frac14$ and $2$ with $\frac14$. The mean is $-\frac12+\frac24=0$. The mean of the squares is $\frac12+\frac44=1.5$, and this is the variance, because the mean is $0$.
7. The normal law with the mean $0$ and the variance $1$ has $e^{t^2/2}$. If all values become twice as large, $t$ becomes $2t$, and we get $e^{4t^2/2}=e^{2t^2}$. So the error is normal with the variance $4$. Four factors give $e^{8t^2}=e^{16t^2/2}$, a normal law with the variance $16$, so with the standard deviation $4$.
8. $\frac{2^{20}}{3^{15}}\approx0.073$. The promise is $\frac5{25}=0.2$, and the exact chance is about $0.021$. In the bound each letter brings the factor $0.877$. Twenty such factors make $0.073$, and a hundred make $0.0000021$.

*The four faces.* Yes, a die can have four faces if it gets both cards $1+s$. The other die then has nine. There are three such pairs: $1,2,2,3$ with $1,3,3,5,5,5,7,7,9$, then $1,2,4,5$ with $1,2,3,3,4,5,5,6,7$, and $1,4,4,7$ with $1,2,2,3,3,3,4,4,5$.

*All pairs.* There are nine: these three, and two each with $2$ and $18$ faces, with $3$ and $12$, and with $6$ and $6$. The small dice are $1,2$ and $1,4$, then $1,2,3$ and $1,3,5$, and the pairs with six faces are the usual ones and the ones from the cupboard. (If one also allows a die on which only a $1$ stands, there is a tenth pair.)

*The family with one third.* The chances of no child and of two children are $0.05$ and $0.15$, or $0.1$ and $0.3$, $0.15$ and $0.45$, $0.2$ and $0.6$, $0.25$ and $0.75$. Each time the second is three times the first. For all tables with at most two children the name ends with the chance "no child" divided by the chance "two children". If this is not less than $1$, or if nobody can have two children, the name ends for sure. The chance of one child does not matter, as long as it is less than $1$: with one child the question is only passed on to the next page.

*The calculator.* $11^5=161{,}051$, because two of the numbers for five coins are $10$, and a $10$ does not fit on one place. The right numbers stand in $101^5=10{,}510{,}100{,}501$: $1,5,10,10,5,1$. The hidden cup is $12252:12=1021$, so it holds $4$, $2$, $2$ and $1$.
:::

## The notebook of the chapter

Towards midnight the baker coughed. One heap of his cards was a die with four faces, and the other a die with nine. Oliver said that a die has six faces. The baker said that in a bakery one counts slices. He cut the loaf into nine equal slices, wrote the numbers on them with a clove, and put them into a basket. For the four faces he used four rolls.

Then he moved a few cards, and there were six faces on each die. He moved one more card and read out $1,2,2,3,3,4$. Oliver let his arms sink, and behind him one could read the same numbers on the plate.

Meanwhile Alice had written the whole chapter on one page:

| Tale | The question | What one writes down | What becomes easy | Take care |
|---|---|---|---|---|
| The hanger | Where can a whole table hang? | $G(s)=p_0+p_1s+p_2s^2+\dots$ | The slope at $1$ is the mean | Only for the values $0,1,2,\dots$ |
| The dial | How often does each sum come? | $G_X(s)\cdot G_Y(s)$ | A sum is one product | The terms must be independent |
| The family book | Will the name end? | $q=G(q)$ | The first solution from $0$ on is the chance | A mean above $1$ does not by itself make a name safe |
| The bell | What about values without steps? | $M(t)=\mathbb E[e^{tX}]$ | The slopes at $0$ are the means of the powers | It can be infinite |
| The odd dice | Does the same curve mean the same law? | $M_X=M_Y$ in a piece around $0$ | One recognizes the law of a sum | The sum does not fix its terms |
| The ink pad | So far out, how rare is it? | $\dfrac{G(s)}{s^a}$ | Far values are bounded without adding | It says "at most", not "exactly" |

Under the table she wrote what the six tales have in common. First one packs all the chances into one function, and nothing is lost. After that, a long piece of work with the table becomes a short one with the function: a sum becomes a product, and a mean becomes a slope.

::: {.verse}
**Nine Slices**

| The baker cut his loaf in nine
| And wrote on every slice.
| He set four rolls beside, in line,
| And said that these were dice.
|
| We drew, and added what we drew,
| And wrote the total down.
| And what came out was nothing new:
| The usual sums in town.
|
| At twelve o'clock we looked for Three
| And found a crumb instead.
| The baker had it with his tea.
| A die is also bread.
:::

## The next door

It was past midnight when they locked the archive. The way home goes over the river, and at the landing stage stood Arthur. He lives over the café in Clock Square, and when he goes out, a coin decides which way he takes. The ferry was his for this night. He held a lantern in one hand, and with the other he tossed.

Heads was upstream and tails was downstream. Oliver counted, since he could not help it. After ten tosses there were seven heads, a share of $0.7$. After twenty there were eleven, a share of $0.55$.

"And how long do you go on?" asked Alice.

"The coin has not said anything about stopping," said Arthur.

![Figure 6. Arthur at the landing stage, with the lantern and the coin.](figs/06-en.svg)

Alice thought of the hanger on the curtain rail. With it one can bound how far the number of heads goes, for ten tosses, for a hundred or for a thousand. But this was a night with no last toss. What happens to the mean if one never stops?
