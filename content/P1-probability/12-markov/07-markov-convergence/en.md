---
title: Two Paper Tigers
form: 2
quote: "After three weeks nobody can tell any more what I was angry about. I cannot either, and I am still angry."
by: "The customs officer, on a Friday"
---

On Tuesday morning the telescope showed nothing. Murloda turned its ring in and out, but it was white in there from edge to edge, and somewhere below the gong it was dripping. She wrote the date into the book and left the rest of the line empty.

"Why don't you write 'garden'?" asked Oliver. It had been right more often than anything else.

"I write down where it was," said Murloda. "Today I don't know."

On Wednesday the line stayed empty too. So the last print that anybody had seen was the one of Monday, in the garden. For Tuesday it had still been worth something, because after a night in the garden the tiger is there again with the chance $\frac12$. And now? How long is such a print good for? Some day it must be worth nothing, said Oliver. Never, said Alice, because each day depends on the day before it, and so on, back to Monday. Which of the two is right? Make a guess before you read on.

::: {.verse}
**Fog**

| The river stood up in the night
|     And walked into the town.
| It put out every street lamp's light
|     And let the bridge go down.
|
| The baker finds his door by smell,
|     The postman by the wall,
| And prints there may be, who can tell?
|     The fog lies on them all.
:::

## What a print is worth

Alice wanted to measure it, and she wanted to do it in bets.

Oliver was to pretend that he had slept through Monday. He knew the rule and the five weights of tale 12.6, but not the print. Alice knew the print. A bet goes like this: one names some of the five places and wins if the tiger is in one of them. If the chances of Alice and Oliver are almost the same for each bet, then the print is worth almost nothing.

For Tuesday Alice had $\frac12$ for the garden and $\frac18$ for each other place. Oliver had $\frac25$ and four times $\frac3{20}$. In the bet on the garden Alice's chance is larger by $\frac12-\frac25=\frac1{10}$. In the bet on the garden or the tea house it is larger only by $\frac58-\frac{11}{20}=\frac3{40}$, since for the tea house Oliver has the larger chance. In the bet on the four places without the garden Oliver is ahead, by $\frac1{10}$ again. Each of the five places is either in the bet or not, which makes $2\cdot2\cdot2\cdot2\cdot2=32$ bets. The two silly ones, on no place and on all five, are counted too. In none of them is the difference larger than $\frac1{10}$.

This largest difference is called the **distance** of the two rows of chances. One finds it by betting on all places at which Alice has the larger chance. Each such place adds something to her lead, and each other place would take something away. If one bets on all the places at which Oliver is ahead, one gets the same number.

![Figure 1. The chances for Tuesday, with the print and without it. The garden alone gives the largest difference.](figs/01-en.svg)

For the later mornings Alice needed only one number. Let $x$ be her chance for the garden. The other four places share the rest equally, so the garden stays the best bet. After one more night her chance is

$$\tfrac12x+\tfrac13(1-x)=\tfrac13+\tfrac16x.$$

Oliver's $\frac25$ goes through the same calculation and comes out as $\frac25$. In the difference of the two the $\frac13$ falls away, and only a sixth of the old difference is left:

| Morning | nights since the print | garden, Alice | garden, Oliver | distance |
|---|:---:|:---:|:---:|:---:|
| Monday | 0 | 1.0000 | 0.4000 | 3/5 |
| Tuesday | 1 | 0.5000 | 0.4000 | 1/10 |
| Wednesday | 2 | 0.4167 | 0.4000 | 1/60 |
| Thursday | 3 | 0.4028 | 0.4000 | 1/360 |
| Friday | 4 | 0.4005 | 0.4000 | 1/2160 |

So Alice was right: the distance never becomes $0$. But Oliver was not far off. After nine nights it is less than one in sixteen million, and for this nobody will wash one plate more or less.

After a print at the tea house the forgetting is slower, because on the next morning the tiger is certainly not at the tea house and not at the orchard. The distances are then $\frac{17}{20}$, $\frac{11}{30}$, and after that about $0.23$ and $0.15$. (Here a machine went through the table, night by night.)

![Figure 2. The distance to the five weights, night after night, for a print in the garden and for a print at the tea house.](figs/02-en.svg)

## The one that does not forget

Alice was not content. The factor $\frac16$ came from this one table. And the tin tiger on the tower clock does not forget at all. Its four doors have the weight $\frac14$ each. If one has seen it at the tea house, then after each even number of mornings it is at the tea house or at the orchard, with chance $1$. The weights give this bet $\frac12$. The distance is $\frac12$ after two mornings, and it is $\frac12$ after a hundred.

So a walk need not forget where it started. Why does the real tiger do so? Alice wanted a reason that one can see, and that also fits other tables.

## Two tigers of paper

