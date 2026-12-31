---
title: Nobody Goes Home without a Letter
form: 2
quote: "Nobody writes to me, and I always answer by return of post."
by: "Professor Abel"
---

Professor Abel had brought his reading glasses, because he had been told that there would be letters. Nobody ever writes to him. He had put on a clean collar.

On the table lay seven letters. The storm had washed the addresses off them, and nobody would ever find out whose they were. The regulations of the post say that each letter must be given to somebody. They do not say to whom. The neighbour who had wished for one the evening before could not come, because one of the guests had asked her to supper. So the night sorter had invited three other people who never got any letters: Alice, Oliver and the professor.

He set out three trays, one for each of them, and to be fair he took a die from the box of lost property. One or two meant Alice, three or four meant Oliver, five or six meant the professor. He threw it once for every letter. When he had finished, Alice had four letters and Oliver had three. In the third tray lay Euclid, who had found that it was just his size.

![Figure 1. Seven letters for three trays. The third one is not empty, but there is no letter in it.](figs/01-en.svg)

The professor said that it did not matter at all, and he took off his glasses, and put them on again. Nobody could look at this for long. "How often does that happen?" asked Oliver. What do you think? If the night sorter gave out seven letters like this on a hundred evenings, on how many of them would somebody go home with nothing?

## What a way is

We count ways to give out the letters. The letters are different, for one is blue and one smells of lavender, and the people are different too. A **way** says for each letter who gets it. It does not say in which order the letters are handed over, and it does not matter how they lie in the tray.

A rule that sends each letter to exactly one person is what mathematicians call a **function** from the letters to the people. If everybody gets at least one letter, the function is **onto**, or a **surjection**. We write $\operatorname{Sur}(7,3)$ for the number of surjections from seven letters to three people. This is the number we are looking for.

All the ways together are easy to count. The first letter has $3$ places to go, the second again $3$, and so on, so there are $3^7=2187$. The die treats the three trays alike and does not remember what it did before. So all $2187$ ways are equally likely, and the share of the bad ways will answer Oliver's question.

## One for each, and then the rest

Oliver knew at once how to do it so that nobody is left out. First everybody gets one letter, and after that the rest may fall as they like. That is a good way to give out letters. Is it also a good way to count?

Let us try it with four letters. Alice gets one of $4$, Oliver one of the $3$ that are left, the professor one of $2$. The last letter may go to any of the $3$. This makes $4\cdot3\cdot2\cdot3=72$ ways.

But look at the trays when it is over. The professor has letters $1$ and $2$. Perhaps letter $1$ was his first one and letter $2$ came later as the rest. Perhaps it was the other way round. When all is done, nobody can see which came first. It is one way, and Oliver has counted it twice.

![Figure 2. Two stories, and the same letters in the same trays. The dashed letter came last.](figs/02-en.svg)

With four letters this happens to every way, for there is always one person with two letters. So Oliver may halve his number, and $36$ is right. He was delighted, and proposed to halve from now on. With five letters he gets $5\cdot4\cdot3\cdot9=540$, and half of it would be $270$. The truth is different:

| Letters in the trays | Ways | Each is counted by Oliver | Oliver's number |
|---|---:|---:|---:|
| three, one, one | 60 | 3 times | 180 |
| two, two, one | 90 | $2\cdot2=4$ times | 360 |
| together | 150 | | 540 |

Any of three letters may have been the first in a tray of three. In two trays of two there are two choices each. So some ways are counted three times and others four times, and no single division can put that right. For seven letters Oliver's number is $7\cdot6\cdot5\cdot81=17{,}010$. That would be a great many ways, and there are only $2187$ of them.

## An empty tray is a fault

We have the tool already. In 5.2 we counted the things that have no fault, by taking away and giving back in turn. This time a thing is a way to give out the letters, and a fault is an empty tray. There are three possible faults, one for each person.

Again we begin with four letters, and $3^4=81$ ways. If Alice's tray stays empty, each letter has only $2$ places to go, so there are $2^4=16$ such ways. In some of them another tray is empty too, and we do not mind. The same is true for Oliver and for the professor. If two named trays stay empty, everything goes into the third, in $1$ way, and there are three pairs of trays. All three trays cannot be empty, because the letters must go somewhere. So

$$81-3\cdot16+3\cdot1=81-48+3=36$$

This can be checked in another way. Somebody has two letters, and there are $3$ choices for that person. There are $6$ choices of the two letters, and the other two people can share the other two letters in $2$ ways. That makes $3\cdot6\cdot2=36$.

