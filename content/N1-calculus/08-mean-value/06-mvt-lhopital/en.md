---
title: Zero against Zero
form: 2
quote: "The match ended nought to nought. Both sides say that they were better."
by: "Sports page of a very small newspaper"
---

The race had been over for a week, and they were still quarrelling about its beginning. At the end Alice had been far in front, that much was certain. But there was a photograph. Professor Abel had taken it at the instant when the race began. Two ponies come past the post with their noses side by side, and behind each of them there is a sledge at full speed. On the back the professor had written, in a careful hand: Alice 0 metres, Oliver 0 metres, after 0 seconds. Oliver carried it in his coat and showed it to anybody who asked. At the start, he said, he had been just as quick as she.

How many times quicker is one of them, if both have gone nought metres?

![Figure 1. The photograph. The two noses are at the post, and both distances are nought.](figs/01-en.svg)

## A quotient that says nothing

Oliver divided his distance by Alice's, $0$ by $0$. That's $1$, he said, because everything divided by itself is $1$. Then he had second thoughts, for nought divided by anything is nought, and he liked that less. Alice reminded him what dividing means. Six by two is three, because three times two is six. So nought by nought is the number that gives nought when you multiply it by nought. One does that. Five does it too, and so does each number there is.

So $\frac00$ isn't a number. It is called an **indeterminate form**: from the two noughts alone nobody can tell the answer. It depends on how the two noughts came about. Let $x$ go to $0$ and look at four quotients in which the top and the bottom both go to $0$.

| Quotient | $\frac xx$ | $\frac{5x}x$ | $\frac{x^2}x$ | $\frac x{x^3}$ |
|---|---:|---:|---:|---:|
| at $x=0.1$ | 1 | 5 | 0.1 | 100 |
| at $x=0.01$ | 1 | 5 | 0.01 | 10,000 |
| where it goes | to 1 | to 5 | to 0 | beyond every number |

::: {.verse}
**Nought over Nought**

| Nought over nought, it may be three,
| It may be one or ten.
| The place alone won't let you see.
| Step back, and ask again.
|
| Who comes to nought at double pace,
| And who comes there at one?
| Divide the speeds beside that place,
| And then your work is done.
:::

## A little later

Then don't look at the photograph, said Alice. Look a little later. She drove at four metres a second all the time, so after $t$ seconds she had gone $g(t)=4t$ metres. Oliver's pony lost its breath from the first step on. His distance was $f(t)=4\big(\sqrt{1+t}-1\big)$ metres.

| Seconds after the post | 1 | 0.1 | 0.01 |
|---|---:|---:|---:|
| Alice's distance (m) | 4 | 0.4 | 0.04 |
| Oliver's distance (m) | 1.657 | 0.1952 | 0.01995 |
| Oliver's distance divided by hers | 0.4142 | 0.4881 | 0.4988 |

At the instant $0$ the quotient has no value. But near this instant it is on its way to a number, and that looks like $\frac12$. Where does the half come from? It is on the speedometers. The slope of a root is one over twice the root, as in Chapter 7. So Oliver's speed is $f'(t)=4\cdot\frac1{2\sqrt{1+t}}=\frac2{\sqrt{1+t}}$, and at $t=0$ that is $2$. He passed the post at two metres a second. Alice passed it at four. Two divided by four is one half. The distances are both nought, but the speeds aren't, and close to the start a distance is nearly the speed times the time. The time is the same for both and cancels out.

So this is the rule: **if the top and the bottom both go to $0$, and the slope of the bottom isn't $0$ near the place, look at the quotient of the slopes. If that has a limit, the quotient itself has the same one.** It is called **L'Hôpital's rule**.

![Figure 2. The two distances just after the post. Near 0 Oliver's curve lies close to a line that climbs half as fast as Alice's.](figs/02-en.svg)

## Why the distances must follow the speeds

"Nearly" isn't a reason. But this chapter has one ready. The mean value theorem had a form for two functions, Cauchy's form. If one drives half as far as the other between two instants, then at some instant between them he drives exactly half as fast. And so it is for each other quotient. The first instant is now the start, and there both distances are $0$. So the distances gone since the start are simply $f(t)$ and $g(t)$, and

$$\frac{f(t)}{g(t)}=\frac{f(t)-f(0)}{g(t)-g(0)}=\frac{f'(c)}{g'(c)}\quad\text{for some }c\text{ between }0\text{ and }t.$$

This is exact, with no "nearly" in it. After one second the distances have the quotient $0.4142$, and the speeds had this quotient at the instant $c=0.4571$. After a tenth of a second it was at $c=0.0494$, after a hundredth at about $c=0.005$. The instant $c$ is shut in between $0$ and $t$. So when $t$ goes to $0$, $c$ goes to $0$ as well, and there the quotient of the speeds is close to $\frac12$.

