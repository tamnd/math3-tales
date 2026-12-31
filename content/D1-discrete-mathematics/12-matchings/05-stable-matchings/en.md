---
title: Nobody Wants to Swap
form: 2
quote: "I was her third choice, and I have had it framed."
by: "The drummer"
---

The programme for Friday evening had been printed, and it was already wrong. The clerk had made three duets out of three singers and three players: Rosa and the harp, Clara and the flute, Bruno and the drum. Everybody had a partner, nobody was left over, and he had even thought of the stamp THIS IS DONE.

At noon he looked for Clara, and she was gone. The harpist was gone too. From behind the kitchen one could hear a harp, and somebody was singing to it, and it sounded very content.

## What the clerk had not asked

Until now he had only asked who *could* do what. That was enough for soup and for camp beds. But here everybody could sing with everybody, and the trouble was what they *liked*. So Alice went round with a sheet of paper, and each of the six wrote down the three people on the other side in order, the best one first.

| | First wish | Second wish | Third wish |
| --- | --- | --- | --- |
| Rosa | harp | flute | drum |
| Clara | harp | flute | drum |
| Bruno | flute | drum | harp |
| the harpist | Bruno | Clara | Rosa |
| the flute player | Clara | Rosa | Bruno |
| the drummer | Clara | Rosa | Bruno |

Now one could see what had happened. The clerk had given Clara the flute, but she liked the harp better. The harpist had got Rosa, but she liked Clara better. So these two needed only to look at each other. A pair of this kind *blocks* the plan: both of them would rather have each other than the partners that they have been given.

![Figure 1. The plan of the clerk. The dashed line shows the pair that runs away.](figs/01-en.svg)

It does not matter that Bruno would have liked the flute better than the drum. The flute player likes Clara better than Bruno, and she would send him back. For running away one needs two.

A plan without any such pair is called *stable*. That does not mean that everybody is happy. It means that nobody finds anybody to swap with.

## Six programmes

With three singers and three players there are only $3\cdot2\cdot1=6$ possible programmes. Oliver wrote them all down and looked for the pairs that run away. In four of them he found at least one.

![Figure 2. All six programmes. The dashed lines show the pairs that block a programme. Two programmes have none.](figs/02-en.svg)

So it could be done. But next year there would be ten singers and ten players, and that makes $3\,628\,800$ programmes. And there was something worse. With other wishes, there might be a pair that runs away in *each* of the six. Who could say that there is always a stable plan?

One could begin with some plan and put it right. If Clara and the harp run away, one lets them, and joins the two who are left. Then perhaps another pair runs away, and one lets those go too. But Oliver had once tried to put a tablecloth straight like that, and it had gone round in a circle.

## Perhaps

"We must not say yes too early," said Alice.

She invented a rule for the afternoon. The three players sit in three rooms. The singers stand in the corridor. Each singer who has no partner knocks at the door of the player whom he or she likes best, among those who have not yet said no. The player may give two answers only, *no* or *perhaps*. If several singers have asked, the player says perhaps to the best one of them and no to the others. And if later a better one knocks, then the player takes back the perhaps, and it turns into a no. A no is for ever.

| Round | Who knocks | Who has a perhaps afterwards | Who gets a no |
| --- | --- | --- | --- |
| 1 | Rosa and Clara at the harp, Bruno at the flute | Clara, Bruno | Rosa |
| 2 | Rosa at the flute | Clara, Rosa | Bruno |
| 3 | Bruno at the drum | Clara, Rosa, Bruno | nobody |

In the first round Bruno was pleased, for he had a perhaps from the flute. In the second round Rosa came to the same door, the flute player liked her better, and Bruno stood in the corridor again. He went to the drum. Now there was nobody left in the corridor, and each perhaps became a yes. Five questions had been enough.

![Figure 3. Three rounds in the corridor. A solid line is a perhaps, a dashed line is a no.](figs/03-en.svg)

*Clara and the harp, Rosa and the flute, Bruno and the drum.* It was one of Oliver's two programmes.

