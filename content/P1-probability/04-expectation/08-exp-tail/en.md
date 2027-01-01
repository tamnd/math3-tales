---
title: Count the Letters That Are Left
form: 2
quote: "A letter that stays in the bag for five mornings is five letters, if you have to carry it."
by: "The postman, to Mr Edmund"
---

The bag of the postman was large, and most of what lay in it had been there yesterday. Some letters are for people who have gone on a journey, some have an address that nobody can read, and one was for "the lady with the hat". For each letter and each morning in the bag the post pays 1 penny to the man who carries it. Mr Edmund wanted to know how much this is for one letter on average.

He had written down 100 letters and how many mornings each of them was carried:

| Mornings in the bag | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Letters | 30 | 30 | 20 | 10 | 10 |
| Mornings times letters | 30 | 60 | 60 | 40 | 50 |

The last line adds up to 240 pennies, so the mean is $2.4$ mornings. This is correct: it is the rod of 4.1 with five hooks. It had taken him an hour, because he had gone through it letter by letter, and twice.

The postman had taken three minutes. On the first morning, he said, all 100 letters are in the bag. On the second morning 30 are gone, and he carries 70. Then 40, then 20, then 10, and then the bag is empty. He added up: $100+70+40+20+10=240$.

"That is a coincidence," said Mr Edmund.

## The same boxes

It was not. Let Alice draw it. For each letter she puts one small box for each morning that it is carried, all in one row from the left. A letter that is carried 3 mornings has 3 boxes. She draws the long rows at the bottom and the short ones at the top, and there stands a staircase. A hundred rows need much paper, so in Figure 1 each row stands for ten letters that are carried equally long.

![Figure 1. The boxes of the hundred letters. One box in the picture is ten letters on one morning, that is, 10 pennies. On the left the boxes are counted by rows, on the right by columns.](figs/01-en.svg)

Mr Edmund counts along the **rows**: how long is each letter in the bag? The postman counts down the **columns**: how many letters are there this morning? In the first column stands every letter, in the second every letter that is carried on at least 2 mornings, and so on. Each penny is one box, and both count the same boxes. It is the turned napkin from 4.4 once more.

Now divide by 100, and the letters become chances. Let $N$ be the number of mornings of a letter. In the column $n$ are the letters with $N\ge n$. So we have

$$\mathbb{E}[N]=\mathbb{P}(N\ge1)+\mathbb{P}(N\ge2)+\mathbb{P}(N\ge3)+\cdots$$

For the letters this is $1+0.7+0.4+0.2+0.1=2.4$. The mean of a waiting time is the sum of the chances that one is **still waiting**.

Nothing has to be multiplied any more. If there is no last column, because a letter may be carried for any number of mornings, the rule stays true. All boxes are counted with a plus, and we saw in 4.1 that only gains and losses together make trouble when one changes the order. If the columns add up to more than every number, so do the rows, and then the mean is infinite both ways.

## Do not count the evening before

Oliver wanted to be careful. He also added the day 0, because at least 0 mornings is certainly true for each letter. He got

$$1+1+0.7+0.4+0.2+0.1=3.4$$

This is exactly 1 too much. A letter that is carried on 3 mornings has the boxes 1, 2 and 3, and no box 0. **The sum begins with $n=1$.** If you forget it, take a letter that is carried on exactly one morning. The mean must be 1, and $\mathbb{P}(N\ge1)=1$ is already all of it.

::: {.verse}
**Still in the Bag**

| One hundred, then seventy, forty, a score,
| And ten on the last day, and then there's no more.
| The postman counts letters, and adds as he goes:
| The sum is the same that the clerk's paper shows.
|
| The clerk takes a letter and asks for its days,
| The postman takes mornings and counts what still stays.
| The boxes they count are the same for the two,
| And rows give the number that columns give too.
:::

## The gentleman at breakfast

You remember the gentleman in 4.1 who throws a coin at breakfast until the first head appears. The rod went through the wall of the accountant, and we needed a small trick with the missing gap to find the mean 2. How is it now?

