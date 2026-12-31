---
title: Now You Know a Little
form: 2
quote: "I only crossed out the ones who were not there. I cannot help it if the others look guiltier now."
by: "The clerk of the court, cleaning his ruler"
---

The hammer of the judge was wrapped in felt, so that nobody in court would be frightened, and on Tuesday morning it was gone. Without the hammer the court of small matters could not open. Outside the door waited two neighbours with one umbrella, a man who had been called a turnip, and a missing bun. The judge, who was old and small and very exact, knew where the hammer was. He had left it in a cab.

He had been driven home in a fog so thick that he had wished a lamp post good night. Of the cab he had seen nothing, and so he did not know whom to ask. The town has 100 cabs. Ninety are blue and belong to the Blue Company, ten are yellow and belong to the Yellow Company. Each company keeps the things that people leave behind in an office of its own, and the two offices are at opposite ends of the town. Alice and Oliver, who were visiting the court with Professor Abel, offered to run. But where to first?

## Seventy lines with a ruler

First they said what can happen: it was one of the 100 cabs. The judge had taken the first that came, and nobody knew a reason why one cab should come more easily than another. So each cab got the same weight, $\frac1{100}$. This is an assumption. If the yellow cabs always waited at the door of the court, it would be a bad one. With it, the chance that the cab was yellow is $\frac{10}{100}$.

"The lamp on the roof was round," said the judge. He had just remembered it.

The clerk of the court has a register of all cabs, and the shape of the lamp is in it.

| Cabs | Round lamp | Square lamp | Together |
|---|---:|---:|---:|
| Yellow | 6 | 4 | 10 |
| Blue | 24 | 66 | 90 |
| Together | 30 | 70 | 100 |

The clerk took a ruler and crossed out all cabs with a square lamp. That was a line through seventy cabs, and thirty were left.

![Figure 1. The 100 cabs of the town. The ten yellow ones stand in the first row.](figs/01-en.svg)

![Figure 2. The same cabs after the judge has remembered the round lamp. Thirty are left, and six of them are yellow.](figs/02-en.svg)

Six of the thirty are yellow, so the chance of yellow is now $\frac6{30}=\frac15$. It is twice as large as before, although the clerk had just crossed out four yellow cabs. The blue ones had lost more, sixty-six of ninety.

What has happened to the weights? Each of the thirty cabs still weighs $\frac1{100}$, and together that makes only $\frac{30}{100}$. But the cab is certainly among them, if we trust the memory of the judge, and the chances of everything that can happen must have the sum $1$. So one divides each weight by the sum of all weights that are left. From $\frac1{100}$ comes $\frac1{100}:\frac{30}{100}=\frac1{30}$.

![Figure 3. The weights before and after. The part without a round lamp goes, and the rest is made larger until it has the length 1 again.](figs/03-en.svg)

The new number is called a **conditional probability**. Let $A$ be the event "the cab is yellow" and $B$ the event "the lamp is round". The letter $\mathbb P$ stands for "probability", another word for chance. One writes $\mathbb P(A\mid B)$ and reads it "the chance of $A$, given $B$". The event $A\cap B$ is "yellow and with a round lamp". Then

$$\mathbb P(A\mid B)=\frac{\mathbb P(A\cap B)}{\mathbb P(B)}=\frac{6/100}{30/100}=\frac15.$$

Above the line is what is left of $A$, and below it everything that is left.

## The bun and the four suspects

If all weights are equal, one can also count. But they need not be equal, and this was shown by the bun that had disappeared from the kitchen of the court. The clerk had made a list of all who had been near it, and had written beside each one how strongly he suspected him.

| Suspect | Weight on Monday | After news of the cat | Divided by the sum |
|---|---:|---:|---:|
| The cat | 1/2 | crossed out | |
| The doorman | 1/4 | 1/4 | 1/2 |
| The clerk himself | 1/8 | 1/8 | 1/4 |
| Oliver | 1/8 | 1/8 | 1/4 |
| Sum | 1 | 1/2 | 1 |

Then it turned out that the cat had been shut in the archive all night. The clerk crossed it out and divided by $\frac12$. Oliver stood by the window with his hands in his pockets and did nothing whatever, and while he did it his suspicion doubled from $\frac18$ to $\frac14$. He complained. But nobody had accused him of anything new. The doorman was twice as suspicious as Oliver before, and he still is. Counting heads would have been wrong: three suspects are left, and yet the chance is not $\frac13$ for each.

