---
title: Will the Shelf Be Long Enough?
form: 2
quote: "I rolled the first volume in. My cat brought numbers sixty to ninety."
by: "The postman, sitting down"
---

It took the postman and three helpers to roll the first volume of the encyclopedia into the last hall, because it was a metre thick. It went from "a" to "aardvark". Talbrisk had ordered it for the arcade, and he had chosen this one among many because the seller had promised him that it would never end. From now on the postman was to bring another volume each week, and he looked at the calendar as if it had done something to him. On the wall hung a shelf of two metres, and under it a card.

*The first volume is 1 metre thick, the second a quarter of a metre, the third a ninth, and volume number n is 1/n² metre thick. They stand side by side on a shelf of 2 metres. There is no last volume. Will one come some day for which there is no room?*

![Figure 1. The shelf of two metres, and the first four volumes. The postman will need four weeks for them.](figs/01-en.svg)

Make a shelf of paper, 20 centimetres long, and cut strips for it. The first is 10 centimetres wide, and then come $2.5$, $1.1$, $0.6$ and $0.4$. Lay them side by side. How many do you need until you dare to say what will happen?

## So far they fit

Oliver added up the volumes. Since $1+\tfrac14=1.25$ and $1.25+\tfrac19\approx1.361$, he had his first three columns at once, and then he went on for a good while.

| Volumes | 1 | 2 | 3 | 4 | 5 | 10 | 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Metres used | 1 | 1.25 | 1.361 | 1.424 | 1.464 | 1.550 | 1.635 |
| Metres free | 1 | 0.75 | 0.639 | 0.576 | 0.536 | 0.450 | 0.365 |

After a hundred volumes more than a third of a metre is free. And each new volume is thinner than the one before it. So they will always fit, he said, for there is less and less to put in.

Abel went to the other wall and came back with a cheaper encyclopedia. Its volumes are $1$, $\tfrac12$, $\tfrac13$ and $\tfrac14$ of a metre thick, and so on. Each of them is thinner than the one before it, too. He set them on the shelf. Three volumes needed $1.833$ metres. The fourth stuck out by eight centimetres and fell on his foot.

![Figure 2. Above the encyclopedia of Talbrisk with five volumes. Below the cheaper one, whose fourth volume goes beyond the end of the shelf.](figs/02-en.svg)

So Oliver had given a reason that is true of both encyclopedias, and one of them does not fit. Then it cannot be the reason why the other one does. He pinned it to the wall with exactly these words.

## A hair is free

With the children on the stools a claim had been handed on from one case to the next. This is **induction**, and it ought to work for books, which are more patient than children. The claim is what the card wants to know: *after each volume something is still free.*

After the first volume this is right, because a metre is free. Now the step. Some volume has just been put in its place, and something is free behind it. Will the next one fit in there, with something left over?

Well, how much is it? The claim says "something". That can be a metre, and it can be the width of a hair. The next volume is thin, but nobody has said that it is thinner than a hair. So the step fails. It does not fail because the claim is false. The claim knows too little about the shelf to be of any help with the next volume.

## Alice claims more

If the word "something" is too little, you have to say how much. Alice first tried one fixed measure: *at least a third of a metre is free.* The table gives no reason against it. But the step breaks again. If just a third is free, the next volume takes some of it, and less than a third is left. A claim that never gives anything away cannot pay for the next volume.

So she needed measures that get smaller. She looked along the last line of the table: $1$, $0.75$, $0.639$, $0.576$, $0.536$. None of these numbers may be less than what she claims, and she tried the simplest row that she could think of: $1$, $\tfrac12$, $\tfrac13$, $\tfrac14$, $\tfrac15$.

*After volume number $n$ at least $1/n$ metre is free.*

![Figure 3. The blue dots show how much is free after each volume. The orange dots show how much Alice claims.](figs/03-en.svg)

This is more than the card asks. Somebody who cannot prove the small claim now sets out to prove a larger one! It sounds like a person who cannot lift a chair and therefore asks for the piano. But look at what happens to the step.

