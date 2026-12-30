---
title: The Bill That Changed Its Mind
form: 2
quote: "I never said that I am 0.693. I said that it depends on who reads me first."
by: "The bill of the gate, asked at breakfast"
---

Two people added the same bill all night, and at breakfast they had two totals. It was the bill for the new gate. Dolsemm asks for $1$ coin for each metre that the gate swings out, and she gives $1$ coin back for each metre that it swings in again. She finds this fair. The gate swings out by $1$ metre, in by $\frac12$, out by $\frac13$, in by $\frac14$, and so on, and there is one slip of paper for each swing. The cat Euclid had scattered them all.

"About $0.693$ of a coin," said Alice. "About $0.347$," said Oliver, and he was glad, because he was the one who had to pay. They put their slips side by side. It was the same bill. No slip was missing, none was there twice, and nobody had made a mistake.

![Figure 1. The same slips in two orders. Alice takes a charge and a refund in turn. Oliver takes two refunds after each charge.](figs/01-en.svg)

How can one bill have two honest totals?

## The two rows

Alice had laid the slips in the order of the swings: a charge, a refund, a charge, a refund. Oliver likes refunds. He took the first charge that was left, then the first two refunds, and then he began again:

$$1-\frac12-\frac14+\frac13-\frac16-\frac18+\frac15-\frac1{10}-\frac1{12}+\cdots$$

Each slip has its turn in his row at some time. The charge $\frac1{99}$ comes, the refund $\frac1{100}$ comes, and each comes once. A row that has the same terms in another order is called a **rearrangement** of the series.

| Slips used | Total of Alice | Total of Oliver |
|---:|---:|---:|
| 3 | 0.833 | 0.250 |
| 30 | 0.677 | 0.334 |
| 300 | 0.691 | 0.345 |
| 3000 | 0.693 | 0.346 |

![Figure 2. Both totals after 1 to 30 slips. Each comes to rest, but not at the same height.](figs/02-en.svg)

At school you learn that the order of the items makes no difference in a sum. That is true for ten slips, and for ten million. In the end you hold all slips, however you began. But an endless bill has no end at which one holds them all. There are only the totals on the way and the number to which they go. And the way of Oliver is another way.

## Scissors at breakfast

Is his total perhaps the same, only later? Alice took her scissors and cut the row of Oliver after each third slip. In each piece she put the charge and the first refund into brackets:

$$\Big(1-\frac12\Big)-\frac14+\Big(\frac13-\frac16\Big)-\frac18+\Big(\frac15-\frac1{10}\Big)-\frac1{12}+\cdots$$

In each bracket the refund is one half of the charge, and so one half is left:

$$\frac12-\frac14+\frac16-\frac18+\frac1{10}-\frac1{12}+\cdots=\frac12\Big(1-\frac12+\frac13-\frac14+\cdots\Big)$$

In the last bracket stands the bill of Alice. So the total of Oliver is exactly one half of hers, and this is no accident of the table. (Brackets like these are allowed. They do not move a slip. They only skip some of the totals on the way. Each skipped total differs from the next one by a single slip, and the slips go to $0$.)

But where is the other half? Count the slips. When both have used $300$ slips, Alice has taken $150$ charges and $150$ refunds, but Oliver only $100$ charges and $200$ refunds. The charges that he left out all come later. But by then he has taken still more refunds in advance. He is always ahead with the refunds, and because there is no last slip, he never has to put this right.

## Two purses

Now Alice did what a careful person does with a mixed bill. She put all charges into one purse and all refunds into another.

| Slips in each purse | Charges $1+\frac13+\frac15+\cdots$ | Refunds $\frac12+\frac14+\frac16+\cdots$ |
|---:|---:|---:|
| 10 | 2.13 | 1.46 |
| 1000 | 4.44 | 3.74 |
| $100\,000$ | 6.74 | 6.05 |

The refunds are the halves of $1,\frac12,\frac13,\ldots$, the steps of the flat stones on the bridge. Those pass each number, and so do their halves. Each charge is larger than the refund that follows it, so the purse of charges always holds more. So neither purse is ever full. The total of the bill depends on how fast one takes slips from each of the two.

Compare it with a bill in which slip $n$ is $\frac1{n^2}$ instead of $\frac1n$. Now each purse has a brim, a level that it fills up to and never passes. For the charges it is at about $1.2337$, for the refunds at about $0.4112$. Here the order can do no harm.

Why? Take the purse of charges first. In the old order its slips are $1,\frac19,\frac1{25},\frac1{49},\frac1{81}$ and so on. Somebody mixes them, and the new row begins with $\frac1{81},1,\frac1{25},\frac19$. All these four slips are among the first five of the old row. So their total is not larger than the total of those five, and that is below $1.2337$. Each other beginning of the new row can be found in a beginning of the old row in the same way. So no new total ever passes the old sum.

Now turn it round. The old row is what you get if you mix the new row back. So no old total passes the new sum. Neither of the two sums is larger than the other, and so they are equal. The same is true for the refunds.

So in each order of the whole bill, the charges paid go to $1.2337$, the refunds go to $0.4112$, and the total goes to the difference, about $0.8225$.

![Figure 3. Left, the purses of the bill of the gate: they pass each number. Right, the purses of the bill with squares: each has a brim.](figs/03-en.svg)

To see if both purses have a brim, take all slips without their signs and add them. If the series of the sizes $\lvert a_1\rvert+\lvert a_2\rvert+\cdots$ converges, the series is called **absolutely convergent**. Then it has a sum, and each order gives the same one. If a series converges but the series of its sizes does not, it is called **conditionally convergent**. You may still let ten slips change places there: once all ten are used, the totals are the old ones again. But if you mix without end, as Oliver did, the sum can change.

