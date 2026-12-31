---
title: The Hundred Endless Corridors
form: 2
quote: "Please return this suitcase to room 907, wherever room 907 may be tonight."
by: "Label on a suitcase in the hall"
---

When the coffee was ready next morning, the wheels were still rolling into the yard. The porter had counted ninety-nine houses. Each had a corridor with the rooms 0, 1, 2, 3 and so on, each had been full, and now all their guests sat on their suitcases and looked at him. With his own house that made a hundred.

He knew what to do with one endless crowd. Everybody in the house doubles the room number, and the crowd takes the odd rooms. So he picked up the speaking tube and began. After the fourth house the lady from room 1 had been in the rooms 2, 4, 8 and 16, and she asked him how long this would go on. He worked it out on the back of the coffee bill. After ninety-nine houses she would live in room $2^{99}$, and that is a number with thirty digits. She would have carried her suitcase ninety-nine times.

"Then let everybody move just once," said Oliver.

It is not often that the porter puts down the speaking tube to listen to somebody.

## The last two digits

Oliver gave each house a number, from 0 for the porter's own up to 99. Then he told everybody the same rule: write down your old room number, and put the two digits of your house behind it. The guest from room 9 of house 7 writes 9 and then 07, and moves into room 907. The lady from room 1 lives in house 0, so she writes 1 and then 00 and goes to room 100, and there she stays.

| Old place | New room |
|---|---:|
| house 7, room 9 | 907 |
| house 7, room 42 | 4207 |
| house 30, room 2 | 230 |
| house 0, room 1 | 100 |
| house 99, room 0 | 99 |

In the last line he writes 0 and then 99. That is 099, and a door leaves out zeros in front.

Can two guests meet at one door? Read a door backwards. On door 4207 the last two digits are 07, so the guest comes from house 7, and what stands before them is 42, the old room. Door 7 is read as 007, so there sleeps the guest from room 0 of house 7. Each door names exactly one old place, so nobody has to share. And each old place names a door, so nobody is forgotten. The new room is $100n+k$ for the guest from room $n$ of house $k$.

![Figure 1. A door number is cut into two parts. The front is the old room, and the last two digits are the house.](figs/01-en.svg)

::: {.verse}
**The Last Two Digits**

| "My house, it was seven. My room, it was nine.
| So nine hundred seven tonight will be mine."
| "My house, it was thirty. My room, it was two.
| Two hundred and thirty, and how do you do?"
|
| So each carries home in the tail of his door
| The house where he slept on the evening before.
| And in front of the tail stands the room that he had,
| So nobody's lost, and the porter is glad.
:::

![Figure 2. The first rooms after the move, a hundred in each row. The guests from house 7 live one below the other, and each house has its own column.](figs/02-en.svg)

By ten o'clock all the hundred corridors had become one. The porter shook Oliver's hand, and it was the hand with the whistle in it.

## A house for each number

At eleven o'clock a boy on a bicycle brought the news from the next valley. Its houses had shut too. They had no use for a last one either. There was a house 1, a house 2, a house 3 and so on, one for each number, and each was full. The porter's own house was number 0.

Oliver took a clean sheet of paper. This time two digits were not enough, and no other number of digits is, for behind house 999 there is a house 1000. Well, then one house after the other. All the guests of house 0 get their keys first, then all the guests of house 1.

But the first ones have no last guest, so house 1 never gets a key. Yesterday Oliver had walked along the first row of the yard and never come to the second. The same trap was waiting here, and Alice saw it, because she had been standing beside poor $\frac12$ at the time.

And the same way leads out of it. A guest is again a pair of numbers, the house and the old room. So one goes by slanting rows. Row 0 is the guest from house 0, room 0. Then come all those whose two numbers add up to 1, then those with the sum 2, and each of these rows has an end.

| New rooms | old room 0 | old room 1 | old room 2 | old room 3 |
|---|---:|---:|---:|---:|
| house 0 | 0 | 2 | 5 | 9 |
| house 1 | 1 | 4 | 8 | 13 |
| house 2 | 3 | 7 | 12 | 18 |
| house 3 | 6 | 11 | 17 | 24 |

![Figure 3. One walk through all the houses. It goes up at a slant, from room 0 of one house to house 0, and then it begins again one house further down. The cat walked down each slant. Going up serves as well, because each slant has an end.](figs/03-en.svg)

