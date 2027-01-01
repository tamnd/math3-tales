---
title: A Row of Halls
form: 2
quote: "I look after an empty room. Last week somebody stole the chair from it. Since then it is in order."
by: "The keeper of the small room on the left, in his yearly report"
---

Four times Oliver sent a number into the first hall, and four times the dial in the last hall stayed at 0.

It was Saturday, and he had gone through the back door of the store. Behind it lies a small room with nothing in it, then three halls, then again a small room with nothing in it. The first hall has one dial, the middle hall has two, and the last hall has one. Each dial has a knob, so one can also set it by hand. From hall to hall runs a pipe, and in each pipe sits a machine that passes on what it gets, in its own way.

Oliver turned the knob in the first hall to 3, ran past the middle hall without a look and read the last dial. It stood at 0. He ran back and tried 4, then 10, then 99. After the fourth run he sat down in the last hall and declared the whole row broken.

![Figure 1. The three halls between the two small rooms. Oliver has set 3 in the first hall, and the last dial shows 0.](figs/01-en.svg)

Where does the 3 stop? And is a machine broken if nothing comes out of it?

## What was sent and what is forgotten

Alice did not run. She stood in the middle hall and watched. When Oliver set 3, both dials there went to 3. When he set 4, both went to 4. So the first machine is a copier: $f(x)=(x,x)$. Then she took the two knobs herself and called out to the last hall.

| Set in the middle hall | Who set it | The last dial |
|---|---|---:|
| $(3,3)$ | Oliver, from the first hall | 0 |
| $(4,4)$ | Oliver, from the first hall | 0 |
| $(5,2)$ | Alice, by hand | 3 |
| $(3,0)$ | Alice, by hand | 3 |
| $(0,-3)$ | Alice, by hand | 3 |

The second machine is not broken. It takes the second number away from the first: $g(x,y)=x-y$. From a pair of two equal numbers it makes 0, and the copier makes nothing but pairs of two equal numbers. Let us call them twins.

So two sets meet in the middle hall. One is what the first machine brings, its image $\operatorname{im}f$. The other is what the second machine sends to $0$, its kernel $\ker g$. Since Wednesday we say that $g$ forgets these vectors. Here both sets are the line of all twins $(t,t)$.

Oliver's dial at 0 tells us one half of this: all that is brought is forgotten. The other half is that nothing else is forgotten. Alice put two spare machines into the second pipe, one after the other, and compared.

| Second machine | What it forgets | Compared with the twins |
|---|---|---|
| $x-y$ | the twins $(t,t)$ | the same |
| always $0$ | every pair, also $(5,2)$ | more than was sent |
| $x$ | the pairs $(0,t)$ | something else: $(3,3)$ gives 3 |

With the machine "always $0$" the last dial also stands at 0 for all that Oliver sends. But it stands at 0 for $(5,2)$ too, which nobody can send from the first hall. The row of halls is called **exact** at the middle hall if the two sets are equal:

$$\operatorname{im}f=\ker g$$

The word describes a fit. The second machine forgets what the first one brings, no more and no less.

![Figure 2. The plane of the middle hall, three times, with x to the right and y upwards. Blue is what the first machine brings. Orange is what the second machine forgets. They agree in the first picture.](figs/02-en.svg)

::: {.verse}
**The Last Dial**

| He set the dial at three, at four,
| At ten, at ninety-nine, and ran.
| The last hall's needle, as before,
| Stood at the nought where it began.
|
| The middle hall had, side by side,
| Two dials, and each one said the same.
| So when the next machine had tried
| To find a difference, none came.
:::

## What the small rooms are for

Why does anybody build a room with nothing in it? There is something in it. It holds the space $0$, which has the vector $0$ and no other, and for one vector nobody needs a dial. A pipe runs from the small room on the left into the first hall, and another runs from the last hall into the small room on the right. Both carry $0$ and nothing else. Now one can ask at each hall: is the same forgotten as was brought?

| At which hall | Brought there | If it is exact there |
|---|---|---|
| First | only $0$ | $f$ forgets only $0$ |
| Middle | $\operatorname{im}f$ | $g$ forgets what $f$ brings |
| Last | $\operatorname{im}g$ | $g$ reaches the whole last hall |

