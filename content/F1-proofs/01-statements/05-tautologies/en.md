---
title: Three Roads to the Night Train
form: 2
quote: "I am never late. I leave when I leave, and the passengers come at the wrong time."
by: "The night train, on a poster at the station"
---

The timetable of this station had never been wrong. It was one line long, and it hung in a golden frame: *Tonight the train leaves from platform 1, or it does not.*

Alice and Oliver read it with respect. Then they read it again, because they still did not know where to put their bags.

Let $p$ stand for *tonight the train leaves from platform 1*. The timetable says $p\lor\lnot p$. Beside it somebody had written with a pencil, and in a temper, $p\land\lnot p$. A small table shows what the two are worth.

| $p$ | $\lnot p$ | $p\lor\lnot p$ | $p\land\lnot p$ |
|:---:|:---:|:---:|:---:|
| T | F | T | F |
| F | T | T | F |

Look down the last two columns. The third has only T. A formula that is true in each row of its table is called a **tautology**. The fourth has only F, and such a formula is a **contradiction**. A tautology cannot be wrong, whatever happens, and for the same reason it tells us nothing about what happens. It is true on a night with a train from platform 1, and on a night without one, and so it cannot tell the two nights apart.

![Figure 1. Two boards with the lamps p and "not p". One of the two lamps always burns, so the "or" bell always rings and the "and" bell never does.](figs/01-en.svg)

::: {.verse}
**The Timetable**

| The train will leave from here tonight,
| Or else it won't, and so I'm right.
| I'm right in sun, I'm right in snow,
| And you know all you used to know.
|
| "It leaves from here, and yet does not":
| There's no such train that one could spot.
| So one of us is always true,
| And one is never. Which helps you?
:::

For work inside logic it is not useless at all. In the afternoon the old sign and the new one agreed in all four rows. So the sentence *the old sign if and only if the new sign* is true in each row, and that makes it a tautology. Two formulas are equivalent when the "$\Leftrightarrow$" between them is a tautology, and only then.

## Three signs and two mistakes

There were better signs outside. Vernaxa was wiping them. "All of them are true today, that is my work," she said. "The train leaves from one of the three platforms, and from only one. Which one, you must find out, for that is your work."

At platform 1 hung: *If the train leaves from platform 1, smoke rises over the station.* And smoke rose over the station, thick and grey. Oliver carried his bag to platform 1.

At platform 3 hung: *If the wind blows from the north, the train does not leave from platform 3.* The flag on the roof showed that the wind blew from the south. Alice carried her bag to platform 3.

They waved to each other over the rails. Then they stopped waving, because one train cannot leave from two platforms. At least one of them had made a mistake, although both had begun with true signs and had seen well.

![Figure 2. The three platforms. Oliver stands at platform 1, Alice at platform 3. The sign at platform 2 is still under the foam.](figs/02-en.svg)

How does one break a chain of thoughts? It does not help to say that the end feels wrong. One must look for a night on which all the signs are true and the end is false.

Alice found one for Oliver's chain at once. Suppose the train leaves from platform 2, and the smoke comes from the kitchen. The sign at platform 1 is true on such a night, because it promises nothing about other trains. There is smoke. And yet the train is not at platform 1. They looked round, and through the kitchen window they saw Professor Abel, who was cooking soup and had left it alone with the fire.

Oliver answered with a night for Alice's chain. The wind blows from the south, and the train leaves from platform 2. The sign at platform 3 is true, because it speaks only about north wind. The wind is not in the north. And yet the train is not at platform 3.

## When a chain holds

Now they knew what they wanted. The signs and the things that one has seen are the **premises** of an argument, and the end is its **conclusion**. (An "if" has a conclusion as well, the part behind the "then". So in this tale we say "the end" when we speak of an argument.) Each night is one row of the truth table, because it decides which of the sentences are true. The argument is **valid** when the end is true in each row in which all the premises are true. One bad row is enough to break it. If there is no bad row, it holds for ever, whatever the letters say. In other words, *if all the premises are true, then the end is true* is a tautology, like the timetable in the golden frame.

