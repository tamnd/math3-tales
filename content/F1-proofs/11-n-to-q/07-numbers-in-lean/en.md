---
title: The Clerk Has Known Them All Along
form: 2
quote: "One of them asks what a thing is made of. The other one says no. I stood in the wrong queue."
by: "A man with a complaint about his gas bill"
---

Only paper fits under the grille of the small window. So on Sunday morning the clerk of the works had to leave the empty box and the handcar outside. She stood in the queue with a pencil behind each ear and the plans of a whole week under her arm. Alice, Oliver and Professor Abel stood behind her. Behind the grille sat another clerk, with grey sleeves. So that we do not mix up the two clerks, we call him the man at the window. He reads what one pushes through, and he says "yes" or "no".

These two had never met. She lets nothing on her plain before she knows what it is made of. He believes nothing that is not proved on paper. Oliver expected that they would like each other.

She pushed her first plan under the grille. *A first house, and for each house a next one.* "No," said the man. He had not even looked at the drawing.

"No" can mean two things here: the paper is wrong, or it is not written in his language. Which of the two was it?

![Figure 1. The queue at the small window. The clerk of the works has the pencils. The man at the window has two words.](figs/01-en.svg)

## The street in two lines

It was the language. The man at the window is a computer program, and the program is called Lean. Professor Abel speaks its language, so he helped Alice to write the plan again. This time the man said "yes".

```lean
inductive MyNat where
  | zero : MyNat
  | succ (n : MyNat) : MyNat
  deriving Repr
```

`MyNat` is only a name, short for "my natural numbers". The colon is read "is one of": `n : MyNat` says that `n` is one of these numbers. The two lines with an upright stroke are the two ways to get such a number. The first one says: `zero` is one. The second one says: if you have one, call it `n`, then `succ n` is one too. It is the "next" of Monday, and `succ` is short for "successor". The last line only asks Lean to print these numbers when somebody wants to see them.

So each number carries a receipt that tells how it was made. The receipt of $2$ is `succ (succ zero)`: the next one of the next one of the first one.

![Figure 2. The two lines at work. Each number carries the receipt of its making.](figs/02-en.svg)

Oliver was not content. On Monday the same two sentences had stood on his own sheet, and Euclid had walked round in a ring because of them. It had taken three rules to forbid the wrong streets. He had copied the three rules on three more papers, and he wanted to push them after the first one. *How many of the three does the man still need? Guess before you read on.*

He needs none of them. The difference is in the first word. `inductive` promises more than Oliver's sheet did: there are no other numbers than those that the two lines make, and two different receipts always mean two different numbers. With this promise the three rules can be proved, and Lean has the proofs ready.

| Rule of Monday | The street that it forbids | Why the receipts forbid it |
|---|---|---|
| Two different houses never have the same next house | the loop, where `succ zero` would be the same as `succ` of house $3$ | the two receipts are different |
| House $0$ is nobody's next house | the ring, where `zero` would be `succ` of house $2$ | one receipt begins with `zero`, the other with `succ` |
| What holds for $0$, and is handed on from each house to the next, holds for all | the row behind | nobody back there has a receipt that ends at `zero` |

The clerk of the works read the word `inductive` twice, and then she wrote it down. It had saved her half a page.

## A walk past all the lamps

Now they wanted to have the first chain of lamps of Tuesday checked: $0+n=n$ for each $n$. For this the man needs plus as well.

Oliver looked at the clock. A machine is quick, he said, but the numbers do not end, and if the man tries them one after the other, they would still be standing here at Christmas.

The man at the window tries no number at all. He got this:

```lean
def add : MyNat → MyNat → MyNat
  | m, zero => m
  | m, succ n => succ (add m n)

theorem zero_add (n : MyNat) : add zero n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih]
```

The first three lines are plus. The arrows say that `add` takes two numbers and gives one, and `add m n` is written for $m+n$. The next two lines are the two lines of Tuesday: $m+0=m$, and $m+s(n)=s(m+n)$. The second of them also has a name in the handbook, `add_succ`.

Then comes the proof. Its first line has the name of the claim, then "for each `n`", then the claim, and the word `by` says that the steps of the proof follow. `induction n with` sets up the lamps. One must show two things, and each has its line.

- The line `zero` is the lamp of $0$. The word `rfl` says: work out both sides, and they are the same. Indeed $0+0$ is $0$ by the first line of plus.
- The line `succ k ih` is the step. Suppose that the lamp of some number `k` burns. This supposition is called the induction hypothesis. Here it gets the name `ih`, and it says $0+k=k$. Now the lamp of the next number, `succ k`, must be lit.

