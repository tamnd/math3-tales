---
title: The Same Place at the Same Hour
form: 2
quote: "I said sorry to Tuesday. Tuesday said that it was my own fault."
by: "Oliver, with a bump on his forehead"
---

The egg had been boiled on Monday evening, for six minutes, and since then nobody was allowed to touch it. It stood in its cup on the table of the hut, and it was a bet.

On Monday Imsoll the guide had walked up the path from the bridge to the chapel, from eight o'clock in the morning until four in the afternoon. On Tuesday he had left the chapel at eight and walked down the same path to the bridge. Is there a place on the path that he passed at the same hour on both days? Alice said yes. Oliver said no, and if he was right, the egg was his.

He had good reasons. Imsoll walks down much faster than he walks up. On Monday he had rested for an hour, and on Tuesday he had not rested at all. If it happened, it would be an accident, and nobody bets an egg on an accident.

But Imsoll does one thing after the other and writes each of them down, and so there was a notebook.

| Hour | Monday, up: metres from the bridge | Tuesday, down: metres from the bridge |
|---:|---:|---:|
| 8 | 0 | 3200 |
| 9 | 700 | 2600 |
| 10 | 1300 | 1900 |
| 11 | 1600 | 1000 |
| 12 | 1600 | 300 |

Oliver went through the lines with his finger. A place that was passed at the same hour would be a line with the same number twice, and there was no such line. He pulled the egg cup a little towards himself.

## Two days on one morning

Alice pulled it back. The notebook says what happened at ten and at eleven. It does not say what happened between them.

So on Wednesday they walked both days at once. Oliver was Monday: at eight o'clock he stood at the bridge, with the left column in his hand. Alice was Tuesday: at eight o'clock she stood at the chapel, with the right column in hers. Each of them walked just as fast as Imsoll had walked, and Oliver was even going to rest from eleven to twelve. The path is narrow, with rock on one side and air on the other.

At half past ten Oliver was looking at his list, to see how fast Monday had to go. Alice was looking at hers. They knocked their heads together, 1,450 metres from the bridge.

![Figure 1. Both days in one picture. One line goes up from the bridge, the other comes down from the chapel. Where they cross, the place and the hour are the same.](figs/01-en.svg)

They sat down and held their foreheads, and Oliver saw that this was no accident. In the morning Alice was ahead of him on the path. In the evening she would be behind him. Neither of them can jump. So there had to be a moment when she was neither ahead nor behind, and on a narrow path that hurts. It does not matter who rests and who runs.

::: {.verse}
**Monday Meets Tuesday**

| Said Monday, going up the hill,
|     "I keep to what is planned."
| Said Tuesday, coming down the hill,
|     "My list is in my hand."
|
| One meant to rest beside the path,
|     One hurried like a hare.
| They never had agreed a place,
|     And yet they both were there.
|
| "I beg your pardon," Monday said,
|     "By chance I hurt you so."
| "It was no chance," said Tuesday then,
|     "With just one path to go."
:::

## One question instead of two

What is the bump made of?

Let $u(t)$ be Imsoll's place at the hour $t$ on Monday, in metres from the bridge, and let $d(t)$ be his place at the same hour on Tuesday. We ask whether $u(t)=d(t)$ at some hour. Tale 6.1 says: a function without a jump that begins below a number and ends above it takes this number on the way. But that is about *one* function and a *fixed* number. Here two functions move at the same time. So we make one out of the two, their difference:

$$g(t)=u(t)-d(t)$$

It says how many metres Monday is ahead of Tuesday. At eight o'clock $g(8)=0-3200=-3200$. At four in the afternoon Monday is at the chapel and Tuesday has been at the bridge since half past twelve, so $g(16)=3200-0=3200$. Neither walk has a jump, and we know from Chapter 5 that the difference of two functions without a jump has no jump either. So $g$ goes from below 0 to above 0, and on the way it is 0. And $g(t)=0$ means exactly that $u(t)=d(t)$.

![Figure 2. The same two days as one line. The difference starts below 0 and ends above 0, so it has to pass 0.](figs/02-en.svg)

