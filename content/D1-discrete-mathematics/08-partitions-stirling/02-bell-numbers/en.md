---
title: The Song with Four Lines
form: 2
quote: "I have carried the same tune for forty years. The words get in and out as they please."
by: "The left oar of the ferry"
---

The ferry has a song with one tune and four lines, and the ferrywoman rows in time with it. She pulls the oars when a verse is finished, and only then. On the day when the wind came from the front, the passengers had sung the only verse they knew eleven times, and the baker said that he would rather swim. So the postwoman proposed that they make up new verses, and that each new verse should rhyme in a way in which none has rhymed before.

Oliver worked out how long this would last. Four lines have six pairs of lines, and each pair can rhyme or not. That makes $2^6=64$ verses, enough for the whole summer. The baker chose the first answers with his eyes shut. Line $1$ rhymes with line $2$: yes. Line $2$ rhymes with line $3$: yes. Line $1$ rhymes with line $3$: no. They began to sing, and nobody could finish. The verse did not come to an end, the oars hung in the air, and the boat turned slowly round itself in the middle of the harbour.

How many of Oliver's $64$ verses can be sung at all?

## A rhyme is handed on

By a rhyme we mean that the ends of two lines sound alike, as "pier" and "clear" do. Then the trouble is easy to find. If "pier" sounds like "clear", and "clear" sounds like "near", then "pier" sounds like "near". The second line hands the sound on from the first to the third. So the baker had answered his third question already when he answered the first two.

![Figure 1. Left, a verse in which 1 rhymes with 3 and 2 with 4. Right, the verse of the baker: two rhymes are there, and the third one cannot be missing.](figs/01-en.svg)

::: {.verse}
**The Verse That Did Not End**

| "Line one shall rhyme with number two,
| And two with three, as good rhymes do,
| But one and three shall never chime."
| The singers tried it for some time.
|
| They tried it loud, they tried it slow,
| The ferrywoman could not row,
| For two had handed on the sound
| It had from one. The boat went round.
:::

Three rules hold for rhymes. Each line rhymes with itself. If one line rhymes with another, the other rhymes with it. And if a line rhymes with a second, and the second with a third, then the first rhymes with the third. The three rules are called reflexive, symmetric and transitive, in this order, and whatever obeys them all is an **equivalence relation**. "Is as old as" is one too. "Stands next to" is none. No line stands next to itself, and line $1$ stands next to line $2$, and $2$ next to $3$, but $1$ does not stand next to $3$. If the question had been who stands next to whom, the baker's answers would have been all right.

Now we can go through the $64$ verses and sort them by the number of pairs that rhyme.

| Pairs that rhyme | Oliver's answers | Can be sung | Why |
|---:|---:|---:|---|
| 0 | 1 | 1 | four different sounds |
| 1 | 6 | 6 | any pair will do |
| 2 | 15 | 3 | the pairs must not share a line: $12\mid34$, $13\mid24$, $14\mid23$ |
| 3 | 20 | 4 | three lines sound alike |
| 4 | 15 | 0 | a fifth pair is always forced |
| 5 | 6 | 0 | the sixth pair is always forced |
| 6 | 1 | 1 | all lines sound alike |

That makes $1+6+3+4+1=15$ verses, and the other $49$ turn the boat round itself. With four or five rhyming pairs there are always three lines like those of the baker, and the missing pair has to come along.

## Fifteen verses, fifteen crossings

Who rhymes with whom? If we put lines that sound alike into one group, each line is in exactly one group, and no group is empty. That is a partition, as in 8.1, where four people shared boats. There, the number of boats was written on the ticket. Here nobody says how many sounds the verse must have. So we add up the row for four from the table of 8.1: one sound in $1$ way, two sounds in $7$ ways, three in $6$ and four in $1$ way, and $1+7+6+1=15$.

To write the patterns down, one uses letters. The first line gets $a$. Each further line gets the letter of the lines with which it rhymes, or, if its sound is new, the next letter that is still free. So nobody can choose the order of the letters, and no pattern is written twice. The song of the ferry, in which only line $2$ and line $4$ rhyme, is $abcb$.

![Figure 2. All fifteen patterns of a verse with four lines, sorted by the number of sounds. A bow goes from a line to the next line with the same sound. In *aaaa* three bows are enough to show it, although all six pairs of lines rhyme.](figs/02-en.svg)

