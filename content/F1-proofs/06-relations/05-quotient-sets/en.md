---
title: One Speaker for the Guild
form: 2
quote: "I wrote what I knew for certain. Is it my fault that the others live elsewhere?"
by: "The chimney sweep, with paint on his hands"
---

A whole guild cannot speak at once. It has been tried, and the windows had to be replaced.

So the four guilds did on Friday what every guild does: they sent one member with a pot of paint. By eleven the four banners were hanging in the square, and each guild stood behind its own to see how it looked. For the guild of the houses $3$, $7$ and $11$ the chimney sweep had held the brush. On its banner one could read in capital letters: *WE LIVE AT HOUSE 7*.

It was the truth, and he had painted it well. The tailor from house $3$ and the goose woman from house $11$ stood under it and did not know where to look.

## The town from above

Alice and Oliver saw nothing of this at first. They were climbing the path up the cliff with Professor Abel. From there the lane is as thin as a thread, and one can no longer recognize anybody. In the square there were only four spots of colour.

Here one had to decide what one was looking at. A set of thirteen people? From above there was nothing to be seen of thirteen. It was a set of four things, and each of the four was a whole guild. Such a set, whose elements are the classes, is called the **quotient set**. The word comes from dividing. If one divides twelve eggs into boxes of four, the quotient is the number of boxes. Here one divides a set into its classes, and the quotient is the set of the classes. So it is written like a division as well: $A/{\sim}$ for the set $A$ and the relation $\sim$. It is a common mistake to take it for a smaller set of people, perhaps four chiefs. But no element of it is a person. The baker is in $A$, and $[1]=\{1,5,9\}$ is in $A/{\sim}$.

![Figure 1. Above, the thirteen people. Below, the quotient set with its four elements. Each arrow leads from a person to his guild.](figs/01-en.svg)

An arrow leads from each person to his guild. This function is called the **quotient map**, and it sends $a$ to $[a]$. Each guild is reached by an arrow, because no class is empty. And two people come to the same guild exactly when they belong together.

## Whom does one ask?

When they came down again, the sweep was still explaining himself. He had been asked to write something about the guild. He had taken a member, as one does, he had put a question to that member, and he had painted the answer. The member was himself. If the tailor had held the brush, a $3$ would be there now.

That is the danger. To say something about a class, one picks one of its members and asks him. If the answer depends on whom one has picked, it is his answer and not the answer of the guild. The mayor thought that the only way out was to stop talking about guilds. But not each question goes wrong.

| Question | House 3 | House 7 | House 11 | One answer? |
| --- | --- | --- | --- | --- |
| What is your number? | 3 | 7 | 11 | no |
| Is your number even or odd? | odd | odd | odd | yes |
| What is left over if you divide it by 3? | 0 | 1 | 2 | no |
| What is left over if you divide it by 4? | 3 | 3 | 3 | yes |

![Figure 2. Two questions for the same guild. On the left all three members give the same answer, and the guild has an answer. On the right there are three, and the guild has none.](figs/02-en.svg)

One guild with one answer is not enough yet, the other three must pass as well. For "even or odd" there is a reason that serves them all. Within a guild one goes from door to door in steps of $4$ houses, and $4$ is even. Whoever starts at an odd number lands on odd numbers only. For the remainder by $3$ the same step is no help: from $3$ to $7$ the remainder changes from $0$ to $1$.

A rule for classes is called **well defined** if the answer does not depend on which member one asks. In other words: whenever $a\sim b$, the answers for $a$ and for $b$ are the same. This is all one needs. If it holds, each class has exactly one answer. It has one, because there is somebody to ask, and it has no second, because all of them say the same.

::: {.verse}
**What to Ask a Guild**

| I asked the tailor. He said three.
|     The sweep said seven, loud.
| One banner will not do for me
|     With such a mixed-up crowd.
|
| I asked: "An odd one, is it not?"
|     And each one told me yes.
| So paint it on with brush and pot:
|     There's nothing left to guess.
:::

## Ten o'clock and four hours

Can one also calculate with guilds? The clockmaker did not see the difficulty, since he does it all day long. Whoever goes to bed at ten and sleeps four hours wakes at two. Nobody asks at ten of which day. The number $10$ on the clock stands for a whole class, for each hour that has the same remainder by $12$ as $10$, and the sum with $4$ comes out at $2$ each time.

