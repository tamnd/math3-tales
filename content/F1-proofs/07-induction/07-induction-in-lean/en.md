---
title: The Clerk and the Dark Steps
form: 2
quote: "Only paper may be pushed through the window. We have no use for sandwiches, excuses and lamps."
by: "Notice beside the window"
---

The clerk had a stamp, an ink pad and no opinion.

He sat at the foot of the stairs, behind a small window with bars, and he read what one pushed under them. He read each line from left to right, one line in each second. At the end he said *yes* if the claim on the paper followed, step by step, from what one had given him, and otherwise *no*. Why he said no, he did not say. The people in the valley wanted a paper with his stamp, and on it was to stand: *Each lamp burns.*

![Figure 1. The window at the foot of the stairs, and what Oliver brought there.](figs/01-en.svg)

Oliver had spent the night writing. He pushed a roll through the bars, and on it stood: lamp $0$ burns, lamp $1$ burns, lamp $2$ burns, up to lamp $299$. That is $300$ lines. The clerk read for five minutes. "No," he said.

Oliver came back with $1000$ lines. The clerk read for almost seventeen minutes. "No." *Every line on this roll was true. What does the clerk miss?*

He misses lamp $1000$, for the roll ends with $999$. Another roll would miss another lamp. A roll is always finite, and the claim is about all lamps. A machine cannot look at all the cases, however fast it reads. It does not have to.

What helps is **induction**, the two small facts of 7.1. So Alice took two slips of paper. On the first one she wrote: *Lamp $0$ burns.* On the second: *If lamp $k$ burns, then lamp $k+1$ burns, whatever number $k$ is.* The first one is what the keeper did with his match, and the second is what the brass arm does. Oliver took the second slip and pushed it through alone, to save paper. The clerk said no, and this time both of them knew what was missing. Then Alice pushed in both.

| What was pushed through | Lines | Answer | What is missing |
|---|---:|---|---|
| roll for the lamps $0$ to $299$ | $300$ | no | lamp $300$ and all after it |
| roll for the lamps $0$ to $999$ | $1000$ | no | lamp $1000$ and all after it |
| only the slip with "if" | $1$ | no | somebody who lights the first one |
| both slips | $2$ | yes | nothing |

The stamp came down after two seconds. The people in the valley were a little disappointed. For all the lamps of the world they had expected a longer paper.

::: {.verse}
**At the Window**

| A thousand lamps stood on the roll,
|     And every line was true.
| The clerk sat still and read the whole.
|     He said it would not do.
|
| Two slips: a match, an arm of brass.
|     He read them once, and so
| He let the whole long staircase pass,
|     As high as you can go.
:::

## How he knows the numbers

Why are two slips enough for him? In his drawer lies a card that says what a whole number is. The clerk is a computer program with the name Lean. What one pushes through its window is code, and so from here on a slip is a few lines that one types. This is really its card:

```lean
inductive Nat where
  | zero : Nat
  | succ (n : Nat) : Nat
```

`Nat` is the name for the whole numbers. Each line that begins with `|` is one way to make one. The first says: `zero` is a whole number. The second says: if `n` is a whole number, then `succ n` is one too, the next one after it. The word `inductive` at the top adds what is most important: *there are no others.* So $2$ is for him the next one after the next one after zero.

![Figure 2. The number 3, as the clerk has it: a zero in three envelopes. There is no other way to make a whole number.](figs/02-en.svg)

Now one sees where the two slips come from. If numbers are made in only two ways, then a claim about all numbers needs a reason for each of the two ways: one for zero, and one that goes from `n` to the next. What one reaches in neither way, like the half steps on the second staircase of 7.1, is not in his drawer. The clerk has not learned a special trick for induction. It comes out of the card.

## Oil for all lamps

The keeper had a request of his own. The higher a lamp stands, the stronger is the wind, and so lamp $n$ gets $n$ spoons of oil extra. How many extra spoons are that for all lamps from $0$ to $n$? In 7.2 there was an answer, $\frac{n(n+1)}2$. He wanted it with a stamp, since oil is expensive.

First the clerk must know what is meant by the sum. This is a rule that calls itself, as in 7.5:

```lean
def sumTo : ℕ → ℕ
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

#eval sumTo 100   -- 5050
```

