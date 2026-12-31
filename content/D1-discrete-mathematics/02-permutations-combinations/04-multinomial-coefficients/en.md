---
title: The Flag Word with Double Letters
form: 2
quote: "They spelt it perfectly. I cannot say the same of any other word, but then I would not know."
by: "The skipper of the Banana"
---

In the third drawer of the cabinet there was more than one flag of several kinds, for it held the flags with letters. Fendrisk needed them for the ships. If a message waits for a ship, he hoists the name of the ship, one letter on each flag, and the ship comes in. The skipper of the Banana could read one single word, and it was the name of her ship. For her this was enough.

That morning a message for her lay on the table. Oliver took three flags with an A, two with an N and one with a B out of the drawer. He tied them to the rope, pulled, and from the top down one could read BANANA. Two miles away a ship turned round.

Fendrisk looked at the mast through his telescope from a distance of three steps, and he turned pale. On the edge of each flag there is a number, so that no flag gets lost. The flag that hung in the second place was the A with the number 3. "THE FIRST A IS AT THE BOTTOM!" he shouted. "THE NAME IS WRONG!"

![Figure 1. The rope as Fendrisk wants it, the rope as Oliver tied it, and what the ship sees.](figs/01-en.svg)

He had also calculated how wrong it was. Six flags can be hung in $6!=720$ orders, and only one of them is his own. So there are 719 wrong names for this ship.

::: {.verse}
**Seen from the Sea**

| One B, two N's, and three A's on the mast:
| Which A is the first one, and which is the last?
| The sea does not know it, the ship cannot tell.
| She reads the one word that the six of them spell.
:::

## Which A hangs where?

Alice watched the ship, which came nearer without the least doubt. Whoever is out at sea sees letters and no numbers. So one has to decide first what is counted: the orders of six numbered flags, or the words that can be read from the sea. There are 720 orders. How many words are there?

She took the three flags with an A and hung them in every order on the three places where an A belongs. From the sea, nothing changed. The three have $3!=6$ orders. The two flags with an N can change places as well, and that gives $2!=2$ orders. The B stays where it is.

| Letter | Flags | Orders among themselves |
|---|---|---|
| A | 3 | $3!=6$ |
| N | 2 | $2!=2$ |
| B | 1 | $1!=1$ |

Each order of the A flags goes with each order of the N flags, and so $6\cdot2\cdot1=12$ of the 720 orders show the word BANANA.

![Figure 2. The twelve orders that show BANANA. The small numbers are those on the edges of the flags.](figs/02-en.svg)

Now one would like to divide. After the sweets of Section 2.3 one has to ask first whether all the piles are equal. Take any other word, NABANA for example. It has three places with an A, two with an N and one with a B as well, and the flags with the same letter can change places there in the same 12 ways. This holds for every word that these flags can form. The piles are equal, and the number of words is

$$\frac{6!}{3!\,2!\,1!}=\frac{720}{12}=60$$

One of the 60 is the right name, and so there are 59 wrong ones.

A shorter name shows all of this at a glance. The rowing boat ANNA needs two flags with an A and two with an N. There are $4!=24$ orders, each word is shown by $2!\cdot2!=4$ of them, and $\frac{24}4=6$ words are possible.

![Figure 3. The 24 orders of the flags for ANNA. They lie in six piles with four orders each.](figs/03-en.svg)

## Place by place

Oliver wanted to see the 60 without all those numbers on the edges. He laid out the empty rope, with six places. The three A's have to go somewhere, and they are all alike, so he only has to choose three of the six places. Then he chooses two of the three free places for the N's. For the B one place is left.

| Letter | Free places | Places it needs | Choices |
|---|---|---|---|
| A | 6 | 3 | $\binom63=20$ |
| N | 3 | 2 | $\binom32=3$ |
| B | 1 | 1 | $\binom11=1$ |

![Figure 4. A word is made in three steps. First the places for A, then the places for N, then the place for B.](figs/04-en.svg)

The product rule gives $20\cdot3\cdot1=60$. It is the same number, and this time nothing was counted too often, so nothing had to be divided.

Written with factorials, the second way is $\frac{6!}{3!\,3!}\cdot\frac{3!}{2!\,1!}\cdot1$. One $3!$ can be cancelled, and the fraction of the first way remains.

