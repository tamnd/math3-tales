---
title: The Drawer of Old Reasons
form: 2
quote: "Everything is in the drawer. That is the trouble with it."
by: "Oliver, from the far end"
---

Oliver only wanted to see what was in the drawer under the small window. He took the brass handle and pulled, and the drawer came out, and it went on coming. He walked backwards past the cold furnace, through the door of the foundry and across the yard. When Alice lost sight of him behind the pump, there was still no end to it, and the cat had got in and was going along.

The drawer was full of cards. Each of them carried a claim that somebody had once cast in brass and that the clerk had accepted. The drawer has a name too: people call it Mathlib, the library of mathematics for Lean. In our days it holds some hundreds of thousands of cards. If a card says what you need, you may lay it on your plate, and nobody has to cast that reason a second time.

They needed one card. A square that is even belongs to an even number, that was all. But which of the cards was it, and how do you ask for a thing whose name you do not know?

![Figure 1. The drawer under the small window. One end is in the foundry, and Oliver has gone to look for the other.](figs/01-en.svg)

## A name that says what it is

The keeper picked out a card and held his thumb over the text, so that they saw only the name: `le_of_dvd`. It looked like something that a cat had typed. "Read it," he said.

It can be read, because each piece is short for a sign.

| Piece | Sign | Read as |
|---|---|---|
| `add`, `mul` | $+$ and $\cdot$ | plus, times |
| `le`, `lt` | $\le$ and $<$ | less or equal, less than |
| `dvd` | $\mid$ | divides |
| `pow` | $a^n$ | power |
| `of` | | follows from |

A name says the conclusion first and the conditions after it. The **conclusion** is what the card claims. Then comes the word `of`, and then the **conditions**, that is, what the card wants from you. So `le_of_dvd` says: "less or equal" follows from "divides". Alice guessed the rest. If $m$ divides $n$, then $m\le n$, as $3$ divides $12$ and is not larger than $12$.

![Figure 2. The name of a card, taken apart. It begins with the conclusion.](figs/02-en.svg)

You may wonder why the cards are not named after the people who made them. But when you come to the drawer you do not know who made your card. You know your goal, and you look for a card with this conclusion.

::: {.verse}
**How to Name a Card**

| Don't ask who found the card, or when,
|     Or in what sort of town.
| Ask what it says, and take its end,
|     And write that ending down.
|
| Then put an OF, and after that
|     The things it needs to start.
| With such a rule you find your way,
|     And nothing's learnt by heart.
|
| And if the drawer has no such card,
|     Then prove it, line by line,
| And write it out, and name it well,
|     And file it next to mine.
:::

## The small print

The keeper took his thumb away. The card said a little more than Alice had guessed. It spoke of whole numbers $m$ and $n$, and it asked for two things: that $m$ divides $n$, and that $n$ is larger than $0$. The name had left the second one out, as names often do.

Oliver, who was on his way back along the drawer, called out that this was fussy. But try it without the second condition. The number $5$ divides $0$, because $0=5\cdot0$. And $5$ is not less than or equal to $0$. So without the condition the card would claim something false, and from one false card a false claim can be cast.

![Figure 3. Four bars of 3 make 12, and a bar of 3 is not longer than 12. No bar of 5 at all makes 0, so 5 divides 0, but 5 is larger than 0.](figs/03-en.svg)

You can ask for any card by its name. The order is `#check`, and the clerk then shows what is written on it. If there is no card with this name, he says so.

```lean
#check Nat.Prime.two_le
#check @Nat.le_of_dvd
#check @Nat.exists_infinite_primes
```

The word before the first dot says in which part of the drawer the card lies, and `Nat` is the part for the whole numbers from $0$ on. The first card says that a prime is at least $2$. The second is our card with the small print. (The sign `@` asks to see all its letters, also those that the clerk fills in by himself when the card is used.) The third says that for each $n$ there is a prime which is at least $n$, so the primes never come to an end.

## Four ways to a card

Oliver came back with cobwebs in his hair, and he tried the direct way. He wrote on a slip *something about squares, please*, and pushed it through the slot. The clerk said "No". That was fair. Thousands of cards have something about squares on them, and the clerk does not know what you have in mind.

There are four ways that lead to a card, and each asks something else of you.

