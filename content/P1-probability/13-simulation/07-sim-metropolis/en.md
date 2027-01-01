---
title: Only the Ratios
form: 2
quote: "The room at the end is the best one, until somebody finds the next."
by: "Bodmur, on his corridors"
---

A lead tag hung on each key in Bodmur's hotel, so that nobody would carry the key home by mistake. The better a room was loved, the heavier its tag. A ruler lay across a pencil, and in this way Bodmur compared two tags: one at the left, one at the right, and the pencil pushed along until the ruler was level. Then he read from the lengths how many times heavier the one was than the other.

![Figure 1. Two tags on a ruler. The heavy one hangs at half the distance, so it weighs twice as much.](figs/01-en.svg)

The last guest without a bed was to get a room by lot, and a room with twice the weight should have twice the chance. For this one needs each weight divided by the sum of all. "Then add them up," said Oliver. Bodmur looked down the corridor. He had begun to add several times, he said, but behind the linen room there was always one more door.

## A corridor with four doors

Professor Abel suggested to let the guest look for his room himself, first on paper. The paper guest sleeps in a new room each evening, or in the same one again. He needs no list of the house. He only ever asks next door:

- With a fair number below $\frac12$ he turns to the left, otherwise to the right. If there is a wall, he stays.
- If the next room weighs as much as his own or more, he moves in.
- If it weighs less, he takes a second fair number. He moves if this is below the ratio of the two weights, and otherwise he stays.

They tried it on the first floor, where there are only four doors. The tag of room $2$ is twice as heavy as that of room $1$, the tag of room $3$ three times and that of room $4$ four times. So the weights can be written $1,2,3,4$. Alice knew that this makes $10$, but the paper guest was not told. He knew three ratios, $\frac12$, $\frac23$ and $\frac34$, and he began in room $1$, the worst. So that nobody lost count, the crank was turned twice for each evening, also when the second number was not needed.

| Evening | First number | He asks at | Second number | He sleeps in |
|---:|---|---|---|---:|
| 1 | 0.0164, left | the wall | not needed | 1 |
| 2 | 0.7712, right | room 2 | not needed | 2 |
| 3 | 0.8112, right | room 3 | not needed | 3 |
| 4 | 0.7937, right | room 4 | not needed | 4 |
| 5 | 0.5225, right | the wall | not needed | 4 |
| 6 | 0.3544, left | room 3 | 0.7744, not below 0.75 | 4 |
| 7 | 0.0272, left | room 3 | 0.6014, below 0.75 | 3 |
| 8 | 0.2694, left | room 2 | 0.3704, below 0.667 | 2 |
| 9 | 0.4137, left | room 1 | 0.1662, below 0.5 | 1 |

![Figure 2. The first nine evenings of the paper guest. He climbs to room 4, stays there twice, and comes down again. An orange dot marks an evening on which he stayed where he was.](figs/02-en.svg)

If he only ever moved to better rooms, he would sit in room $4$ for good. But he goes down as well, only more seldom. The chance to accept the room next door can be written on one line:

$$ \text{the smaller of } 1 \text{ and } \frac{\text{weight there}}{\text{weight here}}. $$

## As many over as back

Why should this have anything to do with the weights in the end? Alice sent a thousand paper guests at once and put them into the rooms as they ought to be: $100$, $200$, $300$ and $400$. Then she counted who passes each door in one evening, on the average.

Between room $1$ and room $2$: half of the $100$ in room $1$ turn right, and they all move in, because room $2$ is heavier. That is $50$. Half of the $200$ in room $2$ turn left, and of these $100$ only half move. That is $50$ too. Between rooms $2$ and $3$ it is $100$ to each side, and between $3$ and $4$ it is $150$.

![Figure 3. One thousand guests, placed according to the weights. Through each door as many go over as come back.](figs/03-en.svg)

This is no accident of the four numbers. Take any two neighbours, a light room and a heavy one. In the light one are $L$ guests and in the heavy one $H$, as many as the weights demand. From the light room half set out, and all of them move in. From the heavy room half set out too, but only the share $\frac LH$ of them moves in. These are

$$ \tfrac12 L \quad\text{on the way over and}\quad \tfrac12 H\cdot\frac LH=\tfrac12 L \quad\text{on the way back.} $$

For rooms $1$ and $2$ this is $\frac12\cdot100$ and $\frac12\cdot200\cdot\frac12$, both times $50$. The two numbers are equal, and nobody had to know the sum.

If at each door as many go over as come back, the rooms stay as full as they were. These are weights that stay, like those of the tiger in Chapter 12. There they also learned what follows for one single guest who walks for a long time. If he can get from each room to each other one, then with probability $1$ his shares of the evenings tend to these weights, wherever he began. In practice it looked like this:

