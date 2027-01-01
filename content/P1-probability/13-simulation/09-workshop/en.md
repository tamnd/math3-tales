---
title: Real Peas, Real Coins
form: 2
quote: "The pancake is not for eating. It is being measured. Guests who are hungry may measure the toast."
by: "Note on the kitchen door of the hotel"
---

At seven in the morning the kitchen of the hotel was warm, and Bodmur had put everything on the long table: a coin, a bag of dried peas, a baking tray, a cup with ten slips of paper, and one pancake. The coin had been under the wardrobe of room $4$. The paper tiger leaned on the sugar bowl and had the morning off.

For eight evenings Alice and Oliver had let a machine play the part of chance. Today real things take their turn. Each experiment has a size that fits on a table, and each takes about a quarter of an hour. Where the text speaks of "one morning", the numbers again come from the machine, so that anybody can check them. The start is the time on the clock: $800$ for the coin, $745$ for the peas and $700$ for the fences. Your numbers will be different.

## The laboratory

### First experiment: a page from your head

You need two sheets of paper, a pencil and a coin. Write one hundred throws on the first sheet without a coin, H for heads and T for tails, so that they look as real as you can make them. Take your time. Then throw the coin a hundred times and write the results on the second sheet.

Before you count, guess for each sheet: how long is the longest row of alike letters?

Oliver invented a page too, and he had learned something on the evening before. He counted his heads and even took care that they were not exactly $50$.

| | Oliver's page | Thrown, one morning | What is usual for an honest page |
|---|---:|---:|---|
| Heads | 49 | 50 | mean 50, standard deviation 5 |
| Changes from one letter to the next | 65 | 42 | mean 49.5, standard deviation 5 |
| Longest row of alike letters | 4 | 8 | from 5 to 9 on 885 of 1000 pages |

Oliver's number of heads is good, and his changes are more than three standard deviations too many.

The longest row can even be calculated, without a coin. Take all pages whose longest row is at most four. With $1$, $2$, $3$ or $4$ letters these are all pages, $2$, $4$, $8$ and $16$. A longer one ends with a row of one, two, three or four alike letters. Cut this row off, and a shorter page of the same kind remains. Back again there is only one way: the row must begin with the letter that the shorter page does not end with. So each number is the sum of the four before it: for five letters $16+8+4+2=30$. That is right, for of the $32$ pages only HHHHH and TTTTT are missing. If one adds on like this up to $100$ letters and divides by the number of all pages, $2^{100}$, one gets $0.028$.

![Figure 1. How many of 1000 honest pages with 100 throws have this longest row. Rows of four or less are rare: 28 pages of 1000.](figs/01-en.svg)

Now give both sheets to a friend, mixed up and without a word. The friend does not know the coin, but only one rule, fixed beforehand: the sheet with the longer row is the real one. How often is the friend right? Play it with the whole family, and then look under "Answers".

### Second experiment: how large is a pancake?

There is a formula for a circle. For a pancake that somebody has turned with a fork there is none. Bodmur's tray is $30$ centimetres long and $20$ wide, so it has $600$ square centimetres. Lay a sheet of paper in your tray, put the pancake on it, draw its edge with a pencil, and put it back on the plate. You need the outline only.

If a hand throws the peas, it has favourite places. So let the cup choose. It holds ten slips with the digits $0$ to $9$. Draw a slip, read it, put it back and shake. Two digits say how far to the right a pea lies, in hundredths of the length, and two more say how far back. The part of the peas that lies inside the outline, times $600$, is an estimate of the area. Alice and Oliver put down one hundred peas, and for these one has to draw $400$ slips. At your table $25$ peas are enough, with $100$ slips.

*Can one do better with the same hundred peas?* Alice drew ten columns and ten lines on the paper. That makes $100$ small fields of $3$ by $2$ centimetres. Each field gets exactly one pea, and the cup chooses only its place inside the field: one digit to the right, one digit back. For $25$ peas draw five columns and five lines. Then the fields are $6$ by $4$ centimetres, and $50$ slips are enough.

![Figure 2. The outline of the pancake in the tray. On the left 100 loose peas, on the right one pea in each field.](figs/02-en.svg)

| One morning, 100 peas | Loose | One in each field |
|---|---:|---:|
| Peas inside the outline | 40 | 39 |
| Area in square centimetres | 240 | 234 |
| Usual deviation of the method | 30 | 12 |

Alice had drawn her outline from a rule, so that the true area could be calculated: it is $257$. Both ways gave too little on this morning, and the loose peas even came a bit nearer. But one morning does not tell which way is better. The last line of the table does. It was calculated from the true outline. With $25$ peas it would be $59$ and $33$. There is a reason for the difference. A field that lies wholly inside always gives a hit, and a field that lies wholly outside never does. Luck can only play in the $29$ fields through which the edge runs. With loose peas it plays with all hundred.

For your own pancake you do not know the true area. You can count it on squared paper, or bake a round one and use the formula.

### Third experiment: twenty fences

