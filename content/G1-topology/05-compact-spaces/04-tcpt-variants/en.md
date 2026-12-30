---
title: Three Notes in the Lid
form: 2
---

The quicker test had been lying under Bernard's nose for forty years. In the lid of the suitcase there is a pocket for ties. Bernard owns no tie, so he had never looked into it. Alice did, and she found three notes in the faded ink of some earlier librarian. Each of them promised to tell whether a world can be packed, and none of them mentioned a customer with rugs that nobody has seen.

| Note | What one has to do | The world passes if |
|---|---|---|
| The crowd | Let infinitely many guests into the world | They always press together round some point |
| The numbered rugs | Accept only covers with a rug number 1, a rug number 2 and so on | A few of the rugs are always enough |
| The bookworm | Let a worm bite at place after place, one bite for each number | Some of its bites, in their order, always arrive somewhere |

The word "always" stands in each note, so none of them is settled by one lucky try. Three words need care. The crowd **presses round** a point $p$ if in each open set over $p$ there is a guest besides $p$ itself. The bites **arrive** at $p$ if, whatever rug you lay over $p$, from some bite on all of them are under it. And from a list of bites one may leave out as many as one likes, as long as infinitely many remain and the order stays the same.

![Figure 1. The three notes in the lid: a crowd, numbered rugs, and a bookworm.](figs/01-en.svg)

## The worm is invited to dinner

Alice took the third note first, because the worm was at hand. She put it on a string of one metre with both its ends. The worm asked whether there was glue in it, and began. It bit here, it bit there, it came back and bit beside its first bite. It kept no plan, and it did not stop. Must some of these bites arrive somewhere?

Cut the string in the middle, in thought. Infinitely many bites cannot all be missing from both halves, so at least one half has infinitely many of them. Keep this half, and halve it again. Again one of the halves has infinitely many.

| Halvings | Length of the piece that is kept | Bites in it |
|---:|---:|---|
| 0 | 100 cm | infinitely many |
| 1 | 50 cm | infinitely many |
| 3 | 12.5 cm | infinitely many |
| 7 | about 8 mm | infinitely many |
| 10 | about 1 mm | infinitely many |

The pieces lie one inside the other, and each of them has its ends. In a compact world such closed pieces have a point $p$ in common. Now take one bite from the first piece, a later one from the second, a still later one from the third, and so on. After ten halvings these bites are within one millimetre of $p$, after twenty within a thousandth of a millimetre. They arrive at $p$. The worm may be as wild as it likes, on this string it cannot avoid coming close to some point for ever.

![Figure 2. Halve the string and keep a half with infinitely many bites. The pieces close in on one point.](figs/02-en.svg)

On the string without its ends the worm can escape. It bites at $\frac12$, at $\frac13$, at $\frac14$ and so on. These bites arrive nowhere, for the only place where they could arrive has been taken off. On the endless line it escapes even more simply, with bites at $1$, $2$, $3$ and so on. So the third note gives the same answer as the rugs for our three old customers.

::: {.verse}
**The Worm's Table Manners**

| I take a bite, I take a bite,
|     I never count or measure.
| I dine all day, I dine all night,
|     I wander at my pleasure.
|
| But on a string that has two ends
|     There is a place that sees me
| Come back and back, as to old friends,
|     Whatever else may please me.
:::

"Then we can burn the rugs!" said Oliver, who had carried most of them. Professor Abel took the matches from him. A test that agrees three times has been tested three times. In Topolia there are worlds without a ruler, and one must also try the notes on these.

## Shoes in boxes

The first such world stood in the hall. It is a row of shoeboxes with the numbers $1,2,3$ and so on without end, and in each box there are a left shoe and a right shoe. An open set of this world consists of whole boxes: whoever takes one shoe has taken the other with it.

Now a crowd of shoes comes together. It has at least one shoe in it, say the left one from box 5. Look at the right shoe from box 5. Each open set over it contains the whole box, and so it contains the left shoe. A guest besides the point itself is there, and that is all the first note asks. So the shoes press together round a point, although there are two of them in a box and an endless row of boxes outside. The first note says yes.

