---
title: The Boy and the Smoke
form: 2
quote: "No grain of me looks like the one beside it, and so nobody can afford to send me by telegraph."
by: "The beach, in reply to the telegraph office"
---

The telegraph clerk had never refused a photograph, because until that afternoon nobody had asked him to send one.

It was the day of the summer festival. Eleanor had carried her camera up the north hill and taken the whole town in one picture: the red roofs, the river, the stone road and the white lighthouse. In front stood Oliver and flew a kite. Now a large newspaper beyond the mountains wanted to print the picture that evening. The clerk was willing. He laid out his form, dipped his pen and asked what the picture said, in letters and numbers, please.

It said a great deal. A photograph without colours is a table. It is divided into small squares, the dots, and for each dot a number says how bright it is, from $0$ for black to $255$ for white. Eleanor's picture has $120$ rows and $160$ columns, and that makes $19\,200$ numbers.

![Figure 1. The photograph from the north hill. On the right, 64 of its numbers. They belong to the small frame, where roof, wall and window meet. The 146 in the corner is still a dot of the meadow behind the house.](figs/01-en.svg)

The clerk sends two numbers in a second, and he does not let himself be hurried. For the whole table he would need two hours and forty minutes. But at five o'clock the wire belonged to the railway, and it was half past four.

## One piece

"Then we send only the heavy pieces," said Alice.

A piece of a photograph is made like a piece of the Tidy Valley. There is a strip with $120$ numbers for the left edge, a strip with $160$ numbers for the top, and one weight. For each dot one multiplies three numbers, the weight, the number at the left in its row, and the number above it in its column. So $120+160+1=281$ numbers are enough to say something about all $19\,200$ dots.

Of course one cannot say anything one likes in this way. In a single piece every row is the same row, only lighter or darker. The heaviest piece of the photograph shows this. It has a bright band above, where the sky is, and darker bands below. One sees that it is day, and nothing else.

![Figure 2. The heaviest piece. Each dot is the product of its number in the left strip, its number in the upper strip and the weight.](figs/02-en.svg)

The next pieces correct what is still wrong, each a little less than the one before. If one adds the first five, one sees houses and a lighthouse, but still blurred. After ten the edges are firmer, and the windows can be counted.

![Figure 3. The sum of the first 1, 5, 10 and 20 pieces.](figs/03-en.svg)

The clerk made out his bill. The typical miss is reckoned as in the valley, but now in steps of brightness.

| Pieces | Numbers | Part of the whole table | Time on the wire | Typical miss |
|---|---|---|---|---|
| 1 | 281 | 1.5% | 2 min 21 s | 29.4 |
| 5 | 1405 | 7.3% | 11 min 43 s | 17.9 |
| 10 | 2810 | 14.6% | 23 min 25 s | 11.6 |
| 20 | 5620 | 29.3% | 46 min 50 s | 7.8 |
| all 120 | $33\,720$ | 175.6% | 4 h 41 min | 0 |

Ten pieces fitted into the half hour. The last line is there as a warning. With all its pieces the photograph is exact again, but it has become dearer than it was, and that begins already at $69$ pieces.

The bill counts all numbers alike, and that is a little too kind to the strips. A brightness is a whole number with at most three digits, but a number in a strip has decimals. One may round it to four decimals, and the typical miss after ten pieces stays at $11.6$. So count four digits for each strip number and three for each brightness. Then ten pieces cost about $11\,200$ digits, and the whole table $57\,600$. That is about a fifth, and not a seventh as on the bill.

::: {.verse}
**The Clerk at the Key**

| He sent a strip that stood upright,
|     A strip that lay along,
| And both together made a light
|     That was not very wrong.
|
| He sent nine more. The roofs were there,
|     The windows, one by one.
| The cord that climbed the summer air
|     Had hardly yet begun.
:::

## Why so few are enough

Why should ten pieces do, where $120$ would be needed for the exact picture? It is because neighbours in a photograph are alike. Look at any row and then at the row below it. They are nearly the same. In the sky they differ by a trifle, and a wall is a wall from top to bottom. If two rows are exactly equal, the second one needs no new piece at all, and if they are nearly equal, a light piece is enough. So the weights fall fast. If each strip is cut to length $1$ as an arrow, the weights are the singular values of the table. In this photograph they begin with $24\,439$, $2076$, $1707$, and the tenth is $605$.

It does not work for every picture. Eleanor had slipped on the beach that morning and photographed the sand by mistake, and in the sand each grain has a brightness of its own. No row knows anything about the next. The first piece gives the average grey, and after it the weights hardly fall. They are $17\,652$, $1714$, $1666$, and the tenth is still $1483$.

![Figure 4. The town and the sand, each with ten pieces. The bars are the weights of the pieces 2 to 20, and the orange ones were sent.](figs/04-en.svg)