The first line says that no two numbers become the same pair, because their difference would be forgotten. So $f$ is injective. In the last line, the pipe into the small room forgets all that stands in the last hall. So all of it must have been brought by $g$, and $g$ is surjective. Our two machines pass all three tests: the copier sends only $0$ to $(0,0)$, and each number $t$ in the last hall comes from $(t,0)$.

If a row of three spaces between two zeros is exact at all three places, it is called a **short exact sequence**. One writes it in a line:

$$0\to U\xrightarrow{\;f\;}V\xrightarrow{\;g\;}W\to0$$

## Two, five, three

One floor lower, said Gessolk, there is another row, built and tested as exact. Its first hall has two dials and its last hall has three. Nobody has been in the middle hall for years, because the door is stuck. Each dial there can be set by itself, so the number of dials is the dimension. How many dials are behind the door?

The halls on both sides know it. The first machine is injective, so it brings a space of dimension 2 into the middle hall. The second machine forgets this and no more, and it fills the last hall, which has dimension 3. What is forgotten and what is reached add up to the whole, as we saw on Wednesday. So there are $2+3=5$ dials. Gessolk put her shoulder to the door, and there they were, with half a sandwich in front of the fourth.

![Figure 3. The three sizes as bars. The bar in the middle is made of the part that came from the left and of the part that goes on to the right.](figs/03-en.svg)

The count belongs to a stronger fact. The theorem of Wednesday says $V/\ker g\cong\operatorname{im}g$. Here $\ker g$ is $f(U)$, a copy of $U$, and $\operatorname{im}g$ is all of $W$. So the last hall is a copy of the quotient, $W\cong V/f(U)$. This also works backwards. If $U$ is any subspace of $V$, then

$$0\to U\to V\to V/U\to0$$

is a short exact sequence. The first map leaves each vector as it is, and the second is the quotient map of Tuesday.

You know one from school. The slope of $a+bx+cx^2$ is $b+2cx$. It forgets the constants $a$ and nothing else, and every $b+cx$ is a slope, namely that of $bx+\tfrac12cx^2$. So the constants, the polynomials of degree at most 2 and those of degree at most 1 stand in a short exact sequence, and the sizes are 1, 3 and 2.

And at the bottom of the Dark Works stands Number Eight, a machine with eight dials. One beat of it is one use of a linear map $A$ on a space $V$ of dimension 8. Figure 4 shows a beat. On dials 5 to 8 one can find the old numbers from the new ones. So a beat forgets the settings in which only dials 1 and 4 are not at $0$, and no others. They form a space $K$ of dimension 2, and the row is

$$0\to K\to V\xrightarrow{\;A\;}\operatorname{im}A\to0.$$

It is exact by the way it is built, so $\operatorname{im}A$ has the dimension $8-2=6$.

![Figure 4. One beat of Number Eight. The number on dial 3 goes to dial 2, and the number on dial 2 goes to dial 1. What stood on 1 and 4 is gone. A double arrow joins two dials that work as a pair and lose nothing.](figs/04-en.svg)

## A longer row

The same floor has a row of four halls, with the sizes 1, 3, 4, 2, between two small rooms and exact everywhere. In each hall the size is the sum of what was brought and what goes on.

| Hall | Size | Brought from the left | Goes on to the right |
|---|---:|---:|---:|
| First | 1 | 0 | 1 |
| Second | 3 | 1 | 2 |
| Third | 4 | 2 | 2 |
| Fourth | 2 | 2 | 0 |

What goes on from one hall is brought to the next, so it is a part of two neighbouring sizes. If we add the sizes with changing signs, each part comes once with plus and once with minus, and nothing is left: $1-3+4-2=0$. The same reason holds for every exact row of finitely many spaces of finite dimension between two zeros.

![Figure 5. The four sizes as bars. A part of one colour goes from one bar into the next. So the first and the third bar together are as high as the second and the fourth together.](figs/05-en.svg)

## The way back is a choice

