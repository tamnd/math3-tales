---
title: The Question with No Answer or with Seven
form: 2
quote: "It was number twenty I wanted. I said so to the drum, and I said it loudly."
by: "Oliver, at four in the morning"
---

The great bell of the tower hangs on a rope, the rope goes round a wooden drum, and the drum squeaks. Somebody who sleeps two floors below will notice this. Oliver slept two floors below. So he put on his slippers one evening, took a can of oil, and climbed up to Karrdom, who looks after all the ropes and is as broad as he is slow.

The rim of the drum has $35$ notches with the numbers $0$ to $34$. In front of it is a board with a small window, and only the notch in the window can be oiled. At the start it was notch $0$. One pull on the rope turns the drum by $14$ notches. Karrdom listened with his ear against the wood and said that the rust sat at notch $20$ and at notch $21$. Then he tied a sock round the clapper of the bell, wished Oliver a good night, and went to bed.

Oliver pulled for notch $20$ first. He pulled until the milk was brought. How many pulls does it take to bring a notch into the window, and what if one has been pulling all night?

## Five notches in the window

In the morning Alice came up with a cup of tea. She asked him which numbers he had seen, and he knew them by heart.

| Pulls | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Notches turned | 0 | 14 | 28 | 42 | 56 | 70 |
| Notch in the window | 0 | 14 | 28 | 7 | 21 | 0 |

After five pulls the drum has made two whole rounds, and everything begins again. In the whole night only $0,14,28,7$ and $21$ had come by.

![Figure 1. The drum with 35 notches. One pull turns it by 14. Only the five marked notches ever come into the window.](figs/01-en.svg)

"So it goes slowly," said Oliver. "Twenty will come." But it will not. The number $14$ is a multiple of $7$, and a whole round of $35$ is a multiple of $7$ too. Whoever begins at $0$ and adds fourteens and takes away thirty-fives stays on the multiples of $7$. The number $20$ is not one of them. For notch $20$ the rope could be pulled for a hundred years.

What Oliver had been looking for was a number $x$ of pulls with $14x\equiv20\pmod{35}$. This is called a **linear congruence**. The unknown number stands there once, with a factor, and without a square or anything higher. And this one has no answer.

::: {.verse}
**Notch Twenty**

| He pulled at ten, he pulled at two,
|     He pulled till morning came,
| And five old notches came in view
|     And always were the same.
|
| Nought, fourteen, twenty-eight went by,
|     Then seven, twenty-one.
| The notch he wanted oiled stayed dry,
|     And there came up the sun.
:::

## Seven times notch twenty-one

Notch $21$ had come after four pulls. It had also come after nine, and after fourteen. Oliver had let it pass each time, because he wanted to do the work in the right order. Alice drew the whole night on squared paper, one dot for each pull.

![Figure 2. Each dot is one number of pulls, with the notch that is then in the window. There is no dot at the height of 20, and there are seven at the height of 21.](figs/02-en.svg)

After $35$ pulls the drum has turned by fourteen whole rounds, so one has to look at the numbers $x$ from $0$ to $34$ only. Among them there are seven answers of $14x\equiv21\pmod{35}$, and the next one always comes five pulls later: $4,9,14,19,24,29,34$.

A question of this kind can have no answer, and it can have seven. Can it also have three? To see this, make the drum smaller. The numbers $14$, $21$ and $35$ are all multiples of $7$. So glue seven notches together to one broad field. Then the drum has $5$ fields, one pull turns it by $2$ fields, and one wants field $3$.

![Figure 3. Seven notches make one field. The large drum of 35 notches becomes a small drum of 5 fields, and a pull turns it by 2.](figs/03-en.svg)

Nothing has been lost. The sentence "$14x-21$ is a multiple of $35$" says the same as "$2x-3$ is a multiple of $5$", because one may divide the whole equation $14x-21=35k$ by $7$. At five fields $2$ is a unit, that is, a step that can be undone, since $2$ and $5$ have no common divisor except $1$. It is undone by $3$, because $3\cdot2=6\equiv1$. So there is exactly one answer:

$$14x\equiv21\pmod{35}\quad\Longrightarrow\quad2x\equiv3\pmod5\quad\Longrightarrow\quad x\equiv9\equiv4\pmod5$$

