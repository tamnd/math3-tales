---
title: Two Rope Makers, One Rope
form: 2
quote: "My husband's rope is exactly like mine, which is exactly what I have against it."
by: "The rope maker in the left shed"
---

Since Tuesday the white rook had been a pepper mill. The real one had fallen off the landing during a rash attack, and Professor Abel and Fenoth, the ferrywoman, had to finish the game with what there was. "That is not a rook," said Oliver. Fenoth moved the pepper mill five squares straight ahead and took a bishop with it. It moves like a rook, she said, it takes like a rook, and it can be taken like a rook. What more should a rook do?

The post lay beside the board. The new rope was still in its crate on the bank. They knew by now that it has a mark exactly at the gate, but Fenoth would not hang it up before she knew what she was hanging her passengers on. So nobody had landed yet. The week before, Oliver had written to the rope makers and asked out of what they make the places on their rope, all of them, even those at which there is no fraction.

There were two answers. The rope makers are married to each other, and they work in two sheds, because they could not agree on this very point. The rope in the crate was the wife's, from the left shed. Her husband, in the right shed, had sent a second crate with a rope of his own. Each of them wrote that the other one's places were no places at all.

Which of them is right?

![Figure 1. The board, while the two letters wait. The pepper mill stands where a rook stands and moves as a rook moves.](figs/01-en.svg)

## The left shed: a heap is a place

Both have only one kind of yarn, and that is the fractions. They know how to handle these. The wife, in the left shed, wrote this: "At the gate there is no fraction, so I cannot take hold of it. But I can say of every fraction whether it comes before the gate. I sweep all those that come before into a heap. This heap is the place."

For the gate, whose square is $2$, her heap consists of all fractions $q$ with $q\le0$ or $q^2<2$. In it are $-5$, $1$, $1.4$ and $1.41$. Not in it are $1.5$ and $1.42$. Nothing in this description speaks of $\sqrt2$, and yet no other place has just these fractions before it.

"A heap is not a place," said Oliver. "A place is *there*." He looked at the pepper mill and was quiet for a while.

Not every heap will do. In the left shed three rules are nailed to the door:

1. The heap is not empty, and it is not all the fractions.
2. If a fraction is in the heap, then all earlier ones are in it, too.
3. The heap has no last fraction.

Such a heap is called a **Dedekind cut**, because it cuts the fractions in two: those before and the rest. The third rule looks like a whim. Take the place $1$. One could sweep together all fractions before $1$, or all of these and the $1$ itself. This would give two heaps for one place, and the passenger there would get two bills. The rule throws the second one out.

| Heap | Is it a cut? | Its place |
|---|---|---|
| all $q<1$ | yes | $1$ |
| all $q\le1$ | no, $1$ is the last one | |
| only $\frac12$ and $\frac34$ | no, earlier ones are missing | |
| all $q\le0$, and all $q$ with $q^2<2$ | yes | $\sqrt2$ |

![Figure 2. Two cuts. A larger dot is a fraction with a smaller bottom, and there are far more fractions than dots. Above, the rest begins with the fraction 1. Below, the rest has no first fraction.](figs/02-en.svg)

## Can one work with heaps?

Oliver had believed in the pepper mill only when it took the bishop. So let us see what the heaps can do.

*Which place is earlier?* The one whose heap lies inside the other. Whatever comes before $1$ also comes before $\sqrt2$, but $1.2$ is only in the second heap.

*What is a sum?* Take each fraction of the first heap together with each fraction of the second, and add. Try the heaps of $\frac12$ and $\frac13$. Two fractions, one below $\frac12$ and one below $\frac13$, have a sum below $\frac56$. And each fraction below $\frac56$ turns up. For $0.8$, for example, $\frac1{30}$ is missing. Take half of this from each: $\frac{29}{60}+\frac{19}{60}=0.8$. So the sum is the heap of $\frac56$, as it should be.

But the great question was the twelfth rule, the completeness axiom. It demands: if some places are given, at least one, and if there is a place that none of them passes, then there is a first such place. So far we had this only as a rule on a board, and one had to believe that somewhere there was a rope that keeps it. How do you find the first place that nobody passes, if the places are heaps?

You tip them all together into one.

![Figure 3. Each heap lies inside the next. All of them tipped together give the first place that none of them passes.](figs/03-en.svg)

Let us check it. Is the big heap a cut? It is not empty. It is not everything, because all the heaps lie inside the heap of the place that nobody passes. With each fraction it has all the earlier ones. And it has no last one: each fraction in it comes from one of the heaps, and there a later one lies beside it. So the big heap is a place. None of the given places passes it, because each of their heaps lies in it. And is it the *first* of this kind? A place that nobody passes has a heap that contains all the given heaps. So it contains the big heap, too. Therefore it is not earlier.

That is all. What had to be demanded of the old rope is, in the left shed, a consequence of tidying up. Oliver counted the lines. He had expected more.

::: {.verse}
**The Pepper Mill**

