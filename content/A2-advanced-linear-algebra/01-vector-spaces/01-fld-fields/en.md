---
title: The Clock with Five Hours
form: 2
quote: "My clock is never wrong. It has fewer hours than other clocks, and so it has fewer chances."
by: "Forsolk, the storekeeper of the Dark Works"
---

The lift to the Dark Works has one button, and the button says DOWN. A small notice hangs under it: *The button for UP is at the bottom.* Oliver read this twice, admitted that it was fair, and pressed.

It was a long way. Somewhere above them the Valley of Engines went on hissing in the sunshine. Below it the First Surveyors had once cut halls into the rock, and there stand machines with so many dials that nobody can draw them. Professor Abel had promised to show one of these to Oliver and Alice. But nobody goes to such a machine with empty hands, he said. One goes to the store first and asks for numbers.

![Figure 1. The passage in front of the store. A lamp shows about three steps. The three doors on the left bear 3, 8 and the word "endless". The store and the cupboard have a clock and a crank each.](figs/01-en.svg)

A lamp in the Dark Works shows about three steps. Then the dark begins, a warm dark that smells of machine grease and toast, in which people keep their voices low because they are listening. Nobody down here ever sees a whole machine. One gives it a push, puts an ear to it, reads a dial and draws a conclusion. The doors bear no names either. On one stood a 3, on one an 8, and on one the word "endless", and under that one there was a draught. What was being counted, the doors did not say.

At the end of the passage, on a stool, sat Forsolk the storekeeper, a broad man who does not move, so that one can find him again. One hand reached the door of the store, the other the cupboard with his tea. Each had a lock with a clock and a crank, and each lock sprang open as soon as the hand of its clock stood at 1. Behind each crank sat a wheel that one could change. The wheel in use pushed the hand on by two hours at each turn, on both clocks.

"The door I open every morning," said Forsolk. "The cupboard I have been turning for eleven years."

Both cranks did the same, and both hands had to reach 1. Why did only one lock open?

## Two locks

There was one difference between the clocks. The one on the door had five hours, 0, 1, 2, 3 and 4, and after 4 came 0 again. The one on the cupboard had six.

Oliver needed no crank. A turn is worth two hours, he explained, so for one hour you need half a turn, and there is no half on either dial. So neither lock can open, and the door must have opened every morning by mistake. While he was explaining this, Alice turned the crank on the door. The hand went to 2, then to 4, and then past the 0 to 1. The door went up like a curtain.

![Figure 2. The hand starts at 0, and each turn moves it on by two hours. The small numbers count the turns. With five hours it reaches 1 after three turns. With six hours it is back at 0 after three turns.](figs/02-en.svg)

| Turns of the crank | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Hand on the door, five hours | 2 | 4 | **1** | 3 | 0 | 2 |
| Hand on the cupboard, six hours | 2 | 4 | 0 | 2 | 4 | 0 |

Three turns of two hours make six hours, and on a clock with five hours six hours is one full round and 1 more. Full rounds do not count, so on this clock $2\cdot3=1$. The cupboard was back where it started after three turns. In the eleven years after that, Forsolk had met only 2, 4 and 0, again and again.

::: {.verse}
**The Storekeeper's Tea**

| It goes to two, it goes to four,
|     To nought, and round it goes,
| And one, the hour that frees the door,
|     Is one it never shows.
|
| Eleven years he turned in vain
|     And hoped the next would do.
| On six, the evens come again
|     When every step is two.
:::

## How to undo a doubling

Alice drew what doubling does to each hour of the two clocks.

![Figure 3. Each arrow leads from an hour to its double. On five hours each hour on the right is hit once. On six hours 0, 2 and 4 are hit twice, and 1, 3 and 5 never.](figs/03-en.svg)

With five hours, each hour on the right has exactly one arrow. So one can walk all the arrows backwards, and that is halving. Half of 3 is 4, because $2\cdot4=8$, and 8 is one round and 3 more. With six hours, 1 and 4 have the same double. Somebody who sees a 2 there can never find out which of them it came from, so nothing undoes a doubling.

On the door clock nobody even needs the arrows. Since $3\cdot2=1$, a multiplication by 3 brings back what a multiplication by 2 has done. Half of 3 is $3\cdot3=9$, which is 4 once more. At home $\tfrac12$ does this. Here it is 3.

Two hours whose product is 1 are called **inverses** of each other. A set of numbers in which this works for each number except 0 is called a **field**. In it one can add, subtract, multiply and divide by everything but 0, with the rules that you know from school, and never has to leave the set. A clock keeps these rules, for example $a(b+c)=ab+ac$, because one may calculate with usual whole numbers and throw out the full rounds at the end. The field with five members is written $\mathbb F_5$. In it, one solves equations as at home. Take $2x+1=4$. Subtract 1, which leaves $2x=3$, and multiply by 3, which leaves $x=4$. The check: $2\cdot4+1=9$, and that is 4.

Why is 0 left out? Because 0 times anything is 0 and never 1, on this clock and in each field.

