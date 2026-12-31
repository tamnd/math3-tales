---
title: The Small Window
form: 2
quote: "I wished him a good evening. He said no. I must admit that he was right."
by: "Oliver, on a postcard to his aunt"
---

The clerk behind the grille knew two words, and he used them one at a time.

"Good evening," said Oliver.

"No," said the clerk.

Oliver was a little hurt. But the clerk had not meant it rudely. People pushed papers under his grille, he compared what stood on them, and then he said "yes" or "no". He had heard no reason for a good evening, so he had refused it. It was eleven o'clock. The night train stood at platform 2, and the way to platform 2 went past this window.

Alice pushed the first paper through. *The train leaves from platform 2. We are quite sure.* No. Oliver wrote in larger letters, and that was no help. So they looked at what the clerk took and what he gave back.

| The paper | The clerk | What was on it |
|---|:---:|---|
| Good evening | no | No claim and no proof |
| The train leaves from platform 2, we are sure | no | A claim and no proof |
| $2+2=5$, for one can compute it | no | A claim, and a proof that does not prove it |
| $2+2=4$, for one can compute it | yes | A claim, and a proof of just this claim |

Now they saw his whole work. A paper must have two parts, a claim and a proof. The clerk does not ask if the claim is interesting, new or welcome. He asks one thing: is this a proof of exactly this claim? A proof that is written so exactly that such a clerk can check it, step by step and by fixed rules, is a **formal proof**.

![Figure 1. The small window beside the gate. The clerk compares the claim with the proof and says yes or no.](figs/01-en.svg)

## The first yes

There are such clerks outside the Kingdom of Why too. They are computer programs, and the one of this book is called **Lean**. A paper for Lean is written in its own language. Here is the one that got a yes.

```lean
theorem two_plus_two : 2 + 2 = 4 := rfl
```

It looks like a telegram, but it has only four parts. The word `theorem` says that a claim is coming. Then comes its name, `two_plus_two`, so that one can find it again. After the colon stands the claim, `2 + 2 = 4`. And after the sign `:=` stands the proof, `rfl`. This short word means: compute both sides, and they are the same. Lean does that, finds 4 and 4, and is content. When Lean accepts a line, it says nothing at all.

![Figure 2. The paper with its four parts: keyword, name, claim and proof.](figs/02-en.svg)

If one writes a 5 in the place of the 4, the claim is false. Lean computes 4 on the left and 5 on the right, and it answers with an error. The word `rfl` is no charm that makes a claim true. It is a step, and the clerk tries it.

## Letters, pairs and machines

But their reason for platform 2 was not a sum. It had letters and an "if" in it. How does one hand over a proof of an "if"? For each connective of this chapter one must know what a proof of it looks like.

| In this book | At the window | What a proof of it is |
|---|---|---|
| $p\land q$ | `p ∧ q` | A pair: a proof of $p$ and a proof of $q$ |
| $p\lor q$ | `p ∨ q` | A proof of one of the two is enough |
| $p\Rightarrow q$ | `p → q` | A machine: a proof of $p$ goes in, a proof of $q$ comes out |
| $\lnot p$ | `¬p` | A machine: a proof of $p$ goes in, a contradiction comes out |

The signs are nearly the old ones, only the arrow is thinner. New is the last column. In the last row, "a contradiction" is a proof of something like $q\land\lnot q$, which tale 1.5 called by this name. Nobody can have such a proof. So whoever owns the machine for `¬p` knows that nobody can ever bring a proof of $p$ to put in.

Take the first row, and let us use it at once. If "tea and cake" is certain, then "cake and tea" is certain too. The clerk wants even that in writing.