For the four guilds one must first let the lane go on in thought, at both ends and without a last house, because sums soon leave the town. So now there are all whole numbers, and still four classes: $[0]$, $[1]$, $[2]$ and $[3]$. This quotient set is called $\mathbb{Z}_4$. Suppose that one wants to add $[1]$ and $[2]$. One takes a number from each class, adds them, and looks up the class of the sum. Three people did this with three different pairs:

| Numbers | Sum | Class of the sum | Product | Class of the product |
| --- | --- | --- | --- | --- |
| 1 and 2 | 3 | [3] | 2 | [2] |
| 5 and 6 | 11 | [3] | 30 | [2] |
| 9 and 10 | 19 | [3] | 90 | [2] |

The sums are different, and their class is the same. Three good cases are not a proof, but here one can see what lies behind them. If one swaps a number for another one of its class, it changes by a multiple of $4$. Let $a$ become $a+4k$ and $b$ become $b+4m$. Then

$$(a+4k)+(b+4m)=(a+b)+4(k+m).$$

The sum also changes only by a multiple of $4$, so it stays in its class. The product is hardly more trouble, for in

$$(a+4k)(b+4m)=ab+4(am+kb+4km)$$

everything new has a $4$ in front. So both rules are well defined, and one may write $[1]+[2]=[3]$ without saying which numbers one means. With $12$, or with any other whole number $n\geq1$ in place of $4$, the two lines work in the same way.

![Figure 3. Three sums on the long lane. One starts at the first number and goes on as many houses as the second number says. The numbers are different each time, but one always ends at a house of the class of 3.](figs/03-en.svg)

![Figure 4. All sums and all products of the four classes. These two small tables hold the sums and products of all whole numbers, as far as their remainder by 4 is concerned.](figs/04-en.svg)

## The cash book of the goose woman

The goose woman listened, and then she took out her cash book. It has two columns, *in* and *out*. She knows only the natural numbers $0$, $1$, $2$ and so on, because one cannot sell fewer than no geese. On Monday $7$ coins had come in and $5$ had gone out. She writes this day as the pair $(7,5)$. Tuesday was $(2,0)$. For her these were two equal days, because on each of them she had gained two coins.

She would have liked to write "in minus out". But Wednesday was $(2,7)$, and $2-7$ is not a number in her book. So she compares two days $(a,b)$ and $(c,d)$ without a minus sign, by asking whether $a+d=b+c$. For Monday and Tuesday this is $7+0=5+2$.

Is it an equivalence relation? Each day is equal to itself, and it holds both ways, since one only swaps the sides of the equation. For the third question she takes one more day, $(3,1)$. Monday is equal to Tuesday, and Tuesday is equal to this day:

$$7+0=5+2,\qquad 2+1=0+3.$$

Now add the two left sides, and add the two right sides:

$$7+0+2+1=5+2+0+3.$$

The $2$ and the $0$ of Tuesday stand on both sides. Take them away, and $7+1=5+3$ is left. So Monday is equal to the third day. With letters in place of the numbers it goes in the same way, so the relation passes on.

Now look at one class. If one takes a coin from both columns, the gain stays the same. So one can go down from Monday: $(7,5)$, $(6,4)$, $(5,3)$, $(4,2)$, $(3,1)$, $(2,0)$. There it ends, for one column is empty. All these days say "two more", and for this she has a number, $2$. From Wednesday one comes down to $(0,5)$. All days of this class say "five fewer", and for this she had no number.

But she has the class. So one takes the class itself as the new number and calls it $-5$. One can do this with each class. **Each whole number, also below zero, is a class of pairs of natural numbers.** Even adding is well defined. One adds column by column, and the gains are added too. If one takes an equal day for one of the days, the gain is the same as before, so the new sum is equal to the old one.

![Figure 5. Each dot is a day with its two columns. The days on one slanting line are equal days, and the line is one whole number.](figs/05-en.svg)

## The road so far

![Figure 6. What lies on what. A question goes to a member, and the answer belongs to the class only if all members give the same one. In a sum or a product all that is new has a four in front, so the class stays the same.](figs/06-en.svg)

::: {.verse}
**Ten and Four**

| I said good night at ten, and slept
|     Four hours through and through.
| On any day, the clock I kept
|     Showed nothing else but two.
|
| You take your ten, I take my ten
|     From any day you please.
| Both go four hours on, and then
|     The clock with both agrees.
:::

Towards evening the sweep painted his banner over, and this time he asked all three first. Now one could read: *DIVIDE US BY 4 AND 3 IS LEFT OVER*. It was true for the whole guild, and it sounded a little like a threat.

