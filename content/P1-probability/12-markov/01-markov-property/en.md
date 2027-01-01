---
title: The Book of Prints
form: 2
quote: "I write down where it was. Nobody has ever asked me to write down where it is."
by: "Murloda, keeper of the gong"
---

The tower with the gong has 112 steps. Murloda knew this, and yet she counted them each morning on the way up. A keeper, she said, should have one number in the day that is certain to come out right.

At nine in the evening she struck the gong, and all the doors of the town closed, because the night belonged to a tiger. It was old and polite, and nobody had ever seen it. Before breakfast she climbed up again and waited. At about seven the fog drew one deep breath, and for some minutes the whole town lay below like a tray with cups. Then Murloda put her eye to a brass telescope and looked at five places, one after the other: the garden in the middle, and around it the tea house, the kite loft, the orchard and the ferry. In one of them there was always one print of one paw. She took up her pen and wrote the date and a single word.

![Figure 1. The town from the tower. The garden lies in the middle, and the four other places make a ring around it.](figs/01-en.svg)

On this Monday the word was "garden". It was the 1,201st word in the book.

Oliver and Alice had climbed the 112 steps because Oliver had an idea. If you want to know where the tiger will be tonight, you must count. He sat down with the book, and by the time the tea was cold he had finished. The garden stood there 471 times.

"471 of 1,201," he said. "So tonight it is the garden with that chance, a little less than two fifths. And the same tomorrow night, and every night."

For somebody who has never opened the book, that is a good answer. Alice had opened it, and she was running her finger down the last page.

"The tea house never comes twice in a row," she said. "Not on this page, anyway. The garden often does."

![Figure 2. The last twenty mornings in the book. Each dot is one print.](figs/02-en.svg)

## What comes after the tea house?

So they counted again, this time in pairs. Between 1,201 mornings lie 1,200 nights, and each night leads from one word to the next. Alice made a row for each place. Whenever the print had been there, she looked one line further down in the book and made a mark for the place that came next.

| The print was at | then garden | tea house | kite loft | orchard | ferry | nights |
|---|---:|---:|---:|---:|---:|---:|
| the garden | 235 | 60 | 62 | 47 | 66 | 470 |
| the tea house | 57 | 0 | 66 | 0 | 66 | 189 |
| the kite loft | 59 | 64 | 0 | 56 | 0 | 179 |
| the orchard | 55 | 0 | 51 | 0 | 62 | 168 |
| the ferry | 64 | 65 | 0 | 65 | 0 | 194 |

(The garden has 470 nights and not 471, because nobody knows yet what follows this morning.)

Read along the first row. After a print in the garden, the next one was in the garden again 235 times out of 470, which is half of the nights. Now read along the second row. After the tea house, the garden came 57 times out of 189, and that is only 30 per cent. The tea house itself never came. The orchard, which lies opposite, never came either. From the tea house the tiger had gone to the garden or to a neighbour on the ring, about equally often.

So the last print matters. A coin has forgotten its last throw, and these nights have not. Whoever has read this morning's word knows more about tonight than Oliver's fraction does.

![Figure 3. What came next, as a share of the nights. After the garden and after the tea house the shares are different.](figs/03-en.svg)

## Does it get tired of the garden?

If the last word helps, thought Oliver, then the last two words must help more, and the last ten more still. And he had a theory. This morning the garden, yesterday morning the garden too: by now the tiger must be thoroughly tired of the garden. He would bet a week of washing-up on it.

The book could answer this. They took all nights that began with a print in the garden and sorted them once more, by the word that stood above the garden. If Oliver was right, the garden should follow less often when the tiger had just been there twice.

| Two mornings ago, then the garden | nights | garden again | share |
|---|---:|---:|---:|
| garden, garden | 234 | 113 | 0.48 |
| tea house, garden | 57 | 30 | 0.53 |
| kite loft, garden | 59 | 32 | 0.54 |
| orchard, garden | 55 | 29 | 0.53 |
| ferry, garden | 64 | 31 | 0.48 |

![Figure 4. The share of nights in which the garden follows the garden, sorted by the print before. Each bar ends near one half.](figs/04-en.svg)

The shares are not equal, just as five people who each throw a coin sixty times will hardly all get the same number of heads. But each of them is near one half. After two mornings in the garden the share is 0.48. When the tiger has only just arrived from the ferry, it is 0.48 as well. The book gives no sign that the tiger is tired, or that it remembers at all. (A book of 1,201 lines cannot prove such a thing. It could only have shown that we were wrong.)

Professor Abel had come up the stairs without counting them. He took off his hat and laid it on the open page, so that only the last line looked out from under the brim. Then he raised his eyebrows at Oliver, as if to ask what was missing.