Four volumes stand on the shelf. The claim says that at least $\tfrac14$ of a metre is free, which is $25$ centimetres. After the fifth volume at least $\tfrac15$ must be free, which is $20$ centimetres. So the fifth volume may take $5$ centimetres. It is $\tfrac1{25}$ of a metre thick, and that is $4$ centimetres. It fits, and there is even some air.

![Figure 4. The end of the shelf behind volume 4. By the claim 25 centimetres are free, 20 must stay free, and so the fifth volume has 5.](figs/04-en.svg)

Now the same for every volume. Behind volume $n$ at least $1/n$ is free, and behind the next one it must be $1/(n+1)$. So the next volume may take

$$\frac1n-\frac1{n+1}=\frac{(n+1)-n}{n(n+1)}=\frac1{n(n+1)} .$$

And how much does it take?

$$\frac1{(n+1)^2}=\frac1{(n+1)(n+1)} .$$

Below the line stands $n(n+1)$ in the first and $(n+1)(n+1)$ in the second. The second product is larger, and so the second fraction is smaller. The volume takes less than it may.

| Volume | 2 | 3 | 4 | 5 | 10 |
|---|---:|---:|---:|---:|---:|
| It may take (cm) | 50 | 16.7 | 8.3 | 5 | 1.11 |
| It takes (cm) | 25 | 11.1 | 6.3 | 4 | 1 |

After the first volume the claim is right, since one metre is free. From each volume it goes on to the next. So behind volume $n$ there is always at least $1/n$ metre, and that is never nothing. The postman may come as often as he likes.

::: {.verse}
**How Much, Please?**

| "There is some room," I told the book.
|     "How much?" it asked. "A hair?"
| I had not known, and so I took
|     My rule and measured there.
|
| "One fourth is free, and when you stand,
|     One fifth must still be free."
| It needed less than I had planned
|     And left some room for tea.
:::

You can see all this on the shelf itself. Alice measured from the right end, and made chalk marks at $1$, $\tfrac12$, $\tfrac13$, $\tfrac14$ of a metre from there, and so on. Between two neighbouring marks there is a room for one volume, and the first room goes from the left end to the first mark. The first volume fills its room exactly, and every other one is thinner than its room. However many marks she makes, none of them comes to the right end. So there is a place for every volume, although there is no last one, and if you push them together they need even less.

![Figure 5. The chalk marks divide the shelf into rooms. Under a mark stands how far it is from the right end, in metres. Only the first volume fills its room. The last ones are too thin for a number.](figs/05-en.svg)

## Why more can be easier

In an induction step you have to show the claim for the next case, but you may *use* it for the case before. If you claim more, you have more to show, and you also have more to use. Alice could not subtract a book from "something". From "a quarter of a metre" she could.

So when a step fails, ask what you would have needed to know, and put that into the claim. This is called **strengthening the claim**. A second way is to say the claim for more things than you were asked about. We did it with the hoop in Section 1.2, without giving it a name.

| What you are asked | What you claim | Why the step then works |
|---|---|---|
| There is always something free on the shelf | At least $1/n$ metre is free | You can compare it with the next volume |
| How many parts do all strings between ten pegs give? | Any strings, no three through one point, give one part, plus one for each string and each crossing | You can add a single string, and the half-finished hoop is a case too |

If all examples are fine and the step still breaks, try to say what is missing in the claim: how much, how many, where.

But you can claim too much. Talbrisk, who wanted to save wood, asked for a shelf of a metre and a half. This too is a larger claim, because books that fit on the shorter shelf also fit on the longer one. Six volumes need $1.491$ metres and fit. Then $9$ millimetres are free, and the seventh volume is $20$ millimetres thick. So a larger claim has to be tried on the first few cases before you give an afternoon to it. And for the cheaper encyclopedia no claim of this kind helps, because there the small claim is false already.

Volume 100 was delivered later in a letter. It is a tenth of a millimetre thick, so it has one sheet, and on it stands: "See volume 1."

## The road so far

![Figure 6. From "something is free" to a claim that carries the next step.](figs/06-en.svg)

