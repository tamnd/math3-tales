---
title: The Engine with Three Digits
form: 2
quote: "I am never wrong by much. I am only wrong very often."
by: "Gilmirk, signaller in the Dark Works"
---

Nothing in the Dark Works goes up until Gilmirk has rung a bell. He sits in the signal cabin, a small box of wood and glass beside the shaft of the lift, with one lamp, one kettle, and a chair that has slowly taken his shape. He is round and in no hurry. Before he rings he needs to know one thing only, and that is the weight on the platform. The lift carries $1200$ kilograms. If there is more, an iron catch holds it fast, so nobody is hurt and nobody goes anywhere.

Gilmirk does not do sums. For this he has the counting engine, which is made of brass, stands as high as a cooker, and has a handle on its side. Its window has room for three digits. The First Surveyors, who cut these halls into the rock, had found that three digits are near enough, and Gilmirk has always thought of them as sensible people.

That morning a cast wheel of $1000$ kilograms stood on the platform. Beside it Alice and Oliver had piled up a hundred boxes of screws for the valley above, and each box weighed $4$ kilograms. Professor Abel sat on the last box but one and read his newspaper. Before anybody weighed anything, Alice wanted to know what sort of person the engine was. So she asked it for one third.

## What fits into the window

The engine turned its wheels, thought, and showed $0.333$. She multiplied this by $3$, and it showed $0.999$. It had made no slip. It had only let go of what did not fit.

The window has three wheels for the digits and a fourth, smaller one, which says where the decimal point goes. So the engine can show $1230$ and $12.3$ and $0.0123$, but not $1234$. The digits stay three, and the point may float up and down between them. Hence the name of such numbers: **floating point**. On the brass there is a rule, and Alice read it out in a low voice, as one does down there. *Calculate exactly. Then show the nearest number that fits. If two are equally near, show the larger.* This happens once at each turn of the handle.

![Figure 1. The number 1234 in the window. Three digits stay, the small wheel says that they are tens, and the 4 is lost.](figs/01-en.svg)

| Number | The window shows | Changed by | As a part of the number |
|---|---:|---:|---:|
| $\frac13$ | 0.333 | 0.00033 | 0.10 % |
| $\frac23$ | 0.667 | 0.00033 | 0.05 % |
| 1234 | 1230 | 4 | 0.32 % |
| 0.04567 | 0.0457 | 0.00003 | 0.07 % |

One number has changed by four kilograms, and another one by three hundred-thousandths. But in the last column all of them are modest. None has changed by as much as half a per cent. Is that luck?

## The same ruler again and again

Between $1$ and $10$ the engine knows $1.00$, $1.01$, $1.02$ and so on, in steps of $0.01$. Between $10$ and $100$ the steps are $0.1$. Between $100$ and $1000$ they are $1$, and above $1000$ they are $10$. It is one ruler, and only the numbers written on it change.

![Figure 2. Three times the same ruler. On the left the beginning of each one is enlarged, and there one sees the numbers that the engine has.](figs/02-en.svg)

A true number is never farther from the window than half a gap. At the beginning of each ruler the gap is a hundredth of the number, and farther along it is less than a hundredth. So the engine changes a number by at most half a hundredth, $0.5$ per cent, whether it weighs a lift or a flea. Luck has nothing to do with it.

The distance from $1$ to the next number that the engine has is its **machine epsilon**, written $\varepsilon$. Here $\varepsilon=0.01$. Half of it is the **unit roundoff** $u$, and here $u=0.005$. If the true result of one turn is $x$, the window shows

$$x\,(1+\delta),\qquad \lvert\delta\rvert\le u.$$

The small $\delta$ says by what part the number has changed. For one third it is $-0.001$, since $\frac13\cdot0.999=0.333$. A computer does nearly the same, with a longer window. It usually keeps $53$ digits of zeros and ones, and that is almost $16$ of our digits. If two numbers are equally near, it usually takes the one that ends in $0$, and not the larger one as our engine does. Its $\varepsilon$ is $2^{-52}$, about $2.2\cdot10^{-16}$.

