---
title: The Gap in the Rails
form: 2
quote: "I have put a sleeper under every number that there is. The noise must come from the wheel."
by: "The man who laid the rail"
---

*Click.*

It was a small sound, and Oliver was sorry for it at once. He and Alice were standing on a handcar on the new railway, and he had just explained to her why the line was perfect. The rail began at the gate with $0$. Five metres further on stood $1$, and after five more metres stood $2$. Under each fraction lay a sleeper, so thin that one could only think of it. Between any two sleepers lay another one, as Thursday had shown. So there was no gap anywhere, he had said, and then the wheel had clicked.

They pushed the car back. *Click.* It was the same place, somewhere between $1$ and $2$. In the Kingdom of Why, a wheel clicks where a question is waiting.

What can be missing on a line where between any two there is always one more?

![Figure 1. The first sleepers between 1 and 2. The man who laid the rail has put in all the others too, but nobody can draw them.](figs/01-en.svg)

## Where the wheel clicks

Alice had a question that she had carried about since the morning: how long is the diagonal of a square? She marked out a square beside the rail, with the side from $0$ to $1$. She stretched a string along its diagonal, held one end at $0$ and swung the other end down to the rail. It touched the rail just where the wheel had clicked.

How long is this string? Put four such squares together, and draw a diagonal in each one, so that the four diagonals make a new square. It holds four halves of a square, and that is $2$. So the string has the square $2$: its length times itself is $2$.

![Figure 2. The diagonal swings down to the rail. On the right, four halves make a square, and its area is 2.](figs/02-en.svg)

And this is a number that Alice and Oliver had met before. In Chapter 3 a fraction with the square $2$ was let in politely, and then it threw itself out. Let $\frac mn$ be in lowest terms, and let its square be $2$. Then $m\cdot m=2\cdot n\cdot n$. So $m\cdot m$ is even, and $m$ is even too, because odd times odd is odd. We write $m=2k$. Then $4\cdot k\cdot k=2\cdot n\cdot n$, so $n\cdot n=2\cdot k\cdot k$, and $n$ is even for the same reason. But then $\frac mn$ was not in lowest terms. No fraction has the square $2$. At the click there is no sleeper, and none can be brought.

It is not the only such place. Fold the string once. It now ends between $0$ and $1$, and its square is $\frac12$. No sleeper lies there either, since twice a fraction is a fraction, and the whole string would have one. A third of the string, a quarter of it and so on give more places, without end. Then why did the wheel click only once? In the Kingdom it clicks for the question that somebody has brought along, and Alice had brought this one. For the other places nobody had asked yet.

## How wide is the gap?

The man who laid the rail was not worried, since he had closed many gaps. He wanted to take the last sleeper before the gap and the first one behind it, and to lay an iron strip across. He only asked for the two numbers.

Oliver went to look for them. The number $2$ is behind the click, because $2\cdot2$ is more than $2$. Now he used a trick with the rectangle. If $b$ is too large, then $\frac2b$ is too small, because the two together make a rectangle with the area $2$: $b\cdot\frac2b=2$. So the click lies between them. Then the middle of the two is a better place than $b$. He rolled the car there, and he did the same again:

$$\text{the next place}=\frac12\cdot\left(b+\frac2b\right)$$

From $2$, the partner is $1$, and the middle is $\frac32$. After this first roll the click lies between $\frac43$ and $\frac32$, and this stretch of the rail is 83 centimetres long. *Guess how long the stretch is after two more rolls: a step, a thumb, or thinner than a hair?*

