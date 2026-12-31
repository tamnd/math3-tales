---
title: The Sentence with a Hole in It
form: 2
quote: "I have locked the piano, as you wished. It would like to know what it has done."
by: "Kennax, on the back of a slip"
---

In the Kingdom of Why a gate opens for a good reason and for nothing else. Only in Twelve Door Street are the doors so old-fashioned that they want a key as well. The street has six doors on each side, numbered from $1$ to $12$, and at its corner stands the shop of Kennax the locksmith. Her hands are black up to the wrists. Behind her belt she carries three files, and when she thinks she scratches her head with the finest one.

Alice and Oliver had come to help her for a week. On Monday at noon she wanted to know which doors were locked, because the open ones had to be locked before the night. So she gave them a stack of printed slips. When she was young she had ordered twelve different slips, one for each door, and it had cost her a fortune. Then she saw that all twelve were the same from the third word on. Since that day she has had only one kind printed, and there is a hole at the front.

Oliver held an empty slip up to the light, turned it over, and found nothing on the back.

"But is it true?" he asked.

Is what true?

## A sentence that waits

The slip said *is locked*, and before that there was a gap. It was not a true sentence. It was not a false one either, for nobody could have gone out and looked. A slip like this waits for something, and as soon as it gets it, it can be checked.

![Figure 1. The same slip three times. With a door in the hole it is true or false. With the hole empty it is neither.](figs/01-en.svg)

| In the hole | Now the slip says | On Monday at noon |
|---|---|---|
| door 1 | Door 1 is locked. | false |
| door 2 | Door 2 is locked. | true |
| door 5 | Door 5 is locked. | true |
| door 12 | Door 12 is locked. | false |

A sentence with a hole, which becomes true or false when something is put into the hole, is called a **predicate**. In Chapter 1 a sentence that is true or false was a statement. So a predicate is not yet a statement, but it makes one for each door.

A hole is hard to read aloud, so one gives it a letter. The slip becomes *door $x$ is locked*, and for short $P(x)$, which is read "P of x". Now $P(2)$ is the statement that door $2$ is locked, and it is true. $P(1)$ is false. And $P(x)$ by itself is still the slip with the hole. The letter is only the name of the hole. With $y$ it would be the same slip, and once, when Kennax had run out of letters, a plum stain did just as well.

## What may go into the hole

Oliver had a sharp pencil and a large supply of slips. When the twelve doors were done he had not even begun to enjoy himself. So he took another slip, wrote *the piano* into the hole and a small *not* above the printed words. He did the same with the jam cupboard, the hen house, and so on through the whole neighbourhood. He tried each lid and each handle first, and it was all perfectly true. He finished with *Sunday is locked*, looked at it for a long time, and could not decide.

Kennax had expected $12$ slips and she got $31$. She is a conscientious woman. She took her heavy bag, went into the house at number $4$ and locked the piano, although somebody was playing on it. She locked the jam cupboard with a spoon still inside. Then she came to Sunday, and with that one she stood for a while in front of the calendar.

It was nobody's lie. A Sunday can be neither locked nor open, so this last slip was neither true nor false. It was no statement at all. Something had been left out: what may go into the hole. This must be agreed before the first slip is filled in. Everything that is allowed in the hole forms the **domain** of the predicate, and each thing in it is an **element** of the domain. For Kennax the domain has twelve elements, the doors of the street, and from now on we write down only their numbers:

$$D=\{1,2,3,\dots,12\}$$

The curly brackets hold a collection together, as a string holds a parcel. Beside door $12$, by the way, somebody has painted a thirteenth door on the wall, with a brass knob made of yellow paint. Is it a door? Oliver voted yes, and Kennax voted no. One could have agreed on either, as long as one agrees. Kennax pays for the paper, so the painted door stayed outside.

![Figure 2. The domain is a fence round the hole. The twelve doors are inside. The painted door, the piano and Sunday stay outside.](figs/02-en.svg)

How much does it matter? Look at another slip with a hole, *twice $x$ is $1$*. Which numbers make it true?

