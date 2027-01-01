---
title: Three Nights, One Bowl of Milk
form: 2
quote: "I looked for my spectacles in every room of the house. Only then did I begin to look twice in the same one."
by: "The librarian, with ink on her nose"
---

On the tenth day of the fog Murloda warmed a pot of milk. On three evenings the dairy would put a bowl of it down somewhere in the town, each time just before the gong. But the dairyman had to know now, on Thursday morning, where he was to put it on each of the three evenings. And nobody could learn anything on the way. There was no print to be seen, and an empty bowl says little in a town with so many hedgehogs.

All they had were the five weights: $\frac25$ for the garden and $\frac3{20}$ for each of the other four places.

At which three places should the bowl stand, so that the tiger comes upon it at least once with the largest chance? One may name the same place twice, or three times. Oliver was for three different ones. If one always waits at the same corner, he said, one has thrown two evenings away. He was so sure of it that he bet a washing-up for the whole house. What do you think? Decide before you read on.

## One tiger and forty beans

Something else bothered Alice first. The weights came from forty beans that all walk in the same night. Out there was only one tiger, which walks for many nights. Why should the weights be the shares of its nights?

She counted the mornings in the garden, from the beginning of the book.

| The first | 10 | 100 | 400 | 1,201 mornings |
|---|:---:|:---:|:---:|:---:|
| in the garden | 5 | 38 | 146 | 471 |
| share | 0.500 | 0.380 | 0.365 | 0.392 |

![Figure 1. The share of the garden in the book. The line comes near to 2/5, but it takes detours.](figs/01-en.svg)

It does not get closer to $0.4$ with every step. But there is a reason why it cannot stay away for ever. From one garden print to the next there is a trip, and after each garden print everything begins anew. So no trip knows anything of the others, and each has the same chances for its length, with the mean $\frac52$ (tale 12.6). For such trips Chapter 10 has the strong law of large numbers: with chance $1$, the mean of the first $k$ trips goes to $\frac52$. One garden print comes with each trip, so in the long run there is one in $\frac52$ nights. That is the share $\frac25$.

The same works for each place. In one single endless walk the share of each place goes to its weight, with chance $1$. This is called the **ergodic theorem**. It even holds for the tin tiger with its rhythm, which is at each of its four doors for a quarter of the mornings.

It does not say that the book proves the weights. A share of $0.392$ also fits other rules.

## Beans that drink

Now to the bowl. Alice laid out the forty beans again, sixteen for the garden and six for each other place. A bean that lies where the bowl stands has met it, and she takes it away. The others walk on through the night. In the end she only has to count how many beans are gone.

First the plan that Oliver thought least of: garden, garden, garden.

- **First evening.** The 16 beans in the garden go. There are 24 left, 6 on each of the four others. In the night each heap sends a third to the garden: $4\cdot2=8$. The four others now have 4 each.
- **Second evening.** The 8 beans in the garden go, 16 are left. In the night $4\cdot\frac43=\frac{16}3$ beans come into the garden.
- **Third evening.** These $\frac{16}3$ go too.

Together that is

$$16+8+\tfrac{16}3=\tfrac{88}3\text{ beans},\qquad\tfrac{88}3:40=\tfrac{11}{15}\approx0.733.$$

![Figure 2. Three evenings in the garden. Each strip stands for all forty beans. The orange part meets the bowl on this evening, the pale part is still under way.](figs/02-en.svg)

Oliver frowned. He would have expected more. The tiger misses the garden with the chance $\frac35$, three times makes $\left(\frac35\right)^3=\frac{27}{125}$, so it should be met with the chance $\frac{98}{125}=0.784$. But this would be right only if the three evenings knew nothing of each other. A tiger that was not in the garden comes there next with the chance $\frac13$, and that is less than $\frac25$.

So is it better to move on after all? They tried four other plans with the beans.

| Plan | 1st evening | 2nd evening | 3rd evening | chance to meet |
|---|:---:|:---:|:---:|:---:|
| garden, garden, garden | 16 | 8 | 5⅓ | 11/15 ≈ 0.733 |
| garden, kite loft, garden | 16 | 4 | 8 | 7/10 = 0.700 |
| garden, garden, kite loft | 16 | 8 | 2⅔ | 2/3 ≈ 0.667 |
| kite loft, garden, garden | 6 | 14 | 6⅔ | 2/3 ≈ 0.667 |
| tea house, garden, kite loft | 6 | 14 | 4 | 3/5 = 0.600 |

The second line shows what running away costs and what it brings. Here it is, evening by evening.

