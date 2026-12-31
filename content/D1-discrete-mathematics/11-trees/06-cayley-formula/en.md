---
title: A Telegram for Each Tree
form: 2
quote: "I have sent sad messages and messages of love, but never one that was all fives."
by: "The clerk of the telegraph office on Cal"
---

The telegraph on Cal has only seven keys, for the digits 1 to 7. Each digit costs one crown, and gaps cost nothing, because the machine does not send them. The clerk counts with one pencil in his hand and another behind his ear, in case the first one makes a mistake. Oliver had to send a net. Dallisk was at home in her ropewalk on the other side of the bay, and she wanted to know which islands the cables join, for she writes down all her work in a book. Because of the seven keys the islands had got numbers in the order of the alphabet: Arn is 1, Bor is 2, Cal 3, Dun 4, Eld 5, Fyr 6 and Gor 7.

Oliver wrote *12 25 45 56 36 67*, that is, from 1 to 2, from 2 to 5, and so on. Six cables with two digits each make twelve digits, and twelve crowns. He looked into his purse and asked whether it could be done for less.

This depends on how many nets there are. If there were only two, one digit would be enough to say which one is meant. The more nets there are, the longer the telegram has to be.

## Sixteen nets

So let us count, and first for four islands. Each two of them may be joined by a cable. Two nets are the same if they have the same list of cables, and if one cable is different, they are two nets. The islands have numbers and do not change places. And a net is a tree, so it has three cables and no ring.

![Figure 1. All nets on four islands: four stars and twelve rows.](figs/01-en.svg)

There are two forms. Either one island has a cable to each of the three others. This is a star, and there are four, one for each middle. Or the islands lie in a row, one behind the other. Four islands can be put in a row in $4\cdot 3\cdot 2\cdot 1=24$ ways, but each row can be read from both ends, so there are $12$. Another form is not possible, for either some island has three cables, and then the net is a star, or none has more than two, and then one can only walk on from island to island. Together that makes $16$ nets.

For two islands there is one net. For three there are three, since one can choose which island is in the middle. So the list begins with $1,3,16$. Whoever likes patterns sees $3=3^1$ and $16=4^2$, and expects $5^3=125$ for five islands. But three numbers are no reason. And why should it be powers? $4^2$ is the number of telegrams with two digits, if each of them can be 1, 2, 3 or 4. Perhaps each net on four islands has a telegram with two digits of its own. But written in Oliver's way, a net of three cables needs six digits. How can two be enough?

## How to write a net

Alice found the way with a trick that we know from tale 11.2. Each net has leaves, that is, islands with only one cable, and if one takes a leaf away with its cable, the rest is a net again. So she did this:

*Take the leaf with the smallest number. Write down the island on which it hung. Take the leaf away. Go on until only two islands are left.*

This is what it gives for the net of Oliver:

| Leaves | The smallest one goes | It hung on, and this is written |
|---|---:|---:|
| 1, 3, 4, 7 | 1 | **2** |
| 2, 3, 4, 7 | 2 | **5** |
| 3, 4, 7 | 3 | **6** |
| 4, 7 | 4 | **5** |
| 5, 7 | 5 | **6** |

![Figure 2. The five steps, and in the last picture the two islands that are left. The leaf that goes is white and its cable is orange. Below each map stands the telegram so far.](figs/02-en.svg)

Then 6 and 7 are left. They must be joined, so nobody has to write it. The telegram says *2 5 6 5 6* and costs five crowns. For $n$ islands it has $n-2$ numbers.

::: {.verse}
**How to Write a Net**

| The smallest leaf is taken down,
|     Its neighbour's name you write,
| And then the next, till two are left
|     With one last cable tight.
:::

## How to read it

Oliver was not content. "You write where the leaf hung," he said, "but not which leaf it was!" Is the number of the leaf lost?

It is not. Look at Eld in the table. It has three cables. The leaf 2 hung on it and was taken away, so a 5 was written. The leaf 4 hung on it and was taken away, so another 5 was written. Then Eld itself was a leaf and went, and its last cable gave no 5. So it is with every island: each neighbour that goes before it gives its number once, and one neighbour is always left over, because the island goes as a leaf or is one of the last two. An island is written once less than it has cables. *Eld* with three cables is written twice, *Bor* with two cables is written once, and a leaf is never written. **The leaves are the numbers that are missing in the telegram.**

Now Dallisk can read. She writes down 1 to 7 and holds *2 5 6 5 6* beside it. The numbers 1, 3, 4 and 7 are missing, and the smallest of them is 1. So 1 was the first leaf, and it hung on 2. She strikes out the 1 and the first number of the telegram, and what is left is the telegram of the smaller net. The same question comes again.

