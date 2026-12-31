---
title: Take Away, Give Back, Take Away
form: 2
quote: "I had fewer sound letters than none at all, and I did not know which shelf to put them on."
by: "The night sorter, about the second line of a sum"
---

There were minus one hundred and one sound letters in the sorting room. The night sorter read the number twice and took off his cap. In thirty years he had lost three letters and a glove, but never yet more than he had.

It had begun with the stamps. The head office wished to have the letters without a stamp among the damaged ones, and there were $36$ of them. So now there were four lists: wet, torn, paw prints and no stamp. Everybody in the room knew what to do with two lists and with three. You start with all the $175$ letters, and you take the lists away:

$$175-(102+88+50+36)=175-276=-101$$

"That will pass," said Alice. "We've taken some of them away twice, and three times. Now we give back."

They compared the four lists two at a time. With four lists there are six pairs: the first list can be put beside three others, the second beside two more, and the third beside the last. The six pairs had $184$ letters in common, and $-101+184=83$. That was too many again, for a letter on three lists had now been given back too often. So they took away what stands on three lists at once, and at last they gave back what stands on all four.

![Figure 1. The string above the stove is full again. This time the lists hang on it, one for every group of faults.](figs/01-en.svg)

## Sixteen lists

A list with a heading such as "wet, no stamp" holds every letter that is wet and has no stamp. It does not say that the letter has no other fault. A letter that is wet and torn and has no stamp stands on it too. The list asks for certain faults, and it is silent about the rest.

The first list has no heading. It asks for nothing, and so every one of the $175$ letters stands on it. Here is the whole string:

| The heading has | Lists | Letters on them, added up | Sign | The sum so far |
|---|---:|---|---:|---:|
| No fault | 1 | $175$ | $+$ | 175 |
| One fault | 4 | $102+88+50+36=276$ | $-$ | −101 |
| Two faults | 6 | $60+32+25+28+23+16=184$ | $+$ | 83 |
| Three faults | 4 | $20+18+12+10=60$ | $-$ | 23 |
| Four faults | 1 | $8$ | $+$ | 31 |

The last line says that $31$ letters are sound. But the table itself is a restless thing. It says $175$, then less than nothing, then $83$, then $23$, and then it stops, and we are asked to believe the number on which it happened to stop.

![Figure 2. The sum swings to and fro. After the last list it stands at 31.](figs/02-en.svg)

It worked for two lists and for three. That is a pattern, and a pattern is no reason. Perhaps with four lists some unlucky letter is counted twice, and another one not at all, and the two mistakes cover each other. What would you do to be sure?

## One letter goes along the string

Alice did what one does with an unruly crowd. She stopped looking at the crowd and asked one of them.

She chose letter $71$. It was wet, it had paw prints on it, and it had lost its stamp, but it was not torn. Let us write $A$ for wet, $B$ for torn, $C$ for paw prints and $D$ for no stamp. On how many of the sixteen lists does letter $71$ stand?

It stands on each list that asks only for faults which it has. On the lists with $B$ in the heading it is missing. So it stands on the list without a heading, on $A$, $C$ and $D$, on $AC$, $AD$ and $CD$, and on $ACD$. These are eight lists, and their signs are

$$1-3+3-1=0$$

Letter $71$ comes into the sum four times with a plus and goes out four times with a minus. When all is done, it has not been counted. And so it should be, because we are counting the sound letters, and letter $71$ is anything but sound.

![Figure 3. The sixteen lists. Letter 71 has the faults A, C and D, and it stands on eight of them, four with a plus and four with a minus.](figs/03-en.svg)

What happens to letters with another number of faults? A letter with two faults stands on $1$ list without a heading, on $2$ with one fault and on $1$ with both. A letter with four faults stands on all sixteen. The numbers of lists are old friends from Chapter 3, the rows of Pascal's triangle, because a heading with two faults out of four is a choice of two things out of four.

| Faults of the letter | Lists on which it stands | With their signs | Together |
|---:|---:|---|---:|
| 0 | 1 | $1$ | 1 |
| 1 | 2 | $1-1$ | 0 |
| 2 | 4 | $1-2+1$ | 0 |
| 3 | 8 | $1-3+3-1$ | 0 |
| 4 | 16 | $1-4+6-4+1$ | 0 |

Always $0$, except in the first line. For four faults the table is a proof, since every letter of the post has its line in it. But the head office is quite capable of thinking of a fifth fault, and of a sixth. We should like to know why the plus and the minus are always equal.

## The dance

The night sorter took letter $71$'s eight lists down from the string and laid them on the table. He liked things to lie in pairs. He put the list without a heading beside $A$, and $C$ beside $AC$, and $D$ beside $AD$, and $CD$ beside $ACD$. Nothing was left over.

