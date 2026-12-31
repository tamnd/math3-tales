---
title: The Signpost That Did Not Lie
form: 2
quote: "Nobody reads me with dry feet."
by: "The signpost at the crossroads"
---

Oliver took the left road because the sun was shining, and after eleven steps the water ran into his shoes.

He came back to the crossroads, emptied the shoes over the grass and looked at the signpost. *If it rains, the left road is flooded,* it said. Oliver looked at the blue sky. He looked at the road, on which a duck was swimming. Then he took a piece of chalk and wrote below the words, in large letters: THIS SIGN LIES.

"Why?" asked Vernaxa.

There was no rain, and there was a flood. Oliver thought that this was enough. Vernaxa thought that it was a reason to be cross, but not yet a reason to call anyone a liar. Up at the canal somebody had forgotten to close a gate, she said, and so the road was under water. The sign had spoken of days with rain. This was a day without rain, and about such a day the sign had not said one word.

![Figure 1. The crossroads at noon. The sun is shining, and the left road is flooded.](figs/01-en.svg)

## When does one break one's word?

Say that Alice promises, "If it rains, I will bring you an umbrella." On which day has she broken her word? If it rains and she comes with the umbrella, all is well. If it rains and she comes without it, Oliver may complain. If it does not rain, she may bring the umbrella or leave it at home, and he has nothing to complain about.

The same four kinds of day exist for the signpost.

| It rains | The left road is flooded | Has the sign broken its word? |
|:---:|:---:|---|
| yes | yes | no |
| yes | no | **yes** |
| no | yes | no, and this is today |
| no | no | no |

Three kinds of day do no harm to the sign. Only one could make it a liar: a day with rain and a dry road. Whoever wants to scold the sign must bring such a day.

A sentence of the form "if $p$, then $q$" is called an **implication**. It is false in one case only, when $p$ is true and $q$ is false. In the other three cases it is true. One writes $p\Rightarrow q$ and reads "if p, then q" or "p implies q". The part $p$ behind the "if" is the **hypothesis**, and the part $q$ behind the "then" is the **conclusion**.

For one day, then, the sign is one implication $p\Rightarrow q$, and that day decides if $p$ and $q$ are true. The sign itself says more. It says $p\Rightarrow q$ for each day, and one bad day is enough to make it false.

![Figure 2. The four kinds of day. The sign breaks its word on one of them.](figs/02-en.svg)

::: {.verse}
**The Signpost Speaks**

| I told you what the rain would do.
|     I never spoke of sun.
| Today the water's in your shoe,
|     And rain? There has been none.
|
| So show me first a rainy day
|     On which the road was dry.
| Then take your piece of chalk and say
|     In capitals: A LIE.
|
| Till then I stand here, rain or shine,
|     And ask one thing instead:
| Before you scold a word of mine,
|     Look twice at what I said.
:::

## Why "true", and not "no idea"?

Oliver put his shoes on again. He admitted that the sign had not lied. But it had not been tested today either, so why should one call its sentence true? Perhaps on a dry day it has no value at all.

Look at a sentence about numbers: *For each integer $n$: if $n>2$, then $n^2>4$.* The integers are the whole numbers with their negatives, and everybody agrees with this sentence. It is true for a good reason. If $n$ is greater than 2, then $n\cdot n$ is greater than $2\cdot n$, and $2\cdot n$ is greater than $2\cdot2=4$. But "each integer" means each one, so the part behind the colon must also be true for the numbers that are not greater than 2. Alice tried three. For the last one, remember that $(-3)\cdot(-3)=9$.

| $n$ | $n>2$ | $n^2>4$ | If $n>2$, then $n^2>4$ |
|---:|:---:|:---:|:---:|
| 3 | T | T, $9>4$ | T |
| 1 | F | F, $1>4$ fails | T |
| $-3$ | F | T, $9>4$ | T |

The number 1 is a day without rain and without a flood, and $-3$ is a day like today, with a flood and no rain. If one of these rows had an F in the last column, then the whole sentence would be false, although no number breaks it. That is why people agreed on three T and only one F. With this agreement an "if" can speak about all numbers at once, and the numbers that it does not mean do no harm.

