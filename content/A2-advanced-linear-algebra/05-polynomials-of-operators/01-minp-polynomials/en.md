---
title: Dividing a Recipe
---

::: riddle
| Wherever you start, I leave you with nought,
| and nothing that's shorter can do it.
| If others can too, then divide them by me:
| there won't be a crumb when you're through it.

*Chapter 5. The Shortest Way to Silence*
:::

::: sofar
**The story so far.** The fire doors are closed, and behind one of them four dials of Number Eight go quiet after three beats. The other four never do. Now the Works close for ten nights. Alice has the stethoscope, Oliver owes everybody the washing-up, and nobody knows what the machine is for.
:::

On the shortest day everybody went up.

The lift went four times. Gilmirk went with a suitcase that rattled, Gerdisk went with his notebook, and Forsolk went last but one, because he had counted the others in. Isolka had taken the cracked gauge off the wall and hung it beside Number Eight. "So that she isn't alone," she said. She did not say which of the two she meant. Gessolk put a pot on the stove and a slip of paper against it. *Stir it. Do not let it boil.* Then she had to bend down for the door of the lift, because of the hat.

After that one could hear the water.

"Ten nights," said Dunmirra. She was staying. Somebody had to hold the brake, and she had never liked it upstairs. "Until the shift comes back you may turn the machine by hand, if I am there. But not today. Today there is work." And she gave Alice a card.

It had come down in the last lift. It was from the baker of Red Roof Village, and there was flour on it.

*Cake for the Works. A cube, as large as the tin. One little cube is missing at the corner, because I have to try it. With it a sheet of marzipan, as long and as wide as the tin and one thumb thick. A little cube is missing there too. Both to be cut into fingers, one thumb thick, all of one length and nothing left over. They come in half an hour. Cut them warm, or not at all.*

"The boxes for the fingers are my job," said Dunmirra. She had a pile of sheet tin beside her and a pair of shears. "I need half an hour for them. So I must know now how long a finger is. As long as possible, please. Short boxes are a waste of lids."

"How large is the tin?" asked Oliver.

"He takes the one that is clean."

## Four sizes

On the back of the card the baker had written it down once more, for people who are in a hurry. The edge of the tin was called *x*.

$$\text{cake}=x^3-1,\qquad\text{marzipan}=x^2-1$$

"Those are recipes," said Oliver. "Jar *x* three times... no. One spoon from the jar *x*³, and one spoon of ones is taken away." He knew them from the store of Forsolk.

"But this time *x* is something," said Alice. "It's a tin."

![Figure 1. The cake and the sheet of marzipan, here for a tin of four thumbs. Each has lost one little cube.](figs/1-cake.svg)

"Then we try it," said Oliver. "Let's say four thumbs. The cake is sixty-four little cubes less one, sixty-three. The sheet is sixteen less one, fifteen. If a finger is three thumbs long, I get twenty-one fingers of cake and five of marzipan. Nothing left over. And there's nothing longer that goes into both." He turned to Dunmirra. "Three thumbs."

Dunmirra put the shears to the tin.

"And if five is clean?" asked Alice.

Oliver counted. A hundred and twenty-four and twenty-four. Three did not go into a hundred and twenty-four. "Four," he said. "Then it has to be four thumbs. Wait." Dunmirra took the shears away again. "With seven it's three hundred and forty-two and forty-eight. Six! It's always one less than the tin. One less! Make them one thumb shorter than the tin, whatever comes."

"Do you know that?" asked Dunmirra. "Or have you seen it three times?"

"Three times is a lot," said Oliver.

Alice had turned the card over once more. At the very bottom, across the corner, there was something else. "He's sending gingerbread too," she said. "A sheet as large as the tin, with one little cube *on top*, for the cat. And a bar that's one thumb longer than the tin. The same business, all fingers of one length." She wrote it on the floor: *x*² + 1 and *x* + 1.

"Three thumbs, ten and four. Goes with two," said Oliver. He was fast now. "Five thumbs, twenty-six and six. Two. Seven thumbs, fifty and eight. Two! It's always two."

Dunmirra cut a box of two thumbs. She was quick with tin. It lay there with its lid, and it was a good box.

"And four?" asked Alice.

"Seventeen and five," said Oliver, and then for a while he said nothing. Into seventeen and five goes only one.

"Three times," said Dunmirra. She used the box for her matches.

## Without the tin

"I always asked how large it is," said Oliver. "And each time I got an answer for one tin."

"Then don't ask," said Alice. "Divide the *recipes*. You can do it with numbers when you don't know what they count. How often does the sheet go into the cake?"

"The sheet? Into the cake?" He looked at the two drawings. "Well, one on top of the other. The tin is *x* high and the sheet is one thumb. So *x* times."

"And what's left?"

