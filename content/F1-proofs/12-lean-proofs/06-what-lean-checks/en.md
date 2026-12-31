---
title: What the Clerk Is Not Asked
form: 2
quote: "We built exactly the house on the plan. It was the neighbour's plan."
by: "A builder in the Kingdom of Why"
---

The second bolt had no lock and no keyhole. Beside it hung a small board, and on the board was one empty line, and under the line stood: *I have read the claim, and it says what we meant.*

"The first bolt is the clerk's," said the keeper. "This one belongs to a person." The person has to sign, he explained, and he himself could not do it. He had read a great many claims in his time, but he had no name to write there.

Oliver already had the pencil in his hand. Then he looked at the empty line, and he thought of a small book with a long column of half minutes, and he put the pencil down again. It was the evening of the second day, and there was still light enough to read. "What *did* he say yes to?" asked Oliver.

![Figure 1. The first bolt is back. The second waits for a person who has read the claim.](figs/01-en.svg)

## The clerk does not read titles

What the clerk had done was more than either of them could have done. He had followed every step, down to the rules of logic, the definitions and the axioms, and he had not grown tired, and he had not been polite. No case had slipped past him. If he says yes, then the claim on the plate follows. You can rely on that, as far as you can rely on the axioms and on the clerk himself.

But which claim? Oliver confessed that he had cast a plate of his own in the morning, before the furnace went out, to save time. He remembered that there was a small $2$ in it somewhere. So he had put the title NO FRACTION HAS THE SQUARE 2 at the top, and under it the claim: there is no fraction $q$ with $q=2\cdot q$.

The clerk had said "No". Oliver had been offended, until he tried $0$, for $0=2\cdot0$. So he had added that $q$ is not $0$, and then the clerk had said "Yes". And he was right. If $q=2\cdot q$, take $q$ away on both sides, and $0=q$ is left. No other fraction does it. The plate was without a fault, and it had nothing to do with its title.

