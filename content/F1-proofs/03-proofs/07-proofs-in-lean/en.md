---
title: The Missing Nail
form: 2
quote: "Return bent nails to the box. Do not return them to the bridge."
by: "Lid of Ponver's nail box"
---

At the small window of the toll house nobody says good morning. The clerk takes the sheet, reads, and gives it back with one word. Oliver's sheet came back while he was still bowing. The word was "no".

It was their best proof, the one of the third day: if the square of an integer is even, then the integer is even. Oliver had copied it in his finest writing and tied a ribbon round it. There were only three planks in it. Alice had walked over them, and so had Ponver.

There was a small pencil mark behind the first plank.

| Plank | Sentence | Answer |
|---:|---|---|
| 1 | Let $n$ be an integer that is not even. Then $n$ is odd | no |
| 2 | Then $n^2$ is odd, by 3.2 | not read |
| 3 | So $n^2$ is not even | not read |

If a number is not even, what else can it be but odd? What was the clerk missing?

![Figure 1. The window with the grille. The sheet goes in, and it comes back with one word.](figs/01-en.svg)

## What everybody knows

Oliver improved the sheet. He tried it four times that morning.

| New on the sheet | Answer |
|---|---|
| The first plank, written twice as large | no |
| "Everybody knows this" | no |
| "Professor Abel thinks so too" | no |
| A biscuit | no |

The biscuit came back as well. The clerk is not unfriendly. He does one thing only. He has a cabinet with drawers, and in the drawers lie the definitions, the rules, and all theorems that he has once checked. For each line he looks if it is given, if it lies in a drawer, or if it follows from earlier lines by one of the rules. If so, he goes on to the next line. If not, he stops and says "no".

A proof that is written so completely that each step can be checked in this way is called a **formal proof**. In our world the clerk is a computer program. There are several of them, and the one in this book is called **Lean**.

::: {.verse}
**The Small Window**

| I brought the clerk my finest page.
|     "It's known to all," I said.
| He did not smile, he did not rage,
|     He only shook his head.
|
| I brought a biscuit and a smile.
|     He had no use for these.
| The pencil mark said all the while:
|     "A reason, if you please."
:::

## Two words that are not neighbours

While Oliver was looking for a larger pen, Alice did what one can always do: she wrote out what the words mean. She had both definitions from 3.2.

*$n$ is not even* means: there is **no** integer $k$ with $n=2k$.

*$n$ is odd* means: there **is** an integer $j$ with $n=2j+1$.

The first sentence says that something is missing. The second says that something is there. How does one get from the one to the other?

| Number | Twice an integer? | Twice an integer and one more? |
|---:|---|---|
| $6$ | $6=2\cdot3$ | no |
| $7$ | no | $7=2\cdot3+1$ |
| $-5$ | no | $-5=2\cdot(-3)+1$ |
| $\tfrac12$ | no | no |

The last row shows the trouble. The number $\tfrac12$ is not even, and it is not odd either. So "not even" alone does not lead to "odd". One must use that $n$ is an integer, and one must know something about integers: *each integer is even or odd.* That is the sentence from the fork in 3.5, that there is no third sort. On the third day they had used it without a word. We shall call such a small missing sentence a **nail**, because it holds two planks together.

![Figure 2. Out of "not even" there are two doors. For the integers, the sentence from the fork closes one of them.](figs/02-en.svg)

Now Ponver remembered too. On the third day he had stopped at this very place with his pencil in the air. He had wanted to say something, and then there had been soup.

Where does this nail itself lie? If one divides an integer by $2$, the remainder is $0$ or $1$. In the first case it is even, in the second it is odd. That remainders behave like this is proved in Chapter 8, and until then we trust it. The clerk need not trust. He has the nail in a drawer, with its proof.

Alice wrote the missing line on the sheet. The clerk read plank 1, read the nail, read plank 2, and said "no".

This time the mark stood behind plank 3. *So $n^2$ is not even.* They knew that $n^2$ is odd. But who says that an odd number is not even as well? Again it was something everybody knows. This nail they already had. It is the sentence of the small guest in 3.4, and Ponver still had it in his pocket. So Alice wrote that down also.

