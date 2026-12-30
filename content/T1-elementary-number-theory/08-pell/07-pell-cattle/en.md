---
title: The Herd That Fills the Sky
form: 2
quote: "I count best with my eyes shut. Then nobody moves."
by: "A cowherd, asked how many he had"
---

On the back of the will there were eight herds of cattle, and none of them belonged to the old farmer. They belonged to the Sun. The farmer had copied out a riddle that is more than two thousand years old. It is said to come from Archimedes, who sent it in verses to a friend in Alexandria. There were white cattle, black ones, dappled ones and brown ones, bulls and cows of each colour, and the riddle asked how many there were.

"Is there a question," the farmer had written above it, "that sounds quite small and needs a giant?" And below it: "This one, I think. I have not tried it. I had only four cows."

The riddle tells us nothing about any herd except how large it is beside the others. The notary read it out twice, and Alice made a table of it:

| Colour | The bulls are as many as | The cows are as many as |
|---|---|---|
| white | a half and a third of the black bulls, and the brown bulls | a third and a quarter of all black cattle |
| black | a quarter and a fifth of the dappled bulls, and the brown bulls | a quarter and a fifth of all dappled cattle |
| dappled | a sixth and a seventh of the white bulls, and the brown bulls | a fifth and a sixth of all brown cattle |
| brown | nothing is said | a sixth and a seventh of all white cattle |

Oliver counted the rules. There are seven, and there are eight herds. If one chose the brown bulls, he said, the rest would come by itself, so it was a matter for a rainy afternoon. How large can a herd be that is described in so few lines?

## Bulls first

He began with the bulls, and he was right about them. A half and a third are $\frac56$. A quarter and a fifth are $\frac9{20}$. A sixth and a seventh are $\frac{13}{42}$. So the number of the black bulls must have a sixth part, that of the dappled a twentieth and that of the white a forty-second. The smallest whole numbers that do everything are these:

![Figure 1. The smallest numbers of bulls that obey the three rules. Each bar is a part of another herd and the brown bulls.](figs/01-en.svg)

Look at the first bar. Five sixths of $1{,}602$ are $1{,}335$, and with the $891$ brown bulls that makes $2{,}226$. The other two bars are built in the same way. If one doubles all four numbers, the rules still hold, and also if one takes them ten times. The rules know only the ratios. They have never fixed a herd, only its shape.

So Oliver took the smallest shape and went on to the cows. There his afternoon ended. With $2{,}226$ white bulls one needs $1{,}547$ white cows and a piece of a cow, a little less than half. For the black, the dappled and the brown cows it was no better. Oliver wrote the fractions down exactly, and below each line stood the same number: $4{,}657$.

This number is prime, so nothing in it can be cancelled against the bulls. And a cow does not like to be divided by $4{,}657$. There is only one remedy. We must take the whole herd $4{,}657$ times, bulls and all:

| | white | black | dappled | brown |
|---|---:|---:|---:|---:|
| bulls | 10,366,482 | 7,460,514 | 7,358,060 | 4,149,387 |
| cows | 7,206,360 | 4,893,246 | 3,515,820 | 5,439,213 |

Together they are $50{,}389{,}082$ cattle. Each other herd that obeys the seven rules is this one taken twice, three times, or in general $l$ times. So the fractions fix the shape, and the wish for whole cows fixes the smallest herd. If one lets them through a gate, one in each second, by day and by night, it takes $583$ days.

## Competent, but not yet wise

Whoever has come so far, says the riddle, is competent, but he does not yet belong to the wise. For that two small wishes must be fulfilled. When the white and the black bulls stand together, they shall form a square. And when the dappled and the brown bulls stand together, they shall form a triangle, with one bull in the first row, two in the second and so on.

It was the dance floor again, only with horns. Oliver thought that this would make the answer a little larger, perhaps ten times.

![Figure 2. White and black bulls in a square, dappled and brown ones in a triangle. The real herds have more rows.](figs/02-en.svg)

First the square. In the smallest herd the white and the black bulls are $17{,}826{,}996$, and that is $4\cdot4{,}456{,}749$. The four is a square already. The other factor is $3\cdot11\cdot29\cdot4{,}657$, four different primes, each of them only once. In a square each prime must stand an even number of times. So $l$ has to bring all four of them along, and may then add a square of its own: $l=4{,}456{,}749\,t^2$. In small it is the same with $12\,l$. It is $4\cdot3\,l$, and it becomes a square only if $l$ is three times a square.

Now the triangle. We know from the dance floor that eight equal triangles and one tile make a square. So the dappled and the brown bulls form a triangle if eight times their number and $1$ is a square. Their number is $11{,}507{,}447\,l$. We put in what we have just learned about $l$, call the side of that square $h$, and the two wishes have become one:

$$h^2=8\cdot11{,}507{,}447\cdot4{,}456{,}749\,t^2+1$$

If one multiplies the three numbers, it reads

$$h^2-410{,}286{,}423{,}278{,}424\,t^2=1$$

