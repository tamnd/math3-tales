---
title: From Chalk to Brass
form: 2
quote: "Brass does not blush, and it cannot take a hint."
by: "Sign above the foundry door"
---

The first thing that Oliver cast in brass was the word PLEASE. He polished it, laid it on a plate, and pushed the plate through the slot under the small window. Behind the grille a grey sleeve moved. Then the plate came back, and a voice without any tone in it said "No".

It was the morning of the second day, and they were in the foundry behind the gatehouse. It had a furnace, a long bench, and a wall of drawers with brass letters. The clerk of the gate sat at the end of the bench, behind his window. He reads plates and nothing else. Where a step is missing he says "No" and puts a scratch under the line where he stopped, and when nothing is missing he says "Yes". Nothing else can be heard from him about a proof. He does show a card or work out a small sum, if a plate asks for it, and we shall come to that.

Oliver tried THIS IS EASY next, out of loyalty to the stranger. It came back too.

![Figure 1. The bench in the foundry. On the left lies what we have, on the right what we owe. The clerk sits behind the small window.](figs/01-en.svg)

"The clerk is a program," said the keeper. "It is called Lean." People use it, he said, to check proofs that are written in its own language, and that language has no word for "please". He then showed them two trays on the bench. One is marked HAVE, and in it lies everything that is given or already shown. The other is marked OWE, and in it lies what still has to be shown, which is called the **goal**. Each line of a proof in brass changes something in the trays. The proof is complete when nothing is left in the second one.

When you read a proof with a pencil, you have the same two trays in your head, only nobody has written on them.

## First on paper

Nobody casts a page of ten lines on the first morning. The keeper gave them a small one to practise with: if $a$ divides $b$, and $b$ divides $c$, then $a$ divides $c$.

They did not go to the furnace. They sat down with paper, because a proof that you do not have cannot be translated. Alice took $3$, $12$ and $60$. The number $3$ divides $12$, since $12=3\cdot4$. The number $12$ divides $60$, since $60=12\cdot5$. Put the one into the other, and $60=3\cdot4\cdot5=3\cdot20$. So $3$ divides $60$. The number that shows it is $20$, which is $4\cdot5$. Such a number is called a **witness**: it shows that there is one.

![Figure 2. Five boxes of 12, and in each of them four bags of 3. Together 20 bags of 3.](figs/02-en.svg)

It works in the same way for all numbers. *There is a k with b = a · k. There is an l with c = b · l. Take k · l. Then c = b · l = (a · k) · l = a · (k · l).*

## Then in brass

Here is the same proof on a plate. The bar `∣` says "divides", the star is "times", and `ℕ` is the set of the whole numbers from $0$ on.

```lean
theorem dvd_trans' (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  rcases h1 with ⟨k, hk⟩
  rcases h2 with ⟨l, hl⟩
  use k * l
  rw [hl, hk]
  ring
```

The first line is the claim, and it is only our sentence in another order. First comes a name. (It ends with a small stroke, because the name without the stroke is already taken.) Then the letters are introduced with their kind, as the keeper likes it. Then the two things that are given, and they get names too, `h1` and `h2`. After the next colon stands what is claimed. The sign `:=` means "and here it is", and `by` says that the proof is given step by step.

![Figure 3. The first line of the plate, taken apart.](figs/03-en.svg)

Now Alice put her finger on one line after the other, and Oliver watched the trays.

| After the line | New in the tray HAVE | In the tray OWE |
|---|---|---|
| (start) | $a\mid b$ and $b\mid c$ | $a\mid c$ |
| `rcases h1 ...` | a number $k$, and $b=a\cdot k$, in place of $a\mid b$ | $a\mid c$ |
| `rcases h2 ...` | a number $l$, and $c=b\cdot l$, in place of $b\mid c$ | $a\mid c$ |
| `use k * l` | nothing | $c=a\cdot(k\cdot l)$ |
| `rw [hl, hk]` | nothing | $a\cdot k\cdot l=a\cdot(k\cdot l)$ |
| `ring` | nothing | empty |