## Why it always works

Was that luck? The clerk had been lucky once before in his life, and he did not trust it. He wanted to know three things.

*Does it come to an end?* No singer knocks twice at the same door, because a no is for ever. Three singers and three doors make at most $3\cdot3=9$ questions. For ten and ten it is at most $100$, and not three million.

*Can somebody be left in the corridor for good?* A player who has once been asked always has somebody with a perhaps. The person may change, but the place is never empty again. Suppose that Bruno had heard a no at all three doors. Then all three players would have somebody else. But there are only two other singers. So this cannot happen.

*Can a pair run away in the end?* Look at Rosa. She likes the harp better than the flute, which she got. But then she knocked at the harp *before* she went to the flute, and she got a no. Why did she get it? Because the harpist had somebody whom she liked better. And a player changes only when somebody better knocks. So at the end the harpist still has somebody whom she likes better than Rosa, and she will not run away with her.

This was the reason, and it had nothing to do with these six people. The singers go down their lists, from the best wish to the next. The players go up theirs. If a singer would like to have another player, then the singer has been there, and that player has gone up since.

![Figure 4. The wishes after each round. The singers go down, and the players go up.](figs/04-en.svg)

::: {.verse}
**Perhaps**

| I knocked where I should like to stay.
|     "Perhaps," the harpist said.
| It is a word on which to stand,
|     But not to go to bed.
|
| A better singer climbed the stairs,
|     And my perhaps was gone.
| I said good evening to them both,
|     And so I wandered on.
|
| And if I look back from the drum
|     And wish I were next door,
| I know that she who sent me off
|     Likes someone else much more.
:::

## Who knocks?

The flute player had been listening. "And why do *we* sit in the rooms?"

It was a fair question, so they did it again the other way round. Now the players went from door to door, and the singers said no or perhaps. The harpist went to Bruno, and the flute player and the drummer both went to Clara. She kept the flute, and the drummer went on to Rosa. After four questions all was settled, and it was the *other* programme on Oliver's sheet.

| | If the singers knock | which wish that is | If the players knock | which wish that is |
| --- | --- | --- | --- | --- |
| Rosa | flute | second | drum | third |
| Clara | harp | first | flute | second |
| Bruno | drum | second | harp | third |
| the harpist | Clara | second | Bruno | first |
| the flute player | Rosa | second | Clara | first |
| the drummer | Bruno | third | Rosa | second |

![Figure 5. The two stable programmes. The numbers say which wish each of the six got.](figs/05-en.svg)

Each singer did better when the singers knocked, and each player did better when the players knocked. Both programmes are stable, and nobody runs away from either. But they are not the same for everybody. One would think that it is pleasant to sit in a room and to be asked. It is better to stand in the corridor and ask.

This too is no accident. Call a player *possible* for a singer if they are together in at least one stable plan. The claim is that no singer ever hears a no from a possible player. Suppose that it did happen, and look at the very first time. The harpist, say, sends Rosa away because of Clara, although Rosa and the harp are together in some stable plan. In that plan Clara has another player, who is therefore possible for her. But Clara has not yet had a no from any possible player, because Rosa's no was the first of this kind. She has been going down her list, and now she is at the harp. So she likes the harp better than any other player who is possible for her. And the harpist likes Clara better than Rosa. So in that plan Clara and the harpist would run away together, and it was not stable. Therefore the first no of this kind never comes. Those who knock get the best that a stable plan can give them.

They tossed a coin, and the players won. So the programme had to be printed for the third time.

## Aunts without sides

In the evening the three aunts moved to the inn, where two rooms had become free, each with two beds. The fourth guest was their cousin, who snored. All three put him in the last place. For the rest the eldest aunt liked the second one best, the second one liked the youngest best, and the youngest liked the eldest best.

One of them has to share with the cousin. But each aunt is the first wish of another aunt. If it is the eldest who has the cousin, then the youngest would rather be with her than with the second aunt. The eldest would rather be with anybody than with the cousin. So those two run away. It is the same if the second or the youngest aunt has the cousin. There are three ways to fill the rooms, and none of them is stable.

