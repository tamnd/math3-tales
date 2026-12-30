---
title: Two Fields Make a Third
form: 2
quote: "I have married two fields this morning, and neither of them was late."
by: "Diary of the notary, under the heading Weather"
---

Somebody had been doing sums on the barn door in the night. It was the middle cousin, who could not sleep, and he had left three lines in chalk. The first was about two fields, and it said $(3,\ 2)$ and $(17,\ 12)$. The second was about eighty-three fields. It said $(9,\ 1)$, and beside it "almost". The third was about sixty-one, and there one could read nothing at all, because so much had been written and rubbed out that the wood had begun to shine.

Alice laid her finger on the first line. A pair $(x,\ y)$ is an answer for two fields if $x^2-2y^2=1$, that is, if the large square is one square metre larger than the two small ones together. The pair $(3,\ 2)$ had taken her a morning. The pair $(17,\ 12)$ had come to her afterwards, quite without being called. They looked to her like mother and daughter.

Can an answer have children? If it can, then one good pair for sixty-one would be enough to get as many as one likes.

## A wedding on the hill

If two answers are to have a child, Oliver said, they must first be added. The notary agreed that there must be a wedding, but she would not have it done carelessly. She opened her umbrella, wound up her alarm clock and asked each of the two fields twice.

So they added side to side. The child was $(3+17,\ 2+12)=(20,\ 14)$. Then they tried again and multiplied side by side. Neither child took after its parents:

| How the child is made | Child of $(3,\ 2)$ and $(17,\ 12)$ | Its miss $x^2-2y^2$ |
|---|---:|---:|
| Add | $(20,\ 14)$ | $400-392=8$ |
| Multiply | $(51,\ 24)$ | $2601-1152=1449$ |

The number in the last column is the **miss** of the pair. It should be $1$, and it was $8$ the first time and past all bearing the second time. The notary struck both children out of her book.

Professor Abel had come up the hill to see whether anybody wanted the pears at the very top. He looked at the door for a while. Then he asked how one would say a pair with a single number.

There is such a number. When we split the miss into two brackets, we had $x^2-2y^2=(x-y\sqrt2)(x+y\sqrt2)$. So behind the pair $(3,\ 2)$ stands the number $3+2\sqrt2$. On a floor with tiles of one metre it is even a walk: three steps along the edges of the tiles and two steps along diagonals, because the diagonal of such a tile is $\sqrt2$. And two numbers can be multiplied. Nobody has to invent a rule for it.

Let us marry $(3,\ 2)$ to itself first. We need the area of a square whose side is $3+2\sqrt2$.

![Figure 1. The square with the side 3 + 2√2 falls into four parts. In the orange part two roots meet, and the root is gone: 2√2 times 2√2 is 8.](figs/01-en.svg)

The four parts are $9$, $6\sqrt2$, $6\sqrt2$ and $8$. The last part is the one to look at. There $\sqrt2$ meets $\sqrt2$, which makes $2$, and so the part is a whole number again. Now we put the whole numbers together and the roots together:

$$(3+2\sqrt2)^2=(9+8)+(6+6)\sqrt2=17+12\sqrt2$$

There she is. The daughter of $(3,\ 2)$ is $(17,\ 12)$.

The same works for each $d$ that is not a square and for any two pairs. Multiply out, and wherever $\sqrt d$ meets $\sqrt d$ write $d$:

$$(x+y\sqrt d)(u+v\sqrt d)=(xu+d\,yv)+(xv+yu)\sqrt d$$

The new large side is long times long, plus $d$ times short times short. The new small side is what the two crosswise products give together. This way to make a new pair is called **composition**. For $(3,\ 2)$ and $(17,\ 12)$ it gives $(51+48,\ 36+34)=(99,\ 70)$, and indeed $9801=9800+1$.

One thing the notary would not allow. A pair for two fields cannot marry a pair for three fields. If $\sqrt2$ meets $\sqrt3$, that makes $\sqrt6$, because the square of the product is $2\cdot3$. There is no place for $\sqrt6$ in either house.