| Line | Sentence | Lies on |
|---:|---|---|
| 1 | $n$ is an integer and not even | the start |
| 2 | Each integer is even or odd | the nail from 3.5 |
| 3 | $n$ is odd | lines 1 and 2 |
| 4 | $n^2$ is odd | line 3 and 3.2 |
| 5 | No integer is both even and odd | the nail from 3.4 |
| 6 | $n^2$ is not even | lines 4 and 5 |

"Yes," said the clerk.

He says it exactly as he says "no". Oliver gave him the biscuit all the same.

## The clerk's own handwriting

At the window one does not write in English. This is a page the clerk accepts. It says that the sum of two odd integers is even, which is Alice's and Oliver's first proof from 3.2.

```lean
example : ∀ m n : ℤ, Odd m → Odd n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨k, hk⟩
  rcases hn with ⟨j, hj⟩
  exact ⟨k + j + 1, by omega⟩
```

One need not be able to write this. But one can read it, because one knows the proof. We count the lines from `example`. The first line is the claim: for all $m$ and $n$ among the integers `ℤ`, if $m$ is odd and $n$ is odd, then $m+n$ is even. After `by` the proof begins.

| Word | In our language |
|---|---|
| `intro` | Let $m$ and $n$ be integers. Call the facts "$m$ is odd" and "$n$ is odd" `hm` and `hn` |
| `rcases hm` | Since $m$ is odd, there is a $k$ with $m=2k+1$. Call this fact `hk` |
| `rcases hn` | The same for $n$, with a second letter $j$ |
| `exact` | Here is the witness, $k+j+1$. The helper `omega` checks the arithmetic |

While one writes, Lean shows two lists at every moment: what one has, and what is still to be shown. In front of the second it puts the sign `⊢`. That is the near bank and the far bank, and with each line the gap becomes smaller.

![Figure 3. What one has and what is wanted: after the first line, after the fourth, and at the end.](figs/03-en.svg)

And here is the proof with the nails.

```lean
example (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hn
  rw [Int.not_even_iff_odd] at hn
  have h2 : Odd (n ^ 2) := hn.pow
  rw [← Int.not_even_iff_odd] at h2
  exact h2 h
```

The first line gives us the fact `h`, "$n^2$ is even". And `Int.not_even_iff_odd` is the name of a drawer, in which lies: *an integer is not even if and only if it is odd.*

| Line | Words | In our language |
|---:|---|---|
| 2 | `by_contra hn` | Suppose that $n$ is not even. The guest is called `hn` |
| 3 | `rw [...] at hn` | Rewrite `hn` by the sentence in the drawer. Now it says "$n$ is odd": the first nail |
| 4 | `have h2 ... := hn.pow` | So we have a new fact `h2`, "$n^2$ is odd", because powers of odd numbers are odd |
| 5 | `rw [← ...] at h2` | The same drawer, read backwards. Now `h2` says "$n^2$ is not even": the second nail |
| 6 | `exact h2 h` | `h2` contradicts `h`, and the guest must go |

These are the planks of the sheet. Only the end is new: "$n^2$ is not even" is put beside the given `h`, and so the page is a proof by contradiction. If one leaves out the third line, the clerk says "no". We tried it.

![Figure 4. The two nails sit in the same drawer. One goes in from the front, the other from behind.](figs/04-en.svg)

## A "yes" for nothing

Then Oliver became bold. He handed in a theorem of his own: *if an integer is even and odd at the same time, then it is equal to $1000$.* The clerk said "yes".

Oliver wanted to have it framed. But the sentence is a bridge that nobody can step on. No integer is even and odd at the same time, so the promise never has to be kept, and by Chapter 1 it is true. It is as true as "all elephants in this empty cup are green".

![Figure 5. A good bridge with a proof, and nobody who could ever walk over it.](figs/05-en.svg)

The clerk has checked the proof. He cannot know if the sentence says what Oliver wanted to say. Somebody must read the first line and think about it, and that is work for people. His "no" must be read with care too.

| Answer | It means | It does not mean |
|---|---|---|
| yes | each step of this proof has its reason | the sentence says what you meant |
| no | this sheet is not yet a proof | the sentence is false |

The sentence about the even square was true on the third day too, and the old proof was honest. People who write for people may leave out a nail that the reader can put in himself. The clerk only asks if there really is one. In most cases there is. Now and then one looks for it for a long time, and those are the cases for which the window was built.

