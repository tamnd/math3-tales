---
title: The Crew Has No Order
form: 2
quote: "We have now met one another twenty-four times. I believe we are friends."
by: "The baker, after a morning in a rowing boat"
---

On the landing below the tower ten people stood in a row, each with a number on the cap, and in front of them lay a boat with four seats. The race was a few days away, and Fendrisk wanted the best crew that these ten people could make. He had decided to try every crew once. A trial took ten minutes. He stood at the top of the tower with a list, and he shouted the numbers down.

He had counted as he counts his signals. There are ten people for the first name, nine for the second, eight for the third and seven for the fourth, and so there are

$$10\cdot9\cdot8\cdot7=5040$$

lists. That makes 35 days of rowing, by day and by night. To climb in and out costs time, and so he wanted to call new caps only when the four in the boat had tried all their orders. He began with the caps 2, 5, 7 and 9. These were the baker, the pilot, Edmund and Oliver, in this order.

| Trial | What Fendrisk shouted | Who sat in the boat |
|---|---|---|
| 1 | "TWO, FIVE, SEVEN, NINE!" | the baker, the pilot, Edmund, Oliver |
| 2 | "TWO, FIVE, NINE, SEVEN!" | the baker, the pilot, Edmund, Oliver |
| 3 | "TWO, SEVEN, FIVE, NINE!" | the baker, the pilot, Edmund, Oliver |
| 4 to 23 | twenty other orders of the same numbers | the baker, the pilot, Edmund, Oliver |
| 24 | "NINE, SEVEN, FIVE, TWO!" | the baker, the pilot, Edmund, Oliver |

![Figure 1. The ten caps on the landing. All morning Fendrisk called the same four.](figs/01-en.svg)

At eight o'clock they had rowed out for the first time, and at noon they came back for the last time. In between they had done nothing but change seats. The other six had eaten their sandwiches. Fendrisk had looked at his list all the time and never at the boat, and he noted with satisfaction that he had tried twenty-four crews.

::: {.verse}
**Between Eight and Noon**

| At eight the baker led the four,
| At nine the pilot went before,
| At ten the front was Edmund's seat,
| At noon they stood on shaky feet.
| Two dozen crews, the papers claim.
| The four on board are still the same.
:::

## What is a crew?

Alice had sat on the landing and counted nothing but faces. She asked what a crew is. Is it a list of names, or is it the four people?

A signal in Section 2.1 was a list. Red over blue is not blue over red. In a crew the seats do not matter to Fendrisk. He wants to know who goes with whom, and the four can settle the seats among themselves. So two crews are the same if the same people are in them. Such a choice without an order is called a **combination** of $k$ things out of $n$: it consists of $k$ different things that are taken from $n$ given things, and only what is in it counts. The number of these combinations is written

$$\binom{n}{k}$$

and read "$n$ choose $k$". The whole sign is one number. It is not the fraction $\frac nk$, and so there is no line between $n$ and $k$. The question of the day is $\binom{10}4$.

## Count too much, and divide

A small landing with four people and a boat for two shows how the lists and the crews belong together. There are $4\cdot3=12$ lists. Each crew appears on two of them, once in each order, so there are 6 crews.

![Figure 2. Four people and two seats. Twelve lists lie in six piles, and each pile is one crew.](figs/02-en.svg)

With ten people it is the same work with larger piles. Alice wrote each of the 5040 lists on a paper, or at least she imagined it, and laid two papers on the same pile if the same four people were on them. How high is a pile? The papers of one pile are all the orders of four people. There are four people for the first name, then three, then two, then one, and that is $4!=24$. This holds for every pile, whichever four people are on it.

![Figure 3. The pile of the crew 2, 5, 7, 9. It has 24 papers, and Fendrisk had rowed through exactly this pile.](figs/03-en.svg)

So the 5040 papers lie in piles of 24, with none left over, and the number of piles is

$$\binom{10}4=\frac{5040}{24}=210$$

This is the number of crews. With ten minutes for each, they can be tried in 35 hours instead of 35 days.

One may divide here for one reason only: each crew was counted equally often. If one pile had 24 papers and another had 12, the division by 24 would give a wrong number. "Count with the order first, then ask how often each thing was counted" is a good plan, but the second half is a real question, and it has to be answered each time.