```lean
theorem swap_parts (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

Again there are the name, the claim after the colon and the proof after `:=`. Between the name and the colon stands what is given, in round brackets. The first bracket says that `p` and `q` are statements, and `Prop` is the word of Lean for "statement". The second bracket says that somebody has a proof of `p ∧ q`, and this proof is called `h`. That is the premise. It is a pair, so one can take it apart: `h.1` is the first half and `h.2` the second. The pointed brackets put a new pair together, with the second half in front.

![Figure 3. A proof of "p and q" is a pair. The new pair has the same halves in the other order.](figs/03-en.svg)

::: {.verse}
**The Clerk**

| He does not smile, he does not frown.
| He takes your paper, puts it down,
| And reads each letter, one by one.
| He nods or shakes. And he is done.
|
| He will not say your proof is deep.
| He will not say it made him weep.
| But if a step is missing there,
| He finds the hole. He finds it where
| You wrote "of course" and hurried on.
| He says his "no", and you are gone.
:::

## The dark lamp, letter by letter

Now came the paper for the lamp. In words it says: if the points are stuck, the lamp burns; the lamp does not burn; so the points are not stuck. Let `p` be *the points are stuck* and `q` *the lamp burns*. Alice wrote:

```lean
theorem mt_example (p q : Prop) (hpq : p → q) (hnq : ¬q) : ¬p :=
  fun hp => hnq (hpq hp)
