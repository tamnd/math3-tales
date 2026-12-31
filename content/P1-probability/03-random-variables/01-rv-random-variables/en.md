---
title: The Ferryman Asks How Many
form: 2
quote: Who is coming is a long story. How many is a short one, and I have a small slate.
by: The ferryman, to people who stand right beside him
---

On the first morning of his new post, Oliver came down to the ferry with a list of everything that could happen at noon. It had taken him all night, and he had used both sides of the paper.

The ferryman was sitting on the quay, broad and brown-bearded under a yellow oilskin hat. He has spoken to the other shore for thirty years, and so he speaks to everybody as if they were standing there. The list began: "It may be that the washerwoman comes, but not the piano tuner, who has a cold." The ferryman turned it over, turned it back and shouted: "HOW MANY?"

## Eight stories

Oliver's list was good work all the same. Three people may come to the noon ferry: the washerwoman with her sacks, the piano tuner with his fork, and a woman with two geese. Each of them comes on half of the days. They live in three different streets and do not ask each other, so the ferryman takes them to be independent, as in tale 2.3: if one of them comes, this changes nothing about the chances of the others. That is an assumption, and he will stay with it.

For the washerwoman there are two cases, for each of these two cases for the tuner, and again two for the woman with the geese. This makes $2\cdot2\cdot2=8$ stories, and each has the chance $\tfrac12\cdot\tfrac12\cdot\tfrac12=\tfrac18$. Oliver put each story on a card.

![Figure 1. All that can happen at noon. Each of the eight cards has the chance 1/8. The number below a card counts the passengers.](figs/01-en.svg)

The boat has open benches, and in the morning they are wet. Each passenger gets one dry cushion. The geese get none, because they prefer it wet. So the ferryman does not need to know about the cold of the piano tuner. He has to carry cushions, and he wants to know how many.

He therefore has a rule: **look at the story and count the passengers.** The rule turns every story into one number.

![Figure 2. The rule sends each of the eight stories to a number. Three stories go to 1, and three go to 2.](figs/02-en.svg)

In this way something is lost. If the slate says 2, nobody can tell from it whether to look out for geese. And something gets easier: instead of eight stories there are four numbers.

## One day, two numbers

Oliver thought that each story had one number, and that this was the end of it. Then the boy who scrubs the plank put his head out of the hut. He does not care about cushions. He cares about feet, because each foot leaves a mark, and a goose has two of them just as a tuner has.

| The story of the day | Passengers | Feet on the plank |
|---|---:|---:|
| nobody | 0 | 0 |
| washerwoman | 1 | 2 |
| tuner | 1 | 2 |
| woman with geese | 1 | 6 |
| washerwoman and tuner | 2 | 4 |
| washerwoman and woman with geese | 2 | 8 |
| tuner and woman with geese | 2 | 8 |
| all three | 3 | 10 |

The woman with the geese alone brings $2+2\cdot2=6$ feet. It is the same story, with the same chance, and it has the number 1 for the one man and the number 6 for the other. A number belongs to a story only through a rule, and each person at the ferry may have a rule of his own.

![Figure 3. The same eight cards, sorted once by passengers and once by feet.](figs/03-en.svg)

## Who throws the dice here?

Such a rule has a name, and the name has caused much trouble: it is called a **random variable**. In everyday speech "random" means that a thing does as it likes. At the end of his first week, Oliver had copied seven numbers from the slate: 2, 1, 1, 3, 0, 2, 1. So he believed that the rule itself was moody, and he decided to catch it. He told the ferryman the story with the washerwoman and the tuner. "TWO," said the ferryman. Oliver waited until after lunch, put on another hat and told him the same story again.

He told it nine times that day. The answer was always two.

The rule has no moods. If the story is known, so is the number. What nobody knows in the morning is which story the day will draw from the eight cards. All the chance sits there, before the rule begins to work.

![Figure 4. First the day draws a card, and here is the chance. Then the rule reads the card, and here is no chance at all. The dashed frame is the place from which the card was drawn.](figs/04-en.svg)

