---
title: The Meadow Is Cut and Sold
form: 2
quote: "My share is the smaller one. I can hear it in the voices of the geese."
by: "The younger of the two sisters, before anything had been measured"
---

Professor Abel had bought a whole meadow for thinking out of doors, and in the second week he noticed that he did all his thinking on one patch, between the thirtieth and the sixtieth metre. He kept that patch. He was willing to sell the rest at the price that he had paid himself, $3$ crowns for $100$ square metres. The baker took the first thirty metres for his rye. The last forty went to two sisters who kept geese and had not agreed about anything for years.

The whole meadow had cost $160$ crowns. Its area, $5333\frac13$ square metres, is the one number that no row of boards inside ever passes and no row of sheets outside ever falls below. This number is called the integral of the depth. Now there were several pieces with several fences, and the professor was afraid that a little land might get lost at each cut. Do the areas of the pieces add up to the area of the whole? The rule that answers him is called **additivity**, and it was already standing in the grass.

![Figure 1. The meadow with its two cuts. The baker has the first thirty metres, the professor keeps the next thirty, the sisters get the last forty.](figs/01-en.svg)

## One more post

The old posts stood at $0,20,40,60,80$ and $100$ metres. At $60$ there was a post already, but the cut at $30$ went through the middle of a strip. So Mrs Rood knocked in one more post there. From the tale of the fence posts we know that an extra post never makes the boards smaller and never makes the sheets larger. Here the boards of the strip grew from $480$ to $530$ square metres, and the sheets shrank from $720$ to $650$.

![Figure 2. The strip from 20 to 40 before and after the extra post at 30. Now each board and each sheet belongs to one buyer.](figs/02-en.svg)

Now no board and no sheet lies across a cut. Each belongs to one buyer. So Alice only had to sort them into three heaps, and she did not need to measure again.

| Piece | Boards | Sheets | Doubt |
|---|---:|---:|---:|
| 0 to 30, the baker | 640 | 770 | 130 |
| 30 to 60, the professor | 1010 | 1480 | 470 |
| 60 to 100, the sisters | 2800 | 4080 | 1280 |
| the whole meadow | 4450 | 6330 | 1880 |

Each column adds up, and it must. The last line is the three heaps pushed together again. This is so for every row that has a post at each cut.

The table tells two things. First, each piece has an area of its own. The doubt of a piece is never larger than the doubt of the whole, because the three doubts add up to it and none of them is less than nothing. Whoever wins the bet for the whole meadow has won it for each piece. Secondly, the three areas together lie between the boards and the sheets of the whole meadow, for every such row. What about a row without a post at a cut? Put the missing post in. The boards do not become less by this and the sheets do not become more, so the three areas together lie between the old boards and sheets too. But one number alone lies between all the boards and all the sheets, and that is the area of the whole meadow. So the three areas make exactly this number.

$$690+1230+3413\tfrac13=5333\tfrac13.$$

These numbers come from the cubes of the first tale. Up to the place $x$ the meadow is a rectangle of $20x$ square metres and a crooked corner, and the corner is a third of its box, which is $x$ long and $\frac{x^2}{100}$ deep. Up to $30$ this makes $600+90=690$. Up to $60$ it makes $1200+720=1920$, and so $1230$ are left for the professor.

The baker pays $20.70$ crowns, the sisters pay $102.40$, and the professor's patch has cost him $36.90$. Together this is $160$ crowns. Nothing was lost in the cuts, because a fence that is only a line has no area.

![Figure 3. The boards and the sheets of the three buyers, moved apart. Pushed together again they are the boards and the sheets of the whole meadow.](figs/03-en.svg)

## The slanting path

The sisters did not want to have a piece with a gate and a piece without one. They wanted to divide their land the other way, by a path that runs slantwise through it. At the $60$th metre the path is $40$ metres away from the road, and with each metre it comes one metre nearer, until it meets the road at $100$. The elder sister has the land between the road and the path. The younger has the land between the path and the river. At each place of the road the two depths together are the depth of the meadow.

![Figure 4. The slanting path. At each place of the road the depth of the elder sister's part and the depth of the younger sister's part make the depth of the meadow.](figs/04-en.svg)

"Then our boards must add up too," said the elder. Mrs Rood tried it with one single strip, $40$ metres wide.

