---
title: How Long until the Garden?
form: 2
quote: "The guest comes on average at seven. So one half of him is there at six, and the other at eight."
by: "The cook, setting the table"
---

The teacher did not sit down. She had counted 112 steps and wanted to be home before the gong. "I need a number of days. We shall come each morning at seven, starting tomorrow, and on the first morning with a print in the garden we'll have our breakfast beside it. How many mornings do I tell the baker?" she asked.

This was Thursday evening. In the morning the print had been at the kite loft.

![Figure 1. The tiger is at the kite loft. How many nights go by until it is in the garden?](figs/01-en.svg)

Oliver said that nobody could know that. It might be there tomorrow, and it might take three weeks.

"The baker does not bake for people who say so," said the teacher.

What one can give her is a mean, as in Chapter 4: if very many teachers waited, each from an evening like this one, how many mornings would a teacher come on average? Make a guess. From the kite loft the tiger goes to the garden with $\frac13$, and it finds the same $\frac13$ at each other place on the ring.

## All the waits, one by one

Oliver began at the beginning. The wait is one night with the chance $\frac13$. It is two nights if the first night leads elsewhere and the second one to the garden, so $\frac23\cdot\frac13$. For three nights two of them must fail:

| Nights until the garden | 1 | 2 | 3 | 4 |
|---|:---:|:---:|:---:|:---:|
| chance | 1/3 | 2/9 | 4/27 | 8/81 |
| nights times chance | 1/3 | 4/9 | 4/9 | 32/81 |

And so on. For the mean one must add up the last row, and it has no end. Oliver had filled one side of paper and was looking for a second one. Chapter 5 has a trick for such sums. But Alice had stopped at the first column.

"Let one night go by, only one," she said. And where are we then?

## Only the first step

With $\frac13$ the tiger is in the garden, and all is over. With $\frac23$ it is at another place on the ring. Then the teacher has come once for nothing, and she stands there just as she stood before. For the walk starts afresh from where it is, and from each place on the ring the chance of the garden is again $\frac13$. So from that morning on she has, on average, as long to wait as she had at the start.

Call this mean wait $k$. One night goes by in any case. And with the chance $\frac23$ the same wait $k$ comes on top:

$$k=1+\tfrac23\,k$$

"That is no answer. You are saying what $k$ is by means of $k$," said Oliver.

![Figure 2. After one night the wait is over, or it is as long as before.](figs/02-en.svg)

But it is an equation, and we are allowed to solve it. On the right there are two thirds of $k$. Take them away on both sides. Then one third of $k$ is left, and it is $1$. So $k=3$.

Three nights! There is one gap to close. If the mean were infinite, one could not take two thirds of it away like this. So count the nights in another way, each one with the chance that it is needed. The first night is needed in any case, the second one with $\frac23$, the third one with $\frac23\cdot\frac23$. The mean is $1+\frac23+\frac49+\frac8{27}+\dots$ How much is missing from $3$? After one term $2$, after two terms $\frac43$, after three $\frac89$, each time two thirds of the gap before. So the sum never gets past $3$, and the mean is not infinite.

Murloda preferred to ask the book. There were 730 mornings in it with a print outside the garden and a later one in it. For each of them they counted the nights up to the next garden. The mean was $2.99$ nights. The longest wait had been 19.

![Figure 3. The chance of each length of the wait. The highest bar stands at 1 night. The dashed line marks the mean, 3 nights.](figs/03-en.svg)

"And how long will it take from one breakfast to the next one?" asked the teacher, who was thinking of the other classes. From the garden the first step is different. One night goes by. With $\frac12$ the tiger is still in the garden, and with $\frac12$ it is on the ring, where three nights more are needed on average:

$$1+\tfrac12\cdot0+\tfrac12\cdot3=\tfrac52$$

Two and a half nights. In the book it was $2.55$.

The teacher wrote down "three", and she ordered bread for three mornings.

## How many pieces of cake?

On Friday the print was at the tea house. The nineteen children looked at the empty garden and went to their lessons. But at the foot of the stairs the 36 children of two older classes were waiting, and Oliver had his board. It was the first one, without the arrow for small children. Each child was allowed one game, from the gate to the end, and for those who got to the cake there should be a piece of cake. How many pieces?

You remember the rules. From the gate a coin leads to the stairs or into the pond. On the stairs the die says: back to the gate, stay, or cake, with $\frac13$ each. From the pond one gets into the boat, and from the boat a coin leads to the pond or nowhere.