`ℕ` is a short sign for `Nat`, and `def` means that a new name gets its meaning here. The line at the top says that `sumTo` makes a whole number from a whole number. In the two lines below it, the thing before the arrow `=>` goes in and the thing after it comes out. They are the ground note and the rule: at $0$ the sum is $0$, and at $n+1$ it is the sum up to $n$, plus $n+1$. Here `0` is another way to write `zero`, and `n + 1` another way to write `succ n`. With `#eval` one lets him calculate. What stands behind the two little strokes is a remark for people, and he does not read it.

The value for $100$ is one case. For all $n$ one needs a proof, and here it is, complete. *Look for the two slips before you read on. Which line is the match, and which is the arm?*

```lean
theorem two_mul_sumTo (n : ℕ) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    rw [sumTo, mul_add, ih]
    ring
```

The first line holds the claim, after the name and the colon: twice the sum is $n(n+1)$. It says "twice" because the whole numbers of the clerk have no halves, and he rounds $\frac52$ down to $2$. After `by` comes the proof. The line with `induction` asks for two slips, and there they are, with the same names as on the card.

The slip `zero` is the match. `rfl` means: calculate both sides and see that they are the same. Here they are $2\cdot0$ and $0\cdot(0+1)$, and both are $0$.

The slip `succ` is the arm. One gets a number `k`, and one gets the "if", which has the name `ih`, for induction hypothesis: twice the sum up to $k$ is $k(k+1)$. With them one has to show the claim for $k+1$. The word `rw` is short for *rewrite*, and here it does so three times. First it uses the rule of `sumTo`, then `mul_add`, which is the name of the rule $a(b+c)=ab+ac$, and then `ih`. Last comes `ring`, which knows the algebra from school for plus and times.

![Figure 3. What the line with induction does. The one claim becomes two slips, one for the match and one for the arm. S(n) is short for the sum up to n.](figs/03-en.svg)

| What is used | What it does with the left side | Left side after it |
|---|---|---|
| at the start | | $2\cdot\text{sumTo}(k+1)$ |
| `sumTo` | uses the rule of the sum | $2\cdot(\text{sumTo}(k)+(k+1))$ |
| `mul_add` | opens the bracket | $2\cdot\text{sumTo}(k)+2(k+1)$ |
| `ih` | uses the "if" | $k(k+1)+2(k+1)$ |
| `ring` | compares with $(k+1)(k+2)$ | the two are equal |

![Figure 4. The arm at k = 3. Two equal staircases make 3 times 4. With one more column for each, they make 4 times 5. This wall lies on its side: in 7.2 it would be 4 wide and 5 high.](figs/04-en.svg)

For $k=3$ the last line but one is $12+8=20$, and $4\cdot5=20$. The picture shows this case and the slip says it for each $k$. The clerk took six seconds, one for each line, and said yes.

::: {.verse}
**What the Clerk Does Not Say**

| He never says a proof is neat,
|     Nor what it may be for.
| He reads until it is complete,
|     Says "yes", and says no more.
|
| So read the claim from end to end,
|     And read it word by word.
| He does not know what you intend,
|     Of that he never heard.
:::

## What the stamp says

*A question for you before the keeper buys his oil: what if there is a slip of the pen in the rule of the sum?*

Oliver had copied the rule for the oil merchant. In his haste he added $n$ in the last line, where $n+1$ belongs. This too is a rule with a ground and a way down, and the clerk has nothing against it. It gives $0,0,1,3,6$ in the place of $0,1,3,6,10$. For this rule, too, there is a formula and a proof, and the clerk would stamp it with a good conscience.

