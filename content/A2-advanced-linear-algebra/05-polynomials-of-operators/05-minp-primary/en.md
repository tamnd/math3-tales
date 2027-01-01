---
title: Four Dials, Two Dials, Two Dials
form: 2
quote: "Three curtains, please. I cannot say what is behind them. I can say that there are three."
by: "Order form of the drawing office"
---

The draughtswoman had ordered three curtains for Number Eight. The first was to be four dials wide, the second and the third two dials each. This made people curious, because nobody is allowed to open Number Eight, and nobody had told her that it has three rooms.

Number Eight stands at the bottom of the Dark Works. It has eight dials, one beat of it is an operator on a space of dimension eight, and nobody can draw this. "I don't look inside," said the draughtswoman. "I cut the recipe into parts, and the parts tell me the rooms." She promised to show it. First she put a smaller machine on the table, one that needs two curtains.

![Figure 1. The sketch for the order: three curtains for Number Eight. Nobody has looked inside, and nothing hangs there yet.](figs/01-en.svg)

## What one factor leaves

The small machine has two dials and the plate

$$A=\begin{pmatrix}4&-2\\1&1\end{pmatrix}\qquad\det(xI-A)=x^2-5x+6=(x-2)(x-3)$$

By 5.4 this recipe silences it. Each factor alone does not. Alice gave the push $(5,3)$, and after one beat the dials showed $(4\cdot5-2\cdot3,\ 5+3)=(14,8)$. The factor $x-2$ leaves $(14,8)-2\,(5,3)=(4,2)$. The factor $x-3$ leaves $(14,8)-3\,(5,3)=(-1,-1)$.

These two rests are worth a second look. The rest $(4,2)$ has already been through $x-2$. If it now goes through $x-3$, both factors have worked, and there must be silence. So $x-3$ silences $(4,2)$, which means that one beat makes it three times as large: $(12,6)$. In the same way $(-1,-1)$ is silenced by $x-2$, and one beat makes it twice as large. What one factor leaves lies in the room of the other.

And there is more. The difference of the two rests is $(4,2)-(-1,-1)=(5,3)$, the push that Alice had given. This is no accident, because

$$(x-2)-(x-3)=1$$

and the recipe 1 gives back each push as it is. This is the line from the draughtswoman's cuff, for two factors that share no piece.

Take care with the sign. In this difference the second factor stands with a minus. It left $(-1,-1)$, so its part in the sum is $(1,1)$. The recipe for this part is $-(x-3)=3-x$, and with the machine in it, $3I-A$. So each push falls into two shares, and one finds them with one beat and two small sums.

| Push | Share for $x-3$: $(A-2I)$ of it | Share for $x-2$: $(3I-A)$ of it | Together |
| --- | --- | --- | --- |
| $(5,3)$ | $(4,2)$ | $(1,1)$ | $(5,3)$ |
| $(1,0)$ | $(2,1)$ | $(-1,-1)$ | $(1,0)$ |
| $(0,1)$ | $(-2,-1)$ | $(2,2)$ | $(0,1)$ |

The first share lies on the line of $(2,1)$, the second on the line of $(1,1)$. They are the two rooms of the machine, and Alice had found them without looking for an eigenvector.

![Figure 2. The push (5, 3) and its two shares. On one line a beat is "times 2", on the other it is "times 3".](figs/02-en.svg)

Could the same push have other shares? Suppose that $v=a+b$ and also $v=a'+b'$, with $a$ and $a'$ in the room of $x-3$, and $b$ and $b'$ in the room of $x-2$. Then $a-a'=b'-b$. The left side lies in the first room and the right side in the second, so this push, call it $w$, lies in both. Both factors silence $w$, and so does their difference. But their difference is the recipe 1, which gives back $w$ as it is. So $w=0$, and $a=a'$ and $b=b'$. There is only one way to split a push. This is what Chapter 4 calls a **direct sum** of rooms.

::: {.verse}
**What Is Left**

| Whatever $x-2$ lets through
| Is silenced then by $x-3$.
| Subtract the other rest, and you
| Get back the push, as it must be.
:::

Nothing in this depends on the numbers 2 and 3. Let $p$ and $q$ be two recipes that share no piece, such that $pq$ silences the machine $T$. By 5.1 there are $s$ and $t$ with $sp+tq=1$. Put $T$ in and give it a push $v$:

$$v=s(T)\,p(T)\,v+t(T)\,q(T)\,v$$

The first part has been through $p$, so $q$ silences it. The second has been through $q$, so $p$ silences it.

## Scissors that do not cut