![Figure 3. Three times t, each drawn as long as the others. The instant c lies between the start and t, and has nowhere else to go.](figs/03-en.svg)

Oliver tried a bet. He names how near the quotient must be to $\frac12$, and Alice names from where on. "Within one hundredth," he said. She looked at the speeds only. Their quotient is $\frac1{2\sqrt{1+t}}$, and for all times under $0.04$ it is within one hundredth of $\frac12$. If $t$ is under $0.04$, then $c$ is too, so the distances are within one hundredth as well. She can answer each of his numbers in this way, and that is what "limit" means.

Two things must be right, or the reason breaks. Top and bottom must both go to $0$, for otherwise the distances since the start aren't $f(t)$ and $g(t)$. And near the place the slope of the bottom mustn't be $0$, because one divides by it. The place itself can be anywhere. At $x=1$ both $x^5-1$ and $x^3-1$ are $0$, their slopes are $5x^4$ and $3x^2$, and so

$$\lim_{x\to1}\frac{x^5-1}{x^3-1}=\lim_{x\to1}\frac{5x^4}{3x^2}=\frac53.$$

## The swing, or twice is allowed

By how much does a swing rise when you push it only a little? Its ropes are $2$ metres long. We measure the angle by the way along the arc, divided by the length of the rope. If the seat has gone $20$ centimetres, the angle is $\frac{0.2}2=0.1$, and that is a little less than six degrees. At the angle $x$ the seat hangs $2\cos x$ metres below the branch, for that is what the cosine tells us. At rest it hangs the full $2$ metres below it, so $\cos0=1$. The seat has risen by the difference, $2-2\cos x=2(1-\cos x)$ metres.

How does $1-\cos x$ compare with $x^2$? At $0$ it is nought against nought again, so we take the slopes. That gives nought against nought once more, so we take the slopes a second time.

$$\text{first: }\frac{1-\cos x}{x^2}\qquad\text{its slopes: }\frac{\sin x}{2x}\qquad\text{their slopes: }\frac{\cos x}2$$

(The slopes of sine and cosine are taken on trust until Chapter 16.) The third quotient goes to $\frac{\cos0}2=\frac12$. Now read it backwards: because the third has the limit $\frac12$, the second has it too, and because the second has it, so does the first. For a small angle, then, the seat rises about $2\cdot\frac12x^2=x^2$ metres. At $0.1$ that is one centimetre, and at $0.2$ it is four. Twice as far makes four times as high.

![Figure 4. A swing with ropes of two metres. Twenty centimetres along the arc lift the seat by one centimetre, forty lift it by four. On the right one sees the same two places, with the heights drawn larger than they are.](figs/04-en.svg)

This is good for roots as well. In the race we saw that $\sqrt{1+x}$ is nearly $1+\frac x2$ for a small $x$. How big is the mistake? Compare it with $x^2$. The slopes of $\sqrt{1+x}-1-\frac x2$ and $x^2$, taken twice, are $-\frac1{4(1+x)\sqrt{1+x}}$ and $2$, and at $0$ this is $-\frac14$ over $2$. So the quotient goes to $-\frac18$, and the mistake is nearly $-\frac18x^2$. For $\sqrt{1.1}$ that gives $1+0.05-0.00125=1.04875$. The calculator says $1.04881$.

## Oliver at breakfast

A rule with which one never has to think again was just what Oliver had always wanted. The next morning he used it on everything that had a line in the middle. For $\frac{x^2+1}{x+1}$ near $x=1$ he took the slopes $2x$ and $1$ and announced the limit $2$. Alice put in $1$. It gives $\frac22=1$. There is no nought anywhere, and nothing to do. Without $\frac00$ the reason for the rule is gone, and the slopes gave a wrong number.

| Quotient | Top and bottom go to | Quotient of the slopes | True limit |
|---|---|---|---:|
| $\frac{x^5-1}{x^3-1}$ at $1$ | 0 and 0 | goes to $\frac53$ | $\frac53$ |
| $\frac{x^2+1}{x+1}$ at $1$ | 2 and 2 | goes to 2, not allowed | 1 |
| $\frac{x^2\sin(1/x)}x$ at $0$ | 0 and 0 | has no limit | 0 |

![Figure 5. The quotient of Oliver's breakfast goes through 1. The quotient of the slopes goes through 2, and that isn't the limit.](figs/05-en.svg)

