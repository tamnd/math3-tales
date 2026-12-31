---
title: The Procession Nobody Could Begin
form: 2
quote: "I blew the first four bars thirty times. Each time they only bowed to one another."
by: "The baker, who had the trumpet"
---

At ten o'clock the procession was to begin, and at half past ten everybody was still saying "after you".

It was only the rehearsal, on Saturday, in the square. Eight people should walk, the others stood at the edge and gave advice. The mayor had thought of everything. To avoid a quarrel about who walks in front, he had made a rule out of the badges. This town has three of them. One gets a *key* for service in the town hall, a *lamp* for work at night, and a *broom* for sweeping the square. The rule was: *If somebody wears all your badges, you walk before him.* So the people with the most honours would come last, as in every good procession.

The doctor stood in front. He looked round, saw that something was not right, and bowed. The baker at the edge blew the first four bars again.

![Figure 1. The rehearsal on Saturday morning. Everybody has a reason to wait, except for one who does not know that he is in it.](figs/01-en.svg)

## Who wears what

Oliver went from one to the next and wrote it down. The baker's twin wore nothing. The town had remembered him only on Wednesday, and nobody had thought of a badge for him so far.

| Person | Badges | Must wait for |
| --- | --- | --- |
| twin | none | nobody |
| doctor | key | twin |
| smith | lamp | twin |
| sweep | broom | twin |
| teacher | key, lamp | twin, doctor, smith |
| gardener | key, broom | twin, doctor, sweep |
| watchman | lamp, broom | twin, smith, sweep |
| mayor | key, lamp, broom | all the others |

Now one could see it. The doctor had to wait for the twin. The twin stood by the fountain with a basket of rolls and wanted to watch. He thought that somebody without a badge was not in the procession at all. But the rule says something else. All the badges of the twin are worn by everybody, because there are none that could be missing. **So he comes before each of the others, and he was the only one in the square who could begin.**

## An order with holes

We write $a\preceq b$ if $b$ wears each badge that $a$ wears. For $a\preceq b$ say "$a$ comes before $b$". In this chapter the word includes the thing itself, so each $a$ also comes before $a$. Of the four questions on the doors of the town hall, this relation passes three. Everybody wears his own badges, so $a\preceq a$: it is reflexive. If $b$ has all badges of $a$, and $c$ has all badges of $b$, then $c$ has all badges of $a$: it is transitive. And if two collections of badges each contain the other, they are the same collection: it is antisymmetric. A relation with these three properties is called a **partial order**.

Compare it with the rule of the guilds. There the second property was "symmetric", and people stood next to one another. Here it is "antisymmetric", and they stand one before the other.

But why *partial*? Take the doctor with his key and the smith with his lamp. The mayor wanted to help them. "The doctor does not come before the smith," he said, "so the smith comes before the doctor." Where is the mistake? It is in the word "so". The smith does not wear the key either, thus neither of them has all the badges of the other. The rule says nothing about these two, in no direction. They are *not comparable*. It does not help that both have exactly one badge. That makes the numbers of the badges equal, and the rule never asked for numbers.

![Figure 2. The teacher has all the badges of the doctor, so the doctor comes before her. The doctor and the smith are not comparable: each has something that the other lacks.](figs/02-en.svg)

An order in which any two things are comparable is called a **total order**. Numbers by size are of this kind, and words in the dictionary too. Many orders are not:

| Order | $a$ comes before $b$ if | Two things that are not comparable |
| --- | --- | --- |
| Numbers by size | $a\leq b$ | none: a total order |
| Words in the dictionary | $a$ is found earlier, or $a=b$ | none: a total order |
| Family tree | $a$ is an ancestor of $b$, or $a=b$ | two cousins |
| Collections | $a$ is contained in $b$ | $\{\text{key}\}$ and $\{\text{lamp}\}$ |
| Numbers from $1$ on by "divides" | $a$ divides $b$ | $4$ and $6$ |

::: {.verse}
**After You**

| "After you!" the doctor said.
|     The smith said: "No, sir, you!"
| So neither of them went ahead,
|     And no more did the queue.
|
| One had a lamp, one had a key,
|     And so no rule could say
| Which one of them it had to be.
|     They might have stood all day.
:::

## Two lamps

Then the miller came running. He had found a lamp badge in a drawer, and so he was in it too. Now the smith wore exactly the lamp, and the miller wore exactly the lamp. By the rule the smith came before the miller, and the miller before the smith. They bowed, and they would be bowing still. Two different people, and both directions: that is what antisymmetry forbids.

