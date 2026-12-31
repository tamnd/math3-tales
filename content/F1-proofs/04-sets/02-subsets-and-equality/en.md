---
title: The Box inside the Box
form: 2
quote: "Certainly I rattle. You would rattle too, if you were in a place and not on its list."
by: "A button of a blue jacket"
---

Since breakfast Oliver's jacket had been held shut by one button and good manners. The second button had jumped off and had not come back. So when something small rattled in the chest beside the door, he had an idea who it might be.

Quonna took out the list of the chest. A clock, a lamp, a small tin: three things, and no button. Then she did what clause 1 allows. She asked the chest whether the button was in it, and the chest said no.

Oliver laid his ear on the lid, and Quonna shook the chest. Tick, tick, tick. Something in there said yes.

Neither of them was lying. How can that be?

## Two ways to pack a button

They opened the lid. There lay the clock, there lay the lamp, and there lay the tin. Alice opened the tin, and in it were the button and a needle, which had perhaps been looking for the same jacket.

Now it was plain what had happened. The button is in the tin, and the tin is in the chest. When people talk, "in" goes through every lid. So the button is in the tin, in the chest, in the house and in the kingdom, all at the same time. The sign $\in$ from 4.1 does not go through a lid. It asks for the things of *this* box, and the shut tin is one thing. If we call the tin $T$ and the chest $C$, then

$$
\begin{gathered}
T=\{\text{button},\ \text{needle}\}\qquad C=\{\text{clock},\ \text{lamp},\ T\}\\
\text{button}\in T,\qquad T\in C,\qquad\text{button}\notin C
\end{gathered}
$$

![Figure 1. The button is in the tin, and the tin is in the chest. The list of the chest names three things.](figs/01-en.svg)

Quonna offered a second way to pack, for customers who like to see their buttons. She emptied the tin into the chest and took the tin away. In the chest there were now four things: clock, lamp, button and needle. Alice called this chest $D$.

![Figure 2. On the left the tin is one thing in the chest. On the right its things lie in the chest, and the tin is gone.](figs/02-en.svg)

In both cases one might say: "The things of the tin are in the chest." But the answers to the exact questions are the opposite of each other:

| The question | $C$, with the shut tin | $D$, with the tin emptied out |
|---|---|---|
| Is the button in the chest? | No | Yes |
| Is the tin in the chest, as one thing? | Yes | No |
| Is each thing of the tin a thing of the chest? | No | Yes |

The last question is the new one. It asks about all things of a box at once: can the whole contents of the one box be found in the other? If so, the first set is a **subset** of the second, or a part of it, and one writes $T\subseteq D$. With the shut tin this fails, and one writes $T\not\subseteq C$: the button is in $T$, but it is not one of the three things of $C$.

So on the left of $\in$ stands a thing, and on the left of $\subseteq$ stands a box whose things are looked for one by one. Can both be true at once? Yes, if one packs a thing twice, once loose and once in a small box. The set $\{1,\{1\}\}$ has two elements, the number $1$ and the small box $\{1\}$. So $\{1\}$ is an element. It is also a subset, for its only thing is the number $1$, and this lies there loose as well.

![Figure 3. The large box holds a loose 1 and a small box with a 1 in it. The small box is one of its elements. It is also a subset, because of the loose 1.](figs/03-en.svg)

::: {.verse}
**The Button Explains**

| I'm in the tin. The tin is in
|     The chest beside the door.
| You ask the chest: clock, lamp and tin,
|     Three things and nothing more.
|
| But lift the lid and pour me out
|     And take the tin away:
| The clock may tick, the lamp may pout,
|     The answer's yes today.
:::

## How to be sure of a part

With a tin and two things one can look. But on the shelf in the corridor stood a box $S$ with all multiples of $6$, and beside it a box $E$ with all even numbers. Is $S$ a part of $E$?

Oliver took out $6$, $12$, $-18$ and $600$. All of them were even. He was about to write "yes" when he saw how many were still in the box, and it did not look as if he had taken any out.