## A hundred boxes of nothing

Now for the lift. Oliver was allowed to turn the handle, and he began with the wheel, because it was the largest thing there. The window showed $1000$. He added a box. The sum is $1004$. Its neighbours in the window are $1000$ and $1010$, and $1000$ is nearer. So the window showed $1000$. He added the next box.

![Figure 3. After the wheel the engine knows only tens. The number 1004 goes back to 1000.](figs/03-en.svg)

| Boxes added | On the platform | In the window | Lost in this turn |
|---:|---:|---:|---:|
| 0 | 1000 | 1000 | 0 |
| 1 | 1004 | 1000 | 4 |
| 2 | 1008 | 1000 | 4 |
| 50 | 1200 | 1000 | 4 |
| 100 | 1400 | 1000 | 4 |

At each turn the engine kept its promise. It lost $4$ of $1004$, which is $0.4$ per cent. But it lost them a hundred times, and always to the same side. Gilmirk looked at the window, found that $1000$ is less than $1200$, and rang the bell. The lift did not move. He rang again, a little louder, in case there had been a misunderstanding.

Oliver thought about it with great care. A thing that adds nothing weighs nothing. The engine said that a box adds nothing. So he would carry the boxes up the stairs himself, and save the lift the trouble. He took ten at once.

::: {.verse}
**Forty Kilograms of Nothing**

| The engine says, and it should know,
|     That boxes have no weight.
| It added one, and one, and one,
|     As far as ninety-eight,
|
| And still the window said the same.
|     So Oliver took ten,
| And climbed two steps, and then sat down,
|     And thought it through again.
|
| For four is small, and four is lost
|     As often as you please.
| But ten times four is forty still,
|     And sits upon his knees.
:::

In the meantime Alice had cleared the window and begun with the boxes. $4$, $8$, $12$, and so on up to $400$: whole numbers below $1000$ have at most three digits, so nothing was lost. Then came the wheel, and $400+1000=1400$ fits into the window too. It was the same load and the same engine, and this time it was right. Gilmirk sent the wheel up with fifty boxes, which makes $1200$ exactly, and then the other fifty.

![Figure 4. The same hundred boxes, added after the wheel and before it. The dashed line is what the lift can carry.](figs/04-en.svg)

What one turn can lose is a part of the number in the window. So it is little as long as this number is small. If all numbers are positive, let the small ones go first. This is a good habit and no guarantee.

## A stamp at each gate

How bad can it become? Think of each addition as a gate. Whatever goes through it, the sum so far and the newcomer, gets a stamp, a factor $1+\delta$. Add four numbers $a$, $b$, $c$, $d$ from left to right. The first two go through three gates, $c$ through two, and $d$ through one. Those who come first are stamped most often.

![Figure 5. Four numbers and three gates. Each gate stamps all that goes through it.](figs/05-en.svg)

After $n$ stamps a number is multiplied by $n$ such factors, and we want to know how far their product can be from $1$. Downwards: each stamp takes away at most the part $u$ of what is left, and that is no more than $u$ of the original. So at least $1-nu$ remains. Upwards: $(1+u)(1-u)=1-u^2$ is less than $1$, so $1+u$ is less than $\frac1{1-u}$. Then $n$ stamps make at most $\frac1{(1-u)^n}$, and this is at most $\frac1{1-nu}$. As long as $nu$ is less than $1$, the product is therefore $1+\theta$ with

$$\lvert\theta\rvert\le\frac{nu}{1-nu}.$$

| Stamps $n$ | Our engine, $u=0.005$ | A computer, $u\approx1.1\cdot10^{-16}$ |
|---:|---:|---:|
| 10 | 5.3 % | $1.1\cdot10^{-15}$ |
| 100 | 100 % | $1.1\cdot10^{-14}$ |
| 1 000 000 | no promise | $1.1\cdot10^{-10}$ |