| Evenings | Room 1 | Room 2 | Room 3 | Room 4 |
|---:|---:|---:|---:|---:|
| 100 | 0.18 | 0.18 | 0.31 | 0.33 |
| 1000 | 0.117 | 0.224 | 0.314 | 0.345 |
| 10 000 | 0.0957 | 0.2031 | 0.3045 | 0.3967 |
| weight divided by 10 | 0.1 | 0.2 | 0.3 | 0.4 |

The walk gives away even the sum. Room $1$ has about $0.0957$ of the evenings, so all rooms together weigh about $1$ divided by $0.0957$, or $10.4$ times as much as room $1$. The true value is $10$. And if Bodmur finds a fifth door tomorrow with a tag of $5$, then the sum becomes $15$ and all four chances change. The paper guest needs only one new ratio, that between room $4$ and room $5$.

::: {.verse}
**Next Door**

| He asked next door, on either hand,
|     If life was better there.
| If so, he moved. If not, he drew
|     A number that was fair.
|
| And sometimes he would pack and go,
|     And sometimes he would stay,
| And staying was an evening too
|     And got its line that day.
|
| He never knew what all the rooms
|     Together might have weighed.
| He asked two keys, and two again,
|     And so the shares were made.
:::

## Staying counts

Oliver had kept a notebook of his own about the same walk. "If he stays, nothing has happened," he had thought, and he wrote a line only when the guest moved. This happened on $6037$ of the $10\,000$ evenings.

| Room | Goes left | Goes right | Stays | Share in Oliver's notebook |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0.5 | 0.5 | 0.080 |
| 2 | 0.25 | 0.5 | 0.25 | 0.252 |
| 3 | 0.333 | 0.5 | 0.167 | 0.420 |
| 4 | 0.375 | 0 | 0.625 | 0.248 |

![Figure 4. The shares of the evenings, and the shares of the moves. In the notebook of the moves the best room is far too low.](figs/04-en.svg)

In his notebook room $3$ is the best of the house, and room $4$ is no better than room $2$. The reason is in the fourth column. In room $4$ the guest stays with the chance $0.625$, and in room $3$ only with $0.167$. In the good rooms he stays often, and by this one sees that they are good. So a stay is an evening like any other, and the same room gets one more line.

## The fence is too narrow

Room $4$ had the share $0.3967$. Give or take what? Alice took the rule of the evening before. The standard deviation of one evening is the root of $0.3967\cdot0.6033$, about $0.489$. Divided by the root of $10\,000$, and times $1.96$, it gives $0.0096$.

But that rule was for independent rounds. Whoever sleeps in room $4$ tonight will sleep there tomorrow with the chance $0.625$, not $0.4$. The second evening partly repeats the first, so $10\,000$ such evenings tell less than $10\,000$ independent rounds. Therefore she cut the row into $20$ pieces of $500$ evenings. Where he slept many evenings ago makes hardly any difference today, so only the first evenings of a piece still depend on the piece before. The means of the pieces lay between $0.296$ and $0.466$. She treated these $20$ means like $20$ independent rounds, and they gave $0.0182$, nearly twice as much.

![Figure 5. The share of room 4 in each of the 20 pieces. Below them the narrow fence for independent evenings, and the wider one from the pieces.](figs/05-en.svg)

## The broom cupboard

On the second floor there are two good rooms at the left and two good rooms at the right, all with the weight $1000$. Between them is a broom cupboard with the weight $1$, and there is no other way across. The paper guest began in room $1$. After $2000$ evenings he had slept $1016$ times in room $1$ and $984$ times in room $2$. The pieces agreed well with each other, and nothing in the row looked wrong. But he had not yet seen half of the floor.

![Figure 6. The first 5000 evenings on the second floor. On evening 2267 the guest gets into the cupboard, and from there to the other side. On evening 3400 he looks into it once more and turns back.](figs/06-en.svg)

From room $2$ he gets into the cupboard only with the chance $\frac12\cdot\frac1{1000}$. That he will cross some day is certain. But the theorem does not say when, and even after $40\,000$ evenings he had spent $0.79$ of them on the left, where it should be nearly $0.5$. His row cannot warn anybody of rooms that he has not seen. For this reason one begins such walks in several places and compares them. One may also let him ask further away: at the next door or at the one after it, to the left or to the right, each of the four with the chance $\frac14$. Then he can go from room $2$ straight to room $4$, past the cupboard. Only one thing must be kept: from here to there he must ask with the same chance as from there to here.

## The road so far

![Figure 7. From two lead tags to the shares of all rooms.](figs/07-en.svg)

The real guest had been sitting on his suitcase all this time. For him they chose the corridor behind the linen room, where Bodmur had given up adding. It has twelve doors, and Bodmur read eleven ratios from his ruler, each tag against the one before it:

$$ 2,\ \tfrac34,\ 2,\ \tfrac23,\ \tfrac12,\ \tfrac32,\ 2,\ \tfrac56,\ \tfrac45,\ \tfrac32,\ \tfrac12. $$

