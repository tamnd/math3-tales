---
title: Two Curtains
form: 2
quote: "Do not look at the two small dials. If you have looked already, the water for hiccups stands on the left."
by: "Notice on the big kettle, in Gessolk's hand"
---

The thick curtain had gone to the wash, and it came back as a handkerchief.

Gessolk the stoker held it against the lamp on Thursday morning and put it into the pocket of her apron. Until then it had hung in front of the big kettle, and it had work to do there. The kettle has three dials. The first two sit on two thin pipes, and their pointers twitch all day. The third sits on the kettle itself and stands still, and this is the number that the people at the lift ask for. Whoever watches twitching pointers for more than a minute gets hiccups. Oliver had watched for ten minutes, because he wanted to know if this was true, and it was.

There were two thin curtains in the chest, each wide enough for one pipe. Gessolk hung the first in front of the first pipe. The second pointer went on twitching, and Oliver went on hiccuping.

Can two thin curtains, one after the other, do the work of the thick one? And can one see afterwards that it was done in two steps?

## Three numbers, two numbers, one number

What the three dials show is a triple $(x,y,z)$, and all triples together are the space $V=\mathbb R^3$. Alice wrote down the dials at three moments, and beside them what one still sees with the curtains.

| Moment | No curtain | The first curtain | Both curtains |
|---|---|---|---|
| 1 | $(5,4,7)$ | $(4,7)$ | $7$ |
| 2 | $(2,4,7)$ | $(4,7)$ | $7$ |
| 3 | $(9,1,7)$ | $(1,7)$ | $7$ |

![Figure 1. The dials at the three moments. A grey cloth is a curtain. With both curtains nothing twitches any more.](figs/01-en.svg)

From moment 1 to moment 2 only the first pointer moved, and with one curtain nobody notices. At moment 3 the second pointer has moved too, and now the second curtain is needed. With both, one sees 7 and 7 and 7. The thick curtain had shown the same. Oliver watched it for ten minutes more and was cured.

Let us say this with the words of Tuesday. All changes of the first dial alone are the vectors $(a,0,0)$. They form a line, and we call it $U$. The first curtain leaves the quotient $V/U$: two triples count as one if their difference lies in $U$. The coset of $(5,4,7)$ holds all triples that end in $4,7$, so $(4,7)$ is a good name for it. The size is $3-1=2$.

The thick curtain hid all changes $(a,b,0)$ of the first two dials. They form a plane $W$, and the line $U$ lies in it. The quotient $V/W$ has the size $3-2=1$, and its cosets are named by one number, here 7.

## What does the second curtain hide?

The second thin curtain does not hang in front of the bare dials. It hangs in front of what the first one has left. So it must hide a direction of $V/U$, and we have to say which.

It hides the changes of the second dial, as one sees them through the first curtain. These are the cosets $(0,b,0)+U$. We get the same cosets from all vectors $(a,b,0)$ of $W$, because the $a$ is hidden anyway. So we write $W/U$ for them: what is left of $W$ if one does not see $U$. It is a line in $V/U$, for $2-1=1$.

After both curtains we have the quotient $V/U$, and in it we agree not to see $W/U$. In signs this is $(V/U)/(W/U)$. Its members are cosets of cosets. Take the coset of $(4,7)$: it holds $(4,7)$, $(1,7)$ and every other pair that ends in 7, and each of these pairs is itself the name of a whole line of triples. For the coset of all these pairs the one number 7 is enough. Our claim is this:

$$(V/U)/(W/U)\cong V/W$$

It looks as if somebody had cancelled $U$ in a fraction. But these are no fractions, and we need a reason. The theorem of Wednesday gives it. It said: a linear map, divided by what it forgets, is a copy of what it reaches. So we look for a map from $V/U$ onto $V/W$ that forgets exactly $W/U$. We try

$$v+U\;\mapsto\;v+W.$$

Read the arrow as "goes to". On the kettle $(4,7)$ goes to $7$. The rule uses one triple $v$ of the coset, so let two people test it. Alice takes $(5,4,7)$ and Oliver takes $(2,4,7)$. The difference $(3,0,0)$ lies in $U$, and $U$ is a part of $W$. So both land in the same coset of $W$. For any two triples of one coset it is the same. The rule is also linear, because one adds cosets by adding their members.

What does it forget? The coset $v+W$ is the zero of $V/W$ exactly when $v$ lies in $W$, so the kernel is $W/U$. What does it reach? Everything, because each coset of $W$ has some $v$ in it. This is all that the theorem of Wednesday asks for. The result is the **third isomorphism theorem**: if $U$ lies in $W$, then first forgetting $U$ and then what is left of $W$ gives a copy of $V/W$. Books have given these theorems their numbers, and the third needs only our two curtains. So it comes before the second.

![Figure 2. Two ways from the three dials to one number. The way over V/U has two steps, the way below has one, and they end at the same place.](figs/02-en.svg)

::: {.verse}
**Two Thin Curtains**

| The first dial danced. We hung a sheet.
| The second danced. We hung one more.
| The kettle hummed, the pipes gave heat,
| The third showed seven, as before.
|
| Take one thick curtain, or take two
| That hide one dancer each from sight:
| The same one number still looks through,
| And Oliver sleeps well tonight.
:::

