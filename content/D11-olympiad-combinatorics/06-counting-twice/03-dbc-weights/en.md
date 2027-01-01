---
title: Heads in a Queue
form: 2
quote: "I have waited here since Tuesday. The service is slow, but nobody has taken my hat."
by: "A coat stand, if it could speak"
---

For three evenings the cashier had served a coat stand. Somebody had left it in the queue, with a hat on, and it was so polite and so patient that she noticed nothing. Her window is narrow, the queue runs straight away from it, and she sees only the heads that rise above the heads in front.

There are four in this queue: Alice, Oliver, Professor Abel and the coat stand. Alice is the shortest, then comes Oliver, then the professor, and the coat stand is the tallest. For each head that the cashier can see she puts a peppermint on the sill.

![Figure 1. The queue Alice, professor, Oliver, coat stand, with the window on the left. Three heads can be seen. Oliver is hidden behind the professor.](figs/01-en.svg)

These are the rules of the window:

- Four of different heights stand one behind another. The one in front can always be seen.
- Each of the others can be seen only if he is taller than all who stand in front of him.
- On the next $24$ evenings the four will stand in every possible order, each order once.

There are $4\cdot3\cdot2\cdot1=24$ orders, since four can stand in front, then three are left for the second place, then two. The cashier wanted to buy the peppermints for all evenings together. How many does she need? And how many heads is that on average for one evening? An egg cup, a mug, a milk carton and a cereal box make a queue on your table, if you look along it from a few steps away. Take a guess first.

## The middle of it

Oliver guessed, and he had a reason. If the coat stand is in front, she sees only the coat stand, and that is one head. If they stand in order of height with Alice in front, she sees all four. The number of heads goes from $1$ to $4$, so the mean is in the middle, at $2\frac12$. For $24$ evenings that makes $60$ peppermints.

Alice tried it with three, without the coat stand. There are only six queues then, and by Oliver's reason the mean should be $2$, in the middle between $1$ and $3$.

![Figure 2. All six queues of three, with the front on the left. A dark bar can be seen, a pale one is hidden. The numbers of heads are 3, 2, 2, 2, 1 and 1.](figs/02-en.svg)

Together these are $3+2+2+2+1+1=11$ heads, and not $12$. The mean is $\frac{11}6$, a little less than two. Oliver's reason breaks at the word "so". If the numbers were spread evenly around the middle, the middle would be the mean. Here nobody has promised that, and it is not so: one queue shows three heads, and two queues show one.

## Ask the places

One may write down all $24$ queues. That is honest work and takes one evening. With ten people it would be $3{,}628{,}800$ queues, and the cashier would be dead before the peppermints came.

So she took a sheet. The columns are the queues, and a stroke says: in this queue the head at this place can be seen. What are the rows? Alice would have taken the four persons. The cashier took the four places, the first, the second, the third and the fourth. Here is her sheet for the six queues of three.

![Figure 3. The sheet for three. The rows are the places, the columns are the six queues of Figure 2. Downwards one finds the heads of each queue, and across 6, 3 and 2.](figs/03-en.svg)

Downwards stand the heads of one evening, and these are mixed up. Across stands $6$, then $3$, then $2$. That is all of the six queues, one half of them, and one third. This looks like a rule, and a rule needs a reason.

At the first place the head can always be seen. For the third place, let the first three people walk in a circle: the one in front goes to the third place, and the others move up by one. After three such steps all stand as before.

![Figure 4. The first three walk in a circle, and the fourth stays. Each of the three comes to the third place once. Blue shows a head that can be seen there. The other places are not coloured.](figs/04-en.svg)

In these three queues each of the three people stands once at the third place. Whoever stands there has the two others in front of him. So he can be seen if he is the tallest of the three, and otherwise not. Exactly one of the three queues has a stroke at the third place. In this way all queues fall into groups of three. No queue is in two groups, because the walk comes back to where it began. And each group has one stroke in this row.

The same works for every place. Let the first two change places, and the second place has one stroke in each group of two queues. Let all four walk in a circle, and the fourth place has one stroke in each group of four. Who stands behind does not matter, because he hides nobody in front of him.