| Rest of the telegram | Missing in it | Cable |
|---|---|---|
| 2 5 6 5 6 | 1, 3, 4, 7 | 1 to 2 |
| 5 6 5 6 | 2, 3, 4, 7 | 2 to 5 |
| 6 5 6 | 3, 4, 7 | 3 to 6 |
| 5 6 | 4, 7 | 4 to 5 |
| 6 | 5, 7 | 5 to 6 |
| nothing | 6, 7 | 6 to 7 |

Here are the six cables again. At no step could she choose, so no other net has this telegram.

## The number of the baker

In the evening something came over the wire that nobody had sent to her: *4 4 1 4 7*. It was the telephone number of the baker on Gor, and the clerk had pressed the wrong key. Dallisk did not know this. She sat down, read it as before, and drew a net. Because she knew nothing about the places, she put the islands round a circle.

| Rest of the telegram | Missing in it | Cable |
|---|---|---|
| 4 4 1 4 7 | 2, 3, 5, 6 | 2 to 4 |
| 4 1 4 7 | 3, 5, 6 | 3 to 4 |
| 1 4 7 | 5, 6 | 5 to 1 |
| 4 7 | 1, 6 | 1 to 4 |
| 7 | 4, 6 | 4 to 7 |
| nothing | 6, 7 | 6 to 7 |

![Figure 3. The net from the telephone number 4 4 1 4 7, read in six steps. The new cable is orange. White islands have been struck out before.](figs/03-en.svg)

Does this work with *every* five numbers from 1 to 7? Reading never gets stuck: there are always two more islands than numbers in the rest of the telegram, so some island is missing in it. At the end two islands are left, and they get the last cable. And what comes out is a net. To see this, look at it backwards. At first there are the two last islands with their cable. Then each earlier step hangs one new island on one that is there already. So the net grows by one leaf at a time, all hangs together, and there is never a ring.

One question remains. If Alice writes a telegram for this net, will it be 4 4 1 4 7 again? In reading, an island gets one cable for each time its number stands in the telegram. It gets one more when it is struck out or is left at the end. The 4 stands there three times, so Dun has four cables. The numbers 2, 3, 5 and 6 are missing, so these islands have one cable each: they are the leaves.

Now Alice begins. She takes the smallest leaf, the 2, and writes its neighbour, the 4. This is the first digit. She takes the 2 away. What is left is just the net that Dallisk read from the rest *4 1 4 7* on the islands 1, 3, 4, 5, 6 and 7. So the same reason holds again: Alice takes the 3 and writes the second digit, 4. In this way she gets one digit after the other, up to the last.

So each net has exactly one telegram, and each telegram belongs to exactly one net. There are as many nets as telegrams. On seven islands a telegram has five places, and in each place there can be one of seven numbers:

$$7\cdot 7\cdot 7\cdot 7\cdot 7=7^5=16\,807.$$

For $n$ islands there are $n^{n-2}$ nets. This is **Cayley's formula**. Now the pattern $1,3,16$ has a reason, and $125$ and $1296$ for five and six islands follow without drawing.

Oliver's question has an answer now as well. With four digits there are only $7^4=2401$ telegrams, far too few for 16 807 nets. If all telegrams are to have the same length, nobody can do it with fewer than five digits.

::: {.verse}
**Net and Telegram**

| Each net has its own telegram,
|     Each telegram its net.
| Count all of one kind, and you know
|     How many nets you get.
:::

## Two odd telegrams

Next day Oliver wanted to know what a telegram with equal numbers would give. The clerk took down *5 5 5 5 5* and asked whether he had the hiccups. But Dallisk understood at once. Eld is written five times, so it has six cables, and all others are leaves: a star with Eld in the middle. After it came *2 3 4 5 6*. There the leaves are 1 and 7, and reading gives 1 to 2, 2 to 3, and so on, the long row from 1 to 7.

![Figure 4. The telegrams 5 5 5 5 5 and 2 3 4 5 6.](figs/04-en.svg)

In every telegram a number that comes often is an island with many cables.

## Nets and forms

We have counted nets with numbers on the islands. If one rubs out the numbers, only the *form* is left, and then many nets look the same. On four islands there are sixteen nets and two forms. On six there are $1296$ nets and only six forms.

![Figure 5. The six forms on six islands, and how many of the 1296 nets have each form.](figs/05-en.svg)

The numbers in the picture can be found one by one. For the star one only chooses the island in the middle, which gives $6$ nets. For the row one puts six numbers in order, in $6\cdot 5\cdot 4\cdot 3\cdot 2\cdot 1=720$ ways, and each row is counted twice, so there are $\frac{720}{2}=360$. The form with $120$ nets has one island with four cables. There are $6$ ways to choose this island, $5$ for the neighbour from which the net goes on, and $4$ for the last island behind it, and $6\cdot 5\cdot 4=120$. Since the forms have so different numbers of nets, one cannot get the number of forms from $1296$ by a division.

