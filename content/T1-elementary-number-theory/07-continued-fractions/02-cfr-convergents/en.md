---
title: The Tower Read from the Top
form: 2
quote: "The upper floors I leave to people who like stairs."
by: "The mouse behind the skirting board"
---

There is a mouse in Urradom's workshop, and it has a taste for paper with numbers on it. It is also lazy. The tower of the two old wheels hung on the wall from the ceiling to the floor, and the mouse did not climb. In the first night it ate the lowest number. In the second night it ate the number above it, for that was now the lowest, and in the third night one more.

Such a tower is made by measuring. The large wheel of the chimes has $67$ teeth and the small one $29$. The whole part of $\frac{67}{29}$ is $2$, and it stands on the roof. The rest is turned over, and its whole part stands on the next floor, and so on until nothing is left. This gives $[2;3,4,2]$. On the third morning only the roof was still there.

Oliver mourned for the lower floors. Alice looked at what had been left on each morning, and she saw that it had always been a tower, only a shorter one. A shorter tower is a fraction too. Urradom told her thumb to wait and asked for all of them, for she had to cut wheels that day, and small wheels are cheap.

What is a tower worth when its lowest floors are gone?

## What the mouse left

On the second morning, when the paper said $[2;3]$, the tower was worth $2+\frac13=\frac73$. A large wheel with $7$ teeth and a small one with $3$ would do nearly the same work as the old pair. Here are all the mornings, the latest first. The last line is the tower that nobody had eaten yet.

| What is left | Fraction | As a decimal | Distance from $\frac{67}{29}$ |
|---|---:|---:|---:|
| $[2]$ | $\frac21$ | $2$ | $0.31034$ |
| $[2;3]$ | $\frac73$ | $2.33333$ | $0.02299$ |
| $[2;3,4]$ | $\frac{30}{13}$ | $2.30769$ | $0.00265$ |
| $[2;3,4,2]$ | $\frac{67}{29}$ | $2.31034$ | $0$ |

The upper floors carry nearly everything. If the lowest floor goes, the fraction changes by less than three thousandths, and the wheels need fewer than half as many teeth. The fractions that one gets from the upper floors of a tower are called its **convergents**, because they run together towards its number. One writes the convergent that stops at floor $n$ as $\frac{p_n}{q_n}$, and the roof is floor $0$. So $\frac{p_0}{q_0}=\frac21$, $\frac{p_1}{q_1}=\frac73$ and $\frac{p_2}{q_2}=\frac{30}{13}$.

![Figure 1. Four towers. The mouse eats from below, and each shorter tower is a fraction as well.](figs/01-en.svg)

![Figure 2. The distance from the true ratio 67/29. Each new floor makes the bar much shorter, and the last one leaves none.](figs/02-en.svg)

Look at the third column. The first convergent is too small, the second is too large, the third is too small again. We shall soon see why this must be so.

## A rule that does not go down to the cellar

To work out a tower, one begins on its lowest floor and climbs. If somebody then hangs one more floor under it, everything has to be done again from the new cellar. Oliver had done it four times, and he had begun to understand the mouse.

There is a quicker way, and it goes from the top to the bottom like the tower itself. Write down the floors in a row. To get the next numerator, multiply the new floor by the last numerator, and add the numerator before that. With the denominators do the same.

| Floor | | | $2$ | $3$ | $4$ | $2$ |
|---|---:|---:|---:|---:|---:|---:|
| $p$ | $0$ | $1$ | $2$ | $7$ | $30$ | $67$ |
| $q$ | $1$ | $0$ | $1$ | $3$ | $13$ | $29$ |

For the floor $4$ the rule gives $4\cdot7+2=30$ above and $4\cdot3+1=13$ below. For the last floor it gives $2\cdot30+7=67$ and $2\cdot13+3=29$. The two columns on the left, $0,1$ and $1,0$, are there so that the rule has something to hold on to at the start. They make the roof come out right: $2\cdot1+0=2$ and $2\cdot0+1=1$.

![Figure 3. The rule on the back of a bill: the new floor times the last number, plus the number before it.](figs/03-en.svg)

## Why the rule is right

Cut a hole in the tower. Leave the two upper floors as they are, and hang under them one single number $t$, which stands for all that is below:

$$2+\frac{1}{\displaystyle 3+\frac{1}{t}}$$

Work it out in two steps. First $3+\frac1t=\frac{3t+1}{t}$. Turned over, this is $\frac{t}{3t+1}$. Then

$$2+\frac{t}{3t+1}=\frac{2(3t+1)+t}{3t+1}=\frac{7t+2}{3t+1}.$$

Look at the numbers that have come out. The $7$ and the $3$ are the last convergent, and the $2$ and the $1$ are the one before it. The upper floors know nothing about $t$, and yet they already say what to do with it: times the last, plus the one before the last.