## The road so far

![Figure 6. The proof of the third day with its two nails. Both lie on the rock.](figs/06-en.svg)

The sheet with the "yes" hangs in the toll house, and beside it Ponver has nailed the one with the "no". Under that he burnt a few lines into the wood:

::: {.verse}
**The Nail**

| The planks were good, the ropes were strong,
| And nothing that we said was wrong.
| We walked across it with a song
| And did not stay to look for long.
| The clerk looked down, and there was none.
| We had it in our heads, each one.
:::

That was the last tale of the week, but not the last evening. Ponver took a lamp and opened the door of his workshop. In the middle stood a small bridge made of matchsticks, with all the planks of a proof in it. One may pull out a single one, he said. Which would you take, if you wanted the most to fall?

## The mathematical secret

> **What was missing.** For each integer $n$: $n$ is not even if and only if $n$ is odd.
>
> **What the clerk checks.** A formal proof is a list of steps in a fixed language. A program such as Lean accepts it only if each step follows by the rules from the hypotheses, the definitions and what has been proved before.

How to read it: the first sentence is two sentences, as always with "if and only if". "Not even gives odd" says that there is no third sort. "Odd gives not even" says that no integer belongs to both sorts. Each needs its own proof.

The last tale also fits on a page for the clerk. `¬` means "not", `ℕ` are the natural numbers $0,1,2,3$ and so on, and `Nat.Prime` means "is a prime".

```lean
example : ¬ ∀ n : ℕ, Nat.Prime (n ^ 2 + n + 41) := by
  intro h
  have h40 := h 40
  norm_num at h40
```

The library of drawers that Lean uses here is called Mathlib. All three pages come from the Math 3.0 handbook, the textbook that belongs to these tales, and we have put them through Lean once more.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Formal proof | A clerk with drawers and no opinions | To have each step checked |
| The missing nail | "Not even" and "odd" with a gap between | To find steps that everybody makes and nobody writes |
| Write the words out | What is missing, and what is there | To see whether two words really say the same |
| Goal, and what one has | The far bank and the near bank | To know what is still to be done |
| A "yes" for nothing | A bridge that nobody can step on | To read the claim oneself |

## Think about it

1. A sheet says: "$x^2=9$. So $x=3$." Where does the clerk put his mark? What must be added to the sheet so that the step is right?
2. Somebody writes: "If $n$ is a number and not positive, then it is negative." Which nail is missing? Find the case that the writer forgot.
3. Read the page about $40$. Which line is Oliver's step onto the plank?

::: {.answers}
**Answers.** 1. Behind "so $x=3$". From $x^2=9$ one gets only $x=3$ or $x=-3$. If the sheet also says that $x$ is positive, the step is right. 2. The sentence that there is no third sort, and here it is false: $0$ is not positive and not negative. This nail cannot be made. The claim itself must be changed, for example to "negative or zero". 3. `have h40 := h 40`. The guest `h` says that all the numbers are primes, and here he is asked about $40$. In the last line the helper `norm_num` calculates $1681$, finds that it is not a prime, and the guest is refuted.
:::

## History notes

**Euclid's missing nail.** In Book VII of the *Elements* the seventh definition says what an odd number is: one that is not divisible into two equal parts, *or* one that differs by a unit from an even number. Those are two descriptions, and that they fit the same numbers is not proved there. David Joyce remarks this in his edition. He adds that a later proposition, IX.22, uses the step, and that this proposition and many that depend on it are not justified as long as the gap is not filled. It is the nail of this tale.

*Source: David E. Joyce, "Euclid's Elements", guides to Definition VII.7 and Proposition IX.22, Clark University.*

**A clerk for a very long proof.** How does one pack equal balls as densely as possible? In 1998 Samuel Ferguson and Thomas Hales had a proof that the pile of the fruit seller is the best. The referees found it so hard to check that it was printed in full only in 2006, and without their complete certificate. In 2003 Hales announced a project to have each step checked by programs of the clerk's kind. The report on the finished work appeared in January 2015. The hardest part takes about $5000$ hours of computing.

*Source: Thomas Hales and others, "A formal proof of the Kepler conjecture", arXiv 1501.02155.*