| Place | One stroke in each group of | Strokes in 24 queues |
|---|---:|---:|
| first | 1 | 24 |
| second | 2 | 12 |
| third | 3 | 8 |
| fourth | 4 | 6 |
| together | | 50 |

She needs $50$ peppermints. On average this is $\frac{50}{24}=\frac{25}{12}$ heads for one evening, or about $2.08$. She has not looked at a single queue of four.

Rows of persons would have served her too. Alice can be seen only if she stands in front of the three others, and this happens in $6$ queues. Oliver must stand in front of the professor and the coat stand, which gives $8$. The professor must only stand in front of the coat stand, $12$, and the coat stand can be seen in all $24$. These are the same four numbers.

::: {.verse}
**The Coat Stand**

| I do not push, I do not cough,
|     I never ask the price.
| My hat I never yet took off,
|     And still they find me nice.
|
| They say good evening. I say none.
|     They ask me how I do.
| I've but one leg to stand upon,
|     And that's enough for two.
:::

## All the queues, for once

Oliver does not like to lose ten peppermints without seeing where they have gone. So he drew the $24$ queues after all.

![Figure 5. The 24 queues of four, with the front on the left. Dark bars can be seen. Under each queue stands its number of heads, in a darker box if it is two.](figs/05-en.svg)

The bars agree with the cashier. Six queues show one head, eleven show two, six show three, and one shows four. That makes $6+22+18+4=50$.

| Heads that can be seen | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Number of queues | 6 | 11 | 6 | 1 |
| Peppermints | 6 | 22 | 18 | 4 |

![Figure 6. The sheet of all 24 queues. They have the numbers 1 to 24, as they stand in Figure 5, row by row. Across it has four orderly sums, and downwards it has a muddle. Both make 50.](figs/06-en.svg)

There is nobody who has ever seen $\frac{25}{12}$ of a head in a queue, and nobody will. The mean is a number about all queues together. It tells how many peppermints to buy, and it does not tell what will be on the sill tomorrow.

Can the four sums across also tell how often there are exactly two heads? No, and one can see why already with three people. Leave the sums $6$, $3$ and $2$ as they are and push the strokes along their rows.

![Figure 7. Two sheets with the same sums across. On the left are the true queues of three, with three columns of two. On the right the strokes are pushed to the left, and only one column has two.](figs/07-en.svg)

On one sheet two heads come three times, on the other only once. The sums across are the same. So they fix the mean, and they do not fix how often each number comes. For the eleven queues with two heads one needs another idea, or Oliver's patience.

## A longer queue

If a fifth person comes, a fifth row comes too, with one stroke in each group of five queues. This adds $\frac15$ to the mean. So one can go on without drawing anything.

| People in the queue | 1 | 2 | 3 | 4 | 10 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| Heads on average | 1 | 1.5 | 1.83 | 2.08 | 2.93 | 5.19 |

![Figure 8. The mean number of heads for queues of up to a hundred people. It grows more and more slowly.](figs/08-en.svg)

With a hundred people in the queue the cashier sees on average about five of them. Does the number stop somewhere? It never does. If a queue becomes twice as long, from $n$ to $2n$ people, then $n$ new rows come, and each of them adds at least $\frac1{2n}$. Together they add at least one half. But one must be able to wait: the mean reaches ten heads only when $12{,}367$ people stand in the queue. (A computer added the fractions.)

The sign of this kind of puzzle is a mean or a total over all cases, where the cases are many and the single case is a muddle. Then one cuts the thing that is counted into strokes, and adds them in the direction in which they lie in good order.

## The road so far

![Figure 9. From a sill with peppermints to the mean over all queues.](figs/09-en.svg)

The cashier bought fifty peppermints. Then she had a word with the coat stand, and since that day it holds the door open. The mean went on a label on the peppermint jar.

::: {.verse}
**Label for a Jar**

| The first is there on every day,
|     The next on half, no more,
| The third, one day in three, they say,
|     The fourth, one day in four.
|
| So take a one, a half, a third,
|     A quarter, add, and buy.
| But if the queue grows long, my word!
|     There is no jar so high.
:::