For $n=10$ this is $0.05$ divided by $0.95$. For $n=100$ it is $0.5$ divided by $0.5$, and then the sum may be wrong by as much as the sum itself. The $29$ per cent that Gilmirk had lost were still allowed.

The machines of the Dark Works live on such sums. Each has a plate, which is a table of numbers. The **push** is the list of numbers that one sets on its dials. To get one number of the answer, one takes a row of the plate, multiplies each number in it by the number of its dial, and adds the products. Each product gets one stamp when it is made and at most $n-1$ more in the additions. So with $n$ terms the same bound holds: the error is at most $\frac{nu}{1-nu}$ times the sum of the sizes of the products, all counted without their signs.

## Subtraction tells tales

Why without the signs? Two more wheels waited in the corner, one of $1234$ kilograms and one of $1226$. By how much is the first one heavier? The engine held both of them as $1230$, subtracted, and showed $0$. The truth is $8$.

![Figure 6. Subtraction takes away the digits that agree. What is left was lost before.](figs/06-en.svg)

The subtraction itself is innocent, because $1230-1230$ is exactly $0$. The $8$ had been lost when the wheels came into the window. The subtraction only took away all that was the same and sure, and let one see the rest. This is called **cancellation**. An error of $4$ is small beside $1230$. Beside the difference $8$ it is large.

Sometimes another way helps. For $101^2-100^2$ the engine turns $10201$ into $10200$, subtracts $10000$, and shows $200$. But the same number is $(101-100)(101+100)=1\cdot201$, and this it shows without any loss.

## A wheel of 996 kilograms

"So it was wrong," said Gilmirk, and patted the engine, because it was not the engine's fault.

Professor Abel folded his newspaper. He asked for which wheel the very first answer would have been right, the $1000$ after one box. Alice subtracted. With a wheel of $996$ kilograms the engine would have been right to the gram, since $996+4=1000$. And nobody had weighed the wheel so well. The foundry had written $1000$ on it with chalk, and with a thick piece of chalk.

After a hundred boxes it was another matter. For that answer the wheel would have to weigh $600$ kilograms, and no chalk is as thick as that.

Alice breathed on the glass of the cabin and wrote a question on it with her finger. If an answer is wrong for our question, and exactly right for the question next to it, how wrong is it?

## The road so far

![Figure 7. The way of the tale, with the number that each step left behind.](figs/07-en.svg)

The engine keeps three digits, so each turn of the handle changes the result by at most half a per cent. One such change does little harm. A hundred of them can hide four hundred kilograms, or nothing at all, and this depends on the order. With a longer window the same things happen, only later and smaller.

::: {.verse}
**Small Ones First**

| Let little numbers come in first,
|     While what you have is small.
| For those that join a giant late
|     May not be seen at all.
|
| Subtract two numbers, nearly twins,
|     And look at what you've got:
| The digits that were sure are gone,
|     The doubtful ones are not.
:::

## The mathematical secret

> **Floating point numbers.** A floating point number has a fixed number of digits and a factor that says where the point is. $\operatorname{fl}(x)$ is the floating point number that is nearest to $x$. The **machine epsilon** $\varepsilon$ is the distance from $1$ to the next larger floating point number, and $u=\varepsilon/2$ is the **unit roundoff**.
>
> **One operation.** If $x$ and $y$ are floating point numbers and $\circ$ is one of $+,-,\times,/$, then
>
> $$\operatorname{fl}(x\circ y)=(x\circ y)(1+\delta),\qquad\lvert\delta\rvert\le u,$$
>
> as long as the result is not too large and not too small for the engine.
>
> **Many operations.** If $nu<1$, a product of $n$ such factors is $1+\theta$ with $\lvert\theta\rvert\le\frac{nu}{1-nu}$. For a sum of $n$ products the computed value $\hat s$ satisfies
>
> $$\lvert\hat s-s\rvert\le\frac{nu}{1-nu}\,\bigl(\lvert x_1y_1\rvert+\cdots+\lvert x_ny_n\rvert\bigr).$$