- **First evening.** The 16 beans in the garden go, as before. After the night there are 8 in the garden and 4 on each of the other four.
- **Second evening.** The bowl is at the kite loft, and only its 4 beans go. The 8 in the garden are left alone. In the night half of them stay there, which is 4. The tea house, the orchard and the ferry have 4 each and send a third of them, which makes 4 more.
- **Third evening.** So there are 8 in the garden, and they go.

That is $16+4+8=28$ beans, or $\frac{28}{40}=\frac7{10}$. The second evening has lost 4 beans, and the third has won only $2\frac23$.

## The film run backward

In the third and the fourth line the evenings have quite different numbers, and in the end the same sum comes out. One plan is the other one read backward. "Is that so for all plans?" asked Alice.

They looked at the beans of tale 12.6 once more. From the garden to the tea house two beans went, and two came back. It was like that on each path. So if a walk starts with the five weights, each way through the town has the same chance forward and backward. For example

$$\begin{aligned}\text{garden, tea house, kite loft:}\quad&\tfrac25\cdot\tfrac18\cdot\tfrac13=\tfrac1{60}\\ \text{kite loft, tea house, garden:}\quad&\tfrac3{20}\cdot\tfrac13\cdot\tfrac13=\tfrac1{60}\end{aligned}$$

Now take the plan garden, garden, kite loft, and a tiger that misses all three bowls: it is at the tea house, at the ferry, in the orchard. Run the film backward. The tiger is in the orchard, at the ferry, at the tea house, and it misses the bowls of the plan kite loft, garden, garden. So each miss of the one plan belongs to a miss of the other, with the same chance, and the two plans are equally good.

A walk with such weights is called **reversible**. Not every walk is like this. On a wheel that always turns to the right, the film gives it away at once.

::: {.verse}
**To Be Read from Above and from Below**

| The bowl is white.
| The fog is deep.
| It came last night.
| We were asleep.
|
| We were asleep.
| It came last night.
| The fog is deep.
| The bowl is white.
:::

![Figure 3. A walk of three evenings as a film. If the tiger starts with the five weights, it has the same chance forward and backward.](figs/03-en.svg)

## All 125 plans

For each evening there are five places, so there are $5\cdot5\cdot5=125$ plans. That is a lot of beans. But the rule treats the four places of the ring alike, and a plan read backward need not be counted again. By evening they were through. Only ten different chances had come out. Here is the best that one can reach with each number of evenings in the garden:

| Evenings in the garden | Best plan | Chance |
|:---:|---|:---:|
| 3 | garden, garden, garden | 11/15 ≈ 0.733 |
| 2 | garden, any other place, garden | 7/10 = 0.700 |
| 1 | for example tea house, garden, kite loft | 3/5 = 0.600 |
| 0 | for example tea house, tea house, tea house | 197/480 ≈ 0.410 |

![Figure 4. All 125 plans, from the worst to the best. Each point is one plan. The three columns on the left are the 64 plans that leave the garden out.](figs/04-en.svg)

The best plan is the one in which nobody runs. The bowl stays in the garden on all three evenings. Oliver had lost his bet, and the whole house brought him its plates.

This holds because they knew nothing. If one had seen a print in the garden on the very morning of the first evening, then the same plan would even have the chance $\frac79$. After a print at the tea house another plan is better than waiting three times in the garden. Which one? Alice wrote the question down for the workshop.

## The road so far

![Figure 5. From one long walk to one bowl.](figs/05-en.svg)

::: {.verse}
**Oliver's Plan and the Milk's**

| "Run after it!" said Oliver. "Go!
|     Tonight the loft, then tea!"
| The milk sat still. It seemed to know
|     Where tigers like to be.
|
| No tiger came? Then wait and see,
|     And leave the bowl right there.
| From every door one road in three
|     Leads to the garden chair.
:::

So on Thursday, on Friday and on Saturday, just before nine, the dairyman put the bowl down in the garden, always in the same spot. Then the gong sounded, and the doors closed. And each morning he came up all 112 steps and reported the same thing: empty, and licked clean.

"Three out of three!" cried Oliver. Murloda shook her head. She wrote "bowl empty" into the book, for more than that nobody knew. $\frac{11}{15}$, she said, is a good deal less than $1$.

On Sunday at about seven the fog drew one deep breath, for the first time in twelve days. Murloda put her eye to the telescope. She looked for a long time. Then she let the children look.

In the garden, beside the bowl, sat Euclid. Euclid is the cat of Alice and Oliver. On all these evenings they had thought he was asleep under the stove. He is black all over, but this morning his whiskers were white.

![Figure 6. Sunday morning in the garden.](figs/06-en.svg)