![Figure 4. The list of the bun before and after the cat was let off. The bars that stay all grow by the same factor 2.](figs/04-en.svg)

::: {.verse}
**Two Voices in the Court**

| My ruler goes through all who were
|     Elsewhere when it was done.
| The others need not speak or stir,
|     Their weights still come to one.
|
| I touched no bun, I told no lie,
|     I stood and held my hat.
| Yet twice as black a sheep am I
|     Since they let off the cat.
:::

## The poster of the Yellow Company

Oliver wanted to be of use somewhere else, and ran off. At the first corner he stopped in front of a poster: *Six of ten Yellow cabs have a round lamp!* Six of ten, he thought, that is more than a half. A round lamp, so probably a yellow cab. He turned round and ran towards the Yellow Company.

The poster tells the truth. But it answers another question.

| Question | Which cabs count | How many of them are yellow with a round lamp | Chance |
|---|---|---:|---:|
| Given yellow, is the lamp round? | the 10 yellow ones | 6 | 6/10 |
| Given a round lamp, is the cab yellow? | the 30 with a round lamp | 6 | 6/30 |

They are the same six cabs both times. In the first question they are six of ten, in the second six of thirty. So $\mathbb P(B\mid A)$ and $\mathbb P(A\mid B)$ are two different numbers, and whoever takes the one for the other runs to the wrong end of the town. Alice caught him at the bridge.

![Figure 5. The same six cabs in two crowds. Left the crowd of the yellow cabs, right the crowd of the round lamps. The six have an orange frame.](figs/05-en.svg)

## The bell

Meanwhile the judge had remembered something else: the cab had a bell. Of the thirty cabs with a round lamp twelve have one, and three of these are yellow. So the chance is now $\frac3{12}=\frac14$. Would it have been different if he had remembered the bell first? In the whole town $30$ cabs have a bell, and $5$ of them are yellow. These are not the same thirty as those with a round lamp. Only twelve cabs have both.

| What he remembers | Cabs left | Yellow ones | Chance of yellow |
|---|---:|---:|---:|
| nothing | 100 | 10 | 1/10 |
| the lamp | 30 | 6 | 1/5 |
| the lamp, then the bell | 12 | 3 | 1/4 |
| the bell | 30 | 5 | 1/6 |
| the bell, then the lamp | 12 | 3 | 1/4 |

![Figure 6. Two ways to the same twelve cabs. On the way the chances differ, at the end they agree.](figs/06-en.svg)

At the end it is the same twelve cabs. To learn $B$ and then $C$ is to learn $B\cap C$ at once. One can go on like this because after each crossing out one has a proper list of chances again: no number is below $0$, together they are $1$, and events that do not overlap may be added. All rules of Chapter 1 hold for it. For example, given lamp and bell the cab is blue with $1-\frac14=\frac34$.

## The thing in the fist

Does "given" mean that $B$ came first? In the court two people who both want to speak first draw from a bag with three red and two blue tokens. Alice drew one and kept it in her fist. Nobody had seen it, and the chance that it was red was $\frac35$. Then Oliver drew one of the other four and held it up. It was red.

There are $5\cdot4=20$ ways to draw two tokens one after the other, all with the same weight. How many of them have a red second token? It can be any of the three red ones, and before it any of the four others may have been drawn. That makes $3\cdot4=12$ ways. Before each red one there may have been one of the other two red ones, so in $3\cdot2=6$ of these ways the first is red too. So the chance for Alice's token is now $\frac6{12}=\frac12$. Nothing had happened in her fist. What had changed was what the others knew, and they had learnt it from something that came later.

![Figure 7. All 20 ways to draw two tokens. The condition keeps the twelve ways whose second token is red. Here r is a red token and b a blue one.](figs/07-en.svg)

One wish of the clerk remained unfulfilled. For the sake of completeness he wanted to know the chance of yellow, given a triangular lamp. No cab has one. The ruler goes through all hundred, the sum that is left is $0$, and one cannot divide by $0$. For $\mathbb P(A\mid B)$ one needs $\mathbb P(B)>0$. Some conditions with the chance $0$ get a meaning after all, but with other tools, in Chapter 8.