| What may go in | $2x=1$ is true for | $x^2=4$ is true for |
|---|---|---|
| the numbers of the doors, $1$ to $12$ | nothing | $2$ |
| all whole numbers, also below zero | nothing | $2$ and $-2$ |
| all fractions as well | $\frac12$ | $2$ and $-2$ |

Twice a whole number is even, and $1$ is not. So nobody in the street can help. But in the kitchen, where half a spoon is a perfectly good thing, there is an answer. In the last column the domain is just as important. Since $(-2)\cdot(-2)=4$, the number $-2$ makes the slip true too, but there is no door $-2$.

Has a number been forgotten in the last column? Multiply out $(x-2)(x+2)$. You get $x^2+2x-2x-4$, and that is $x^2-4$. So if $x^2=4$, then $(x-2)(x+2)=4-4=0$. A product is $0$ only if one of its factors is $0$. The first factor is $0$ for $x=2$, the second for $x=-2$, and there is no third.

::: {.verse}
**The Slip**

| A slip of paper, clean and thin,
| Has left a hole where names go in.
| "Is locked," it says, and says no more.
| It cannot tell you of which door.
|
| You ask it, "Are you true or not?"
| It waits to hear what door you've got.
| Put in a number, five or three,
| And true or false it has to be.
|
| Say first what things may fill the space,
| Or Sunday comes and takes the place.
:::

## The doors that make it true

An equation is a sentence with a hole. That explains something that puzzles many people at school. One reads $x^2=4$ and wonders: is it true, and what *is* $x$? It is neither true nor false, and $x$ is a hole. To **solve** an equation means to find everything in the domain that makes it true.

The elements of the domain that make a predicate true form its **truth set**. On Monday at noon, Kennax had these doors:

$$\{2,5,6,9,11\}$$

![Figure 3. The street on Monday at noon. The five locked doors are the truth set of "door x is locked".](figs/03-en.svg)

A truth set can be empty, like the one of $2x=1$ among the doors. It can also be the whole domain, as for the slip *door $x$ is made of something*. Both are proper answers.

Now the words of Chapter 1 can go to work as well. Take a second slip $Q(x)$: *the number of door $x$ is larger than $8$*. One can join two slips with "and" or "or", or put "not" in front of one. There is no new rule for it. One takes one door after the other, puts it into both holes at once, and does what one did with statements. In the table, $\land$ is read "and" and $\lor$ is read "or".

| Door $x$ | $P(x)$: locked | $Q(x)$: larger than 8 | $P(x)\land Q(x)$ | $P(x)\lor Q(x)$ |
|---|---|---|---|---|
| 1 | false | false | false | false |
| 2 | true | false | false | true |
| 9 | true | true | true | true |
| 10 | false | true | false | true |

The four lines show the four things that can happen. The other eight doors repeat them. Kennax used this at once: for "locked and larger than $8$" she had to look at the far end only, and she found doors $9$ and $11$.

![Figure 4. Five slips, one line for each, with their truth sets. "And" keeps the doors that are in both upper lines, "or" those that are in at least one. "Not" turns the first line round.](figs/04-en.svg)

A shop on a computer works in this way. *This shoe is red and costs less than thirty* is a sentence with a hole. The machine puts each shoe of its list into it, and what it shows you is the truth set.

## Two holes and a cup of sugar

On the counter lay a different block of slips. It did not belong to the lock business. In a street where the neighbours borrow from each other, somebody must keep the accounts:

![Figure 5. A slip with two holes, and the sugar of the street. An arrow goes from the one who owes to the one who gets it. The arrow from 3 to 8 has two colours, because it answers both questions.](figs/05-en.svg)

*Door $x$ owes door $y$ a cup of sugar.* For short, $S(x,y)$. It takes a pair of doors, and the pair has an order. $S(3,8)$ is true. Alice read the slip in a hurry, filled it in backwards and delivered it, and the lady behind door $8$, who had never owed anything to anybody, did not speak to the shop until the evening. $S(8,3)$ is false.

The same door may also stand in both holes. $S(5,5)$ says that door $5$ owes itself a cup of sugar. That is an odd statement, but it is a statement, and it is false.