## When it goes wrong

Oliver, who could speak again, asked for the rule without the words "if $U$ lies in $W$". So let the first curtain hide dial 1 as before, and let $W$ be the changes of dial 2 alone, $(0,b,0)$. Now $U$ does not lie in $W$. The quotient $V/W$ keeps dials 1 and 3. Moments 1 and 2 have the names $(5,7)$ and $(2,7)$ there. But behind the first curtain both are $(4,7)$. Whoever sees $(4,7)$ cannot say if it should become $(5,7)$ or $(2,7)$. There is no map from $V/U$ to $V/W$ with this rule.

## The scale that errs twice

Where does one forget on purpose in two steps? The coal that comes down is weighed every hour, and the true weights of four hours are $3,4,6,9$. But somebody had left a bucket on the scale, and so it shows 2 too much. On another day the spring is tired as well and adds 1 more with each hour. Then the errors are $2,3,4,5$.

| What the scale shows | The steps | The steps between the steps |
|---|---|---|
| True: $3,4,6,9$ | $1,2,3$ | $1,1$ |
| Bucket: $5,6,8,11$ | $1,2,3$ | $1,1$ |
| Bucket and spring: $5,7,10,14$ | $2,3,4$ | $1,1$ |

Here $V$ is the space of all rows of four numbers. The rows $(c,c,c,c)$ form $U$. The rows that change by the same amount each hour form $W$, and $U$ lies in $W$, because the amount can be 0. Whoever writes down only the steps has forgotten $U$, and the bucket is gone. Whoever takes the steps of the steps has forgotten $W$, and the spring is gone too. The sizes are 4, then 3, then 2.

![Figure 3. The three rows of the table as lines of dots. The bucket shifts the whole line, the spring tilts it. The way it bends stays the same.](figs/03-en.svg)

People treat long records of temperatures or prices in this way if they do not trust the zero or fear a steady drift. But if the coal itself grows by the same amount each hour, this is forgotten along with the error.

## A book, seen along its spine

What can one still say of $V$ behind the first curtain? Gessolk's coal book gives a picture. Stand it upright, open it, and look at it from above, along the spine. The first number $x$ points upwards here, along the spine. This is the direction that we do not see, our $U$. From above it is one point, and each page is a line through this point.

![Figure 4. Left, three pages in space, with the spine U, which points along x. Right, the same pages from above, where only y and z are left. Each page has become a line through 0.](figs/04-en.svg)

By a page we mean a whole plane through the spine, without an edge. The page $y=z$, for example, contains $(5,4,4)$, and from above this is $(4,4)$ on the line $y=z$.

| In $V$, with the spine inside | In $V/U$ |
|---|---|
| The spine $U$ alone | The point $0$ |
| The page $y=z$ | The line $y=z$ |
| The page $z=0$, our $W$ | The line $z=0$, that is $W/U$ |
| All of $V$ | All of $V/U$ |

Each line on the right comes from one page and no other. To find it, collect all vectors that one sees on this line. If one sees two vectors on the line, one sees their sum and their multiples on it too. So they form a subspace, and the spine belongs to it, since one sees the spine at $0$. A page through the spine also contains, with each vector, everything that lies above and below it along the spine. So it holds all vectors that one sees on its line, and a second page with the same line would be the same page. The reasoning does not care for sizes. For every $V$ and $U$ the subspaces of $V/U$ match the subspaces of $V$ that contain $U$. This is called the **correspondence**. Whoever looks for the subspaces of a quotient may therefore look for them in $V$.

A plane that does not contain the spine is lost. The planes $x=0$ and $x=y+z$ are different, but from above each of them covers everything.

## A ramp in the steam

So far one subspace lay in the other. For two subspaces of which neither contains the other there is the second theorem. A ramp for the coal barrows rises from the floor of the gallery. The old letters get a new meaning here. A place is $(x,y,z)$, and now $z$ is the height. The ramp is the plane $U$ of all places with $z=x$, and the floor is the plane $W$ of all places with $z=0$. The steam lies in level layers, and through it one sees only how high somebody stands. So one sees the cosets of $W$, one for each height.

Oliver wanted to divide the ramp by the floor and write $U/W$. This has no meaning, since the floor is not a part of the ramp. Which steps on the ramp does the steam hide? Those that lie on the ramp and keep the height, so those in both planes. They form the **intersection** $U\cap W$. Here these are the vectors $(0,y,0)$, straight across the ramp. The places $(2,1,2)$ and $(2,5,2)$ differ by $(0,4,0)$, and both have the height 2.

![Figure 5. The ramp U rises from the floor W. Each layer of steam, a coset of W, meets the ramp in one level line.](figs/05-en.svg)

Now the method of Wednesday again. The map sends a place $u$ of the ramp to its layer $u+W$. Its kernel is $U\cap W$. It reaches the layers $u+W$, and all places in these layers are sums $u+w$. The set of these sums is called $U+W$. So the image is $(U+W)/W$, and we get the **second isomorphism theorem**:

$$U/(U\cap W)\cong(U+W)/W$$

In words: the level lines on the ramp match the layers that the ramp reaches. The sizes are $2-1$ on the left and $3-2$ on the right.

Why $U+W$ and not all of $V$? Take a chalk line on the floor in place of the ramp, all $(x,0,0)$. It lies in $W$, so $U\cap W=U$ and the left side is only $0$. The chalk line reaches one layer, the floor itself. Then $U+W=W$, and the right side is $0$ too. But $V/W$ still has a layer for each height.

If the sizes are finite, the theorem gives $\dim U-\dim(U\cap W)=\dim(U+W)-\dim W$. This is the rule for the dimension of a sum from Chapter 5 of the first book, and now we also see which cosets it counts.

## Three theorems, one method

Alice drew a table, and Gessolk nailed it up where the notice about the hiccups had been.

| Theorem | The map | It forgets | It reaches |
|---|---|---|---|
| First | $v\mapsto T(v)$ | $\ker T$ | $\operatorname{im}T$ |
| Second | $u\mapsto u+W$, for $u$ in $U$ | $U\cap W$ | $(U+W)/W$ |
| Third | $v+U\mapsto v+W$ | $W/U$ | $V/W$ |

The method is the same each time. One looks for a map, asks what it forgets and what it reaches, and then the first theorem says the rest.

## The road so far

![Figure 6. From two thin curtains to one method.](figs/06-en.svg)

In the evening Gessolk had to sneeze. She pulled the handkerchief out of her apron, and three keys fell on the floor. They were for one door, she said. Behind it was a store without an end.

How large is something endless, if one can say only what is missing from it?

## The mathematical secret

> **Third isomorphism theorem.** Let $U\subseteq W$ be subspaces of $V$. Then $W/U$ is a subspace of $V/U$, and $(V/U)/(W/U)\cong V/W$.
>
> **Second isomorphism theorem.** Let $U$ and $W$ be any subspaces of $V$. Then $U/(U\cap W)\cong(U+W)/W$.
>
> **Correspondence.** Let $U$ be a subspace of $V$. Each subspace of $V/U$ is $W/U$ for exactly one subspace $W$ of $V$ that contains $U$.

The sign $U\subseteq W$ means that each vector of $U$ lies in $W$, and $U=W$ is allowed. $U\cap W$ holds the vectors that lie in both, and $U+W$ holds all sums $u+w$. The three statements hold over each field and need no finite dimension.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $W/U$ | Dial 2, seen through the first curtain | Name what the second step forgets |
| $(V/U)/(W/U)\cong V/W$ | Two thin curtains, one thick one | Forget in steps |
| $U\subseteq W$ | $(4,7)$ does not know the 5 | See when two steps can be one |
| Steps of the steps | The bucket and the tired spring | Remove errors from a record |
| Correspondence | A book, seen along its spine | Find the subspaces of a quotient |
| $U/(U\cap W)\cong(U+W)/W$ | The ramp in the steam | Compare two subspaces |
| One method | Map, kernel, image | Find such theorems again |

## Think about it

1. In $\mathbb R^4$ let $U$ be all $(a,b,0,0)$ and $W$ all $(0,b,c,0)$. Find $U\cap W$ and $U+W$, and the sizes of both sides of the second theorem.
2. Let $W$ be a plane through $0$ in $\mathbb R^3$. Which subspaces does $\mathbb R^3/W$ have, and which subspaces of $\mathbb R^3$ belong to them?
3. Take the steps of the row $3,4,6,9$ three times. What is left, how large is the space of all possible results, and how large is the space of rows that this forgets?

::: {.answers}
**Answers.** 1. $U\cap W$ is all $(0,b,0,0)$, with the size 1. $U+W$ is all $(a,b,c,0)$, with the size 3. The left side has $2-1=1$ and the right side $3-2=1$. 2. $\mathbb R^3/W$ has the size $3-2=1$. It is a line, so its only subspaces are $0$ and itself. To $0$ belongs $W$, and to the whole line belongs $\mathbb R^3$. There is nothing between a plane and the space. 3. The steps are $1,2,3$, then $1,1$, then $0$. The results are single numbers, and each number is possible, for example from the row $0,0,0,c$, so the size is 1. By $4-3=1$ the forgotten rows form a space of size 3.
:::

## History notes

**A name in front of a name.** In Göttingen, Emmy Noether was for years not allowed to teach under her own name. David Hilbert therefore announced her lectures under his. In the list for the winter of 1916 to 1917 one reads: "Mathematical Physics Seminar: Professor Hilbert, with the assistance of Dr E Noether, Mondays from 4-6, no tuition." The right to teach came in 1919. B. L. van der Waerden came in 1924 and studied with her for a year, and most of the second volume of his *Moderne Algebra* is her work. He wrote that relationships among numbers, functions and operations became clear to her only when they no longer hung on particular objects. This tale tries to look in the same way: kettle, scale and ramp are three objects, and one map with its kernel and its image explains them all.

*Source: J. J. O'Connor and E. F. Robertson, "Emmy Amalie Noether", MacTutor History of Mathematics Archive.*