![Figure 4. The eight lists of letter 71, two by two. The partners differ only by the fault A, so one has a plus and the other a minus.](figs/04-en.svg)

Look at any of the pairs. The second heading is the first one with "wet" added. Nothing else is different. One of them has one fault more than the other, so if one has an even number of faults, the other has an odd number, and their signs are opposite. In the sum each pair gives $1-1=0$.

Now for the real question: does this work for every damaged letter? Take a letter with any number of faults, but at least one, and pick one of its faults. We call it the dancing fault. Each list on which the letter stands either asks for the dancing fault or it does not. If it does not, add the dancing fault to the heading. The letter has that fault, so it stands on the new list too. If the list does ask for it, strike it out, and the letter still stands on the list, because now less is asked. So every list has a partner, and it is the partner of its partner, and no list is left without one. All pairs give $0$, and the letter is counted $0$ times in the end, whether it has one fault or fifty.

And a letter without a fault? Oliver tried it with letter $12$, which had come through the storm with nothing but a slight look of surprise. He could not begin. There was no fault to dance with. Letter $12$ stands on one list only, the one without a heading, and that list has a plus. On that list, incidentally, Euclid had been asleep for the last hour. So a sound letter is counted once.

That is the whole secret. Each damaged letter counts $0$ times and each sound letter counts once, so the sum is the number of sound letters. It is $31$, and we no longer have to believe it.

::: {.verse}
**The Dance on the String**

| The lists were dancing, two by two,
|     Along the drying line.
| "I have one fault the more than you,"
|     Said one, "so your hand in mine.
|
| I am a minus, you a plus,
|     And let us turn and bow,
| For if you add the two of us
|     There's nothing left by now."
|
| One little letter, clean and dry,
|     Had not a fault to show.
| The music played, the pairs went by,
|     And still it did not go.
|
| The pairs went out, as candles do,
|     And in the morning sun
| The clean ones stood there, all in view,
|     And each of them was one.
:::

## The rule and its price

A group of faults is a set, and we call it $J$. The number of faults in it is $\lvert J\rvert$. Let $A_J$ be the set of all things that have at least the faults in $J$. If $J$ is the empty set, written $\varnothing$, nothing is asked, and $A_\varnothing$ holds everything. Then the number of things without any fault is

$$\sum_J(-1)^{\lvert J\rvert}\,\lvert A_J\rvert$$

The sign $\sum$ says "add up", here over all groups $J$ of faults. The factor $(-1)^{\lvert J\rvert}$ is the plus or minus: it is $1$ when $\lvert J\rvert$ is even and $-1$ when it is odd. Usually we put the lists with equally many faults together and write $S_1$ for the sum of all lists with one fault, $S_2$ for those with two, and so on. With $N$ things in all:

$$\text{none}=N-S_1+S_2-S_3+S_4-\cdots$$

This is the **principle of inclusion and exclusion**. In 5.1 we counted the damaged letters, and here we count the sound ones. It is the same rule, because the damaged ones are the rest: $175-31=144$, and that is $S_1-S_2+S_3-S_4$.

The rule answers one question, "how many have none", and with it "how many have at least one". It is easy to ask it something else by mistake. Oliver took the first two sums, $276-184=92$, and announced that $92$ letters had exactly one fault. But a letter with two faults is in $276$ twice and in $184$ once, so it is still there in the $92$. In fact $56$ letters have exactly one fault.

![Figure 5. The same 175 letters by the number of their faults. "None", "at least one" and "exactly one" are three questions.](figs/05-en.svg)

The rule also has its price. Each fault can stand in a heading or not, so with every new fault the number of lists doubles. Four faults need $16$ lists, five need $32$, and ten need $1024$. The string would have to go twice round the harbour.

## When the lists are all alike

Sometimes nobody has to write a list at all. The parcels in the sorting room have numbers with five digits, from $00000$ to $99999$. The night sorter once wondered how many of them have a $1$, a $2$ and a $3$ somewhere.

Three questions help with every problem of this kind. What are all the things? Here they are the $100{,}000$ numbers. What are the faults that we want to avoid? This is the place to be careful: the fault is that a digit is missing. No $1$ is one fault, no $2$ is another, and no $3$ is the third. And can we count the things that have certain faults? Without a $1$, each of the five places can hold any of $9$ digits, so there are $9^5=59{,}049$ numbers. It is the same without a $2$ or without a $3$. Without two of the digits there are $8^5=32{,}768$, and without all three there are $7^5=16{,}807$. So $S_1$ is three equal numbers and $S_2$ is three equal numbers:

$$\begin{aligned}&100{,}000-3\cdot59{,}049+3\cdot32{,}768-16{,}807\\&=100{,}000-177{,}147+98{,}304-16{,}807=4350\end{aligned}$$

Can we trust it? Let us ask the same of numbers with three digits, where we know the answer. A number with three digits that has a $1$, a $2$ and a $3$ has nothing else, so there are only $123$, $132$, $213$, $231$, $312$ and $321$. And the rule says $1000-3\cdot729+3\cdot512-343=6$.

![Figure 6. Numbers with three digits. The bars are the four parts of the sum, and six numbers are left.](figs/06-en.svg)

## The road so far

![Figure 7. The road to the reason. The sum is about the crowd, and the reason is about one letter.](figs/07-en.svg)

It had grown late. The clock over the door, which had been swinging all evening without anybody praising it for that, cleared its throat:

::: {.verse}
**The Clock over the Door**

| "Too many first, and then too few,"
| Remarked the clock, "as clocks will do.
| I swing, and when my swing is done
| I ask the letters, one by one.
| Whoever has a fault to show
| Was counted to, and counted fro:
| The two are equal, so it's nought.
| The sound ones count once, as they ought."
:::

The third report went off. By the night after, the letters of the next post had dried, but in the damp the glue of their envelopes had given up. The night sorter had ten letters on one side of the table and ten empty envelopes on the other when the lamp went out. He put every letter into an envelope all the same. What are the chances that not one of them is right?

## The mathematical secret

> There are $N$ things, and each of them may have some of $n$ faults. For a group $J$ of faults, $A_J$ is the set of the things that have **at least** the faults in $J$, and $A_\varnothing$ is the set of all things.
>
> **Principle of inclusion and exclusion:** the number of things without any fault is $\displaystyle\sum_J(-1)^{\lvert J\rvert}\,\lvert A_J\rvert$, with one term for each of the $2^n$ groups $J$.
>
> **The same, sorted:** let $S_j$ be the sum of all $\lvert A_J\rvert$ with $\lvert J\rvert=j$. Then $\text{none}=N-S_1+S_2-S_3+\cdots+(-1)^nS_n$.
>
> **At least one fault:** $N-\text{none}=S_1-S_2+S_3-\cdots$.
>
> **Why:** for a thing with at least one fault, the groups $J$ that count it go in pairs with opposite signs. A thing without a fault is counted only by $J=\varnothing$.

How to read the signs: $\varnothing$ is the empty set, a group with nothing in it. The number $\lvert J\rvert$ says how many faults are in the group, and $(-1)^{\lvert J\rvert}$ is $1$ for an even number and $-1$ for an odd number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A list asks and does not forbid | Letter 71 on eight of sixteen lists | Know what $A_J$ means |
| Ask one letter | A finger that goes along the string | Prove a sum about a crowd |
| The dancing fault | Lists in pairs, plus and minus | See why every damaged letter gives 0 |
| The list without a heading | Euclid asleep on it | See why every sound letter gives 1 |
| Three questions | Numbers without a 1, a 2 or a 3 | Start any problem of this kind |

## Think about it

1. Letter $30$ is torn and has no stamp, and nothing else is wrong with it. On which lists does it stand? Put them into pairs with "torn" as the dancing fault.
2. How many numbers with four digits, from $0000$ to $9999$, have a $1$, a $2$ and a $3$?
3. In the proof we picked one fault of the letter. Would it matter if we picked another one?

::: {.answers}
**Answers.** 1. On four lists: the one without a heading, $B$, $D$ and $BD$. The pairs are the list without a heading with $B$, and $D$ with $BD$. Two have a plus and two have a minus. 2. The rule gives $10^4-3\cdot9^4+3\cdot8^4-7^4=10{,}000-19{,}683+12{,}288-2401=204$. 3. No. The partners would be different, but every list would still have exactly one, with the opposite sign. We only need one fault that the letter really has. If we picked a fault that it does not have, the partner would be a list on which the letter does not stand.
:::

## History notes

**An officer and his brackets.** Daniel da Silva was an officer of the Portuguese navy, and he taught navigation and astronomy to future officers. Then he fell ill, and most of his mathematics was done in the years when he could no longer teach. His work on the theory of numbers was printed in Lisbon in 1854, with a note that he had been too ill to finish the last two chapters. It was largely ignored, because the mathematicians of Portugal were so cut off from the others. In it he writes $S_a$ for the part of a set $S$ that has the property $a$. For the part that has none of the properties $a$, $b$, $c$ he writes $S(1-a)(1-b)(1-c)$. If you multiply the brackets out, you get eight terms with the signs of our lists.

*Source: MacTutor History of Mathematics, "Daniel Augusto da Silva"; S. O. Marques, "Um método de Daniel Augusto da Silva", 2012.*
