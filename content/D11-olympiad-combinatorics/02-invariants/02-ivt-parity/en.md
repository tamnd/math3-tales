---
title: Seven Cups, Two Hands
form: 2
quote: "I have been turned over forty times today, and I still could not tell you which end of me is the roof."
by: "The seventh cup from the left"
---

There is a correct way to carry two cups of tea, and that is one in each hand. This is also the only thing that one needs to know for the game on the long table. Its owner, a man with a grey waistcoat and a sleeve full of crumbs, showed it to a crowd on the pier, and in the first row stood Alice and her friend Oliver. Seven cups stood in a line. Six were upside down, and the first one stood upright. The man took two cups at a time and turned them both over. Clack, clack, clack, three moves, and all seven stood upright. People clapped. Then he turned all seven upside down and invited the crowd to do it after him. Only one cup was different, he said, and who would be troubled by one cup?

Nobody was troubled. But can it still be done?

## The rule of the two hands

Seven cups stand upside down. In each move one turns exactly two cups, any two: what was upside down then stands upright, and what stood upright is then upside down. One may make as many moves as one likes, and one may take the same cup as often as one likes. In the end all seven are to stand upright.

![Figure 1. The start and the goal. In each move exactly two cups are turned over. U is an upright cup, and D is a cup that is upside down.](figs/01-en.svg)

Do try it. Seven cups are best, but seven coins will do, with heads for "upright". Give it five minutes, and write down after each move how many cups stand upright.

Oliver took cups $1$ and $2$, then $3$ and $4$, then $5$ and $6$. Six stood, and only the seventh was upside down. So near! He turned the seventh, and because he needed a second cup for his other hand, he took the sixth with it. Now the seventh stood and the sixth was down. He turned the sixth together with the second, and then the second was down.