Now it is not a time that they want to know, it is a chance: how likely is it that one ever gets to the cake? Alice wrote a letter for the chance from each field: $g$ from the gate, $s$ from the stairs, $w$ from the water of the pond and $b$ from the boat. Again she let only one step go by.

| Field | After one step | Equation |
|---|---|---|
| gate | stairs or pond | $g=\frac12s+\frac12w$ |
| stairs | gate, stairs or cake | $s=\frac13g+\frac13s+\frac13$ |
| pond | boat | $w=b$ |
| boat | pond or boat | $b=\frac12w+\frac12b$ |

The last term of the second line is $\frac13\cdot1$, because somebody at the cake has got there for sure.

"From the pond nobody gets to the cake," said Oliver, who knew it better than anyone. So $w=0$ and $b=0$, and the first line says $g=\frac12s$. Put this into the second line: a third of $g$ is $\frac16s$, so

$$s=\tfrac16s+\tfrac13s+\tfrac13=\tfrac12s+\tfrac13.$$

Take half of $s$ away on both sides, and the other half is $\frac13$. That gives $s=\frac23$ and $g=\frac13$.

A child at the gate gets to the cake with the chance $\frac13$. For 36 children this makes 12 pieces on average. Oliver cut the cake into 14, to be on the safe side.

![Figure 4. The chance to get to the cake, written on each field.](figs/04-en.svg)

## A second answer, and a third

It was one of the older children who found the trouble. He had looked only at the equations and not at the board. "For the water you can put in what you like. $w$ equal to $b$, that's all they ask for," he said, and he took $1$ for both.

And he was right. Here are three answers, and each one satisfies all four equations:

| If $w$ and $b$ are | stairs | gate | pieces for 36 children |
|---|:---:|:---:|:---:|
| 0 | 2/3 | 1/3 | 12 |
| 1/2 | 5/6 | 2/3 | 24 |
| 1 | 1 | 1 | 36 |

According to the last line everybody gets cake, also from the bottom of the pond.

The equations only say how the numbers of neighbours fit together. They do not notice that somebody can go round and round in the water for ever. So one has to know which answer to take. It is the first line, the smallest one: each of its numbers is at most as large as the number for the same field in any other answer, if no negative numbers are allowed.

You can see why if you ask for the chance to be at the cake after at most $0$, $1$, $2$ steps. With $0$ steps it is $0$ on all four fields. After that the right sides of the equations give each column from the one before it. For 2 steps, for instance, the stairs get $\frac13\cdot0+\frac13\cdot\frac13+\frac13=\frac49$.

| At most so many steps | 0 | 1 | 2 | 3 | for ever |
|---|:---:|:---:|:---:|:---:|:---:|
| gate | 0 | 0 | 1/6 | 2/9 | 1/3 |
| stairs | 0 | 1/3 | 4/9 | 29/54 | 2/3 |
| pond, boat | 0 | 0 | 0 | 0 | 0 |

Now hold any answer next to it, the one with $1$ everywhere, for instance. The column of $0$ steps lies below it. The next column comes from the same sums with smaller numbers put in, so nothing larger can come out, and it lies below as well. So do all the columns after it, and so does the number they grow towards, which is the chance to get there at all. This chance fits the equations, because one step followed by any number of steps is again any number of steps. So it is an answer, and no other one is smaller.

At noon eleven children had cake, and 25 had wet feet, at least on paper. Oliver ate the three pieces that were left.

::: {.verse}
**The First Step**

| Why add up every single wait
|     Till summer turns to snow?
| Let one night pass. Then at the gate
|     Look once, and you will know.
|
| The print is there: the wait was one.
|     No print? Then at the door
| You stand as when you had begun
|     And wait as long once more.
:::

## The road so far

![Figure 5. Above, the way to a mean time. Below, the way to a chance.](figs/05-en.svg)

On Saturday the print was at the ferry. The carter had left the four benches in the garden, since he saw no sense in taking them home each day. It had rained a little, the soil was good, and the benches had started to grow. One of them already had two leaves.

On Sunday morning, at the third attempt, the fog drew its breath, and Murloda waved with both arms. The print was in the garden, between the second bench and the third. The children stood around it in a circle and spoke quietly. It was as large as a plate.

"Three, exactly as you told me. I had no idea that mathematics was so precise," said the teacher to Alice.

![Figure 6. Sunday morning in the garden.](figs/06-en.svg)

