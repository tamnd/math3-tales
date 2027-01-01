---
title: The Workshop of the Ruler Maker
form: 2
quote: "Kindly fold the paper copy. I am made of brass, and the last visitor was very strong."
by: "A plate, to whoever picks it up"
---

The ruler maker has gone up in the lift to fetch lamp oil. On the bench she left a box of matches, a sheet of thin paper, a pen, and two boxes with dials. One lamp is still burning. That is enough for three experiments, as long as the matches stay unlit.

Each experiment begins with a question. Make a guess first, and cover the table below it with your hand until you have tried.

## The laboratory

### 1. Two boxes at a right angle

On the bench lie two flat boxes with two dials each. In the left one the hands show $1$ and $i$, and there they stay. In the right one the first hand shows $1$, and the second hand can be turned. It always keeps the length $1$. Somewhere on its way the two boxes stand at a right angle to each other, and then the ruler shows $0$.

::: {.play #crossed-hands}
![](figs/01-en.svg)

**Where must the free hand point so that the ruler shows $0$?** Say your guess aloud: right, up, left or down. On a screen you then turn the hand until the ruler shows $0$. After that take away the mirror, and look for $0$ once more.

On paper there is no hand to turn, and it goes like this. The ruler mirrors the left numbers, multiplies them by the right ones, dial by dial, and adds. Draw the right box four times, with the free hand at $1$, $i$, $-1$ and $-i$, and calculate the four results. Then do the same without the mirror.
:::

**Result.**

| The free hand | Ruler with the mirror | Old rule, without the mirror |
|---|---|---|
| right, $1$ | $1-i$ | $1+i$ |
| up, $i$ | $2$ | $\mathbf 0$ |
| left, $-1$ | $1+i$ | $1-i$ |
| down, $-i$ | $\mathbf 0$ | $2$ |

With the mirror, the boxes stand at a right angle if the two second hands point in opposite directions. Then the second product is $-1$, and it cancels the $1$ of the first dials. If the hands agree, the two boxes are equal, and the ruler shows $2$, the square of their length. The old rule has it the wrong way round. It finds its right angle between two equal boxes, so for this rule an arrow could stand at a right angle to itself. That was the box that did not fit in the drawer.

Between two of the four places the ruler shows something in between, and never $0$. If $b$ is the number on the free dial, it shows $1-ib$, and this is $0$ only for $b=-i$.

### 2. A ring of matches

Lay a match on the table. Put the next one with its foot at the head of the first, but turned by a quarter turn to the left. Go on like this. After four matches you are back at the start, as with the strokes of the pipe. Now take another angle: after each match turn by two fifths of a full turn, that is by $144$ degrees. Do you come back to the start? After how many matches? And for three eighths of a turn, $135$ degrees? Write your guess on the matchbox.

The turn is not the angle between two matches. Lay a strip of paper along the first match, so that it goes on straight beyond the head. From this strip you measure the turn to the next match, as in Figure 1. Between the two matches themselves only the rest of $180$ degrees is left. For $135$ degrees of turn this is $45$ degrees, and you get it if you fold a square corner of paper once in the middle. For $144$ degrees it is $36$ degrees. Draw this angle on paper with a protractor and cut it out.

**Result.**

| Turn after each match | Back at the start after | Full turns in all |
|---|---:|---:|
| $1/4$ | $4$ matches | $1$ |
| $1/5$ | $5$ matches | $1$ |
| $2/5$ | $5$ matches | $2$ |
| $3/8$ | $8$ matches | $3$ |
| $1/3$ | $3$ matches | $1$ |

![Figure 1. Five matches with one fifth of a turn, and five with two fifths. The second walk goes round twice before it closes. The dashed line continues the first match, and the turn is measured from it.](figs/02-en.svg)

The reason is the sum $S=1+q+q^2+\dots$ from the tale of the noise. Here $q$ is the number of size $1$ whose hand stands at the angle of the turn, and $N$ matches give $S=1+q+\dots+q^{N-1}$. Multiply by $q$: each match moves on to the place of the next one. At the front the $1$ is missing now, and at the end $q^N$ is new. So

$$qS-S=q^N-1.$$

If the $N$ turns together are whole rounds, then $q^N=1$ and $qS=S$. Since $q$ is not $1$, it follows that $S=0$, and you are at the start. If they are not whole rounds, then $q^N$ is not $1$, so $S$ is not $0$, and the ring is still open. So you only have to count how many matches it takes until the turns make whole rounds.

### 3. Folding a plate

Write the three plates on thin paper, large, and so dark that the ink shows through. Each of them belongs to a machine, and its numbers are measured with rods.

$$P=\begin{pmatrix}2&1+i&0\\1-i&5&3i\\0&-3i&1\end{pmatrix}$$

$$Q=\begin{pmatrix}2&1+i&0\\1+i&5&3i\\0&3i&1\end{pmatrix}\qquad R=\begin{pmatrix}2&1+i&0\\1-i&5i&3\\0&3&1\end{pmatrix}$$

Which of the machines can change sides at the ruler without anybody noticing? Guess. Then fold each sheet along the main diagonal, from the left upper corner to the right lower one, and hold it against the lamp. The ink of one half is now seen from behind. This does not matter: read which numbers lie on each other.

![Figure 2. The fold runs through the main diagonal. The short double arrows show two of the three pairs that meet.](figs/03-en.svg)

**Result.** Numbers that meet must be conjugates of each other, like $3i$ and $-3i$. A number on the fold meets itself, so it must be real.

| Plate | What meets | Its own partner? |
|---|---|---|
| $P$ | $1+i$ and $1-i$, $0$ and $0$, $3i$ and $-3i$ | yes |
| $Q$ | $1+i$ and $1+i$, $3i$ and $3i$ | no |
| $R$ | all pairs fit, but $5i$ lies on the fold | no |

With a single arrow one can check the last line. Let $v=(0,1,0)$. Then $Rv=(1+i,\ 5i,\ 3)$, and the ruler shows $5i$ between $v$ and $Rv$. For a machine that is its own partner this number would be real.

## Puzzles

The first ones are easy. For the last two take a chair.

1. How long is the arrow $(1+i,\ 2,\ -i)$?
2. For which number $z$ does $(1,z)$ stand at a right angle to $(2,i)$?
3. Two arrows both have length $2$, and the ruler is said to show $3-4i$ between them. Is that possible?
4. A gauge shows $\varphi(v)=2v_1+iv_2$. Which arrow $a$ is hidden in it, so that $\varphi(v)=\langle a,v\rangle$ for all $v$?
5. Write the plate of the partner of $T=\begin{pmatrix}i&2\\0&1-i\end{pmatrix}$.
6. The machine "swap" exchanges the two numbers of an arrow. Show that the machine $H=\frac12\begin{pmatrix}1+i&1-i\\1-i&1+i\end{pmatrix}$ is unitary. Then let an arrow go through it twice.
7. Say before you calculate what kind of eigenvalues $A=\begin{pmatrix}0&1-2i\\1+2i&4\end{pmatrix}$ has. Then find them, and an eigenvector for each.
8. The pipe makes the strokes $2,0,2,0$. What are its four parts? Why are two of them $0$?
9. A machine is unitary and also its own partner. What happens if it runs twice? Which eigenvalues can it have? Find one that has an $i$ on its plate.

::: {.answers}
**Answers.**

1. The squares of the sizes are $2$, $4$ and $1$, so the length is $\sqrt7$.
2. For $z=-2i$. The ruler shows $2+\bar z\,i$, and this is $0$ for $\bar z=2i$.
3. No. The size of $3-4i$ is $5$, and by Cauchy and Schwarz the ruler shows a number of at most the size $2\cdot2=4$.
4. $a=(2,-i)$. The ruler conjugates the left side, so the factors stand mirrored in the arrow.
5. Turn it over and mirror it: $T^*=\begin{pmatrix}-i&0\\2&1+i\end{pmatrix}$.
6. Each column has the square of the length $\frac{2+2}4=1$. The ruler between the columns shows $\frac14\left((1-i)^2+(1+i)^2\right)=\frac14(-2i+2i)=0$. So $H$ is unitary. Twice through it gives $H^2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, and that is the swap. One could call $H$ half a swap. No plate with only real numbers can do this. The determinant of $H^2$ is the square of the determinant of $H$, and the determinant of the swap is $-1$. But the square of a real number is never $-1$.
7. Folded along the diagonal, $1-2i$ meets $1+2i$, and the numbers on the fold are real. So the eigenvalues are real. The product $(1-2i)(1+2i)$ is $5$, and so $-\lambda(4-\lambda)-5=0$. This gives $5$ and $-1$, with the eigenvectors $(1-2i,5)$ and $(-1+2i,1)$. The ruler between them shows $(1+2i)(-1+2i)+5=-5+5=0$.
8. $X=(2,0,2,0)$, and the squares are $4+4$ on both sides. This noise repeats already after two strokes. After two strokes the hands of $f_1$ and $f_3$ have made half a turn and stand at the opposite place, so what the first two strokes give is cancelled by the last two.
9. From $T^*T=I$ and $T^*=T$ it follows that $T^2=I$: after two runs everything is as before. If $Tv=\lambda v$, then $\lambda^2=1$, so only $1$ and $-1$ are possible. One example is $\begin{pmatrix}0&-i\\i&0\end{pmatrix}$.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How long is an arrow with complex numbers? | Mirror one factor: $\lVert v\rVert^2=\langle v,v\rangle$ | On this bench the left one is mirrored, in many books the right one |
| How does one get rods? | Plane off the projection, then bring to length $1$ | The rod stands on the left of the ruler |
| What is in a gauge? | One arrow $a$ with $\varphi(v)=\langle a,v\rangle$ | Only sure in finite dimension |
| What does the partner do? | $\langle T^*u,v\rangle=\langle u,Tv\rangle$; turn the plate over and mirror it | The plate must belong to rods |
| Which machines keep all lengths? | Unitary ones, $U^*U=I$ | In finite dimension, then also $UU^*=I$ |
| Which ones have only real eigenvalues? | For example all with $T^*=T$ | Turning over is too little, the mirror is needed |
| How does one take a noise apart? | With rods that turn | The factors $\frac1{\sqrt N}$ differ from book to book |

::: {.verse}
**The Ruler's Rule**

| Mirror the hands upon the left,
| Then multiply and sum.
| From any arrow with itself
| No minus sign can come.
|
| Machines change sides: the partner then
| Takes over at the wheel.
| If it is partner to itself,
| Its factors all are real.
|
| A noise is many hands that turn,
| Some slow and others fast.
| Each has a rod, and rod by rod
| You hold the noise at last.
:::

## The next door

The ruler is good now. In the last light of the lamp Alice went through the machines of the chapter and asked each of them for its eigenvectors. Would they make two rods at a right angle?

| Machine | Its eigenvectors | The ruler between them |
|---|---|---|
| plate $A$ with the $i$ (8.6) | $(i-1,1)$ and $(1-i,2)$ | $0$ |
| the new machine $U$ (8.5) | $(1,1)$ and $(1,-1)$ | $0$ |
| the stove $T$ (8.4) | $(1,0)$ and $(i,1)$ | $i$ |
| the old machine $L$ (8.5) | only $(1,0)$ and its multiples | there is no second one |

The first two machines, and also the one that moves each stroke up by one place, have a full set of rods that are eigenvectors. The other two do not. The stove has two eigenvectors, but not at a right angle, and $L$ has too few. The plate $A$ is its own partner, but $U$ is not, and neither is the machine that moves the strokes. So what do these three have in common, and can one see it on the plate before one has found a single eigenvector?
