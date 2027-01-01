---
title: Three East, One North
form: 2
quote: "I was not lost. The station was no longer where I had left it."
by: "Oliver, on a slip of paper pinned to a hay shed"
---

The railway came as far as the mountains, looked up at them, and decided that it had gone far enough. So the last station stands where it stands. The rails end at two wooden buffers, and behind the buffers the mountain begins.

Alice and Oliver climbed down from the train with Professor Abel, two bags, and the black cat Euclid, who does not speak and has never been asked why. They had been invited by Sevlumma the mapmaker. She draws a thing only after she has stood beside it, and that is why her maps have a lot of white.

In the waiting room there was a stove, a bench, and a hatch in the wall with a sign over it: *Left luggage. Passengers who are afraid of formulas may leave their fear here. It is kept in a dry place and handed back at the evening train.* Oliver asked what it cost. It cost nothing, and so he pushed a rather large parcel through the hatch. In these mountains you are shown the thing first and the formula afterwards, and a formula is only a short way of writing down what you have already seen. Most of the parcels, said the man behind the hatch, are never collected.

Sevlumma was waiting at the end of the platform, where one can see the whole country.

"On the rails, one number says where you are," she said. "There is one way on and one way back. Here you can walk off in every direction, and each direction has a slope of its own. Ask people for the way up, and they say: here, up is that way. Ten steps farther on, they point somewhere else."

For years she had wanted to know two things, and they are the two questions of this whole volume. When one may go in every direction, how does a thing change from here: the height, the cold, the depth of the snow? And when all the small pieces are added, what do they give together: how much snow lies on the mountain, how much water runs down from it? But first one must be able to say where "here" is. That is the work of this story.

Then she went ahead to see to the soup. When the others came to the door of the station, they found a message in chalk:

**Soup: 3 east, 1 north**

The numbers were squares of her map, and one square is a hundred metres wide. Which place does this message mean?

## One message, two people

To Oliver it was an address. In this village one counts from the stove in the waiting room. So he went three squares east and one square north from there, and he stood before a hut with smoke coming out of the chimney.

Alice had gone to the well first, to wash her hands, and she had taken the message along in her head. She too went three squares east and one square north. She had simply begun at the well. She stood before a shed full of hay. In the shed was a calf, and the calf had already eaten.

![Figure 1. The same message, followed from the stove, from the well, and from the bridge. All three arrows are three squares long to the east and one to the north.](figs/01-en.svg)

| Start | Where it is | Three east, one north | What is there |
|---|---|---|---|
| The stove | $(0,0)$ | $(3,1)$ | The hut with the soup |
| The well | $(1,2)$ | $(4,3)$ | The hay shed |
| The bridge | $(-2,1)$ | $(1,2)$ | The well |

The first number of a pair counts the squares to the east, and the second the squares to the north. A minus sign turns east into west, or north into south. For the well the sum is $1+3=4$ and $2+1=3$: east is added to east, and north to north.

Oliver explained that Alice had made a mistake. Alice explained that Oliver had only been lucky. One of the two must be wrong, one would think, and yet each of them could show that they had done exactly what the door said. Sevlumma, with the ladle in her hand, looked at her own writing. She said that half of her guests took it for an address and the other half for a walk, and that from the chalk alone she could not tell either.

## A place and a walk are written alike

A list of numbers can be read in two ways.

Read as a place, $(3,1)$ is one spot on the map, the spot with the soup. Then we call it a **point**.

Read as a walk, $(3,1)$ is "three to the east and one to the north", wherever one happens to be. Then we call it a **vector**, and we draw it as an arrow. The arrow says how far to go and in which direction, and it may begin anywhere. The three arrows in Figure 1 are one and the same vector, drawn from three starts.

Both times the two numbers are called the **coordinates**. The paper does not say which of the two is meant, so the reader has to ask: from where?

An address is a walk too. It is a walk from a start on which everybody has agreed for so long that nobody mentions it any more. This start, with the address $(0,0)$, is called the **origin**. In this village even the origin is not quite settled. In winter people count from the stove. In summer nobody wants to be near a stove, and they count from the well.

