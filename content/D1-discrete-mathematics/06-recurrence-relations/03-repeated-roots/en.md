---
title: When Both Guesses Are the Same
form: 2
quote: "I knew at once which one I wanted. I only wanted to see the others first."
by: "The customer with the long garden"
---

There was a customer who could not decide, and she had a garden ten metres long. She had already sent back four gardeners and a pond. Now she wanted a path, and before she chose one she wished to see all the others.

She did not mean only short and long stones. The stones might be as long as one liked, one metre, two metres, three, up to a single stone of ten metres, as long as each length was a whole number of metres. All possible paths were to be laid out side by side on the meadow behind her house. The paver could cut the stones. But he had to order them first, and so he needed to know how many stones that would be, all paths taken together.

He had found a rule for it, too, in his own way. With the new trick from the day before he had looked for two powers that keep it. The first one belonged to the number 2. He had looked for the second one, and that belonged to the number 2 as well.

## Every path has two children

Alice wanted to see where the rule came from. So they began with short gardens. For one metre there is one path with one stone. For two metres there are two paths: two stones of one metre, or one stone of two. For three metres there are four.

How does one get from the paths of one length to the paths of the next? Take any path. One can lay a new stone of one metre at its end. Or one can take its last stone away and lay one there that is a metre longer. So each path has two children, and both are one metre longer than it is.

![Figure 1. One path of three metres and its two children. One gets a new stone, the other one gets a longer last stone.](figs/01-en.svg)

In this way each path of the next length comes up exactly once. For one can see from any path who its parent was: cut one metre off at the end. If the last stone was one metre long, it is gone, and if it was longer, it has become shorter. There is no other parent. So the number of paths doubles with each metre, 1, 2, 4, 8, and for $n$ metres it is $2^{n-1}$.

![Figure 2. The family of the paths of one, two and three metres. Each line leads from a parent to a child.](figs/02-en.svg)

And the stones? One child has as many stones as its parent. The other one has one stone more. So all children together have twice the stones of all parents, and in addition one stone for each parent. Let $s_n$ be the number of stones in all paths of $n$ metres. There are $2^{n-2}$ parents, and therefore

$$s_n=2s_{n-1}+2^{n-2}.$$

| Metres | Paths | Stones in all paths |
|---:|---:|---|
| 1 | 1 | 1 |
| 2 | 2 | $2\cdot1+1=3$ |
| 3 | 4 | $2\cdot3+2=8$ |
| 4 | 8 | $2\cdot8+4=20$ |
| 5 | 16 | $2\cdot20+8=48$ |

The paver did not like the piece $2^{n-2}$. The trick from the day before works only if nothing else is added to the earlier numbers. But this piece doubles each time, and so one can get rid of it. Take the lines for four and for three metres:

$$20=2\cdot8+4,\qquad 8=2\cdot3+2.$$

Double the second line, $16=4\cdot3+4$, and take it away from the first one. The 4 drops out, and $20-16=2\cdot8-4\cdot3$ remains, or $20=4\cdot8-4\cdot3$. The same works at each place from three metres on, because the added piece is always twice the one before:

$$s_n=4s_{n-1}-4s_{n-2}.$$

This was the paver's rule. The powers of $r$ keep it if $r^2=4r-4$. That is $r^2-4r+4=0$, or $(r-2)^2=0$, and a square is 0 only if the number itself is 0. So there is one root, and it is 2.

## Two keys

Oliver was not worried. The day before they had two roots and two amounts. Today they had two roots as well, only that both of them were 2. So he took an amount $b$ of the first row and an amount $c$ of the second:

$$b\cdot2^n+c\cdot2^n=(b+c)\cdot2^n.$$

He looked at the right side for some time. In his pocket he had two keys to his grandmother's garden shed. The second one was a copy of the first. One evening the first key had not opened the door, and then he had tried the second, with the same result. He had taken this for bad luck.

It was still only one amount, however one splits it. If it hits the first number, then $2(b+c)=1$, so it is $\frac12$, and the second number becomes $4\cdot\frac12=2$. But it should be 3.

![Figure 3. Across lies the number $x$, and the height of the curve is the value of the expression. A root is a place where this value is 0. The left curve of the day before has two such places, the right one of today has only one.](figs/03-en.svg)

