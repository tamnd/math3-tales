---
title: The Margin That Was Too Small
form: 2
quote: "I was asked to hold a proof. I told them that I could manage a small sum."
by: "The margin of a book"
---

There was room for one more box in the barn, and that was the trouble. Hollakarr had built the barn as a cube, nine metres wide, nine deep and nine high. Each box was a cube too, one metre each way. In the yard stood two piles of boxes, both of them cubes: one with six boxes along each edge, one with eight. She carried them in and stacked them, and when the yard was empty, one corner under the roof was still free.

She does not like gaps. "One more," she said, but there was no more. So Oliver climbed up and sat down in the corner with his knees at his ears, and for that afternoon the barn was full.

Two squares together can make a square exactly. Can two cubes together make a cube, without any Oliver?

## So near

Count the boxes. The small pile has $6^3=216$ and the large one $8^3=512$, together $728$. The barn holds $9^3=729$.

![Figure 1. Two piles of 6 · 6 · 6 and 8 · 8 · 8 boxes, and a barn for 9 · 9 · 9. One place stays free.](figs/01-en.svg)

Then take one step more. Piles of nine and of ten have $729+1000=1729$ boxes, and a barn of twelve holds $1728$. This time one box stands outside in the grass. First one too few, then one too many! Oliver was certain that somewhere between these two barns there must be one that fits.

| First pile | Second pile | Barn | What happens |
|---:|---:|---:|---|
| 6 | 8 | 9 | one place free |
| 9 | 10 | 12 | one box left over |
| 64 | 94 | 103 | one box left over |
| 71 | 138 | 144 | one place free |

The barn in the last line holds almost three million boxes, and it misses by one. And there are endlessly many barns that miss by one box only. But they are different barns with different piles, and edges of whole metres. If you let one barn grow smoothly, its size passes through each value. From one row of whole edges to the next, the boxes jump: here from one too few, $-1$, to one too many, $+1$. Nothing forces such a jump to stop at $0$.

It is not that cubes refuse to be added. With three piles it can be done at once: $3^3+4^3+5^3=6^3$. Only with two it never works.

![Figure 2. Three cubes that fill a fourth: 27 + 64 + 125 = 216.](figs/02-en.svg)

## The note in the margin

Pierre de Fermat was a lawyer and did mathematics in his free hours. In a book of the old Greek Diophantus he read how to split one square into two squares. Around 1637 he wrote into the margin that this can never be done with cubes, nor with fourth powers, nor with any higher power. He had found a marvellous proof, he added, but the margin was too narrow for it. In signs: for each whole number $n\geq3$,

$$x^n+y^n=z^n$$

has no solution in positive whole numbers. This is **Fermat's last theorem**. It is called the last because it was the last of his statements for which nobody had a proof. (He lived for almost thirty years after he wrote it.)

How can one believe such a thing? Look how thin the powers become.

| Exponent | Such powers up to a million | A sum of two that fits |
|---:|---:|---|
| 2 | 1000 | $3^2+4^2=5^2$, and endlessly many more |
| 3 | 100 | none |
| 4 | 31 | none |
| 5 | 15 | none |
| 6 | 10 | none |

A sum of two fifth powers must hit one of the fifteen among a million numbers. This would need much luck. But luck is no proof. There are endlessly many powers, and we know from the blocks how a late answer can sit behind a long silence. A reason is needed, one for each exponent at least.

::: {.verse}
**The Barn**

| A pile of six by six by six,
| A pile of eight, as neat as bricks,
| Went in a barn of nine, and see:
| One corner of the roof stayed free.
|
| A pile of nine, a pile of ten
| Went in a barn of twelve, and then
| The roof was shut, and on the floor
| One box stood waiting by the door.
|
| So near, by one! So near, by one!
| And yet the thing is never done,
| For two such piles, however tall,
| Will fill no cubic barn at all.
:::

## Fewer exponents than it seems

Endlessly many exponents are a lot of work. Alice found a way to save nearly all of it. Suppose there were an answer with sixth powers, $x^6+y^6=z^6$. A sixth power is a cube as well, for $x^6=(x^2)^3$. So we would have

$$(x^2)^3+(y^2)^3=(z^2)^3,$$

two cubic piles that fill a cubic barn. If there is none with cubes, there is none with sixth powers. The exponent $6$ falls together with $3$, and so do $9$, $12$, $15$ and all other multiples of $3$. In the same way $4$ takes $8$, $12$, $16$ with it, and $5$ takes its multiples.

Which exponents remain? Each $n\geq3$ either has an odd prime as a divisor, or it is made of twos alone, and then $4$ divides it. So it is enough to settle $4$ and the odd primes. The case $4$ we have from the stair: out of one answer comes a smaller one, and then a smaller one again, and positive whole numbers cannot go down for ever.

![Figure 3. The exponents from 3 to 20. Whoever settles 3, 4, 5 and 7 has settled all the coloured ones. The white ones still wait for a proof of their own.](figs/03-en.svg)

## What the remainders say, and what they cannot say