You can even find the hour. At ten the difference is $1300-1900=-600$, and at eleven it is $1600-1000=600$. If Imsoll walks evenly within the hour, the difference grows evenly from $-600$ to $600$, and it is 0 in the middle, at half past ten.

*You want to know whether two things are equal somewhere. Take their difference, and ask whether it changes its sign.* This trick is the whole tale.

Alice had won the egg. She cut it into halves.

## The rope that was thrown back

In front of the hut there are two posts, ten metres apart, and on the ground between them lay the rope for the washing, exactly from post to post. Imsoll took it up, because the ground under it had to be swept. Then he threw it back. Now it lay between the posts again, along the same line, but not as before: one end was folded over, and the other end did not reach its post.

Oliver was sure that no bit of the rope lay where it had been. Alice asked how far each bit had moved. Let $x$ be the old distance of a bit from the left post, and let $f(x)$ be its new distance.

| Bit of rope, old place $x$ | 0 | 1 | 2 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| New place $f(x)$ | 4 | 3 | 2 | 1 | 3 | 8 |
| Moved by $f(x)-x$ | 4 | 2 | 0 | −2 | −2 | −2 |

![Figure 3. The rope before and after. The fold is at the bit that was at 3 metres. The bit that was at 2 metres lies at 2 metres again.](figs/03-en.svg)

The bit at 2 metres has come down exactly where it was. A point $p$ with $f(p)=p$ is called a **fixed point** of $f$. Look at the last row of the table. It is a difference, and it changes its sign.

Now the reason, for each throw. Look at the left end of the rope. It lay at the left post, and the whole rope lies between the posts, so the left end can have moved only to the right, or not at all: $f(0)-0$ is not below 0. The right end can have moved only to the left, or not at all: $f(10)-10$ is not above 0. And the rope is in one piece, so bits that were close together are close together still, which means that $f$ has no jump. So the difference $f(x)-x$ has no jump, it is not below 0 at one end and not above 0 at the other, and somewhere it is 0. Imsoll may fold the rope nine times: one bit has gone nowhere.

There is a picture for this. Draw the old place to the right and the new place upwards. All bits that have not moved lie on the diagonal, the line on which both numbers are equal. The curve of the rope starts at the left side of the square, on or above the diagonal. It ends at the right side, on or below it. So it has to meet the diagonal.

![Figure 4. The throw as a curve in a square. On the diagonal the old and the new place are equal.](figs/04-en.svg)

Many equations ask for a fixed point. A calculator has a button for the cosine. Here we need to know only two things about it, when the calculator is set to radians: for the numbers from 0 to 1 it gives numbers between 0.54 and 1, and its values have no jump. So it takes the piece from 0 to 1 and puts it back between its own two posts, and there must be an $x$ with $\cos x=x$. It is about 0.739. Press the button again and again, and the display settles there.

But the theorem promises only that the point exists, not that pressing helps. On the rope 2.5 goes to 1.5, and 1.5 goes to 2.5, so you go back and forth for ever and never come to 2.

## Four ropes that cheat

The reason used three conditions: the rope is in one piece, it stays between its posts, and both its ends are there. The first rope breaks the first condition, the second rope breaks the second, and the last two break the third.

| What was done to the rope | New place of $x$ | Why no bit is where it was |
|---|---|---|
| Cut at 5 metres, and the halves exchanged | $x+5$ for $x<5$, $x-5$ for the others | Each bit moved by 5 metres. The difference jumps from 5 to $-5$ and leaves out 0 |
| Pushed 2 metres to the right, over the post | $x+2$ | The right end moved to the right, and the sign never changes |
| A rubber rope that shrinks to half its length, towards the left post. The single point at 0 is missing | $x/2$ for $x$ above 0 | Each bit moved to the left. Only the point at 0 would have stayed |
| Endless, and pulled along by 2 metres | $x+2$ | There are no ends that could be stopped |

![Figure 5. Four curves that miss the diagonal: a jump, a curve that leaves the square, a missing end, and a line without ends.](figs/05-en.svg)

