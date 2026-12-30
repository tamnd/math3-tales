---
title: Is Infinity Even or Odd?
form: 2
quote: "Rooms with a view of the last milestone are not available."
by: "The Inn at Infinity, house rules"
---

A road does not fit into the suitcase if its ends are missing, and so Bernard thought that one should put something at the ends. He began modestly, with one inn.

The road past the palace has milestones, $0$ at the gate, $1,2,3,\dots$ to the east and $-1,-2,-3,\dots$ to the west. It is not compact. Spread one rug from $-1$ to $1$, one from $-2$ to $2$, one from $-3$ to $3$ and so on, and no finite number of them covers the road.

The inn was called the Inn at Infinity, and Bernard made one rule for it. *A rug that lies in the inn has to cover the whole road as well, except for some finite stretch.* That was all he needed. If somebody covers the road and the inn with open rugs, one of them lies in the inn. What it leaves bare lies in a finite stretch with both its ends, and for such a stretch finitely many rugs are enough. So the road together with the inn is compact.

Oliver and Alice tried it. They stood back to back at milestone $0$, and Oliver went west, and Alice went east. How they came to the end before supper is not known. But at supper time they opened the door of the inn, he from one side and she from the other, and each of them thought that the other must have turned round.

![Figure 1. One inn for both ends. The road and the inn together are a circle.](figs/01-en.svg)

::: {.verse}
**The Inn at Infinity**

| He took the road that leads due west,
|     She took the one due east,
| And both of them, as you have guessed,
|     Were hoping for a feast.
|
| One inn was standing at the end,
|     One lamp, one step, one door.
| "How odd," said each, "to meet a friend
|     I left an hour before."
:::

This is the **one-point compactification** of Chapter 5. It adds as little as possible. Before long the landlord thought that it was too little.

## The wall beside the road

A wall runs along the road, and every summer it is painted anew. A shade is a number from $0$ to $1$, where $0$ is black, $1$ is white and $\frac12$ is a middle grey. A *painting* gives each place of the road a shade, and nowhere the shade may jump. So a painting is a continuous function $u$ from the road to $[0,1]$.

In the first summer the wall was black in the far west and white in the far east. At the gate it was grey, at milestone $9$ it had the shade $0.95$, and at milestone $-9$ the shade $0.05$. The landlord wanted to have the same painting on the wall of his inn. Guests from the east asked for white, and guests from the west asked for black. Whatever he took, there was a jump. The painting could not go on into the inn.

![Figure 2. The first summer. The shade comes close to white in the east and to black in the west, so one inn cannot have a shade that fits both. (There is only one inn. It is drawn twice because both directions lead to it.)](figs/02-en.svg)

Bernard built a second inn, and now there was a West Inn, which was black, and an East Inn, which was white. This went well for one year. In the second summer the wall was painted in waves, white at each even milestone, black at each odd milestone, and grey between them, and so on without end. Which shade has the East Inn? The wall is white again and again as one goes east, and it is black again and again. Alice said that somebody should decide whether infinity is even or odd. The landlord did not know.

![Figure 3. The second summer. However far one goes to the east, white and black both come back.](figs/03-en.svg)

One can see how this goes on. For the first painting one needs two ends, for the waves one needs more, and next summer somebody has a new idea. Bernard wanted to add ends to the road once and for all, so that *every* painting goes on to them. But who knows what such ends look like?

## A list of shades

Professor Abel asked them to forget for a moment where the ends are. One should ask only which shades one sees there.

They began with the ordinary places. The place $x$ on the road gets an address with one door for each painting, for every painting that anybody could ever make. Behind the door of the painting $u$ stands the shade $u(x)$. Here are three of the doors, one for each of the two summers and one for a wall that is grey all along.

| Place | First summer | Waves | All grey |
|---:|---:|---:|---:|
| $0$ | $0.5$ | $1$ | $0.5$ |
| $1$ | $0.75$ | $0$ | $0.5$ |
| $2$ | about $0.833$ | $1$ | $0.5$ |
| $100$ | about $0.995$ | $1$ | $0.5$ |
| $101$ | about $0.995$ | $0$ | $0.5$ |

So the road has moved into a palace. There is a door for each painting, and behind each door hangs a string from $0$ to $1$. No corridor could hold so many doors, but Tychonoff's theorem does not mind, and the palace is compact. The road lies in it like a thread, and it has not been torn or glued anywhere, because there are enough paintings. For each place and each open stretch round it, there is a painting that is white at this place and black outside the stretch. (This is what Chapter 7 calls **completely regular**.)

The trick is in the next step. Add to the thread all addresses that it comes near to, which means that every district round the address contains a place of the road. In Chapter 1 this was called taking the closure. The result is called the **Stone-Čech compactification**, and for a space $X$ it is written $\beta X$. It is a closed part of a compact palace, and so it is compact.

## What a new end looks like

A new point is an address like all others, that is, a list with one shade for each painting. Not every list is admitted. Every district round it must contain a place of the road, and a district names only finitely many doors. So the test is this: *choose any finite number of paintings and any small error. Then somewhere on the road there has to be a place where the wall has nearly these shades, in all the chosen paintings at once.* Such a list describes something that the road really does, again and again or further and further out.