## The road so far

![Figure 8. From a list of cases to a chance that knows a little more.](figs/08-en.svg)

The clerk has hung a copy of the poster in the court, as a warning. Under it stands in small letters:

::: {.verse}
**Six Out of What?**

| Of yellow cabs the lamps are round
|     On six in every ten.
| But where the lamps were round, I found
|     One fifth were yellow then.
|
| The same six cabs came either way,
|     The crowd around had grown.
| A six has not got much to say
|     While it is on its own.
:::

Three chances of four spoke for blue, so they ran to the Blue Company first. The hammer was not there. It lay with the Yellow Company, in a drawer full of gloves. The decision had still been right. Both offices are equally far away, and with what they knew in the morning, blue was the better place to begin. A chance of a quarter comes true one time in four.

So the court opened at noon, and the first case was again about a cab. In the fog somebody had seen it drive through a flower bed, and he is right four times of five. He says that it was yellow. If a round lamp can double the chance of yellow, what can such a witness do with it?

## The mathematical secret

> **Conditional probability:** let $B$ be an event with $\mathbb P(B)>0$. The conditional probability of an event $A$ given $B$ is $\mathbb P(A\mid B)=\dfrac{\mathbb P(A\cap B)}{\mathbb P(B)}$.
>
> **In a list of weights:** cross out all cases outside $B$, and divide each weight that stays by the sum of the weights that stay.
>
> **It is a probability again:** for a fixed $B$ the numbers $\mathbb P(A\mid B)$ obey all three rules of a probability: none is below $0$, together they make $1$, and events that do not overlap are added. So $\mathbb P(\text{not }A\mid B)=1-\mathbb P(A\mid B)$.
>
> **Two facts:** if one learns $B$ and then $C$, the result is $\mathbb P(A\mid B\cap C)$, in either order, provided that $\mathbb P(B\cap C)>0$.
>
> **Attention:** in general $\mathbb P(A\mid B)$ and $\mathbb P(B\mid A)$ are different.

The upright line is read "given". It divides nothing: on its left is what one asks about, on its right is what one knows. The sign $\cap$ means that both events happen.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mathbb P(A\mid B)$ | A ruler that goes through seventy cabs | Say how sure one is after a new fact |
| Divide by the sum that stays | Oliver at the window, twice as suspicious | Work with weights that are not equal |
| $\mathbb P(A\mid B)\ne\mathbb P(B\mid A)$ | The poster: six of ten, six of thirty | See which question a number answers |
| First $B$, then $C$ | Lamp and bell | Take in facts one after the other |
| A condition is knowledge | A token in a fist | Learn something about earlier things from later ones |

## Think about it

1. Suppose the judge had remembered a square lamp. What is the chance of yellow then, and why is it now smaller than $\frac1{10}$?
2. Somebody says: "A new fact makes the thing that I suspect more likely, or at least not less." Which case of this tale shows that this is wrong?
3. What is $\mathbb P(A\mid B)$ if everything in $B$ also lies in $A$? And if $A$ and $B$ have nothing in common?

::: {.answers}
**Answers.** 1. There are 70 cabs with a square lamp, and 4 are yellow. So the chance is $\frac4{70}=\frac2{35}\approx0.057$. Round lamps are common among yellow cabs and rarer among blue ones, so a square lamp speaks for blue. 2. The token in Alice's fist: after Oliver's red token the chance of red fell from $\frac35$ to $\frac12$. The news of the cat made the cat itself less suspect, down to $0$. 3. In the first case all that stays is in $A$, and the chance is $1$. In the second nothing of $A$ stays, and the chance is $0$.
:::

## History notes

**The upright line.** The idea is older than its sign. In 1931 Harold Jeffreys wrote $P(p\mid q)$ for "the probability of the proposition $p$ on the data $q$". Before that he had used a colon, and older writers in Cambridge had used a slash. In 1933 Andrei Kolmogorov, from whom we have the three rules, wrote the condition small and a little lower, at the foot of the $P$: $P_B(A)$. Harald Cramér did the same in 1937 and spoke of a "relative probability". The upright line became usual through the textbook of William Feller of 1950.

*Source: Jeff Miller, "Earliest Uses of Symbols in Probability and Statistics", MacTutor.*