The second note says no. Let rug number 1 be box 1, rug number 2 be box 2, and so on. All together they cover the shoes, and no one can go home. **The crowd test is weaker than the test with the numbered rugs.**

![Figure 3. The shoeboxes. Each rug over the right shoe in box 5 also covers the left one.](figs/03-en.svg)

## The shelf that no list can finish

After that one trusts at least the other two notes. But there is a shelf in the cellar of the library which is longer than it looks. Its books stand in a row, and between them there is dust, so that the whole is one unbroken line. In front of each book there are only so many books that one could number them all with $1,2,3$ and so on. Yet the shelf itself is so long that no list of this kind reaches all of its books, and it has no last one. That there is such a shelf is a theorem about very long orders, and I must leave out here how it is built.

Send the worm there. It bites once for each number. In front of each bite there are only as many books as fit into a list, and all these lists together again fit into one list. So they do not use up the shelf, and there is a book $b$ behind all bites. The worm has spent its whole life in front of the book $b$. Up to $b$ the shelf behaves like a string with both ends, and this too I must ask you to believe. Therefore some of the bites arrive. The third note says yes, and the second note says yes as well.

And the rugs? A customer brings, for each place of the shelf, the rug "everything in front of this place". Each place lies in front of another one, so everything is covered. Now keep a few. The longest of them ends at some place, and from there on the shelf is bare. It does not go into the suitcase. A worm that bites only once for each number is too short-lived to notice.

![Figure 4. All bites of the worm lie in front of one book b. But any few rugs leave the rest of the long shelf bare.](figs/04-en.svg)

| World | The crowd | The numbered rugs | The worm | All rugs: compact? |
|---|---|---|---|---|
| String with both ends | yes | yes | yes | yes |
| String without its ends | no | no | no | no |
| Shoeboxes | yes | no | no | no |
| The long shelf | yes | yes | yes | no |

Two halves of a pair of shoes and a shelf have thus cost the three notes their good name.

## Who follows from whom

The notes are not worthless, however. Some of the answers can be had from others. If a few are enough for whatever cover, then also for a numbered one, so each compact world passes the second note. In a moment we shall see that a world that passes the test of the worm passes the second note as well. And whoever passes the second passes the first. Here the reason is the same in short: if a crowd presses nowhere, take guests number 1, 2, 3 and so on from it, and let rug number $n$ be the whole world without the guests from number $n$ on. These rugs cover all, and no few of them do.

Now the worm. Suppose that a cover has the rugs number 1, 2, 3 and so on, and that no few of them are enough. Then the worm can take its first bite at a place that rug 1 leaves bare, its second at a place that the rugs 1 and 2 leave bare, and its bite number $n$ at a place that the first $n$ rugs leave bare. If the world passes the third note, some of the bites arrive at a point $p$. This $p$ lies under some rug, perhaps under rug number 40. So from some bite on all the chosen bites are under rug 40. But from bite number 40 on, each bite was made where rug 40 is not. That cannot be, so a few rugs were enough after all.

![Figure 5. What follows from what. No arrow leads from the notes back to the rugs, and the worm and the rugs do not decide about each other.](figs/05-en.svg)

Even a compact world need not pass the test of the worm. The usual example is a product with infinitely many factors, and it does not fit into this evening. It is the reason why the picture has no arrow from the rugs to the worm.

## As soon as there is a ruler

Then Alice laid Oliver's ruler on the table, and the quarrel was over. **In a world with a distance all four tests give the same answer.** So on the line, in the plane and in every world in which one can measure, the worm alone is enough. The reason goes in two steps, and in both of them the worm is the witness.

First: whatever cover the customer brings, there is a coin of a certain size such that wherever you lay it, it lies completely under one rug. If not even the tiniest size worked, there would be a coin of size $\frac1n$ for each $n$ that fits under no rug, and the worm could bite at the middle of each. Some of the bites arrive at a point $p$. A rug lies over $p$, and it has some room there. A tiny coin close to $p$ fits into this room, and we had said that it fits nowhere.