When is he still throwing at the throw $n$? When the first $n-1$ throws were all tails, and the chance of that is $\frac12$ taken $n-1$ times. So the columns are

$$1+\tfrac12+\tfrac14+\tfrac18+\cdots=2$$

After the first column 1 is missing to 2, and each new column adds half of what is missing. So the sum comes as near to 2 as we like, and it is 2.

With a die he would throw until the first six. Then the chance to be still throwing becomes $\frac56$ as large with each throw, and the columns are $1$, $\frac56$, $\frac{25}{36}$ and so on. Compare the sum with 6. After the first column 5 is missing. The second column adds $\frac56$, one sixth of that. Now $\frac{25}6$ is missing, and the third column adds $\frac{25}{36}$, again one sixth. So the missing part becomes $\frac56$ as large each time. It shrinks to nothing, and the mean is 6 throws. In the same way, if each throw succeeds with the chance $q$, then each column adds the part $q$ of what is missing to $\frac1q$, and the mean number of throws is $\frac1q$. A thing with a chance of one in fifty lets you wait 50 throws on average.

![Figure 2. The chance that one is still throwing, for the coin and for the die. The columns of the coin have the area 2, and those of the die, without end, the area 6.](figs/02-en.svg)

## A rod without gaps, once more

For the ferry there are no columns, since its delay may be any number between 0 and 60 minutes. But one can stand at the quay and look at the clock. At each moment $x$ there is a chance that the ferry is still missing. The board of 4.2 is a triangle with the length 60 and the area 1. To the right of the moment $x$ lies a smaller triangle of the same shape, with the length $60-x$. At $x=30$ it is half as long and half as high, so its area is $\frac14$. For any $x$ the length and the height are both multiplied by $\frac{60-x}{60}=1-\frac x{60}$, and so the chance is

$$\mathbb{P}(X>x)=\Bigl(1-\frac x{60}\Bigr)^2$$

It begins with 1 and goes down to 0 at 60 minutes. Now make the columns as narrow as you like. The staircase becomes a curve, and the sum becomes the area below it. This area is the mean. We take it on trust here that nothing is lost on the way, and that a curve of this shape has one third of the rectangle around it below it. N1, the volume on calculus, proves both.

$$\int_0^{60}\Bigl(1-\frac x{60}\Bigr)^2dx=\frac{60}3=20$$

There are the 20 minutes again. The rule asks only for the chance that one is still waiting. Here we got it from the board, but it would also do to stand at the quay for many days and count.

![Figure 3. The chance that the ferry is still missing after x minutes. The area under the curve is the mean, 20 minutes, as large as the grey rectangle.](figs/03-en.svg)

## A game that nobody can price

On the last evening a stranger came into the office. He did not want to insure anything. He had a game, and asked for its fair price. A coin is thrown until the first head. If the head comes at the first throw, the player gets 2 pennies, at the second 4, at the third 8, and with each further throw the amount doubles.

Mr Edmund took a new sheet.

| First head at throw | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| The player gets | 2 | 4 | 8 | 16 | 32 |
| Chance | $\frac12$ | $\frac14$ | $\frac18$ | $\frac1{16}$ | $\frac1{32}$ |
| Amount times chance | 1 | 1 | 1 | 1 | 1 |

Every hook adds 1 penny, and there is no last hook. The mean is infinite, as with the hiccups in 4.1. Whatever the player pays, by this table the game is worth more, and so there is no fair price. But would you pay 100 pennies for it? Would you pay 20? In 15 cases of 16 you get at most 16 pennies back.

![Figure 4. In the doubling game each hook pulls with the same strength, 1 penny, and there are hooks without end.](figs/04-en.svg)

Mr Edmund asked about the chest of the stranger. "How much is in it?" The stranger opened it, and there were 1024 pennies. So he can pay for ten throws, because $2^{10}=1024$, and nobody gets more, however long the coin shows tails. The first ten hooks give 1 penny each. One case is left: all ten throws are tails. It has the chance $\frac1{1024}$, and then the stranger pays all that he has, 1024 pennies. That adds $1024\cdot\frac1{1024}=1$ penny more. **The fair price is 11 pennies.** If the chest were a thousand times as large, with $2^{20}$ pennies, the price would be 21.