::: {.verse}
**The Wedding of the Fields**

| The notary took out her book
|     And read the question twice.
| The first field had a muddy look,
|     The second field had mice.
|
| "Take long times long," she told them both,
|     "Add short times short, twice taken.
| That's the long side. Upon my oath,
|     I never was mistaken.
|
| Then cross the two, the long with short,
|     And add, to get the other."
| The child was of the proper sort:
|     One tile too large, like mother.
:::

## Ask the mirror

Two children have now turned out well, but that is no reason why the next one should. Why must the child of two answers be an answer?

Each number $x+y\sqrt d$ has a partner in which only the sign in the middle is changed, $x-y\sqrt d$. It is called its **conjugate**, and we may think of it as its picture in a mirror. A number times its mirror picture is $x^2-d\,y^2$, which is the miss. When one speaks of the number $x+y\sqrt d$, the miss is also called its **norm**.

Now look at what the mirror does to a product. Oliver was sure that it would spoil everything, and he worked out $(3-2\sqrt2)^2$ to show it. In the part with two roots, minus times minus gives plus, so the $8$ stays an $8$. The two crosswise parts have one minus each. The result is $17-12\sqrt2$, which is the mirror picture of $17+12\sqrt2$. It comes to the same whether we first multiply and then look in the mirror, or first look in the mirror and then multiply. And nothing in this was special to $3$ and $2$.

![Figure 2. Two ways from the upper left corner to the lower right corner. Both end at the same number.](figs/02-en.svg)

That is the whole reason. Write $A$ and $B$ for the two numbers and $A'$ and $B'$ for their mirror pictures. The miss of the child is

$$(AB)(A'B')=(AA')(BB')$$

and this is the miss of $A$ times the miss of $B$. **Misses multiply.** If both parents have the miss $1$, the child has the miss $1\cdot1=1$.

## One step up, one step down

So one answer is a staircase. Start from the trivial pair $(1,\ 0)$, which stands for the number $1$, and multiply by $3+2\sqrt2$ again and again. Each step goes to a larger pair, and there is no last one.

![Figure 3. Blue arrows multiply by 3 + 2√2. Orange arrows multiply by its mirror picture and go one step back.](figs/03-en.svg)

Oliver thought that such a staircase could only go up. But the number $3+2\sqrt2$ times its mirror picture is $1$. Therefore a multiplication by $3-2\sqrt2$ takes back exactly what a multiplication by $3+2\sqrt2$ has done. From $(17,\ 12)$ it leads down to $(3,\ 2)$, from there to $(1,\ 0)$, and even one step further, to $(3,\ -2)$, a field with a side that no surveyor has ever met.

Two answers have a product that is again an answer. One answer, $(1,\ 0)$, changes nothing. Each answer has a partner that undoes it. Such a collection is called a **group**. The remainders on division by $5$ are another one, if one adds them: $0$ changes nothing, and $3$ undoes $2$. For our pairs the undoing needs the miss $1$. If the miss were $5$, then number times mirror picture would be $5$, and to come back we should have to divide by $5$. The sides might then no longer be whole.

## What to do with an almost

Now the second line on the door. For eighty-three fields there was the pair $(9,\ 1)$. It has the miss $81-83=-2$, and that is why somebody had written "almost". A true answer it is not. But misses multiply, so let it marry itself. The child is $(81+83,\ 9+9)=(164,\ 18)$, and its miss must be $(-2)\cdot(-2)=4$.

Both sides of the child are even numbers. Cut them in half, and the miss, which is made of squares, becomes a quarter of what it was. The pair is $(82,\ 9)$, and its miss is $1$. We can test it: $6724=6723+1$. Alice wiped away the word "almost".