The word `rcases` opens a box. That $3$ divides $12$ means that there is a number, here $4$, with $12=3\cdot4$. That $a$ divides $b$ means in the same way that there is some $k$ with $b=a\cdot k$. So two things lie in the box, a number and its equation. The pointed brackets `⟨k, hk⟩` give them their names: the number is called $k$, and the fact $b=a\cdot k$ is called `hk`. The box itself is then gone. The word `use` names the witness. If you owe a number that does something, you pay with a number, and then you owe only the proof that it does it. The word `rw` is short for *rewrite*. It works on the goal and leaves HAVE as it is: it replaces the left side of an equation by the right side, first $c$ by $b\cdot l$ and then $b$ by $a\cdot k$. What remains is a matter of brackets, and `ring` knows the rules of algebra.

Such a word is called a **tactic**. It is an order to change the trays.

![Figure 4. Five moments of the proof. First the boxes in HAVE are opened, then the goal changes, until nothing is owed.](figs/04-en.svg)

## What a "No" means

Oliver cast the plate himself. He liked things to be in the order of the alphabet, so in the fifth line he put `rw [hk, hl]`. The plate came back with a scratch under this line.

He was sure that the clerk was wrong, because both equations were right. They were. But the first order now said: go to the goal and replace $b$. At that moment the goal was $c=a\cdot(k\cdot l)$, and there is no $b$ in it. Only when $c$ has been replaced by $b\cdot l$ is there a $b$ to replace.

![Figure 5. The same two equations in two orders. In the second one the clerk looks for a b that is not there yet.](figs/05-en.svg)

The claim was right all the time, then, and the "No" was about one order at one moment. Oliver looked into the tray, found another goal there than the one he had in mind, and exchanged two pieces of brass. The clerk said "Yes" in the same voice as before.

::: {.verse}
**The Word in Brass**

| We cast the word PLEASE in the finest of brass,
|     And we polished it up to a glow.
| The clerk had one look, and he let nothing pass:
|     The plate travelled back with a No.
|
| We cast THIS IS EASY, and all of it bright,
|     For the stranger, who said it was so.
| He looked for a step from the left to the right,
|     And he found there was none, and said No.
|
| We cast what we had, and we cast what we owed,
|     And a line for each step in between.
| He followed us down to the end of the road,
|     And the tray of our debts was swept clean.
:::

## Words that work alone

Some tactics do a whole small piece of work. Two of them stood on the shelf beside the furnace, each with an example. The sign `%` in them means the remainder of a division, so `n % 4` is what is left when $n$ is divided by $4$. A plate that begins with `example` is a claim without a name.

```lean
example : ∀ n < 20, n * n % 4 = 0 ∨ n * n % 4 = 1 := by
  decide

example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by
  omega
```

The first plate says: for each $n$ below $20$, the square of $n$ leaves $0$ or $1$ when it is divided by $4$. (The sign `∨` is "or".) The word `decide` calculates all twenty cases. Oliver, who had wet socks to remember, asked if this was not the fault with the stones. It would be, if the claim were about all numbers. But it speaks of twenty numbers and no more, so on this ditch there is a far bank, and twenty stones reach it.

![Figure 6. The twenty cases of the first plate. Each square leaves 0 or 1.](figs/06-en.svg)

The second plate is about every $n$: if $n$ leaves $3$ when divided by $4$, it leaves $1$ when divided by $2$. The word `omega` proves such things by itself, as long as only sums, fixed multiples and remainders by fixed numbers occur in them. If it meets a square such as $b^2$, it does not look inside and treats it as one unknown number. So from $4c^2=2b^2$ it gets $b^2=2c^2$ just as it would get $y=2x$ from $4x=2y$. How `omega` finds its proofs, we take on trust here. That they are right we need not take on trust, because they are written out in small steps, and the clerk checks these.

## A plate with a debt

Now for the ten lines of the gate. The keeper showed them how a caster of plates works: first the claim alone, and in place of the proof the word `sorry`. The clerk accepts it, and hangs a red ticket on it, which says that something is missing. So you know that the claim is at least a sentence that he can read. Then you replace the debt by a line and a smaller debt, and look into the trays, and go on. That is how they worked until noon, with this list beside them.

