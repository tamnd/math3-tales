---
title: Pegs on a Hoop
form: 2
quote: "I have been all over this hoop, and I am not finished."
by: "A piece of string"
---

Under the hoop lay a heap of chalk, and each piece was worn down to the length of a fingernail. Many people had counted here before. The hoop was made of wood, as tall as a door, and a round white board was fixed behind it. Ten pegs stood on its rim. The host of the arcade had just pulled the last string tight, and now he had lost his hat behind the board and was looking for it with a long arm. On the card beside the hoop stood this:

*Ten pegs stand on the rim. A straight string runs from each peg to each other peg. Inside the hoop no three strings go through the same point. Into how many parts do the strings cut the board?*

Every part counts, also the thin ones between an outer string and the wood. At the pegs themselves many strings come together, and that is allowed.

![Figure 1. The hoop with its ten pegs and all its strings.](figs/01-en.svg)

If you want to try it, draw round a plate, put ten dots on the line and take a ruler. Then count the parts twice. Do you get the same number both times?

## Red chalk and blue chalk

Older answers hung under the card: 249, 251, 254, 260. All of them had been counted, and each was written in a very sure hand.

Oliver wanted to count better. He wrote a small number in each part, first in red. At 83 he found that he had two parts with the number 57. He wiped the board clean and began again in blue, along the rim first and then inwards. This time he got to the end, and it was 252. Alice counted after him and got 255. Professor Abel remarked that a number which comes out differently each time has not been counted yet.

The way is right, but it is too long. There are far too many parts, some of them are as thin as a hair, and nobody can see whether the result is wrong. Oliver pinned his 252 beside the others and wrote the reason on it.

Alice looked at the card once more. Ten pegs were asked. But nothing on the card said that you have to *begin* with ten. She let all the strings down and pulled out nine pegs.

## Fewer pegs

With one peg there is no string, and the board is in one piece. With two pegs there is one string and there are two parts. It felt silly to write this down, but she wrote it down. Then came three pegs, four, and five. Each time she counted once and Oliver counted once, and only after that did they tell each other the number.

![Figure 2. One, two, three, four and five pegs. You can count the parts yourself.](figs/02-en.svg)

| Pegs | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Parts | 1 | 2 | 4 | 8 | 16 |

A problem with a smaller number in it, but with the same rules, is called a **small case**. Several small cases in a row make a table. We write $R(5)=16$ for "with five pegs there are sixteen parts", and $R(10)$ is the number that the card wants.

Nobody needs to look at this table for long. Each number is twice the one before, as if each new peg cut every old part in two. So six pegs should give $32$, and then it goes on with $64$, $128$, $256$, and for ten pegs $512$.

Five cases agreed. Oliver was so sure of the sixth that he wrote $32$ under it in ink. Alice had nothing against the number. But she put the sixth peg in and pulled the strings tight, because a guess must be tried on a case that was not used for making it. Before you read on, draw six pegs yourself, with no three strings through one point, and count.

## Thirty-one

![Figure 3. Six pegs. Each part has its number.](figs/03-en.svg)

It was $31$. Oliver counted again, in the other colour, and it was $31$ again. He looked on the floor under the board. He felt in his pockets. He took off a shoe and turned it over, and three grains of sand fell out, but no part of a hoop. Then he moved the pegs to other places and counted once more, and it was still $31$.

::: {.verse}
**The Search for Thirty-Two**

| He counted once, he counted twice,
|     With chalk in red and blue.
| He turned the board, he asked advice,
|     He looked inside his shoe.
|
| The pegs stood still, the strings were tight,
|     And nothing was undone.
| He held the chalk against the light
|     And still had thirty-one.
:::

A lady at the next hoop had placed her six pegs at equal distances, because that looked better. She had $30$. So the number depends on the places of the pegs after all? Abel put his finger on the middle of her board. Three of her long strings went through one point there. When she moved one peg a little to the side, the three strings came apart, and a small triangle opened between them. That was her missing part.