| One strip of 40 metres | Least depth | Greatest depth | Boards | Sheets |
|---|---:|---:|---:|---:|
| the elder sister | 0 | 40 | 0 | 1600 |
| the younger sister | 16 | 120 | 640 | 4800 |
| both added | 16 | 160 | 640 | 6400 |
| the land undivided | 56 | 120 | 2240 | 4800 |

This time nothing adds up. The elder sister's land is shallowest at the far end, where the path meets the road. The younger sister's land is shallowest at the near end. The board of each stops at her own shallowest place, and these are two different places. But at each place of the road each sister has at least her own least depth, and so the two together have at least $0+16$ metres. The undivided land can therefore always bear a board that is at least as deep as the two boards together. In the same way, its sheet is never deeper than the two sheets together.

![Figure 5. The least depths of the two parts are at opposite ends of the strip. Added, they give less than the least depth of the undivided land.](figs/05-en.svg)

So the order is always the same: the boards of both, then the boards of the undivided land, then its sheets, then the sheets of both. The undivided land is squeezed in between. And the sisters' doubts can be made as small as one likes. Each part has an edge that only falls or only rises, so its leftover pieces fit into one crate, $\frac{40}n$ metres wide for $n$ strips. The elder's crate is $40$ metres high, the younger's $120-16=104$. This makes $\frac{1600}n$ and $\frac{4160}n$, together $\frac{5760}n$ square metres. The sum of the two areas and the area of the undivided land both lie in this gap. So they differ by less than any difference that one can name, and that means that they are equal. **The areas of the two parts add up to the area of the whole**, although their boards do not. The elder sister has half a square with sides of $40$ metres, which is $800$ square metres. So $3413\frac13-800=2613\frac13$ are left for the younger. She had complained the most, and her share is the larger one.

## Land that is owed

Then the miller put his paper on the table. The professor had signed it before he bought the meadow. The miller had a right of way through it, and he gave it up for a promise: the professor would get him the garden across the road. The garden still belonged to the Road Office. It is $60$ metres long and $\frac{x(60-x)}{100}$ metres deep.

How large is it? Put beside it a crooked corner that is $\frac{x^2}{100}$ metres deep. At each place the two depths together are $\frac{60x}{100}$ metres, and this is a triangle, $60$ metres long and $36$ metres deep at its end. It has $\frac12\cdot60\cdot36=1080$ square metres. The corner is a third of its box, $\frac13\cdot60\cdot36=720$. By the rule of the two sisters $1080-720=360$ square metres are left for the garden.

Mrs Rood had a rule for such papers. Land between the road and the river counts as something that one has. Land on the other side of the road counts here as something that one owes, and she writes its depth with a minus sign. In the middle of the garden the depth is then not $9$ metres but $-9$.

![Figure 6. The meadow above the road and the owed garden below it, drawn deeper than it is so that one can see it. Below the road the deepest place has the smallest number.](figs/06-en.svg)

Something curious happens to the boards and the sheets. With six strips, the boards inside the garden have $260$ square metres and the sheets over it have $440$. As a debt they are $-260$ and $-440$. Now the sheets give the smaller number, because whoever owes more has less.

| The garden in six strips | Not more than the area | Not less than the area | Doubt |
|---|---:|---:|---:|
| as land | 260 | 440 | 180 |
| as a debt | −440 | −260 | 180 |

The two have changed places, and the doubt is as large as before. So a debt can be measured as well as a piece of land, and the bet is won for the one when it is won for the other. The integral of the garden with the minus sign is $-360$. Mrs Rood wrote the professor's account for the day on which he bought the meadow, when all three pieces were his and the garden was owed:

$$5333\tfrac13-360=4973\tfrac13.$$

He bought the garden from the Road Office for $10.80$ crowns, gave it to the miller, and tore up the paper.

But the number $4973\frac13$ must not be given to the man who mows. He has to mow on both sides of the road, and the grass of a debt is as long as any other. For him all depths count without their sign, and he has $5333\frac13+360=5693\frac13$ square metres before him. An account can even come to zero although there is a great deal of land, when one owes just as much as one has.

![Figure 7. Two questions about the same land. The account subtracts the garden, the mower adds it.](figs/07-en.svg)

::: {.verse}
**Cut and Sold**