![Figure 6. The three aunts and the cousin. The arrow shows whom each aunt likes best. Whoever has the cousin is wanted by somebody else.](figs/06-en.svg)

One cannot knock here, because nobody knows who should stand in the corridor. The proof needed two sides once more. The aunts moved back and forth between the rooms until half past ten, and then they all slept in one of them, and the cousin had the other.

## The road so far

![Figure 7. From two people behind the kitchen to a plan that nobody leaves.](figs/07-en.svg)

The duets went well. The clerk did not even need his second stamp. He wrote *Rosa and the drum* into his book and, since she asked him to, a certificate for the drummer.

On Saturday, before the feast, the guests wanted to go out on the lake. There were rowing boats, each for two people. Nobody wanted to sit in a boat with a stranger, and this time there were neither singers nor players, neither people nor jobs. There were sixteen guests, and some of them knew each other. Alice thought of the ring of five and of the aunts, and she did not feel well about it. If there are no sides at all, is there still an obstacle that one can see?

## The mathematical secret

There are $n$ people on each side, and each has an order of wishes for all the people on the other side.

> **Blocking pair:** two people who are not partners in a plan, and who both like each other better than their own partners.
>
> **Stable matching:** a perfect matching without a blocking pair.
>
> **The method of Gale and Shapley:** each person on the first side who has no partner asks the best one who has not said no yet. A person on the second side keeps the best one who has asked so far and says no to the others.
>
> **Theorem of Gale and Shapley:** the method ends after at most $n^2$ questions, and the result is a stable matching. So there is always a stable matching.
>
> **Who asks has the advantage:** each person who asks gets the best partner that he or she has in any stable matching.

The method is also called **deferred acceptance**, because each yes is put off until the end. If there is only one kind of people, who are to form pairs among themselves, there can be lists of wishes without any stable matching.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Blocking pair | A harp behind the kitchen | To see why a plan will not last |
| Stable matching | Nobody finds anybody to swap with | A plan that needs no guards |
| No or perhaps | Three doors and a corridor | To find a stable plan with few questions |
| Down and up | The singers go down, the players go up | The proof that nobody runs away |
| Who knocks | The drummer's certificate | To ask who made the rules |
| The aunts | Three arrows in a ring, and a cousin who snores | To remember that it takes two sides |

## Think about it

1. Two singers A and B both like x better than y. The player x likes B better than A, and the player y likes A better than B. Let the singers knock. What comes out? What comes out if the players knock?
2. All singers have different first wishes. How many questions are asked if the singers knock?
3. In a programme with ten singers and ten players a singer got her tenth wish by knocking. How many noes did she hear? Is it possible that a second singer also got her tenth wish?

::: {.answers}
**Answers.** 1. Both knock at x. B gets a perhaps, A gets a no and goes to y. So the result is A and y, B and x. If the players knock, x goes to B and y goes to A, and the result is the same. This is the only stable plan here. 2. As many as there are singers, one for each. Nobody hears a no. 3. Nine noes. When she got the last one, nine players had somebody else, and these are all the other nine singers. The tenth player is asked for the first time by her, and with that all are placed and the knocking ends. So no other singer can have got as far as a tenth door.
:::

## History notes

**Ten women and ten men.** David Gale and Lloyd Shapley described the method in 1962 in a short paper. Their example was not music but marriage, with ten women and ten men. In the United States young doctors had been placed in hospitals by a central office since the early 1950s. In 1984 Alvin Roth found that its rules were closely related to those of Gale and Shapley, and that the hospitals had the advantage. In the 1990s he helped to write new rules, by which the doctors ask. In 2012 Roth and Shapley received the prize in economic sciences in memory of Alfred Nobel.

*Source: The Royal Swedish Academy of Sciences, "Stable matching: Theory, evidence, and practical design", information for the public, 2012, nobelprize.org.*
