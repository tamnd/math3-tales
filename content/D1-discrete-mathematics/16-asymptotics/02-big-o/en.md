---
title: Up to a Factor
form: 2
quote: "Three times as fast as any clerk! What takes your clerk three hundred years is done in only one hundred."
by: "Leaflet in the crate of the reading machine"
---

The crate was opened from the inside, because the machine was so quick that it did not care to wait. It had one glass eye, four small wheels and a whistle. The harbour pilot takes four looks at the numbers of boats in a second, and the machine takes twelve. She put a cushion on her own chair for it and asked it for something that she had wanted to know for years: do two boats in this harbour have the same number? For somebody was getting somebody else's eels.

## Forty whistles

At the front quay there were 40 boats. The machine compared each boat with each boat, and it whistled whenever the two numbers were equal. It whistled forty times. The pilot had already sent for forty policemen when Alice looked at the list. The machine had compared boat 3 with boat 3, boat 8 with boat 8, and so on to the end. Each boat had the same number as itself.

Alice drew a square for a smaller quay with 6 boats. A box stands for one comparison: the boat of the row with the boat of the column.

![Figure 1. All comparisons of 6 boats. The orange ones whistle for nothing, and the grey ones repeat the blue ones.](figs/01-en.svg)

There are $6\cdot6=36$ boxes. The 6 on the diagonal compare a boat with itself. The other 30 come in twos, since 8 against 3 is the same question as 3 against 8. So 15 are needed. With 40 boats there are 1600 boxes, and $\frac{1600-40}2=780$ are needed. With $n$ boats it is

$$\frac{n(n-1)}2$$

After this correction the machine worked in silence for 65 seconds, and the front quay was free of suspicion.

## A board with hooks

Oliver was a little hurt by the machine. The numbers of this harbour run from 1 to 2000, so he made a board with 2000 hooks, in order, and it filled one wall of the office. For each boat he hung up one tag. He read the number, walked to the hook, hung up the tag and walked back, and for the hook that was furthest away this took 20 steps. So he counted 20 steps for every boat, and he does one step in a second. If a tag already hangs on the hook, two boats have that number.

