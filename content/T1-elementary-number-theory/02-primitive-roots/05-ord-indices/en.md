---
title: Multiplying with a List of Hours
form: 2
quote: "The soup was on time. It was the stone that came early."
by: "The cook, in a note to the school"
---

The cook wanted to know only one thing about the dance: when to open the window.

Her kitchen window looks out on stone 9 of the yard, and a dancer who stands there gets a bowl of soup. He stands there only until the next beat. On the first evening the cook put the bowl on the sill at beat 9, which seemed natural for stone 9. The dancer had been there at beat 8.

So Alice copied the plates of the lock in the hall and nailed the list to the wall of the dressing room, beside the mirror. It tells the way of dancer 2 on the thirteen stones. He starts on stone 1 at beat 0, multiplies by 2 at each beat, and throws away full rounds of thirteen.

![Figure 1. The list on the wall. The upper strip goes by the beats and tells the stone, the lower strip goes by the stones and tells the beat.](figs/01-en.svg)

The upper strip is for the dancer. He asks where he is at beat 5. The lower strip is for the cook. She asks when he is on stone 9, and finds beat 8. This beat is called the **index** of the stone, and one writes $\operatorname{ind}_2(9)=8$. The small 2 is the number of the dancer. He must be a primitive root, one who visits all the units, or there would be stones without an index.

One is tempted to take the index for a property of the stone, like its weight. On the second evening dancer 6 danced in his place. The cook looked at the list, opened the window at beat 8 and held out the soup. Dancer 6 goes 1, 6, 10, 8, 9, so he had passed at beat 4. At beat 8 he was on stone 3 and waved. Each dancer who visits everybody has a list of his own. The index depends on him, and that is why his number is written beside it.

::: {.verse}
**The Soup for Stone Nine**

| The soup was hot, the sill was wide,
| The beat was nine, the cook looked out.
| There stood no dancer there outside,
| There was a leaf that blew about.
|
| "At eight," said Alice, "he was here."
| "At eight? On nine?" the cook said. "Why?"
| She stirred the soup, she shed a tear,
| And gave it to a passing fly.
:::

## What happens to the stones if one adds the beats

The list can do more than feed people. Take two stones, look up their beats and add them. Then look which stone belongs to the sum.

| Two stones | Their beats | Sum of the beats | Stone at this beat |
|---:|---:|---:|---:|
| 3 and 4 | 4 and 2 | 6 | 12 |
| 2 and 5 | 1 and 9 | 10 | 10 |
| 3 and 3 | 4 and 4 | 8 | 9 |
| 2 and 6 | 1 and 5 | 6 | 12 |

In the last column stands the product of the two stones each time. The list multiplies, and one has only added.

This is no chance, because the beat says how often one has doubled. Whoever stands on 3 has started on 1 and doubled four times. Whoever stands on 4 has doubled twice. If one multiplies the two stones, all these doublings come together, four and two, so it is six. In signs this is $2^4\cdot2^2=2^{4+2}$. Full rounds may be thrown away on the way, as always, and the stone stays the same. Dancer 6 collects sixes in place of twos, and the sum works on his list in the same way.

Then Oliver wanted to know $7\cdot8$. The beats are 11 and 3, and that makes 14. But the list ends at 11. In this school one learns on the first day to throw away thirteens, so Oliver threw one away, kept 1, and read off stone 2. But $7\cdot8=56$ is $4\cdot13+4$, so it is stone 4.

The dial has thirteen stones, but the dance comes back to stone 1 after twelve beats, and then the list begins again from the top. So on the list one throws away **twelves**. $14-12=2$, and at beat 2 there is stone 4. The stones are counted modulo 13 and the beats modulo $\varphi(13)=12$.

$$\operatorname{ind}_g(ab)\equiv\operatorname{ind}_g(a)+\operatorname{ind}_g(b)\pmod{\varphi(n)}$$

To make sure that he would never do it wrong again, Oliver took two round trays from the kitchen, a large one and a small one, and put them on one pin. On the rim of each he wrote the twelve stones, in the order of the dance and not by size: 1, 2, 4, 8, 3 and so on. To multiply by 7, one turns the small tray until its 1 lies at the 7 of the large one. Then beside each stone of the small tray lies its product with 7. Beside 8 lies 4. The trays add the beats, and because they are round, they throw away twelves without being told.

![Figure 2. Two trays on one pin. The 1 of the small tray lies at the 7 of the large one. Beside the small 8 stands the product with 7, which is 4.](figs/02-en.svg)

## Whose handkerchief is it?

On Tuesday there was a handkerchief on stone 5. It was known that it had fallen at beat 3, but not who had danced there at that time.

Dancer $x$ starts on 1, and at beat 3 he is on $x\cdot x\cdot x$. So one looks for all $x$ with $x^3\equiv5\pmod{13}$. This is an equation with a third power, and it looks unpleasant. The list makes something simple out of it. Let $y$ be the beat that belongs to the stone $x$. Three equal factors give three equal beats to add, so the stone $x^3$ belongs to the beat $3y$. And stone 5 belongs to beat 9. What is wanted is a $y$ whose triple is 9 on a clock with twelve hours.

