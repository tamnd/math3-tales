---
title: The Rules of the Ferry
form: 2
quote: "I charge for the way. The regrets are free."
by: "Fenoth, ferrywoman of the first landing"
---

The bill was longer than the voyage. It lay on the breakfast table of the ferry house, between the jam and the cat, and it said that on Monday Oliver had been pulled along the rope for sixteen pennies. A penny was the price of ten metres. "Forward, from mark $0$ to mark $3/2$: fifteen. Back, from $3/2$ to $7/5$: one. Two last pulls, less than two metres: free, because I was sorry for you."

Oliver read it twice. At the end of all that pulling the ferry had stood about fourteen pennies from the start, and it had not even landed. In his opinion the way back should be taken off and not added on. He worked it out on the tablecloth: fifteen take away one is fourteen.

Fenoth, who drove the ferry and also wrote the bills, was sorry to hear it about the tablecloth. "Find me a stop that makes the way shorter," she said, "and I shall eat the bill."

She was so calm about this that Alice became curious. The rope has more marks than anybody can try. How could Fenoth know that no stop among them would ever make the way shorter?

## Eleven boards on twelve nails

The answer hung on the wall. In the ferry house there were twelve nails, and on eleven of them hung a small board with a rule. The boards were older than the ferry. They told what you may do with the numbers on the rope, and Professor Abel said that he had never needed to be told anything else about adding.

| Group | What the rules say | On the rope |
|---|---|---|
| Adding, boards 1 to 3 | The order of adding does not matter. Adding $0$ changes nothing. Each number has a partner that brings it back to $0$. | $1.5$ and $-1.5$ together are $0$ |
| Multiplying, boards 4 to 6 | The order does not matter. The factor $1$ changes nothing. Each number except $0$ has a partner that brings it to $1$. | $4$ times $1/4$ is $1$ |
| Both, board 7 | A bracket may be multiplied out. | $2(1.5+0.1)=3+0.2$ |
| Which comes first, boards 8 to 11 | Of two numbers one is smaller, or they are equal. If $x<y$ and $y<z$, then $x<z$. You may add the same number on both sides. You may multiply both sides by the same number above $0$. | $2<3$, so $2+1<3+1$ |

A set of numbers that obeys the first seven boards is called a **field**. If it obeys all eleven, it is an **ordered field**. On the twelfth nail there was no board, only Oliver's cap, which he had lost on Monday to nobody.

![Figure 1. Twelve nails and eleven boards.](figs/01-en.svg)

Oliver was disappointed. He had known all this since he was seven. But rules are like the stones of a bridge: the interesting thing is what walks over them.

## What a minus does

Nothing on the boards tells you what happens when you multiply by a number below $0$. It has to be found out, and this is how. Take $2<3$ and add $-5$ on both sides, which board 10 allows. You get $-3<-2$. The two numbers have got their minus signs, and they have changed places. For any $x<y$ the number to add is $-x-y$. On the left $x+(-x-y)$ is $-y$, on the right $y+(-x-y)$ is $-x$, and so $-y<-x$.

![Figure 2. The marks behind the start have a minus. Half a turn about 0 carries 2 to -2 and 3 to -3, and what was farther right is now farther left.](figs/02-en.svg)

Behind the start the rope runs back through the wall of the ferry house to its winch, and there the marks have a minus sign. A minus gives the rope half a turn about the point $0$, so the mark that was ahead is now behind. A factor like $-4$ first stretches by $4$ and then turns. Therefore a factor below $0$ **turns the order round**: from $2<3$ you get $-4\cdot2>-4\cdot3$. Forgetting this is the oldest mistake in the trade.

More follows. A number above $0$ times itself is above $0$, by board 11. A number below $0$ times itself is turned about twice, and so it is above $0$ too. So a **square is never below $0$**. And since $1=1\cdot1$, and $1$ is not $0$, the number $1$ is above $0$. You may feel that you knew this. But is it so in each world with adding and multiplying?

Think of the light on the stairs of the ferry house. It has a button at the top and a button at the bottom. Press once, and it changes. Press twice, and it is as it was. Write $0$ for "do nothing" and $1$ for "press", and then $1+1=0$. Multiply as you always do: $1\cdot1=1$, and with a factor $0$ you get $0$. Now try the first seven boards. It does not take long, because there are only two numbers to try them on. The partner of $1$ for adding is $1$ itself, for $1+1=0$, and its partner for multiplying is $1$ too. All seven boards hold. But there can be no order. Here too $1$ is its own square and is not $0$, so it would have to be above $0$. Add $1$ on both sides of $0<1$, and you get $1<0$. The two cannot both be right.

![Figure 3. The light on the stairs. The number 1 means one press. One press and one more are as good as none, and so neither number can come first.](figs/03-en.svg)

So the last four boards are not there for decoration. A rope has a "sooner" and a "later", and a switch has none.

## Twenty metres behind the start

