---
title: The Form at the Customs House
form: 2
quote: "Elephants may pass. Surprises must be declared."
by: "Sign above the counter of the customs house"
---

The customs officer of the town in the fog would let an elephant through, if it was written on the list. Two had gone through already, both very quiet. What he would not let through was a surprise, for in all his years at the counter nobody had ever managed to fill in the form for one.

Alice and Oliver stood before him with three suitcases. Behind the window lay the fog. On the wall hung the timetable: "The train arrives at 4.10, probably." Beside the last word stood a small number. In this town people put a number beside a doubt, as other people put a price beside a cheese. Nobody is offended by a doubt here. But anybody who is sure of a thing and cannot say why is asked to wait outside.

In Oliver's pocket the officer found two dice, a red one and a white one. He rolled the red one over the counter, watched it stop, and frowned. Then he gave Oliver a form. Its first line asked: *What can happen when you throw this?* Oliver thought for a long time. Then he wrote *Something*, signed his name, and picked up his suitcase.

He put it down again. The form was going to take a while.

## A list that leaves nothing out

The officer had one test for such a list. The die is thrown and comes to rest. Now somebody reads the list aloud, line by line, and each line that has come true raises its hand. There must be one hand, and only one. Oliver needed four attempts.

| What Oliver wrote for the red die | What the officer found |
|---|---|
| Something | One hand goes up, always the same one. The list passes, but no question can be answered with it |
| 1, 2, 3, 4, 5 | The die shows a 6, and no hand goes up |
| 1, 2, 3, 4, 5, 6, an even number | The die shows a 6, and two hands go up |
| 1, 2, 3, 4, 5, 6 | One hand each time. Stamped |

The second list was not dishonest. Oliver had simply never been lucky enough to think of the 6.

![Figure 1. The die shows a 6. On a good list exactly one line raises its hand.](figs/01-en.svg)

One throw is called an **experiment**, even if nobody wears a white coat for it. Each line of a good list is an **outcome**. And the whole list, on which exactly one line comes true each time, is the **sample space**.

## Eleven lines and a bet

Then the officer wanted a form for both dice together. Oliver had learned his lesson. He would write down the sum of the two numbers, for that is what everybody looks at. The smallest sum is $2$ and the largest is $12$, so his list had eleven lines, and exactly one of them comes true at each throw. It got its stamp.

Beside each line there was a box for a number. In this town all that can happen weighs $1$ together, and each line gets a share of this weight. The share is the chance of the line, or its **probability**. Oliver had eleven lines, so he divided fairly and wrote $\tfrac1{11}$ in each box.

The officer looked at the boxes and offered him a bet. They would throw both dice until a sum of $2$ came or a sum of $7$. With a $2$ the officer would wash the cups of the customs house, and with a $7$ Oliver would do it. By Oliver's own numbers nothing could be fairer.

Oliver washed the cups. There were fourteen. One lost bet proves nothing, because in the fairest bet somebody has to stand at the sink. But Alice, who was drying, thought about the colours of the dice.

To make a $2$, the red die must show $1$ and the white die must show $1$. There is no other way. To make a $3$ there are two ways: red $1$ and white $2$, or red $2$ and white $1$. They look different on the table, and only the sum cannot tell them apart. When Oliver added the two numbers, he had thrown something away without noticing it.

![Figure 2. A sum of 2 has one way to happen. A sum of 3 has two.](figs/02-en.svg)

## The map with thirty-six cells

So Alice took a new form and drew a map on it. It had a row for each number of the red die and a column for each number of the white die. Each cell is one way for the two dice to lie, and she wrote it as a pair, with red first. The cell $(1,2)$ and the cell $(2,1)$ are neighbours across a corner, and they are not the same. There are $6\cdot6=36$ cells.

How heavy is each? Here one must give a reason. A good die has no favourite face, and the red die does not know what the white one is doing. So no cell has a claim to more weight than any other, and each of them gets $\tfrac1{36}$. This is an assumption about the dice, and Alice wrote it at the bottom of the form in clear letters: *both dice good, neither listens to the other.* With other dice the map would be the same, and the weights would not.

![Figure 3. The map of the two dice. The small number in each cell is the sum. All cells with a 7 lie on one slanted line.](figs/03-en.svg)

Now it was easy to see who washes up. On the slanted line of the sevens lie six cells: $(1,6)$, $(2,5)$, $(3,4)$, $(4,3)$, $(5,2)$ and $(6,1)$. The $2$ has one lonely cell in the corner. Seven cells can end the bet, and six of them are bad for Oliver.

![Figure 4. The number of cells for each sum. Together they are 36.](figs/04-en.svg)

