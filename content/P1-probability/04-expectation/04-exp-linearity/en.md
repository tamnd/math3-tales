---
title: Fifty Hats
form: 2
quote: "Everybody went home with a hat. I do not see what there is to complain about."
by: "The cloakroom boy"
---

The boy at the cloakroom of the garden party had a good heart, and that was the trouble. A guest came, bowed and said "My hat, please", and the boy at once took a hat from the heap and handed it over with a smile. Whose hat it was, he did not ask. A guest with a hat is happier than a guest without one, he thought, and there were as many hats as guests, so in the end all would be happy.

The hostess had seen this coming. To save the mood of the party, she had promised a prize: 1 penny for each guest who leaves under his or her own hat. She did not like to pay an amount that she did not know. So she asked Mr Edmund, who was a guest too, to pay the prizes for her and to take one fixed price now, before the first guest left.

Before a price there must be a model. There are 50 guests and 50 hats, and each guest gets one hat. The boy mixes the heap and does not look, so we assume that **all orders in which the hats can come back have the same weight.** The number of guests under their own hat may be 0 or 50 or nearly anything between. What is its mean?

Oliver said 5, because one in ten sounded fair to him. He added that with 500 guests it would be 50.

![Figure 1. The boy, the heap, and guests who have already been made happy.](figs/01-en.svg)

## Mr Edmund asks for paper

Mr Edmund did what he always does. He began a table of all cases. The first guest can get any of 50 hats, the second any of the 49 that are left, the third any of 48, and so on. So the table has $50\cdot49\cdot48\cdots2\cdot1$ rows. This number has 65 digits. Mr Edmund wrote to his office for more paper, and as he had no confidence in the post, he wrote twice.

While he waited, Alice made the party smaller. Three guests, for example she, Oliver and Professor Abel. For three hats there are only $3\cdot2\cdot1=6$ orders, and all of them fit on a paper napkin. In the table a 1 means "own hat" and a 0 means "another one's hat".

| Case | Alice | Oliver | Abel | Right hats |
|---|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 3 |
| 2 | 1 | 0 | 0 | 1 |
| 3 | 0 | 1 | 0 | 1 |
| 4 | 0 | 0 | 1 | 1 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |

![Figure 2. The six cases. Each guest has a colour, and a hat with the same colour is the own hat.](figs/02-en.svg)

The six cases weigh the same, so the mean is $\frac{3+1+1+1+0+0}6=1$. With four guests there are 24 cases, and one can still write them all down, if the tea stays warm:

| Right hats among 4 guests | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Cases | 9 | 8 | 6 | 0 | 1 |

The mean is

$$\frac{1\cdot4+6\cdot2+8\cdot1+9\cdot0}{24}=\frac{24}{24}=1$$

Again 1! Four guests bring no more right hats than three. This cannot be an accident. But the last column of the first table reads 3, 1, 1, 1, 0, 0, and in these numbers nobody sees a reason.

## The other way round

Then Alice turned the napkin by a quarter, and the thing was solved.

The total of all ones in the table is 6. She had counted it case by case, that is, along the rows. One can count it guest by guest as well, down the columns. It is the same heap of ones, so the total must be the same. But now every step is easy. Alice's column has two ones among six cases. Oliver's column has two. Abel's column has two. No guest is preferred to another, and so the columns *must* look alike.

![Figure 3. The same six ones, counted along the rows and down the columns. The rows are all different, and the columns are all alike.](figs/03-en.svg)

And a column can be filled in without any table. Take one guest among 50. To this guest comes one of 50 hats, all with the same chance, and one of them is the right one. So the chance is $\frac1{50}$. A number that is 1 if a thing happens and 0 if it does not is called an **indicator**. Its mean is the chance of the thing, as we saw in 4.1, and here that is $\frac1{50}$. Now add the 50 guests:

$$\underbrace{\tfrac1{50}+\tfrac1{50}+\cdots+\tfrac1{50}}_{50\text{ guests}}=1$$

One penny. For three guests it is $3\cdot\frac13$, for five hundred guests it is $500\cdot\frac1{500}$. There are more guests who can be lucky, but there are also more wrong hats for each, and the two make up for each other exactly. Mr Edmund had his price, long before the paper arrived. It never did arrive, and he has kept the receipt.

::: {.verse}
**The Good-Hearted Boy**