![Figure 4. On the left the six pegs are at equal distances, and three strings meet in the middle. On the right one peg has moved, and a small part has opened.](figs/04-en.svg)

So that is what the odd sentence on the card is for. With three strings through one point the number is a different one. Without them it had been $31$ each time, wherever Oliver had put the pegs. But would it always be so? Nobody at the hoop could say why.

The $32$ in ink stayed on the wall, with a note: "Right five times, then wrong. I never knew why it should double." This note is worth more than it seems to be. Any number of cases can agree with a guess, and the next one may not. What was missing was a reason.

## Two more columns

A table with two rows had told them too little. So Alice drew it again and wrote down everything else that you can count on these hoops: how many strings there are, and how many places where two strings cross inside.

| Pegs | Strings | Crossings | Parts |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 |
| 2 | 1 | 0 | 2 |
| 3 | 3 | 0 | 4 |
| 4 | 6 | 1 | 8 |
| 5 | 10 | 5 | 16 |
| 6 | 15 | 15 | 31 |

Look for a moment at the last row, and then at the row above. $15+15+1=31$, and $10+5+1=16$. It is so in each row: the parts are the strings, the crossings, and one more.

That is a second guess, and the first one had looked just as good. This time they asked at once: why?

Take the empty board. It is one part. Now pull the strings one after the other. A new string runs from peg to peg and crosses some old strings on its way, let us say three. These three crossings divide the new string into four pieces. Each piece goes straight through one part and makes two of it. So four parts are added: one for the string itself, and one for each crossing on it.

![Figure 5. The new string crosses three old ones. It goes through four parts, and each of them becomes two.](figs/05-en.svg)

It works in the same way with any number in the place of three. Here the sentence on the card is needed again: if the new string went through an old crossing, it would meet two strings at once and would open only one part there. Each crossing is counted once, at the moment when the second of its two strings is pulled. So when all strings are up, each string and each crossing has added exactly one part. That is the reason, and it does not care how many pegs there are.

::: {.verse}
**How to Count without Counting**

| The empty board is one. We start
| With nothing but this single part.
| Each string that we pull straight and tight
| Cuts one part into left and right.
| And where two strings have crossed their ways,
| One more is added, and it stays.
| So count the strings, the crossings too,
| Add one, and all the work is through.
:::

## And now ten pegs

Ten pegs went back into the hoop. Nobody took any chalk.

*The strings.* Each of the ten pegs has nine strings. In this way each string is counted at both of its ends, so there are $10\cdot9:2=45$.

*The crossings.* To count them on the board would be as bad as before. But what does a crossing consist of? Two strings, and these have four ends, on four different pegs. Now choose any four pegs and ask the other way round. You can tie them together as two strings in three ways. In two of these ways the strings lie side by side. In the third way each string joins two pegs that are opposite, and the strings cross. So each choice of four pegs gives one crossing and no more. Can two different choices give the same one? Then at least three strings would go through this point, and the card does not allow that. So there are exactly as many crossings as choices of four pegs.

![Figure 6. The same four pegs, tied in pairs in three ways. Only one of them has a crossing.](figs/06-en.svg)

So how many ways are there to choose four pegs out of ten? For the first there are $10$ pegs, for the second $9$, then $8$ and $7$. But the order does not matter, and the same four pegs can be taken in $4\cdot3\cdot2\cdot1=24$ orders. That makes

$$\frac{10\cdot9\cdot8\cdot7}{24}=210 .$$

For six pegs the same sum gives $6\cdot5\cdot4\cdot3:24=15$, as in the table. And so the card is solved:

$$R(10)=1+45+210=256 .$$

None of the old answers on the wall was right, and $251$, $252$, $254$ and $255$ had been close. Talbrisk, who had his hat on again and two cobwebs on it, chalked a tick beside the hoop.

## When a table helps

