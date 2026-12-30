---
title: The Tower Knows It
form: 2
quote: "Please do not step on the denominators."
by: "Notice on the ladder to the hayloft"
---

The drawing began in the hayloft, came down the ladder, crossed the yard and ended under the pear tree. It was a tower, and it had been drawn on the back of old seed bills, one bill for each floor. Alice had learned to build such towers from the gear cutter. She had started with the number $\sqrt{61}$ at breakfast, and by noon she had run out of barn.

She was looking for a first pair. If one knows a single pair $(x,\ y)$ with $x^2-61y^2=1$, one gets endlessly many by multiplying. But nobody had one. A thousand sides had been tried under the pear tree, and none of them would do.

Oliver walked along the paper, floor by floor. To him it was a very long way of writing a number that is about $7.8$. What does a tower know about fields?

## A tower for seven

They built a smaller one, to see how it stands up. A tower is a number that is written with whole numbers only. Take $\sqrt7$, which is about $2.646$. The whole part is $2$, and it goes on the ground floor. What is left is $\sqrt7-2$, about $0.646$. Turn that over, that is, take one divided by it. It becomes $1.549$. The whole part $1$ goes on the next floor, and what is left is turned over again, and so on upwards. This is a **continued fraction**.

If we stop at some floor and work out what we have so far, we get a fraction near $\sqrt7$. Such a fraction is a **convergent**. The first two are $2$ and $2+\tfrac11=3$, that is, $\tfrac21$ and $\tfrac31$. For the next one nobody has to take the tower apart. Multiply the last fraction by the number on the new floor, above and below, and add the fraction before it, above and below. Floor $3$ has the number $1$, so we get $\frac{1\cdot3+2}{1\cdot1+1}=\tfrac52$. Then comes $\frac{1\cdot5+3}{1\cdot2+1}=\tfrac83$, and with the $4$ on floor $5$ we get $\frac{4\cdot8+5}{4\cdot3+2}=\tfrac{37}{14}$.

![Figure 1. The tower of the root of 7. On each floor stands a whole number, and beside it the fraction that one has when one stops there.](figs/01-en.svg)

Alice kept the root and wrote each number exactly. For example, one divided by $\sqrt7-2$ is $\frac{\sqrt7+2}3$, because $(\sqrt7-2)(\sqrt7+2)=7-4=3$. And since she was there, she wrote the miss $x^2-7y^2$ of each fraction $x/y$ beside it.

| Floor | Number on it | Whole part | Fraction so far | Miss |
|---:|---|---:|---:|---:|
| 1 | $\sqrt7$ | 2 | 2/1 | −3 |
| 2 | $(\sqrt7+2)/3$ | 1 | 3/1 | 2 |
| 3 | $(\sqrt7+1)/2$ | 1 | 5/2 | −3 |
| 4 | $(\sqrt7+1)/3$ | 1 | 8/3 | 1 |
| 5 | $(\sqrt7+2)/1$ | 4 | 37/14 | −3 |

On floor $4$ there is a miss of $1$. The pair is $(8,\ 3)$, and that is an answer for seven fields, since $64=63+1$. Oliver said that this was luck.

But Alice held the column of the misses beside the column of the numbers. The misses, without their signs, are $3$, $2$, $3$, $1$. The denominators, one floor further up, are $3$, $2$, $3$, $1$.

::: {.verse}
**A Tower for Seven**

| The ground has two. Then one, one, one
|     Are stacked on it, then four.
| You rub your knees and think it's done.
|     It's one, one, one once more.
|
| What's left on top, if you compare,
|     Is what was left at two.
| There is no last step on this stair,
|     And not one step is new.
:::

## How a gap fits into a gap

Four numbers that agree can still be an accident. So let us ask what the numbers on the floors count.

For a pair $(x,\ y)$ the large side $x$ ought to be $y\sqrt7$. It never is. The distance between the two we call the gap. For $(3,\ 1)$ it is $3-\sqrt7$, about $0.3542$, a little too much. For $(5,\ 2)$ it is $2\sqrt7-5$, about $0.2915$, a little too little. The next pair is made by our rule: once $(5,\ 2)$, and $(3,\ 1)$ added to it, gives $(8,\ 3)$. Too much and too little meet there, so the gaps are subtracted: $0.3542-0.2915=0.0627$, and this is the gap of $(8,\ 3)$. It works like this on each floor. The new gap is taken away from the old one as often as it will go, and what remains is the next gap.

![Figure 2. The gaps of the first pairs. Each number on a floor says how often the new gap fits into the one before it: 1.82, 1.22 and 4.65 times on the floors 3, 4 and 5.](figs/02-en.svg)

So the number on floor $4$ is the gap of $(3,\ 1)$ divided by the gap of $(5,\ 2)$. This fraction has a root below the line. We multiply above and below with the mirror picture, in which only the sign in the middle is changed:

$$\frac{3-\sqrt7}{2\sqrt7-5}=\frac{(3-\sqrt7)(2\sqrt7+5)}{(2\sqrt7-5)(2\sqrt7+5)}=\frac{\sqrt7+1}{3}$$

Look below the line. A number times its mirror picture is $28-25=3$, and this is the miss of $(5,\ 2)$, without its sign. On each floor the gap of the last pair stands below the line, and its mirror picture turns it into the miss. **The denominator of the next number is the miss of the pair that we have now.** The sign of the miss says only whether we are a little too low or a little too high.

(That the upper part always becomes the root plus a whole number, with no factor before the root, is proved in the handbook. We take it on trust.)

## Where the one lives

Now we know what a miss of $1$ looks like from inside the tower. It is a floor whose number has the denominator $1$, and so the number is the root plus a whole number. For seven it is $\sqrt7+2$. Take away its whole part, which is $4$, and what is left is $\sqrt7-2$. But that is exactly what was left on the ground floor. So from here on the tower repeats itself, and after floor $5$ comes floor $2$ again: $1,1,1,4,1,1,1,4$ and so on for ever.

![Figure 3. The four denominators go round. The 1 stands where the tower begins again.](figs/03-en.svg)

The piece that repeats is the **period**. For seven it has the length $4$: it is the four floors from $2$ to $5$. The denominator $1$ stands on the last of them, on floor $5$, and nowhere else. The pair with this miss stands one floor lower, on floor $4$. In general, if the period has the length $k$, the first pair with the miss $1$ or $-1$ stands on floor $k$.

Must such a $1$ come for every $d$ that is not a square? Only finitely many numbers can stand on the floors, so one of them must come back. The last chapter showed this, with visitors and too few chairs. But it could be some number from the middle. Here a second fact helps: the number on a floor also fixes the number on the floor below it. Chapter 7 of the handbook proves this, and we take it on trust. So if two floors have the same number, the floors below them have the same number too, and so on down to floor $2$. Therefore the number of floor $2$ comes back. It is made by turning over what is left on the ground floor, $\sqrt d$ without its whole part. So some higher floor leaves the same rest, and the number there is the root plus a whole number. Its denominator is $1$. **There is always an answer.**

Could there be answers that the tower does not show? A solution $x/y$ is extremely close to $\sqrt d$. Its distance is less than $1$ divided by $2y^2$. There is a law, proved in the same chapter, that a fraction as close as that must be one of the convergents. So each answer stands on some floor, and whoever climbs passes them all.

## Thirteen goes round twice

Oliver now took the pencil. He built the tower for thirteen. Its floors are $3$ and then $1,1,1,1,6$, so the period has the length $5$. He climbed to floor $5$, found the pair $(18,\ 5)$, and called out that thirteen was done.

He was right about the size of the miss. The square of $18$ is $324$, and $13\cdot25$ is $325$. The miss is $-1$. It is one square metre too few.

The signs take turns, minus, plus, minus, plus. On floor $4$, as for seven, there is a plus, and on floor $5$ there is a minus. If the length of the period is odd, one has to go round a second time. Ten is even, and on floor $10$ stands $(649,\ 180)$, the pair that had gone through the ceiling of our page.

![Figure 4. The misses of 13. On floor 5 stands −1, and on floor 10, one round later, stands 1.](figs/04-en.svg)

There is a shorter way for people with tired knees. The pair $(18,\ 5)$ has the miss $-1$, so we multiply it by itself, and the miss becomes $1$. The new pair is $(324+325,\ 90+90)=(649,\ 180)$.

## Floor twenty-two

After this they knew how to read the drawing. The tower of $\sqrt{61}$ begins with $7$, and its period is $1,4,3,1,2,2,1,3,4,1,14$. That is eleven floors, an odd number. On floor $11$, somewhere near the henhouse, Alice found $(29{,}718,\ 3{,}805)$, which she knew from an old map, and the miss was $-1$. On the twenty-second floor, under the pear tree, stood the other one:

$$1{,}766{,}319{,}049^2-61\cdot226{,}153{,}980^2=1$$

![Figure 5. The misses of 61 on the 22 floors. They jump, but they never grow large, and at the end stands 1.](figs/05-en.svg)

It is also the smallest answer, since there is no $1$ on any floor below. Nobody could have found it by trying one side after the other: at one side a second, day and night, it takes seven years.

Now one can also see why the neighbours were no help.

| $d$ | Period | Floors to climb | Smallest answer |
|---:|---:|---:|---|
| 60 | 4 | 4 | $(31,\ 4)$ |
| 61 | 11 | 22 | $(1{,}766{,}319{,}049,\ 226{,}153{,}980)$ |
| 62 | 4 | 4 | $(63,\ 8)$ |

On each floor the fraction gets longer, as a rule by about half a digit. So a short period mostly gives a small answer, and a long one mostly gives a giant. And neighbours can have periods of quite different lengths.

The cousins danced round the pear tree. When they were out of breath, the notary asked them where the field was.

