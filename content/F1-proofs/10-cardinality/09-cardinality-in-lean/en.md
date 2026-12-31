---
title: The Clerk and the Endless List
form: 2
quote: "Please push through the slot only what is shorter than your journey."
by: "Notice beside the small window in the station"
---

Oliver came to the station with a suitcase full of even numbers.

He had written all night. The form for the journey had half a page of room for things that one takes along, and he wanted to take along something endless. In the suitcase lay a hundred pages with fifty numbers on each, beginning with 0. Above them he had written: *This is a list of all the even numbers.* The last one was 9,998, and after it Oliver had fallen asleep.

At the end of the platform was a small window with a grille. Behind it burned a lamp, and under the lamp lay two hands in grey sleeves. That was the clerk. One pushed a claim through the slot, together with its proof, and he checked it line by line. If each step was right, he said yes, and otherwise no. Oliver pushed the first page through the slot, then all the others.

"No," said the clerk.

![Figure 1. The small window at the station. The form has half a page, and Oliver's list has a hundred.](figs/01-en.svg)

He did not say why. The porter, who had brought the luggage, knew the reason: 10,000 is an even number too, and it was on none of the hundred pages. The claim above the list was false. There was only the beginning of the list.

Alice took the form and wrote a single line on it: *at place $n$ stands the number $2n$.* This is a rule for the whole list. What stands at place 500? The number 1,000. At place 7 million? 14 million. The line answers each question of this kind, although nobody has written the answers down. And now the claim has a proof: each even number is $2n$ for some $n$, so it stands at place $n$.

| Endless thing | The rule on one line | A question to the rule | Answer |
|---|---|---|---|
| the first move in the hotel | who lives in room $n$ goes to room $n+1$ | who gets room 1000? | the guest from room 999 |
| the even numbers | at place $n$ stands $2n$ | what stands at place 500? | 1000 |
| a drum pattern | strike if 3 divides the number of the beat | what happens at beat 900? | a strike |

So an endless list fits on half a page if it has a **rule** that says for each place what stands there.

![Figure 2. Two ways to hold a list. The strip of paper stops somewhere. The rule takes a place and gives the number.](figs/02-en.svg)

::: {.verse}
**One Line**

| A list that never comes to rest
| Will never fit into a chest.
| You write all night, you write all day,
| And most of it is far away.
|
| But say in one short line instead
| How every entry can be read,
| And half a page is quite enough
| For all of that unending stuff.
:::

## A list that nobody knows

Has each endless list such a rule? No. A rule is a text, and all texts together are countable. The drum patterns are not. So most patterns have no rule that anybody could write down.

Then Alice had a problem. She wanted to take along the evening with the drummer: *no list contains all patterns.* This speaks of all lists, and also of those that nobody can describe. How can half a page speak of them?

It is done with a letter. Alice writes $f$ for a list and says nothing more about it. Whoever comes with a list may put it in for $f$. For each list one can ask two things at once: which page, and which beat? The answer is strike or rest. More than this she never uses.

From $f$ she makes the new pattern by a rule. At beat $n$ look at page $n$, there at beat $n$, and do the opposite. This rule is one line long, whatever $f$ may be.

![Figure 3. Above, the list f with two slots, one for the page and one for the beat. Below, the new pattern. It has one slot, puts the same number into both slots of f, and does the opposite.](figs/03-en.svg)

## Five lines on the form

The clerk reads only a language in which each word has one fixed meaning. The language is called **Lean**. The hands in the grey sleeves are only our picture: behind the grille works a program, and it is called Lean too. This is the proof from Tale 10.5 as Lean reads it.

```lean
theorem diagonal (f : ℕ → ℕ → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨k, hk⟩ := hf (fun n => !f n n)
  have h := congrFun hk k
  simp at h
```

One does not have to be able to write this. But one can read it, if somebody points at the signs. The sign `¬` means "not". `Function.Surjective f` says that each pattern stands on some page of $f$. With `:= by` the claim ends and the steps of the proof begin. The piece `fun n => !f n n` is a rule like the one on Alice's form: it takes $n$ and gives what stands behind the arrow. There `!` turns strike into rest and rest into strike. In `⟨k, hk⟩` two things are held together, a page and a fact about it. And `congrFun` is the step "if two patterns are equal, they agree at each beat".

| On the form | In words |
|---|---|
| `f : ℕ → ℕ → Bool` | $f$ takes a page and a beat and gives one of two answers |
| `¬ Function.Surjective f` | the claim: it is not so that each pattern stands on some page |
| `intro hf` | suppose that each pattern does stand on some page, and call this `hf` |
| `obtain ⟨k, hk⟩ := hf (fun n => !f n n)` | then the opposite pattern does too: call its page $k$, and call this fact `hk` |
| `have h := congrFun hk k` | page $k$ and the opposite pattern agree at each beat, so also at beat $k$ |
| `simp at h` | so a strike would be a rest there: this cannot be, and the supposition falls |

In `!f n n` the letter `n` stands twice, once for the page and once for the beat. This is the diagonal.

At first Alice forgot the last step. It seemed to her that everything had been said. "No," said the clerk. She added it. "Yes," said the clerk, in the same voice.

So a no does not always mean that the claim is false. Oliver's claim was false, but this one was just as true a minute before. The no means only that the paper is not a proof of its claim.

And did the clerk look through the lists? There are too many, and each is endless. He read five lines. Each step is right for *every* $f$, and therefore the claim is right for every $f$ too.

## One word for the fractions

Now Oliver wanted to take something along too. The fractions are countable, he said, everybody knows that. "No," said the clerk. "Everybody knows that" is not a step.

But there is a very short paper that he accepts.

```lean
example : Countable ℚ := inferInstance
```

Here ℚ is the name for all fractions. On the left of `:=` stands the claim, and on the right one word instead of a proof. Is that not the same as "everybody knows that"? It looks so. But the word is an order. It says: go to the shelf and find a proof for this.

Behind the clerk there is a long shelf, called **Mathlib**, with proofs that many people have written. On it lies a proof that the fractions are countable. It rests on other proofs, and these on others again, down to a few basic rules. All these proofs have gone through the window too. Only the basic rules are taken without a proof. If there had been no such proof on the shelf, the one word would have got a no.

![Figure 4. The one word goes to the shelf. The proof that lies there rests on other proofs, and in the end all of them rest on the basic rules.](figs/04-en.svg)

So "it is known" can be a good reason, as long as somebody can fetch the proof.

## A yes for five hats

Last of all, Oliver remembered the umbrella stand. Thirteen umbrellas, twelve holes, so two must share a hole. He found a paper that somebody had left on the bench, and it seemed to say just this.

```lean
example (f : Fin 5 → Fin 4) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

"Yes," said the clerk. Oliver threw his hat into the air. The clerk had approved the umbrellas!

Had he? Read the first line. `Fin 5` stands for five things with the numbers 0 to 4, and `Fin 4` stands for four places. The sign `∃` means "there is", and `∧` means "and". So the rest of the line says: there are things $x$ and $y$, they are different, and they get the same place. The second line fetches the pigeonhole principle from the shelf, under its long name, and `by simp` checks that 4 is less than 5. All this is right. But no thirteen stands there, and no twelve. Somebody had proved it for five hats on four hooks.

| What Oliver meant | What stood on the paper |
|---|---|
| 13 umbrellas | five things |
| 12 holes | four places |
| two umbrellas share a hole | two things share a place |
| not on the paper | proved, and the clerk said yes |

![Figure 5. On the left stands what the paper says, and the yes belongs to it. On the right stands what Oliver had in mind. The clerk has not seen it.](figs/05-en.svg)

A yes belongs to the sentence that stands on the paper, letter by letter. Whether this is the sentence that one wanted, the clerk does not ask. It is the one question that he leaves to us. For the umbrellas one would have to write 13 and 12 in the first line, and then ask at the window once more.

## The road so far

![Figure 6. What rests on what. A rule holds an endless list, a letter stands for each list, and the yes belongs to exactly this claim.](figs/06-en.svg)

Alice folded her half page and put it into the pocket of her yellow dress. There was even some room left on it.

::: {.verse}
**At the Small Window**

| The clerk has read it, line by line.
| He does not nod, he makes no sign.
| He never asks us why we came,
| For him all claims are much the same.
|
| His yes is good for what we wrote,
| For every letter of the note.
| If what we meant was something more,
| It still is waiting at the door.
:::

The porter shook hands with everybody, and with Euclid too. Alice took her umbrella, so now twelve umbrellas were left for twelve holes, and he was visibly relieved. Then the train came. In the dining car the drummer was already sitting, his sticks beside the plate. He had written six patterns on six cards and put them face down on the tablecloth. Who can tell him a pattern that is on none of them? And at how many beats must one look for that?

## The mathematical secret

> **An endless list is a map.** A list of patterns is a map $f$ that gives for each page $k$ and each beat $n$ a value $f(k)_n$, strike or rest. It can be used in a proof without being written down.
>
> **The diagonal argument as a check.** For each such $f$ the pattern $d$ with
> $$d_n=1-f(n)_n$$
> is not in the list. If it were $f(k)$, then at beat $k$ we would have $f(k)_k=1-f(k)_k$, and no 0 and no 1 fulfils this.
>
> **What a yes means.** If the program accepts a proof, then the claim that was typed follows from its basic rules. Whether this claim says what we had in mind, a person must check by reading it.

In the language of the window $f(k)_n$ is written `f k n`, without brackets, and `!` does what the subtraction from 1 does in the formula. The line `intro hf` begins a proof by contradiction as in Chapter 3: one supposes the opposite and comes to something impossible.

For the secret one also relies on the program itself. The part of it that has the last word is kept small on purpose, so that people can examine it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A rule instead of a list | One line against a hundred pages | To hold something endless in the hand |
| A letter for each list | The empty place $f$ on the form | To speak of all lists at once |
| No | The paper without its last step | To know that a proof has a gap, not that the claim is false |
| One word | The way to the shelf | To use what others have proved |
| Yes | Five hats on four hooks | To read once more what stands there |

## Think about it

1. Write a rule on one line for the odd numbers 1, 3, 5, ... with places 0, 1, 2, ... What stands at place 100?
2. In the proof the supposition is applied to `fun n => !f n n`. What goes wrong if one takes `fun n => f n n` instead?
3. The clerk says no to a paper. Somebody concludes that the claim is false. Give an example from the tale against this.
4. Oliver would like to prove the thing with the umbrellas. Which two numbers in the first line must he change, and into what?
5. Somebody has a proof, accepted by the clerk, of the sentence "In each list of 10 patterns a pattern is missing." Does it follow from this yes that a pattern is missing in each endless list?

::: {.answers}
**Answers.** 1. At place $n$ stands $2n+1$, so at place 100 stands 201. 2. Then page $k$ and the new pattern agree at beat $k$, and that is no contradiction. The proof stops there. 3. Alice's paper without the last step got a no, and the claim was true. 4. The 5 becomes 13, and the 4 becomes 12. 5. No. The yes is for lists of ten patterns. For endless lists one needs the proof with the letter $f$, where a list has a page for each number.
:::

## History notes

**A yes for the card.** Lean was begun by Leonardo de Moura in 2013. Its library Mathlib grows through the work of a large community. In 2021 Jesse Michael Han and Floris van Doorn described a proof, checked by Lean, that the continuum hypothesis can neither be proved nor refuted from the usual axioms. So the porter's stamp has been at the small window too: Lean has checked that the rules do not answer the question on the card.

*Source: Jesse Michael Han and Floris van Doorn, "A Formal Proof of the Independence of the Continuum Hypothesis", arXiv 2102.02901; Lean FRO, "About", lean-lang.org.*