| Way | What you must bring | When it fails |
|---|---|---|
| Guess the name, then `#check` | the claim in words, in the right order | the name was made a little differently |
| Ask the clerk with `exact?` | the exact goal, on a plate | no card fits the goal just as it stands |
| Walk through the catalogue | the subject, and an hour | you do not know where the subject lies |
| Search by the form of the claim, or in plain words | the claim with gaps in it | it brings many cards, and you must read them |

The second way needs a new word. The order `exact`, with a card behind it, says: here is exactly what I owe. With a question mark in place of the card, the clerk has to find the card himself. He goes through the drawer and looks for one whose conclusion is your goal and whose conditions lie in your tray HAVE.

```lean
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := by exact?
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := by exact?
```

Read aloud, the first plate says: let $p$ be a whole number, and let it be a prime (`p.Prime`, and this fact is called `hp`). Then $2\le p$. The clerk answers with the card `Nat.Prime.two_le`. The second plate says: if $a$ divides $b$ and $0<b$, then $a\le b$. He answers with `Nat.le_of_dvd`. Alice noticed that both conditions were on this plate, `h` and `hb`. Without `hb` the claim is false for $b=0$, and then there is no card to find.

It can take him a minute or more, for he does walk through the whole drawer. And he only compares. If your goal is turned round, or is a little less than what a card says, he may walk past the right one.

![Figure 4. From a goal to a card. If a way fails, the red arrow leads to the next one. If they all fail, you try to prove the claim yourself.](figs/04-en.svg)

## The card for line 6

Alice tried the first way. The goal of line 6 was: $2$ divides $a$. It had to follow from: $2$ divides $a^2$, and this is a power. She put the pieces in a row, the conclusion first, and got `dvd_of_dvd_pow`. "Divides, from divides a power," she read. But in which part of the drawer? The page on the gate speaks of $2$, which is a prime, so Oliver ran along to the part `Nat.Prime`, and there it was: `Nat.Prime.dvd_of_dvd_pow`.

*If p is a prime, and p divides a power of m, then p divides m.*

It said much more than they had asked for. They wanted to know something about $2$ and about squares, and the card spoke of each prime and of each power. That is no trouble. A claim about all is paid out in single pieces: put $2$ for $p$, put $a$ for $m$, and take the second power.

| The card wants | We put | Where we have it from |
|---|---|---|
| a prime $p$ | $2$ | a card of its own says that $2$ is a prime |
| $p$ divides $m^n$ | $2$ divides $a^2$ | line 5 of the gate |
| then $p$ divides $m$ | $2$ divides $a$ | this is line 6 |

![Figure 5. The card, with its places filled in. The conditions go in at the bottom, and line 6 comes out at the top.](figs/05-en.svg)

Oliver read the card again and stopped at the word *prime*. The day before, on the ladder, they had put $4$ in place of $2$, and the page had broken on this very rung. Now they saw why. The number $4$ divides $2^2$ and does not divide $2$, and $4$ is not a prime. The page on the gate had never said that it used this about the number $2$. The card says it.

And what does a prime have to do with it? Two jugs from Chapter 8 help here. Take $p=3$ and $a=5$. The prime $3$ has only the divisors $1$ and $3$, and $3$ does not divide $5$. So $3$ and $5$ have only the divisor $1$ in common, and two such jugs can measure out $1$ litre: $2\cdot3-5=1$. Now take everything five times.

$$2\cdot3\cdot5-5\cdot5=5$$

If $3$ divided $5\cdot5$, then it would divide both pieces on the left, and so also the $5$ on the right. It does not. So $3$ does not divide $5\cdot5$ either. The same can be said of each prime $p$ and each $a$ that $p$ does not divide, for the two of them can always measure out $1$. That is what we take from Chapter 8 on trust. For the next power take everything $25$ times: $2\cdot3\cdot25-5\cdot25=25$. If $3$ divided $5\cdot25$, which is $5^3$, it would divide $25$, and we have just seen that it does not. So one goes on from power to power. But with $4$ and $2$ it goes wrong at the start. All that these two jugs can measure is $2$, $4$, $6$ and so on, and never $1$.

![Figure 6. Jugs of 3 and 5 can leave 1. Jugs of 4 and 2 leave only even amounts.](figs/06-en.svg)

So the card has opened more than one line. The whole page now holds for $3$ as well, and for $5$ and $7$: no fraction has such a number as its square.

## When there is no card

Nobody promised that every reason lies in the drawer. Sometimes the fact is new, or nobody has needed it, or it lies there in a form that does not fit. Then you do what Alice did in the gatehouse with the odd numbers and the $k$. You prove it as a lemma of its own, you give it a name after the rule, and from then on it can be used again.