![Figure 2. The same four places with two origins. The dashed lines are the winter axes through the stove, the solid lines are the summer axes through the well.](figs/02-en.svg)

| | In winter, from the stove | In summer, from the well |
|---|---:|---:|
| Address of the hut | $(3,1)$ | $(2,-1)$ |
| Address of the hay shed | $(4,3)$ | $(3,1)$ |
| Walk from the hut to the shed | $(1,2)$ | $(1,2)$ |

To get a summer address, take the well $(1,2)$ away from the winter address: for the hut, $3-1=2$ and $1-2=-1$. In summer the calf lives at $(3,1)$, and whoever reads the message on the door in July will be given hay. Here is the difference between the two readings. Move the origin, and each place gets new numbers. The walk from one place to another keeps its numbers, because the same $(1,2)$ has been taken away at both ends. Only the start of the counting may move. If east pointed another way, or if the squares were larger, the walk would get new numbers too.

::: {.verse}
**Three East, One North**

| A little walk of three and one
|     Went knocking at a door.
| "I'd like a room," it said, "for I
|     Was never housed before."
|
| "And where do you begin?" they asked.
|     "Wherever I may be."
| "And where do you arrive?" "One north
|     Of there, and east by three."
|
| They tried it at the stove, the well,
|     The bridge, the mountain stair.
| It ended somewhere else each time,
|     The same walk everywhere.
:::

## There minus here

After the soup there was work. Sevlumma needed the walk from a pine to a quarry. Both are on the slope, so a third number is necessary, and it says how high a place is above the stove. The pine is at $\mathbf p=(2,3,2)$ and the quarry at $\mathbf q=(1,1,3)$. (A bold letter stands for a whole list.)

A walk has to change what the pine has into what the quarry has. So for each number we ask what is there, and take away what is here:

| | East | North | Up |
|---|---:|---:|---:|
| There: the quarry $\mathbf q$ | 1 | 1 | 3 |
| Here: the pine $\mathbf p$ | 2 | 3 | 2 |
| The walk $\mathbf q-\mathbf p$ | −1 | −2 | 1 |

One square west, two squares south, one square up. "There minus here" is worth remembering in this order. Oliver did it the other way round, got $(1,2,-1)$, and set off to the east with great energy. That is a good walk too, but it leads from the quarry to the pine.

![Figure 3. The walk from the pine to the quarry, in space and on the flat map. On the map the height stands in a small box.](figs/03-en.svg)

Two walks, one after the other, make one walk. After $(3,1)$ and then $(-1,2)$ one has gone $(2,3)$ in all, and in the other order one gets there too, because $3+(-1)$ and $(-1)+3$ are the same number. A walk can also be stretched: twice $(3,1)$ is $(6,2)$, half of it is $\left(\frac32,\frac12\right)$, and minus one times it is $(-3,-1)$, the way back.

![Figure 4. On the left two walks in both orders. On the right one walk, stretched by 2, by one half and by −1.](figs/04-en.svg)

This is enough to arrange a tea. Alice stood at the pine and Oliver at the quarry, and they wanted to meet halfway. From the pine one goes half of the walk:

$$\mathbf p+\tfrac12(\mathbf q-\mathbf p)=\tfrac12(\mathbf p+\mathbf q)=\left(1\tfrac12,\ 2,\ 2\tfrac12\right)$$

Put another part $t$ in the place of $\frac12$, and you are at another place of the way: at the pine for $t=0$, at the quarry for $t=1$, and in between for every $t$ between. All these places together are the **segment** from $\mathbf p$ to $\mathbf q$.

## The fourth mule

At the door stood four mules with sacks. On Monday they had carried $(1,2,3,4)$ sacks, the first mule one, the second two, and so on. On Tuesday they carried $(2,0,3,6)$. What had changed? There minus here: $(1,-2,0,2)$. The first mule had one sack more, the second two fewer, the third as many as before, and the fourth two more.

![Figure 5. The loads of the four mules on two days, and the change. The change is a walk with four numbers.](figs/05-en.svg)

