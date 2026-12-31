---
title: What Is Left in the House
form: 2
quote: "I have never been so full of room."
by: "The house, on Saturday"
---

The gentleman with the three hats had left on Friday with the flat grey box under his arm. The porter had tied a ribbon round it. The three hats lay on the bottom step.

There were also some string, a few cups and a lot of floor. The van was not to come before evening, and Quonna had nothing more to pack, so she stood on her contract and looked unhappy. "Then we can use what is here," said Alice. She meant three experiments, seven puzzles, and one page on which the whole chapter has room.

![Figure 1. Saturday morning. Everything else is in boxes.](figs/01-en.svg)

## The laboratory

### First experiment: four rings of string

You need four loops of string, a table and a handful of beans. A glass and a cup for drawing circles will do too.

In 4.3 three rings cut the floor into eight places, because each thing answers three times with yes or no. With four rings there should be $2\cdot2\cdot2\cdot2=16$ places. Lay the rings down so that they are round, and put a bean in each place that you find. The floor outside counts as a place. How many beans do you need?

Oliver used fourteen, moved a ring, and used thirteen. Then again fourteen. He was sure that he had only been unlucky.

![Figure 2. On the left four round rings with 14 places. On the right four long rings with all 16.](figs/02-en.svg)

It was not bad luck. Two round rings of different size or place cross at two points at most. So the fourth ring meets the other three at six points at most, and these points cut it into at most six pieces. Each piece divides one old place into two. Eight old places and six new ones are fourteen.

| Rings | Places that are needed | Most places with round rings |
|---|---|---|
| $1$ | $2$ | $2$ |
| $2$ | $4$ | $2+2=4$ |
| $3$ | $8$ | $4+4=8$ |
| $4$ | $16$ | $8+6=14$ |
| $5$ | $32$ | $14+8=22$ |

But nobody has said that a ring must be round. Pull your loops long, as on the right in the picture. Two long rings can cross at four points, and then all sixteen places are there. The sets were never to blame, only the drawing. A picture with four round rings leaves out two cases without telling you. On the left there is no place for a thing that is in rings 1 and 3 and in no other.

### Second experiment: one hat at a time

The three hats have eight boxes, from $\varnothing$ to $\{1,2,3\}$. Begin with a bare head. At each step put on one hat or take off one hat. Can you pass through all eight states, each just once, and be bare-headed again with the last step? Three coins do as well as hats: heads means that the hat is on.