A pair that is nearly right is worth keeping, then. A miss of $-1$ needs one wedding: $(-1)\cdot(-1)=1$. A miss of $2$ or $-2$ needs one wedding and one cut, and the cut always succeeds. The new large side is $x^2+d\,y^2$. Since $d\,y^2$ differs from $x^2$ by $2$, this is $2x^2$ and $2$ more or less, so it is even, and the new small side $2xy$ is even too.

| $d$ | Pair | Miss | Married to itself | Miss | And then |
|---:|---:|---:|---:|---:|---|
| 2 | $(1,\ 1)$ | −1 | $(3,\ 2)$ | 1 | finished |
| 83 | $(9,\ 1)$ | −2 | $(164,\ 18)$ | 4 | half of it: $(82,\ 9)$ |
| 6 | $(3,\ 1)$ | 3 | $(15,\ 6)$ | 9 | a third of it: $(5,\ 2)$ |
| 61 | $(8,\ 1)$ | 3 | $(125,\ 16)$ | 9 | sides with thirds of a metre |

The last row is the third line on the door. For sixty-one the nearest small pair is $(8,\ 1)$ with the miss $64-61=3$. Its child has the miss $9$. To bring $9$ down to $1$ we should have to divide both sides by three. For six fields that goes well, as the row above it shows: $25=24+1$. But $125$ cannot be divided by three. With a miss of $3$ one has to try, and for sixty-one it fails.

![Figure 4. Three pairs marry themselves. Two of the children can be saved, and the third has sides that do not divide by 3.](figs/04-en.svg)

## Twice as many digits

In the last tale the fraction $x/y$ lay close to $\sqrt d$. So let $(3,\ 2)$ marry itself, then let the child marry itself, and so on, and each time write down the fraction. The thick digits agree with $\sqrt2$, which begins $1.41421356237309$.

| Pair | Fraction as a decimal | Correct digits |
|---:|---|---:|
| $(3,\ 2)$ | **1**.5 | 1 |
| $(17,\ 12)$ | **1.41**6666 | 3 |
| $(577,\ 408)$ | **1.41421**5686 | 6 |
| $(665{,}857,\ 470{,}832)$ | **1.41421356237**4689 | 12 |

Each wedding about doubles the number of correct digits. The error of a fraction $x/y$ was about $1$ divided by $2\sqrt2\,y^2$. For $(17,\ 12)$ that is about $1/407$. Its daughter has the small side $2\cdot17\cdot12=408$. That is no accident: $2xy$ is about $2\sqrt2\,y^2$, because $x$ is about $\sqrt2\,y$. Now the daughter's own error is $1$ divided by $2\sqrt2\cdot408^2$, so it is smaller than $1/408^2$. One part in about four hundred has become less than one part in four hundred times four hundred. That is what twice as many digits means.

![Figure 5. The number of correct digits after each wedding. It grows about twofold.](figs/05-en.svg)

There is an old rule hidden here. The fraction of the daughter is $(x^2+2y^2)/(2xy)$, and that is the number half-way between $x/y$ and $2y/x$, since $x^2/(2xy)$ is half of the first and $2y^2/(2xy)$ is half of the second. From $\tfrac32$ and $\tfrac43$ one gets $\tfrac{17}{12}$. If one of the two is a little larger than the root, the other is a little smaller, and the middle is much better than both. The next one, $577/408$, is hidden in rules for building altars that are more than two thousand years old.

## The road so far

![Figure 6. From a failed sum to the wedding, the mirror and the repairs.](figs/06-en.svg)

The notary closed her umbrella and entered the day's weddings under the weather. On the barn door, between the first line and the second, there was room for some verses:

::: {.verse}
**A Pair Is Worth Keeping**

| Two answers added make a mess.
| Two answers multiplied say yes:
| The root meets root and leaves no trace,
| And every number finds its place.
|
| The mirror tells the reason why:
| First turn the sign, then multiply,
| Or multiply, then turn it round:
| The selfsame number will be found.
|
| A miss of two can still be cured.
| With three the cure is not assured.
| But where, for sixty-one, to start?
| To find a first pair is the art.
:::