Now to the cubes. Ask for the remainder by $9$. A cube leaves only $0$, $1$ or $8$, and $0$ only if its edge is a multiple of $3$. Which two of them add up to an allowed remainder?

![Figure 4. The remainders of two cubes and of their sum, divided by 9. A crossed cell is not the remainder of a cube.](figs/04-en.svg)

$1+1=2$ is not allowed, and $8+8$ leaves $7$, not allowed either. What remains has a $0$ in it each time, on one of the two sides of the table or in the sum. So if two piles were to fill a barn, one of the three edges would have to be a multiple of $3$. We have learned something about the answer without having one.

But this road has an end. No test with remainders can ever say no here, for it is true that $0^3+1^3=1^3$. This answer is worthless for the barn, since one pile has no boxes at all. But it passes each test with each divisor, and so the test cannot close the door. Something stronger must come. For cubes it was again a descent, in new numbers of the form $a+b\sqrt{-3}$. That was the work of Leonhard Euler. (His proof had a gap, but it can be mended.)

## The long road

After that it went exponent by exponent. Around 1825 the $5$ was settled, and in 1839 Gabriel Lamé settled the $7$. But there are endlessly many primes.

So a plan for all primes at once was needed, and it was the plan of our twenty-five blocks. Take new numbers, and split $x^p+y^p$ into $p$ factors. If nothing is shared, each factor is a $p$-th power by itself, and then it should be soon done. In 1847 Lamé stood up in Paris and announced that he had done it. Another man in the room asked whether the new numbers split into primes in one way only. They do not. At $p=23$ it goes wrong.

Ernst Kummer had known this already, and he had a remedy. Think of $36=4\cdot9=6\cdot6$. That looks like two splittings, but both fall into the same finer parts, $2\cdot2\cdot3\cdot3$. Kummer did the same with the new numbers. He went down to finer parts, which he called *ideal numbers*, and there it is one splitting again. With these he proved the theorem for a great many primes. Below $100$ only $37$, $59$ and $67$ escaped him.

![Figure 5. The road of 358 years, to scale. Long stretches are empty.](figs/05-en.svg)

The end came from a side where nobody had looked. Suppose there were an answer $a^p+b^p=c^p$. With its numbers one can write down a curve:

$$y^2=x(x-a^p)(x+b^p)$$

Think of a large catalogue. In it stand curves of this sort that belong to a certain second world, the world of modular forms. (What these are would need a book of its own.) In the 1980s Gerhard Frey suggested that a curve made from an answer would be too odd for the catalogue, and Kenneth Ribet proved it. Then Andrew Wiles proved that each curve of the kind in question does stand in the catalogue. Both together leave no room. The curve cannot exist, and so there is no answer, for all these $p$ at once.

![Figure 6. How the last step works. From an answer comes a curve that would have to be in the catalogue and cannot be in it.](figs/06-en.svg)

Wiles spoke in June 1993. Then a gap was found in one step, and the whole proof hung on it for more than a year. In the autumn of 1994 he closed it, together with Richard Taylor. In 1995 it was in print. Whether Fermat had a proof of his own, nobody knows. None was found among his papers, except the one for $4$, by descent. The boxes in the barn may not care.

## Three different exponents

Oliver had one more idea. The barn need not be a cube. If the powers may be different, things fit at once: $2^3+2^3=2^4$ and $3^3+6^3=27+216=243=3^5$.

| Sum | A prime in all three |
|---|---|
| $2^3+2^3=2^4$ | $2$ |
| $3^3+6^3=3^5$ | $3$ |
| $7^3+7^4=14^3$ | $7$ |
| $9^3+18^3=9^4$ | $3$ |

It is not difficult to bake such sums. Start with any two cubes, for example $1+8=9$, and multiply everything by $9^3$. On the left you get $9^3+18^3$, on the right $9\cdot9^3=9^4$. But this recipe always leaves something in common, here the $9$. Is there a sum without a common prime? The guess that there is none, if all three exponents are at least $3$, is **Beal's conjecture**. The condition is needed, for $1^3+2^3=3^2$ has a square in it, and no prime is common.

There is a prize of a million dollars for the answer. A proof was announced in December 2026 and is not yet printed by a journal, as far as we can find. The last of the history notes tells what we know.

## The road so far

![Figure 7. From the barn that is nearly full to the shorter list of exponents, and from there to the one proof for all.](figs/07-en.svg)

At supper time Oliver had to come down, and the place in the corner was free again. It is still free.

::: {.verse}
**The Margin**

| A lawyer sat down with a book and a pen,
| Wrote "Never!" and "Proved it!" and shut it again.
| The margin was narrow, the margin was full,
| And that was the end of it, simple and dull.
| Three hundred and fifty years came and they went,
| And paper was written and candles were spent,
| Till one who had met it when he was just ten
| Had closed it, reopened it, closed it again.
| It takes many pages, the proof that he wrote.
| No margin on earth would have room for the note.
:::

Hollakarr locked the barn and gave the two friends the key of her workshop, where the string, the paper and the coins still lay about. Which of all these answers can you find again with your own hands?

