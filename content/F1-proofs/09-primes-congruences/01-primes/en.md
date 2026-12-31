---
title: The Parcels That Would Not Split
form: 2
quote: "I have laid out the twenty-three in every way I know. They are still one row, and now they look pleased about it."
by: "Oliver, in the delivery book"
---

A mason can cut a rod wherever he likes. Nobody may cut a parcel. Somebody has tied it up with string and written "fragile" on it, and so at the post office of the Kingdom of Why the number alone decides whether a heap goes into equal parts.

The post office was short of hands that week, because half the kingdom was at the apple harvest. Professor Abel had offered his help, and Alice and Oliver had come with him. Euclid the cat had not been asked, and had come first. The postmistress, a small woman with ink on her cuffs, showed them the long table and the rule of the house: parcels lie on the table in equal rows, at least two rows, and at least two parcels in each. A single long row blocks the door.

On Monday morning there were 24 parcels, and Oliver could choose.

| Rows | Parcels in a row | Together |
|---:|---:|---:|
| 2 | 12 | 24 |
| 3 | 8 | 24 |
| 4 | 6 | 24 |

Whoever walks round to the short side of the table sees 12 rows of 2 instead of 2 rows of 12. So each line of the list stands for two ways to lay them.

![Figure 1. Twenty-four parcels, three tables.](figs/01-en.svg)

Then a farmer came to the counter, gave his reason (in this kingdom one pays with reasons), and carried one parcel home. Now there were 23.

Oliver tried two rows, and one parcel was left over. With three rows 2 were left, with four rows 3, and with five rows 3 again. At last he put six in a row and had three full rows and a fourth with a gap at its end. Euclid looked at the gap, stepped up on the table, turned round once and lay down in it.

![Figure 2. Four rows of six. The last place is taken by a cat.](figs/02-en.svg)

It was the neatest table of the day. The postmistress, who had her reading glasses on for the ink and not for the parcels, weighed the twenty-fourth piece, found it heavy, and stuck a label on its back.

::: {.verse}
**The Twenty-Fourth Parcel**

| Four rows of six, but one too few:
|     There was a gap beside the door.
| The cat lay down, as cats will do,
|     And filled it up to twenty-four.
|
| They weighed him and they wrote his weight,
|     They stuck "This Side Up" on his fur.
| He shut his eyes and lay in state,
|     And only spoilt it with his purr.
|
| But when the string came out, he rose
|     And walked off with the label, too.
| The gap came back, and now one knows
|     That twenty-three is one too few.
:::

## Trying is not knowing

Oliver had five failures behind him. Do five failures prove that it cannot be done? Perhaps eleven rows would have worked, and nobody had thought of it.

One could try each number of rows from 2 to 22. That is a real proof, because then no case is missing. But Alice, who had watched him, said that he could have stopped after four rows, and she had a reason. Suppose that 23 parcels lie in a proper table. Walk round it until the number of rows is the smaller of the two numbers, or equal to the other. If there were 5 rows, there would be at least 5 parcels in each, and that makes 25. So many parcels are not there. The smaller number can only be 2, 3 or 4.

![Figure 3. Five rows of at least five need 25 parcels. So a table of 23 would have fewer than five rows.](figs/03-en.svg)

The four can be saved as well. Four rows are two double rows, so if two rows leave something over, four rows cannot come out even. There remain two tests: $23=2\cdot11+1$ and $23=3\cdot7+2$. Both fail, and now it is certain for all numbers of rows at once.

Take a heap of two or more parcels that can be laid only as a single row. Its number has only two divisors, 1 and itself. (A divisor of a number goes into it without a remainder, as in Chapter 8.) Such a number is called **prime**. A number that can be laid as a proper table is called **composite**.

Which ones are prime? Oliver guessed that it must be the odd numbers, because the even ones fall into two rows. But 9 lies in three rows of three, and 15 in three rows of five. And 2 is even, and prime all the same: two parcels make no table with at least two in each row. No other even number is prime.

![Figure 4. The heaps from 1 to 12, each laid as nearly square as it will go. The orange ones are prime.](figs/04-en.svg)

And 1? A single parcel makes no table either. But its two divisors, 1 and itself, are only one divisor, and 1 is counted neither among the primes nor among the composite numbers. People have chosen it so, and in tale 9.3 a letter with sixty stamps shows why.

