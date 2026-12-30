---
title: The King's Tide Table
form: 2
quote: "I asked for the depth of the water. I can now tell you the depth of the mud."
by: "The King of Topolia, at one in the morning"
---

The King of Topolia liked to go sailing at night, because in the dark nobody could see that he was seasick. For this he needed a tide table. The harbour is shallow, and a royal barge with a throne on it goes deep.

So he ordered from Ascoli a machine that tells the depth of the water for every hour of a day. Ascoli built one, found it a little wrong, and built a better one. Soon there was a whole row of tide machines, numbered $1$, $2$, $3$ and so on. Oliver was sent to test them. He measured the water at eight in the morning, at noon and at six in the evening. Machine $1$ was wrong all three times. From machine $3$ on, every machine was exactly right at all three hours. Oliver tested up to machine $12$, wrote "perfect" on the box and sent it to the palace.

At one o'clock in the following night the King sat in the mud. The machine had promised a metre of water more than there was.

Oliver tested the later machines at one o'clock too. From machine $24$ on, all of them were right. How can a row of machines get every hour right in the end, and still never give the King one machine that he can trust?

![Figure 1. The royal barge at one o'clock. The dashed line is the water that machine 12 had promised.](figs/01-en.svg)

::: {.verse}
**The Royal Barge**

| The King set out at one o'clock
|     With lanterns, harp and cheese.
| The table promised, by the dock,
|     Deep water, if you please.
|
| The barge went forward with a cough
|     And sat down on the mud.
| The cheese rolled out, the wig came off,
|     The harp fell with a thud.
|
| "The table," said the clerk, "is right
|     At eight, at noon, at six."
| "How nice," the King replied. "Tonight
|     It's one. I'm in a fix."
:::

## The mountain that walks away

Alice did not test the machines at three hours. She drew the error of each machine for the whole day, and there was the culprit. Every machine had a mountain in its error, exactly one metre high. For machine $n$ the top stood at the hour $\frac{12}n$, and the mountain ended at the hour $\frac{24}n$. After that the error was $0$ for the rest of the day.

| Machine | Error at 8 | at 12 | at 18 | Largest error of the day | It happens at |
|---|---:|---:|---:|---:|---|
| 1 | 0.67 m | 1 m | 0.50 m | 1 m | 12 o'clock |
| 2 | 0.67 m | 0 | 0 | 1 m | 6 o'clock |
| 3 | 0 | 0 | 0 | 1 m | 4 o'clock |
| 12 | 0 | 0 | 0 | 1 m | 1 o'clock |
| 720 | 0 | 0 | 0 | 1 m | 1 minute after midnight |

![Figure 2. The errors of machines 1, 2, 3 and 12. The dashed lines are Oliver's three tests. The mountain gets narrow and moves to the left, but it keeps its height.](figs/02-en.svg)

Choose any hour after midnight and wait there. The mountain comes past, and then it is gone for ever. So the errors converge to $0$ at each single hour, and at midnight itself they are $0$ anyway. In the last tale this had a name, **pointwise convergence**: we stay at one input and look at one machine after the other. The machines passed every test of this kind. Oliver could have tested a million hours, and from some machine on all of them would have been perfect. The mountain would have stood between midnight and his first test.

![Figure 3. For each hour, the first machine from which on the error is 0. Near midnight the numbers grow above every bound. At midnight itself the error is always 0, so the number is 1.](figs/03-en.svg)

## Two decrees

The King, still a little damp, issued two decrees about tide machines. A clerk who was paid by the word was very disappointed, because both had nearly the same words.

| | First decree | Second decree |
|---|---|---|
| It says | For each hour there is a number from which on all machines are right within a hand's breadth at this hour | There is a number from which on all machines are right within a hand's breadth at each hour |
| Chosen first | The hour. The number may be different for each hour | The number. It must serve all hours |
| The name | Pointwise convergence | Uniform convergence |
| A mountain one metre high | allowed | forbidden |

Only the order is different. In the first decree every hour has a private number. In the second there is one number for the whole day. The King allows an error of a hand's breadth. Somebody else may allow only a hair's breadth, or less. If the second decree can be kept for each allowed error, however small, the row **converges uniformly**. The allowed error is usually called $\varepsilon$, and the number is called $N$. The decree then says: for each $\varepsilon>0$ there is an $N$ such that for all $n\ge N$ and all inputs $x$ the answer $f_n(x)$ is less than $\varepsilon$ away from $f(x)$.

Try it with the machines $\frac xn$, with inputs from $0$ to $1$. They should come to $0$. Let the allowed error be $\varepsilon=0.1$. The answer of machine $11$ is at most $\frac1{11}$, which is less than $0.1$, and the later machines give even less. So $N=11$ serves all inputs. For $\varepsilon=0.01$ take $N=101$.

## A ruler for whole machines

In a picture the second decree is easy to see. Draw the graph that you want. Draw a band round it that reaches up by $\varepsilon$ and down by $\varepsilon$. A machine is good if its whole graph runs inside the band.

![Figure 4. The true tide in the middle, and a band round it. The blue machine stays in the band all day. The orange one is out of it for a short time, and that is enough.](figs/04-en.svg)

So we have found a ruler that measures the distance between two whole machines. Go through all inputs, look at the gap between the two answers, and take the largest gap. This is the distance $d(f,g)$. Uniform convergence says that the distance from $f_n$ to $f$ goes to $0$. The tide machines have the distance $1$ metre from the truth, every one of them. By this ruler, the row never came any nearer.

Here are two other rows, with inputs from $0$ to $1$.

![Figure 5. The band reaches one quarter up and one quarter down from the limit. On the left the graph of x/n is inside from machine 5 on. On the right the band lies round 0, and at the input 1 it stands round 1. Each graph of the row x, x², x³ leaves it.](figs/05-en.svg)

The machine $\frac xn$ has its largest gap from $0$ at the input $1$, and it is $\frac1n$. So the distance goes to $0$, as we saw. The machine $x^n$ is compared with the limit that we hung on the hook in Tale 12.1: $0$ below $1$, and $1$ at the input $1$. At the input $1$ the gap is $0$. Below $1$ the gap is $x^n$, and beside $1$ it comes as close to $1$ as you like. For $x^2$ it is $0.810$ at $0.9$, then $0.980$ at $0.99$, then $0.998$ at $0.999$.

There is no largest gap here, because $1$ is never reached. In such a case we take the smallest number that no gap exceeds. It is called the **supremum**, written $\sup$, and here it is $1$. When a largest gap exists, the supremum is that gap. So each machine $x^n$ has the distance $1$ from the limit, and this row does not converge uniformly.

What spoils it is only the crowd of inputs beside $1$. If the inputs go from $0$ to $0.9$ and no further, the largest gap is $0.9^n$, and from machine $44$ on it is below $\frac1{100}$ for all of them.

## Three planks

Now we can answer the question with which this chapter began, and say what the King wins by his second decree. **If continuous machines converge uniformly, the limit is continuous too.** It has no jump.

Here is the reason, with the tide. Let $f$ be the limit of the row. We want to know that $f$ does not jump at noon. So somebody asks us to stay within $3$ centimetres of the value at noon. Choose one machine $f_N$ that is less than $1$ centimetre away from $f$ at every hour. This machine is continuous. So there is a short time round noon in which its answer moves by less than $1$ centimetre. Now take any time $t$ in that short time, and walk from $f(t)$ to $f$ at noon over three planks.

![Figure 6. From f at the time t to f at noon. Each plank is shorter than 1 centimetre, so the whole way is shorter than 3 centimetres.](figs/06-en.svg)

The first plank goes from the limit to the machine $f_N$ at the time $t$. The second stays on the machine and goes to noon. The third goes back to the limit. Each is less than $1$ centimetre, so $f(t)$ is less than $3$ centimetres away from the value at noon. If somebody allows only a smaller error, make the planks shorter: a third of the error for each.

Where did we need the second decree? At the first plank. We chose the machine first and the time $t$ afterwards. If each time had its own private number, our machine might be too early for $t$. Try it with the row $x^n$ at the input $1$, and choose machine $44$. At $0.999$ it still says $0.96$, but the limit says $0$ there. The first plank is almost as long as the whole jump.

So a jump in the limit proves that a row of continuous machines did not converge uniformly. Oliver wanted to turn this round: no jump, therefore uniform. The tide machines say no. Their errors converge to $0$ at each hour, and nothing is smoother than the constant $0$. Yet the King sat in the mud.

## A library that loses no machine

In Chapter 11 there was a place with holes in it. In the Kingdom of Fractions the numbers $1$, $1.4$, $1.41$, $1.414$ and so on crowd together more and more, but the point where they want to go, the root of $2$, is not a fraction. A place is called complete, for its ruler, if every row that crowds together like this has a limit in the place.

Can a library lose a machine in this way? Suppose that continuous machines with real numbers as answers crowd together by our ruler. Then at each single input the answers crowd together. The real numbers have no holes, so these answers have a limit, and the limits at all inputs make up a machine $f$. Is $f$ also the limit by our ruler? Say that from machine $50$ on, any two machines differ by at most $1$ centimetre at every input. Look at machine $50$ and at one input. The answers of all later machines lie within $1$ centimetre of its answer, so their limit does too. The same is true at every other input. So machine $50$ is within $1$ centimetre of $f$ everywhere, and so is each later machine. For $1$ millimetre we start at a later number. The convergence is uniform, and the three planks say that $f$ is continuous. It stands in the library already.

![Figure 7. On the left a row of fractions crowds round a hole. On the right a row of continuous machines crowds round a machine that is in the library.](figs/07-en.svg)

People rely on the second decree every day without reading it. The sine of an angle $x$ cannot be found exactly with a few multiplications, but a small computer can use $x-\frac{x^3}6+\frac{x^5}{120}$ in its place. For every angle from $0$ to a right angle the error is less than $0.005$. (The angle is measured in radians, by the length of its arc on a circle of radius $1$. A right angle is about $1.571$.) One bound holds for all angles, so the person who uses it does not have to ask which angle is a dangerous one.

## The road so far

![Figure 8. From the barge in the mud to the limit without a jump.](figs/08-en.svg)

Ascoli went back to his workbench. From now on he threw a tide machine away if its error rose above a hand's breadth anywhere in the day, however short the time, and before the month was over the King had a table that he could trust. The clerk copied the decrees for the wall of the harbour office and added some words at his own expense.

::: {.verse}
**The Two Decrees**

| The first decree gave every hour
|     A number of its own.
| A mountain, tall as any tower,
|     Went by and stayed unknown.
|
| The second said: one number, set
|     For day and night as well.
| Then hills may stay, if they forget
|     How high they used to swell.
|
| And if three planks are short and strong,
|     You cross and do not fall.
| The limit has no jump, however long
|     You look for one at all.
:::

A day has a beginning and an end. The next order on Ascoli's desk came from a country with a road that never ends. If somewhere far away there is always an error, must we throw the whole map away?

## The mathematical secret

> **Definition.** Let $X$ be a set, $Y$ a metric space with the distance $d$, and $f_n,f\colon X\to Y$. The sequence $f_n$ **converges uniformly** to $f$ if for each $\varepsilon>0$ there is an $N$ with $d(f_n(x),f(x))<\varepsilon$ for all $n\ge N$ and all $x\in X$.
>
> **The uniform metric.** $\rho(f,g)=\displaystyle\sup_{x\in X}\min\{d(f(x),g(x)),1\}$. Uniform convergence is convergence for $\rho$.
>
> **Theorem.** Let $X$ be a topological space. If each $f_n$ is continuous and $f_n\to f$ uniformly, then $f$ is continuous. So $C(X,Y)$ is closed in $Y^X$ with the uniform metric.
>
> **Theorem.** If $Y$ is complete, then $Y^X$ and $C(X,Y)$ are complete for the uniform metric.

How to read the signs: $\min\{d,1\}$ is the smaller of the two numbers. It cuts each gap off at $1$, because on some libraries the gaps between two functions grow without end, and a distance must be a number. For small distances the cut changes nothing. The letter $d$ is here the ruler of $Y$, and $\rho$ is the ruler for functions that was called $d(f,g)$ in the story. There no cut was needed: a continuous function on a compact set of inputs, such as a day with both its ends, is bounded and has a largest value.

Each uniform limit is also a pointwise limit. The other way is false, for $x^n$ and for the mountain. The space $X$ does not have to be compact in the two theorems.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pointwise, not uniform | A mountain that walks to midnight | Distrust tests at single points |
| Uniform convergence | One number for the whole day | Promise something for all inputs |
| Distance of two functions | The band round a graph | Make a library into a place with a ruler |
| Supremum | The gaps 0.810, 0.980, 0.998 and so on | Measure when no gap is the largest |
| Continuous limit | Three planks | Know that a limit has no jump |
| Completeness | The right half of Figure 7 | Find new functions as limits |

## Think about it

1. The King decides that he will only sail after six in the morning. Do the tide machines of the story converge uniformly now?
2. In the proof with the three planks, we used only one machine $f_N$ of the row. Why was the rest of the row there at all?
3. Each tide machine is changed so that its mountain at the hour $\frac{12}n$ is only $\frac1n$ metre high. Is the row uniformly convergent, and does the King's harbour master need to know where the mountain is?

::: {.answers}
**Answers.** 1. Yes. The mountain of machine $n$ ends at the hour $\frac{24}n$. From machine $4$ on this is six o'clock or earlier, so all errors after six are $0$, and one number serves all these hours. 2. The rest of the row is there because somebody may allow only a smaller error. For $3$ centimetres one machine is enough, but for $3$ millimetres we need a better one, and the row has one for each allowed error. 3. Yes, the largest error is $\frac1n$ metre and goes to $0$. The harbour master needs to know only this one number. He does not need the place of the mountain, and this is what makes a uniform bound so useful.
:::

## History notes

**An exception to Cauchy.** In a textbook of his time Cauchy stated that a convergent sum of infinitely many continuous functions is continuous. Niels Henrik Abel wrote in a footnote that the theorem seemed to him to have exceptions, and he gave one: the series $\sin x-\frac12\sin2x+\frac13\sin3x$ and so on, which jumps at each odd multiple of $\pi$. The word uniform came later. George Stokes in 1847 and Philipp von Seidel in 1848 described the idea in print, and Cauchy did so in 1853. Karl Weierstrass had written of it before them, in 1841, and through him the idea and its name became known to everybody. Until then the two decrees had often been read as one.

*Source: "Œuvres complètes de Niels Henrik Abel", volume 1, footnote to the paper on the binomial series; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (U)", which quotes G. Birkhoff and E. Kreyszig.*

**A machine that draws the tide.** Tide tables were once worked out by hand. In 1872 Lord Kelvin suggested that a machine could do it, and Edward Roberts had a part in building the first one. A cord runs over and under a set of pulleys. Each movable pulley goes up and down like one simple tide, the cord adds all these movements, and a pencil at its end draws the curve on a turning drum. When it is set for a port, the machine runs off the tides of a whole year. Its answer is a whole function, drawn on paper.

*Source: "Tide", Encyclopædia Britannica, 11th edition, 1911.*