How long must the paper guest walk until it no longer matters where he began? They calculated his chances from these ratios twice, once for a start at the first door and once for a start at the last. After $100$ evenings the two answers still differed by as much as $0.03$. After $500$ evenings they agreed for each room to five places. So they wrote on the wall, before anybody turned the crank: *begin at door 1, new start 1953, evening 500 counts.*

On evening $500$ the paper guest slept behind door $12$, and the real one took his key. "The last room of the corridor," said Oliver. "So far," said Bodmur.

When the guest was gone, two sheets of paper lay on the counter. On each of them somebody had written down two hundred throws of a coin. One guest swore that he had thrown both. Bodmur believed only one of them. Can one see from a page whether chance has written it?

## The mathematical secret

There are finitely many rooms, and room $i$ has a weight $w_i>0$. Of these one knows only the ratios. From room $i$ one asks at room $j$ with the chance $q_{ij}$, and it is as large as the way back: $q_{ij}=q_{ji}$.

> **The walk:** go from $i$ to the room $j$ that was asked with the chance
>
> $$ \min\left(1,\frac{w_j}{w_i}\right), $$
>
> and otherwise stay in $i$ and count $i$ once more.
>
> **Balance:** for each two rooms $w_i\,p_{ij}=w_j\,p_{ji}$, where $p_{ij}$ is the chance to go from $i$ to $j$ in one step. So the shares $\frac{w_i}{w_1+w_2+\dots}$ stay as they are.
>
> **In the long run:** if one can ask one's way from each room to each other one, then with probability $1$ the shares of the evenings tend to these numbers.

Read $\min$ as "the smaller of the two". The balance has one line of proof: both sides are $q_{ij}$ times the smaller one of $w_i$ and $w_j$. That one *single* evening far along the walk has nearly the right chances needs one thing more, namely that the walk has no fixed rhythm. One room in which it sometimes stays is enough for this, as in Chapter 12. The method also works with a density in place of the weights: from a point one proposes another point nearby and compares the two heights. It needs no lid above the curve as in tale 4. So it still helps where many numbers must be drawn at once and nearly every pea would miss. For the error one takes pieces that are much longer than the memory of the walk; with $20$ pieces, $2.09$ in place of $1.96$ is more careful. In books this is the *Metropolis algorithm*.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ratios | Two tags on a ruler | To draw without knowing the sum |
| Balance | As many over as back | To see that the shares stay |
| Staying counts | Oliver's notebook | Not to rob the best room |
| Pieces | 20 times 500 evenings | To get an error that is not too small |
| Broom cupboard | Two wings and a narrow way | To be careful with a calm row |

## Think about it

1. After a long walk, room $1$ has the share $0.05$ of the evenings. Its tag weighs $20$ grams. How much do all tags weigh together, about?
2. Four rooms in a row have equal weights. Oliver finds the walls silly: in the end rooms his guest tosses no coin and always asks inside. Which rooms are now too full? Try it with $600$ guests.
3. A walk accepts nearly every room that it asks at. Oliver thinks that this is a good sign. Think of a corridor with a thousand rooms whose weights are nearly equal. What is slow there?

::: {.answers}
**Answers.** 1. The share is the weight divided by the sum, so the sum is about $\frac{20}{0.05}=400$ grams. 2. The two in the middle. With $100,200,200,100$ guests it stays as it is: at the first door $100$ go to the right and half of $200$ come back, and at the middle door it is $100$ each way. The end rooms ask next door with the chance $1$, but the way back is asked only with $\frac12$, so the condition is broken. 3. The guest moves nearly each evening, but only by one door, to the left as often as to the right. In $n$ evenings he usually gets only about $\sqrt n$ doors away, so for a thousand rooms he needs about a million evenings. Larger steps help, even if more of them are refused.
:::

## History notes

**Two hundred and twenty-four discs.** In 1953 Nicholas Metropolis, Arianna and Marshall Rosenbluth, and Augusta and Edward Teller published this walk. They wanted to know how a substance behaves under pressure. For this they placed $224$ small discs in a square and moved one after the other by a little bit of chance. If a move was not allowed, the old position counted once more. The machine was called MANIAC and needed about three minutes to move all discs once. The random numbers came from the middle of squared numbers, the recipe of von Neumann.

*Source: N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller and E. Teller, Equation of State Calculations by Fast Computing Machines, Journal of Chemical Physics 21, 1953, pages 1087 to 1092.*

**Six hundred dimensions.** W. Keith Hastings had worked for a computer firm in Toronto before he became a statistician. Later, at the university there, chemists asked him for advice who used the walk of Metropolis. A system of only $100$ particles with $6$ numbers for each had $600$ dimensions. When he saw how easily such a walk gives samples there, he gave all his time to it. His paper of 1970 also allows that one asks from here to there more often than from there to here, and it corrects the ratio for that.

*Source: Jeffrey S. Rosenthal, W. K. Hastings, Statistician and Developer of the Metropolis-Hastings Algorithm, 2005, probability.ca.*