Look for a number on the card, a ten or a hundred, and ask the same question with a two. If it still makes sense, make the number small, count carefully, and write down more than you were asked for. With six pegs one part was missing from the $32$, and this, with the two new columns, said more about the puzzle than all the counting with ten pegs.

A table gives you a guess and no reason. If you look for the reason and find none, you still have only a guess, and you should say so.

## The road so far

![Figure 7. From a number that was too large to a reason.](figs/07-en.svg)

At the far side of the street a bell was ringing. Ten children were sitting on a ring of stools, and a boy with an ice cream told everybody who would listen that only one of them could stay, and that he knew beforehand which one. He had a table, and the pattern in it had never been wrong. But if a pattern goes on being right, how do you find out that it always will be?

## The mathematical secret

> **Small cases:** if a problem has a large number in it, solve it first for $1$, $2$, $3$ and so on, with the same rules. Count each case twice, and write the answers in a table. A pattern in the table is a **guess**. Try it on a case that you did not use, and look for a reason.
>
> **The hoop:** let $n$ pegs stand on a hoop, with a straight string between any two of them, and no three strings through one point inside. Then
>
> $$\text{parts}=1+\text{strings}+\text{crossings}.$$
>
> **In numbers:** there are $\dfrac{n(n-1)}{2}$ strings and $\dfrac{n(n-1)(n-2)(n-3)}{24}$ crossings. For $n=1,\dots,7$ this gives $1, 2, 4, 8, 16, 31, 57$ parts, and for $n=10$ it gives $256$.

In the second fraction, read $n$ as the choices for the first peg, $n-1$ as the choices for the second, and so on. The $24$ is the number of orders of four pegs. With fewer than four pegs one of the factors is $0$, and so there is no crossing, as it must be.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A small case | Nine pegs pulled out | See the whole puzzle with your own eyes |
| A table | 1, 2, 4, 8, 16 | Find a guess |
| A new case as a test | 32 in ink and 31 on the board | Notice early that a guess is wrong |
| More columns | Strings and crossings | See what the number is made of |
| The reason | The new string through four parts | Make sure of all cases, also the large ones |
| A condition on the card | Three strings through the middle, 30 parts | Ask what the odd sentence is for |

## Think about it

1. How many parts are there with seven pegs? Find it without drawing, and then count on a large sheet whether Alice's rule is right.
2. The sixth peg brings five new strings with it. How many crossings lie on these five strings together? Check with them why the number of parts goes from $16$ to $31$.
3. If you make the strings longer, some of them also cross outside the hoop. Does this change the number of parts inside?

::: {.answers}
**Answers.** 1. There are $7\cdot6:2=21$ strings and $7\cdot6\cdot5\cdot4:24=35$ crossings, so $1+21+35=57$ parts. 2. There were $5$ crossings before and there are $15$ now, so ten lie on the new strings. Five strings and ten crossings add $15$ parts, and $16+15=31$. 3. No. Only the crossings inside cut a string into pieces that go through parts of the board.
:::

## History notes

**Forty times right.** In the eighteenth century Leonhard Euler looked at the rule "a number times itself, minus the number, plus $41$". For $1$ it gives $41$, for $2$ it gives $43$, for $3$ it gives $47$, and all these are prime numbers: nothing but $1$ and the number itself divides them. It stays so up to $40$, which is forty different prime numbers one after the other. But for $41$ you get $41\cdot41-41+41=41\cdot41$, and this is no prime number. Here the small cases are right forty times before the first one fails.

*Source: [MathWorld, Prime-Generating Polynomial](https://mathworld.wolfram.com/Prime-GeneratingPolynomial.html); the case 41 is our own sum.*

**A list with a warning.** There is a large collection of sequences of numbers, the On-Line Encyclopedia of Integer Sequences. The parts of our hoop are in it under the number A000127. A remark there points out how misleading the beginning is: for six points the number is one less than $2^5$, and for ten points it is exactly $2^8$. So the doubled numbers come back once more, as if nothing had happened.

*Source: [OEIS, A000127](https://oeis.org/A000127).*
