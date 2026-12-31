---
title: The Tin for Wrong Guesses
form: 2
quote: "Wrong guesses are emptied on Fridays. Please do not lean on the lid."
by: "Label on the tin in the hall of Bodmur's hotel"
---

On the long table in the hall lie two coins, a die, a needle and a roll of paper. The tin beside them is for wrong guesses. Bodmur emptied it this morning, and he expects it to be full by the evening. He does not mean this unkindly. In his opinion a guess that nobody wrote down has helped nobody.

So the rule of this table is short: first write how sure you are, then try it. The answers stand at the end of the page, after the puzzles. They come in two parts, first those of the laboratory and then those of the puzzles, so you can read the one without the other.

## The laboratory

### 1. Six slips of paper

Bodmur has written six events on six slips. The coins and the die are fair, no throw listens to another one, and the cut falls just as easily in one place of the paper as in any other.

1. You throw both coins. *At least one shows heads.*
2. You cut a strip off the roll, close your eyes, and cut the strip in two. *One piece is at least three times as long as the other.*
3. You throw the die six times. *There is a six among the throws.*
4. You throw both coins together, again and again, until at least one shows heads. *This happens in an even round*, so in the second, the fourth, the sixth and so on.
5. You throw the die four times. *Some number comes more than once.*
6. You throw the die for ever. *A six never comes.*

