---
title: The Workshop on the Pier
form: 2
quote: "Four buns, somewhat cold, found in connection with mathematics. The owner may collect them. He need not."
by: "Notice at the lost property window of the ferry"
---

The last ferry had left, and the ferrywoman had hung a lantern over the old kitchen table on the pier. On it lay what Oliver had kept: a handful of coins, eight cards with the numbers from $1$ to $8$, three paper bags and the four buns. Alice added a die. Each of the three experiments has a question to which one can guess the answer. Oliver guessed wrong three times.

## The laboratory

### 1. The restless coins

Take ten coins and lay them in rows, as the crates lay in tale 8.4, with the longest row at the bottom. One move goes like this: take one coin from each row, and lay the coins you have taken down as a new row. Then put the rows in order again. From $7+3$ one gets $6+2$ and a new row of two, which is $6+2+2$. The number of coins is always ten, but the heap changes its form.

::: {.play #coin-rows}
![](figs/01-en.svg)

**Will the heap ever stand still, and if so, in which form?** Say your guess, choose a start, and make one move after the other.

On paper it goes like this. Lay ten coins in rows and write down the heap as a sum. Take one coin from each row, and make a new row of them. Write down the new sum. Go on until a sum comes that you have already written, and then begin with another heap.
:::

Here are the results. Read them after you have guessed.

| Start | The way | Moves |
|---|---|---:|
| one row of ten | $10$, $9+1$, $8+2$, $7+2+1$, $6+3+1$, $5+3+2$, $4+3+2+1$ | 6 |
| $7+3$ | $7+3$, $6+2+2$, $5+3+1+1$, $4+4+2$, $3+3+3+1$, $4+2+2+2$, $4+3+1+1+1$, $5+3+2$, $4+3+2+1$ | 8 |
| five rows of two | $2+2+2+2+2$, $5+1+1+1+1+1$, $6+4$, $5+3+2$, $4+3+2+1$ | 4 |
| ten rows of one | first to one row of ten, and then as above | 7 |

Each line ends with $4+3+2+1$, and this staircase stands still. For the move takes the stack at the wall, which has four coins, and lays it down as the row of four. The old rows have become $3$, $2$ and $1$, and the last one has vanished.

There are $42$ heaps of ten coins. We have tried all of them, and each ends at the staircase, after at most $12$ moves. For ten coins this settles the matter. For $15$ or $21$ coins it is true as well, but one needs a proof for that, which Jørgen Brandt published in 1982. What happens with eight coins is a question for the puzzles.

### 2. Eight cards and a ring

Shuffle the eight cards and lay them in a row, face up. The first place belongs to dancer $1$, the second to dancer $2$, and so on. The card on a place says whose left hand this dancer holds, as in tale 8.3. Start at dancer $1$ and follow the cards until you are back. How many dancers are in this ring? Before you shuffle, say which length you expect most often: a short one, one in the middle, or all eight?

![Figure 1. An example. Dancer 1 holds 5, 5 holds 4, and 4 holds 1 again. The other rings are found in the same way.](figs/02-en.svg)

Shuffle some twenty times and make a line for each length. You will find no favourite. All eight lengths come equally often in the long run. The first card is a $1$ in one of eight cases, and then the ring has the length one. If it is another card, one goes on to the place of that dancer. Seven cards are left for this place, and one of them is the $1$. So the length two comes in $\frac78\cdot\frac17=\frac18$ of the cases. At the next place the calculation is $\frac78\cdot\frac67\cdot\frac16=\frac18$, and so it goes on until the end.

And how many rings are there in the whole dance? Among all $40\,320$ dances of eight people they are spread like this.

| Rings | 1 | 2 | 3 | 4 | 5 or more |
|---|---:|---:|---:|---:|---:|
| Dances | 5040 | 13 068 | 13 132 | 6769 | 2311 |
| In a hundred | 12.5 | 32.4 | 32.6 | 16.8 | 5.7 |

The average can be found without the table. When the dancers come one by one, the dancer number $n$ has $n$ places: after one of the others, or alone. In one of $n$ cases there is a new ring. So this is the average.

$$1+\tfrac12+\tfrac13+\tfrac14+\tfrac15+\tfrac16+\tfrac17+\tfrac18\approx2.72.$$

### 3. Buns by the die

Write A, B and C on three bags. For each of the four buns throw the die: with $1$ or $2$ it goes into A, with $3$ or $4$ into B, with $5$ or $6$ into C. Then forget the names, and write down only the heap: $4$, $3+1$, $2+2$ or $2+1+1$. Empty the bags and begin again. Which heap comes most often? Oliver said that there were four heaps, so each would come in a quarter of the rounds.

Make $27$ rounds. (Whoever is hungry may do it with beans.) On average it looks like this.

| Heap | Ways if only the bags have names | Ways if the buns have names too | In 27 rounds |
|---|---:|---:|---:|
| $4$ | 3 | 3 | 1 |
| $3+1$ | 6 | 24 | 8 |
| $2+2$ | 3 | 18 | 6 |
| $2+1+1$ | 3 | 36 | 12 |

![Figure 2. The 27 rounds, one square for each. The heaps are not equally frequent.](figs/03-en.svg)

The die is thrown for each bun by itself, so to the die the buns have names, even if they look alike to us. Only the $81$ ways of the first drawer are equally likely. For $3+1$ there are four choices for the single bun and six for the two bags, which makes $24$. The third drawer of the chest says correctly how many heaps there are. How often they come is a different question.

Your own $27$ rounds will hardly give exactly $1,8,6,12$. Four equal numbers cannot come at all, because $27$ cannot be divided by $4$, and even four nearly equal ones would be a great surprise.

## Puzzles

For the first two the tables of the chapter are enough. For the others, take a sheet of paper.

1. Five passengers go in exactly two boats. How many crossings are there if the boats look alike, and how many if one is red and one is blue?
2. In a verse of five lines each line shall rhyme with at least one other. How many rhyme patterns are there?
3. Ten people get into nine boats that look alike, and none is empty. Ten dancers dance in nine rings. Why is it the same number, and which one?
4. Four dancers want to be at home again after two beats, all of them. In how many ways can they join hands, if a dancer may also hold his own left hand, as in tale 8.3?
5. The freight for twelve crates is $12$, and there are coins of $1$, $2$ and $3$. In how many ways can one pay, if the order does not matter? The table in tale 8.4 ends with eight crates, but its rule goes on.
6. Which drawer is it, and how many ways are there? (a) Three of eight stamps, all different, are chosen for a letter. (b) Six different keys go into two bowls that look alike, and no bowl stays empty. (c) Four different hats are hung on six numbered hooks, at most one on each.
7. How many heaps of $12$ crates have three rows that are all of different length? Take two crates from the longest row and one from the middle one, and see what is left.
8. Play the game of the coins with eight coins, starting from one row. What happens? And which heaps, with any number of coins, stand still?
9. Four people stand in a line and have quarrelled with their neighbours. No two who stand side by side want to share a boat. The boats look alike. Write down all crossings. The number is one from the row for three people. Is that an accident?

::: {.answers}
**Answers.**

1. $S(5,2)=15$ and $2\cdot15=30$. Neither boat is empty, so painting them doubles the number.
2. Eleven. All five lines rhyme, which is one pattern, or two lines rhyme and the other three do. For the two lines there are $\binom52=10$ choices.
3. In both cases two people are together and eight are by themselves. A ring of two can be danced in one way only. So one chooses the pair: $\binom{10}2=45$.
4. Each ring has one dancer or two. No pair: 1 way. One pair: 6 ways. Two pairs: 3 ways. Together 10.
5. No coin is larger than $3$. Turned on their side, these are the heaps of $12$ crates with at most three rows. One row: 1 way. Two rows: the upper one has $1$ to $6$ crates, 6 ways. Three rows: $p_3(12)=p_2(11)+p_3(9)=5+7=12$. Together $1+6+12=19$.
6. (a) The balls are three alike marks "chosen", the boxes are the eight stamps, at most one: $\binom83=56$. (b) Names on the balls only, at least one: $S(6,2)=31$. (c) Names on both, at most one: $6\cdot5\cdot4\cdot3=360$.
7. A heap of nine crates with three rows is left, and each such heap comes from exactly one of the others. So the number is $p_3(9)=7$, as in tale 8.4.
8. After $8$, $7+1$, $6+2$, $5+2+1$ the heap goes round for ever: $4+3+1$, $3+3+2$, $3+2+2+1$, $4+2+1+1$, and again $4+3+1$. Which heaps stand still? Look at $3+2+1$ first. The $1$ vanishes, the $2$ becomes the new $1$, the $3$ becomes the new $2$, and the new row is a $3$. Now take any heap that stands still. Each move brings one new row, so exactly one row must vanish, and only a row of $1$ can vanish. So there is exactly one row of $1$. After the move there is again exactly one. If it is not the new row, it was a row of $2$ before, so there is exactly one row of $2$. In the same way there is exactly one row of $3$, and so on, up to the length of the new row. A longer row cannot be there, for each move would make the longest row shorter. So only staircases stand still, with $1$, $3$, $6$, $10$, $15$ coins and so on.
9. $13\mid24$, $13\mid2\mid4$, $14\mid2\mid3$, $1\mid24\mid3$ and $1\mid2\mid3\mid4$, five in all, and $B_3=5$. It is no accident. Let $q(n,k)$ be the number of such crossings of $n$ people in $k$ boats. The last person takes a new boat or joins one of the $k$ others, but not the one of the neighbour. So $q(n,k)=(k-1)\,q(n-1,k)+q(n-1,k-1)$. Now put $n-1$ for $n$ and $k-1$ for $k$ in the rule of tale 8.1: $S(n-1,k-1)=(k-1)\,S(n-2,k-1)+S(n-2,k-2)$. This is the same rule, and both begin with $1$, for one person in one boat and for nobody in no boat. So $q(n,k)=S(n-1,k-1)$. For four people that is $1$, $3$ and $1$ crossings in two, three and four boats, and the sum over all $k$ is $B_{n-1}$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How many ways to share $n$ people among $k$ boats without names? | $S(n,k)=k\,S(n-1,k)+S(n-1,k-1)$ | An empty boat does not count |
| And if the number of boats is free? | The Bell number $B_n$, the sum of the row | Another famous row begins $1,1,2,5$ too, but goes on with $14,42$ |
| How many dances of $n$ people have $k$ rings? | $c(n,k)=(n-1)\,c(n-1,k)+c(n-1,k-1)$ | Direction counts, the start does not |
| How many heaps of $n$ crates have $k$ rows? | $p_k(n)=p_{k-1}(n-1)+p_k(n-k)$ | A crate without a name cannot be found again |
| Which rule fits a question? | Three questions lead to one of twelve drawers | Some questions fit none |
| When may one divide by $n!$? | When all $n!$ changes of the names can be seen | Two empty boxes change names, and nobody sees it |

::: {.verse}
**What the Last One Does**

| The last to come may sit with some
| Or take a boat that's new.
| The last to dance may take a hand,
| And his own hand will do.
|
| Where crates have neither name nor face,
| The last is hard to know.
| Look at the top: is there just one,
| Or more in every row?
|
| And if you'd share by six, first see
| That six are truly there,
| For empty bags can change their names
| And no one is aware.
:::

## The next door

The ferrywoman wanted to close her book for the night. She had written down for each crossing who sat with whom, and she thought that nobody could ask for more. But the baker, who had missed the last ferry, asked for more. He wanted to send word to the gardener. He himself knew only the tailor. The tailor also knew the gardener and the clockmaker, and the clockmaker also knew the postwoman. Whoever knew somebody here was known by him as well. The piano teacher was new in the city.

![Figure 3. On the left, who sat together this morning. On the right, who knows whom. What drawing belongs there?](figs/04-en.svg)

Oliver tried to sort them into boats. The baker sits with the tailor, and the tailor with the gardener. So all three are in one boat, but then the boat says that the baker knows the gardener, and he does not. "Knows" is not a rule for boats, as "rhymes with" was one in tale 8.2. It does not carry on from one to the next: it is not transitive.

And yet the baker's word could reach the gardener, by way of the tailor. Alice turned the page and put six points on it, one for each of the passengers. They had asked who sits together. How does one draw who is joined to whom?