Try it with the three doors.

- *White, white, grey*, that is $(1,1,0.5)$. No place has exactly these shades, since the first summer never gets quite white. But at milestone $100$ all three are right up to $0.005$, and at $1000$ up to $0.0005$. This list is admitted. There are ends of the road that begin like that, and we call them even ends.
- *White, black, grey*, that is $(1,0,0.5)$. Go to $101$, to $1001$ and so on. There are odd ends too.
- *Grey, black, grey*, that is $(0.5,0,0.5)$. The first summer is a middle grey only near milestone $0$, and there the waves are white. No place on the road is like that, not even nearly. This list is no point of $\beta X$.

![Figure 4. Each column is an address, seen at three of its doors. The two columns on the right belong to new ends. No column of the road is exactly like them, but some come as near as one likes.](figs/04-en.svg)

The next picture shows the thread itself, though only at two doors. To the right it swings up and down between white and black for ever, and it gets closer and closer to the edge without touching it. To the left it does the same. The closure adds the two edges, from black to white.

![Figure 5. The road at two doors: across, the shade of the first summer, and upwards, the shade of the waves. The even ends in the east lie over one corner and the odd ends over another. Nothing of the road is near the cross.](figs/05-en.svg)

Not every end is even or odd. The wall is also grey again and again, and so there are ends of the road where the waves have the shade $0.3$. And with all the doors there are many more ends than the edges show, because the other doors tell them apart.

## Every painting goes on

Now ask for the shade of any painting $u$ at any new end. One need not think at all. The end is a list with a line for $u$, so read this line. Two addresses that nearly agree behind this door get nearly the same shade, and so there is no jump. That is why the painting goes on to all of $\beta X$.

It goes on in one way only. Suppose two people had continued the same painting in different ways, and at some new end they had different shades. Different shades can be parted by two open patches, and so the two people would still disagree at all places near this end. But near each new end there are places of the road, and there both have the old wall.

Not only shades go on. Let a clock with one hand hang at each place of the road, and let the hand never jump as one walks along. Where does it point at a new end? Two numbers from $0$ to $1$ describe the tip of the hand: how high it is, and how far to the right it is. Each of the two is a painting of the road, and so each goes on to the new end. There we read a height and a distance to the right. Do they belong to a point on the rim of the clock? They do, because at all places near the end the tip is on the rim, and the rim is closed. So the hand points there. In place of the rim one can take any compact Hausdorff space, and the secret below says how.

## Even ends and odd ends

For the question about even and odd one can take away the road and leave the milestones $1,2,3,\dots$ alone, each of them an open set by itself. Now nothing can jump, and every way to paint the milestones is allowed. It is enough to look at black and white. Such a painting names a set $A$ of milestones, the white ones. A new end has to be white or black in it. So it says yes or no to each set $A$.

Any few of these answers are true together at some milestone, since an end is something that the milestones come near to. No milestone is in $A$ and also outside $A$, and each is in one of the two. So exactly one of them gets a yes. A milestone that is in $A$ and in $B$ is in their common part, and a milestone in $A$ is in every wider set. These are the three rules of the voice from the speaking tube. The new end *is* such a voice. The points of $\beta\mathbb N$ are exactly the **ultrafilters** on $\mathbb N$. A milestone is a voice that speaks the plain truth about itself. The new ends are voices that say no to each single milestone, and so to each finite number of them. They are called **free**.

![Figure 6. The milestones and the new ends. The even milestones and the even ends together are one set that is open and closed, and the odd ones are the rest.](figs/06-en.svg)

So the landlord gets an answer, as long as he asks only about the milestones. The even numbers get a yes, or else the odd numbers do, and never both. *Each new end of the milestones is even or odd.* Infinity as a whole is neither, because there are ends of both kinds. In the same way each end has a remainder when one divides by $3$, and an even end that is divisible by $3$ is divisible by $6$, like every honest number.

This is also good for something. The sequence $-1,1,-1,1,\dots$ has no limit. But at each even end it has the value $1$ and at each odd end the value $-1$. Every bounded sequence gets a value at every new end in this way, and if it has an ordinary limit, then all the new ends give that limit.

How many ends are there? More than there are points on a line (the exact number is $2^{\mathfrak c}$, where $\mathfrak c$ counts the points of the line, but we do not prove it). But do not ask to see one. That they exist is paid for with the ultrafilter lemma, the second line of Bernard's bill, and without an axiom of this kind one cannot prove that there is even a single one. So no rule in this book will ever point to one.

## Where it stops

| | One inn | Two inns | $\beta\mathbb R$ |
|---|---|---|---|
| Points added to the road | one | two | more than the line has |
| What it is | a circle | a string with both its ends | all lists that the road comes near to |
| Paintings that go on | those that settle towards one and the same shade in the west and in the east | those that settle towards one shade in the west and towards one shade in the east | all |