Alice went red. She explained that they had only been lucky. The chance that it takes exactly three nights is $\frac4{27}$, which is about $0.15$, and after ten nights they would still have been waiting with the chance $\left(\frac23\right)^{10}\approx0.017$. A mean is not a promise. The teacher listened to all this kindly and asked for the number for next week.

::: {.verse}
**Growing Benches**

| We brought our bread on Friday morn.
|     No print, so off to class.
| On Saturday two leaves were born
|     On benches in the grass.
|
| On Sunday there it was at last,
|     As round as any plate.
| The bench had grown a leafy mast,
|     And there we sat and ate.
:::

When the lamps were lit on Sunday evening, a moth was flying along the street below the tower. It flew from one lamp to the next one, and back, and on again. The small girl held her brother's hand and wanted to know if it would come back to their lamp.

On the board one arrives somewhere in the end. But this street led out of the town, along the river and on, and nobody there had ever seen its last lamp. What if a street has no end?

## The mathematical secret

> Let $A$ be a set of places. For a start at $i$, let $h_i$ be the chance that the chain ever gets to $A$, and let $k_i$ be the mean number of steps until it is there.
>
> **First steps for the chance:** $h_i=1$ for $i$ in $A$, and for all other places
>
> $$h_i=\sum_jP(i,j)\,h_j.$$
>
> The numbers $h_i$ are the smallest solution without negative numbers: no $h_i$ is larger than the number for $i$ in another such solution.
>
> **First steps for the time:** $k_i=0$ for $i$ in $A$, and for all other places
>
> $$k_i=1+\sum_jP(i,j)\,k_j.$$
>
> Here too the smallest solution without negative numbers is the right one. The value $\infty$ is allowed.

How to read the signs: the small letter $i$ in $h_i$ and $k_i$ is the place where one starts. $\sum_j$ adds over all places $j$ to which the first step can lead. In the tale $A$ was the garden for the time, and the cake for the chance. The moment of the first arrival in $A$ is called the **hitting time**.

The time $k_i$ is infinite if the chain may miss $A$ altogether, for then one waits for ever with a chance that is not $0$. From the gate of Oliver's board the mean time to the cake is infinite in this sense. The reason for "the smallest" was in the tale for the chance. For the time it goes the same way, and the handbook has it as an exercise.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| First step | Let one night go by | Turn an endless sum into an equation |
| The same unknown on both sides | "As long to wait as before" | A mean time |
| One letter for each place | Oliver's board with $g$, $s$, $w$, $b$ | A chance to get there |
| The smallest solution | Cake from the bottom of the pond | Choose among several answers |
| Return time | From one breakfast to the next, 5/2 nights | It comes back in tale 12.6 |

## Think about it

1. You throw a fair coin until it shows heads for the first time. How many throws are needed on average? Use only the first throw.
2. Now you throw until two heads come one after the other. Let $a$ be the mean number of throws from the start, and $b$ the mean number if the last throw was heads. Write two equations and solve them.
3. Why does the reasoning for the wait at the kite loft also hold at the ferry, although the ferry has other neighbours?

::: {.answers}
**Answers.** 1. One throw goes by, and with $\frac12$ everything starts again: $k=1+\frac12k$, so $k=2$. 2. From the start, heads leads to the second case, and tails back to the start: $a=1+\frac12b+\frac12a$. In the second case heads ends the game, and tails leads to the start: $b=1+\frac12a$. The first equation gives $a=2+b$. So $b=1+1+\frac12b$, which gives $b=4$ and $a=6$. 3. Because only one thing counts: each night the tiger goes to the garden with $\frac13$, and otherwise the tiger is at some place on the ring, where the same holds. Which place that is makes no difference for the wait.
:::

## History notes

**The first printed work.** In 1655 the Dutchman Christiaan Huygens heard in Paris about the letters that Pascal and Fermat had exchanged on games of chance. Back in Holland he wrote a small work on the subject, "De Ratiociniis in Ludo Aleae", and nothing on probability had been printed before it. He also solved a problem about two players who win counters from each other until one of them has none. Today it is called the gambler's ruin.

*Source: MacTutor, "Christiaan Huygens". E. Shoesmith, "Huygens' solution to the gambler's ruin problem", Historia Mathematica 13 (1986).*

**A board game for mathematicians.** In 1993 three mathematicians published an article in The Mathematical Gazette with the title "How long is a game of snakes and ladders?" That game is a Markov chain too. The next field depends only on the field where one stands and on the die. Its last field is absorbing.

*Source: S. C. Althoen, L. King and K. Schilling, The Mathematical Gazette 77 (1993), 71-76.*
