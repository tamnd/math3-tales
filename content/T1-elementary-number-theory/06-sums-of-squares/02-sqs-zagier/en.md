---
title: The Windmills on the Floor
form: 2
quote: "A windmill indoors makes no flour. But it makes no noise either, so I have never mentioned it to him."
by: "Rennagrun's wife, who had known about it for thirty years"
---

The middle of the floor was one tile, and a cat was lying on it.

On evenings when there was no village to lay, Rennagrun built windmills. He told nobody about this. The custom asks for squares, and a floor layer with a secret windmill feels like a poacher. But Alice and Oliver had come to the barn to bring back the tray, and there it was: one tile in the middle, and four sails round it, each of them three tiles long. On the middle tile lay Euclid, who had decided that it was his. Rennagrun went red. He said sorry to the children and then to the cat.

"It is only thirteen tiles," he said. "One can make three different mills from them, and I have made them all. There is one that I like best, because it stops being a mill."

He moved the cat, laid the third mill and gave each sail a push, and Alice saw a floor of nine and a floor of four. Then she remembered the guests on their chairs. Could the windmills themselves say why a prime that leaves $1$ is always a sum of two squares?

## A mill that stops being a mill

This is how a windmill is made. In the middle there is a square floor with side $x$. At each of its four corners a sail begins. A sail is a rectangle that lies $y$ tiles along the middle and stands $z$ tiles out from it. All four sails are equal, and each one is the previous one after a quarter turn. A sail may be longer than the middle, and then it sticks out over the corner.

![Figure 1. A windmill with the numbers x = 3, y = 4, z = 2. It has 9 tiles in the middle and 8 tiles in each sail, which makes 41.](figs/01-en.svg)

So a mill is given by three whole numbers $(x,y,z)$, each at least $1$, and it has

$$x^2+4yz$$

tiles. A mill and its mirror image have the same three numbers, and we count them as one mill.

Now look at what happens if the sails are squares, that is, if $y=z$. Then the four sails can be pushed together, and they make one square floor with side $2y$. The mill has turned into two floors: $x^2+4y^2=x^2+(2y)^2$.

![Figure 2. The third mill with 13 tiles has square sails. Pushed together, they are the floor for the band.](figs/02-en.svg)

These are the three mills with $13$ tiles:

| Mill $(x,y,z)$ | Middle | Four sails | Square sails? |
|---|---:|---:|---|
| $(1,1,3)$ | $1$ | $4\times3$ | no |
| $(1,3,1)$ | $1$ | $4\times3$ | no |
| $(3,1,1)$ | $9$ | $4\times1$ | yes |

So the question has a new form. *Take a prime that leaves $1$ when it is divided by $4$. Is there always a mill with square sails among its mills?* Oliver went to fetch more tiles. He thought that they would have to look for such a mill each time. But one can know that something is there without looking for it, and the reason for this came in through the door just then, with cold fingers.

## Nine gloves

Professor Abel put his gloves on the workbench. They came out of one pocket after the other, and there were nine. He sighed and said that he had lost one again. He had not looked at a single one of them. How did he know?

Gloves go in pairs. Whatever is in pairs has an even number, and nine is odd. So at least one glove must be without a partner. He could not say which one, or how many. There could be one lonely glove, or three, or five. But the number of the lonely ones had to be odd.

![Figure 3. If the pairs are taken away, an even number goes. So all the gloves and the lonely gloves are both odd, or both even.](figs/03-en.svg)

This works in both directions. If the number of all things is odd, the number of lonely ones is odd. And if you happen to know that there is exactly one lonely thing, then the number of all things is odd, although you have not counted them.

So all we need is a rule that gives each mill a partner. The rule must be fair: the partner of my partner is me. A mathematician calls such a rule an **involution**. One may think of it as a dance for couples, and a mill that would have to dance with itself stays alone. The windmills know two dances.

## The first dance: turn the sails

In the first dance each sail makes a quarter turn at its corner. What lay along the middle now stands out from it. So $y$ and $z$ change places:

$$(x,\ y,\ z)\longleftrightarrow(x,\ z,\ y)$$

![Figure 4. In the first dance the mills (3, 1, 2) and (3, 2, 1) are partners. A mill with square sails looks the same after the turn, so it stays alone.](figs/04-en.svg)

Who stays alone here? A mill for which the turn changes nothing, and that is a mill with $y=z$. These are the mills we want. So if the number of mills with $p$ tiles is odd, then somebody is alone in the first dance, and we have our two floors.

And is the number of mills odd? For $13$ it is $3$. For another prime we would have to count all the mills, and this is no less work than looking for the right one. Unless there is a second dance.

## The second dance: keep the outline

Euclid found it. He had come back to his middle tile in the mill $(1,3,1)$, and then he stretched. Rennagrun said sorry, rubbed out some chalk lines and drew new ones, and now the cat had a middle of three by three. The sails had become shorter. But no tile had moved, and the outline was the same.