Oliver wanted curtains for the machine $\begin{pmatrix}2&1\\0&2\end{pmatrix}$ too. Its recipe is $(x-2)(x-2)$. "Two factors, so two rooms," he said, and this was wrong, as the curtains soon showed. He fed it the first factor. The push $(a,b)$ goes to $(2a+b,\ 2b)$, and minus $2\,(a,b)$ this leaves $(b,0)$. He fed it the second factor and got $(b,0)$ again. Both rooms were the line of $(1,0)$. Their two curtains would have hung in front of the same spot, and a push such as $(0,1)$ stood outside both.

![Figure 3. Two factors that are the same. Whatever x − 2 leaves lies on one line, and this line is the room of both.](figs/03-en.svg)

The two factors share a piece, namely all of it. Each mixture of $x-2$ and $x-2$ has the factor $x-2$, so one never gets 1. For this reason the power of one factor must stay together. The recipe $(x-2)^2$ has one room, and this is the whole plane.

## Down to Number Eight

Now they went down with the lift. The draughtswoman had found the recipe of Number Eight as in 5.3, by a push on each single dial. Her field was the fractions.

| Push on dial | What the beats do | Its shortest recipe |
| --- | --- | --- |
| 3 | 3 goes to 2, 2 to 1, and from 1 it is gone | $x^3$ |
| 2, 1 | the same stair, entered further down | $x^2$, $x$ |
| 4 | gone after one beat | $x$ |
| 5, 6 | after two beats the push with the other sign | $x^2+1$ |
| 7, 8 | push, one beat and two beats add up to 0 | $x^2+x+1$ |

The first beat of these eight pushes also gives the whole rule of the machine. If the dials show $d_1$ to $d_8$, then one beat later they show this:

| Dial | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| shows | $d_2$ | $d_3$ | $0$ | $0$ | $-d_6$ | $d_5$ | $-d_8$ | $d_7-d_8$ |

The least common multiple of the five recipes is the shortest recipe of the whole machine, and it has three parts without a common piece:

$$x^3\,(x^2+1)\,(x^2+x+1)$$

She gave a push with 1 on all eight dials. Then she fed the machine two of the three parts, and left out a different one each time. This is a sum of a few readings. Whoever has paper can check it with the rule above, and here we print only the results.

| Fed | Left out | The dials 1 to 8 show |
| --- | --- | --- |
| $(x^2+1)(x^2+x+1)$ | $x^3$ | $4,2,1,1,0,0,0,0$ |
| $x^3\,(x^2+x+1)$ | $x^2+1$ | $0,0,0,0,1,1,0,0$ |
| $x^3\,(x^2+1)$ | $x^2+x+1$ | $0,0,0,0,0,0,1,0$ |

"The noise that is left comes from the room that was left out," said Oliver, and he was right. In the last line only dial 7 hums, but this was only one push. To know how wide a room is, she gave a push on each dial singly and fed the same two parts each time. Then she counted how many of the eight rests are independent. With $x^3$ left out there were four, and in the other two cases two. So behind the three curtains there are four dials, two dials and two dials.

![Figure 4. Number Eight, fed with two of its three parts. Only the room of the third part still makes a noise.](figs/04-en.svg)

## Twelve beats

To hang a curtain one must know where it goes. To split a push one needs the exact shares. There is a mixture of the three parts that gives 1, but for Number Eight the draughtswoman had something shorter. She only pressed the button and waited.

Dials 1 to 4 are at 0 after three beats and stay there. Dials 5 and 6 have the other sign after two beats, so they come back after four. Dials 7 and 8 come back after three, because

$$x^3-1=(x-1)(x^2+x+1)$$

The last factor silences these two dials. So $x^3-1$ silences them too, and this means that three beats and no beat give the same. So twelve beats are right for all: 0 on the dials 1 to 4, and the push as it was on the dials 5 to 8. After six beats the dials 7 and 8 are back too, but 5 and 6 have made a turn and a half and show the other sign. With 1 on all dials:

| Reading | The dials 1 to 8 show |
| --- | --- |
| push | $1,1,1,1,1,1,1,1$ |
| after 6 beats | $0,0,0,0,-1,-1,1,1$ |
| after 12 beats | $0,0,0,0,1,1,1,1$ |

The push minus the last reading is the share of the first room. Half the sum of the two lower lines is the share of dials 7 and 8, because on 5 and 6 the signs cancel. Half their difference is the share of dials 5 and 6. So all three shares are recipes in the machine: $1-x^{12}$, $\tfrac12(x^{12}+x^6)$ and $\tfrac12(x^{12}-x^6)$.

![Figure 5. Three readings of Number Eight, and the three shares that one makes of them.](figs/05-en.svg)