So the town was sorted. Inside a guild nobody was more than anybody else. But on Sunday there was to be a procession, and in a procession somebody walks in front. What if a rule does not make people equal, but puts one before the other?

## The mathematical secret

> **Quotient set.** For an equivalence relation $\sim$ on $A$, the quotient set $A/{\sim}$ is the set of all classes. The quotient map $q(a)=[a]$ reaches each class, and $q(a)=q(b)$ exactly when $a\sim b$.
>
> **Well defined.** Let $g$ be a function on $A$ with $g(a)=g(b)$ whenever $a\sim b$. Then there is exactly one function $f$ on $A/{\sim}$ with $f([a])=g(a)$ for each $a\in A$.
>
> **Calculating modulo $n$.** $\mathbb{Z}_n$ has the $n$ elements $[0],[1],\dots,[n-1]$. The rules $[a]+[b]=[a+b]$ and $[a]\cdot[b]=[ab]$ are well defined.
>
> **Whole numbers from pairs.** For natural numbers let $(a,b)\sim(c,d)$ mean $a+d=b+c$. Each class of this relation is one whole number, and the class of $(a,b)$ stands for $a-b$.

Read $A/{\sim}$ as "$A$ modulo the relation". In the second part $g$ is a question that one asks a person, for example "even or odd?", and $f$ is the answer of the guild. The sweep says $g(7)=\text{odd}$, so his guild says $f([7])=\text{odd}$. The letter $\mathbb{Z}$ stands for the set of all whole numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Quotient set | Four spots of colour, seen from the cliff | To treat a whole class as one thing |
| Quotient map | The arrow from each person to his guild | To forget the differences on purpose |
| Not well defined | *WE LIVE AT HOUSE 7* | To notice a rule that depends on the member |
| Well defined | Each member gives the same answer | To make a function on the classes |
| Sums modulo $n$ | Ten o'clock and four hours | To calculate with remainders |
| Whole numbers from pairs | The cash book with two columns | To build $-5$ from $0,1,2,\dots$ |

## Think about it

1. Calculate $[5]+[9]$ and $[5]\cdot[9]$ on the clock, that is in $\mathbb{Z}_{12}$. Write each answer with a number from $0$ to $11$.
2. Take the six classes modulo $6$ and the question "what is left over if you divide by $3$?" Is this well defined? Is "what is left over if you divide by $4$?"
3. Which pair with a zero is in the same class as $(2,7)$, and which as $(9,12)$? Add the days $(7,5)$ and $(2,7)$ column by column. Then add $(2,0)$ and $(0,5)$. Are the two sums equal days?

::: {.answers}
**Answers.** 1. $5+9=14$, so $[5]+[9]=[2]$. $5\cdot9=45=3\cdot12+9$, so $[5]\cdot[9]=[9]$. 2. By $3$ yes: two members differ by a multiple of $6$, and that is a multiple of $3$. By $4$ no: $0$ and $6$ are in one class, but $0$ leaves $0$ and $6$ leaves $2$. 3. $(2,7)$ is equal to $(0,5)$ and $(9,12)$ to $(0,3)$. The first sum is $(9,12)$ and the second is $(2,5)$. They are equal days, because $9+5=12+2$.
:::

## History notes

**Tops and bottoms.** In 1816 the geologist John Farey sent four paragraphs to the Philosophical Magazine. List all fractions from $0$ to $1$ in lowest terms with bottoms up to a given number, by size. Take three that stand side by side, for example $\frac13$, $\frac25$ and $\frac12$. The one in the middle can be made from the other two: add the tops, $1+1=2$, and add the bottoms, $3+2=5$. Farey asked for a proof, and Cauchy gave one. "In lowest terms" is needed. With $\frac24$ in place of $\frac12$ the rule gives $\frac37$, so it is not well defined for fractions. Haros had described such a list in 1802.

*Source: J. J. O'Connor and E. F. Robertson, "John Farey", MacTutor History of Mathematics Archive.*

**One letter, two spellings.** For a computer the letter Å can be one sign, or an A followed by a sign for the ring. Both look the same, but bit by bit they are different. The Unicode standard puts such texts into one class and calls them canonically equivalent. Programs that compare texts, it says, "must respect canonical equivalence or problems will result". For this purpose it has rules that turn each text into one agreed member of its class.

*Source: Unicode Standard Annex 15, "Unicode Normalization Forms".*
