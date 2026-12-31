---
title: The One and Only
form: 2
quote: "Lost: the only key to door 7. The finder is asked to return both of them."
by: "A card in the shop window, Friday"
---

The gentleman from door $7$ came to breakfast in the shop with a chair under his arm. All night it had stood wedged under his door handle, and he had not liked to leave it alone. On the counter he laid his key, cut $3$-$1$-$4$, and beside it the promise from last night. *For door 7 there is a key*, Kennax had written, and she had thought it rather generous.

He had read it in bed, he said, eleven times. It was true, and it did not help. For if there were two keys, or nine, the paper would still be true. "There is" means that one can find at least one. It does not say that the search is over.

So Kennax took a new sheet and wrote *exactly one key* on it. Now she had to show it. What does one put on the counter to show a key that is not there?

## None, one, or more

In daily life the word is generous in the other way. If somebody says that there is a chair in the kitchen, one expects one chair. In mathematics five chairs make the sentence true as well. That is why one needs a second sentence for "exactly one".

First Alice looked at what a lock can do. A key has three teeth, and each has a height from $1$ to $4$. That makes $4\cdot4\cdot4=64$ cuts. Two keys with the same cut count as the same key here, even if one of them has a red ribbon. How many cuts open a door? For each tooth that the lock does not check there are four heights to choose from.

| Door | What its lock wants | Cuts that open it |
|---|---|---:|
| Painted door | it has no lock | $0$ |
| 7 | teeth $3$, $1$, $4$ | $1$ |
| 12 | second tooth $3$, third tooth $1$ | $4$ |
| 9 | second tooth $3$ | $4\cdot4=16$ |
| Coal shed | nothing, it is worn out | $4\cdot4\cdot4=64$ |

![Figure 1. Three doors and all the cuts that open them. No key, exactly one key, and more than one: only the door in the middle has *the* key.](figs/01-en.svg)

"Exactly one" is made of two promises. There is **at least one**: this is the old "there is". And there is **at most one**: whoever finds two has found the same one twice. The coal shed keeps the first promise and breaks the second. And the painted door? No key opens it, so there are no two keys either. It keeps the second promise and breaks the first. Neither of the two follows from the other.

## Oliver tries them all

The first promise was kept in a moment. Kennax put $3$-$1$-$4$ into the lock of door $7$, and it turned.

For the second one Oliver had a plan. He went through all the other keys of the shop, kept one of each cut, which made $20$ keys, and carried them to door $7$ in a cake tin. He tried one after another. None turned. By ten o'clock he had written his proof on the back of the promise.

1. *Key 3-1-4 opens door 7.*
2. *I have tried the 20 other cuts that the shop has. None of them opens it.*
3. *So no other key opens it.*

It is a tidy proof, and the first two lines are true. Which line fails? Alice said nothing. She took a blank key and a file from the workbench and laid them beside the paper. Line $3$ speaks about *every* other key, and line $2$ only about those that happened to hang in the shop. The key that the gentleman fears hangs in somebody else's kitchen. Perhaps it will only be cut tomorrow.

![Figure 2. Each field is one cut. Oliver has crossed out 20 cuts and has the right one in his hand. The 43 empty fields are the cuts of which he knows nothing.](figs/02-en.svg)

Of the $64$ cuts he had tried $21$, and $43$ were left. One could file those too. Then the proof would be complete, because $64$ is not endless, and the cake tin would need wheels. But is there no shorter way? And what would one do with numbers, which never come to an end?

## Let there be two

Alice's way sounds like nonsense at first. In order to show that there are no two, she began with two.

Suppose somebody has a key that opens door $7$. We call it $b$. And suppose somebody has a key that opens door $7$, and we call it $c$. Perhaps these are two keys. Perhaps it is one key that has been given two names. We do not know, and we know nothing else about them either, not where they hang and not who filed them. What does the lock say? The first tooth of $b$ has height $3$, because the lock wants it. The first tooth of $c$ has height $3$ too, for the same reason. The second tooth is $1$ on both. The third is $4$ on both. So $b$ and $c$ have the same cut. They are one key with two names.

