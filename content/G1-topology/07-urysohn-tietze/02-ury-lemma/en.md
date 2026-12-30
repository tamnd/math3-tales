---
title: Room for One More Outline
form: 2
quote: "I know exactly how far it is. Nobody has asked me."
by: "The ruler, through the keyhole of a locked drawer"
---

Oliver tried the drawer first. It was locked, and the key to it was in the waistcoat of Professor Abel, who was drinking his tea by the window and seemed to have forgotten both. On the table lay a new map. It showed a black island in the middle of a sea, and white land all round the sea. Beside it Victor had put a pile of clear sheets, the thin kind that he used for trying things out. The professor made one rule. About two shapes on the map one may say that the first lies inside the second. Nobody may say how far apart they are.

How can one paint all the greys from black to white, if nobody knows how far it is?

## The first sheet

Yesterday the greys had come from distances. At the end Victor had drawn outlines round the places darker than $\frac14$, darker than $\frac12$ and darker than $\frac34$, and the outlines alone were enough to read the picture. Today he wanted to begin with them. He laid a clear sheet on the map and drew, with a free hand, one line round the black island. It touched neither the black shore nor the white one. "That's the half," he said, and wrote $\frac12$ on it.

Half of what? Of nothing that can be measured. It was the first line between black and white, and the number says only that.

Two words from yesterday are needed. A set is **open** if around each of its places there is some room that still belongs to it. A set is **closed** if it contains all places to which it comes arbitrarily near. The places inside Victor's line, without the line itself, are an open set, and we call it $U_{1/2}$. The set together with its line is its **closure**, and one writes $\overline{U_{1/2}}$. The black island is closed, and so is the white land. The whole map without the white land is open. These are all the places that come before white, and white has the number $1$, so Victor called this set $U_1$.

![Figure 1. The first sheet on the new map. A solid edge belongs to its set, and a dashed edge does not.](figs/01-en.svg)

So the black island lies in $U_{1/2}$, and $U_{1/2}$ with its line lies in $U_1$. There is some room on both sides of the line. How much room, nobody may ask.

## Where the room comes from

Victor drew the line because he saw a sea. Alice asked what he would do in a world that nobody can look at. There the room must be promised, and the promise has a name. A space is **normal** if each single point is a closed set, and if any two closed sets without a common point lie in two open sets without a common point. The paper of a map is normal, and so is each space with a distance. But one can say the promise without a distance.

It gives exactly the step that Victor needs. Let $F$ be a closed set inside an open set $W$. Each place of $W$ has some room inside $W$, so the places outside $W$ come arbitrarily near to none of them. That means: everything outside $W$ is closed. It also has no point in common with $F$. So there is an open set $V$ around $F$ and an open set $O$ around everything outside $W$, and $V$ and $O$ have no common point. Can $V$ with its edge reach a place outside $W$? No, for such a place lies in $O$, and there it has some room without any point of $V$. So

$$F\subseteq V\subseteq\overline V\subseteq W.$$

The sign $\subseteq$ means that the left set lies in the right one. In words: between a closed set and an open set round it there is always room for one more outline, with its edge. (If $F$ is open as well as closed, the new outline may be $F$ again. But such a set has no edge at all.)

![Figure 2. The step. The closed set F lies in the open set W, and the new outline V fits between them, because V and O have no common point. The dotted line is the edge of O.](figs/02-en.svg)

## The pile grows

One line on the sea makes two gaps, one between the black island and the line, the other between the line and the white land. The step works in both. In the inner gap the closed set is the black island and the open set round it is $U_{1/2}$, and the new outline gets the number $\frac14$. In the outer gap the closed set is $\overline{U_{1/2}}$ and the open set is $U_1$, and the new outline gets $\frac34$. Now there are four gaps, and the third round fills them with $\frac18$, $\frac38$, $\frac58$ and $\frac78$. Each new number is the middle of its two neighbours.

![Figure 3. The pile of sheets before the first round and after the rounds 1, 2 and 3. The new outlines of each round are orange.](figs/03-en.svg)

| Round | New numbers | New sheets | Sheets in all, with $U_1$ | Step from one number to the next |
|---|---|---:|---:|---:|
| 1 | 1/2 | 1 | 2 | 1/2 |
| 2 | 1/4, 3/4 | 2 | 4 | 1/4 |
| 3 | 1/8, 3/8, 5/8, 7/8 | 4 | 8 | 1/8 |
| 8 | the odd numbers over 256 | 128 | 256 | 1/256 |

After each round the pile obeys one rule: if $r<s$, then $\overline{U_r}\subseteq U_s$. The set with the smaller number lies in the other one, and so does its edge.

Oliver did not believe in the word "always". "There won't be any room left before the tenth round," he said, and he bet a bun on it. He brought a strip of squared paper, on which an outline may run only on the $99$ printed lines between the black end and the white end. Six rounds need $63$ outlines, and they fit. Seven rounds need $127$, and they do not.

Victor paid the bun. But the strip has room only on its lines, and the sea has room everywhere. In a normal space the promise holds for the thinnest gap just as for the widest one, so no round is the last.