For $k$ people out of $n$ nothing in the reason changes. There are $n^{\underline k}$ lists, and each combination stands on $k!$ of them. So

$$\binom nk=\frac{n^{\underline k}}{k!}=\frac{n!}{k!\,(n-k)!}\qquad(0\le k\le n)$$

The second form comes from Section 2.1, where $n^{\underline k}$ was $n!$ divided by $(n-k)!$. If the boat has more seats than there are people, there is no crew, and $\binom nk=0$.

## Who stays on the landing?

When four people sit in the boat, six stand on the landing. A new choice of rowers is also a new choice of those who stay, and the other way round. For this reason there must be as many ways to choose six people as to choose four:

$$\binom{10}4=\binom{10}6,\qquad\binom nk=\binom n{n-k}$$

This saves work too. As a fraction, $\binom{10}7$ has seven factors above the line and seven below. It is easier to choose the three who stay, and that gives $\frac{10\cdot9\cdot8}{3\cdot2\cdot1}=120$.

![Figure 4. The number of crews for every size of the boat, with ten people. The left half is the mirror image of the right half.](figs/04-en.svg)

At the two ends of the picture stands a 1. All ten can row in one way only. Nobody can row in one way only as well: the boat stays at the landing, and everyone sees it there. So $\binom{10}{10}=\binom{10}0=1$. The formula agrees, because $0!=1$.

::: {.verse}
**Who Stays**

| Pick four to row and go to sea,
| And six must wait upon the quay.
| Pick six to wait, and you will know
| Without a word which four will row.
:::

Now each crew gets a captain, who is one of its four. How many crews with a captain are there? Alice chose the crew first. Oliver chose the captain first.

| Who counts | First choice | Second choice | Together |
|---|---|---|---|
| Alice | one of 210 crews | one of its 4 people as captain | $210\cdot4=840$ |
| Oliver | one of 10 people as captain | 3 more out of the other 9, which is $\frac{9\cdot8\cdot7}{3\cdot2\cdot1}=84$ | $10\cdot84=840$ |

Both have counted the same thing, namely the crews with a captain, so their results must be equal. Counting one thing in two ways is a good test of a number. It works for every $n$ and every $k\ge1$. If the crew comes first, there are $\binom nk$ crews, and each has $k$ people who can be captain. If the captain comes first, there are $n$ people for this, and then $k-1$ more are chosen out of the other $n-1$. So

$$\binom nk\cdot k=n\cdot\binom{n-1}{k-1}$$

## The course is a crew too

The race itself goes through a field of buoys. The boat starts at the landing. The course has ten stretches, and on each of them the boat goes from one buoy to the next one, either to the east or to the north. At the end it has to be at the lighthouse, six stretches to the east and four to the north. In mathematics such a course on a grid is called a **lattice path**. How many of them are there?

Oliver was still wet, and he wanted to draw them all. Alice wrote the numbers of the ten stretches in a row, from 1 to 10. A course is known as soon as one knows on which four stretches the boat goes north, because on the other six it goes east. That is a choice of four numbers out of ten. The caps on the landing had the same ten numbers, and so each crew of four has its own course: it goes north on the stretches that have the numbers of its caps.

![Figure 5. The course of the crew 2, 5, 7, 9. The boat goes north on the stretches 2, 5, 7 and 9.](figs/05-en.svg)

Two different crews get two different courses, and each course belongs to a crew. So there are exactly $\binom{10}4=210$ courses, and nobody has to draw them.

There is a second way to find this number, and it uses only small sums. At each buoy one writes how many courses lead there from the landing. Along the two edges it is always 1, because one can only go straight on. Every other buoy is reached either from the buoy on its left or from the buoy below it. Each course to it ends in one of these two ways and not in both, so the two numbers are added.

![Figure 6. At each buoy stands the number of courses that lead to it. It is the number on the left plus the number below.](figs/06-en.svg)

At the lighthouse this gives $126+84=210$. This is the same number as before. Chapter 3 has more to say about this field of numbers.

## The road so far

![Figure 7. From the lists to the crews, and from the crews to the courses.](figs/07-en.svg)

There are 210 crews, because 5040 lists lie in equal piles of 24. The same number counts the groups of six who stay behind, and the courses of the race.