To check a bill you need a number that does not care about directions. The **absolute value** $|x|$ is the size of $x$ without its sign: $|1.5|=1.5$ and $|-0.1|=0.1$. In general $|x|=x$ if $x$ is not below $0$, and $|x|=-x$ if it is. With it you get the **distance** between two marks: subtract them, in either order, and take the size of the result.

![Figure 4. Distance is the size of the difference. From -2 to 3 it is 5, because the two sizes 2 and 3 lie on different sides of 0.](figs/04-en.svg)

$$|x-y|=|y-x|$$

Now Oliver's idea can be stated without a tablecloth. He wanted to count the movements with their signs, $1.5$ and $-0.1$, and that makes $1.4$. This number is good for something: it says where the ferry is in the end. But Fenoth does not sell where you are. If she did, then a trip across the river and back would cost nothing. Oliver asked whether this could be arranged.

It could not. So he went out to look for the shortening stop. Each trip began at $0$ and ended at $1.4$, and in between he had the lever pulled where he liked.

| Stop at | To the stop | From there to 1.4 | Together |
|---|---:|---:|---:|
| 0.7 | 0.7 | 0.7 | 1.4 |
| 1 | 1 | 0.4 | 1.4 |
| 1.5 | 1.5 | 0.1 | 1.6 |
| −0.2 | 0.2 | 1.6 | 1.8 |

For the last stop he went to the winch first, twenty metres behind the start, because nobody would expect it. The rope was not surprised. Each trip went on the bill, and by tea it had grown from sixteen pennies to seventy-eight. The ways home were not even on it. Alice wrote underneath:

::: {.verse}
**By Way of Somewhere Else**

| He tried a stop at half the way,
| And next a stop behind,
| And once he took it by surprise.
| The rope just didn't mind.
|
| "If I go there by way of here,
| It must be less," he cried.
| They pulled, and then he added up.
| It never was. He sighed.
|
| A stop that lies along the track
| Will never cost you more.
| A stop outside costs there and back,
| And Fenoth keeps the score.
:::

![Figure 5. Three stops. A stop on the way changes nothing, and a stop outside costs its piece twice.](figs/05-en.svg)

## Why no stop is shorter

Four trips prove nothing about the fifth. But now the boards can do the work. Call the first movement $x$ and the second one $y$, with their signs. For the two pieces on the bill they were $1.5$ and $-0.1$. The ferry ends up at $x+y$ from the start, and Fenoth charges for $|x|+|y|$.

Each number lies between minus its size and its size. This is all that you need to know:

$$\begin{gathered}-1.5\le 1.5\le 1.5\\ -0.1\le -0.1\le 0.1\end{gathered}$$

Now add the two lines. The boards allow it, because the same number added on both sides keeps the order, and two such steps can be joined. You get $-1.6\le1.4\le1.6$. So the sum is caught between $-1.6$ and $1.6$, and a number caught there has a size of at most $1.6$.

![Figure 6. Two movements, each caught between minus its size and its size. Their sum is caught between the sums.](figs/06-en.svg)

Nothing in these lines depends on $1.5$ or on $0.1$. For all $x$ and $y$ the same addition gives

$$-(|x|+|y|)\ \le\ x+y\ \le\ |x|+|y|,$$

and therefore

$$|x+y|\le|x|+|y|.$$

This is the **triangle inequality**. In a meadow it says that a side of a triangle is never longer than the other two sides together, and that is where the name comes from. On a rope the triangle has been folded flat. When are the two sides equal? If both movements go the same way, or one of them is $0$, nothing is lost: $|3+2|=5$ and $3+2=5$. If they go against each other, something is lost: $|5-2|=3$, but $5+2=7$. A traveller who changes his mind pays for it twice, there and back.

The rule is useful to people without a ferry. A carpenter puts two planks end to end, and each may be wrong by a millimetre. One is a little too long, the other a little too short, and how wrong is the table? By two millimetres at most, whatever the signs are. Whoever adds things that are nearly right leans on this rule.

It also gives a clean way to say "near". The sentence $|x-c|<r$ means that $x$ is less than $r$ away from $c$, on either side, and so it means the same as $c-r<x<c+r$. If the ferry must be less than $3$ metres from the mark at $100$ metres, it must be between $97$ and $103$.

![Figure 7. A window round c. The two sentences |x - c| < r and c - r < x < c + r say the same.](figs/07-en.svg)

It works for things that are wrapped up, too. The sentence $|2x-5|<3$ says that $-3<2x-5<3$. Add $5$ everywhere, and you get $2<2x<8$. Halve, and you get $1<x<4$.

## The road so far

![Figure 8. From a bill to a rule for all detours.](figs/08-en.svg)

Oliver paid. He asked for the bill as a souvenir, for it was the most thorough piece of work he had ever done. Fenoth wiped the boards with her sleeve, as she did each evening, and hummed:

::: {.verse}
**The Eleven Boards**

| Add me before, add me behind,
| The sum will be the same.
| Add nought to me, and you will find
| I still have my old name.
|
| A minus turns the line about,
| And last is now ahead.
| A second minus turns it back,
| And no more need be said.
|
| Eleven boards for all we do,
| We keep them clean and dry.
| One nail is left without a board,
| And no one tells us why.
:::