Everybody under the pear tree knew this face. It is Pell's equation. We only have $h$ and $t$ now in the place of $x$ and $y$. The number in the middle is not a square, so the tower comes back, and so there is an answer. Alice had not yet seen one digit of it, and yet she knew that the herd exists.

::: {.verse}
**The Cattle of the Sun**

| The white ones and the black ones stood
|     Together in a square.
| The brown, the spotted, as they could,
|     Made one great triangle there.
|
| "How many?" asked the evening star.
|     "Just count," the Sun replied.
| "I have not got the time. They are
|     A little hard to hide."
|
| Said Alice, "If I square and add,
|     It's Pell. So they are real."
| "I never doubted," said the lad
|     Who brought them their next meal.
:::

## How long is the answer?

Then they wanted to climb the tower. The middle cousin came to floor $240$, and nothing had repeated. More than a hundred years ago somebody gave up at the same place.

Alice looked for a way to know beforehand how long the answer would be. She put together what we have collected so far:

| Number in the middle | Floors up to the first answer | Digits of the large side |
|---:|---:|---:|
| 7 | 4 | 1 |
| 13 | 10 | 3 |
| 61 | 22 | 10 |
| 109 | 30 | 15 |
| 313 | 34 | 17 |

There is about half a digit for each floor. The reason is not deep. From floor to floor the numbers of the fraction become larger, sometimes only a little, sometimes by a good deal, and on the average about three times. Two floors make about ten times, and ten times is one digit more. It is a rule of thumb and not a law, for the numbers on the floors are not all the same.

![Figure 3. Each dot is a number up to 500 that is not a square. To the right the floors, upwards the digits. The dots keep close to the line for half a digit on each floor.](figs/03-en.svg)

And the number for the cattle has only fifteen digits, but its tower has $203{,}254$ floors before the first answer. Nobody can see that from its look. Half of that is about $100{,}000$. The side $h$ really has $103{,}273$ digits, and the number of the cattle has $206{,}545$. Those are not two hundred thousand cattle. They are a number with two hundred thousand digits.

If each cow gets a single square metre, then the side of the pasture is a number of metres with $103{,}273$ digits. The way that light has gone since the beginning of the world has $27$. For this herd the whole sky would be a narrow stable.

## The notary begins to read

The notary said that a number belonging to a will must be read out. She climbed on the milking stool, opened the umbrella against the dew and began: seven, seven, six, zero, two, seven, one, four.

Oliver worked out how long this would take. With one digit in each second she would be ready after $57$ hours. Then she would read it a second time. That makes more than $114$ hours, from Monday morning until late on Friday night. When the alarm clock rang, she had got through the first line.

It was Alice who found a mercy for her. A number is not its digits. The digits are one way to write it, and there are others. A one with a hundred zeros takes a breath and a half to read, but if we say "ten to the hundredth", we have said the same number in four words.

Is there such a short name for the herd? The number in front of $t^2$ has a square in it: it is $4{,}729{,}494\cdot9{,}314^2$. So we may write the equation like this:

$$h^2-4{,}729{,}494\,(9{,}314\,t)^2=1$$

This is Pell's equation for the smaller number $4{,}729{,}494$, with one extra wish: the small side shall be a multiple of $9{,}314$. The tower of the smaller number has only $92$ floors up to the answer. The large side of its seed has $45$ digits, so the seed fits on a postcard. And all other answers are its powers.

But is there a power whose small side can be divided by $9{,}314$? Look at it in miniature. For $50=2\cdot5^2$ we take the seed for two fields, $3+2\sqrt2$, and wait for a small side that is a multiple of $5$. The powers give $(3,\ 2)$, $(17,\ 12)$, $(99,\ 70)$. The third one has it. $70$ is $5\cdot14$, and $(99,\ 14)$ is the answer for fifty fields.

![Figure 4. The powers of the seed for two fields, with only the remainders on division by 5. After six steps the ring is closed. In the orange places the small side is a multiple of 5.](figs/04-en.svg)

It must happen always. If one writes down only the remainders, there are finitely many pairs, so one of them comes again. And since one can go back by multiplying with the mirror picture, the ring closes where it began, at the trivial pair $(1,\ 0)$. There the small side has the remainder $0$. For the cattle it first happens at the power $2{,}329$. So the side $h$ has a short name: it is the first part of the $2{,}329$th power of a seed that fits on a postcard. From $h$ one gets $t$, and from $t$ the herd, with a few ordinary steps.

![Figure 5. The number of the cattle twice. On the left 47 pages of digits. On the right a postcard with the name of $h$, from which the herd follows.](figs/05-en.svg)

| | Written in digits | Written as a power |
|---|---|---|
| Length | 206,545 digits | a seed with 45 digits and the number 2,329 |
| Reading it aloud | more than two days | less than two minutes |
| Good for | the look of the last digits | calculating, comparing, proving |

The notary read the postcard twice and was in bed by ten.

## The road so far

![Figure 6. From eight herds to a postcard.](figs/06-en.svg)