| The rook fell in. It made no sound.
| They looked for something tall and round.
| "The mill from lunch," she said, "will do.
| It goes quite straight. It's wooden, too."
|
| It took a bishop, then a knight.
| It stood with grace upon the white.
| The king was pale, the queen turned red,
| And someone sneezed. "And check," she said.
|
| It won the game. It got a cheer.
| And now it has one wish, I hear:
| It will not go to lunch again
| To work among the salted men.
:::

## The right shed: a row is a place

"My wife," wrote the man in the right shed, "sweeps the floor and calls it a rope. I walk." He gives a row of fractions that close in on the gate: $1$, $1.4$, $1.41$, $1.414$ and so on, always one more digit.

He cannot say that they come near the gate, for there is no fraction there, and he has nothing else yet. So he says it without the gate: they come near *each other*. Name a distance, say $0.01$. From $1.41$ on, any two terms of the row differ by less than that. Name a smaller one, and you only have to start later. A row like this is called a **Cauchy sequence**.

Only there are many who walk to the same gate.

| Term | From below | From above | Difference |
|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 |
| 2 | 1.4 | 1.5 | 0.1 |
| 3 | 1.41 | 1.42 | 0.01 |
| 4 | 1.414 | 1.415 | 0.001 |

![Figure 4. Two rows of fractions that belong to the same place. Each line shows a tenth of the line above it, drawn ten times as large. The difference goes to 0.](figs/04-en.svg)

If one row were one place, there would again be two bills for one passenger. So the man ties the rows together. Two rows belong to the same bundle if their difference goes to $0$, that is, if it finally gets and stays below each distance you name. The place is the whole bundle.

If you want to add two places, you take a row from each and add them term by term. Let us add one third and two thirds, once with rows from below and once with rows from above.

| A row for $\frac13$ | A row for $\frac23$ | The sum |
|---|---|---|
| 0.3, 0.33, 0.333 | 0.6, 0.66, 0.666 | 0.9, 0.99, 0.999 |
| 0.4, 0.34, 0.334 | 0.7, 0.67, 0.667 | 1.1, 1.01, 1.001 |

The two sums are different rows. But their differences are $0.2$, $0.02$, $0.002$ and so on, so they are in one bundle, and this bundle is the place $1$. It always comes out like this. If you change to another row of the same bundle, each term of the sum changes by at most the two differences together, and both go to $0$. So it does not matter which rows you take.

And which place is earlier? The row $0.9$, $0.99$, $0.999$ stays below the row $1$, $1$, $1$ all the time, and still they are one place, because the gap closes. So the man is strict. A place is earlier only if its row, from some term on, stays below the other row by a fixed distance, for example always by at least $0.01$.

The twelfth rule holds here, too. Start with a fraction that is passed by one of the given places and with a fraction that none of them passes. Halve the piece between them, keep the half where this is still so, and go on. The left ends make a row, the right ends make a row, and both are in one bundle. This bundle is the first place that nobody passes. To check it takes longer than to tip heaps. In return this way can be used wherever one can say how far two things are apart, even if there is no before and no after, as with points on a map.

## One rope

| | Left shed | Right shed |
|---|---|---|
| A place is | a heap of fractions | a bundle of rows of fractions |
| Earlier means | inside the other heap | finally below, by a fixed distance |
| The sum | each with each | term by term |
| The twelfth rule | tip together | a longer proof |

Now there were two ropes, and their places do not even look alike. A heap is not a bundle. Did Fenoth have to choose?

Alice laid the two side by side, in her thoughts, for the ropes are long. Mark $0$ belongs to mark $0$ and mark $1$ to mark $1$. If sums are to fit sums, then $1+1$ belongs to $1+1$, and the halves belong to the halves. So for each fraction there is no choice.

And the others? Take a place $x$ on the left rope, and take all the fractions before it. Look for the same fractions on the right rope. They do not run on for ever there, so the twelfth rule gives a first place that none of them passes. This is the partner of $x$. Different places have different partners, for between two of them there is always a fraction, and it is before the one and not before the other. And no place on the right rope is left without a partner, for the same can be done from right to left. Sums fit, too, because the fractions before a sum are made from the fractions before its two parts.

![Figure 5. The two ropes side by side. The fractions belong together, and they draw all other places along.](figs/05-en.svg)

So each two ropes that obey all twelve rules are the same rope, with other names on the marks. You may add on the one and read the answer on the other. What is a real number *really* made of? Ask the same about the rook. It may have been carved for the game, or it may have ground pepper until Monday. A number is what it does on the board, and the twelve rules say completely what that is.

This is convenient for everybody who calculates. A program may keep its numbers as rows, and a proof may speak of cuts, and nobody has to translate a theorem.

## The road so far

![Figure 6. The bolt goes through both rings. It does so with either rope.](figs/06-en.svg)

"Then we hang up both," said Fenoth, "one after the other." It was nearly dark when the rope from the left shed was over the river. The tooth fell into the mark whose square is $2$. The ring of the ferry and the ring of the gate stood one behind the other, and Fenoth pushed the bolt. It went through. They took the rope down, and after a good deal of knotting the rope from the right shed was in its place. The bolt went through again. The ferry, which had had a rule for everything except arriving, had arrived.

