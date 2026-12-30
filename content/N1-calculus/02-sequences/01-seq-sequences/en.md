---
title: The Lamps along the Channel
form: 2
quote: "I have nothing against boats. I have something against boats at breakfast."
by: "The landlady, in a letter to the insurance company"
---

In the kitchen wall of the inn there was a hole in the shape of a mail boat. The landlady had hung a curtain over it, with a pattern of small anchors, and when the wind blew from the river one could see the bow, the mast and the place where the flag had been.

The inn stood on the bank of the Long River, and its name was At the Last Step But One. This was a joke only for strangers. The people of the river have eleven words for "nearer". There is one for a thing that is nearer by a field, and another for a thing that is nearer by a nose. For "arrived" they have no word at all. If you ask whether the boat has arrived, they look at you kindly and say that she is nearer.

Alice liked this, because she had carried a question with her since the last chapter: what does it mean to come nearer and nearer without a last step? Oliver liked it less. He wanted his breakfast to arrive.

What arrived was the pilot of the mail boat. Her name was Palsev. She wore yellow oilskin from head to foot and smoked a pipe without tobacco. On a river with so much fog, she said, it would be a waste to buy smoke.

## One lamp each evening

There was a new channel to learn. No lamp had ever hung there, so the lamplighters of the river had made a plan. On the evening of day 1 they lit lamp 1. On the evening of day 2 they lit lamp 2, a little farther up the river, and so on, one lamp each evening. Each lamp hung on a post in the water, and its place was measured from the bank of the inn. Lamp 1 stood 40 metres from the bank, lamp 2 stood 30 metres from it.

![Figure 1. The channel from above. The posts go up the river, one for each evening, and each number is the distance from the bank of the inn in metres.](figs/01-en.svg)

| Lamp | 1 | 2 | 3 | 4 | 5 | 6 | ... |
|---|---|---|---|---|---|---|---|
| Metres from the bank | 40 | 30 | 26.7 | 25 | 24 | 23.3 | ... |

Oliver asked for the number of the last lamp. Palsev took the pipe out of her mouth to be able to laugh. There was no last lamp. The river went on, the evenings went on, and the lamplighters had a contract.

He then asked where lamp 7 would be, and he could have the answer at once. But a pilot in fog sees three lamps, or two, and then three others. "I don't steer by one lamp," she said. "I want to know where they all go."

A lamp hangs on a post and goes nowhere. Palsev was asking about the whole row: if one follows it from lamp to lamp, to which place does it lead? Before we can ask this, we need to know what a row is.

## One number for each number

Nobody has finished writing the list of all the places, and nobody ever will. What the lamplighters have is a **rule**: name one of the numbers 1, 2, 3, ..., and the rule names one place. Nobody has lit lamp 1,000, and its place is known already.

Mathematicians call this a **sequence**. The number of the lamp is the **index**, written $n$, and the place of lamp $n$ is the **term** $a_n$, which is read "a n". So $a_1=40$, $a_2=30$ and $a_4=25$. For the whole row at once one writes $(a_n)$, with brackets round it. The difference is the same as between one lamp and the whole channel: $a_4$ is a number, and $(a_n)$ is a rule with an answer for each $n$.

![Figure 2. A sequence as a rule. Each of the numbers 1, 2, 3, ... goes in, and one place in metres comes out.](figs/02-en.svg)

The rule can be written in more than one way. Three lamplighters worked along the river, and each had a method.

The first one had a **formula**. For lamp $n$ he divided 20 by $n$ and added 20:

$$a_n=20+\frac{20}{n}.$$

This gives the table above, and it gives lamp 100 at one stroke: $20+\frac{20}{100}=20.2$.

The second one hated division by large numbers. She looked only at the **lamp before**. Her first lamp stood at 36, and for each new lamp she took half of the last number and added 10. Half of 36 is 18, and 10 more is 28. Half of 28 is 14, and 10 more is 24. So she had

$$36,\quad 28,\quad 24,\quad 22,\quad 21,\quad 20.5,\quad\ldots$$

A rule of this kind is called a **recursion**. It is short, but it has a price: whoever has only this rule and wants lamp 100 must first work through the 99 lamps before it.

The third one had neither formula nor step. He had a **description**. If the number of the lamp is **prime**, like 2, 3, 5 or 7, which nothing divides except 1 and the number itself, the lamp stands at 12. If not, it stands at 28. The number 1 does not count as prime. His row began 28, 12, 12, 28, 12, 28, 12, 28, 28, 28. It looks like the work of a man with hiccups, but it leaves no doubt about any lamp, and a sequence needs nothing more.

::: {.verse}
**The Lamplighter's Round**