Where does the guest from house 3, room 2 go? The sum is 5. The rows with the sums 0 to 4 have $1+2+3+4+5=15$ guests, who fill the rooms 0 to 14. Then come the rooms 15, 16 and 17 for the old rooms 0, 1 and 2. So the guest gets room 17, as the table says.

The way back works as well. Who sleeps in room 50? Nine slanting rows have $9\cdot10/2=45$ guests, and ten have 55. So this one has the sum 9 and is five steps after the first in its row. That is old room 5, and the house is $9-5=4$.

So the guests from all the houses of all the numbers fit into one house. Say it in the language of the queue: if you have a list of collections, and for each of them a list of its members, then there is one list of all the members together. A guest who has slept in two of the houses is on it twice, and one of the two is struck out, as we did with the fractions.

"A list for each of them," said Professor Abel to his cup. "Remember to ask for it."

He was right to say so. The guests of house 12 had lost their keys and forgotten their room numbers, and the porter could do nothing before somebody had put them in some order. For one such house, somebody simply does it. For endlessly many such houses, an order has to be chosen for each of them at once. The usual rules of mathematics have a rule that allows this. We take it on trust here and look at it in Tale 10.8. When a formula tells the order in each house, nobody has to choose.

## Labels with several numbers

At noon came the luggage. On the first trunk stood three numbers: house 1, floor 2, shelf 3. The porter knew only what to do with two. So Alice did it twice. The first two numbers, 1 and 2, have the sum 3. The slanting rows before have $1+2+3=6$ places, so their place is $6+2=8$. Now there are only two numbers left, 8 and 3. They have the sum 11, and $11\cdot12/2=66$ places come before, so their place is $66+3=69$. From 69 one can go back to 8 and 3, and from 8 to 1 and 2.

![Figure 4. Three numbers become two, and two become one. The same steps lead back.](figs/04-en.svg)

With four numbers it takes one step more, and with ten numbers nine steps. But the labels were not all of the same length. One trunk had two numbers, one had seventeen, and one label was empty. And a place for a pair must not be mixed up with a place for a row of three. Is there one number for each finite row, however long, so that no two rows get the same?

This is work for the prime numbers. Chapter 9 has shown that each whole number from 2 on is a product of primes in one way only, apart from the order. So let the first number of the row say how many times 2 is taken, the second how many times 3 is taken, the third 5, and so on. The row 2, 0, 1 would give $2^2\cdot3^0\cdot5^1=20$, where $3^0$ is 1, because 3 is not taken at all.

But the row 2, 0, 1, 0 gives $2^2\cdot3^0\cdot5^1\cdot7^0=20$ as well. The zero at the end leaves no trace. The repair is small: take each prime once more than the row says. Then a zero leaves one factor behind. The number that comes out is the **key number** of the row.

| Row | Product | Key number |
|---|---|---:|
| 2, 0, 1 | $2^3\cdot3^1\cdot5^2$ | 600 |
| 1 | $2^2$ | 4 |
| 1, 0 | $2^2\cdot3^1$ | 12 |
| empty | nothing is taken | 1 |

![Figure 5. The key number 600 taken apart. How often each prime is there, less one, is the row.](figs/05-en.svg)

Take 90 as a test. It is $2\cdot3^2\cdot5$, so the primes 2, 3, 5 are there once, twice and once. One less each time gives the row 0, 1, 0. And 10? It is $2\cdot5$, with a hole where the 3 should be. No row has this key number. That does no harm, for a list may have gaps.

## Everything that can be written

On the wagon in front of the door stood three letters: CAB. If one writes 0 for A, 1 for B and 2 for C, then CAB is the row 2, 0, 1, and the wagon has the key number 600. In the same way the whole alphabet, the blank and the comma get numbers. So each text has a key number, however long it is, for each text comes to an end.

The porter thought about this for the length of one cup of coffee. Each letter from an aunt has a key number, and so has each recipe, each guest book, each proof, and each poem that somebody has written or will write. Everything that can ever be written down in letters stands on one endless shelf, one text behind the other, and the shelf is countable. Most of what stands there is nonsense, of course, and the shelf does not say where the good books are.

Such a list is in daily use. A computer that looks for a password or for a proof tries all texts with one letter, then all with two letters, then all with three. If there is a right one, it has a place in the list, and so the search comes to it. The time may be terribly long.

## The road so far

![Figure 6. What rests on what. The slanting walk opens two ways, the primes open a third one, and all of them end in one list.](figs/06-en.svg)

Two collections, a hundred, or one for each number: if each has its list, all of them together have one. Rows of two numbers or of three have one, and even all the finite rows together. In the evening the porter read out what he had learned, and the cat went to sleep on the suitcase for room 907.