![Figure 7. From two kinds of yarn to one rope.](figs/07-en.svg)

Nobody knew quite what one says on such an occasion. Alice read something out.

::: {.verse}
**Arriving**

| We came by halves, we came by thirds,
| By tenths and digits, laughs and words,
| And always, when we thought, "We're there,"
| There was a hair, and then a hair.
|
| We searched it with a microscope
| And found no gap in all the rope.
| The gap was there. It held us back.
| You cannot see so thin a crack.
|
| Tonight the bolt went in. It's done.
| Two ropes, two sheds, the place is one.
| The bank is still, the lamp is lit.
| Step off. There is a mark for it.
:::

Oliver was the last to step off. He was still thinking of the man in the right shed, who walks and walks and has no last step, and whose walk is nevertheless a place. "They come nearer and nearer," the letter had said. That is quickly written. But what exactly does one promise when one says it?

## The mathematical secret

> **Dedekind cut.** A set $\alpha$ of rational numbers is a cut if (1) it is not empty and not all of $\mathbb Q$, (2) with each $p$ it contains all rational $q<p$, and (3) it has no largest element. A **real number** can be defined as a cut.
>
> **Order and sum.** $\alpha<\beta$ means that $\alpha$ lies inside $\beta$ and is not equal to it. $\alpha+\beta$ is the set of all $p+q$ with $p$ in $\alpha$ and $q$ in $\beta$.
>
> **Completeness.** If a set of cuts is not empty and has an upper bound, its supremum is the union of all these cuts.
>
> **Cauchy sequences.** A real number can also be defined as a class of Cauchy sequences of rational numbers. Two sequences are in the same class if their difference goes to $0$.
>
> **Uniqueness.** If $F$ and $G$ are complete ordered fields, there is exactly one way to match all members of $F$ with all members of $G$ so that sums, products and order are kept.

How to read the signs: $\mathbb Q$ is the set of all rational numbers, that is, of the fractions. $\alpha$ and $\beta$, read "alpha" and "beta", stand for cuts. The union of sets contains whatever is in at least one of them.

A rational number $r$ appears among the cuts as $r^*$, the set of all rational $q<r$. So the new numbers contain a copy of the old ones.

With products one must take care about the sign. The set of all products $pq$ would be wrong even for positive cuts, for each cut contains numbers far below $0$, and two of these have a large product. For positive cuts one multiplies only the positive members and adds all rational numbers $\le0$. The other cases are led back to this one. Then the eleven rules for sums, products and order have to be checked, one after the other. This is long, and we have not done it here.

Cuts and classes are two proofs that a complete ordered field exists, provided that the rational numbers exist. Uniqueness says that it does not matter which one we take. For this reason we shall simply write $\mathbb R$ from now on and use nothing but the twelve rules. Mathlib, a large collection of mathematics that has been checked by computer, builds $\mathbb R$ from Cauchy sequences.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dedekind cut | A heap of all fractions before the place | Make a number out of what is there |
| No last fraction | One bill for each passenger | One place, one heap |
| $\sup$ is the union | Tip all the heaps together | Prove the twelfth rule |
| Cauchy sequence | A row whose terms come near each other | Speak of a goal without having it |
| Only one $\mathbb R$ | The pepper mill as a rook | Use the rules and forget the yarn |

## Think about it

1. Is the set of all rational $q$ with $q^2<2$ a cut? If not, which rule fails?
2. The heaps of $1-\frac1n$, for $n=1,2,3$ and so on, are tipped together. Which cut is it? Does $1$ lie in it?
3. The row $0.9$, $0.99$, $0.999$ and the row $1$, $1$, $1$: do they belong to the same bundle?

::: {.answers}
**Answers.** 1. No. Rule 2 fails: $0$ is in the set and $-2$ is not, though it comes before. This is why the heap of $\sqrt2$ also takes all $q\le0$. 2. It is the cut of $1$. Each $q<1$ is below $1-\frac1n$ for some large $n$, so it is in one of the heaps. The number $1$ is in none of them, and so it is not in the union. 3. Yes. The differences are $0.1$, $0.01$, $0.001$ and so on, and they go to $0$. So both rows are the number $1$.
:::

## History notes

**A date for an idea.** In the autumn of 1858 Richard Dedekind began to teach at the Polytechnikum in Zürich. For the first time he had to teach calculus, and he thought about how to do it. He recounted later that the idea of the cut came to him on 24 November 1858: each real number divides the fractions into those below it and those above it (if it is a fraction itself, it may go to either side), and so one can use the division itself as the number. He waited until 1872 before he published it, when he saw that others were about to print their own versions. The way with sequences had appeared in 1869, in a paper by Charles Méray. If a row of fractions did not close in on a fraction, he gave it a "fictitious limit".

*Source: J. J. O'Connor and E. F. Robertson, "Richard Dedekind" and "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics Archive.*