One answer at five fields means the pulls $4$, $4+5$, $4+10$ and so on. Up to $35$ there is room for $35:5=7$ of them. This is why there are seven, and three is not possible here.

Now the rule for each drum. Let it have $n$ notches, and let a pull turn it by $a$. The number that counts is the greatest common divisor $d$ of $a$ and $n$. If $d$ does not divide $b$, notch $b$ never comes. If it does, divide $a$, $b$ and $n$ by $d$. The new step and the new round have no common divisor left, so the new step is a unit, and there is one answer at $n/d$ fields. On the large drum these are $d$ answers.

| Wanted notch $b$ | 0 | 7 | 10 | 20 | 21 | 34 |
|---|---:|---:|---:|---:|---:|---:|
| Does 7 divide it? | yes | yes | no | no | yes | no |
| Answers among 35 pulls | 7 | 7 | 0 | 0 | 7 | 0 |

If $d=1$, there is exactly one answer for each notch. That was the good coat stand of the last tale, with one coat on each hook.

## Oliver divides two of the three

Oliver had done something similar on the wall, and it had come out differently. He had divided $14x\equiv21$ by $7$ and written $2x\equiv3\pmod{35}$. This has only one answer, $x=19$. It is a right answer, for $14\cdot19=266=7\cdot35+21$. But where are the other six?

He had kept the $35$. Whole rounds of $35$ notches are only rounds of $5$ fields once seven notches are one field. If one divides the step and the goal and leaves the round as it was, one asks for more than before, and six good answers do not pass. All three numbers must be divided.

The same happens in a shop. Suppose that somebody has only coins of $14$, and the shopkeeper has only notes of $35$ to give back. A cheese for $21$ can be paid: four coins are $56$, and one note comes back. For a cheese at $20$ they can stand there till evening, since all that goes over the counter in either direction is a multiple of $7$. It is the drum again. Coins are pulls, and notes are whole rounds.

![Figure 4. A cheese for 21 is paid with four coins of 14, and one note of 35 comes back.](figs/04-en.svg)

## A bell with larger numbers

The small bell has a finer drum, with $133$ notches and $91$ for a pull, and its rust is at notch $35$. Here nobody sees the common divisor at once. Alice took the smaller number out of the larger one as often as it went, and then did the same with what was left over:

$$\begin{gathered}133=1\cdot91+42\\91=2\cdot42+7\\42=6\cdot7\end{gathered}$$

A number that divides $133$ and $91$ also divides $42$, and then $7$. The other way round, $7$ divides them all. So the last remainder that is not $0$ is the greatest common divisor. This method is called **Euclid's algorithm**. Since $7$ divides $35$, there are seven answers. Divided by $7$ the question is $13x\equiv5\pmod{19}$. The step $13$ is undone by $3$, because $39=2\cdot19+1$, and so $x\equiv15$. The pulls are $15,34,53,72,91,110,129$. Oliver did fifteen, and the squeak was gone.

## Two ropes at once

In the corner stand two old drums with $11$ notches each, and two ropes that got mixed up long ago. A pull on the left rope turns the first drum by $1$ and the second by $3$. A pull on the right rope turns them by $2$ and by $4$. Karrdom wants notch $5$ on the first and notch $1$ on the second. If $x$ and $y$ are the numbers of pulls, then

$$x+2y\equiv5,\qquad3x+4y\equiv1\pmod{11}$$

One does with it what one does with two ordinary equations. Twice the first one is $2x+4y\equiv10$. Taken away from the second one, it leaves $x\equiv-9\equiv2$. Then $2y\equiv3$. At $11$ the $2$ is undone by $6$, so $y\equiv18\equiv7$.

![Figure 5. Circles: the pairs that are right for the first drum. Squares: the pairs that are right for the second. Only the pair 2 and 7 is right for both.](figs/05-en.svg)

There is one thing to watch. An equation may be multiplied by a unit, because this can be undone. Multiplied by anything else, it lets in false answers. At a drum with $12$ notches $x\equiv2$ has one answer. Four times that is $4x\equiv8$, and this is true for $2,5,8$ and $11$.

## The road so far

![Figure 6. From the drum to two drums.](figs/06-en.svg)

Notch $20$ was still dry. Karrdom looked at it for some time in the morning light, lifted the board with the window off its two nails, moved it by one notch, and hung it up again. Then he oiled what was in it. "He was so busy with the drum," he said to Alice, "that I did not like to mention the board."