Nothing was missing. As far as the book can tell, that one line says as much about tonight as all the lines above it. This is called the **Markov property**: if you know where the walk stands now, its past tells you nothing more about its next step. The place where it stands is its **state**, and a walk with this property is a **Markov chain**. (There is another one in our book on linear algebra, in tale 9.1: a man with a coin walks between three squares of a city. You do not need it here.)

Oliver had lost his bet, and that evening he began his week at the sink of the tea house. It has a cup for each of its guests, he found, and one more for the tiger, just in case.

::: {.verse}
**The Tired Tiger**

| "It's had the garden twice," he said,
|     "It's bored with every bed.
| Tonight it will go out instead!"
|     The tiger scratched its head.
|
| It looked about and saw a tree,
|     A bench, a watering can.
| "How long I've stayed? Now don't ask me."
|     And so the night began.
|
| It felt the ground beneath its paw,
|     And that was all it knew.
| The garden was the place it saw.
|     It took a coin and threw.
:::

## The rule of the walk

Now one can write a rule in place of a list. After the garden: the garden with one half, and the other half is shared by four places, so each gets one eighth. In the book the four have 60, 62, 47 and 66 nights out of 470, and an eighth of 470 is nearly 59. After one of the four others there are three possibilities, and each gets one third.

| From \ to | garden | tea house | kite loft | orchard | ferry |
|---|:---:|:---:|:---:|:---:|:---:|
| **garden** | 1/2 | 1/8 | 1/8 | 1/8 | 1/8 |
| **tea house** | 1/3 | 0 | 1/3 | 0 | 1/3 |
| **kite loft** | 1/3 | 1/3 | 0 | 1/3 | 0 |
| **orchard** | 1/3 | 0 | 1/3 | 0 | 1/3 |
| **ferry** | 1/3 | 1/3 | 0 | 1/3 | 0 |

Murloda looked at the table for a long time. She said that this was a supposition, since nobody had asked the tiger. It was a supposition that fitted 1,200 nights, and she would use it until the book complained.

The table is called the **transition matrix**, and its name is $P$. The row says where the walk is, the column says where it goes, and $P(\text{garden},\text{orchard})=\tfrac18$ is read "from the garden to the orchard with one eighth". No number is negative, and each row adds up to $1$, because the tiger must be somewhere tomorrow.

![Figure 5. The same rule as a map. From the garden the tiger stays with 1/2. Every blue arrow has the chance 1/3, and every orange arrow out of the garden 1/8.](figs/05-en.svg)

With this table one can compute the chance of a whole story. This morning the print is in the garden. How likely is it that the next three words are garden, tea house, kite loft? The first step has the chance $\frac12$. If it has happened, the tiger is in the garden, and the second step has the chance $\frac18$. If this has happened too, it is at the tea house, and the third step has the chance $\frac13$, whatever came before. So we take one half, then an eighth of this half, then a third of this eighth. That is the rule for "and then" from Chapter 2, and it says: multiply.

$$\tfrac12\cdot\tfrac18\cdot\tfrac13=\tfrac1{48}$$

The Markov property stands in the words "whatever came before". Without it the table would need a new row for each past.

## The ferry that remembered

But that was the evening. In the morning Oliver was so fond of the hat that he wanted to lay it on everything. He went down to the river and began a book of his own. Every quarter of an hour he wrote down where the boat was: at the town bank, in the middle of the water, or at the far bank. By noon he had this:

$$\text{town, middle, far, middle, town, middle, far, middle, town}$$

He covered all lines except one. The line said "middle". Where will the boat be in a quarter of an hour? His table said: at the town bank with one half, at the far bank with one half. The ferryman would have laughed. If the boat has come from the town, it is going to the far bank. Here the line above the last line decides everything, and the hat hides it.

![Figure 6. The boat stands in the middle both times. Where it goes next depends on where it came from.](figs/06-en.svg)

So not everything that walks is a Markov chain. For the walk of the boat, "middle" says too little. But look what happens if Oliver writes down a little more, "middle, outward bound" and "middle, homeward bound". Now the last line is enough again, because the one piece of the past that matters has become a part of the state. So before you ask whether something has a memory, ask what you write down.

## The road so far

![Figure 7. From the book to the rule, and what the rule can do.](figs/07-en.svg)

A chain has one more habit that will be useful to us. Tear out all pages up to this morning, and start a new book with the word "garden". The new book cannot be told from the continuation of the old one, except by its number of pages. Wherever a Markov chain stands, it may as well be starting there.

::: {.verse}
**The Hat on the Book**

| A thousand mornings, line on line,
| Lie underneath this hat of mine.
| One line looks out below the brim.
| It names a garden, wet and dim.
| From there the chance is half to stay,
| And half to share, an eighth each way.
| So close the book, but leave a crack.
| The road goes on. It won't look back.
:::

When Oliver had climbed the tower again, somebody was coming up behind him, counting aloud and getting it wrong. It was the carter, with a letter from the school. On Wednesday the smallest class wanted to have its breakfast beside a fresh print. For this the benches had to go to one of the five places. There was only one cart, and it was free tomorrow at dawn, before the telescope could see anything, and then not again.