::: {.play #hat-walk}
![Figure 3. The eight states at the corners of a cube. A step goes along an edge.](figs/03-en.svg)

On paper: draw the cube, start at $\varnothing$, and go along the edges without coming to a corner twice.
:::

Here is one solution. Read it with a finger on the cube:

$$
\begin{gathered}
\varnothing,\ \{1\},\ \{1,2\},\ \{2\},\\
\{2,3\},\ \{1,2,3\},\ \{1,3\},\ \{3\}
\end{gathered}
$$

From $\{3\}$ one step leads back to $\varnothing$. There is a plan in it. The first four are the walk for two hats. Then the nightcap is put on, and the same walk goes backwards. So a walk for three hats gives one for four, and so on for each number of hats.

![Figure 4. The walk through the eight boxes. Between two neighbours one hat changes.](figs/04-en.svg)

Now a harder question. Can the walk begin with a bare head, meet all eight states, and end with *exactly two* hats? Oliver tried for a quarter of an hour. Alice counted steps. Eight states need seven steps. Each step changes the number of hats by one, so it changes even to odd and odd to even. One begins with $0$, which is even. After seven steps the number is odd, and two is not. No walk does it, not even a clever one.

### Third experiment: the list outside

Take three lists and choose freely which of them names which. Then make the new list by turning the slanting row round, as in 4.7. Try to choose so that the new list is one of the old ones. On a screen, a tap on a place in the table puts a dot there or takes it away.

::: {.play #own-name}
![Figure 5. Four lists and the new one. It differs from each list in the place on the slanting row.](figs/05-en.svg)

On paper: draw a table with a row and a column for each list, and put dots where you like. The new row has a dot exactly where the slanting row has none.
:::

In the picture there are four lists.

| List | It names | Does it name itself? | On the new list? |
|---|---|---|---|
| A | B | no | yes |
| B | A, B | yes | no |
| C | A, C, D | yes | no |
| D | nothing | no | yes |

The new list names A and D. None of the four does that. You will not succeed with other dots either, for the reason in 4.7: the new list differs from the first in the first place, from the second in the second, and so on to the last.

It was to be expected that *some* list is missing. For four names there are $2^4=16$ possible lists, as with four hats, and only four are in the folder. The slanting row does more. It tells you one that is missing, and you need to look at only four of the sixteen places in the table.

Can one repair this and put the new list into the folder? Yes. Then the folder has five lists, the table has a fifth row and a fifth column, and there is again a new list that is not in it. In the play a button does that for you.

## Puzzles

1. Let $A=\{1,\{1\},\{2\}\}$. Which of these are true: $1\in A$, $\{1\}\in A$, $\{1\}\subseteq A$, $2\in A$, $\{\{2\}\}\subseteq A$, $\{2\}\subseteq A$?
2. Oliver wants to prove: if $A\cup C=B\cup C$, then $A=B$. He writes: *(a) Take $x\in A$. (b) Then $x\in A\cup C$. (c) So $x\in B\cup C$. (d) So $x\in B$.* Which line is wrong? Give an example against it. What if one also knows $A\cap C=B\cap C$?
3. Is $\mathcal P(A)\cap\mathcal P(B)=\mathcal P(A\cap B)$ for all sets? Is the same true with $\cup$?
4. For $n=1,2,3,\ldots$ let $M_n$ be the set of all natural numbers that are multiples of $n$. Find the union and the intersection of all $M_n$.
5. Of thirty guests, eighteen came with an umbrella and fifteen came in boots. What is the smallest number of guests who had both? What is the largest?
6. When is $A\times B=B\times A$?
7. A library has a catalogue of all books in the library that do not mention themselves. The catalogue is a book too. May it stand in the library? And what about a catalogue of all books in the library that *do* mention themselves?

::: {.answers}
**Answers.** 1. The first, the second, the third and the fifth. The number $1$ and the box $\{1\}$ both lie in $A$, so $\{1\}$ is an element and also a part. The number $2$ does not lie loose in $A$, so the fourth and the sixth are false. 2. Line (d). $x$ can come from $C$ alone. Example: $A=\{1\}$, $B=\varnothing$, $C=\{1\}$. With the second equation it is true. If $x\in A$ is also in $C$, then $x\in A\cap C=B\cap C$, so $x\in B$. If it is not in $C$, line (d) is right. The way from $B$ to $A$ is the same. 3. The first is true: a set is a part of $A$ and a part of $B$ exactly when each of its things is in both. With $\cup$ it is not true for all sets. For $A=\{1\}$ and $B=\{2\}$, the set $\{1,2\}$ is a part of $A\cup B$, but it is not a part of $A$ and not a part of $B$. 4. The union is $\mathbb N$, for $M_1$ is already all of it. The intersection is $\{0\}$: zero is a multiple of each $n$, and a number $x>0$ is not a multiple of $x+1$. 5. $18+15=33$, and there are only thirty guests, so at least three were counted twice. At most fifteen had both, since there were only fifteen pairs of boots. 6. When $A=B$, or when one of the two is empty. If neither is empty, take $a\in A$ and $b\in B$. Then $(a,b)\in B\times A$, so $a\in B$ and $b\in A$. This holds for all $a$ and $b$, so $A=B$. 7. The first may not, or it would be the list of 4.7 again. If it stands in the house next door, all is well. The second may. If it mentions itself, that is right, and if it does not, that is right too. The description does not decide it.
:::

## The notebook of the chapter

| Tale | The question | The answer | Be careful |
|---|---|---|---|
| 4.1 | What does a box know? | Only whether a thing is in it | Twice on the list is once in the box |
| 4.2 | Is the button in the chest? | $\in$ asks for a thing, $\subseteq$ for a part | Two sets are equal only if both directions hold |
| 4.3 | What does one do with two boxes? | Together, common, without | "All that is not in it" needs a universal set |
| 4.4 | Why do the laws hold? | Each one is a law of logic about one thing | "Not" turns "or" into "and" |
| 4.5 | And with infinitely many? | At least one, or each one | Each finite number of boxes can have something in common, and all together nothing |
| 4.6 | How many parts are there? | $2^n$, and the empty one counts | $\{2,3\}$ forgets the order, $(2,3)$ keeps it |
| 4.7 | Does each description make a set? | No, but it may pick from a set that is there | No set holds everything |

![Figure 6. What lies on what in this chapter.](figs/06-en.svg)

::: {.verse}
**What the Boxes Said**

| A box forgets who came in first
|     And who was written twice.
| It answers only yes or no
|     And gives you no advice.
|
| The button lay inside the tin,
|     The tin inside the chest,
| And yet no button had a line
|     On paper with the rest.
|
| No box along the shelf was bare,
|     Yet nothing lay in all.
| One nail was there for every box
|     When they took in the wall.
|
| Three hats can travel in eight ways,
|     And one way is with none.
| One list was never written down:
|     It could not have been done.
:::

## The next door

At six the van came. Two boxes were to travel in front beside the driver, because the opera needed them the same evening. In the first were coats. In the second were numbered tickets. Quonna had checked both, and both lists were right.

"And which ticket belongs to which coat?" asked the driver.

Quonna read list one. Quonna read list two. On neither did it say a word about that, and she took a pencil from behind each ear. Two boxes are packed. How does one say what in the one belongs to what in the other?