![Figure 5. Chests with 32, 1024 and 1,048,576 pennies, not drawn to scale. Each doubling of the chest adds only 1 penny to the price.](figs/05-en.svg)

The first table contained amounts that no chest can pay, and only for this reason its mean was infinite.

## The road so far

![Figure 6. The way from the postman's bag to a chest with a bottom.](figs/06-en.svg)

The stranger would not sell his game for 11 pennies. Mr Edmund packed his papers. His ferry was due at nine, so it would come at twenty past nine, on average.

He left the brass rod to Alice and Oliver. The marks had been rubbed off by all the hooks, there was no table with it, and one end was heavier than the other. Oliver shut his eyes and laid it on two fingers, somewhere. Can your fingers find the balance point of such a rod, without looking and without calculating?

## The mathematical secret

> The mean (the expected value) of a random variable that is never below 0 can be found from the chances of "still waiting".
>
> **Whole numbers:** if $N$ has only the values $0,1,2,\ldots$, then
>
> $$\mathbb{E}[N]=\sum_{n=1}^\infty\mathbb{P}(N\ge n)$$
>
> **Boards:** if $X\ge0$ has a thickness, then
>
> $$\mathbb{E}[X]=\int_0^\infty\mathbb{P}(X>x)\,dx$$
>
> **Waiting for the first success:** if each attempt succeeds with the chance $q>0$, whatever the others did, the mean number of attempts is $\dfrac1q$.

The first line says: add the chances that $N$ is at least 1, at least 2, and so on. Both sides may be infinite, and then they are so together. The second line is the area under the curve of "still waiting". Neither rule allows values below 0.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rows and columns | The boxes of the letters | Count the same thing in another way |
| Still waiting | The bag on the morning $n$ | Means without multiplying |
| Begin with 1 | No box for the evening before | Do not be 1 too large |
| $\frac1q$ throws | The gentleman at breakfast | Waiting for the first success |
| The area under the curve | The quay and the clock | The same rule without gaps |
| An infinite mean | A chest without a bottom | Look at the table before the price |

## Think about it

1. Find the mean of a die from the chances of at least 1, at least 2, up to at least 6.
2. Two dice are thrown, and $M$ is the larger number. The chance that both are smaller than $n$ is $\frac{(n-1)^2}{36}$. What is the mean of $M$?
3. In the doubling game the chest holds $2^m$ pennies. What is the fair price?

::: {.answers}
**Answers.** 1. The chances are $\frac66,\frac56,\frac46,\frac36,\frac26,\frac16$. Together they are $\frac{21}6=3.5$. 2. $\mathbb{P}(M\ge n)=1-\frac{(n-1)^2}{36}$. Add this for $n=1$ to $6$ and get $6-\frac{0+1+4+9+16+25}{36}=\frac{161}{36}\approx4.47$. 3. The first $m$ throws give 1 penny each. Then there remains the chance $\frac1{2^m}$ of $2^m$ pennies, that is 1 more. The price is $m+1$ pennies.
:::

## History notes

**The game of St Petersburg.** Nicolaus Bernoulli put the doubling game into a letter to Montmort in 1713. Today it is called the St Petersburg paradox, after the place where Daniel Bernoulli published the best-known answer in 1738: the papers of the academy in St Petersburg. Daniel did not look at the chest but at the player. One more coin is worth much to a poor man and little to a rich one, he assumed, and so the worth of money grows along a curve that becomes flatter and flatter. With this curve, a hill, the mean worth of the game is finite. He used the idea for insurance too.

*Source: MacTutor, University of St Andrews: Daniel Bernoulli; Earliest Known Uses of Some of the Words of Mathematics, entries "St. Petersburg paradox" and "Moral expectation".*