That was harder. They took sugar cubes from the kitchen of Gessolk, sixty-three and a few times fifteen. Four sheets on top of each other made a tower with a slit in it, because at one corner a little cube was missing in each sheet. In the cake only the topmost of these was missing. So the slit was the rest. It was as deep as the tower less one.

$$x^3-1=x\cdot(x^2-1)+(x-1)$$

"The rest is *x* less one," said Alice.

![Figure 2. The cake is a pile of sheets and one finger more. The finger fits in the slit at the corner, and it is one thumb shorter than the tin.](figs/2-divide.svg)

"One less than the tin!" said Oliver. "There it is! But who says that the rest is the answer?"

Euclid had sat down between the sugar tower and the matchbox. He looked from the one to the other.

"Whatever goes into both of them," said Alice slowly, "goes into the cake, and it goes into *x* sheets. So it goes into what's left. It can't help it. No finger can be longer than the rest."

"But perhaps shorter. Now the rest has to go into the sheet." Oliver had already begun. "*x* less one into *x*² less one. *x* times makes *x*² less *x*. Then *x* less one is left. So once more. *x* plus one times, and nothing left over!" He looked up. "And if it goes into the sheet, then it goes into all the sheets, and into itself, and that together's the cake. We never asked about the tin at all."

$$x^2-1=(x+1)(x-1)$$

"One less than the tin," said Alice to Dunmirra. "Now we know it."

And the gingerbread? You can do this one before Oliver does. Divide *x*² + 1 by *x* + 1. Put the bar in as often as you can, first *x* times, and then look at what is there. What is left at the end, and why did Oliver see a two each time?

