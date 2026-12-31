---
title: How Long Has the Player Enough?
form: 2
quote: "We were thrown. We fell. We have never promised anybody a six."
by: "The two dice, in a written statement"
---

The accuser on Tuesday was the judge himself. He got down from the high chair, went round the table, sat on the low chair and swore to himself that he would tell the truth. The matter was called "The Judge against Two Dice", and with one hand he held his robe together, for it had no button left.

It had happened at the hotel. There is a game there in the evening, and it costs buttons, because one knows how much a button is worth when one has to sew it on. For each throw of two dice the player pays one button. If both dice show a six, he gets all his buttons back, and a breakfast as well. If his buttons run out, he does the washing-up.

The judge had not gone in blindly. He had made a calculation. With one die, he said, it is known that four throws are enough to have a better than even chance of a six. A double six is six times as rare, since it is one case of $36$ and not one of $6$. So one needs six times as many throws, that is $24$. And his robe had exactly twenty-four buttons.

He threw $24$ times. The dice showed everything that dice can show, but never a double six. "After twenty throws it was due," he told the court, "and I threw the last four buttons with full confidence." He wanted the dice to be punished for breaking a promise.

Was it bad luck, or were the dice false? Or was there a mistake in the calculation?

## A coin that remembers nothing

First to the thing that was due. Alice asked for a coin, because a coin has only two sides. She threw it three times. There are eight rows that can come out.

What must one assume? That each throw has the same chances, and that no throw knows anything of the others. Such throws are called **independent trials**. A coin cannot remember anything, so this is a reasonable assumption. Then we may multiply, and with $\frac12$ for each side each row has the weight $\frac12\cdot\frac12\cdot\frac12=\frac18$. Three tails are not less likely than tails, heads, tails. The second row only looks more like chance.

With a bent coin the weights are not equal. Let heads have the chance $\frac13$ and tails $\frac23$. One still multiplies, throw by throw.

| Row | Good coin | Bent coin | How many such rows |
|---|---:|---:|---:|
| three heads | 1/8 | 1/27 | 1 |
| two heads, one tail | 1/8 | 2/27 | 3 |
| one head, two tails | 1/8 | 4/27 | 3 |
| three tails | 1/8 | 8/27 | 1 |

For example, tails, heads, tails has the weight $\frac23\cdot\frac13\cdot\frac23=\frac4{27}$ with the bent coin. In both columns the eight rows together weigh $1$. It works like this for longer rows too. Let heads have the chance $p$. Each head brings a factor $p$ and each tail a factor $1-p$. So a row of $n$ throws with $k$ heads weighs $p^k(1-p)^{n-k}$.

![Figure 1. The eight rows of three throws. The bars are their weights, on the left with a good coin, on the right with a bent one.](figs/01-en.svg)

And now to "due". Four throws of the good coin have shown tails, all four. How likely is a head now? There are two rows of five that begin like this. One ends with a head and one with a tail. Both weigh $\frac1{32}$. The ruler crosses out all other rows, and of the two that are left each has the chance

$$\frac{1/32}{1/32+1/32}=\frac12.$$

![Figure 2. Four tails are behind us. Two rows are left, and they weigh the same.](figs/02-en.svg)

So nothing is due. One feels that a head must come because a row of five tails is rare. It is rare: one of $32$. But four of the five are already paid for. Before the first throw one could be surprised by five tails. After the fourth there is only one throw left to be surprised by.

And with the bent coin? After four tails the two rows weigh $\left(\frac23\right)^4\cdot\frac13=\frac{16}{243}$ and $\left(\frac23\right)^4\cdot\frac23=\frac{32}{243}$. Divided by their sum $\frac{48}{243}$ this gives $\frac13$ for heads and $\frac23$ for tails, as at the first throw. The weight of the past, $\left(\frac23\right)^4$, stands in both rows, and the division takes it away. It is the same with dice.

::: {.verse}
**The Fifth Throw**

| The coin fell tails, and tails again,
|     And tails, and tails once more.
| It lies there on the judge's desk
|     And has not counted four.
|
| It keeps no book, it makes no vow,
|     It owes no debt to you.
| The next time there will be, as now,
|     Two sides, and only two.
:::

After twenty throws without a double six the judge had for the next one the chance $\frac1{36}$. He had had the same chance at the beginning, only with more buttons.

