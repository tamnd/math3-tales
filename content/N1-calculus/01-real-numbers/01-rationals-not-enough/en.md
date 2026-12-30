---
title: The Landing without a Mark
form: 2
quote: "Nobody has ever been lost on this ferry. We always know, to a hair, where each of them is stuck."
by: "Notice on the ferry of the first landing"
---

The ferry on the Long River had a rule for everything except arriving. It hung on a thick rope that ran slantwise from bank to bank, for the river pushed everything downstream, and the ferry had long ago stopped arguing with it. Beside the rope stood Fenoth, the ferrywoman, in a coat with eleven pockets, and beside Fenoth stood an iron lever with a notice on it: "Do not lean on this."

The lever was the only way to stop. It dropped an iron tooth into the rope, and the tooth could bite only where the rope had a mark. At the far bank there was a gate. An iron ring hung on the gate and another on the ferry, and only when a bolt went through both rings might a passenger get off. The bolt was thick and the rings were tight, and between them they did not forgive a hair.

"And how many marks has the rope?" asked Oliver.

"One for each fraction," said Fenoth. "Halves, sevenths, thousandths. We left none out."

Oliver looked across at the landing, where a table stood ready with a pancake on it, for the first person off the ferry. He bet his cap that they would be there before the pancake was cold. Professor Abel had crossed here before. He had brought a thick book. With a mark for each fraction there is, how could the one at the landing be missing?

## A crowd of marks

The river is a hundred metres wide, and Fenoth called this distance one length. Two white posts stand on this bank, one length apart, and two on the other bank, so that the four of them are the corners of a square. The rope starts at the first post, which is mark $0$, and goes to the post at the opposite corner, where the gate is. After that it runs on for a while over the reeds, where the water is shallow but still deep enough for a ferry that has gone too far.

![Figure 1. The crossing from above. The number on a mark says how many lengths it is from the start, measured along the rope.](figs/01-en.svg)

Mark $1$ is one length from the start, which is $100$ metres. Mark $3/2$ is at $150$ metres, and mark $7/5$ is at $140$. A **fraction** is any whole number over any whole number that is not $0$, so the crowd is large. It is larger than it looks. Take any two marks, add them and halve the sum, and you have a third mark between them. Between $7/5$ and $3/2$ there is $29/20$. Between $7/5$ and $29/20$ there is $57/40$, and so on, for as long as you like to look.

![Figure 2. Three looks at the rope, each one closer. In each gap between two marks there is another mark.](figs/02-en.svg)

So no mark has a next mark. Nor is any piece of the rope without marks: a piece longer than a thousandth of a length must hold a mark of the thousandths, and for a shorter piece you take millionths. Oliver drew the conclusion that anybody would draw. If there are marks everywhere, he said, then there is no room for a place without one.

They set out. Each time the ferry came near the gate, Oliver called out a mark, and Fenoth let the tooth drop.

| Try | Mark | Metres along the rope | Where the gate was |
|---|---:|---:|---|
| 1 | 1 | 100 | about 41 metres ahead |
| 2 | 3/2 | 150 | about 8.6 metres behind them |
| 3 | 7/5 | 140 | about 1.4 metres ahead |
| 4 | 17/12 | about 141.67 | about 25 centimetres behind them |
| 5 | 41/29 | about 141.38 | about 4 centimetres ahead |

At the fifth try the two rings stood almost side by side. Oliver could smell the butter. He asked whether four centimetres might not count as nothing, and Fenoth held up the bolt, which did not think so.

Euclid the cat had no opinion about bolts. He looked at the four centimetres, did not even trouble to call it a jump, and stepped across. The pancake was still warm. Alice wrote on the back of her ticket:

::: {.verse}
**The Cat Who Was Not Stopped**

| The rings were round, the bolt was stiff,
| The gate was painted blue,
| And but for two thin fingers' breadth
| The bolt would have gone through.
|
| "Not yet," said she who ran the boat.
| "Not yet," the gate replied.
| The cat said nothing, shook one paw,
| And dined the other side.
|
| For near is near enough for cats,
| For pancakes and for tea,
| But bolts know only *there* and *not*,
| And *not* is where we'll be.
:::

## The number of the landing

Five tries had brought them nearer and nearer, but they had not told anybody which number belongs at the gate. Alice wanted to know that before she called out a sixth. She drew the four posts as a square with the side $1$ and the rope as its diagonal. The rope cuts this square into two equal halves, so half a square has the area $1/2$. Now build a new square with the rope itself as its side.

![Figure 3. The square on the rope is made of four half squares, so its area is 2.](figs/03-en.svg)

It holds four of the halves, and its area is $2$. If the gate is $x$ lengths from the start, this area is also $x\cdot x$. So the mark at the gate would have to be a number $x$ with

$$x^2=2.$$

That is a great saving of rope. A mark can now be tried without a ferry: multiply it by itself and look whether you get $2$. For $7/5$ you get $49/25$, and $2$ would be $50/25$. It is one twenty-fifth too little. For any fraction $a/b$ the question is whether $a^2$ is the same whole number as $2b^2$. In tiles: can $a$ rows of $a$ tiles be laid out again as two equal squares with $b$ rows of $b$?

