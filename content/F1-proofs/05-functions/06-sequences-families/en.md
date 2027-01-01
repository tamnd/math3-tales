---
title: The Row That Goes On
form: 2
quote: "I have reached the sea. Please send more hooks."
by: "The builder, on the back of the slip"
---

On Saturday, towards evening, the builder was found on the harbour bridge. He was just screwing on hook number 700. Behind him the new brass rail ran back over the bridge, across the fish market, past the church and up the steps of the opera, into the foyer, where it had begun in the morning.

He was a careful man, and in his waistcoat pocket he had a slip in Oliver's handwriting. It said: "New rail for the foyer. Number the hooks 1, 2, 3 and so on." He had done exactly this. Oliver had meant forty hooks. He had written the slip in a hurry, and three small words had stayed in the pencil: "up to forty".

Alice looked along the rail, which was a hundred and forty metres long, and thought that the builder had understood something. If nobody says stop, there is a hook after each hook. What sort of thing is a row that goes on for ever?

## A rule for each number

No builder can finish such a row, and no paper is long enough to write it down. Yet one can say all about it in one line. The hooks have the same distance from each other, 20 centimetres. So hook $n$ is $20n$ centimetres from the wall.

| Hook $n$ | 1 | 2 | 3 | 40 | 700 |
|---|---:|---:|---:|---:|---:|
| Place, in centimetres | 20 | 40 | 60 | 800 | 14000 |

For each number there is exactly one answer. This is a function, as in section 5.1, and its domain is made of the numbers 1, 2, 3 and so on. A function on these numbers is called a **sequence**. It does not matter that nobody has asked for hook 1000000 yet. The rule has its answer ready, and this is what "and so on" promises.

For a sequence one writes the number small and low: $a_n$ instead of $a(n)$. One reads it "a n". Many sequences begin with $a_0$, because 0 is a natural number too. Ours begins with 1, for the simple reason that hooks do.

![Figure 1. The rail from the foyer to the harbour bridge. The slip did not say where it should end.](figs/01-en.svg)

::: {.verse}
**And So On**

| "And so on" stood upon the slip,
| so on and on he went,
| past church and market to the bridge,
| for that was what it meant.
|
| And he would still be out there now
| through Monday's rain and hail,
| had Alice not come down to set
| an ending to the rail.
:::

If one draws the sequence, one gets a point above each number, and nothing between them. There is no hook two and a half. Oliver wished to join the points with a line, since it looked so bare. But the line would say that something hangs in the gaps.

![Figure 2. The places of the first six hooks. The graph is made of single points, because the domain has only the numbers 1, 2, 3 and so on.](figs/02-en.svg)

## A row is not a heap

In the foyer the builder had made something else, on the short piece of wall opposite: two rows of small signs. "Signs: coat and umbrella," said the back of the slip. So he had painted a coat for hook 1, an umbrella for hook 2, a coat for hook 3, and always in turn. In the lower row he had begun with the umbrella, because the brush was still blue.

Oliver checked them. In the upper row there were coats and umbrellas. In the lower row there were coats and umbrellas. So both rows were the same, he said, and he put a tick on his list.

![Figure 3. Two rows of signs. They have the same two pictures, and still they differ at each hook.](figs/03-en.svg)

Then the first guest of the evening came, asked for hook 1 and wanted to know what belonged there. In the upper row it was the coat and in the lower one the umbrella. What Oliver had compared were two **heaps**. The set of values is $\{\text{coat},\text{umbrella}\}$ for both rows, and a set does not know what comes first or how often a thing comes. But a row is a function, and two functions with the same domain and codomain are equal only if they agree at each place. Here they agree nowhere.

So a sequence may go on for ever and still have only two values. With numbers it is the same: $(-1)^n$ gives $1,-1,1,-1$ and so on, if one begins with $n=0$. (The power 0 of a number is 1.)