![Figure 3. Two keys, b and c, of which we know only that they open door 7. The lock fixes each tooth, and tooth by tooth they turn out to be the same.](figs/03-en.svg)

That is the whole proof, and not one key was carried anywhere. It speaks about the key in the kitchen and about the key that will be cut tomorrow, because $b$ and $c$ are **arbitrary**. That they are equal was not put in at the start. It came out at the end.

There is a second way. One may also begin with "let $b$ and $c$ be *different*". Then one has to arrive at something impossible. Here that is soon done: the cuts are different, and yet the lock makes all three teeth the same.

::: {.verse}
**Two Names**

| Suppose that there are two, not one,
| And call them b, and call them c.
| Now ask the lock what must be done:
| The first tooth of them both is three.
|
| The next is one, the last is four,
| On b, on c, all three the same.
| So there was one key, and no more.
| It only had a second name.
:::

Does the trick perhaps prove too much? Let us try it at door $12$. If $b$ and $c$ both open it, the second tooth is $3$ on both and the third is $1$ on both. And the first? The lock does not check it. We get stuck, and rightly so, for $1$-$3$-$1$ and $2$-$3$-$1$ both open door $12$ and are different.

![Figure 4. The same proof at door 12. Two teeth agree, but nobody asks for the first one, and there the two keys may differ.](figs/04-en.svg)

## Letters and numbers

The postman had come in with the letters, and he listened with interest. An address is a promise of exactly this kind. If on the envelope stands *door 7*, there must be a door with that number, or else the letter comes back. And there must not be two, or else he has to choose. A telephone number, a seat in a theatre and a name for a file on a computer live from the same two promises.

![Figure 5. A letter for number 7 in three streets. In the first nobody gets it. In the third the postman must choose. Only the middle street has the door with number 7.](figs/05-en.svg)

With numbers one proceeds in the same way. Is there exactly one whole number $x$ with $2x+1=7$? One finds the first promise by trying: $2\cdot3+1=7$, so $3$ is a witness. For the second one, suppose $b$ and $c$ both solve it.

$$\begin{gathered}2b+1=7\quad\text{and}\quad2c+1=7\\2b+1=2c+1\\2b=2c\\b=c\end{gathered}$$

In the second line both sides are $7$. Then we take away $1$ on both sides, and then we halve. So there is exactly one. Oliver's way would be to try $4$, and then $5$, and then $6$. None of them is a solution, but there is always a next number, and that way never ends.

| Equation | Domain | Solutions | Exactly one? |
|---|---|---|---|
| $2x+1=7$ | whole numbers | $3$ | yes |
| $x^2=4$ | whole numbers | $-2$ and $2$ | no, there are two |
| $x^2=4$ | natural numbers | $2$ | yes |
| $x^2=-1$ | whole numbers | none | no, there is none |

![Figure 6. Three equations on the whole numbers. No solution, exactly one, and two.](figs/06-en.svg)

The two middle lines have the same equation, and only the domain has changed. Why can it have no second solution on the natural numbers? Here the second way is the quicker one. If $b$ and $c$ were different, one of them would be smaller, say $b$. Then $b\cdot b$ is at most $b\cdot c$, and $b\cdot c$ is less than $c\cdot c$. So the squares are different, and they cannot both be $4$.

And what is the opposite of "exactly one"? The quick answer is "none". But the opposite has two doors: there is none, **or** there are at least two different ones. Whoever wants to break the promise may take either.

## The road so far

![Figure 7. What lies on what. "The key" rests on two promises, and each of them needs its own proof.](figs/07-en.svg)

Now that both were shown, Kennax could write the small word that had been missing: *This is **the** key to door 7.* The gentleman thanked her, folded the sheet, and lifted his doormat to put it there. Under the mat lay a second key. It was rusty, and it was cut $3$-$1$-$4$.

Nobody spoke for a while. The proof was in order. It was about cuts, and there is only one cut. About how many pieces of brass have it, no word had been said. Had the paper promised what he wanted, or only what stood on it? The gentleman picked up his chair. There is an office, he said, with a small window, where somebody reads every line. What would they say there about papers like these?

