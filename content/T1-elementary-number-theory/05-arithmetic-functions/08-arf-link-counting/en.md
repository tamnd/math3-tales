---
title: Take Away Too Much, Give Some Back
form: 2
quote: "There are minus twelve of us, and we should like to sit together."
by: "A party of cards that was not in the drawer"
---

The parcel from the City of Bridges held a drawer, three wooden hoops and four pages of apologies. On the first page the clerk explained that he had done nothing wrong. On the second he explained that he had not done it on purpose. What had happened stood on the third.

In the drawer lay 360 cards with the numbers from 1 to 360. The clerk was to find out how many of them are strangers to 360, that is, have no prime in common with it. The primes in the suitcase of 360 are 2, 3 and 5, so he had made one hoop for each of them. Into the hoop for 2 goes every card that can be divided by 2, and the same with the 3 and the 5. One need not even look at the cards for this. Every second card belongs to the 2, every third one to the 3 and every fifth one to the 5. He wrote down: taken out 180, taken out 120, taken out 72. Then he added up and got 372. He had taken 372 cards out of a drawer that held 360, and he had signed for it.

![Figure 1. What the clerk wrote down. The three heaps together are longer than the drawer.](figs/01-en.svg)

"Then he owes the drawer twelve cards," said Oliver, and he laid twelve empty places on the table, in case they came.

Alice pulled the drawer open. It was not empty, and it did not look as if it owed anybody anything. She counted the cards that no hoop had called, and there were 96. So three correct numbers give $-12$, and the truth is 96. Who has put 108 cards back without a word?

## A drawer of thirty

One does not find a mistake by staring at 360 cards. Alice took the first thirty. That is enough, because after 30 everything begins again. Card 31 lies in the same hoops as card 1, namely in none, and card 36 in the same ones as card 6. The large drawer is twelve small ones, one behind the other.

In the small drawer the 2 calls 15 cards, the 3 calls 10 and the 5 calls 6. That is 31 out of 30, one too many. Twelve small drawers give the twelve cards for whom the table was laid. So the mistake was still there, and now it was small enough to be caught.

She laid the three hoops on the floor so that they overlapped, and put each card where it belongs.

![Figure 2. The cards 1 to 30 in the three hoops. Card 6 lies in two of them, and card 30 lies in all three.](figs/02-en.svg)

On the floor there is only one card with the number 6. But the clerk had written it down with the twos and once more with the threes. He had not counted cards. He had counted calls, and some cards are called more than once.

We know the cure from the all-blue string: what was taken away twice is given back once. The 2 and the 3 both call the multiples of 6, and that is 5 cards. The 2 and the 5 both call the multiples of 10, 3 cards. The 3 and the 5 both call 15 and 30, 2 cards. That makes 10 to give back, and $30-31+10=9$.

It would be a good place to stop, but it is wrong. Outside the hoops lie 1, 7, 11, 13, 17, 19, 23 and 29, and these are eight. Now there is a card too many. Which one is it?

## One card at a time

To find it, do not ask the heaps. Take a single card and ask what each round has done to it. In the beginning it lies in the drawer and counts 1. Each hoop in which it lies takes it away once. Each pair of hoops in which it lies gives it back once.

| Card | Lies in the hoops | Its sum so far | Left |
|---:|:---:|:---:|---:|
| 7 | none | $1$ | 1 |
| 4 | 2 | $1-1$ | 0 |
| 6 | 2, 3 | $1-2+1$ | 0 |
| 30 | 2, 3, 5 | $1-3+3$ | 1 |

There sits the ninth card. The 30 lies in three hoops, and out of three hoops one can choose three pairs: 2 with 3, 2 with 5, 3 with 5. It went three times, it came back three times, and it lay in the drawer again as if nothing had happened. So there must be one more round. The cards that lie in all three hoops at once are taken away once more, and in the small drawer that is just the 30. Its sum is now $1-3+3-1=0$, and for the drawer $30-31+10-1=8$.

![Figure 3. What the sum says about four cards after each round. The 30 goes down to −2 before it comes to rest at 0.](figs/03-en.svg)

::: {.verse}
**The Complaint of Card Thirty**

