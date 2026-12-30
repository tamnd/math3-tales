---
title: The Load That Will Not Lie Down
form: 2
quote: "I have never yet blamed a tile. I have blamed the glue, my knees, and once a goose."
by: "Rennagrun, when asked about his mistakes"
---

Rennagrun said sorry to the tile, turned it over, and read the name on the back. It was the baker.

In the Bell Hills each village dances once a year, and for this it needs a floor. So everybody who lives in the village sends one square tile with a name on the lower side, and Rennagrun lays the tiles. He was a floor layer of about sixty, with leather patches on his knees, and he said sorry to people, to tiles and to the cat. The custom was strict. There had to be two floors, both of them square: one for the dancers and one for the band. No tile could be cut in pieces, and no tile could stay on the cart, because it was somebody.

The village of thirteen had been no trouble. Nine tiles went to the dancers and four to the band. But the village of eleven had been lying about on the green since six o'clock in the morning. With nine tiles and one tile, the baker was left on the cart. With four and four, three people were left, and one of them was the mayor.

"My father could lay any load in these hills," Rennagrun told Alice and Oliver. "He had the hand for it. Perhaps I have not."

Was there a way to lay eleven tiles that he had not found? Or was there no way at all? And how could anybody know that?

## Nine and four

A square floor with three tiles on each side takes $3\times3=9$ tiles. If there are $x$ tiles on each side, it takes $x\times x=x^2$ tiles, which is called the **square** of $x$. Two floors together take $x^2+y^2$ tiles. So the load of thirteen is good because $13=3^2+2^2$. It is a **sum of two squares**.

![Figure 1. Thirteen tiles make two square floors. From eleven tiles, one is left over at best.](figs/01-en.svg)

One of the two sides may be $0$. The village of nine once had a floor of three by three and no second floor, and the band played on the grass and complained about the ants. So $9=3^2+0^2$ counts as a sum of two squares too.

Alice borrowed the book in which Rennagrun kept his loads. The last column says how many tiles were still on the cart on his best day.

| Load | Dancers | Band | Left on the cart |
|---:|---:|---:|---:|
| 5 | 4 | 1 | 0 |
| 7 | 4 | 1 | 2 |
| 10 | 9 | 1 | 0 |
| 11 | 9 | 1 | 1 |
| 13 | 9 | 4 | 0 |
| 15 | 9 | 4 | 2 |
| 17 | 16 | 1 | 0 |
| 20 | 16 | 4 | 0 |

Rennagrun had always believed that a stubborn load needs more patience. Alice counted instead. For eleven tiles, a side of $4$ is too long, since that takes $16$ tiles. So each side is $0$, $1$, $2$ or $3$. If one floor takes $9$, $4$, $1$ or $0$ tiles, then $2$, $7$, $10$ or $11$ tiles remain for the other, and none of these is a square. Eleven is impossible, for him and for his father.

This settled eleven. But suppose that a town sends $1{,}003$ tiles. Then there are $32$ sides to try, and after an afternoon of it you know about $1{,}003$ and about nothing else. Alice wanted a reason.

## The tray for four

Oliver, meanwhile, had been carrying old floors back to the shed. He had a tray that held four tiles, and he hated to walk with a tray that was not full. A floor with side $4$ went in four trips. A floor with side $6$ went in nine. But side $3$ took two trips and then one more for a single tile, and side $5$ took six trips and one more for a single tile.

"It is always one," he said. "It is never two or three. I think they do it on purpose."

A number can leave $0$, $1$, $2$ or $3$ when it is divided by $4$, and one would expect that squares leave all four of them in some order. Do they really leave only $0$ and $1$, or had Oliver not carried enough floors? Alice drew one floor with an even side and one with an odd side.

![Figure 2. On the left, a floor with side 6 is cut into trays of four. On the right, a floor with side 7 is one tile and four equal rectangles.](figs/02-en.svg)

If the side is even, the floor falls apart into blocks of two by two, and each block is one full tray. If the side is odd, put your finger on the tile in the middle. Round it lie four rectangles, and each of them is the last one after a quarter turn. So they are equal, and whatever one of them holds, the four together hold four times as much and fill whole trays. Only the middle tile is left.

An even number is $2k$ and an odd number is $2k+1$, where $k$ is a whole number. So the picture says this, and it says it for all floors at once:

$$(2k)^2=4k^2,\qquad(2k+1)^2=4k(k+1)+1$$

In the picture $k=3$, each rectangle has $3\times4=12$ tiles, and $49=4\times12+1$.

Now lay two floors. Each leaves $0$ or $1$. Together they leave $0$, $1$ or $2$.

![Figure 3. The dial with four marks from Chapter 2. A square stops at 0 or at 1, so two squares together never stop at 3.](figs/03-en.svg)

Two squares cannot leave $3$. And $11=4+4+3$ leaves $3$. So do $7$ and $15$, and so does $1{,}003$, and nobody has to try $32$ sides. We call such a remainder an **obstacle**: something small that you can check in a moment, and that closes the gate for infinitely many numbers.

Rennagrun asked Alice to say it again, and then once more. He looked at his right hand for some time. Then he said sorry to it.