If one adds the three missing words, the rail has an end, and one gets a function on the numbers from 1 to 40. That is a **finite list**. An ordered pair $(a,b)$ is the smallest interesting one: it says what stands at place 1 and what stands at place 2. That is why $(a,b)$ and $(b,a)$ are different if $a\neq b$, although the sets $\{a,b\}$ and $\{b,a\}$ are equal.

Some rows do not give the place directly. One of them begins with 0 and 1, and then each number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8. To know number 700 here, one has to walk there like the builder. That such a rule really makes exactly one sequence is shown in Chapter 7.

## Boxes with names

Under the counter Loxenn had five boxes for lost things, one for each evening of the week so far.

| Box | What lies in it |
|---|---|
| Monday | a glove |
| Tuesday | nothing |
| Wednesday | an umbrella and a key |
| Thursday | a glove |
| Friday | a hat |

This too is a function. The days go in, and out comes a set of things, on Tuesday the empty set. If the values are sets, one speaks of an **indexed family**. The word "indexed" means that each set has a name tag. The tags need no order and need not be numbers: here they are days.

What does one gain by this? Monday and Thursday have the same value, the set $\{\text{glove}\}$. A mere heap of the sets would show it only once, and nobody could tell on which evenings a glove was lost. The family tells it. And one can still ask about all boxes together, as in Chapter 4. The union says what was lost in the whole week: a glove, an umbrella, a key and a hat.

![Figure 4. A family of sets. Each evening has a box, and the box is a set of lost things.](figs/04-en.svg)

## How many evenings are possible?

Professor Abel had walked along the rail from the harbour, and he arrived with a question. Three coats, two hooks, and hooks may be shared. In how many ways can the coats be hung up?

Oliver said six, because three times two is six. Alice began to draw, and there were eight.

![Figure 5. All ways to hang three coats on two hooks.](figs/05-en.svg)

One need not draw them. The first coat has 2 possibilities. Whatever it does, the second has 2 again, and so has the third: $2\cdot2\cdot2=8$. Oliver had multiplied the coats with the hooks, but each coat makes a choice of its own, and choices are multiplied with each other. For $m$ coats and $n$ hooks this gives $n\cdot n\cdots n$ with $m$ factors, that is $n^m$.

An evening without any coat looks like a difficult case. How many ways are there to hang up nothing? One: the rail stays as it is, and nobody has done anything wrong. The formula says the same: $n^0=1$.

If no hook may be shared, the choices shrink. For three coats and five hooks the first has 5, the second 4 and the third 3. That makes $5\cdot4\cdot3=60$ ways out of $5^3=125$. There is one factor for each coat, so with $m$ coats the last factor is $n-m+1$, here $5-3+1=3$.

And if one asks for each of three coats only "does it stay here or go home?", then each choice is a function to $\{0,1\}$, with 1 for staying. Each of these functions belongs to exactly one set of coats that stay. So a set with 3 elements has $2^3=8$ subsets. This is the number from Chapter 4, and now one sees where the power comes from.

The secret number of a bank card is such a list: four places with ten digits, so $10^4=10000$ possibilities. If no digit may come twice, only $10\cdot9\cdot8\cdot7=5040$ are left. Whoever forbids repetitions makes the number easier to guess.

## The road so far

![Figure 6. Rows, lists and families, and how many functions there are.](figs/06-en.svg)

::: {.verse}
**The Row and the Heap**

| Tip out the row upon the floor,
| and you have got a heap.
| It tells you what there is, no more.
| Its order will not keep.
|
| A row knows what comes first and next
| and what is at each place.
| Two rows are equal only if
| they match in every case.
:::

The rail was cut off behind hook 40, and the harbour kept the rest as a railing. Oliver wrote the three words on the slip, for next time. When he came back to the counter, a small window with a grille had been put there for Sunday. A clerk was to sit behind it, and to check all rules before Loxenn went away for good. It was said of him that he knew only two words, "yes" and "no". How does one convince somebody like this?