::: {.play #recipe-division}
![](figs/play-still.svg)

**How often does it go in?** Take away a piece of the divisor again and again, until the rest is shorter than the divisor. A piece that is chosen badly makes the rest longer. In the third job you look for the largest common part of two recipes. On paper: write the jars side by side as columns, and always get rid of the highest one first.
:::

"*x* times," said Oliver. "That gives *x*² plus *x*. Now I've got an *x* too many, so I take one bar out again. Then two is left." He frowned. "Is that already a rest? With a tin of one thumb, two is as large as the bar."

"You're asking about the tin again," said Alice. "A recipe isn't large or small. It's *long* or *short*. What counts is the highest jar. In the bar that's the jar *x*. In the two there's only the jar 1. It's shorter, so we stop."

"So whatever goes into the gingerbread and into the bar goes into two," said Oliver. "Into a two! That's no recipe with *x* in it at all. They have nothing in common but a plain number." He hit his forehead. "And I took odd tins. For an odd tin both are even, that's all. It was never about gingerbread."

He looked at the box with the matches. "It was a coincidence," he said, "and it had a lid."

## The tin of six

The bell rang, and the lift came down. It smelled of butter and oranges as far as the pump.

The clean tin had been the one of six thumbs. Nobody had thought of six. Dunmirra had fifty strips of tin ready, all but the last bend. Now she laid them against the edge of the tin, took off one thumb and bent. That made five. She tightened a wire in a frame, and Alice and Oliver pushed.

First they cut one thumb off the side. The large part was five thumbs wide and gave thirty-six fingers. Then they cut one thumb off the slice, and that gave six. And the strip that was left over at the end had lost its little cube to the baker. It was a finger already.

"Thirty-six, six and one," said Alice. "*x*², *x* and one." She wrote it on her sleeve, as she had no paper: *x*² + *x* + 1. She liked how it looked. It was like a stair for somebody small.

![Figure 3. Forty-three fingers of cake in three lots, and seven of marzipan. The calendar over the table hangs there as always.](figs/3-table.svg)

Forty-three fingers of cake and seven of marzipan. Not a crumb was left over, or in any case not one that had anything to do with the sum. Euclid saw to the others.

"The largest common part," said the professor. The professor had a finger of cake in one hand and a finger of marzipan in the other and held them side by side. They were of one length. "It is a strange thing with it. One looks for the largest that goes into both. And one finds it by taking some of the one away from some of the other. One cake, less *x* sheets. No one had to look for divisors."

"My father could do that with ropes," said Dunmirra. She was eating slowly, as one eats something for which one has made the box.

They sat under the calendar. It showed November.

## The mathematical secret

A recipe with the jars $1,x,x^2,\dots$ is a **polynomial**. The number of its highest jar is its **degree**. Polynomials can be divided like whole numbers, with a rest. Whatever $a$ and $b$ are, as long as $b$ is not nought, there is exactly one pair $q$, $r$ with

$$a=qb+r,\qquad\deg r<\deg b$$

With numbers the rest must be *smaller*. Here it must be *shorter*. One divides only by the leading number of $b$, so this works over every field.

Put the rest in the place of the larger one and divide again. In this way Euclid's algorithm finds the **greatest common divisor** $g$. The degrees fall with each step, so it comes to an end. It is fixed only up to a number as a factor, and one takes the one whose leading number is 1. If one goes back through the lines, one gets the sentence of Bézout: there are $s$ and $t$ with

$$sa+tb=g$$

For the cake it is one line: $1\cdot(x^3-1)-x\cdot(x^2-1)=x-1$. If $g=1$, the two are called **coprime**. The gingerbread and the bar are, although their *values* are often both even.

Some recipes cannot be made from shorter ones. They are called **irreducible**, and they do the work of the primes. Each polynomial with an $x$ in it splits into them in just one way, up to the order and up to numbers. The field decides which ones they are: $x^2+1$ is irreducible over the plain numbers, and with the turning numbers it falls into $(x-i)(x+i)$. Soon we shall need this.

## Puzzles

1. Divide $x^4+1$ by $x^2+x+1$. What is the rest?
2. The baker sends a bar with four edges, $x^4-1$, and nobody knows what that is. It must go into fingers together with the cake, $x^3-1$. How long can they be? And how long can they be for $x^6-1$ and $x^4-1$?
3. Divide $x^3-3x+5$ by $x-2$. Then put 2 for $x$ in $x^3-3x+5$. What do you see, and why is it so?

::: answers
**1.** $x^4+1=(x^2-x)(x^2+x+1)+(x+1)$, so the rest is $x+1$. **2.** $x^4-1=x(x^3-1)+(x-1)$, and $x-1$ goes into the cake. So one less than the tin again. For the other pair it is $x^2-1$: the first rest is $x^2-1$, and it goes into $x^4-1$ without a rest. The highest numbers, 6 and 4, have the common divisor 2, and that is no accident. **3.** The rest is 7, and the value is 7 too. In $a=q\cdot(x-2)+r$ the rest has no jar $x$, so it is a number. If one puts 2 for $x$, the first part disappears.
:::

## Where the story is not quite true

A cake loses crumbs, and a wire has a thickness. The tin had a whole number of thumbs, and only then can one count little cubes. The division itself needs none of this.

Alice says that one divides the recipes and not the numbers. That is more than a trick. On the clock with two hours, $x^2+x$ is nought whatever one puts in for $x$. Still it is not the empty recipe. Two polynomials are equal if their jars agree, and not only if their values do.

## On the landing

The washing-up was done by Oliver, as always. Between the fourth and the fifth plate he sang, because the hall was so empty that it sang back.

::: verse
| Take it away as long as it goes,
| and when what is left is short,
| then let the rest divide in its turn,
| and the last is the one you sought.
:::

On the way to bed Dunmirra led them past Number Eight. On the wall hung the great crank, on two hooks. It was as long as Oliver. On the lever of the brake there were strokes of chalk in rows of ten, and there were thirty rows.

"Three hundred turns," said Dunmirra. "You two at one handle and the professor at the other. I have reckoned what you eat. After that you have no breath left."

Oliver counted the rows. Then he looked at the dials, and then at the finger of cake that he had kept for the night.

"This morning *x* was a word on paper," he said. "Then it was a tin. Does it have to be a *number*?"

"What else?" asked Alice.

He pointed with the cake.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**It really happened · A cake for two**

On 20 December 1906 the journal *Nature* printed a letter with the title "Cutting a Round Cake on Scientific Principles". It was signed F. G., and that was Francis Galton, who was 84 years old. Christmas made him think of cakes, he wrote. Two people of moderate appetite eat a small round cake in three days. If one cuts wedges, the open sides get dry, and he called this way "very faulty". He cut a flat slice right through the middle, and the two halves were pushed together and held by an elastic band. The next day he cut across. So nearly nothing dried up.

*Source: F. G., "Cutting a Round Cake on Scientific Principles", Nature, 20 December 1906, page 173.*
:::

::: card
**Where the word comes from · A badly built word**

*Poly* is Greek and means "many". *Nomial* was cut out of the word *binomial*, and that comes from Latin. So the word *polynomial* has a Greek head and a Latin tail, and people who love languages have never forgiven it. The etymologist Walter Skeat called it an "ill-formed word" and a hybrid. In a book of 1674 Samuel Jeake explained it to his English readers in this way: "Multinomials, or Polynomials, that is, many named". The first of the two words is Latin throughout. The second one won.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter P.*
:::

::: links
**Next tale:** 5.2, *Put the Machine In*, where the great crank comes off its hooks, and one takes away something that one has never done.

**Look back:** 1.2, *Ten Laws in the Dark*, where the recipes lay on a shelf and nobody divided them. And 1.1, *The Clock with Five Hours*, for the clock on which one and one is nought.

**A postcard from the station P2** (Statistics): *"Dear Oliver, we saw it three times, and we have printed it. Now it has rained. Please send us one of your boxes with a lid. Edmund & Sons, Forecast Branch."*

**In the Math3 Handbook:** A2, section 5.1, propositions `prop:minp-division` and `prop:minp-bezout`, definition `def:minp-gcd`, example `ex:minp-gcd`.
:::