| Numbers | Can one divide by all but 0? | Field? |
|---|---|---|
| Whole numbers | no, half of 1 is not a whole number | no |
| Fractions $\mathbb Q$, real numbers $\mathbb R$, complex numbers $\mathbb C$ | yes | yes |
| All $a+b\sqrt2$ with fractions $a$ and $b$ | yes, for example $1/(1+\sqrt2)=\sqrt2-1$ | yes |
| Clock with five hours | yes: $1\cdot1$, $2\cdot3$ and $4\cdot4$ are all 1 | yes |
| Clock with six hours | no, nothing times 2 is 1 | no |

## Which clocks are good?

Five was good and six was bad, and Oliver already had the law: odd clocks are good and even ones are bad. Alice tested it on nine hours with a crank that moves the hand by three. The hand went to 3, to 6 and to 0, and 1 never came. Then she took the smallest even clock, with the hours 0 and 1. Its only number except 0 is 1, and $1\cdot1=1$. So this clock is even, and its hours are a field.

![Figure 4. All products on five and on six hours. With five hours each row, except the row of 0, has a 1. With six hours the rows of 2, 3 and 4 have none, and they have a 0 in the wrong place.](figs/04-en.svg)

What spoils six is that $2\cdot3=0$, although neither of them is 0. What spoils nine is $3\cdot3=0$. Suppose that $a\cdot b=0$, with neither $a$ nor $b$ equal to 0, and that $a$ had an inverse $c$. Then

$$b=1\cdot b=(c\cdot a)\cdot b=c\cdot(a\cdot b)=c\cdot0=0,$$

and $b$ is not 0. So $a$ has no inverse. This happens on each clock whose number of hours is a product of two smaller numbers.

Now let the number of hours be a prime $p$, and let each turn move the hand by $a$ hours, where $a$ is not 0. Can the hand be at the same hour after $i$ turns and after $j$ turns, for two counts $i<j$ below $p$? Then the turns between them make full rounds, so $p$ divides $a\cdot(j-i)$. But a prime that divides a product divides one of its factors (this is from the chapter on primes in volume F1), and here both factors are greater than 0 and smaller than $p$, so $p$ divides neither. So it cannot happen. The counts $0,1,\dots,p-1$ lead to $p$ different hours, and there are only $p$ hours. The hand visits each of them, and one of them is 1.

So the hours of a clock are a field if and only if their number is a prime.

![Figure 5. The clocks with 2 to 12 hours. Under each bad one stand two hours whose product is exactly one full round, and so 0.](figs/05-en.svg)

## Without a crank

On a clock with seven hours, who undoes a 3? One could crank. But $7=2\cdot3+1$ says it at once. Two turns bring the hand to 6, one hour before a full round, so there $2\cdot3=-1$. Then $(-2)\cdot3=1$, and two hours before 0 is 5. The check: $5\cdot3=15$, two rounds and 1 more. On larger clocks one repeats the division with remainder until 1 is left. This is Euclid's algorithm. (The professor's black cat, who is called Euclid too, said nothing.)

![Figure 6. On seven hours, two turns by 3 end one hour before 0. Five turns, which is 7 less 2, end at 1.](figs/06-en.svg)

Many books that were printed before 2007 have such a clock on their back. The last sign of a ten-digit book number is worked out on eleven hours: 1 times the first digit, 2 times the second and so on up to 9 times the ninth, all added.

![Figure 7. The number of a printed encyclopedia of mathematics, 0-8493-9640-9. The products add up to 207, which is 18 full rounds of eleven hours and 9 more.](figs/07-en.svg)

One digit copied wrongly changes the sum by the place times the error. Neither of these is 0 on the clock, and 11 is a prime, so the last sign no longer fits. With ten hours a mistake of 2 at place 5 would change the sum by 10, and nobody would notice.

## How often until nought?

Start at 0 and add 1 again and again. How often, until you are back at 0? In $\mathbb F_5$ it is five times. With fractions one never comes back. The number of ones is called the **characteristic** of the field, and if 0 never returns one says that the characteristic is 0.

![Figure 8. Adding 1 again and again: on five hours one is back at 0 after five steps, with fractions never.](figs/08-en.svg)

It is always 0 or a prime. If six ones were the first to make 0, then two ones times three ones would be 0 with neither of them 0, and we have just seen that a field does not allow this. The same goes for each product of two smaller numbers. In characteristic 2, one plus one is 0. There each number is its own opposite, since $x+x=(1+1)\cdot x=0$, and "divide by 2" is a request to divide by 0.

The characteristic is not the number of members. There is a field with four members, and its characteristic is 2. It is not the clock with four hours, where $2\cdot2=0$. We shall meet it in tale 1.7.

## The road so far

![Figure 9. The road of this tale. Everything hangs on one question: does each number except 0 have an inverse?](figs/09-en.svg)

That left the tea. A cupboard with six hours will never be a field, but Alice looked along the row of 5 in Figure 4 and found a 1. So she asked for another wheel, one that moves the hand by five hours. The hand went to 5, 4, 3, 2 and 1, and the cupboard sprang open. The tea had turned to stone in eleven years. Forsolk looked at it for a long time and then used it to hold the door open.