## The mathematical secret

> **Fermat's last theorem** (Wiles, Taylor and Wiles, 1995). For each integer $n\geq3$ the equation $x^n+y^n=z^n$ has no solution in positive integers.
>
> **Enough to know.** If $n=mk$, then $x^n=(x^k)^m$. So a solution for $n$ gives one for $m$. Each $n\geq3$ is divisible by $4$ or by an odd prime. So the theorem follows from the case $4$ and the cases of the odd primes.
>
> **Remainders.** If $x^3+y^3=z^3$ in integers, then $3$ divides at least one of $x,y,z$.
>
> **Beal's conjecture** (a proof was announced in December 2026 and is not yet printed by a journal, as far as we can find). If $x^i+y^j=z^k$ with positive integers and $i,j,k\geq3$, then some prime divides $x$, $y$ and $z$.

How to read the signs: $n=mk$ means that $n$ is the product of $m$ and $k$. *Conjecture* means a guess with good grounds. The case $4$ was proved with the stair. The odd primes we take on trust, from the handbook and from the papers of 1995.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fermat's last theorem | One free corner in the barn | Two equal powers from $3$ on never make a third |
| Near miss | One box too few, one too many | See that nearly is not a proof |
| Exponents $4$ and odd primes | Sixth powers are cubes | Save most of the work |
| $0+1=1$ | A pile without boxes | Why remainders cannot finish it |
| Ideal numbers | Finer parts below two splittings | Repair the one splitting |
| The curve that cannot be | An entry missing in the catalogue | One proof for all exponents |
| Beal's conjecture | Baked sums share a prime | A proof was announced in December 2026 and is not yet printed by a journal, as far as we can find |

## Think about it

1. There is no solution for $n=7$. For which other exponents up to $40$ does this alone settle the matter?
2. Bake a sum of your own: start with $1^3+3^3=28$. What do you multiply by, and what comes out?
3. Someone says that $x=y=z=0$ solves each equation $x^n+y^n=z^n$, so Fermat was wrong. What do you answer?

::: {.answers}
**Answers.** 1. For the multiples of $7$: $14$, $21$, $28$ and $35$. 2. By $28^3$. Then $28^3+84^3=28^4$, and $2$ and $7$ are in all three numbers. 3. The theorem speaks of positive whole numbers, and $0$ is not positive. With zeros it is no art: $0^n+1^n=1^n$ also works. A pile with no boxes in it is no pile.
:::

## History notes

**Found by a son.** Fermat hardly published anything. After his death in 1665 his friends feared that his work would be lost, and his son Samuel collected letters, papers and the notes that his father had written into books. So the margin came to light. In English it reads that he had "discovered a truly marvellous proof of this, which however the margin is not large enough to contain." In all his papers there is only one proof. It is a descent, and the case $4$ follows from it.

*Source: MacTutor History of Mathematics, "Fermat's last theorem"; T. Heath, "Diophantus of Alexandria", second edition, Cambridge 1910, note to book II, problem 8.*

**First of March, 1847.** On this day Gabriel Lamé told the Academy in Paris that he had proved the theorem for all exponents. Joseph Liouville rose and doubted that the new numbers split in one way only. For weeks people tried to prove that they do. On 24 May a letter from Kummer in Breslau was read out: he had shown three years before that they do not, and he had his ideal numbers to help. The question that ended Lamé's proof is the one that we asked about $\sqrt{-26}$.

*Source: MacTutor History of Mathematics, "Fermat's last theorem" and "Ernst Eduard Kummer".*

**A boy in a library.** Andrew Wiles was ten years old when he found a book about this problem in the public library. "Here was a problem that I, a ten-year-old, could understand, that none of the great mathematicians in the past had been able to resolve," he said later. He began at once. The proof was finished in 1994 and printed in 1995. It came from a part of mathematics that did not exist when the margin was written.

*Source: MacTutor History of Mathematics, "Andrew John Wiles"; A. Wiles, "Modular elliptic curves and Fermat's Last Theorem", Annals of Mathematics 141 (1995).*

**A prize with patience (as of 31 December 2026).** Beal's conjecture was made public in 1997, with a prize that is now a million dollars. Its rules ask for a proof that a journal has printed, and then for two more years in which mathematicians accept it. On 14 December 2026 the company OpenAI put a paper on the web that announces a proof. With it came a second, different proof, written for the checking program Lean. Andrew Sutherland of MIT ran the check of the second one again, and it passed. He adds that such a check does not settle whether the checked statements say what the papers claim. We have found no journal that has printed a proof. Whoever sums three exponents needs a wider margin and a calm heart.

*Sources: the rules of the Beal Prize of the American Mathematical Society, as reprinted by madan.org.il; OpenAI, "Beal's conjecture and primes of order three", preprint, GitHub, 14 December 2026; A. V. Sutherland, "Verification files for Lean proofs of Beal's conjecture and Fermat's Last Theorem", MIT, 15 December 2026; P. Hall, "AI solves the Beal conjecture, a difficult generalization of Fermat's last theorem", Scientific American, 23 December 2026.*
