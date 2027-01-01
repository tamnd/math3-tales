---
title: String in Two Colours
form: 2
quote: "I have met each of these nails in person. The fourth one was in a hurry."
by: "Magnus's left thumb"
---

The left thumb of Magnus had a bandage on, and the bandage had a bow. That morning he had hammered six nails into the cork board. Magnus wrestles all summer in the ring of the arcade, but there his opponents hold on to him. A nail lets go.

Now he sat in front of the board with a red and a blue ball of string, and Professor Abel read out the rules:

- Between each two nails goes one string. Magnus chooses for each string whether it is red or blue.
- Then one looks for triangles that have a nail at each corner and three sides of the same colour.
- For each such triangle Magnus washes one soup pot.

That makes $\frac{6\cdot5}2=15$ strings, as each of the six nails gets five of them and each string is tied to two nails. Magnus does not like to wash pots. With how few can he get away, if he chooses the colours well?

![Figure 1. Left the cork board with its 15 strings. Right the same as a net: red is a full line, blue is a dashed one. Places where strings cross between the nails do not count.](figs/01-en.svg)

Going over to posts and ropes takes away almost nothing this time, for the board is nearly a net already. What goes is the length of the strings and the places where they cross. What stays is one colour for each two nails.

Take two pencils, draw six points, and hang your own strings. How many pots are yours?

## Right number, wrong reason

In D1, Chapter 14 the argument went like this. Five strings leave a nail, so at least three of them have the same colour, say blue. They lead to three other nails. If one of the strings between those three is blue too, there is a blue triangle. If none is, the three strings between them are all red, and there is a red one. So there is always a triangle.

Oliver knew this by heart. And as the argument can begin at any nail, he said, each nail has its triangle. Six nails need a triangle each, and a triangle serves three nails. This makes $6:3=2$. "Two pots," said Oliver, and bet the washing-up on it.

Alice did not look at the number. She looked at nail 6 on the board of Magnus. It has red strings to 1 and 2, and blue ones to 3, 4 and 5. And between 3, 4 and 5 all is red. There is the promised triangle, and nail 6 has no part in it. In fact nail 6 is in no triangle of one colour at all.

![Figure 2. Nail 6 has three blue strings. They lead to 3, 4 and 5, and there the red triangle hangs, without nail 6.](figs/02-en.svg)

So the argument gives one triangle somewhere, and not one for each nail. Oliver's division needs a triangle for each of the six nails, and nail 6 has none. His number can still be right. But for the moment he has no reason for it.

## Where two colours meet

Magnus's board has three triangles of one colour: 1, 2, 3 and 1, 2, 4 in blue, and 3, 4, 5 in red. To be sure of that, one has to look at all $\frac{6\cdot5\cdot4}6=20$ triangles, and with a new board one starts again. Three strings of the same colour are hard to see among so many. So Alice turned it round and asked about the others: what do the triangles look like that cost *nothing*?

They have two strings of one colour and one of the other. Look at the odd string. It has two ends, and at both of them it meets the other colour. At the third corner two strings of the same colour meet.

![Figure 3. Two strings at one nail make a corner. The mixed triangle has two mixed corners, at both ends of the odd string. The red triangle has none.](figs/03-en.svg)

Two strings that leave the same nail are called a **corner**, and if one is red and the other blue, it is a **mixed corner**. A mixed triangle has exactly two mixed corners. A triangle of one colour has none. And mixed corners can be counted without looking at any triangle. One goes from nail to nail and multiplies: each red string there makes a mixed corner with each blue one.

Here is Magnus's board:

| Nail | Red strings | Blue strings | Mixed corners |
|:-:|:-:|:-:|:-:|
| 1 | 1 | 4 | $1\cdot4=4$ |
| 2 | 2 | 3 | $2\cdot3=6$ |
| 3 | 2 | 3 | $2\cdot3=6$ |
| 4 | 2 | 3 | $2\cdot3=6$ |
| 5 | 3 | 2 | $3\cdot2=6$ |
| 6 | 2 | 3 | $2\cdot3=6$ |

![Figure 4. The same board with the number of mixed corners at each nail. At nail 1 the one red string meets four blue ones.](figs/04-en.svg)