## The mathematical secret

> **Exactly one.** $\exists!\,x\,P(x)$ is read "there exists exactly one $x$ with $P(x)$". It is true when the truth set of $P$ has exactly one element. This is called **unique existence**.
>
> **Two parts.** $\exists!\,x\,P(x)$ has the same truth value as "$\exists x\,P(x)$ and $\forall b\,\forall c\,(P(b)\land P(c)\Rightarrow b=c)$". The first part is **existence**: at least one. The second part is **uniqueness**: at most one.
>
> **How one proves it.** Existence: show a witness. Uniqueness: let $b$ and $c$ be arbitrary with $P(b)$ and $P(c)$, and prove $b=c$.
>
> **The opposite.** $\lnot\,\exists!\,x\,P(x)$ says: there is no $x$ with $P(x)$, or there are $b\ne c$ with $P(b)$ and $P(c)$.

The mark after the $\exists$ is an exclamation mark, and here it means "exactly one". Nobody is shouting. $\exists!\,x\,(2x+1=7)$ is read "there exists exactly one $x$ with two $x$ plus one equal to seven". The arrow $\Rightarrow$ is read "if, then", as in Chapter 1, and $b\ne c$ is read "$b$ is not equal to $c$".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| At least one | The key on the counter | Know that the search is not in vain |
| At most one | Two names, one key | Know that the search is over |
| Uniqueness proof | Let there be two, and compare the teeth | Speak about keys that nobody has seen |
| Failed guesses | A cake tin with 20 keys | See that 43 fields are still empty |
| The word "the" | The one door number 7 | Use it only after both proofs |

## Think about it

1. Show that there is exactly one whole number $x$ with $5x-2=13$. Write both parts.
2. The domain is the whole numbers, also below zero. Is there exactly one $x$ with $x^2<1$? And exactly one $x$ with $x^2<2$?
3. Somebody writes: *Let $b$ and $c$ be two different natural numbers with $b^2=b$ and $c^2=c$. Then I divide by $b$ and by $c$, and I get $b=1$ and $c=1$. So they are equal, and there is exactly one such number.* Try small numbers. Which step fails?

::: {.answers}
**Answers.** 1. Existence: $5\cdot3-2=13$. Uniqueness: if $5b-2=13$ and $5c-2=13$, then $5b-2=5c-2$, so $5b=5c$, so $b=c$. 2. Yes for the first: only $0$ has a square below $1$. No for the second: $-1$, $0$ and $1$ all have a square below $2$. 3. The numbers $0$ and $1$ both have this property, so there are two. The step that fails is the division: one may not divide by $b$ if $b$ is $0$, and nothing had excluded that.
:::

## History notes

**Euclid and the second point.** Take a line $AB$, and over it a point $C$ with fixed distances from $A$ and from $B$. Can there be another such point on the same side? In Book I of the *Elements*, Proposition 7, Euclid shows that there cannot. He takes the second way, the one that begins with "different": suppose there were another point $D$. Then he follows the angles until one of them is equal to another and also much greater than it, "which is impossible". He draws only one of the possible positions of $D$, and later readers added the others. He needs the result at once, in the next proposition, for two triangles whose three sides are equal in pairs.

*Source: Euclid, "Elements", Book I, Proposition 7, edition of D. E. Joyce, Clark University.*

**Seventeen clues.** A sudoku is a promise with "exactly one": the numbers given at the start, the clues, must leave one solution and no second. How few clues can do that? Puzzles with $17$ were known, and for years nobody had found one with $16$. As Oliver learned, that proves nothing. In 2012 Gary McGuire, Bastian Tugemann and Gilles Civario announced that they had searched through all cases by computer and found none with $16$. The search took about $7.1$ million hours of computing, shared among many processors.

*Source: G. McGuire, B. Tugemann and G. Civario, "There is no 16-Clue Sudoku", 2012, arXiv 1201.0749.*