![Figure 3. All 81 ways to give four letters to three people. The four signs in a box say who gets the letters 1, 2, 3 and 4. In the 36 blue boxes nobody is left out.](figs/03-en.svg)

With seven letters it is no harder. If one named tray stays empty, there are $2^7=128$ ways:

$$\operatorname{Sur}(7,3)=3^7-3\cdot2^7+3\cdot1^7=2187-384+3=1806$$

In general let there be $n$ letters and $k$ people, with at least one of each. We choose the $j$ people whose trays stay empty. The number of choices is $\binom kj$ from Chapter 3, which we wrote in 5.3 as $\frac{k!}{j!\,(k-j)!}$. The letters go to the other $k-j$ people, in $(k-j)^n$ ways. With the rule of 5.2,

$$\operatorname{Sur}(n,k)=k^n-\binom k1(k-1)^n+\binom k2(k-2)^n-\cdots$$

and the sum goes on until all $k$ trays are empty, which can be done in $0$ ways.

## Seventeen evenings of a hundred

Now for Oliver's question. Of the $2187$ ways, $2187-1806=381$ leave somebody without a letter. That is a share of about $0.174$. On about $17$ of a hundred evenings somebody would go home with nothing, more than one evening in six.

That it is the professor is a different question. The ways in which his tray stays empty are the $2^7=128$ from above, and $128/2187\approx0.059$. So he goes home with nothing on about $6$ of a hundred evenings, and the same is true for Alice and for Oliver. Three times $128$ is $384$ and not $381$, because the $3$ ways with two empty trays are then counted twice.

![Figure 4. The 2187 ways. In 378 of them exactly one tray is empty, in 3 of them two.](figs/04-en.svg)

| Letters for three people | All ways | Nobody left out | Share |
|---:|---:|---:|---:|
| 3 | 27 | 6 | 0.22 |
| 4 | 81 | 36 | 0.44 |
| 5 | 243 | 150 | 0.62 |
| 6 | 729 | 540 | 0.74 |
| 7 | 2187 | 1806 | 0.83 |

![Figure 5. The share of the ways in which nobody is left out. It climbs slowly. It never becomes 1, because some ways always leave a tray empty.](figs/05-en.svg)

The formula is also right when there are too few letters. For two letters and three people it gives $9-12+3=0$, and indeed two letters cannot please three people. For three letters it gives $27-24+3=6$, which is $3!$, because then each person gets exactly one, and this is only a question of the order.

::: {.verse}
**The Professor's Tray**

| Now Alice had four letters there,
|     And Oliver had three.
| The third tray held a sleeping cat,
|     And nothing else to see.
|
| "I do not mind," the teacher said,
|     "I'm used to it, you know.
| One gets a great deal written when
|     The morning post is slow."
|
| He tipped the tray from side to side
|     And shook it, just in case.
| The cat slid out, and after that
|     There was an empty place.
:::

## Three parcels without names

The night sorter gathered the letters up again and threw the die once more from the beginning. This time everybody had something. The professor got one letter. It asked him to bring back a library book after eleven years. It was not his book, but he read the letter three times, and he said that the style was excellent.

Before anybody could keep a letter, the head office had to put its stamp on it. So the seven letters went there and back in three grey parcels, none of them empty, and all three alike. No name stands on a parcel. In how many ways can seven letters be packed like this?

Take any such division into three parcels. The contents are different, so there are $3!=6$ ways to write the three names on the parcels. Each of them is one of our $1806$ ways, and each of the $1806$ comes from exactly one division. So there are $1806/6=301$ divisions. For four letters there are $36/6=6$, and these we can draw. The number of divisions of $n$ things into $k$ parcels like this is called a **Stirling number of the second kind** and is written $S(n,k)$. So

$$\operatorname{Sur}(n,k)=k!\cdot S(n,k)$$

![Figure 6. The six divisions of four letters into three parcels. With names on the parcels, each of them becomes six ways.](figs/06-en.svg)

It matters that no parcel is empty. If all seven letters are in one parcel, the other two are empty, and nobody can tell these two apart. Then the three names can be written in only $3$ ways that differ, and not in $6$. That is why $2187$, the number of all ways, cannot be divided by $6$.

The professor did not wait for the parcels. He went home and wrote an answer by return of post, four pages long, about libraries. He did not know to whom he should send it, so he left the envelope blank and put it into the nearest letter box. On the next evening there was an eighth letter without an address.