On his other side, in the wet grass, was a print. It was one print of one paw, and Euclid's whole head would have fitted into it. Murloda dipped her pen into the ink and wrote the date and the word "garden". On the sign down at the gate it still said: "The tiger is probably not here."

## The mathematical secret

> **Ergodic theorem.** Let a chain have finitely many places and be irreducible, with the stationary distribution $\pi$. Let $V_n(j)$ be the number of visits to $j$ among the first $n$ times. Then for each start, with chance $1$,
>
> $$\frac{V_n(j)}n\to\pi(j)\qquad(n\to\infty).$$
>
> **Detailed balance.** If weights $\pi$ with the sum $1$ satisfy
>
> $$\pi(i)\,P(i,j)=\pi(j)\,P(j,i)\quad\text{for all }i,j,$$
>
> then $\pi$ is a stationary distribution, and the chain is called **reversible**. If it starts with $\pi$, then each path has the same chance as the same path backward.
>
> **The three bowls.** If the tiger's walk starts with $\pi$ and the plan is fixed in advance, then three evenings in the garden meet it with the chance $\frac{11}{15}$. This is the only best one of the 125 plans.

How to read the signs: $\pi(i)P(i,j)$ is the traffic from $i$ to $j$ in one night, with forty beans two of the forty. If one adds up detailed balance over all $i$, then on the right only $\pi(j)$ is left, because the row of $j$ has the sum $1$. This is why the weights stay. The arrow says that the share comes as close to $\pi(j)$ as one likes and stays there.

The ergodic theorem does not need the period $1$, but the convergence theorem of tale 12.7 does. The reason with the trips is only a sketch here. If one starts somewhere else, there are some nights before the first garden print, and at the end a trip may be half done. These nights belong to no whole trip. The handbook shows that they do no harm to the share.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ergodic theorem | The share of the garden in the book | One long walk instead of many beans |
| Traffic there and back | Two beans in each direction | Find weights without solving many equations |
| The film run backward | Garden, garden, kite loft and the other way round | Save half of the calculation |
| Beans that drink | 16, 8, 5⅓ beans at the bowl | The chance to meet at least once |
| Best plan | A bowl that does not run | Compare 125 plans without waiting one night |

## Think about it

1. The bowl stands in the garden for only two evenings, and nobody knows the last print. With which chance does the tiger meet it? What would come out if the evenings were independent?
2. Six villages have eight paths between them, and a walker takes one of the paths of his village each day, each with the same chance. Show with detailed balance that the weights "number of the paths of the village divided by 16" stay.
3. With three bowls in the garden, how many beans are left, and where are they after the third evening? How large would the chance be with a fourth evening in the garden?

::: {.answers}
**Answers.** 1. $16+8=24$ beans out of $40$, so $\frac35$. With independent evenings it would be $1-\left(\frac35\right)^2=\frac{16}{25}=0.64$. 2. Let the village $i$ have $g$ paths. Its weight is $\frac g{16}$, and a certain path is taken with the chance $\frac1g$. So the traffic on each path is $\frac1{16}$, in each direction. The weights have the sum $1$, because each of the eight paths is counted at both of its ends. 3. There are $40-\frac{88}3=\frac{32}3$ beans left, $\frac83$ at each of the four other places. In the next night a third of them comes into the garden, that is $\frac{32}9$. This makes $\frac{88}3+\frac{32}9=\frac{296}9$ beans and the chance $\frac{37}{45}\approx0.822$.
:::

## History notes

**The random surfer.** In 1998 two students in Stanford, Sergey Brin and Larry Page, described a search engine with the name Google. To put the pages of the web in order they imagined a reader who clicks on one link after the other at random. Now and then he gets bored and begins again on any page. In their formula he goes on clicking with the chance $0.85$. The weight of a page is its share of his time in the long run. The small jump out of boredom has a use: without it he would get stuck in some corner of the web, like Oliver in the pond.

*Source: S. Brin, L. Page, "The Anatomy of a Large-Scale Hypertextual Web Search Engine", Computer Networks and ISDN Systems 30 (1998), 107-117.*

**A closed club.** The model with the balls in two urns (tale 12.3) has two authors, Tatiana and Paul Ehrenfest. It has a balance on each path as well, and with it they wanted to explain why heat seems to run only forward. When Tatiana came to Göttingen to study, women were not allowed in the mathematics club. Paul Ehrenfest, who studied there too, fought against this rule until it was changed. They married in 1904 and went on to work together. Whoever looks at their balls for long enough cannot tell whether the film runs forward or backward.

*Source: MacTutor, "Tatiana Ehrenfest-Afanassjewa" and "Paul Ehrenfest".*