Now put something in the hole. If $t$ is the floor $4$, we get $\frac{7\cdot4+2}{3\cdot4+1}=\frac{30}{13}$, and this is the rule. If a floor $2$ hangs under the $4$, then $t$ is $4+\frac12=\frac92$, and the same formula gives $\frac{67}{29}$, the whole tower. This is why the next step works too. To put $4+\frac1t$ in the place of $4$ changes $7\cdot4+2$ into $7\cdot4+2+\frac7t$ and $3\cdot4+1$ into $3\cdot4+1+\frac3t$. Multiply above and below by $t$, and there stands $\frac{30t+7}{13t+3}$. Again it is the last convergent times $t$, plus the one before. Nothing in this step uses the numbers $2$, $3$ and $4$. With other floors the letters change and the step stays, so the rule holds on every floor of every tower.

![Figure 4. The tower with a hole. All that hangs below the floor 3 is one number t.](figs/04-en.svg)

::: {.verse}
**The Mouse and the Tower**

| A mouse ate the four and a mouse ate the two,
|     And Oliver sat down to weep.
| "Don't cry," said the tower, "the upper floors do.
|     The cellar was never so deep.
|
| Thirty by thirteen is what you had left
|     When only the two had been eaten,
| And, seeing how little it lost by the theft,
|     A tower like that is not beaten."
:::

## Neighbours miss each other by one tooth

Take two neighbours in the row, for example $\frac{7}{3}$ and $\frac{30}{13}$, and multiply crosswise: $30\cdot3=90$ and $7\cdot13=91$. The two products differ by $1$. With the next pair it is the same, $67\cdot13=871$ and $30\cdot29=870$. And with the first pair, $7\cdot1=7$ and $2\cdot3=6$.

| Neighbours | Crosswise | Difference |
|---|---|---:|
| $\frac21$ and $\frac73$ | $7\cdot1-2\cdot3$ | $+1$ |
| $\frac73$ and $\frac{30}{13}$ | $30\cdot3-7\cdot13$ | $-1$ |
| $\frac{30}{13}$ and $\frac{67}{29}$ | $67\cdot13-30\cdot29$ | $+1$ |

It comes from the rule. Write $30$ as $4\cdot7+2$ and $13$ as $4\cdot3+1$. Then

$$30\cdot3-7\cdot13=(4\cdot7+2)\cdot3-7\cdot(4\cdot3+1).$$

The part $4\cdot7\cdot3$ stands on both sides and goes away. What remains is $2\cdot3-7\cdot1$, and this is the difference of the pair before, with the opposite sign. The floor $4$ has dropped out altogether. So whatever numbers stand on the floors, each pair has the difference of the last pair turned round. It starts with $1$, and it can never become anything but $1$ or $-1$.

From this small fact three things follow.

*The neighbours are near.* Two fractions differ by their crosswise difference divided by both denominators. So $\frac73$ and $\frac{30}{13}$ differ by $\frac1{3\cdot13}=\frac1{39}$, and the next two by $\frac1{13\cdot29}=\frac1{377}$. With whole numbers above, two different fractions with these denominators can't be nearer to each other. And because the sign changes at each step, the row goes up, then down, then up, by a smaller step each time.

*No convergent can be made shorter.* If a whole number went into $30$ and into $13$, it would go into $30\cdot3-7\cdot13$ too, and that is $-1$. Only $1$ goes into $-1$. So numerator and denominator are always **coprime**, that is, their only common divisor is $1$.

*An equation solves itself.* When Urradom has put the two wheels together, she asks how far she must turn the large one so that the small one stands exactly one tooth further than before, and not a hair more. After $x$ full turns, $67x$ teeth of the large wheel have gone by. The small wheel has made $y$ full turns and one tooth more, if $67x=29y+1$. The table has the answer already, in its last line: $x=13$ and $y=30$.

![Figure 5. After 13 turns of the large wheel, 871 teeth have gone by. That is 30 turns of the small wheel and one tooth.](figs/05-en.svg)

There are more answers, and one finds them by adding full rounds. After $29$ more turns of the large wheel and $67$ more of the small one, everything stands as before. So $(42,97)$ is an answer too, and $(71,164)$. If she wants to move five teeth instead of one, she takes five times as much, $x=65$ and $y=150$, and may then take away $29$ and $67$ again.

One condition is necessary. The two numbers of teeth must be coprime. With $134$ and $58$ teeth, both even, only an even number of teeth can go by, and no number of turns gives a surplus of one.

## The road so far

![Figure 6. From the mouse to an equation that is solved without a search.](figs/06-en.svg)

The upper floors decide nearly everything. Each lower floor only corrects what stands above it, and the corrections become smaller very quickly. On the way each wheel shows how the next one is made.

::: {.verse}
**The Rule**

| The floor times the last and the one just before:
| That's all that you need for the following floor.
| You do it on top and you do it below,
| And that is as much as you will have to know.
|
| Now multiply crosswise the last and the new:
| They miss by a one, and they always will do.
| A plus and a minus, a minus, a plus,
| Too much and too little, with hardly a fuss.
:::

In the fourth night the mouse ate the roof as well, and then it slept for two days. Urradom sighed and set up a new strip, for a number that a customer had brought. She wrote and wrote. The paper had reached the ground long ago, it went across the workshop and out at the door, and she was still writing. If a tower has no lowest floor, where does a mouse begin?

