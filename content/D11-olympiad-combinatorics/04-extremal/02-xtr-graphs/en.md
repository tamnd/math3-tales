---
title: A Way through the Rigging
form: 2
quote: "A shirt that has once been to sea will not dry on land. It only waits."
by: "The sailor, about his washing"
---

The sailor has never had the ship that he wishes for, so he keeps a drawing of it on the floor of the hall. It is done in white chalk and covers most of the boards, and since nobody may step on it, visitors reach their tea along the wall.

It is a ship for washing. It has ten masts and twenty ropes, and all the ropes are washing lines. Two of the masts are great ones, $A$ and $B$. The eight small masts stand in pairs: $C$ and $D$, $E$ and $F$, $G$ and $H$, $I$ and $J$. One rope joins the two masts of each pair, which makes four ropes. And from each small mast one rope runs to $A$ and one to $B$, which makes sixteen more.

![Figure 1. The ship of ten masts, seen from above. The lines are the twenty ropes.](figs/01-en.svg)

The sailor means to go along the ropes from mast to mast with a basket of wet shirts, and to come back at the end to the mast from which he started. In between he must not pass any mast twice, because the shirts there are still dripping. Let us call such a round trip a **ring**. Three masts are not enough for his washing, so the ring must have at least four.

And it must be so on each ship that he will ever draw, for he makes a new drawing every winter. He keeps to three rules only. A rope joins two different masts. There are never two ropes between the same two masts. And at each mast at least three ropes end. Does every such drawing have a ring over at least four masts?

If you want to try it before you read on, put six dots or more on a sheet of paper and give each of them at least three lines. Then look for a ring. After that, try to make a drawing that has none.

Points with lines between some of them are called a **graph**. The masts are its **vertices**, the ropes are its **edges**, and the number of ropes at a mast is the **degree** of this mast.

## Oliver comes home too early

Oliver was allowed on the drawing in his socks. He started at $A$, went to $C$ and from there to $D$. One of the three ropes at $D$ leads back to $A$, and he took it at once. If you pass a rope that leads home, he said, you may never find another. That was a ring over three masts. He tried from other places, and it went the same way each time.

| Where he went | The rope that took him home | Masts in the ring |
|---|---|---:|
| $A$, $C$, $D$ | from $D$ to $A$ | 3 |
| $E$, $F$, $B$ | from $B$ to $E$ | 3 |
| $I$, $J$, $A$ | from $A$ to $I$ | 3 |