![Figure 4. The bill with squares in the two orders. After 90 slips the two totals are close together. They go to the same sum, about 0.822.](figs/04-en.svg)

## Oliver orders a total

If the total depends on the order, one can perhaps order a total, like a cake. Dolsemm asked for $2$ coins, to see what would happen. Oliver found a rule, and it is short: as long as you are not above $2$, take the next charge. As soon as you are above $2$, take the next refund.

He needs eight charges, from $1$ to $\frac1{15}$, and stands at $2.022$. Then he takes the refund $\frac12$ and falls to $1.522$. Then thirteen more charges, up to $\frac1{41}$, and he is at $2.004$. Then he takes the refund $\frac14$, and so on.

![Figure 5. The bill of the gate goes to 2. The total climbs with small charges, passes 2 by a little, and falls with one refund.](figs/05-en.svg)

Why does this go on for ever, and why does it go to $2$? He can always climb again, because the purse of charges never runs out. He takes the slips of each purse in their order, so each slip has its turn. And he passes $2$ by at most the one slip that carried him over. The slips go to $0$, and so do the errors. Nothing in this depends on the number $2$. With the same slips he can order $0$, or $1000$, or minus $7$.

::: {.verse}
**Two Totals**

| The slips are all the same, my dear,
|     And none of them is lost.
| But take the refunds early here,
|     And see what that will cost.
|
| With ten the order does not count,
|     For all are used by night.
| This endless row gives each amount,
|     If you arrange it right.
:::

This matters for salt too. A crystal of salt is built of charged atoms, plus and minus in turn in all directions, and one adds up how strongly they all hold one atom. That sum is not absolutely convergent. So the books must also say in which order they add, for example in cubes that grow around the atom. But when a sum is absolutely convergent, you can give the slips to a hundred computers, and each may add its part whenever it likes.

## The road so far

![Figure 6. What to ask before you mix the slips of a bill.](figs/06-en.svg)

And who was right at breakfast? Both had added without a mistake, but a gate swings in one order only: out, in, out, in. That is the order of this bill, and Oliver paid $0.693$ of a coin.

::: {.verse}
**Two Purses**

| Here a purse with all the plus,
|     There a purse for all the rest.
| Have they brims? Let none of us
|     Mix the slips before the test.
|
| Both have brims? Then you may mix:
|     Every order gives one sum.
| Never full? Then someone picks
|     What the total shall become.
:::

Under the plates lay one more paper. The mayor wants a floor for the toll house, and its length is a sum without an end, and its width is one too. To find the area one must multiply them. How does one multiply two bills when neither of them has a last line?

## The mathematical secret

> If $\sum\lvert a_n\rvert$ converges, then $\sum a_n$ converges, and each rearrangement has the same sum.
>
> **Riemann's rearrangement theorem.** If $\sum a_n$ converges but $\sum\lvert a_n\rvert$ does not, then for each real number $C$ there is a rearrangement with the sum $C$.

The bars $\lvert a_n\rvert$ mean the size of a term without its sign, so $\lvert-\frac12\rvert=\frac12$. A rearrangement uses each term exactly once. The two purses are the sums of the positive terms $P$ and of the sizes of the negative terms $Q$. If $\sum\lvert a_n\rvert$ converges, both are finite and the sum is $P-Q$. If only $\sum a_n$ converges, both must be infinite. For if just one were finite, the total itself would run away. This is why the rule of Oliver works for each such series.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rearrangement | The same slips in another row | Ask first if the order may change |
| Absolutely convergent | Two purses with a brim | Then you may add in any order |
| Conditionally convergent | Two purses that are never full | Then an endless mixing can change the sum |
| Riemann's rule | Climb until you are above, fall until you are below | Reach any total that somebody orders |
| Brackets | Scissors, but no slip moves | Allowed when the series has a sum |

## Think about it

1. The slips are $1,-\frac12,\frac14,-\frac18,\ldots$, each with one half of the size before. May one mix them? What do the two purses hold, and what is the total?
2. Oliver orders the total $0$ from the bill of the gate. Which slips does he take first by his rule? Go on until he takes his second charge.
3. A very tidy person takes all charges first and wants to take the refunds after them. What goes wrong? Is this a rearrangement?

::: {.answers}
**Answers.** 1. Yes. The sizes add up to $2$, so the series is absolutely convergent. The charges $1+\frac14+\frac1{16}+\cdots$ come to $\frac43$, and the refunds are one half of them, $\frac23$. The total is $\frac23$ in each order. 2. $1,-\frac12,-\frac14,-\frac16,-\frac18$, and then he is at about $-0.042$, below $0$. So the next slip is the charge $\frac13$. 3. The charges never end, so no refund ever has its turn, and the total passes each number. It is not a rearrangement, for in a rearrangement each slip has a place with a number.
:::

## History notes

**A thesis that waited.** Bernhard Riemann told this in 1854, in a work about trigonometric series that he wrote in Göttingen to get the right to teach. He says there that Dirichlet had seen that endless series fall into two classes: in one the order makes no difference, in the other the value depends on it. Then he gives the rule for each number $C$: positive terms until the sum is above $C$, then negative ones until it is below. The error is never larger than the last term before the change of sign. He did not publish the work. Dedekind did that after his death, and so the rule for Oliver's $2$ coins lay in a drawer for more than ten years.

*Source: B. Riemann, "Ueber die Darstellbarkeit einer Function durch eine trigonometrische Reihe", edited by D. R. Wilkins.*
