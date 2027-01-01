---
title: Weights That Stay
form: 2
quote: "The crowd in my station is always the same size. I have never seen the same crowd twice."
by: "The station master, during the holidays"
---

On Monday it rained from morning to night. Murloda had just been able to write "garden" in her book, and then the rain had washed the print away. She put five saucers on the table under the window, the garden in the middle and the other four in a ring around it. Next to them she put a bag with forty beans.

"Yesterday you wanted weights that stay as they are," she said to Alice. "One bean is one fortieth of the tiger. You may lay them out."

So a saucer with ten beans says that the tiger is there with the chance $\frac{10}{40}$. When a night goes by, each heap is divided as the table of tale 12.1 tells it. The garden keeps half of its beans and sends one eighth to each of the four others. Every other saucer sends one third to the garden and one third to each of its two neighbours on the ring, and it keeps nothing.

Can one lay out the beans in such a way that after the night each saucer has as many as before? If so, how many must lie in the garden? Make a guess.

## Eight on each saucer

Oliver laid eight beans on each saucer. Five places, he said, and nobody should have a reason to complain. Then they let one night go by. The garden keeps $4$. From each of the other four it gets a third of $8$, which is $\frac83$:

$$4+4\cdot\tfrac83=\tfrac{44}3\approx14.7$$

That is not $8$. A bean had to be cut into thirds, and the garden had almost twice as many as before. The four others give a third of their beans to the garden, but the garden gives each of them only an eighth. As long as the heaps are equal, more comes into the garden than goes out.

## Two letters

"Then the garden needs more to begin with," said Alice, "until it sends out as much as it gets."

She wrote $x$ for the beans in the garden. The four other saucers have the same part in the rule, so she gave each of them the same number $y$. In one night the garden loses half of $x$. It gets a third of $y$ four times. If its heap is to stay as it is, the two must be equal:

$$\tfrac12x=4\cdot\tfrac13y$$

From this $x=\frac83y$. With $y=3$ we get $x=8$, and together this makes $8+4\cdot3=20$ beans. They had forty, so everything is doubled: $16$ beans in the garden and $6$ on each other saucer.

This time no bean had to be cut. The table shows where the beans of each saucer go in one night:

| from / to | garden | tea house | kite loft | orchard | ferry |
|---|:---:|:---:|:---:|:---:|:---:|
| garden, 16 | 8 | 2 | 2 | 2 | 2 |
| tea house, 6 | 2 | 0 | 2 | 0 | 2 |
| kite loft, 6 | 2 | 2 | 0 | 2 | 0 |
| orchard, 6 | 2 | 0 | 2 | 0 | 2 |
| ferry, 6 | 2 | 2 | 0 | 2 | 0 |
| **sum** | **16** | **6** | **6** | **6** | **6** |

Look at the last line. Each saucer has as many beans as before. And yet the table was far from quiet: eight beans stayed in the garden, and the other 32 changed their place.

![Figure 1. One night with 16, 6, 6, 6 and 6 beans. Two beans go along each arrow, and eight stay in the garden.](figs/01-en.svg)

So the garden has the weight $\frac{16}{40}=\frac25$, and each other place has $\frac6{40}=\frac3{20}$. The $\frac25$ is the $0.4$ to which the table of tale 12.2 had come so close after four nights. If one does not know where the tiger is and gives the five places these weights, then tomorrow one has the same weights again, and the day after tomorrow too. A list of weights with the sum $1$ is a distribution, as in Chapter 3. If one night does not change it, it is called a **stationary distribution**.

The tiger itself does not stand still because of them. It goes on walking. Only what we can say about it stays the same.

## The number from the breakfast

Alice looked at $\frac25$ for a long time. Then she turned back in her notebook to Thursday. There it said that from one breakfast in the garden to the next it takes $\frac52$ nights on average.

"That's the same number standing on its head!" said Oliver.

Can this be chance? Let the beans walk one by one, each with its own coin and die. Then the numbers of the table hold only on average, and averages are all we need. Whenever a bean lies in the garden, a new trip begins for it. The trip ends when the bean lies in the garden again. A bean that stays there overnight makes a trip of one night. So on each evening 16 trips begin, on average.

