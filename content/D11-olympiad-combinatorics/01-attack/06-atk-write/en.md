---
title: The Answer without a Tick
form: 2
quote: "They have never agreed about anything, and I stand between them."
by: "The post in the middle of a balance"
---

Oliver found his card at once, because it was the one without a tick. He had handed it in that morning, in the hall with the large balance, and had thought about it with pleasure all day. Now it hung on the board beside another card about the same puzzle, which was signed with a K and had a tick as long as a hand. Talbrisk, who reads every answer himself, was standing in front of them with chalk behind both ears. The puzzle was printed above the cards.

*Here are weights of 1, 2, 3 and so on up to n kilograms, one of each kind. Put all of them on the two pans of a balance so that both pans are equally heavy. For which numbers n can this be done?*

![Figure 1. The balance, and the weights for n = 5. All five have to go on the pans.](figs/01-en.svg)

Cut slips of paper, write the numbers $1$, $2$, $3$ on them and try it. Then take the $4$ as well, and then the $5$. Which numbers of weights would you write on your card? And what else would you write on it?

## What stood on Oliver's card

It was not a careless card. He had worked on it for two hours.

*It works for 3, 4, 7, 8, 11, 12, 15, 16 and so on. 1+2=3, and 1+4=2+3, and 1+2+4+7=3+5+6, and 1+4+5+8=2+3+6+7. I also did 11, 12, 15 and 16. For 5, 6, 9 and 10 I tried for a very long time, and it does not work.*

"But it is all true!" said Oliver. Talbrisk agreed that it was all true, and that K had the same numbers. What was missing he did not say. He took off his hat and looked for somebody to give it to.

Professor Abel put it on. From now on, he said, he was the most suspicious reader in the world. He had never met Oliver, he did not know how long two hours were, and he had only the card. He read the first line and put his finger on "and so on". Does it work for $100$?

Oliver had not tried $100$. But it went like that all the time, two that work and two that do not! On the hoop a thing had gone on five times as well, said Alice, and at the sixth peg it had stopped. Eight examples are eight examples.

Then the finger went to the last line. Oliver had tried five weights a very long time. How many ways had he tried? Nine. And how many are there?

Each weight goes on one of two pans, so there are $2\cdot2\cdot2\cdot2\cdot2=32$ ways. If one changes the two pans, nothing new comes, and this leaves $16$. So for five weights one *could* go through all of them.

![Figure 2. All sixteen ways to put five weights on two pans. Under each way stands what the pans carry.](figs/02-en.svg)

Nowhere are the two numbers equal. So for $n=5$ the matter is settled, and Oliver was right. But the card speaks of all numbers, and the next one is $6$ with $32$ ways. For fifty weights there are

$$2^{49}=562\,949\,953\,421\,312$$

ways, and at one way in each second this takes more than seventeen million years. One can never come to an end like this, for there is always a next number. A hundred failed tries prove nothing about the hundred and first.

Oliver took his card down and turned it over. The back was still empty.

## For every number on the list

First the "and so on". Alice laid the four slips for $n=4$ on the floor, with $1$ and $4$ on one side and $2$ and $3$ on the other. Then she laid the next four below them: $5$ and $8$ on one side, $6$ and $7$ on the other. Both have $13$.

That is no luck. In any four numbers that follow each other, the two outer ones weigh as much as the two inner ones:

$$a+(a+3)=(a+1)+(a+2) .$$

So four more weights never disturb a balance that is in order. From $4$ one comes to $8$, to $12$, and after twenty-five such blocks to $100$. And from $3$, where $1+2=3$, one comes to $7$, to $11$ and to $99$.

![Figure 3. Eleven and twelve weights, divided in blocks of four. The orange ones go on one pan and the white ones on the other.](figs/03-en.svg)

Now the examples are no longer needed. A rule has taken their place, which says for each number on the list what to do with each weight.

## For every other number

And the others? No amount of trying will help here. There must be a reason that catches every way at once, also those that nobody has thought of.

Suppose somebody comes and says that it can be done. Then the same weight lies on both pans, and all weights together are twice this. So the total is *even*. Five weights have a total of $1+2+3+4+5=15$, and $15$ is odd. All sixteen ways are finished with this one sentence.

| Weights up to | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Total | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 | 45 | 55 |
| Even or odd | odd | odd | even | even | odd | odd | even | even | odd | odd |

Again there is a pattern, and again the hat asked whether it goes on. This time Oliver was ready for it. Four weights that follow each other weigh

$$a+(a+1)+(a+2)+(a+3)=4a+6 ,$$

and that is even for each $a$. To add an even number does not change whether a total is even or odd. For $1$ and $2$ weights the total is odd, and so it is odd for $5$ and $6$, for $9$ and $10$, and for ever after in steps of four. There it cannot be done.

![Figure 4. The total in pairs of kilograms. For 5 and 6 weights one kilogram has no partner, for 7 and 8 each has one.](figs/04-en.svg)

Each number is now on one of the two lists. Nothing has been left out between them, and the card is complete.

## The new card

| What the reader asks | On the old card | On the new card |
|---|---|---|
| Which numbers? | 3, 4, 7, 8 "and so on" | All numbers that leave the remainder $3$ or $0$ when one divides by $4$ |
| How, for each of them? | Eight examples | Begin with $1+2=3$ or $1+4=2+3$. Then from each four the outer ones left, the inner ones right |
| Why no others? | "I tried for a very long time" | Both pans equal means an even total. For the other numbers it is odd |

The new card was not much longer than the old one. Talbrisk read it, took a chalk from behind his left ear and made a tick that went over the edge of the card. Abel, however, went on being suspicious. He wanted to know who had counted the pans, and whether the chalk was really white, until Alice took the hat off him.

