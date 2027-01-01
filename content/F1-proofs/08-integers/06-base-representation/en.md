---
title: The Tally on the Wall
form: 2
quote: "I counted them twice. It took two afternoons and gave three results."
by: "The keeper of the tally before the mason"
---

Nobody had ever caught the mason making a mistake in his tally, because nobody had ever managed to count it. For each stone that goes into the shed he cuts one notch in the back wall. By now the notches ran from the door to the window.

For the new wall beside the gate he needed eight rows of $25$ stones, and that is $200$. Were there so many in the shed? Alice took a piece of chalk and went in. When she came out, she had wiped the wall clean again, and Oliver went in with his. Then two slips hung on the door.

Alice's slip said $200$. Oliver's said $148$.

"Fifty-two stones have been stolen," said Professor Abel.

Which of the two had counted wrongly? Or is there another way for this to happen?

![Figure 1. The tally: one notch for each stone. How many are there?](figs/01-en.svg)

::: {.verse}
**The Missing Fifty-Two**

| There were fifty-two stones that had gone from the shed.
| "The thief has a backache by now," someone said.
| They searched by the pump, and they searched by the gate.
| The stones, which had never been gone, had to wait.
:::

## Packs, and packs of packs

It is hard to count so many notches one by one and not lose the place. So both had drawn chalk rings, and there the ways had parted. Alice had put a ring round each $10$ notches, and round ten rings a large ring. Oliver had put a ring round each $12$, because the quarry sells its stones by the dozen, and round twelve rings a large one.

Then each of them wrote down, from the largest to the smallest, how many of each kind there were.

| | Large rings | Rings | Single notches | Slip |
|---|---:|---:|---:|---|
| Alice, tens | $2$ | $0$ | $0$ | $200$ |
| Oliver, dozens | $1$ | $4$ | $8$ | $148$ |

A large ring of Alice's holds $10\cdot10=100$ notches. One of Oliver's holds $12\cdot12=144$. So his slip says

$$1\cdot144+4\cdot12+8=144+48+8=200.$$

No stone was missing. **The number is the heap, and the signs are only a note about it.** Both notes are right, but they were made with different rings, and neither of them says with which.

![Figure 2. The same 200 notches. On the left in tens, on the right in dozens.](figs/02-en.svg)

The size of a ring is called the **base**, and the signs are the **digits**. When it matters, one writes the base small behind the number: $200=(148)_{12}$. For base ten one leaves it out, because most people have ten fingers and think that this explains everything.

Two things have to be kept in mind. The first is that each digit is smaller than the base. If twelve single notches were left, there would be one ring more. So with dozens one needs a sign for ten and one for eleven, and often one takes $A$ and $B$. The other is that an empty place has to be written too. Alice's $200$ has no rings and no single notches left over. If she leaves out the two zeros, she has $2$ stones.

## The yard with 841 stones

The mason does not like chalk on his wall. Can one get the $148$ from the $200$ without drawing rings? One can, and we have had the tool since 8.3. Rings of twelve are carts of twelve. So divide:

$$200=16\cdot12+8$$

There are $16$ full rings, and $8$ notches are left. These $8$ are the single notches, so they are the **last** digit. Now pack the $16$ rings in the same way, and then what comes out:

| Divide | Full packs | Remainder | It is the digit for |
|---:|---:|---:|---|
| $200$ by $12$ | $16$ | $8$ | single notches |
| $16$ by $12$ | $1$ | $4$ | rings of $12$ |
| $1$ by $12$ | $0$ | $1$ | large rings of $144$ |

When nothing is left to pack, one stops. Oliver did it on the door, and because he wrote down the remainders as they came, from left to right, the door said $841$. Read by the dozen, that is $8\cdot144+4\cdot12+1=1201$. For half a minute the mason was a rich man. He owned $1001$ stones that did not exist.

The first remainder is the last digit. The division takes the small things first, but in writing the large ones come first. So one has to **fill the line from the right**.

![Figure 3. The remainders come in the order 8, 4, 1. Written from the right they say 148, and written from the left they say 841.](figs/03-en.svg)

