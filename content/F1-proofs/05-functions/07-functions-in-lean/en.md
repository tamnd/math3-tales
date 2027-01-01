---
title: The Clerk Reads the Tickets
form: 2
quote: "Have you read it? Yes. And did you like it?"
by: "Loxenn at the small window. The second question is still waiting there"
---

The small window had an iron grille, and on Sunday morning there was light behind it. One saw two grey sleeves, a lamp and a stamp. These belonged to the clerk. Whatever one pushed through the slot was read line by line, and then came a "yes" or a "no". Nobody had ever got a third word out of him.

All rules of the cloakroom had to pass this window before the evening. Until now Loxenn had kept them in his head, and this was his last day. Oliver began with the safest one. The umbrella of ticket $n$ hangs on hook $2n$, so no two umbrellas share a hook. He pushed a hundred tickets through the slot, each with the number of its hook, and no hook came twice.

The clerk read all of them, laid the last one down and said "no". What was wrong with the tickets?

## What a hundred tickets say

Nothing was wrong with them.

| Ticket | 1 | 2 | 3 | 99 | 100 |
|---|---:|---:|---:|---:|---:|
| Umbrella hook | 2 | 4 | 6 | 198 | 200 |

They show that among the first hundred umbrellas no two share a hook. If the rule were made only for the 120 tickets of the house, twenty more would have finished the work, for then each case would have been tried. But the rule on the wall said "for each number". After ticket 100 comes 101, and so on without an end, and about those the heap said nothing.

![Figure 1. Oliver at the small window. The hundred tickets are right, and they are not enough.](figs/01-en.svg)

::: {.verse}
**A Hundred Tickets**

| A hundred good tickets were pushed through the grille,
| with umbrellas on hooks in a row.
| The clerk read each ticket. The foyer stood still.
| He put down the last and said "no".
|
| Each ticket was right, and no fault had he found,
| but "all" has a much longer tail:
| for one hundred one he was given no ground,
| nor for those that come next on the rail.
:::

What the clerk wants is a **proof**, a text in which each line has its reason in the lines before it or in something that is given. To check such a text one needs patience and no opinion at all, and so a computer can do it. A program of this kind is called a **proof assistant**. The one in this section is called Lean, and the clerk is our picture of it. You need no computer to read on.

One has to speak to Lean in its own language. The umbrella rule looks like this:

```lean
def double : ℕ → ℕ := fun n => 2 * n

#eval double 7          -- 14
#eval (fun n : ℕ => n ^ 2) 7   -- 49
```

The first line gives the rule a name, `double`. After the colon stands its **type**. Here `ℕ → ℕ` says that a natural number goes in and a natural number comes out. These are the domain and the codomain of section 5.1, and Lean wants them for each function. Then comes the rule itself: `fun n => 2 * n` is read "$n$ goes to $2n$".

The two lines with `#eval` are not proofs. They ask Lean to calculate a value, and the clerk has nothing to do with it. Lean writes `double 7` without brackets. What stands behind the two dashes is a note for people, here the result. In the last line a rule has no name at all. It squares its number, and for 7 this gives 49.

![Figure 2. A function with its type. The type says what may go in and what will come out.](figs/02-en.svg)

## Two names for one guest

How can one speak about all numbers in a few lines? Loxenn knew a case. Long ago there were two gentlemen in his list of regular guests. He was discreet and called them Mr $a$ and Mr $b$. Each regular guest had one hook, and no two guests ever shared one. Yet Mr $a$ had hook 12, and Mr $b$ had hook 12 as well. For a whole winter Loxenn was sorry for Mr $b$, who only came when Mr $a$ was away. In spring he understood. It was one gentleman, and he had put himself down twice.

![Figure 3. Two names in the list, one hook. If no hook is shared, then both names belong to one guest.](figs/03-en.svg)

This gives the sentence that the clerk needs. "No hook is shared" means: whenever two names $a$ and $b$ have the same hook, they are two names for the same thing. One need not know which thing, and so the sentence speaks of all things together. In section 5.4 such a function was called injective.

Lean needs a few signs to write this down. `∀` says "for all", and `∃` says "there is". An arrow between two statements says "if, then", and `∧` says "and". The letters `α` and `β` stand for the domain and the codomain. As a number has the type `ℕ`, so a statement has the type `Prop`. In Lean's library the three words of section 5.4 look like this, a little simplified:

```lean
def Function.Injective (f : α → β) : Prop :=
  ∀ a₁ a₂, f a₁ = f a₂ → a₁ = a₂

def Function.Surjective (f : α → β) : Prop :=
  ∀ b, ∃ a, f a = b

def Function.Bijective (f : α → β) : Prop :=
  Function.Injective f ∧ Function.Surjective f
```

Read the second line aloud: for all $a_1$ and $a_2$, if $f(a_1)=f(a_2)$, then $a_1=a_2$. No hook is shared. The next definition says: for each hook $b$ there is something that hangs on it, so no hook is empty. The third one asks for both. We shall need only the first.

## Three lines at the window

Oliver went back with two names in place of a hundred tickets. He had written: "Let $a$ and $b$ be tickets with the same umbrella hook. So $a$ and $b$ are the same ticket."

It was "no" again, and this time because of the word "so". The second sentence is what he had to show, and he had given no reason for it. He had not even used how the hooks are found.

If the hooks are the same, then $2a=2b$. If $a$ were smaller than $b$, then $2a$ would be smaller than $2b$. If $a$ were larger, then $2a$ would be larger. Neither is the case, so $a=b$. In Lean this becomes:

```lean
example : Function.Injective double := by
  intro a b h
  have h2 : 2 * a = 2 * b := h
  omega
```

| Line | What it says | What is still to show |
|---|---|---|
| `example ... := by` | This is the claim, and now come the steps | The umbrella rule is injective |
| `intro a b h` | Let $a$ and $b$ be two names. The note `h` says that they have the same hook | $a=b$ |
| `have h2 ... := h` | By its definition `double a` is $2a$. So the note `h` is already the reason for $2a=2b$ | $a=b$ |
| `omega` | The rest is calculation | nothing |

The word `omega` calls a helper inside Lean. It decides questions about whole numbers in which the unknown numbers are only added, compared or multiplied by fixed numbers. This is one of them.

The clerk said "yes", in the same voice as before.

![Figure 4. The claim, and below it the three lines of the proof. Each line uses only what stands above it.](figs/04-en.svg)

## Backwards from the goal

Alice had a rule made of two steps. The first step $f$ gives each guest a ticket, and no two guests get the same one. The second step $g$ gives each ticket an umbrella hook, and no two tickets get the same one. So no two guests should share a hook. She did not know how to begin, and therefore she began at the end.

Let $a$ and $b$ be two names for guests with the same hook. She has to show that they are the same guest. What would be enough for this? The same ticket. And what would be enough for the same ticket? The same hook, and this is given.

| In Lean | In words | What is still to show |
|---|---|---|
| `intro a b h` | $a$ and $b$ have the same hook, and this is `h` | the same guest |
| `apply hf` | The first step shares no ticket, so the same ticket is enough | the same ticket |
| `apply hg` | The second step shares no hook, so the same hook is enough | the same hook |
| `exact h` | This is exactly the note `h` | nothing |

Here `hf` and `hg` are the two given facts: $f$ is injective, and $g$ is injective. With `apply` one uses a known fact, and with `exact` one hands in just what is asked for. One may walk backwards like this, because each step says "it is enough". It would be worthless to ask what follows from the goal. The same guest has the same ticket, that is true, but it does not help to show that it is one guest.

![Figure 5. Above, the way of a guest to the hook. Below, the way of the proof, from the goal back to what is given.](figs/05-en.svg)

## What the clerk does not know

Oliver had grown bold. He wished to show that on the long rail no hook stays without an umbrella, so he handed in: "For each umbrella there is a hook." The answer was "yes", and he put a tick on his list.

Loxenn looked at the rail and pointed to hook 7. No umbrella belongs there, because $2n$ is never 7. The clerk had made no mistake. Oliver's sentence is true, and it is true for each function in the world. What he had meant was "for each hook there is an umbrella". Two words had changed places, and nobody behind a grille can know what somebody in front of it had in mind.

![Figure 6. The sentence that Oliver wrote and the sentence that he meant. Only the first one is true.](figs/06-en.svg)

A second trap is of the same sort. In Lean each function must have a value for each input. So on the natural numbers Lean answers `2 - 5` with `0`. Whoever thinks of the subtraction of school may prove a true sentence, but it is about another subtraction.

So the work is divided. The clerk checks each line. If he says "yes" to a proof of three hundred pages, then the reader has to read the claim and the definitions in it, and need not search each page for a hole. But a person must find the claim and the reasons, and a person must judge if the claim says what was meant. For this one reads it aloud, slowly, before one pushes it through the slot.