## A shouting match

Oliver had no egg any more, but he had not given up betting. Now he offered his half of the pudding that this equation has no solution:

$$x^3-10x^2-5=0$$

Call the left side $p(x)$. He had tried it: $p(0)=-5$, $p(5)=-130$, $p(10)=-5$. It is always below 0. To win, Alice needs one place where it is above 0.

She did not try numbers. She let the terms shout against each other. On one side stands $x^3$. On the other side stand $10x^2$ and 5. If $x$ is at least 1, then 5 is at most $5x^2$, so the two together are never louder than $15x^2$. But $x^3$ is $x$ times $x^2$. So as soon as $x$ is greater than 15, $x^3$ is louder than all the others together, and it alone decides the sign. At 16 it says 4,096, and the others can bring no more than $15\cdot 256=3840$.

![Figure 6. $x^3$ against the most that the others can bring, $15x^2$. At 15 both are equally loud. After that $x^3$ is always louder.](figs/06-en.svg)

At $x=-16$ again $x^3$ is the loudest, but now it is $-4096$, because three minus signs make a minus. So far on the right $p$ is above 0, far on the left it is below 0, and a polynomial has no jump. So it is 0 somewhere, and such a number is a **root**. Then Oliver tried 11, found $p(11)=116$, and went without pudding.

The highest power is called the **degree** of the polynomial. If it is *odd*, like 3, 5 or 17, that term wins far away on both sides and has different signs there. So each polynomial of odd degree has at least one root. If it is *even*, the winner has the same sign on both sides, and there is no promise: $x^2+1$ is above 0 for each $x$.

## The Sunday round

On Sundays Oliver sings, and so on Sundays they walk with half a round between them. The round of 4 kilometres begins and ends at the hut. Alice starts there, at 1,000 metres, and Oliver starts 2 kilometres ahead of her, at 1,080 metres. They walk equally fast. Do they ever stand at the same height? Take Oliver's height minus Alice's height. At the start it is 80. After half a round each of them stands where the other one began, so it is $-80$. On the way it was 0.

![Figure 7. The heights of the round. After 308 metres Alice stands as high as Oliver, who is 2 kilometres ahead.](figs/07-en.svg)

The equator is such a round too. If the temperature along it has no jump, there are at this moment two places exactly opposite each other on it where it is equally warm.

## The road so far

![Figure 8. One trick, used four times.](figs/08-en.svg)

In the evening Alice wrote into the notebook, below the two columns:

::: {.verse}
**Do Not Watch Two**

| When two things pass, do not watch two.
| Their difference alone will do.
| It starts below nought. If at last
| It stands above it, it has passed
| Through nought itself. (It must not jump.)
| And there the two were equal. Bump!
| It does not tell you when they met,
| But that they did. So do not bet.
:::

On Thursday the post came up the path and brought a flag. It was from the mountain club, and a note was pinned to it: "To be put up at the highest point of the ridge." Oliver took a hammer and asked which point that was. Imsoll asked whether there is one. That is the next story.

## The mathematical secret

> **Roots.** A polynomial of odd degree with real coefficients has at least one real root.
>
> **Fixed point.** A point $p$ with $f(p)=p$ is a fixed point of $f$. If $f$ is continuous on $[a,b]$ and all its values lie in $[a,b]$, then $f$ has a fixed point.
>
> **Half a round.** If $f$ is continuous on $[0,1]$ and $f(0)=f(1)$, then there is an $x$ in $[0,\frac12]$ with $f(x+\frac12)=f(x)$.
>
> **One trick for all.** To show that $u$ and $d$ are equal somewhere, show that $g=u-d$ is continuous and changes its sign.

How to read the signs: $[a,b]$ is the piece of the line from $a$ to $b$ with both ends. The coefficients of a polynomial are the numbers in front of its powers. A real number is a point of the line, and a real root is a root on the line.