On Thursday Murloda cut two tigers out of the paper bag in which the beans had been. Alice put hers on the garden, where the last print was. Oliver's tiger was not to know anything about the print. So he wrote twenty slips, eight with "garden" and three with each other place, and drew one. It said "orchard". In this way his tiger starts with the five weights. And these weights do not change in a night, as tale 12.6 showed. So whoever has not seen the slips gives Oliver's tiger the same five weights on each later night too.

Then they let both tigers walk by the rule, each with its own coin and its own die. On the table a night lasts one minute.

| Nights | 0 | 1 | 2 | 3 | 4 |
|---|:---:|:---:|:---:|:---:|:---:|
| Alice's tiger | garden | kite loft | tea house | ferry | tea house |
| Oliver's tiger | orchard | garden | orchard | kite loft | tea house |

![Figure 3. The ways of the two paper tigers. After the fourth night both are at the tea house.](figs/03-en.svg)

Oliver was already reaching for his coin when Alice held his sleeve.

"If somebody came in now, could he tell which of them started in the garden?" she asked.

He could not. The rule only looks at where a tiger stands, and both stood at the same place. For everything that comes, both have the same chances. So one coin and one die are enough for the two, and Oliver tied their front paws together with a thread. From now on they go hand in hand, or paw in paw.

Alice's tiger is still a proper tiger. Taken by itself, it makes each step by the rule, first with its own coin and later with the shared one. The same goes for Oliver's.

![Figure 4. From here on, one step is a step for both.](figs/04-en.svg)

Now think of any bet on a later morning. If the two have met by then, they are at the same place, and they both win or they both lose. One of them can win alone only if they have not met yet. So the chances of the two can differ, in each bet, by at most the chance that they have not met:

$$\text{distance}\ \le\ \text{chance that they have not met yet}$$

And since Oliver's tiger has the five weights every night, this is the same distance as in the table above: what the print is still worth.

## They keep running into each other

How likely is it that two tigers who stand apart are at the same place after the next night? There are three cases.

| They stand | They can meet | Chance |
|---|---|:---:|
| in the garden and at one other place | in the garden, or at the two neighbours of the other place | $\frac12\cdot\frac13+2\cdot\frac18\cdot\frac13=\frac14$ |
| opposite each other on the ring | in the garden or at the two places between them | $3\cdot\frac13\cdot\frac13=\frac13$ |
| side by side on the ring | only in the garden | $\frac13\cdot\frac13=\frac19$ |

So wherever they stand, they meet with a chance of at least $\frac19$. The chance that they have not met after $n$ nights is therefore at most $\left(\frac89\right)^n$, and for 30 nights this is already less than $0.03$. That is all one needs. The start is forgotten.

The bound is rough. In truth the two find each other sooner. Oliver's slip says "garden" with the chance $\frac25$, and otherwise the two are still apart after the first night with the chance $\frac34$. This makes $\frac35\cdot\frac34=0.45$. For the nights after that one needs a list of all pairs of places, and we left it to a machine: about $0.35$ after two nights and $0.27$ after three. The distance is much smaller still.

![Figure 5. The chance that the paper tigers have not met yet, and the distance of the chances. The bar for the distance is never the higher one.](figs/05-en.svg)

The factor $\frac16$ did not appear in this reason, and so it also fits other tables. Take any walk with finitely many places that gets from each to each and has no rhythm. By tale 12.3 there is a number $N$ of nights after which each place is possible from each place. So two tigers, wherever they stand, meet within $N$ nights with some chance that is not $0$, and this chance comes again and again.

And two tin tigers? If one starts at the tea house and the other at the kite loft, they change sides every morning, both of them, and they never meet.

![Figure 6. Two tin tigers. When one is on a blue door, the other is on an orange one.](figs/06-en.svg)

## The road so far

![Figure 7. From an empty line in the book to five weights.](figs/07-en.svg)

"Then in the end it lies down on its five weights, like on five cushions," said Oliver.

But the paper tigers did not lie down. With their paws tied they went on to the kite loft, to the garden, once more to the garden, to the ferry. What comes to rest is the row of chances. The tiger goes on walking, and somewhere out there in the white the real one did the same.

::: {.verse}
**Two Paper Tigers**

| One started at the garden gate,
|     The other by a tree.
| Each tossed a coin and did not wait
|     For any company.
|
| They met at tea. A thread was wound
|     Around two paws, and so
| They walk together, round and round.
|     Which came from where? Who'd know?
:::

Nine mornings long the line in the book stayed empty. On the table the paper tigers had long since gone to sleep at the ferry, still with their paws tied.

"Monday is used up," said Alice. "All we have left is five numbers."

"And it must be hungry by now," said Murloda.

What can one do for a tiger that nobody sees, with nothing but five weights?

## The mathematical secret

