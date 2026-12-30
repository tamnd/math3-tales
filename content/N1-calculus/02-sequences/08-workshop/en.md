---
title: The Postcard with the Wet Ink
form: 2
quote: "Dear landlady, I can smell the soup already. I am not there yet."
by: "The Walker, on this Monday's postcard"
---

One cannot put a wet postcard into a drawer. So the landlady leaned it against the teapot, forbade everybody to breathe on it, and went to look for a ruler. Palsev took the older cards out of the drawer and laid them in a row. Until the ink was dry the kitchen was free, with two jugs, half a tray of plum cake and the card with the bet on the wall. Whoever has clean hands may try the things out.

## The laboratory

### 1. The bet against the page

In this chapter the landlady named how near, and Palsev named the day. Now the page names how near, and you name the day, as the Walker promises on the card. There are three rows of lamps, and each has a place in metres that it is said to go to. The page names a distance. You name a day, and from that day on **each** lamp must be nearer to the place than that.

::: {.play #kitchen-bet}
![](figs/01-en.svg)

**From which day on do you win?** Choose a row and a distance, set your day, and bet. If you lose, there is a plate more to wash. The picture shows a part of the first row, from day 5 to day 12. A cloth hides the later lamps.

For two people with a pencil it goes like this. One of them writes down a row and a distance. The other one writes down a day. Then both work out the next lamps from that day on. If they find one that is too far away, the day has lost. If they find none, the player who named the day has to give a reason why no later lamp can be too far away. With a good reason the day wins, and without one it loses. The loser washes a plate. After three rounds change the chairs.
:::

These are the earliest days that win. Read them after your guess.

| Row | It is said to go to | Nearer than 10 m | Nearer than 1 m | Nearer than 0.1 m |
|---|---:|---:|---:|---:|
| $20+\frac{20}n$ | 20 | day 3 | day 21 | day 201 |
| $14+\frac{12\cdot(-1)^n}n$ | 14 | day 2 | day 13 | day 121 |
| $12,28,12,28,\ldots$ | 20 | day 1 | none | none |

On day 20 the first row is at 21, and that is exactly 1 metre away. Exactly 1 is not nearer than 1, so day 20 washes a plate. A later day than the one in the table always wins too.

The third row is the trap. With 10 metres you win at once, because 12 and 28 are both 8 metres from 20. With 1 metre no day helps, not even day one million. A limit asks for an answer to **every** distance above 0, and one distance without an answer is enough to say no.

How can the page be sure about all days, if it cannot try them all? It does not try. In the first row the distance is $\frac{20}n$, and this only gets smaller. In the second it is $\frac{12}n$. So one good day is followed by good days only.

### 2. Two jugs and one end

You need two jugs with a scale, a cup and water. Put 360 millilitres into the first jug and nothing into the second. Now do the same with both, again and again: **pour half of it away, then add 100 millilitres.** Where will the first jug be after five rounds? And the second one, which began with nothing?

| Round | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| First jug, ml | 360 | 280 | 240 | 220 | 210 | 205 |
| Second jug, ml, rounded | 0 | 100 | 150 | 175 | 188 | 194 |

![Figure 1. On the left both jugs go to 200, whatever was in them at first. On the right the other rule: a small mistake at 200 becomes a large one.](figs/02-en.svg)

You can find the 200 without water. Let $a_n$ be the amount after round $n$, so that $a_{n+1}=\frac12a_n+100$. Suppose the amounts go to some number $L$. The next amounts go to $L$ as well, for they are the same row without its first term. By the rules for sums and products the right side goes to $\frac12L+100$. So $L=\frac12L+100$, and that gives $L=200$.

But look at the word "suppose". The calculation says where the row goes **if** it goes anywhere. Try another rule: *double it, then take 200 millilitres out.* Here $L=2L-200$, and again $L=200$. Yet a jug with 210 has 220 in the next round, then 240, 280 and 360, and soon the table is wet. A jug with 190 has 180, 160, 120 and 40, and then there is not enough to take out. Only a jug with exactly 200 stays where it is.

So one must show separately that the first rule really goes to 200. Its distance to 200 is halved in each round: 160, 80, 40, 20, 10, 5. After $n$ rounds it is $160\cdot\left(\frac12\right)^n$, and this goes to 0. With the second rule the distance is doubled.

### 3. The square cake

Take squared paper and cut out a cake of 10 by 11 squares. You want a square cake of the same size. Cut off a strip that is one square wide and 10 squares long, and halve it lengthwise. Lay one half on the right side of the rest and the other half along the top. You get almost a square with the side $10\frac12$. Only one corner is missing, half a square wide and half a square high.

![Figure 2. A cake of n by n + 1 becomes a square with the side n + ½, but a corner with the area ¼ is missing.](figs/03-en.svg)

So a real square with the area $10\cdot11$ has a side a little below $10\frac12$. The same cuts work for each $n$. The side is $\sqrt{n(n+1)}=\sqrt{n^2+n}$, a little less than $n+\frac12$. This suggests that

$$\sqrt{n^2+n}-n\to\frac12.$$

Both parts go to infinity here, as with the two kites, so the difference has to be looked at. If you have a computer, look at it there first. A program that calculates with the usual 16 digits says this:

| $n$ | 10 | 100 | $10^8$ | $10^{16}$ | $10^{17}$ |
|---|---:|---:|---:|---:|---:|
| Its answer | 0.4881 | 0.4988 | 0.5 | 2 | 0 |

Which of them is wrong? The last two are. For $n=10^{16}$ the computer first works out $n^2+n$. This number has 33 digits, and the computer keeps only about the first 16 of them. What it stores is too large by about $1.3\cdot10^{16}$. The root of the stored number is about $10^{16}+1.17$, where it should be about $10^{16}+0.5$. Then comes a second rounding: near $10^{16}$ the computer knows only every second whole number, so $1.17$ is rounded up to 2. Now $n$ is taken away, and 2 is left.

For $n=10^{17}$ the added $n$ is so small beside $n^2$ that it is lost completely. The root is then exactly $n$, and the answer is 0. So a table can give us an idea of a limit, but it cannot prove it, and for large $n$ it can even be wrong.

For a proof we go back to the cake. Call the side $s$. The missing corner says $\left(n+\frac12\right)^2-s^2=\frac14$. The school rule $a^2-b^2=(a-b)(a+b)$ turns the left side into the difference $n+\frac12-s$ times the sum $n+\frac12+s$. The side $s$ is greater than $n$, so the sum is greater than $2n$. The difference is $\frac14$ divided by the sum, so it is less than $\frac14:2n=\frac1{8n}$. This gives

$$\frac12-\frac1{8n}<\sqrt{n^2+n}-n<\frac12.$$

Both neighbours go to $\frac12$. By the squeeze theorem the middle goes to $\frac12$ too.

## Puzzles

The first six are short. Puzzles 7 to 9 are much harder, so take a pot of tea and more than one evening for them.

1. Find the limits of $\frac{3n^2-n}{2n^2+5}$ and of $\frac{n+1}{n^2+1}$.
2. The sequence $\frac{2n+3}n$ goes to 2. What is the earliest day from which it is always nearer than 0.01?
3. Oliver says that $\frac1n$ goes to 0.1, because $\frac1{10}$ is exactly 0.1. Name a distance for which he has no day.
4. The lamps jump: $12,28,12,28,\ldots$. Alice writes down the mean of the first $n$ places. Does the row of the means have a limit?
5. Find the limit of $\sqrt[n]{2^n+3^n}$. Which of the two powers matters?
6. Find two sequences that both go to infinity, so that their quotient goes to 0. Then find two whose quotient goes to 5, and two whose quotient goes to infinity.
7. **Hard.** Look at $\frac{10^n}{n!}$, where $n!$ means $1\cdot2\cdot3\cdots n$. The first terms are 10, 50, about 167. Does it go to infinity? How large does it get?
8. **Hard.** Let $a_n\to L$. Show that the means $\frac{a_1+a_2+\cdots+a_n}n$ go to $L$ too.
9. **Hard.** Let $a_1=1$ and $a_{n+1}=1+\frac1{a_n}$. Calculate the first six terms. Where does the row go, if it goes anywhere? Show that it does go there.

::: {.answers}
**Answers.**

1. Divide by $n^2$. The first is $\frac{3-1/n}{2+5/n^2}\to\frac32$. The second is $\frac{1/n+1/n^2}{1+1/n^2}\to0$.
2. The distance is $\frac3n$. It is less than 0.01 for $n>300$, so the earliest day is 301.
3. For instance 0.05. From day 20 on $\frac1n$ is at most 0.05, so it is at least 0.05 away from 0.1. One hit on day 10 does not help.
4. Yes, 20. If $n$ is even, the mean is exactly 20. If $n$ is odd, one 12 is left over, and the mean is $20-\frac8n$. So the means can come to rest although the row does not.
5. The limit is 3. Since $3^n<2^n+3^n<2\cdot3^n$, the root lies between 3 and $3\sqrt[n]2$, and $\sqrt[n]2\to1$. The larger power decides.
6. For instance $n$ and $n^2$, then $5n$ and $n$, then $n^2$ and $n$. So $\frac\infty\infty$ has no fixed result, just as $\infty-\infty$ has none.
7. It goes to 0. From one term to the next it is multiplied by $\frac{10}{n+1}$. This is above 1 for $n\le8$ and exactly 1 for $n=9$, so terms 9 and 10 are the largest, about 2,756. From $n=19$ on the factor is at most $\frac12$, so each later term is at most half of the one before, and the terms go to 0.
8. First an example: $100,0,0,0,\ldots$ goes to 0, and the mean of the first $n$ terms is $\frac{100}n$. The bad start stays in the sum, but it is divided by a larger and larger $n$. Now in general. The mean is at most as far from $L$ as the mean of the distances $\lvert a_k-L\rvert$. Let $\varepsilon>0$. From some day $K$ on, each distance is less than $\frac\varepsilon2$. Only the first $K-1$ distances can be larger. There is a fixed number of them, so their sum $S$ does not change when $n$ grows. In the example with $\varepsilon=1$ we have $K=2$ and $S=100$. The late distances add less than $n\cdot\frac\varepsilon2$ to the sum. Divide by $n$: the mean is less than $\frac Sn+\frac\varepsilon2$ away from $L$. As soon as $n$ is at least $K$ and greater than $\frac{2S}\varepsilon$, this is less than $\varepsilon$.
9. The terms are $1,2,\frac32,\frac53,\frac85,\frac{13}8$. All terms are at least 1, so a limit $L$ is at least 1 as well. It must fit $L=1+\frac1L$. Multiply by $L$: $L^2=L+1$. This equation has two solutions, $\frac{1+\sqrt5}2$ and $\frac{1-\sqrt5}2$. The second one is negative, so $L=\frac{1+\sqrt5}2$, about 1.618. Now to the distance. We have $a_{n+1}=1+\frac1{a_n}$ and $L=1+\frac1L$, so $a_{n+1}-L=\frac1{a_n}-\frac1L=\frac{L-a_n}{a_nL}$. The denominator $a_nL$ is at least $1\cdot1.6$. So in each step the distance is divided by at least 1.6, and it goes to 0. For instance, term 2 is 0.382 away, and term 3 is only 0.118 away. The number $L$ is called the **golden ratio**.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What is a sequence? | A rule with one number for each $n=1,2,3,\ldots$ | The first terms say nothing about where it goes |
| When does $a_n\to L$? | For each $\varepsilon>0$ there is an $N$ with $\lvert a_n-L\rvert<\varepsilon$ for all $n\ge N$ | First the distance, then the day |
| What does a limit bring with it? | There is only one, and the sequence is bounded | Bounded alone is not enough |
| How does one calculate it? | Sum, difference, product and quotient, part by part | Only if each part has a limit, and never with a denominator that goes to 0 |
| And if the parts have none? | Two neighbours with the same limit squeeze it | $<$ can become $=$ in the limit |
| Which neighbours does one need? | $\frac1{n^k}\to0$, $r^n\to0$ for $\lvert r\rvert<1$, $\sqrt[n]n\to1$, $\frac{n^k}{r^n}\to0$ for $r>1$ | The last one can grow for a long time first |
| What does $a_n\to\infty$ mean? | Above each height from some day on | $\infty-\infty$, $0\cdot\infty$ and $\frac\infty\infty$ have no fixed result |

::: {.verse}
**The Last Step But One**

| The Walker writes, "I'm nearly there,
| So kindly warm the stew."
| The landlady puts out a chair,
| A spoon, a napkin too.
|
| The cards come in, the miles go down
| To inches at the gate.
| The stew is thick, the stew is brown,
| The stew has learned to wait.
|
| "How near?" she calls. "Just name it, dear,
| And I will name the day!"
| He is, of course, extremely near.
| He's half of that away.
:::

## The next door

The ink was dry. The landlady had found her ruler, and Alice had counted the cards. There were 22, one for each Monday, and each came from half as far as the one before.

| Postcard | 1 | 8 | 15 | 22 |
|---|---|---|---|---|
| Posted from | 64 km | 500 m | about 4 m | about 3 cm |

After the first card the distance had been halved 21 times. The distances were measured to the door of the inn. So the Walker had posted this card three centimetres from the door, on the other side of it, and he had put a full-price stamp on it.

Oliver ran and pulled the door open. Nobody stood there. The fog lay on the river, and on the doorstep lay another card. The ink on this one was wet too.

![Figure 3. The door of the inn on Monday morning. The last distances are drawn to the same scale, and the last one is hardly wider than a line.](figs/04-en.svg)

*I have set out again,* it said. *Each day I am farther up the river than the day before, and I shall not go past the big bridge. I have forgotten to write where I am going.*

The landlady wanted to put it into the drawer with the others, but Alice held on to it. With the first 22 cards one could bet. There was a place, the door, and one could ask how near. Each limit of this chapter had begun like that. First somebody named the place, 20 or 14 or 0, and then came the distance and the day. The kite had no place, but there one could name a height. Even the calculation with the jugs had only said where the water goes if it goes anywhere.

On this card there is no place. There is only somebody who goes forward every day, and a bridge that he will not pass. It sounds as if he must come to rest somewhere before it. But where? And can one know that something arrives, if one does not know where?