One writes the rule with a large letter, for example $X$ for "the number of passengers". A small letter $x$ is a plain number with which one compares, such as 2. When Oliver mixes the two up, he asks for the chance of the number 2. This has no meaning, because a number by itself does not happen or fail to happen. One can ask for the chance that the rule *gives* 2.

## Questions are bags of cards

How does one answer such a question? Alice did it with her hands. She asked "exactly two passengers?", went along the eight cards and put each card with the number 2 into a bag. There were three. Each has the chance $\tfrac18$, no two of them can happen on one day, and so the weights may be added: $\tfrac38$.

| The question about noon | The cards in the bag | Chance |
|---|---|---:|
| exactly two passengers | the 3 cards with two people | 3/8 |
| at most one passenger | nobody, and the 3 cards with one person | 4/8 |
| at least one passenger | all cards but "nobody" | 7/8 |
| at most four feet | nobody, washerwoman, tuner, both of these | 4/8 |

A question about the number is always a set of stories. The bag for "at most one" is written $\{X\le1\}$. Read this as the name of the bag: all the stories to which the rule $X$ gives a number of at most 1. And a set of stories is something that can have a chance.

![Figure 5. The bag with the name "at most one passenger" holds four of the eight cards. Its chance is 4/8.](figs/05-en.svg)

::: {.verse}
**The Ferryman's Slate**

| Don't tell me of the tuner's cold,
| Of sacks and soap and laundry fees,
| Of what the geese were lately told,
| Or how the wind is in the trees.
|
| I have a cushion for each guest,
| I have a slate, I have some chalk.
| Tell me the number. Keep the rest
| For someone with the time to talk.
|
| Two people sat here, wet or dry,
| Though which two came, no slate can say.
| The cushions know, and so do I,
| That there were two of them today.
:::

## The flag

Now comes the case in which all this breaks down. Some days the ferryman waits on the other shore, and there he sees nothing of the quay but a red flag. Two people fit on a bench. If the number of passengers is odd, one of them has nobody to sit beside, and somebody hoists the flag, so that the ferryman gets out the little stool.

The flag is up, or it is down. That is all he knows. Which questions can he answer?

![Figure 6. From the other shore. The flag separates the odd cards from the even ones, and it cannot separate anything else.](figs/06-en.svg)

"Is the number odd?" he can answer. "At most one passenger?" he cannot. If the flag is down, there are 0 or 2. If it is up, there are 1 or 3. In both cases one number would fit the question and the other would not. The bag $\{X\le1\}$ cuts through both of his heaps, so for a man who has only the flag it is not one of the things that he can ask about.

In tale 1.1, the officer at the customs house wanted two lists: one of all that can happen, and one of the sets that one may ask about, the events. The second list decides here. **A rule is a random variable only if, for each number $x$, the set of stories with "at most $x$" is one of the events.** For Oliver, who sees each card, every set of cards is an event, and so every rule will do. For the man with the flag, "count the passengers" is no random variable. The poorer rule "1 if the flag is up, 0 if it is down" is one. Its bag "at most $x$" is empty for each $x$ below 0. From 0 on it is the heap with the flag down, and from 1 on it is the whole stack. He can tell all three.

Why only "at most"? Because the other questions can be built from it. In chapter 1 the list of events had a rule: with two events, what they have in common is also an event, and so is what is left of one when the other is taken out. "Exactly two" is such a remainder: at most two, without at most one. For whole numbers this one step is enough. A number that can also be 1.9 or 1.99 needs an endless list of such steps, and the rule for events allows this too.

![Figure 7. "Exactly two" is what is left of "at most two" without "at most one".](figs/07-en.svg)

## From two rules, a third

In the evening there is a second ferry, with a number $Y$ of its own. The cushions dry in between and can be used again. So for the whole day the ferryman needs as many cushions as the larger of the two numbers says. Must he begin again with new cards?

He need not. The larger number is at most 1 exactly when *both* numbers are at most 1. So the new bag is the overlap of the two old bags, and the overlap of two events is an event. For the smaller number, a day must lie in at least one of the two bags. Twice the number is at most 3 exactly when the number is at most $1\tfrac12$, and this is one of the old bags again.

