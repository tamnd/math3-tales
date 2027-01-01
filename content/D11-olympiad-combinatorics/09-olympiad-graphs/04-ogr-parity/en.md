---
title: Numbers on a Walk
form: 2
quote: "Yesterday I was a 4, this morning a 5. I have stopped having my name sewn into things."
by: "A rope of the practice ring, second from the left"
---

"Two, four, six," read Magnus, lying on his back. He had just been sitting against a post of the practice ring, and now the post was lying on him. He picked it off his chest like a fly and read the three tags that hung on it. Then he wanted to know who had thought of this.

It was the carpenter, and the sea had helped. Salt air is bad for ropes, so they must be washed, and the carpenter had a plan for it. Each rope gets a tag with a number. On day 2 he takes off all ropes whose number can be divided by 2, puts them into a tub with soap and hangs them up again in the evening. On day 3 he does the same with the numbers that can be divided by 3, and so on, up to the last number. On day 1 he sleeps.

The practice ring has seven ropes and six posts. At the corners stand A, B, C and D. In the middle stands E, so that two pairs can wrestle at the same time. Outside stands F, which carries the bell. The rules are these:

- The seven ropes get the numbers 1 to 7, each number once.
- A post stands as long as one of its ropes is on it. If all of them are in the tub, it falls.
- A post with only one rope is set in stone, here the post with the bell. Nobody has to worry about it.

How must one hang up the tags, so that no post falls on any day?

![Figure 1. Left the practice ring, right its net. The height of the posts and the sound of the bell are left out.](figs/01-en.svg)

You can try it with a pencil before you read on. Better still, look for a way that works for other rings too. The carpenter has nineteen, and one has sixty ropes.

## One post after the other

Oliver had hung up the first tags as they came out of the box: one rope on the left, one on the right, so that no side had a reason to complain. Here is what each post got:

| Post | Numbers | All in the tub |
|:-:|:-:|---|
| A | 1, 2 | never |
| B | 2, 4, 6 | on day 2 |
| C | 3, 4, 7 | never |
| D | 1, 3, 5 | never |
| E | 5, 6 | never |
| F | 7 | set in stone |

Only one post was wrong, so Oliver repaired this one. He exchanged the tags 4 and 5. Now B had 2, 5 and 6 and was safe. But the rope that had been number 5 was hanging on post E as well. E now had 4 and 6, and on day 2 it fell. Magnus had moved over to E, because he no longer trusted B.