::: {.verse}
**Two Keys**

| I had a key that did not fit,
|     So I took out its brother.
| It looked the same in every bit
|     And opened like the other.
|
| I tried them both, I tried them twice,
|     I tried them left and right.
| Two keys that have the selfsame teeth
|     Are only one. Good night.
:::

## The missing row

So one row was missing, and nobody knew where to look for it. Alice looked at the numbers that they had. If the powers of 2 were not enough, she wanted at least to know by how much. She divided each number of stones by the power of 2 at its place.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $s_n$ | 1 | 3 | 8 | 20 | 48 | 112 |
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 |
| $s_n:2^n$ | $\frac12$ | $\frac34$ | $1$ | $\frac54$ | $\frac32$ | $\frac74$ |

With the right amount of a single row there would be the same number everywhere. Here it climbs, and each time by a quarter. It goes on like that. Take the line $s_n=2s_{n-1}+2^{n-2}$ and divide each piece of it by $2^n$:

$$\frac{s_n}{2^n}=\frac{2s_{n-1}}{2^n}+\frac{2^{n-2}}{2^n}=\frac{s_{n-1}}{2^{n-1}}+\frac14.$$

So each quotient is the one before it and a quarter more. It starts with $\frac12$, which is two quarters, and after $n-1$ quarters more it is $\frac{n+1}4$.

![Figure 4. The number of stones divided by the power of 2. Each metre adds one quarter.](figs/04-en.svg)

$$s_n=\frac{n+1}4\cdot2^n=\tfrac14\cdot2^n+\tfrac14\cdot n\,2^n$$

There stood the second row. It is $n\,2^n$, or 2, 8, 24, 64: at each place the power of 2 multiplied by the number of the place. It keeps the rule by itself, for instance $4\cdot8-4\cdot2=24$. Why does it do so everywhere? At place $n$ the rule asks whether

$$n\,2^n=4\,(n-1)\,2^{n-1}-4\,(n-2)\,2^{n-2}.$$

Here $4\cdot2^{n-1}$ is $2\cdot2^n$, and $4\cdot2^{n-2}$ is $2^n$. So after dividing by $2^n$ the question is whether $n=2(n-1)-(n-2)$. The right side is $2n-2-n+2$, and that is $n$, at every place. A quarter of each row is enough, and they hit 1 and 3.

For the garden of ten metres that makes $\frac{11}4\cdot1024=2816$ stones.

## Where it had been hiding

Oliver was still not content. Where had the $n$ come from?

Professor Abel asked him what would happen if his two keys were not quite the same. Take a rule with the roots 2 and $2{.}1$. The powers of $2{.}1$ keep it and the powers of 2 keep it, so the difference of the two rows keeps it too. This difference is small. Divide it by the distance of the roots, which is $0{.}1$. At place 2 that gives

$$\frac{2{.}1^2-2^2}{2{.}1-2}=2{.}1+2=4{.}1,$$

since $(2{.}1-2)(2{.}1+2)=2{.}1^2-2^2$. The result has two pieces, and each is nearly 2. At place 3 one gets $2{.}1^2+2{.}1\cdot2+2^2=12{.}61$, three pieces, and each is nearly 4. At place $n$ there are $n$ pieces, and each is nearly $2^{n-1}$.

| $n$ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $(2{.}1^n-2^n):0{.}1$ | $1$ | $4{.}1$ | $12{.}61$ | $34{.}481$ |
| $n\cdot2^{n-1}$ | 1 | 4 | 12 | 32 |

The closer the second root moves to 2, the closer the upper row comes to the lower one. Twice the lower row is 2, 8, 24, 64. This is $n\,2^n$, the row that Alice had found, because $2\cdot2^{n-1}=2^n$. So the $n$ counts the pieces.

With the rule from the day before the $n$ is of no use. There 2 is a root as well, but a single one. The row 2, 8, 24 does not keep the rule $a_n=a_{n-1}+2a_{n-2}$, for $8+2\cdot2$ is 12 and not 24.

## A second count