For a larger number the test goes in the same way. Take 91. The next square is $10\cdot10=100$, so the smaller side is at most 9. And it is enough to try the primes 2, 3, 5 and 7: if some table has 4, 6, 8 or 9 rows, the rows can be taken together in equal groups, and there is a table with 2 or 3 thick rows too. With 7 it goes: $91=7\cdot13$. For 97 all four fail, and 97 is prime.

Whoever wants all the primes up to 100 can save the dividing. The post office has a wall with a hundred pigeonholes. Alice left hole 1 out, put a pea into each second hole after 2, into each third hole after 3, and did the same with 5 and with 7. From 2 up, each hole that still has no pea is prime. To see why, take a composite number up to 100. The smaller side of its table is at most 10, because $11\cdot11$ is already 121. As with 91, there is then a table with 2, 3, 5 or 7 thick rows too. So this number has got a pea. The primes up to 100 are 25.

![Figure 5. The wall with a hundred holes. The dark holes got no pea: they are the 25 primes up to 100.](figs/05-en.svg)

This way of sorting is called the **sieve of Eratosthenes**.

## A slip with a blue stain

In the afternoon it rained through the roof, and the drops fell on the delivery slips. On one of them stood: "4 streets, all with the same number of houses, namely", and then came a blue stain. One parcel was meant for each house. At the bottom one could still read: "All bags full." The village used red bags, and a red bag holds 6 parcels. The bags lay at the bottom of the cart, under the apples. One could have unloaded the whole cart in the rain and counted. Oliver said that thinking was drier.

Oliver thought it through. The number of parcels is 4 times the stain, and 6 goes into it. But 6 does not go into 4. So 6 must go into the stain, and there are 6 houses in a street, or 12, or 18. He told the driver 12.

The driver was back in an hour. In the village he had found 36 parcels under the apples. He had given 12 to each street, and in the fourth street a lady to whom nothing was left had thrown a slipper at him. She had taken her time to aim. Each street had 9 houses.

| | Four | times nine | makes 36 |
|---|---|---|---|
| Does 6 go into it? | no | no | yes, 6 bags |
| Does 2 go into it? | yes | no | yes |
| Does 3 go into it? | no | yes | yes |

The word at fault in Oliver's reasoning is "so". The bag of 6 had split up. Its 2 was in the four and its 3 was in the nine, and nobody had noticed, because all bags were full.

![Figure 6. Six goes into four times nine, but into neither of them. The parts of the six are in different places.](figs/06-en.svg)

The next slip had a stain in the same place. Again 4 streets, again one parcel for each house, again all bags full, and again they lay under the apples. But these were grey bags, and a grey bag holds 7.

Seven is prime. It cannot split up in this way. Does this prove that 7 goes into the stain? Alice looked for a reason, and she found one with two carts.

Load the parcels of the whole village on a cart. They fill the bags. Load a second cart in the same way, and together there are 8 streets, and the bags are still all full. Now give away 7 of these 8 streets. The parcels of 7 equal streets fill bags as well, as many bags as there are houses in a street: from each house number take the 7 parcels, one from each street, and put them in one bag. Full bags are taken away from full bags, and so full bags are left. But what is left is one street.

![Figure 7. Two villages are 8 streets. Take away 7 streets, and one street remains, still in full bags of 7.](figs/07-en.svg)

So the houses of one street are 7, or 14, or 21. No street in that village has more than a dozen houses, and the driver was sent off with 7 parcels for each. This time he came back with no slipper, and with an apple.

The trick needs only one thing: two times 4 is one more than 7. With 5 streets one would load three villages, since $3\cdot5=15$ is one more than $2\cdot7$, and give away 14 streets. With 6 streets one would load six villages, since $6\cdot6=36$ is one more than $5\cdot7$, and give away 35 streets. Does one always find such a pair? In Chapter 8 we saw when. If two numbers have no common divisor except 1, then some multiple of the one is one more than some multiple of the other. Now 7 has only the divisors 1 and 7. If 7 does not go into the number of streets, only the 1 is left as a common divisor, and the trick can begin. The same is true of each prime in the place of the 7.

With the red bags the trick cannot begin. The multiples of 4 are 4, 8, 12 and so on, those of 6 are 6, 12, 18 and so on, and all of them are even. They never differ by one.

So the rule is this. If a prime goes into a product, it goes into one of the two factors. It may go into both, as 7 does in $7\cdot14$. The rule is called **Euclid's lemma**. The cat, who was busy licking off his label, heard his name and looked up.