![Figure 2. Day 2. Left Oliver's first tags: post B falls. Right 4 and 5 are exchanged, and post E falls. The ropes in the tub are drawn with dashes.](figs/02-en.svg)

One more exchange, 6 with 7, and all posts stood. For seven ropes some patience is enough. There are 5,040 ways to hang up the seven tags, and a computer finds that 2,784 of them are good, more than half. But each rope hangs on two posts, so each repair can spoil a post that was good before. Oliver could not say why it should ever come to an end with sixty ropes. What is missing is a reason that looks after all posts at once.

## Six and seven

Alice went back to the first tags. There post E had 5 and 6, and it stood every day. Number 5 is washed on day 5 only, number 6 on the days 2, 3 and 6. They never go into the tub together. She looked for two other numbers like that and found 6 and 7, then 3 and 4, then 1 and 2. Two numbers that follow each other were never in the tub on the same day.

That is no luck of small numbers. Suppose both can be divided by the same day $d$. Then the distance between them can be divided by $d$ too, as from one number in the table of $d$ to another one it is always a whole number of steps of $d$. But the distance is 1, and only 1 divides 1. So it could only be day 1, and then the carpenter sleeps. Two numbers that have no common divisor except 1 are called **coprime**.

The same holds for a whole post. It falls on day $d$ when $d$ divides *all* its numbers, as 2 divides 2, 4 and 6. So it stands every day when its numbers have no common divisor except 1.

![Figure 3. Each row is a day, and a filled square is a rope in the tub. In two columns next to each other there are never two filled squares in the same row.](figs/03-en.svg)

So a post is safe as soon as two of its numbers follow each other. The other numbers on it may be what they like. It is enough to give each post such a pair once. Who does that, when five posts want a pair and each tag hangs on two posts?

## Magnus goes for a walk

Magnus had put the post back and wanted to see the ring from above. He took the tags in one hand, put the pencil into his moustache and climbed up at post A. Wherever he trod, the ropes bent down to the floor, and the posts on both sides bowed a little. On each rope that he had walked along he hung the next tag.

- At a post he takes any rope that has no number yet, and it gets the next number.
- If there is no such rope at his post, he climbs down. Then he climbs up again at a post where he has been before, if it still has a rope without a number. Each way from climbing up to climbing down is one *walk*.

From A he went to B, to C, to D and back to A, and the ropes got 1, 2, 3 and 4. At A nothing was left. He climbed up at B, went to E and on to D, and that was 5 and 6. Then he climbed up at C and walked to the bell, and that was 7.

![Figure 4. The three walks of Magnus. New ropes are drawn thick with an arrow, and the small square is where he climbs up.](figs/04-en.svg)

| Post | Numbers | Why it stands |
|:-:|:-:|---|
| A | 1, 4 | it has the 1 |
| B | 1, 2, 5 | 1 and 2 |
| C | 2, 3, 7 | 2 and 3 |
| D | 3, 4, 6 | 3 and 4 |
| E | 5, 6 | 5 and 6 |
| F | 7 | set in stone |

The carpenter pulled at each post. Then he wanted to know if this was luck again. Alice asked him to choose any ring in one piece, so that one can go along ropes from each post to each other one. In it he may choose any post with at least two ropes, and watch what happens there *the first time*. Magnus arrives on some rope, and it gets a number, say $j$. He has never been at this post, so its other ropes have no number yet. He can go on along one of them, and it gets $j+1$. The post has its pair, and what happens there later no longer matters.

Only one post does not get a pair in this way, and that is the one where everything began. Nobody arrived there on a rope. But its first rope has the 1, and number 1 is never washed.

![Figure 5. Left a post that Magnus reaches for the first time: in on j, out on j + 1. Right the post where he began: it has the 1.](figs/05-en.svg)

There is one more thing to ask. Does every rope get a number in the end? Suppose some rope has none. The ring is in one piece, so you can go along ropes from a post where Magnus has been to this one. Stop at the first rope without a number that you meet on your way. It is tied to a post where he has been. There he can climb up again. So he stops only when each rope has its tag, and he needs no exchange at all.

::: {.verse}
**What Magnus Said on the Rope**

| "I give each rope its tag," said he,
|     "One number, then one more.
| The post I reach on number three
|     Will see me leave on four.
|
| And where I started from the ground
|     I owe no pair, it's true.
| But One stays dry the whole week round
|     And holds that post up too."
:::

## Without climbing down

Oliver thought that a good walker climbs up one time and down one time. He bet the washing-up that Magnus could do the practice ring in one go, along each rope once, if he only chose his way better.

Alice counted what one walk does at a post. Each time Magnus passes through, he uses two ropes, one to come and one to go. So a post where he neither begins nor ends must have an even number of ropes, if he is to use them all. A walk has one beginning and one end, so at most two posts can have an odd number. Now the practice ring: A has 2 ropes, B has 3, C has 3, D has 3, E has 2 and F has 1. Four posts are odd. One walk cannot do it, however well he chooses. That a number is even or odd is called its **parity**, and in D1, Chapter 10 it decided in the same way about a walk over bridges.

Two walks have two beginnings and two ends. So the count does not forbid two walks here, but it does not promise them either. One has to find them. Magnus climbed up at the bell and went F, C, B, A, D, E, B. Then he went from C to D. These numbers are good too, as the second walk began at a post that he had been to. Oliver took the soap from the tub and carried it to the sink.

![Figure 6. Left the number of ropes at each post, with four odd ones. Right two walks are enough: the first has the numbers 1 to 6, the second has the 7.](figs/06-en.svg)

## When a ring falls apart

One thinks of a walk when each rope must be used and the question is what meets at each post. A walk puts the ropes in an order, and at each post it makes pairs: in and out.

But a walk goes only as far as the ropes go. In the corner of the hall there are two little triangles for children, with nothing between them: six ropes, six posts. Magnus walked round the first one and hung up 1, 2 and 3. Then he had to climb up at a post where he had never been. He walked round the second one and hung up 4, 5 and 6. The post where he had climbed up got 4 and 6, and on day 2 it fell.

![Figure 7. Two triangles with nothing between them, on day 2. Ropes 2, 4 and 6 are in the tub, and the post where 4 and 6 meet falls.](figs/07-en.svg)

Could somebody do better here? No. In a triangle each two ropes meet at a post, and this post has no others. So of the ropes 2, 4 and 6, which are washed on day 2, only one can hang in each triangle. But there are three of them and only two triangles. Here no order of the tags is good. The carpenter thought for a moment and tied a seventh rope from one triangle to the other. Then it was one ring, and Magnus went for a walk.

## The road so far

![Figure 8. From the post that fell to the two triangles.](figs/08-en.svg)

The washing plan now hangs next to the tub, and somebody has written under it:

::: {.verse}
**Washing Day**

| The even ropes are in the tub,
|     The odd ones hold the ring.
| Tomorrow three and six we scrub
|     And dry on yards of string.
|
| Two neighbours on the counting line
|     Are never washed together.
| So every post stands straight and fine
|     In soap and windy weather.
:::

In the evening Professor Abel sat at the edge of the ring and laid two playing cards on the floor, first one, then the other. For a post, he said, it is the same whether 6 comes before 7 or 7 before 6. For somebody who is reading, it is not. Magnus took two cards too, turned them round once and looked at Alice, as if he had just told her something. Can the order of two things say what a third one is?

## The mathematical secret

> **Neighbours in counting:** $\gcd(k,k+1)=1$, because a common divisor of both numbers also divides their difference 1.
>
> **Theorem:** the $m$ edges of a connected graph can be given the numbers $1,2,\dots,m$ so that at each vertex with at least two edges the numbers have no common divisor except 1.
>
> **The way to do it:** walk along edges that have no number and count on. If you are stuck, begin again at a vertex where you have been and which still has an edge without a number.
>
> **One walk along all edges, each once:** this is possible only if at most two vertices have an odd degree.

Here $\gcd$ means the greatest common divisor, and $\gcd(6,7)=1$ says that 6 and 7 are coprime. Connected means that one can go along edges from each vertex to each other one. The theorem says that a numbering exists, and the walk also finds it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| 6 and 7 | Two columns without a common row | A pair of numbers that is always good |
| In on $j$, out on $j+1$ | Magnus on the rope | To give each post its pair |
| The first visit | The pencil in the moustache | One moment is enough for the whole proof |
| The beginning | Number 1 is never washed | The one post that needs its own reason |
| One piece | Two triangles for children | To see where the walk ends |
| Even and odd | Four odd posts, two walks | To know how often one climbs up |

## Think about it

1. Magnus begins at E and goes to B, to A, to D and back to E. Where can he climb up now? Finish the numbering.
2. A ring with three posts and three ropes gets the tags 2, 3 and 4, because the 1 is lost. Is there a good way to hang them up?
3. In another ring each post has an even number of ropes. Magnus walks until he is stuck. At which post does he climb down?

::: {.answers}
**Answers.** 1. The ropes EB, BA, AD, DE have 1, 2, 3, 4. Free ropes are left at B, C and D, and he has been at B and D. From B he goes to C with 5 and on to D with 6, and there he is stuck. Then he goes from C to the bell with 7. 2. No. Each two ropes meet at a post which has no others, and 2 and 4 are both washed on day 2. The reason of the tale breaks at the first post: without the 1 nothing holds it. 3. At the post where he began. When he comes to any other post, he has used an odd number of its ropes there: two for each earlier visit, and one now. Their number is even, so one rope is still free.
:::

## History notes

**The remark in brackets.** On 18 July 1991 the task of this tale stood first on the second page of the 32nd International Mathematical Olympiad. The pupils had four and a half hours for three problems. Under the problem there is a long remark in brackets. It explains what a graph is, with vertices and edges, and what it means that it is connected. So a pupil did not need to know a theory of graphs. The paper asks for a proof that a numbering is possible. Nothing in it says that it is a good idea to go for a walk.

*Source: 32nd International Mathematical Olympiad 1991, English paper, second day, imo-official.org.*
