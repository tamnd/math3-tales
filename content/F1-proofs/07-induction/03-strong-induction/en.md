---
title: Stamps of Four and Five
form: 2
quote: "Stamps are licked on the back. We take no complaints about the front."
by: "Notice in the post office at the foot of the cliff"
---

An aunt had once given the keeper a whole drawer of stamps and had never written to him since. There were hundreds of them, and only two kinds, stamps of four pence and stamps of five. The letter to the tile maker cost $23$ pence. Oliver put stamps on the kitchen table in all sorts of ways until it came out right. Two of four and three of five make $8+15=23$.

"Then we can pay any amount," he said. The keeper asked for eleven pence.

Eleven did not come out. Two fives are too little and three too much. With one five there are six pence left, with two fives there is one, with no five there are eleven, and none of these is made of fours. Alice made a list.

| Pence | $4$ | $5$ | $8$ | $9$ | $10$ | $12$ | $13$ | $14$ | $15$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stamps of four | $1$ | $0$ | $2$ | $1$ | $0$ | $3$ | $2$ | $1$ | $0$ |
| Stamps of five | $0$ | $1$ | $0$ | $1$ | $2$ | $0$ | $1$ | $2$ | $3$ |

$1$, $2$, $3$, $6$, $7$ and $11$ are missing. But from $12$ on there was no gap. She had tried each amount up to $20$ before Euclid lay down on the stamps. When he got up again he was worth nine pence.

![Figure 1. The amounts from 1 to 20. A lamp burns where the amount can be paid.](figs/01-en.svg)

Does it go on like this for ever? *All* amounts from $12$ on: this calls for the staircase. On step $n$ we hang the claim "one can pay $n$ pence". Then we need a first lamp and an arm.

## An arm that is four steps long

Where does an arm come from here? If you can pay $12$ pence, what does that tell you about $13$? One pence more is not in the drawer. But one stamp more is, and it carries you four steps further: who can pay $12$ can also pay $16$, and who can pay $13$ can also pay $17$. The arm is good at each step. It is just longer than the arms in the cliff, and it passes over three lamps.

So Oliver lit lamp $12$, on paper, and let the arms work. *Which lamps will burn? Guess first.*

![Figure 2. Only lamp 12 was lit, and each arm reaches four steps. One lamp in four burns.](figs/02-en.svg)

$16$, $20$, $24$ and so on, one lamp in four. Between them it stays dark, because no arm ends there. With one match he does not get through. Alice counted the dark lamps up to $16$, there were three, and took three more matches.

![Figure 3. Four matches, for lamps 12, 13, 14 and 15. Now each lamp from 16 on has a burning lamp four steps below it.](figs/03-en.svg)

Lamp $16$ gets its light from $12$, lamp $17$ from $13$, lamp $18$ from $14$, lamp $19$ from $15$. Lamp $20$ gets it from $16$, and that one burns already. The four matches are the four amounts $12=4+4+4$, $13=4+4+5$, $14=4+5+5$ and $15=5+5+5$. So one can pay all amounts from $12$ on.

This is still induction, but the step looks further back. To show that one can pay $n$ pence, we did not use the claim for $n-1$. We used the one for $n-4$, for $20$ pence the one for $16$. A proof in which the step may use *all* the earlier cases is a proof by **strong induction**. The arm looks back four steps, so four lamps in a row must burn before it can take over.

::: {.verse}
**Four Matches**

| One lamp was lit. The arms were long
|     And skipped three lamps each time.
| So three in four stayed black as coal
|     As far as we could climb.
|
| Four lamps were lit, all in a row.
|     And now, as up we go,
| Each lamp can take its light from one
|     Exactly four below.
:::

## Oliver's exchange

Oliver was not pleased about the three extra matches. He sat in front of his $12$ pence, three stamps of four, and tried to make $13$ out of them after all. Then he took one of the fours away and put a five in its place.

The keeper counted. Four pence less and five pence more is one penny more. From $13$ to $14$ it worked again, and from $14$ to $15$. Then three fives lay there, and there was no four left to exchange. Oliver looked at the table for some time. Three fives are $15$. *What are $16$?*