| One lamp a night, and never two,
| Is what I do, and all I do.
| Just name a number, and I'll state
| How far from shore that lamp must wait.
|
| "And which is last?" the strangers say.
| I fill my can and walk away,
| For when I've lit the lamp called last,
| Tomorrow comes, and that is past.
:::

## Two arms, two lights

Behind the inn the river splits into two arms. Oliver stood on the landing stage and looked up the north arm, and he saw two lights, one at 12 metres and one at 28. He looked up the south arm and saw two lights, one at 12 metres and one at 28. The posts stood so well in line that each lamp hid all those behind it. He bet his second breakfast that the two arms were the same.

![Figure 3. From the landing stage the two arms show the same two lights. The charts below give one point for each lamp, and there the arms are different.](figs/03-en.svg)

He was wrong, and the charts say why. A chart puts the number of the lamp on the flat axis and its place on the upright one, so it keeps the order. In the north arm the lamps jump from side to side for ever:

$$b_n=20+8\cdot(-1)^n,\qquad\text{which is }12,\,28,\,12,\,28,\,\ldots$$

because $(-1)^n$ is $-1$ for odd $n$ and $1$ for even $n$. In the south arm only lamp 1 stands at 12, and each later one stands at 28.

| Lamp | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| North arm | 12 | 28 | 12 | 28 | 12 | 28 |
| South arm | 12 | 28 | 28 | 28 | 28 | 28 |

Both arms use the same two places, 12 and 28, but they are two different sequences. In the south arm Palsev can tie the wheel after the first lamp and make tea. In the north arm she must turn the wheel at every lamp, and she will never drink tea again. If one only collects the places, the order is lost, and a pilot needs the order.

## The lamps in the plum tree

Lamps 1, 2 and 3 of the new channel had a further problem: they were not there. The cook had been asked to hang them, and he had hung them in his plum tree, 3 metres from the bank on the dry side, where he had more use for them.

![Figure 4. Three lamps have moved into the plum tree. From lamp 4 on the row is the same as before, and so it goes to the same place.](figs/04-en.svg)

Oliver wanted to wait until they were moved. Palsev did not. From lamp 4 on each post was right, and most of the river lies behind lamp 4. What follows from some lamp on is called a **tail** of the sequence, and the question where a row goes is a question about its tails alone. If three lamps are wrong, or three hundred, there is still a lamp after the last wrong one, and behind it comes all the rest, which has no end.

So no single lamp can answer the pilot's question, and the first million lamps cannot answer it either. In the afternoon the cook carried his three lamps back to their posts, and he looked at the plum tree with regret.

## How the boat came into the kitchen

So what does answer it? Oliver looked at the first table again, and he had it. The numbers go down: 40, 30, 26.7, 25, 24. Each lamp is nearer to the bank of the inn than the lamp before. "They come nearer and nearer to the inn," he said, "so the channel goes to the inn."

The landlady stopped with the teapot in the air. Those, she said, had been the words of the pilot before the last one. In his time there had been another row of lamps, now long gone, and they too had come nearer to the inn one by one. He had said his words through the kitchen wall.

![Figure 5. The earlier pilot and the old row of lamps. Each lamp was nearer to the inn than the one before, so he steered there.](figs/05-en.svg)

The words are true, and we can check them on the new row. Lamp 1 is 40 metres away from the inn, lamp 2 is 30, lamp 3 is 26.7, and it goes on like this, because $\frac{20}{n}$ gets smaller each time. The trouble is that the same is true for many other places. Alice counted the distance from each lamp to three marks: to 20, in the middle of the river, to 15, and to 0, the bank of the inn.

| Lamp | 1 | 2 | 4 | 10 | 100 |
|---|---|---|---|---|---|
| Distance to 20 | 20 | 10 | 5 | 2 | 0.2 |
| Distance to 15 | 25 | 15 | 10 | 7 | 5.2 |
| Distance to 0 | 40 | 30 | 25 | 22 | 20.2 |

All three rows go down. The lamps come nearer and nearer to 20, to 15, to the inn, and to the henhouse behind the inn as well. If "nearer and nearer" were enough, the channel would go to all these places at once.

But the rows go down in different ways. Since $20+\frac{20}{n}$ is always more than 20, no lamp is ever less than 20 metres from the inn, and no lamp is ever less than 5 metres from the mark 15. There the distances shrink and get stuck. Only the row for 20 looks as if it could become as small as we like, and the next tale shows how to be sure.

![Figure 6. The place of each lamp, and the way to three marks. The lamps come nearer to all three, and only at 20 is there no gap that stays.](figs/06-en.svg)

::: {.verse}
**The Pilot Who Was Right**

