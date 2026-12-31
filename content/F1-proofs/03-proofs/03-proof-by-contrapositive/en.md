---
title: The Bridge from the Other Side
form: 2
quote: "I took the short way. That is why I am late."
by: "The ferryman, in the visitors' book"
---

The ferry over the gorge is a basket on a rope, and it takes one person or two cats. Alice climbed in on the third morning, because she could not look at that square root any longer. Oliver was still holding it. It was given that $n^2$ is even, so $n^2=2k$, and he wanted to know if $n$ is even. So he had taken the root, and $n$ was $\sqrt{2k}$. He turned it this way and that way. It had no handle on any side.

From the basket everything looked different. Alice swung over the river, with the near bank behind her and the far bank in front, and there was a thought that would not leave her alone. A bridge has two ends. Nobody can see, when it is finished, on which side the builder began.

She got out on the far bank and picked up a plank. But what stands on the far bank before anything is proved? And if one starts over there, is it still the same bridge?

![Figure 1. Alice goes over by the ferry. On this side stands what is given, on that side what is wanted.](figs/01-en.svg)

## What a dry deck knows

She found the first part of the answer in Ponver's logbook, which hung there on a nail. Each morning he writes down whether it rained in the night, but in the night he is asleep. He only looks out of the window at the deck. There is no roof over it, and after rain it stays wet until the morning. So one thing is sure: *if it rains, the deck is wet.* One morning the deck was dry. So he wrote: no rain.

::: {.verse}
**The Dry Deck**

| All night I slept, and did not peep
|     To see if rain came by.
| No need to lie awake and keep
|     A watch: the deck is dry.
|
| A wet deck would have told me less,
|     A wet deck tells a tale
| With two beginnings: rain, I guess,
|     Or Ponver and his pail.
:::

He had taken his sentence and walked through it from the back: *if the deck is dry, it did not rain.* Is that the same sentence or a new one? One can find out by asking what each of them forbids. A night can go in four ways.

| The night | "If it rains, the deck is wet" | "If the deck is dry, it did not rain" | "If the deck is wet, it rained" |
|---|---|---|---|
| Rain, wet deck | possible | possible | possible |
| Rain, dry deck | **forbidden** | **forbidden** | possible |
| No rain, wet deck | possible | possible | **forbidden** |
| No rain, dry deck | possible | possible | possible |

The first two sentences forbid the same night and no other: the night in which it rains and the deck stays dry. So whoever has proved one of them has proved the other, without another nail. The second one is called the **contrapositive** of the first. One puts "not" before both halves and lets them change places.

The last column is another matter. It forbids a night that comes each week, because on Saturday evening Ponver washes the deck with a pail. "If the deck is wet, it rained" is the **converse**. It has the same words in the other order and without "not", and it can be false while the first sentence is true.

![Figure 2. Four nights. The first two sentences cross out the same one. The converse crosses out another one, and that one really happens.](figs/02-en.svg)

## Beginning with "not"

Now Alice knew what stands on the far bank. The order was: *if $n^2$ is even, then $n$ is even.* The near bank is "$n^2$ is even". The far bank is "$n$ is even". She may begin on the far side with the *not* of what is written there. Then she must arrive at the *not* of what is written on the near side:

*If $n$ is not even, then $n^2$ is not even.*

Oliver shouted across that this was no help, because now there were two things that one did not have, and before there had been only one. But look at what one can do with them. From "$n^2$ is even" he had got only his root, as smooth as a ball. But a number $n$ that is not even is odd, and so $n=2k+1$, and one can square that. They had even done it already, over the biscuits in 3.2: the square of an odd number is odd.

| Side $n$ | Tiles $n^2$ | Is $n^2$ even? | Is $n$ even? |
|---:|---:|---|---|
| 3 | 9 | no | no |
| 4 | 16 | yes | yes |
| 5 | 25 | no | no |
| 6 | 36 | yes | yes |
| 11 | 121 | no | no |
| 12 | 144 | yes | yes |

The table is only for the eyes. The bridge is this, and it has three planks:

1. Let $n$ be an integer that is not even. Then $n$ is odd.
2. The square of an odd number is odd (3.2). So $n^2$ is odd.
3. So $n^2$ is not even.