| Line on the gate | Word on paper | Word in brass |
|---|---|---|
| 1 | suppose, for a contradiction | `by_contra` |
| 2 | drop a minus sign, take $a$ and $b$ in lowest terms | `rcases` |
| 3, 4 | square the fraction, multiply by $b^2$ | `rw` |
| 5 | $a^2$ is two times the number $b^2$ | `use` |
| 6 | by the lemma | `sorry` |
| 7 | there is a $c$ with $a=2c$ | `rcases` |
| 8 | put $2c$ for $a$, multiply out, halve | `rw`, `ring`, `omega` |
| 9 | by the lemma, again | `sorry` |
| 10 | against line 2 | `omega` |

The list is only the skeleton of their plate. We do not print the plate itself, because it is too long for one tale. But the list shows the main thing: each sentence of the fair copy has its word in brass, and where the gate said "easy" there now stands `sorry`.

They could have cast the lemma too, with its odd numbers and its $k$. But the furnace had gone out.

## The road so far

![Figure 7. The page of the gate, on its way into brass. One reason is still owed, and two lines wait for it.](figs/07-en.svg)

They pushed the plate with its ten lines through the slot, debts and all. The clerk said "Yes" and hung a red ticket on it. Nothing moved in the gate. It does not open for a debt.

Oliver looked at the cold furnace. A square that is even belongs to an even number: they could not be the first who had ever needed this. Must one cast each old reason again? That is the next story.

## The mathematical secret

> **The state of a proof.** At each moment there is a list of what we have, called the *context*, and there is a *goal*. A **tactic** changes them. The proof is complete when no goal is left.
>
> **From paper to Lean.**
>
> 1. "Suppose, for a contradiction" is `by_contra`.
> 2. "Let $k$ be such that ..." is `rcases ... with`. "Take $20$" is `use 20`.
> 3. "Put equals for equals" is `rw`. "By algebra" is `ring`. "By adding and comparing" is `omega`.
> 4. "Check all cases" is `decide`. It proves only claims with finitely many cases.
>
> **The order of work.** Write the proof on paper. Cast the claim with `sorry`. Replace the debt line by line, and read the goal after each line.

How to read the signs: $a\mid b$ says "$a$ divides $b$", that is, there is a whole number $k$ with $b=a\cdot k$. In Lean, `h : a ∣ b` says that `h` is the name of the fact that $a$ divides $b$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Context and goal | Two trays, HAVE and OWE | Know at each line where one stands |
| Tactic | An order that changes the trays | One step of the paper, for a reader without imagination |
| "No" | A scratch under one line | See which goal lies in the tray at that moment |
| `sorry` | A plate with a red ticket | Leave a gap openly and fill it later |
| `decide` | Twenty stones and a far bank | Prove by trying, when the cases come to an end |

## Think about it

1. In the plate for $a\mid c$, put $a=3$, $b=12$, $c=60$. Which numbers are $k$ and $l$, and what does the goal say after the line `use k * l`?
2. You owe: "There is a whole number $n$ with $n\cdot n=49$." Which tactic comes first, and what do you owe after it?
3. Could `decide` prove that each square leaves $0$ or $1$ when divided by $4$, for all whole numbers? If not, how would you prove it on paper?

::: {.answers}
**Answers.** 1. $k=4$, because $12=3\cdot4$, and $l=5$, because $60=12\cdot5$. The goal says $60=3\cdot(4\cdot5)$. 2. `use 7`. Then you owe $7\cdot7=49$. 3. No, there are infinitely many cases. On paper two kinds are enough. An even number is $2k$, and its square $4k^2$ leaves $0$. An odd number is $2k+1$, and its square $4k^2+4k+1=4(k^2+k)+1$ leaves $1$.
:::

## History notes

**A language for a reader without patience.** The Dutch mathematician Nicolaas Govert de Bruijn published in 1968 on automating mathematics. In 1973 his paper "AUTOMATH, a language for mathematics" followed, with 63 pages. Its rules are precise enough that a computer can check a text which is written in the language. In one point it is stricter than the foundry of our tale, where a claim may lie on the bench for a while with a red ticket: in AUTOMATH it is a mistake to state a theorem before one has constructed a proof of it. The author claimed that significant parts of mathematics can be written in this way.

*Source: J. J. O'Connor and E. F. Robertson, MacTutor History of Mathematics, "Nicolaas Govert de Bruijn".*