Oliver knew now why the drawer was so long. At the far end, behind the pump, he had found a pencil on a string and a heap of empty cards.

## The road so far

![Figure 7. The debt is paid. Lines 6 and 9 rest on the card and on the fact that 2 is a prime. One bolt is back.](figs/07-en.svg)

They laid the card on the plate where the word `sorry` had been, once for $a$ and once for $b$, and pushed the plate through the slot. The grey sleeve took its time over it. Then the voice said "Yes", and no red ticket came with it.

In the gate something heavy slid back. They ran across the yard, and Oliver pushed with both hands, and the gate stayed shut. There was a second bolt. The keeper asked them, in a friendly way, to what exactly the clerk had said yes. That is the next story.

## The mathematical secret

> **The name of a lemma.** First the conclusion, then `of`, then the conditions. `le_of_dvd` says: $m\le n$ follows from $m\mid n$, if $0<n$.
>
> **Four ways to find one.** Guess the name and test it with `#check`. Ask with `exact?`. Read the documentation. Search by the form of the claim or in plain words.
>
> **If there is none:** prove it as a lemma of its own, and use it by its name.
>
> **The lemma for the gate.** Let $p$ be a prime, and let $m$ and $n$ be whole numbers.
>
> $$p\mid m^n\ \Rightarrow\ p\mid m$$
>
> For $p=2$ and $n=2$ this is line 6. If $p$ is not a prime, it can be false: $4\mid2^2$, but $4\nmid2$.

How to read the signs: $p\mid m$ says "$p$ divides $m$", and $4\nmid2$ says "$4$ does not divide $2$". The arrow $\Rightarrow$ says "if the left side holds, then the right side holds". So the lemma says: if the prime $p$ divides a power of $m$, then $p$ divides $m$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A name made from the claim | A thumb over the text of a card | Guess a name that nobody told me |
| Conditions | $5$ divides $0$, and is not at most $0$ | Know what a card wants before I use it |
| `exact?` | A question mark in the place of a card | Let the clerk look for a card that fits just so |
| A lemma for more than I need | Each prime and each power | Put in my own numbers |
| No card | Empty cards at the far end | Prove it once, use it many times |

## Think about it

1. What do you think the cards `add_comm` and `mul_pos` say? The piece `comm` means that two things may change places, and `pos` means "larger than $0$".
2. The number $6$ is not a prime. What does the card for line 6 say about "if $6$ divides $m^2$, then $6$ divides $m$"? Try $m=2$, $m=6$ and $m=9$.
3. The clerk finds no card for your goal. Name three things that you can do next.

::: {.answers}
**Answers.** 1. `add_comm` says $a+b=b+a$. `mul_pos` says that the product of two numbers larger than $0$ is larger than $0$. 2. It says nothing about $6$, neither that the claim is true nor that it is false. The squares are $4$, $36$ and $81$. Only $36$ can be divided by $6$, and $6$ divides $6$, so the three tries do not refute the claim. It is even true: if $6$ divides $m^2$, then the primes $2$ and $3$ divide it, so by the card both divide $m$, and then $6$ does too. 3. For example: write the goal in another form, cut it into two smaller goals, search by the form of the claim, or prove it as a lemma of your own.
:::

## History notes

**Card number 30.** The reason for line 6 stands in the *Elements* of Euclid, in Book VII, as Proposition 30. In an English translation it reads: "If two numbers, multiplied by one another make some number, and any prime number measures the product, then it also measures one of the original numbers." The word "measures" means "divides". Line 6 is the case in which the two numbers are equal and the prime is $2$. Euclid supposes that the prime does not measure the first number, and shows that it then measures the second. For this he uses four older propositions of the same book.

*Source: Euclid, Elements, Book VII, Proposition 30, English text with comments by D. E. Joyce, Clark University.*

**How long is the drawer?** The library keeps count of itself. On 31 December 2026 its page of statistics showed 301,936 theorems and 147,274 definitions, and it named 772 contributors. The library also has a page with rules for names, and in it a small dictionary from signs to words. For the arrow, "if ..., then ...", the dictionary gives the word "of", with a remark: "the conclusion is stated first and the hypotheses are often omitted". That is why the card with $m\le n$ does not mention in its name that $n$ must be larger than $0$.

*Source: Mathlib community, "Mathlib statistics" and "Mathlib naming conventions", mathlib.org, read on 31 December 2026.*
