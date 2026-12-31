---
title: Three Quiet Evenings
form: 2
quote: "He must not speak for three days. His neighbours two miles away have already thanked me."
by: "The doctor of the harbour"
---

On the morning after the mayor had left, Fendrisk opened his mouth to say good morning, and nothing came out. He had used up his voice on the three hats. The doctor of the harbour looked down his throat with a lantern, as one looks into a cellar, and ordered three days without a word.

For an officer of the flags this was no great misfortune. He hung a line across the round room and answered with what he had. One white flag meant yes, two white flags meant no, and the striped green one meant "not provided for". In this way he could be as strict as ever without making any noise.

Alice and Oliver used the three quiet evenings. On each of them they made one experiment, and nobody interrupted. If you want to do the same, you need paper, squared paper, scissors, a pencil, two matchsticks, a handful of beans and paper clips. Eight clips are enough to begin with, and for the whole third experiment you need 32.

## The laboratory

### First experiment: equal piles

The rule of the chapter was: write down everything with its order, see how often each thing was written, and divide. This works only if each thing was written equally often. On the first evening Alice wanted to know whether one can see this before one has sorted anything.

She cut slips of paper and wrote one list on each. There were six questions, and for each of them she wrote down every possible list. Then she shuffled the slips. Oliver had to say what he would divide by, or that the piles would not be equal. Only after that was he allowed to sort.

| | The question | What is on a slip | Slips | Two slips mean the same if |
|---|---|---|---:|---|
| 1 | Crews of two out of the four people A, B, C, D | Two letters, first seat and second seat | 12 | the same two people are on them |
| 2 | Words from the flags A, A, N, N | A, a, N, n in some order (the small letters are the second flags) | 24 | they read alike in capital letters |
| 3 | Signals of two flags, chosen from four | The upper flag and the lower flag | 12 | nothing at all is different |
| 4 | Rings of four lamps, two red and two white | The colours, read round the ring | 6 | one can turn the ring so that it looks like the other |
| 5 | Four captains at a round table, where a mirror image counts as the same | The four letters, read round the table | 24 | one becomes the other by turning, or by a mirror and turning |
| 6 | Two like sweets for the children 1, 2, 3 | The child who gets the first sweet, and the child who gets the second | 9 | each child gets the same number of sweets |

The numbers of slips come from the product rule. For a crew there are $4\cdot3=12$ lists, for the words and for the captains $4!=24$, for the signals $4\cdot3=12$, and for the sweets $3\cdot3=9$, because one child may get both. For the lamps one chooses the two red places out of four, and $\binom42=6$.

*Say for each of the six questions what you would divide by, or that the piles are not equal.* On a screen the slips sort themselves as soon as you have guessed. Oliver had four of the six right at the first try, and he was sure of all six.