::: {.verse}
**Twelve Beats**

| Three beats, and one to four are clear.
| Four beats, and five and six are back.
| Three beats bring eight and seven here.
| At twelve all eight are right on track.
:::

One thing the recipe does not tell. The part $x^3$ has the power 3, and its room has four dials. The power says how long a push can last in the room: three beats, on the stair of dials 3, 2 and 1. Dial 4 is there as well and is gone after one beat, and so the shortest recipe does not notice it. The width of a curtain one must measure as above, by counting independent rests.

## The road so far

![Figure 6. From a recipe in parts to the rooms of a machine.](figs/06-en.svg)

If a recipe falls into parts that share no piece, the machine falls into rooms, one for each part. The share of a push in a room is itself a recipe of the machine, so one finds it from outside. A power like $x^3$ is not cut, because its factors share a piece. This does not mean that its room is all of one piece: dial 4 of Number Eight is in the room of $x^3$ and has nothing to do with the stair.

The curtains came on a Thursday, and Euclid moved from the basket behind the one with four dials. The small machine on the table had been the kindest of all: in each of its two rooms a beat was only the multiplication by one number. How does one see from the recipe alone that a machine is as kind as that?

## The mathematical secret

> **Two parts.** Let $T$ be an operator on $V$, and let $p$ and $q$ be coprime polynomials with $(pq)(T)=0$. Then $V=\ker p(T)\oplus\ker q(T)$.
>
> **Primary decomposition.** Let $V$ have finite dimension, and let $m_T=p_1^{e_1}\cdots p_k^{e_k}$ with different irreducible $p_i$ with leading coefficient 1. Let $V_i=\ker p_i(T)^{e_i}$. Then:
>
> 1. $V=V_1\oplus\cdots\oplus V_k$, and $T$ maps each $V_i$ to itself.
> 2. On $V_i$ the minimal polynomial of $T$ is $p_i^{e_i}$.
> 3. The projection onto $V_i$ along the other rooms is a polynomial in $T$.

The sign $\oplus$ means a direct sum: each vector is a sum of shares from the rooms, in one way only. A projection is the operator that gives the share. For $k$ parts one cuts again and again with the first statement. Statement 2 has a short reason. If a recipe shorter than $p_i^{e_i}$ silenced the room $V_i$, then this recipe times the other parts would silence all rooms, and it would be shorter than $m_T$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| The rest of one factor | $(4,2)$ and $(-1,-1)$ | Get into a room without a plan |
| $(x-2)-(x-3)=1$ | The push comes back | Split each push, in one way only |
| Coprime parts | Three curtains | Cut a machine into rooms |
| The same factor twice | Two curtains before one spot | Keep a power together |
| Shares are recipes | Six beats and twelve beats | Find the shares from outside |
| Power and width | $x^3$ with four dials | Not confuse time and size |

## Think about it

1. The plate $\begin{pmatrix}1&1\\0&2\end{pmatrix}$ has the recipe $(x-1)(x-2)$. Split the push $(1,3)$ into its two shares.
2. A machine has the shortest recipe $x^2-x$. Which recipes give the two shares of a push?
3. On the clock with five hours, $x^2+1$ is $(x+2)(x+3)$, and $x^2+x+1$ has no root. How many curtains does Number Eight need there?

::: {.answers}
**Answers.** 1. One beat makes $(4,6)$ of $(1,3)$. The factor $x-1$ leaves $(3,3)$, which lies in the room of $x-2$. Twice the push minus one beat is $(2,6)-(4,6)=(-2,0)$, and this lies in the room of $x-1$. The test: $(3,3)+(-2,0)=(1,3)$. 2. $x$ and $1-x$, because $x+(1-x)=1$. The first gives $Tv$, on which a beat changes nothing. The second gives $v-Tv$, and a beat sends it to 0. Such a machine is a projection. 3. Four. The room of dials 5 and 6 falls into two lines, one for each root. The recipe $x^2+x+1$ has degree 2 and no root, so it stays whole.
:::

## History notes

**A world champion cuts into parts.** Emanuel Lasker became World Chess Champion in 1894 and kept the title until 1921. In some of these years he played very little, because he was busy with mathematics. In 1905 he published a paper in the *Mathematische Annalen* in which he cut certain sets of polynomials, the ideals, into primary ones. These do for ideals what the prime powers do for whole numbers. In 1921 Emmy Noether carried his result over to a much larger class of rings. The word "primary" in our theorem is the same word: each room belongs to the power of one irreducible factor.

*Source: J. J. O'Connor and E. F. Robertson, "Emanuel Lasker", MacTutor History of Mathematics Archive.*
