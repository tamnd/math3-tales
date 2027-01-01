---
title: A Guess That Is Itself a Chance
form: 2
quote: "Folded four times, held against the sun, sniffed at by a cat, and all that for one word."
by: "The note in the weaver's hand"
---

The reeds for Alice's baskets had to go into the water that night, and the weaver wanted a number. The answer lay in her hand. On the folded note the gardener had written what kind of soil Alice's tree stands on, sand, clay or loam. It was addressed to Alice, and Alice was still in the orchard, looking for her cat. "Then we read it from outside", said Oliver. He held the note against the sun, turned it round and spelled out the word "lemon". The gardener's handwriting had beaten stronger eyes.

Without the note the best guess is $4$, the mean of all twenty trees. With the note it will be another number. The weaver wanted to write down that other number now, before the note was opened. What can she write?

![Figure 1. One word is in the note. Ten of the twenty trees stand on sand, five on clay and five on loam. The cat has climbed on a box to sniff at the paper, and nobody tells Alice.](figs/01-en.svg)

## A card instead of a number

She cannot write one number, but she can write three. She took a card and wrote: sand $2$, clay $5$, loam $7$. These are the means of the three soils from the first tale. Whoever opens the note looks up the word on the card and has the best guess at once. All the thinking has been done beforehand.

As long as the note is closed, the number that will count is a matter of chance. The hand in the hat has decided it, and nobody at the gate knows how.

| Word in the note | Chance | Number on the card |
|---|---:|---:|
| sand | 1/2 | 2 |
| clay | 1/4 | 5 |
| loam | 1/4 | 7 |

A number that depends on chance is a random variable, as in Chapter 3. So the best guess itself has become one. Let $X$ be the soil and $Y$ the number of baskets. For a word $x$ that one has read, $g(x)=E[Y\mid X=x]$ is a number, for example $g(\text{clay})=5$. For the word $X$ that is still in the note one writes

$$E[Y\mid X]=g(X)$$

and reads it "the expectation of $Y$ given $X$". The small difference between $x$ and $X$ is the difference between an open note and a closed one.

![Figure 2. Above, the baskets of a tree. Below, the best guess after the note. The second one has only three places, and they lie closer to the middle.](figs/02-en.svg)

The two pictures belong together, but they do not show the same thing. The tree can give $9$ baskets. The best guess is never above $7$, because no word promises more than that.

## What to expect from news

Oliver liked the card. He said that one always knows more after reading a note, and so on average the guess would go up. Would it?

Take the mean of the card, each number with its chance:

$$E\bigl[E[Y\mid X]\bigr]=\tfrac12\cdot2+\tfrac14\cdot5+\tfrac14\cdot7=4$$

That is the old guess again. In the first tale this sum was a way to put three means together. Now it says something about news. A note can raise the guess to $7$ or press it down to $2$, but on average it does neither. If we expected on average to have a higher guess after the note, then $4$ would have been too low before it.

One can see it on the trees. Let the gardener share out the baskets among the trees of the same soil, until all trees of one soil have the same number. Then each tree carries the number of the card.

![Figure 3. Sharing out inside each soil changes the single trees and leaves the sum alone.](figs/03-en.svg)

No basket was added and none was taken away. There are $80$ before and $80$ after, twenty trees each time, so the mean is $4$ twice. This is the **tower rule**: the mean of the conditional expectation is the mean itself.

The name comes from several notes that stand on each other like floors. Take two. Suppose the first note is rough and only says "sand" or "not sand". Ten trees do not stand on sand, and they gave $25+35=60$ baskets, so the guess is $2$ or $6$. Later a second note names the soil. From $6$ the guess then goes to $5$ or to $7$, each with the chance $1/2$, and $\tfrac12\cdot5+\tfrac12\cdot7$ is $6$ again.

![Figure 4. At each circle the number is the mean of the numbers to which its arrows lead.](figs/04-en.svg)

With level trees it looks like this. After the second note five trees off the sand have $5$ baskets each and five have $7$. Make these ten level, and each has $6$. The other ten, on the sand, have $2$ each. Make all twenty level, and each has $4$. Whoever makes all twenty level at once also gets $4$.

## Coins for a whole tree

A fruit buyer pays for each basket, and the price depends on the soil. The small sweet apples from the sand bring $6$ coins, those from the clay $4$, and those from the loam $2$. How many coins may one expect for a tree?