Was Oliver's list wrong? One hand goes up at each throw, so it kept its stamp. The weights were wrong. If he writes $\tfrac1{36}$ beside the $2$, $\tfrac2{36}$ beside the $3$ and so on, each time the number of cells in Figure 4, then his eleven lines describe the same two dice correctly. But a short list has forgotten things. Ask Oliver's list how often the red die shows a six, and it looks at the ceiling, because the colours went overboard on the first day. So the choice of the list belongs to the thinking. It must be fine enough for the questions that will come. Whoever makes the weights equal has to give a reason for that as well.

While the cups dried, Alice hung a notice over the counter:

::: {.verse}
**How to Fill in the Form**

| Write down whatever may occur,
|     And see that nothing's missed.
| A thing that can, but isn't there,
|     Will happen off the list.
|
| Write nothing twice in other words,
|     For when the dice lie still
| One line, and only one, must say
|     "That's me!" And one line will.
|
| Then weigh each line, and mind this rule
|     Before you sign your name:
| It takes good reasons, not long lists,
|     To weigh them all the same.
:::

## What one may ask

The second page of the form was for questions. The officer collected them. A question for this page had to be a sentence which is either true or false as soon as the dice lie still, for example "The sum is seven."

Take a pencil and go over the map with such a sentence. Wherever it is true, colour the cell. When you have finished, the coloured cells know everything that the sentence knows. You may throw the sentence away and keep the cells. Such a set of outcomes is an **event**, and it happens when the outcome of the throw is one of its cells. The weight of an event is the sum of the weights of its cells.

| The sentence | Its cells | How many | Its chance |
|---|---|---:|---:|
| The sum is 7 | The slanted line | 6 | 6/36 |
| Red shows a 6 | The bottom row | 6 | 6/36 |
| No die shows more than 3 | A square of 3 by 3 | 9 | 9/36 |
| The sum is at least 2 | The whole map | 36 | 1 |
| The sum is 1 | No cell at all | 0 | 0 |

The last two are allowed as well. The whole map always happens, and it is the **sure event**. The set without any cell never happens, and it is the **impossible event**.

Because all cells weigh the same here, one only has to count them and divide by $36$. On a map with unequal weights the counting is worth nothing, and one must add the weights themselves.

And what does a chance of $\tfrac6{36}$ say about real throws? If one throws the two dice very often, a seven comes in about one sixth of the throws, so about $1000$ times in $6000$. Why a long row keeps to the chance is the subject of Chapter 10, and until then we take it on trust. In a short row nothing is promised. The next six throws may bring no seven, or three.

One more thing had to be put right. "The sum is two" has a single cell, and Oliver wanted to write that the outcome and the event were the same. But the cell $(1,1)$ is a way for the dice to lie, and the event is a set that holds this cell and no other, as a box with one egg in it is not an egg.

## And, or, not

In a town of doubts people like to combine their questions, and for this they need only three small words. Alice coloured "the sum is seven" blue and "red shows a six" orange, both on the same map.

![Figure 5. Two events on one map. They share the cell (6,1).](figs/05-en.svg)

The word *and* asks for the cells with both colours. There is one, $(6,1)$, so the chance is $\tfrac1{36}$.

The word *or* asks for the cells with at least one colour. On this form it always includes "both". Oliver added $6+6$ and wrote $12$. Alice counted with her finger and found $11$. The cell $(6,1)$ stands in the row and on the line, and Oliver had taken it twice. So one adds, and then takes the shared part away once: $6+6-1=11$.

The word *not* asks for the rest of the map. The sum is not seven in $36-6=30$ cells.

![Figure 6. And is the overlap, or is everything that has a colour, not is the rest. Two events without a common cell may simply be added.](figs/06-en.svg)

Sometimes two events have no cell in common. A sum of $7$ and a sum of $4$ cannot both happen at one throw. Such events are **disjoint**, and only for them may one add without a second look: $6+3=9$ cells for "seven or four". And sometimes one event lies wholly inside another. Whenever the sum is twelve, red shows a six, so the cell of the first is a cell of the second. The larger event has all the cells of the smaller one and some more, and no cell weighs less than $0$. So the smaller event never has the greater chance: here it is $\tfrac1{36}$ against $\tfrac6{36}$.

## The road so far

![Figure 7. From a thing that nobody knows to a number beside it.](figs/07-en.svg)

The form got its last stamp. The officer blew on it, and he seemed almost cheerful. In the door stood the porter of the hotel, who had come for the suitcases. He was holding a coin. The rule of the house, he explained, was that he throws it until it shows a head, and then he carries. The officer sighed and pushed an empty form across the counter.

