---
title: One Plate Plus Another Plate
form: 2
quote: "One helping is good manners. Two helpings are arithmetic."
by: "The cook, through the kitchen hatch"
---

In this house plate number 7 held seven spoonfuls of soup, and nobody at the table found that strange.

The hostess had plates with the numbers 1, 2, 3 and so on, and each held as many spoonfuls as its number said. On the fifth Thursday their rims were to be painted anew, some red and some blue. The hostess asked for one thing only. She had seen what happens when plates 1, 3 and 4 have the same rim. Somebody notices that the first two hold just as much as the third, somebody else says it aloud, and then the whole table does sums until dessert. If the rims differ, nobody notices anything.

So the painter must avoid a **sum trap**: three plates $a$, $b$ and $a+b$ with rims of one colour. A guest may also ask for a second helping on the same plate. Then plate 1 is used twice and holds as much as plate 2, so $1+1=2$ is a trap too, if these two rims are alike. In general $a=b$ is allowed.

![Figure 1. Two sum traps. In the lower one the same plate is used twice.](figs/01-en.svg)

How many plates, from 1 upwards, can be painted without a trap? Oliver took the brush. He was certain that one could go on for as long as the paint lasted, if one only thought before each stroke.

## Two colours

Oliver painted plate 1 red. Blue would have done just as well, since only the names would change. After that he had no choice any more. Plate 4 was settled before plate 3, so it stands before it in the table.

| Plate | Rim | Because |
|---:|---|---|
| 1 | red | the first plate is free |
| 2 | blue | $1+1=2$, and 1 is red |
| 4 | red | $2+2=4$, and 2 is blue |
| 3 | blue | $1+3=4$, and 1 and 4 are red |
| 5 | neither | $1+4=5$ with two red ones, $2+3=5$ with two blue ones |

For four plates this works, and there is no other way, except that one may exchange the colours. At plate 5 it is over. Five plates and two colours always bring a sum trap.

![Figure 2. The first four rims force each other. For plate 5 there is no colour left. A red rim is drawn as a full ring and a blue one as a dashed ring.](figs/02-en.svg)

::: {.verse}
**The Painter's Complaint**

| He gave plate one a rim of red,
|     And blue was left for two.
| "No blue for me," plate number four said,
|     "For two and two are blue."
|
| And three was blue, for three and one
|     Make four, and four was red.
| "Which rim has five? There's none, there's none
|     That fits," poor Oliver said.
:::

## A third colour

So a third colour was opened, purple, for which we draw a dotted ring. With more freedom Oliver got further. After a long evening he had painted thirteen plates.

| Rim | Plates | Why there is no trap |
|---|---|---|
| red | 1, 4, 10, 13 | the sums up to 13 are 2, 5, 8, 11, and none of them is here |
| blue | 2, 3, 11, 12 | the sums up to 13 are 4, 5, 6, 13, and none of them is here |
| purple | 5, 6, 7, 8, 9 | the smallest sum is $5+5=10$ |

Plate 14 fits nowhere. For red there is $1+13$, for blue $2+12$, for purple $5+9$. But this is only one painting. Perhaps a cleverer one reaches plate 100? And perhaps with ten colours one could go on forever?

![Figure 3. Thirteen plates in three colours. Each bow joins two plates of one colour that hold 14 spoonfuls together, so plate 14 fits nowhere.](figs/03-en.svg)

Nobody can try all paintings for each number of colours. A reason is needed, and it was hanging in the hall.

## The coat hooks

There is a long row of coat hooks in the hall, numbered 1, 2, 3 and so on. Three guests stood under them and waited for their coats: the botanist at hook 2, the dentist at hook 6 and the engraver at hook 9. Alice looked at the distances. From 2 to 6 it is 4 hooks, from 6 to 9 it is 3, and from 2 to 9 it is 7. And $4+3=7$. This is so for any three guests in a row: the first two distances add up to the third.

Each distance is a whole number, so it is the number of a plate. Now let the plates colour the guests. For each pair of guests we draw a line, and it gets the colour of the plate whose number is their distance.

![Figure 4. Three guests under their hooks. The distances are 4, 3 and 7, and the lines have the colours of these plates in Figure 3: red, blue and purple.](figs/04-en.svg)

What does a trio mean now? It means three guests whose three lines have one colour. So the plates of their three distances have one colour, and two of these numbers add up to the third. That is a sum trap. If the two short distances are equal, it is a trap with a second helping, and for this reason we had to allow $a=b$ from the beginning.

And trios are something that we can force. For two colours, six guests are enough. They hang their coats on the hooks 1 to 6. The plates are the distances between them, and no distance is larger than $6-1=5$. So five plates colour all lines of six guests. The first tale finds a trio among the guests, and the trio is a sum trap among the five plates. This is exactly what Oliver found with his brush.

![Figure 5. Oliver tries red for plate 5, and the six guests show him the trap twice. The trio at the hooks 1, 2 and 6 has the distances 1, 4 and 5. The trio at the hooks 1, 5 and 6 has the distances 4, 1 and 5. The other lines are left out.](figs/05-en.svg)