![Figure 3. The integers from -5 to 5. No number has an upper mark without a lower mark, and that is all the sentence promises.](figs/03-en.svg)

One thing sounds odd at first. An implication does not say that one thing is the cause of the other. *If 7 is an even number, then the moon is made of soup* is true, because 7 is not even. Nobody will ever need this sentence, but the bell on the board looks only at the lamps. On this road, too, the water came from the canal and not from the clouds.

## One ring in another

Vernaxa keeps a book in which she writes each day whether it rained and whether the road was flooded. One can draw such a book. All days with rain lie in one ring, and all days with a flood lie in another. The sign says that no day of rain lies outside the ring of the floods. So the ring of the rain lies completely inside the ring of the floods.

![Figure 4. The sign as a picture. Today lies in the large ring, but not in the small one.](figs/04-en.svg)

In her book there is no day of rain with a dry road. That speaks well for the sign, but a book of old days is no proof for the days to come. For numbers one can do better, as we have just seen, because there a reason covers all of them.

Now you can also find the mistake that made Oliver's shoes wet. This was his thought:

1. If it rains, the left road is flooded.
2. It is not raining.
3. So the left road is not flooded.

Lines 1 and 2 were true. Line 3 does not follow from them. A point outside the small ring can still lie inside the large one, and in this place Oliver stood with both feet.

## The sentence read backwards

Professor Abel now came along, saw the water, and put up his umbrella. "The road is flooded," he said, "so it has rained."

He had read the sign backwards: if there is a flood, there is rain. This is a new sentence, $q\Rightarrow p$, and it is called the **converse** of $p\Rightarrow q$. The sign does not promise it, and with the values of today it is false. With numbers one sees the difference in one line. *If a number is divisible by 4, it is even* is true, because $4\cdot k=2\cdot(2\cdot k)$. The converse is *If a number is even, it is divisible by 4*, and the number 6 breaks it. For a sentence about all numbers one such number is enough.

The words "only if" are a famous trap here. At the station hangs the rule *You may enter the train only if you have a ticket.* It means that whoever enters has a ticket: enter $\Rightarrow$ ticket. It does not mean that each person with a ticket may enter, for the ticket may be from last year. "If" stands in front of the hypothesis, and "only if" stands in front of the conclusion.

Three more words belong here. The ticket is **necessary** for entering, because without it nobody enters. It is not **sufficient**, because the ticket alone may not be enough. To be divisible by 4 is sufficient for being even, because nothing more is needed. And "unless" means "if not". *We eat outside unless it rains* says: if it does not rain, we eat outside. It leaves open what we do in the rain.

![Figure 5. The numbers from 0 to 12 in two rings. The number 6 is even and is not divisible by 4.](figs/05-en.svg)

Sometimes both directions are true. The last digit of a whole number is 0 if the number is divisible by 10, and also only if it is divisible by 10. For $730=73\cdot10$ one sees both: a factor 10 puts a 0 at the end, and a 0 at the end lets you take a factor 10 out. Then one says "$p$ **if and only if** $q$" and writes $p\Leftrightarrow q$.

| $p$ | $q$ | $p\Rightarrow q$ | $q\Rightarrow p$ | $p\Leftrightarrow q$ |
|:---:|:---:|:---:|:---:|:---:|
| T | T | T | T | T |
| T | F | F | T | F |
| F | T | T | F | F |
| F | F | T | T | T |

The sentence and its converse differ in the two middle rows. The double arrow is true where $p$ and $q$ have the same value. It needs two reasons, one for each direction, and it is easy to forget the second one. "$x^2=1$ if and only if $x=1$" looks harmless, until somebody puts $-1$ for $x$, because $(-1)\cdot(-1)=1$.

Oliver had just wiped his chalk off the sign when the first drops fell. It rained hard for ten minutes. Professor Abel stood dry under his umbrella and was very content with his bad thought.

## The road so far

