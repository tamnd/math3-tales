---
title: The Same Chances, Another Story
form: 2
quote: I know each passenger by his feet. The cleanest ones belong to those who are not there.
by: The boy who scrubs the plank
---

At six in the morning the ferryman bowed to two passengers who were not there, and gave each of them a dry cushion. Then he shouted "GOOD DAY!" at an empty bench, waited a polite moment for the answer and cast off.

"Rehearsal," he said when he noticed Oliver, and he said it as loudly as everything else. A noon ferry has to go smoothly, so he rehearses it. How many passengers does he rehearse with? That is decided by an old tea tin. In it lie eight tickets with the numbers 0, 1, 1, 1, 2, 2, 2 and 3. He draws one, looks at it, puts it back and carries that many cushions.

Oliver thought this was cheating. On the ticket there is no washerwoman, no tuner and no goose. How can a tea tin know what will happen at noon?

## Eight bags of sand

The tin comes from a piece of work that they had done the day before. At noon the washerwoman, the piano tuner and the woman with the two geese may come. Each comes on half of the days and none of them asks the others, so there are eight stories with the chance $\tfrac18$ each. The ferryman counts the passengers in each story.

Alice filled eight small bags with sand, all with the same weight, and laid one on each story card. Together they were the whole chance, so each bag was one eighth of it. Then she read the number of a card and carried the bag from the card to a shelf with this number. She did this eight times.

![Figure 1. Each bag of sand leaves its story and goes to the number of the story. In the end, one bag lies at 0, three at 1, three at 2 and one at 3.](figs/01-en.svg)

When the last bag had moved, she did something bold. She put the cards into the stove. Now the shelf had to answer alone.

Nothing was missing. "Exactly two passengers?" Three bags, $\tfrac38$. "At most one?" One bag and three bags, $\tfrac48$. "More than half a passenger and at most two and a half?" That was Oliver, who wanted to catch the shelf out. But between a half and two and a half lie six bags, and the answer is $\tfrac68$.

![Figure 2. Any piece of the shelf has a chance: the sand that lies in it.](figs/02-en.svg)

This shelf with its weights is called the **distribution** of the number of passengers. It tells, for each set of numbers, how much of the chance lies in it. It does not say which story stood behind a number.

## The queue in the evening

In the evening another ferry leaves, and no washerwoman takes it. The baker sends apprentices with bread to the other shore. How many he sends has nothing to do with bread. He cannot make up his mind, and so each evening he draws one of eight cards and does as it says: 0, 1, 1, 1, 2, 2, 2, 3.

So the evening has eight stories too, but no streets and no geese come into them, only a pack of cards. Alice took eight new bags, one for each card of the baker, and carried them to a second shelf.

![Figure 3. Two different kinds of stories, and two shelves that nobody can tell apart.](figs/03-en.svg)

| Passengers | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Chance at noon | 1/8 | 3/8 | 3/8 | 1/8 |
| Chance in the evening | 1/8 | 3/8 | 3/8 | 1/8 |

One says: the two numbers **have the same distribution**. For the ferryman this is a comfort. One tin is enough for both rehearsals.

## Oliver saves himself a walk

Oliver drew a conclusion from it. If two things have the same table, they are the same thing. So whoever knows the noon knows the evening too, and need not go down to the quay to count. On Monday three passengers came at noon. Oliver put three dry cushions into the evening boat, wrote "3" on the slate and went home to bed early.

One apprentice came. He was a well brought up boy and did not want to hurt anybody's feelings, so he sat on all three cushions, one on top of the other, and held on to the mast.

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---:|---:|---:|---:|---:|---:|---:|
| Noon | 3 | 2 | 1 | 0 | 1 | 2 | 2 |
| Evening | 1 | 2 | 2 | 1 | 1 | 0 | 1 |

In this week the two numbers were equal on two days. How likely is it that they are equal? The table with the chances does not say it yet. One has to know what noon and evening have to do with each other. The ferryman assumes: nothing. The washerwoman does not know what the baker draws. So nobody comes at noon on an eighth of the days, on average, and also on an eighth of *these* days nobody comes in the evening. That is why the chances of independent things are multiplied: "0 and 0" has the chance $\tfrac18\cdot\tfrac18=\tfrac1{64}$, "1 and 1" has $\tfrac38\cdot\tfrac38=\tfrac9{64}$, and so on:

$$\tfrac1{64}+\tfrac9{64}+\tfrac9{64}+\tfrac1{64}=\tfrac{20}{64}=\tfrac5{16}$$

![Figure 4. All 64 pairs of a noon story and an evening card. Only in the 20 blue cells are the two numbers equal.](figs/04-en.svg)

So the same number at noon and in the evening has a chance of 5 in 16. Different numbers are more likely than equal ones, although the two tables agree in each place.

## Passengers and empty cushions

It can be worse still. The boat has exactly three cushions. If $X$ passengers come, $3-X$ cushions stay empty. How is the number of empty cushions distributed?

If nobody comes, three cushions are empty, and this has the chance $\tfrac18$. If one person comes, two are empty: $\tfrac38$. If two come, one is empty: $\tfrac38$. If three come, none is: $\tfrac18$. It is the same shelf for the third time.

![Figure 5. Passengers and empty cushions are always three together. Both numbers have the same distribution, and in no story are they equal.](figs/05-en.svg)

But this time the two numbers are *never* equal. They add up to 3, and to be equal, each of them would have to be one and a half. So there are pairs with the same distribution that are always equal, for example $X$ and $X$ itself. There are pairs that are never equal, and there are noon and evening in between. **Two distributions, each for itself, do not say how the two numbers belong together.** For this one needs a common table, and it gets its own place in chapter 7.

Twice the number of passengers, on the other hand, has another distribution, because its bags lie at 0, 2, 4 and 6.

