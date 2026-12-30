---
title: The Surveyor's Three Laws
form: 2
quote: "I have nothing against the square metre. It has just never given any milk."
by: "The miller, who measures land in cows"
---

On the first Monday of each month the surveyor settled quarrels about land, and nobody with a quarrel was ever late for it. By nine o'clock the yard was full of neighbours who did not greet each other. The surveyor stood on a box, Alice kept the list, and Oliver held the bell, which he was allowed to ring once.

The first quarrel was about a small leaning field. The baker had walked round it, counted the fence, and said $10.8$. The tailor had multiplied the two sides and said $7.07$. The miller measured all land in cows, two squares of grass to a cow, and his answer was two and a half cows. Each of them had been careful, and each of them was sure.

![Figure 1. One field and three careful people. The sides of the field are (3, 1) and (1, 2).](figs/01-en.svg)

"If three honest people get three numbers," said the baker, "how will one more honest man help?"

## The board in the yard

The surveyor did not measure anything. He rang Oliver's bell himself, which hurt Oliver, and pointed to a board on the wall. There were three laws on it. They did not say how to measure a field. They said what every good way of measuring must do.

A field has two sides that start at one corner. We call them $\mathbf u$ and $\mathbf v$, and each is an arrow. The number of the field is written $\det(\mathbf u,\mathbf v)$. It is the **determinant** of the matrix whose columns are the two arrows.

| Law | In words | In signs |
|---|---|---|
| First | Hold one side still. If the other becomes $k$ times as long, so does the number. If the other is two arrows laid end to end, the numbers of the two fields add | $\det(\mathbf u,k\mathbf v)=k\det(\mathbf u,\mathbf v)$ and $\det(\mathbf u,\mathbf v+\mathbf w)=\det(\mathbf u,\mathbf v)+\det(\mathbf u,\mathbf w)$ |
| Second | If the two sides are equal, that is, the same arrow twice, the number is $0$ | $\det(\mathbf u,\mathbf u)=0$ |
| Third | The square with the sides $(1,0)$ and $(0,1)$ has the number $1$ | $\det(\mathbf e_1,\mathbf e_2)=1$ |

The first law holds for either side, as long as the other one stays where it is. We say that the number is **linear** in each side.

Nobody in the yard objected to the first half of it. Make one side three times as long, and three copies of the field lie side by side. The second half needs a look. Two fields stand on the same side $(3,0)$. One leans to $(0.5,1)$ and has the area $3$. The other leans to $(1,1.5)$ and has $4.5$. Now lay the second arrow on the tip of the first. The new field is as high as the two old ones together, and so its area is $7.5$.

![Figure 2. Two fields on one side. Laid end to end, their heights add, and so do their areas.](figs/02-en.svg)

The second law is about a field between a hedge and the same hedge. No one has ever grown anything there. The third law looks too plain for a board, but the surveyor had learned to need it. The miller's cows obey the first two laws perfectly. Without a law that says what $1$ is, he could never be told that he was wrong.

## Oliver writes a bill

The first quarrel was put aside, since a farmer was in a hurry. He had a field with the sides $(3,1)$ and $(1,2)$, which is five squares, and he had made both sides twice as long. He paid rent by the square. Oliver was good at doubling. He wrote a bill for ten squares before anybody had asked him, and the farmer put it into his pocket with surprising speed.

![Figure 3. Both sides are twice as long, and the old field fits in four times.](figs/03-en.svg)

The surveyor counted twenty. The first law moves only one side at a time. Double the first side, and five squares become ten. Then double the second side as well, and ten become twenty. In space there are three sides, and doubling all of them gives $2\times2\times2=8$ times the volume. With $n$ sides it is $2^n$ times.

There is a second trap of the same kind. If we add two matrices, we change both sides at once, and the law says nothing about that. Add the unit square to the garden, column to column. The sides become $(4,1)$ and $(1,3)$ and the number is $11$, although $5+1$ is only $6$. The farmer was asked to give the bill back. He had already left, by the shorter road.

## The cat on the cards

The surveyor kept the visiting cards of all the people he had ever settled a quarrel for. They stood on his desk in one tall pile, and Euclid slept on it, since it was the warmest place in the office. The surveyor laid a ruler against the pile and pushed slowly. The cards slid over one another, the pile leaned out to the east, and the cat went with it and did not wake.

![Figure 4. A pile of cards before and after a push. The lower side u stays, and v becomes v + ku. The front has the same width and the same height, so it has the same area.](figs/04-en.svg)

No card had become wider or thicker, and none had been added. So the front of the pile has the same area as before. In the language of the board, the push adds some copies of the lower side $\mathbf u$ to the side $\mathbf v$, and the first two laws tell us what happens:

$$\det(\mathbf u,\mathbf v+k\mathbf u)=\det(\mathbf u,\mathbf v)+k\det(\mathbf u,\mathbf u)=\det(\mathbf u,\mathbf v)$$

The last piece has two equal sides, so its number is $0$. Push the garden's second side from $(1,2)$ to $(4,3)$, which is $(1,2)+(3,1)$, and the number is $3\times3-4\times1=5$, as it was. The push must go along the other side. For the cards that side is the desk, and for the garden it is the arrow $(3,1)$. A push in any other direction changes the height above that side, and then the area changes too.

::: {.verse}
**The Cat on the Cards**

| The cards were stacked, as cards should be.
|     The cat lay on the top.
| A ruler pushed. The cards slid east,
|     And no one told them "stop".
|
| The pile leaned out across the desk.
|     The cat leaned with it, too.
| No card grew wide, no card grew thick,
|     And not one card was new.
|
| Go, count the paper once again.
|     It comes to just the same.
| The cat woke up a foot from home
|     And asked who was to blame.
:::

## Two sides change places

The board does not say what happens when $\mathbf u$ and $\mathbf v$ change places. Alice asked whether somebody had forgotten a fourth law. The surveyor handed her the pencil instead.

Take a field whose two sides are both $\mathbf u+\mathbf v$. It is as flat as a line, and by the second law its number is $0$. By the first law we may break each side into its two arrows, and the one field becomes four.

![Figure 5. The flat field with two equal sides, broken into four. All four together make 0, and two of them are 0 already.](figs/05-en.svg)

Two of the four have equal sides and are $0$. So the other two must cancel each other:

$$\det(\mathbf v,\mathbf u)=-\det(\mathbf u,\mathbf v)$$

A fourth law is not necessary. The sign must turn, or the first two laws would contradict each other. This is also why the surveyor allows numbers below zero. Lay an arrow that goes up on the side $(3,0)$, and then one that comes down again: $(1,2)$ and $(1,-1)$. Together they reach $(2,1)$.

![Figure 6. The second arrow comes down again. The field of 3 squares below the line has to be taken away: 6 − 3 = 3.](figs/06-en.svg)

The large field has $6$ squares and the lower one has $3$, but the field that we want has only $3$. The numbers add correctly when the lower field counts as $-3$. So the sign tells us on which side of $\mathbf u$ the field lies. Whoever refuses the minus sign must give up the first law.

## Nobody can choose

Now for the baker's question. Suppose that somebody obeys the three laws. We do not ask how he measures. We give him the garden with the sides $(3,1)$ and $(1,2)$, and we shall tell him his answer.

Let $\mathbf e_1$ be one step to the east and $\mathbf e_2$ one step to the north. The first side is $3\mathbf e_1+\mathbf e_2$ and the second is $\mathbf e_1+2\mathbf e_2$. The first law breaks the garden into four pieces.

| From the first side | From the second side | Piece | Its number |
|---|---|---|---:|
| $3$ steps east | $1$ step east | $3\times1\times\det(\mathbf e_1,\mathbf e_1)$ | 0 |
| $3$ steps east | $2$ steps north | $3\times2\times\det(\mathbf e_1,\mathbf e_2)$ | 6 |
| $1$ step north | $1$ step east | $1\times1\times\det(\mathbf e_2,\mathbf e_1)$ | −1 |
| $1$ step north | $2$ steps north | $1\times2\times\det(\mathbf e_2,\mathbf e_2)$ | 0 |
| **Garden** | | | **5** |

There was no place in this sum where he could have chosen anything. With letters for the four numbers, the same steps give $ad-bc$. So two people who keep the three laws always get the same number. The formula is not a trick that somebody once found. It is the only thing that the board permits.

The same is true for three sides or for thirty: the laws leave room for one number only. Whether there is such a number at all is a separate question. For two sides there is, since $ad-bc$ obeys the laws. For more sides somebody has to write down a formula and check it, and tale 7.4 does this.

Now the first quarrel took four minutes.

| Who | Number for the field | A law that it breaks |
|---|---:|---|
| The baker, by the fence | 10.8 | The first. If the longer side is doubled, he counts 17.1 and not twice 10.8 |
| The tailor, side times side | 7.07 | The second. For the equal sides (3, 1) and (3, 1) he gets 10, since each is √10 long |
| The miller, in cows | 2.5 | The third. One square is half a cow |
| The board | 5 | None |