| He bowed, and he gave them whatever he took,
| And whose hat it was, he did not even look.
| With three at the party, or fifty, or more,
| How many went home in the hat that they wore?
|
| Don't list all the ways that the hats could be spread.
| Ask only one guest for the hat on his head.
| His share is a slice, and if all are the same,
| The slices make one, whatever hats came.
:::

## "But they depend on each other!"

Oliver found something. "If 49 guests have their own hats," he said, "then the last one has his own hat too. There is no other hat left. So the hats have to do with each other, and you may not treat them one by one!"

The first half is right. It is not possible that exactly 49 of 50 hats are right. The guests **depend** on each other: if you know something about one, you know something about the others. But the second half is wrong, and it is worth looking closely at the reason.

Look at one case, say case 1. In this case the number of right hats is $1+1+1$. In case 2 it is $1+0+0$. In every single case the total is the sum of its parts, for that is what the last column means. Now give each case its weight and add up all cases. Whether one adds first along the rows or first down the columns, the same products are added. Nowhere has anybody asked in *which* rows the ones of Oliver stand. Push them up and down in his column, as you like. The rows and their totals change, but the total of his column stays the same, and so does the grand total.

![Figure 4. In both tables each column has two ones. On the left the ones stand together, on the right they avoid each other. The row totals are different, and the mean is 1 in both.](figs/04-en.svg)

So for two numbers $X$ and $Y$ that belong to the same cases:

$$\mathbb{E}[X+Y]=\mathbb{E}[X]+\mathbb{E}[Y]$$

**The mean of a sum is the sum of the means, whether the parts depend on each other or not.** The one condition is that both means exist. In the same way each row can be doubled, or 3 pennies can be added to it. If the hostess doubles the prize and gives 3 pennies to the boy besides, the price is $2\cdot1+3=5$. And if one policy pays in no case more than another one, its fair price is not higher.

We have seen the reason for tables with finitely many cases. For boards and mixtures we time both numbers with the watches of 4.3. For each watch the tables are finite, and there the rule holds. The two rounded numbers together are a family of watches for the sum, and by 4.3 every such family climbs to the right mean. (That was the step that we took on trust from N6, the volume on measure.)

This is the tool for all questions that begin with "how many". Do not ask how likely 0, 1, 2, 3 are. Give each guest, each coin, each page its own number, 1 or 0, and add the chances. In 100 throws of a coin there are on average $100\cdot\frac12=50$ heads, and for that nobody has to list the ways.

## What the columns do not know

It is tempting now to do the same with everything. But the argument was about sums. Ask for the chance that Alice *and* Oliver both get their own hats, among three guests. Multiplying the two chances gives $\frac13\cdot\frac13=\frac19$. The table shows one such case in six, so it is $\frac16$. For "both" is a product: $1\cdot1=1$, and otherwise 0. A product does ask in which rows the ones stand. So in general the mean of a product is not the product of the means. It is allowed when the two numbers are independent as in tale 2.3, for example the points of two dice that do not touch each other.

The mean also does not say what a usual evening looks like. With three guests nobody has the own hat in 2 cases of 6. With 50 guests the chance of that is about $0.368$. (A machine has calculated it, with the counting rules of D1, the volume on discrete mathematics.) In more than a third of all such evenings Mr Edmund pays nothing.

![Figure 5. The number of right hats for 3, 4 and 50 guests. The bars differ, and the finger always stands at 1.](figs/05-en.svg)

Meanwhile the hostess had thought of something better. Every guest with the own hat should get as many pennies as there are such guests. If 3 have their own hats, each gets 3, and that costs 9. In general, $N$ right hats now cost $N^2$ pennies. Must a new table be made? No. The weights stay as they are, and only the hooks move: the weight at 1 stays at 1, and the weight at 3 goes to 9. For three guests we get

$$\frac{2\cdot0+3\cdot1+1\cdot9}6=2$$

One may always do this: to find the mean of a value that is calculated from $X$, change the values and leave the weights. If two hooks land on the same place, as $-1$ and $1$ do when they are squared, both weights hang there. But do not calculate the new value from the old mean. That would be $1^2=1$, and the price is 2.

![Figure 6. Above, the number of right hats for three guests. Below, the pennies for them. The weights are the same, but one hook has moved, and the balance point moves with it.](figs/06-en.svg)

## The road so far

