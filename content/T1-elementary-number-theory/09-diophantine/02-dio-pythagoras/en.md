---
title: The Rope with Twelve Knots
form: 2
quote: "I am a corner. I do not lean, I do not bargain, and I should like to be measured again."
by: "The north-east corner of the hen house, to its builder"
---

The hen house leaned to the east, and so did the hens. Oliver had built it the day before, all by himself, and had been proud of it until supper. At dusk the hens went up to their perch, and one after another they slid down to the lower end, where they sat in a heap and complained.

Hollakarr walked once around the building. She did not say a word about it. She took a rope out of her apron, tied into a ring, with twelve knots in it, one metre from each knot to the next. She pushed one peg into the grass, and put the rope around it. From there she counted three knots to a second peg and four knots the other way to a third. Then five were left between the second and the third, and she pulled until nothing hung loose. At the first peg stood a perfect corner.

"I have a rope like that," said Oliver. "Mine has fifteen knots, a hand apart. Four, five and six. They are numbers in a row as well. I set all the posts with it, each one square to the floor." He looked at his rope, and then at his hens. What do three, four and five have that four, five and six have not?

## What a corner asks for

Lay a square on each side of Hollakarr's triangle. The two small ones have $9$ and $16$ tiles, and together that is $25$, exactly the square on the long side. The theorem of Pythagoras says that this happens in each triangle with a right angle. It also works backwards. If the squares fit, the angle is right, because three lengths leave a triangle no freedom at all: there is only one triangle with the sides $3$, $4$ and $5$, and the one with a right angle between $3$ and $4$ is it.

For Oliver's rope, $16+25=41$, but the square on the long side has only $36$. The long side is too short, and so it pulls the corner shut a little, to about $83$ degrees instead of $90$. So all the posts that Oliver had set up with this rope leaned to the same side by seven degrees. The perch was nailed on square to them, and so it sloped by the same seven. Seven degrees are not much, unless you are a hen.