## The road so far

![Figure 7. From the trays to the parcels.](figs/07-en.svg)

The die had been thrown fourteen times that evening, and this is what it had to say:

::: {.verse}
**What the Die Said**

| Count all the ways the letters fall,
| Two thousand and a bit in all.
| Then choose a tray and keep it bare,
| And strike the ways with nothing there.
| Do this for all three trays, and then
| Three ways were struck, and struck again:
| All seven letters in one tray.
| So add them once, and you can say
| How many ways, when I have done,
| Leave something there for everyone.
:::

The night sorter had had enough of letters that belonged to nobody. From now on, he decided, each one should carry a label with a number, such as "letter 90 of 360". Oliver was to write the labels, and there was not much ink left. Letter $90$ of $360$, thought Oliver, is just as good as $1$ of $4$. Which labels can be made shorter like this, and how many cannot?

## The mathematical secret

> A **function** from the letters to the people sends each letter to exactly one person. A **surjection** is a function that leaves nobody out. The number of surjections from $n$ things to $k$ things is written $\operatorname{Sur}(n,k)$.
>
> **The number:** for $n\ge1$ and $k\ge1$, $\operatorname{Sur}(n,k)=\displaystyle\sum_{j=0}^{k}(-1)^j\binom kj(k-j)^n$.
>
> **Too few, just enough:** $\operatorname{Sur}(n,k)=0$ for $n<k$, and $\operatorname{Sur}(n,n)=n!$.
>
> **Without names:** let $S(n,k)$ be the number of ways to divide $n$ different things into $k$ parcels that look alike, none of them empty. Then $\operatorname{Sur}(n,k)=k!\cdot S(n,k)$.

How to read the signs: $\binom kj$ is the number of choices of $j$ people out of $k$, and $(k-j)^n$ is the number of ways to give $n$ letters to the others. The sign $\sum$ with $j=0$ below and $k$ above says that we put in $j=0$, $1$, and so on up to $k$, and add everything. The factor $(-1)^j$ makes the signs change in turn, beginning with plus.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Surjection | No tray without a letter | Say exactly what "nobody left out" means |
| An empty tray is a fault | Two places to go instead of three | Use the rule of 5.2 |
| One each, then the rest | Two stories, the same trays | Notice when something is counted twice |
| $\operatorname{Sur}(7,3)=1806$ | 17 evenings of a hundred | See how often somebody gets nothing |
| Divide by $k!$ | Grey parcels without names | Pass from people to parcels |

## Think about it

1. Five letters are given to two people, and nobody is to go home without one. How many ways are there? And into how many pairs of parcels without names can the five letters be divided?
2. Four letters and four people. Write down the sum with $4^4$, $3^4$, $2^4$ and $1^4$. Which number must come out, and why?
3. Oliver proposes: "Throw the die, and if somebody has nothing, start again from the beginning." Are the $1806$ good ways then still equally likely?

::: {.answers}
**Answers.** 1. There are $2^5=32$ ways in all, and in two of them one person gets everything. So $32-2=30$ ways, and without names $30/2=15$ pairs of parcels. 2. $256-4\cdot81+6\cdot16-4\cdot1=256-324+96-4=24$. It must be $4!=24$, because with four letters for four people each person gets exactly one. 3. Yes. In each round the good ways are equally likely, and a bad round is forgotten entirely. So none of the $1806$ has an advantage. But it may take several rounds.
:::

## History notes

**Seven pounds of diamonds.** In December 1877 the steamer European went down off the island of Ushant. The mail was saved, but it was soaked with sea water. In a bag from Cape Town the sorters in London found packets of diamonds with their addresses washed away, and about seven pounds of loose diamonds at the bottom among the pulp. The owners of the whole packets were found. The loose stones could no longer be told apart, so they were sold together for 19,000 pounds, and the money was divided among those who had a claim. James Wilson Hyde reports that not one of them complained.

*Source: J. W. Hyde, "The Royal Mail: Its Curiosities and Romance", Chapter VI, Project Gutenberg.*

**A word that was put to the test.** The word surjection comes from the books of Nicolas Bourbaki, in a volume of 1954, together with injection and bijection. In 1959 a reviewer, R. O. Gandy, wrote that good words for these things were badly needed for what people had been calling "one-to-one" and "onto", and he asked whether these three would "prove acceptable". They did, in English too. The little word "onto" has stayed as well, and both mean that nobody is left out.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor.*