She had put on her spectacles and worked it out. The large field has a side of $1{,}766{,}319$ kilometres. The sun is about $1{,}391{,}000$ kilometres across, so one could lay it down on this field and still walk round it. Each of the small fields has a side of more than half the way to the moon, and there have to be sixty-one of them. The hill, she pointed out, is eight hundred metres long, and it has a brook.

![Figure 6. The large field and the sun, drawn to the same scale.](figs/06-en.svg)

It was quiet for some time. The youngest cousin sat down and pulled off his boots.

## The road so far

![Figure 7. From the tower to the giant.](figs/07-en.svg)

The drawing was too long to roll up before dark, so it stayed where it was. On the last seed bill there had been a little space:

::: {.verse}
**Where Is the Field?**

| Each floor has got a number, and
| Below its line the misses stand.
| When One stands there, a round is through.
| If rounds are odd, you must climb two.
|
| So seven needs a stair of four,
| And sixty-one needs eighteen more.
| Each d that's not a square has got
| An answer, and in fact a lot.
|
| But when they told the notary,
| She asked them where the field might be.
| It's wider than the sun, and still
| They meant to lay it on their hill.
:::

Alice was not thinking about the size. The tower goes on above floor twenty-two, round after round, and every twenty-two floors there stands another answer. From the giant itself one gets more answers too, by multiplying it by itself again and again. Are these the same answers, or does the one way find some that the other has missed?

## The mathematical secret

> **Theorem.** Let $d$ be a positive whole number that is not a square. Let $k$ be the length of the period of the continued fraction of $\sqrt d$, and let $p_0/q_0,\ p_1/q_1,\ p_2/q_2,\ \ldots$ be its convergents.
>
> **1.** Each solution of $x^2-d\,y^2=\pm1$ with $x,y>0$ is one of the pairs $(p_n,\ q_n)$.
>
> **2.** The solutions are the pairs on the floors $k,2k,3k,\ldots$: $p_{jk-1}^2-d\,q_{jk-1}^2=(-1)^{jk}$ for $j=1,2,3,\ldots$
>
> **3.** So $x^2-d\,y^2=1$ always has a solution with $y>0$. The smallest one is $(p_{k-1},\ q_{k-1})$ if $k$ is even, and $(p_{2k-1},\ q_{2k-1})$ if $k$ is odd.

How to read the signs: $p_n/q_n$ is the fraction that we have on floor $n+1$, because the convergents are counted from $0$. The number $j$ says how many rounds we have climbed. The expression $(-1)^{jk}$ is $1$ if $jk$ is even, and $-1$ if it is odd.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The tower of $\sqrt d$ | A stair that begins again | Get all good fractions in order |
| The gap | One gap is laid into the one before it | Understand what the floors count |
| Denominator and miss | The number below the line, one floor higher | See the miss without squaring |
| The end of the period | The floor whose denominator is 1 | Find the smallest answer |
| An odd period | Go round twice | Get from $-1$ to $1$ |

## Think about it

1. The tower for $\sqrt{17}$ has the floors $4$, and then $8,8,8$ for ever. What do you know at once about the answers for $17$ fields?
2. Why does the tower tell us nothing for $d=16$?
3. Oliver finds a floor with the miss $-3$ and would like to stop there, because the pair is small. What could he do with it, and what could he not do?

::: {.answers}
**Answers.** 1. The period has the length $1$, which is odd. So the ground floor already gives the miss $-1$: $4^2-17\cdot1^2=-1$. The second floor gives the miss $1$, and the pair is $(33,\ 8)$, since $1089=17\cdot64+1$. 2. The root is $4$, a whole number. The tower has only a ground floor, nothing is left over, and nothing can come back. This fits: for a square $d$ there is no answer apart from the trivial one. 3. He has a good fraction for the root, so it is useful for measuring. It is no answer. If he multiplies the pair by itself, the miss is $9$, and to get $1$ he would have to divide both sides by $3$, which often does not work.
:::

## History notes

**An hour or two.** After Fermat's challenge of 1657 the French mathematician Frenicle, who had made a long table of such answers, asked William Brouncker in England for the case of $313$ fields. Brouncker found it. The large side is $32{,}188{,}120{,}829{,}134{,}849$, a number with seventeen digits, and he said that it had cost him "an hour or two". He had a method that works like a tower, so he did not have to try one side after the other. For $313$ there are thirty-four floors.

*Source: MacTutor, "Pell's equation".*

**From always to always.** Brouncker's method found an answer each time that somebody tried it. That there is an answer for every $d$ is another matter, and at first no reason was given. Hendrik Lenstra writes that at that time all that was obvious was this: if there is a solution, the method will find one. Joseph-Louis Lagrange was the first to publish a proof that there always is one. It was printed in 1773, more than a hundred years after Brouncker, and it uses the fact that the tower comes back.

*Source: H. W. Lenstra, "Solving the Pell equation", MSRI Publications 44, 2008; MacTutor, "Joseph-Louis Lagrange".*