Oliver multiplied two means. The mean price of a tree is $\tfrac12\cdot6+\tfrac14\cdot4+\tfrac14\cdot2=4.5$ coins, the mean number of baskets is $4$, and that makes $18$. But the trees with the high price are the ones with few baskets. One must stay inside each soil as long as possible. There the price is known, and it is the same for each basket.

| Soil | Price | Mean of the baskets | Mean of the coins |
|---|---:|---:|---:|
| sand | 6 | 2 | 12 |
| clay | 4 | 5 | 20 |
| loam | 2 | 7 | 14 |

The mean of these three, with the chances $\tfrac12$, $\tfrac14$ and $\tfrac14$, is $6+5+3.5=14.5$ coins. The book agrees. The trees bring $120+100+70=290$ coins together, and $290/20=14.5$. Behind this is a rule: what is known from the note may be taken out of the expectation like a fixed number. If $h(X)$ is the price, then

$$E[h(X)\,Y\mid X]=h(X)\,E[Y\mid X]$$

## Three gates in the fog

In the evening Oliver carried the empty baskets into the shed behind the orchard, and when he came out, he saw his own shoes and after that only fog. The shed has three gates. One path leads to the hotel in $2$ minutes. The second goes round the duck pond and in $3$ minutes back to the shed, and the third round the bean field and back in $5$. In the fog all gates look the same. Whoever comes back has heard ducks or smelled beans, but at the shed he cannot tell which of the three gates led there. So this does not help him, each time he chooses anew, and each gate has the chance $1/3$. How long will he walk on average?

![Figure 5. One path leads home, two lead back to the shed. Before you read on, guess the mean time.](figs/05-en.svg)

The mean of the three times is $(2+3+5)/3$, about $3.3$ minutes. Oliver would have been satisfied with that. But after the pond and after the beans the walk is not over.

One could list all walks, $2$, then $3+2$, then $5+2$, then $3+3+2$ and so on, and the list has no end. The tower rule is quicker. Ask only for the first gate, as if a note said which one it was. Let $m$ be the mean time in minutes. If the first gate was the right one, the mean is $2$. After the pond $3$ minutes are gone, Oliver stands at the shed as at the beginning, and the mean is $3+m$. After the beans it is $5+m$. These are the three lines of the card, and their mean must be $m$:

$$m=\tfrac13\cdot2+\tfrac13(3+m)+\tfrac13(5+m)$$

On the right stands $\tfrac{10}3+\tfrac23m$. So $\tfrac13m=\tfrac{10}3$ and $m=10$ minutes, three times as long as Oliver thought.

One thing had to be right before the first line was written. There had to be a finite mean $m$. Here it exists. With the chance $1/3$ at each try, Oliver needs three tries on average (these are the waiting times of Chapter 6). No try is longer than $5$ minutes. So on each evening the walk is at most $5$ times the number of tries, and its mean is at most $5\cdot3=15$. This time multiplying is allowed, because the $5$ is a fixed number. How badly it can go otherwise is shown by a gardener who locks the gate to the hotel. Then the same rule gives $m=\tfrac12(3+m)+\tfrac12(5+m)$, that is $m=4+m$. No number does that. Oliver would walk until the fog lifts.

Machines that send messages reckon like this. Suppose a message arrives after $1$ second with the chance $4/5$. If it is lost, the machine waits $5$ seconds and begins again. Then $m=\tfrac45\cdot1+\tfrac15(5+m)$, and one gets $m=2.25$ seconds.

## A card that never changes

Behind the apples stand two rows of pear trees. On the left each tree gives $3$ baskets. On the right a tree gives $0$ or $6$, each with the chance $1/2$. The card for "which row?" says $3$ twice, so the note does not change the best guess at all. Is the row then independent of the number of baskets?

![Figure 6. Two rows with the same card. The numbers on the trees are far from the same.](figs/06-en.svg)

It is not. Whoever hears "right row" knows that there will not be three baskets. The card keeps one number for each word and forgets how far the trees lie from it. If two things are independent, the card is constant, as with the pockets in the first tale. The reverse is not true.

## The road so far

![Figure 7. From a closed note to an equation.](figs/07-en.svg)

::: {.verse}
**The Folded Note**