Murloda could tell him what this morning's word says about Tuesday. But he had asked about Wednesday. What does a print say when two nights lie in between?

## The mathematical secret

> A **Markov chain** is a sequence of random places $X_0,X_1,X_2,\dots$ in a countable set of states, such that for all states and all $n$
>
> $$\mathbb P(X_{n+1}=j\mid X_n=i,\ X_{n-1}=i_{n-1},\ \dots,\ X_0=i_0)=P(i,j),$$
>
> whenever the condition on the left has a positive chance.
>
> **Transition matrix:** $P(i,j)\ge0$, and each row has the sum $\sum_jP(i,j)=1$.
>
> **Chance of a path:** $\mathbb P(X_1=i_1,\dots,X_n=i_n\mid X_0=i_0)=P(i_0,i_1)\,P(i_1,i_2)\cdots P(i_{n-1},i_n)$.
>
> **Starting afresh:** if $X_n=i$ is given, then $X_n,X_{n+1},\dots$ is again a Markov chain with the matrix $P$, started at $i$, and what came before $n$ does not matter for it.

How to read the signs: "countable" means that one can number the states 1, 2, 3 and so on, even if the list never ends. Our five places are such a set. $X_n$ is the place after $n$ nights, and $X_0$ is the place at the start. $\mathbb P(A\mid B)$ is the chance of $A$ if we know $B$. The letters $i$ and $j$ stand for places, and $i_0,i_1,\dots$ are the places of one particular story. The dots between the factors say "and so on". Here the rule $P$ is the same for every night. There are also chains whose rule changes with the time, but we leave them alone.

The Markov property does not say that the nights are independent. Tonight's place depends on this morning's. It says that the past works on the future only through the present.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| State | The last word in the book | All that you need for the next step |
| Markov property | The hat on the page | Forget the past if you know the present |
| Transition matrix | A row for "from", a column for "to" | Keep the whole rule on one page |
| Chance of a path | $\frac12\cdot\frac18\cdot\frac13$ | Compute the chance of a story |
| A larger state | "Middle, outward bound" | Give a boat back its missing memory |

## Think about it

1. This morning the print is at the kite loft. What is the chance that it is at the orchard tomorrow and in the garden the day after? And that it is at the kite loft on both of the next two mornings?
2. After "garden, tea house" the garden followed 15 times out of 60 in the book. After "kite loft, tea house" it followed 25 times out of 64, and after "ferry, tea house" 17 times out of 65. Does the tiger remember after all?
3. Bodmur writes down each evening how many keys are missing from the wall of his hotel. Is the number of missing keys enough to know the chances for tomorrow? What would you ask him?

::: {.answers}
**Answers.** 1. The first story has the chance $\frac13\cdot\frac13=\frac19$. The second one has the chance $0$, because from the kite loft the tiger never stays. 2. The shares are $0.25$, $0.39$ and $0.26$, and the rule says $0.33$. In sixty nights with the chance $\frac13$, twenty are expected, and the standard deviation is $\sqrt{60\cdot\frac13\cdot\frac23}\approx3.7$ (this measure of the usual distance from the mean is explained in Chapters 4 and 5). So $15$ is less than one and a half standard deviations below the mean. The other two are nearer to their means, which are $21.3$ and $21.7$. All this happens often enough, and the book gives no good reason to look further back. 3. It depends on the guests. If each guest stays a fixed week, you must also know how long each one has been there, and the number is not enough. If each guest leaves on any morning with the same chance, whatever came before, and the arrivals do not look at the past either, the number is enough.
:::

## History notes

**Twenty thousand letters of a poem.** On 23 January 1913, Andrei Markov gave a lecture at the Academy of Sciences in St Petersburg. He had taken 20,000 letters of Pushkin's novel in verse, *Eugene Onegin*, and asked of each one only whether it was a vowel or a consonant. He found 8,638 vowels, which is a share of 0.432. After a vowel, another vowel followed with the share 0.128, and after a consonant with 0.663. So the letters depended on each other. Like Alice, he then counted what follows two given letters. He wrote each hundred letters into a square of ten rows and ten columns.

*Source: A. A. Markov, "An Example of Statistical Investigation of the Text Eugene Onegin Concerning the Connection of Samples in Chains", 1913, translated in Science in Context 19 (2006).*

**Why chains?** Markov first studied such sequences in a paper of 1906. Its title says what he was after: he wanted to extend the law of large numbers to quantities that depend on each other. In the year of his lecture on Onegin, Russia celebrated 300 years of the Romanov family. Markov organised a celebration too. It was for the law of large numbers, which was 200 years old.

*Source: MacTutor, "Andrei Andreyevich Markov"; D. A. Levin, Y. Peres and E. L. Wilmer, "Markov Chains and Mixing Times", notes to Chapter 1.*