The way back is even shorter. Begin on the left with $1$. That is one large ring, so $12$ small ones, and with the $4$ there are $1\cdot12+4=16$. These are $16\cdot12$ notches, and with the $8$ there are $200$. The same numbers come by in the opposite order: $1$, $16$, $200$. "Times the base, plus the next digit" is all one has to remember. One never needs to know that a large ring holds $144$.

![Figure 4. To the left one divides. To the right one takes twelve times the number and adds the digit. Both ways pass the same numbers.](figs/04-en.svg)

## One way to write each number

Now a doubt. Alice and Oliver had different slips for one heap. Could it also happen that two people both count in dozens, and both do it properly, and still get different digits?

No, and the reason is again 8.3. Whoever counts in dozens says in the end: so many full rings, and so many single notches, fewer than twelve. That is a slip for the carts, and there is only one of these. So the last digit is fixed, and the number of rings is fixed as well. All the other digits together are a note about the number of rings. This number is smaller than the one we began with, and it is not below $0$. For it the same is true: its last digit is fixed, and so on. A row of whole numbers that become smaller comes to $0$ after finitely many steps. Then all digits are fixed.

The same steps show that there is always such a note, because one can always divide. So **each whole number from $1$ on has exactly one list of digits in each base**. In Chapter 7 this way of proving was called strong induction. One shows: if the sentence is true for all smaller numbers, it is true for this one too. Here the smaller number is the number of rings, $16$ for the heap of $200$.

No condition can be left out. If one allows digits that are too large, the heap has two notes, because $16$ rings and $8$ notches are also $200$. If one allows zeros at the front, there are $148$ and $0148$ and $00148$. And the base must be at least $2$. With rings round one notch each, there are as many rings as notches, and nothing gets smaller. That is just what the mason has on his wall.

## How long is the line?

How small may a base be, then? A computer takes the smallest one, $2$. It has only the digits $0$ and $1$, or in its case "no current" and "current". The rings hold $1,2,4,8,16$ notches and so on, each twice as many as the one before.

![Figure 5. 200 in base 2: a pack of 128, one of 64 and one of 8. The empty packs are zeros.](figs/05-en.svg)

| Base | $200$ | Places | Why so many |
|---:|---|---:|---|
| $12$ | $148$ | $3$ | $144\le200<1728$ |
| $10$ | $200$ | $3$ | $100\le200<1000$ |
| $3$ | $21102$ | $5$ | $81\le200<243$ |
| $2$ | $11001000$ | $8$ | $128\le200<256$ |

The last column tells how one finds the length without dividing. The first digit belongs to the largest pack that is not larger than the heap. For base $2$ this is $128$, because the next one, $256$, is too large already. $1,2,4,\dots,128$ are eight packs, so there are eight places. Even in the smallest base the line stays short. With one more place in base $2$ one can write numbers twice as large. With one more notch on the wall the mason can count one stone more.

The last digit has one more thing to tell. In base ten each number is a multiple of $10$ plus its last digit. $2$ and $5$ go into $10$. So by 8.2 they go into the number exactly when they go into the last digit. In dozens other numbers have this right: $2$, $3$, $4$, $6$ and $12$, because they go into $12$. Oliver's $148$ ends in $8$. $4$ goes into $8$, and so it goes into the heap. $3$ does not go into $8$, and so it does not go into the heap. But about $5$ the last digit in dozens says nothing: $5$ goes into $200$ and not into $8$.

## The road so far

![Figure 6. The remainder of 8.3 gives one digit after the other, and because there is only one remainder, there is only one list.](figs/06-en.svg)

Two notes with different digits need not contradict each other. One has to ask how the packs were made. Where one notch stood for each stone, there is now one sign for each size of pack.

::: {.verse}
**How to Write a Heap**

| Pack twelve at a time. What is over, you write
| As the very last digit, the one on the right.
| Then pack up the packs, and write left of it then
| What is over this time. And then pack up again.
|
| But write the first remnant in front, at the head,
| And a thousand and one stones will come to the shed.
:::