The miller was nearly right. The third law came in only at the end of our sum, when we wrote $1$ for the unit square. Whoever keeps the first two laws gets $5$ times his own number for that square. For the miller this is $5\times\tfrac12$, so he only had to multiply his cows by two. The baker and the tailor had measured something, and measured it well, but it was not land. This is what the board is good for. If a new method comes to town, nobody has to try it on every field. It is enough to ask whether it keeps the three laws.

## The road so far

![Figure 7. Three laws at the start. The rest follows from them.](figs/07-en.svg)

When the yard was empty, Alice copied the board into her book. It was easier to remember in rhyme:

::: {.verse}
**The Board in the Yard**

| Pull one side out to three times long:
| Three times the land. You can't go wrong.
| Or break one side at any place:
| The parts add up to all the space.
| Two sides alike have nought between.
| One square is one, however green.
|
| And from these three the rest must grow.
| A push will leave the land just so.
| Exchange two sides, and turn the sign.
| It holds for your land and for mine.
| And any two who keep these three
| Must, late or soon, at last agree.
:::

Only one paper was left on the table. A grain store had been built by a man who disliked right angles, and its owner wished to know how much grain would go in. Breaking it into pieces, as with the garden, gives twenty-seven of them. But the cat had been moved a whole foot without losing any paper. Could one push the grain store until it stood upright?

## The mathematical secret

> **Determinant by three laws.** For each $n$ there is exactly one rule that gives a number $\det(\mathbf a_1,\dots,\mathbf a_n)$ to each $n\times n$ matrix with the columns $\mathbf a_1,\dots,\mathbf a_n$ and that obeys these laws:
>
> 1. It is linear in each column while the other columns stay fixed.
> 2. It is $0$ if two columns are equal.
> 3. $\det I=1$.
>
> **What follows.** If two columns change places, the sign changes. If a multiple of one column is added to another column, the determinant stays the same. If a column is zero, the determinant is $0$.
>
> **What does not follow.** $\det(cA)=c^n\det A$, and $\det(A+B)$ is in general not $\det A+\det B$.

The letter $n$ is the number of columns, and $\mathbf a_1$ is read "the first column". The matrix $I$ is the unit matrix: its columns are the single steps, so in the plane they are $(1,0)$ and $(0,1)$. The box says "exactly one". The tale showed for $n=2$ that there cannot be two. For larger $n$, tale 7.3 finds the number step by step, and tale 7.4 shows that it exists. Many books take the change of sign as the second law. For ordinary numbers the two versions say the same: if two equal columns change places, nothing changes, and yet the sign must turn, and only $0$ is its own opposite. A column of zeros is $0$ times itself, so by the first law the determinant is $0$ times something.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| First law | Two fields laid end to end on one side | Break a field into easy pieces |
| Second law | A field between a hedge and the same hedge | See at once that a determinant is 0 |
| Third law | One square is one, not half a cow | Fix the unit |
| Push | The leaning pile of cards | Make a field simple and keep its area |
| Exchange | Four pieces that make 0 | Know when the sign turns |
| Only one number | Three neighbours and one board | Test a new method without trying it on every field |

## Think about it

1. Find the determinant of the matrix with the columns $(0,2)$ and $(3,0)$. Use only the laws and what follows from them.
2. The surveyor pushes the garden ten times along its first side. The second side becomes $(1,2)+10\,(3,1)=(31,12)$, and it is $33.2$ units long. How many sacks of seed does the garden need now, if it needed five before?
3. A room has three sides, and the third is the sum of the other two. What is its volume, and why?

::: {.answers}
**Answers.** 1. The columns are $2\mathbf e_2$ and $3\mathbf e_1$. The first law takes out $2\times3=6$. What is left is $\det(\mathbf e_2,\mathbf e_1)=-1$, because the unit steps have changed places. The answer is $-6$. 2. Still five. The side is long, but the garden has become thin, and each push along the first side keeps the area. 3. It is $0$. By the first law, $\det(\mathbf u,\mathbf v,\mathbf u+\mathbf v)=\det(\mathbf u,\mathbf v,\mathbf u)+\det(\mathbf u,\mathbf v,\mathbf v)$, and in each piece two sides are equal. The third side lies in the floor, so the room has no height.
:::

## History notes

**Sold by the fence.** About 1,500 years ago the philosopher Proclus wrote a commentary on Euclid. He remarks that some people judge the size of a city by the length of its walls. He also tells of people in his own time who shared their land in common. Some of them gave their partners the piece with the longer border and kept the piece with the larger area. They were even praised for their honesty. The baker in our yard measured in the same way. A longer border does not mean more land.

*Source: T. L. Heath, "The Thirteen Books of Euclid's Elements", volume 1, the notes on Proposition I.37, pages 332 and 333.*