Now think of a house in which 16 guests arrive each day, and each stays for $\frac52$ days on average. How many guests are in the house? $16\cdot\frac52=40$. For a guest who stays four days is in the house on four evenings, and so the guests of one day bring $16\cdot\frac52$ evenings into the house. Each day brings as many. With the beans it is the same. Let $m$ be the mean length of a trip. Then on average $16\cdot m$ beans are on a trip on each evening. But every bean is always on a trip: it is sure to come back to the garden at some time, and there the next trip begins at once. So these are all the 40 beans:

$$16\cdot m=40,\qquad m=\tfrac{40}{16}=\tfrac52$$

The mean time until the return is $1$ divided by the weight. For the tea house, 6 trips begin each evening, and so the mean time is $\frac{40}6=\frac{20}3\approx6.67$ nights. Nobody had to write an equation with four letters for this.

![Figure 2. The house of the guests. Sixteen arrive each day, and each stays for two and a half days on average.](figs/02-en.svg)

They opened the book, the 1,201 mornings up to last Monday. For each place they took the nights between its first and its last print and divided them by the number of returns.

| Place | weight | 1 divided by the weight | mean return in the book |
|---|:---:|:---:|:---:|
| garden | 2/5 | 2.50 | 2.55 |
| tea house | 3/20 | 6.67 | 6.34 |
| kite loft | 3/20 | 6.67 | 6.67 |
| orchard | 3/20 | 6.67 | 7.06 |
| ferry | 3/20 | 6.67 | 6.19 |

![Figure 3. The mean return in the book, beside the 5/2 and 20/3 of the beans.](figs/03-en.svg)

## The fortieth bean

When Oliver wanted to put the beans back into the bag, there were 39. The fortieth lay under the table.

He said that his hand had slipped. Alice asked what would happen if on each night a small part of the beans fell down like this. From the floor no path leads back to the table. Then the floor is a place that is never left, like the cake on Oliver's board, and only the floor could have a weight that stays. All the beans end up down there.

Are there always such weights, and only one kind of them? They tried the other walks of the last days.

| Walk | Weights that stay |
|---|---|
| the tiger's five places | only $\frac25,\frac3{20},\frac3{20},\frac3{20},\frac3{20}$ |
| Oliver's board | all on the cake; or $\frac13$ in the pond and $\frac23$ in the boat; or a mixture of both |
| the endless street of the moth | none |

On the board there are two classes that are never left, and each of them has weights of its own. In the water the whole pond goes into the boat each time, and half of the boat goes into the pond. So the pond must have half as much as the boat, $\frac13$ and $\frac23$. On the street each lamp would get half from its left and half from its right neighbour. So its weight would lie in the middle between them, and from lamp to lamp the weights would rise in equal steps. If the steps are not $0$, then the weights fall below $0$ on one side. If they are $0$, all lamps have the same weight. If this weight is $0$, the sum is $0$, and if it is larger than $0$, the sum is infinite. But it should be $1$.

If a walk has finitely many places and can get from each to each other one, then there is exactly one such set of weights. The handbook proves it, with trips like those of the beans.

![Figure 4. On the board two classes have weights that stay. On the street no weights fit.](figs/04-en.svg)

## The road so far

![Figure 5. From eight beans on each saucer to a time.](figs/05-en.svg)

There was still the tin tiger, which rolls to the left or to the right on its ring of four doors. Ten beans on each door stay ten, for each door gets half from both sides. But Alice laid all forty on the tea house. After one night there were 20 on the kite loft and 20 on the ferry, after two nights 20 on the tea house and 20 on the orchard, and so it went to and fro. The weights that stay did exist, and these beans never got there.

::: {.verse}
**Forty Beans**

| Eight on each plate, the same for all,
|     And Oliver said good night.
| By morning four heaps had got small.
|     The fifth was quite a sight.
|
| Sixteen for one, and six for four:
|     Now thirty-two went round,
| And each plate had just as before.
|     One bean lay on the ground.
:::

So Alice did the same with the real tiger. The last print was in the garden, so she put all forty beans there and let the nights go by. The garden had $40$ beans, then $20$, then $16\frac23$, and after three nights $16\frac19$. That looked good. But the tin tiger had made her careful.

![Figure 6. The beans in the garden, night after night, if all forty start there.](figs/06-en.svg)

In the evening Murloda cooked the beans, all forty, in one pot.

::: {.verse}
**Rain at the Tower**