## The road so far

![Figure 8. What lies on what. The new property of the primes needs their definition and the trick with one more.](figs/08-en.svg)

::: {.verse}
**The Blot**

| Now six goes into four times nine,
|     But not in nine and not in four.
| The two was here, the three was there,
|     And six was one whole thing no more.
|
| And seven goes in four times what?
|     The ink has run, and none can see.
| But seven never breaks in two,
|     So in the blot it has to be.
:::

In the evening the postmistress stamped the last letters. She has a stamp with a 2 on it, one with a 3, one with a 5, and on each page of her album is another prime. She has them all, she says. The hundred holes in the wall end at 100, but do the primes end anywhere?

## The mathematical secret

> **Prime number.** A natural number $p\ge2$ is prime if its only positive divisors are $1$ and $p$. A number $n\ge2$ that is not prime is composite. Then $n=ab$ with $1<a<n$ and $1<b<n$. The number $1$ is neither.
>
> **How far one must test.** If $n$ is composite, then some prime $p$ with $p^2\le n$ divides $n$.
>
> **Euclid's lemma.** Let $p$ be a prime. If $p\mid ab$, then $p\mid a$ or $p\mid b$.

The sign $p\mid a$ is read "$p$ divides $a$" and means that $p$ goes into $a$ without a remainder.

The second sentence is Alice's walk round the table. In $n=ab$ let $a$ be the smaller side, or equal to the other. Then $a\cdot a\le a\cdot b=n$. Each number from 2 up has a prime divisor (Chapter 7), so there is a prime $p$ that divides $a$. It divides $n$ too, and $p\cdot p\le a\cdot a\le n$.

The third sentence is the two carts. If $p$ does not divide $a$, their only common divisor is $1$. So there are whole numbers $x$ and $y$ with $xa=yp+1$ (Bézout's identity, Chapter 8). Multiply by $b$:

$$x\cdot ab-y\cdot p\cdot b=b.$$

Here $x\cdot ab$ are the full carts, $y\cdot p\cdot b$ are the streets that one gives away, and $b$ is the street that is left. With 4 streets it reads $2\cdot4b-1\cdot7b=b$. Now $p$ divides $ab$ and it divides $p\cdot b$. So it divides the difference, and that is $b$. For a product of three or more factors one uses the lemma again and again: if a prime divides a product, it divides one of the factors.

A composite number breaks the rule each time. If $n=a\cdot b$ is a proper table, then $n$ goes into $a\cdot b$, but it is too large to go into $a$ or into $b$. So the primes are the numbers from 2 up that keep the rule.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Prime | A heap that lies only in one row | The numbers from which the others are built |
| Composite | A heap that makes a proper table | Taking a number apart |
| Test up to the square root | 25 parcels are too many for 23 | Stop early and still be certain |
| Sieve | The holes without a pea | All primes up to a limit at once |
| Euclid's lemma | Two carts, and one street is left | A prime that is in a product is in one of the factors |

## Think about it

1. Which of the numbers 51, 53, 57 and 59 are prime?
2. The number 199 is prime. Which primes do you have to try before you can be sure?
3. Bags for 10 parcels, 4 streets, all bags full. Oliver says that 10 goes into the number of houses in a street. Find the smallest number of houses that proves him wrong.

::: {.answers}
**Answers.** 1. $51=3\cdot17$ and $57=3\cdot19$ are composite. For 53 and 59 one tries 2, 3, 5 and 7, all fail, and $11\cdot11=121$ is already larger. So 53 and 59 are prime. 2. The primes 2, 3, 5, 7, 11 and 13. The next one is 17, and $17\cdot17=289$ is larger than 199. 3. Five houses. Then there are $4\cdot5=20$ parcels, two full bags. The 10 has split up: its 2 is in the four and its 5 is the five.
:::

## History notes

**Numbers in a straight line.** Long before the word "prime" was used, somebody had the picture of the single row. The Greek writer Iamblichus reports that Thymaridas called a prime number "rectilinear", which means "in a straight line". The reason was that such a number can be shown only in one dimension: a row, and never a rectangle. In English the name "prime number" is found in 1570, in the translation of Euclid by Henry Billingsley. And for a long time books did not agree about the first one. A school algebra by Joseph Ray from 1866 begins its list of the primes with 1, 2, 3, 5.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor History of Mathematics Archive.*