One finds $y=3$ at once. But 7 does it as well, for 21 is 9 after one round of twelve is thrown away, and so does 11, for $33=24+9$. At the beats 3, 7 and 11 the list has the stones 8, 11 and 7. The handkerchief had three possible owners. All three came to fetch it.

![Figure 3. Where the twelve dancers are at beat 3. They come together on four stones, three on each, and the other eight stay empty.](figs/03-en.svg)

On Wednesday there was one on stone 2, lost at beat 3 as well. Stone 2 belongs to beat 1. But three times a number is always a multiple of three, and it remains one if one takes away twelves. It is never 1. Nobody can stand on stone 2 at beat 3. The wind had brought it.

| Found on | Lost at | The beat $y$ must satisfy | So $y$ is | Dancer |
|---:|---:|---|---|---|
| stone 5 | beat 3 | $3y\equiv9\pmod{12}$ | 3, 7 or 11 | 8, 11 or 7 |
| stone 2 | beat 3 | $3y\equiv1\pmod{12}$ | impossible | nobody |
| stone 7 | beat 5 | $5y\equiv11\pmod{12}$ | 7 | 11 |

What decides between three, none and one is the greatest common divisor $d$ of the beat and 12. For beat 3 it is 3, and the dancers arrive in threes. For beat 5 it is 1, and each stone gets exactly one dancer. In general either exactly $d$ dancers stand on a stone or nobody does, and only $12:d$ stones are used at all.

One can test a stone even without the list. The stones that are used at beat 3 are those whose own beat is a multiple of 3. If one takes such a beat four times, it is a multiple of twelve, and one is home. So $a^4\equiv1$ says yes. It is true for 5, because $5^4=625=48\cdot13+1$, and false for 2, because $2^4=16$ is 3.

## Quickly there, slowly back

All this is comfortable as long as somebody has written the list. The largest yard, behind the school, has 101 stones, and dancer 2 visits a hundred of them. Where is he at beat 69? One need not dance 69 beats. Squaring a stone doubles its beat, so six squarings lead to the beats 2, 4, 8, 16, 32 and 64. And $69=64+4+1$, so the stones of these three beats are multiplied: $79\cdot16\cdot2=2528$, and that is stone 3.

Now ask it the other way round. At which beat is dancer 2 on stone 3? The squares do not help, and the list for this yard gives no hint either. Stones that lie side by side have beats that lie far apart.

![Figure 4. The list for 101 stones as points. To the right the stone, upwards the beat. Stone 2 has beat 1, stone 3 has beat 69, stone 4 has beat 2.](figs/04-en.svg)

Must one write down all hundred beats? Alice found something shorter. She wrote only the first ten stones on a slip of paper: 1, 2, 4, 8, 16, 32, 64, 27, 54, 7, at the beats 0 to 9. Then she started on stone 3 and went backwards, in leaps of ten beats. Ten doublings multiply by 14, because $2^{10}=1024$ is 14, and 65 undoes this, because $14\cdot65=910=9\cdot101+1$. So each leap back multiplies by 65: from 3 to 94, then to 50, 18, 59, 98 and 7. And 7 is on her slip, at beat 9. She had made six leaps, so the beat she was looking for was $6\cdot10+9=69$.

This cannot fail. Each beat below 100 consists of tens and ones. After at most nine leaps the tens are used up, and what is left is on the slip. Twenty looks do the work of a hundred. For a million stones it is about two thousand looks, always twice the square root.

![Figure 5. The hundred beats as a board. The slip is the blue row at the bottom. The leaps of ten go down one column until they hit it.](figs/05-en.svg)

## A secret, called across the yard

That there is quick and back is slow can be useful. Alice stood at one end of the yard and Oliver at the other, and they wanted to agree on a secret number. In between stood Lennadom, the tall mistress of the school, who hears everything.

They took a dial with 23 stones and dancer 5, and they said so aloud. Alice thought of a beat, 6, and kept it to herself. She only called where dancer 5 is at that beat: stone 8. Oliver kept the beat 15 and called stone 19. Then each took the number of the other as a new dancer. Alice let dancer 19 dance her 6 beats, Oliver let dancer 8 dance his 15 beats, and both arrived at stone 2. No wonder: six times fifteen fives are as many as fifteen times six fives.

$$19^6\equiv8^{15}\equiv5^{6\cdot15}\equiv2\pmod{23}$$

![Figure 6. What was called and what was not. Lennadom hears 23, 5, 8 and 19. The beats 6 and 15 and the stone 2 are never said.](figs/06-en.svg)

Lennadom had heard 8 and 19, and she multiplied them. This gives stone 14. But multiplying the stones only adds the beats, $6+15$, and here they are multiplied. For that she would need one of the two beats itself, and so an index.