The short word `rw` means "rewrite". Whatever stands on the left side of an equation is replaced by its right side. This is what happens to the claim for `succ k`:

| Used | What is still to be shown | In the signs of Tuesday |
|---|---|---|
| nothing yet | `add zero (succ k) = succ k` | $0+s(k)=s(k)$ |
| `add_succ` | `succ (add zero k) = succ k` | $s(0+k)=s(k)$ |
| `ih` | `succ k = succ k` | $s(k)=s(k)$ |

In the last row the same thing stands on both sides, and nothing is left to do. "Yes," said the man.

![Figure 3. The step for an arbitrary k. Two replacements on the left side, and both sides are the same.](figs/03-en.svg)

Alice laid her sheet of Tuesday beside it. There stood $0+s(n)=s(0+n)=s(n)$, the same two replacements in the same order. The man at the window had checked the lamp of $0$ and one step with a letter in it. That took no longer than a sneeze, and it is good for all numbers.

## A ticket goes into the drawer

Then the man pulled out a drawer. In it lay all the kinds of numbers of the past week, ready for use, in a library that many people have written for Lean. Whole numbers, debts, fractions, and at the back even a rope. Oliver sat down on the floor. They had carried boxes for a week, and this clerk had known them all along!

The clerk of the works only asked what the things in the drawer were made of. Alice tried the fractions first.

```lean
#eval (1 : ℚ) / 3 + 1 / 6      -- 1 / 2
#eval ((6 : ℚ) / 8).num        -- 3
#eval ((6 : ℚ) / 8).den        -- 4
```

`#eval` means "work this out and show me the answer". `ℚ` is the sign for the fractions. With `(1 : ℚ)` one says that this $1$ is meant as a fraction, because the man also knows the $1$ of the street. Two strokes begin a note for people, which Lean does not read. Here the notes tell what comes out. The endings `.num` and `.den` ask for the number on top and the number below.

They had put in a ticket "$6$ for $8$". The answers were $3$ and $4$. On Thursday a fraction was a whole class of tickets of one fare: $\frac34$, $\frac68$, $\frac9{12}$ and so on. The drawer keeps only one ticket of each class, the one in lowest terms. Its lower number is above $0$, and no number except $1$ divides both the upper and the lower one. That each class has exactly one such ticket is proved in the handbook.

![Figure 4. A whole class of tickets on the left. In the drawer only the one in lowest terms speaks for it.](figs/04-en.svg)

This has an advantage. To see whether two fractions are the same, one need not multiply crosswise. One looks whether the same two numbers stand on both. And it has a price. The good sum of Thursday gives

$$\frac13+\frac16=\frac{1\cdot6+1\cdot3}{3\cdot6}=\frac9{18},$$

and $\frac9{18}$ may not stay in the drawer. After each sum one must divide both numbers by their greatest common divisor, here by $9$, and only then $\frac12$ can go in. The clerk of the works, who had kept whole classes, never had to do this.

| In the drawer | Made of | On the plain |
|---|---|---|
| whole numbers | `zero` and `succ` | the same two lines |
| debts | a whole number $n$, or a debt of $n+1$, so that $0$ comes only once | a class of pages |
| fractions | one ticket in lowest terms | a class of tickets |
| the rope | classes of rows that close in | ordered on Saturday, not yet delivered |

So there is more than one right way to build a number. The materials differ, and the sums come out the same. The rope, which the city has only ordered, is already in this drawer. It was made as in the second workshop of Saturday, from fractions that come closer and closer together. The gap was checked at the window too: the handbook has a proof in Lean that no fraction is the least upper bound of the heap at the click. It is as long as an arm, and the man said "yes" to it.

## What a yes is worth

Oliver had grown bold. He wrote the two lines of plus once more, from memory, and pushed them through. "Yes," said the man. Oliver ordered $3+2$ and got $3$.

He had forgotten one word. His second line said that $m+s(n)$ is $m+n$, without the $s$ in front. So each step was counted, but nobody moved.

![Figure 5. Three plus two with both rules. The man at the window took both of them.](figs/05-en.svg)

Why had the man said "yes"? He had been asked whether the two lines give each pair of numbers a result, and they do. Nobody had asked him whether this was the plus of Tuesday. For that one needs a claim, for example $0+n=n$. With Oliver's rule this claim is false, because $0+1$ is now $0$, so there can be no proof of it. A "yes" is worth as much as the words on the paper, and somebody who knows what they were meant to say must read them.

::: {.verse}
**One Word Short**

| A word was missing from the plus.
|     The man read line by line.
| He did not make the slightest fuss.
|     Each line, he found, was fine.
|
| "And what is three plus two then, please?"
|     He got a three, no more.
| Two steps were gone, as if a breeze
|     Had swept them out the door.
|
| The slip was read as it was penned,
|     And not as it was meant.
| So read it once yourself, my friend,
|     Before the slip is sent.
:::

