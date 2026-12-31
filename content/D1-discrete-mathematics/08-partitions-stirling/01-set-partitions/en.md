---
title: The New One Sits Down, or Takes a New Boat
form: 2
quote: "I paint all my boats on the same day and with the same brush, so that none of them gets ideas."
by: "The ferrywoman, who is paid by the crossing"
---

The ferrywoman sells a season ticket that is valid until the passengers run out of company. It is for groups who cross the harbour together every morning. The ticket says how many boats the group takes. Each morning the group shares itself out among the boats in a way that it has not used before, so nobody has to hear the same conversation twice. When there is no new way left, the ticket is over. It costs one coin for each crossing, and it is paid in advance.

"In advance" is the difficulty. One Monday the baker, the tailor, the gardener and the postwoman came to the pier and asked for a ticket with two boats. The ferrywoman gave them life jackets with the numbers $1$ to $4$, in this order. A boy called Oliver, who likes to be quick, worked out the price. Each of the four gets into the left boat or into the right one, and $2\cdot2\cdot2\cdot2$ makes $16$ coins. They paid. On the eighth morning the four stood on the pier until noon and found no new way to get in. Then they asked for nine coins back.

What had Oliver counted?

## When are two crossings the same?

The rules of the ferry are painted on a board. Everybody comes along. No boat goes out empty. Each boat holds as many people as get in. The boats look alike and have no names, and it does not matter who sits on which bench. So a crossing is described completely if one says who is with whom.

![Figure 1. The ferrywoman, her board, and the crossing in which the baker goes with the gardener and the tailor with the postwoman.](figs/01-en.svg)

Such a division is called a **partition** of the set of people: each person is in exactly one group, and no group is empty. The groups are called **blocks**. At home a partition is a thin wall in a room. Here the word means the whole division, with all its groups, but the wall is still useful for writing it down: $13\mid24$ says that the baker sits with the gardener, and the tailor with the postwoman. $24\mid13$ and $31\mid42$ are the same partition, because nobody has changed company.

Now the list of the four passengers can be made without a gap. Either somebody sits alone, or both boats have two people, and then number $1$ has one of three partners.

| Company | The crossings | How many |
|---|---|---:|
| One person sits alone | $1\mid234$, $2\mid134$, $3\mid124$, $4\mid123$ | 4 |
| Two and two | $12\mid34$, $13\mid24$, $14\mid23$ | 3 |

![Figure 2. All seven crossings of four people in two boats.](figs/02-en.svg)

The four were right. Oliver had counted boats that have a left and a right. Two of his $16$ answers put everybody into the same boat, and the other goes out empty, which is forbidden. The other $14$ come in pairs. If all of them change over from left to right and from right to left, it is a different answer and the same company. So $(16-2)/2=7$ crossings are left.