Both mistakes had the same shape. They had used an "if" in a way in which it cannot be used. There are four ways to begin, and a sentence about numbers shows them all: *if a number is divisible by 6, it is even.*

| What I know | What I want to conclude | Is it valid? | Why |
|---|---|---|---|
| It is divisible by 6 ($p$) | It is even ($q$) | yes | $p$ true and $q$ false would break the "if" |
| It is not even ($\lnot q$) | It is not divisible by 6 ($\lnot p$) | yes | the same case would break the "if" |
| It is even ($q$) | It is divisible by 6 ($p$) | no | look at 4 |
| It is not divisible by 6 ($\lnot p$) | It is not even ($\lnot q$) | no | look at 4 |

The first two rows are good for each "if" in the world, because only one case breaks an "if", and there $p$ is true and $q$ is false. The old Latin names are still in use: from $p$ to $q$ is **modus ponens**, the way that affirms, and from $\lnot q$ to $\lnot p$ is **modus tollens**, the way that denies. The third row is Oliver with his smoke, who read the sign as its converse. The fourth is Alice with her wind, who read it as its inverse. Both have a name too: *affirming the conclusion* and *denying the hypothesis*. Here the two words mean the parts of the "if".

![Figure 3. One "if" and four ways to begin. Two of them reach the other end, and two of them do not.](figs/03-en.svg)

## The third chain

At platform 2 Vernaxa had wiped off the foam, and under it was a longer sign: *The train leaves from platform 2, or the points are stuck.* And they still knew the sign of the afternoon: *If the points are stuck, the red lamp burns.* From the platform one could see the lamp, and it was dark.

Let $t$ be *the train leaves from platform 2*, $p$ *the points are stuck* and $q$ *the red lamp burns*. The premises are $t\lor p$, $p\Rightarrow q$ and $\lnot q$. With three letters there are eight rows.

| $t$ | $p$ | $q$ | $t\lor p$ | $p\Rightarrow q$ | $\lnot q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| T | T | T | T | T | F |
| T | T | F | T | F | T |
| T | F | T | T | T | F |
| **T** | **F** | **F** | **T** | **T** | **T** |
| F | T | T | T | T | F |
| F | T | F | T | F | T |
| F | F | T | F | T | F |
| F | F | F | F | T | T |

Only the fourth row has T under all three premises, and in this row $t$ is true. So the argument is valid: the train leaves from platform 2.

One can also walk to it in two steps. The lamp is dark, so the points are not stuck. That is modus tollens. One of the two parts of the sign at platform 2 must be true, and "stuck" is not the one. So it is the other one.

![Figure 4. The third chain in two steps. Three things are given, and each box under them lies on the boxes above it.](figs/04-en.svg)

Long proofs are made in this way, and nobody writes a table for them. The links hold together because of the **chain rule**: from $p\Rightarrow q$ and $q\Rightarrow r$ follows $p\Rightarrow r$. To see it, let us look for a bad row. In it $p\Rightarrow r$ would be false, so $p$ would be true and $r$ false. What about $q$? If $q$ is true, then $q\Rightarrow r$ is broken. If $q$ is false, then $p\Rightarrow q$ is broken. A bad row does not exist, and we have not even written down the eight rows.

## Alice goes back to the lamp

Oliver was already on the stairs with both bags when Alice put hers down again. A chain can hold and still end in a false place. Here is one: *If 7 is even, then 49 is even. 7 is even. So 49 is even.* This is modus ponens, and each step is valid. But 49 is odd. The fault is not in the chain, it is in the second premise.

![Figure 5. Two questions about each argument. Only with two times "yes" may one trust the end.](figs/05-en.svg)

So there are always two questions. *Does the end follow?* The table can answer that. *Are the premises true?* That needs somebody who goes and looks. And the inspector's report had said that lamp and bell were not both in order. If the lamp was the broken one, it would stay dark over the worst of points.

Alice walked along the rails to the lamp and pressed the button for the test. The lamp burned red. She let go, and it was dark. So the lamp was in order. It could burn, and it was dark because the points were not stuck. And since not both were in order, she now knew something about the bell as well, without going near it.

::: {.verse}
**How to Break a Chain**

