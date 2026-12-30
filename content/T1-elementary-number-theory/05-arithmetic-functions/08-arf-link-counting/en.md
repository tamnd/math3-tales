---
title: Take Away Too Much, Give Some Back
form: 2
quote: "There are minus twelve of us, and we should like to sit together."
by: "A party of cards that was not in the drawer"
---

The parcel from the City of Bridges held a drawer, three wooden hoops and four pages of apologies. On the first page the clerk explained that he had done nothing wrong. On the second he explained that he had not done it on purpose. What had happened stood on the third.

In the drawer lay 360 cards with the numbers from 1 to 360. The clerk was to find out how many of them are strangers to 360, that is, have no prime in common with it. The primes in the suitcase of 360 are 2, 3 and 5, so he had made one hoop for each of them. Into the hoop for 2 goes every card that can be divided by 2, and the same with the 3 and the 5. Every second card belongs to the 2, every third one to the 3 and every fifth one to the 5. He wrote down: taken out 180, taken out 120, taken out 72. Then he added up and got 372. He had taken 372 cards out of a drawer that held 360, and he had signed for it.

![Figure 1. What the clerk wrote down. The three heaps together are longer than the drawer.](figs/01-en.svg)

"Then he owes the drawer twelve cards," said Oliver, and he laid twelve empty places on the table, in case they came.

Alice pulled the drawer open. It was not empty, and it did not look as if it owed anybody anything. She counted the cards that no hoop had called, and there were 96. So three correct numbers give $-12$, and the truth is 96. Who has put 108 cards back without a word?

## A drawer of thirty

Alice took the first thirty cards. That is enough, because after 30 everything begins again. Card 31 lies in the same hoops as card 1, namely in none, and card 36 in the same ones as card 6. The large drawer is twelve small ones, one behind the other.

In the small drawer the 2 calls 15 cards, the 3 calls 10 and the 5 calls 6. That is 31 out of 30, one too many. Twelve small drawers give the twelve cards for whom the table was laid.

She laid the three hoops on the floor so that they overlapped, and put each card where it belongs.

![Figure 2. The cards 1 to 30 in the three hoops. Card 6 lies in two of them, and card 30 lies in all three.](figs/02-en.svg)

On the floor there is only one card with the number 6. But the clerk had written it down with the twos and once more with the threes. He had counted the calls, and some cards are called more than once.

We know the cure from the all-blue string: what was taken away twice is given back once. The 2 and the 3 both call the multiples of 6, and that is 5 cards. The 2 and the 5 both call the multiples of 10, 3 cards. The 3 and the 5 both call 15 and 30, 2 cards. That makes 10 to give back, and $30-31+10=9$.

But outside the hoops lie 1, 7, 11, 13, 17, 19, 23 and 29, and these are eight. Now there is a card too many. Which one is it?

## One card at a time

Take a single card and ask what each round has done to it. In the beginning it lies in the drawer and counts 1. Each hoop in which it lies takes it away once. Each pair of hoops in which it lies gives it back once.

| Card | Lies in the hoops | Its sum so far | Left |
|---:|:---:|:---:|---:|
| 7 | none | $1$ | 1 |
| 4 | 2 | $1-1$ | 0 |
| 6 | 2, 3 | $1-2+1$ | 0 |
| 30 | 2, 3, 5 | $1-3+3$ | 1 |

The ninth card is the 30. It lies in three hoops, and out of three hoops one can choose three pairs: 2 with 3, 2 with 5, 3 with 5. It went three times and came back three times, and so it lay in the drawer again. So there must be one more round. The cards that lie in all three hoops at once are taken away once more, and in the small drawer that is just the 30. Its sum is now $1-3+3-1=0$, and for the drawer $30-31+10-1=8$.

![Figure 3. What the sum says about four cards after each round. The 30 goes down to −2 before it comes to rest at 0.](figs/03-en.svg)

::: {.verse}
**The Complaint of Card Thirty**

| I left the drawer for the Two,
|     I left it for the Three,
| And for the Five. But what to do
|     When there is one of me?
|
| They gave me back. By twos they came,
|     Three pairs, and three times in.
| Three out, three in, and in this game
|     I'm back where I begin.
|
| One call was left, from all the three
|     Together, and I went.
| So nought is what you count of me,
|     And nought is what was meant.
:::