| The note is shut. What will it say?
| It may be sand, it may be clay.
| No single number can I write,
| So three stand ready, black on white.
|
| The word may lift, the word may press,
| It may be more, it may be less.
| Yet weigh the three as chances run,
| And four comes back when you are done.
|
| Three gates, and fog on every side.
| Look one step on, and then divide.
| Whoever comes back to the shed
| Has all the same long walk ahead.
:::

Alice came back with the cat under her arm and opened the note. It said "sand". The weaver looked at her card and put reeds for two baskets into the water. The gardener was not happy with his three numbers. His trees give between $1$ and $9$ baskets, and he would like to have them all alike. "Is it the soil that makes them so different", he asked, "or would they quarrel on the same soil too?"

## The mathematical secret

> **The conditional expectation as a random variable.** Let $E|Y|<\infty$ and let $g(x)=E[Y\mid X=x]$. Then $E[Y\mid X]$ is the random variable $g(X)$.
>
> **Tower rule.**
> $$E\bigl[E[Y\mid X]\bigr]=E[Y]$$
> If $Z=k(X)$ is a rougher note, which can be read off from $X$, then
> $$E\bigl[E[Y\mid X]\mid Z\bigr]=E[Y\mid Z]$$
>
> **Taking out what is known.** If also $E|h(X)\,Y|<\infty$, then
> $$E[h(X)\,Y\mid X]=h(X)\,E[Y\mid X]$$
>
> **Independence.** If $X$ and $Y$ are independent, then $E[Y\mid X]=E[Y]$. The reverse is false.

The letter $k$ is the rule that makes the rough note from the fine one, here "sand or not". For "not sand" the second formula is the sum from above: the mean of $5$ and $7$ is the guess $6$. For a table the tower rule is one line. In $\sum_x g(x)\,p_X(x)$ one puts $g(x)=\sum_y y\,p(x,y)/p_X(x)$. The row sums $p_X(x)$ cancel, and what is left is $\sum_x\sum_y y\,p(x,y)=E[Y]$. For densities integrals stand in the place of the sums. The rule for the gates is the tower rule with $X$ as the first step, and it needs a finite mean.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $E[Y\mid X=x]$ | One line of the card | The guess after the note is open |
| $E[Y\mid X]$ | The whole card and a closed note | A guess that depends on chance |
| Tower rule | Trees made level, still 80 baskets | The mean of all guesses is the old guess |
| Two notes | First "sand or not", then the soil | Learning in steps |
| Taking out | One price for each basket of a soil | Work inside a group, then put the groups together |
| First step | Three gates in the fog | An equation instead of an endless list |

## Think about it

1. A cat sleeps on the sofa or on the stove, each with the chance $1/2$. On the sofa it sleeps $1$ hour on average, on the stove $4$ hours. What is $E[Y\mid X]$, and what is its mean?
2. You throw a die until the first six. Let $n$ be the mean number of throws. Look at the first throw only and write down an equation for $n$.
3. The hotel gate stays open, but the path round the duck pond is now so muddy that it takes $9$ minutes. What does the equation for $m$ say?

::: {.answers}
**Answers.** 1. It is the random variable with the values $1$ and $4$, each with the chance $1/2$. Its mean is $2.5$ hours, and that is also the mean length of one sleep. 2. One throw is always made. With the chance $5/6$ one begins again: $n=1+\tfrac56n$, so $n=6$. 3. $m=\tfrac13\bigl(2+(9+m)+(5+m)\bigr)=\tfrac{16}3+\tfrac23m$, so $m=16$ minutes. The six more minutes for the pond cost six more minutes on average, because Oliver goes round the pond once on average. Of his three tries the last one leads to the hotel, and the other two are shared evenly by the pond and the beans.
:::

## History notes

**A number becomes a function.** In 1933 Andrei Kolmogorov, then about thirty years old, published a thin book in German in which probability was built up from a few axioms. Its fifth chapter treats conditional probabilities and conditional expectations. There the expectation for a known $u$ is not only a number for each value of $u$. Kolmogorov takes it as a function of $u$, which is itself a random variable, and shows that its mean is the mean of the original quantity. This is the closed note of our tale. He could treat in this way also those cases in which each single value of $u$ has the chance $0$. The sixth tale will need exactly that.

*Source: A. N. Kolmogorov, Foundations of the Theory of Probability, second English edition, Chelsea 1956, Chapter V; MacTutor History of Mathematics Archive, "Andrei Nikolaevich Kolmogorov".*