::: {.verse}
**One More**

| I drew one line between the shores,
| And then there were two gaps to fill.
| I drew two more, and there were four,
| And eight are waiting still.
|
| As long as gaps have room for lines
| This work will never end,
| But step by step the steps grow small,
| Until the greys all blend.
:::

## From the outlines to the paint

After three rounds Victor coloured a copy. Each place got the smallest number among the outlines that hold it, and a place in no outline got the number $1$. That gave eight greys, if white is counted, and between two neighbours the edge was $\frac18$ high. The island itself came out as $\frac18$, still a little too pale. After five rounds there were $32$ greys, and the island was at $\frac1{32}$. After eight rounds two neighbours differ by $\frac1{256}$. Many pictures on a screen are stored with exactly $256$ greys from black to white, and there the edge between two neighbours is hard to see.

![Figure 4. The same map, painted after 1, 2, 3 and 5 rounds.](figs/04-en.svg)

The customer's finger is more exact than an eye. For it one needs all rounds together. While they talked about this, a ladybird came in from the balcony and sat down on the sea, and Alice asked each new sheet whether it held her.

| Round | Outline | Is she inside? | Then her shade lies between |
|---:|---:|---|---|
| 1 | 1/2 | yes | 0 and 1/2 |
| 2 | 1/4 | no | 1/4 and 1/2 |
| 3 | 3/8 | yes | 1/4 and 3/8 |
| 4 | 5/16 | no | 5/16 and 3/8 |
| 5 | 11/32 | yes | 5/16 and 11/32 |

In each round one half of the last interval is left. Suppose that the answers go on like this for ever, yes and no in turn. Then exactly one number lies in all the intervals, and it is $\frac13$. No sheet carries that number. The numbers on the sheets have $2$, $4$, $8$, $16$ and so on under the line. If $\frac13$ were $\frac k{16}$, then $16$ would be three times $k$, and no number in this row is three times a whole number. The ladybird does not need a sheet of her own. All outlines with a larger number hold her, all with a smaller number leave her out, and between the two kinds there is room for one number only. This number is the **shade** $f(x)$ of the place $x$.

![Figure 5. Each answer keeps one half of the interval. The number 1/3 stays in all of them.](figs/05-en.svg)

On the black island each outline holds each place, down to the smallest numbers, so the shade is $0$. A place on the white land is in no outline, and its shade is $1$.

## No edge is left

Now for the finger. It rests beside the ladybird, and the customer allows a change of $\frac18$. We need some room around her in which the shade changes by no more than that. She is inside $U_{3/8}$, and this set is open, so she has some room there. Now the other side. She is outside $U_{5/16}$, and $U_{1/4}$ lies in $U_{5/16}$ even with its edge. So she is not on that edge either: she is outside the closed set $\overline{U_{1/4}}$. Everything outside a closed set is open, and she has some room there too. In the part that the two rooms share, each place lies inside the outline $\frac38$ and outside the outline $\frac14$. So all shades there lie from $\frac14$ to $\frac38$, and they differ by $\frac18$ at most.

![Figure 6. The ladybird has room between the outlines 1/4 and 3/8. All shades in the small circle lie from 1/4 to 3/8.](figs/06-en.svg)

If the customer allows only $\frac1{1000}$, one takes two outlines from a later round, and the argument is the same. So the painting is **continuous**: around each place there is room for each demand, however small. Nobody has measured anything.

Everything here hangs on the rule about the edges. Suppose that somebody is lazy and draws a few outlines on top of each other, so that $\frac14$, $\frac12$ and $\frac34$ share a piece of line. The sets still lie in each other. But a finger that crosses the shared piece leaps from a shade of at most $\frac14$ to one of at least $\frac34$.

![Figure 7. Three outlines share a piece of edge. Along the arrow the shade leaps there.](figs/07-en.svg)

## A world without grey

Is there always room, then? Professor Abel took three small houses out of his pocket, Ann's, Ben's and Cora's, and wrote down all the open sets of their street. A space needs no more than such a list.

| Open set | Ann | Ben | Cora |
|---|---|---|---|
| nobody | no | no | no |
| {Ben} | no | yes | no |
| {Ann, Ben} | yes | yes | no |
| {Ben, Cora} | no | yes | yes |
| all | yes | yes | yes |

A set is closed if everything outside it is an open set. The set {Ben} is not closed, since {Ann, Cora} is not on the list, so already for this reason the street is not normal. The other half of the promise is broken too. {Ann} is closed, since {Ben, Cora} is on the list, and {Cora} is closed for the same reason. They have no common point. But each open set that holds Ann holds Ben too, and so does each one that holds Cora. Now try to paint Ann's house black and Cora's white. In each room around Ann there is Ben, so his shade must meet each demand, however small, and that means it is the same as hers. For the same reason he has the shade of Cora. In this street all paintings without an edge have one single grey.

![Figure 8. The open sets of the street that are not empty. Each of them holds Ben.](figs/08-en.svg)

