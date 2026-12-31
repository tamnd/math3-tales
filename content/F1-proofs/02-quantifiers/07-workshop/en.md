---
title: The Bench behind the Shop
form: 2
quote: "Every jar has a lid. It is only never the lid in your hand."
by: "Note on Kennax's pantry shelf"
---

On Sundays the shop of Kennax is shut. But she leaves the back door open, and then the bench there is free. Among the files stand three empty jam jars, on the wall hangs a table with five rows and five columns, and Euclid lies all day on top of the cupboard, where nobody can reach him. Whoever is bored may try something.

## The laboratory

### 1. Two papers and a pencil

Five keys are the rows, and five doors are the columns. A dot means that the key opens the door. This time no lock tells you where the dots go. You put them in yourself. Paper A says *for every door there is a key*. Paper B says *there is a key for every door*, and as on Thursday it is read in the order of the words: one key for all doors. Paper A must stay true, and paper B must stay false.

::: {.play #two-papers}
![](figs/01-en.svg)

**How many dots can the table hold while paper A is true and paper B is false?** Say your guess first. Then put dots in and take them out until you believe it.

On paper it goes like this. Take the empty table below, or draw a larger one, and use beans as dots. After each bean ask two questions. Is there a bean in every column? Is some row full?
:::

|  | $8$ | $9$ | $10$ | $11$ | $12$ |
|---|---|---|---|---|---|
| A | | | | | |
| B | | | | | |
| C | | | | | |
| D | | | | | |
| E | | | | | |

The answer stands after the third game, so that you do not see it before you have made your guess.

### 2. Jars, lids and a dinner plate

You need three jars of different widths, their lids, and a plate. Mix up the lids. Now take two sentences about a jar and a lid: *the lid fits the jar* and *the lid covers the jar*, that is, it lies on top and leaves no opening. For each of them ask both questions: has each jar a lid? Is there one lid for all jars? What do you expect?

![Figure 1. Three jars and three lids, 5, 7 and 9 centimetres wide. On the left the lid fits. On the right it covers, and then the largest lid has a full row.](figs/02-en.svg)

| Sentence | Each jar has a lid | One lid for all jars |
|---|---|---|
| The lid fits the jar | true | false |
| The lid covers the jar | true | true, the widest one |

The two questions are the same in both lines, and the answers are different. So the order alone does not decide whether the strong sentence is true. One must look into the table. A lid covers everything that is not wider than it is, and among three lids there is a widest one. The dinner plate covers all three as well, and it has never fitted anything.

Now think of a shelf without an end, with jars of $1$, $2$, $3$ centimetres and so on. Each jar has a lid that covers it. But no lid covers them all, and no plate does either. Each of them has some width, and further along the shelf stands a wider jar. With endless rows there need not be a widest one.

### 3. The duel of the fingers

Two people play, each with one hand. A hand shows $0$ to $5$ fingers. You agree on a rule, for example *together there are five*. Oliver wins if the rule holds, and Alice wins if it does not. Play it once so that Alice shows her hand first, and once so that Oliver begins. With which rules can he always win?

![Figure 2. All hands of the duel. A mark means that the rule holds. On the left each column has a mark. On the right the row of the closed fist is full.](figs/03-en.svg)

| Rule | Oliver second: can he always win? | Oliver first: can he always win? |
|---|---|---|
| Together there are five | yes | no |
| The sum is even | yes | no |
| The product is $0$ | yes | yes, with a fist |
| The product is odd | no | no |

If Oliver is second, he needs an answer to each of her hands. If he is first, he needs one hand against all. With *together there are five* he shows whatever is missing, but only if he has seen her hand. With *the sum is even* he shows as many as she does, for twice a number is even. If he must begin, she shows one finger more than he does, or one less if he shows five, and the sum is odd. With *the product is $0$* he makes a fist and can shut his eyes. And with *the product is odd* it is Alice who makes the fist, and nothing helps him.

### The answer to the first game

| The table | Dots | Paper A | Paper B |
|---|---:|---|---|
| One row is full, the rest is empty | $5$ | true | true |
| One dot in each row and in each column | $5$ | true | false |
| Thursday evening | $13$ | true | false |
| One gap in each row, all in the same column | $20$ | false | false |
| One gap in each row, not all in one column | $20$ | true | false |
| Only one gap in the whole table | $24$ | true | true |

One might say $24$, because one gap seems enough to spoil everything. But one gap spoils only its own row, and the four other rows are full. Paper B is false only if *each* row has a gap. That takes five gaps, and $25-5=20$. So with $21$ dots there is always a full row, wherever they lie. And if you put all five gaps into one column, this door has no key at all.

There is one line that you will not find. A table with paper A false and paper B true does not exist, for a full row has a dot in each column.

## Puzzles

The first ones are easy. For the last three take a chair.

1. The domain is the six faces of a die. What is the truth set of "$x$ is even and greater than $3$"? And of "$x$ is even or greater than $3$"?
2. The same domain. Which are true? *For all $x$: $x^2<40$.* *There is an $x$ with $x^2=2x+3$.* What did you have to do for each of them?
3. Say the opposite without "not all": *Every child in this street has a bicycle.* *There is a month with more than $31$ days.* *Every red key opens door $9$.*
4. Oliver's sock drawer is empty. Which are true? *All socks in it are clean.* *All socks in it are dirty.* *There is a clean sock in it.*
5. The domain is the whole numbers. True or false? *For each $x$ there is a $y$ such that $x+y$ is even.* *There is a $y$ such that for each $x$ the sum $x+y$ is even.* *For each $x$ there is a $y$ with $xy=1$.* *There is a $y$ such that for each $x$: $xy=x$.*
6. Anna, Ben and Cara stand in a triangle. An arrow from one to another means "likes". Draw arrows so that this is true: *each one likes at least one of the others*. And this is false: *there is one whom both of the others like*. In how many ways can one do it?
7. Someone puts exactly one dot into each column of the table of five by five. In how many ways can one do it? In how many of them is paper B true?
8. Show that a set of numbers has at most one largest number. Has every set of numbers one?
9. For the small window: *for each natural number $n$ there is a natural number $m$ with $m=2n$*. What do you hand over? Why can one not hand over anything for the other order?

::: {.answers}
**Answers.**

1. $\{4,6\}$ and $\{2,4,5,6\}$.
2. Both are true. For the first one must look at all six, and the largest square is $36$. For the second one witness is enough: $x=3$, with $9=6+3$.
3. *There is a child in this street without a bicycle. Every month has at most $31$ days. There is a red key that does not open door $9$.*
4. The first two are true, because nobody can find a counterexample in an empty drawer. The third is false, for it would need a sock.
5. True: take $y=x$, and $x+x$ is even. False: whatever $y$ is, $x=y+1$ gives the odd sum $2y+1$. False: for $x=0$ the product is always $0$. True: $y=1$ works for all $x$.
6. In two ways. An arrow starts at each of the three, so there are at least three arrows. At most one arrow ends at each, so there are at most three. So there are exactly three, one from each and one to each, and they form a circle: Anna likes Ben, Ben likes Cara, Cara likes Anna, or the other way round.
7. For each of the five columns there are five places, so there are $5\cdot5\cdot5\cdot5\cdot5=3125$ ways. Paper A is always true. Paper B is true only if all five dots lie in the same row, and that happens in $5$ ways.
8. Let $b$ and $c$ both be largest numbers of the set. Then $b\ge c$, that is, $b$ is at least as large as $c$, because $b$ is largest. And $c\ge b$, because $c$ is largest. So $b=c$. But the natural numbers have no largest one, since $n+1$ is larger than $n$. "At most one" is true for them, and "at least one" is false.
9. A mill that takes $n$ and gives a parcel with the witness $2n$ and the reason that $2n=2n$. In the other order there would have to be one $m$ for all $n$. For $n=0$ it must be $0$ and for $n=1$ it must be $2$, and one number cannot be both.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| When does a sentence with a hole become true or false? | When something from the domain goes into the hole, or a quantifier closes it | Another domain can give another answer |
| How does one show "there is"? | With one witness | Trying many in vain does not show that there is none |
| How does one show "for all"? | Try each one, or give a proof for an arbitrary one | A hundred good examples are not enough, and over an empty domain it is always true |
| What is the opposite? | "For all" becomes "there is", "there is" becomes "for all", and the "not" moves inside | The opposite of "all" is not "none" |
| Does the order matter? | Yes: what stands further right may depend on what stands before it | From "one for all" follows "for each one", but not the other way round |
| How does one show "exactly one"? | A witness, and then: let there be two, and they are equal | "None" keeps the promise "at most one" |
| What does a proof look like at the window? | "There is" is a parcel, "for all" is a mill | The clerk does not know what you meant |

::: {.verse}
**The Street by Night**

| One open door, and "some" is true.
| One stubborn door, and "all" must fall.
| To say that all will open, you
| Must try each door from wall to wall.
|
| Who hears the number of the door
| And chooses then can choose it right.
| Who has to pick a key before
| Walks up and down the street all night.
:::

## The next door

In the evening Kennax oiled the hinges, and Oliver was allowed to clean the shop sign. Under the old pencil word *All?* he found something new, in the same small and polite hand. *If you add two odd numbers, you always get an even one.*

That was a boast, and he knew what to do with a boast. He looked for the one bad key. $1+1=2$ is even. $3+5=8$ is even. $7+9=16$ is even, and so is $11+25=36$. He took larger ones, and he took $11$ with itself. By supper he had filled two sheets, and each line had come out even.

![Figure 3. Pairs of odd numbers and their sums. The lantern reaches a few of them, and the row goes on without an end.](figs/04-en.svg)

"So it is true," he said, and he heard it himself. Two sheets of good lines are not *all* lines. At door $7$ he had carried a cake tin full of keys, and $43$ cuts had not been in it. There one could at least have filed all $64$. But nobody can file all the odd numbers.

Kennax put out the lamp. For a locksmith, she said, the matter ended here. To get from a few numbers to all of them one would need a bridge, and she knew a man who built bridges. Alice stayed a little longer in front of the sign. One bad key catches a boaster. But how does one show that something holds for all, when all is too many to try?
