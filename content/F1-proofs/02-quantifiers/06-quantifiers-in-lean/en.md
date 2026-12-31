---
title: The Clerk Asks Who Goes First
form: 2
quote: "The clerk said yes. I told him my news as well, and he said nothing at all."
by: "Oliver, in a letter to his aunt"
---

It was Saturday, and they had all gone to the office with the small window. Only paper fits through it, so the gentleman from door $7$ had to leave his chair outside. The others had come along with him: he with his folded sheet, Kennax with ink on her cuffs, Alice, Oliver, and Professor Abel, who knows the language of the house. Behind the grille sits the clerk. He reads every step of a proof, and then he says "yes" or "no". He has never been heard to say anything else.

Doors and keys mean nothing to him unless somebody first explains them line by line. But he has known the whole numbers for a long time. So Oliver wanted to begin with something easy. For each number, he thought, there is one that takes it back to $0$: for $5$ it is $-5$, and for $-3$ it is $3$. He wrote it down with a good conscience.

1. *There is a $y$ such that for each $x$: $x+y=0$.*
2. *Take $y=-x$.*
3. *Then $x+y=x-x=0$.*

He pushed the slip under the grille. The clerk read the first line, read the second one, and said "no". But $5$ and $-5$ do make $0$! What was there to say no to?

## A parcel with two things in it

Professor Abel advised something smaller. *There is a natural number whose square is $49$.* What must one hand over so that somebody who believes nothing is content?

One hands over a parcel, and there are two things in it. The first is the witness: $7$. The second is the reason why it fits: $7\cdot7$ is $49$. In the language of the house, which is called **Lean**, it looks like this.

```lean
example : ∃ n : ℕ, n * n = 49 := ⟨7, rfl⟩
```

One can read it without ever having seen a program. The word `example` says that a statement follows. Then comes the statement: there exists an $n$ among the natural numbers, `ℕ`, with $n\cdot n=49$. The star is the dot of multiplication. After the sign `:=` comes the proof, and it is the parcel. The two pointed brackets are the string around it. In front lies `7`, and behind lies `rfl`, a short word for "work out both sides, and the same thing comes out".

The clerk works it out. $7\cdot7$ gives $49$, and on the other side stands $49$. Yes. If one packs $8$, he comes to $64$ and says "no". And if one packs only the $7$, without a reason? "No" again, although the number is right and the statement is true.

![Figure 1. Three parcels for the statement that some natural number has the square 49. In each one there must be a witness and a reason that fits it.](figs/01-en.svg)

## A mill for "each"

*For each $x$ there is a $y$ with $x+y=0$.* That is harder to pack. The numbers $x$ never come to an end, so the parcels would not either, and the slot is as wide as a hand.

So one hands over a mill. One throws a number in at the top, and at the bottom the finished parcel for this number falls out. The clerk need not turn the handle for ever. He reads how the mill is built. He takes an $x$ of which he knows only that it is a whole number, follows it through the mill, and looks at what comes out. If the parcel is good for this **arbitrary** $x$, it is good for each. That is the proof of "for all" from Tuesday.

| Thrown in: $x$ | Witness in the parcel: $-x$ | Reason in the parcel |
|---:|---:|---|
| $5$ | $-5$ | $5+(-5)=0$ |
| $0$ | $0$ | $0+0=0$ |
| $-3$ | $3$ | $-3+3=0$ |

```lean
example : ∀ x : ℤ, ∃ y : ℤ, x + y = 0 := fun x => ⟨-x, by ring⟩
```

`ℤ` stands for the whole numbers, also those below zero. `fun x =>` is the opening at the top of the mill: *give me an $x$, and I shall give you what stands behind the arrow.* Behind it stands a parcel. The witness is `-x`, and the reason is `by ring`. The word `by` says that a command follows. The command `ring` calls a helper who knows the rules of plus and times, and he shows that $x+(-x)$ is $0$. The clerk checks the helper too. Then he says "yes".

![Figure 2. The mill. The clerk throws in a number, and out falls a parcel with a witness and a reason for just this number.](figs/02-en.svg)

Such a mill is good for more than a "yes". Whoever needs the case $x=5$ later throws in $5$ and gets the proof for $5$. And whoever built the mill had to say how one finds the witness. So a proof that each question has an answer can also contain the way to the answer.

## The name that nobody had called

