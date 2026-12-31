---
title: The Fraction That Could Not Stay
form: 2
quote: "Measure twice. Cut once. Then go and buy a new beam."
by: "Burnt into the handle of Ponver's saw"
---

By noon there was so much sawdust round the frame that the cat had to be dug out. The frame was a square with sides of $1$ metre, and it wanted a beam from corner to corner. Oliver was sawing, one fraction after the other.

Ponver could tell him what the length had to do, though he could not tell him the length. Lay four such frames together, as in Figure 1, so that the four beams go round. Their lengths are equal, and at each corner two half right angles meet. So the beams make a square of their own. It consists of four half frames, and its area is $4\cdot\tfrac12=2$ square metres. The beam is its side. So the beam has a length whose square is $2$.

![Figure 1. Four frames, four beams. The square of the beams is made of four halves, so its area is 2.](figs/01-en.svg)

If the length is a fraction $\tfrac pq$, then $p^2$ must be equal to $2q^2$. This can be tested without wood, and Alice wrote the best tries on a board.

| Fraction $\tfrac pq$ | $p^2$ | $2q^2$ | Difference |
|---|---:|---:|---:|
| $\tfrac{7}{5}$ | 49 | 50 | $-1$ |
| $\tfrac{17}{12}$ | 289 | 288 | $1$ |
| $\tfrac{41}{29}$ | 1681 | 1682 | $-1$ |
| $\tfrac{99}{70}$ | 9801 | 9800 | $1$ |

Always one off! Too small, too large, too small, too large. So near a goal nobody likes to stop. Oliver was sure that the right fraction was already waiting in the pile, a little further down. But there are infinitely many fractions, and one can saw all one's life and still not have looked behind each of them. How does one ever get certain that *none* of them fits?

![Figure 2. The tries under a magnifying glass. They come closer from both sides, and none of them hits the mark.](figs/02-en.svg)

## How to get rid of a guest

Professor Abel knew a way that needs no saw. He had learnt it at his own dinner table, on the evening when somebody came in and said that he was the largest whole number.

One may argue with such a guest for hours. One can also be polite. Please sit down, sir. You are the largest whole number, let us take that as given, and let us call you $N$. Then no whole number is larger than $N$. But you will allow us to add $1$ to you, because one may do that with every whole number. So there is $N+1$, and it is larger than $N$. Nobody had contradicted him. He had only been asked to stay with what he had said, and he could not.

::: {.verse}
**The Last Number**

| A number came and took a seat
|     And said, "I am the last."
| We gave him something good to eat
|     And let an hour go past.
|
| Then Alice asked, "And you, plus one?"
|     He thought it over, sat
| In silence till the soup was done,
|     And then he took his hat.
:::

This is **proof by contradiction**. To show that something is not so, let it in. Treat it as true, and build on it with the same honest steps as always, until something impossible stands there, a **contradiction**. Then the guest has to go.

Why is this honest? It looks like a trick, because one begins with a thing that one does not believe. But think of what a rule of logic promises. From true sentences, honest steps lead only to true sentences. So if honest steps have led to a false one, something at the beginning was not true. The rock and the steps we have trusted all the time. Only the guest was new, so he is the one who has to go.

![Figure 3. Honest steps carry truth upwards. If the top is impossible, the only new thing at the bottom was false.](figs/03-en.svg)

## A small guest first

They tried it with a small guest, who said that he was an even number and an odd number at the same time. By the definitions of 3.2 he is $n=2k$, and he is also $n=2j+1$, with integers $k$ and $j$. Then $2k=2j+1$, so $2k-2j=1$, and so $k-j=\tfrac12$. But the difference of two integers is an integer, and $\tfrac12$ is not. Impossible! So **no integer is both even and odd**. Ponver burnt it into a small plank and put it in his pocket, because one never knows.

## The guest with two halves

Then Oliver put down the saw, and they set a chair for the fraction. It need not be $\tfrac75$ or any other that one could name. It is any fraction at all of which somebody says that its square is $2$. We call it $\tfrac pq$, and $p$ and $q$ are positive whole numbers.