The last dial of our first row shows 3. What stood in the middle hall? It may have been $(5,2)$ or $(3,0)$ or $(0,-3)$, or any other pair of their coset. But one may agree on a way back. Oliver proposed $s(t)=(t,0)$, and Alice proposed $r(t)=(0,-t)$. Both are linear, and if one applies $g$ afterwards, $t$ is there again. Such a linear map is called a **section** of $g$.

With a way back one can take each pair apart. Oliver looks at $(5,2)$. The last dial shows 3, his way back leads to $(3,0)$, and what is missing to $(5,2)$ is $(2,2)$, a twin. Alice comes back to $(0,-3)$, and she is missing $(5,5)$, also a twin:

$$\begin{gathered}(5,2)=(2,2)+(3,0)\\(5,2)=(5,5)+(0,-3)\end{gathered}$$

![Figure 6. The same pair, taken apart in two ways. The blue line is the line of twins. The orange lines are the two ways back.](figs/06-en.svg)

This works for any $v$ in the middle of any short exact sequence with a way back $s$. The difference $v-s(g(v))$ is sent by $g$ to $g(v)-g(v)=0$. So it is forgotten, and by exactness it came from $U$.

Could Oliver take $(5,2)$ apart in a second way, with another twin and another pair from his own way back? His pairs $(t,0)$ have the second number $0$. So the twin must bring the whole 2, and it can only be $(2,2)$. There is one way.

For two subspaces $A$ and $B$ of $V$ the same is true if they share only the vector $0$. Let $a+b=a'+b'$. Then $a-a'=b'-b$. This vector lies in $A$ and in $B$, so it is $0$, and $a=a'$ and $b=b'$. If in addition each vector of $V$ is such a sum, $V$ is called the **direct sum** of $A$ and $B$, written $V=A\oplus B$. Each of the two is a complement of the other, as we said on Wednesday.

With a section $s$ we have $V=f(U)\oplus s(W)$. We have just seen that every $v$ is a sum. And if $s(w)$ also lies in $f(U)$, then $g$ forgets it, so $0=g(s(w))=w$ and $s(w)=0$. One says that the sequence **splits**.

Is there a way back for every short exact sequence of vector spaces? Yes. One takes a basis of $W$ and chooses for each basis vector one vector that $g$ sends to it. On a basis a linear map may be given freely, and the rest follows. In infinite dimension we take it on trust, as in Chapter 1, that $W$ has a basis. But this way back is not given, and somebody has to choose it. At school this choice is the constant of integration. Who goes back from the slope $2x$ may take the curve that is $0$ at $0$, which is $x^2$, or the one that is $0$ at $1$, which is $x^2-1$. The quotient needs no such choice.

## A clock without a way back

Oliver thought that there is a way back wherever one can add. Alice took three clocks on which one may add hours and nothing more: one with two hours, one with four, one with two again. The first machine doubles the hour. The second asks if the hour is even or odd, and shows 0 or 1. What is brought to the big clock is 0 and 2. What is forgotten there is 0 and 2. The row is exact everywhere.

Now somebody wants a way back that respects adding. It must send 1 to an odd hour, 1 or 3. On the small clock $1+1=0$. On the big clock $1+1=2$, and $3+3=6$, which is 2 again. So what should go to 0 goes to 2, and there is no way back.

![Figure 7. The three clocks. The blue hours are brought from the left and forgotten to the right. No odd hour gives 0 when it is doubled.](figs/07-en.svg)

Did we not prove that there is always one? We proved it for vector spaces, and the hours of the big clock are no vector space over any field. Suppose they were. Let $v$ be the hour 2. It is not $0$, but $v+v=0$, that is $(1+1)v=0$. If the number $1+1$ of the field were not $0$, we could divide by it and get $v=0$. So $1+1=0$ in the field, and then every hour added to itself would give $0$. But the hour 1 gives $1+1=2$ on the clock, and the hour 2 is not the hour 0. So these hours have no basis, and our proof does not work for them. Such things in which one only adds and subtracts are called abelian groups, and with them one must ask each time if a row splits.

## The road so far

![Figure 8. From a dial at 0 to the choice of a way back.](figs/08-en.svg)