![Figure 4. Oliver's exchange. A four becomes a five. If there is no four left, three fives become four fours.](figs/04-en.svg)

He took the three fives away and put down four fours. Again it was one penny more, and this always goes on. If there is a four on the table, exchange it for a five. If there is no four, then only fives lie there, and because the amount is at least $12$, there are at least three of them. Exchange three fives for four fours.

This is an arm of the old kind, from each step to the next, and for that kind one match is enough. "You wanted four," said Oliver to Alice, and put three matches back into the box. Both of them are right. He had saved three matches, and he had paid for them with a step that has two cases.

## A step into nothing

If four matches are good, perhaps three will do, somewhat lower down? Here is the proof that Oliver tried next. *We can pay $8=4+4$, $9=4+5$ and $10=5+5$. Whoever can pay an amount can pay four pence more. So all amounts from $8$ on can be paid.*

The keeper had asked for eleven pence at the beginning, and he had not got them. So one of these lines must be false. Which one?

![Figure 5. Matches at 8, 9 and 10. Lamp 12 gets its light from 8, but the arm to lamp 11 begins at 7.](figs/05-en.svg)

$12$ comes from $8$, $13$ from $9$, $14$ from $10$. But $11$ would have to come from $7$, and lamp $7$ is dark. No arm is broken. The arm at $7$ only has no light to pass on, and so $11$ stays dark. For $15$ there is help from elsewhere, three fives, but Oliver's proof does not know that. The false line is the last one, "so all amounts from $8$ on". It uses four steps back at a place where only three lamps burn.

There is a simple test for a step that looks back. Go to the first lamp that nobody has lit by hand, and look where its light comes from.

| What the step uses | How many matches | Example |
|---|---|---|
| The case just before | one | Oliver's exchange, from $12$ |
| The case four steps before | four in a row | Alice's stamps, from $12$ to $15$ |
| Some earlier case, nobody knows which | one for each lamp that gets no light from below | the primes, in the next section |

## Ninety asks nine and ten

With stamps you know how far to look back. This is not always so.

A prime is a number larger than $1$ that only $1$ and the number itself divide. Professor Abel claimed that each whole number from $2$ on is a prime or a product of primes. He asked how one could light lamp $90$. Lamp $89$ is right below it and it burns, since $89$ is a prime. But does this help? The number $89$ has nothing to do with the factors of $90$.

Alice wrote $90=9\cdot10$. Now lamps $9$ and $10$ are what we need, and they are far below. If both burn, then $9=3\cdot3$ and $10=2\cdot5$, and together $90=3\cdot3\cdot2\cdot5$.

![Figure 6. Lamp 90 gets its light from 9 and 10. The lamp just before it, 89, does not help.](figs/06-en.svg)

It works like this for each number $n$. If $n$ is a prime, no lamp below gives it light. We light it by hand: "$n$ is a prime" is already the claim. So here each prime costs a match, and there is no last one.

If $n$ is not a prime, then a number other than $1$ and $n$ divides it, as $9$ divides $90$. So $n$ is a product of two numbers, both larger than $1$ and both smaller than $n$. Which ones, we do not know beforehand. But if *all* the lamps from $2$ to $n-1$ burn, then these two do as well. Each of them is a prime or a product of primes, and so is $n$.

Alice could also have begun with $90=6\cdot15$. Do the same primes come out each time? That is another question, and this tale leaves it open.

## Is that allowed?

To suppose that all the lamps before burn sounds like a lot. Is it a new law, in which one has to trust again?

It is enough to hang another sentence on the steps. On step $n$ now stands: "All lamps up to $n$ burn." This sentence lights the next one in the old way. If all lamps up to $k$ burn, then lamp $k+1$ gets its light from somewhere among them, and then all lamps up to $k+1$ burn. So strong induction is the induction of 7.1 with a longer sentence. We claim more, and so we may use more, as with the lamp post in 7.2.

## The road so far

![Figure 7. What rests on what. The amounts from 12 on need the long arm, enough matches and the old induction.](figs/07-en.svg)

::: {.verse}
**Ninety**

| Ninety asked its nearest neighbour:
|     Eighty-nine had naught to say.
| Nine and ten could give the answer,
|     Eighty steps and more away.
|
| So we keep them all still burning,
|     Every lamp that we have passed.
| No one knows which two are wanted
|     Till the question comes at last.
:::

The letter to the tile maker went off with its five stamps. Next morning another letter lay under the keeper's door, without a stamp and without a name. It had one line: *One of your lamps never burns.* The keeper turned as pale as paper. There are endlessly many lamps. Where should he begin to look for one like that, and can one know, without looking, that the letter is wrong?

## The mathematical secret

> **Strong induction.** Let $P(n)$ be a sentence for each whole number $n\ge m$. Suppose that for each $n\ge m$ one can show $P(n)$ if one may use all the earlier ones, $P(m),P(m+1),\dots,P(n-1)$. Then $P(n)$ is true for all $n\ge m$.
>
> **The matches.** If the argument for $n$ goes back $r$ steps, to $P(n-r)$, then it says nothing about the first $r$ numbers $m,m+1,\dots,m+r-1$. These one must show separately.
>
> **Stamps.** Each whole number $n\ge12$ can be written as $n=4a+5b$ with whole numbers $a$ and $b$. For $n=11$ this is not possible.
>
> **Primes.** Each whole number $n\ge2$ is a prime or a product of primes.

$a$ is the number of fours and $b$ the number of fives, and both may be $0$. In the first sentence there is no first lamp. It is hidden: for $n=m$ there is nothing earlier, so $P(m)$ must be shown without help.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A long arm | One stamp more, four steps further | Steps that use an earlier case |
| Enough matches | The comb with one lamp in four | As many starts in a row as the step looks back |
| The first lamp without a match | Lamp $11$ asks lamp $7$ | To find where a false proof breaks |
| All the lamps before | Ninety asks nine and ten | When one does not know which case is needed |
| A longer sentence | "All lamps up to $n$ burn" | Strong induction is no new law |
| Two good ways | Three fives become four fours | A step with more cases can need fewer matches |

## Think about it

1. Now the drawer has stamps of three and of seven pence. Which amounts from $1$ to $15$ can one not pay? How many matches does the step with one more three need, and from where on does it work?
2. Each whole number from $1$ on is a sum of *different* numbers from the row $1,2,4,8,16,\dots$ Write $13$ and $22$ like this. Then take the largest number of the row that fits into $n$. Why is the rest smaller than this number, and how does this give a proof?
3. Which lamps burn if each arm reaches two steps and somebody lights only lamp $0$ and lamp $5$?

::: {.answers}
**Answers.** 1. One cannot pay $1$, $2$, $4$, $5$, $8$ and $11$. The step looks back three, so it needs three matches in a row: $12=3+3+3+3$, $13=3+3+7$, $14=7+7$. From $12$ on everything can be paid. 2. $13=8+4+1$ and $22=16+4+2$. If the rest were as large as the number taken, then its double would fit too, and the double is also in the row. So the rest is smaller. Either it is $0$, or it is a sum of different numbers of the row by strong induction, and the number taken is not among them. 3. All even lamps from $0$ on, and the odd ones from $5$ on. Lamps $1$ and $3$ stay dark.
:::

## History notes

**Five pence and seventeen pence.** The English mathematician James Joseph Sylvester sent puzzles to a journal, the *Educational Times*. One of them says: "I have a large number of stamps to the value of 5d and 17d only. What is the largest denomination which I cannot make up with a combination of these two different values." The letter d stood for pence. The answer is $63$ pence, and $63=5\cdot17-5-17$. With the keeper's stamps the same calculation gives $4\cdot5-4-5=11$, the amount that he asked for. The tale has shown this for stamps of four and five only. It does not prove the rule for other pairs.

*Source: J. J. O'Connor and E. F. Robertson, "James Joseph Sylvester", MacTutor History of Mathematics Archive.*

**Forty-three pieces.** From 1979 on a restaurant chain sold fried pieces of chicken, and soon they came in boxes of $6$, $9$ and $20$. Mathematicians asked which numbers one could buy exactly. The largest number that does not work is $43$. After it come six that do: $44=6+9+9+20$, and $45$, $46$, $47$, $48$ and $49$ work too. From there on one more box of six is enough. This is the keeper's staircase again, with arms that are six steps long and with six matches.

*Source: Scott T. Chapman and Christopher O'Neill, "Factoring in the Chicken McNugget monoid", arXiv 1709.01606.*