There is one thing that we may ask of this guest. A fraction can always be cancelled, $\tfrac{42}{30}=\tfrac{21}{15}=\tfrac75$, until the upper and the lower number have no common factor except $1$. It must come to an end, because the numbers get smaller at each step and they cannot fall below $1$. The value stays the same. So we let him in **in lowest terms**. In particular $p$ and $q$ are *not both even*, or one could still cancel a $2$.

Now sit down, sir, and tell us about yourself.

| Step | What follows | What it lies on |
|---:|---|---|
| 1 | $p$ and $q$ are not both even | lowest terms |
| 2 | $p^2=2q^2$, so $p^2$ is even | his square is $2$ |
| 3 | $p$ is even, so $p=2k$ | step 2, and the theorem of 3.3 |
| 4 | $p^2=2k\cdot2k=4k^2$, so $4k^2=2q^2$, so $q^2=2k^2$ is even | steps 2 and 3 |
| 5 | $q$ is even | step 4, and the theorem of 3.3 |
| 6 | $p$ and $q$ are both even | steps 3 and 5 |

Read step 6 and then step 1. The guest had said that his two halves are not both even, and now he has told us himself that they are. Both cannot be. He took his hat. **There is no fraction whose square is $2$.**

![Figure 4. Two roads lead away from the guest, and they meet in something impossible.](figs/04-en.svg)

Oliver counted. That was one fraction, he said, and how many are left? None. Look for the place where we used *which* fraction it was. There is no such place. Whatever fraction comes to the door and says "my square is $2$", these six steps wait for it. The board threw out four fractions, and the chair throws out all of them, those with a million digits too.

## What about the root of 4?

Oliver was delighted, and wanted to throw out more guests. He took the square root of $4$ and changed only the number.

> Let $\tfrac pq$ be in lowest terms with the square $4$. Then $p^2=4q^2$, so $p^2$ is even, so $p$ is even, and $p=2k$. Then $4k^2=4q^2$, so $q^2=k^2$. So $q$ is even too. Impossible! So the square root of $4$ is not a fraction.

Before you go on, look for the plank that lies on nothing. Something must be wrong, because $\tfrac21$ is a fraction, and its square is $4$.

The first lines hold. In step 4 we had $q^2=2k^2$ before, and the $2$ in it made $q^2$ even. Now there is $q^2=k^2$, and this says only that $q$ and $k$ are equal. Nobody can see from it that $q$ is even. The line "so $q$ is even too" has been copied, and it has nothing under it. For $\tfrac21$ the number $q$ is $1$, as odd as a number can be. A proof is worth more if one knows where it would stop for another number.

![Figure 5. The same steps for 2 and for 4, to be read from the bottom to the top. For 4 one plank has nothing to lie on.](figs/05-en.svg)

## When one sets the chair

The guest's way is good when the goal says that something does *not* exist, or never happens, or does not come to an end. There is nothing in such a goal that one can build. But as soon as one lets the opposite in, one has something to calculate with.

In 3.3 one starts with "not Q" alone and has to arrive at "not P". Here one takes P and "not Q" together, and *any* contradiction will do. One has more to use, but one does not know beforehand where the contradiction will come.

One warning was painted on the back of the chair. If the guest never says a word, he was not needed. Here is such a proof. "Let $n$ be odd, and suppose that $n+1$ is not even. Since $n=2k+1$, we get $n+1=2(k+1)$, and this is even. Impossible!" The guest was "$n+1$ is not even", and nobody has used him. Take away the words about him, and there stands a direct proof, shorter and clearer.

And the frame? The corners were still there, and the way between them had a length, whether a fraction fitted or not. Ponver laid a long beam over the frame, made a scratch at each corner, and cut at the scratches. The length is written $\sqrt2$, and it is called **irrational**, which only means that it is not a fraction.

## The road so far

