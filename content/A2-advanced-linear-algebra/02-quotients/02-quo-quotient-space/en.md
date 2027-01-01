---
title: How to Add Two Shadows
form: 2
quote: "The saw is not needed for this task. Please bring back the saw."
by: "A note on the door of the tool room, Tuesday"
---

Two people can follow the same instruction, both without a mistake, and end so far apart that they have to shout.

This happened to Oliver and Alice on Tuesday, in the boiler gallery of the Dark Works, where a lamp throws the shadow of everything on a blind with numbered slats. Gessolk the stoker reads the shadows. She had given them two slips of paper. The first said "a walk to slat 1" and the second said "a walk to slat 4". They were to do one after the other, starting at the brass nail in the floor, and to tell her the slat of the place where they ended.

Each slip counts from the nail: a walk to slat 4 is one that ends on slat 4 if it starts at the nail. Whoever is already somewhere else takes the same steps from there.

A walk to slat 1 can end at many places, because each slat gets the light of a whole line on the floor. So each of the two chose a place, and each chose another one. Is there then one answer at all?

## Two walks, two ends

Oliver liked it short. He walked $(1,1)$, that is one step away from the blind and one step along it, and from there he walked $(0,2)$. Alice had more time. She walked $(3,2)$ and then $(4,4)$. The slat of a place $(x,y)$ has the number $2y-x$, because the light runs along $(2,1)$, so both could check their slips. And now they stood in the steam and called to each other.

![Figure 1. The floor from above, with the blind at the left. Oliver's walks are blue and Alice's are orange. The two ends lie on the dark line, and its light goes to slat 5.](figs/01-en.svg)

| Who | Walk to slat 1 | Walk to slat 4 | End | $2y-x$ |
|---|---|---|---|---:|
| Oliver | $(1,1)$ | $(0,2)$ | $(1,3)$ | $6-1=5$ |
| Alice | $(3,2)$ | $(4,4)$ | $(7,6)$ | $12-7=5$ |

Oliver had taken 4 steps in all, and Alice 13. They were six steps apart in one direction and three in the other, and they had the same slat. Gessolk wrote down 5 and was not surprised.

One can see the reason in the differences. Alice's first walk had $(2,1)$ more than Oliver's. Her second walk had $(4,2)$ more. At the end she was ahead by the sum:

$$(2,1)+(4,2)=(6,3)=3\,(2,1)$$

Each part lies along the light, so the sum lies along the light too. We called the set of all these differences $W$, the line of all multiples of $(2,1)$. The blind does not show them, and since $W$ is a subspace, two of them together are again one of them.

![Figure 2. What Alice has more than Oliver: first (2, 1), then (4, 2), together (6, 3). All of it lies in W.](figs/02-en.svg)

## The rule for lines

The set of all places with one shadow is a **coset**, and we write it $v+W$: start at $v$ and add everything in $W$. The two slips asked for the sum of two cosets, and the walkers found the rule for it. Take a point of each line, add the points, and take the line through the result:

$$(u+W)+(v+W)=(u+v)+W$$

For stretching it is the same: $c\,(v+W)=cv+W$. Three times Oliver's first walk is $(3,3)$, three times Alice's is $(9,6)$, and both have the slat $3$.

But look at the rule with a little mistrust. On the left stand two lines. On the right one needs two points $u$ and $v$, and these were picked by somebody. A rule of this kind is called **well defined** if the result is the same for every choice. This is something to be checked each time. Here is the check for all vectors at once. If $u'$ and $v'$ are other points of the same lines, then $u'=u+w$ and $v'=v+w'$ with $w$ and $w'$ in $W$. So