Both ways work for any rope. Suppose that $n$ flags show $m$ different letters. The first letter is on $k_1$ flags, the second is on $k_2$ flags, and so on. The last letter is on $k_m$ flags. Together these are all the flags, so $k_1+k_2+\cdots+k_m=n$. The number of words that they can form is called a **multinomial coefficient** and written

$$\binom n{k_1,k_2,\ldots,k_m}=\frac{n!}{k_1!\,k_2!\cdots k_m!}$$

We have met some of these numbers before. If all flags are different, each $k$ is $1$ and the number is $n!$. If there are only two kinds, with $k$ and $n-k$ flags, it is $\binom nk$. For the seven yellow and two black flags of Section 2.3 it is $\frac{9!}{7!\,2!}=36$, the number of ways to share seven sweets.

## Six sailors and three watches

By this time the Banana had tied up, and the skipper came up the stairs. She heard what was being counted, and she said that she had the same trouble on board, only with people. Each day her six sailors are put into three watches: three of them at night, two in the morning, one at noon. In how many ways can she do it?

At first this looks like another question. The flags with an A are alike, and the sailors are not. But one can write the six sailors down in a row, in a fixed order, and write under each one the letter of the watch: A for the night, N for the morning, B for noon. Under the row stands a word with three A's, two N's and one B. Each plan for the watches is such a word, and each such word is a plan. So there are 60 plans.

![Figure 5. A plan for the watches is a word. The sailor in the second place has an A, so he watches at night.](figs/05-en.svg)

The multinomial coefficient therefore answers two questions: in how many orders can one hang things of which some are alike, and in how many ways can one put different things into boxes of given sizes?

The boxes must have names, however. On Sunday the six sailors go ashore in three pairs, and there is no first pair and no last one. If the pairs were called A, N and B, there would be $\frac{6!}{2!\,2!\,2!}=90$ plans. But the names can be handed out to the same three pairs in $3!=6$ ways, and without names these six are one and the same Sunday. This holds for every way to form the pairs, so there are $\frac{90}6=15$ of them. It is the names that decide. If the boxes have names, one never makes this second division, even if some boxes have the same size. The watches have names, so the number 60 stays. If the boxes have no names, one divides only for boxes of the same size, because only these can be exchanged.

## A rope with four places

One more question was left, and it came from Fendrisk. His fifth drawer is full of red, blue and yellow flags. If a rope has four places and each place gets one of these three colours, there are $3^4=81$ signals. Fendrisk wanted to sort them by content. The content of a signal says how many flags of each colour it has, and it says nothing about their order.

Write $r$ for red, $b$ for blue and $y$ for yellow. A signal with two red flags, one blue and one yellow has the content $r^2by$, and there are $\frac{4!}{2!\,1!\,1!}=12$ of them.

![Figure 6. The twelve signals with the content $r^2by$: two red flags, one blue and one yellow.](figs/06-en.svg)

| Content | How many contents of this kind | Signals for each | Together |
|---|---|---|---|
| four of one colour, such as $r^4$ | 3 | 1 | 3 |
| three and one, such as $r^3b$ | 6 | 4 | 24 |
| two and two, such as $r^2b^2$ | 3 | 6 | 18 |
| two, one and one, such as $r^2by$ | 3 | 12 | 36 |

The sum of the last column is $3+24+18+36=81$, so no signal is missing. The same table comes up when one multiplies out a power of a sum:

$$(r+b+y)^4=(r+b+y)(r+b+y)(r+b+y)(r+b+y)$$

To multiply this out means to take one letter from each of the four brackets, in every possible way, and to add all the products. The brackets are the four places on the rope, and the letter that is taken is the flag that hangs there. As signals, $rrby$, $rbry$ and $yrbr$ are different. As products they are the same, because the order of the factors does not matter, and each of them is $r^2by$. So $r^2by$ comes up 12 times, and that is the number which stands before it in the result. This is why the number is called a coefficient.

## The road so far

![Figure 7. From the wrong A to the powers of a sum.](figs/07-en.svg)

Flags with the same letter can change places, and nobody at sea notices. Therefore $3!\cdot2!$ orders show the same word, and 60 words remain of the 720 orders.

