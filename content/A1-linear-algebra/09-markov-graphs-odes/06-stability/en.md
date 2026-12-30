---
title: What the Night Watchman Must Wait For
form: 2
quote: "At nine it was a puppy and at midnight a wolf. I thought that you might like to be woken before the lion."
by: "Mr Hobb, to the mayor"
---

The band of the fire brigade had eleven players, and nine of them played the drum. On the first evening of June they marched once through Lamp Street, past the bookshop and round the fountain. When the last drum had gone round the corner, nothing in the street stood as it had stood before.

The lamp swung on its hook. Rings ran over the water of the fountain. A flower pot had walked a hand's width to the left, the door of the bookshop flew in and out, and ten people were telling each other that a puppy had been frightened and had run away.

The night watchman of Lamp Street was a Mr Hobb, and his duty was written on a card: *After every disturbance, wait until all is quiet, then go to bed.* He wanted to go to bed. So he asked Alice and the professor which of these things he had to wait for, which would never come back, and for which he had better wake the mayor.

## Three columns

Alice took them one at a time. For each thing she wrote down one number $y$, which says how far it is from its state of rest. The speed of each number was a fixed multiple of the number itself, $y'=\lambda y$. So after the time $t$ it is $y(0)\,e^{\lambda t}$, and everything depends on the number $\lambda$.

| Thing | $\lambda$ | What becomes of it |
|---|---|---|
| Rings on the water | −0.5 per second | After 6 seconds one twentieth is left |
| Flower pot | 0 | It stays a hand's width too far to the left |
| Rumour | 0.1823 per hour | Every hour the number of tellers grows by one fifth |

A negative $\lambda$ makes $e^{\lambda t}$ die away, a positive one lets it grow, and with $0$ it stays at $1$. The rings would soon be gone, and the pot would stay where it was. The quiet rumour was the dangerous one. ($0.1823$ is the number for which $e^\lambda=1.2$, and that is one fifth more in each hour.) Ten people knew it at nine o'clock. At midnight there would be $17$, and the puppy a wolf. At six in the morning there would be $10\,e^{9\cdot0.1823}\approx52$, and the wolf a lion. At nine in the next evening there would be $795$, and no animal is large enough for that.

![Figure 1. Three fates of a small push: it dies away, it stays, or it grows.](figs/01-en.svg)

A state of rest is called **stable** if everything comes back to it by itself after a small push. (Many books say *asymptotically stable* for this.) The still water is stable. The pot is not, and the silence before the rumour is not.

## The part that turns

The lamp did not fit into the table. It does not only come back, it swings past its place and returns, again and again, and each time it swings a little less far. For a lamp one needs two numbers, its place and its speed, and so its rule is $\mathbf x'=A\mathbf x$ with a matrix. Its eigenvalues are $-0.1\pm2i$ per second.

Take $\lambda=a+bi$. Then $e^{\lambda t}$ is a product of two pieces:

$$e^{\lambda t}=e^{at}\cdot(\cos bt+i\sin bt).$$

Why does the cosine come in? In Chapter 8, to multiply by $i$ was to make a quarter turn round $0$. Now think of $z=e^{ibt}$ as a point that moves. Its speed is $ib\cdot z$, so it always goes at a right angle to the line that joins it to $0$, like a dog on a tight lead. Such a point runs round a circle. It starts at $1$, and in the time $t$ it turns through the angle $bt$. The point of the circle at this angle is $\cos bt+i\sin bt$.

This second piece never becomes larger or smaller. So $b$ says only how fast the thing swings, and $a$ alone decides whether the swinging dies. The number $a$ is called the **real part** of $\lambda$, written $\operatorname{Re}\lambda$. For the lamp it is $-0.1$, and after half a minute one twentieth of the swing is left.

![Figure 2. Every point of this plane is a number λ. The small curve shows what becomes of a push. On the left of the thick line it dies. The lowest row repeats the highest, because a − bi swings as a + bi does.](figs/02-en.svg)

If a system has many numbers, its state is a sum of parts, one for each eigenvector, and each part has its own $e^{\lambda t}$. When all the parts die, the sum dies. When one of them does not, no push that contains it is ever forgotten. So