Beside the shelf hung a board with answers that visitors had handed in. Two of the cards were about the same puzzle, and both named the same numbers, and the numbers were right. One card had a large tick. The other was in Oliver's handwriting and had none. What can be missing from a right answer?

## The mathematical secret

> **The claim:** if the volumes are $1,\tfrac1{2^2},\tfrac1{3^2},\dots,\tfrac1{n^2}$ metres thick, then
> $$1+\frac1{2^2}+\frac1{3^2}+\dots+\frac1{n^2}\le2-\frac1n .$$
> So the sum is less than $2$ for each $n$.
>
> **Base case:** for $n=1$ both sides are $1$.
>
> **Step:** the next volume takes less than the bound gives it, because
> $$\frac1{(n+1)^2}<\frac1{n(n+1)}=\frac1n-\frac1{n+1} .$$
>
> **Strengthening the claim:** if the induction step fails because the claim says too little, prove a claim that says more. Try it on small cases first.

Read $2-\tfrac1n$ as "the whole shelf without the piece that must stay free". The dots stand for the volumes in between. The sign $\le$ allows both sides to be equal, which happens here only after the first volume.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Thinner is no reason | The fourth cheap volume on Abel's foot | Test a reason on a case where the claim is false |
| The step knows too little | "Something" can be a hair | See why an induction does not work |
| Claim more | At least $1/n$ metre behind volume $n$ | Have more in hand for the next step |
| May take, takes | Five centimetres of room, a book of four | Check the step by one comparison |
| A claim for more things | Any strings on the hoop | Be able to add one thing at a time |
| Too much | The shelf of a metre and a half | Try the larger claim on the first cases |

## Think about it

1. Nine volumes stand on the shelf. According to Alice's claim, how many millimetres may the tenth take, and how many does it take?
2. Is a shelf of $1.75$ metres long enough? Try the claim "at least $1/n$ metre is free", but begin with the second volume.
3. A third encyclopedia has volumes of $\tfrac12$, $\tfrac14$, $\tfrac18$, $\tfrac1{16}$ metre and so on, each half as thick as the one before. The shelf is one metre long. What claim works here?

::: {.answers}
**Answers.** 1. It may take $\tfrac19-\tfrac1{10}=\tfrac1{90}$ of a metre, about $11.1$ millimetres. It takes $\tfrac1{100}$, which is $10$ millimetres. 2. Yes. After two volumes $1.75-1.25=0.5$ metres are free, and this is exactly $\tfrac12$. The step is the same as before, because it does not ask how long the shelf is. After the first volume only $0.75$ metres are free, so the claim would be false there, and you have to begin with the second. 3. After each volume exactly as much is free as this volume is thick. After the first it is $\tfrac12$. The next volume takes half of what is free and leaves the other half, which is as much as it is thick itself. So there is always something free.
:::

## History notes

**The sum that waited for Euler.** How much room does the whole encyclopedia need? Jacob Bernoulli could show that the sum $1+\tfrac14+\tfrac19+\dots$ comes to a limit, and that this limit is less than $2$. But he could not say which number it is, and others tried without success. In 1735 Leonhard Euler found it: $\pi^2/6$, which is about $1.645$. So the number of the circle, of all numbers, says how long a shelf has to be. On ours about $35$ centimetres will stay free for ever.

*Source: [MacTutor, Jacob Bernoulli](https://mathshistory.st-andrews.ac.uk/Biographies/Bernoulli_Jacob/) and [MacTutor, Leonhard Euler](https://mathshistory.st-andrews.ac.uk/Biographies/Euler/); the last sentence is our own sum.*

**The cheaper encyclopedia.** The sum $1+\tfrac12+\tfrac13+\tfrac14+\dots$ is called the harmonic series. It grows beyond every number, although each piece is smaller than the one before. So there is no shelf on which the cheaper encyclopedia fits, not even one from here to the Moon. Jacob Bernoulli gave a proof of this and thought that it was new. Pietro Mengoli had already proved it forty years earlier.

*Source: [MacTutor, Jacob Bernoulli](https://mathshistory.st-andrews.ac.uk/Biographies/Bernoulli_Jacob/).*