Oliver wanted to draw this walk as an arrow. He gave east to the first mule, north to the second, and up to the third. Then he had no direction left, and the fourth mule looked at him. Nobody can draw this arrow. But since the soup we have added, taken away and stretched number by number, and not once did we need the picture for it. So the sums do not mind how long the list is. The set of all lists of two numbers is called $\mathbb R^2$, and the set of all lists of $n$ numbers is called $\mathbb R^n$. The mules live in $\mathbb R^4$, and they seem to be comfortable there.

Each load can be put together from the smallest ones. Let $\mathbf e_1$ be one sack on the first mule and nothing on the others, $\mathbf e_2$ one sack on the second, and so on. Then Monday is $1\mathbf e_1+2\mathbf e_2+3\mathbf e_3+4\mathbf e_4$. On the map $\mathbf e_1=(1,0)$ is one square east and $\mathbf e_2=(0,1)$ is one square north.

## What each place knows

Now that we can say where "here" is, Sevlumma could come back to her question. A mapmaker asks each place: how high are you, how cold are you, how deep is your snow? A rule that answers with one number for each place is a **function** of the place. For the meadow behind the station she had measured this one: at the place $(x,y)$ the snow is $xy$ hands deep.

| Snow in hands | 1 east | 2 east | 3 east |
|---|---:|---:|---:|
| 3 north | 3 | 6 | 9 |
| 2 north | 2 | 4 | 6 |
| 1 north | 1 | 2 | 3 |

How much deeper is the snow one square farther east? Oliver looked at the bottom row and said one hand. Alice looked at the top row and said three. This time nobody quarrelled. They both asked: from where? And there is a second question, which nobody has to ask on the rails: in which direction?

![Figure 6. The meadow from above. Each line joins places with equally deep snow, and from one line to the next the snow is one hand deeper. The two arrows are the same walk, one square east, at two places.](figs/06-en.svg)

The lines in Figure 6 are **contour lines**. Follow the lower arrow, and you get from line 1 to line 2. Follow the upper one, and you get from line 3 to line 6. On each line the function has one value, so a flat sheet can show a thing that goes up and down. A place can also answer with more than one number. If you ask it for the wind, it gives you two, how much to the east and how much to the north, and then there is an arrow at each place.

## The road so far

![Figure 7. What one can do with a list of numbers. The first question is from where it is counted.](figs/07-en.svg)

In the evening Sevlumma wrote three more words on the door: *from the stove*. After that everybody found the soup. The professor added something in smaller letters:

::: {.verse}
**What the Door Said**

| Count from a door on which we all agree,
| And then a list is where a house will be.
| Count from wherever you have put your feet,
| And then it is a way along the street.
|
| To find the way from here to there, my dear,
| Write down the there, and take away the here.
| It works for two, and it will work for four,
| Though no one draws what walks behind that door.
:::

Alice was still thinking of the fourth mule. The way from the well to the hay shed can be measured with a string. But the walk from Monday to Tuesday, $(1,-2,0,2)$, goes one more, two fewer, none, and two more. How long is a walk that nobody can draw?

## The mathematical secret

> $\mathbb R^n$ is the set of all lists $\mathbf x=(x_1,x_2,\dots,x_n)$ of $n$ real numbers. The number $x_i$ is the $i$-th **coordinate**. A list can be read as a **point**, a place counted from the **origin** $\mathbf 0=(0,\dots,0)$, or as a **vector**, a walk that can begin at any place.
>
> **Sum and multiple:** $\mathbf x+\mathbf y=(x_1+y_1,\dots,x_n+y_n)$ and $c\,\mathbf x=(c\,x_1,\dots,c\,x_n)$ for a number $c$.
>
> **The walk from $\mathbf p$ to $\mathbf q$** is the vector $\mathbf q-\mathbf p$.
>
> **The segment from $\mathbf p$ to $\mathbf q$** consists of the points $\mathbf p+t(\mathbf q-\mathbf p)$ with $0\le t\le1$. For $t=\frac12$ this is the midpoint $\frac12(\mathbf p+\mathbf q)$.
>
> **Standard basis:** $\mathbf e_i$ has the number $1$ in place $i$ and $0$ in all other places. Each $\mathbf x$ is $x_1\mathbf e_1+\dots+x_n\mathbf e_n$, and there is no other way to build it from the $\mathbf e_i$, because only $\mathbf e_i$ puts anything in place $i$.
>
> **Function of several variables:** a rule $f:\mathbb R^n\to\mathbb R$ gives one number $f(\mathbf x)$ for each point $\mathbf x$. All points with $f(\mathbf x)=c$ together form a **level set**. In the plane it is as a rule a contour line, but on a summit it can be a single point. A rule $F:\mathbb R^n\to\mathbb R^m$ gives a list of $m$ numbers, and each of them is a function of its own, a component of $F$.