The large drawer goes the same way. The pairs of hoops call $60+36+24=120$ cards, and all three hoops together call every thirtieth card, which is 12:

$$360-372+120-12=96$$

The clerk's three numbers had been right. He had only stopped too early. This way of counting is called **inclusion and exclusion**: take away, give back, take away again, until no more hoops can be put together.

## Why it always comes out

And with a hundred hoops? One cannot try that. One needs a reason.

Look at the card 30 once more. Its sum has one term for each choice of its hoops, and the 1 at the start belongs to the choice of no hoop. If the number of chosen hoops is even, the term is $+1$, and if it is odd, the term is $-1$. Now let the card name a favourite hoop, say the one for 2. Lay the choices without the favourite in a row. Below each one lay the same choice with the favourite added.

![Figure 4. The eight choices of hoops for card 30. The lower one of each pair has the hoop for 2 as well, and so it has the opposite sign.](figs/04-en.svg)

One hoop more turns even into odd and odd into even. So each pair has one plus and one minus and gives 0, and no choice is without a partner. For this the card needs only one hoop in which it lies, so that it can be the favourite. It does not matter how many others there are.

And a card like the 7, which lies in no hoop? It has no favourite. For it there is only the one choice at the start, with a plus, and nobody takes that away. So every card in a hoop counts 0, every card outside counts 1, and the whole sum is just the number of cards outside. But one must go through all the rounds, since otherwise some pairs are torn apart.

## The old stamps in a new place

At the fifth counter we laid the bags of 30 in the same pairs, once without and once with the block 2. A choice of hoops is a bag with the same primes. Multiply them, and call the product $d$. A card lies in all these hoops if it can be divided by $d$, and in the drawer this is every $d$-th card, so $360/d$ of them. And the sign, plus for an even number of primes and minus for an odd one, is the stamp $\mu(d)$.

| Hoops chosen | Product $d$ | Stamp $\mu(d)$ | Cards $360/d$ |
|:---|:---:|:---:|---:|
| none | 1 | plus | 360 |
| one | 2, 3, 5 | minus | 180, 120, 72 |
| two | 6, 10, 15 | plus | 60, 36, 24 |
| three | 30 | minus | 12 |

So the strangers of $n$, which the third counter counts with lamps, are

$$\varphi(n)=\sum_{d\mid n}\mu(d)\cdot\frac nd$$

We have met this formula before. Now one can see it at work, card by card: the stamps say who takes away and who gives back.

But 360 has 24 divisors, and only eight of them stand in the table. On his fourth page the clerk asked, in small writing, if he had forgotten a hoop for the 4, since there are three blocks with a 2 in the suitcase. Oliver fetched a hoop from the rain barrel and wrote a 4 on it.

![Figure 5. A hoop for 4. It lies inside the hoop for 2, and there is no card that only the 4 calls.](figs/05-en.svg)

It calls 90 cards, and all of them lie in the hoop for 2 already. So the hoop for 4 takes 90 cards away, and the pair of 4 and 2 gives the same 90 back. With more hoops it is the same: a choice with the 4 and without the 2 calls the same cards as the choice in which the 2 is added, and has the opposite sign. So all the choices with the hoop for 4 cancel, and it may as well stay on the barrel. That is why the fifth counter has the stamp that says nothing: $\mu(4)=0$.

## Six rings with four beads

At the bottom of the parcel lay an order that belonged to the bead seller. He wanted all rings with four beads, blue and orange, and this time the dishonest ones too. There are $2^4=16$ strings, and a ring can be cut in four places. Oliver divided and got four rings. Alice threaded them and got six.

![Figure 6. The six rings with four beads. Below each one: how many strings one can cut from it, times how many turns leave each string unchanged.](figs/06-en.svg)

Dividing by 4 is right only if each ring gives four different strings. The all-blue ring gives one. So we count something else, of which every ring has equally much.