What happens if only one hole is filled? Put door $3$ in the first one. *Door $3$ owes door $y$ a cup of sugar* still has a hole, so it is a predicate in its own right, and its truth set is $\{5,8\}$. If door $8$ goes into the second hole instead, the slip asks who owes sugar to door $8$. That is another question, with another truth set, $\{3,5\}$. Each letter that gets a value takes one hole away, and when the last hole is full, there is a statement.

## The road so far

![Figure 6. What lies on what. The domain is at the bottom, because without it no hole can be filled.](figs/06-en.svg)

In the evening the $19$ surplus slips went into the stove. The twelve good ones lay on the counter, each true or false, and Kennax yawned and asked whether one could not say all this with less paper. Oliver took a clean sheet and wrote *Every door in this street has a bell that rings.* There was no hole in it anywhere. So it had to be true or false already, although it did not name one single door. How many doors must one try before one knows?

## The mathematical secret

> **Predicate.** A predicate $P(x)$ on a domain $D$ is a sentence with a variable $x$. For each element $a$ of $D$, the sentence $P(a)$ is a statement, so it is true or false.
>
> **Truth set.** The truth set of $P$ is the set of all $a$ in $D$ for which $P(a)$ is true.
>
> **Two variables.** A predicate $P(x,y)$ takes a pair $(a,b)$, and the order in the pair counts. If $x$ gets a value and $y$ does not, then a predicate in $y$ is left.
>
> **Connectives.** $\lnot P(x)$, $P(x)\land Q(x)$, $P(x)\lor Q(x)$ and $P(x)\Rightarrow Q(x)$ are predicates on the same domain. For each $a$ one uses the truth tables of Chapter 1.

The signs are those of Chapter 1: $\lnot$ is "not", $\land$ is "and", $\lor$ is "or", and $\Rightarrow$ is "if ... then". The next tale has work for the last one. Two predicates on the same domain with the same truth set are called equivalent, as $x^2=4$ and $x=2$ are on the numbers of the doors. On all whole numbers they are not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Predicate | The slip with a hole | Ask the same thing about many things |
| Domain | The fence, and Sunday outside it | Know what may go in |
| Truth set | The locked doors of Figure 3 | Solve an equation, search in a list |
| Two holes | An offended lady behind door 8 | Keep the order of a pair |
| One hole filled | Whom does door 3 owe sugar? | Turn a big question into a smaller one |

## Think about it

1. Which of these are statements and which are predicates: *Door 7 is blue*; *$x+3=10$*; *$2+2=5$*?
2. The domain is $\{0,1,2,3,4,5,6\}$. What is the truth set of *$x$ is even and $x>3$*, and what is that of *$x$ is even or $x>3$*?
3. Find a domain on which $x^2=4$ and $x=-2$ have the same truth set.

::: {.answers}
**Answers.** 1. The first and the third are statements. The third is a false one, but false is enough. The second is a predicate, because one must first put in a number for $x$. 2. For "and" it is $\{4,6\}$. For "or" it is $\{0,2,4,5,6\}$. The number $0$ is even, because $0=2\cdot0$. 3. For example the negative whole numbers. There $-2$ is the only solution of both. Any domain without $2$ will do, even one that also lacks $-2$. Then both truth sets are empty.
:::

## History notes

**A universe for one sentence.** What may go into the hole needed a name. In a paper printed in 1849 Augustus De Morgan called it "the universe of a proposition", and he said himself that he was "inventing a new technical name". His example is a small universe. Let it be *man*, he writes, and then *Briton* and *alien* are simple opposites. In a larger universe, with a teapot of ours in it, there would be things that are neither. In 1881 John Venn wrote that "we must be supposed to know the nature and limits of the universe of discourse with which we are concerned". Kennax's fence has the same purpose.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter U, MacTutor.*

**Two holes with equal rights.** The old logic of Aristotle treated the front of a sentence in one way and the rest in another. From "John loves Mary" it reached "something loves Mary" by one rule and "John loves something" by a different one. Gottlob Frege saw a single thing with two open places, *... loves ...*, and John and Mary go into them as two numbers go into a sum. So one rule was enough for both places. That is the sugar slip, with love in place of sugar.

*Source: E. N. Zalta, "Gottlob Frege", Stanford Encyclopedia of Philosophy.*