![Figure 2. Oliver's five moves. Two rings in a row show which cups he turns next. From the third move on, one cup is always left over.](figs/02-en.svg)

"Do it faster," called somebody. "Begin from the other end," called somebody else. A gentleman offered to chat with the last cup until it forgot itself and stood up. Oliver tried it fast and he tried it from the other end. The last cup kept changing its place, but there always was a last cup.

## What two hands can do to a number

The list of numbers that Oliver had written down was $0,2,4,6,6,6$. Alice did not look at the cups any more. She looked at this list, and she asked what a single move can do to the number of upright cups. There are only three cases, whichever two of the seven one picks up.

| The two cups before | The two cups after | The number of upright cups |
|---|---|---|
| both upside down | both upright | goes up by $2$ |
| one upside down, one upright | one upright, one upside down | stays the same |
| both upright | both upside down | goes down by $2$ |

![Figure 3. The three kinds of moves, before and after.](figs/03-en.svg)

So each move changes the number by an even amount, if it changes it at all. The number begins at $0$, and $0$ is even. Then it is even after the first move, and after the second, and after the thousandth. But $7$ is odd.

![Figure 4. The numbers from 0 to 7 as stepping stones. Each jump is two stones long, so from 0 one never comes to 7.](figs/04-en.svg)

A thing that no allowed move changes is called an **invariant**. This one is the **parity** of the number of upright cups, that is, whether the number is even or odd. It does not matter how fast one is, or from which end one begins. With six cups upright Oliver was only one cup short, and two hands cannot bring him that one cup.

::: {.verse}
**Clack**

| Two sleepers wake, and that makes two,
|     Two wakers go to bed.
| One's up, one's down: when you are through,
|     The other's up instead.
|
| By twos you climb from nought to six,
|     By twos you may go back.
| But seven lies beyond such tricks,
|     However loud you clack.
:::

## The one cup that troubled nobody

And how did the man do it? He did not cheat with his hands. At his start one cup was already upright, and $1$ is odd. From $1$ two hands go to $3$, to $5$ and to $7$. He obeyed the same rule as everybody else, but he began on the other stones.

One can see it best with three cups. They can stand in eight different ways. Draw a line between two of these states if one move leads from one to the other.

![Figure 5. All eight states of three cups, with U for upright and D for upside down. The lines are the moves. The map has two parts, and no line joins them.](figs/05-en.svg)

On the left are the states with an even number of upright cups, and on the right those with an odd number. Inside each part one can go from every state to every other, here even in one move. Between the parts there is nothing. So "only one cup was different" was quite true, and that cup puts the man on the right half of the map.

## Hands that are shaken

A count that changes by an even amount turns up where nobody has put out any cups. At the door of the hall there are five guests. Ada shakes hands with Ben, with Cleo and with Dan, and Ben with Cleo as well. Emil shakes hands with nobody. Ask each guest how many hands he has shaken, and you get $3,2,2,1,0$. Two of these numbers are odd. Could it happen that exactly three guests, or exactly one, have shaken an odd number of hands?

Give each guest a cup in your mind, and put it upside down. Whoever shakes a hand turns his cup over. An upright cup then means "an odd number so far". But a handshake always needs two people, so with each handshake exactly two cups are turned.

![Figure 6. Four handshakes among five guests, drawn as lines. Beside each guest stands his number of handshakes. The upright cups, marked U, belong to Ada and Dan.](figs/06-en.svg)

That is our game. The number of upright cups begins at $0$ and stays even. So at each party in the world the number of guests who have shaken an odd number of hands is even, and it does not help them to come late or to shake hands twice.

## When the count has nothing to say

Now change the rule a little. In each move one turns exactly *three* cups. Oliver expected another "never", because the answer had been so nice the last time. So let us look at the kinds of moves again.

| Cups that go from down to up | Cups that go from up to down | The number of upright cups |
|---:|---:|---|
| $3$ | $0$ | goes up by $3$ |
| $2$ | $1$ | goes up by $1$ |
| $1$ | $2$ | goes down by $1$ |
| $0$ | $3$ | goes down by $3$ |

Now each move changes the number by an odd amount. It is even, then odd, then even, in turn. So parity does not stay, and after an odd number of moves seven upright cups are not forbidden. This is not yet a proof that it works. One must still do it. One move gives three upright cups, and after two moves the number is even, so one needs at least three. Three are enough: turn cups $1,2,3$, then $1,4,5$, then $1,6,7$. The first cup is turned three times and each other cup once.

![Figure 7. Seven cups, three at a time. After three moves all of them stand upright.](figs/07-en.svg)

So parity can still tell something about the number of moves. For eight cups this number must be even. Two moves turn at most six cups, and that is not enough, so eight cups need at least four moves. Four are enough: $1,2,3$, then $1,2,4$, then $1,2,5$, then $6,7,8$.

How does one recognise a problem of this kind? One counts something, and each move changes the count by an even number. Then two questions are all that is needed: is the count even at the start, and is it even at the goal?

## The road so far

Alice pinned her table with the three kinds of moves on the wall. The man in the grey waistcoat read it and sighed. He said that he had lived from that trick for eleven years, and now he would have to learn another. But he sounded more like somebody who has waited a long time for a visitor.

![Figure 8. From one cup too many to an invariant, and to two places where it helps or keeps silent.](figs/08-en.svg)

::: {.verse}
**The Last One Down**

| Six stand upright, and one does not.
|     How near it seems! And yet
| As near as this is what you've got
|     And all you'll ever get.
|
| Begin with one that stands, my friend,
|     And three such moves will do.
| Begin with none, and in the end
|     One lies face down for you.
:::

Under the last cup, when he put it away, there sat a lizard. It was red. A yellow one came out from behind the teapot, the two met beside the sugar bowl, and when they parted both of them were blue. In a glass box under the table, the man said, there were some more. If they go on meeting like this, will they all be of one colour some day?

## The mathematical secret

> **If each move changes a count by an even number, the count stays even for ever or odd for ever. So from an even count one never comes to an odd one.**

Let $u$ be the number of upright cups before the move. Suppose $k$ of the two cups are upright, where $k$ is $0$, $1$ or $2$. After the move these $k$ are down, and the other $2-k$ are up:

$$
u_{\text{new}}=u-k+(2-k)=u+2-2k
$$

One reads it so: to the old number one adds $2-2k$, and this is $2$, $0$ or $-2$. So the parity stays. With three hands the same calculation gives $u+3-2k$, and this changes the parity each time.

The box speaks about "never" only. If both counts are even, one still has to find the moves.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Parity as an invariant | Stepping stones, and each jump is two stones long | To show that seven cups never all stand |
| Kinds of moves | Two sleepers, two wakers, or one of each | To check all moves without playing them |
| The start decides | One cup that was upright already | To see why the same rule can once say yes and once no |
| Two at each handshake | Guests with cups | The number of guests with an odd count is even |

## Think about it

1. Five cups stand upside down, and each move turns exactly four of them. Can all five stand upright in the end? And what about six cups, four at a time?
2. Ten cups stand in a row, upright and upside down in turn, beginning with an upright one. Each move turns two. Can one make all ten stand upright? Can one make all ten lie upside down?
3. At a party there are seven guests. Each of them says that he has shaken exactly three hands. What do you think of that?

::: {.answers}
**Answers.**

1. Five cups: no. If $k$ of the four cups are upright, the count changes by $4-2k$, an even number, and $5$ is odd. Six cups: yes, in three moves. Turn $1,2,3,4$, then $1,2,3,5$, then $1,2,3,6$. The first three cups are turned three times each, the others once.
2. No, both times. At the start five cups are upright, and $5$ is odd. The goals $10$ and $0$ are both even.
3. Somebody has counted wrongly. All seven numbers would be odd, and seven guests are an odd number of guests. The number of guests with an odd count is always even.
:::

## History notes

**What a philosopher said about the cups.** In the first century the Roman writer Seneca wrote to his friend Lucilius about word games that sound like proofs. He compared them with the "juggler's cup and dice, in which it is the very trickery that pleases me". Then he went on: "But show me how the trick is done, and I have lost my interest therein." So there were jugglers with cups nearly two thousand years ago. Of our game one may think the opposite. Clever hands can be seen in many places, but this trick becomes worth a tale only when somebody shows why it cannot be done.

*Source: Seneca, Moral Letters to Lucilius, letter 45, translated by Richard M. Gummere, en.wikisource.org.*