![Figure 2. Oliver's plate. The clerk reads what is under the title.](figs/02-en.svg)

| The clerk checks | The clerk is not asked |
|---|---|
| that each step follows | why you wanted to go there |
| that no case is missing | if your claim is the one in the title |
| that each letter has been introduced | if your words mean the same to him as to you |
| that no condition is left unpaid | if anything in the world meets the conditions |

Nothing of the right-hand side is on the plate, so he says nothing about it.

## The wall of right plates

"You are in good company," said the keeper. On the wall of the gatehouse, where the last sun fell, hung a row of plates. The clerk had found no fault on any of them, and yet each one had misled its reader. There were four ways to do it.

**Too little.** The first plate had a grand name.

```lean
theorem infinitely_many_primes : ∃ p : ℕ, p.Prime := ⟨2, Nat.prime_two⟩
```

The sign `∃` says "there is". So the plate says: there is a prime. In the proof the pointed brackets pack a box: they put into it the number $2$ and the card that says that $2$ is a prime. The clerk said "Yes". But that the primes never end is quite another claim: for each $n$ there is a prime above $n$. The name promises this, and the clerk does not read names.

![Figure 3. Above, what the first plate says. Below, what its name promises: a prime beyond each number.](figs/03-en.svg)

**Conditions that nothing can meet.** The second plate proves that a number is $100$, and it needs one word for it.

```lean
theorem no_such_n (n : ℕ) (h1 : n < 3) (h2 : 5 < n) : n = 100 := by
  omega
```

If $n$ is less than $3$ and larger than $5$, then $n=100$. It is as true as the sentence "each of my elephants can fly", when I have no elephant. Nobody can bring an elephant of mine that stays on the ground. In the same way nobody can bring an $n$ that meets both conditions and is not $100$. So before you admire a theorem, look for one thing that meets all its conditions.

![Figure 4. The two conditions of the second plate. No number lies in both.](figs/04-en.svg)

**Signs with another meaning.** The third plate proves nothing. The order `#eval` asks the clerk to work out a sum, and his answers stand behind the two strokes.

```lean
#eval (2 : ℕ) - 5      -- 0
#eval (7 : ℕ) / 2      -- 3
#eval (1 : ℚ) / 0      -- 0
```

Alice thought that he had gone mad. But in his language each of these signs must give an answer to each pair of numbers, and somebody had to settle which.

| Question | On paper | The rule on the plate |
|---|---|---|
| $2-5$, with whole numbers from $0$ on | cannot be done | stops at $0$ |
| $7$ divided by $2$, with whole numbers | is not a whole number | $3$, and the rest is dropped |
| $1$ divided by $0$ | is not allowed | $0$ |

Such rules do no harm to anybody who knows them. Take $2$, subtract $5$ and add $5$. By these rules this gives $0+5=5$ and not $2$. So the claim $a-b+b=a$ is false there, unless one also asks for $b\le a$. Wherever a minus or a division stands in a claim, try the cases that paper forbids.

**Words with another definition.** On the fourth plate somebody had explained to the clerk what a prime is: *a number whose only divisors are 1 and itself.* We all say it like this. Alice tested it on the smallest numbers.

![Figure 5. The definition of the fourth plate, tested on the numbers 0 to 5. At 1 it says something else than we mean.](figs/05-en.svg)

The number $0$ stays out, because every number divides $0$, and so it has many other divisors, such as $5$. The number $1$ has only the divisor $1$, and this is $1$ and also itself. So it gets in. But $1$ is no prime. Chapter 9 asks for a number that is at least $2$, and the fourth plate had forgotten to say it. After this, each theorem on that plate was about a slightly different family of numbers.

::: {.verse}
**The Clerk and I**

| The clerk has followed every line
|     And come to the very end.
| He did not tire, and did not say,
|     "I'll trust you, as a friend."
|
| But if I write the wrong thing down
|     And prove it, he'll agree.
| The proof is right from first to last.
|     The wrong thing came from me.
|
| So he must walk from step to step,
|     And I must read the claim,
| And when we both have done our work
|     The gate will ask my name.
:::

## One question about debts

Before they read their own plate, the keeper had them ask it one more question. A plate can hide a debt far down, in a lemma of a lemma. The order `#print axioms` goes all the way down and lists what a theorem rests on. If the word `sorry` was used anywhere, it is on the list. This matters, for with `sorry` one can have anything accepted, even that $n\cdot n=n+n$ for each $n$, which is right for $0$ and for $2$ and wrong for $1$. On a list without debts there are only axioms, the few sentences which the library puts at the beginning and does not prove. One of them says that two claims may stand for each other if each follows from the other. There was no debt on theirs.

## Word by word

And now they read. Under all the brass, the claim of the gate was one line: *there is no fraction q with q · q = 2.*

Alice had an idea how to read a sentence that one believes one knows already. You change one word, and look what happens. If nothing happened, the word had no work, or you had not understood it.

| Take this word | and say instead | Then the claim is |
|---|---|---|
| there is **no** | there is a | false. It is what the stranger supposed in line 1 |
| **fraction** | whole number | true, but it says less. $1\cdot1=1$ and $2\cdot2=4$, and nothing lies between |
| **fraction** | length | false. The diagonal of a square with side $1$ has the square $2$ |
| $q\cdot q$ | $2\cdot q$ | false, because $2\cdot1=2$ |
| $2$ | $4$ | false, because $2\cdot2=4$ |

![Figure 6. The claim, and the words that could have stood in it. Each change makes another claim.](figs/06-en.svg)

"And the ones with a minus?" said Oliver.

He had been silent for so long that they all looked at him. The line in brass speaks of all fractions, he said, and so of $-\frac75$ too. Did they mean these as well? The page in chalk on the gate takes two whole numbers $a$ and $b$, and there is not one word on it about a minus.

They did mean them. Minus times minus is plus, so $-\frac75$ has the same square as $\frac75$, and for each $q$ we have $(-q)\cdot(-q)=q\cdot q$. If a fraction with a minus had the square $2$, then the same fraction without the minus would have it too. This was the step that Alice had written into the margin beside line 2 on the first morning. From there it had come into the fair copy and into the brass. Without it a case would have been missing on the plate, and the clerk would have said "No". The page in chalk still leaves it to its reader to ask.

Then Oliver read the line a third time, moving his lips. It was nearly dark when he took the pencil. He wrote his name, and Alice wrote hers next to it.

## The road so far

![Figure 7. Two things hold the gate open. One is the work of the clerk, the other is the work of a reader.](figs/07-en.svg)

The second bolt went back so quietly that they noticed it only by the cat, who walked through. The gate of black oak, as high as a house, swung open at a push of one hand.

Oliver wrote *thank you* on a slip and ran round to the small window with it. He heard the clerk say "No", and he came back quite happy. The keeper opened his small book. He wrote *two days*, and for the first time he had two names to put beside it.

They stood in the open gate and looked at its other side. It was as black and as high as the front, but there was not one word on it. In a groove lay a new piece of chalk. Who is meant to write there, and what? That is the next story.

## The mathematical secret

> **What a "Yes" means.** The claim, just as it is written, follows from the rules of logic, the definitions and the axioms.
>
> **What it does not mean.** That the claim is the one you had in mind. Four faults are possible in a claim with a right proof:
>
> 1. It says less than its name.
> 2. Its conditions cannot all be met together.
> 3. A sign has another meaning than on paper, as $2-5=0$ in $\mathbb N$.
> 4. A definition has another meaning than you intended.
>
> **What a reader does.** Ask for hidden debts. Read the claim word by word. Test it and each definition on small cases. Find an example that meets all the conditions.
>
> **The claim of the gate.**
>
> $$\neg\,\exists q\in\mathbb Q:\ q\cdot q=2$$

How to read the signs: $\neg$ says "not", $\exists$ says "there is", and $\mathbb Q$ is the set of all fractions, also those with a minus sign. So the last line says: there is no $q$ among the fractions for which $q$ times $q$ is $2$. $\mathbb N$ is the set of the whole numbers $0$, $1$, $2$ and so on.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A yes is about the claim as written | A title that the clerk does not read | Ask what was proved before I am glad |
| Too little | One prime under a grand name | Compare the claim with its name |
| Empty conditions | My elephants, all of which can fly | Look for one example that meets them |
| Signs and words | A minus that stops at $0$, and $1$ called a prime | Test on $0$, $1$, $2$ and $4$ |
| Changing one word | *Whole number* in place of *fraction* | Find out what each word does |
| Signing | A line beside the second bolt | Say with my name that I have read it |

## Think about it

1. A plate says: "For each whole number $n$ we have $n-1<n$", with the minus that stops at $0$. For which $n$ is this false? Which condition repairs it?
2. "If a whole number $n$ is even and $n^2$ is odd, then $n$ is larger than $1000$." The clerk says "Yes". What is wrong with this theorem?
3. Somebody shows you a machine-checked theorem with the name *every even number is the sum of two primes*. What do you do before you call the newspaper?

::: {.answers}
**Answers.** 1. For $n=0$. There $0-1$ gives $0$, and $0<0$ is false. For $n\ge1$ the claim is true, so the condition $0<n$ repairs it. 2. Nothing is wrong with the proof. But the square of an even number is even, so no $n$ meets both conditions, and the theorem speaks about nothing. 3. Read the claim and not the name. Are all even numbers from $4$ on in it, or only some? What does "prime" mean there, and is $1$ among them? Is there a hidden debt? As the name stands it is false for $2$, since the smallest sum of two primes is $2+2=4$. For all even numbers from $4$ on it is a famous open question: up to now nobody has proved it and nobody has found an exception. So a true answer would be news.
:::

## History notes

**He could read the claim.** On 5 December 2020 the mathematician Peter Scholze put a request to the people who work with Lean. He had proved a hard theorem together with Dustin Clausen, and he wrote that he still had "some small lingering doubts". Half a year later the machine had checked the part that worried him, and he had none left. He was asked if he could read the text in Lean. The definitions and the theorems were surprisingly readable, he answered, but the proofs he could not read at all. On 14 July 2022 the whole theorem was done, by a group that Johan Commelin led.

*Source: Peter Scholze, "Liquid tensor experiment" (2020) and "Half a year of the Liquid Tensor Experiment" (2021), Xena Project; Lean community blog, "Completion of the Liquid Tensor Experiment" (2022).*
