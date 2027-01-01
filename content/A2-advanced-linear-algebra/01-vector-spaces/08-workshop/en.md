---
title: The Workshop on the Threshold
form: 2
quote: "If it does not open, do not turn harder. It has heard you the first time."
by: "Label on the crank"
---

That night Forsolk fell asleep on his stool. He did it as he does everything, without leaving his place, and so one half of him slept in the passage and the other half in the store. On the counter lay the crank, a box of wheels, three coins and the squared paper. Nobody kept watch except the cat.

## The laboratory

Here are three questions. What comes out stands after the third one, so that nobody reads it by accident.

### 1. The crank that squeaks

The old lock can be set to any number of hours from 5 to 12. The hand starts at 0. With the wheel 5 in the crank, each turn moves the hand by five hours, with the wheel 7 by seven. When the hand stands at 1, the bolt opens. When it comes back to 0 first, it will make the same round for ever. Each turn squeaks, and Forsolk sleeps lightly. So whoever can tell beforehand which wheels are worth a turn does everybody a kindness.

::: {.play #silent-crank}
![](figs/01-en.svg)

**Which of the eleven wheels open the lock with twelve hours?** On the screen, set the hours, choose a wheel, and place your bet. Only then turn the crank.

On paper it goes like this. Draw a circle with the hours from 0 to 11, put a finger on 0 and jump on by five hours at a time. Write down each hour that you touch, until you touch 1 or are back at 0. Do the same with the other wheels. Now look for what the good wheels have in common, and use it to say beforehand which wheels open a lock with nine hours and one with ten.
:::

### 2. The coin under the hand

You need three coins and a friend. Put the coins in a row, the first with heads up and the two others with tails up, and turn your back. In the pictures heads is the side with the cat. Now your friend turns over two coins at once, any two, and does this as often as he likes. He does not tell you which coins, and he does not tell you how often. At last he lays a hand on one of the coins. You turn round, look at the two others, and say what is under his hand.

![Figure 1. The beginning, and the end as you see it when you turn round.](figs/02-en.svg)

What is under the hand in the picture? Can one know it, or can one only guess? And what if your friend is also allowed to turn over a single coin?

### 3. Six dinners

After the quarrel about the card on the nail, the two shifts want to make peace at dinner. They are twenty-five people, and the canteen has five tables with five chairs each. In the end everybody is to have dined at the same table with everybody else, but with nobody twice. Each evening one meets 4 people, and there are 24 others, so it takes six evenings if it can be done at all.

Draw five rows of five dots on squared paper. Each dot is a person. For each evening choose a step, for example "right 1, up 2". Start at any dot and take this step again and again. Whoever leaves the sheet on the right comes in again on the left, and whoever leaves it at the top comes in again at the bottom, just as on a clock with five hours. After five steps you are back, and the five dots on your way dine at one table.

![Figure 2. The evening with the step "right 1, up 2". The five dots on the way from the corner are one table. Whoever goes out at a letter comes in at the same letter.](figs/03-en.svg)

The six evenings have the steps "right 1, up 0", "right 1, up 1" and so on to "right 1, up 4", and at last "right 0, up 1". Draw them with six pencils of different colours, or write down the tables. Then choose two people and look how often they dine together. Choose two others. And what would happen with thirty-six people at six tables, on a sheet with six rows of six dots?

### What came out

**The crank.** The lock with twelve hours opens for four wheels only.

| Hours of the lock | Wheels that open it | Wheels that do not |
|---:|---|---|
| 5 | 1, 2, 3, 4 | none |
| 6 | 1, 5 | 2, 3, 4 |
| 7 | 1, 2, 3, 4, 5, 6 | none |
| 8 | 1, 3, 5, 7 | 2, 4, 6 |
| 9 | 1, 2, 4, 5, 7, 8 | 3, 6 |
| 10 | 1, 3, 7, 9 | 2, 4, 5, 6, 8 |
| 11 | 1 to 10 | none |
| 12 | 1, 5, 7, 11 | 2, 3, 4, 6, 8, 9, 10 |

A wheel opens the lock exactly when no number greater than 1 divides both the wheel and the hours. One half of this is quick. A number that divides both the wheel and the hours divides each hour at which the hand stands, and if it is greater than 1, it does not divide 1. With the wheel 10 and twelve hours this number is 2: the hand only ever stands at even hours.

For the other half, look at an example first. With the wheel 8 and twelve hours the hand stands at 0, 8, 4 and again at 0. The smallest hour except 0 is 4. In steps of 4 one comes from 0 once round the clock to 0, so 4 divides 12. In steps of 4 one also comes from 8 to 0, so 4 divides 8 too.

It is always like this. Turn on and on, and let $d$ be the smallest hour except 0 at which the hand ever stands. If some number of turns leads from 0 to $d$, the same number again leads on to $2d$, and so on. So the hand can go on by steps of $d$, from wherever it stands. Go from 0 in such steps, once round the clock. They must hit the 0 exactly, for if they jumped over it, they would land at an hour that is smaller than $d$. So $d$ divides the number of hours. Now start at the hour where the first turn of the wheel leads, and go on to 0 in steps of $d$. Again they must hit the 0 exactly, and so $d$ divides the wheel too. If only 1 divides both, then $d=1$, and the hand comes to 1.

**The coin.** One can know it each time. At the beginning one coin shows heads. Whoever turns two coins changes the number of heads by 2 or not at all. So it stays odd, however often he does it.

| The two open coins | Under the hand |
|---|---|
| two tails | heads |
| one heads, one tails | tails |
| two heads | heads |

Write 1 for heads and 0 for tails, and calculate on the clock with two hours. To turn over the first two coins is to add $(1,1,0)$, just like a pull at a cord with two lamps. The lists $(1,1,0)$, $(0,1,1)$ and $(1,0,1)$ make a plane, and together with $(0,0,0)$ it has only four points. Your friend begins at $(1,0,0)$ and can only add points of this plane. So he reaches four of the eight settings, and they are the plane shifted by the start: $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ and $(1,1,1)$. Three coins lie there, but the plane has the dimension 2. Two of the coins can lie as they like, and then the third has no choice. With a single coin allowed, all eight settings can be reached, and you can only guess.

**The dinners.** Any two people dine together exactly once.

![Figure 3. The six evenings. Each square is a person, and the number in it is the table.](figs/04-en.svg)

To see why, let one person sit $p$ columns to the right of another and $q$ rows above. If $p=0$, they meet on the evening "right 0, up 1". They meet on no other, because each other step leads to the right, and only after five steps is one back in the same column. If $p$ is not 0, they need an evening "right 1, up $m$" with

$$m\cdot p=q.$$

On the clock with five hours $p$ has an inverse. Multiply by it, and there is one $m$ and only one.

With six tables of six it goes wrong in both ways. Somebody three places to the right of you needs $m\cdot3=0$, and on six hours this holds for $m=0$, $2$ and $4$. You dine with him three times. Somebody two places to the right and one place up needs $m\cdot2=1$. That is the cupboard with the tea, and you never meet. Another seating plan is no help either. It follows from a result of Gaston Tarry that no plan at all brings thirty-six people together in this way, and we take it on trust here.

*Source: J. J. O'Connor and E. F. Robertson, "Gaston Tarry", MacTutor, University of St Andrews.*

## Puzzles

The first ones need no more than a clock. The last two take longer.

1. Solve $3x+6=4$ on the clock with seven hours.
2. Three shelves hold pairs $(x,y)$ of fractions. On the first lie all pairs with $x+y=0$, on the second all with $x+y=1$, on the third all with $xy=0$. Which of them are vector spaces?
3. On which clocks with a prime number of hours is $(3,1)$ a multiple of $(1,2)$?
4. Choose some of the numbers 1, 2, 3, 4, 5, but no two neighbours. Find all choices that cannot be enlarged. Are they equally large? What is different with independent families?
5. On a shelf lie all recipes with powers up to $x^2$ whose value at $x=1$ is 0. Find a basis, and mix $3x^2+4x-7$ from it.
6. A machine takes the setting of three lamps and answers with the setting of two. How many linear machines of this kind are there? How many of them do not care about lamp 1?
7. Take all lists of three numbers from the field with 4 members. How many are there? What is the dimension over the field with 4 members, and what is it over the clock with two hours? How many lines through $\mathbf 0$ are there in each of the two readings?
8. Forty-nine people dine at seven tables of seven. How many evenings do they need, if any two are to meet exactly once? And sixteen people at four tables of four? The number 4 is not a prime.
9. On the lock with twelve hours, each good wheel needs as many turns as it has hours: the wheel 5 needs five turns, the wheel 7 needs seven. Show that the lock with 24 hours behaves in the same way.

::: {.answers}
**Answers.**

1. Take 6 away: $3x=-2=5$. On seven hours $3\cdot5=15=1$, so multiply by 5 and get $x=25=4$. The check: $12+6=18$, two rounds and 4 more.
2. Only the first. It contains $(0,0)$ and all sums and multiples of its pairs, and its dimension is 1, with the basis $(1,-1)$. On the second shelf $(0,0)$ is missing. On the third lie $(1,0)$ and $(0,1)$, but not their sum.
3. Only on five hours. The first number demands the amount 3, and then the second one is $3\cdot2=6$. This is 1 exactly when the number of hours divides 5.
4. They are $\{1,3,5\}$, $\{1,4\}$, $\{2,4\}$ and $\{2,5\}$. So "cannot be enlarged" does not mean "largest". Independent families are better behaved. One that cannot be enlarged is a basis, and all bases of a space are equally large.
5. For example $x-1$ and $x^2-1$. If $a+bx+cx^2$ has the value 0 at 1, then $a=-b-c$, and the recipe is $b(x-1)+c(x^2-1)$. There is no other way, for $b$ and $c$ can be read off. So the dimension is 2, and $3x^2+4x-7=4(x-1)+3(x^2-1)$.
6. The space of these machines has the dimension $3\cdot2=6$, so there are $2^6=64$. A machine is fixed by its answers to three single lamps, and each answer is one of four settings. If the answer to lamp 1 must be $(0,0)$, there remain $4\cdot4=16$.
7. There are $4^3=64$, and the dimension is 3. Over the clock with two hours the field with 4 members has the dimension 2, so the dimension is $3\cdot2=6$, and indeed $2^6=64$. A line has 3 points besides $\mathbf 0$ in the first reading and 1 in the second. This makes $63:3=21$ lines and $63:1=63$ lines.
8. Each evening one meets 6 of 48 others, so there are 8 evenings. It can be done, because 7 is a prime. Sixteen people need $15:3=5$ evenings. The clock with four hours is no help, but the plan only asks for a field. Take the one with 4 members from tale 1.7, and number the columns and the rows with $0,1,w,w+1$. On the evening "right 1, up $w$" each amount of this step leads to a person. So the table of the corner has its people in the columns $0,1,w,w+1$ and there in the rows $0,w,w+1,1$, which are the columns times $w$.
9. Let $w$ be a good wheel for 24 hours. We show that $w\cdot w$ is some full rounds and 1 more, that is, 24 divides $w\cdot w-1=(w-1)(w+1)$. Neither 2 nor 3 divides $w$. So $w-1$ and $w+1$ are two even numbers in a row. One of them can be divided by 4, and their product by 8. Of the three numbers $w-1$, $w$, $w+1$ in a row, one can be divided by 3, and it is not $w$. So 8 and 3 both divide the product, and then 24 does. The hand does not come to 1 earlier, because before it is back at 0 it stands at no hour twice.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| With which numbers can one calculate as at home? | With a field: each number except 0 has an inverse | A clock is a field only if its number of hours is a prime |
| What do lists, recipes and dials have in common? | One can add and scale them by the eight rules | The field belongs to the space |
| When does a basket suit a shelf? | When it is a basis: it reaches each thing in exactly one way | A combination takes only finitely many jars |
| Does each space have a basis? | Yes, by Zorn's lemma | The lemma shows nobody a basis |
| What does the number on the door count? | The members of any basis, $\dim V$ | It counts neither the things on the shelf nor the lamps |
| Can machines lie on a shelf? | Yes, on $\operatorname{Hom}(V,W)$, with the dimension $\dim V\cdot\dim W$ | The product is for finite dimensions |
| What if somebody else calculates? | $\dim_FV=[K:F]\cdot\dim_KV$ | A machine can be linear for one shift and not for the other |

::: {.verse}
**The Sleeper on the Sill**

| He sits asleep upon the sill,
|     Half in the store, half out.
| The numbers on the doors hang still.
|     What are they all about?
|
| They do not count the things in store,
|     The big ones and the small.
| They count the jars, and not one more,
|     You need to mix them all.
|
| The same old shelf is one and two,
|     And either count is right.
| It hangs on who is asking you,
|     The day shift or the night.
:::

## The next door

Early in the morning Alice found the squared paper, full of dinners. She took the evening "right 1, up 2" and thought about it in a new way. Suppose we agree not to see this direction. Then two dots are one and the same thing for us if one gets from the one to the other by steps "right 1, up 2". So a whole table counts as one thing, and from twenty-five dots there remain five things. Alice called each of them by the row in which it meets the first column: 0, 1, 2, 3 or 4.

Can one still calculate with these five things? She wrote each dot as a pair, first its column and then its row, both counted from 0. She took $(1,0)$ from table 3 and $(0,4)$ from table 4. Their sum $(1,4)$ lies on table 2. Then she took two others from the same tables, $(2,2)$ and $(1,1)$. Their sum is another dot, $(3,3)$, but it lies on table 2 as well.

![Figure 4. Each square has the number of its table. Two sums of a dot from table 3 and a dot from table 4, and both end on table 2.](figs/05-en.svg)

And $3+4$ is indeed 2 on the clock with five hours. The sheet had two directions, one of them was no longer to be seen, and what was left looked like a space with one.

By now Forsolk was awake, in both halves. He looked at the five things for a long time and asked where he was to put them, for they were neither dots nor lists. Alice did not know it yet. One number says how large a space is. What is left of it if we agree not to see one of its directions?