Now look at Oliver's slip again. His statement began with *there is a $y$*. So he had to hand over a parcel, and the witness had to lie in it before anything else happened. And what had he packed? $-x$. The clerk looked for an $x$. No $x$ had come in yet. It was only to be called in the second half of the line. The minus sign stood before a name that nobody had called.

So line $2$ fails, and not line $3$. The sum is right. But in line $2$ Oliver used an $x$ that comes only later.

![Figure 3. The same pieces in two orders. Above, x comes in first and the parcel may use it. Below, the parcel is tied up before there is any x.](figs/03-en.svg)

It is the game of Thursday, and the clerk plays it without moving a finger. Whoever stands on the left goes first. His question about who goes first is a silent one. He reads from the left, and at each letter he looks whether it has been called already.

::: {.verse}
**At the Grille**

| For "there is one" I pack the thing
| And put the reason in as well.
| He looks at both, unties the string,
| And how he likes it, he won't tell.
|
| For "each" one has to bring a mill.
| An x goes in, a proof comes out.
| He reads the plan. The wheels are still.
| He has no need to walk about.
:::

"Then I pack a real number," said Oliver. He tried $0$, he tried $7$, he tried $-5$. In each of these parcels, after the witness, there had to be a mill that shows $x+y=0$ for each $x$. No such mill can be built, because Alice found an $x$ each time that breaks it. How did she find it? She wanted the sum to be $1$ and not $0$, and $x+y=1$ gives $x=1-y$.

| In the parcel: $y$ | Alice's $x$: $1-y$ | $x+y$ |
|---:|---:|---:|
| $0$ | $1$ | $1$ |
| $7$ | $-6$ | $1$ |
| $-5$ | $6$ | $1$ |

The sum is always $1$, and never $0$. Three failures prove nothing about the fourth, we know that since the cake tin. But Alice's $1-y$ is a rule that gives an $x$ for *each* $y$. Such a rule can be built as a mill.

## Yes to the opposite

What does a "no" of the clerk mean? Only that this paper is not a proof of this statement. The statement may be true all the same, like the one with $49$ when the reason was missing. Whoever wants to know for certain that a statement is false must prove the opposite.

So they handed in the opposite: there is **no** $y$ that works for all $x$.

```lean
example : ¬ ∃ y : ℤ, ∀ x : ℤ, x + y = 0 := by
  push Not
  intro y
  exact ⟨1 - y, by omega⟩
```

After the `by` the proof consists of small commands, one to a line. `push Not` pushes the "not" to the right, as we did on Wednesday, and on its way it turns both quantifiers over. After it there is left to show: for each $y$ there is an $x$ with $x+y\ne0$, that is, $x+y$ is not equal to $0$. `intro y` lets an arbitrary $y$ come in. That is the opening of the mill once more. In the last line `exact` means "I hand over exactly this", and then comes the parcel: the witness is $1-y$, and `omega` is a helper for whole numbers with plus, minus and comparisons. He finds that $(1-y)+y$ is not $0$.

![Figure 4. What happens to the statement line by line. The "not" goes to the right, y is called in, and then the parcel can be packed, for y is there by now.](figs/04-en.svg)

This parcel has $y$ in it, and that is allowed. This time $y$ was called before.

"Yes," said the clerk.

So there are four shapes for the slot, and one can tell from the statement which one is needed.

| The statement | What one hands over |
|---|---|
| There is a $y$ with something | A parcel: a witness and a reason |
| For each $x$ something | A mill: from $x$ to a reason |
| For each $x$ there is a $y$ | A mill that makes parcels |
| There is one $y$ for all $x$ | A parcel with a mill in it |

## What the sheet did not say

Then the gentleman from door $7$ unfolded his sheet. Professor Abel had translated it in the night, with all $64$ cuts. *Exactly one cut opens door 7.* The clerk read it and said "yes". The gentleman bent down to the grille. Could he sleep in peace now, he asked, in view of the key under the mat? There was no answer.

![Figure 5. Two questions. The clerk checks whether the proof fits the statement. The gentleman meant that nobody else gets in, and whether the statement says that, we must see ourselves.](figs/05-en.svg)

