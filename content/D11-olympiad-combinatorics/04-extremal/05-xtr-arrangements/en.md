---
title: Red Hooks, Blue Hooks
form: 2
quote: "A knot is a piece of string that could not make up its mind."
by: "The sailor, with both hands full"
---

Three of the hammocks were to be tied between the hooks on the wall behind the mast. The fourth had been taken by Euclid, who sleeps in hammocks only if they lie on the floor. First they tried it with string, because string does not fall on anybody.

The wall is covered with square boards, one step wide and one step high, although nobody except the sailor has ever taken a step on it. Three hooks are red and have the numbers $1$, $2$, $3$. Three are blue and have the letters A, B, C. No three of the six hooks are in one line. The rule is short. **Each red hook gets one string to a blue hook, each blue hook gets one string, and all strings are straight and tight.**

Oliver had joined them without much thought, $1$ with A, $2$ with B and $3$ with C.

![Figure 1. The six hooks and Oliver's first way. The strings from 2 and 3 cross.](figs/01-en.svg)

"Somebody will have a foot in his ear," said the Professor.

So no two strings may cross. Hook $1$ has three blue hooks to choose from, then two are left for hook $2$ and one for hook $3$. These are $3\cdot2\cdot1=6$ ways. Is there one among them without a crossing? You can copy the picture and try. But do not try all six, for a wall with ten hooks of each colour has $10\cdot9\cdot\ldots\cdot1=3\,628\,800$ ways, and we would like to know it for this wall too, wherever the hooks are.

## One crossing less, one crossing more

Oliver did what everybody does. Where two strings cross, he let the two red hooks exchange their blue ones. The strings of $2$ and $3$ cross, so $2$ gets C and $3$ gets B. This crossing is gone. The old strings were the two diagonals of a figure with four corners, and the new ones are two opposite sides of it.

But now the string from $3$ to B runs right across the wall, and it crosses the string from $1$ to A. Before, there was one crossing, and now there is one crossing. He exchanged again, $1$ gets B and $3$ gets A, and this time no strings crossed.

![Figure 2. Oliver's two repairs. The first one takes one crossing away and makes another one.](figs/02-en.svg)

Was it luck? We would like to say that each repair makes one crossing fewer, and so the crossings must run out. But the middle picture shows that this is false. And with four hooks of each colour a repair can even make two crossings out of one. We shall meet such a wall in the workshop. So the number of crossings proves nothing here. It can go down, stay or go up.

## The piece of string that was left over

Alice had been holding the ball of string, and so she had noticed something else. At each repair she got a piece back. She wrote down the whole length for all six ways. The string from $2$ to A, for example, is $4$ steps long, and the one from $1$ to A is $\sqrt{6^2+1^2}$, which is about $6.1$ steps.

| Hooks 1, 2, 3 go to | String in steps | Crossings |
|---|---:|---:|
| A, B, C | 18.2 | 1 |
| A, C, B | 16.3 | 1 |
| B, A, C | 9.4 | 0 |
| B, C, A | 10.4 | 0 |
| C, A, B | 12.9 | 0 |
| C, B, A | 15.8 | 1 |

Oliver's repairs went from $18.2$ to $16.3$ and then to $10.4$. Is that always so? Let the strings from two red hooks $R$ and $S$ to their blue hooks $P$ and $Q$ cross at the point $X$. An ant walks from $R$ along the string as far as $X$, and there it changes to the other string and goes on to $Q$. This is a way from $R$ to $Q$ with a corner in it, so the straight string from $R$ to $Q$ is shorter. A second ant goes from $S$ to $X$ and on to $P$, and the straight string from $S$ to $P$ is shorter too.

![Figure 3. The two ants walk on the crossed strings, and together they use each piece of them once. The dashed strings are shorter.](figs/03-en.svg)

Together the two ants have walked over the crossed strings exactly once. So the two new strings are together shorter than the two old ones, and the other strings have not been touched. **Each exchange at a crossing makes the whole string shorter.** But is there really a corner at $X$? If there were none, $Q$ would lie on the line through $R$ and $X$. The hook $P$ lies on this line too, so $R$, $P$ and $Q$ would be three hooks in one line. There are no such three on our wall. For $S$ it is the same.

## Ask the shortest one

Now let us not repair anything. There are only six ways, and among six lengths there is a shortest one. Take it, without asking which it is. Could two of its strings cross? Then we would exchange them and get a way with less string. But there is no way with less string than the shortest. So in the shortest way no strings cross.

That is the whole proof. It works for more than six ways too. With ten hooks of each colour there are $3\,628\,800$ lengths, and among these there is a shortest as well, because they are finitely many. If two ways are equally short, either one will do. This is the **extremal principle** for arrangements: choose a measure, take the best arrangement in this measure, and show that a fault in it could be used to make it still better.

::: {.verse}
**The Shortest Way**

| There is a shortest way to tie
|     The hooks upon the wall.
| I have not seen it yet, but I
|     Know one thing, after all:
|
| If two strings in it were to meet
|     And cross each other there,
| I'd change their ends, and, short and neat,
|     Have bits of string to spare.
|
| But shorter than the shortest way
|     No way has ever been.
| So there's no crossing, I can say,
|     In what I haven't seen.
:::

The proof says that there is such a way, and it does not say which. And it does not say that only the shortest will do. The table has three ways without a crossing, and the longest of them takes $12.9$ steps.

Oliver asked whether his repairs had been for nothing. They had not. The string gets shorter each time, so no way can come back, and there are only finitely many ways. So his repairs must end, and they end only where there is no crossing. In Chapter 3 we saw in the same way that a game must end: some number goes down with each move, and it cannot go down for ever. But Oliver stopped at $10.4$ steps, and the shortest way has $9.4$. When the repairs stop, there is no crossing left to repair, but the way need not be the shortest.

## Three coils and a ladder

The rest of the string was wound up in three coils of $1$, $2$ and $3$ kilograms, and there were three pegs beside the ladder, at the heights $1$, $2$ and $3$ metres. Each coil has to go on a peg of its own, and the sailor wanted to lift as little as possible. Lifting $3$ kilograms to $2$ metres counts as $3\cdot2=6$. Which coil hangs where?

Again there are six ways, and again we ask the best one. Suppose that in it a heavier coil hangs higher than a lighter one. Let the two change places. Then the heavier one is lifted less, and the lighter one is lifted more by the same height. For the same height the heavy coil saves more than the light one costs, so the sum falls. Take $3$ kilograms at $3$ metres and $1$ kilogram at $1$ metre. That is $9+1=10$, and after the exchange it is $3+3=6$. So in the best way no heavier coil hangs higher than a lighter one, and then only one order is left.

Here are all six ways.

| From the lowest peg up | Sum | Does an exchange save anything? |
|---|---:|---|
| 3, 2, 1 | $3+4+3=10$ | no |
| 2, 3, 1 | $2+6+3=11$ | yes, 2 and 3 |
| 3, 1, 2 | $3+2+6=11$ | yes, 1 and 2 |
| 2, 1, 3 | $2+2+9=13$ | yes, 1 and 3 |
| 1, 3, 2 | $1+6+6=13$ | yes, 1 and 3 |
| 1, 2, 3 | $1+4+9=14$ | yes, any two |

![Figure 4. The heavy coil at the top and the light one at the bottom change places. The sum falls by 4.](figs/04-en.svg)

## Where nothing is saved

The ants needed a real corner at $X$. Let two red hooks be at $0$ and $1$ on one line, and two blue ones at $2$ and $3$ on the same line. The strings from $0$ to $2$ and from $1$ to $3$ have together $2+2=4$ steps, and after the exchange they have $3+1=4$. Nothing is saved, and the strings lie on each other in both ways. Here the claim itself is false.

![Figure 5. Four hooks in one line. Both ways take 4 steps, and in both of them the strings lie on each other. They are drawn bent only so that you can see each of them.](figs/05-en.svg)

And we needed that there is a shortest way. On a wall that never ends, with endlessly many hooks of both colours and each string at least one step long, every way takes endlessly much string. Then no way has a whole length that we could write in the table, and there is no shortest one to ask. Some of these walls may still have a way without crossings, but this proof does not find it.

## The road so far

![Figure 6. A measure, the best arrangement, a fault in it, and something still better, which cannot be.](figs/06-en.svg)

Think of this idea when somebody asks whether a good arrangement exists, and when a small exchange removes a fault. Then look for a measure that gets better with each exchange. It need not be the number of faults.

They tied the strings in the shortest way, $1$ to B, $2$ to A and $3$ to C. Nobody had thought about the fact that A is straight below $2$. So one of the three hammocks hangs upright. The Professor has slept in it since then, and says that it saves him the trouble of getting up. The ball of string, with what was left on it, went to the workshop, where there are eight hooks on the wall, and a repair that makes things worse. Can you find the shortest way there, and do you know how you would notice that it is the shortest?

## The mathematical secret

> **The claim.** In the plane there are $n$ red and $n$ blue points, and no three of them are in one line. Then each red point can be joined with its own blue point by a straight piece so that no two pieces cross.
>
> **Why.** There are only $n\cdot(n-1)\cdot\ldots\cdot1$ ways. Take one with the smallest total length. If $RP$ and $SQ$ crossed at $X$, then
>
> $$RQ+SP<RX+XQ+SX+XP=RP+SQ,$$
>
> and the exchange would give a smaller total length.
>
> **Two lists of numbers.** Multiply each of the numbers $a_1\le a_2\le\ldots\le a_n$ by one of the numbers $b_1\le b_2\le\ldots\le b_n$, so that each $b$ is used exactly once, and add the products. The sum is smallest if the largest $a$ meets the smallest $b$, the second largest $a$ the second smallest $b$, and so on.

How to read the signs: $RP$ is the length of the straight piece from $R$ to $P$. The sign $<$ is strict because $X$ is not on the line from $R$ to $Q$. For the two lists, let $a<a'$ be two coils and $b<b'$ two heights. With the heavy coil high up the two products are $ab+a'b'$, and after the exchange they are $ab'+a'b$. The exchange saves $(ab+a'b')-(ab'+a'b)=(a'-a)\cdot(b'-b)$, and this is more than $0$.

## Alice's notebook

| What I do | At the hooks | At the coils |
|---|---|---|
| Choose a measure | The whole length of string | Weight times height, all added |
| Say why a best one exists | Finitely many ways | Finitely many ways |
| Look for a fault in the best one | Two strings cross | The heavier coil hangs higher |
| Make it better | Exchange the blue hooks | Exchange the pegs |
| What follows | The best one has no fault | Only one order is left |

## Think about it

1. In the table the way C, B, A has one crossing. Which two strings cross, and which way comes out of the repair? Check the lengths.
2. Four people wait for one tap. Their buckets need $1$, $2$, $3$ and $5$ minutes. In which order is the sum of all waiting times smallest, and how large is it? Each one waits until his own bucket is full.
3. Must the longest of all ways have a crossing? Look at the table first, and then at a square whose corners are red, blue, red, blue in turn.

::: {.answers}
**Answers.** 1. The strings from $1$ to C and from $2$ to B cross. The exchange gives $1$ to B, $2$ to C, $3$ to A, and the length falls from $15.8$ to $10.4$. 2. The shortest bucket goes first: $1$, $2$, $3$, $5$. The times are $1$, $3$, $6$ and $11$, together $21$. The first bucket is counted four times, the next three times, then twice, then once, and so the largest number of times must meet the smallest bucket. 3. No. In the table the longest way, with $18.2$ steps, has one. But on the square there are only two ways, and each of them consists of two opposite sides. So no way has a crossing, and the longest has none either. The proof looks at the shortest way because an exchange at a crossing saves string. It says nothing about the longest.
:::

## History notes

**A pile of sand.** In 1781 Gaspard Monge asked how to carry a pile of sand into a hole so that the work is as small as possible. For each grain somebody has to decide where it goes, and in the best plan the ways of all grains together are shortest. It is the question of the hooks, with a grain of sand for each red hook and its place in the hole for the blue one. In 2002 Luigi Ambrosio told the International Congress of Mathematicians about the progress on Monge's problem. His report, too, uses that in the plane the straight ways of a best plan do not cross.

*Source: L. Ambrosio, "Optimal Transport Maps in Monge-Kantorovich Problem", Proceedings of the International Congress of Mathematicians 2002, volume III, arXiv:math/0304389, opened on 1 January 2027.*
