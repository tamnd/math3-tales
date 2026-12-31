---
title: Sunday in the Drying Loft
form: 2
quote: "Found in a trouser pocket and washed with the trousers: two dice. They have nothing more to say."
by: "Lost property book of the wash-house"
---

The dice came out of the wash without a single spot.

They belong to the landlord of the inn on the other side of the canal. He had forgotten them in his trousers, and on Saturday the trousers were washed. Every evening he plays a game in which only the sum of the two dice counts, and at six o'clock on Sunday he would come and fetch them. The laundress was sleeping late. In the loft there were paper strips, a pot of black paint, an old hat and a whole day of time.

"I have already painted one," said Oliver. "I just didn't look at an old one first." On the six faces of his die stood $1$, $2$, $2$, $3$, $3$ and $4$, and the paint was dry.

They worked in the loft until the landlord knocked. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: two strips of paper

You need two strips of paper and a pencil. Draw three boxes of the same size on each strip. Write $3$, $1$, $2$ into the boxes of the first strip. That is a line with the pegs $0$, $1$ and $2$, counted from the left. The second line has the cards $2$, $1$, $1$. Write it on the second strip, but turned round: $1$, $1$, $2$. Now its peg $0$ is on the right.

1. Lay the second strip below the first, so far to the left that only its last box lies under the first box of the first strip.
2. Multiply the numbers that lie one above the other, and add the products. Write down the sum.
3. Push the lower strip one box to the right and do the same again. After five steps the strips have passed each other.

![Figure 1. The five steps of the two strips. In each step, multiply along the marked columns and add.](figs/01-en.svg)

Find the five sums before you read on. Then write them side by side, the last one first. Take a new sheet of paper and work out $213\cdot112$ as you learned it at school.

| Step | Products | Sum |
|---:|---|---:|
| 1 | $3\cdot2$ | 6 |
| 2 | $3\cdot1+1\cdot2$ | 5 |
| 3 | $3\cdot1+1\cdot1+2\cdot2$ | 8 |
| 4 | $1\cdot1+2\cdot1$ | 3 |
| 5 | $2\cdot1$ | 2 |

The last sum first, that is $2$, $3$, $8$, $5$, $6$. And $213\cdot112=23\,856$. Oliver looked under the strips to see who had told them.

The reason is on the first strip. The number $213$ is three ones, one ten and two hundreds. It is the line $3+x+2x^2$ at $x=10$, and $112$ is the line $2+x+x^2$ at $x=10$. The strips make the product of the two lines, and at $x=10$ this has the value of the product of the two numbers. Nothing can tear here, because the lines come to an end. Whoever has learned long multiplication at school has multiplied lines ever since without knowing it.

One thing the school adds. A card may be larger than $9$, but a digit may not. Take $14\cdot27$. The lines are $4+x$ and $7+2x$, and the product has the cards $28$, $15$ and $2$. Ten ones are one ten, so $28$ leaves an $8$ and sends a $2$ to the next peg. There $15+2=17$ leaves a $7$ and sends a $1$. At the end stands $2+1=3$. The answer is $378$.

![Figure 2. The cards of the product for 14 times 27. Each peg keeps the last digit and sends the rest one peg further.](figs/02-en.svg)

### Second experiment: the second die

Now to the landlord. Two dice have $6\cdot6=36$ throws, because each face counts for itself, even if two faces bear the same number. With ordinary dice the sums $2$ to $12$ come up in $1,2,3,4,5,6,5,4,3,2,1$ of them. Oliver's die has the faces $1,2,2,3,3,4$. If one paints the second die in the ordinary way, the sum $4$ comes up in $5$ throws and not in $3$, and the sum $12$ never comes at all. The landlord would notice it on the first evening.

Oliver wanted to scrape off his paint. Alice first wanted to know whether it had to come off. *Can one paint the six faces of the second die so that each sum comes up exactly as often as with two ordinary dice?* Each face gets a whole number from $1$ on, and a number may come more than once. The numbers need not stop at $6$.

First guess whether it can be done. Then try it. If you read on a screen, change the faces with the buttons. If you read on paper, there is a way below the picture that needs no luck.