In the evening Gessolk turned off the steam. On Sundays the boiler is cleaned, and then, for one day, one can see everything in the gallery and try it by hand: the lamp, the blind, the floor with its nail. She put a sheet of squared paper on the stool and gave Oliver a piece of chalk.

Two people stand at two places of one line of light, and both follow the same rule. For which rules do they always end on one line again?

## The mathematical secret

> **Definition.** A row of linear maps is exact at a space $V$ if the image of the map that arrives at $V$ is the kernel of the map that leaves it. A short exact sequence is a row $0\to U\to V\to W\to0$, with maps $f:U\to V$ and $g:V\to W$, that is exact at $U$, $V$ and $W$.
>
> **What it says.** $f$ is injective, $\operatorname{im}f=\ker g$, and $g$ is surjective. Then $W\cong V/f(U)$. If $V$ has finite dimension, then $\dim V=\dim U+\dim W$.
>
> **The way back.** For a short exact sequence of vector spaces there is a linear map $s:W\to V$ with $g(s(w))=w$ for all $w$, a section of $g$. For each section, $V=f(U)\oplus s(W)$.
>
> **Longer rows.** If $0\to V_1\to V_2\to\dots\to V_n\to0$ is exact everywhere and all dimensions are finite, then $\dim V_1-\dim V_2+\dim V_3-\dots=0$.

All spaces are vector spaces over one field $F$. The $0$ at each end is the space that holds the vector $0$ alone. The sign $\oplus$ means the direct sum: each $v$ of $V$ is, in one way only, a vector of $f(U)$ plus a vector of $s(W)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Exact | The twins are brought, and the twins are forgotten | See what the next map forgets |
| $0$ on the left, $0$ on the right | Two small rooms | Write "injective" and "surjective" |
| $0\to U\to V\to V/U\to0$ | A subspace and its quotient in a line | Recognise a quotient |
| $5=2+3$ | The stuck door | Count without a look inside |
| $1-3+4-2=0$ | Parts that pass from bar to bar | Find a missing size |
| Section | Two ways back from 3 | Go back along $g$, by a choice |
| Direct sum | $(5,2)=(2,2)+(3,0)$ | Take each vector apart in one way only |
| A row that does not split | The clock with four hours | See what a basis is good for |

## Think about it

1. In the first pipe is now the machine $f(x)=(x,2x)$. Which second machine makes the row of halls exact, $2x-y$ or $x-y$?
2. A row between two small rooms is exact everywhere, and its halls have the sizes $2$, $5$, $n$ and $1$. Find $n$.
3. Gessolk wants a way back for $g(x,y)=x-y$ that leads from 3 to $(5,2)$. Which one is it? How does it take $(5,2)$ apart?

::: {.answers}
**Answers.** 1. It is $2x-y$. It forgets the pairs with $y=2x$, and these are the pairs $(x,2x)$ that are brought. It also reaches every number $t$, from $(0,-t)$. The machine $x-y$ sends $(1,2)$ to $-1$, so it does not forget what is brought. 2. $2-5+n-1=0$, so $n=4$. Test: 2 goes on from the first hall, $5-2=3$ from the second, $4-3=1$ from the third, and $1-1=0$ from the fourth. 3. It must be linear, so it sends 1 to a third of $(5,2)$: $r(t)=(\tfrac53t,\tfrac23t)$. Test: $\tfrac53t-\tfrac23t=t$. The pair $(5,2)$ lies on this way back, so it is $(0,0)+(5,2)$.
:::

## History notes

**Absent-minded and exact.** Witold Hurewicz was born in Łódź in 1904, studied in Vienna and was later an assistant in Amsterdam. He is best remembered for two discoveries. One is the higher homotopy groups, a tool for shapes, in 1935 and 1936. The other is the exact sequences, in 1941. His work led to a subject called homological algebra. In a dictionary of scientific biography he is called "a highly cultured and charming man, and a paragon of absentmindedness". This failing, it says there, probably led to his death. In 1956, on an outing of a conference in Mexico, he fell from an old pyramid, and he died two days later in Mérida.

*Source: J. J. O'Connor and E. F. Robertson, "Witold Hurewicz", MacTutor History of Mathematics Archive.*