## The road so far

![Figure 7. From a hundred examples to a proof that somebody without an opinion can check.](figs/07-en.svg)

::: {.verse}
**Two Names**

| If no two guests may share a hook,
| and $a$ and $b$ have one,
| then strike a name out of the book:
| two names, one guest. It's done.
|
| And if the start is hard to see,
| stand at the goal instead.
| "What is enough?" will be the key
| and show the step ahead.
:::

By evening all rules had passed. The clerk put his stamp into its box and closed the shutter without a word. Then Loxenn hung three coats on a small rail with three hooks and gave it to Oliver. On his last evening, he said, he would like to see one fault and no more: one shared hook without an empty one, or one empty hook without a shared one. Can Oliver do him this favour?

## The mathematical secret

> **The check.** A proof assistant reads a statement and a proof and checks each step. A "yes" says that the statement, as it is written, has been proved. A "no" says only that this text is not a proof. The statement can still be true.
>
> **Types.** `f : α → β` says that $f$ is a function with domain `α` and codomain `β`. It has a value for each element of `α`. Statements have the type `Prop`.
>
> **To prove "injective".** Let $a$ and $b$ be elements of the domain with $f(a)=f(b)$. Show that $a=b$.
>
> **The composite.** If $f:A\to B$ and $g:B\to C$ are injective, then $g\circ f$ is injective. From $g(f(a))=g(f(b))$ follows $f(a)=f(b)$, since $g$ is injective, and then $a=b$, since $f$ is injective.
>
> **Other signs in Lean.** The image of $S$ is `f '' S`, and the preimage of $T$ is `f ⁻¹' T`. The composite is `g ∘ f`. The theorem of section 5.5, that $f$ has an inverse exactly when it is bijective, has the name `Function.bijective_iff_has_inverse`.

The box writes the proof of the composite forwards, from the given hook to the guest. Alice walked it backwards. It is the same proof, and Lean accepts both directions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Examples are no proof of "all" | A hundred tickets and a "no" | To see what is still missing |
| Two names | The gentleman who was in the list twice | To prove that nothing is shared |
| Type of a function | A slot for what goes in and one for what comes out | To know what a rule may be asked |
| Backwards proof | "What would be enough?" | To find a beginning |
| Statement and meaning | "For each umbrella a hook" | To check what the clerk cannot check |

## Think about it

1. A rule is written `fun n : ℕ => n + 1`. What is its type, and what does it give for 4?
2. The coat of ticket $n$ hangs on hook $2n-1$. Prove with two names that no two coats share a hook.
3. Somebody wants to show $a=b$ and remarks: "If $a=b$, then $a^2=b^2$, and $a^2=b^2$ is true here." Why does this not help?

::: {.answers}
**Answers.** 1. The type is `ℕ → ℕ`, and for 4 the value is 5. 2. Let $a$ and $b$ be tickets with $2a-1=2b-1$. Add 1 on both sides: $2a=2b$. Halve both sides: $a=b$. So two names with the same hook are one ticket. 3. The step goes in the wrong direction. It would be needed that $a=b$ follows from $a^2=b^2$, and this is false in general: $(-3)^2=3^2$, but $-3\neq3$.
:::

## History notes

**Nearly four times as long.** From 1968 on the Dutch mathematician N. G. de Bruijn worked on Automath, a language for mathematics so exact that a computer can check it. A whole textbook was translated into it, Landau's *Grundlagen der Analysis*, which builds the numbers from the beginning. De Bruijn saw that such a text gets longer than the book by a factor that stays about the same: "it does not increase if we go further in the book." Later Freek Wiedijk compressed both texts of Landau's book on a computer and compared them. The one for the machine was 3.7 times as long.

*Source: Freek Wiedijk, "The de Bruijn factor", Radboud University Nijmegen. MacTutor, "Nicolaas de Bruijn".*

**Two papers with one number.** For each file a computer can calculate a short number, a kind of ticket. If two files have the same ticket, one takes them for the same file. But there are more possible files than tickets, so somewhere two different files must share one, and one hopes that nobody finds them. In February 2017 the CWI in Amsterdam and Google showed two different PDF files with the same ticket. The method was called SHA-1 and was more than twenty years old. The search had taken 9,223,372,036,854,775,808 calculations. They advised everybody to change to a newer method.

*Source: Google Security Blog, "Announcing the first SHA1 collision", 23 February 2017.*
