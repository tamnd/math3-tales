---
title: The Two Jugs
form: 2
quote: "I still measure four litres. I just do not keep them for long."
by: "The can with the hole in it"
---

The mason's mortar has to be mixed with exactly four litres of water. With three it crumbles, and with five it runs away. For this he had a can with marks on its side, and one morning the can had a hole, a small round one, just below the lowest mark. What was left in the yard was a pump, a large tub, and two jugs without any marks. One held $3$ litres and the other $5$.

"Then we take the jug of five and pour a little away," said Oliver.

"How much is a little?" asked the mason, and to that there was no answer.

Can one measure $4$ litres with such jugs? And which other amounts?

![Figure 1. All that is left: a pump, a tub, and jugs of 3 and 5 litres. The can does not count any more.](figs/01-en.svg)

## A jug can say only one thing

A jug without marks knows one amount for certain, and it knows it only when it is full to the brim. So two things are allowed. One can pour a full jug **into the tub**. And one can fill a jug **from the tub** and tip it out on the grass. The first adds $3$ or $5$ litres, and the second takes $3$ or $5$ away. Pouring from one jug into the other is not allowed here, because the balance is easier to keep without it. The history notes tell of two men who did it.

Alice poured in the small jug three times. Then she filled the large one from the tub and tipped it out.

$$3\cdot3-1\cdot5=4$$

![Figure 2. The water in the tub after each step: 3, 6, 9 and then 4 litres.](figs/02-en.svg)

In the end only the balance counts: how many jugs of each kind went in, less those that came out. A number that is made in this way from $a$ and $b$ is called an **integer combination** of $a$ and $b$. It has the form $a\cdot x+b\cdot y$, and $x$ and $y$ are whole numbers. If one of them is negative, more of these jugs came out than went in. So $4$ is an integer combination of $3$ and $5$, with $x=3$ and $y=-1$. One pours in first and takes out afterwards, because a tub cannot owe anybody water.

Alice went on, and wrote down what she got.

| Litres | Jugs of $3$ | Jugs of $5$ |
|---:|---:|---:|
| $1$ | $2$ | $-1$ |
| $2$ | $-1$ | $1$ |
| $3$ | $1$ | $0$ |
| $4$ | $3$ | $-1$ |
| $5$ | $0$ | $1$ |
| $6$ | $2$ | $0$ |
| $7$ | $4$ | $-1$ |
| $8$ | $1$ | $1$ |

She could have stopped after the first line. Two small jugs in and one large jug out leave **one litre**. Whoever can make one litre can make it again, and again, and so each whole number of litres comes about, as far as the tub is large enough. A hundred litres are $200$ small jugs in and $100$ large ones out. There are shorter ways, but we only asked whether it can be done.

![Figure 3. Two small jugs in and one large jug out, again and again. After each round there is one litre more.](figs/03-en.svg)

## Oliver's wet shoes

On the next day the mason took the two jugs with him to the bridge. In the shed there were two others, for $6$ and for $15$ litres. Oliver wanted to have the four litres ready before anybody came back. He poured in and took out, and after each step he wrote down what was in the tub:

$$6,\ 12,\ 18,\ 3,\ 9,\ 24,\ 18,\ 3,\ 9,\ \dots$$

::: {.verse}
**Sixty Pourings**

| A fifteen went in, and a six was poured out.
| Some stayed in the tub, and some wandered about.
| At sixty he stopped, for his shoes were afloat.
| "Not four yet," was all that the wet pencil wrote.
:::

There were sixty numbers on his list, and no $4$. "I haven't found it yet," he said, and he wanted to go on.

Is it only a matter of patience? The list does not answer that. Sixty attempts without a $4$ prove nothing about the sixty-first. But one look at the jugs does. $3$ divides $6$, and $3$ divides $15$. As we saw in 8.2, it then divides each sum and each difference of them, however many of each one takes:

$$6x+15y=3\cdot(2x+5y)$$

So whatever Oliver pours, the number of litres is a multiple of $3$. $4$ is not one. He can empty the pump, and he will never have four litres in the tub. Nobody has to try any longer.