Four numbers are not all numbers, and tomorrow's number may be odd. So Alice did something else. She shut her eyes and took *any* number $n$ out of $S$. She did not know which one it was. She knew one thing about it, because it came from this box: it is $6$ times some integer $k$. That is enough, for then

$$n=6k=2\cdot(3k)$$

and a number that is twice an integer is even. She had used nothing that belongs only to her number. Whoever takes out another one can say the same words over it. So $S\subseteq E$, and this is a proof for the whole box.

![Figure 4. The multiples of 6 among the even numbers from -12 to 24. The picture shows seven of them. The reason with 6k holds for all, also for those below 0.](figs/04-en.svg)

In the other direction, one thing is enough to spoil it. $4$ is in $E$, but it is not in $S$, because it lies between $0$ and $6$, and no multiple of $6$ lies there. So $E\not\subseteq S$. A part that is not the whole box is called a **proper subset**: $S\subsetneq E$.

| What one claims | How one shows it | How one refutes it |
|---|---|---|
| $A\subseteq B$ | Take any thing of $A$ and give the reason why it is in $B$ | Bring one thing that is in $A$ and not in $B$ |
| $A=B$ | Show $A\subseteq B$, and also $B\subseteq A$ | Bring one thing that is in only one of the two |

The number boxes of 4.1 also lie one in the other as parts, and in each step there is a new number that shows that something was added:

$$\mathbb N\subsetneq\mathbb Z\subsetneq\mathbb Q\subsetneq\mathbb R$$

![Figure 5. Each box is a part of the next one. The number outside each ring shows that the next box is larger.](figs/05-en.svg)

A part of a part is again a part. If $A\subseteq B$ and $B\subseteq C$, then $A\subseteq C$: a thing of $A$ is in $B$, and as a thing of $B$ it is in $C$. With $\in$ this is not so, and the button is the witness. It is in the tin, and the tin is in the chest $C$, and still it is not one of the things of $C$.

## What can one take out of an empty box?

Quonna put the flat grey box from the cupboard beside the chest and wrote: "Part of the chest". Oliver protested. There was nothing in it, so it could not be a part of anything.

"Then show that I am wrong," said Quonna. For this he had to bring one thing that was in the grey box and not in the chest. Oliver put in his hand up to the wrist. (The box was not deeper than that.) He felt in all four corners, and he brought out his hand.

There is nothing to bring. The sentence "each thing of the grey box is in the chest" is a sentence about no things. It would be false only if some thing of the grey box were missing in the chest, and there is no such thing. So it is true, for this chest and for any other:

$$\varnothing\subseteq A\qquad\text{for every set }A$$

But $\varnothing\in A$ is true only if somebody has put an empty box into $A$. In the chest there was none.

![Figure 6. To refute the claim, Oliver must bring a thing out of the grey box. His hand is empty.](figs/06-en.svg)

## There and back

When are two boxes the same set? When each thing of the one is in the other, *and* the other way round. This is two jobs. Oliver had written a new list for the chest $D$: clock, lamp, button. He checked it line by line, each of the three was in the chest, and he said that it fitted. That was the first job. For the second one Quonna held up the needle and looked at him through its eye.

With numbers the second job is forgotten just as easily. Take the set $L=\{x\in\mathbb R\mid x^2<4\}$ and the interval $(-3,3)$. If $x^2$ is less than $4$, it is also less than $9$, so $x$ is between $-3$ and $3$. That is right, but it shows only $L\subseteq(-3,3)$. On the way back $2.5$ gets lost. It lies in the interval, and its square is $6.25$.

![Figure 7. The set L is only a part of the interval from -3 to 3. The number 2.5 shows it.](figs/07-en.svg)

The right interval is $(-2,2)$, and now both ways work. If $x$ lies between $-2$ and $2$, then it is less than $2$ away from $0$, and its square is less than $4$. So $(-2,2)\subseteq L$. For the other direction it is easier to ask about a number that does *not* lie there. It is at least $2$ away from $0$, so its square is at least $4$, and it is not in $L$. So each number of $L$ must lie between $-2$ and $2$, and $L=(-2,2)$.