![Figure 1. Two ropes, drawn to the same scale. The squares on the short sides must add up to the square on the long side. In Oliver's triangle they are too large by 5.](figs/01-en.svg)

Could the long side be too long as well? Oliver cut another rope and tried two, three and four.

| Rope | Two small squares together | Square on the long side | The corner |
|---|---:|---:|---|
| 2, 3, 4 | $4+9=13$ | $16$ | too wide, about $104$ degrees |
| 3, 4, 5 | $9+16=25$ | $25$ | right |
| 4, 5, 6 | $16+25=41$ | $36$ | too narrow, about $83$ degrees |

So three numbers in a row are no charm. They hit the right corner once, on the way from too wide to too narrow.

Three positive integers $a$, $b$, $c$ with

$$a^2+b^2=c^2$$

are called a **Pythagorean triple**. The two short sides $a$ and $b$ are the **legs**, and the long side $c$ is the **hypotenuse**. For somebody who lives in a village without halves, each triple is a treasure: a frame with whole boards and a true corner.

::: {.verse}
**The Leaning House**

| He tied a rope of four, five, six,
|     And pulled it tight, and said,
| "A corner is a corner." Then
|     The hens rolled out of bed.
|
| They rolled like apples, one by one,
|     And landed on the right.
| The cock lay underneath them all
|     And did not crow that night.
|
| A corner, reader, is a thing
|     That no one gets by guess.
| Two squares must fill the third one up,
|     Not more of it, nor less.
:::

## The frames that are not only larger copies

Hollakarr needed more than one frame, because a barn has doors and steps and a roof. Oliver at once doubled his numbers, and wrote $6,8,10$ and $9,12,15$ and $12,16,20$. All these are true corners. But they are the same triangle, looked at through a stronger and stronger magnifying glass.

A frame is new only if its three numbers have no common divisor except $1$. Such a triple is called **primitive**. It is enough to test two of the sides, since a number that divides two of them also divides the third. The word sounds like something small and simple, made by people in caves. That is a trap. The triple $12709$, $13500$, $18541$ is primitive too, and it stands on a clay tablet from Babylonia that is nearly four thousand years old. In mathematics, primitive only says that nothing can be divided out.

Alice tried all legs up to $24$, and found five primitive frames. A list that you get by trying always leaves a bad feeling. Is the next one missing, or are there only five? So she did not go on trying. She looked for a pattern.

The first thing she saw was that one leg is odd and one is even each time. This has to be so. Two even legs would have the common divisor $2$. And two odd squares each leave $1$ when we count by four, so together they leave $2$, and no square does that. So Alice wrote the odd leg first, and called it $a$. The hypotenuse $c$ is then odd as well.

## Are the two halves always squares?

Alice remembered the tiles in the form of an L. If you take the square on $a$ away from the square on $c$, an L is left, and it can be cut into a rectangle with the sides $c+a$ and $c-a$. Its area is $b^2$. Both sides are even here, so she halved them. This time nobody complained.

| Frame $a,b,c$ | $\frac{c+a}2$ | $\frac{c-a}2$ | Their product |
|---|---:|---:|---:|
| 3, 4, 5 | 4 | 1 | $4=2^2$ |
| 5, 12, 13 | 9 | 4 | $36=6^2$ |
| 15, 8, 17 | 16 | 1 | $16=4^2$ |
| 7, 24, 25 | 16 | 9 | $144=12^2$ |
| 21, 20, 29 | 25 | 4 | $100=10^2$ |

That the product is a square is no surprise, since it is $(b/2)^2$. But look at the two columns in the middle. Each number in them is a square on its own. Oliver wanted to call it a law on the spot. So they tested his frame $6,8,10$. The halves are $8$ and $2$. The product is $16$, a square, but $8$ is not a square and $2$ is not one either.

What went wrong here also shows why it went right before. In a square, each prime number comes in pairs: $36=6\cdot6$ is made of two twos and two threes. Now share these primes between two baskets. If the two of a pair go into different baskets, both baskets have a two in them, and so $2$ is a common divisor of the baskets. That is what happened with $8$ and $2$.

![Figure 2. The primes of the product, shared between two baskets. For 5, 12, 13 the baskets have nothing in common, so each pair stays together. For 6, 8, 10 the pairs of twos can be torn apart.](figs/02-en.svg)

In a primitive frame this is forbidden. A common divisor of the two halves would also divide their sum, which is $c$, and their difference, which is $a$, and $a$ and $c$ have no common divisor. So each pair of primes must go into one basket together, and a number whose primes all come in pairs is a square. Call the two squares $m^2$ and $n^2$. Then the frame can be read off by adding and subtracting:

$$a=m^2-n^2,\quad b=2mn,\quad c=m^2+n^2$$

Try it with $m=3$ and $n=2$. This gives $9-4=5$, then $2\cdot3\cdot2=12$, then $9+4=13$.

So now no frame can hide. It has its two halves, the halves are squares, and the squares give $m$ and $n$. And different pairs give different frames, because the frame itself tells you $m^2$ and $n^2$.

But not each pair is allowed. The number $m$ must be larger than $n$, or $a$ would not be positive. They must have no common divisor, or it would divide all three sides. And one of them must be even and the other odd. Oliver tried $3$ and $1$, two honest odd numbers, and got $8,6,10$, his old friend under the magnifying glass.

With an allowed pair this cannot happen. Then $c=m^2+n^2$ is odd, so $2$ is no common divisor. And an odd prime that divides $a$ and $c$ would divide their sum $2m^2$ and their difference $2n^2$, and so $m$ and $n$, which have no common divisor.

![Figure 3. Alice's list. Each pair of a column and a row gives one frame. The crossed pairs are both odd, both even, or have a common divisor, and give only an enlarged frame.](figs/03-en.svg)

The table goes on to the right for ever. But it has no holes that we do not know about, and this was all that Alice had wanted. Hollakarr copied it onto the wall of the workshop with one of her pencils, and then she lost the pencil.

## All frames on one circle

There is a second way to see the whole list at once. Shrink each frame until its long side is $1$. Then $3,4,5$ becomes $\frac35,\frac45,1$, and the point $(\frac35,\frac45)$ lies on the circle of radius $1$. Each frame gives one point with fractions as coordinates on this circle, and each such point with positive coordinates gives a frame.

How do we find these points? Hammer a nail into the left end of the circle, at $(-1,0)$, and pull a string from it. The string goes up by $t$ for each step to the right. For $t=\frac12$ the string is $y=\frac12(x+1)$. Put this into $x^2+y^2=1$ and multiply by $4$, and you have $4x^2+(x+1)^2=4$. With everything on one side this is

$$5x^2+2x-3=(x+1)(5x-3)=0$$

One answer is the nail, $x=-1$. The other is $x=\frac35$, and then $y=\frac45$. That is the rope with twelve knots.

![Figure 4. Three strings from the nail at the left end. The slope is the smaller number of the pair over the larger one, and where the string meets the circle again, there is a frame.](figs/04-en.svg)

With any slope $t=\frac nm$ the same thing happens: the string ends at $\left(\frac{m^2-n^2}{m^2+n^2},\frac{2mn}{m^2+n^2}\right)$, and there are the three numbers of the baskets again. So an allowed pair gives its own frame. And a slope between $0$ and $1$ whose pair is not allowed gives no new shape. Two odd numbers, such as in $\frac13$, lead to $(\frac45,\frac35)$, and that is the rope once more, with its legs changed over. So the baskets full of primes and the circle with the string tell of the same frames.

## The family tree

The frames even have a family. From a frame $a,b,c$ work out these three numbers, and drop a minus sign if there is one. They are the parent of the frame:

$$a+2b-2c,\quad 2a+b-2c,\quad 3c-2a-2b$$

From $21,20,29$ you get $3,4,5$. From $15,8,17$ you get $-3$, $4$ and $5$, so $3,4,5$ again. Only $3,4,5$ itself has no parent, because there the rule gives $1$, $0$, $1$, and that is no frame.

![Figure 5. The first three generations. Read from right to left, each frame has one parent. Read from left to right, each has three children.](figs/05-en.svg)

Each primitive frame stands in this tree exactly once. We do not prove that here, we take it from the handbook. That is the thick book in Professor Abel's bag, with the proofs that are too long for a tale.

## The road so far

![Figure 6. From a true corner to a list without holes.](figs/06-en.svg)

Bricklayers, carpenters and people who mark out a football field still use three, four and five, with a rope or with a measuring tape. They do not need the other frames, but it is good to know that these are all accounted for.

::: {.verse}
**Alice's List**

| Take two numbers, great and small,
| Without a common prime at all.
| Let one be odd, the other not,
| And tie them in a proper knot:
| Their squares, together, make one side,
| Their squares, apart, the next beside,
| And twice their product is the third.
| "You looked at all?" "Upon my word,
| I did not look at every one.
| I only know that it is done."
:::

The hens slept in a straight house that night. But Oliver lay awake with the list. In $3,4,5$ one leg, the $4$, is a square number itself. In $9,40,41$ it is the $9$. Two squares that make a square, that was the rope. But could both legs be square numbers as well? He looked through the whole table and found not one such frame. And not one is not a proof, as he knew by now. What sort of proof could there be against a list that never ends? It lay in the cellar.

## The mathematical secret

> A **Pythagorean triple** is a triple $(a,b,c)$ of positive integers with $a^2+b^2=c^2$. It is **primitive** if $\gcd(a,b)=1$. Then exactly one of $a$ and $b$ is even, and $c$ is odd.
>
> **All primitive triples.** The primitive triples with $b$ even are exactly
> $$a=m^2-n^2,\qquad b=2mn,\qquad c=m^2+n^2,$$
> where $m>n>0$, $\gcd(m,n)=1$, and one of $m,n$ is even and the other odd. Different pairs give different triples.
>
> **The circle.** The points of $x^2+y^2=1$ with rational coordinates are $(-1,0)$ and
> $$\left(\frac{1-t^2}{1+t^2},\ \frac{2t}{1+t^2}\right),\qquad t\in\mathbb Q.$$
>
> **The tree.** Each primitive triple with $a$ odd, except $(3,4,5)$, has exactly one parent, with the hypotenuse $3c-2a-2b<c$.

How to read the signs: $\gcd(a,b)=1$ says that $a$ and $b$ have no common divisor except $1$. A rational number is a fraction of two integers, and $t\in\mathbb Q$ says that $t$ runs through all of them. With $t=\frac nm$ the point of the circle is $\left(\frac ac,\frac bc\right)$, the frame made small.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pythagorean triple | The ring of rope with twelve knots | Make a right angle without a tool |
| Primitive | A frame without a magnifying glass | Count each shape only once |
| Two halves | Two baskets, and no pair torn apart | See that both halves are squares |
| $m$ and $n$ | The table with crossed cells | List all frames and miss none |
| Point on the circle | A nail and a string | Turn numbers into geometry |
| Tree | Children to the right, parent to the left | Reach each frame once |

## Think about it

1. Which corner can you lay out with a ring of rope that has $40$ knots? And with $30$ knots?
2. Find a primitive frame with a leg of $9$.
3. Oliver takes $m=5$ and $n=3$. They have no common divisor. What goes wrong, and which frame has he found?

::: {.answers}
**Answers.** 1. The sum of the sides must be $40$, and $8+15+17$ is $40$. With $30$ knots it is $5+12+13$. 2. We need $m^2-n^2=(m-n)(m+n)=9$. The pair $1\cdot9$ gives $m=5$ and $n=4$, and the frame is $9,40,41$. The pair $3\cdot3$ would give $n=0$. 3. Both are odd, so all three sides come out even: $16,30,34$. Divided by $2$ this is $8,15,17$, the frame of the pair $4$ and $1$.
:::

## History notes

**A teacher's list on clay.** The clay tablet Plimpton 322 belongs to Columbia University. It was written around 1800 BCE in the city of Larsa, in the south of today's Iraq. Its fifteen rows give a short leg and the long side of right triangles, and in the fourth row stand $12709$ and $18541$. Eleanor Robson compared it with other tablets from Larsa. She thinks that it would have allowed a teacher to set the same problem fifteen times with new numbers, and to check the answers without working them out again. So already then somebody wanted a list, and not only one lucky rope.

*Source: E. Robson, "Words and Pictures: New Light on Plimpton 322", American Mathematical Monthly 109 (2002), pages 105 to 120.*

**Did Egypt have this rope?** Democritus boasted that nobody drew figures better than he did, not even the "rope-stretchers" of Egypt. In 1921 the historian Thomas Heath had no doubt that the Egyptians knew the triangle $3,4,5$. But the documents that he describes show only that ropes and pegs marked out the corners of temples. That the rope was knotted as three, four and five is a guess, and later writers doubt it. A good story and a proof are two things, also in history.

*Sources: T. Heath, "A History of Greek Mathematics", volume 1, Oxford 1921, pages 121 and 122; D. Gaskins, "Answers and Other Tidbits: The Pharaoh's Treasure", 2007.*
