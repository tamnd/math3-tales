---
title: The Umbrella in the Machine
form: 2
quote: "My umbrella went in and nothing came out. They tell me that the machine is in perfect order."
by: "The farmer, in the rain"
---

The farmer had put an umbrella into the machine, and he wanted it back.

He had bought the old machines to hold down his haystack, and that would have been the end of it. But one of them had a brass plate with $\begin{pmatrix}3&0\\4&0\end{pmatrix}$, and he had grown curious. He pushed in a broom, lying flat, and out came a pole for picking pears, five times as long. He pushed in a rake with the same success. Then it began to rain. He thought that an umbrella five times as large would keep the whole haystack dry, and because the umbrella was wet he put it in upright, with the handle down. Nothing came out. He waited until supper, and after that he put the machine on his cart and came to complain.

Oliver looked into the front slot and then into the back slot. You could see the farmer's boots through it. Where was the umbrella?

::: {.verse}
**The Farmer's Complaint**

| I gave it a broom, and it gave me a pole,
|     I gave it a rake, and it grew.
| But stand something up, and it's gone down a hole,
|     And there isn't a hole to look through.
|
| I called it by name and I knocked at the slot,
|     I waited till supper was cold.
| It rained on the hay and the hat that I've got,
|     And I hadn't a handle to hold.
:::

## Reading the dials

There is no use in shaking a machine. Alice worked out how the three machines on wheels would have to be set to do the same work. The first column of the plate is $(3,4)$, and that is $5$ long. The second column is $(0,0)$. So an arrow that lies flat is pulled to $5$, an upright arrow is pulled to $0$, and no first turn is needed. The last machine turns the flat arrow into the direction of $(3,4)$, which is $53.1$ degrees to the left.

One of the two singular values is $0$, and the umbrella had stood exactly in that direction. The number of singular values that are not $0$ is called the **rank** of a machine. It counts the directions at right angles in which something survives. The lunch machine has rank $2$, and this one has rank $1$.

You cannot see the rank by counting the zeros on the plate. The plate $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ has no zero at all, and still its singular values are $2$ and $0$: it sends $(1,1)$ to $(2,2)$ and $(1,-1)$ to $(0,0)$.

![Figure 1. What the umbrella machine does with a flat arrow and with an upright arrow.](figs/01-en.svg)

## Oliver waits with a basket

Oliver was not convinced. He thought that the umbrella was stuck and would come out sooner or later. The poles had always come out in the direction $(3,4)$. So he took a laundry basket and stood on the other side, at a right angle to the poles, where there was plenty of room for an umbrella. He stood there for an hour. The farmer threw in a pitchfork, two bean sticks and a wooden spoon, some flat and some slanted, and everything flew past Oliver in the direction $(3,4)$ or straight back against it.

He had chosen the one place in the garden where nothing from this machine can ever arrive. Whatever goes in, the stretching machine makes it flat, and the last machine turns flat things into one single line. Before the slot there are two rooms, one for what is pulled and one for what is lost. Behind the slot there are also two rooms, one where things arrive and one where nothing ever arrives. An arrow of length $0$ belongs to each of the four. If the table says "only 0", then this is the only thing in the room, and the room is as good as empty.

| Room | Its name | In the farmer's machine | In the lunch machine | In the sculptor's machine |
|---|---|---|---|---|
| Before, pulled | Row space | the line of (1, 0) | the whole plane | the whole plane |
| Before, lost | Null space | the line of (0, 1) | only 0 | only 0 |
| Behind, reached | Column space | the line of (3, 4) | the whole plane | a slanted plane |
| Behind, never reached | Left null space | the line of (−4, 3) | only 0 | the line of (1, −1, −1) |