The hat on $\hat s$ means "as the engine shows it", and $s$ is the true sum $x_1y_1+\cdots+x_ny_n$. The small $\delta$ is the part that one turn of the handle has lost or added, and $\theta$ is what is left of many turns. If the products do not cancel, the bracket is not much larger than $s$, and the result is good. If they cancel, the bracket is much larger than $s$, and the bound may be worth nothing.

There is a second way to read this. Give the factor $1+\theta$ of each product to the number $y$ in it. Then $\hat s$ is the exact sum for numbers $y$ that are changed a little. That was the wheel of $996$ kilograms.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Floating point | Three digit wheels and a small one for the point | To hold huge and tiny numbers in one window |
| $\varepsilon$ and $u$ | One ruler with new numbers on it | To say how much one operation can lose |
| $1+\delta$ | A stamp at each gate | To follow an error through a long sum |
| Small ones first | The boxes before the wheel | To lose less in a sum of positive numbers |
| Cancellation | Two wheels of 1230 | To find out where an old error shows itself |

A computer has a longer window. But to forecast the weather or to calculate a bridge it makes many millions of turns, and so the same questions are asked there every day.

## Think about it

1. The boxes weigh $6$ kilograms instead of $4$, and Oliver again begins with the wheel. What does the window show after a hundred boxes, and what is true?
2. An engine keeps two digits. What are its $\varepsilon$ and its $u$? What does it show for $\frac23\cdot3$, if it calculates $\frac23$ first?
3. A program wants $1-0.998$, where $0.998$ is itself a result of the three-digit engine. The subtraction is exact. How large can the error still be, as a part of the difference that the engine shows?

::: {.answers}
**Answers.** 1. $1006$ is nearer to $1010$, then $1016$ goes to $1020$, and so on: each box counts as $10$. The window shows $2000$, and the truth is $1600$. This time the engine shows too much. 2. After $1$ comes $1.1$, so $\varepsilon=0.1$ and $u=0.05$. It holds $\frac23$ as $0.67$. Three times this is $2.01$, and it shows $2.0$. The two errors cancel by luck. 3. The true value behind $0.998$ can lie up to $0.0005$ away, because the gap there is $0.001$. The engine shows $0.002$, and $0.0005$ is $25$ per cent of this shown difference.
:::

## History notes

**Digits before the machine.** In May 1946 Jim Wilkinson became the assistant of Alan Turing at the National Physical Laboratory in London, where a computer was being planned. No computer existed there yet, and he wrote programs for floating point arithmetic all the same. The Pilot ACE, a smaller form of the planned computer, was shown to the public in 1950. The analysis of rounding errors became his life's work, and he comes back in the next tale.

*Source: J. J. O'Connor and E. F. Robertson, James Hardy Wilkinson, MacTutor History of Mathematics, University of St Andrews.*

**An early machine with a floating point.** Konrad Zuse built computers in Germany from the 1930s on, at first purely mechanical ones and later ones with relays. His Z3 of 1941 had about 2600 relays. In 1965 he received the Harry Goode Memorial Award, and the reasons given for it name his use of the binary system and of floating-point arithmetic.

*Source: J. J. O'Connor and E. F. Robertson, Konrad Zuse, MacTutor History of Mathematics, University of St Andrews.*

**What rounding can cost.** The mathematician Douglas Arnold keeps a page for students with accidents that came from bad computing. On 25 February 1991 a Patriot missile battery in Dharan failed to stop a rocket, and 28 people died. According to his page the last cause was the poor handling of rounding errors.

*Source: D. N. Arnold, Some disasters attributable to bad numerical computing, University of Minnesota, 1998.*