That was not unkind. The clerk checks whether the proof fits the statement. Whether the statement says what one wanted to know, he cannot see. If it speaks about cuts, then he has checked cuts. If somebody writes *Kennax is the best locksmith in town* above it, and under it proves that $7\cdot7=49$, he says "yes", but only to the $49$. Reading the statement oneself, slowly and from the left, is the part that remains on this side of the grille.

## The road so far

![Figure 6. What lies on what. The parcel and the mill lie at the bottom, and the two orders are made of them.](figs/06-en.svg)

On the way home the gentleman carried his chair, and Oliver carried the rusty key, which he had been given as a present. Alice was drawing on the back of a slip while she walked. Five rows, five columns, no dots yet. If one may put in the dots oneself, she thought, how many can one put in so that each door has its key, and still there is no key for all?

## The mathematical secret

> **A proof of "there exists".** A proof of $\exists x\,P(x)$ is a pair: a witness $a$, and a proof of $P(a)$.
>
> **A proof of "for all".** A proof of $\forall x\,P(x)$ is a function: it takes an arbitrary $x$ from the domain and gives back a proof of $P(x)$.
>
> **Two orders.** A proof of $\forall x\,\exists y\,P(x,y)$ is a function that makes pairs, and the witness may depend on $x$. A proof of $\exists y\,\forall x\,P(x,y)$ is a pair with a function in it, and the witness is fixed before $x$ is there.
>
> **What the check says.** If Lean accepts a proof, it is a proof of the statement that stands there. Whether this statement is the one that was meant, a human being must judge.

A function is the mill of the story: for each thing that goes in, it gives back one thing. In Lean `∀` and `∃` are the same signs as in the book, and `¬` is the sign for "not". One reads `x : ℤ` as "$x$ is a whole number". Lean is free, and one can hand in a line in the browser, at live.lean-lang.org. The first line there must be `import Mathlib`.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| "There is" is a pair | A parcel with a witness and a reason | Know what must be handed over |
| "For all" is a function | A mill with an opening at the top | Settle endless cases with one plan |
| A name must be called first | The minus sign before an $x$ that is not there yet | Find the mistake in a wrong order |
| Opposite, then proof | "Not" walks to the right | Show that a statement is false, for a "no" does not show it |
| The clerk checks the proof | The question about the mat | Read the statement oneself |

## Think about it

1. What does one hand over for *for each whole number $x$ there is a whole number $y$ with $y>x$*? Say what goes into the mill, and what lies in the parcel.
2. In a line of Lean stands the parcel `⟨4, rfl⟩`, and the statement is `∃ n : ℕ, n + n = 8`. What is the witness, and what does the clerk work out?
3. *There is a natural number $x$ such that for each natural number $m$: $x\le m$.* Here "there is" goes first. Must the clerk say "no"? Which parcel would you pack?

::: {.answers}
**Answers.** 1. A mill that makes parcels. A whole number $x$ goes in, and in the parcel lie the witness $x+1$ and the reason that $x+1>x$. 2. The witness is $4$. The clerk works out $4+4$, gets $8$, and compares it with the $8$ on the other side. 3. He need not say "no". The witness is $0$, and with it in the parcel lies a mill that shows $0\le m$ for each natural number $m$. The order with "there is" in front asks for more, but sometimes one has it.
:::

## History notes

**Proofs as people make them.** Around 1930 there were already exact systems for writing down proofs, by Gottlob Frege, by Bertrand Russell and by David Hilbert. Gerhard Gentzen, who took his doctorate in Göttingen in 1933, built a new one, natural deduction, and it is closer to the way in which mathematicians reason. In 1935 he published it in the journal *Mathematische Zeitschrift*. Oliver would be glad of that. He too would like the rules at the window to be as near as possible to what one says at a table, with a cup in one's hand: take any number you like, and I shall tell you which one belongs to it.

*Source: J. J. O'Connor and E. F. Robertson, "Gerhard Gentzen", MacTutor.*

**A schoolbook with a window.** Heather Macbeth wrote *The Mechanics of Proof* for a course for beginners at Fordham University. Each problem and each solution stands there twice, once in ordinary mathematical language and once in Lean. She gives a dry reason for the comments beside them: for people who are new to proofs, the two languages "are almost equally foreign". There are sections on "for all" and on "there exists a unique", with tasks that the reader can put before the window.

*Source: H. Macbeth, "The Mechanics of Proof", preface and Chapter 4, hrmacbeth.github.io/math2001.*
