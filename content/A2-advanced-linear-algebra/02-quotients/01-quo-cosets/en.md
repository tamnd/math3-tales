---
title: All on One Slat
form: 2
quote: "One bucket. Whoever says three has been in the steam too long."
by: "The stoker's list of tools, Monday"
---

Gessolk the stoker had lost two coal buckets, and she had lost them behind the third.

The boiler gallery of the Dark Works lies deep under the Valley of Engines, and it is so full of steam that nobody there looks at a thing directly. At the far end burns a lamp with a thick glass, which sends all its light the same way across the floor. At the near end hangs a blind with numbered slats. Behind the blind sat Gessolk with her ladle, looking at shadows. On this Monday she saw one shadow, on slat 1, and she wrote one bucket in her list.

Oliver had put down three buckets himself. He went into the steam, touched them one after another and counted them aloud. Then he came back to the blind and counted again, and there was one.

How can three things on the floor be one thing on the blind? And what has the blind left out?

## The floor from above

There is a brass nail in the floor, at the foot of the blind. From the nail one counts steps, first $x$ steps away from the blind and then $y$ steps along it. The three buckets stood at $(1,1)$, $(3,2)$ and $(5,3)$. The light comes from the other side: for each $2$ steps that it goes towards the blind, it goes $1$ step to the side.

![Figure 1. The floor of the gallery from above. Each number at the left edge is a slat of the blind. The light that passes the three buckets ends on slat 1.](figs/01-en.svg)

Follow the light from the bucket at $(5,3)$. Two steps towards the blind and one to the side, and it is at $(3,2)$, where the next bucket stands. Again two and one, and it is at $(1,1)$, at the bucket nearest to the blind. From there it has only one more step to go, so it moves half a step to the side. It reaches the blind half a step from the nail. The slats are half a step apart, so this is slat 1.

For any other place one can do the same, and there is a short way to write it. The light needs $x$ steps to the blind, and on the way it moves $\frac x2$ steps to the side. So it reaches the blind $y-\frac x2$ steps from the nail. With two slats to a step, this is the slat with the number $2y-x$.

| Thing | Place | $2y-x$ | Slat |
|---|---|---:|---:|
| First bucket | $(1,1)$ | $2-1$ | 1 |
| Second bucket | $(3,2)$ | $4-3$ | 1 |
| Third bucket | $(5,3)$ | $6-5$ | 1 |
| Euclid the cat | $(2,2)$ | $4-2$ | 2 |
| A stool | $(0,2)$ | $4-0$ | 4 |
| The brass nail | $(0,0)$ | $0-0$ | 0 |

Between two slats we think of more slats, as thin as we like, so that every place on the floor has one. The floor itself goes on as far as we need.

## Which differences do we agree not to see?

Gessolk asked Alice to find out what the three buckets had in common. Alice did not look at the buckets. She looked at the steps from one to another:

$$(3,2)-(1,1)=(2,1),\qquad(5,3)-(1,1)=(4,2)$$

The second is twice the first, and both lie along the light. A bucket may be moved by $(2,1)$, or by any multiple of it, and the shadow stays where it is. In the number $2y-x$ one can see why: $y$ grows by $1$, which gives $2$ more, and $x$ grows by $2$, which takes the $2$ away again.

It works backwards too. Suppose two places have the same slat, and the step from one to the other is $(a,b)$. Then $2b-a=0$, so $a=2b$, and the step is $(2b,b)=b\,(2,1)$. So the blind leaves out exactly the multiples of $(2,1)$ and no other difference. We give them a name:

$$W=\{t\,(2,1): t\in\mathbb R\}$$

Read this as "all vectors $t\,(2,1)$, where $t$ is any real number". The braces hold a set, and the sign $\in$ means "lies in". This $W$ is the line of light through the nail. It is a subspace, as in Chapter 4 of the first book: it contains $(0,0)$, and one can add and stretch in it without leaving it.

You can think of the blind as an agreement. Everybody who sits behind it has agreed not to see the differences in $W$. All other differences are still there. The cat sits only one step from the first bucket in each direction, but $(1,1)$ is not a multiple of $(2,1)$, and so the cat has a shadow of its own.

## Three labels, one line

Oliver wanted the matter settled with chalk. On the floor he drew the line of all places that are hidden behind the bucket at $(1,1)$ or in front of it. One gets them by starting at $(1,1)$ and adding everything in $W$:

$$(1,1)+W=\{(1,1)+t\,(2,1): t\in\mathbb R\}$$