Queues need posts and ropes, and five posts are standing in the hall now. One can hang ropes between them in many ways, but some ways are a nuisance: in a ring of four posts people have been known to walk round for two hours. Six ropes were hung without such a ring. Is there room for a seventh?

## The mathematical secret

> **The mean by places.** Let $n$ people of different heights stand in all possible orders. A person can be seen if he is taller than all who stand in front of him. Then the mean number of people who can be seen is
>
> $$1+\frac12+\frac13+\dots+\frac1n.$$
>
> The reason: among the first $k$ people each one stands equally often at place $k$, and the head at place $k$ can be seen exactly when it belongs to the tallest of these $k$. So it is seen in one $k$-th of all orders.
>
> **The general rule.** The mean of a sum is the sum of the means. This holds also if the parts depend on each other.

In the story $n$ is $4$, and the sum is $1+\frac12+\frac13+\frac14=\frac{25}{12}$. The sum of the strokes in row $k$, divided by the number of columns, is the mean of this row. The general rule says only that one may add the rows first. In the language of chance the mean is called the **expected value**, and the rule is called linearity of expectation.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A mean is strokes divided by columns | Fifty peppermints for 24 evenings | Turn a question about a mean into a count |
| Add by places | Four orderly sums across | Avoid the long list of cases |
| Walk in a circle | The first three, and the fourth stays | See that one of k heads can be seen |
| The middle is not the mean | 11 heads, and not 12 | Mistrust a quick guess |
| The sums across do not fix the columns | The strokes pushed to the left | Know what the count does not tell |
| One more person adds one more row | Ten heads for 12,367 people | Go on to long queues without a list |

## Think about it

1. After tea the four stand in a queue again, in any order. How many of them stand in their old place, on average over all $24$ orders? Say what the rows, the columns and the strokes are.
2. A second window is opened at the back end of the queue. Somebody counts the heads at both windows and adds the two numbers. What is the mean?
3. Somebody grumbles whenever a taller one stands directly in front of a shorter one. How many such places does a queue of four have on average?

::: {.answers}
**Answers.** 1. The rows are the people, the columns are the orders, and a stroke says that this person stands in his old place. Each person does so in $3\cdot2\cdot1=6$ orders. So there are $4\cdot6=24$ strokes for $24$ orders, and the mean is $1$. It is $1$ for every number of people. 2. Seen from behind, the queues are again all $24$ orders. So the mean is $\frac{25}{12}+\frac{25}{12}=\frac{25}6$. It does not matter that the two numbers depend on each other. 3. There are three pairs of neighbouring places. Let the two people there change places: of the two orders exactly one makes somebody grumble. So each row has $12$ strokes, and the mean is $\frac{3\cdot12}{24}=1\frac12$.
:::

## History notes

**Havana, 10 July 1987.** The first problem of the International Mathematical Olympiad in Cuba was about all orders of the numbers $1$ to $n$. A number that stands in its own place is called a fixed point, and $p_n(k)$ is the number of orders with exactly $k$ fixed points. One had to prove that $\sum_{k=0}^n k\cdot p_n(k)=n!$. On the left the strokes are added by columns, sorted by their sums. Added by rows, they are $n$ rows with $(n-1)!$ strokes each. So the first question on this page was once the first question of an olympiad.

*Source: International Mathematical Olympiad, [Problems of the 28th IMO, 1987](https://www.imo-official.org/assets/documents/problems/1987/1987_eng.pdf).*

**A sum that never stops.** Pietro Mengoli learnt mathematics from Cavalieri in Bologna and was given his teacher's chair after his death. In 1650 he published a book on the addition of fractions there. In it he shows that the sum $1+\frac12+\frac13+\dots$ grows beyond every number, although its terms come as near to zero as one likes. With changing signs, as $1-\frac12+\frac13-\dots$, it stays finite, and he proved that too.

*Source: J. J. O'Connor and E. F. Robertson, [Pietro Mengoli](https://mathshistory.st-andrews.ac.uk/Biographies/Mengoli/), MacTutor History of Mathematics.*