::: {.verse}
**The Rule of the Crank**

| Is it a prime, like five or two?
|     Then every wheel will run
| Through all the hours on the face,
|     And one of them is one.
|
| But are there six, or eight, or nine,
|     Or ten, or only four?
| Then some wheel comes to nought too soon
|     And never finds the door.
:::

Behind the open door they could make out three shelves. On one lay lists of numbers, on one lay recipes, and from the third a cable ran down into the dark to a machine with eight dials. What can a list, a recipe and a dial have in common, that somebody has put them behind the same door?

## The mathematical secret

> A **field** is a set $F$ with an addition and a multiplication and with two different members $0$ and $1$ such that:
>
> 1. For all $a,b,c$ in $F$: $a+b=b+a$ and $ab=ba$, $(a+b)+c=a+(b+c)$ and $(ab)c=a(bc)$, and $a(b+c)=ab+ac$.
> 2. For all $a$ in $F$: $a+0=a$ and $1\cdot a=a$, and there is a $-a$ in $F$ with $a+(-a)=0$.
> 3. For each $a\ne0$ in $F$ there is an $a^{-1}$ in $F$, the **inverse** of $a$, with $a\cdot a^{-1}=1$.
>
> **No product of two others is zero:** in a field, if $ab=0$, then $a=0$ or $b=0$.
>
> **Clocks:** the numbers $0,1,\dots,n-1$ with sums and products taken modulo $n$, for $n\ge2$, are a field if and only if $n$ is a prime. For a prime $p$ this field is called $\mathbb F_p$.
>
> **Characteristic:** the characteristic of $F$ is the least $n\ge1$ for which $1+1+\dots+1$ with $n$ ones is $0$, and it is $0$ if there is no such $n$. It is $0$ or a prime.

How to read the signs: "modulo $n$" says that one keeps only the remainder after division by $n$, as a clock does with full rounds. The sign $a^{-1}$ is the inverse of $a$, and $b/a$ is short for $b\cdot a^{-1}$. Where it is not certain that the reader thinks of the clock, one writes $2\cdot3\equiv1\pmod5$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Field | A lock where each wheel finds the 1 | To solve equations with the four operations |
| Inverse | An arrow that one can walk backwards | To divide |
| Prime clock | The hand visits all hours | Exact arithmetic with finitely many numbers |
| Composite clock | $2\cdot3=0$, and the tea stays inside | To see why division can fail |
| Characteristic | Ones that come back to 0, or never do | To ask first whether one may halve |

## Think about it

1. A clock has thirteen hours. Find the inverse of 4 without a crank, and solve $4x=7$.
2. A clock with ten hours is no field. Which of its hours have an inverse all the same?
3. Oliver says that whole numbers become a field if one adds all halves, that is, all numbers $\tfrac n2$ with a whole $n$. What is missing?

::: {.answers}
**Answers.** 1. $13=3\cdot4+1$, so $3\cdot4=-1$ and $(-3)\cdot4=1$. Three hours before 0 is 10, and $10\cdot4=40=3\cdot13+1$. Then $x=10\cdot7=70=5\cdot13+5$, so $x=5$, and $4\cdot5=20$ is 7. 2. The hours 1, 3, 7 and 9: $1\cdot1$, $3\cdot7=21$ and $9\cdot9=81$ are all 1. The other hours except 0 are 2, 4, 5, 6 and 8, and each of them has a partner that gives 0, for example $2\cdot5$ or $4\cdot5=20$. 3. A great deal. The product of $\tfrac12$ and $\tfrac12$ is $\tfrac14$, which is not in the set, and 3 has no inverse there. If one wants to divide by all but 0, one needs all fractions.
:::

## History notes

**The body of numbers.** In German a field is called a body. The word *Zahlenkörper*, body of numbers, comes from Richard Dedekind, who used it in his lectures as early as 1858. He meant a system of numbers in which the four operations never lead outside, except for the division by zero. Definitions that ask for the rules only, and not for numbers of a known kind, came in 1893 from Heinrich Weber and from Eliakim Hastings Moore, independently of each other. In 1910 Ernst Steinitz built a general theory on the rules, in a paper with the title "Algebraic Theory of Fields".

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (F)", MacTutor; J. J. O'Connor and E. F. Robertson, "Ernst Steinitz", MacTutor, University of St Andrews.*

**An X on the back of a book.** On eleven hours the last sign of a book number can be 10, and there is room for one sign only. So one writes the Roman ten, X. This sign finds each single wrong digit. It also finds each exchange of two different digits, because the sum then changes by the difference of the places times the difference of the digits, and on eleven hours neither of these is 0. Since 1 January 2007 new book numbers have thirteen digits, and their last digit is worked out on ten hours. It still finds each single wrong digit, because its places count 1 and 3 in turn, and both have an inverse on ten hours. But it does not see each exchange.

*Source: E. W. Weisstein, "ISBN", Wolfram MathWorld.*