| The rain fell on the street all day,
|     It fell on roof and stair.
| The gutters carried it away,
|     And still the rain was there.
|
| Each drop runs off, another drops.
|     The puddle does not grow.
| But if one day the raining stops,
|     We'll watch the puddle go.
:::

When she put out the lamp, the rain had stopped. Now something white came up from the river, slowly, and it covered the lamps one after the other. Murloda had kept the book for more than three years, and there was no fog like this one in it. If nobody can see the prints tomorrow: how long does it matter that today the tiger was in the garden?

## The mathematical secret

> Weights $\pi(i)\ge0$ with the sum $1$ are a **stationary distribution** of the chain with the table $P$ if one night does not change them:
>
> $$\sum_i\pi(i)\,P(i,j)=\pi(j)\quad\text{for each place }j.$$
>
> In short, $\pi P=\pi$.
>
> **Existence and uniqueness.** A chain with finitely many places in which each place can be reached from each other place has exactly one stationary distribution. In it $\pi(k)>0$ for each place $k$.
>
> **Kac's formula.** Let $m_k$ be the mean time until the first return to $k$, for a start at $k$. Then
>
> $$\pi(k)=\frac1{m_k}.$$

How to read the signs: the Greek letter $\pi$ (say "pi") is here a row of weights and has nothing to do with the circle. $\pi(j)$ is the weight of the place $j$. The sum adds what comes to $j$ from all places $i$. $\pi P$ is the row $\pi$ multiplied by the table, as in tale 12.2.

With infinitely many places and a way from each to each other one, stationary weights exist exactly if the places are positive recurrent (tale 12.5). We take this on trust from the handbook. The moth on the street comes back for certain, but its mean time is infinite, and one divided by infinity leaves no weight.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Stationary | 16, 6, 6, 6, 6 beans before and after the night | What one can say without knowing a print |
| In equals out | Half of $x$ goes, four times a third of $y$ comes | Find the weights |
| 1 divided by the weight | 16 guests each day, 40 in the house | The mean time until the return |
| No weights, or many | The street and the board | Look at the classes first |
| They need not be reached | The tin tiger with all beans on one door | A question for tale 12.7 |

## Think about it

1. A lamp is on or off. If it is on, it is off the next evening with the chance $\frac14$. If it is off, it is on the next evening with the chance $\frac12$. Which weights stay? How long does it take on average from one evening with light to the next?
2. Divide $41$ beans among the five saucers so that they stay. May one cut beans? What are the weights?
3. In a walk with four places, each row and also each column of the table adds up to $1$. Which weights stay certainly?

::: {.answers}
**Answers.** 1. Let $x$ be the weight of "on" and $y$ the weight of "off". The two flows must be equal: $\frac14x=\frac12y$, so $x=2y$. With the sum $1$ this gives $x=\frac23$ and $y=\frac13$. From light to light it takes $1:\frac23=\frac32$ evenings on average. 2. The garden gets $\frac25\cdot41=16.4$ beans and each other saucer $\frac3{20}\cdot41=6.15$. So one has to cut, but the weights are the same as before, because they do not depend on the number of beans. 3. Equal weights, $\frac14$ each. The place $j$ then gets $\frac14$ times the sum of its column, and this is $\frac14\cdot1$.
:::

## History notes

**A headline for every result.** Mark Kac was born in what is now Ukraine and studied in Lwów. In 1937 he applied for a scholarship at Johns Hopkins University in America and did not get it. A year later he did, and because of the war he stayed there. He said afterwards that the first refusal had saved his life. In 1947 he published the article "On the notion of recurrence in discrete stochastic processes", which connects the weight of a set with the mean time of the return. He also asked: "Can one hear the shape of a drum?" and admitted that he liked a good headline.

*Source: MacTutor, "Mark Kac". M. Kac, Bulletin of the American Mathematical Society 53 (1947), 1002-1010.*

**Weights without chance.** In 1907 Oskar Perron published an article on tables in which all numbers are positive. He was not thinking of random walks. For the tiger's table for two nights, which has no $0$, his theorem gives the weights that stay. Perron loved the mountains. He climbed the Totenkirchl more than twenty times, the last time when he was 74.

*Source: MacTutor, "Oskar Perron". O. Perron, "Zur Theorie der Matrices", Mathematische Annalen 64 (1907), 248-263.*