| They cut it across, and a post at the cut
| Kept each of the boards in the piece it was put.
| They cut it aslant, and the boards came out less,
| But squeezed in between, there was nothing to guess.
|
| The land past the road was a thing to be owed.
| They wrote it with minus, that side of the road.
| The biggest of sheets gave the smallest amount,
| And minus it stood in the final account.
:::

## The road so far

![Figure 8. Three ways to cut, and three reasons. All of them lead to the same rule: the areas add up.](figs/08-en.svg)

The professor sat on his patch again. Across the road, behind the garden, he saw a bank of earth, high in the middle and flat at both ends, and he would like to have a level lawn there for playing bowls. Nobody is to bring earth, and nobody is to cart any away. How high will the lawn be, and is there a place on the bank where one need not dig at all?

## The mathematical secret

> Let $f$ and $g$ be integrable on $[a,b]$, and let $c$ be a number.
>
> **Cut across.** For $a<d<b$, $f$ is integrable on both parts, and
>
> $$\int_a^b f=\int_a^d f+\int_d^b f.$$
>
> **Cut along, and multiply.** $f+g$ and $cf$ are integrable, and
>
> $$\int_a^b(f+g)=\int_a^b f+\int_a^b g,\qquad\int_a^b cf=c\int_a^b f.$$
>
> **Order.** If $f(x)\le g(x)$ everywhere on $[a,b]$, then $\int_a^b f\le\int_a^b g$.
>
> **Size.** $|f|$ is integrable, and $\left|\int_a^b f\right|\le\int_a^b|f|$.

How to read the signs: $\int_a^b f$ is the integral of $f$ from $a$ to $b$. $|f|$ is $f$ without its minus signs, the mower's depth. The reason for the second line is the squeeze, for every partition $P$:

$$L(f,P)+L(g,P)\le L(f+g,P)\le U(f+g,P)\le U(f,P)+U(g,P).$$

For a negative $c$ the lower and the upper sum change places, as they did in the garden. For the order, $g-f$ is never negative, so none of its boards is. For the size, $|f|$ varies on each piece no more than $f$ does, so its doubt is no larger. The converse is false: $|f|$ can be integrable when $f$ is not. The last tale of this chapter has a function that shows it.

One agreement makes the first rule easier to use. We write $\int_a^a f=0$ and $\int_b^a f=-\int_a^b f$: whoever walks back along the road subtracts what was added before. Then the rule holds for $a$, $b$ and $d$ in any order. The rule about order needs $a<b$.

With known pieces one can now build new ones. From $\int_0^1x^2\,dx=\frac13$ and $\int_0^1x\,dx=\frac12$ follows

$$\int_0^1(3x^2-2x+5)\,dx=3\cdot\tfrac13-2\cdot\tfrac12+5=5.$$

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cut across | One more post at the cut | Sum the pieces |
| Cut along | Two sisters and a slanting path | Take a sum of functions apart |
| Boards of a sum | The shallowest places at opposite ends | Not to add lowest values |
| Below the road | A garden that is owed | Areas with a sign |
| Without the sign | The man who mows both sides | Ask for land or for the account |

## Think about it

1. Up to the $80$th metre the meadow has $3306\frac23$ square metres, up to the $50$th it has $1416\frac23$. How large is the piece between them?
2. A strip of land is $5$ metres deep above the road for $20$ metres, and then $20$ metres deep below the road for $5$ metres. What is the integral of the depth, and how much grass is mown?
3. The depth of a meadow is doubled everywhere. What happens to each board, to each sheet and to the area?

::: {.answers}
**Answers.** 1. $3306\frac23-1416\frac23=1890$ square metres. The piece up to $50$ and the piece from $50$ to $80$ make the piece up to $80$. 2. The integral is $5\cdot20-20\cdot5=0$, and $200$ square metres are mown. 3. Each board and each sheet becomes twice as deep at the same width, so all sums are doubled. The area lies between the doubled sums, and it is doubled too.
:::

## History notes

**The two small letters.** In the sign $\int_a^b$ the beginning and the end of the road stand at the bottom and at the top of the long S. Joseph Fourier made this way of writing known with his book on heat, "Théorie analytique de la chaleur", in 1822, where it stands on page 252. He had used it a little earlier in the Mémoires of the French Academy for 1819 and 1820. Before him, Leonhard Euler was the first to have a sign for the two ends. He wrote them in brackets, with the Latin words "ab" for "from" and "ad" for "to".

*Source: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics.*