On the sixth evening Bodmur wanted to know on how many rounds the bowl of milk is emptied. A round is three nights. The tiger is in the garden on the first night with the chance $\frac25$. After a night in the garden it stays there with the chance $\frac12$, and from another place it comes to the garden with the chance $\frac13$. If it is in the garden on at least one of the three nights, the milk is gone. The true chance is $\frac{11}{15}=0.733$.

The slips can play this as well. On the first night the digits $0$ to $3$ mean garden. After a night in the garden $0$ to $4$ mean garden. After a night elsewhere $1$ to $3$ mean garden, $4$ to $9$ mean elsewhere, and with $0$ you draw again. Play $20$ rounds; that is a little more than $60$ slips. Calculate the mean and the fence, the mean give or take $1.96$ standard deviations of the mean. It will reach about $0.2$ to each side. If five people put their rounds together, they have $100$ rounds, and the fence is less than half as wide. A fence is good if the true chance lies in it. Twenty fences from $100$ rounds each would need more than $6000$ slips, so here the machine helps.

*Now each fence gets four times as many rounds. Will fewer of the twenty fences miss the true chance?* Decide before you go on.

::: {.play #twenty-fences}
![Figure 3. Twenty fences, each from 100 rounds, from the start 700. The line stands at 11/15.](figs/03-en.svg)

On paper: count in the picture how many of the twenty fences do not touch the line. Then write down your guess for twenty fences from 400 rounds each, and for twenty from 1600 rounds each. What the machine found is under "Answers", after the puzzles.
:::

## Puzzles

1. A wheel has seven teeth, and the start is $1$. One machine multiplies by $3$, another by $2$. After how many turns is each of them back at $1$? Which one would you take?
2. Two suitcases are carried up. Each needs a time between $0$ and $12$ minutes, all times equally likely, and the two are independent. The guest waits until both have come. Oliver uses two fair numbers for this and takes the later time. How does one get such a time from a single fair number? Try $u=0.49$.
3. Can one fair number throw two dice at once? Try it with $u=0.7712$.
4. Three places have the chances $\frac12$, $\frac13$ and $\frac16$. Break three pieces of spaghetti of equal length so that at most two places share each piece. (Tomato sauce helps with the colours.)
5. The cup with the slips has fallen down, and the cat has the slips. You still have an ordinary die. How do you get digits from $0$ to $9$ that are all equally likely? How many rolls does a digit cost on the average?
6. The errors of a teacup to the right and ahead are independent and follow the hill with the mean $0$ and the standard deviation $1$ millimetre. How many of $1000$ cups stand more than $2$ millimetres from the middle, and to the right and ahead of it as well? You may use $e^{-2}=0.135$.
7. A corridor has only two rooms, with tags of the weights $1$ and $3$. The paper guest walks by the rule of the seventh evening. To save paper, Oliver writes down a room only when the guest has moved. Which shares does he get, and which would be right?
8. An honest machine takes twenty independent tests. Each of them catches an honest machine in $5$ of $100$ cases. How likely is it that at least one test catches it?
9. Oliver throws a fair coin until for the first time he has more heads than tails. Then he stops and writes down the share of heads. He does this on many mornings. Is the mean of his shares near $\frac12$?

::: {.answers}
**Answers.**

1. Times $3$ gives $1,3,2,6,4,5$ and then $1$ again, after six turns. Times $2$ gives $1,2,4$ and is back after three turns. The first one visits all the numbers from $1$ to $6$, so take that one, if you need a machine this small. Neither of them can show $0$, for from $0$ it would never get away.
2. Both have come within $t$ minutes with the chance $\frac t{12}\cdot\frac t{12}$, since they are independent. This is the curve, and one reads it backwards: $\left(\frac t{12}\right)^2=u$ gives $t=12\sqrt u$. For $u=0.49$ it is $12\cdot0.7=8.4$ minutes.
3. Yes. Multiply by $36$ and keep the whole number: there are $36$ equally likely results from $0$ to $35$, as many as pairs of dice. Here $36\cdot0.7712=27.76$ gives $27$. Divide by $6$: $27=4\cdot6+3$. With $1$ added to both, the dice show $5$ and $4$.
4. Each piece has the length $\frac13$. The first holds $\frac16$ for the third place and $\frac16$ for the first place. The first place still needs $\frac13$ and fills the second piece. The second place fills the third one. For a throw one takes each piece with the chance $\frac13$ and then a point on it.
5. Roll the die, and roll again as long as it shows $6$. This gives one of five equally likely numbers. A second roll decides, by odd or even, between $0$ to $4$ and $5$ to $9$. The first step costs $\frac65$ rolls on the average and the second one $1$, together $2.2$.
6. About $34$. A distance of more than $2$ has the chance $e^{-2^2/2}=e^{-2}=0.135$. The direction is independent of the distance and prefers nothing, so a quarter of these cups stand to the right and ahead. $1000\cdot\frac{0.135}4$ is about $34$.
7. He writes $1,2,1,2,\dots$ and gets one half for each room. The right shares are $\frac14$ and $\frac34$. The guest leaves the heavy room only seldom, and those are the evenings that Oliver leaves out. An evening on which he stays counts too.
8. It passes all twenty with the chance $0.95^{20}=0.36$. So at least one test catches it with the chance $0.64$. Whoever makes many tests must expect a few alarms.
9. No. When he stops, there are more heads than tails, so each share is larger than $\frac12$, and the mean is larger too. With the chance $\frac12$ he stops after one throw with the share $1$, with the chance $\frac18$ after three throws with $\frac23$. (He stops at some time with the chance $1$: that is the walk on the street of Chapter 12.) For the mean one adds up, over all possible ends, the chance times the share: $\frac12\cdot1+\frac18\cdot\frac23+\frac1{16}\cdot\frac35+\dots$ The sum is $\frac\pi4=0.785$; here we take it on trust. The coin is fair, but the rule stops the throwing just when heads are ahead.

*The friend.* Against Oliver's page the friend is right if the thrown page has a row of five or more, and this has the chance $0.972$. If the inventor has dared a row of five, the thrown page needs at least six, and the chance is $0.81$. With an invented row of six it is only $0.54$, because then a tie is often the result.

*The twenty fences.* For $100$ rounds only the fence $8$ misses the line. With more rounds this happened:

![Figure 4. Twenty fences each from 100, 400 and 1600 rounds, all from the start 700. The fences that miss are orange. Fences 10 and 16 in the middle end just beside the line.](figs/04-en.svg)

| Rounds for each fence | 100 | 400 | 1600 |
|---|---:|---:|---:|
| Give or take, on the average | 0.085 | 0.043 | 0.022 |
| Fences that miss, of these 20 | 1 | 4 | 1 |
| Fences that miss, of 100 in the long run | 4.4 | 5.5 | 4.8 |

With four times as many rounds a fence is half as wide. But it does not catch the true chance more often, for it was built so that about $95$ of $100$ do. More work gives a narrower fence with the same promise. Four of twenty was bad luck: four or more happen in about $2$ of $100$ mornings.
:::

## The notebook of the chapter

The peas were back in the bag. Alice wrote the eight evenings on one page, and Oliver ate the pancake, which nobody had to measure any more.

| Tale | The question | The way | Picture to remember | Take care |
|---|---|---|---|---|
| Chance from a rule | Where do fair numbers come from? | Multiply and keep the remainder | A wheel with many teeth | Write down the start |
| Read backwards | How does one get a waiting time? | Go to the height $u$ and look down | Guests on the stairs | A right mean is not yet a right law |
| Five places | How does one choose with weights? | Sticks of one length, two colours at most | A sawn walking stick | Lengths must come out exactly |
| What does not fit | What if nobody can read the curve? | A box around it, and keep what lies below | Peas in a drawer | One pays with the peas that are thrown out |
| Two hills | How does one get normal numbers? | A distance and a direction | A cup on its saucer | A sum of twelve has no far ends |
| How wrong? | What is an estimate worth? | The mean, give or take | The fence at $\frac{11}{15}$ | Half the error costs four times the work |
| Only ratios | What if the sum of the weights is unknown? | Ask next door, and sometimes stay | Key tags with lead | The evenings are not independent |
| Too tidy | Is it chance at all? | Squared gaps, or the largest gap | The page from the bath | Passing a test proves nothing yet |

::: {.verse}
**What the Wheel Can Do**

| The wheel has teeth, the wheel has rules,
|     It never takes a chance,
| And yet it brings the tea and makes
|     A paper tiger dance.
|
| It throws the peas, it fills the beds,
|     It sets the cups in place.
| But whether it is right or wrong
|     Is not upon its face.
|
| So write the start upon the wall
|     And tell us, when you're through,
| How far your number may be off,
|     And who has tested you.
:::

## The next door

Then Bodmur came in from the garden with a bowl in his hand. For three nights it had stood outside, full of milk. Now it was empty.

"The tiger has been here," he said, and he was already reaching for the guest book.

Alice asked how sure he was of that. Bodmur thought of the fence and said: eleven of fifteen, for three nights. This was the chance that the bowl is empty if only the tiger drinks from it. Oliver went out and knelt down where the bowl had stood. The prints in the wet earth were as large as a coin, and they led to the kitchen window. There sat the cat Euclid and washed his whiskers.

![Figure 5. The thirteen keys of the volume on the board behind the counter.](figs/05-en.svg)

Behind the counter hang the keys, and on the first thirteen tags Bodmur has written a word for each place where Alice and Oliver have been: *sure?* for the customs house, *news* for the court, *a number* for the ferry, *two at once* for the kite loft, *the walk* for the tower and *on paper* for his own hotel. Everywhere the same two questions helped. How sure are you? And how do you know? The first one wants a number. The second one wants the model behind it, and for this one has to ask who else might like milk.

The train leaves at 4.10, probably. This time no chapter follows, and the last question goes with you in your suitcase. Sooner or later somebody will tell you a number and be very sure of it. What will you ask?