![Figure 5. One outline, two mills. In the upper row the middle grows from 1 tile to 9. In the lower row it shrinks from 9 tiles to 1, and the new mill turns the other way round.](figs/05-en.svg)

In the second dance, the partner of a mill is the other mill with the same outline, perhaps as a mirror image. If the sails stick out far, one can make the middle larger. If the middle is large, one can make it smaller again and give the tiles to the sails.

The lower row of Figure 5 shows where the mirror comes in. The mill $(3,2,1)$ has a middle of nine tiles and thin sails. Draw a middle of one tile in the same outline, and the sails become two tiles thick, but now they turn the other way round. We agreed that a mirror image is the same mill, so the partner is $(1,2,2)$. Here is the recipe, with examples from the mills with $17$ tiles:

| If | the new mill is | Example |
|---|---|---|
| $x<y-z$ | $(x+2z,\ z,\ y-x-z)$ | $(1,4,1)\to(3,1,2)$ |
| $y-z<x<2y$ | $(2y-x,\ y,\ x-y+z)$ | $(3,2,1)\to(1,2,2)$ |
| $x>2y$ | $(x-2y,\ x-y+z,\ y)$ | $(3,1,2)\to(1,4,1)$ |

The first line and the last one undo each other, and the middle line, the one with the mirror, undoes itself. Two cases are missing. If $x=y-z$, the number of tiles is $(y-z)^2+4yz=(y+z)^2$, and that is a square. If $x=2y$, the number is a multiple of $4$. An odd prime is neither, so for our mills the recipe never fails.

Who stays alone in this dance? The first line and the last one always change the middle, by $2z$ or by $2y$. In the middle line the new $x$ is $2y-x$, and that is the old $x$ only if $x=y$. Then $x-y+z=z$, and nothing changes at all. So a mill with $x=y$ is alone. Its sails are just as wide as its middle, so it is a cross. Its number of tiles is

$$x^2+4xz=x\,(x+4z)$$

Now $p$ is a prime, and if a prime is a product, then one factor is $1$. The factor $x+4z$ is too large for this. So $x=1$, and $1+4z=p$. There is such a cross because $p$ leaves $1$, and there is only one because $p$ is a prime.

## The proof on the floor

Put the two dances one after the other.

In the second dance exactly one mill is alone, the cross. So the number of mills is odd.

In the first dance the number of mills is still odd. So some mill is alone there. It has square sails, and square sails make a floor.

That is the whole proof. Nobody has counted the mills, and nobody has found the one with the square sails. But it is there, as surely as Professor Abel was short of a glove. Rennagrun walked once round the mill on his floor, slowly, and looked at it from each side. Then he took off his cap to it.

Alice counted all the same, because she wanted to see what the dances do when the load is not a prime that leaves $1$.

| Load | Mills | Alone in the second dance | Alone in the first dance |
|---:|---:|---:|---:|
| 13 | 3 | 1 | 1 |
| 17 | 5 | 1 | 1 |
| 41 | 11 | 1 | 1 |
| 21 | 4 | 2 | 0 |
| 33 | 10 | 2 | 0 |
| 11 | 0 | 0 | 0 |

The load $21=3\times7$ is not a prime, so it has two crosses: one with $x=1$, and one with $x=3$, because $3\times(3+4)=21$. Two is even. The gloves have nothing to say then, and indeed there is no mill with square sails. The load $11$ has no mill at all, since a middle and four equal sails never leave $3$.

## Somebody has to lead

Oliver was not satisfied. A proof that says "there is one" and does not say which one seemed to him like a treasure map with only the word *yes* on it. For the floor on Saturday he needed the mill.

But he could dance. He started at the cross, since it is the one mill that everybody knows. He danced the first dance, then the second, then the first again, and wrote down where he was.

![Figure 6. The walk through the mills with 17 tiles. It begins at the cross and ends at the mill with square sails. In the last step the outline stays, but the new mill turns the other way round.](figs/06-en.svg)

At each mill there is at most one partner in the first dance, and at most one in the second. So the walk never has a choice. Think of a mill as a room with one door for each dance. The walk comes in through one door and goes out through the other, so both are used, and it can never come back. The number of mills is finite, so the walk must stop, at a mill that has no partner. In the second dance the cross is the only mill of this kind. So the walk stops in the first dance, at square sails. For $17$ it stops at $(1,2,2)$, and $17=1^2+4^2$. The proof is a method now, and Rennagrun can use it with a piece of chalk. For large loads it is a slow one: for $1{,}153$ tiles Oliver would have to dance $158$ times.

And where does the walk go for $21$?

![Figure 7. The walk through the four mills with 21 tiles begins at one cross and ends at the other.](figs/07-en.svg)

The two lonely crosses are the two ends of the same walk. The second cross spoils everything, because the walk ends there.

## The road so far

![Figure 8. One lonely cross in the second dance forces a lonely mill in the first.](figs/08-en.svg)

