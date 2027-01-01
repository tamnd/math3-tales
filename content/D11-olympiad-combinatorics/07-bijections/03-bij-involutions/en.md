---
title: Who Dances Alone?
form: 2
quote: "The band plays for free. It is the silence between two songs that costs a coin."
by: "Notice beside the dance floor"
---

The band in the Hall of Mirrors had three players. In the mirrors it looked like an orchestra, and it sounded like three players. All the same, people wanted to dance, and the mirror cleaner, who had put her mop away for the evening, was in charge of the money. She had thought out a rule for it that was fair to everybody and very hard to work with.

Four people were ready to dance: Alice, Oliver, Professor Abel and the mirror cleaner herself. A team may have at most two people. For each team that is possible there is a card, also for the team with nobody in it, because the mirror cleaner never left anything out when she counted. In the bucket there are twenty coins at the start, so that there is something to pay with. Now the rule:

| The card | What it does |
|---|---|
| A team with an even number of people, that is 0 or 2 | puts one coin into the bucket |
| A team with an odd number of people, that is 1 | gets one coin out of the bucket |

**How many coins more than at the start are in the bucket when all the cards have had their turn, and which cards have brought them?**

![Figure 1. The eleven cards. A stands for Alice, O for Oliver, P for the professor and M for the mirror cleaner. A dark frame means: this card pays.](figs/01-en.svg)

The empty card counts as even, since 0 is two times 0. One card has nobody, four have one person, and six have two people. So the first half of the question is a small sum: $1-4+6=3$. The second half is the better one. Seven coins go in and four come out. Can one point to three cards whose coins stay? Cut eleven slips of paper, write the letters on them, and try to put a paying card and a card that gets a coin together, so that as few as possible are left.

## The tallest one steps off

Oliver wanted no bucket at all. If a card that pays and a card that gets a coin find each other, he said, the coin can go straight from hand to hand. He had a rule for it too: from each team of two, the taller one steps off the floor, and the team of two goes to the card of the one who stays. Who is taller was easy to see. The professor bumped his head on the lamp twice a night, then came the mirror cleaner, then Oliver, and Alice was the smallest.

It went well for the first card. Alice and Oliver came to Alice's card, because Oliver is the taller one. Then came Alice and the mirror cleaner, and they came to Alice's card too. And then came Alice and the professor.

![Figure 2. Oliver's rule. Three teams come to Alice's card, two to Oliver's card, one to the card of the mirror cleaner, and nobody to the professor's card.](figs/02-en.svg)

Three paying cards stood before one small card with one open hand, and nobody at all had asked the professor. The rule shows the way from a team of two to a team of one. But go back from Alice's card, and ask who should join her. Oliver, the professor and the mirror cleaner all put up their hands. The rule had a way there and no way back.

## In or out

Alice took the same eleven cards and asked each of them one question only: is Alice on you? If she is, take her away. If she is not, put her on.

Oliver's own card turned into the card of Alice and Oliver. And the card of Alice and Oliver turned into Oliver's card. So these two belong together, and each of them names the other.

::: {.verse}
**In or Out**

| Is Alice in? Then send her out.
|     Is Alice out? Then let her in.
| Now do it twice, and have no doubt:
|     You stop just where you did begin.
|
| One pays a coin, one takes the same,
|     The bucket never hears it fall.
| But there were three for whom none came,
|     They fed the bucket after all.
:::