![Figure 4. With jugs of 6 and 15 only the multiples of 3 can come. Oliver's numbers all lie on the large marks.](figs/04-en.svg)

And do all multiples of $3$ come? They do, because $3$ itself comes: two sixes out of one fifteen leave $15-2\cdot6=3$. Repeat this, and you have $6$, $9$, $12$ and so on.

## The smallest amount

With the first jugs the smallest amount was $1$, and everything was a multiple of $1$. With the second it was $3$, and everything was a multiple of $3$. The same happens with any two jugs that hold whole litres.

To see why, let us suppose that somebody is wrong about the smallest amount. He has not seen the first line of the table and says that with $3$ and $5$ it is $2$ litres, because $5-3=2$. Then measure the jug of $5$ with this amount. It goes in twice, and something is left: $5=2\cdot2+1$. But what is left can be made too. One pours in a five and takes the two litres out again two times. To take out two litres means to do the recipe backwards, so that a five comes out and a three goes in.

$$5-2\cdot(5-3)=2\cdot3-5=1$$

So $2$ was not the smallest amount. **What gives it away is the remainder.**

Now for any two jugs. Let $d$ be the smallest amount above $0$ that can be made with them. There is one, by Rule 8 from the board in 8.1, for each full jug is already such an amount. Take any other amount $m$ that can be made, and measure it with $d$. By 8.3 it goes in $q$ times and leaves a remainder $r$ that is smaller than $d$. But the remainder is $m-q\cdot d$. That is: make $m$, and then do the recipe for $d$ backwards, $q$ times. So $r$ can be made as well. If it were above $0$, it would be an amount that can be made and is smaller than the smallest one. There is no such thing. So $r=0$, and $d$ goes into $m$ without a rest.

![Figure 5. On top the jug of 5, measured with 2 litres. Below any amount m, measured with d. The orange remainder can be made too, and it is smaller.](figs/05-en.svg)

**The smallest amount divides every amount that can be made.** In particular it divides the two jugs themselves, for a full jug is an amount as well. So $d$ is a common divisor of the two jugs. Could there be a larger one? Each number that divides both jugs divides each combination of them, and so it divides $d$. Then it is not larger than $d$. So the smallest amount that two jugs can make is their greatest common divisor, and Alice knew from 8.4 how to find that with two cords.

| Jugs | Smallest amount | Recipe | What can be made |
|---|---:|---|---|
| $3$ and $5$ | $1$ | $2\cdot3-1\cdot5$ | every whole number of litres |
| $6$ and $15$ | $3$ | $-2\cdot6+1\cdot15$ | the multiples of $3$ |
| $4$ and $6$ | $2$ | $-1\cdot4+1\cdot6$ | the multiples of $2$ |
| $5$ and $10$ | $5$ | $1\cdot5+0\cdot10$ | the multiples of $5$ |

In the first line the smallest amount is $1$. Two numbers with the greatest common divisor $1$ are called **coprime**. $4$ and $9$ are coprime too, for $1=9-2\cdot4$. Such a pair of jugs can make every whole number of litres.

## Where the recipe comes from

That the smallest amount can be made is now certain. But how? With $252$ and $198$ one would not like to look for a recipe by pouring. One does not have to, for the scissors of 8.4 have written it down. Each remainder there was made from the two cords before it, and so in the end from the first two.

The first remainder is made from the two cords at once:

$$54=252-198$$

The second was $36=198-3\cdot54$. Put $252-198$ in the place of $54$:

$$36=198-3\cdot252+3\cdot198$$

$$36=4\cdot198-3\cdot252$$

There was one $198$, and three more have come. The third was $18=54-36$. Here both are replaced:

$$18=(252-198)-(4\cdot198-3\cdot252)$$

$$18=4\cdot252-5\cdot198$$

Here $-(-3\cdot252)$ is $+3\cdot252$, by the rule from 8.1. So there are $1+3=4$ long cords, and $1+4=5$ short ones are taken away. The test: $4\cdot252=1008$, $5\cdot198=990$, and the difference is $18$.

There is more than one recipe. Take five small jugs out and pour three large ones in. This changes nothing, because $3\cdot5-5\cdot3=0$. If one adds it to $3\cdot3-5$, one gets $2\cdot5-2\cdot3$, and that is $4$ litres too.

## The same in two tubs

Alice now took a tub for herself and poured in only the jug of $6$. Oliver took another one and poured in only the jug of $15$. When did both tubs hold the same?

In hers there were $6,12,18,24,30$ litres, one after the other, and in his $15$ and $30$. So it was at $30$ for the first time, and it would be so again at $60$, at $90$ and so on. A number that both $a$ and $b$ divide is a common multiple of them. The smallest one above $0$ is their **least common multiple**, and for $6$ and $15$ it is $30$.

## The road so far

![Figure 6. There cannot be a remainder, so the smallest amount is a common divisor. Each common divisor divides it, so it is the greatest.](figs/06-en.svg)

Oliver had wanted to find out by pouring what cannot be made. Now one looks for the greatest common divisor of the two jugs, and knows it for all amounts at once. His shoes stood on the wall to dry.

::: {.verse}
**The Smallest Amount**

| "I'm the least," said the least, "and I fit in each jug.
| For suppose I left something, a drop for a mug:
| You could measure that drop, and it's smaller than me,
| And smaller than least is what nothing can be."
|
| With six and fifteen you can pour till you drop.
| There's never a four, so you may as well stop.
:::

The mason came back from the bridge. He never writes down how many stones he brings into the shed. For each stone he cuts a notch in the wall, and the wall is nearly full. How does one write a large number so that it fits on a wall?

## The mathematical secret

> **Bézout's identity.** Let $a$ and $b$ be integers, not both $0$. The smallest positive number of the form $ax+by$ with integers $x$ and $y$ is $\gcd(a,b)$. So there are integers $x$ and $y$ with
>
> $$ax+by=\gcd(a,b).$$
>
> **What can be made.** $ax+by=c$ has a solution in integers exactly when $\gcd(a,b)\mid c$.
>
> **Coprime.** $a$ and $b$ are **coprime** if $\gcd(a,b)=1$. This holds exactly when $ax+by=1$ has a solution in integers. If $a$ and $b$ are coprime and $a\mid bc$, then $a\mid c$.
>
> **Least common multiple.** For $a,b>0$ let $m$ be the smallest positive number that both $a$ and $b$ divide. Each common multiple is a multiple of $m$, and $\gcd(a,b)\cdot m=a\cdot b$.

How to read the signs: $ax+by$ is an amount in the tub, $x$ counts the jugs of $a$ litres and $y$ those of $b$ litres. Why does $a\mid c$ follow from $a\mid bc$, if $a$ and $b$ are coprime? Take $a=5$ and $b=3$. From $1=2\cdot3-5$ we get $c=2\cdot3c-5c$. If $5$ divides $3c$, it divides both parts, and so it divides $c$. For common multiples the reason is the same as for the smallest amount: a remainder would be a smaller common multiple. The last equation is taken on trust here. For $6$ and $15$ it says $3\cdot30=90=6\cdot15$. The proof is in the handbook that goes with this volume, in its Section 8.5.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Integer combination $ax+by$ | Full jugs in, full jugs out | Describe all that two numbers can make |
| What divides both divides all | The large marks at the multiples of $3$ | Know at once what cannot be made |
| The smallest amount | A remainder that would be too small | See why the gcd can be made |
| The recipe | The scissors, written down | Find $x$ and $y$ without trying |

## Think about it

1. With jugs of $3$ and $4$ litres one can make $2\cdot3-4=2$. Does that mean that $2$ is the greatest common divisor of $3$ and $4$?
2. $8$ divides $6\cdot4$, but it divides neither $6$ nor $4$. Why does this not contradict the sentence about coprime numbers?
3. What is the least common multiple of $4$ and $6$? Multiply it by their greatest common divisor. What do you get, and why is $4\cdot6$ not the least common multiple?

::: {.answers}
**Answers.** 1. No. If $2$ can be made, one only knows that the greatest common divisor divides $2$. Here it is $1$, because $4-3=1$. Only the smallest amount is the greatest common divisor. 2. The sentence is only for numbers that are coprime. But $8$ and $6$ have the common divisor $2$, and $8$ and $4$ have the common divisor $4$. One litre cannot be made from $8$ and $6$, so the recipe is missing. 3. It is $12$, for the multiples of $6$ begin with $6$ and $12$, and $4$ does not divide $6$. The greatest common divisor is $2$, and $2\cdot12=24=4\cdot6$. $24$ is a common multiple as well, but $12$ is smaller.
:::

## History notes

**Two jugs against a bomb.** In the film "Die Hard: With a Vengeance" of 1995, two men stand at a public fountain. They must have exactly $4$ gallons of water, and they have only a jug for $5$ gallons and a jug for $3$. If they do not manage it, a bomb will go off. They have no tub, so the water stands in the jugs themselves, and they pour from one jug into the other. But it is counted in the same way: full jugs that come from the fountain, less those that are poured away. $5+5-3-3=4$. With jugs of $6$ and $15$ gallons the film would have been much shorter.

*Source: E. W. Weisstein, "Three Jug Problem", MathWorld.*

**A book of pleasant problems.** Pouring puzzles are old. In 1612 the Frenchman Claude Gaspar Bachet brought out a collection of "pleasant and delectable problems which are made with numbers". One of them asks for $24$ ounces of a liquid to be shared in three equal parts, and one has only vessels for $5$, $11$ and $13$ ounces. The book was printed again and again, the last time in 1959. The equation in the box has the name of another Frenchman, Étienne Bézout, who wrote textbooks for the navy and the artillery. Any two of Bachet's numbers $5$, $11$ and $13$ are coprime.

*Source: MacTutor, "Claude Gaspar Bachet de Méziriac" and "Étienne Bézout".*