How to read the signs: $\mathbb R$ stands for the real numbers, and the small $n$ says how many of them are in a list. The arrow in $f:\mathbb R^n\to\mathbb R$ says what goes in and what comes out: a list goes in, a number comes out. A sum of points such as $\mathbf p+\mathbf q$ depends on the origin, so by itself it is not a place on the ground, but half of it is one. Try it with the hut and the shed. From the stove the sum is $(3,1)+(4,3)=(7,4)$, and half of it is $\left(3\frac12,2\right)$. From the well the sum is $(2,-1)+(3,1)=(5,0)$, and half of it is $\left(2\frac12,0\right)$. Add the well $(1,2)$ to go back to winter addresses: the halves are the same place, the sums are not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Point | The hut at three and one | Say where a thing is |
| Vector | One message from three starts | Say how to get from one thing to another |
| Origin | The stove in winter, the well in summer | Agree on the start of all addresses |
| There minus here | From the pine to the quarry | Find the walk between two places |
| $\mathbb R^n$ | Four mules with sacks | Work with things that nobody can draw |
| Function of the place | The meadow with $xy$ hands of snow | Ask how a thing changes from here |

## Think about it

1. What is the walk from the bridge to the hut, in winter and in summer?
2. On Wednesday the loads change once more, in the same way as from Monday to Tuesday. Which list comes out? What is odd about it?
3. Is there a place on the segment from the pine to the quarry that is $2\frac14$ squares above the stove? And does the place $(0,-1,4)$ lie on this segment?

::: {.answers}
**Answers.** 1. $(3,1)-(-2,1)=(5,0)$, five squares due east. In summer it is the same, because a walk does not depend on the origin. 2. $(2,0,3,6)+(1,-2,0,2)=(3,-2,3,8)$. It is a good list of $\mathbb R^4$, but as a load it is impossible: the second mule would have to carry two sacks fewer than none. 3. The height is $2+t$, so $t=\frac14$, and the place is $\left(1\frac34,2\frac12,2\frac14\right)$. The place $(0,-1,4)$ belongs to $t=2$. It is on the same straight line, but as far behind the quarry as the pine is before it, so it is not on the segment.
:::

## History notes

**Two hundred pages about the tides.** In 1840 Hermann Grassmann took an examination as a schoolteacher in Prussia, and he had to write an essay on the ebb and flow of the sea. It became 200 pages long. In it he added and subtracted vectors, as we have done today. Our source says that it was the first time that somebody calculated with vectors in this way. The examiners accepted the essay and did not see what was new in it. In 1844 he published a book in which the number of directions could go on after three. It was hardly noticed. Later he turned to the study of languages, and there he was honoured. The load of the fourth mule is written in his way.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Günter Grassmann", MacTutor History of Mathematics.*

**An island of one square metre.** Where the equator crosses the zero meridian, both numbers of an address are 0. There is only water there, and a buoy that measures the weather. But when a computer cannot understand an address, it sometimes answers "0, 0", and then the lost thing lands on this spot in the sea. So in 2011 the makers of a free map of the world put an island of one square metre there, to catch such mistakes. It is called Null Island. Count from another origin, and the lost things land somewhere else.

*Source: T. St. Onge, "The Geographical Oddity of Null Island", Worlds Revealed, Library of Congress, 2016.*