::: {.play #rolling-wheel}
![Figure 3. The start. The car stands at 2, and the partner of 2 is 1. The click is somewhere in between.](figs/03-en.svg)

On paper: the partner of $\frac32$ is $\frac43$, because $\frac32\cdot\frac43=2$. The middle of $\frac32$ and $\frac43$ is $\frac12\cdot\frac{9+8}6$. Work it out, find its partner, and subtract the two. The rail from 0 to 1 is 5 metres long.
:::

| Rolls | The car, at $b$ | The partner, $\frac2b$ | Length of the stretch between them |
|---:|---:|---:|---:|
| 0 | $2$ | $1$ | 5 m |
| 1 | $\frac32$ | $\frac43$ | 83 cm |
| 2 | $\frac{17}{12}$ | $\frac{24}{17}$ | 2.5 cm |
| 3 | $\frac{577}{408}$ | $\frac{816}{577}$ | 0.02 mm |

After three rolls the stretch is thinner than a hair. And yet the car has not arrived. The square of $\frac{577}{408}$ is $\frac{332929}{166464}$, and twice the lower number would be $332928$. It is one too many.

## No first one, and no last one

Oliver was sure that a few more rolls would do it. Alice looked at the trick more closely. Why does the car never jump over the click?

Take the second roll. The two numbers were $\frac32$ and $\frac43$. The middle is $\frac{17}{12}$, and both are $\frac1{12}$ away from it. So $\frac32=\frac{17}{12}+\frac1{12}$ and $\frac43=\frac{17}{12}-\frac1{12}$. Their product is $2$, and if one multiplies out, one gets

$$2=\left(\frac{17}{12}+\frac1{12}\right)\cdot\left(\frac{17}{12}-\frac1{12}\right)=\left(\frac{17}{12}\right)^2-\left(\frac1{12}\right)^2.$$

The square of the middle is larger than $2$, by the square of the distance. Nothing here needs the special numbers. If $b$ is behind the click, then $\frac2b$ lies before it, the middle is nearer than $b$, and the middle still lies behind the click.

![Figure 4. On the left, a rectangle with the area 2. Cut off the dark strip, 1/12 wide, and lay it on top. The result is the square on the right without its small corner. So the square is larger than 2 by this corner.](figs/04-en.svg)

So for *each* fraction behind the click there is one that is nearer. **Behind the gap there is no first fraction.** Before it, there is no last one either. Take $\frac43$ as an example. Its partner $\frac32$ is behind the click. One roll from there leads to $\frac{17}{12}$, still behind the click, and the partner of this place is $\frac{24}{17}$. It lies before the click again, and it is larger than $\frac43$. For each positive fraction $q$ before the click it goes in the same way: take the partner, roll once, take the partner again. The roll makes the number behind the click smaller, and a smaller number has a larger partner, because the product must stay $2$.

![Figure 5. Two rows close in on the click. The lower line shows the part from 1.39 to 1.43 of the upper one, much larger.](figs/05-en.svg)

The man who laid the rail got no numbers for his strip.

::: {.verse}
**No Last, No First**

| I asked one on the left: "My friend,
|     Are you the last?" It said:
| "Not I. This row here has no end.
|     There's always one ahead."
|
| I asked one on the other side:
|     "Are you the first?" "Not I."
| It stepped a bit aside, with pride,
|     And showed one closer by.
|
| So none was last, and none was first,
|     And none was in between.
| It is, of all the gaps, the worst:
|     No edge of it is seen.
:::

## The stop at 1 does not click

Oliver tried a last way out. If a missing last sleeper makes a gap, then the line has gaps everywhere. Take all the fractions below $1$. There is no last one among them, because the middle between it and $1$ would come after it. But at $1$ the wheel rolls on without a sound.

He was right about the sleepers below $1$. The difference is on the other side. Take the heap of all fractions below $1$. A number that no member of the heap exceeds is called an **upper bound** of the heap. Here $1$ is one, and $2$ and $\frac32$ are others. And one of the bounds is the **least**: it is $1$ itself, because each smaller number has members of the heap behind it. The heap has no last member, but it has an edge, and at the edge there is a sleeper.

Now take the heap of all fractions $q$ with $q\cdot q$ below $2$. It has upper bounds, for example $2$ and $\frac32$ and $\frac{17}{12}$. An upper bound cannot lie before the click, because there is always a member nearer to it. So the bounds are the fractions behind the click, and among them there is no first one.

| The heap of all fractions | Has it a last member? | Has it a least upper bound? | The wheel |
|---|---|---|---|
| below $1$ | no | yes, $1$ | is silent |
| at most $1$ | yes, $1$ | yes, $1$ | is silent |
| with a square below $4$ | no | yes, $2$ | is silent |
| with a square below $2$ | no | no | clicks |

![Figure 6. Two heaps without a last member. The bounds of the first heap begin with 1. The bounds of the second heap do not begin.](figs/06-en.svg)

Now we can say what a gap is. A heap of fractions that is not empty has upper bounds, and none of them is the least. Between two fractions there is always a third one, and still the place of the diagonal is empty.

For a carpenter this is no trouble. With two rolls Oliver has a length for a brace that is right to a thumb, and with three it is right to a hair. For somebody who wants to give the diagonal *a number*, no roll is enough.

## The road so far

![Figure 7. What lies on what. The gap lies on the rolling, on Chapter 3, and on the fractions of tale 11.4.](figs/07-en.svg)

In the evening the clerk of the works came along the line on foot. She sat down on the car, and they pushed her over the place, and she heard it. She let them push her back and heard it again.

She did not scold the man who had laid the rail. Everything that he had been given was in its place. She took the pencil from behind her left ear and wrote: *One line, without gaps.* Then she looked at it for a long time and crossed out the last two words. How can one order a line without gaps, if nobody can say where a gap begins?

## The mathematical secret

> An **upper bound** of a set $A$ of rational numbers is a number $b$ with $q\le b$ for each $q$ in $A$. If one of the upper bounds is the smallest of them, it is the **least upper bound** of $A$.
>
> **Theorem.** Let $A=\lbrace q\in\mathbb Q : q^2<2\rbrace$. Then
>
> 1. $A$ is not empty, and $2$ is an upper bound of $A$,
> 2. $A$ has no greatest element,
> 3. among the upper bounds of $A$ in $\mathbb Q$ there is no smallest one.
>
> So $A$ has no least upper bound in $\mathbb Q$.
>
> **The rolling.** For a rational number $b>0$ let $N(b)=\frac12\left(b+\frac2b\right)$. Then
>
> $N(b)^2-2=\left(\frac{b^2-2}{2b}\right)^2$ and $b-N(b)=\frac{b^2-2}{2b}$.

How to read the signs: $\lbrace q\in\mathbb Q : q^2<2\rbrace$ is the set of all rational numbers $q$ for which $q^2<2$ holds. The negative fractions with a square below $2$ are in it too, and nothing changes, because $1$ is larger than all of them.

The two formulas are the proof. If $b$ is an upper bound, then $b\ge1$, because $1$ is in $A$. By Chapter 3, $b^2\ne2$. If $b^2<2$, then $\frac2{N(2/b)}$ would be a larger member of $A$, and $b$ would be no bound. So $b^2>2$. By the first formula $N(b)^2>2$, so $N(b)$ is an upper bound too, and by the second one it is smaller than $b$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The place with the square $2$ | The diagonal swings down to the rail | Show where a fraction is missing |
| The rolling | The middle of $b$ and $\frac2b$ | Come near quickly, from both sides |
| No first and no last | The iron strip that cannot be cut | See that the gap has no edges |
| Upper bound | A number that no member exceeds | Speak about the far side of a heap |
| Least upper bound | The stop at $1$ | Tell an edge from a gap |

## Think about it

1. Roll once from $b=1$. Where do you land, before the click or behind it?
2. For the square $3$ one takes the middle of $b$ and $\frac3b$. Begin with $2$ and roll twice. How far is the square of the result from $3$?
3. Does the wheel click at the edge of the heap of all fractions with a square below $\frac94$?

::: {.answers}
**Answers.** 1. The partner of $1$ is $2$, and the middle is $\frac32$. This is behind the click, because $\frac94>2$. The square of the middle is above $2$ from each positive fraction. 2. The first roll gives $\frac12\left(2+\frac32\right)=\frac74$, and the second gives $\frac12\left(\frac74+\frac{12}7\right)=\frac{97}{56}$. Its square is $\frac{9409}{3136}$, and $3=\frac{9408}{3136}$. It is off by $\frac1{3136}$. 3. No. The least upper bound is $\frac32$, because $\frac32\cdot\frac32=\frac94$. There is a sleeper.
:::

## History notes

**A square on a lump of clay.** In the Babylonian collection of Yale University there is a tablet with the number YBC 7289. A square with its two diagonals is drawn on it, and beside it stand three numbers. The scribe counted in sixties. The side of the square is 30. On the diagonal stands 1;24,51,10, and that is $1+\frac{24}{60}+\frac{51}{3600}+\frac{10}{216000}$, or about 1.41421296. The diagonal of a square with the side 1 is about 1.41421356. The third number is 42;25,35, and it is 30 times the first one: the length of the diagonal of this square.

*Source: J. J. O'Connor and E. F. Robertson, "Pythagoras's theorem in Babylonian mathematics", MacTutor History of Mathematics, University of St Andrews.*