![Figure 4. The mark 7/5 as tiles. The large square has 49 tiles, and the two small ones need 50.](figs/04-en.svg)

| Mark $a/b$ | Tiles in one large square, $a^2$ | Tiles in two small squares, $2b^2$ | Difference |
|---|---:|---:|---:|
| 1/1 | 1 | 2 | 1 too few |
| 3/2 | 9 | 8 | 1 too many |
| 7/5 | 49 | 50 | 1 too few |
| 17/12 | 289 | 288 | 1 too many |
| 41/29 | 1681 | 1682 | 1 too few |

One tile! Oliver found this rather personal. A hundred tiles would have been bad luck, but one tile looked like a joke that somebody was making on purpose. He asked the ferry's calculator, which said $1.41421356$. But that is a mark like the others, namely $141\,421\,356$ over $100\,000\,000$, and its square is a little less than $2$. The calculator had not arrived. It had stopped because its window was full.

## Why no fraction will do

You cannot try all fractions, but you can sort them into two baskets. First shorten each one as far as it goes, so that $14/10$ becomes $7/5$. In a shortened fraction the top and the bottom are never both even, because then you could halve them both once more. So there are only two kinds.

**The top is odd**, as in $7/5$. An odd number times itself is odd: $7\cdot7=49$. But $2b^2$ is twice something, so it is even. An odd number of tiles is never the same as an even number of tiles. The whole basket is out.

**The top is even**, as in $24/17$, and then the bottom is odd. Here $a^2=576$ and $2b^2=578$, both of them even, so we have to look one step deeper. Halve them both: $288$ and $289$. Half of $a^2$ is still even, because an even top is $2c$ for some whole number $c$, its square is $4c^2$, and half of that is $2c^2$. Half of $2b^2$ is $b^2$, and an odd bottom has an odd square. Even against odd once more. The second basket is out too.

![Figure 5. Two baskets hold all the fractions. In each of them an even number would have to be equal to an odd one.](figs/05-en.svg)

There is no third basket. The number $x$ with $x^2=2$ is not a fraction, and the gate has no mark. No sixth try would have helped, nor a six-millionth.

It is not the fault of rope or of slanting. If the square on the rope had the area $9/4$, the gate would stand exactly at $3/2$. This landing has no such luck, although it stands at the corner of the plainest square in the world.

## No last mark

Oliver had a second plan. If the gate has no mark, then stop at the last mark before it, and let the blacksmith make a longer ring, for a long ring forgives a small miss. It is a sensible plan. It needs only that there be a last mark.

Alice knew a recipe that takes a mark $a/b$ and gives another:

$$\frac ab\ \longrightarrow\ \frac{2a+2b}{a+2b}$$

For $7/5$ the new top is $14+10=24$ and the new bottom is $7+10=17$. Look at the tiles before and after. Before, $49-50=-1$. After, $576-578=-2$. The number has doubled, but the sign has stayed, and this happens always. Multiply out: the large square is $4a^2+8ab+4b^2$, and the two small ones together are $2a^2+8ab+8b^2$. Take the second from the first. The terms with $ab$ cancel, and what is left is

$$(2a+2b)^2-2(a+2b)^2=2\,(a^2-2b^2).$$

So a mark before the gate goes to a mark before the gate. And it has moved forward, because the new mark minus the old one is

$$\frac{2b^2-a^2}{b\,(a+2b)},$$

and before the gate $2b^2$ is larger than $a^2$. For $7/5$ this is $1/85$, a step of a little more than one metre.

Call any mark the last one before the gate, and the recipe hands you a later one, still before the gate. So there is no last one. Behind the gate the same recipe goes backwards, from $3/2$ to $10/7$ to $17/12$, and there is no first mark behind it either.

![Figure 6. The recipe from both sides. From the left and from the right the marks come nearer to the gate, and none of them is the nearest.](figs/06-en.svg)

Let the recipe start at $1$ on one side and at $2$ on the other. After four steps from each side the ferry can stop at $41/29$ or at $58/41$, and these are $1/1189$ of a length apart, about eight centimetres. Four steps later it would be less than a tenth of a millimetre. A blacksmith would be content with that, and so would an engineer, for whom $1.4142$ is a perfectly good answer. A computer has to be more careful. When you ask it for the root of $2$, the number that it stores is a fraction, and we have just seen that the square of a fraction is never $2$. So a program that waits until the square is exactly $2$ may wait for ever. This is why programs ask whether two numbers are near enough and not whether they are equal.

And how wide is the hole at the gate? Any piece of rope with a width has marks in it. So the hole has no width at all. You could not find it with a glass, or push a thread through it. It is exactly wide enough to keep out a ferry.

## The road so far

![Figure 7. From a bet to a hole in the rope.](figs/07-en.svg)

Fenoth turned the ferry round. At the start there is a mark, for $0$ is a fraction, and so one can always go home. The rope hummed in the wind, and Alice thought that it sounded like this:

::: {.verse}
**The Song of the Marks**

| Between two marks there sits a mark,
| Between those two, one more.
| You'd think that in so thick a crowd
| There'd be one at the door.
|
| But seven-fifths has stopped too soon,
| And three-halves stops too late,
| And each one has a better friend
| Still nearer to the gate.
|
| All day they come from left and right,
| They crowd, they push, they press,
| And leave a gap that has no width,
| No mark and no address.
:::

Oliver gave his cap to nobody in particular, since nobody had bet against him. He wanted the rope mended by Thursday. But you cannot mend a thing before you know what it can do already. The rope of the fractions can add, multiply and tell sooner from later, and it does all this without a fault. By which rules does it do so, and do any of them say a word about the hole?

## The mathematical secret

> The **rational numbers** $\mathbb Q$ are the fractions $a/b$ with whole numbers $a$ and $b\ne0$.
>
> **Density.** If $p<q$ are rational, then $\dfrac{p+q}2$ is rational and lies between them.
>
> **Theorem.** No rational number $x$ has $x^2=2$.
>
> **No largest, no smallest.** For a rational $q>0$ let $p=\dfrac{2q+2}{q+2}$. Then
>
> $$p-q=\frac{2-q^2}{q+2},\qquad p^2-2=\frac{2(q^2-2)}{(q+2)^2}.$$
>
> So the set of all positive rational $q$ with $q^2<2$ has no largest member, and the set of all positive rational $q$ with $q^2>2$ has no smallest one.

How to read the signs: $\mathbb Q$ is the name of the set of all fractions, from the word quotient. In the recipe $q$ is the old mark and $p$ the new one; put $q=a/b$ and you get the recipe of the tale. If $q^2<2$, the first formula says that $p$ is larger than $q$, and the second one that still $p^2<2$. If $q^2>2$, both signs turn round.

The two baskets are often told as a proof by contradiction. Suppose that $a/b$ is shortened and $a^2=2b^2$. Then $a$ is even, so $a=2c$, so $2c^2=b^2$, so $b$ is even as well, and $a/b$ was not shortened. Where does the recipe come from? The place $x$ of the gate has $x^2=2$, so $x(x+2)=2+2x$, and therefore $\frac{2x+2}{x+2}=x$. The recipe moves each mark and would leave the gate where it is.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dense | In each gap another mark | Come as near as you like |
| $x^2=2$ | Four half squares on the rope | Try a mark without a ferry |
| Even and odd | Two baskets, both out | Decide about all fractions at once |
| The recipe | Each mark has a better friend | See that there is no last mark |
| A hole without width | A gate that no mark reaches | Know why the fractions are not enough |

## Think about it

1. Another ferry crosses a rectangle with the sides $3$ and $4$ from corner to corner. Is there a mark at its landing?
2. Oliver says: "$1.4142135623730950488$ has so many digits that its square must be $2$." Look only at the last digit that is not $0$. What does it say about the square?
3. Start the recipe at $1/1$, and then at $2/1$. Which mark do you get after one step, and on which side of the gate is it?

::: {.answers}
**Answers.** 1. Yes. The square on the rope has the area $3^2+4^2=25$, and $5^2=25$, so the landing is at mark $5$. 2. The last digit is $8$, and $8\cdot8=64$, so the last digit of the square is a $4$ far behind the point. The number $2$ has no such digit, so the square is not $2$. 3. From $1/1$ you get $4/3$, and $16/9<2$, so it is before the gate. From $2/1$ you get $6/4=3/2$, and $9/4>2$, so it is behind the gate.
:::

## History notes

**A rope over a square.** The Sulbasutras of ancient India are rules for building altars, and the word came to mean a rope for measuring an altar. The one by Baudhayana, from about 800 BC, says: "The rope which is stretched across the diagonal of a square produces an area double the size of the original square." Two later ones, by Apastamba and Katyayana, also tell how to find that length from the side: "Increase a unit length by its third and this third by its own fourth less the thirty-fourth part of that fourth." This is $577/408$, or about $1.414216$, and its first five decimals are right. The texts do not say how it was found. An altar needs no more, and Fenoth's bolt would still have refused it.

*Source: J. J. O'Connor and E. F. Robertson, "The Indian Sulbasutras", MacTutor History of Mathematics Archive.*

**Three numbers on a clay tablet.** The tablet YBC 7289 of the Yale collection comes from old Babylon. It shows a square with its two diagonals. The side has the number $30$, and beside the diagonal stand $1;24,51,10$ and $42;25,35$, written in sixtieths. The first is $1+\frac{24}{60}+\frac{51}{3600}+\frac{10}{216000}$, about $1.414213$, and the second is thirty times as much. So somebody had a mark for this diagonal that misses by less than one part in a million. It is a fraction, and so it is one more early mark that is not the last.

*Source: J. J. O'Connor and E. F. Robertson, "Pythagoras's theorem in Babylonian mathematics", MacTutor History of Mathematics Archive.*