$$\mathbf x'=A\mathbf x\ \text{ is stable exactly when }\ \operatorname{Re}\lambda<0\ \text{ for every eigenvalue }\lambda\text{ of }A.$$

A pencil on its point has one negative eigenvalue and one positive one. If it leans a little and gets exactly the right push, it stands up again. That is the part that dies. But every breath of air contains a little of the other part, and this one grows until the pencil lies on the desk.

## The bookseller and the screw

The door of the bookshop swung in and out, and it banged against the shelves. It had a spring that pulled it to its middle, and a small pot of oil that slowed it down. A screw on the pot, the damper, made the oil thicker or thinner. With $x$ for the place of the door, $v$ for its speed and $c$ for the thickness of the oil,

$$\begin{pmatrix}x\\v\end{pmatrix}'=\begin{pmatrix}0&1\\-1&-c\end{pmatrix}\begin{pmatrix}x\\v\end{pmatrix}.$$

The bookseller turned the screw, and Mr Hobb held his watch.

| Oil $c$ | Eigenvalues | What the door does | Nearly closed after |
|---:|---|---|---:|
| 0 | $\pm i$ | Swings in and out without end | never |
| 0.4 | $-0.2\pm0.98i$ | Swings past the middle, each time less far | 14 seconds |
| 2 | $-1$, twice | Comes back and does not pass the middle | 5 seconds |
| 5 | $-0.21$ and $-4.79$ | Creeps | 15 seconds |

(Nearly closed means that from then on less than one twentieth of the first gap is left.) One would think that more oil always means more peace. But thick oil also holds the door back on its way home. The last part to die sets the time, and with $c=5$ this is the slow $-0.21$.

![Figure 3. The door with four settings of the screw. The dashed line is the closed door.](figs/03-en.svg)

::: {.verse}
**The Door of the Bookshop**

| With no oil at all it went bang, it went bang,
|     And it banged till the break of the day.
| With a little it swung, and it creaked, and it sang,
|     And the swinging died slowly away.
|
| With just enough oil it came home with good will.
|     With a great deal, as thick as can be,
| It set out to come home, and is on its way still,
|     And is hoping to be here for tea.
:::

For a matrix with two rows one need not even calculate the eigenvalues. Their sum is the **trace**, the sum of the numbers on the main diagonal, and their product is the determinant, $ad-bc$ for $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ (Chapters 7 and 8). Of all pairs of real numbers, only two negative ones have a negative sum and a positive product. A pair $a\pm bi$ has the sum $2a$ and the product $a^2+b^2$, which is positive. So such a system is stable exactly when the trace is negative and the determinant is positive. The door has the trace $-c$ and the determinant $1$. The smallest drop of oil makes it stable.

## The watchman comes only once an hour

Mr Hobb does not look at a thing all the time. He makes his round, and then he sees how it stands. For somebody who goes by steps, one step is a multiplication by some matrix $M$, $\mathbf x_{k+1}=M\mathbf x_k$. After $k$ steps a part has the factor $\lambda^k$, and this dies exactly when the size of $\lambda$ is less than $1$, $\lvert\lambda\rvert<1$. (The size of $a+bi$ is $\sqrt{a^2+b^2}$, the modulus of Chapter 8.)

So there are two rules, and one must know which question they answer. The number $-2$ is excellent in the rule for speeds. In the rule for steps it is a disaster, for each step makes the thing twice as large and throws it to the other side.

![Figure 4. The numbers λ for which a push dies. On the left for a speed, on the right for a step.](figs/04-en.svg)

The two rules belong together. If one looks at a thing with the speed number $\lambda$ after each time $h$, one sees steps with the factor $e^{h\lambda}$. Its size is $e^{h\operatorname{Re}\lambda}$, because the turning piece has the size $1$. And $e$ with an exponent is less than $1$ exactly when the exponent is negative, that is, when $\operatorname{Re}\lambda<0$.

## Tea on paper

Oliver wanted to help, and he had a pencil. If one knows the speeds, he said, one can calculate everything in steps. He tried it with Clara's two vessels of tea and their copper rod. They had $80$ and $20$ degrees, and heat goes over at a speed of $0.15$ of the difference per minute. He took steps of ten minutes, to have it over with.