The third row is a finer trap. On top stands the trembling distance $w(x)$ of the last tale, and its slope has no limit at $0$. The quotient itself is $x\sin\frac1x$, which is at most $|x|$ in size and goes to $0$. So if the quotient of the slopes has no limit, the rule is silent. It doesn't say that there is no limit. The rule leads in one direction only.

The rule has two more forms. It also holds when $x$ grows without end, and when top and bottom both grow beyond every number instead of going to $0$. The second takes more care to prove, and we take it on trust. With it one can see the end of the race. The quotient of the speeds is $\frac1{2\sqrt{1+t}}$, and far out it goes to $0$. So Oliver's distance divided by Alice's goes to $0$ too. After $99$ seconds it was $\frac1{11}$.

## The road so far

![Figure 6. From a quotient that says nothing to one that does.](figs/06-en.svg)

At the post, then, Alice had been exactly twice as quick. Oliver looked at the photograph for a long time. Then he had it framed.

::: {.verse}
**Oliver's Photograph**

| It hangs above my bed, and there
| I'm not a step behind.
| Two noses and one post: a pair
| As equal as you'll find.
|
| But near the post, a breath away,
| She made two steps to one.
| Our noughts are equal to this day.
| Our speeds were not. She won.
:::

For the frame he needed a string, and what was left of the string he stretched across the yard, for he had washed his trousers. He pulled as hard as he could. It still hung lower in the middle than at the ends. What do all curves that hang through like this have in common, and what can one do with it?

## The mathematical secret

> **L'Hôpital's rule.** Let $f$ and $g$ be differentiable on $(a,b)$, and let $g'(x)$ be nowhere $0$ there. If $f(x)\to0$ and $g(x)\to0$ as $x\to a^+$, and if $\dfrac{f'(x)}{g'(x)}\to L$ as $x\to a^+$, then also $\dfrac{f(x)}{g(x)}\to L$. The same holds from the left, from both sides at an inner point, and for $L=\infty$ or $L=-\infty$.
>
> **Other forms.** The rule also holds for $x\to\infty$ and $x\to-\infty$. It also holds if $|g(x)|\to\infty$, instead of $f(x)\to0$ and $g(x)\to0$.
>
> **What it doesn't say.** If $\dfrac{f'}{g'}$ has no limit, then $\dfrac fg$ may still have one.

The arrow $\to$ is read "goes to", and $x\to a^+$ means that $x$ comes to $a$ from the right. The slopes are taken one by one, top and bottom each for itself. This isn't the rule for the derivative of a quotient. If $f$ and $g$ have no value at $a$, one simply gives them the value $0$ there, and then the reason from the tale works.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\frac00$ says nothing | The photograph at the post | See when more work is needed |
| Compare the speeds | Two against four metres a second | Find the limit of a quotient |
| The instant $c$ is shut in | Three bars, all with a dot inside | Know why the rule is true |
| Twice, then read backwards | The swing | Find out what comes after "nearly" |
| Check before use | Oliver at breakfast | Not get a wrong limit by a good rule |

## Think about it

1. Find the limit of $\frac{\sqrt[3]{1+x}-1}x$ as $x$ goes to $0$.
2. Find the limit of $\frac{x^4-16}{x^3-8}$ as $x$ goes to $2$.
3. Oliver finds the limit of $\frac{x+3}{x+1}$ at $0$ with the slopes: $\frac11=1$. What is wrong, and what is the limit?

::: {.answers}
**Answers.** 1. Both parts go to $0$. The slopes are $\frac13(1+x)^{-2/3}$ and $1$, so the limit is $\frac13$. 2. Both parts go to $0$. The slopes are $4x^3$ and $3x^2$, so their quotient is $\frac{4x}3$, and it goes to $\frac83$. 3. At $0$ the parts are $3$ and $1$, and not $0$ and $0$, so the rule can't be used. The quotient is continuous at $0$, and the limit is $3$.
:::

## History notes

**A rule for three hundred livres.** The Marquis de L'Hôpital learned the new calculus from the young Johann Bernoulli. On 17 March 1694 he made him an offer by letter: three hundred livres a year (the livre was the money of France), and in return some hours of his time and his discoveries, which he was to tell nobody else. Bernoulli agreed. In 1696 the first textbook of the differential calculus appeared, and L'Hôpital thanked the Bernoullis in it in a general way. After his death Bernoulli said that the book was in essence his. He wasn't taken very seriously. In 1921 a copy of his old lectures was found, and it showed how closely the book followed them. The rule still has the name of the one who paid.

*Source: J. J. O'Connor and E. F. Robertson, "Guillaume François Antoine Marquis de L'Hôpital", MacTutor.*