Fendrisk tried all the crews in the end, and it took him 35 hours. The fastest of the 210 was the crew with the baker, the pilot, Edmund and Oliver. This surprised nobody, because the others had rowed once and this one had rowed 24 times.

On the landing nobody could be confused with another, because each had a number on the cap. On a table in the tower lay a paper bag with the prize for the children who carry the flags: seven sweets, all of the same kind. How does one count the ways to share things that nobody can tell apart?

## The mathematical secret

> **Combinations.** A combination of $k$ things out of $n$ is a choice of $k$ different things out of the $n$. The order does not count. For $0\le k\le n$ their number is
>
> $$\binom nk=\frac{n^{\underline k}}{k!}=\frac{n!}{k!\,(n-k)!}$$
>
> For $k>n$ it is $0$. To choose who goes is to choose who stays:
>
> $$\binom nk=\binom n{n-k}$$

*How to read the signs.* $\binom nk$ is read "$n$ choose $k$". $n^{\underline k}=n\,(n-1)\cdots(n-k+1)$ is the number of lists, that is, of arrangements with an order. $k!=k\,(k-1)\cdots2\cdot1$ is the number of orders of $k$ things, and $0!=1$.

*Why it is true.* First one counts the lists. All lists with the same $k$ things form a pile, and every pile has $k!$ lists. Because the piles are equal, the number of piles is the number of lists divided by $k!$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Combination | Four caps in a boat, and nobody asks for the seats | Teams, hands of cards, the numbers of a lottery |
| Count with the order, then divide | A pile of 24 papers for one crew | Everything where the same thing was counted equally often |
| Who goes, who stays | Four in the boat, six on the landing | Large choices become small ones |
| Counting in two ways | A captain for each crew, or a crew for each captain | To test a number and to find new formulas |
| A course through the buoys | North on the stretches 2, 5, 7 and 9 | Streets in a grid, results that build up step by step |

## Think about it

1. Ten people meet on the landing, and each of them shakes hands once with each other. How many handshakes are there? Why is $10\cdot9$ not the answer?
2. How many of the 210 crews have the baker in them, and how many do not? Find both numbers without using the other one, and test them with the sum.
3. One buoy lies three stretches to the east and two to the north of the landing. How many of the 210 courses go past it?

::: {.answers}
**Answers.** 1. A handshake is a choice of two people, so there are $\binom{10}2=\frac{10\cdot9}2=45$. In $10\cdot9$ each handshake is counted twice, once from each hand. 2. With the baker, three more are chosen from the other nine, and that gives $\binom93=84$. Without the baker all four come from the other nine, and that gives $\binom94=\frac{9\cdot8\cdot7\cdot6}{24}=126$. The sum is $84+126=210$. 3. Figure 6 shows 10 courses to this buoy. From there three stretches to the east and two to the north are left, and that is again $\binom52=10$. Each beginning goes with each end, so there are $10\cdot10=100$.
:::

## History notes

**The perfume that was counted four times.** The Indian scholar Varahamihira described in his "Brihat Samhita" how to mix perfumes. One takes any four of sixteen substances and mixes them in one, two, three and four parts. The text counts 1820 sets of four, which is $\binom{16}4$, and for each set 96 mixtures. In 1884 the translator N. Chidambaram Iyer wrote beside it that there are only 24. A mixture says which substance has one part, which has two, which three and which four, and that can be done in $4!=24$ ways. The author had made such a list of 24 for each substance with which the list can begin. The four lists hold the same mixtures, so each mixture was counted four times. Iyer thought that he must have "dozed a little".

*Source: The Brihat Samhita of Varaha Mihira, translated by N. Chidambaram Iyer, 1884, chapter 77 on the preparation of perfumes, wisdomlib.org.*

**A city with 5040 citizens.** In Plato's dialogue "Laws" a new city is planned, and the number of its citizens is fixed at 5040. The reason given there is that this number has fifty-nine divisors apart from itself, among them every number from one to ten, which helps when land is shared out or people are put into groups. The number of lists on the paper of Fendrisk is the same, $10\cdot9\cdot8\cdot7=7!=5040$. A product of many factors in a row has many divisors.

*Source: Plato, Laws, Book V, translated by Benjamin Jowett, Project Gutenberg, book 1750.*