| They took me for the Two at one,
|     And for the Three at two,
| And for the Five, when they had done,
|     Though I was gone, and knew.
|
| They gave me back at four o'clock,
|     Three times, with little bows.
| So there I stood, a card in stock,
|     As every ledger shows.
|
| One call was left. At five it came,
|     From all three hoops to me.
| I went. And I am not to blame
|     That nought is left to see.
:::

The large drawer goes the same way. The pairs of hoops call $60+36+24=120$ cards, and all three hoops together call every thirtieth card, which is 12:

$$360-372+120-12=96$$

The clerk's three numbers had been right. He had only stopped too early. This way of counting is called **inclusion and exclusion**: take away, give back, take away again, until no more hoops can be put together.

## Why it always comes out

With three hoops Oliver was content. But what about four, or a hundred? For a card in four hoops one can still try it. Out of four hoops one can choose one in 4 ways, two in 6 ways, three in 4 ways and all of them in one way, and $1-4+6-4+1=0$. But trying does not help against a hundred hoops. One needs a reason.

Look at the card 30 once more. It is called whenever somebody chooses some of its hoops, and it is there at the start, when no hoop has been chosen at all. So its sum has one term for each choice of its hoops. If the number of chosen hoops is even, the term is $+1$, and if it is odd, the term is $-1$. Now let the card name a favourite hoop, say the one for 2. Lay the choices without the favourite in a row. Below each one lay the same choice with the favourite added.

![Figure 4. The eight choices of hoops for card 30. The lower one of each pair has the hoop for 2 as well, and so it has the opposite sign.](figs/04-en.svg)

One hoop more turns even into odd and odd into even. So each pair has one plus and one minus and gives 0, and no choice is without a partner. Now see how little was needed for this: one hoop in which the card lies, so that it can be the favourite. With a hundred hoops there are more pairs than anybody can write down, and still each of them gives 0.

And a card like the 7, which lies in no hoop? It has no favourite. For it there is only the one choice at the start, with a plus, and nobody takes that away. So every card in a hoop counts 0, every card outside counts 1, and the whole sum is just the number of cards outside. For this one must go through all the rounds. If one stops halfway, the pairs are torn apart, and somebody owes somebody twelve cards.

## The old stamps in a new place

The picture with the pairs should look familiar. We have laid the bags of 30 like this at the fifth counter, once without and once with the block 2. It is no accident. A choice of hoops is a bag with the same primes. Multiply them, and call the product $d$. A card lies in all these hoops if it can be divided by $d$, and in the drawer this is every $d$-th card, so $360/d$ of them. And the sign, plus for an even number of primes and minus for an odd one, is the stamp $\mu(d)$.

| Hoops chosen | Product $d$ | Stamp $\mu(d)$ | Cards $360/d$ |
|:---|:---:|:---:|---:|
| none | 1 | plus | 360 |
| one | 2, 3, 5 | minus | 180, 120, 72 |
| two | 6, 10, 15 | plus | 60, 36, 24 |
| three | 30 | minus | 12 |

So the strangers of $n$, which the third counter counts with lamps, are

$$\varphi(n)=\sum_{d\mid n}\mu(d)\cdot\frac nd$$

This formula has come out of the book of sums before. Now one can see it at work, card by card: the stamps say who takes away and who gives back.

But 360 has 24 divisors, and only eight of them stand in the table. On his fourth page the clerk asked, in small writing, if he had forgotten a hoop for the 4, since there are three blocks with a 2 in the suitcase. Oliver fetched a hoop from the rain barrel and wrote a 4 on it.

![Figure 5. A hoop for 4. It lies inside the hoop for 2, and there is no card that only the 4 calls.](figs/05-en.svg)

It calls 90 cards. But all of them lie in the hoop for 2 already. If the 4 takes away its 90 cards, then the 4 and the 2 together give the same 90 back. This goes on with the other hoops: each choice with the 4 and without the 2 calls the same cards as the choice in which the 2 is added, and has the opposite sign. So all the choices with the hoop for 4 cancel, and it may as well stay on the barrel. For this the fifth counter has the stamp that says nothing. It is no mood of the clerk that $\mu(4)=0$. The multiples of 4 have been dealt with by the 2.

## Three ladders