::: {.play #sorted-slips}
![Figure 1. The twelve slips of the first question, as they lay on the floor. A person on the left has the first seat.](figs/01-en.svg)

On paper: write the slips of one question, guess, and write the guess down. Then put slips that mean the same on one pile. Count the slips in each pile, and count the piles.
:::

### Second experiment: beans on three plates

The second evening took place in the kitchen below the round room, because beans were needed. The cook lent some and counted them.

Oliver wanted to lay beans on three plates. The beans are alike, the plates stand in a row and can be told apart, and a plate may stay empty. He did not need the plates for this. A row of beans with two matchsticks in it says everything: the beans before the first match lie on the first plate, those between the matches on the second, and those after the second match on the third. This is the method of Section 2.3.

1. Take 0 beans, only the two matches. There is one row.
2. Take 1 bean and lay all rows. Then take 2 beans, then 3. Draw each row on paper before you change it.
3. Count the rows.

| Beans | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Rows | 1 | 3 | 6 | 10 | ? | ? |

![Figure 2. All rows with one bean, with two beans and with three beans. Compare them with your own.](figs/02-en.svg)

Now stop, and guess the two missing numbers before you lay anything or use a formula. Alice guessed them from the four numbers, and then she did not trust herself. That four numbers go on nicely is no reason for the fifth.

A reason can be found on the table. Take the rows with three beans and put them into two heaps. In the first heap the third plate is empty, so the row ends with a match. In the second heap there is at least one bean on the third plate. How many rows are in the first heap, and where have you seen the second heap before? The end of this page has the answer.

### Third experiment: paper rings

On the third evening it was the turn of the rings of lamps. Fendrisk had put the ring with four places on top of the cabinet, since it fitted no drawer. So Alice and Oliver took three places first, and then five.

1. Cut 8 strips of squared paper, each with three squares. Shade the squares of each strip in a different way. There are $2^3=8$ ways, because each square is shaded or white.
2. Bend each strip to a ring with the pencil side outwards, and fasten it with a paper clip. Leave a small tongue of paper for the clip, for otherwise a square is hidden.
3. Put rings together that look the same after some turning. A ring may be turned, but not put upside down. How many heaps are there, and how many strips are in each?
4. Now do the same with strips of five squares. There are $2^5=32$ of them. If this is too much work, let two or three people share it, or stop after the small rings and only guess.

![Figure 3. A strip with five squares, and the ring that is made from it. The other strip gives the same ring.](figs/03-en.svg)

Each ring with five squares can be cut open at five places. So Oliver proposed $\frac{32}5$ and saw at once that this is no whole number. Fendrisk hoisted the green striped flag.

How many different rings with five squares will there be? Guess first. Then sort, and count the strips in each heap. Look above all for the heaps that are smaller than the others. Then ask why there are only heaps of two sizes here, while with four places there were heaps of one, of two and of four.

## Puzzles

1. The book of the signals for a mast with six flags is in the order of a dictionary. One line reads 3 5 2 6 4 1. What is the next line?
2. A boat sails five squares to the east and three to the north, one square at a time (Figure 4). How many courses are there? How many of them pass the buoy, which lies two squares to the east and one to the north of the start? How many avoid it?
3. How many words can be hoisted with the letters of MISSISSIPPI, if each letter is used?
4. A lock has a code of four digits from 0 to 9. How many codes are there? How many in which each digit is greater than the one before? How many in which no digit is smaller than the one before? To which drawer of the cabinet does each question belong?
5. Eight captains sit down at a round table. Two of them are brothers and must not sit side by side. How many dinners are there, if they are counted as in Section 2.5?
6. Twelve children are to be divided into three teams of four. The teams have no names. How many ways are there?
7. A box of dominoes has one tile for each pair of numbers from 0 to 6, and also for a number with itself, such as 3 and 3. Fendrisk writes $7\cdot7=49$ lists of two numbers, wants to divide by 2, and gets stuck. How many tiles are there? What is wrong with dividing here?
8. Find two rings with six squares, shaded or white, that are mirror images of each other, although no turning makes one into the other.

![Figure 4. The sea of puzzle 2, with the start, the buoy and the lighthouse.](figs/04-en.svg)

::: {.answers}
**Answers.**

1. 3 5 4 1 2 6. From the end, the numbers 6 4 1 fall when read from left to right, so nothing later in the dictionary can be made from them. So the 2 before them must become greater. The next greater number behind it is 4. The rest, 1 2 6, follows in rising order.
2. Eight steps, and one chooses the three that go north: $\binom83=56$. To the buoy there are $\binom31=3$ courses, and from there three steps east and two north, $\binom52=10$. So $3\cdot10=30$ pass it, and $56-30=26$ avoid it.
3. There are eleven letters: one M, four I, four S and two P. That gives $\frac{11!}{4!\,4!\,2!}=34{,}650$.
4. For all codes the places are the things and the digits are the boxes. The places are different and any number is allowed: $10^4=10{,}000$. In a rising code the four digits are different, and once they are chosen there is only one order. That is the drawer of the crews: $\binom{10}4=210$. If digits may be repeated but never fall, one only has to know how often each digit comes. That is the drawer of the sweets: $\binom{10+4-1}4=\binom{13}4=715$.
5. Without the brothers' quarrel there are $7!=5040$ dinners. If they sit side by side, they are one guest with two orders: $2\cdot6!=1440$ dinners. That leaves $5040-1440=3600$.
6. With names there are $\frac{12!}{4!\,4!\,4!}=34{,}650$ ways. No team is empty and all children are different, so the names give equal piles of $3!=6$, and $\frac{34{,}650}6=5775$ ways remain. It is no accident that puzzle 3 had the same number. Write $12!$ as $12\cdot11!$, and cancel the 12 against one of the three $4!=24$. Below there is a 2 left, which is $2!$, and so $\frac{12!}{4!\,4!\,4!}=\frac{11!}{4!\,4!\,2!}$.
7. A tile with two different numbers stands on two lists, for one can turn it round. But a double such as 3 and 3 stands on one list only, so the piles are not equal. There are 7 doubles, and the other $49-7=42$ lists give $\frac{42}2=21$ tiles. Together that is 28. The drawer of the sweets gives the same: two like halves, seven numbers, $\binom{7+2-1}2=\binom82=28$.
8. For example, clockwise: shaded, shaded, white, shaded, white, white, and shaded, shaded, white, white, shaded, white. In each ring there is only one place where two shaded squares touch. Clockwise after this pair there is one white square in the first ring, and in the second there are two.

*The slips.*

| | The piles | Divide by | Result |
|---|---|---|---|
| 1 | 6 piles of 2 | 2 | $\frac{12}2=6$ crews |
| 2 | 6 piles of $2\cdot2=4$ | 4 | $\frac{24}4=6$ words |
| 3 | 12 piles of 1 | 1 | 12 signals |
| 4 | one pile of 4, one of 2 | not equal | 2 rings |
| 5 | 3 piles of $4\cdot2=8$ | 8 | $\frac{24}8=3$ dinners |
| 6 | three piles of 1, three of 2 | not equal | 6 ways |

In question 4 the two red lamps are side by side or opposite. If they are opposite, half a turn changes nothing, and so there are only 2 slips. In question 5 each dinner says only who sits opposite A. In question 6 both sweets for one child stand on 1 slip, and sweets for two children on 2 slips. The matches of Section 2.3 give the same number, $\binom42=6$. This last question is a trap: two like sweets look like a crew of two, but nobody can sit on two seats, and a child can eat two sweets.

*The beans.* With 4 beans there are 15 rows, and with 5 there are 21. If the third plate is empty, three beans lie on two plates, and the first plate has 0, 1, 2 or 3 of them. That makes 4 rows. If the third plate is not empty, take one bean away from it. What remains is a row with two beans, and each row with two beans comes up exactly once. So there are $4+6=10$ rows. The same works for 4 beans and for 5. To the number before, one adds the number of beans and then 1 more: $10+4+1=15$ and $15+5+1=21$. This reason works for every number of beans.

*The paper rings.* With three places there are 4 heaps, with 1, 1, 3 and 3 strips. With five places there are 8. The white ring and the shaded ring have one strip each. All others come from five strips each, and $2+\frac{30}5=8$. Why are there no heaps between 1 and 5? Suppose that a ring looks the same after a turn by two places, and repeat this turn. The first square comes to place 3, then to 5, to 2, to 4, and back to 1. So it has been at all five places, and all squares have its colour. With a turn by one, three or four places it is the same, only the places come in another order: 1, 4, 2, 5, 3 for three, and 1, 5, 4, 3, 2 for four. With four places this is not so. There a turn by two takes the first square to place 3 and then back to 1, and it never comes to places 2 and 4.
:::

## The notebook of the chapter

While Oliver swept up the paper, Alice wrote the six tales on one page. The third column answers the question that Fendrisk had liked least.

| Tale | What is written down first | How often is each thing written? | What remains |
|---|---|---|---|
| 2.1 Signals | $6\cdot5\cdot4=120$ lists of three flags | once | 120 signals |
| 2.2 Crews | $10\cdot9\cdot8\cdot7=5040$ lists | $4!=24$ times | $\binom{10}4=210$ |
| 2.3 Sweets | $3^7=2187$ lists | not equally often, so another way: sweets and matches | $\binom97=36$ |
| 2.4 Words | $6!=720$ orders for BANANA | $3!\cdot2!=12$ times | 60 words |
| 2.5 Round table | $6!=720$ plans | 6 times, once for each turn | $5!=120$ |
| 2.5 Lamps | $2^4=16$ patterns | not equally often, so ticks: 24 | $\frac{24}4=6$ rings |
| 2.6 Hats | $2^3=8$ ways with names | $2!=2$ times | 4 without names |

::: {.verse}
**Before You Divide**

| Write every order down in ink,
|     And leave no order out,
| Then sort the slips, and stop to think
|     What each pile is about.
|
| Are all the piles of equal height?
|     Divide, and you are done.
| If some are tall and some are slight,
|     Then count them one by one.
|
| Are things alike? Do boxes bear
|     A name for all to see?
| How many may be put in there?
|     First ask, and ask all three.
:::

## The next door

In the third night Fendrisk could not sleep, because a man who does not shout all day is not tired. He took a pack of blank cards and wrote on each of them a number of crews. He began with a club that has no members, went on with one, two, three and four, and asked each time how many crews there are with nobody, with one person, with two, and so on until everybody rows.

He laid the cards out on the floor of the round room, one line for each club, each line a little farther to the left than the one above it. When Alice and Oliver came up in the morning, there was hardly any floor left to stand on.

![Figure 5. The cards on the floor. The clubs have 0, 1, 2, 3 and 4 members. The line for five members is still blank.](figs/05-en.svg)

The next line had six cards, and there was nothing on them yet. Fendrisk already had a sharp pencil and a list of five names. Oliver stood on one leg between two cards of the last line and looked at the blank one below them.

"DO NOT MOVE!" shouted Fendrisk, and all three were startled, because the voice was back.

Oliver did not move. To his left there was a 4, to his right a 6, and below him lay an empty card. Can one know what belongs on it without counting a single crew?