## The mathematical secret

The sign $\mathbb N$ stands for the set of the natural numbers 0, 1, 2 and so on. The letter $\chi$ is the Greek "chi". For a set $S$ of coats, $\chi_S$ is the list of answers to the question "does it stay here?": 1 for each coat in $S$, and 0 for each other coat.

> **Sequence.** A sequence in a set $A$ is a function $a:\mathbb N\to A$. One writes $a_n$ for $a(n)$ and $(a_n)$ for the sequence. If the count begins with 1, the domain is $\{1,2,3,\dots\}$.
>
> **Finite list.** A list $(x_1,\dots,x_n)$ in $A$ is a function from $\{1,\dots,n\}$ to $A$. The pair $(a,b)$ is a list of length 2.
>
> **Family.** An indexed family $(A_i)_{i\in I}$ of sets is a function that gives a set $A_i$ to each $i\in I$. The index set $I$ can be any set.
>
> **Counting functions.** If $|A|=m$ and $|B|=n$, then there are $n^m$ functions from $A$ to $B$. From the empty set there is exactly one, the empty function. The number of injective functions is $n(n-1)\cdots(n-m+1)$ for $1\le m\le n$, and 0 for $m>n$.
>
> **Subsets.** For $S\subseteq A$ let $\chi_S(a)=1$ if $a\in S$, and $\chi_S(a)=0$ if not. The rule $S\mapsto\chi_S$ is a bijection from the subsets of $A$ to the functions $A\to\{0,1\}$. So $A$ has $2^m$ subsets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sequence $a_n$ | The rail to the harbour | To describe an endless row in one line |
| Row and heap | Two rows of coat and umbrella | To see that order and repetition count |
| Finite list | The three words "up to forty" | To treat pairs and lists as functions |
| Indexed family | Boxes for the days of the week | To give a tag to each of many sets |
| $n^m$ functions | Each coat chooses for itself | To count all possibilities |

## Think about it

1. Write the first five terms of $c_n=n^2-n$, beginning with $n=0$. Is this sequence an injective function?
2. How many ways are there to hang two coats on three hooks? In how many of them is no hook shared? In how many is no hook empty?
3. The sequences 1, 2, 1, 2 and so on, and 1, 2, 2, 1, 2, 2 and so on, have the same set of values. At which place do they differ for the first time?

::: {.answers}
**Answers.** 1. The terms are 0, 0, 2, 6, 12. It is not injective, since $c_0=c_1=0$. 2. There are $3^2=9$ ways. In $3\cdot2=6$ of them no hook is shared. In none of them all hooks are used, because two coats cannot fill three hooks. 3. At the third place: there the first has 1 and the second has 2.
:::

## History notes

**A piece of music for 639 years.** In a church in Halberstadt in Germany an organ plays a piece by John Cage. Its title contains the wish "as slow as possible", and there they took this seriously: it is to last 639 years. It started on 5 September 2001 with a rest, so for a long time one heard only the bellows and the wind. The end is planned for the year 2640. The seventeenth change of the sound was planned for 5 August 2026, almost 25 years after the start. A piece of music is a list too. It says what sounds at each moment, and most of the values of this one will be heard by nobody who is alive now.

*Source: John-Cage-Orgel-Stiftung Halberstadt, aslsp.org.*

**A game of chess that need not end.** An old German rule said that a game of chess is a draw if the same series of moves comes three times in a row. Does each game end then? In 1929 Max Euwe, who later became world champion, showed that it does not. He found a sequence of the two signs 0 and 1 in which no block ever comes three times in a row. If one moves two knights out and back for 0, and the two other knights for 1, the game goes on for ever and never breaks the rule. The set of values has only two elements, and it is their order that keeps the game going.

*Source: J.-P. Allouche and J. Shallit, "The ubiquitous Prouhet-Thue-Morse sequence", section 3.2.*