What can happen? The porter wrote $1$, for a head at the first throw. Under it he wrote $2$, then $3$, then $4$. After a while he asked for more paper. How many lines does this form need?

## The mathematical secret

> The **sample space** $\Omega$ is the set of all outcomes. Each run of the experiment gives exactly one outcome $\omega\in\Omega$.
>
> An **event** $A$ is a set of outcomes, $A\subseteq\Omega$. It happens if the outcome $\omega$ lies in $A$.
>
> **Small words:** "$A$ and $B$" is $A\cap B$, "$A$ or $B$" is $A\cup B$, "not $A$" is $A^{\mathsf c}$. The impossible event is $\varnothing$, the sure event is $\Omega$, and $A,B$ are disjoint if $A\cap B=\varnothing$.
>
> **Finite model:** each outcome $\omega$ has a weight $p_\omega\ge0$, all weights have the sum $1$, and
>
> $$\mathbb P(A)=\sum_{\omega\in A}p_\omega .$$
>
> If all outcomes weigh the same, then $\mathbb P(A)=\dfrac{|A|}{|\Omega|}$.

How to read the signs: $\Omega$ is a Greek letter, a large omega, and $\omega$ is the small one. The sign $\in$ says "is one of", and $\subseteq$ says "lies inside". One reads $\mathbb P(A)$ as "the chance of $A$". The sign $\sum$ says that one adds: here the weight $p_\omega$ of each outcome $\omega$ that lies in $A$. If $A$ is "the sum is three", its outcomes are $(1,2)$ and $(2,1)$, and $\mathbb P(A)=\tfrac1{36}+\tfrac1{36}$. A sum without any term is $0$. The bars in $|A|$ mean the number of outcomes in $A$. Here $\Omega$ was the map of $36$ cells, and one $\omega$ was a cell such as $(6,1)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sample space | One hand goes up, and only one | Say what can happen before you say how likely it is |
| Weights | Eleven lines are not eleven equal shares | Turn a list into chances |
| Event | Coloured cells instead of a sentence | Make a question into something one can count |
| And, or, not | Overlap, all that is coloured, the rest | Build large questions from small ones |
| Disjoint | A seven and a four never at one throw | Know when one may simply add |

## Think about it

1. Oliver loses the paint of the red die, so both dice are white now. Does a sum of $3$ become less likely?
2. Colour the event "the larger of the two numbers is exactly $3$". If both are $3$, that counts as well. How many cells has it?
3. A letter can arrive today, tomorrow or never. Is this a good list? May one write $\tfrac13$ beside each line?

::: {.answers}
**Answers.** 1. No. The two dice still are two things, and a $1$ on the left with a $2$ on the right is another way to lie than a $2$ on the left with a $1$ on the right. Only our eyes have more trouble. It stays at $2$ cells of $36$. 2. Five: $(3,1)$, $(3,2)$, $(3,3)$, $(2,3)$ and $(1,3)$. The square with at most $3$ has nine cells, and the square with at most $2$ has four, and $9-4=5$. 3. The list is not complete. The letter can also come on the day after tomorrow. With a fourth line, "later", it is good. The number of lines gives no reason for equal weights, neither for $\tfrac13$ nor for $\tfrac14$.
:::

## History notes

**Six ways each, and still not alike.** Italian dice players threw three dice, and long experience told them that a sum of $10$ is a little better than a sum of $9$. Each of the two sums can be put together from six triples of numbers, for example $9=1+2+6$ and $10=1+3+6$. Somebody asked Galileo Galilei about it, and he wrote a short paper. He counted the throws of three separate dice, $216$ in all. The triple $3,3,3$ can fall in only one way, two equal numbers and another one in three ways, and three different numbers in six ways. So $9$ comes in $25$ throws and $10$ in $27$.

*Source: Galileo Galilei, "Sopra le scoperte dei dadi", translated by E. H. Thorne in F. N. David, "Games, Gods and Gambling"; text on the pages of the Department of Mathematics, University of York.*

**The encyclopedia and the coin.** In 1754 the great French encyclopedia had an article about heads and tails, written by Jean d'Alembert. What are the odds of at least one head in two throws? All authors, he wrote, count four cases, and three of them win. He asked whether that was right. After a head at the first throw the game is over, so he saw only three cases: head at once, tail and then head, and two tails. He concluded that the odds are $2$ against $1$. His three lines are a good list, but the first of them weighs as much as the other two together, so the odds are $3$ against $1$.

*Source: Jean d'Alembert, "Croix ou pile", Encyclopédie, volume IV, October 1754, translated by Richard J. Pulskamp, Xavier University.*