## The mathematical secret

> **Convergents.** For a continued fraction $[a_0;a_1,a_2,\dots]$ put
>
> $$\begin{gathered}p_{-2}=0,\quad p_{-1}=1,\quad q_{-2}=1,\quad q_{-1}=0,\\p_n=a_np_{n-1}+p_{n-2},\qquad q_n=a_nq_{n-1}+q_{n-2}.\end{gathered}$$
>
> **Theorem 1.** Then $[a_0;a_1,\dots,a_n]=\dfrac{p_n}{q_n}$. More generally, for each $t>0$,
>
> $$[a_0;a_1,\dots,a_{n-1},t]=\frac{t\,p_{n-1}+p_{n-2}}{t\,q_{n-1}+q_{n-2}}.$$
>
> **Theorem 2.** For $n\ge0$ one has $p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}$. Therefore $\gcd(p_n,q_n)=1$, and for $n\ge1$
>
> $$\frac{p_n}{q_n}-\frac{p_{n-1}}{q_{n-1}}=\frac{(-1)^{n-1}}{q_nq_{n-1}}.$$
>
> **Application.** If $a$ and $b$ are positive and coprime, and $\frac ab$ is the last convergent $\frac{p_n}{q_n}$, then $x=(-1)^{n-1}q_{n-1}$, $y=(-1)^{n-1}p_{n-1}$ solve $ax-by=1$. All solutions are $x+bt$, $y+at$ with whole numbers $t$.

The number at the foot says which floor is meant. The places $-1$ and $-2$ are the two columns on the left of the table. The sign $(-1)^{n-1}$ means $1$ when $n$ is odd and $-1$ when $n$ is even. In Theorem 1 the $t$ is the number in the hole, and it need not be whole. The solution with a negative $x$ becomes a positive one if one adds full rounds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Convergent | The tower above the bite of the mouse | A smaller fraction that is nearly right |
| The rule | Floor times the last, plus the one before | To go on without a new start |
| The number in the hole | All floors below as one number $t$ | To see why the rule holds |
| Crosswise difference | Two wheels that miss each other by one tooth | To know how near two neighbours are |
| Coprime | What goes into both goes into $1$ | No convergent can be made shorter |
| $ax-by=1$ | $13$ turns, and one tooth is over | To solve it without a search |

## Think about it

1. Make the table for the tower $[2;3,1,4]$. Which two whole numbers solve $43x-19y=1$?
2. The paper says $[2;3,4,\,?]$, and the mouse has eaten the last number, but one knows that it was at least $1$. Between which two fractions does the number lie?
3. Which tower has the smallest denominators that are possible with six floors? How do they go on?

::: {.answers}
**Answers.** 1. The numerators are $2,7,9,43$ and the denominators $1,3,4,19$. The last two give $43\cdot4-9\cdot19=172-171=1$, so $x=4$ and $y=9$. 2. The hole $t$ is at least $1$, and the number is $\frac{30t+7}{13t+3}$. For $t=1$ it is $\frac{37}{16}$, and for a very large $t$ it comes as near to $\frac{30}{13}$ as one likes. So it lies above $\frac{30}{13}$ and is at most $\frac{37}{16}$. 3. A tower in which each floor under the roof is $1$. Then each denominator is the sum of the two before it: $1,1,2,3,5,8$. These are the numbers of Fibonacci.
:::

## History notes

**A clock maker's tree.** Whoever builds clocks wants wheels with few teeth and a good ratio. In 1858 the German mathematician Moriz Stern found a tree in which all positive fractions grow, each one exactly once. Two years later the French clock maker Achille Brocot found the same tree independently of him. Each new fraction in it is made from two old ones: the numerators are added, and the denominators are added. If you do this with $\frac21$ and $\frac73$ in our tale, and add $\frac73$ again and again, you get $\frac94$, $\frac{16}7$, $\frac{23}{10}$ and $\frac{30}{13}$. After four steps you stand on the next convergent, and $4$ is the number on that floor.

*Source: Alexander Bogomolny, "Stern-Brocot Tree", Cut the Knot.*

**A fraction for the fourth root of two.** In 1711 Isaac Newton and Roger Cotes, who prepared the second edition of Newton's great book, argued about water that flows out of a hole. They needed the number whose fourth power is $2$. Newton offered $\frac65$, $\frac{13}{11}$ and $\frac{25}{21}$. Cotes gave $\frac{44}{37}$. The tower of this number begins with $[1;5,3,1,1]$, and the rule gives the convergents $1$, $\frac65$, $\frac{19}{16}$, $\frac{25}{21}$, $\frac{44}{37}$, so Cotes stood one floor lower than Newton. He had a method that finds such fractions as convergents of continued fractions, and one author suggests that this is how he came to $\frac{44}{37}$.

*Source: J. J. O'Connor and E. F. Robertson, "Roger Cotes", MacTutor History of Mathematics Archive.*