![Figure 2. Oliver's three round trips. Each of them has only three masts.](figs/02-en.svg)

So he believed that this ship has no larger ring. But Alice had meanwhile seen the round trip $A$, $C$, $B$, $E$ and home to $A$. It has four masts, so this ship is in order. Next winter there will be another ship, and a ring that we happen to see on this floor says nothing about that one. We need to know where to look on each ship, also on those that are not yet drawn.

When Oliver stood at $D$, there was still a rope to $B$, and he had not been at $B$. He went home while he could still go on. So let him go on as long as he can reach a new mast, and think of home only when there is none left.

## The longest way

Go along ropes from mast to mast and use no mast twice. Let us call this a **way**. Books say **path** for it, and for a ring they say **cycle**. At the round table Alice had asked the child with the most sweets. Now she asked for a longest way, one with as many masts as possible.

Is there such a way? No mast is used twice, so a way has at most ten masts. Hence there are only finitely many ways, and among finitely many numbers there is a largest one. We need not know a longest way in order to know that it exists.

On this ship we can even name one: $C$, $D$, $A$, $E$, $F$, $B$, $G$, $H$. It has eight masts, and more are not possible. From one pair of small masts to another pair you can come only through $A$ or through $B$, and you can use each of these only once. So you change the pair at most twice, and you visit at most three pairs. That gives at most $3\cdot2+2=8$ masts.

Now look at the last mast, $H$. Three ropes end there. Where do they go?

![Figure 3. The longest way, pulled straight. The three ropes of its last mast all go back to the way.](figs/03-en.svg)

They go to $G$, to $B$ and to $A$, and all three lie on the way already. This is not an accident. Suppose that a rope of the last mast led to a mast that is not on the way. Then you could go along this rope, and the way would be one mast longer. But no way is longer than this one. So the last mast of a longest way, on any ship, has only ropes that go back.

![Figure 4. A rope from the last mast to a new one would make the way longer. So a longest way has no such rope.](figs/04-en.svg)

## Counting back

The rest is counting, from the last mast backwards. One step back there is one mast. Two steps back there is one mast. But three ropes lead back, and they go to three different masts, because no two ropes join the same two masts. Two of them may end within the last two steps. The third one must go back at least three steps.

![Figure 5. Within two steps there are only two places. The third rope must go farther back.](figs/05-en.svg)

Take the rope that goes back farthest and start at the mast where it ends. Follow the way from there to the last mast. These are at least three steps, so at least four masts. Then the rope takes you home, and the ring is closed. On the sailor's ship the farthest rope goes five steps back, from $H$ to $A$, and the ring is $A$, $E$, $F$, $B$, $G$, $H$, with six masts.

![Figure 6. The ring that the last mast has found. The masts C and D were on the way, but they are not in the ring. I and J were not on the way at all.](figs/06-en.svg)

We used only the three rules, and that there are finitely many masts. So each ship that the sailor can draw has a ring over at least four masts. The same count works with other numbers of ropes.

| Ropes at each mast, at least | The farthest rope goes back at least | The ring has at least |
|---:|---:|---:|
| 2 | 2 steps | 3 masts |
| 3 | 3 steps | 4 masts |
| 4 | 4 steps | 5 masts |
| $d$ | $d$ steps | $d+1$ masts |

Can we promise five masts on a ship with three ropes at each mast? No, and one small ship shows it. Draw four masts and join each one with each other one. Three ropes end at each mast, and no ring has more than four masts, because there are no more. In the same way, $d+1$ masts that are all joined show that the last line of the table cannot be made better.

![Figure 7. Four masts, each joined with each. All the rules are kept, and no ring can have more than four masts.](figs/07-en.svg)

## The use of being stuck

Oliver went over the drawing once more and did not look for a longest way. He only went on to new masts as long as he could: $A$, $C$, $B$, $D$. There he stood on one leg and said that he was stuck. All three ropes of $D$ led to masts at which he had been. The sailor shook his hand.

This was enough. The proof never asks how long the way is. It asks only that the way cannot go on at its end. A walk to new masts must come to such an end, at the latest when all masts are used. So we know that a ring exists, and we have a recipe as well: go on to new masts until you are stuck, and then take the rope that goes back farthest. From $D$ this is the rope to $A$, three steps back, and the ring is $A$, $C$, $B$, $D$.

::: {.verse}
**Advice from the Last Mast**

| I went by rope from mast to mast,
|     And each was new to me,
| Until I came to one at last
|     With nothing new to see.
|
| Three ropes were tied there, and they led
|     To masts along my way.
| "Then I am stuck for good," I said,
|     "And here I'll have to stay."
|
| The first may end one step behind,
|     The second one step more.
| The third goes three at least to find
|     Its mast, and that makes four.
:::

Why did Alice not ask for the longest ring straight away? At the beginning nobody knew that there was any ring at all. A way is always there, for a single mast is one already.

## The net that goes on for ever

Where did we need that there are finitely many masts? Imagine a ship that never ends. From a mast in the middle run three ropes to three new masts. From each of these run two more ropes to new masts, and from each of those two more, and so on without end. Each rope leads one step farther out, and no rope joins two masts that are equally far from the middle. At each mast three ropes end, just as the rules ask for. After one step outward there are $4$ masts, after two steps $10$, then $22$, then $46$.

![Figure 8. The net that only grows outward. Each mast has three ropes, and only one of them leads inward.](figs/08-en.svg)

On this ship there is no ring. Suppose there were one, and look at a mast of it that lies farthest outward. The ring enters this mast by one rope and leaves it by another. Neither leads farther out, so both lead inward. But each mast has only one rope that leads inward, and the one in the middle has none. So the claim is false here, and the proof fails at the first step: you can walk outward for ever without being stuck, and a longest way does not exist.

## The road so far

![Figure 9. The way to the ring, in four steps.](figs/09-en.svg)

You recognise such a puzzle when you can build something piece by piece, such as a way, out of finitely many parts. Then take one that cannot be made longer and look at its end. Everything that is joined to the last piece must be in it already, since otherwise you could go on.

Behind the mast Oliver was looking for his shoes, and he found a barrel. It was full of sponges in cold water, and a notice on it asked five people to stand about the hall and to throw all at the same moment, each at the person nearest to him. He came back without the shoes, for he wanted to know one thing first. Must somebody stay dry?

## The mathematical secret

> **A ring from a longest way.** In a finite graph let each vertex have degree at least $d$, with $d\ge2$. Then there is a cycle with at least $d+1$ vertices.
>
> **Why.** Take a longest path. All neighbours of its last vertex lie on the path, since otherwise it could go on. There are at least $d$ of them, at different places, so one lies at least $d$ steps back. From this one along the path to the end, and then home by one edge:
>
> $$\text{at least } d+1 \text{ vertices}.$$
>
> **We cannot promise more.** If $d+1$ vertices are all joined with each other, each has degree $d$, and no cycle can have more than $d+1$ vertices.

How to read the signs: $d$ is the number of ropes that end at each mast at least. The neighbours of a vertex are the vertices at the other end of its edges. It is enough that the path cannot go on at its end. It need not be the longest of all. In the ring for $d=2$ there are at least $3$ masts, and for $d=1$ there may be no ring at all, as two masts with one rope show.

## Alice's notebook

| What I want | What I take at its extreme | Take care |
|---|---|---|
| A ring | A longest way, and I look at its last mast | The masts must be finitely many |
| A ring that I can find myself | A way that is stuck | Go only to new masts, and come home by the farthest rope |
| Many ropes between red and blue (exercise 4) | The painting with the most of them | Painting one mast over cannot make it better |
| To know that there is a ring at all | Not the longest ring, for perhaps there is none | A way is always there, a ring is not |
| To show that nobody can promise five masts | Four masts that are all joined | A promise must hold for all ships, so one ship is enough against it |

## Think about it

1. A drawing has finitely many masts and at least one rope, and there is no ring in it. Show that some mast has exactly one rope.
2. On a ship at least two ropes end at each mast. What can you promise about its rings? And can you draw such a ship on which no ring has more than three masts, although the ship has six masts?
3. Call two masts neighbours if a rope joins them. On a ship there is at least one rope, and no mast has two neighbours with the same number of ropes. Show that some mast has exactly one rope. Ask first for a mast with the most ropes.
4. Each mast of a ship is painted red or blue, and the painting has as many ropes between red and blue as possible. Show that at each mast at least half of the ropes lead to the other colour.

::: {.answers}
**Answers.** 1. Take a longest way. It has at least two masts, because there is a rope. All ropes of its last mast go back to the way. If there were two of them, the farther one would close a ring. So there is only one. 2. A ring over at least three masts, by the table. For six masts draw two separate rings of three masts each. Two ropes end at each mast, and there is no other ring. 3. Let $A$ have the most ropes, say five. Its five neighbours have at least one rope each, and at most five, since nobody has more than $A$. They have five different numbers out of $1$, $2$, $3$, $4$, $5$, so all of these occur, and also the $1$. With another number in place of five the reason is the same. 4. There are finitely many paintings, so a best one exists. Suppose that at some mast more than half of the ropes lead to its own colour. Paint this mast over. Then at this mast more ropes join red and blue than before, and nothing changes elsewhere. So the new painting would be better than the best one, and this cannot be.
:::

## History notes

**Half of all the masts.** In 1952 G. Dirac published a paper with the title "Some Theorems on Abstract Graphs" in the Proceedings of the London Mathematical Society. The theorem that bears his name speaks of graphs without double edges, with at least three vertices. If each vertex is joined to at least half as many vertices as there are in the whole graph, then there is a cycle through all vertices. With ten masts this needs five ropes at each. The sailor's small masts have only three, and a ring through all ten is not possible there, since even the longest way has eight masts. Here too the promise depends on the mast with the fewest ropes.

*Source: Eric W. Weisstein, MathWorld, "Dirac's Theorem", opened on 1 January 2027.*