For $t=1$ this is $(3,2)$, and for $t=\frac12$ it is $(2,\frac32)$. For $t=-1$ it is $(-1,0)$, a place behind the blind, for the line does not stop there. Such a set is called a **coset** of $W$. One reads "one, one plus $W$", and one means the whole line and not a point.

Then he wrote a second label for the second bucket, $(3,2)+W$, and a third for the third, $(5,3)+W$. With the two labels in his hand he walked up and down and looked for the two lines that belonged to them. But from $(3,2)$ one gets with $t=-1$ to $(1,1)$ and with $t=1$ to $(5,3)$, and further steps lead to the same places as before. There was one line, and in the end all three labels lay on it.

![Figure 2. One line with three names. The arrows are the differences, and both lie along the light.](figs/02-en.svg)

The point in the name is called a **representative**. It speaks for the whole line, and any other point of the line could do it as well. When do two names mean the same line? One need not compare all the points. One subtraction is enough: $u+W$ and $v+W$ are the same coset exactly when $u-v$ lies in $W$.

Here is the reason. Suppose $u-v$ is some $w$ in $W$, so $u=v+w$. Each point of $u+W$ is $u+w'$ with a $w'$ in $W$, and $u+w'=v+(w+w')$. Since $w+w'$ is again in $W$, this point is also in $v+W$. The same works from $v$ to $u$, because $v=u-w$. So the two lines have the same points. Now the other direction: if the two lines are the same, then $u$, which lies on its own line, lies on $v+W$. So $u=v+w$, and $u-v=w$ lies in $W$.

::: {.verse}
**One Shadow**

| Three buckets stood along the beam,
| One shadow met the blind.
| She wrote "One bucket" in the steam,
| And two were left behind.
|
| So push a bucket down the light,
| The blind will never know.
| But push it sideways, left or right,
| And see its shadow go.
:::

## No gap and no crossing

Can two different lines of light share a point? Suppose that $p$ lies on $u+W$ and also on $v+W$. Then $p=u+w$ and $p=v+w'$, with $w$ and $w'$ in $W$. So $u+w=v+w'$, and therefore $u-v=w'-w$. This difference is again in $W$, and by our test the two cosets are the same. So two cosets are either the same or have no point in common.

And no point is left out, because each $v$ lies on its own coset $v+W$: take $w=0$. The whole floor is ruled like a page in a copybook. Each place is on exactly one line, and each line has its slat.

![Figure 3. The floor is ruled with cosets, and the number of each is at its slat on the left. The dark line goes through the nail, and it is W itself.](figs/03-en.svg)

Whoever has read the book on sets knows the general name for this. A relation such as "has the same shadow as" is an equivalence relation if it keeps three rules, and then it cuts everything into classes that do not overlap. Here the classes are the cosets, and each rule comes from one property of $W$:

| What one expects of "the same shadow" | The difference | What $W$ must be able to do |
|---|---|---|
| $u$ has the same shadow as itself | $u-u=0$ | contain $0$ |
| If $u$ has the shadow of $v$, then $v$ has the shadow of $u$ | $v-u=-(u-v)$ | contain opposites |
| If $u$ goes with $v$ and $v$ goes with $p$, then $u$ goes with $p$ | $u-p=(u-v)+(v-p)$ | contain sums |

Oliver proposed a kinder blind. For him two shadows should already count as the same if they are less than one slat apart. Alice drew three shadows, at $0$, at $0.6$ and at $1.2$. By Oliver's rule the first is the same as the second, and the second the same as the third. But from the first to the third it is $1.2$, so these two are different. The third rule breaks, and nobody can say where one group ends and the next begins.

![Figure 4. Nearly the same is not handed on. Each neighbour is close enough, but the two ends are not.](figs/04-en.svg)

## You have met them before

One trap is left. A line of light looks like a subspace, but in general it is none. Add two of its points, $(1,1)+(3,2)=(4,3)$, and look at the slat: $6-4=2$. The sum has left the line. One can also ask for the zero vector, which each subspace must contain. If $0=v+w$ with $w$ in $W$, then $v=-w$ lies in $W$, and the coset $v+W$ is $W$. So among all the cosets only $W$ itself is a subspace. A coset is a subspace that may have been pushed aside, and the general name for this is **affine subspace**.

Our line is also the set of all solutions of the equation $2y-x=1$. In Chapter 6 of the first book, all solutions of a linear system were one solution plus everything that the matrix sends to zero. Such a set is a coset.