## Waiting for the first time

If a player never runs out of buttons, when does his first success come? It comes at throw $3$, for example, if the first two fail and the third succeeds. So one multiplies two failures and one success. In general, if the success has the chance $p$,

$$\mathbb P(\text{first success at throw }n)=(1-p)^{n-1}\,p.$$

| First success at throw | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Heads, p = 1/2 | 1/2 | 1/4 | 1/8 | 1/16 |
| Double six, p = 1/36 | 0.0278 | 0.0270 | 0.0263 | 0.0255 |

Each number is smaller than the one before, because one more failure must come first. So for the first double six the likeliest single throw is the very first one, although this has only the chance $\frac1{36}$.

Can it happen that success never comes? One can write down a row of nothing but tails. But "never" is less likely than "not in the first ten throws", and that is $\frac1{1024}$. It is less likely than "not in the first hundred", and so on. The chances $(1-p)^n$ fall below every number that you can name, so only $0$ is left for "never". The chance $0$ does not mean that a row of nothing but tails cannot be thought of. Chapter 1 has met such events. It means that no positive weight, however small, is left for it.

![Figure 3. The chance 1 is handed out. The first throw takes a half, the second a quarter, and what is left melts away.](figs/03-en.svg)

One thing here we take on trust. We speak of rows without an end, and there is no list of equal cases for them. One can prove that there is exactly one way to give them chances so that every beginning has the weight from above. The proof is in the volume N6.

## Twenty-four buttons

Now to the calculation of the judge. At least one double six in $24$ throws can happen in very many ways: at the first throw, at the seventh, twice, three times. Nobody wants to add them up. But the opposite is one single pattern: all $24$ throws fail. A throw fails with $\frac{35}{36}$, and the trials are independent:

$$1-\left(\frac{35}{36}\right)^{24}\approx1-0.509=0.491.$$

A little less than one half! The same sum for one die and four throws gives $1-\left(\frac56\right)^4=\frac{671}{1296}\approx0.518$. This part the judge had known correctly.

| Buttons | At least one double six | None |
|---:|---:|---:|
| 6 | 0.156 | 0.844 |
| 24 | 0.491 | 0.509 |
| 25 | 0.506 | 0.494 |
| 36 | 0.637 | 0.363 |
| 100 | 0.940 | 0.060 |

With $25$ buttons he would have had the better half of the chances. His robe was short of one button before the evening began.

![Figure 4. The chance of at least one double six grows with each button. It passes the half between 24 and 25.](figs/04-en.svg)

But why is "six times as rare, so six times as many throws" wrong? Compare one throw of one die with six throws of two dice. The one die shows a six with the chance $\frac16\approx0.167$. The six throws have $\frac1{36}$ each, and six times $\frac1{36}$ is $\frac16$ as well. But chances may only be added if the events exclude each other, and here a double six can come twice in the same six throws. Such an evening would be counted double. The true chance is only $1-\left(\frac{35}{36}\right)^6\approx0.156$. So six throws of two dice are a little worse than one throw of one die. The $24$ throws are four such groups against four throws of one die, and the loss is enough to bring $0.518$ down to $0.491$.

::: {.verse}
**Count the Losers**

| To win one time, or two, or four
|     Is much too much to add.
| So multiply, and nothing more,
|     The throws that all go bad.
|
| Take that from one. What stays behind
|     Is what you want to know:
| The chance that somewhere you will find
|     A winner in the row.
:::

Here is also the answer to a hope that many players have. Thirty-six throws, one chance in thirty-six, so it must come once? In $36$ throws there is no double six with the chance $0.363$, more than one time in three. No number of buttons makes it certain.

## Were the dice false?

There was still the accusation. Now the court could ask a proper question: how surprising is it that good dice show no double six in $24$ throws? It happens with the chance $0.509$. More than half of all judges would go home without buttons. That is no evidence against anybody.

| Throws without a double six | Chance with good dice | What one should think |
|---:|---:|---|
| 24 | 0.509 | an ordinary evening |
| 100 | 0.060 | a bad week |
| 200 | 0.0036 | let me see the dice |

![Figure 5. How often good dice fail so long. After 200 failures it is time to look at the dice.](figs/05-en.svg)

