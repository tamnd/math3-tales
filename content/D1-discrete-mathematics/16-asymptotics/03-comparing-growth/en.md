---
title: Who Wins in the Long Run
form: 2
quote: "To lead at breakfast proves only that one has had breakfast."
by: "The umpire of the harbour regatta, with his mouth full"
---

At eight o'clock in the morning the pilot fired the gun, missed the gull, and the regatta began. Five boats took part, and no sailor was on board, for in this regatta the ways of working raced each other. Each boat had a rule painted on its sail. The rule says how much work a way of working has with $n$ things, and the boat had to be exactly that many metres from the starting line after $n$ minutes.

| Boat | Rule on the sail | Metres after $n$ minutes |
|---|---|---|
| Steady | 240 metres in each minute | $240n$ |
| Square | the number of minutes, times itself | $n^2$ |
| Doubler | is one metre past the line at the start, and doubles its distance in each quarter of an hour | $2^{n/15}$ |
| Snail | one metre more whenever the number of minutes has doubled | $\log_2n$ |
| Tired | one metre in the first minute, half a metre in the second, a third in the third, and so on | $1+\frac12+\frac13+\dots+\frac1n$ |

"We need not wait for the end," said Oliver at nine o'clock. "Steady has won."

## The long morning

He had good reasons. At nine, Steady was more than 14 kilometres away, and Square not even 4. Doubler had gone 16 metres. The Snail and Tired could still be touched from the quay with an oar.

| Time | Steady | Square | Doubler |
|---|---:|---:|---:|
| 8 o'clock | 0 | 0 | 1 |
| 9 o'clock | 14 400 | 3600 | 16 |
| 10 o'clock | 28 800 | 14 400 | 256 |
| 11 o'clock | 43 200 | 32 400 | 4096 |
| 12 o'clock | 57 600 | 57 600 | 65 536 |
| 1 o'clock | 72 000 | 90 000 | 1 048 576 |
| 2 o'clock | 86 400 | 129 600 | 16 777 216 |

Steady led for the whole morning. At three minutes before noon Doubler went past it, and at noon Square drew level. At one o'clock Steady was the last of the three, and it has never come forward again.

![Figure 1. The three fast boats from the start until a little after noon.](figs/01-en.svg)