![Figure 7. Three ways to end a road. Glue all the new ends in the west into one inn and all those in the east into another, and the third becomes the second. Glue the two inns together, and it becomes the first.](figs/07-en.svg)

Three warnings belong to it. A painting has shades from $0$ to $1$. The number on the milestone itself grows without bound, and it gets no value at any new end. Next, there have to be enough paintings. In the foggy room with its two armchairs each painting has the same shade on both chairs, so the two chairs get the same address, and the room is not found again in the palace. And if a space is compact already, and Hausdorff, then the thread is closed from the beginning and nothing new is added.

## The road so far

![Figure 8. From one inn to all the ends of the road.](figs/08-en.svg)

::: {.verse}
**A List of Nods**

| You cannot walk there, east or west,
|     Nor see it from the hill.
| But ask one painting, then the rest,
|     And it will answer still.
|
| And is it even, is it odd?
|     To one it will agree.
| A shake of head, or else a nod:
|     That's all an end can be.
:::

Bernard folded the road with all its ends and laid it on top of the palace, and the suitcase closed. Only the kitchen was not packed yet, for they still had to have supper. How much of a palace without an end can one try out on a kitchen table?

## The mathematical secret

> **Stone-Čech compactification.** Let $X$ be completely regular, and let $J$ be the set of all continuous maps $u:X\to[0,1]$. The map $e(x)=(u(x))_{u\in J}$ embeds $X$ in the compact space $[0,1]^J$, and $\beta X=\overline{e(X)}$.
>
> **Extension.** For each continuous map $f:X\to K$ to a compact Hausdorff space there is exactly one continuous map $\bar f:\beta X\to K$ with $\bar f(e(x))=f(x)$ for all $x$. Up to homeomorphism, $\beta X$ is the only compact Hausdorff space with this property that contains $X$ as a dense part.
>
> **The natural numbers.** $\beta\mathbb N$ is the space of all ultrafilters on $\mathbb N$. The sets $\hat A=\{\mathcal U:A\in\mathcal U\}$ are a basis of its topology, and each of them is open and closed.

To embed $X$ means to find it again without any change as a part of the other space. The line over $e(X)$ is the sign of the closure, and $\bar f$ is the continued map. The set $\hat A$ contains the milestones of $A$ and all new ends that say yes to $A$. A part of a space is dense if every nonempty open set contains a point of it. For a general $K$ one paints $K$ itself. Each painting $g$ of $K$ gives the painting of $X$ with the shade $g(f(x))$ at $x$. At an end all these shades make up an address in the palace of $K$, and $K$ is closed there, so the address is that of a point of $K$. We have not proved that $\beta\mathbb N$ has $2^{\mathfrak c}$ points.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One-point compactification | Two travellers who meet at one inn | Make a space compact with as little as possible |
| Stone-Čech compactification | Each place is the list of its shades in all paintings | Make a space compact so that no painting is lost |
| New end | A list that the road nearly shows, for any few paintings | Describe a point where nobody can go |
| Extension | Read the line of the painting | Continue every map to a compact Hausdorff space |
| $\beta\mathbb N$ | Ends that are even or odd | Give each bounded sequence a value at infinity |

## Think about it

1. A wall has the shade $1$ at the gate and gets darker and darker towards black on both sides. Can this painting go on into the one inn? With which shade?
2. A new end of the milestones says yes to *divisible by 4*. What does it say to *even*? And to *less than one million*?
3. The milestones $0,1,2,3,\dots$ are painted with the shades $1,\frac12,0,\frac12,1,\frac12,0,\frac12,\dots$ Which shades are possible at a new end?

::: {.answers}
**Answers.** 1. Yes, with the shade $0$. In both directions the wall comes as near to black as one likes, and one inn is enough.

2. To *even* it says yes, because this is a wider question. To *less than one million* it says no, because these are finitely many milestones.

3. Only $0$, $\frac12$ and $1$. The three sets of milestones with these shades are all there is, and the end says yes to exactly one of the three.
:::

## History notes

**The seminar that met in a flat.** Eduard Čech started a topology seminar in Brno in 1936, and within three years it produced 26 papers. One of them was his own paper "On bicompact spaces" of 1937. It investigates spaces that Tychonoff had introduced in 1930, and it introduced what is called the Stone-Čech compactification today. Then the war came, and the Czech universities were closed. The seminar went on in the flat of one of the students, Pospíšil, until he was arrested in 1941. The paper is older than the flat, but it comes from the same circle of people, and with it came the idea to give a space all its ends at once.

*Source: MacTutor History of Mathematics, "Eduard Čech".*

**The other name.** Marshall Stone was an American, and he came to the same thing from another side. He wanted to understand more deeply what lay below his results on spectral theory, and he studied Boolean algebras, in which one calculates with sets as Alice does with yes and no. MacTutor finds the theory of this compactification already in his two papers of 1934. His long paper about it appeared in 1937, in the same year as Čech's.

*Source: MacTutor History of Mathematics, "Marshall Harvey Stone"; M. H. Stone, "Applications of the theory of Boolean rings to general topology", Transactions of the American Mathematical Society 41 (1937), pages 375 to 481.*