| Pieces | Typical miss, town | Typical miss, sand |
|---|---|---|
| 1 | 29.4 | 73.4 |
| 10 | 11.6 | 64.8 |
| 20 | 7.8 | 56.3 |

A page of chance cannot be packed into a few strips. That is not the fault of the method, for no row of the sand helps to describe another.

## The fire that was a kite

At five minutes to five the picture was through. At six the answer came back over the wire, and the whole telegraph office read it together.

TOWN VERY FINE. LIGHTHOUSE VERY FINE. WHAT IS BURNING BEHIND THE SECOND HOUSE.

Look at Figure 3 again, at the picture with ten pieces. Over the second house from the left there hangs a grey cloud. This is the kite. And of the cord, which runs right across the picture down to Oliver's hand, almost nothing has arrived. The large newspaper had already set the headline in type. Oliver was in the picture as well, alone in a meadow, with one arm stretched out, and they took him for the boy who had raised the alarm.

Why the cord, of all things? Alice tried it with small squares of eight times eight dots. To keep it simple she wrote $1$ for a dot on the line and $0$ for a dot of the paper.

![Figure 5. Three lines, and the number of pieces that each of them needs.](figs/05-en.svg)

A line that lies flat is one piece. The left strip says in which row it is, and the upper strip says from where to where. A line that stands upright is one piece as well. But in a slanted line every row has its $1$ at another place, where all the other rows have $0$. So no row can be mixed from the others, the rank is $8$ (Chapter 5), and eight rows need eight pieces. With Alice's numbers all eight have the same weight, and nobody can say which of them to send first. If one writes $255$ for white paper and $0$ for the black line, as in a photograph, there is one heavy piece for the paper, and the other seven are again of equal weight. The kite has slanted edges, too. In the photograph all this is thin and small, it weighs little, and it stands far back in the queue. The cord covers less than one dot in a hundred.

The measure had not failed. It counts all dots alike and adds up squares, and by this count the picture was good. But the people at the newspaper did not look at all dots alike. They looked first at the boy and at the place to which his arm pointed.

"Send the next ten," said Eleanor.

This could be done at once, since the railway had finished with the wire. What had been sent before was not lost, because new pieces are simply added to the old ones. It took another twenty-three minutes and twenty-five seconds. Meanwhile Alice counted on Eleanor's print and wrote a line on the form herself: *draw a dark cord from row 15, column 46, to row 97, column 104*. These are four numbers. The clerk needed two seconds for them.

![Figure 6. The kite and the upper end of the cord after 10, 20 and 40 pieces, and in the photograph.](figs/06-en.svg)

So a slanted line is dear only as long as one speaks in rows and columns. In another language it costs four numbers.

## Whiter than white

The people beyond the mountains had one more question. According to the first ten pieces a dot of the lighthouse was to have the brightness $264$, and their scale ended at $255$.

This is no slip. The pieces know nothing about this scale. They are added up, one too bright, the next one darker again, and as long as some are missing, the sum can run over the edge at the top or at the bottom. One cuts it off. What is above $255$ becomes $255$, and what is below $0$ becomes $0$. The true picture has no number outside, so by cutting a dot comes nearer to the truth, or it stays as it was, if it lay on the scale already.

They would also have liked it in colour. A coloured photograph is three tables of the same size, one for red, one for green and one for blue, and each is sent for itself. That costs three times as much, with ten pieces each $8430$ numbers. One need not take the same number of pieces for each table. The three tables of this town resemble one another, but only in the red one are the roofs bright.

![Figure 7. Two houses in colour, and the three tables of which they consist. In the red table the roofs are bright.](figs/07-en.svg)

## Is this the best way?

Our photograph is small. A large one has a thousand rows and a thousand columns, which is a million numbers. For that the clerk would sit at the key for more than five days and nights. Here a piece costs $1000+1000+1=2001$ numbers. Ten pieces are $20\,010$ numbers, only two percent of the whole, and in the small picture they were nearly fifteen. For the table grows in both directions at once, and a strip only in one.

Oliver proposed to have the thing patented. After all it was proved that nobody could do better. The professor asked him to read the proof once more, and to read it slowly. It says that no other sum of at most ten pieces comes nearer to the table, if the misses are measured by the longest pull or by the squares. About ways that do without strips it says nothing.

The cameras of our own time do in fact go another way. The best known one is called JPEG. It cuts the picture into small squares of eight times eight dots. For each square one could now look for the best strips. But three pieces already cost $51$ numbers, and four cost $68$, more than the $64$ dots. So JPEG looks for nothing. It has $64$ fixed patterns, the same for every picture in the world, and it only sends how much of each pattern is in the square. The patterns are waves: across the square the brightness goes down and up again, in some slowly and in others at each dot. Nobody needs to send them, because the receiver has had them in his drawer for a long time. Many of the $64$ numbers are so small that they can be left out.