The paver wanted to be sure before he ordered 2816 stones. So they counted once more, in a different way. A path of ten metres has nine metre marks inside. At each mark there is either a joint between two stones or there is none, and one can choose at each mark freely. So each mark has a joint in exactly half of all paths. On average a path has $\frac92$ joints, and it has one stone more than joints. That makes $5\frac12$ stones per path. There are $2^9=512$ paths, and $512\cdot5\frac12=2816$.

![Figure 5. The four paths of three metres. At each of the two marks inside, two of the four paths have a joint.](figs/05-en.svg)

On Saturday the meadow was full. The customer walked past 512 paths, took off her glasses, and ordered gravel.

## The road so far

![Figure 6. From a customer to the second row.](figs/06-en.svg)

::: {.verse}
**The Hidden Row**

| The only row could hit the one,
|     But then it missed the three.
| Divide the numbers by its powers,
|     And see what you can see.
|
| A quarter more, a quarter more:
|     The quotients climb a stair.
| So multiply the row by $n$:
|     The second row is there.
|
| But use it only if the root
|     Has come to you as two.
| If it came once, then leave the $n$:
|     The powers alone will do.
:::

Something was still on Alice's mind. In the first rule of the day a piece was added at each place, and they had got rid of it with a trick, because it doubled. What does one do if something new is added every day, and it will not go away?

## The mathematical secret

> If the characteristic polynomial of $a_n=p\,a_{n-1}+q\,a_{n-2}$, with $q\neq0$, has only one root $r$, then $x^2-p\,x-q=(x-r)^2$, and $r$ is called a **double root**. The powers $r^n$ alone are not enough. The second row is $n\,r^n$, and each row that keeps the rule is
>
> $$a_n=b\,r^n+c\,n\,r^n=(b+c\,n)\,r^n.$$
>
> The first two numbers fix $b$ and $c$. At a root that is not double, $n\,r^n$ does not keep the rule.
>
> If the same root comes three times, $n^2r^n$ is added as a third row, and so on. We take this last sentence on trust.

In $(b+c\,n)\,r^n$ the amount of the power is not fixed. It grows by $c$ from each place to the next. For a double root $r^2=pr+q$ and $2r=p$, and from this one can check the row $n\,r^n$ as in the tale.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Children | A new stone, or a longer last stone | To find the rule, and none is forgotten |
| Double root | Two keys, one a copy of the other | A warning: only one amount |
| Divide by the power | A stair with steps of a quarter | To see what is missing |
| The row $n\,r^n$ | Two roots that move together | The second row for a double root |
| Count in two ways | Joint or no joint at each mark | To be sure before one signs |

## Think about it

1. A row starts with 3 and 18 and has the rule $a_n=6a_{n-1}-9a_{n-2}$. Find the formula and test it at the third place.
2. What do the rows look like that keep the rule $a_n=2a_{n-1}-a_{n-2}$? Try it with the beginning 5, 8.
3. The rule $a_n=6a_{n-1}-12a_{n-2}+8a_{n-3}$ belongs to $(x-2)^3$. Test the row $n^2\,2^n$, which is $2,16,72,256$, at the fourth place. How many amounts are there in the formula for this rule?

::: {.answers}
**Answers.** 1. The equation is $(r-3)^2=0$. From $3(b+c)=3$ and $9(b+2c)=18$ one gets $b=0$ and $c=1$, so $a_n=n\,3^n$. The third number is $3\cdot27=81$, and the rule gives $108-27=81$. 2. Here 1 is a double root, and $1^n$ is always 1, so $a_n=b+c\,n$. These are the rows with equal distances. The beginning 5, 8 goes on with 11, 14, 17, so $a_n=2+3n$. 3. $6\cdot72-12\cdot16+8\cdot2=432-192+16=256$, as it should be. There are three rows, $2^n$, $n\,2^n$ and $n^2\,2^n$, and so three amounts, and one needs three first numbers.
:::

## History notes

**A double root in the car.** A car stands on springs. After a bump the springs alone would let it swing up and down for a long time, and so there are shock absorbers, which slow the movement down. If they are too weak, the car goes on swinging. If they are too strong, it comes back slowly. In between lies one strength at which the car returns to rest as fast as possible without swinging. Engineers call this critical damping. The equation of the movement has two roots, just like our rules, and at this one strength the two roots are the same.

*Source: OpenStax, University Physics Volume 1, Section 15.5, Damped Oscillations.*