Must it be divisors? In 1964 the mathematician Gian-Carlo Rota saw that hoops, divisors and even an ordinary ladder are the same kind of thing. There are steps, and some of them stand below others. One can write on each step the sum of all that stands there and below. And one can always get back from these sums, if each step has the right stamp. There is one rule for finding the stamps: the lowest step gets 1, and every other step gets the number that makes the stamps there and below add up to 0.

![Figure 6. Three ladders and one rule for the stamps. A line says that the lower step stands below the upper one.](figs/06-en.svg)

On the ordinary ladder the second step must get $-1$, because $1-1=0$. The third one already has the sum 0 below it and gets 0, and so do all the others. What is that good for? The tea merchant writes down each evening how many cups have been drunk since the beginning. If he wants to know the cups of today, he takes today's sum with a plus, yesterday's with a minus, and leaves all the older ones alone. That is what the stamps 1, $-1$, 0, 0 say.

On the second ladder stand the choices of three hoops, and a choice stands below another if it is a part of it. The rule gives plus and minus by turns. On the third one stand the divisors of 12, and one stands below another if it divides it. The rule gives $\mu$, with a 0 at the 4 and at the 12. The rule never asks what is written on the steps. So whoever has understood it for one ladder can take it along to all the others.

## Six rings with four beads

At the bottom of the parcel lay an order that belonged to the bead seller. He wanted all rings with four beads, blue and orange, and this time the dishonest ones too. There are $2^4=16$ strings, and a ring can be cut in four places. Oliver divided and got four rings. Alice threaded them and got six.

![Figure 7. The six rings with four beads. Below each one: how many strings one can cut from it, times how many turns leave each string unchanged.](figs/07-en.svg)

Dividing by 4 is right only if each ring gives four different strings. The all-blue ring gives one. Among the cards some were counted too often, and here some rings are counted too rarely. There is a way out: count something else, of which every ring has equally much.

Take a string and turn it by 0, 1, 2 or 3 beads. What falls off at the front comes back at the end. How many of these four turns leave it as it was? For the all-blue string all four do. The string blue, orange, blue, orange has two such turns, by 0 and by 2 beads. A string from an honest ring has just one, the turn by 0. So the fewer strings a ring has, the more turns each of them has, and the product is always 4: $1\cdot4$, $2\cdot2$, $4\cdot1$. If the pattern repeats after $d$ beads, there are $d$ strings, and $4/d$ turns leave each of them alone.

Now count these turns from the other side. Do not ask each string for its turns. Ask each turn how many strings it leaves unchanged.

| Turn by | Which beads must be equal | Strings left unchanged |
|---:|:---|---:|
| 0 | none | 16 |
| 1 | all four | 2 |
| 2 | those opposite each other | 4 |
| 3 | all four | 2 |

Together that is 24. Every ring stands in it four times, so there are $24\div4=6$ rings. The number of rings is the average of what the turns leave unchanged. And the turns by 1 and by 3 do the same, because 1 and 3 are the strangers of 4: from bead to bead both of them come past all the places. So even the third counter has a hand in the bead business.

## The road so far

![Figure 8. From minus twelve cards to six rings.](figs/08-en.svg)

The registrar wrote the answer herself: the clerk's numbers are right, and he need only go on, with a plus and then with a minus. A letter to another city needs the great stamp. It hangs on a cord under the ceiling of the hall, it is as big as a loaf of bread, and it comes down only if the sum agrees. Everybody looked up. There were 96 cards in the drawer and 96 in the letter. The cord creaked, and the stamp came down on the paper with a thud. It was the loudest noise in that house for years, and the registrar laid her finger on her lips and looked at it severely. It left a print of a tiled floor, a small square beside a larger one. Nobody could say what this had to do with divisors. Oliver took the parcel to the post, and when he came back it was dark and the door was locked. But behind the window of the hall a light went slowly from counter to counter. Who works in an office of divisors at night?

## The mathematical secret