And one more thing comes out of this. In the attic they found a second flat box, which was just as empty as the first. Is there more than one empty set? The first is a part of the second, because the empty set is a part of every set. The second is a part of the first for the same reason. So they are equal, and Quonna put one line on the bill for both.

## The road so far

![Figure 8. Two questions about boxes, and what follows from the second one.](figs/08-en.svg)

::: {.verse}
**How to Be Sure**

| Take a thing, whichever comes,
|     Never mind its name.
| Show it in the other box:
|     All will go the same.
|
| Want to show it isn't so?
|     Look about for one
| That the other box has not.
|     Find it, and you're done.
|
| Look into the flat grey box:
|     Nothing there at all.
| So it is a part of each,
|     Be it large or small.
|
| Show it there and show it back.
|     Both ways must be tried.
| Then the lids may differ, but
|     It's one set inside.
:::

With the needle Quonna sewed the button on again, and Oliver could let go of his jacket. In the hall two rope rings already lay on the floor. The one was for the silver, the other for the things that belong to tea. The hall was tidy except for a silver teapot, which was being carried from the one ring to the other and back again. Where does a thing stand that belongs in two places?

## The mathematical secret

> **Subset:** $A\subseteq B$ means: for each $x$, if $x\in A$ then $x\in B$. If also $A\ne B$, then $A$ is a proper subset, $A\subsetneq B$.
>
> **Always true:** $\varnothing\subseteq A$ and $A\subseteq A$. From $A\subseteq B$ and $B\subseteq C$ follows $A\subseteq C$.
>
> **Equality:** $A=B$ exactly when $A\subseteq B$ and $B\subseteq A$. So there is only one empty set.

The sign $\subseteq$ looks like $\le$ with a round nose, and the line below it has the same job: the two sets may also be equal. In $\subsetneq$ this line is crossed out. A proof of $A\subseteq B$ begins with "Let $x$ be any element of $A$" and ends with "so $x$ is in $B$". What stands between is the reason, and it may use nothing about $x$ except that it is in $A$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\text{button}\notin C$ | The tin is shut | The sign $\in$ does not go through a lid |
| $T\subseteq D$ | The tin is emptied out into the chest | A box as a part of a box |
| Take any $x$ of $A$ | Alice with her eyes shut | Proving that $A\subseteq B$ |
| $\varnothing\subseteq A$ | Oliver's empty hand | The empty set is a part of every set |
| $A=B$ | There and back | Two proofs, one for each direction |

## Think about it

1. Let $B=\{1,\{2\}\}$. Which of these are true: $\varnothing\subseteq B$, $\varnothing\in B$, $\{2\}\in B$, $\{2\}\subseteq B$?
2. Show that each multiple of $4$ is even, and that the set of the multiples of $4$ is a proper subset of the set of the even numbers.
3. Somebody wants to show $A=B$. He shows that every thing that is not in $A$ is not in $B$ either. Is he finished?

::: {.answers}
**Answers.** 1. The first and the third. $\varnothing$ is a part of every set, but nobody has put it into $B$. The box $\{2\}$ is an element of $B$. It is not a part of $B$, because the number $2$ does not lie loose in $B$. 2. Take any multiple of $4$. It is $4k=2\cdot(2k)$, so it is even. The number $2$ is even, but it is not a multiple of $4$. 3. No. He has shown that whatever is in $B$ must be in $A$, that is, $B\subseteq A$. The way from $A$ to $B$ is missing.
:::

## History notes

**A letter from Norway.** The sign $\varnothing$ was first printed in 1939, in the book of a group of French mathematicians who signed together as Nicolas Bourbaki. André Weil, one of the group, tells in his memoirs that he was responsible for it. The symbol came, he writes, "from the Norwegian alphabet", which only he among them knew. Years later his daughter Nicolette learned the sign at school, and he told her that he was the one who had brought it in.

*Source: Earliest Uses of Symbols of Set Theory and Logic, MacTutor, University of St Andrews, which quotes A. Weil, The Apprenticeship of a Mathematician, 1992.*
