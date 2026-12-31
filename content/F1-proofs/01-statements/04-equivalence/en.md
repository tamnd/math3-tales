---
title: Two Signs with One Meaning
form: 2
quote: "Two of my passengers agreed with each other today. I have never been so worried."
by: "Vernaxa, in the logbook of the train"
---

The paint was stirred, the board was clean, and nobody knew what to write on it.

The sign that had fallen into the mud belonged to the points behind the crossroads. Points are the short movable rails that send a train to one track or to the other. When they are stuck, a train goes where it should not. Beside them stood a red lamp, and beside the lamp stood the sign that had not fallen. It said: *If the points are stuck, the red lamp burns.*

The lost sign had said the same, Vernaxa explained, but it had begun with the lamp. It was meant for the engine driver. He comes along the line and sees the lamp from far away, but he cannot see whether some rails between the grass are stuck. "Begin with the lamp," she said, "and say nothing that the other sign does not say."

![Figure 1. The points, the red lamp, the sign that still stands and the board without words.](figs/01-en.svg)

Oliver turned the sentence round. *If the red lamp burns, the points are stuck.* Alice shook her head, because that was the converse, and at noon it had been wrong. She left the order as it was and put in two nots. *If the points are not stuck, the red lamp does not burn.* Then they compared their papers and tried each of the four cases on both. In each case the two papers gave the same answer. They shook hands. Two people had found the same thing in two ways, so it had to be right.

Oliver hung up his paper, to see how it looked.

## A driver looks for the fault

A goods train came. The driver saw a red lamp, read the paper, and pulled the brake. He climbed down and examined the points with a magnifying glass, one rail after the other. There was a snail on them. Otherwise they were in excellent order. The lamp burned because Vernaxa was cleaning it, and a lamp is easier to clean when one can see the dirt.

::: {.verse}
**The Driver and the Snail**

| The driver saw the lamp burn red
|     And stopped the train to see.
| "The points are stuck, the paper said,
|     And that is bad for me."
|
| He climbed down, and the points were fine.
|     A snail sat on the rail.
| "I had it on to see it shine,"
|     The guard said to the snail.
|
| The lamp must burn if points are stuck.
|     It may burn if they're not.
| So turn a sign and trust to luck,
|     And this is what you've got.
:::

Let $p$ be *the points are stuck* and $q$ *the red lamp burns*. Here are the old sign and the two papers, with all four cases.

| $p$ | $q$ | The sign $p\Rightarrow q$ | Oliver $q\Rightarrow p$ | Alice $\lnot p\Rightarrow\lnot q$ |
|:---:|:---:|:---:|:---:|:---:|
| T | T | T | T | T |
| T | F | **F** | T | T |
| F | T | T | **F** | **F** |
| F | F | T | T | T |

Look at the last two columns. They agree in each row, and there the handshake was in order. But neither of them agrees with the sign. In the third row, a burning lamp over good points, the sign has kept its word and both papers are false. In the second row it is the other way round, and that is the dangerous row: the points are stuck, the lamp is dark, and the papers find nothing wrong with it. When two people agree with each other, it does not follow that they agree with the sign.

## Turn it round and put in the nots

Oliver had turned the sentence and had put in no nots. Alice had put in the nots and had not turned it. What happens if one does both? *If the red lamp does not burn, the points are not stuck.* It begins with the lamp, as it should. Now it only has to say the same.

| $p$ | $q$ | $\lnot q$ | $\lnot p$ | $\lnot q\Rightarrow\lnot p$ | The sign $p\Rightarrow q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| T | T | F | F | T | T |
| T | F | T | F | F | F |
| F | T | F | T | T | T |
| F | F | T | T | T | T |

The last two columns are the same from top to bottom. A sentence written with letters and signs, like $p\Rightarrow q$, is a **formula**. Two formulas with the same value in each row are called **logically equivalent**, and one writes $(p\Rightarrow q)\equiv(\lnot q\Rightarrow\lnot p)$. The turned sentence with the two nots is the **contrapositive**. This time the check of the examples is a real proof. In the morning, behind each number that was tried there was another one. Here there are four rows and no fifth, whatever $p$ and $q$ may say, and we have looked at all of them.

One can also see it without a table. The driver sees a dark lamp and thinks: if the points were stuck, the lamp would burn. It does not burn, so they are not stuck. In the picture with the rings, "stuck" lies inside "lamp burns". Whoever stands outside the large ring stands outside the small one too.