::: {.verse}
**The Long Shelf**

| A recipe, written for cherry and plum,
| A letter that says that your uncle will come,
| A song with six verses, a ticket, a sign,
| Each one has a number, and so has this line.
|
| For all of them stop at some letter, you see,
| And what has a stop can be given a key.
| But a drum that goes on, with no beat that is last,
| Goes by every key as a train rushes past.
:::

There was in fact a drum. A thin man with a drum on his back had stood in the door for some time and had listened to the last words. His patterns never stop, he said. Each has a beat for each number, and still he had a list of them on which not one was missing. Can there be such a list?

## The mathematical secret

> **Two and a hundred.** If each of finitely many collections is countable, then all their members together are countable.
>
> **Pairs.** If $A$ and $B$ are countable, then the collection $A\times B$ of all pairs $(a,b)$ is countable. The same is true for rows of three, of four or of any fixed length.
>
> **One for each number.** If $A_0,A_1,A_2,\dots$ are countable, and a list is given for each of them, then all their members together, $A_0\cup A_1\cup A_2\cup\dots$, are countable. Member $n$ of $A_k$ gets the place $\frac{(k+n)(k+n+1)}2+n$.
>
> **Finite rows.** All finite rows of natural numbers together are countable. The row $a_1,a_2,\dots,a_r$ has the key number
> $$2^{a_1+1}\cdot3^{a_2+1}\cdot5^{a_3+1}\cdots p_r^{\,a_r+1}.$$

The sign $\cup$ is read "together with", and a member that is in two of the collections counts once. The sign $\times$ between collections makes all pairs, the first from the left one and the second from the right one. The number $p_r$ is the prime with the number $r$, so $p_1=2$, $p_2=3$ and $p_3=5$. The word "finite" in the last part cannot be left out. An endless row has no last prime, and its product never comes to an end.

For all pairs $(a,b)$ one takes the two lists. The member $a$ has some place $m$ in the first, $b$ has some place $n$ in the second, and the pair $(m,n)$ has its place on the slanting walk.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A hundred lists into one | The house in the last two digits | To mix a fixed number of lists |
| A list for each number | The walk that goes up at a slant | To mix endlessly many lists |
| A list for each one | House 12, whose guests forgot their numbers | To see what is needed before one begins |
| Key number | 600 for CAB | One number for a row of any finite length |
| One more than the row says | A zero that leaves a trace | To tell 2, 0, 1 from 2, 0, 1, 0 |

## Think about it

1. A hundred houses move in Oliver's way. Where does the guest from house 58, room 3 go? Who sleeps in room 1250?
2. There is a house for each number. Where does the guest from house 2, room 6 go? Who sleeps in room 30?
3. Find the key number of the row 0, 0, 0 and the row with the key number 1620.
4. Why is 42 not a key number?
5. Someone says: "Each text is finite, so there are only finitely many texts." In which step is the mistake?

::: {.answers}
**Answers.** 1. Room 358. In room 1250 sleeps the guest from house 50, room 12. 2. The sum is 8, so $8\cdot9/2=36$ rooms come before, and $36+6=42$. Before room 30 there are 28 rooms with the sums 0 to 6, so the sum is 7 and the old room is 2: house 5, room 2. 3. $2\cdot3\cdot5=30$. $1620=2^2\cdot3^4\cdot5$, so the row is 1, 3, 0. 4. $42=2\cdot3\cdot7$ has a hole where the 5 should be. 5. In the word "so". Each text has an end, but there is no longest text: one can always add a letter. The texts are countable and infinite.
:::

## History notes

**A proof from a friend.** At the end of 1873 Georg Cantor asked Richard Dedekind in a letter if the numbers of the line can be paired with 0, 1, 2, 3 and so on. In his reply Dedekind proved that this is possible for all numbers that solve an equation with whole numbers, such as $x^2=2$. Such an equation is a finite row of numbers, and it has only finitely many solutions, so the row and the place of the solution among them name each such number. The result stood in Cantor's paper of 1874, and it led to trouble between the two, because Cantor had used ideas of his partner.

*Source: Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory".*

**Proofs with a number.** In 1931 Kurt Gödel gave numbers to the formulas and proofs of a theory of numbers. A common way to do this uses powers of primes. In this way a sentence about numbers can speak about proofs. Today such numbers are called Gödel numbers.

*Source: Stanford Encyclopedia of Philosophy, "Kurt Gödel".*