::: {.verse}
**The Reader in the Hat**

| He does not know you, nor your face,
|     He only has your card.
| He asks at every empty place,
|     And nodding he finds hard.
|
| You tell him "and so on", and he
|     Asks, "What of ninety-one?"
| You tell him that it cannot be,
|     He asks what you have done.
|
| But if the card has every part
|     And says why each is true,
| He takes the hat off, for his art
|     Has nothing left to do.
:::

One recognises such a puzzle by the question. It says "for which", or "find all". Then an answer has three parts: **the list**, **the way to do it** for each thing on the list, and **the reason** why nothing else belongs to it. The question "how many at most" has the same three parts: the number, an example that reaches it, and the reason why nobody gets more. If a card says "show that", the first part is printed already, and the reasons are what one has to write.

## A card that looked good

Below the two hung a third card, in beautiful letters. It had the right list as well, and one single reason: "It works whenever the total is even."

That sounds like the new card, but it turns the sentence round. We saw that the total *must* be even. Is that enough? Take three other weights, $1$, $1$ and $4$. Their total is $6$, and each pan would have to carry $3$. But the $4$ has to go somewhere.

![Figure 5. The weights 1, 1 and 4 have an even total, and yet no way makes the pans equal. This one comes closest.](figs/05-en.svg)

An even total is **necessary**: without it the thing cannot be done. It is not **sufficient**: with it the thing need not work. For the weights from $1$ to $n$ it happens to be sufficient, and we know this only because the blocks of four show how to do it. Good writing makes a reason easier to read. It does not make a wrong one right.

## The road so far

![Figure 6. Three parts, and somebody who asks for them.](figs/06-en.svg)

It was late, and the lamps along the street were being lit. At the door Talbrisk gave back the coins for the tickets, which had cost nothing, and added a handful of beans. One does not need his arcade for any of this, he said. What could you try tonight with ten coins, a plate, a pencil and these beans?

## The mathematical secret

> **Theorem:** the weights $1,2,\dots,n$ can be divided into two groups of equal weight exactly when $n$ leaves the remainder $0$ or $3$ when divided by $4$.
>
> **They can:** begin with $1+4=2+3$ or with $1+2=3$. Then divide each further block of four by
> $$a+(a+3)=(a+1)+(a+2) .$$
>
> **The others cannot:** if both groups weigh $s$, the total is $2s$, so it is even. For $n=1$ and $n=2$ it is odd, and four more weights add $4a+6$, which is even. So it stays odd for $n=5,6,9,10,\dots$
>
> **A complete answer** to "find all" has three parts: the list, a way for each thing on the list, and a reason against everything else.

The word "exactly" stands for two sentences at once: for these $n$ it can be done, and for all other $n$ it cannot. The letter $a$ is the lightest weight in a block. The dots after $10$ mean that one goes on by adding $4$ to each of the last two numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The suspicious reader | Abel in the hat, with a finger on "and so on" | Find the holes in one's own card |
| A way for each number | The outer two against the inner two | Put a rule in the place of examples |
| A reason against all others | Two equal pans make an even total | Finish all ways at once |
| Exactly | Two lists without a gap between them | Say that both halves are there |
| Necessary, not sufficient | The 4 that has to go somewhere | Not turn a sentence round without looking |

## Think about it

1. Write down a division for $n=15$. How much does each pan carry?
2. Now there are three pans, and all three have to be equally heavy. Show that it works with the weights $1$ to $5$. Why does it fail with $1$ to $4$? And why does it fail with $1$ to $3$, although the total $6$ can be divided by $3$?
3. Somebody hands in a card about counting to fifty: "You have to begin with 1." Which of the three parts is there, and what is missing?

::: {.answers}
**Answers.** 1. For example $1,2$ and then $4,7$ and $8,11$ and $12,15$ on one pan, and $3$ and then $5,6$ and $9,10$ and $13,14$ on the other. Each carries $60$, half of $120$. 2. The total is $15$, so each pan gets $5$: $5$, $1+4$ and $2+3$. The weights $1$ to $4$ have the total $10$, and this cannot be divided by $3$. With $1$ to $3$ each pan would have to carry $2$, but the $3$ alone is heavier. So it is necessary that one can divide by $3$, and it is not sufficient. 3. Only the list is there, and it is the single number $1$. Missing is the way to win after the $1$, which is to answer $a$ with $7-a$, and the reason why $2$ to $6$ do not win: after them the other person can say $8$.
:::

## History notes

**Weights at a contest.** At the International Mathematical Olympiad of 2011, Problem 4 was about a balance too. There are $n$ weights of $1,2,4,8$ and so on, each twice the one before. One puts them on the two pans one after the other, and the right pan may never be heavier than the left one. In how many ways can one do this? This question too wants a number and a reason why it is exactly this number. Like every problem there, it was worth seven points.

*Source: [IMO 2011, the problems](https://www.imo-official.org/assets/documents/problems/2011/2011_eng.pdf) and [Regulations of the IMO](https://www.imo-official.org/documents/RegulationsIMO.pdf).*

**How ticks are given.** At the Olympiad nobody gets points for a feeling. For each problem there is a marking scheme, which says beforehand what each part of an answer is worth, and the jury has to approve it. The points for a problem are a whole number up to seven. So a card like the first one of Oliver would not be thrown away. It would get what its parts are worth, and it would not get the seven.

*Source: [Regulations of the IMO](https://www.imo-official.org/documents/RegulationsIMO.pdf); the last two sentences are our own view.*