The proof for the odd degree is the shouting match. Divide by the number in front of the highest power, so that the polynomial begins with $x^n$, and add up the sizes of all other coefficients. Call the sum $S$; in our example it is $10+5=15$. If $|x|$, the size of $x$, is greater than $S$ and not below 1, then all the other terms together are at most $S\,|x|^{n-1}$, and this is less than $|x|^n$. So the sign of the polynomial is the sign of $x^n$.

In the third statement the number $\frac12$ can be replaced by $\frac13$, $\frac14$ and so on. For $\frac13$ take the difference $g(x)=f(x+\frac13)-f(x)$. The three numbers $g(0)$, $g(\frac13)$ and $g(\frac23)$ add up to $f(1)-f(0)=0$, so they cannot all be above 0, and they cannot all be below 0. So one of them is 0, or one is above 0 and another is below 0, and then $g$ is 0 between these two places. For a length that is not one divided by a whole number the statement can fail. The race in the history notes is an example.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Watch the difference | Monday is behind Tuesday, then ahead | Turn "are they equal?" into "is it 0?" |
| Fixed point | The bit of rope at 2 metres | Solve equations like $\cos x=x$ |
| Why there is one | No end can move over its post | See it for each throw, not only for one |
| Three conditions | The cut, the push, the missing end | Know when there is no promise |
| Odd degree | The loudest shouts plus on one side and minus on the other | A root without a formula |
| Half a round | Two walkers who exchange their places | Two opposite places with the same height |

## Think about it

1. On Tuesday Imsoll starts at ten o'clock instead of eight. Is there still a place that he passes at the same hour? And if he starts at five in the afternoon?
2. Let $f(x)=1-x^3$ on the piece from 0 to 1. Why does it have a fixed point? Find it to within a quarter.
3. The function $f(x)=2x$ on the piece from 0 to 1 has the fixed point 0. Does our theorem say so?

::: {.answers}
**Answers.** 1. At ten Monday is at 1,300 metres and Tuesday is at 3,200, so Tuesday is ahead. At four in the afternoon Monday is at the chapel, and Tuesday has gone down from there, so Monday is ahead. The sign changes, and the place exists. If he starts at five, the only such place is the chapel itself: Monday has already arrived there, and Tuesday has not yet left. On the way down there is none. 2. The values lie between 0 and 1, and the function has no jump. For $g(x)=1-x^3-x$ we have $g(0)=1$, $g(\frac12)=\frac38$ and $g(\frac34)=-\frac{11}{64}$, so the fixed point lies between $\frac12$ and $\frac34$. 3. No. The value $f(1)=2$ lies outside the piece, so the theorem does not speak. The fixed point is there all the same. A theorem that is silent does not say "no".
:::

## History notes

**The race without twelve fast kilometres.** In November 2013 Molly Huddle ran 12 kilometres in 37 minutes and 49 seconds. Another runner, Mary Keitany, ran a half marathon, about 21.1 kilometres, in 65:50, and that is even faster for each kilometre. Must there be a piece of 12 kilometres in her race that beats Huddle's time? Three mathematicians answered no, and they made up an example. Suppose that she ran the first and the last 9.1 kilometres in 27:00 each and the 2.9 kilometres in the middle in 11:50. Then each piece of 12 kilometres takes 38:50. A piece with exactly the average speed is certain only if it fits into the race a whole number of times. This is the Sunday round for runners: half a race always works.

*Source: K. Burns, O. Davidovich, D. Davis, "Average pace and horizontal chords", arXiv 1507.00871.*

**The man who doubted his own theorem.** L. E. J. Brouwer is best known for the fixed point theorem that has his name. It does for a disc, a ball and more dimensions what our rope does for a line. He did most of this work between 1909 and 1913. But he also founded a doctrine, called intuitionism, in which a mathematical thing must be built in thought, and this part of his work did not fit with it. B. L. van der Waerden, who was his student in Amsterdam, tells that Brouwer never lectured on it and seemed no longer convinced of his own results. For him it was perhaps too little to say that one bit of the rope has gone nowhere, without saying which.

*Source: J. J. O'Connor and E. F. Robertson, "Luitzen Egbertus Jan Brouwer", MacTutor History of Mathematics, University of St Andrews.*