::: {.play #second-die}
![Figure 3. Oliver's die and the empty die. The outlines show in how many of the 36 throws each sum has to come up.](figs/03-en.svg)

On paper: one line has to be divided by another. Oliver's die is the line $x+2x^2+2x^3+x^4$. It has a $0$ on peg $0$, and such a line has no inverse. But we may move it one peg towards the window, and the line of the sums too. The second die stays the same, and Oliver's line now begins with a $1$. So the division works. For the steps one can leave both lines where they are. Let $b_1,b_2,b_3,\dots$ be the cards of the second die: $b_1$ says how many faces have a $1$, and so on. The product must have the cards $1,2,3,4,5,6,5,4,3,2,1$ on the pegs $2$ to $12$. Go from peg to peg, as with the inverse. On peg $2$ there is only $1\cdot b_1$, and this must be $1$. On peg $3$ there is $1\cdot b_2+2\cdot b_1$, and this must be $2$. On peg $4$ there is $1\cdot b_3+2\cdot b_2+2\cdot b_1$, and this must be $3$. From peg $5$ on there are four terms. Go on until six faces are painted, and then test the pegs that are left.
:::

### Third experiment: forty times four slips

Write the numbers $1$ to $4$ on four slips of paper and put them into a hat. Draw them one by one without looking, and lay them in a row on the table. Then count the places from left to right: one, two, three, four. If a slip lies at the place with its own number, it lies right. Write down how many slips lie right, and put all four back. Do this forty times. It goes faster if somebody else keeps the list. If you have enough patience, do the same with thirteen slips.

Guess first. In how many of the forty rounds will no slip lie right? Which number of right slips will never come up? And how many slips lie right in one round on average?

The four hooks of Friday know what to expect. Of the $24$ orders, $9$ have no slip at its own place, $8$ have one, $6$ have two and $1$ has four. For the $8$, choose the right slip in $4$ ways. The other three can all lie wrong in $2$ ways. For the $6$, choose the two right slips in $6$ ways. The other two must then change places. Forty rounds are $\frac{40}{24}$ times as many.

With thirteen slips, no slip lies right in about $\frac1e$ of the rounds. For exactly one there are $13$ slips to choose from and $W_{12}$ orders for the others. Now $\frac{13\cdot W_{12}}{13!}=\frac{W_{12}}{12!}$, and this is again about $\frac1e$.

| Slips that lie right | 0 | 1 | 2 | 3 | 4 or more |
|---|---:|---:|---:|---:|---:|
| Four slips, expected | 15 | 13.3 | 10 | 0 | 1.7 |
| Four slips, one evening | 12 | 15 | 10 | 0 | 3 |
| Thirteen slips, expected | 14.7 | 14.7 | 7.4 | 2.5 | 0.8 |
| Thirteen slips, one evening | 18 | 8 | 10 | 2 | 2 |

(On this page a computer draws the slips, with random numbers. Your evening will have other numbers.)

![Figure 4. Forty rounds with four slips and forty rounds with thirteen. The outlines are what the line expects, and the full bars are one evening. The numbers belong to the full bars.](figs/04-en.svg)

With four slips there are never exactly three that lie right. If three lie at their own places, only one place is free for the fourth, and it is the right one.

Now count all right slips together. On this evening there were $15+2\cdot10+4\cdot3=47$ in the forty rounds with four slips. With thirteen, the two rounds in the last column had four each, and so there were $8+2\cdot10+3\cdot2+4\cdot2=42$. That is a little more than one in a round both times. One can expect exactly one, and it does not matter how many slips are in the hat. Each of the four slips lies right in $6$ of the $24$ orders, because the other three can then lie in $3!=6$ orders. That makes $4\cdot6=24$ right slips in $24$ orders. With $n$ slips there are $n\cdot(n-1)!$ right slips in $n!$ orders, and these two numbers are equal.

## Puzzles

Puzzles 5, 6 and 7 are harder than the others.

1. Multiply $52\cdot34$ with two paper strips. What are the three cards, and what is carried to the next peg?
2. In how many ways can one pay $100$ pence with coins of $1$ and $2$? Which line has the answer on peg $100$?
3. Alice multiplies the line $x+x^2$ by $\frac1{(1-x)^3}=1+3x+6x^2+10x^3+\cdots$. What hangs on the pegs $0$ to $4$, and what do you guess for peg $n$? What does one get by one more division by $1-x$?
4. A line begins with $0$ and $1$. After that, each card is $4$ times the card before it minus $3$ times the one before that. Find the label, split it, and read the card on peg $10$.
5. The fourteen ways to hang four like shirts within one another are to be sorted by the number of shirts that hang directly on the rope. How many ways are there for one, two, three and four such shirts? Which line has the answer for two?
6. The laundress finds two more notes on the lid of the cash box. "Pay with no coin whose value can be divided by $3$." "Never put down the same coin three times." Do these two leave the same number of ways for $6$ pence? And for each bill?
7. Four shirts with names go into a red, a white and a blue basket. In the red one there must be an even number of shirts, and $0$ is even too. How many ways are there?
8. Oliver borrows the handle once more. He hangs up the line with the cards $0,1,2,3,4,\dots$ and sets $x=\frac1{10}$. What does the scale show? His calculator says $0.123456790\ldots$ Where is the $8$?
9. There are dice with four faces and the numbers $1$ to $4$. Oliver has painted one of them with $1,2,2,3$. What has to stand on the second one so that all sums come up as often as with two ordinary dice of this kind?

::: {.answers}
**Answers.**

1. The lines are $2+5x$ and $4+3x$. The cards are $2\cdot4=8$, then $2\cdot3+5\cdot4=26$, then $5\cdot3=15$. The $8$ stays. From $26$ a $6$ stays and a $2$ is carried, and $15+2=17$. So the product is $1768$.
2. The line is $\frac1{(1-x)(1-x^2)}$. One may take from $0$ to $50$ twos and pay the rest in ones, so there are $51$ ways.
3. On the pegs are $0,1,4,9,16$. On peg $1$ there is only the $1$. From peg $2$ on, the card on peg $n$ is the sum of two cards of $\frac1{(1-x)^3}$, those on the pegs $n-2$ and $n-1$: first $1+3$, then $3+6$, then $6+10$. By the formula $\binom{n+2}2$ for the card of $\frac1{(1-x)^3}$ on peg $n$ that is $\frac{n(n-1)}2+\frac{(n+1)n}2=n^2$. One more division by $1-x$ gives the running totals of the squares, $0,1,5,14,30$.
4. If one takes away $4x$ times the line and adds $3x^2$ times the line, only the $1$ on peg $1$ is left. So the label is $\frac{x}{1-4x+3x^2}=\frac{x}{(1-x)(1-3x)}$. For the mixture $A\cdot3^n+B$ the pegs $0$ and $1$ give $A+B=0$ and $3A+B=1$, so $A=\frac12$ and $B=-\frac12$. The card on peg $n$ is $\frac{3^n-1}2$. On peg $10$ that is $29\,524$.
5. There are $5$, $5$, $3$ and $1$ ways, together $14$. A shirt on the rope with all that hangs in it is the line $xC$. Two of them side by side are $x^2C^2$, and on peg $4$ of this hangs the card of $C\cdot C$ from peg $2$, which is $1\cdot2+1\cdot1+2\cdot1=5$.
6. Yes, there are seven ways each. The first note allows $5+1$, $4+2$, $4+1+1$, $2+2+2$, $2+2+1+1$, $2+1+1+1+1$ and six ones. The second allows $6$, $5+1$, $4+2$, $4+1+1$, $3+3$, $3+2+1$ and $2+2+1+1$. It is so for each bill. Under the second note the line of the coin $k$ is $1+x^k+x^{2k}=\frac{1-x^{3k}}{1-x^k}$. The brackets with $3$, $6$, $9$ and so on stand above and below and cancel. The oven has to melt three equal coins into one here.
7. For one basket with an even number of shirts, only every second card of $E$ stays. This is $\frac12(E(x)+E(-x))$, because the cards on the odd pegs cancel. The two other baskets together are $E(2x)$. The product is $\frac12(E(3x)+E(x))$, so there are $\frac{3^4+1}2=41$ ways.
8. The line is $\frac x{(1-x)^2}$. It holds for $x$ between $-1$ and $1$, and at $\frac1{10}$ it is $\frac1{10}:\frac{81}{100}=\frac{10}{81}$. The card on peg $n$ goes to the place $n$ after the point. On peg $10$ hangs a $10$, which does not fit into one place, so it sends a $1$ to the place before it. There stands a $9$. It becomes $10$, leaves a $0$ and sends a $1$ to the $8$. So the $8$ is still there, but it has become the $9$ on the calculator.
9. The sums $2$ to $8$ of two ordinary dice of this kind come up in $1,2,3,4,3,2,1$ of the $16$ throws. The painted die is $x+2x^2+x^3$. The division gives $x+2x^3+x^5$. So the second die has the faces $1,3,3,5$.

*The second die of the landlord.* It can be done. Peg $2$ gives $b_1=1$, and then peg $3$ gives $b_2=0$. After that come $b_3=1$, $b_4=1$, $b_5=1$, $b_6=1$, $b_7=0$ and $b_8=1$. So the faces are $1,3,4,5,6,8$, and the pegs $10$, $11$ and $12$ fit too. There is no other way, because on each peg only one new card is unknown.
:::

## The notebook of the chapter

At five o'clock Alice wrote the whole week on one paper strip, and the strip was long enough.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| 1. Two bundles | How many pairs have the size $n$? | A card on each peg, $a_0+a_1x+a_2x^2+\cdots$ | The product: pegs add, cards multiply | Do not multiply peg by peg |
| 2. The stamp | How does an endless line fit on a label? | $(1-x)(1+x+x^2+\cdots)=1$ | $\frac1{1-x}$, and division makes running totals | Card $0$ on peg $0$: no inverse |
| 3. Peg fifty | What hangs far out? | The line minus its moved copies | A fraction, split by its brackets | A bracket that comes twice brings a factor $n+1$ |
| 4. Shirts in shirts | What if a thing is made of two smaller ones? | $C=1+xC^2$ | A square root, and $\frac1{n+1}\binom{2n}n$ | A guess from four numbers can fail at five shirts |
| 5. Pay day | How many payments make $n$ pence? | One factor $\frac1{1-x^k}$ for each coin | Brackets cancel, and two counts are equal | $5+1$ and $1+5$ are one payment |
| 6. Four hooks | What if the things have names? | The cards $\frac{a_n}{n!}$ | The old product also chooses the names | Multiply by $n!$ at the end |
| 7. The handle | May $x$ be a number? | The border $R$ | Inside, the label tells the value | Outside, the line tears |

Under the table she wrote what the seven tales have in common: say how a thing is put together from smaller things, and write the same sentence with lines. "And" is a product. "Or" is a sum, if no thing is of both kinds. Then calculate with the lines, and at the end read one card.

::: {.verse}
**And, Or**

| For "this and that" we multiply,
|     For "this or that" we add,
| But only if no thing slips by
|     That both the bundles had.
|
| If shirts have names, divide each card
|     Before the lines are tied.
| The last step then is not so hard:
|     You read what pegs provide.
:::

At six the landlord came. He threw his dice twenty times on the ironing table and was content with the sums. Only after that did he look at the faces.

"That is from the washing," said the laundress, and gave him his trousers.

## The next door

The ferry does not sail on Sunday evening. But Ada, Ben, Cora and Dirk had come for their Monday shirts, and they wanted to go home to the other side. At the pier lay some small rowing boats. Each boat was like the next, and none had a name or a number.

Who goes with whom? Cora wanted to row with Ada. Ben wanted a boat for himself, because he likes to sing. Dirk said that all four could sit in one boat and save the trouble. They stood on the pier and tried one arrangement after another, while it was getting dark.

"This is Friday's basket," said Oliver. "Four shirts in three baskets, no basket empty, thirty-six ways."

Alice shook her head. Each basket had its own colour, and one could say which was which. Here nobody can say which boat is the first. And how many boats they need, they do not know either.

![Figure 5. Four people with names, and boats that are all alike.](figs/05-en.svg)

The line counted shirts with names. How many ways are there to put people with names into groups?