There was one more line on the back of the will, in the corner. *If I had left sixty fields, or sixty-two, one of you would have found the answer in an afternoon and sent the others home. Therefore I bought one more. Until the large field has been laid down, the farm belongs to all who are looking for it.* The field is wider than the sun, said the notary, so she did not expect any change, and she shut the folder. The three cousins drank to the sixty-first field. Under the last line the old man had written a verse:

::: {.verse}
**Small Questions**

| A question may be two lines long,
| Its answer longer than a song,
| And longer than a book, a shelf,
| And longer than the night itself.
|
| You cannot tell it by its face.
| You climb the tower, pace by pace.
| For every floor or so you'll get
| One half a digit more to set.
|
| But do not read it all aloud.
| Call out its name. It's not too proud:
| One seed, one number for the power,
| And supper's at the usual hour.
:::

It had become late, and in the barn there stood a tin of dried beans. Alice shook it. How much of all this can one see for oneself, with a handful of beans, a sheet of paper and a wheel that jams at eight?

## The mathematical secret

> **Theorem.** Let $l$ be a positive whole number. The herds of the riddle that obey the seven rules are the herd with $50{,}389{,}082$ cattle taken $l$ times.
>
> The white and black bulls form a square, and the dappled and brown bulls form a triangle, if and only if $l=4{,}456{,}749\,t^2$ for a whole number $t>0$ and there is a whole number $h$ with
>
> $$h^2-D\,t^2=1,\qquad D=410{,}286{,}423{,}278{,}424$$
>
> $D$ is not a square. So there are endlessly many such herds.
>
> **Size.** The period of $\sqrt D$ has the length $203{,}254$. The smallest herd is a number with $206{,}545$ digits. It begins with $77602714$ and ends with $55081800$.
>
> **Name.** Let $u$ be the fundamental solution for $4{,}729{,}494$, where $D=4{,}729{,}494\cdot9{,}314^2$. The smallest answer is
>
> $$h+9{,}314\,t\,\sqrt{4{,}729{,}494}=u^{2329}$$

How to read the signs: $l$ says how many times the smallest herd is taken, and $t$ and $h$ are the two unknown numbers of Pell's equation. $D$ stands in the place of our $d$, the number of small fields. $u$ is a number of the form $x+y\sqrt{4{,}729{,}494}$, and $u^{2329}$ is a product of $2{,}329$ such factors. The digits have been calculated by a computer, and the program beside this tale does it once more.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fractions fix only ratios | Bars built from other bars | See that seven rules leave the size open |
| Whole cows fix the smallest herd | A cow and the number 4,657 | Find the common denominator |
| A square and a triangle give Pell | The dance floor with horns | Know that an answer exists before one sees it |
| Half a digit for each floor | Dots along a line | Guess the length of an answer |
| A giant can have a short name | The postcard | Calculate with numbers that nobody can write out |

## Think about it

1. A herd has only white and black cattle. The white ones are two thirds of the black ones and four more. Which numbers are possible for the black ones? Is there a largest herd?
2. $20\,l$ is to be a square. Which $l$ are possible?
3. The tower for some number has $1{,}000$ floors up to the first answer. How many digits do you expect? May one be sure of it?

::: {.answers}
**Answers.** 1. All multiples of $3$: with $3n$ black ones there are $2n+4$ white ones. There is no largest herd. One rule for two herds leaves one number free. 2. $20\,l=4\cdot5\,l$, so $l$ must be five times a square: $5$, $20$, $45$ and so on. 3. About $500$. One may not be sure, since half a digit for each floor is a rule of thumb. If there are many ones on the floors, it is less, and large numbers on them make it more.
:::

## History notes

**A riddle from a library.** Gotthold Ephraim Lessing, whom we know as a writer of plays, found the riddle in a Greek manuscript in the library of Wolfenbüttel and published it in 1773. It has twenty-two pairs of verses and is now generally credited to Archimedes. In 1867 a certain C. F. Meyer began to climb the tower and gave up after $240$ steps. "He may have been a little impatient", writes Hendrik Lenstra. In 1880 A. Amthor found the number of the digits. He also gave the first four, $7766$, and the fourth was wrong. Some scholars were worried that so many cattle would not fit on Sicily. Lessing had already remarked that the Sun god would have coped with it.

*Source: H. W. Lenstra, "Solving the Pell equation", MSRI Publications 44, 2008.*

**Forty-seven pages.** In 1965 Williams, German and Zarnke calculated the whole number for the first time. Their computer needed $7$ hours and $49$ minutes. Later H. L. Nelson let a faster machine do it in about ten minutes, with all tests, and published the $47$ pages of the printout in a journal for recreational mathematics. The program that belongs to this tale needs less than a second, because it starts from the short name. How large the first answer of Pell's equation is for most numbers $d$ is still an open question, and Lenstra calls it "wide open".

*Source: MathWorld, "Archimedes' Cattle Problem"; H. W. Lenstra, "Solving the Pell equation", MSRI Publications 44, 2008.*