That is "if not Q, then not P", and it is as good as "if P, then Q". This way is called a **proof by contrapositive**. So an even square has an even side, and the platform can be built. Ponver came over in the basket, which groaned, and he went along the three planks with his pencil. At the first one he stopped, and his lips moved. Then the bell rang for soup, and he forgot what he had wanted to say.

![Figure 3. On each bank the upper line is the order, and the lower line is its "not". Alice starts on the right, so the planks are read from right to left.](figs/03-en.svg)

## A good bridge to the wrong place

Oliver had not been idle. While Alice was over there he had built too, and he was proud, because his bridge had cost him one line. Let $n$ be even, so $n=2k$. Then

$$n^2=4k^2=2(2k^2),$$

and so $n^2$ is even. Each step is right. Ponver walked over it and it did not even creak. He was looking around on the other side, and he asked where the platform was.

Oliver had proved: *if $n$ is even, then $n^2$ is even.* That is the converse of the order. The builder of the platform knows that $n^2$ is even, and he stands at the other end. For him this bridge begins in the wrong place, and it goes only one way.

But his bridge was not wasted. Here the converse is true as well, and now both directions were there: from $n$ to $n^2$ by Oliver, from $n^2$ to $n$ by Alice. When one has both, one may say "$n$ is even **if and only if** $n^2$ is even". It always costs two bridges.

And in general one cannot trust the way back. If a number is a multiple of $4$, then it is even. The way back is false: $6$ is even, and it is not a multiple of $4$.

![Figure 4. Oliver's bridge and Alice's bridge. Each goes one way, and together they carry "if and only if".](figs/04-en.svg)

## Two ropes

In the afternoon there was a gap of $2$ metres to be spanned with two ropes, tied end to end. (The knot is so small that nobody counts it.) If the ropes reach across, then at least one of them must be $1$ metre long or longer. Everybody nods at that. But what does it lie on? Call the lengths $x$ and $y$. Given is $x+y\ge2$. Wanted is "$x\ge1$ or $y\ge1$".

From the front there is no good beginning, since one does not even know which of the two ropes will be the long one. So go to the other side. What is the *not* of "$x\ge1$ or $y\ge1$"? Oliver said at once: "One of them is shorter than $1$ metre." It sounds right. But then take ropes of $0.5$ and $1.6$ metres. One of them is shorter than $1$, and still the wanted sentence is true, because the other one is long. Of a sentence and its "not", exactly one is true, never both and never neither. So this was not the "not".

"At least one is long" fails only if *neither* is long. Under the "not" the word "or" has turned into "and":

*Not ($x\ge1$ or $y\ge1$)* is the same as *$x<1$ and $y<1$.*

So now there are two things to use instead of one. Both ropes are shorter than $1$ metre. Then together they are shorter than $1+1=2$ metres, so $x+y\ge2$ is false, and they do not reach across.

![Figure 5. If both ropes are shorter than 1 metre, a hole stays open. So if there is no hole, one of them is 1 metre or longer.](figs/05-en.svg)

When does one take the basket? Ponver has painted a small table on its side.

| What you see | Why the other side is better |
|---|---|
| The given thing gives no hold, as "$n^2$ is even" | "$n$ is odd" is an equation that one can use |
| The goal has an "or" in it | Under "not" it becomes "and", and that gives two things |
| The goal says "not", as "$n$ is not even" | On the other side stands "$n$ is even", and that is an equation |

It does not help if the *not* of the goal is just as hard to use as what was given. And it is no proof at all if one forgets one of the two "nots", or forgets to let the halves change places.

## The road so far

![Figure 6. What the order lies on. The left foot is the work, and the right foot is the rule that lets one begin on the other side.](figs/06-en.svg)

Alice went home over the three planks, and nobody who watched her could tell that they had been laid from the far end. The basket swung home empty, and on its side one could read:

::: {.verse}
**To Whom It May Concern**

| If what you have is smooth and round
| And gives no hold, then change your ground.
| Go over, take the "not" in hand,
| And build until "not" comes to land.
| It is the bridge you wished to make.
| But mind one thing, for safety's sake:
| To turn the sentence, end for end,
| Gives you another bridge, my friend.
:::