Second: a few coins of this size cover the world. Lay a coin, then a second whose middle is not yet covered, then a third, and go on. If this never ended, the middles would all be at least one coin radius apart, and no bites at such places could ever arrive. On our string of one metre, with coins that reach 5 cm to each side, one is finished after 21 coins at the latest. Now each coin lies under one rug. Take one such rug for each coin, and a few rugs cover the world.

![Figure 6. Coins of one size cover the string. Each of them lies under one rug, so a few rugs are enough.](figs/06-en.svg)

## The road so far

![Figure 7. From the notes in the lid to the coins on the string.](figs/07-en.svg)

Without a ruler, the rugs have the last word. With a ruler, the worm knows as much as they do, and it is much easier to invite.

::: {.verse}
**What the Notes Are Worth**

| The first is content with a crowd in a pack,
| The second wants numbers on every rug's back,
| The third sends a worm and it waits for the bite,
| And each of them, one time or other, is right.
|
| But if in the world there's no ruler to find,
| Then none of the three has the suitcase's mind.
| So keep all the rugs, for you never can tell,
| And bring me a ruler, and all will be well.
:::

Bernard put the notes back into the pocket and wrote underneath, for the next forty years: "Only with a ruler." Then he looked at his list. All three notes agree with the rugs about the endless line, and it stays out. But people live on it, and they would like to travel too. What about the resident of an endless line?

## The mathematical secret

> **Three relatives.** A space is **limit point compact** if each infinite subset has a limit point, **countably compact** if each open cover with sets $U_1,U_2,U_3,\dots$ has a finite subcover, and **sequentially compact** if each sequence has a subsequence that converges.
>
> **What follows.** A compact space is countably compact. A sequentially compact space is countably compact. A countably compact space is limit point compact. None of these arrows can be turned round in general.
>
> **With a ruler.** In a metric space all four are the same.

A limit point of a set is a point $p$ for which each open set over $p$ contains a point of the set other than $p$. A subsequence is what remains when one leaves bites out. The long shelf is called the long ray, or, if only the books count, the space $[0,\omega_1)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limit point compact | A crowd that must press somewhere | A first, weak test |
| Countably compact | Rugs with numbers | The bridge between the others |
| Sequentially compact | The worm on the string with two ends | Find solutions as limits of better and better tries |
| Shoeboxes | The other shoe is always there | See that the crowd test is too kind |
| Long shelf | A worm that cannot reach the end | See that numbers $1,2,3,\dots$ may be too few |
| Metric space | Coins of one size | Use whichever test is easiest |

## Think about it

1. On the string $[0,1]$ the worm bites in turn at $\frac12$, $\frac12$, $\frac13$, $\frac23$, $\frac14$, $\frac34$, and so on. Where can some of the bites arrive?
2. An endless street has houses with the numbers $1,2,3$ and so on, and each set of houses is open. What do the three notes say?
3. A world has only five points. Why does it pass the test of the worm, whatever its open sets are?

::: {.answers}
**Answers.** 1. At $0$ and at $1$. Every second bite goes to $0$, and the others go to $1$. All bites together arrive nowhere, and the note does not ask this. 2. All three say no. The set that contains only house $p$ is a rug over $p$ without any other guest, so nobody presses anywhere. One rug for each house shows the second. The bites at $1,2,3$ and so on show the third. 3. The worm bites infinitely often, but there are only five places. So it bites at one of them again and again, and these bites arrive there.
:::

## History notes

**Two swimmers.** The notion of a compact space in the sense of the rugs is due to Pavel Aleksandrov and Pavel Urysohn. They began to study topology together near Moscow in the summer of 1922. Aleksandrov had for a time given up mathematics and had been a theatre producer. In 1924 the two visited Hausdorff in Bonn. Every day they swam across the Rhine, which was far from safe and displeased Hausdorff. In August they took a holiday in a fishing village in Brittany. On the morning of 17 August Urysohn began to write a new paper, and later that day he drowned in the Atlantic. Aleksandrov spent part of the next two years on preparing his friend's work for publication.

*Source: J J O'Connor and E F Robertson, "Pavel Sergeevich Aleksandrov", MacTutor History of Mathematics Archive.*