| Minute | Oliver's paper | The vessels |
|---:|---:|---:|
| 0 | 80 and 20 | 80 and 20 |
| 10 | −10 and 110 | 51.5 and 48.5 |
| 20 | 170 and −70 | 50.1 and 49.9 |
| 30 | −190 and 290 | 50.0 and 50.0 |

After ten minutes one vessel was ice and the other one steam. After twenty they had changed places. Meanwhile the tea stood on the table and grew peacefully lukewarm.

The speeds were right, but Oliver had turned them into steps, so the rule for steps had to be asked. Between the vessels the gap has $\lambda=-0.3$. A step of $h$ minutes adds $h\lambda$ times the gap to it, so its factor is $1+h\lambda$, and with $h=10$ this is $1-3=-2$. With steps of two minutes the factor is $0.4$, and the paper comes to rest too. The steps must be shorter than $6.67$ minutes. This way of calculating is called **Euler's method**. Computers use it and its relatives for bridges and aeroplanes, where nobody likes an explosion, even on paper.

![Figure 5. The first vessel in life and on two papers. With steps of ten minutes the paper explodes.](figs/05-en.svg)

## What the rule does not promise

It speaks only of the end. Over the bakery a small bell hung from a large awning. Both were too rusty to swing, and after a push they could only creep back. But as long as the bell was out of its place, it pulled the awning along, and the matrix of the two was $\begin{pmatrix}-1&20\\0&-1\end{pmatrix}$. Both eigenvalues are $-1$. Push the bell by $1$. After the time $t$ the bell is at $e^{-t}$ and the awning at $20\,t\,e^{-t}$. At first the factor $t$ is stronger, and at $t=1$ the awning is up at $20/e\approx7.4$. Then $e^{-t}$ wins. Mr Hobb wrote on his card: do not stand under it at once.

![Figure 6. A stable system that first goes up. The bell creeps home and pulls the awning along, and later both come near to rest.](figs/06-en.svg)

If the real part is exactly $0$, the thing stands on the border, and the rule says only that it does not come back. The pot stays where it is. A door without oil swings for ever. Some things on the border even roll away, like a trolley on a smooth floor. There one must look at the eigenvectors too.

And the rule is good for small pushes. A rumour cannot grow by one fifth for ever, because a city has only so many ears.

## Why the city can sleep

Mr Hobb's card was now full, and Alice turned it over. She thought of the other things in the city that had come to rest in the course of the year. Each of them had one part that stays, because something is never lost: the whole chance, the whole rank, the whole heat. By the strict rule none of the four is stable, for a part with $\lambda=1$ in steps, or $\lambda=0$ in speeds, does not die. If somebody pours in more hot tea, the vessels never come back to the old middle. But all the other parts die, and in the table one can see how fast.

| Thing | How it goes | Part that stays | The other parts |
|---|---|---|---|
| Where Arthur is | A step each hour | $\lambda=1$ | Size $0.5$ |
| Who is famous | A step each round | $\lambda=1$ | Size at most $0.85$ |
| The baths on the islands | A step each quarter of an hour | $\lambda=1$ | At most $0.8$ |
| Clara's two vessels | A speed per minute | $\lambda=0$ | $-0.3$ |

So the question for the whole city is this one. What stays, and does the rest die?

## The road so far