## The road so far

![Figure 6. The way of this tale.](figs/06-en.svg)

Oliver had sent three telegrams, and the bill came to fifteen crowns. The clerk did not count the number of the baker, for that one was his own mistake. Then Oliver remembered the bridges. Between the seven islands a cable cannot hang wherever one likes, but only under eleven bridges. Most of the 16 807 nets need a bridge that does not exist. How many nets are left, and does one have to look at them one by one?

## The mathematical secret

> Let $V$ be a set of $n\ge 2$ numbers, for example $\{1,2,\dots,n\}$. Two trees with the vertex set $V$ are equal if they have the same edges.
>
> The **Prüfer code** of a tree is the list $(c_1,\dots,c_{n-2})$ that one gets like this: in each step remove the leaf with the smallest number and write down its neighbour, until two vertices are left.
>
> A vertex $v$ stands in the code exactly $\deg v-1$ times. So the leaves are the numbers that do not stand in it.
>
> **Back again.** In step $i$ take the smallest number that is left and does not stand in $(c_i,\dots,c_{n-2})$. Join it to $c_i$ and remove it. At the end join the last two numbers.
>
> This is a **bijection** between the trees with vertex set $V$ and the lists of $n-2$ numbers from $V$: each tree belongs to exactly one list, and each list to exactly one tree.
>
> **Cayley's formula.** There are $n^{n-2}$ trees with the vertex set $\{1,2,\dots,n\}$.

Read $\deg v$ as "degree of $v$", the number of edges at $v$, and $n^{n-2}$ as "$n$ to the power $n$ minus two". For $n=2$ the code is empty, and $2^0=1$ counts the one tree.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Nets with numbers | Sixteen little maps | Says what is counted |
| The telegram | The smallest leaf goes, its neighbour is written | Stores a net in $n-2$ numbers |
| Missing numbers | They are the leaves | Lets us read back |
| Each list is a net | The telephone number of the baker | Makes the count exact |
| Cayley's formula | Five places, seven digits for each | Counts trees without drawing |
| Forms | A star has few nets, a row has many | Another question than counting nets |

## Think about it

1. In how many nets on seven islands is Arn a leaf? Think of the telegrams.
2. What would go wrong if one always took *any* leaf instead of the smallest one, and did not say which?
3. Somebody wants to choose one of the 16 807 nets by chance, so that each is equally likely. He has a wheel of fortune with the numbers 1 to 7. How can he do it?

::: {.answers}
**Answers.**

1. Arn is a leaf exactly when the 1 is missing in the telegram. So there are only six numbers for each of the five places, and $6^5=7776$ nets.
2. The same net would get several telegrams. The row 1, 2, 3, 4 would give *2 3* if one begins at 1 and goes on, and *3 2* if one begins at 4 and then takes 3. And the reader would not know which of the missing numbers belongs to the first place.
3. He turns the wheel five times and reads the result as a telegram. Each list of five numbers is equally likely, and each net has exactly one list.
:::

## History notes

**Sixteen is twelve and four.** In 1889 Arthur Cayley published a paper of three pages with the title "A theorem on trees". It begins with four points, which he calls knots, and counts as we did: twelve and four, together sixteen. Then he proves the theorem for six points and gets 1296, and he says that the proof works for any number. He himself refers to a work by Carl Wilhelm Borchardt. The formula has Cayley's name, but Borchardt had found it in 1860.

*Source: A. Cayley, "A theorem on trees", Collected Mathematical Papers, volume 13, pages 26 to 28, archive.org/details/collectedmathema13cayluoft; Sally Picciotto, "How to encode a tree", arxiv.org/abs/1710.08463, opened on 31 December 2026.*

**A code from a survey office.** The trick with the smallest leaf is from Heinz Prüfer, who published it in 1918. In the First World War he was drafted to work at an office that surveyed the country and made maps. Borchardt had found the number with the help of a determinant. Prüfer's proof was the first one that pairs each tree with a list. His paper does not have the word tree in its title. It is called "A new proof of a theorem about permutations", in German.

*Source: MacTutor History of Mathematics, "Heinz Prüfer", mathshistory.st-andrews.ac.uk/Biographies/Prufer; Eric W. Weisstein, "Prüfer Code", mathworld.wolfram.com/PrueferCode.html; Sally Picciotto, "How to encode a tree", arxiv.org/abs/1710.08463, opened on 31 December 2026.*