![Figure 3. Oliver's sixteen answers. Each orange pair is one crossing, and the two grey answers have an empty boat.](figs/03-en.svg)

::: {.verse}
**The Season Ticket**

| Two boats, says the ticket, and all four must ride,
| And nobody minds on which bench or which side.
| For seven fine mornings the company's new.
| The eighth comes along, and there's nothing to do.
|
| They trade left for right, and they hear, word for word,
| The very same talk that on Monday they heard.
| "Then let one go empty!" the passengers say.
| "No boat," says the woman, "goes empty away."
:::

## The fifth jacket

The next group came with a fifth person, the clockmaker, and asked for three boats. One could write a list again, but in a long list something is easily missing. Oliver's friend Alice wanted the number without the list. She let the clockmaker, who has jacket $5$, wait on the pier until the other four were in their boats. After that, only two things can happen.

**He sits down with others.** Then the four are in three boats already. No boat is empty, so each of the three has one passenger, and the fourth person sits with one of these. Exactly two of the four share, and there are $6$ pairs: $12$, $13$, $14$, $23$, $24$ and $34$. Each time he can choose among three boats. They have no names, but he can tell them apart by the people in them. That gives $3\cdot6=18$ crossings.

**He takes a new boat.** Then the four are in only two boats, and we know that there are $7$ ways for that. He has nothing to choose, because all empty boats look alike. That gives $7$ crossings, and together there are $18+7=25$.

![Figure 4. The clockmaker comes last. He joins one of three boats, or he takes a new one.](figs/04-en.svg)

Is no crossing missing, and is none counted twice? Take any crossing of the five and lift the clockmaker out. If he sat alone, his boat disappears, and two boats are left. If he had company, three boats are left, and we can still see which one was his. So each crossing of the five comes from exactly one crossing of the four and one choice. This reason does not need the numbers $5$ and $3$. It holds for every last passenger and for every number of boats.

The number of partitions of $n$ things into $k$ blocks is written $S(n,k)$ and read "S of n and k". It is called a **Stirling number of the second kind**. There is a first kind too, and it waits for the dances of 8.3. The reason above now reads

$$S(n,k)=k\cdot S(n-1,k)+S(n-1,k-1).$$

The new one sits down in one of $k$ boats, or takes a new one. To start, we need the edges. One boat can be filled in one way, with everybody in it. If there are as many boats as people, each sits alone, which is again one way. With more boats than people there is no way at all. And if nobody comes and no boat is needed, there is also one way: the pier stays as it is. So $S(0,0)=1$. From this, each row of the table comes out of the row above it.

| People | 1 boat | 2 boats | 3 boats | 4 boats | 5 boats | 6 boats |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3 | 1 | 3 | 1 | 0 | 0 | 0 |
| 4 | 1 | 7 | 6 | 1 | 0 | 0 |
| 5 | 1 | 15 | 25 | 10 | 1 | 0 |
| 6 | 1 | 31 | 90 | 65 | 15 | 1 |

![Figure 5. Where the 90 comes from: three times the number above it, plus the number to the left of that one.](figs/05-en.svg)

So a ticket for six people and three boats costs $3\cdot25+15=90$ coins, and nobody had to write down ninety crossings.

## Two shortcuts and a pot of paint

With two boats one does not need the table. Number $1$ sits down first. Then each of the others answers one question: do you get into the same boat? For four people that makes $2\cdot2\cdot2=8$ lists of answers, and in one of them all say yes and the second boat stays empty. So $S(4,2)=2^3-1=7$, and in general $S(n,2)=2^{n-1}-1$. With only one boat less than people, exactly one pair shares, and one has to choose the pair: $S(n,n-1)=\binom n2$. This sign from Chapter 2 is the number of ways to choose $2$ of $n$ people, and for six people it is $15$.

And if the ferrywoman paints a name on each of her boats? Then the three groups of each partition can be put into three named boats in $3\cdot2\cdot1=6$ ways, and all six are different, because no boat is empty. So $90$ becomes $540$. Chapter 5 found such numbers by adding and taking away. Six people have $3^6=729$ answers. Choose one of the three boats to stay empty and let all six get into the other two: these are $3\cdot2^6=192$ answers, and they go. But everybody in the first boat means that the second is empty and the third too, so this answer went twice. The same holds for the other two boats, and $3$ answers come back. That makes $729-192+3=540$, and the two chapters agree.

And if Oliver had divided his $16$ by $2$ at once? The $8$ is a correct number for a pier where one boat may stay empty. It counts the seven crossings and the one with everybody in the same boat. This pier forbids an empty boat, so he has to take two answers away first, and then divide.

## Three passengers and four piers

What is all this good for, if one does not sell tickets? It takes powers apart. On the other side of the harbour there are four piers, and they have names. Three passengers each say where they want to land. That makes $4\cdot4\cdot4=64$ answers.

Now count the same $64$ answers a second time. All who want to go to the same pier share a boat, and different boats go to different piers.

| Boats | Partitions of the three | Piers for the boats | Answers |
|---:|---:|---:|---:|
| 1 | 1 | 4 | 4 |
| 2 | 3 | $4\cdot3$ | 36 |
| 3 | 1 | $4\cdot3\cdot2$ | 24 |

![Figure 6. The 64 answers, sorted by the number of boats.](figs/06-en.svg)

It is the same table for every number of piers $x$, so

$$x^3=x+3\,x(x-1)+x(x-1)(x-2).$$

Such a product, in which each factor is one smaller than the last, is a falling factorial. We know it from Chapter 2. For $n$ passengers, the piece with $k$ boats is $S(n,k)$ times the falling factorial with $k$ factors. Such pieces are easier to add up than powers. The products $1\cdot0$, $2\cdot1$, $3\cdot2$, $4\cdot3$, for example, make $20$, and that is a third of the next product, $5\cdot4\cdot3$.

The formula holds even if $x$ is no number of piers, as $x=\frac12$. Both sides are polynomials, that is, sums of powers of $x$ with numbers in front. Two polynomials that agree for all of $x=0,1,2,3,\dots$ agree everywhere. We take this on trust. Its reason belongs to algebra.

## The road so far

![Figure 7. From the season ticket to the powers.](figs/07-en.svg)

From one row of the table to the next, only the last passenger was asked.

::: {.verse}
**One More**

| One more comes running down the pier.
| Two things can happen to her here.
| She joins some others in their boat:
| One way for every boat afloat.
| Or else a new boat is her own,
| And that's one way: she sits alone.
| Add both of these, and you are through.
| The row above has made the new.
:::

In the last boat home the passengers were singing. The song had four lines, and Alice, who is fond of ends, listened to the end of each line. The second rhymed with the fourth. In how many other ways could four lines rhyme with each other, and does one have to sing them all to find out?

## The mathematical secret

> **Partition of a set.** A partition of a set is a division of it into blocks. No block is empty, and each element lies in exactly one block. The order of the blocks does not count.
>
> **Stirling numbers of the second kind.** $S(n,k)$ is the number of partitions of a set with $n$ elements into $k$ blocks. $S(0,0)=1$, and $S(n,0)=S(0,k)=0$ for $n,k\ge1$. For $n,k\ge1$ also
> $$S(n,k)=k\,S(n-1,k)+S(n-1,k-1).$$
>
> **Two columns.** For $n\ge2$: $S(n,2)=2^{n-1}-1$ and $S(n,n-1)=\binom n2$.
>
> **Powers.** For each number $x$ and each $n\ge1$, the power $x^n$ is the sum of the products
> $$S(n,k)\cdot x(x-1)\cdots(x-k+1)\qquad\text{for }k=1,2,\dots,n.$$

Read the rule aloud: the last element joins one of the $k$ blocks of the others, or it is a block by itself. In the last line, the product has $k$ factors. For $k=1$ it is only $x$. The number of ways to fill $k$ boxes with names, none empty, is $k!\,S(n,k)$, where $k!=1\cdot2\cdots k$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partition of a set | Who is with whom, on boats without names | Say exactly what is counted |
| Named or not | Seven crossings, sixteen answers | Find out why a count is too large |
| The rule for $S(n,k)$ | The last one sits down, or takes a new boat | Make each row from the row above |
| $S(0,0)=1$ | Nobody comes, and the pier stays as it is | Start the table |
| Two blocks | "Do you sit with number 1?" | A number without a table |
| Powers from falling factorials | Three passengers, four piers | Take a power apart into easier pieces |

## Think about it

1. Write down all partitions of the four passengers into three blocks. Which number of the table do you check with that?
2. How much is a ticket for seven people and three boats?
3. Eight children get into two boats without names, and none stays empty. Somebody says: $2^8=256$, half of it is $128$. The table says $127$. Who is missing, or who is there too often?

::: {.answers}
**Answers.** 1. $12\mid3\mid4$, $13\mid2\mid4$, $14\mid2\mid3$, $23\mid1\mid4$, $24\mid1\mid3$, $34\mid1\mid2$. These are six, and $S(4,3)=6$. 2. $S(7,3)=3\cdot S(6,3)+S(6,2)=3\cdot90+31=301$ coins. 3. The two answers with everybody in one boat are among the $256$, and an empty boat is not allowed. One has to take them away first: $(256-2)/2=127$. Half of all answers also counts the crossing with everybody in one boat.
:::

## History notes

**A table from Edo.** In 1782, in Japan, Masanobu Saka gave the rule of this tale in his work *Sanpō-Gakkai*. He used it to work out the numbers for up to eleven things. The numbers themselves had been found before him. They are in the book *Methodus Differentialis* that James Stirling published in 1730. For Stirling they had nothing to do with groups. He wrote powers with falling factorials, because he wanted to make the sums of endless series faster to calculate, and he did not use the rule that Saka gave later.

*Source: Toufik Mansour and Matthias Schork, "Commutation Relations, Normal Ordering, and Stirling Numbers", CRC Press, 2016, Chapter 1.*

**A name, and a small township.** The first person who called them Stirling numbers was Niels Nielsen, in 1904, and he said that T. N. Thiele had suggested the name to him. A name does not stop people from finding a thing again. In the early 1930s Hansraj Gupta worked "in a small township away from what was then the only University in the Panjab". He discovered the Stirling numbers a second time, by himself, and wrote about them in his doctoral thesis.

*Source: Donald E. Knuth, "Two notes on notation", American Mathematical Monthly 99, 1992, arXiv:math/9205211.*