Alice was looking at the twelfth nail. Sums and products of fractions are fractions, she thought, and fractions stand in good order. So the fractions alone obey all eleven boards. And yet there is no fraction whose square is $2$, and so on a rope of fractions the gate at the landing has no mark. Then nothing that follows from the eleven boards can ever promise a mark there, for they are just as content with a rope that has the hole. What would have to be written on a twelfth board, so that no such hole can be left?

## The mathematical secret

> An **ordered field** is a set with two operations $+$ and $\cdot$, two different members $0$ and $1$, and an order $<$ such that for all $x,y,z$:
>
> **Adding.** $x+y=y+x$ and $(x+y)+z=x+(y+z)$; $x+0=x$; each $x$ has a $-x$ with $x+(-x)=0$.
>
> **Multiplying.** $xy=yx$ and $(xy)z=x(yz)$; $x\cdot1=x$; each $x\ne0$ has an $x^{-1}$ with $x\,x^{-1}=1$.
>
> **Both.** $x(y+z)=xy+xz$.
>
> **Order.** Exactly one of $x<y$, $x=y$, $y<x$ holds; if $x<y$ and $y<z$, then $x<z$; if $x<y$, then $x+z<y+z$; if $x<y$ and $0<z$, then $xz<yz$.
>
> **Consequences.** $0\cdot x=0$. If $x<y$ and $z<0$, then $xz>yz$. Always $x^2\ge0$, and $1>0$. If $0<x<y$, then $0<\frac1y<\frac1x$.
>
> **Absolute value.** $|x|=x$ for $x\ge0$ and $|x|=-x$ for $x<0$. **Triangle inequality:** $|x+y|\le|x|+|y|$, and with a stop $z$: $|x-y|\le|x-z|+|z-y|$.

How to read the signs: $x^{-1}$ is the partner of $x$ for multiplying, also written $\frac1x$. The sign $\le$ means "smaller or equal". The last rule about $\frac1x$ is the rule of the shared cake: more guests, smaller pieces. The form with the stop is the same rule as before, with the movements $x-z$ and $z-y$, whose sum is $x-y$.

Both $\mathbb Q$, the set of the fractions, and the real numbers are ordered fields. The switch with $1+1=0$ is a field that has no order. Why is $0\cdot x=0$? Because $0\cdot x=(0+0)\cdot x=0\cdot x+0\cdot x$, and now take one $0\cdot x$ away from both sides.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ordered field | Eleven boards | Know what you may do |
| Factor below $0$ | Half a turn about $0$ | Turn the sign $<$ round in time |
| $1+1=0$ | The light on the stairs | See that an order is not free of charge |
| $\lvert x-y\rvert$ | The way between two marks | Measure without a direction |
| Triangle inequality | A stop outside costs double | Add errors safely |
| $\lvert x-c\rvert<r$ | A window round $c$ | Say "near" in numbers |

## Think about it

1. A ferry goes from $-3$ by way of $6$ to $4$. How long is the way, how long is the straight way, and which piece was paid twice?
2. Oliver solves $-4x<12$ and gets $x<-3$. Test his answer with $x=0$, and repair it.
3. For which numbers $x$ and $y$ is $|x+y|$ exactly $|x|+|y|$?

::: {.answers}
**Answers.** 1. The way is $9+2=11$, and the straight way is $7$. The piece from $4$ to $6$ was paid twice, and $11-7=2\cdot2$. 2. For $x=0$ we have $0<12$, which is true, but $0<-3$ is false. He multiplied by $-\frac14$ and forgot to turn the sign round. The answer is $x>-3$. 3. When $x$ and $y$ have the same sign, or when at least one of them is $0$.
:::

## History notes

**The rule in the oldest schoolbook.** In Book I of the Elements, Euclid proves as Proposition 20: "In any triangle the sum of any two sides is greater than the remaining one." He does not leave it to common sense. He lays the second side in one line with the first, and shows that the angle opposite this long line is the larger one. Heron of Alexandria, who lived in the first century, used the same proposition to find the shortest way from one point to another that must touch a given line. The best way meets the line and leaves it at equal angles. Of all the ways with a stop, it is the one that wastes the least.

*Source: D. E. Joyce, Euclid's Elements, Book I, Proposition 20, with the guide, Clark University.*

**Boards for all numbers.** In 1900 David Hilbert did not build the real numbers out of the fractions, as others had done before him. He wrote down what they have to obey, in eighteen axioms. An axiom is a rule that is laid down and not proved. Sixteen of them say what we now call an ordered field. He counted in his own way, so his sixteen say no more than the eleven boards of the ferry house. Two axioms were left over, and one of them, the axiom of completeness, asks for what the fractions cannot give. The empty nail in the ferry house is waiting for something of that kind.

*Source: J. J. O'Connor and E. F. Robertson, "The real numbers: Stevin to Hilbert", MacTutor History of Mathematics Archive.*