![Figure 7. The watchman's round.](figs/07-en.svg)

::: {.verse}
**The Watchman's Round**

| The lamp will rest, the pot will stay,
|     The rings will soon be gone.
| But wake the mayor without delay
|     For things that carry on.
|
| The noise means nothing. Read the sign
|     Of every part they make.
| If all are minus, all is fine,
|     So sleep, for goodness' sake.
:::

He did wake the mayor. At six in the morning she stood on the steps of the town hall and showed everybody the puppy. It had slept in the big drum the whole time. By then $52$ people had heard about the lion, and they went home a little disappointed. Mr Hobb put the pot back with his foot, looked once along the street, and went to bed.

Alice was not tired. She wanted to see with her own eyes how something forgets its start. Can one do it on a kitchen table, with a coin and a bag of beans?

## The mathematical secret

> **Stable:** $\mathbf x'=A\mathbf x$ is called stable if $\mathbf x(t)\to\mathbf 0$ for every start, and $\mathbf x_{k+1}=M\mathbf x_k$ if $\mathbf x_k\to\mathbf 0$ for every start. (Many books: asymptotically stable.)
>
> **For speeds:** $\mathbf x'=A\mathbf x$ is stable exactly when $\operatorname{Re}\lambda<0$ for every eigenvalue $\lambda$ of $A$.
>
> **For steps:** $\mathbf x_{k+1}=M\mathbf x_k$ is stable exactly when $\lvert\lambda\rvert<1$ for every eigenvalue $\lambda$ of $M$.
>
> **Two rows:** if $A$ is a real $2\times2$ matrix, $\mathbf x'=A\mathbf x$ is stable exactly when $\operatorname{tr}A<0$ and $\det A>0$.
>
> **Euler's method:** $\mathbf x_{k+1}=(I+hA)\mathbf x_k$ is stable exactly when $\lvert1+h\lambda\rvert<1$ for every eigenvalue $\lambda$ of $A$.

The arrow means "comes as near as one likes to", $\operatorname{tr}A$ is the trace, $\det A$ is the determinant, and $I$ is the matrix that changes nothing. These rules hold for every square matrix, also when there are too few eigenvectors. Then a factor like $t$ stands beside $e^{\lambda t}$, as it did for the awning, but if $\operatorname{Re}\lambda<0$, the exponential function wins in the end.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Stable | Rings on the water that go away | Ask what a small push does |
| Real part | A swing that becomes smaller | Decide between dying and growing |
| Trace and determinant | A screw on a door | Test two rows in your head |
| $\lvert\lambda\rvert<1$ | A watchman who comes once an hour | Decide the same for steps |
| Euler's method | Ice and steam on one sheet of paper | Know how short a step must be |
| First up, then to rest | The awning over the bakery | Remember that stable is not calm at once |

## Think about it

1. A system has the eigenvalues $-3$, $-0.01$ and $-1+5i$, $-1-5i$. Is it stable? Which part will Mr Hobb have to wait for?
2. For a matrix with two rows the trace is $-4$ and the determinant is $-5$. Is $\mathbf x'=A\mathbf x$ stable?
3. Oliver calculates $y'=-4y$ with Euler's method. How short must his steps be?

::: {.answers}
**Answers.** 1. It is stable, because all real parts are negative. He must wait for the part with $-0.01$. It needs about $300$ units of time to come down to one twentieth, when the others are long gone. 2. No. The product of the eigenvalues is negative, so one of them is positive. (They are $1$ and $-5$.) 3. The factor is $1-4h$, and its size is less than $1$ exactly when $0<h<\frac12$.
:::

## History notes

**A governor that danced.** A steam engine must run at one speed, and a part called the governor corrects it when it goes too fast or too slowly. In 1868 James Clerk Maxwell asked when a machine with such a governor is stable. A disturbance, he wrote, can go on in four ways: it can increase, it can diminish, it can swing more and more, or it can swing less and less. Only the second and the fourth are allowed in a good governor. The engineer Fleeming Jenkin had made one correct faster and faster, till at last it fell into "a dancing motion" and the main shaft jerked. Maxwell's four ways are the curves to the left and to the right of the thick line in Figure 2.

*Source: J. C. Maxwell, "On Governors", Proceedings of the Royal Society of London 16, 1868.*

**A question about a turning liquid.** In 1882 Pafnuty Chebyshev asked his former student Aleksandr Lyapunov what becomes of the shape of a turning liquid when it turns a little faster. The question occupied Lyapunov for many years, and his first thesis was about the stability of such shapes. His doctoral thesis was about every kind of motion. It was called "The general problem of the stability of motion", and he defended it on 12 October 1892. A hundred years later mathematicians still wrote articles to celebrate it. At the university he had been a friend of Markov, whose chains are the reason why one can know something about Arthur. Both of them asked what stays when a thing goes on for a long time.

*Source: J. J. O'Connor and E. F. Robertson, "Aleksandr Mikhailovich Lyapunov", MacTutor.*