::: {.play #wrong-tin}
![](figs/01-en.svg)

**How sure are you of each slip?** Give it a chance from $0$ to $1$ before you look. If you are more than $0.1$ away from the truth, the slip goes into the tin.

On paper it goes like this. Write the numbers $1$ to $6$ under each other, and your guess beside each. Then throw. Do slips $1$, $3$, $4$ and $5$ twenty times each and count how often the event happened. For slip $2$ twenty strips of old newspaper are enough. Slip $6$ takes too long, so think about it instead. Only then read the answers, and count the slips in your tin.
:::

Twenty throws do not settle a chance. If your count and your guess disagree a little, neither of them needs to be wrong. A thousand throws are better. In the web book a button on this page makes them for you, and on paper you find a thousand in the answers.

### 2. Two glasses that share one

This one needs only the kitchen: four equal glasses with straight sides, water and a ruler. Fill the first glass $12$ centimetres high. The second is the helper and stays empty. The other two are called *left* and *right*.

Pour from the first glass into the helper until both stand equally high. So exactly half of the water has left. Empty the helper into the left glass. Now halve what remains in the first glass in the same way, and empty the helper into the right glass. Then left again, then right again, and so on. The last pours are only a few millimetres high, and nobody halves them well by eye. Do them as well as you can, or go on with a pencil.

![Figure 1. The first glass and the helper stand equally high. Then the helper is emptied into the left glass, and after the second pour into the right one.](figs/02-en.svg)

Write three guesses. How much water is left in the first glass after six pours? How high would the water stand on the left and on the right if one never had to stop? And here is the third, for which no water is needed. Somebody wants to share the $12$ centimetres among endlessly many glasses, and each is to get the same. How much is that?

### 3. The needle on the paper

Roll out the paper and draw straight lines across it, all at the same distance. The distance should be exactly the length of the needle. Now hold the needle as high as your shoulder, turn it between your fingers without looking, and let it fall. Does it touch a line?

![Figure 2. The needle is as long as the lines are apart. One lies across a line, and one lies free.](figs/03-en.svg)

First write how often it will touch in a hundred throws. Then throw a hundred times, or ask four friends to throw twenty-five times each. After that throw it ten times in another way: hold it just above the paper, square across the lines, and let it drop without turning. Then ten times just above the paper *along* the lines. What will change?

## Puzzles

The first three are quick. For the last two one may sit down on the coal box.

1. Two dice are thrown. Which is more likely, that the sum of the two numbers is even or that their product is even?
2. A guest writes on his form: *fog* $0.7$, *the train is late* $0.6$, *both together* $0.2$. The customs officer sends him back. What is wrong?
3. Can a cabinet that keeps the three rules of the cabinet have exactly six drawers?
4. How many of the numbers from $1$ to $100$ are neither a square nor a cube?
5. Alice and Oliver throw one die in turn, and Alice begins. Whoever throws the first six is allowed to stop drying plates. How likely is it that this is Alice?
6. A board of keys carries the weight $\frac{c}{n(n+1)(n+2)}$ on key $n$. Which $c$ makes this one pound? Hint: work out $\frac1{n(n+1)}-\frac1{(n+1)(n+2)}$.
7. Alice and Oliver each come to the kitchen at some moment between eight and nine. All moments are alike, and neither of them knows when the other comes. Each waits for a quarter of an hour, or until nine if that is sooner. How likely is it that they meet? Hint: draw a square, with the moment of Alice to the right and the moment of Oliver upwards.
8. The judge has an endless list of events, and each of them has the chance $1$. Which chance has the event that all of them happen? Oliver has more than a list: for every moment between eight and nine he has the event *the kettle does not sing at this moment*. Each has the chance $1$ too. And all of them together?
9. Oliver wants to fill the empty box on the form. In his round corridor one may turn only by $\frac1{1000}$, $\frac2{1000}$ and so on up to $\frac{999}{1000}$, or not at all. Two nails are related if such a turn leads from one to the other. He paints one nail of each family red. If this set has a chance, and turning does not change it, how large is it? Can he choose the red nails so that he can measure it with a ruler?

::: {.answers}
**Answers to the laboratory.**

*Six slips.* The last column is a thousand trials of a computer. Its random numbers start from the number $9$, so anybody can make the same ones again. How far may such a count be off? The computer counted slip $2$ a thousand times, each time with a thousand trials. In $95$ of $100$ repetitions the count lay between $469$ and $531$. So $30$ away from the $500$ is nothing strange.

| Slip | Chance | Reason | In 1000 trials |
|---|---|---|---:|
| 1 | 3/4 | Only one of the four cells, tails and tails, has no head | 747 |
| 2 | 1/2 | Take a strip of 12. A cut at 3 leaves 3 and 9, and a cut at 9 as well. So it must lie in the first or in the last quarter | 516 |
| 3 | 0.665 | No six has the chance $\left(\frac56\right)^6\approx0.335$ | 658 |
| 4 | 1/5 | Rounds 1 and 2 weigh as 4 to 1, and so do rounds 3 and 4, and every later pair | 213 |
| 5 | 0.722 | All four different: $\frac{6\cdot5\cdot4\cdot3}{1296}=\frac5{18}$, and the rest is $\frac{13}{18}$ | 735 |
| 6 | 0 | It is at most $\left(\frac56\right)^n$ for every $n$, and that runs to $0$ | none was thrown for ever |

*Two glasses.* The pours are $6$, $3$, $1.5$, $0.75$, $0.375$ and $0.1875$ centimetres. After the sixth pour $0.1875$ centimetres are left in the first glass, about two millimetres. Each pour to the left is twice as high as the pour to the right that follows it. So in the end the left glass has twice as much as the right one, and together they have all $12$. That makes $8$ and $4$ centimetres. It is the porter's coin made of water: an odd throw $\frac23$, an even throw $\frac13$. The endless fair sharing fails. If each glass gets some water, however little, the $12$ centimetres are used up after finitely many glasses. If each gets nothing, the water stays where it is.

*The needle.* In the formula of the needle its length and the width of the planks are equal now, so the chance is $\frac2\pi\approx0.637$. A computer threw a hundred times, and repeated this a thousand times, again starting from the number $9$. In $95$ of $100$ repetitions there were between $54$ and $73$ touches. If you are far outside, look at your way of throwing. A needle that falls square across the lines without turning touches a line each time, and along the lines it almost never does. The formula holds only for a needle whose direction and place are both uniform.
:::

::: {.answers}
**Answers to the puzzles.**

1. The product. It is odd only if both numbers are odd, and these are $9$ of $36$ cells. So it is even with the chance $\frac34$. The sum is even in $18$ of $36$ cells, which is $\frac12$.
2. *Fog or a late train* would have the chance $0.7+0.6-0.2=1.1$, and no chance is larger than $1$.
3. No. First an example. For a die there is a cabinet with the four drawers *nothing*, *even*, *odd* and *everything*. The smallest drawer that contains the $2$ is *even*, and the smallest that contains the $3$ is *odd*. All four drawers are put together from these two pieces, with each piece in or out, and $2\cdot2=4$. It is the same in every cabinet with finitely many drawers. Around each outcome there is a smallest drawer: it is what all the drawers with this outcome have in common. Two such smallest drawers are equal or disjoint, for otherwise one could cut a still smaller one out of one of them. With $3$ pieces there are $2\cdot2\cdot2=8$ drawers, and with $k$ pieces $2^k$. Six is not such a number.
4. There are $10$ squares and $4$ cubes, and $1$ and $64$ are both. So $10+4-2=12$ numbers fall away, and $88$ remain.
5. Alice has the first six at once with the chance $\frac16=\frac6{36}$. Oliver has it in his first throw if she misses and he does not, and this has the chance $\frac56\cdot\frac16=\frac5{36}$. So the first two throws share their weight as $6$ to $5$, and each later pair does the same. A six comes almost surely at some time. So Alice has $\frac6{11}$.
6. The hint gives $\frac2{n(n+1)(n+2)}$. For $n=1,2,3$ the differences are $\frac12-\frac16$, $\frac16-\frac1{12}$ and $\frac1{12}-\frac1{20}$. If one adds them, the $\frac16$ and the $\frac1{12}$ cancel, and $\frac12-\frac1{20}$ is left. After $n$ differences it is $\frac12-\frac1{(n+1)(n+2)}$, and what is taken away runs to $0$. So the sum of all $\frac2{n(n+1)(n+2)}$ is $\frac12$, and with $4$ on top it is $1$. This gives $c=4$.
7. $\frac7{16}$. They miss each other if one comes more than a quarter of an hour after the other. In the square these are two triangles in opposite corners, each with two sides of $\frac34$. Together they make a square with the area $\frac9{16}$, and $1-\frac9{16}=\frac7{16}$.
8. The opposite of *all happen* is *at least one fails*. By the union bound its chance is at most $0+0+0+\cdots=0$, so all of them happen with the chance $1$. For Oliver this reason breaks down, because the moments fit in no list. All his events together would mean that the kettle does not sing at all. This has the chance $0$, for it sings each evening.
9. The $1000$ copies do not overlap and fill the corridor, so the chance must be $\frac1{1000}$. He can take all nails from $0$ up to $\frac1{1000}$, with the first and without the last. This is a stretch of the length $\frac1{1000}$. The box stayed empty in the hotel because one may turn there by *every* fraction, and there are endlessly many.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What can happen? | A list of outcomes $\Omega$, and exactly one of them comes true | If one is missing or stands there twice, no weight is right |
| What may one ask? | Events, the sets in the cabinet $\mathcal F$ | With lengths on the round corridor some sets have no drawer |
| Which numbers are allowed? | None below $0$, all together $1$, and along a list of disjoint events one adds | The rules do not say which numbers are true |
| How does one work with *or*? | Add and take away what they share, or use the union bound | The bound can be larger than $1$, and then it says nothing |
| How does one get to *for ever*? | If events grow or shrink, their chances run to the right number | Without growing or shrinking nothing is promised |
| Where do the weights come from? | A weight on each outcome of a list, or the length of each stretch | *At random* says nothing until one says what is alike |
| What does the chance $0$ mean? | Smaller than $\frac1{10}$, than $\frac1{1000}$ and so on, as for a single moment | It can happen all the same |

![Figure 3. Three ways to spread one pound, and a box for which none of them works.](figs/04-en.svg)

::: {.verse}
**How Sure Are You?**

| *How sure are you?* the paper said.
|     I said: *I have no clue.*
| *Then write down all that lies ahead,*
|     *And I will wait for you.*
|
| *One pound is all that you may share.*
|     *Give every line its part,*
| *And put your reason with it there*
|     *Before you make a start.*
|
| I wrote a third. It was a half.
|     I dropped it in the tin.
| The paper gave a little laugh
|     And asked me to begin.
:::

## The next door

At a quarter to nine the tin was full, and Bodmur emptied it a second time. Oliver put the die on the table, turned the tin over it and shook. Then he let it stand, upside down, with the die somewhere inside.

How sure are you that it shows a six? Everybody at the table could answer that by now. There are six lines on the form, they are all alike, and each has $\frac16$.

The porter came by with his coin. He bent down, lifted the edge of the tin on his side, looked, and put it down again very gently. "I will not say which," he said. "But it is an even one."

Under the tin nothing had moved. The die lay as it had lain before, and Alice still did not know the number. All the same she took the pencil, and then she stopped. Was $\frac16$ still right? If not, which lines may she cross out, and what becomes of their weights?

![Figure 4. The die lies under the tin. Somebody has looked, and he has told only a part.](figs/05-en.svg)

"He has left his glasses upstairs," Bodmur said sadly. "He is right most of the time."

So Alice knew how sure she had been. Then somebody had told her something, and he was somebody who could be mistaken. How sure was she now?