And that was where the third line remained, a bright patch of wood with nothing on it. From one answer for sixty-one the whole staircase would follow, but nobody can marry a pair that has not been found. Is there a place where the first pairs are kept?

## The mathematical secret

> **Composition.** Let $d>0$ be a whole number that is not a square. The **norm** of $x+y\sqrt d$ is
>
> $$N(x+y\sqrt d)=(x+y\sqrt d)(x-y\sqrt d)=x^2-d\,y^2$$
>
> For all whole numbers $x,y,u,v$ we have $N(\alpha\beta)=N(\alpha)\,N(\beta)$, where $\alpha=x+y\sqrt d$ and $\beta=u+v\sqrt d$. Written out, this says
>
> $$\begin{gathered}(x^2-d\,y^2)(u^2-d\,v^2)\\=(xu+d\,yv)^2-d\,(xv+yu)^2\end{gathered}$$
>
> **So the solutions of $x^2-d\,y^2=1$ form a group.** The product of two solutions is a solution, $(1,\ 0)$ changes nothing, and $(x,\ -y)$ undoes $(x,\ y)$.

How to read the signs: $\alpha$ and $\beta$, alpha and beta, are short names for the two numbers with a root in them. $N$ is what we called the miss in the story. A pair $(x,\ y)$ can always be read back from the number $x+y\sqrt d$, because $\sqrt d$ is irrational, that is, not a fraction, and so two different pairs never give the same number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A pair as one number | Steps along the edges and steps along diagonals | Multiply two pairs |
| Composition | A box with four parts, and in one of them the root is gone | Make a new answer from two old ones |
| The conjugate | A mirror that changes one sign | See why misses multiply |
| The group of answers | A staircase that one can also go down | Go from one answer to the next and back |
| Repair | Marry an almost to itself, then cut it in half | Use misses of $-1$, $2$ and $-2$, and sometimes others |

## Think about it

1. A pair with the miss $1$ marries a pair with the miss $-1$. What miss does the child have? Try it with $(3,\ 2)$ and $(1,\ 1)$ for two fields.
2. For $d=4$ the number $x+y\sqrt4$ is $x+2y$. Which part of the tale breaks down there?
3. What happens if one marries $(3,\ 2)$ to its own mirror picture $(3,\ -2)$?

::: {.answers}
**Answers.** 1. The miss is $1\cdot(-1)=-1$. The child is $(3+4,\ 3+2)=(7,\ 5)$, and $49-50=-1$. Such a pair never comes to an answer by weddings with answers, because the sign stays. It needs a second pair with a minus. 2. One can no longer read the pair back from the number: $(3,\ 0)$ and $(1,\ 1)$ both give $3$. The root is not irrational, and the whole part and the root part run together. 3. One gets $(9-8,\ -6+6)=(1,\ 0)$, the trivial answer. A step up and a step down lead back to the place where one stood.
:::

## History notes

**The first weddings.** The rule for making a new pair from two old ones is in a book that the Indian astronomer Brahmagupta wrote in the year 628, in the town of Bhillamala, which is called Bhinmal today. The rule was named *samasa*, which means composition. He knew that a miss of $-1$, $2$ or $-2$ is enough, and he had a way for $4$ and $-4$ too. One of his examples was $83$ fields, with exactly the repair on the barn door. More than a thousand years later mathematicians in Europe found the rule again.

*Source: MacTutor, "Pell's equation" and "Brahmagupta".*

**A root made of rope.** Older still are the Sulbasutras, Indian rules for laying out altars with ropes and pegs. Two of them tell how to get the diagonal of a square: "Increase a unit length by its third and this third by its own fourth less the thirty-fourth part of that fourth." Work it out, and it is $1+\tfrac13+\tfrac1{12}-\tfrac1{408}$, which is $577/408$. That is the third fraction of our table. The books do not say how it was found. The first two steps, by the way, end at $17/12$, so perhaps that fraction was known first.

*Source: MacTutor, "The Indian Sulbasutras".*