| Before you trust a chain, my friend,
| Go looking for a faulty end:
| A night when every sign is right
| And still the end is wrong that night.
|
| If even one such night is found,
| The chain lies broken on the ground.
| If you can show that there is none,
| The chain will hold, and you are done.
:::

## The road so far

![Figure 6. What lies on what. The search for a bad row decides about each argument, and a true end needs a valid chain and true premises.](figs/06-en.svg)

At the foot of the stairs to platform 2 there was a gate. On it stood: *Only for travellers who can say why.* They could say why. But beside the gate was a small window with a grille, and behind it sat a clerk who knew nothing about trains, wind or soup. How exactly must one write down a reason, so that somebody who knows nothing at all can check it?

## The mathematical secret

> **Definition.** A formula is a **tautology** if it is true in each row of its truth table, and a **contradiction** if it is false in each row. For example, $p\lor\lnot p$ is a tautology and $p\land\lnot p$ is a contradiction.
>
> **Equivalence again.** $A\equiv B$ holds if and only if $A\Leftrightarrow B$ is a tautology.
>
> **Definition.** An argument with the premises $A_1,\dots,A_n$ and the conclusion $B$ is **valid** if $B$ is true in each row in which all the premises are true. In other words, $(A_1\land\dots\land A_n)\Rightarrow B$ is a tautology.
>
> **Three valid forms.** *Modus ponens*: from $p\Rightarrow q$ and $p$ follows $q$. *Modus tollens*: from $p\Rightarrow q$ and $\lnot q$ follows $\lnot p$. *Chain rule*: from $p\Rightarrow q$ and $q\Rightarrow r$ follows $p\Rightarrow r$.
>
> **Two forms that are not valid.** From $p\Rightarrow q$ and $q$ to $p$, and from $p\Rightarrow q$ and $\lnot p$ to $\lnot q$. The row with $p$ false and $q$ true breaks both.

The small numbers in $A_1,\dots,A_n$ only count the premises: the first, and so on up to the last. The second line is true because $\Leftrightarrow$ gives T in the rows in which both sides agree. If they agree in all rows, the column has only T.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Tautology | The timetable in the golden frame | It is always true and tells no news |
| Contradiction | The angry pencil beside it | A sentence that no night makes true |
| Valid argument | No night has true signs and a false end | To trust a chain without knowing what its letters mean |
| Modus ponens, modus tollens | An "if" used from its beginning, or from its denied end | The two steps of which most proofs are made |
| The two false forms | Smoke from the soup, wind from the south | To find the weak link in a bad proof |
| Valid and true | Alice's finger on the test button | To look at the premises too, and not only at the chain |

## Think about it

1. Is $(p\Rightarrow q)\lor(q\Rightarrow p)$ a tautology, a contradiction or neither of the two?
2. "There is tea or there is cake. There is no tea. So there is cake." And: "There is tea or there is cake. There is tea. So there is no cake." Which argument is valid? Find a bad row for the other one.
3. "If the night train is full, Vernaxa is in a good mood. She is in a good mood. So the train is full." What is the name of this mistake? There are two ways to change the second sentence so that the argument is valid. Find both, and say which end each of them has.

::: {.answers}
**Answers.** 1. A tautology. The first part is false only when $p$ is true and $q$ is false, and there $q\Rightarrow p$ is true. 2. The first one is valid: if "tea" is false, the "or" needs "cake". The second one is not valid. In the row with tea and cake both premises are true, and the end is false. 3. It is affirming the conclusion. With "The train is full" one may conclude that she is in a good mood, by modus ponens. With "She is not in a good mood" one may conclude that the train is not full, by modus tollens.
:::

## History notes

**The dog at the three roads.** The Greek philosopher Chrysippus told the story of a dog that follows a scent and comes to a place where three roads meet. The dog smells at the first road and at the second, finds nothing, and runs down the third without smelling at it at all. Sextus Empiricus repeated the story when he wrote about animals that can reason. In letters, the thought of the dog is: A or B or C, not A and not B, so C. Oliver and Alice used the same form with two parts at platform 2, when "stuck" fell away.

*Source: Mary Mills Patrick, Sextus Empiricus and Greek Scepticism, Project Gutenberg.*