For three colours, 17 guests are enough, by the third Thursday. They stand at the hooks 1 to 17, and their distances are 1 to 16. So 16 plates in three colours always have a sum trap, and nobody will ever reach plate 100. And because there is such a number of guests for each number of colours, there is an end for each number of colours. With ten colours one goes further, but not forever. This is the **theorem of Schur**.

So a sentence about dinner guests has given us a sentence about addition.

## What the guests do not know

The guests say 5 for two colours, and that is the exact answer. For three colours they say 16. Is that exact as well? No. A small program has gone through all paintings without a trap. It found some for 13 plates and none for 14. The guests are too cautious here, because the plans that come from plates are special plans. The line between hooks 1 and 3 must have the same colour as the line between hooks 5 and 7, since both belong to plate 2. In the third tale there is a plan for 16 guests without a trio. That plan does not follow this rule, and no plan for 16 guests that comes from plates can avoid a trio.

| Colours | Guests that force a trio | So a trap is sure with | In truth it is sure from |
|---:|---:|---:|---|
| 1 | 3 | 2 plates | 2 plates |
| 2 | 6 | 5 plates | 5 plates |
| 3 | 17 | 16 plates | 14 plates |
| 4 | 66 | 65 plates | 45 plates (on trust) |

The value 45 was found with a computer in the 1960s. For five colours it is 161, and this has been known only since 2017. The history notes tell how.

Oliver put the brush down. The hostess decided that thirteen plates were enough for any soup.

## The road so far

![Figure 6. From the plates to the hooks and back.](figs/06-en.svg)

When the paint was dry, Oliver was still offended. First the guests had always fallen into some kind of order, and now even the plates did it. He announced that next Thursday he would make a perfect disorder with his own hands: a row of red and blue candles in which nobody could find anything regular. Can one do that, if the row is long? That is the last story of the hostess.

## The mathematical secret

> **Definition.** A set of positive whole numbers is **sum-free** if it never contains $a$, $b$ and $a+b$ together. Here $a=b$ is allowed.
>
> **Theorem (Schur).** Let $r$ be a number of colours, and let $N+1$ guests be enough to force a trio in $r$ colours. If the numbers $1,\dots,N$ are coloured with $r$ colours, there are $a$, $b$ and $a+b$ among them with one colour. (There is one guest more than there are numbers, because $N+1$ hooks in a row have only the distances 1 to $N$.)
>
> **Proof.** Take the points $1,\dots,N+1$ and give the line between $i$ and $j$ the colour of the number $|i-j|$, which lies between 1 and $N$. There is a trio $i<j<k$. Put $a=j-i$ and $b=k-j$. Then $a+b=k-i$, and these three numbers have one colour.
>
> **Values.** One can paint at most 1, 4 and 13 plates without a trap, for one, two and three colours.

How to read the signs: $|i-j|$ is the distance of the hooks $i$ and $j$, the larger number minus the smaller one. In other words the theorem says that the numbers $1,\dots,N$ cannot be divided into $r$ sum-free sets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum trap | Plates 1, 3 and 4 with the same rim | Say what must be avoided |
| Second helping | Plate 1, used twice | Do not forget $a=b$ |
| Forced choices | The first four rims | Test all paintings with few steps |
| Distances | Guests under the coat hooks | Turn a colouring of numbers into a plan of guests |
| Theorem of Schur | A trio of guests is a trap of plates | Show that each number of colours comes to an end |

## Think about it

1. The hostess paints all plates with odd numbers red. Can there be a red sum trap, however many plates she has?
2. She has plates 1 to 10 and wants to paint as many as possible purple without a purple trap. Why do 6, 7, 8, 9 and 10 work? What goes wrong if she adds plate 5?
3. Three guests stand at the hooks 3, 8 and 13. Which plates belong to their lines, and what kind of trap is it if all three lines are red?

::: {.answers}
**Answers.** 1. No. The sum of two odd numbers is even, and no even plate is red. 2. The smallest sum of two of these numbers is $6+6=12$, which is more than 10. With plate 5 there is $5+5=10$, a trap with a second helping. 3. The distances are 5, 5 and 10. If all lines are red, plates 5 and 10 are red. It is the trap $5+5=10$.
:::

## History notes

**The books of Issai Schur.** Issai Schur proved the theorem as a tool, for a question about powers and remainders. He was a famous professor in Berlin. In 1935 the National Socialists took away his chair, because he was a Jew. In 1939 he left Germany for Palestine, and to live there he had to sell his beloved mathematical books to an institute in Princeton. He died in Tel Aviv on 10 January 1941, on his 66th birthday.

*Source: J. J. O'Connor and E. F. Robertson, "Issai Schur", MacTutor History of Mathematics.*

**A proof of two petabytes.** For five colours, Marijn Heule showed in 2017 that 160 numbers can be coloured without a trap and 161 cannot. The calculation would have kept one processor busy for more than 14 years. The computer also wrote down its proof, and this text has more than two petabytes, which is two million gigabytes. A second program, whose correctness had itself been proved, read through all of it. That took a little more than 36 years of processor time.

*Source: M. J. H. Heule, "Schur Number Five", arXiv:1711.08076, 2017.*