![Figure 2. A corner of Oliver's board. On the hook 14 hang two tags.](figs/02-en.svg)

He compares no pair at all. The wall does not get longer when more tags hang on it. So a boat costs him 20 steps at a quay with ten boats and also in a harbour with a thousand, and $n$ boats cost $20n$ steps. This holds as long as the numbers fit on the board. A harbour with many more numbers would need a longer wall, and then the 20 would have to be counted again. Here are the seconds that each of the three needs.

| Boats | The pilot, all pairs | The machine, all pairs | Oliver, the board |
|---:|---:|---:|---:|
| 40 | 195 | 65 | 800 |
| 121 | 1815 | 605 | 2420 |
| 161 | 3220 | 1073 | 3220 |
| 481 | 28 860 | 9620 | 9620 |
| 1000 | 124 875 | 41 625 | 20 000 |

At the front quay Oliver is last by far. He catches up with the pilot at 161 boats, and with the machine at 481. After that he is never behind again. For the whole harbour the machine needs more than eleven and a half hours, and Oliver needs about five and a half.

![Figure 3. Seconds for $n$ boats. The machine is three times as fast as the pilot, and it only meets Oliver a little later.](figs/03-en.svg)

This answers the question of the last tale. The machine makes every search three times as short, and the meeting point moves from 161 to 481. But from there on Oliver is ahead again. A machine that is a hundred times as fast would move the point further, and it would still be there, if the board has enough hooks. The number of pairs grows like $n\cdot n$: the more boats there are, the more each boat costs. On the board each boat costs the same.

::: {.verse}
**The Machine and the Board**

| The new machine is quick and proud.
| It has a whistle, shrill and loud.
| And Oliver hangs tag by tag
| Upon his board, and seems to lag.
|
| At forty boats he's far behind,
| But let the harbour grow: you'll find
| He draws up slowly to its side,
| And after that his lead grows wide.
:::

## A lid for the account

So we would like a way of speaking that forgets a factor such as 3 and keeps the difference between $n$ and $n\cdot n$. The book of instructions of the machine gives an example. It does not count looks, as we did, but smaller acts. Before the correction, the machine took 3 steps for each box of the square (turn the eye, read, compare), 5 steps for each boat to roll up to it, and 7 steps to wind itself up. So the number of steps for $n$ boats was

$$T(n)=3n^2+5n+7$$

For 1000 boats, $3n^2$ is 3 000 000, and all the rest is $5000+7=5007$. The number 3 depends on what one calls a step. Whoever counts only the looks has 1 in its place, and a machine that reads each number twice may have 4. The square is there in each of these accounts.

We call such a count of steps an **account**. Now put a simple lid on it, a number times $n^2$. For $n\ge1$ we have $n\le n^2$ and $1\le n^2$, so

$$3n^2+5n+7\le3n^2+5n^2+7n^2=15n^2$$

The lid $15n^2$ fits for all $n\ge1$. A lower lid fits too, if we begin later. The lid $4n^2$ is high enough as soon as $5n+7\le n^2$. For $n=6$ this fails, since $37>36$. For $n=7$ it is true, since $42\le49$, and from there on $n^2$ gains more with each boat than $5n+7$ does.

![Figure 4. The account and the lid $4n^2$. At 6 boats the lid is still too low by a single step, 144 against 145. From 7 on it fits.](figs/04-en.svg)

We write $T(n)=O(n^2)$ and say "$T$ is **big O** of $n^2$" if there is one fixed number $C>0$ and a place from which on $T(n)\le C\cdot n^2$ always holds. The usual name for such a lid is an upper bound. The same is said with other lids, for example $O(n)$ or $O(n^3)$, and $O(g(n))$ stands for all of them. Whoever claims it has to show one such $C$ and one such place, and nobody asks for the best ones. The number $C$ takes care of factors such as 3, and the place lets us leave out the small quays.

Is $n^2=O(n)$ as well? Then some fixed lid $C\cdot n$ would have to be high enough. Take $C=10$: at $n=11$ we have $121>110$. Take $C=1000$, and the square lifts the lid at $n=1001$. Whatever number $C$ you choose, $n^2$ is $n$ times $n$, and that is more than $C$ times $n$ as soon as $n$ is larger than $C$. So the answer is no, and this is why no factor saves the machine.

![Figure 5. Three lids $C\cdot n$ with $C=10$, 20 and 30, and the square that lifts each of them.](figs/05-en.svg)

## Read it from left to right

The sign $=$ in $T(n)=O(n^2)$ is an old habit and no equation. Read it as "is". We have $n=O(n^2)$ and $n^2=O(n^2)$, and yet $n$ is not $n^2$. A cat is an animal and a pilot is an animal, but that does not make the pilot a cat. Nobody writes the sentence from right to left.

And a lid only says "not more than". It is true that Oliver's $20n$ steps are $O(n^2)$, just as it is true that the pilot is less than three hundred years old. If you want to say more, you need a floor as well, a lower bound. We write $T(n)=\Omega(n^2)$, "big Omega", if there is a fixed $c>0$ with $T(n)\ge c\cdot n^2$ from some place on. If both hold, we write $T(n)=\Theta(n^2)$, "big Theta": the account and $n^2$ grow in the same way **up to a factor**.

For the account of the machine the floor is quickly found, because $5n+7$ is not negative and so $T(n)\ge3n^2$. Divide the account by $n^2$, and you see floor and lid together.

![Figure 6. The steps divided by $n^2$. From 7 boats on, all points lie between the floor 3 and the lid 4.](figs/06-en.svg)

## Rules for lids

Mostly one does not look for the numbers $C$ at all, because lids can be combined.

| Rule | Example | Why |
|---|---|---|
| A fixed factor is swallowed | $100n=O(n)$ | It goes into $C$ |
| In a sum the largest part decides | $n^2+n=O(n^2)$ | $n\le n^2$, so the sum is at most $2n^2$ |
| Lids multiply | $n$ boats at $O(n)$ each: $O(n^2)$ | $n\cdot C\,n=C\,n^2$ |

So in $2n^3+10n^2+4$ only the highest power counts, and the sum is $\Theta(n^3)$. The lid comes from the first two rules, and $2n^3$ alone is a floor.

One more kind of sum comes up all the time, because much work is done in rounds. Suppose that round 1 costs 1 step, round 2 costs 2, and round $n$ costs $n$. How large is the total, up to a factor? The lid is quick: $n$ rounds, none dearer than $n$, so at most $n^2$. For the floor, throw away the cheap rounds, those before $\frac n2$. At least $\frac n2$ rounds are left, and each of them costs at least $\frac n2$. So the total is at least $\frac n2\cdot\frac n2=\frac{n^2}4$.

![Figure 7. Ten rounds with 1 to 10 steps. The six dearer rounds alone contain the dark square of $5\cdot5$ steps.](figs/07-en.svg)

For ten rounds the total is 55, which lies between 25 and 100. Now let round $k$ cost $k^2$ steps. There are $n$ rounds, none dearer than $n^2$, so the total is at most $n^3$. In the dearer half at least $\frac n2$ rounds are left, and each costs at least $\frac n2\cdot\frac n2=\frac{n^2}4$. That makes at least $\frac{n^3}8$, and so the total is $\Theta(n^3)$. For ten rounds it is 385, between 125 and 1000. The same way leads from $k^3$ steps in round $k$ to $\Theta(n^4)$, and from any fixed power to the next one.

## The road so far

![Figure 8. From a fast machine to floor and lid.](figs/08-en.svg)

On hook 14 hung two tags. One of the two boats got a new number, and since then the eels have gone to the right address. The machine has a place in the window of the harbour office, where it counts the gulls, and it no longer compares a gull with itself.

::: {.verse}
**The Square under the Lid**

| A factor three, a factor ten,
| The lid can cover all.
| We raise it by as much, and then
| No count will be too tall.
|
| But $C$ times $n$, for all its height,
| Is no lid for a square.
| When $n$ is more than $C$, the light
| Comes in: a gap is there.
:::

Now Oliver wants to know what else there is besides $n$ and $n^2$. If all kinds of growth start together in one race, can one of them lead for a whole morning and still come in last?

## The mathematical secret

> Let $f(n)$ and $g(n)$ be numbers that are not negative.
>
> **Lid (upper bound):** $f(n)=O(g(n))$ means that there are a fixed $C>0$ and a place $n_0$ with $f(n)\le C\,g(n)$ for all $n\ge n_0$.
>
> **Floor (lower bound):** $f(n)=\Omega(g(n))$ means that there are a fixed $c>0$ and a place $n_0$ with $f(n)\ge c\,g(n)$ for all $n\ge n_0$.
>
> **Both:** $f(n)=\Theta(g(n))$ means $f(n)=O(g(n))$ and $f(n)=\Omega(g(n))$.
>
> **Powers:** in a sum of powers of $n$ with positive numbers in front, only the highest power counts. If it is $n^d$, the sum is $\Theta(n^d)$. And $1^d+2^d+\dots+n^d=\Theta(n^{d+1})$ for each whole number $d\ge0$.

How to read the signs: $f(n)$ is the account, that is the count of steps for size $n$, and $g(n)$ is the simple kind of growth that is used as a lid or a floor, for example $n^2$. The letter $d$ is a fixed power. $O(n^2)$ is "big O of n squared", $\Omega$ is the Greek letter Omega, and $\Theta$ is the Greek letter Theta. The small sign $n_0$, "n nought", is the place from which on the promise holds. The letter $C$ stands for one number that is chosen once and must not grow with $n$. If $f$ or $g$ can be negative, one takes their sizes without the sign.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| All pairs | The square without its diagonal, halved | $\frac{n(n-1)}2$ comparisons, $\Theta(n^2)$ |
| Big O | A lid that fits from some place on | To promise "not more than this kind" |
| Big Omega | A floor | To promise "not less than this kind" |
| Big Theta | Between floor and lid | To name the kind of growth |
| The upper half | The six dear rounds of ten | To find the floor of a sum |

## Think about it

1. Find a lid of the form $C\cdot n$ for $20n+300$, and the place from which on it fits.
2. A friend says: "My way of working is $O(n^2)$ and yours is $O(n^3)$, so mine is faster." What is missing?
3. In round $k$ somebody does $k$ steps. Each of these is a fixed number, he says, so it is $O(1)$, and $n$ rounds make $O(n)$. But the total is $\Theta(n^2)$. Where is the mistake?

::: {.answers}
**Answers.** 1. For example $C=21$: $20n+300\le21n$ holds from $n=300$ on. Or $C=320$, which fits from $n=1$ on. 2. A lid says "not more than". The second way may stay far below its lid, so one would need a floor for it. And for small $n$ the factors decide. 3. The lids of the rounds are the numbers 1, 2, 3 and so on, and no single $C$ fits all rounds. One may add the lids of $n$ rounds only if the same $C$ serves them all.
:::

## History notes

**Whose letters are they?** In 1976 Donald Knuth asked which of these signs a computer scientist should use, and he looked them up in old books. Edmund Landau had written that he met the $O$ for the first time in a book by Paul Bachmann of 1894, and that the small $o$ was his own invention. Knuth found no $\Omega$ in the works of Landau. George Pólya, who had studied with Landau, told him that he knew well what $\Omega$ meant, but that he had never used it in his own work. Knuth proposed $\Omega$ and $\Theta$ with the meaning that they have in this tale.

*Source: D. E. Knuth, "Big Omicron and Big Omega and Big Theta", SIGACT News, April-June 1976.*