Together these are $4+5\cdot6=34$ mixed corners. Each belongs to one triangle, because its two strings have three nails, and each mixed triangle has two of them. So 17 triangles are mixed, and

$$20-17=3$$

have one colour. This is what Magnus had found, but nobody had to search for it. One number for each nail was enough.

::: {.verse}
**The Odd String**

| Two strings are blue, the third is red,
|     A red without a friend.
| It looks for one along its thread:
|     There's blue at either end.
|
| The corner that is left is blue,
|     It does not count at all.
| So every mixed one pays us two,
|     And halving counts them all.
:::

## Two pots

Now the board may be as it likes. Five strings leave each nail. If they are all of one colour, there are $0\cdot5=0$ mixed corners. If one string has one colour and four have the other, there are 4, and with two and three there are 6. More is not possible. So six nails have at most $6\cdot6=36$ mixed corners, and at most 18 triangles are mixed. At least

$$20-18=2$$

triangles have one colour. So nobody gets away with less than two pots, however he hangs the strings.

And two can be reached. Each nail must then have two strings of one colour and three of the other. Magnus remembered the three posts against three from the tenth rope. He hung blue strings from each of the nails 1, 2, 3 to each of 4, 5, 6, and the rest he made red. Each nail has two red strings and three blue ones. What is red are two triangles, one on each side.

![Figure 5. Three against three: the two red triangles cost two pots. All 18 others are mixed.](figs/05-en.svg)

So Oliver had the right number. Professor Abel accepted the number but not the reason. So there were two pots, and he gave one to Magnus and one to Oliver. The bandage had to be dried as well. Meanwhile Euclid had got hold of the red ball and had drawn it round three legs of the table. So the legs became nails seven, eight and nine, and nobody washed a pot for this triangle.

## Five nails and more

The count works for other numbers too. At each nail the strings are divided as equally as possible, then one adds up, and then one halves.

| Nails | Triangles | Mixed corners at a nail, at most | Mixed triangles, at most | One colour, at least |
|:-:|:-:|:-:|:-:|:-:|
| 5 | 10 | $2\cdot2=4$ | 10 | 0 |
| 6 | 20 | $2\cdot3=6$ | 18 | 2 |
| 7 | 35 | $3\cdot3=9$ | 31 | 4 |
| 8 | 56 | $3\cdot4=12$ | 48 | 8 |
| 9 | 84 | $4\cdot4=16$ | 72 | 12 |

With seven nails the count gives $7\cdot9=63$ corners. Half of that is 31 and a half, so 31 triangles at most. And for each line there is a board that reaches the number on the right, so here the count does not lose anything.

The first line says 0, and then the count promises nothing. With good reason: with five nails one can make the loop around the outside red and the star inside blue, and there is no triangle of one colour at all.

![Figure 6. Five nails. Each has two red and two blue strings, and all ten triangles are mixed.](figs/06-en.svg)

## A party without names

Ten people are at supper. If one knows another, the other knows him too. Each of them writes on a slip how many of the other nine he knows, and on each slip stands a 4. Nobody writes *whom* he knows.

Posts are people, red means that two know each other, and blue that they do not. At each post there are 4 red and 5 blue ropes, so $4\cdot5=20$ mixed corners. Ten posts make 200, and so 100 groups of three are mixed. There are $\frac{10\cdot9\cdot8}6=120$ groups of three. So there are exactly 20 groups in which all three know each other or all three are strangers. One knows this from ten slips, and nobody had to say a name.

![Figure 7. One guest with four people he knows and five he does not know: 20 mixed corners. Ten guests give 200, and that is 100 mixed groups of three.](figs/07-en.svg)

## When one should count the corners

Each *pair* of things is of one of two kinds, and one asks for three things whose three pairs are all of the same kind: then one can count the mixed corners. This works well because the mixed triangles, which one does not want, leave a trace at two nails. They can be counted from there, and the wanted ones are the rest.

What the count does not say is *where* the wanted triangles hang. And it needs exactly two colours. With a yellow ball of string there are also triangles in red, blue and yellow. They have three mixed corners and not two, and then one can no longer simply halve.

## The road so far

![Figure 8. From one promised triangle to two counted ones.](figs/08-en.svg)