![Figure 6. What the theorem lies on. The guest stands at the bottom, and he is the only thing that can be taken away.](figs/06-en.svg)

The frame did not wobble any more. In the evening they carried the chair back into the house, and Professor Abel wrote the visit into his guest book:

::: {.verse}
**The Polite Guest**

| We let him in. We said, "Sit down.
| You must have walked through half the town.
| Now tell us, sir, of top and base."
| He did so with an honest face.
| "My top is even." "Thank you. Next?"
| "My base is, too." He looked perplexed.
| "And are you cancelled?" "To the last."
| He heard himself, and left us fast.
:::

The next piece of the bridge was to be laid with $n$ rows, and in each row there was to be one plank more than there are rows. The planks come in bundles of two. Ponver did not say how large $n$ is, because he had forgotten to ask. If $n$ is even, Alice knew what to do. If $n$ is odd, Oliver knew what to do. But neither of them knew which of the two it was. Can one build when one does not know which road one is on?

## The mathematical secret

> **Proof by contradiction.** To prove a statement S, assume "not S". Go on with allowed steps until a contradiction stands there, that is, a statement together with its negation. Then "not S" is false, and S is true.
>
> **Theorem.** There is no rational number $r$ with $r^2=2$. In other words, $\sqrt2$ is irrational.

How to read it: a **rational** number is a fraction $\tfrac pq$ of integers, with $q\neq0$. A negative fraction has the same square as the positive one, and $0$ has the square $0$, so it was enough to invite positive guests. The proof used "if $n^2$ is even, then $n$ is even" twice, once for $p$ and once for $q$.

One thing comes from Chapter 1: a statement is true or false, and never both. So when "not S" is false, S must be true.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Proof by contradiction | A guest who is asked politely | To show that something does not exist |
| Why it is honest | True things below, only true things above | To know that the guest was false |
| Never both even and odd | The small guest with $\tfrac12$ | To get from "odd" to "not even" |
| Lowest terms | A guest who cannot be cancelled any more | To know that $p$ and $q$ are not both even |
| Irrational number | A scratch where no fraction fits | To name a length that is not a fraction |
| The test with 4 | A plank that lies on nothing | To see which line does the work |

## Think about it

1. The fraction $\tfrac{99}{70}$ comes in and says that its square is $2$. At which of the six steps does it have to leave?
2. Show that there is no smallest positive fraction. Let one in and see what happens.
3. Could $1+\sqrt2$ be a fraction?

::: {.answers}
**Answers.** 1. At step 2. There $p^2=2q^2$ is claimed, but $9801$ is not $9800$. It lied at the door. 2. Suppose that $r$ is the smallest one. Then $\tfrac r2$ is a positive fraction too, and it is smaller than $r$. This is a contradiction. 3. No. Suppose that $1+\sqrt2=\tfrac pq$. Then $\sqrt2=\tfrac pq-1=\tfrac{p-q}q$ is a fraction as well, and we have just seen that it is not.
:::

## History notes

**The diagonal in clay.** At Yale University there is a small clay tablet from Babylonia with the number YBC 7289. It is about $8$ centimetres wide, and it was written between about 1800 and 1600 BC. On it is a square with its two diagonals. The side is marked $30$. Along the diagonal stands $1;24,51,10$ in the Babylonian way of counting in sixties, and that is about $1.41421296$. The true value begins $1.41421356$. It is much nearer than each of Oliver's tries, and it is still a fraction.

*Source: Bill Casselman, "YBC 7289", University of British Columbia.*

**Who was drowned, and for what?** People like to tell that Hippasus, a follower of Pythagoras, was drowned because he gave away that some lengths are not fractions. The old texts say less than that. In Iamblichus, Hippasus dies at sea because he made public how to put a dodecahedron into a ball. The person who gave away the irrational is not named there. In one version he was sent away, and a tomb was built for him as if he were dead. In another one he drowned. The two tales have grown together since.

*Source: "Pythagoreanism", Stanford Encyclopedia of Philosophy.*