So the rule does not order the nine *people*. It orders the *collections of badges*. "Wears the same badges" is an equivalence relation, and the smith and the miller are in one class. So they share one place in the order. Who of them goes first there, they settled with a coin. It fell for the smith.

## Ropes

For the remaining difficulties the mayor had a remedy. A rope was to be stretched from each person to everybody who comes after him, so that nobody could make a mistake. The miller got no ropes of his own. He shares the place of the smith, so he took hold of the smith's ropes. That left eight places, one for each collection of badges. By "after" the mayor meant what the rule says, so each place got a rope to itself as well. Between eight places there are $27$ pairs, and he took $27$ ropes. After that nobody could move.

![Figure 3. All the pairs of the rule as arrows, 27 in number. Eight of them are loops, because everybody comes "before" himself. The dashed ring means "no badge". The miller is not drawn, for he stands with the smith.](figs/03-en.svg)

"Which ones tell us something new?" asked Alice. She took away the eight loops first, because they are there in each partial order anyway. Then the rope from the twin to the mayor. One knows it already from others: from the twin to the doctor, on to the teacher, on to the mayor. If there is somebody in between, the rope is a shortcut, and transitivity makes it again whenever one needs it. She found seven such shortcuts. $27-8-7=12$ ropes were left.

Of these none can go. Nobody stands between the twin and the doctor, so if one unties this rope, one can no longer tell. We say that $b$ **covers** $a$ if $b$ comes after $a$, and nothing third lies between them. The picture in which only these lines are drawn, with the later one always higher up, is called a **Hasse diagram**. It needs no arrows, since the direction is up.

![Figure 4. The same rule with 12 lines. One comes before the other exactly when a path leads from one to the other that only goes up. One of the six paths from the twin to the mayor is coloured.](figs/04-en.svg)

Can one read off everything here? Yes. If there is a path that goes up, transitivity joins its lines. And if $a$ comes before $b$, but there is no line, somebody stands in between. Put him in and ask again for both gaps. With eight collections this comes to an end, and then one has a path of lines.

## The narrow bridge

The way of the procession goes over the footbridge at the station, and there only one can walk at a time. So the order with holes had to become a line. Its holes are the pairs that are not comparable. Is that possible, without breaking the rule?

One always lets somebody go who is not waiting for anybody still in the square. There is always one. Ask any person: "Are you waiting for somebody?" If he says yes, go to the one he is waiting for and ask again. That one has fewer badges, so this soon comes to an end. First goes the twin. Then there are three who may go, the doctor, the smith and the sweep, and one can choose. **Where the rule is silent, one may choose at each step, and at the end one has a total order that agrees with the rule.**

But the choice must be made step by step. The mayor had settled the open pairs beforehand, each by itself: the doctor before the smith, the smith before the sweep, and the sweep before the doctor. That is a circle, and nobody in it can begin.