![Figure 2. The same three boats at one o'clock, drawn to scale.](figs/02-en.svg)

At a quarter past three Doubler was more than 536 000 kilometres away, which is further than the Moon. The pilot wrote "out of sight" in the harbour book and refused to tow it home.

::: {.verse}
**Steady**

| At nine o'clock he led the race,
| At ten he led the race again.
| At noon he fell to second place,
| And Steady has not led since then.
|
| But he who adds the same each time
| Is caught by him who multiplies.
| So when you hear the noon bell chime,
| Look back before you give the prize.
:::

## One more minute

Was that luck, or did it have to be so? Between Square and Steady the reason is short. Square makes $n$ times $n$ metres and Steady 240 times $n$. As soon as $n$ is larger than 240, Square is in front.

Between a doubling and a power it is not so simple. Take $2^n$ against $n^3$, so a boat that doubles each minute against a cube. After nine minutes the cube is still well in front, with 729 metres to 512. After ten it is 1000 to 1024. To see that the cube never comes back, Alice asked what one more minute does to each of them. The doubling multiplies its distance by 2, always. The cube goes from $n^3$ to $(n+1)^3$, so its distance is multiplied by

$$\left(\frac{n+1}n\right)^3=\left(1+\frac1n\right)^3$$

From minute 3 to minute 4 this factor is about 2.37. From minute 10 to minute 11 it is $1.1^3=1.331$, and it sinks further, because $\frac1n$ becomes smaller. So from the tenth minute on, the doubling gains on the cube with each minute, and by a factor of at least $2:1.331$, which is more than 1.5. Whoever multiplies his lead by 1.5 again and again gets a lead as large as you like.

![Figure 3. The factor of one more minute. For the doubling it is always 2, and for the cube it sinks towards 1. At $n=1$ the cube has the factor 8, which lies above the picture.](figs/03-en.svg)

The reason did not need the number 3. The tenth power $n^{10}$ leads against $2^n$ for a long time, but its factor $\left(1+\frac1n\right)^{10}$ sinks towards 1 as well. As soon as it is below 2, the lead begins to melt, and at $n=59$ it is gone. The number 2 is not needed either. A boat that grows by one hundredth in each minute has the factor 1.01, and in the long run it beats each power.

How can one say this for any two accounts? Take $f(n)=1000n$ and $g(n)=n^2$. Their quotient is $\frac{1000}n$. Name a positive number, for example $0.01$: as soon as $n$ is more than 100 000, the quotient is below it and stays there. If this happens for each positive number, however small, then we say that $g$ **grows faster** than $f$. A bigger factor in front of $f$ only makes it happen later.

## Who is faster still?

A fixed base can be beaten as well. The product $n!=1\cdot2\cdot3\cdots n$ is multiplied by $n$ in minute $n$. In minute 3 that is already more than 2, in minute 101 it is more than 100, and so it leaves $2^n$ and $100^n$ behind in the end. And $n^n$ is faster still, since in $n!$ the factors are $1,2,\dots,n$ and in $n^n$ each of them is $n$. Even the first factor alone makes the quotient $\frac{n!}{n^n}$ at most $\frac1n$.

![Figure 4. How many digits each kind has for $n=100$.](figs/04-en.svg)

What does this mean for work? Take a computer that does a billion steps in a second. In the table "ns" is a billionth of a second.

| Steps | $n=10$ | $n=100$ | $n=1000$ | $n=1\,000\,000$ |
|---|---:|---:|---:|---:|
| $\log_2n$ | 3 ns | 7 ns | 10 ns | 20 ns |
| $n\log_2n$ | 33 ns | 664 ns | 10 000 ns | 0.02 seconds |
| $n^2$ | 100 ns | 10 000 ns | 0.001 seconds | 17 minutes |
| $n^3$ | 1000 ns | 0.001 seconds | 1 second | 32 years |
| $2^n$ | 1000 ns | $4\cdot10^{13}$ years | far longer | far longer |

With ten things all of them are done before you have blinked. With a hundred things, a computer that is a thousand times as fast would still need $4\cdot10^{10}$ years for $2^n$ steps.

## The two that hardly move

At noon the Snail was still in the harbour. After 240 minutes it had gone 7.9 metres. It needs 8 minutes for 3 metres, 16 minutes for 4 and 256 minutes for 8, because each further metre doubles the minutes. So $m$ metres take $2^m$ minutes, and for 20 metres it needs more than a million. This is the race of the morning again, the doubling $2^m$ against $m$, and we know who wins: $\log_2n$ grows more slowly than $n$. Even the cube of 20 is only 8000, far below that million. In the same way $m^k$ is beaten by $2^m$, and so each power $(\log_2n)^k$ grows more slowly than $n$.

![Figure 5. The Snail goes one metre further each time the minutes double.](figs/05-en.svg)

If the Snail went one metre each time the minutes become ten times as many, it would be a logarithm to the base 10. To make something ten times as large takes about 3.32 doublings, always. So the two snails differ by the factor 3.32 and by nothing else, and in $O(\log n)$ one leaves out the base.

And Tired? Its steps become as small as you like, and Oliver was sure that it would stop somewhere. Alice put them into bundles of 1, 2, 4, 8 parts and so on.

$$1+\underbrace{\frac12}_{1\text{ part}}+\underbrace{\frac13+\frac14}_{2\text{ parts}}+\underbrace{\frac15+\frac16+\frac17+\frac18}_{4\text{ parts}}+\dots$$

Look at the bundle with 4 parts. Each part is at least $\frac18$, so together they bring at least $\frac48$, half a metre. And each part is less than $\frac14$, so together they bring less than one metre. In fact it is about 0.635. The next bundle has 8 parts, from $\frac19$ to $\frac1{16}$: at least $\frac8{16}$ and less than $\frac88$, and so it goes on. Each time the minutes double, one more bundle is full, and so Tired never stops.

After 16 minutes there are 4 bundles. So Tired has gone at least $1+4\cdot\frac12=3$ metres and at most $1+4=5$, while the Snail is at 4. In general Tired has gone at least half as far as the Snail, and never more than one metre further. It is $\Theta(\log n)$.

![Figure 6. The bundles with 1, 2 and 4 parts. Each one brings at least half a metre and at most one.](figs/06-en.svg)

## The prize

Oliver had already polished the cup for Doubler. The pilot took it out of his hand. Had nobody read the first page of the rules? A metre was a step of work, so the boat that is furthest away is the most expensive one, and the cup is for the fewest metres. At noon the Snail had gone 7.9 metres and Tired 6.1. She rowed three strokes and put the cup on Tired.

So the winner of the regatta had hardly left the quay. The Snail got the silver medal, and up to a factor it is just as good.

## The road so far

![Figure 7. From the long morning to the prize.](figs/07-en.svg)

::: {.verse}
**In Order of Arrival**

| The logarithm is the last.
| It sees plain $n$, and then
| The square, the cube go sailing past,
| And each new power of $n$.
|
| But anything that doubles will
| Leave all of them behind.
| The boat that hardly moved is still
| The one we hoped to find.
:::

On the way home Alice thought of the second book in the bottom drawer. With it, one search costs ten looks instead of a thousand. But somebody had to put a thousand boats in order first. What does that cost?

## The mathematical secret

> $g$ **grows faster** than $f$ if the quotient $\dfrac{f(n)}{g(n)}$ tends to 0: for each positive number, however small, the quotient is below it from some place on. Then $f(n)=O(g(n))$, but $g(n)$ is not $O(f(n))$.
>
> **The order:** each one grows faster than the one before it:
> $$\log_2n,\quad n,\quad n\log_2n,\quad n^2,\quad n^3,\quad2^n,\quad3^n,\quad n!,\quad n^n$$
>
> **Doubling beats powers:** each $c^n$ with $c>1$ grows faster than each power $n^k$. And $n$ grows faster than each power of $\log_2n$.
>
> **Logarithms** to two bases differ only by a factor.
>
> **Harmonic numbers:** $H_n=1+\frac12+\dots+\frac1n=\Theta(\log n)$.
>
> **Factorials:** $\log_2n!=\Theta(n\log n)$.

How to read the signs: $n!$ is "n factorial", the product of all whole numbers from 1 to $n$. In the order, $n\log_2n$ stands between $n$ and $n^2$, because $\log_2n$ passes each number but grows more slowly than $n$. And $3^n$ is $1.5^n$ times as large as $2^n$. The last line has a short reason too. A logarithm turns the product $n!$ into a sum of $n$ parts, and none is larger than $\log_2n$, so $n\log_2n$ is a lid. At least $\frac n2$ of the factors are at least $\frac n2$, so $\frac n2\log_2\frac n2$ is a floor. For $H_n$ calculus gives sharper bounds, which we take on trust here: $H_n$ lies between $\ln(n+1)$ and $1+\ln n$, where $\ln$ is the logarithm to the base $e\approx2.718$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Growing faster | Steady at one o'clock | To judge ways of working for large $n$ |
| The factor of one more minute | 2 against 1.331 | To prove who wins |
| Logarithm | The Snail and the doubled minutes | The cheapest growth in the order above |
| Harmonic number | Tired, who never stops | For work that is divided by 1, 2, 3 and so on |
| Factorial | One factor more each minute | To know when to stop trying all orders |

## Think about it

1. Put in the order of growth: $n^2$, $1.01^n$, $n^{100}$, $\log_2n$, $n!$.
2. A computer does a billion steps in a second. How large may $n$ be if $n^2$ steps have to be done in one second? And $2^n$ steps?
3. $2^{\log_2n}$ is $n$. What is $2^{\log_4n}$? May one leave out the base of a logarithm here too?

::: {.answers}
**Answers.** 1. $\log_2n$, $n^2$, $n^{100}$, $1.01^n$, $n!$. 2. Up to 31 622, since $31\,622^2$ is just below a billion. For $2^n$ only up to 29, since $2^{30}$ is already more than a billion. 3. Since $4=2^2$, $\log_4n$ is half of $\log_2n$, and so $2^{\log_4n}=\sqrt n$. In an exponent the base does matter: a factor in the exponent turns $n$ into another power.
:::

## History notes

**A race between people and bread.** In 1798 Thomas Malthus published a race of this kind. People, he wrote, double their number every 25 years if nothing stops them, while the food only grows by the same amount each time. He took 7 million people for Britain, with enough food for them. After 25 years there would be 14 million of both. After a hundred years there would be 112 million people, but food for 35 million, and 77 million would have nothing. This was a calculation with "if" in it, and Malthus went on to ask what does stop the people.

*Source: T. R. Malthus, An Essay on the Principle of Population, London 1798, Project Gutenberg, book 4239.*