> Let $\mu$ and $\nu$ be two distributions on the same places. Their **distance** (in full: total variation distance) is the largest difference in any bet $B$:
>
> $$d(\mu,\nu)=\max_B|\mu(B)-\nu(B)|=\frac12\sum_j|\mu(j)-\nu(j)|.$$
>
> **Two walks together (coupling).** Let two walks start with $\mu$ and with $\nu$, follow the same table $P$, and go on together as soon as they meet. Then
>
> $$d(\mu P^n,\nu P^n)\le\mathbb P(\text{they have not met after }n\text{ steps}).$$
>
> **Convergence theorem.** If a chain has finitely many places, is irreducible and has the period $1$, and $\pi$ is its stationary distribution, then there are numbers $C$ and $\alpha<1$ such that for each start $\mu$ and all $n\ge0$
>
> $$d(\mu P^n,\pi)\le C\,\alpha^n.$$

How to read the signs: the Greek letters $\mu$ and $\nu$ (say "mew" and "new") are rows of chances, and $\mu(B)$ is the sum of the chances of the places in $B$. $\mu P^n$ is the row after $n$ steps, as in tale 12.2. The letter $\alpha$ is "alpha". $P$ is the table, and $\mathbb P$ is the sign for a chance, as in tale 12.1. Why the $\frac12$? Both rows have the sum $1$. So what $\mu$ has more than $\nu$ at some places is exactly what $\nu$ has more at the others. The sum on the right adds up both parts, and the distance is one of them.

For the tiger one may take $C=1$ and $\alpha=\frac89$. The handbook does the last step for all chains of this kind. The theorem speaks about chances. It does not say that the walk itself comes to rest.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Distance of two rows | The bet in which Alice is furthest ahead of Oliver | Say how much a piece of news is worth |
| Coupling | Two paper tigers with a thread around their paws | Compare two rows without knowing them |
| The start is forgotten | They meet with chance at least $\frac19$ each night | Use the five weights when the news is old |
| No forgetting | Two tin tigers that never meet | Look for a rhythm first |
| A rough bound | $\left(\frac89\right)^n$ for not having met | Say after how many nights it is surely enough |

## Think about it

1. A print was seen at the tea house. For the next morning Alice has $\frac13$ each for the garden, the kite loft and the ferry. In which bet does she differ most from the five weights, and by how much?
2. The lamp of tale 12.6: if it is on, it is off the next evening with the chance $\frac14$. If it is off, it is on the next evening with the chance $\frac12$. The weight of "on" is $\frac23$. Tonight it is on. By what is the distance to the weights divided on each evening? After how many evenings is it less than $\frac1{1000}$?
3. Two moths fly on a ring of six lamps, each by its own coin to the left or to the right. They start at neighbouring lamps. Can they meet at a lamp? What changes if each moth, on each evening, first tosses a coin whether it stays?

::: {.answers}
**Answers.** 1. She has more at the kite loft and at the ferry, by $\frac13-\frac3{20}=\frac{11}{60}$ each. The bet on these two places gives $\frac{11}{30}$. In the garden she has less than $\frac25$. 2. If $x$ is the chance of "on", then the next one is $\frac34x+\frac12(1-x)=\frac12+\frac14x$. So the distance is divided by $4$. It starts with $\frac13$, and after $n$ evenings it is $\frac13\cdot\frac1{4^n}$. For $n=4$ this is $\frac1{768}$, for $n=5$ it is $\frac1{3072}$. So it takes five evenings. 3. No. Number the lamps from 1 to 6. One moth is at an even lamp and the other at an odd one, and on each evening both change from even to odd or back. If each may also stay, then one can stay while the other flies to it, and already on the first evening they can meet. There is no rhythm any more, and by the theorem the start is forgotten.
:::

## History notes

**The file that waited for sixty years.** Wolfgang Doeblin was born in Berlin in 1915. His father was Alfred Döblin, who wrote the novel "Berlin Alexanderplatz". The family fled to Paris, and there he took his doctor's degree in 1938. In the same year he let two chains walk until they meet. Few people paid attention to this before the 1970s. Today it is a tool that everybody in this field uses. As a soldier he went on with mathematics, and in February 1940 he sent a sealed file to the Academy of Sciences in Paris. He died in June of that year. The file was opened in May 2000.

*Source: MacTutor, "Wolfgang Doeblin". W. Doeblin, Mathématique de l'Union Interbalkanique 2 (1938), 77-105.*

**Seven shuffles.** To shuffle cards is a walk too. Its places are all orders of the 52 cards, and in the end each order has the same weight. In 1992 Dave Bayer and Persi Diaconis worked out the distance for the common shuffle in which two halves run into each other. After seven shuffles it is about $0.33$, and from there on each further shuffle makes it about half as large. The New York Times had already written about it on 9 January 1990. Whether $0.33$ is small enough depends on what one plays for.

*Source: D. A. Levin, Y. Peres, E. Wilmer, "Markov Chains and Mixing Times", chapter 8. D. Bayer, P. Diaconis, Annals of Applied Probability 2 (1992), 294-313.*