Rennagrun does not hide his windmills any more. When a load is a prime and leaves $1$, he starts with a cross and dances. Professor Abel still had one cold hand, and he wrote this on the bench with the chalk:

::: {.verse}
**Nine Gloves**

| Lay gloves in pairs along a line:
|     They always make an even sum.
| But if you count and there are nine,
|     Then there is one whose mate won't come.
|
| So let the mills dance two by two:
|     One cross is left without a friend.
| The count is odd. Dance something new,
|     And someone's lonely in the end.
:::

The barn door opened once more, and a carter pushed in a crate. It came from two villages that wanted to dance together, and on the lid somebody had written *5 × 13*. No prime at all. The remainder was $1$, and after what $21$ had done, nobody trusted that. What do two good loads make when they are multiplied?

## The mathematical secret

> **Lemma (pairs).** Let $S$ be a finite set and $f:S\to S$ a map with $f(f(s))=s$ for each $s$, that is, an **involution**. Then the number of elements of $S$ and the number of **fixed points**, the $s$ with $f(s)=s$, are both even or both odd.
>
> **Theorem (Fermat).** Each prime $p\equiv1\pmod4$ is a sum of two squares.
>
> **Proof (Heath-Brown, Zagier).** Let $S$ be the set of triples of positive whole numbers with $x^2+4yz=p$. It is finite. The map
> $$(x,y,z)\mapsto\begin{cases}(x+2z,\ z,\ y-x-z)&\text{if }x<y-z\\(2y-x,\ y,\ x-y+z)&\text{if }y-z<x<2y\\(x-2y,\ x-y+z,\ y)&\text{if }x>2y\end{cases}$$
> is an involution on $S$ with exactly one fixed point, $\left(1,1,\tfrac{p-1}4\right)$. So $S$ has an odd number of elements. Then the involution $(x,y,z)\mapsto(x,z,y)$ has a fixed point too, and $p=x^2+(2y)^2$.

How to read the signs: $f:S\to S$ is a rule that takes each element of $S$ to an element of $S$. The arrow $\mapsto$ shows where one element goes. The large brace gives three cases, and exactly one of them fits. A fixed point is a mill that is alone.

What must you check yourself? First, that each new triple has positive numbers and the same number of tiles. For the first case, $(x+2z)^2+4z(y-x-z)=x^2+4yz$, because the rest cancels. Second, that two dances lead back. In the first case the new middle $x+2z$ is larger than $2z$, twice the new second number, so the third case comes next and takes $2z$ away again.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Involution | A dance for couples | Pair things without a remainder |
| Parity of the lonely ones | Nine gloves | Know that one is alone and not know which |
| Windmill $x^2+4yz$ | A middle and four sails | See a prime in many ways at once |
| First dance | Each sail makes a quarter turn | Alone means two square floors |
| Second dance | The cat stretches, the outline stays | Alone means a cross, and a prime has one |
| The walk | Dance by dance through the barn | Make a method from a proof |

## Think about it

1. A box holds an even number of gloves. Can you be sure that no glove is lonely?
2. The mill $(1,1,1)$ has five tiles. What do the two dances do with it?
3. A prime $p$ leaves $1$. Suppose that it is the sum of two squares in one way only. Can more than one mill with $p$ tiles have square sails?

::: {.answers}
**Answers.** 1. No. The number of lonely gloves is even, but it can be $2$ or $4$: think of two gloves that do not match. For $21$ it is $2$ in the second dance. 2. Nothing. It is a cross, so it is alone in the second dance, and its sails are squares, so it is alone in the first. The walk is over before it begins, and $5=1^2+2^2$. 3. No. A mill with square sails gives $p=x^2+(2y)^2$ with an odd $x$ and an even $2y$. If the two squares are known, the odd one is $x^2$ and the even one is $(2y)^2$, so the mill is known.
:::

## History notes

**A proof in one sentence.** In February 1990 the *American Mathematical Monthly* printed a proof by Don Zagier with the title "A one-sentence proof that every prime $p\equiv1\pmod4$ is a sum of two squares". The two dances are in that sentence, as formulas. The checks, he wrote, "are immediate and have been left to the reader". It made an older proof by Roger Heath-Brown shorter, which goes back to ideas of Joseph Liouville. The sentence has no windmills in it. Those came in 2007, when Alexander Spivak found the picture for a lecture with the name "Winged Squares".

*Source: D. Zagier, American Mathematical Monthly 97 (1990), p. 144; H. L. Chan, "Windmills of the minds", arXiv 2112.02556.*

**The walk and the computer.** Zagier says himself that his proof does not show how to find the two squares. But the two involutions, used in turn, do lead there. Hing Lun Chan wrote the theorem, the windmills and the walk in the language of a proof assistant, a program that accepts no step without a reason. It was published in 2022. The program asked for each of the "immediate" checks.

*Source: H. L. Chan, "Windmills of the minds: an algorithm for Fermat's two squares theorem", CPP 2022, arXiv 2112.02556.*