Take care with the $0.0036$. It is the chance of the failures, given good dice. It is not the chance that the dice are good, given the failures. For that one would also have to know how common false dice are, as one had to know the number of yellow cabs. But after $200$ failures one can doubt what we put into the calculation. The $\frac1{36}$ was an assumption. Perhaps one die has two fives and no six. Then the next throw has the chance $0$. If the dice are good, it has $\frac1{36}$ as always. In neither case is a double six due, and in neither case should one bet more.

## The road so far

![Figure 6. From three throws of a coin to a robe without buttons.](figs/06-en.svg)

The judge went back to the high chair and considered what the accuser had said. The two dice were let off. The accuser was sentenced to wash up, and he accepted the sentence, although he found the judge a little strict. The hotel gave him back his buttons against twenty-four clean pots, and the tailor sewed on a twenty-fifth one, on the inside, where nobody sees it.

The clerk held the file and did not know where to put it. A closed matter goes to the cellar. But the judge had looked at the dice so thoughtfully. Would he play again? And how could one ever know about a thing that it will not happen again, in all the evenings that are still to come?

## The mathematical secret

> **Independent trials:** one trial is repeated, each time with the same chances, and all the throws are independent. If the success has the chance $p$, then a given row of $n$ throws with $k$ successes has the chance $p^k(1-p)^{n-k}$.
>
> **No memory:** whatever the first $n$ throws have shown, the next one succeeds with the chance $p$.
>
> **The first success** comes at throw $n$ with the chance $(1-p)^{n-1}p$. If $p>0$, all these chances have the sum $1$, and "never" has the chance $0$.
>
> **At least one success** in $n$ throws has the chance $1-(1-p)^n$.

Read $p^k$ as "$k$ factors $p$, one for each success", and $(1-p)^{n-k}$ in the same way for the failures. The rules belong to the assumption. If the throws influence each other, or if $p$ changes on the way, one may not use them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Weight of a row | Eight rows of coins | Rows of independent trials |
| No memory | Four tails, and two rows are left | Bet no more because something is "due" |
| First success | A cake of which each throw eats a part | How long one waits |
| At least one | Count the losers and take them from 1 | The robe with 24 buttons |
| Doubt the dice | 200 failures | When a model is no longer to be believed |

## Think about it

1. A good coin is thrown. With what chance does the first head come exactly at throw $4$? Which row is it?
2. One die is thrown until a six comes. With what chance does one need more than six throws?
3. Alice and Oliver throw a good coin in turn, Alice first. Whoever has a head first wins. Is that fair?

::: {.answers}
**Answers.** 1. Only the row tails, tails, tails, heads. It weighs $\left(\frac12\right)^4=\frac1{16}$. 2. More than six throws means that the first six fail: $\left(\frac56\right)^6\approx0.335$, so about one time in three. 3. No. Alice wins if the first head comes at throw $1$, $3$, $5$ and so on, with $\frac12+\frac18+\frac1{32}+\cdots$. Oliver wins with $\frac14+\frac1{16}+\frac1{64}+\cdots$. Each part of this sum is half of Alice's part, so his chance is half of hers. Together they have $1$, so Alice has $\frac23$ and Oliver $\frac13$.
:::

## History notes

**A great scandal.** The mistake of the judge was made by a clever player long before him. In the summer of 1654 Blaise Pascal wrote to Pierre de Fermat about a certain M. de Méré. He had found that with one die it is an advantage to undertake a six in four throws, "as 671 is to 625". Yet to undertake a double six in 24 throws is a disadvantage, although $24$ is to $36$ as $4$ is to $6$. "This is what was his great scandal", Pascal writes. The man said that the theorems were not consistent, and that arithmetic was "demented". Fermat, Pascal added, would easily see the reason.

*Source: "Fermat and Pascal on Probability", the letters in English, University of York, Department of Mathematics.*

**Do coins remember where they started?** František Bartoš and many helpers threw coins of $46$ currencies $350{,}757$ times by hand and wrote down each result. Heads came in $0.500$ of all throws. But the coin landed a little more often on the side that had been up before the throw, in $0.508$ of the cases. A physical model of the wobble in the air had predicted something like this. If one does not look before the throw which side is up, one notices nothing.

*Source: F. Bartoš and others, "Fair coins tend to land on the same side they started: Evidence from 350,757 flips", arXiv:2310.04153.*