| Each lamp was nearer to the inn.
| He saw it with a pilot's grin.
| The soup was hot, the wall was thin,
| And with the porridge he came in.
|
| "But they come nearer!" "True," said she,
| "And nearer to my henhouse. See?
| A thing may near you every day
| And still stay twenty steps away."
:::

## The road so far

![Figure 7. From one lamp to the question where the whole row goes.](figs/07-en.svg)

A sequence is a rule with an answer for each number 1, 2, 3, .... The answer may come from a formula, from the term before, or from a description. The order belongs to it, the first terms do not matter for the place where it goes, and "each time nearer" does not name that place.

Palsev knocked out her empty pipe on the curtain rail. "Nearer isn't enough," she said. "I want to know how near." On the wall beside her hung an old card in a frame, and on the card was a bet about this. Can a word like "near" be made so exact that one can bet on it?

## The mathematical secret

> A **sequence** of real numbers is a rule that gives a real number $a_n$ to each whole number $n\ge1$. The number $a_n$ is the **term** with **index** $n$. The whole sequence is written $(a_n)$.
>
> Two sequences are equal when $a_n=b_n$ for each $n$. It is not enough that the same values occur.
>
> A **recursion** gives the first term, and a rule that makes $a_{n+1}$ from $a_n$. It defines exactly one sequence.
>
> The **tail** from $N$ on is $a_N,\ a_{N+1},\ a_{N+2},\ \ldots$

A **real number** is any number on the number line, for example $3$, $-2$, $26.7$ or $\sqrt2$. The recursion defines one sequence and no other, because the first term fixes the second, the second fixes the third, and so on.

How to read the signs: $n\ge1$ says "$n$ is at least 1". The small number below the line is the number of the lamp, and it is not multiplied by anything. So $a_{n+1}$ is the lamp after lamp $n$, while $a_n+1$ is a place one metre beside lamp $n$. The second lamplighter writes her rule as

$$a_1=36,\qquad a_{n+1}=\tfrac12a_n+10.$$

School has a word for a rule that turns one number into another: a **function**. A sequence is a function in which only the numbers 1, 2, 3, ... may go in, and the charts in Figure 3 are its graphs. They have separate points and no line, because there is no lamp $2\frac12$.

One word of this tale has no exact meaning yet: "goes". The box does not use it. The next tale gives it one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sequence | A number goes in, a lamp comes out | Speak about endlessly many places with one rule |
| $a_n$ and $(a_n)$ | One lamp, and the whole channel | Say which of the two we mean |
| Recursion | Each lamp is measured from the lamp before | Describe growth and repetition step by step |
| Chart of a sequence | Two arms with the same lights and other charts | See the order, which a set of places has lost |
| Tail | The row behind the plum tree | Forget a bad beginning |
| "Nearer and nearer" | A boat in a kitchen | Remember that these words are not enough |

## Think about it

1. The second lamplighter starts at 20 and not at 36, with the same rule. What does her row look like, and why?
2. A row begins with 1, 2, 4. What is the next term?
3. Can each lamp be nearer to the mark 20 than the one before, although the row does not go to 20?

::: {.answers}
**Answers.** 1. Half of 20 is 10, and 10 more is 20. So each lamp stands at 20. The rule leaves this one place where it is, and that is a hint about where her other rows go. 2. Nobody can know. The rule may be "double it", and then the next term is 8. It may be "add 1, then 2, then 3", and then it is 7. Three terms do not decide a rule, and neither do three hundred. 3. Yes. Take lamps at $25+\frac1n$. Each is nearer to 20 than the one before, but no lamp is nearer than 5 metres.
:::

## History notes

**The man who collected sequences.** In 1964 Neil Sloane was a graduate student at Cornell University. In his work he met the numbers 1, 8, 78, 944 and looked for a formula for the $n$th term. The library had books with many similar rows, but this one was missing. So he began to write sequences on file cards, sorted by their first numbers. The cards became a book with 2,372 sequences in 1973, and a second one with 5,487 in 1995. By the early 1990s the letters with new sequences filled more than a cubic metre. Today the collection is on the web, and one can type in the first terms and see which known rows begin like that.

*Source: "Welcome to The On-Line Encyclopedia of Integer Sequences", section "Brief History", oeis.org.*

**Heron looks only at the term before.** Heron of Alexandria wanted the square root of 720. He began with 27, because $27^2=729$ is near. He divided 720 by 27, which is $26\frac23$, added 27 and took half: $26\frac56$. The square of this number is $720\frac1{36}$. If that is not good enough, he wrote, do the same again with the new number. This is a recursion. The method is far older than Heron: the Babylonians knew it about two thousand years before him.

*Source: J. J. O'Connor and E. F. Robertson, "Heron of Alexandria", MacTutor History of Mathematics Archive, University of St Andrews.*