The mason smoothed his wall and cut three signs into it, $148$, and a small $12$ beside them. The eight rows could be laid, and not a stone was left over. Oliver wondered what would have happened with one stone fewer. With $199$ he found no equal rows at all, only one long one, or rows of a single stone. Had he not looked long enough, or are there numbers that will not be shared out?

## The mathematical secret

> **Definition.** Let $b\ge2$ be an integer, the **base**. A **representation** of $n\ge1$ in base $b$ is an equation
>
> $$n=d_k\,b^k+\dots+d_1\,b+d_0$$
>
> with integers $0\le d_i<b$ and $d_k\ne0$. The $d_i$ are the **digits**, and one writes $n=(d_k\dots d_1d_0)_b$.
>
> **Theorem.** Each integer $n\ge1$ has exactly one representation in each base $b\ge2$.
>
> **Finding the digits.** Divide $n$ by $b$. The remainder is $d_0$. Do the same with the quotient for $d_1$, and so on, until the quotient is $0$.
>
> **Length.** $n$ has $k+1$ digits in base $b$ exactly when $b^k\le n<b^{k+1}$.

How to read the signs: the small number below a digit counts places from the right, and it begins with $0$, so $d_0$ is the last digit. $b^k$ is the size of a pack: $b^0=1$ is a single notch, $b^1=b$ a ring, $b^2$ a ring of rings. $(148)_{12}$ is read "one four eight in base twelve", because "a hundred and forty-eight" would be a promise about tens. The number $0$ has no digit that is not $0$. One writes it as $0$ all the same.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Base and digits | Rings, and rings round rings | Write a large heap with a few signs |
| Remainders from the right | The door with $841$ on it | Change from one base to another |
| Times the base, plus the next digit | One ring becomes twelve | Read a number back |
| Exactly one list | One slip for each division | Rely on it that different digits in the same base mean different numbers |

## Think about it

1. How does one write $45$ in base $2$? And why does the last digit show whether a number is even?
2. Somebody claims that the number $(132)_3$ is written in an ordinary way. What is wrong?
3. In every base there is a number that is written $10$. Which one is it, and why?

::: {.answers}
**Answers.** 1. $45=22\cdot2+1$, $22=11\cdot2+0$, $11=5\cdot2+1$, $5=2\cdot2+1$, $2=1\cdot2+0$, $1=0\cdot2+1$. From the right this gives $(101101)_2$. The last digit is the remainder by $2$, and it is $0$ exactly for the even numbers. 2. In base $3$ there are only the digits $0$, $1$ and $2$. Three rings would long have become a large one. One would have to pack again: $9+9+2=20$, and $20=(202)_3$. 3. It is the base itself. "$10$" means one ring and no single notch, and a ring holds as many notches as the base says.
:::

## History notes

**Digits from a school in the Arctic.** In Kaktovik in the north of Alaska, people speak Iñupiaq, and in that language one counts in twenties, with a smaller step at five. In September 1994, pupils of the Harold Kaveolook School were looking at base $2$, and they noticed that the usual ten digits did not suit their own numbers. First they invented ten new signs, but these were hard to remember. Then they made signs of strokes, in which one can see the fives and the ones. In 2021 it was proposed to give these signs a place in Unicode, the list of all signs for computers, and since September 2022 they have been in it. In base $20$ the number $2026$ has only three digits: $5$, $1$ and $6$.

*Source: E. Marín Silva, K. Miller and C. Strand, "Unicode request for Kaktovik numerals", L2/21-058R, 29 April 2021; Unicode Character Database 15.0.0, "DerivedAge.txt".*

**A base of sixty without a zero.** In Babylon numbers were written in base $60$, with only two signs, one for $1$ and one for $10$. For a long time there was no sign for an empty place. So $1$ and $60$ looked the same on the clay tablet, and the reader had to find out from the text which one was meant. Only later did a sign for an empty place inside a number come into use. Our hours still have $60$ minutes, and our minutes $60$ seconds. At one o'clock a digital clock shows $1{:}00$, and so it says what the early tablets could not say: this place is empty.

*Source: J. J. O'Connor and E. F. Robertson, "Babylonian numerals", MacTutor.*