![Figure 6. One arrow, its converse, and the double arrow that is made of both. "p only if q" is another way to say the first arrow.](figs/06-en.svg)

::: {.verse}
**Which Way the Arrow Flies**

| The arrow flies from "if" to "then".
| It need not fly back home again.
| It breaks on just one kind of day:
| When "if" comes true and "then" won't play.
|
| And where the "if" has not come true,
| There's nothing that it has to do.
| For both ways round you need a pair,
| One arrow here, one arrow there.
:::

Behind the crossroads the ground had turned to mud, and in the mud lay another sign with its face down. Its words were washed off. Beside it a second sign was still standing, and Vernaxa said that the two had always said the same thing in different words. "The same" is easily said. How do you turn an "if" round and keep all that it says?

## The mathematical secret

> **Definition.** The **implication** $p\Rightarrow q$ is false when $p$ is true and $q$ is false. In the other three cases it is true.
>
> **Definition.** The **converse** of $p\Rightarrow q$ is $q\Rightarrow p$. The two are different statements.
>
> **Definition.** The **biconditional** $p\Leftrightarrow q$ is true when $p$ and $q$ have the same value. It says the same as $(p\Rightarrow q)\land(q\Rightarrow p)$.
>
> **Other words for $p\Rightarrow q$.** $p$ only if $q$. $q$ whenever $p$. $p$ is **sufficient** for $q$. $q$ is **necessary** for $p$.
>
> **Unless.** "$p$ unless $q$" means "if not $q$, then $p$", so $\lnot q\Rightarrow p$.
>
> **Custom.** In a definition, "if" means "if and only if".

The double arrow is read "if and only if". A word on the custom: "a number is called even if it is divisible by 2" also says that no other number is called even.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Implication, $p\Rightarrow q$ | A promise about rainy days | To say something about all cases with $p$, and only about them |
| False in one case | Rain and a dry road | To know which case one must look for |
| Truth of an "if" about all | The small ring in the large ring | To see hypothesis and conclusion as places |
| Converse, $q\Rightarrow p$ | The professor's umbrella | A warning: it needs its own reason |
| Only if | The ticket at the train | To find the end of the arrow |
| If and only if, $p\Leftrightarrow q$ | One arrow in each direction | For definitions, and for replacing one condition by another |

## Think about it

1. On the kitchen door stands, "If the light is on, the cook is at home." Which of the four cases makes this sentence false? The light is off. What do you know about the cook?
2. Is "If a number is divisible by 6, it is divisible by 3" true? Write the converse. Is it true?
3. Write as "if, then": (a) "You get cake only if you have washed your hands." (b) "The train leaves at midnight unless the lamp is red."

::: {.answers}
**Answers.** 1. The light is on and the cook is away. If the light is off, you know nothing about the cook, for he may be sitting in the dark. 2. It is true, because $6\cdot k=3\cdot(2\cdot k)$. The converse is "If a number is divisible by 3, it is divisible by 6", and 9 breaks it. 3. (a) If you get cake, then you have washed your hands. (b) If the lamp is not red, then the train leaves at midnight.
:::

## History notes

**An old quarrel about "if".** The Greek logicians already argued about the word "if". Philo taught that such a sentence is false in one case only, when it begins with something true and ends with something false, and that is the table of this tale. Diodorus Cronus wanted more: the sentence must never be able to begin true and end false. For Philo, "if it is day, it is night" is true during the night, because then it begins with something false. For Diodorus it is not true, because it fails when the day comes. An "if" about all numbers at once asks for no exception, much as Diodorus did.

*Source: "Dialectical School", Stanford Encyclopedia of Philosophy.*

**The Hatter knew the converse.** In "Alice's Adventures in Wonderland" by Lewis Carroll, that other Alice says that "I mean what I say" is the same thing as "I say what I mean". The Hatter answers that one might just as well say that "I see what I eat" is the same thing as "I eat what I see". The two sentences are an implication and its converse. If I eat it, I see it. If I see it, I eat it.

*Source: Lewis Carroll, "Alice's Adventures in Wonderland", Chapter VII, Project Gutenberg.*