The board still hangs there. Under nail 4 somebody has written in pencil: this one was not my fault.

::: {.verse}
**Two Pots**

| Three nails to left, three nails to right,
|     And blue from side to side,
| And red at home, drawn good and tight:
|     Two pots one cannot hide.
|
| Go round the nails, take red times blue,
|     Add up, and then take half.
| Take this from twenty: what comes through
|     Made even Abel laugh.
:::

Chessmen, wrestlers, a tenth rope, tags, cards and nails: six times there was a story, and six times posts and ropes were left of it. In the kitchen stood string, coins and a pack of cards. How much of all this can one do again at a table, before the soup is ready?

## The mathematical secret

> **Two colours:** let each of the edges between $n$ vertices be red or blue. At vertex $v$ let $r_v$ be the number of red edges. Then $n-1-r_v$ edges there are blue.
>
> **The count:** the number of triangles of one colour is
>
> $$\frac{n(n-1)(n-2)}6-\frac12\sum_v r_v(n-1-r_v).$$
>
> **Reason:** each mixed triangle has exactly two corners with two colours, and a triangle of one colour has none. At $v$ there are $r_v(n-1-r_v)$ such corners.
>
> **Six vertices:** each product is at most $2\cdot3=6$, so at least $20-18=2$ triangles have one colour. Three against three has exactly two.

The sign $\sum_v$ means: add this up for all vertices $v$. That six vertices always give a triangle of one colour and five do not is written as $R(3,3)=6$. This is the first interesting one of the **Ramsey numbers**.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One colour for each two nails | The cork board and the net | To write "friends or strangers" as strings |
| The argument gives one triangle, not one per nail | Nail 6 and the red triangle 3, 4, 5 | Not to trust a right number with a wrong reason |
| The odd string has two ends | The mixed triangle with two marks | A mixed triangle can be seen from the nails |
| Red times blue | The table with 4, 6, 6, 6, 6, 6 | To count the mixed corners |
| Take away what you do not want | 20 minus 18 | To get at least two |
| Each nail as equal as possible | Three against three | To reach the two |

## Think about it

1. On a board with six nails all five strings at nail 1 are red, and all others are blue. How many triangles have one colour? Count with the corners first, and then look.
2. Can one hang the strings on six nails so that exactly one triangle is mixed?
3. Seventeen people write letters to each other, each two of them about one of three topics. Show that there are three people who write to each other about the same topic.

::: {.answers}
**Answers.** 1. At nail 1 there are $5\cdot0=0$ mixed corners, and at each of the others $1\cdot4=4$. Together 20, so 10 triangles are mixed and 10 have one colour. And indeed: these are the blue triangles among the five other nails, and there are 10 of them. 2. No. Then there would be two mixed corners on the whole board. But at each nail there are 0, 4 or 6, and one cannot make 2 from these. 3. Take one person. He writes 16 letters, and $16=3\cdot5+1$, so at least six of them are about the same topic, say about string. If two of these six people write to each other about string too, we have our three. If not, only two topics are left for these six people. These are six nails and two colours, and so there is a triangle of one colour. With sixteen people it need not be so, but this we take on trust.
:::

## History notes

**A theorem he did not need.** Frank Plumpton Ramsey was born in Cambridge in 1903. In December 1928 he read a paper to the London Mathematical Society. It was about logic: how can one find out whether a formula contradicts itself? To get further he proved some theorems on the way, and from them a whole new area of mathematics has grown that is called Ramsey theory. He died in January 1930, at the age of 26, and the paper was printed in the same year. The philosopher Mellor wrote later that his fame in mathematics rests on a theorem he didn't need, proved on the way to something of which we now know that it can't be done.

*Source: MacTutor History of Mathematics, "Frank Plumpton Ramsey".*

**From one triangle to all of them.** The formula with the corners belongs to A. W. Goodman. In 1959 he wrote about acquaintances and strangers at any party, for any number of guests, and gave the least number of groups of three of the same kind. In 1972 Schwenk wrote the three cases of the formula as one. Question 3 was the fourth problem of the International Mathematical Olympiad in 1964. In the paper the three topics are left open, and string is not mentioned.

*Source: MathWorld, "Goodman's Formula"; paper of the International Mathematical Olympiad 1964.*