It is the same with three numbers. Three sacks of coal weigh $x$, $y$ and $z$ hundredweight, and together they weigh $3$. We allow negative numbers too: a sack of $-2$ is one that somebody still owes us. One solution is $(1,1,1)$, another is $(3,0,0)$. Their difference is $(2,-1,-1)$, and its numbers add up to $0$. So $W$ is now the plane of all lists with the sum $0$. Its cosets are planes too, one behind the other like the sheets of a pad, one for each total weight.

![Figure 5. Three cosets in space: the lists with the sum 1, 2 and 3. Only the parts without negative numbers are drawn. The planes go on in all directions and never meet. Both marked points lie on the plane with the sum 3, in front of the other two.](figs/05-en.svg)

The vectors can also be functions. Those with the slope $2x$ are $x^2$, $x^2+3$, $x^2-7$ and so on, and at school one writes $x^2+C$. What one agrees not to see there is the constant.

| Where | What we do not see: $W$ | One coset |
|---|---|---|
| The floor | multiples of $(2,1)$ | the line of the three buckets |
| Three sacks | lists with the sum $0$ | all lists with the sum $3$ |
| Functions with the slope $2x$ | the constants | $x^2+C$ |

## The road so far

![Figure 6. From three buckets to the ruled floor.](figs/06-en.svg)

In the evening Gessolk corrected her list. One shadow, she wrote now, and behind it a whole line.

Then she held two slips of paper against the lamp. One said "a walk to slat 1", the other said "a walk to slat 4", and neither said to which place. "Tomorrow you do one after the other," she told the two. "And I want to know the slat." Can one add two shadows if one knows only the shadows?

## The mathematical secret

> **Definition.** Let $W$ be a subspace of a vector space $V$ over a field $F$, and let $v\in V$. The coset of $v$ is $v+W=\{v+w: w\in W\}$. Each element of it is called a representative.
>
> **The test.** $u+W=v+W$ exactly when $u-v\in W$, and this is the same as $u\in v+W$.
>
> **The partition.** Two cosets of $W$ are equal or have no common element, and each vector of $V$ lies in exactly one coset. The relation "$u-v\in W$" is an equivalence relation, and its classes are the cosets.
>
> **Subspace or not.** The coset $v+W$ is a subspace only if $v\in W$, and then it is $W$.

Nothing in the box asks for the real numbers or for a finite dimension. It holds over every field and for spaces without end.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $W$ | The line of light through the nail | Say which differences do not count |
| Coset $v+W$ | Everything with one shadow | Treat many things as one |
| Representative | One bucket speaks for its line | Give the line a name |
| Test $u-v\in W$ | One step along the light | Compare two lines by one subtraction |
| Partition | A floor ruled like a page | Know that each thing has exactly one class |
| Affine subspace | A line of light, through the nail or not | Describe all solutions at once |

## Think about it

1. Now let $W$ be the line of all multiples of $(1,2)$. Which of the points $(5,5)$ and $(4,4)$ lies in $(3,1)+W$?
2. Somebody turns the lamp until the light runs along the blind, in the direction $(0,1)$. What are the cosets of the new $W$? Is there still a shadow on the blind for each of them?
3. Four switches are each off ($0$) or on ($1$), and one calculates with them as on a clock with two hours, so $1+1=0$. Let $W$ contain $0000$, $1100$, $0011$ and $1111$. Which lists are in the coset of $1000$? How many cosets are there?

::: {.answers}
**Answers.** 1. The differences are $(2,4)$ and $(1,3)$. The first is $2\,(1,2)$, so $(5,5)$ lies in the coset. The second is no multiple of $(1,2)$, so $(4,4)$ does not. 2. They are the lines $x=c$, which run along the blind. The light no longer reaches the blind, so there is no shadow. The cosets are there all the same. The blind is only a way to look at them. 3. Add $1000$ to all four: $1000$, $0100$, $1011$ and $0111$. There are $16$ lists, each coset has $4$, and none overlap. So there are $4$ cosets.
:::

## History notes

**New names and new signs.** In 1801 Carl Friedrich Gauss began his book *Disquisitiones arithmeticae* with an agreement like the one behind the blind. If a number $a$ divides the difference of $b$ and $c$, then $b$ and $c$ are called congruent, and $a$ is called the modulus. So $-16$ and $9$ go together for the modulus $5$, because they differ by $25$. For this he used the sign $\equiv$. A reviewer in the *Monthly Review* was not grateful. In 1808 he wished that Gauss "had not been tempted into the invention of new names and new signs", because they gave the reader more work. The sign is still in use, and the cosets of this tale rest on the same idea with a subspace in the place of the modulus.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", entry "Congruent", MacTutor History of Mathematics Archive.*