![Figure 2. The four rooms of the farmer's machine. Oliver stands in the fourth one.](figs/02-en.svg)

These are the four subspaces of chapter 5. There it took a page of elimination to find them. In the three machines they lie open. Some arrows span a room if every arrow in the room is a sum of multiples of them, and they are a basis if none of them is superfluous (chapter 4). The arms of the first cross whose singular value is not $0$ span the row space, and the other arms span the null space. The arms of the last cross are divided in the same way into column space and left null space. All these arms have length $1$ and are at right angles, so each room gets a basis that is easy to measure with. With rank $r$ there are $r$ good arms on each side. The other arms belong to the lost room in front and to the unreached room behind.

The fourth room is good for something, too. All that comes out of the sculptor's machine is at a right angle to $(1,-1,-1)$, so its first number is always the sum of the other two. If somebody shows you $(5,1,1)$, it does not come from this machine, because $1+1$ is not $5$.

## Zero times anything

What about an umbrella that is held at a slant? Alice tried the arrow $(1,1)$, which is one step along the floor and one step up. The machine keeps the first and forgets the second, and out comes $(3,4)$. The arrow $(1,3)$ also becomes $(3,4)$, and so does the plain $(1,0)$.

![Figure 3. Three umbrellas go in, and the same pole comes out each time.](figs/03-en.svg)

So nobody who stands behind the machine can say which of them went in. The upright part is not stuck anywhere. It has been multiplied by $0$, and $0$ times anything is $0$: from the $0$ you cannot find out whether a $1$ or a $3$ stood there before. Oliver put down his basket. Alice explained it to the farmer, who listened politely and asked when he could have his umbrella. The professor gave him his own.

## A band with two players

The farmer stayed for tea, since it was still raining. He played the tuba in the village band, and he found it odd that three machines should work one after the other. In a band all play at the same time, and what you hear is the sum. Alice tried whether a machine can be cut in that way too. She followed only the first arm through all three machines, and then only the second. So she got two players who work side by side.

Each player does three things. He measures how far the arrow goes along his own arm $\mathbf v$, with the dot product of chapter 1. He multiplies this by his number $\sigma$. And he sends the result out along his arm $\mathbf u$. In the lunch machine $\begin{pmatrix}3&0\\4&5\end{pmatrix}$ the first player has $\mathbf v_1=(0.707,0.707)$, $\sigma_1=6.708$ and $\mathbf u_1=(0.316,0.949)$. The second has $\mathbf v_2=(-0.707,0.707)$, $\sigma_2=2.236$ and $\mathbf u_2=(-0.949,0.316)$. When the arrow $(1,0)$ comes in, both measure the same length, but the second one with a minus sign, because the shadow of the arrow falls on the back half of his arm (Figure 4).

| Player | Measures | Multiplies by his σ | Sends out |
|---|---|---|---|
| The first | 0.707 | 0.707 · 6.708 = 4.743 | (1.5, 4.5) |
| The second | −0.707 | −0.707 · 2.236 = −1.581 | (1.5, −0.5) |
| Both together | | | (3, 4) |

![Figure 4. The arrow (1, 0) goes to both players, and their two answers together are (3, 4).](figs/04-en.svg)

The last column is calculated like this: $4.743\cdot0.316\approx1.5$ and $4.743\cdot0.949\approx4.5$. Each player is a small machine too, so he has a plate, and we have just found its first column, since that is the place where $(1,0)$ goes. For the second column the arrow $(0,1)$ must come in. The first player measures $0.707$ again and sends out the same $(1.5,4.5)$. The second now measures $+0.707$, and his answer changes its sign to $(-1.5,0.5)$. Here are both plates:

$$\begin{pmatrix}3&0\\4&5\end{pmatrix}=\begin{pmatrix}1.5&1.5\\4.5&4.5\end{pmatrix}+\begin{pmatrix}1.5&-1.5\\-0.5&0.5\end{pmatrix}$$

![Figure 5. The plates of the two players add up to the plate of the whole machine.](figs/05-en.svg)

The plate of one player is a column times a row, $\sigma\,\mathbf u\mathbf v^{\mathsf T}$. The number at the top right, for example, is $\sigma$ times the first number of $\mathbf u$ times the second number of $\mathbf v$. Therefore each row is a multiple of the same row $\mathbf v^{\mathsf T}$, and its rank is $1$. And every machine is a sum of as many players as its rank says:

$$A=\sigma_1\mathbf u_1\mathbf v_1^{\mathsf T}+\sigma_2\mathbf u_2\mathbf v_2^{\mathsf T}+\dots+\sigma_r\mathbf u_r\mathbf v_r^{\mathsf T}$$

The farmer's machine has only one player, and he cannot hear upright things. The singular value says how loud a player is. If the second one is very soft, one could send him home. How much is then missing, we shall calculate in 13.6.

## Areas

A square with side $1$ goes into the lunch machine. Turning does not change its area, and stretching multiplies it by $\sqrt{45}\approx6.71$ and by $\sqrt5\approx2.24$, which makes $\sqrt{225}=15$. So for a square table the product of the singular values is the factor for areas, and this is the size of the determinant, without its sign. The farmer had thought that large numbers on a plate make large things. But the plate $\begin{pmatrix}1000&1000\\1000&1000\end{pmatrix}$ has the singular values $2000$ and $0$, and it makes every field into a line with the area $0$.

![Figure 6. A square of area 1 becomes a slanted figure of area 15 in the lunch machine. The farmer's machine makes a line of it.](figs/06-en.svg)

## The way back

To undo three things, you undo the last one first, as you take off the shoe before the sock. The last machine turns back, the stretching machine divides where it has multiplied, and the first machine turns back:

$$A^{-1}=V\,\Sigma^{-1}\,U^{\mathsf T}$$

In the lunch machine the long arm is multiplied by $1/6.71\approx0.15$ and the short arm by $1/2.24\approx0.45$. The arm that was pulled least on the way in must be pulled most on the way back. With the farmer's machine one would have to divide by $0$, so it has no way back.

![Figure 7. The way back. The machines stand in the opposite order, and the two lengths are divided.](figs/07-en.svg)

## The road so far

![Figure 8. Five things that one can read from the three machines. Each can be read without the others.](figs/08-en.svg)

When the rain stopped, the farmer drove home under the professor's umbrella with the machine behind him. He had decided to use it for bean poles only. Alice wrote the words for the next concert of the band, and the farmer promised to play the first part himself:

::: {.verse}
**A Band of Two**

| The first man listens for his note
|     And sends it rolling through the hall.
| The second clears a smaller throat
|     And plays a third as loud, that's all.
|
| They never take their turns, these two,
|     They play together, bar by bar.
| And if you add what each will do,
|     You have the numbers as they are.
:::

At the gate the farmer turned round once more. His neighbour, he said, had also bought an old machine, and since then the two of them had not been on speaking terms, because each said that his own was the stronger. Now that the dials lay open, somebody must be able to settle this. Which of two machines is the stronger one?

## The mathematical secret

> Let $A=U\Sigma V^{\mathsf T}$ have $m$ rows and $n$ columns, and let exactly $r$ singular values be positive.
>
> **Rank:** $r$ is the rank of $A$.
>
> **Four bases:** $\mathbf v_1,\dots,\mathbf v_r$ for the row space and $\mathbf v_{r+1},\dots,\mathbf v_n$ for the null space. $\mathbf u_1,\dots,\mathbf u_r$ for the column space and $\mathbf u_{r+1},\dots,\mathbf u_m$ for the left null space.
>
> **Sum of pieces of rank one:** $A\mathbf x=\sigma_1(\mathbf v_1\cdot\mathbf x)\,\mathbf u_1+\dots+\sigma_r(\mathbf v_r\cdot\mathbf x)\,\mathbf u_r$.
>
> **Area or volume:** if $A$ is square, then $|\det A|=\sigma_1\sigma_2\cdots\sigma_n$.
>
> **Inverse:** if $A$ is square and no singular value is $0$, then $A^{-1}=V\Sigma^{-1}U^{\mathsf T}$, and its singular values are $1/\sigma_n\ge\dots\ge1/\sigma_1$.

The null space holds the $\mathbf x$ with $A\mathbf x=\mathbf 0$. The left null space holds the $\mathbf y$ with $A^{\mathsf T}\mathbf y=\mathbf 0$, which are the arrows at a right angle to everything that comes out. The dot in $\mathbf v_1\cdot\mathbf x$ is the dot product, and it measures how far $\mathbf x$ goes along $\mathbf v_1$.

The singular values alone do not say what happens if a machine works twice. For the lunch machine $AA$ has the plate $\begin{pmatrix}9&0\\32&25\end{pmatrix}$, and its longest pull is $41.2$ and not $6.71\cdot6.71\approx45$. The longest arrow that comes out does not lie along the special arm that has to go in again. For a machine that works a hundred times, use the eigenvectors of chapter 8.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rank | The number of directions that survive | See how much a machine keeps |
| Null space | An upright umbrella becomes 0 | Know what is lost |
| Column space | All poles fly along one line | Know which answers are possible |
| Left null space | The place where Oliver waits in vain | Recognize impossible answers |
| Pieces of rank one | Players who measure, multiply and send | Take a table apart into loud and soft parts |
| Product of the $\sigma$ | A small square becomes an area of 15 | Find the factor for areas |
| Inverse | The machines in opposite order, with 1/σ | Go back, if no σ is 0 |

## Think about it

1. A machine takes three numbers and gives five. Its singular values are $4$, $2$ and $0$. How many arrows of length $1$ at right angles span each of its four rooms?
2. The machine $\begin{pmatrix}0&3\\0&0\end{pmatrix}$ gets an umbrella. How must you hold it so that it is lost, and how so that it is pulled most? In which direction does it come out?
3. A square machine with nine numbers has the singular values $4$, $2$ and $0.5$. What does it do to the volume of a cube? What is the largest pull on the way back?

::: {.answers}
**Answers.** 1. The rank is $2$. The row space and the column space have two arrows each. Before the slot there are three directions, so the null space has one. Behind the slot there are five, so the left null space has three. 2. A flat arrow is lost, since $(1,0)$ goes to $(0,0)$. An upright arrow is pulled most, since $(0,1)$ goes to $(3,0)$. It comes out flat. 3. It multiplies the volume by $4\cdot2\cdot0.5=4$. On the way back the largest pull is $1/0.5=2$, and it belongs to the arm that was made shorter.
:::

## History notes

**A sum of products.** James Joseph Sylvester found the decomposition in 1889, and he looked at it from the side of the band. The long title of one of his papers speaks of bringing a form (a table of numbers, written as a sum of products) "to the form of a sum of n products by a double orthogonal substitution". The double substitution is our two crosses, and the $n$ products are the players. He sent a note about it to the journal Comptes Rendus. In the same journal Camille Jordan had announced his results a decade and a half before, and Eugenio Beltrami had published his own in Italy even earlier (they come in the notes of 13.2). Sylvester knew of neither.

*Source: G. W. Stewart, "On the Early History of the Singular Value Decomposition", SIAM Review 35, 1993, page 557.*

**Four rooms in one picture.** Many students know the four rooms from the lectures of Gilbert Strang at the Massachusetts Institute of Technology. In a paper with the title "The Four Fundamental Subspaces: 4 Lines" he chooses a table with two rows, two columns and rank one, because then all four rooms are lines in the plane and can be drawn. He also says where the best bases come from: from the eigenvectors of $A^{\mathsf T}A$. The machine that ate the umbrella is a table of just this kind.

*Source: G. Strang, "The Four Fundamental Subspaces: 4 Lines", essay on the pages of the course 18.06, Massachusetts Institute of Technology.*