::: {.verse}
**All Three**

| What step and round together share,
|     The wanted notch needs too.
| If it is missing, leave it there
|     And get some sleep. Please do.
|
| If it is there, divide all three.
|     The small drum gives you one.
| The large one gives, spread evenly,
|     All seven in its run.
:::

When Oliver woke in the afternoon, it was silent above him, and he did not know what day it was. In this tower no calendar hangs anywhere. Two of the bells keep their own count, the one in threes and the other in fours. Each of them knows only a small remainder. What do two small dials know together that neither knows alone?

## The mathematical secret

> **Linear congruence.** Let $d=\gcd(a,n)$. The congruence $ax\equiv b\pmod n$ has an answer exactly when $d$ divides $b$. Then it has exactly $d$ answers modulo $n$, and neighbours are $n/d$ apart.
>
> **How to solve it.** Find $d$. If $d$ divides $b$, write $a=da'$, $b=db'$, $n=dn'$ and solve $a'x\equiv b'\pmod{n'}$. Here $a'$ is a unit, so $x\equiv(a')^{-1}b'\pmod{n'}$. The answers modulo $n$ are $x,\ x+n',\ \dots,\ x+(d-1)n'$.
>
> **One answer.** If $\gcd(a,n)=1$, there is exactly one answer modulo $n$ for each $b$.
>
> **Whole numbers.** The equation $ax-ny=b$ has an answer in whole numbers $x$ and $y$ exactly when $\gcd(a,n)$ divides $b$.
>
> **Systems.** One may add and subtract congruences modulo $n$, and multiply one by a unit, without gaining or losing answers.

How to read the signs: $a'$ is said "a prime" and is only another letter. The mark is there to recall that the number comes from $a$. The sign $(a')^{-1}$ is the inverse of $a'$ modulo $n'$, the number that undoes the step. An arrow $\Longrightarrow$ is said "from this it follows that".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| No answer | Oliver, the sock and notch 20 | Stop a search that has no end |
| $d$ answers | Seven dots at the height of 21 | Know how many are still missing |
| Divide all three numbers | Seven notches glued to one field | Turn the step into a unit |
| Euclid's algorithm | The fine drum with 133 notches | Find the common divisor of large numbers |
| Multiply by units only | The false pulls 5, 8 and 11 | Keep a system of equations honest |

## Think about it

1. Find all $x$ from $0$ to $29$ with $12x\equiv18\pmod{30}$. What happens with $12x\equiv20$?
2. A lamp shows a light every $10$ minutes, and the first time is at midnight. Is there a light at $6$ minutes past some hour? Is there one at $20$ past?
3. A drum has $14$ notches and a pull turns it by $9$. Why does every notch come into the window? After how many pulls does notch $5$ come?

::: {.answers}
**Answers.** 1. The common divisor of $12$ and $30$ is $6$. It divides $18$, so there are six answers: $2x\equiv3\pmod5$ gives $x\equiv4\pmod5$, and these are $4,9,14,19,24,29$. The number $20$ is not a multiple of $6$, so there $x$ does not exist. 2. The question is $10x\equiv6\pmod{60}$. The common divisor is $10$, and it does not divide $6$, so never. It divides $20$, so at $20$ past there is a light, in each hour. 3. The numbers $9$ and $14$ have no common divisor except $1$. The step $9$ is undone by $11$, because $99=7\cdot14+1$. So $x\equiv11\cdot5=55\equiv13$. It takes $13$ pulls.
:::

## History notes

**The pulveriser.** Aryabhata finished his book, the *Aryabhatiya*, in the year 499 in India. It has a method for finding whole numbers $x$ and $y$ in equations such as $by=ax+c$, which is the shop with the coins and the notes. The method is called *kuttaka*, and the word means to pulverise. One breaks the problem into new problems in which the numbers in front of $x$ and $y$ are smaller and smaller. It is essentially the algorithm of Euclid. Such equations came from astronomy, where one wanted to know the periods of the planets. A planet that comes back after a fixed time is a drum with a fixed number of notches.

*Source: J. J. O'Connor and E. F. Robertson, "Aryabhata the Elder", MacTutor History of Mathematics Archive.*
