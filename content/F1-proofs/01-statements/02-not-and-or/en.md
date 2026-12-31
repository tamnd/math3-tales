---
title: The Board with Two Lamps
form: 2
quote: "The guests are polite or hungry. In forty years I have not seen one who was both."
by: "The clock in the waiting room"
---

Breakfast in the waiting room came on wheels. Vernaxa pushed it in herself, for a guard who is waiting for passengers may as well bring them something. On the trolley stood a teapot, a cake and a pile of plates, and everything was free. Only the door to the platforms made a condition. On it hung a card with the words *This guest has taken tea or cake.* The railway let nobody travel on an empty stomach, and so the sentence had to be true of each guest who wanted to go through.

Above the card was a board with two lamps and a bell. Vernaxa lit the left lamp when the guest had taken tea, and the right lamp when the guest had taken cake. The bell rang if the sentence on the card was true.

Alice took tea. The left lamp burned, and the bell rang. Professor Abel took cake. The right lamp burned, and the bell rang again. Then came Oliver, with a cup in one hand and a piece of cake in the other.

"That won't ring," said Alice. "It says tea *or* cake."

Both lamps burned. The bell rang, and Oliver bowed to her as far as one can bow with a full cup.

![Figure 1. The waiting room with the trolley, the card on the door and the board with two lamps.](figs/01-en.svg)

## The man who had lost two things

Alice had a reason. When an aunt asks "tea or coffee?", she expects one of the two, and whoever says "both" gets a look. But next to the door hung a notice of the lost property office: *Whoever lost a glove or hat may come inside.* What should a man do who has lost a glove and a hat? If "or" forbids both, he is the one who must stay outside, and he needs the office most.

::: {.verse}
**The Notice on the Wall**

| "Whoever lost a glove or hat
|     May come inside," it said.
| A man outside was reading that
|     With nothing on his head.
|
| His hands were cold. "It says one thing,
|     And I have lost a pair."
| He did not knock, he did not ring.
|     He may be standing there.
|
| O sir, an "or" needs only one,
|     And two will do as well.
| It shuts you out if you lost none.
|     So go and ring the bell!
:::

A plain "or" therefore means *at least one of the two*, and in mathematics it always means that. The sentence *6 is divisible by 2 or by 3* is true, and 6 is divisible by both.

## What the bell can see

Vernaxa opened the board. There was no tea in it, only wire. A lamp that burns closes a gap in the wire, and a dark lamp leaves the gap open. For "or" two wires run side by side, and the current reaches the bell if at least one of them is closed. For "and" there is one wire with two gaps in it, one behind the other, and the current gets through only if both are closed. For "not" there is a single lamp that works the wrong way round: the bell rings when the lamp is dark.

![Figure 2. The wires behind the board. For "or" and "and" a lamp that burns closes its gap. For "not" it is the other way round, and both of its cases are shown.](figs/02-en.svg)

The bell does not know what a cake is. It sees which lamps burn, and that is all. So one can light the lamps for any two statements, for breakfast or for prime numbers. The words "and", "or" and "not" make a new statement out of old ones. To know its value one needs only the values of the old ones. Such a word is called a **connective**. The new statements have short names. Read $p\land q$ as "p and q", $p\lor q$ as "p or q" and $\lnot p$ as "not p".

This also settles the slip from the toll house, *7 is a prime number and 2 + 2 = 5.* The first lamp burns and the second is dark. On the wire of "and" one gap is open, so the slip goes into the drawer "False". With "or" in the middle it would lie in "True".

Even "but" has a place on the board. *Alice took tea but no cake* says that she took tea and that she did not take cake, $p\land\lnot q$. The word "but" adds a raised eyebrow, and the board has no lamp for eyebrows.

## Four breakfasts, and no fifth

In front of the door sat Euclid the cat. He had taken neither tea nor cake, both lamps stayed dark, and the bell said nothing. Now all the cases were there.

| Guest | Tea $p$ | Cake $q$ | $p\land q$ | $p\lor q$ |
|---|:---:|:---:|:---:|:---:|
| Oliver | T | T | T | T |
| Alice | T | F | F | T |
| Professor Abel | F | T | F | T |
| Euclid | F | F | F | F |

How can one know that no fifth case is missing? The left lamp burns or it is dark, and in each of these two cases the right lamp burns or is dark. That makes $2\cdot2=4$. Each guest who comes will sit in one of these four rows. Such a list of all cases is called a **truth table**. In this one you can see that "and" is true in only one row and "or" is false in only one row.

A third lamp for jam would split each row into two, one with jam and one without, and that makes 8 rows. Each new lamp doubles the number. With $n$ lamps there are $2^n$ rows, and with ten lamps there are 1024.

![Figure 3. Each new lamp splits each case into two.](figs/03-en.svg)

Alice still wanted her own "or" back, the one of the aunt. She can have it, but she must say two things: at least one, and not both.

| $p$ | $q$ | At least one: $p\lor q$ | Not both: $\lnot(p\land q)$ | The two together |
|:---:|:---:|:---:|:---:|:---:|
| T | T | T | F | F |
| T | F | T | T | T |
| F | T | T | T | T |
| F | F | F | T | F |

The last column is true in the two middle rows, where just one lamp burns. In a book this "or" is written with all its words, *p or q, but not both*, so that nobody has to guess.

## The label on the milk jug

If you pour milk and lemon into the same cup of tea, the milk turns into small flakes. That is why the milk jug had a label: *not milk and lemon.* Three passengers read it. The first took only milk, for he had read *not both*. The second took only lemon, for she had read *no milk, and lemon*. The third had read *neither*, drank her tea with nothing in it, and was sad. Each of them had obeyed the label.