![Figure 3. All eleven cards after Alice's question. Four lines join four pairs. Three cards would need a card with three people, and there is none.](figs/03-en.svg)

| Without Alice | With Alice | What happens to the coin |
|---|---|---|
| nobody | Alice | goes from hand to hand |
| Oliver | Alice and Oliver | goes from hand to hand |
| the professor | Alice and the professor | goes from hand to hand |
| the mirror cleaner | Alice and the mirror cleaner | goes from hand to hand |
| Oliver and the professor | no such card | into the bucket |
| Oliver and the mirror cleaner | no such card | into the bucket |
| the professor and the mirror cleaner | no such card | into the bucket |

Alice danced the first dance with the empty card. It was a very light partner and did not step on her feet once.

Why does this work where the taller one failed? Oliver had sent six teams to four cards. No rule at all can do that one by one, because six things do not fit into four places without sharing a place. And he had not asked the empty card, which pays too. Alice lets each of the eleven cards look for a partner, and a card that finds none may stay alone. Three things are true of her question, and each of them is needed.

- **It is its own way back.** Whoever sends Alice out and then lets her in again has the old card. So no two cards can go to the same partner. A rule that comes home after two steps is called an **involution**.
- **It changes the sign.** One person more or one person less turns even into odd, and odd into even. So in each pair one card pays and the other one gets the coin, and together they give $0$.
- **It knows who is left over.** If the partner is not in the list, the card stays alone. Here these are the teams of two without Alice, since a third person is not allowed.

So the bucket holds the coins of the cards that dance alone, and of no others. Without Alice there are three people, and out of three people one can make three pairs. That is the 3. But whose coins are they? If all had asked for Oliver instead of Alice, other teams would be left, those without Oliver, and there would be three again. So the number 3 is fixed, but the three names are not. They depend on the question that one asks.

## If everybody may come

What becomes of the bucket if the floor is larger? Let teams have any size, from nobody up to all four. That makes $1+4+6+4+1=16$ cards. Now no card is refused. Each one without Alice finds the same card with Alice, and each one with Alice finds the card without her.

![Figure 4. All sixteen cards, if a team may have any size. Each of the eight lines joins a card that pays and a card that gets a coin.](figs/04-en.svg)

Nobody dances alone, and the bucket holds its twenty coins as before: $1-4+6-4+1=0$. With other limits other cards are left, but it is always the same kind of card: the teams that are as large as allowed and do not have Alice.

| At most so many people in a team | Sum of the coins | Who dances alone |
|---:|---|---|
| 0 | $1$ | the empty card |
| 1 | $1-4=-3$ | three cards with one person. They get a coin, so 3 are missing |
| 2 | $1-4+6=3$ | three cards with two people |
| 3 | $1-4+6-4=-1$ | the one card with all but Alice. It gets a coin |
| 4 | $1-4+6-4+1=0$ | nobody |

On Saturdays twelve people come, and a team may have up to four. Then there are $1+12+66+220+495=794$ cards. Nobody has to let them all dance. Four is even, so the cards left over pay, and they are the teams of four from the eleven people who are not Alice. There are $11\cdot10\cdot9\cdot8\div24=330$ of them. The long way gives the same: $1-12+66-220+495=330$.

## An old sum with new eyes

Chapter 5 of volume D1, "The Wrong Envelopes", counted people in lists that overlap: take all guests, subtract those with a hat and those with a scarf, add those who have both. In this way one gets the guests with neither. It is called **inclusion and exclusion**. But why does it come out right? Look at a single guest with a hat and a scarf. He stands in four lists: in the list of all guests, in the list of hats, in the list of scarves, and in the list of both. He is counted $1-1-1+1=0$ times. That is the dance again. Each list asks for some things: for none, for a hat, for a scarf, or for both. Let the question now be: does the list ask for a hat? Then the list "hat" meets the list "none", and the list "both" meets the list "scarf". In each pair one is added and the other is subtracted. So whoever has at least one thing can ask about that thing, and is counted 0 times. Whoever has nothing stands only in the list of all guests, and is counted once.

So the sign of this method is easy to see: plus and minus follow each other in turn. Look for a small change that turns each plus into a minus and that takes itself back, and then count only what is left over.

It is just as easy to see what the dance cannot do. Somebody asked Alice how many cards there had been in all. The bucket could not tell. A pair of cards puts nothing into the bucket, and yet it is two cards.

![Figure 5. The same cards twice. With signs each pair gives 0, and 3 are left. Without signs each pair gives 2, and the sum is 11.](figs/05-en.svg)

A pairing that does not change the sign is of no use here either. If Oliver and the professor change places on each card, Oliver's card meets the professor's card. Both want a coin, and neither has one.

## The road so far

![Figure 6. What happens to one card. Only a card without a partner in the list reaches the bucket.](figs/06-en.svg)

::: {.verse}
**The Last Waltz**

| Let plus and minus form a pair,
|     And off they waltz, and both are gone.
| Then count the ones still standing there
|     With no one left to lean upon.
|
| If no one's there, then write a nought.
|     If three must pay, then write a three.
| But do not think the dance has taught
|     How many guests there used to be.
:::

The mirror cleaner fished the three new coins out of the bucket and bought six marbles with them, two for each coin. She put them on a tray, and they ran together and apart and together again. Alice and Oliver each made a rule about the heaps that they allowed, and the two rules had nothing at all in common. Then why did both of them find the same number of ways?

## The mathematical secret

> **Involution.** A rule $t$ on a list is an **involution** if $t(t(x))=x$ for each $x$ in the list. If $t(x)=x$, then $x$ stays alone. It is called a **fixed point** of $t$.
>
> **Pairs that cancel.** Let each $x$ have the value $+1$ or $-1$. If $t$ is an involution, and if $x$ and $t(x)$ have opposite values each time that $t(x)$ is not $x$, then the sum of all values is the sum over those that stay alone.
>
> **The teams.** From $n$ people, with at most $m$ in a team and $m\le n$:
> $$\binom n0-\binom n1+\cdots+(-1)^m\binom nm=(-1)^m\binom{n-1}m$$

How to read the signs: $t(x)$ is the partner of $x$. If a card finds no partner, we say that it is its own partner, and then the rule works for every card of the list. The number $\binom nk$ counts the teams of $k$ people out of $n$, and $(-1)^m$ is $+1$ for even $m$ and $-1$ for odd $m$. On the right stand the teams of $m$ people without Alice, which are chosen from $n-1$ people. For $m=n$ there are none, and the sum is $0$. In our tale $n=4$ and $m=2$, and the line says $1-4+6=\binom32=3$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A rule without a way back | Three teams before Alice's card | Test each pairing from both sides |
| Involution | Send Alice out, let her in | Have the way there and the way back in one |
| Opposite signs | The coin that goes from hand to hand | Let pairs give 0 |
| Left over | Three cards beside the dance floor | Know the whole sum from a few things |
| No signs | 3 coins, but 11 cards | Know what the dance does not say |

## Think about it

1. All cards ask for Oliver instead of Alice. Which three cards dance alone?
2. Five people come, and a team may have at most three. How many coins more than at the start are in the bucket, and what does the sign mean?
3. Somebody lets each team meet the team of all the people who are not in it. All sizes are allowed. Does that work for four people? Does it work for three?

::: {.answers}
**Answers.** 1. The teams of two without Oliver: Alice and the professor, Alice and the mirror cleaner, the professor and the mirror cleaner. 2. Alone are the teams of three from four people, without Alice, and there are 4 of them. Three is odd, so each gets a coin, and 4 coins are missing: $1-5+10-10=-4$. 3. The rule is its own way back both times. With four people the empty team meets the team of four, a team of one meets a team of three, and a team of two meets a team of two. The sign never changes, so it does not help. With three people an even team always meets an odd one, and the sum is 0.
:::

## History notes

**Pierre turns the cards.** In the book of Pierre Rémond de Montmort on games of chance, whose second edition came out in 1713, a dealer named Pierre turns over one card after the other and calls "one", "two", "three" and so on up to "thirteen". If no card ever agrees with what he calls, he has to pay. How often does that happen? Take only four cards, numbered 1 to 4. They have 24 orders. Subtract for each card the 6 orders in which it is hit, add for each pair of cards the 2 orders in which both are hit, and go on in this way. Then $24-4\cdot6+6\cdot2-4\cdot1+1=9$ orders have no hit. Plus and minus follow each other in turn, for the same reason as with the hats and scarves.

*Source: "Montmort's Problême du Treize", MacTutor, University of St Andrews. The sum for four cards is ours.*

**An old word.** The word involution is older than the use that we make of it. It goes back to Gérard Desargues, who lived from 1593 to 1662.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, University of St Andrews.*