![Figure 2. The sign as two rings. A point outside the large ring is also outside the small ring.](figs/02-en.svg)

So each "if" has three relatives. The converse and Alice's version, which is called the **inverse**, are equivalent to each other, but only the contrapositive is equivalent to the "if" itself. The number 6 shows it. *If a number is divisible by 4, it is even* is true, and so is *if a number is odd, it is not divisible by 4*. *If a number is even, it is divisible by 4* and *if a number is not divisible by 4, it is odd* both break on 6.

![Figure 3. The sign and its three relatives. Equivalent sentences are joined by a double line.](figs/03-en.svg)

## In small steps

A table needs no idea, but with five letters it has 32 rows. There is another way: change a sentence in small steps, and let each step keep its value.

The first step gets rid of the arrow. The sign is broken only by stuck points and a dark lamp. So it says that *the points are not stuck, or the lamp burns*, and this "or" is false in the same single case. In signs: $(p\Rightarrow q)\equiv(\lnot p\lor q)$. The other steps are smaller. In an "or" the two parts can change places. And two nots, one on top of the other, cancel, for whoever turns round twice looks forward again.

$$\begin{aligned}(p\Rightarrow q)&\equiv(\lnot p\lor q)&&\text{no arrow}\\&\equiv(q\lor\lnot p)&&\text{change places}\\&\equiv(\lnot(\lnot q)\lor\lnot p)&&\text{two nots}\\&\equiv(\lnot q\Rightarrow\lnot p)&&\text{the arrow is back}\end{aligned}$$

![Figure 4. The sentence changes in four small steps, and its value never changes. A dark lamp is a lamp that does not burn.](figs/04-en.svg)

The last step is the first one again. The first step holds for any two statements, so we may put $\lnot q$ for $p$ and $\lnot p$ for $q$. Then it says $(\lnot q\Rightarrow\lnot p)\equiv(\lnot(\lnot q)\lor\lnot p)$, and we read this from right to left. One may also change a part inside a longer sentence, because the rest of the sentence sees only the value of that part, just as the bell sees only the lamps.

Now one can also say what the opposite of an "if" is. Many people would say: *If the points are stuck, the lamp does not burn.* But when the points are not stuck, this sentence and the sign are both true, and a sentence and its opposite are never both true. The opposite is the one case that breaks the sign: *the points are stuck, and the lamp does not burn,* $p\land\lnot q$. It is not an "if" at all.

## The report of the inspector

On the lamp post hung a report about the lamp and the warning bell: *Lamp and bell are not both in order.* Oliver was already writing an order for a new lamp and a new bell.

![Figure 5. The four cases of the lamp and the bell. The report allows three of them, and in only one of the three are both broken.](figs/05-en.svg)

"Not both in order" means that at least one of them is broken. "Neither is in order" would mean that both are. If $a$ says that the lamp is in order and $b$ says the same of the bell, then

$$\begin{aligned}\lnot(a\land b)&\equiv(\lnot a\lor\lnot b),\\\lnot(a\lor b)&\equiv(\lnot a\land\lnot b).\end{aligned}$$

These are the **laws of De Morgan**. When a "not" goes into a bracket, it turns each part, and it also turns "and" into "or" and "or" into "and". The reason fits into one line. "Both" fails as soon as one part fails, and "at least one" fails only when all parts fail. With numbers it is the same: the opposite of *even and greater than 10* is *odd, or at most 10*. The number 4 needs that "or", because it is not greater than 10, but it is not odd either.

With such laws one can calculate with sentences nearly as with numbers.

| Law | With numbers | With statements |
|---|---|---|
| Change places | $3+4=4+3$ | $(p\lor q)\equiv(q\lor p)$, and the same for $\land$ |
| Spread the first kind | $2\cdot(3+4)=2\cdot3+2\cdot4$ | $p\land(q\lor r)$ is equivalent to $(p\land q)\lor(p\land r)$ |
| Spread the second kind | fails: $2+3\cdot4=14$, but $(2+3)\cdot(2+4)=30$ | $p\lor(q\land r)$ is equivalent to $(p\lor q)\land(p\lor r)$ |

In the last row the statements can do something that numbers cannot. The proof looks only at $p$. If $p$ is true, both sentences are true. If $p$ is false, both have the value of $q\land r$. There is no third case. The first kind goes in the same way: if $p$ is false, both sentences are false, and if $p$ is true, both have the value of $q\lor r$.