The words allow it, because they do not say how far the "not" reaches. In writing one shows that with brackets. Let $m$ be *there is milk in the cup* and $z$ *there is lemon in the cup*. The last three columns are the readings of the three passengers.

| Milk $m$ | Lemon $z$ | $\lnot(m\land z)$ | $\lnot m\land z$ | $\lnot m\land\lnot z$ |
|:---:|:---:|:---:|:---:|:---:|
| T | T | F | F | F |
| T | F | T | F | F |
| F | T | T | T | F |
| F | F | T | F | T |

Vernaxa meant the first of the three, "not both", and it allows three cups. The second says "no milk, and lemon". The third says "neither", and it allows only the sad cup. So "not both" and "neither" are different statements, and a cup with only lemon shows the difference. The rule for writing is that "not" turns only the one letter behind it, unless a bracket stands there. Then it turns the whole bracket.

![Figure 4. One label, three ways to read it. The cups that each reading allows are marked with a tick.](figs/04-en.svg)

## The scales by the door

Two suitcases stood on the pans of the luggage scales. "Oliver's suitcase is heavier," said Alice, and that was false. So Oliver wrote down the opposite: *Alice's suitcase is heavier.* Look at the scales before you believe him.

![Figure 5. The scales, and below them the place of "not greater" on a line. The point where both are equal belongs to it.](figs/05-en.svg)

The beam was level. Oliver's sentence was false too. But "not" always turns the value, so $p$ and $\lnot p$ can never both be false. In this book the *opposite* of $p$ always means "not $p$", which is also called the *negation* of $p$. The opposite of "heavier" is "not heavier", and that means lighter or equally heavy. If Oliver's suitcase weighs $a$ and Alice's weighs $b$, the opposite of $a>b$ is $a\le b$, read "a is less than or equal to b". In the same way *this number is not positive* says that it is negative or 0. Whoever forgets the 0 has forgotten a case, and a proof with a forgotten case is not finished.

Behind them the bell rang. While they were looking at the scales, Euclid had eaten the rest of Oliver's cake. Vernaxa, who is fair to everybody, had lit the right lamp, and the cat walked out through the open door.

## The road so far

![Figure 6. Two statements, three small words, and what one builds from them.](figs/06-en.svg)

::: {.verse}
**Three Small Words**

| When "and" is standing at the gate,
| Each lamp must burn, or you must wait.
| When "or" is there, then one will do,
| And no one minds if there are two.
|
| But "not" stands on his head all day
| And turns what other people say.
| So draw him brackets, and he'll know
| How far his turning has to go.
:::

When Vernaxa closed the board, Alice saw a fourth plug in the corner, grey with dust. On its label stood the little word "if". Both lamps burn, and the bell should ring, that is easy to believe. But what should the bell do when the first lamp is dark?

## The mathematical secret

> **Definition.** Let $p$ and $q$ be statements.
>
> The **negation** $\lnot p$, here also called the opposite, is true when $p$ is false, and false when $p$ is true.
>
> The **conjunction** $p\land q$ is true when both are true, and false in the other three cases.
>
> The **disjunction** $p\lor q$ is false when both are false, and true in the other three cases. "Both" is allowed.
>
> **Truth table.** A table with one row for each case. For $n$ letters it has $2^n$ rows.
>
> **Brackets.** The sign $\lnot$ turns only what stands directly behind it. So $\lnot p\land q$ means $(\lnot p)\land q$.

Read $\lnot(p\land q)$ as "not both" and $\lnot p\land\lnot q$ as "neither p nor q". The sign $\land$ is open at the bottom, and $\lor$ is open at the top.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| And, $p\land q$ | Two gaps in one wire | To demand several things at the same time |
| Or, $p\lor q$ | Two wires side by side | To cover several cases, and also both together |
| Not, $\lnot p$ | The lamp that works the wrong way round | To say exactly what fails |
| Truth table | Four breakfasts, and no fifth | To be sure that no case is missing |
| "Not both" and "neither" | The label on the milk jug | To see how far the word "not" reaches |
| Not greater | The level scales | To remember the case "equal" |

## Think about it

1. Let $p$ be "6 is even" and $q$ "6 is divisible by 4". Find the values of $p\land q$, $p\lor q$, $\lnot q$, $\lnot(p\land q)$ and $\lnot p\land\lnot q$.
2. Write the opposite in words: (a) "The train is early." (b) "At least one of the two lamps burns." (c) "The number $a$ is less than 10."
3. How many rows has a truth table with five letters? How many of them have five times T?

::: {.answers}
**Answers.** 1. Here $p$ is true and $q$ is false, because 6 divided by 4 leaves the remainder 2. So the values are F, T, T, T, F. 2. (a) The train is not early: it is on time or late. (b) Both lamps are dark. (c) $a\ge10$, and 10 belongs to it. 3. $2\cdot2\cdot2\cdot2\cdot2=32$ rows, and only one of them has five times T.
:::

## History notes

**"And" and "or" in wire.** The board in the waiting room is an invention, but the idea behind it is not. Claude Shannon wrote his master's thesis at the Massachusetts Institute of Technology about circuits with relays, which are switches that a current opens and closes. He showed that the algebra of George Boole, in which one calculates with true and false, can be used to design such circuits and to make them simpler. Later he worked at Bell Laboratories. In a circuit, two switches one behind the other are an "and", and two side by side are an "or".

*Source: MacTutor History of Mathematics, "Claude Elwood Shannon".*