## Who needs a washerwoman?

Now the tea tin. Take the eight tickets themselves as the stories, each with the chance $\tfrac18$. The rule is the shortest one there is: read what is on the ticket. Then one bag goes to 0, three go to 1, three to 2 and one to 3.

![Figure 6. The tin is a story too. One draws a ticket and reads it, and the shelf of the noon ferry comes out.](figs/06-en.svg)

With equal tickets one can copy each shelf whose weights are fractions. For a weight such as $1/\sqrt2$ no number of tickets is right. But the trick works without tickets too. Take the places of the shelf themselves as the stories, each piece of the shelf with the weight that lies on it, and as the rule: read the place. The number that comes out has exactly this shelf as its distribution. How one really draws a place on a shelf without gaps is the question of tale 3.7.

So one may speak of a distribution without knowing any story for it. Famous distributions have names of their own, and some of them come back in chapters 5 and 6.

Oliver was right about one thing. The tin does not know what will happen at noon. It may give a two on a day on which nobody comes. It only gives each number with the right chance.

## The road so far

![Figure 7. From the stories to the shelf, and from the shelf back to a number that one can draw.](figs/07-en.svg)

::: {.verse}
**Rehearsal at Six**

| At six o'clock the boat is bare.
| He bows to two who are not there.
| He plumps a cushion for the one
| And turns the other to the sun.
|
| The tin said two. The tin will do:
| At noon it may be truly two,
| Or one, or three, or none at all.
| The tin has tickets for them all.
|
| He does not know yet who will ride,
| But lays the cushions side by side,
| Then lifts his hat and shouts "GOOD DAY!"
| To both of them, and sails away.
:::

For passengers, eight tickets are enough. But in the afternoon the ferryman waits for a ship, and a ship can come at any moment, at 4.31 or a second later. How does one write a shelf that has no end of places?

## The mathematical secret

> Let $X$ be a random variable on $\Omega$ with the chance $\mathbb P$. The **distribution** of $X$ gives to each set $B$ of numbers that one can ask about the chance
>
> $$\mu_X(B)=\mathbb P(X\in B).$$
>
> $\mu_X$ obeys the three rules of a probability, now on the line $\mathbb R$.
>
> $X$ and $Y$ **have the same distribution** if $\mathbb P(X\in B)=\mathbb P(Y\in B)$ for each such $B$. This does not mean $X=Y$, and it does not say how $X$ and $Y$ belong together.
>
> Each probability on $\mathbb R$ is the distribution of a random variable: take $\Omega=\mathbb R$ with this probability, and $X(\omega)=\omega$, the rule "read the place".

How to read the signs: $\mu$ is the Greek letter mu, and $\mu_X(B)$ is the sand that lies in the piece $B$ of the shelf. $\{X\in B\}$ is the bag of all stories whose number lies in $B$. The three rules are those of tale 1.3: no weight is below 0, all together have the weight 1, and pieces without a common part may be added, also endlessly many of them. They hold on the shelf because they held for the stories: separate pieces of the shelf come from separate bags of stories.

"The sets that one can ask about" are all intervals, and all sets that one gets from them by joining, by taking what is left over, and by doing this again, also with an endless list of sets. The handbook calls them the Borel sets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Distribution | Bags of sand on a shelf | Answer each question about the number, without the stories |
| The same distribution | Noon and evening | One tin for two queues |
| Not equal | The apprentice on three cushions | Do not take the same table for the same number |
| Never equal | Passengers and empty cushions | See that two tables say nothing about the pair |
| A number for each table | The tea tin | Rehearse something without knowing its story |

## Think about it

1. A fair die shows $X$. On its bottom side is $7-X$. Do the two numbers have the same distribution? How likely is it that they are equal?
2. The ferryman loses the ticket with the 0. Which distribution does the tin have now, and why is it wrong for the noon?
3. The washerwoman comes on each noon with the chance $\tfrac12$, independent of all other noons. Let $T$ be the number of the first noon on which she comes. How much sand lies on 1, 2, 3 and 4, and how much on all numbers from 5 on?

::: {.answers}
**Answers.** 1. Yes. Each number from 1 to 6 has the chance $\tfrac16$ on the top and also at the bottom. They are never equal, because $X=7-X$ would mean $X=3\tfrac12$. 2. Seven tickets are left, each with the chance $\tfrac17$: on 1 and on 2 lie $\tfrac37$, on 3 lies $\tfrac17$, on 0 nothing. The day on which nobody comes would never be rehearsed. 3. For the noon $n$ she must stay away $n-1$ times and then come, so the chance is $\tfrac12$ multiplied $n$ times: $\tfrac12$, $\tfrac14$, $\tfrac18$, $\tfrac1{16}$. Together these are $\tfrac{15}{16}$. For all numbers from 5 on, $\tfrac1{16}$ is left: she stays away four times in a row.
:::

## History notes

**A fair coin from a bent one.** In 1951 a short report by John von Neumann was printed about ways to make random digits. One of them needs only a coin that is not fair. Throw it twice. If both throws show the same side, throw them away and begin again. If heads comes first and then tails, count it as heads, and if tails comes first, count it as tails. With a coin that shows heads with the chance 0.7, and with independent throws, the first story has the chance $0.7\cdot0.3=0.21$ and the second has $0.3\cdot0.7=0.21$. The price is a number of wasted throws: von Neumann notes that the method is at most 25 percent as efficient as ordinary tossing. Two different stories have the same chance, and for a fair coin nothing more is needed.

*Source: J. von Neumann, "Various Techniques Used in Connection With Random Digits", summary by G. E. Forsythe, National Bureau of Standards, Applied Mathematics Series 12, 1951, pages 36 to 38. We opened a reprint, which prints Series 3, on 31 December 2026.*