$$u'+v'=(u+v)+(w+w'),\qquad cu'=cu+cw$$

and since $w+w'$ and $cw$ lie in $W$, the new results are on the old lines.

## A rule that goes wrong

Oliver now thought that one can do with lines whatever one can do with points. He proposed the exchange: swap the two numbers of a walk. He tried it on slat 1 with his own point and got $(1,1)$ again, which is slat 1. Alice tried it with $(3,2)$ and got $(2,3)$, and this is slat $6-2=4$.

![Figure 3. The exchange of the two numbers. Before it, both points lie on one line. After it, they lie on two.](figs/03-en.svg)

So what is the exchange of slat 1? There is no answer, because it depends on who does it. One sees what went wrong if one lets the exchange work on the light itself. It turns $(2,1)$ into $(1,2)$, and this step is not in $W$. A difference that we had agreed not to see came back as one that everybody sees.

In the table, two people stand $(2,1)$ apart and both follow the rule. How far apart are they after it?

| Rule for points | What becomes of the difference $(2,1)$ | Is it a rule for lines? |
|---|---|---|
| add one fixed walk to each place | it stays $(2,1)$, in $W$ | yes |
| stretch by $3$ | $(6,3)$, in $W$ | yes |
| exchange the numbers | $(1,2)$, not in $W$ | no |

The first rule is not linear, for it moves the nail. The other two are linear, and for a linear rule $T$ one has to ask only one question: does $T$ send all of $W$ into $W$? If $T$ sends all of $W$ into $W$, then $T(u+w)=T(u)+T(w)$ is on the line of $T(u)$ for each $w$ in $W$. If $T$ sends one $w$ out of $W$, then the nail and $w$ lie on one line and their results do not.

::: {.verse}
**Two Walkers**

| "I walked thirteen and you walked four,
| So one of us went wrong."
| "Look at the slat, not at the floor,"
| Came back the stoker's song.
|
| They looked. His shadow and her own
| Fell both on number five.
| It is one line of light alone
| On which they both arrive.
:::

## A space whose vectors are lines

Now we have things that one can add and stretch. In the first chapter of this book a collection of things with these two operations was called a vector space if ten laws hold. Our lines obey them too. The sum of two lines is again a line, and so is a multiple. The other laws come from the points. For example $u+v=v+u$ holds for the points, so $(u+W)+(v+W)$ and $(v+W)+(u+W)$ are the line through the same point.

The space of all cosets of $W$ is called the **quotient space** of $V$ by $W$. One writes $V/W$ and reads it "$V$ modulo $W$". Here $V$ is the floor.

Oliver had brought a saw. He had heard that one would take $W$ out of $V$, and he wanted to begin at the nail. But nothing is taken out of the floor. All the lines are still there, also $W$. What changes is what we call one vector: it is now a whole line.

| | On the floor $V$ | In $V/W$ |
|---|---|---|
| One vector | a place | a whole line |
| The zero vector | the nail | the line $W$ through the nail |
| The sum | walk after walk | the line of the end, whoever walks |
| The opposite of slat 1 | $(-1,-1)$ | the line with slat $-1$ |

The change from a place to its line is itself a map. It is called the **quotient map** $q$, and $q(v)=v+W$. Our rule says that $q(u+v)=q(u)+q(v)$ and $q(cv)=c\,q(v)$, so $q$ is linear. It reaches each line. And it sends to zero exactly the vectors with $v+W=W$, which are those in $W$. So $W$ is the kernel of $q$, that is the set of everything that $q$ sends to zero.

![Figure 4. The quotient map. Each line on the floor becomes one point with the number of its slat, and W becomes the zero.](figs/04-en.svg)

How large is $V/W$? The line of slat $n$ meets the blind at the place $(0,\frac n2)$, so it is $\frac n2$ times the line of $(0,1)$. One vector is enough to build all of them. The floor has dimension $2$, and $V/W$ has dimension $1$.

## A tune without its height

Is the size always found by a subtraction? Look at something with three numbers. When she stirs, Gessolk hums tunes of three notes. We write for each note how many keys of a piano it lies above the lowest key, and between two keys we allow all the notes in between. On Monday she hummed $(2,3,5)$ and on Tuesday $(4,5,7)$, and everybody said that it was the same tune, only two keys higher.

So here one agrees not to hear how high a tune begins, and $W$ is the line of all multiples of $(1,1,1)$. To get a name for the tune, let it begin with $0$: subtract the first number from all three.

$$(2,3,5)-2\,(1,1,1)=(0,1,3)=(4,5,7)-4\,(1,1,1)$$

![Figure 5. Two tunes of three notes, and the name that both have when they begin with 0.](figs/05-en.svg)

This member of the coset is called its **normal form**. Two tunes are the same exactly when their normal forms are the same. In a normal form two numbers are free, and any tune is built from $(0,1,0)$, $(0,0,1)$ and a multiple of $(1,1,1)$, which we have agreed not to hear. So the dimension is $2$, which is $3-1$. That the first note is the one to become $0$ was our choice. One could take the last one as well and get $(-3,-2,0)$, another name for the same tune.

In general it goes like this. Take a basis of $W$, for example $w_1$ to $w_k$, and add vectors $v_1$ to $v_m$ until you have a basis of $V$. Each vector is a linear combination of all these. In $V/W$ the part with the $w$ falls away, so the cosets of $v_1$ to $v_m$ build everything. And none of them is superfluous: if a linear combination of the $v$ is zero in $V/W$, it lies in $W$, so it is also a linear combination of the $w$. In a basis this happens only if all its numbers are $0$. So

$$\dim V/W=\dim V-\dim W$$

for each space $V$ of finite dimension.

## Why it is called a quotient

If one subtracts the dimensions, why does the name speak of division? For this one must count vectors, and on the endless floor one cannot. But on the clock with five hours from Chapter 1 one can. There one counts $0,1,2,3,4$ and then again $0$. Five is a prime number, so each hour except $0$ has a reciprocal, and the hours are a field. The pairs of hours are a small floor with $5\cdot5=25$ places.

Let $W$ be the multiples of $(1,2)$. There are five: $(0,0)$, $(1,2)$, $(2,4)$, $(3,1)$ and $(4,3)$. To get the normal form of $(x,y)$ we subtract $x\,(1,2)$, and this leaves $(0,y-2x)$. So $(1,4)$ has the name $(0,2)$. And $(3,3)$ has the name $(0,3-6)$. Three hours back from $0$ is $2$, so this is $(0,2)$ as well.

![Figure 6. The 25 places, coloured by their coset. The number in a dot is y - 2x on this clock. Each coset has one member in the first column, marked with a ring, and this is its name.](figs/06-en.svg)

The $25$ places fall into $5$ cosets with $5$ members each, and $25/5=5$. The number of vectors is divided. With $5^2$ and $5^1$ this gives $5^{2-1}$, and in the exponent it is again a subtraction.

## The road so far

![Figure 7. From two walks to the size of the quotient.](figs/07-en.svg)

Gessolk needed a new wooden grip for the hatch of the boiler, and Oliver sawed it. Behind the hatch, she said, there is a dial. Whatever one shovels in, it shows one number.

How much of what goes in can one learn from it?

## The mathematical secret

> **Definition.** Let $W$ be a subspace of a vector space $V$ over a field $F$. The quotient space $V/W$ is the set of all cosets $v+W$ with $(u+W)+(v+W)=(u+v)+W$ and $c\,(v+W)=cv+W$. These rules do not depend on the representatives. The zero of $V/W$ is $W$.
>
> **The quotient map.** $q:V\to V/W$, $q(v)=v+W$, is linear and onto, and $\ker q=W$.
>
> **The dimension.** If one completes a basis of $W$ to a basis of $V$, the cosets of the new vectors are a basis of $V/W$. If $V$ has finite dimension, then $\dim V/W=\dim V-\dim W$.

The slash in $V/W$ is a name and asks for no division. A representative is any point of a coset. "Onto" means that each coset is reached, and $\ker q$ is the kernel. The two operations, the map and the sentence about the bases hold over every field and also for spaces without finite dimension. Only the subtraction needs finite numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum of cosets | Two walks, whoever takes them | Calculate with lines |
| Well defined | Two people choose and compare | Find rules that break |
| Zero of $V/W$ | The line through the nail | Know when a thing counts as nothing |
| Quotient map $q$ | From the floor to the blind | Forget exactly $W$ |
| Normal form | The tune begins with 0 | Give each coset one name |
| $\dim V/W$ | Three notes less the height | Count what is left |

## Think about it

1. Oliver has another rule. It gives for each walk its first number. Two people take walks to slat 1. Must they get the same number? So can one say "the number of slat 1"?
2. Which of the tunes $(5,4,9)$, $(1,0,5)$ and $(3,2,6)$ are the same?
3. In space let $W$ be the plane of all $(x,y,0)$. What is a vector of $\mathbb R^3/W$, what is its zero, and what is the dimension?

::: {.answers}
**Answers.** 1. No. The walk $(1,1)$ gives $1$ and the walk $(3,2)$ gives $3$, and both go to slat 1. So the rule gives no number to the line, and it is not well defined there. 2. The normal forms are $(0,-1,4)$, $(0,-1,4)$ and $(0,-1,3)$. So the first two are the same tune. 3. A vector is a whole horizontal plane, the set of all points with one height $z$. The zero is the plane $z=0$, which is $W$. One number names a plane, so the dimension is $1=3-2$.
:::

## History notes

**Neither new nor difficult.** In a paper of 1889 Otto Hölder explained what one gets if one puts the members of a group, a set with one operation and three rules for it, into classes and calculates with the classes. He said that the idea was neither new nor difficult, but that it was not valued enough. The name quotient for it was in use a few years later. In the same year Tübingen offered him a post, but he had had a mental collapse and lay in a clinic, where he could not answer. His brother Eduard, a professor of law, accepted for him. Otto recovered and gave his first lecture there in June 1890. With a subspace in the place of his subgroup, his classes are our lines of light.

*Source: J. J. O'Connor and E. F. Robertson, "Otto Ludwig Hölder", and Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (Q)", MacTutor History of Mathematics Archive.*