![Figure 8. Four of the 64 fixed patterns. The first goes from light to dark, the second from light to dark and back. The third is the product of the first two, and the fourth changes at each dot.](figs/08-en.svg)

The singular value decomposition makes its strips for this one table, and therefore the strips must be sent as well. That is worth it where nobody has a drawer with ready patterns. Think of a shop that keeps a row for each customer and a column for each kind of goods. Many rows will be nearly mixtures of a few shopping lists, one for people with small children, one for people with a garden. Nobody knows these lists beforehand, but the heaviest pieces show them.

## The road so far

![Figure 9. From a photograph to a telegram.](figs/09-en.svg)

The large newspaper did print the picture, with kite and cord. Under it, in small type, stood that no fire had taken place. Eleanor cut it out and hung it in the red shed between the machines, and Euclid looked at it for a long time, especially at the sea, where one could suppose that there were fish.

The clerk had filed all $5624$ numbers and was rather proud of them. He only wanted to know one thing. He had neither a camera nor a brass machine, but at home he had a kitchen table and a pair of scissors, and Sunday was free. Can one try all this there?

## The mathematical secret

> A picture without colours is a matrix $A$ with $m$ rows and $n$ columns, whose entries lie between $0$ and $255$. With $A=U\Sigma V^{\mathsf T}$, the picture from $k$ pieces is
>
> $$A_k=\sigma_1\mathbf u_1\mathbf v_1^{\mathsf T}+\dots+\sigma_k\mathbf u_k\mathbf v_k^{\mathsf T}$$
>
> **Numbers to send:** $k(m+n+1)$ instead of $mn$. It pays only for $k<\dfrac{mn}{m+n+1}$.
>
> **Typical miss of a dot:** $\sqrt{\dfrac{\sigma_{k+1}^2+\dots+\sigma_r^2}{mn}}$.
>
> **Among all matrices of rank at most $k$** none has a smaller typical miss.
>
> **Afterwards** each entry below $0$ becomes $0$ and each above $255$ becomes $255$.

The strip $\mathbf u_1$ stands at the left edge, the strip $\mathbf v_1^{\mathsf T}$ lies on top, and $\sigma_1$ is the weight. Both strips are measured so that their length as arrows is $1$. The number $r$ is the rank, the number of pieces with a weight that is not $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Photograph as a table | A window made of small numbers | Calculate with pictures |
| A piece | A strip at the left and a strip on top | Say something about all dots with few numbers |
| Why it works | A row and the row below it | See beforehand whether few pieces are enough |
| Sand | Ten pieces of grey porridge | Recognize what cannot be packed |
| Slanted line | Eight rows, none a mixture of the others | Know what comes last |
| Adding later | The cloud that became a kite | Make a picture better without beginning again |
| Fixed patterns | The drawer of the receiver | Know when another way is better |

## Think about it

1. A photograph has $200$ rows and $300$ columns. How many numbers do ten pieces need, and what part of the whole is this?
2. Somebody photographs a tablecloth with stripes that all stand upright. How many pieces are enough for the exact picture? And what happens if he holds the camera askew?
3. After five pieces a dot has the value $-12$. Its true value lies between $0$ and $255$. Why does the picture surely get better if you write $0$ there?

::: {.answers}
**Answers.** 1. $10\cdot(200+300+1)=5010$ of $60\,000$ numbers, about $8.4$ percent. 2. One piece is enough, because all rows are equal. If the camera is held askew, the stripes are slanted in the picture, the rows are no longer alike, and one needs many pieces, although the tablecloth is the same. 3. The true value is $0$ or more. So $0$ lies between $-12$ and the true value, or is the true value itself, and it is nearer.
:::

## History notes

**Painted by numbers.** On 28 November 1964 the space probe Mariner 4 started on its journey of $228$ days to Mars. When its first picture came to the Jet Propulsion Laboratory in California, it came as numbers. The people of the telecommunications section did not want to wait until the numbers had been turned into a photograph. A machine printed them on strips of paper, and these they fixed side by side on a board and coloured by hand, as one paints by numbers. The first television picture of Mars that one could look at was a table coloured in by hand. It was framed and given to William H. Pickering, the director of the laboratory.

*Source: NASA Photojournal, PIA14033, "First TV Image of Mars (Hand Colored)".*

**A professor in twelve pieces.** The first effective method for computing the singular values was published in 1965 by Gene Golub and William Kahan. Cleve Moler, who wrote about it in 2006, thanked Golub with a picture. He took a colour photograph of Golub with $897$ rows and $598$ columns, wrote the three tables for red, green and blue one below the other into a single table with $2691$ rows, and showed the sums of $12$, $50$ and $120$ of its $598$ pieces. With twelve, he writes, Gene is recognizable, especially if you squint. With fifty one begins to read the mathematics on the board behind him.

*Source: C. Moler, "Professor SVD", MathWorks, 2006.*