With 23 stones she wrote the list on her sleeve in two minutes, and the biscuits of which the secret spoke were gone by evening. But let the number of stones be a prime with 600 digits. Then calling a stone costs a few thousand multiplications. The way back with leaps would need a number of steps that has about 300 digits, and the better methods that people have found are still far too slow. Is there a quick way back? Nobody knows one, and up to 2026 nobody has proved that there is none. The secret rests on a belief, and one should know that.

## The road so far

![Figure 7. The list and what one can do with it.](figs/07-en.svg)

::: {.verse}
**There and Back**

| From beat to stone the way is wide,
| A child can run it with a hoop.
| From stone to beat one needs a guide,
| Ten little steps, and soup, and soup.
|
| Then back in leaps of ten you go
| Until you land on one of those,
| And count the leaps, and then you know
| The beat that no one would disclose.
:::

On Thursday Lennadom took the list down. The children were expected, forty-eight of them, one for each unit of the dial with 65 stones, and on this dial nobody visits everybody, so there is no such list. All of them would start on stone 1 at the same beat, each with a different number on the back. The cook had only one bell, and she did not want to ring it forty-eight times. At which beat are all of them at home together?

## The mathematical secret

> **The index.** Let $g$ be a primitive root modulo $n$, and $a$ a unit. The **index** $\operatorname{ind}_g(a)$ is the only $k$ with $0\le k<\varphi(n)$ and $g^k\equiv a\pmod n$. It is also called the **discrete logarithm** of $a$. The following rules hold modulo $\varphi(n)$:
>
> $$\begin{gathered}\operatorname{ind}_g(ab)\equiv\operatorname{ind}_g(a)+\operatorname{ind}_g(b)\\\operatorname{ind}_g(a^m)\equiv m\cdot\operatorname{ind}_g(a)\end{gathered}$$
>
> **Powers that hit a stone.** Let $d=\gcd(k,\varphi(n))$. Then $x^k\equiv a\pmod n$ has a solution exactly when
>
> $$a^{\varphi(n)/d}\equiv1\pmod n,$$
>
> and then it has exactly $d$ solutions. Such an $a$ is called a **$k$-th power residue**. There are $\varphi(n)/d$ of them.

Two different moduli stand in these lines. The stones are counted modulo $n$, the beats modulo $\varphi(n)$. For $k=2$ and an odd prime $n=p$ one has $d=2$, so exactly half of the units are squares. The method with the slip is called **baby steps and giant steps**, and it needs about $2\sqrt{\varphi(n)}$ multiplications.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Index | The beat for the kitchen window | Turning a stone into an exponent |
| Product becomes sum | Two trays on one pin | Multiplying, and solving equations |
| Beats modulo $\varphi(n)$ | Thirteen stones, but twelve beats | Not falling into Oliver's trap |
| $d$ solutions or none | The three owners of a handkerchief | Deciding if $x^k\equiv a$ can be solved |
| Small steps, big leaps | A slip with ten stones | Finding a beat without the whole list |
| Quick there, slow back | The stone called across the yard | Agreeing on a secret in public |

## Think about it

1. Find the beats of the stones 10 and 12 on the list of dancer 2. Which stone does the list give for $10\cdot12$?
2. A handkerchief lies on stone 8, lost at beat 3. Test with $a^4\equiv1$ if a dancer can have lost it.
3. In the dial with 23 stones Alice takes the beat 3 in place of 6. Oliver calls 19 as before. What does she call, and what is the secret?

::: {.answers}
**Answers.** 1. The beats are 10 and 6. The sum is 16, and without twelve it is 4. At beat 4 there is stone 3, and indeed $120=9\cdot13+3$. 2. $8^2=64$ is 12, and $12^2=144$ is 1. So yes, and there are three possible owners: the dancers 2, 5 and 6. 3. She calls $5^3=125$, which is stone 10. The secret is $19^3$, which is stone 5.
:::

## History notes

**A table like the one of the logarithms.** The word "index" stands in the "Disquisitiones Arithmeticae" of Carl Friedrich Gauss, printed in 1801. He takes a primitive root as the base and calls the exponent of a number its index. He says himself what this is good for: such tables help with the numbers modulo a prime in much the same way that logarithms help with ordinary arithmetic, for there, too, a product becomes a sum. His example is the modulus 19 with the base 2. Gauss does not say if there was a kitchen with a window, but his table would have told the cook the right beat.

*Source: C. F. Gauss, "Disquisitiones Arithmeticae", articles 57 and 58, English translation on Wikisource.*

**Two people and a listener.** In 1976 Whitfield Diffie and Martin Hellman printed the way in which Alice and Oliver found their stone. Their paper begins with the sentence "We stand today on the brink of a revolution in cryptography". They give an example with a prime that is written with 200 digits 0 and 1: whoever calls a stone needs at most 400 multiplications, and whoever wants to go back with the best method then known needs about $10^{30}$ operations. But they also say that they have no proof that a listener must go this long way. So the safety of what Alice and Oliver called across the yard has been a belief from the first day.

*Source: W. Diffie and M. Hellman, "New Directions in Cryptography", IEEE Transactions on Information Theory 22 (1976), pages 644 to 654.*