The skipper asked what the message was. Fendrisk handed it to her, and since she could not read it, Alice read it out. It said that her name would soon get new flags. The skipper was very pleased. She asked for the old flags, and she tied them round the wheelhouse of her ship, with the end of the rope fastened to its beginning. One could now read BANANA and NANABA and ABANAN, depending on where one stood. In how many ways can one put things in a ring, if the ring has no first place?

## The mathematical secret

> **Like things in a row.** Among $n$ things there are $k_1$ of the first kind, $k_2$ of the second, and so on up to $k_m$ of the last, with $k_1+\cdots+k_m=n$. Things of the same kind are alike. They can be put in a row in
>
> $$\binom n{k_1,\ldots,k_m}=\frac{n!}{k_1!\,k_2!\cdots k_m!}$$
>
> ways. In the same number of ways one can put $n$ different things into $m$ boxes with names, $k_1$ into the first, $k_2$ into the second, and so on.
>
> This number stands before $a_1^{k_1}a_2^{k_2}\cdots a_m^{k_m}$ when one multiplies out $(a_1+a_2+\cdots+a_m)^n$.

*How to read the signs.* For the ship, $n=6$, $m=3$, and $k_1=3$, $k_2=2$, $k_3=1$ are the numbers of flags with A, N and B. The letters $a_1$ to $a_m$ are the parts of the sum, for the colours $r$, $b$ and $y$. A kind that does not occur has $k=0$ and changes nothing, because $0!=1$.

*Why it is true.* First count as if all things were different: $n!$ orders. Each row is counted once for every way in which like things can change places, and that is $k_1!\,k_2!\cdots k_m!$ times, for every row the same. So one may divide.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Like things | Three A's change places, and the ship sees nothing | Words with double letters, rows of like tiles |
| Place by place | Choose places for A, then for N, then for B | A second way without division |
| Boxes with names | A letter for the watch under each sailor | Teams, shifts, hands of cards |
| Boxes without names | Three pairs on a Sunday | Divide once more by the orders of boxes of the same size |
| Powers of a sum | One letter from each bracket | To find one coefficient without multiplying everything out |

## Think about it

1. How many words can one form with the letters of LEVEL, if words without a meaning count too?
2. Eight people get into two boats, four into each. In how many ways can they do it if the boats are the Anna and the Banana? In how many ways can they form two groups of four if the groups have no names? And what changes if the groups have five and three people?
3. Which number stands before $r^2b^2$ in $(r+b+y)^4$, and which signals does it count?

::: {.answers}
**Answers.** 1. There are two L's, two E's and one V, so there are $\frac{5!}{2!\,2!\,1!}=\frac{120}4=30$ words. 2. With names there are $\frac{8!}{4!\,4!}=70$ ways. Without names each pair of groups was counted twice, so there are 35. Groups of five and three can be told apart by their size, and so nothing is divided: $\frac{8!}{5!\,3!}=56$. 3. It is $\frac{4!}{2!\,2!}=6$. It counts the signals with two red and two blue flags: the red ones hang at places 1 and 2, 1 and 3, 1 and 4, 2 and 3, 2 and 4, or 3 and 4.
:::

## History notes

**Galileo hides a discovery.** In 1610 Galileo saw something new at the planet Saturn. He described it in a row of 37 letters whose order he had changed: "smaismrmilmepoetaleumibunenugttauiras". Johannes Kepler tried to put the letters back. He made a Latin verse about two companions of Mars out of them, and he wrote later that he had been a very long way from the meaning. In November Galileo gave the solution: "I have observed the most distant of the planets to have a triple form." Many of the 37 letters are alike, but the number of possible rows is still far too large to try them all.

*Source: The Sidereal Messenger of Galileo Galilei and a part of the preface to Kepler's Dioptrics, translated by E. S. Carlos, Project Gutenberg, book 46036.*

**The rule in the Lilavati.** The Indian mathematician Bhaskara asks in his book "Lilavati" how many numbers can be written with the digits 2, 2, 1, 1. His rule says: take the number of orders as if the digits were different, and divide it by the number of orders of the like digits. That is 24 divided by 2 and by 2, so 6, and he lists all of them. For the digits 4, 8, 5, 5, 5 he gets 20 in the same way. The piles of ANNA are the piles of 2, 2, 1, 1.

*Source: Bhaskara, Lilavati, chapter 13, in: Algebra, with Arithmetic and Mensuration, translated by H. T. Colebrooke, London 1817, archive.org.*