That was the answer to the question of Saturday. Somebody who believes nothing had said "yes" to the street, to $0+n=n$ and to the gap.

## The road so far

![Figure 6. What lies on what. The "yes" for all n lies on the two lines of plus and on induction, and both lie on the first piece of paper.](figs/06-en.svg)

The clerk of the works was pleased. She took the left pencil from behind her ear and pushed it under the grille, as a present. It was thin enough. "No," said the man, and he pushed it back.

On the way out Oliver filled a slip with sevens and ones. He had divided $1$ by $7$ and written down the digits, and he was already at the edge of the paper. $0.142857142857$, and no end in sight. The clerk of the works said that her shed would be open to everybody on Monday, and that there was plenty of paper in it. Do the digits of a fraction ever come to rest?

## The mathematical secret

> **An inductive type.** The two lines `zero` and `succ` make a type whose elements are exactly `zero`, `succ zero`, `succ (succ zero)` and so on. With `zero` as $0$ and `succ` as $s$ it is a Peano system: Lean *proves* the three axioms from the definition.
>
> **The induction of Lean.** To prove $P(n)$ for all $n$, one hands over a proof of $P(0)$, and a proof of $P(s(k))$ in which $P(k)$ may be used under the name `ih`.
>
> **A fraction in the library.** It is a pair $(a,b)$ with an integer $a$, a natural number $b\ne0$, and proofs that $b\ne0$ and that $a$ and $b$ have no common factor above $1$. Each class of pairs with a lower number that is not $0$ contains exactly one such pair.

How to read the signs: $P(n)$ is a sentence about $n$, as in Chapter 2. $s(k)$ is the successor of $k$. A **type** is, for this tale, the same as a set: `n : MyNat` is read "$n$ is a member of `MyNat`".

**On trust.** Lean is a program too, and people have written it. A rather small part of it, the kernel, checks each proof in the end. Whoever relies on a "yes" relies on this part, and on the promise that stands behind the word `inductive`. On Monday we took one endless street on trust. At the window it is the same assumption, in other words.

In the library an integer is not a class of pairs either. It has two sorts of receipts: one for the numbers $0,1,2$ and so on, and one for the debts, where the receipt with $n$ stands for $-(n+1)$. So the $0$ gets only one receipt. A real number is there a class of Cauchy sequences, as in tale 11.6.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two lines make all numbers | A receipt for each number | Get the three rules as proofs, not as demands |
| `induction` | The lamp of $0$ and one step with a letter | Check a claim about all numbers in two steps |
| `rw` | Replace the left side by the right side | Follow a calculation line by line |
| One ticket for the class | $6$ and $8$ go in, $3$ and $4$ come out | See at once whether two fractions are the same |
| What a "yes" is worth | Plus with a word missing | Read the claim yourself |

## Think about it

1. What is the receipt of the number $4$? How many times does the word `succ` stand in it?
2. Which two numbers does the drawer keep for $\frac{10}{4}$, and which two for $\frac{10}{-4}$? The number below must be above $0$.
3. Oliver forgets a word in the *first* line: his $m+0$ is always $0$, and the second line is the right one, $m+s(n)=s(m+n)$. What is $3+2$ now? Does the proof of $0+n=n$ with the lamps still go through?

::: {.answers}
**Answers.** 1. `succ (succ (succ (succ zero)))`, with four times `succ`. 2. For $\frac{10}4$ it keeps $5$ and $2$. For $\frac{10}{-4}$ it keeps $-5$ and $2$, because the sign must go to the top. 3. Now $3+0=0$, $3+1=s(0)=1$ and $3+2=s(1)=2$. The proof still goes through: $0+0=0$, and the step is the old one. So this "yes" does not show either that the rule is the plus of Tuesday. The claim $m+0=m$ would show the mistake, for $3+0$ is $0$.
:::

## History notes

**Occasionally useful.** Long before there were such programs, Alfred North Whitehead and Bertrand Russell wrote out mathematics from the first logical steps on paper. Their *Principia Mathematica* appeared in three volumes in 1910, 1912 and 1913. The reader has to be patient. The theorem $1+1=2$ is proved only in the second volume, because numbers come late in this work, as a special case of something more general. The authors add a remark: "The above proposition is occasionally useful. It is used at least three times", and then they say where.

*Source: B. Linsky, "The Notation in Principia Mathematica", and B. Linsky and A. D. Irvine, "Principia Mathematica", Stanford Encyclopedia of Philosophy.*