> **Inclusion and exclusion.** Let $A_1,\dots,A_r$ be parts of a finite set $X$. For a choice $S\subseteq\{1,\dots,r\}$ let $N(S)$ be the number of elements that lie in all $A_i$ with $i\in S$, and $N(\emptyset)=|X|$. The number of elements that lie in none of the $A_i$ is
>
> $$\sum_{S}(-1)^{|S|}\,N(S).$$
>
> **Strangers.** For $n\ge1$,
>
> $$\varphi(n)=\sum_{d\mid n}\mu(d)\,\frac nd=n\prod_{p\mid n}\left(1-\frac1p\right).$$
>
> **Stamps for any order.** In a finite ordered set with a lowest element $0$, put $\mu(0)=1$ and $\sum_{y\le x}\mu(y)=0$ for each $x\ne0$. For the divisors of $n$, ordered by "divides", this is the old $\mu$.
>
> **All rings.** With $a$ colours there are
>
> $$\frac1n\sum_{d\mid n}\varphi(d)\,a^{n/d}$$
>
> rings of $n$ beads. Rings that differ only by a turn count as one.

How to read the signs: $S\subseteq\{1,\dots,r\}$ is a choice of hoops, $|S|$ says how many there are, and $\emptyset$ is the choice of none. $(-1)^{|S|}$ is $1$ for an even number and $-1$ for an odd one. $\prod_{p\mid n}$ says: multiply over the primes in the suitcase of $n$, each one once. For 360 this is $360\cdot\frac12\cdot\frac23\cdot\frac45=96$. In the last formula $\varphi(d)$ is the number of turns that leave $a^{n/d}$ strings unchanged. For $n=4$ and $a=2$ it says $(16+4+2\cdot2)\div4=6$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inclusion and exclusion | 372 cards out of 360 | Count what lies in no hoop |
| Why it always comes out | Card 30 with its favourite hoop | Trust it with any number of hoops |
| $\mu$ writes the signs | The products of the hoops | Read $\varphi(n)$ off the primes |
| $\mu(4)=0$ | The hoop from the rain barrel | Leave out what changes nothing |
| Stamps for any order | Three ladders | Turn sums back, whatever is on the steps |
| Rings as an average | One string with four turns, four strings with one | Count things that look the same after a turn |

## Think about it

1. In a drawer lie the cards 1 to 100. How many are left if the hoops for 2, 3 and 7 are called? This time not every division comes out even. What do you do then?
2. In an office with 30 clerks 18 drink tea and 12 drink coffee, and 5 of them drink both. How many drink neither?
3. How many rings are there with three beads in three colours?

::: {.answers}
**Answers.** 1. Round down, because a hoop calls only whole cards. One hoop: $50+33+14=97$. Two hoops: $16+7+4=27$. Three hoops: the multiples of 42, so 2. That leaves $100-97+27-2=28$. 2. $30-18-12+5=5$. Without the giving back one would think that nobody drinks nothing. 3. The turn by 0 leaves all $3^3=27$ strings unchanged, and the turns by 1 and by 2 leave the 3 strings of one colour. So there are $(27+3+3)\div3=11$ rings.
:::

## History notes

**A sailor who was right too early.** Daniel Augusto da Silva was an officer of the Portuguese navy and taught at its school in Lisbon. In 1854 his work on the theory of numbers was printed there. It holds the rule of taking away and giving back, and with it the formula for $\varphi(n)$. But it was written in Portuguese, and hardly anybody abroad read it. In the last year of his life another of his discoveries was published in France as something new, and he complained in a letter how little it was worth to write in Portuguese. Only half a century after the printing an Italian mathematician, Cristoforo Alasia, came upon the work almost by accident and wrote about it. So here too something was given back, and it came late.

*Source: Carlos Florentino, "Daniel Augusto da Silva, Poet of Mathematics", arXiv:1812.06267.*

**A bag of tricks.** Gian-Carlo Rota was born in Italy in 1932. His father built houses that can stand an earthquake, and he was an enemy of Mussolini, who had his name on a death list. In 1945 the family had to flee, over the border to Switzerland and later to Ecuador. In 1964, in America, Rota published a paper on the Möbius function of any order. Before that, a colleague wrote, almost everyone regarded the art of counting as "at best a bag of clever isolated tricks". Rota showed that some of the tricks were the same one. It is the one with the three ladders.

*Source: MacTutor History of Mathematics, J. J. O'Connor and E. F. Robertson, "Gian-Carlo Rota".*