The number of all partitions of a set with $n$ elements, with any number of blocks, is called the **Bell number** $B_n$, read "B n". The name honours the mathematician Eric Temple Bell and has nothing to do with bells, although it would suit a song. So $B_4=15$. For one, two and three lines one finds $B_1=1$, $B_2=2$ and $B_3=5$: $aaa$, $aab$, $aba$, $abb$, $abc$. With no line at all there is one way, the silence, so $B_0=1$.

## The last line is asked

The clockmaker wanted a verse with five lines. Must we draw all the bows again?

Alice asked the last line, as she had asked the last passenger. This time she asked: which lines do **not** rhyme with you? Suppose that there are $k$ of them. They can be chosen from the four others in $\binom4k$ ways, and Chapter 3 has a triangle for these numbers. The rest rhyme with the last line, so everything is settled for them. The $k$ chosen lines still have to be sorted among themselves, and that is a shorter song with $B_k$ patterns.

| Lines that do not rhyme with line 5 | Ways to choose them | Patterns among them | Product |
|---:|---:|---:|---:|
| 0 | 1 | $B_0=1$ | 1 |
| 1 | 4 | $B_1=1$ | 4 |
| 2 | 6 | $B_2=2$ | 12 |
| 3 | 4 | $B_3=5$ | 20 |
| 4 | 1 | $B_4=15$ | 15 |

The sum is $B_5=1+4+12+20+15=52$. No verse with five lines is missing, because each has a last line, and none is counted twice, because the question has only one answer.

![Figure 3. One of the 12 patterns in the middle row: lines 2 and 4 do not rhyme with line 5, and they are a short song by themselves. Lines 1, 3 and 5 all rhyme.](figs/03-en.svg)

The same question works for each length. For a verse with one line more than $n$:

$$B_{n+1}=\binom n0B_0+\binom n1B_1+\dots+\binom nnB_n.$$

In words: choose who does not go with the last one, let them sort themselves, and add up over all sizes.

## A triangle that adds itself up

The formula is good, but it needs the numbers $\binom nk$. There is a table that needs only additions. The first row is a $1$. Each new row begins with the last number of the row above. Each further number is the sum of its left neighbour and the number above this neighbour.

| Lines | 1st number | 2nd | 3rd | 4th | 5th |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | | | | |
| 2 | 1 | 2 | | | |
| 3 | 2 | 3 | 5 | | |
| 4 | 5 | 7 | 10 | 15 | |
| 5 | 15 | 20 | 27 | 37 | 52 |

![Figure 4. How the row of four lines grows out of the row of three.](figs/04-en.svg)

At the right end are the numbers $1,2,5,15,52$. That could be chance, so we should ask what the numbers in the middle count. Take the row for four lines and look at the last line. If it may rhyme with nobody, there are $5$ patterns, because the other three do as they please. If it may rhyme with line $1$ but with no other, there are $7$: these five, $aaab$, $aabc$, $abac$, $abbc$, $abcd$, and two in which it does rhyme with line $1$, $abba$ and $abca$. If lines $1$ and $2$ are allowed, there are $10$, and if all three are allowed, $15$, which is everything.

Why does $7$ become $10$? New are the patterns in which line $4$ does rhyme with line $2$. There are three of them. Strike out line $2$ in each, and name the sounds afresh.

| New pattern | $aaba$ | $abab$ | $abcb$ |
|---|---|---|---|
| Without line 2 | $aba$ | $aab$ | $abc$ |

Nothing is lost by this, because line $2$ sounds like line $4$, and line $4$ is still there. What remains are the patterns of three lines in which the last may rhyme with line $1$ but with no other. Their number is in the row above, and it is $3$. So $7+3=10$. Each step of each row has this reason, and so the triangle is right in all its rows.

## Fifteen tests for four names

Such patterns are more than a pastime for rowers. A computer program gets a list of four names and sends a letter to each. If a name stands in the list more than once, only one letter may go there. Suppose that the program looks at nothing except which names are the same. How many lists must be tried before one can trust it? There are endless names, but only $15$ patterns, so $15$ tests are enough.

For longer lists this way is soon closed. The Bell numbers go on with

$$203,\quad 877,\quad 4140,\quad 21\,147,\quad 115\,975$$

for six to ten things. A sonnet has fourteen lines, and $B_{14}=190\,899\,322$. If one sang a sonnet in each pattern, one minute for each, day and night, it would take more than $360$ years.

![Figure 5. The Bell numbers from one to eight lines.](figs/05-en.svg)

## The road so far

![Figure 6. From the turning boat to the triangle.](figs/06-en.svg)