Take a string and turn it by 0, 1, 2 or 3 beads. What falls off at the front comes back at the end. How many of these four turns leave it as it was? For the all-blue string all four do. The string blue, orange, blue, orange has two such turns, by 0 and by 2 beads. A string from an honest ring has just one, the turn by 0. If the pattern repeats after $d$ beads, the ring gives $d$ strings, and $4/d$ turns leave each of them alone. The product is always 4: $1\cdot4$, $2\cdot2$, $4\cdot1$.

Now count from the other side, and ask each turn how many strings it leaves unchanged.

| Turn by | Which beads must be equal | Strings left unchanged |
|---:|:---|---:|
| 0 | none | 16 |
| 1 | all four | 2 |
| 2 | those opposite each other | 4 |
| 3 | all four | 2 |

Together that is 24. Every ring stands in it four times, so there are $24\div4=6$ rings. The number of rings is the average of what the turns leave unchanged. The turns by 1 and by 3 leave equally many, because 1 and 3 are the strangers of 4: repeat such a turn, and a bead comes to all four places.

## The road so far

![Figure 7. From minus twelve cards to six rings.](figs/07-en.svg)

The registrar wrote the answer herself: the clerk's numbers are right, and he need only go on, with a plus and then with a minus. A letter to another city needs the great stamp, which hangs on a cord under the ceiling of the hall. It came down with a thud, the loudest noise in that house for years, and left the print of a tiled floor, a small square beside a larger one. Nobody could say what this had to do with divisors. Oliver took the parcel to the post, and when he came back it was dark and the door was locked. But behind the window of the hall a light went slowly from counter to counter. Who works in an office of divisors at night?

## The mathematical secret

> **Inclusion and exclusion.** Let $A_1,\dots,A_r$ be parts of a finite set $X$. For a choice $S\subseteq\{1,\dots,r\}$ let $N(S)$ be the number of elements that lie in all $A_i$ with $i\in S$, and $N(\emptyset)=|X|$. The number of elements that lie in none of the $A_i$ is
>
> $$\sum_{S}(-1)^{|S|}\,N(S).$$
>
> **Strangers.** For $n\ge1$,
>
> $$\varphi(n)=\sum_{d\mid n}\mu(d)\,\frac nd=n\prod_{p\mid n}\left(1-\frac1p\right).$$
>
> **Stamps for any order** (not shown here). In a finite set with an order each pair $y\le x$ has its own stamp: $\mu(x,x)=1$, and $\sum_{y\le z\le x}\mu(y,z)=0$ for $y<x$. For the divisors of $n$, ordered by "divides", $\mu(y,x)$ is the old $\mu(x/y)$.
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
| Rings as an average | One string with four turns, four strings with one | Count things that look the same after a turn |

## Think about it

1. In a drawer lie the cards 1 to 100. How many are left if the hoops for 2, 3 and 7 are called? This time not every division comes out even. What do you do then?
2. In an office with 30 clerks 18 drink tea and 12 drink coffee, and 5 of them drink both. How many drink neither?
3. How many rings are there with three beads in three colours?

::: {.answers}
**Answers.** 1. Round down, because a hoop calls only whole cards. One hoop: $50+33+14=97$. Two hoops: $16+7+4=27$. Three hoops: the multiples of 42, so 2. That leaves $100-97+27-2=28$. 2. $30-18-12+5=5$. If one forgets to give back, one gets 0, as if everybody drank something. 3. The turn by 0 leaves all $3^3=27$ strings unchanged, and the turns by 1 and by 2 leave the 3 strings of one colour. So there are $(27+3+3)\div3=11$ rings.
:::

## History notes

**A sailor who was right too early.** Daniel Augusto da Silva was an officer of the Portuguese navy and taught at its school in Lisbon. In 1854 his work on the theory of numbers was printed there. It holds the rule of taking away and giving back, and with it the formula for $\varphi(n)$. But it was written in Portuguese, and hardly anybody abroad read it. In the last year of his life another of his discoveries was published in France as something new, and he complained in a letter how little it was worth to write in Portuguese. Only half a century after the printing an Italian mathematician, Cristoforo Alasia, came upon the work almost by accident and wrote about it.

*Source: Carlos Florentino, "Daniel Augusto da Silva, Poet of Mathematics", arXiv:1812.06267.*