![Figure 5. A line for the bridge. Each of the 12 ropes, drawn as an arc, leads to the right. The miller goes directly behind the smith. He holds the smith's ropes and has no arc of his own.](figs/05-en.svg)

There are $48$ such lines, and puzzle 4 counts them. The mayor had been looking for the right one.

## The road so far

The clockmaker drew the last picture. On his wheels only numbers count that divide $12$, and "divides" orders them as well. Here $6$ is larger than $4$ and does not come after it, because $4$ does not divide $6$.

![Figure 6. The six divisors of 12, ordered by "divides". From 3 a path leads up to 12. Between 4 and 6 there is none that only goes up.](figs/06-en.svg)

![Figure 7. What lies on what. Three properties make a partial order. Because it is transitive and finite, 12 lines are enough. And because it never goes round in a circle, one can always make a line of it.](figs/07-en.svg)

::: {.verse}
**Up Is Enough**

| Untie the rope from you to you,
|     For that was always clear.
| Where two short ropes will take you through,
|     No long one need be here.
|
| What's left is free of loop and knot.
|     Now climb, and you will see:
| A path goes up, or it does not,
|     From where you stand to me.
:::

At half past eleven the twin put down his basket, straightened his apron and went ahead. The trumpet began, and behind him the whole procession set off as if it had never been difficult. At the front one saw a man who was not sure that he was meant. At the back came the mayor with all three badges, and he was already looking up at the cliff, where a wreath should hang on Sunday. Who is the last, and what is above all of them?

## The mathematical secret

> **Partial order.** A relation $\preceq$ on a set $A$ is a partial order if it is reflexive, antisymmetric and transitive.
>
> **Comparable, total.** Two elements $a$ and $b$ are comparable if $a\preceq b$ or $b\preceq a$. If any two elements of $A$ are comparable, $\preceq$ is a total order.
>
> **Hasse diagram.** Let $A$ be finite, and let $a\prec b$ mean $a\preceq b$ and $a\neq b$. Then $b$ covers $a$ if $a\prec b$ and there is no $c$ with $a\prec c\prec b$. One draws $b$ higher than $a$ whenever $a\prec b$, and a line only if $b$ covers $a$. Then $a\preceq b$ holds exactly when a path goes up from $a$ to $b$. The path may have length $0$.
>
> **A line that agrees.** For each partial order on a finite set there is a total order $\leq$ on it, such that $a\leq b$ whenever $a\preceq b$.

Read $a\preceq b$ as "$a$ comes before $b$, or it is $b$", and $a\prec b$ as "$a$ comes strictly before $b$". In the last part the sign $\leq$ stands for the new line, and not for the size of numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Partial order | Whoever wears all my badges comes after me | To put things one before the other, with holes |
| Not comparable | A key and a lamp | Not to conclude "so the other way round" |
| Two with the same badges | Smith and miller, bowing | To see what is ordered: badges, not people |
| Hasse diagram | 12 ropes instead of 27 | To draw an order so that one can read it |
| Total order that agrees | The line on the narrow bridge | To do tasks one after the other |

## Think about it

1. Draw the Hasse diagram of the divisors of $18$, ordered by "divides". How many lines does it have, and which pairs are not comparable?
2. Which of the eight collections of badges are comparable with $\{\text{key}\}$, itself included?
3. On the whole numbers let $a$ come before $b$ if $a=b$ or $a<b-1$. Is this a partial order? Is it total?
4. In how many lines can the eight collections of badges go over the bridge? Begin with the three who have one badge.

::: {.answers}
**Answers.** 1. The divisors are $1,2,3,6,9,18$. The lines go from $1$ to $2$ and $3$, from $2$ to $6$, from $3$ to $6$ and $9$, and from $6$ and $9$ to $18$: seven lines. Not comparable are $2$ and $3$, $2$ and $9$, and $6$ and $9$. 2. Five: the empty one, $\{\text{key}\}$ itself, key and lamp, key and broom, and all three. 3. It is a partial order. For transitivity take $a<b-1$ and $b<c-1$. Then $a<b-1<c-2$, so $a<c-1$. If $a=b$ or $b=c$, there is nothing to do. Both directions for different numbers would mean $a<b$ and $b<a$, which cannot be. It is not total: $0$ and $1$ are not comparable, because $0<0$ is false. 4. The twin is first and the mayor last. The three with one badge can go in $3\cdot2\cdot1=6$ orders. Say that it is the doctor, the smith, the sweep. The teacher waits only for the doctor and the smith. If she goes before the sweep, the sweep comes next, and the last two have $2$ orders. If she goes after the sweep, all three with two badges are at the end, in $6$ orders. That makes $2+6=8$, and in all $6\cdot8=48$.
:::

## History notes

**Iron harness.** On 30 September 1661 a Swedish ambassador entered London, and the coaches of the Spanish and the French ambassador fought for the place behind him. Samuel Pepys noted in his diary that the Spaniards had lined their harness with chains of iron, so that it could not be cut. They won, and several men and three French coach-horses were killed. Today there is a rule. By Article 16 of the Vienna Convention of 1961, heads of mission in the same class take precedence in the order of the date and time of taking up their functions.

*Source: The Diary of Samuel Pepys, 30 September 1661, pepysdiary.com. Vienna Convention on Diplomatic Relations, 1961, Article 16.*

**Counting orders.** In how many ways can one order $n$ different things partially? For one thing there is $1$ way, for two there are $3$, for three $19$, for four $219$ and for five already $4231$. The next ones are found by long counting with a computer. In June 2026 Rafael Ayala posted a paper with the number for $n=19$. Then he found the one for $n=20$, and Lim Li the one for $n=21$. In the Encyclopedia of Integer Sequences, where these numbers have the name A001035, the list ended there in December 2026.

*Source: The On-Line Encyclopedia of Integer Sequences, A001035. Rafael Ayala, arXiv 2606.31526.*