Fifteen verses were enough, and the boat came home against the wind.

::: {.verse}
**The Last Line Is Asked**

| Last line, which lines are not like you?
| We pick them, none or one or two
| Or more, and set them to one side.
| A shorter song: let them decide.
|
| The shorter songs have all been told,
| Their numbers are already old.
| We choose, we multiply, we add,
| And find the one we never had.
:::

When the passengers climbed out, they were still humming. The gardener took the hand of the tailor, the tailor the hand of the baker, and soon the whole pier was dancing in rings. Alice wanted to call it a partition and to go home with $B_n$ in her pocket. But in a ring it matters who holds whose hand. How many dances are there now?

## The mathematical secret

> **Bell number.** $B_n$ is the number of all partitions of a set with $n$ elements. $B_0=1$, and for $n\ge1$
> $$B_n=S(n,1)+S(n,2)+\dots+S(n,n).$$
>
> **Rule.** $B_{n+1}$ is the sum of $\binom nk\,B_k$ over $k=0,1,\dots,n$.
>
> **Equivalence relations.** Each partition gives an equivalence relation, "is in the same block as". Each equivalence relation comes from exactly one partition. So a set with $n$ elements has $B_n$ equivalence relations.
>
> **Triangle.** Start with $1$. Each row begins with the last number of the row above, and each further number is its left neighbour plus the number above this neighbour. The row with $n$ numbers begins with $B_{n-1}$ and ends with $B_n$.

$S(n,k)$ is the number of partitions with exactly $k$ blocks, from 8.1. Why does each equivalence relation come from a partition? Give each element $a$ a group: all elements that are related to $a$. By the first rule $a$ is in its own group. Now suppose that the groups of $a$ and $b$ share an element $x$. Then $a$ is related to $x$ and $x$ to $b$, so $a$ is related to $b$, and whatever is related to one of them is related to the other. So the two groups are the same group.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Equivalence relation | The sound is handed on from line to line | Know when "alike" makes groups |
| $B_n$ | Four lines, fifteen songs | Count all ways to group things |
| Letters in order | The first line is $a$, a new sound takes the next letter | Write each pattern once |
| The rule for $B_{n+1}$ | "Which lines do not rhyme with you?" | Get a number from the smaller ones |
| The triangle | A row begins where the last one ended | Reach the numbers with additions only |

## Think about it

1. Write down the patterns with exactly two sounds in a verse of four lines, in letters. How many are there, and in how many of them does one line stand by itself?
2. Continue the triangle by one row. What is $B_6$?
3. In a group of people, "knows by name" often breaks two of the three rules. Which ones, and what would go wrong if one wanted to sort the people into groups with it?

::: {.answers}
**Answers.** 1. $aaab$, $aaba$, $abaa$, $abbb$, $aabb$, $abab$, $abba$. These are seven, and in the first four one line stands by itself. 2. The row is $52,67,87,114,151,203$, so $B_6=203$. 3. One can know somebody who does not know one, and one need not know the friends of a friend. Then the group of Alice could contain Oliver, and the group of Oliver could be without Alice or have others in it. The groups would overlap, and that is no partition.
:::

## History notes

**Five sticks of incense.** In Japan people have played since the sixteenth century a game in which the guests smell five pieces of burning incense, one after the other, and say which of them were the same. The answer is drawn as five upright lines, and lines for the same scent are joined at the top. There are $52$ such signs, and each bears the name of a chapter from *The Tale of Genji*, the old novel of Murasaki Shikibu. In 1726 Yoshisuke Matsunaga wrote about how to calculate the number of signs, and in 1769 Yoriyuki Arima asked his readers how many pieces lead to $678\,570$ signs. The answer is eleven.

*Source: Xiaoling Dou, Hsien-Kuei Hwang and Chong-Yi Li, "Bell numbers in Matsunaga's and Arima's Genjiko combinatorics", Electronic Journal of Combinatorics 29, 2022, arXiv:2110.01156.*

**Bows beside a verse.** In 1589 George Puttenham published *The Arte of English Poesie*. In it he drew verses as short lines and joined the lines that rhyme with bows, as in this tale. For four lines he shows three drawings, the ones in which each line has exactly one partner. He then says that only two of them are proportions for a verse of four, because in the third one there are just two couplets side by side. For five lines he counts seven, and he finds some of these harsher than others. He was looking for verses that sound well, and did not go through all $52$ patterns.

*Source: George Puttenham, "The Arte of English Poesie", 1589, second book, Project Gutenberg eBook 16420.*