Near the toll house stood a square frame that wobbled, and its sides were exactly $1$ metre long. It needed one beam from corner to corner. Ponver has a saw that cuts each length that can be written as a fraction, and he said that no order had ever beaten it. The beam must have a length whose square is $2$. Oliver tried $\tfrac75$, and it was a hair too short. He tried $\tfrac{17}{12}$, and it was a hair too long. How many more fractions would he have to try?

## The mathematical secret

> The **contrapositive** of "if P, then Q" is "if not Q, then not P". The two are **equivalent**: they are true together or false together. To prove the first, one may prove the second.
>
> $$(P\Rightarrow Q)\iff(\lnot Q\Rightarrow\lnot P)$$
>
> **Theorem.** Let $n$ be an integer. If $n^2$ is even, then $n$ is even.
>
> **The rule for "or".** "Not (A or B)" means "not A, and not B".

How to read it: the sign $\Rightarrow$ is read "implies", and $\lnot$ is read "not". The sign $\iff$ is read "if and only if". Chapter 1 has all of them. The reason is the table of the four nights: both sentences are false only when P is true and Q is false.

Three sentences look like relatives of "if P, then Q", and one of them is really the same.

| Sentence | Name | The same as the first? |
|---|---|---|
| If not Q, then not P | contrapositive | yes, always |
| If Q, then P | converse | no, it needs its own proof |
| If not P, then not Q | inverse | no, it is true only when the converse is true |

For the rain the last one says: "if it does not rain, the deck is not wet." The Saturday with the pail makes it false, and the same Saturday makes the converse false. That is no accident, because the last one is the contrapositive of the converse.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Contrapositive | A dry deck means no rain | To begin on the other bank |
| Converse | A wet deck, and Ponver's pail | To know what has not been proved |
| If and only if | Two bridges, one for each way | To go there and back |
| Even square, even side | A platform laid in pairs | To get from $n^2$ to $n$ |
| "Not (A or B)" | Neither rope is long | To get two things to hold |

## Think about it

1. Say the contrapositive of "if somebody is in the basket, then the rope is tight". Then say the converse. Which of the two do you believe, if the first sentence is true?
2. "If $n^2$ is a multiple of $4$, then $n$ is a multiple of $4$." It looks like the theorem of this tale. Is it true?
3. Three baskets hold $100$ apples together. Show that one of them holds at least $34$.

::: {.answers}
**Answers.** 1. Contrapositive: if the rope is not tight, then nobody is in the basket. This is as sure as the first sentence. Converse: if the rope is tight, then somebody is in the basket. This may be false, because the basket can be full of planks. 2. No. For $n=2$ the square is $4$, a multiple of $4$, and $2$ is not. The same happens with $6$ and $36$. 3. From the other side: suppose that no basket holds $34$ or more. Then each one holds at most $33$, and together they hold at most $99$. That is not $100$.
:::

## History notes

**The dog that did nothing.** In Arthur Conan Doyle's story "Silver Blaze" a famous horse is taken from its stable at night. Two lads sleep in the loft, and a dog is kept there too. Sherlock Holmes speaks of "the curious incident of the dog in the night-time". The inspector answers that the dog did nothing in the night-time, and Holmes says that this was the curious incident. Somebody had come in and led out a horse, and the dog had not barked enough to wake the lads. So the midnight visitor was somebody whom the dog knew well. It is a dry deck: if a stranger comes, the dog barks. It did not bark, so it was no stranger.

*Source: Arthur Conan Doyle, "The Memoirs of Sherlock Holmes", Project Gutenberg, eBook 834.*

**A tunnel from both ends.** On the Greek island of Samos there is a water tunnel from the sixth century BC. It is $1036$ metres long and goes through a hill of limestone. Two teams dug it, one from each side, and they met in the middle with only a small error. No text tells how the builders kept the direction, and people have argued about it for a long time.

*Source: Tom M. Apostol, "The Tunnel of Samos", Engineering and Science, no. 1, 2004, California Institute of Technology.*