![Figure 5. Extra spoons of oil for the lamps 0 to 4. On the left the right rule, on the right Oliver's copy, where each lamp from 1 on gets one spoon less.](figs/05-en.svg)

With his copy the sum for $100$ is $4950$. That is $100$ spoons too few, one for each lamp from $1$ to $100$. On a windy night each of them would have gone out too early, with a stamp.

The clerk checks that the claim follows. He does not check that the claim says what one meant. And whether the arm of brass really bends when it is warm, he cannot know at all. For that somebody must go up with a ladder. In the same way we take on trust that the program itself has no fault. The part of it that does the checking is small, and many people have looked at it.

On the way home Oliver said that he liked such a clerk more than ten clever friends. The clerk does not get tired and does not say yes out of politeness. Alice said that she was glad of the yes, but it had not told her why the lamps burn. She knew that from the two slips, and she had them in her pocket. They could not agree on who was right. The keeper said that he would need them both.

## The road so far

![Figure 6. What rests on what. The clerk answers for the left side. For the right side somebody has to read and to look.](figs/06-en.svg)

The paper now hangs at the foot of the stairs, and nobody has asked for lamp $1000$ any more. Only the keeper has begun to play with his arms of brass. He has bent some of them, so that they reach past the next lamp to the second one or to the third. Which lamps burn then, and how many matches does he need? That can be tried on a kitchen table.

## The mathematical secret

> **The whole numbers in Lean.** `zero` is a whole number, with each `n` also `succ n` is one, and there are no others.
>
> **Induction.** To prove $P(n)$ for all $n$, one gives two proofs: one of $P(0)$, and one that makes from a number $k$ and from $P(k)$ a proof of $P(k+1)$.
>
> **The sum.** With $S(0)=0$ and $S(n+1)=S(n)+(n+1)$, for all whole numbers $n$
> $$2\cdot S(n)=n(n+1).$$

$P(n)$ is read "P of n" and stands for a claim about the number $n$, here for $2\cdot S(n)=n(n+1)$. In the code $S$ has the name `sumTo`. The second proof is like a machine into which one puts $k$ and the proof for $k$, and out comes the proof for $k+1$. The clerk checks this machine once, and he never needs to let it run.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A finite check of an endless claim | A roll is always too short, two slips are enough | To know what a proof is good for |
| Numbers made in two ways | A zero in envelopes | From this comes induction |
| `zero` and `succ` | The match and the arm | The two parts of each such proof |
| `ih` | The word "if" | It may be used, but only in the step |
| `rfl`, `rw`, `ring` | Calculate, rewrite, algebra from school | To read a proof in Lean |
| Yes means: it follows | A stamp on a rule with a slip of the pen | To read the claim oneself |

## Think about it

1. Oliver wants to leave out the line with `zero`, because "$0=0$ is clear to each child". What would the clerk say, and which supper in 7.1 is this like?
2. The sum of the first $n$ odd numbers is $n^2$. What are the two slips here? Which rule from school does `ring` need in the step?
3. The keeper reads on a stamped paper: *If all lamps from $0$ to $n$ are full, then lamp $0$ is full.* He is glad that all his lamps are full. What has he read wrongly?

::: {.answers}
**Answers.** 1. He says no, because one of the two ways to make a number has no reason. It is the supper in the dark: the arms were good, but nobody had lit lamp $0$. 2. The first slip: with no numbers the sum is $0$, and $0^2=0$. The second: if the first $k$ odd numbers make $k^2$, then with the next one, $2k+1$, they make $k^2+2k+1$. The rule is $k^2+2k+1=(k+1)^2$. 3. The claim has an "if". It says nothing about whether the lamps are full. The stamp stands only for the way from the "if" to the "then", and this one is not even worth much.
:::

## History notes

**A game with the numbers.** There is a game on the internet in which one builds the whole numbers with this very program. It is called the *Natural Number Game* and its title page names Kevin Buzzard and Jon Eugster as its creators, and Mohammad Pedramfar for the first version. One begins with nearly nothing. The first aim is to prove that $2+2=4$, and the next one is $x+y=y+x$. For that one needs induction, since it is about all numbers. The player writes a line, and the program answers at once. It is a window that is open day and night.

*Source: title page of the "Natural Number Game", leanprover-community, repository NNG4 on GitHub.*

**A card from the year 1889.** The Italian mathematician Giuseppe Peano published a small book in 1889 in which he laid down in Latin what the whole numbers are. He began with $1$, and later he also took in $0$. Each number has a next one. The first one comes after none, and two numbers with the same next one are the same. At the end stands: a set that has the first number in it, and with each number also the next one, has all of them. That is the card in the clerk's drawer, with the words "there are no others" at the end.

*Source: J. J. O'Connor and E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics Archive.*