The sum of two rules is a random variable too. With passengers one can go through the pairs: the sum is 1 for 0 and 1, or for 1 and 0. For numbers of any kind we take it on trust. The handbook proves it in the same section.

## The road so far

![Figure 8. From the story to the chance. The rule stands in the middle, and it has no chance of its own.](figs/08-en.svg)

The next day at noon the washerwoman came, and so did the woman with the geese. Oliver took a breath to say what they had on. Then he let it out again, wrote a 2 on the slate and carried two cushions to the boat. The geese sat down in the wettest place and looked pleased.

In the evening the slate said 2 again, although other people came. Does a table of chances even notice which story it was made from?

## The mathematical secret

> Let $\Omega$ be the set of all outcomes, with a list $\mathcal F$ of events and a chance $\mathbb P$.
>
> A **random variable** is a function $X:\Omega\to\mathbb R$ such that for each real number $x$
>
> $$\{X\le x\}=\{\omega\in\Omega: X(\omega)\le x\}\in\mathcal F.$$
>
> Then $\mathbb P(X\le x)$ has a meaning, and so have $\mathbb P(X=x)$ and $\mathbb P(a<X\le b)$.
>
> If every subset of $\Omega$ is an event, each function $X:\Omega\to\mathbb R$ is a random variable.
>
> If $X$ and $Y$ are random variables on the same $\Omega$, so are $cX$, $X+Y$, $\max(X,Y)$ and $\min(X,Y)$.

How to read the signs: $\omega$ is one outcome, here one card, and $\Omega$ is the whole stack. $X:\Omega\to\mathbb R$ says that the rule $X$ gives a real number to each card, and $X(\omega)$ is the number of the card $\omega$. The sign $\in$ means "belongs to". The braces with a colon mean "the set of all $\omega$ for which this holds". The name for the condition is **measurable**. The bag for $a<X\le b$ is $\{X\le b\}$ without $\{X\le a\}$.

A rule that is 1 on an event $A$ and 0 elsewhere is called the **indicator** of $A$. The flag is the indicator of "odd".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Random variable | A rule that reads a card and gives a number | Turn stories into numbers |
| Where the chance is | The day draws, the rule reads | Do not look for moods in the rule |
| $\{X\le x\}$ | A bag of cards with a name on it | Ask for the chance of a number |
| Two rules on the same cards | Cushions and feet | See the same day in two ways |
| Measurable | The flag that shows only odd and even | Know which questions make sense |
| Largest of two | The overlap of two bags | Build new numbers from old ones |

## Think about it

1. A third man at the ferry writes down 7 each day, whoever comes. Is this a random variable? What is the chance that it is at most 6?
2. The ferryman has only the flag. Can he use the rule "10 if the number is odd, 3 if it is even"?
3. Let the rule $D$ be 1 if exactly one of the washerwoman and the tuner comes, and 0 otherwise. Which cards are in the bag $\{D=0\}$, and what is its chance?

::: {.answers}
**Answers.** 1. Yes. It is a dull rule, but it gives one number to each story. The bag "at most 6" is empty, so its chance is 0, and "at most 7" is the whole stack with the chance 1. Both are events. 2. Yes. The bag "at most $x$" is empty for $x<3$, it is the heap "even" from 3 up to 10, and it is the whole stack from 10 on. The flag can tell all of these. 3. Both come or neither comes: nobody, the woman with the geese, washerwoman and tuner, all three. These are four cards, so the chance is $\tfrac48=\tfrac12$.
:::

## History notes

**A name that was tossed for.** The words "random variable" have been in print since 1914 at least, but for a long time other names were in use too. Andrey Kolmogorov wrote in 1933, in German, "zufällige Größe", a chance quantity. Joseph Doob wrote "chance variable". Later, Doob and William Feller were each writing a large book on probability, and they wanted to use the same name. Feller said that everybody said "random variable", and Doob said that everybody said "chance variable". They tossed for it, and Feller won.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (R)", MacTutor, University of St Andrews, with the words of J. L. Doob from "A Conversation with Joe Doob", Statistical Science, 1997.*