So the promise of a normal space cannot be left out, and it isn't too much to ask either. If a painting without an edge is $0$ on $A$ and $1$ on $B$, then the places darker than $\frac12$ and the places paler than $\frac12$ are two open sets without a common point, one round $A$ and one round $B$. Outlines give paintings, and paintings give the outlines back.

This is **Urysohn's lemma**. A lemma is a helper on the way to something else, but this one makes numbers in a world that had none. The next pictures of Victor all begin with it. The outlines need not be as he drew them. Alice drew hers with other curves, and she got another sea, just as smooth.

## The road so far

![Figure 9. The road from one outline to a painting.](figs/09-en.svg)

::: {.verse}
**One in Three**

| Nobody asked how far it was
| From black land to the white.
| We looked for room at every line,
| To left of it and right.
|
| The ladybird on one in three
| Has no sheet of her own.
| The sheets that hold her, and the rest,
| Still make her number known.
:::

It was nearly dark when Professor Abel put the key on the table. Nobody took it. Victor was looking at the corner behind the stove, where a large canvas stood with its face to the wall. He turned it round, not very gladly. It was a picture with mountains, the valley was ready, the snow on the peaks was ready, and in the middle there was nothing at all. For the maps he had needed only black and white. Here the finished parts were full of colours. Can one complete a picture that somebody has already begun?

## The mathematical secret

> **Urysohn's lemma.** Let $X$ be a normal space, and let $A$ and $B$ be closed sets in $X$ without a common point. Then there is a continuous function $f:X\to[0,1]$ with $f(x)=0$ for all $x$ in $A$ and $f(x)=1$ for all $x$ in $B$.
>
> The proof gives to each number $r=\frac k{2^n}$ with $0<r\le1$ an open set $U_r$, so that $A\subseteq U_r$, $U_1$ is everything outside $B$, and $\overline{U_r}\subseteq U_s$ for $r<s$. Then
>
> $$f(x)=\inf\{r:x\in U_r\},$$
>
> and $f(x)=1$ if $x$ lies in none of these sets.

How to read the signs. $f:X\to[0,1]$ says that $f$ gives each point of $X$ a number from $0$ to $1$. The sign $\in$ means "is a point of". In $\frac k{2^n}$ the number $n$ is the round, and $k$ is a whole number from $1$ to $2^n$. The curly brackets collect all numbers $r$ whose outline holds $x$, and $\inf$ is the greatest number that is not larger than any of them. For the ladybird it is $\frac13$. A normal space here is always one in which single points are closed. The lemma does not say that $f$ is $0$ only on $A$. There may be more black than was ordered. One thing in the proof goes by quickly: the promise says that there is some new outline, and it doesn't say which one, so in each round one has to choose, and there are infinitely many rounds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Normal space | There is room for one more outline | The step $F\subseteq V\subseteq\overline V\subseteq W$ |
| Halve and halve again | One line makes two gaps | An outline for each number $\frac k{2^n}$ |
| $\overline{U_r}\subseteq U_s$ for $r<s$ | No two outlines share a piece of edge | No leap in the shade |
| $f(x)=\inf\{r:x\in U_r\}$ | The ladybird between the sheets | A shade for each place |
| Three houses | Ben stands in each open set | Without normality there may be only one grey |

## Think about it

1. The space is the interval from $0$ to $3$. Black is the part from $0$ to $1$, white is the part from $2$ to $3$. For each number $r$ on a sheet, $U_r$ is the set of all $x$ in the interval with $x<\frac54+\frac{3r}4$. What shade has the place $\frac32$?
2. How many sheets are in the pile after ten rounds, with $U_1$, and by how much do the numbers of two neighbours differ?
3. On a line somebody draws all the outlines with a number below $1$ at the same place: $U_r$ is the set of all $x<1$. Only $U_1$ is larger, the set of all $x<2$. Which painting comes out, and which rule was broken?

::: {.answers}
**Answers.**

1. The place $\frac32$ lies in $U_r$ if $\frac32<\frac54+\frac{3r}4$, and that is so exactly if $r>\frac13$. The shade is $\frac13$, the shade of the ladybird.
2. There are $2^{10}=1024$ sheets, and two neighbours differ by $\frac1{1024}$.
3. All places left of $1$ have the shade $0$, and all places from $1$ on have the shade $1$, so there is an edge at $1$. The closure of $U_{1/4}$ contains the place $1$, but $U_{1/2}$ does not. So the rule $\overline{U_r}\subseteq U_s$ is broken.
:::

## History notes

**Three years in topology.** Pavel Urysohn was born in Odessa in 1898. In the summer of 1921 he began to work on questions of topology that Egorov, a professor in Moscow, had given him. In 1924 he and his friend Pavel Aleksandrov travelled to Hilbert, Hausdorff and Brouwer, and then rented a cottage by the sea in Brittany. On 17 August they went swimming in rough water, and Urysohn drowned. He was twenty-six years old, and he had worked in topology for only three years. Brouwer and Aleksandrov looked after the papers that he left. The lemma with the outlines carries his name.

*Source: J J O'Connor and E F Robertson, Pavel Samuilovich Urysohn, MacTutor History of Mathematics Archive, University of St Andrews, mathshistory.st-andrews.ac.uk.*