## Oliver bets the washing-up

Oliver saw at once what followed. The bad remainder was $3$. So a load that left $0$, $1$ or $2$ was a good load, and he bet a week of washing-up on it.

The next cart brought $21$ tiles, and $21=5\times4+1$. He laid $16$, and $5$ were left. He laid $9$, and $12$ were left. He laid $4$ and $1$, and then he went to look for an apron. The remainder $3$ is a locked gate. But an open gate is no promise that somebody will come through.

So Alice wrote down all the loads from $5$ to $61$ that leave $1$, and looked for the ones that misbehave.

![Figure 4. The loads that leave 1. The primes have a thick frame, and all of them lie down. The loads 21, 33 and 57 do not.](figs/04-en.svg)

The three bad ones are $21=3\times7$, $33=3\times11$ and $57=3\times19$. They are composite, that is, they are products of smaller numbers. Some composite loads are good, for example $45=36+9$. But the primes $5$, $13$, $17$, $29$, $37$, $41$, $53$ and $61$ are good without an exception. So here was a guess: *each prime that leaves $1$ when it is divided by $4$ is a sum of two squares.*

Eight good primes are eight good primes. The ninth could still be a goose. Is there a reason why a prime has no choice?

## Sixteen guests on thirteen chairs

Take $13$, and let us forget that we know the answer. In Chapter 3 we saw that for a prime which leaves $1$, there is a number whose square is one less than a multiple of the prime. For $13$ it is $5$, because $25=2\times13-1$. We need this one fact, and then we need some guests.

Each guest has a card with two numbers $x$ and $y$, both from $0$ to $3$. There are $4\times4=16$ such cards, all different. There are $13$ chairs, with the numbers from $0$ to $12$. The guest with the card $(x,y)$ calculates $5x-y$, divides by $13$, and sits down on the chair of the remainder. The guest $(1,0)$ sits on chair $5$. The guest $(0,1)$ gets $-1$, and one step back from $0$ is chair $12$.

![Figure 5. The chair of each guest. There are sixteen guests and only thirteen chairs. The guests with an orange cell share chair 0.](figs/05-en.svg)

Sixteen guests, thirteen chairs. Whatever the rule is, somebody must sit on somebody's knees. This is called the **pigeonhole principle**, and it is the reason why theatres sell tickets with numbers. Here the guests $(3,2)$ and $(0,0)$ share chair $0$. Subtract their cards. The difference is $3$ and $2$, and $3^2+2^2=13$.

Was that luck? Four chairs have two guests.

| Chair | The two guests | Difference | Sum of the squares |
|---:|---|---|---|
| 0 | $(3,2)$ and $(0,0)$ | $3$ and $2$ | $9+4=13$ |
| 2 | $(3,0)$ and $(1,3)$ | $2$ and $-3$ | $4+9=13$ |
| 10 | $(2,0)$ and $(0,3)$ | $2$ and $-3$ | $4+9=13$ |
| 12 | $(3,3)$ and $(0,1)$ | $3$ and $2$ | $9+4=13$ |

It cannot be luck, and this is why. Call the differences $X$ and $Y$. The two guests sit on the same chair, so $5X-Y$ is a multiple of $13$. In other words, $Y$ and $5X$ leave the same remainder. Then $Y^2$ and $25X^2$ leave the same remainder as well, and

$$X^2+Y^2\quad\text{leaves the same remainder as}\quad X^2+25X^2=26X^2$$

But $26X^2$ is a multiple of $13$. So $X^2+Y^2$ is a multiple of $13$ too. This is the place where the $5$ has done its work.

How large can this multiple be? The numbers on the cards go from $0$ to $3$, so a difference is never larger than $3$, and $X^2+Y^2$ is at most $9+9=18$. It is not $0$, because the two cards were different. Look for the multiples of $13$ between $1$ and $18$. There is one, and it is $13$.

![Figure 6. The sum is a multiple of 13, it is more than 0, and it is at most 18. Only 13 is left.](figs/06-en.svg)

Nothing here belongs to $13$ alone. For a prime $p$ that leaves $1$, take the numbers on the cards from $0$ to $m$, where $m$ is the largest whole number with $m^2<p$. There are $(m+1)^2$ guests, which is more than $p$. So two of them share a chair. The sum $X^2+Y^2$ is a multiple of $p$, and it is at most $2m^2$, which is less than $2p$. So it is $p$. Alice's guess is a theorem now, for the ninth prime and for all the others.

And why does the proof not work for $11$? The guests share chairs there too. But no square is one less than a multiple of $11$, so there is no rule for the chairs which makes the sum a multiple. For $21$ it is the same.

## A rope with thirty knots

This has a use on the next building site. A floor needs right corners, and a floor layer makes them with a rope. He ties knots at equal distances and pulls the rope into a triangle with the sides $3$, $4$ and $5$, because $3^2+4^2=5^2$ and so the corner opposite the $5$ is a right angle. Where do such triples come from? If the long side is $u^2+v^2$, then the short sides can be $u^2-v^2$ and $2uv$:

$$(u^2-v^2)^2+(2uv)^2=(u^2+v^2)^2$$

From $5=2^2+1^2$ we get $3$ and $4$. From $13=3^2+2^2$ we get $5$ and $12$, and a rope with $5+12+13=30$ steps. So each prime that leaves $1$ is the long side of a right triangle with whole sides.

![Figure 7. The floors 9 and 4 give a triangle with the sides 5, 12 and 13.](figs/07-en.svg)

## The road so far

![Figure 8. A small remainder closes the gate for 3. For the primes that leave 1, guests and chairs open it.](figs/08-en.svg)

From now on Rennagrun counts a load with the tray before he kneels down. If three tiles are left, he does not even take his cushion from the cart. The load of eleven went home complete, with a letter that said it was nobody's fault. Alice wrote a rule for him on the lid of the glue pot:

::: {.verse}
**The Tray of Four**

| An even floor goes home by fours,
|     And nobody is over.
| An odd one leaves its middle tile
|     Alone among the clover.
|
| So two floors leave you none, or one,
|     Or two, but not another.
| If three are sitting on your cart,
|     Get up. Don't blame your father.
:::

Rennagrun had followed the guests to their chairs, and he believed them. But he was a man who trusts a thing when he can walk round it. All this multiplying had been done in the air. Is there no proof that somebody can lay on a floor and look at?

## The mathematical secret

> **Squares and the number 4.** For each whole number $x$, the square $x^2$ leaves $0$ (if $x$ is even) or $1$ (if $x$ is odd) when it is divided by $4$. So if $n\equiv3\pmod 4$, then $n\ne x^2+y^2$ for all whole numbers $x$ and $y$.
>
> **Theorem (Fermat).** An odd prime $p$ is a sum of two squares if and only if $p\equiv1\pmod 4$. Also $2=1^2+1^2$.
>
> **Proof for $p\equiv1\pmod 4$.** Take $a$ with $a^2\equiv-1\pmod p$ and $m$ with $m^2<p<(m+1)^2$. Among the $(m+1)^2>p$ pairs $(x,y)$ with $0\le x,y\le m$, two have the same $ax-y$ modulo $p$. Let $X$ and $Y$ be the differences of these pairs. Then $Y\equiv aX$, so $X^2+Y^2\equiv(1+a^2)X^2\equiv0\pmod p$, and $0<X^2+Y^2\le2m^2<2p$. Hence $X^2+Y^2=p$.

How to read the signs: $n\equiv3\pmod 4$ says that $n$ leaves the remainder $3$ when it is divided by $4$. In the same way, $a^2\equiv-1\pmod p$ says that $a^2$ is one less than a multiple of $p$. The words "if and only if" make a promise in both directions: the good odd primes are the ones that leave $1$, and there are no others. The number $p$ cannot be equal to $m^2$, because a prime is no square.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum of two squares | A floor for the dancers and one for the band | Say exactly when a load is good |
| Remainder of a square | One tile and four equal rectangles | A square leaves $0$ or $1$ |
| Obstacle | Three tiles on the cart | Refuse infinitely many loads at once |
| Pigeonhole principle | Sixteen guests on thirteen chairs | Know that two are equal without a search |
| Fermat's theorem | The primes with a thick frame | A prime that leaves $1$ always lies down |

## Think about it

1. A load leaves $2$ when it is divided by $4$, and it is a good load. What do you know about the sides of the two floors?
2. If the custom asked for three square floors and not for two, would the remainder $3$ still be an obstacle?
3. Suppose that the numbers on the cards go only from $0$ to $2$. Which step of the proof for $13$ breaks?

::: {.answers}
**Answers.** 1. Both sides are odd. Each floor must leave $1$, because $0+0=0$ and $0+1=1$ are not $2$. 2. No. Three odd floors leave $1+1+1=3$. For example $11=9+1+1$. 3. There are only nine guests for thirteen chairs. Then it is possible that nobody shares a chair, and we have no two cards to subtract. With the rule $5x-y$ this happens indeed.
:::

## History notes

**A letter on Christmas Day.** On 25 December 1640, Pierre de Fermat wrote to Marin Mersenne that each prime which leaves $1$ when it is divided by $4$ is a sum of two squares. He said that he had an irrefutable proof. He did not send it. About fifteen years before, Albert Girard had already described the numbers that are sums of two squares. A complete proof came from Leonhard Euler, who published it in 1760, long after both men were dead. A guess can lie on the cart for more than a hundred years before somebody finds the reason.

*Source: H. L. Chan, "Windmills of the minds", arXiv 2112.02556; R. Bacher, arXiv 2210.07657; Euler Archive, E241.*

**Two floors too many.** A prime that leaves $1$ can be laid in one way only, apart from the order of the two floors. Euler used this as a test for primes in a paper of 1758. He looked at the number $1{,}000{,}009$. One pair of floors is easy to see, $1000^2+3^2$. But there is a second one: $972^2+235^2$. So the number is not prime. Indeed it is $293\times3413$. The two floors tell you that the number has parts before you have found a single one of them.

*Source: Euler Archive, E228, "On numbers which are the sum of two squares".*