```

The letters "mt" stand for modus tollens. The first line has nothing new. Two things are given, and each has a name. `hpq` is the sign beside the points, a machine from "stuck" to "burns". `hnq` is the dark lamp. It says *not burning*, so by the table it is a machine too: if somebody came with a proof that the lamp burns, `hnq` would turn it into a contradiction. The claim is `¬p`, *not stuck*. So Alice must hand over a machine too, one that takes "stuck" and ends in a contradiction.

The second line builds it. The word `fun` begins a machine, and `hp` is what one puts in: suppose that somebody brings a proof that the points are stuck. The sign `=>` stands between what goes in and what comes out. It is not the arrow $\Rightarrow$ of an "if". Behind it one reads from the inside to the outside. `hpq hp` means: put `hp` into the first machine. Out comes a proof that the lamp burns, and this one step is modus ponens. `hnq (hpq hp)` means: put that into the second machine. Out comes a contradiction. This is the thought of the driver in the afternoon, only slower. If the points were stuck, the lamp would burn, and it does not.

![Figure 4. Two machines in a row. Together they are the machine that the claim asks for.](figs/04-en.svg)

For a moment nothing was to be heard but the pencil of the clerk. "Yes," he said.

The second step was still missing: platform 2 or stuck, not stuck, so platform 2. They wrote it in the same way, and it got its yes. We leave that paper out, but its idea is short. Whoever is given an "or" does not know which part has the proof, so he must be ready for both cases. If it is a proof of "platform 2", that is what we want. If it is a proof of "stuck", the machine for "not stuck" makes a contradiction out of it, so this case cannot happen.

Not every step must be built by hand. Many checked proofs come with Lean, and many more lie in its large library, **Mathlib**. Each has a name, and one may use it. The second law of De Morgan is called `not_or`.

The timetable in the golden frame, $p\lor\lnot p$, is called `Classical.em`, and it is a special case. By our table, a proof of it would be a proof of $p$ or a proof of $\lnot p$. But there are statements for which nobody has the one or the other. So Lean does not build this proof out of the parts. It takes it from a principle that most of mathematics accepts, and this book too: each statement is true or false, even if nobody knows which. Lean can tell for each proof whether this principle was used.

## What the clerk does not see

Oliver wanted to thank the clerk for finding out that the points were in order. But the clerk had not found that out. He had never seen the points. He knew that `¬p` follows from `p → q` and `¬q`, for any two statements. That `p` meant the points, that the sign was true and that the lamp was dark, he had taken from the paper. It was Alice who had gone to the lamp.

![Figure 5. Two sorts of work. The clerk compares claim and proof, and people take care of the rest.](figs/05-en.svg)

The paper could also have been wrong in another way. Suppose that Oliver had mixed up the letters and had claimed `¬q`, *the lamp does not burn*, in the place of `¬p`. That is one of the given things, so `hnq` is a correct proof of it. The clerk would have said yes, and it would have been a perfect proof of the wrong sentence. The clerk cannot know what somebody wanted to say. And he never says why a thing is true. For that one needs Alice's words and the picture with the two rings.

So the two sorts of reader need each other. A person sees the reason, but may miss a hole in the proof. The clerk finds each hole, but he sees no reason.

## The road so far

![Figure 6. What lies on what. The yes of the clerk carries the chain, and what the people have seen carries the premises.](figs/06-en.svg)

The gate opened. At the top of the stairs Vernaxa made the first hole in the tickets, and one minute before midnight the travellers climbed into the train. Behind them she walked along the platform and called: "Every door is locked!"

The clerk would write `p` for that, one letter for the whole train. But how many doors must one try before this letter is true, and what must one do to show that it is false?

## The mathematical secret

> **Definition.** A **formal proof** is a proof in an exact language in which a program can check each step by fixed rules.
>
> **A line of Lean** has the form `theorem name (given things) : claim := proof`. Each given thing has a name. Lean accepts the line only if the proof proves exactly this claim from the given things.
>
> **What a proof is.** A proof of `p ∧ q` is a pair. A proof of `p → q` turns each proof of `p` into a proof of `q`. A proof of `¬p` turns each proof of `p` into a contradiction.
>
> **What the check does not say.** It does not say that the given things are true in the world, that the claim says what somebody meant, or why it is true.

Read `h : p ∧ q` as "h is a proof of p and q", and `hpq hp` as "hpq, applied to hp". In this book the reason in words always comes first. A piece of Lean only shows that no step is missing. Whoever wants to try the three pieces can type them at live.lean-lang.org, without installing anything. For a sign that is not on the keys, type a backslash, right after it a short word, and then a space. The word is `and` for `∧`, `or` for `∨`, `to` for `→` and `not` for `¬`. For the pointed brackets it is only the sign `<` or `>`.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Formal proof | A paper that the clerk can read | To check a proof without having to understand trains |
| Claim and proof | The colon and the sign `:=` | To find the way in a line of Lean |
| Proof of "and" | A pair that one can take apart | To use one half, or to build a new pair |
| Proof of "if" | A machine with a proof as input | Modus ponens: put it in, take it out |
| Proof of "not" | A machine that ends in a contradiction | The dark lamp |
| The limits of the check | The clerk who never saw the lamp | To know what people must still look at |

## Think about it

1. In the paper `swap_parts`, which part is the name, what is given, what is the claim, and what is the proof?
2. Somebody writes `example : 3 + 4 = 7 := rfl` and then the same line with 8 in the place of 7. What does Lean say to each? (The word `example` is a `theorem` without a name.)
3. What does this line claim, and why is `h.1` a proof of it? `example (p q : Prop) (h : p ∧ q) : p := h.1`. Would it also work with `p ∨ q` in the place of `p ∧ q`?

::: {.answers}
**Answers.** 1. The name is `swap_parts`. Given are two statements `p` and `q` and a proof `h` of `p ∧ q`. The claim is `q ∧ p`, and the proof is the pair of `h.2` and `h.1`. 2. The first line is accepted, because both sides compute to 7. The second one gives an error, because 7 is not 8. 3. It claims that from "p and q" follows "p". The proof `h` is a pair, and its first half is a proof of `p`. With "or" it does not work, because from "p or q" the statement "p" does not follow: "p" can be false and "q" true.
:::

## History notes

**A program made of a family.** In 1955 and 1956 Allen Newell, Herbert Simon and Cliff Shaw planned a program that should find proofs in logic, the Logic Theorist. In January 1956 it did not yet run on a computer. So Simon gave a card to his wife, to each of his three children and to some students. On each card stood the task of one part of the program, and together they played the machine. Later it ran on a real computer and proved 38 of the first 52 theorems in a famous book of logic, Principia Mathematica. The people with the cards had only to follow their rules exactly, and that is the whole work of the clerk.

*Source: Jeremy Norman, HistoryofInformation.com, "Newell, Simon and Shaw Develop the First Artificial Intelligence Program".*