![Figure 7. The way from the heap of hats to the sum of means.](figs/07-en.svg)

At the end of the party a second box was found under the table, with 50 umbrellas. The hostess wished to insure them for the way home, 1 penny for each broken one. In the wind of that hill each umbrella breaks with the chance $\frac1{10}$. "Then it is 5 pennies," said Alice, "$50\cdot\frac1{10}$, whatever the wind does."

And she was right. If the wind comes in many little puffs, and each umbrella has its own luck, the mean is 5. If one single gust decides for all of them, so that either all 50 break or none, the mean is also 5. Mr Edmund wrote down the 5. Then he looked at the last sentence again, for longer than usual. The fair price is the same. But would you sign both papers equally gladly?

## The mathematical secret

> **Linearity.** Let $X$ and $Y$ be random variables for the same cases, both with a mean (the expected value), and let $a$ and $b$ be fixed numbers. Then
>
> $$\mathbb{E}[aX+bY]=a\,\mathbb{E}[X]+b\,\mathbb{E}[Y]$$
>
> also if $X$ and $Y$ depend on each other. If $X\le Y$ in each case, then $\mathbb{E}[X]\le\mathbb{E}[Y]$.
>
> **Counting.** Let $N$ count how many of $n$ things happen, and let thing number $k$ have the chance $p_k$. Then $N$ is the sum of $n$ indicators, and
>
> $$\mathbb{E}[N]=p_1+p_2+\cdots+p_n$$
>
> **A value calculated from $X$.** Keep the weights and change the values: $\mathbb{E}[g(X)]$ is the sum of $g(x)$ times $\mathbb{P}(X=x)$ over all values $x$, and with a density $f$ it is $\int_{-\infty}^{\infty}g(x)\,f(x)\,dx$. The sum or the integral must be finite with $\lvert g(x)\rvert$ in place of $g(x)$.

The letter $g$ is any function, that is, any instruction that makes one number from another, for example "square it". Another example is $g(x)=\lvert x\rvert$, which makes all signs positive. In the bet of 4.3 the mean was gains minus losses, $2.125-1.625=0.5$. With $\lvert X\rvert$ it is gains plus losses, $2.125+1.625=3.75$. So always $\lvert\mathbb{E}[X]\rvert\le\mathbb{E}[\lvert X\rvert]$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Means are added | The napkin, turned by a quarter | Find a mean without the table of the sum |
| No condition on dependence | Ones that slide up and down in their columns | Hats, cards and umbrellas in one wind |
| "How many" is a sum of ones and zeros | One guest asks about one hat | Every question that begins with "how many" |
| Products are different | One case of six, and not one of nine | Multiply means only if the numbers are independent |
| New values, old weights | One hook moves from 3 to 9 | The mean of a square |

## Think about it

1. Two dice are thrown. Find the mean of the sum of their points without a list of the 36 cases.
2. Ten dice are thrown. How many sixes are there on average? What changes if the ten dice are glued together, so that all always show the same number?
3. There are only two guests. Write down all cases. What is the mean number of right hats, and how often does the number of right hats equal its mean?

::: {.answers}
**Answers.** 1. One die has the mean $\frac{1+2+3+4+5+6}6=3.5$. So the sum has the mean $3.5+3.5=7$. 2. $10\cdot\frac16=\frac53$, a little less than 2. If the dice are glued together, the mean stays the same, but now there are either 10 sixes or none. 3. Either both are right or both are wrong, each with $\frac12$. The mean is $\frac12\cdot2+\frac12\cdot0=1$, and the number of right hats is never 1.
:::

## History notes

**The game of thirteen.** Pierre Rémond de Montmort (1678 to 1719) wrote a book on games of chance, the *Essay d'analyse sur les jeux de hazard* of 1708. One of its games is Treize, French for "thirteen". The dealer turns over cards and calls "one", "two", "three" and so on up to "thirteen". He wins when a card is the one that he has just called. With thirteen different cards this would be our cloakroom. The full pack has four cards of each name, and that makes it harder. Montmort asked for the expected value of the game to the dealer. He discussed the problem in letters with Nicolaus Bernoulli, and the second edition of his book, in 1713, contains the letters and a solution. Leonhard Euler wrote about the same problem in 1743.

*Source: MacTutor, University of St Andrews: "Pierre Rémond de Montmort" and the extra page on the game of Treize.*