Alice held the board, and Oliver painted: IF THE RED LAMP DOES NOT BURN, THE POINTS ARE NOT STUCK. The snail had reached the other rail by then and was in no danger.

## The road so far

![Figure 6. What lies on what. The table carries four laws, and two of them together give the contrapositive a second time.](figs/06-en.svg)

::: {.verse}
**Turn It Round**

| Just turn the sign, and you will get
| A thing it has not promised yet.
| Just put in nots: the same mistake.
| Do both at once, for goodness' sake!
|
| When "not" goes through a bracket's door,
| It turns each part, and "and" to "or".
| "Not both are good" will therefore say
| That one is bad, or both, today.
:::

The new sign said the same as the old one and nothing more, and that had been the order. But in the evening the travellers would stand on the platforms, and there hung several signs, each of them true. None of them said from which platform the night train leaves. Can sentences together say something that none of them says?

## The mathematical secret

> **Definition.** Two formulas $A$ and $B$ are **logically equivalent**, $A\equiv B$, if they have the same value in each row of the truth table.
>
> **Contrapositive.** $(p\Rightarrow q)\equiv(\lnot q\Rightarrow\lnot p)$. The converse $q\Rightarrow p$ and the inverse $\lnot p\Rightarrow\lnot q$ are equivalent to each other, and not to $p\Rightarrow q$.
>
> **An "if" without an arrow.** $(p\Rightarrow q)\equiv(\lnot p\lor q)$, and $\lnot(p\Rightarrow q)\equiv(p\land\lnot q)$.
>
> **De Morgan.** $\lnot(p\land q)\equiv(\lnot p\lor\lnot q)$ and $\lnot(p\lor q)\equiv(\lnot p\land\lnot q)$.
>
> **More laws.** $\lnot\lnot p\equiv p$. The parts of "and" can change places and can be grouped in any way, for example $((p\land q)\land r)\equiv(p\land(q\land r))$, and the same holds for "or". Each of the two can be spread over the other. $(p\land p)\equiv p$ and $(p\lor p)\equiv p$.
>
> **Two arrows.** $(p\Leftrightarrow q)\equiv((p\Rightarrow q)\land(q\Rightarrow p))$.

Read $A\equiv B$ as "A is equivalent to B". The sign $\equiv$ is not one more plug for the board. It speaks about two formulas and says that they agree in all rows, while $p\Leftrightarrow q$ is one statement that is true in some rows and false in others.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Equivalent, $A\equiv B$ | Two columns that agree from top to bottom | To replace a sentence by one that is easier to use |
| Contrapositive | The driver under the dark lamp | To prove an "if" from the other end, as Chapter 3 will do |
| Converse and inverse | A handshake over two wrong papers | A warning: agreement is no proof |
| $\lnot p\lor q$ | Not stuck, or the lamp burns | To calculate with an "if" |
| $p\land\lnot q$ | Stuck points and a dark lamp | To know what one must find to refute an "if" |
| De Morgan | The report of the inspector | To take a "not" into a bracket |

## Think about it

1. Write the contrapositive and the converse of "If it is a holiday, the baker sleeps late." Which of the two says the same as the sentence?
2. Do the same with "If a whole number ends in 5, it is divisible by 5." Which of the sentences are true?
3. Write the opposite without a "not" in front of a bracket: (a) "The key is in the pot and the cat is on the roof." (b) "If the kettle sings, the tea is ready."

::: {.answers}
**Answers.** 1. The contrapositive is "If the baker does not sleep late, it is not a holiday", and it says the same. The converse is "If the baker sleeps late, it is a holiday". 2. The sentence is true, and so is its contrapositive, "If a whole number is not divisible by 5, it does not end in 5". The converse, "If it is divisible by 5, it ends in 5", is false, and 10 shows it. 3. (a) The key is not in the pot, or the cat is not on the roof. (b) The kettle sings, and the tea is not ready.
:::

## History notes

**The man with the two laws.** Augustus De Morgan was born in Madura in India in 1806 and lost the sight of his right eye shortly after his birth. He became the first professor of mathematics at University College in London. He liked odd facts about numbers. In 1864 he noted that he had been $x$ years old in the year $x^2$. Here $x$ is 43, because $43^2=1849$, and $1849-43=1806$. The two laws about "not", "and" and "or" bear his name today.

*Source: MacTutor History of Mathematics, "Augustus De Morgan".*
