---
title: The Step That Comes Home
form: 2
quote: "I turned left at every corner and was back in time for my own breakfast."
by: "A guest of the kingdom, on a postcard to himself"
---

The crank stood at 3 and the hand at 1. Does the hand come back to 1 if one turns and turns? It does. On Friday morning, before the first parcel, Oliver turned the crank six times. At the sixth turn a small door sprang open above the dial, a wooden bird came out, called "Cuckoo!", and was gone again.

The postmistress put the kettle on. It is a rule of the house, older than the crank, that tea is served when the bird calls. And the bird calls each time the hand comes to the hour 1. Then the hand is "home", as the postmistress says.

What had the hand done until then? Each turn multiplies by 3, and of the result only the hour is kept. So 1 became 3. Then came 9, which is 2 on this clock, then 6, then 18, which is 4, then 12, which is 5, and in the end 15, which is 1.

![Figure 1. The crank is set to 3. The small numbers count the turns. The hand visits all the hours from 1 to 6 and is home after six turns.](figs/01-en.svg)

Oliver said that it had to be six, because the clock has seven hours and nothing ever comes to 0. That was a good guess. But the crank can be set to other numbers too, and Alice tried them.

| Crank | Start | 1 | 2 | 3 | 4 | 5 | 6 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | **1** |
| 2 | 1 | 2 | 4 | 1 | 2 | 4 | **1** |
| 3 | 1 | 3 | 2 | 6 | 4 | 5 | **1** |
| 4 | 1 | 4 | 2 | 1 | 4 | 2 | **1** |
| 5 | 1 | 5 | 4 | 6 | 2 | 3 | **1** |
| 6 | 1 | 6 | 1 | 6 | 1 | 6 | **1** |

Some are home earlier and then walk the same round again. But after six turns all are home. Only the 0 is missing in the table. A crank at 0 sends the hand to 0 with the first turn, and there it stays for ever.

In these six rows the bird called fifteen times. The postmistress is a woman who keeps to a rule. She was at her fifteenth cup when Alice, to give her a rest, put another dial on the clock.

## The bird that did not come

It was the dial with ten hours. Oliver expected the bird after nine turns. He set the crank to 2.

The hand went from 1 to 2, to 4, to 8, to 6 and to 2. From there it went round and round through the same four hours, and the 1 was not one of them. Oliver turned a hundred times. The driver came in for his cup and got none.

::: {.verse}
**No Tea Today**

| We put the dial of ten in place
|     And set the crank to two.
| The hand went two, four, eight and six,
|     And round again it flew.
|
| The kettle stood upon the stove,
|     The cups stood in a row.
| The bird is waiting for the One,
|     And there we never go.
:::

![Figure 2. Ten hours, and the crank is set to 2. The hand leaves the 1 and falls into a round without it.](figs/02-en.svg)

So Oliver's rule "one turn less than there are hours" is no rule for all clocks. What have seven hours that ten do not have? Seven is a prime. But why should that matter to a crank? Six rows of a table say nothing about a clock with 61 hours, and nobody wants to turn that one sixty times for each number.

## Six letters change their places

In the wall beside the clock are the pigeonholes. Alice took the holes 1 to 6 and put a letter into each. Then she gave one order to all the letters: multiply the number of your hole by 3, on the clock with seven hours. The letter from hole 1 goes to 3, since $3\cdot1=3$. The letter from hole 2 goes to 6. The letter from hole 3 goes to 2, since $3\cdot3=9$ stands at 2, and so on.

![Figure 3. Six letters, and each goes to three times its number on the clock. Afterwards each hole has one letter again.](figs/03-en.svg)

The letters went to 3, 6, 2, 5, 1 and 4. No hole was left empty, and none had two. There are two reasons for this.

First, no letter gets to 0. For that, 7 would have to go into 3 times the number of the hole. By Euclid's lemma (tale 9.1) it would then go into 3 or into a number from 1 to 6, and it goes into neither. Second, no two letters meet. If 3 times one hole and 3 times another were the same hour, one could cancel the 3, for that is allowed on a prime clock (tale 9.4). So it would have been one hole from the start. Six letters, none at 0 and no two together: the six holes are full again.

Now multiply. Before the move the numbers of the full holes have the product $1\cdot2\cdot3\cdot4\cdot5\cdot6=720$. After the move the same six holes are full, so the product of their numbers is 720 again. One can also calculate it letter by letter, and each letter brings a 3 along:

$$(3\cdot1)\cdot(3\cdot2)\cdot(3\cdot3)\cdot(3\cdot4)\cdot(3\cdot5)\cdot(3\cdot6)=3^6\cdot720.$$

As a number this is much larger than 720, because $3\cdot4$ is 12 and not 5. But on the clock 12 and 5 are the same hour, and one may take remainders before one multiplies. So $3^6\cdot720$ and $720$ stand at the same hour. All the factors of 720 are numbers from 1 to 6, so 7 does not go into 720, and one may cancel it. What remains is

$$3^6\equiv1\pmod7.$$

So six turns by 3 lead from 1 to 1. The calculation agrees: $3^6=729=104\cdot7+1$.

May one put other numbers in the place of the 3 and the 7? Of the 3 we used only that 7 does not go into it. Of the 7 we used only that it is a prime, for Euclid's lemma and for the cancelling. So the same letters prove the sentence for each prime clock. If the number of hours is a prime $p$, and if $p$ does not go into $a$, then the hand is home after $p-1$ turns by $a$. The professor, who had come for tea and had stayed for the letters, told them that this is **Fermat's little theorem**.

On the dial with ten hours the proof breaks at a place one can point to. With the crank at 2 the letters from 1 and from 6 both go to 2, and the letter from 5 goes to 0. No odd hole gets any letter at all. "The same holes as before" is the sentence that is false there.

![Figure 4. The same order with ten hours and the crank at 2. Two letters meet in each of the holes 2, 4, 6 and 8, and one lands at 0.](figs/04-en.svg)

## The turn that takes back a turn

Look at the last step before home. By 3 the hand stood at 5, and one more turn brought it to 1. So $5\cdot3\equiv1$. Whoever turns once by 3 and then once by 5 has multiplied by 15, and on this clock that is the same as multiplying by 1. The 5 takes back what the 3 has done.

Two such numbers are **inverse** to each other. On the clock with seven hours each hour except 0 has its inverse. It is the hour at which the hand stands one step before home.

On the dial with ten hours one must look more closely. There $3\cdot7=21$ stands at 1, and $9\cdot9=81$ too, and $1\cdot1$ anyway. The 2 has no inverse, since each multiple of 2 is even and can never stand at 1. For the 5 it is the same with the fives. But 1, 3, 7 and 9 have no common divisor with 10 except 1, so they may be cancelled (tale 9.4). Put a letter into each of the ten holes and set the crank to one of these four numbers. No two letters meet, so all ten holes are full again. One letter lies in hole 1, and it came from the inverse.

![Figure 5. Who is inverse to whom. With seven hours each hour but 0 has an inverse, with ten hours only 1, 3, 7 and 9.](figs/05-en.svg)

Now put letters only into the holes 1, 3, 7 and 9, and leave the crank at one of these four numbers. The four letters change places among themselves. Why does none leave the four holes? None of the four numbers has a factor 2 or a factor 5. Then the product of two of them has none either, and so it stands at 1, 3, 7 or 9 again. No two letters meet, since one may cancel. So the same proof gives home after **four** turns. By 3 the hand goes 1, 3, 9, 7, 1, and the driver got his tea. In general the number of turns is the number of hours that have an inverse. This is **Euler's theorem**. On a prime clock only the 0 is without an inverse, and Euler's theorem is Fermat's.

## What a round is good for

Where does the hand stand after a hundred turns by 3 on the clock with seven hours? Six turns are a full round. A hundred turns are sixteen rounds and four turns, and after four turns it stands at 4. So $3^{100}$ leaves the remainder 4, and nobody has seen the number, which has 48 digits.

There are two clocks here. One shows the hour and has seven hours. The other counts the turns and has only six.

![Figure 6. The turns have a clock of their own, with six places. A hundred turns end where four turns end.](figs/06-en.svg)

And can the bird tell us which numbers are prime? Build a clock with $n$ hours, set the crank to 2 and turn $n-1$ times. If the bird does not call at the last turn and $n$ is odd, then $n$ is certainly not prime, for Fermat's theorem would have brought it. For $n=9$ one gets $2^8=256=28\cdot9+4$. No bird, so 9 is composite, and we know this without a divisor.

But if the bird calls, take care. For 341 hours $2^{10}=1024=3\cdot341+1$, so the hand is home after 10 turns and therefore also after 340. The bird calls. And yet $341=11\cdot31$.

| Hours | Turns by 2 | The hand stands at | The bird | Prime? |
|---:|---:|---:|---|---|
| 7 | 6 | 1 | calls | yes |
| 9 | 8 | 4 | is silent | no, 3 · 3 |
| 11 | 10 | 1 | calls | yes |
| 15 | 14 | 4 | is silent | no, 3 · 5 |
| 341 | 340 | 1 | calls | no, 11 · 31 |

So the bird calls for each odd prime, and now and then for another number.

## The road so far

![Figure 7. What lies on what. The letters need that one may cancel. The two theorems lie on the letters, and Euler's also needs the hours with an inverse.](figs/07-en.svg)

::: {.verse}
**Six Letters**

| Six letters moved, and each one found
|     A pigeonhole its own.
| The holes were full as they had been,
|     And nought was left alone.
|
| Each letter brought a three along,
|     The hour stayed the same.
| So six full turns by three lead home
|     To One, from which we came.
|
| But take a prime to count the hours,
|     And do not turn by nought,
| Or else two letters may collide,
|     And home be vainly sought.
:::

When the crank was back in the drawer, a boy brought a message from the castle. Something precious was coming to the post office on Saturday, and for the night before it the king was sending his guards. The postmistress had to cook soup and air the beds. The boy did not know how many guards there were. He knew only that they do not let themselves be counted. How does one lay the table for such people?

## The mathematical secret

Here $p\nmid a$ means that $p$ does not divide $a$, and $\gcd(a,n)$ is the greatest common divisor of $a$ and $n$.

> **Fermat's little theorem.** Let $p$ be a prime and $a$ an integer with $p\nmid a$. Then $a^{p-1}\equiv1\pmod p$. For each integer $a$, also for a multiple of $p$, one has $a^p\equiv a\pmod p$.
>
> **Inverse.** Let $n\ge2$. An integer $a$ has an inverse modulo $n$, that is, a $b$ with $a\cdot b\equiv1\pmod n$, if and only if $\gcd(a,n)=1$. All inverses of $a$ are then congruent modulo $n$.
>
> **Euler's theorem.** Let $\varphi(n)$ be the number of the integers from $1$ to $n$ that have no common divisor with $n$ except $1$. If $\gcd(a,n)=1$, then $a^{\varphi(n)}\equiv1\pmod n$.

One reads $\varphi(n)$ as "phi of $n$". So $\varphi(10)=4$ counts 1, 3, 7 and 9, and for a prime $\varphi(p)=p-1$.

**Two forms of Fermat's theorem.** If $p$ does not divide $a$, multiply $a^{p-1}\equiv1$ by $a$ to get $a^p\equiv a$. If $p$ divides $a$, then $a^p$ and $a$ both stand at $0$.

**Why the inverse exists.** If $\gcd(a,n)=1$, there are integers $x$ and $y$ with $xa+yn=1$ (Bézout's identity, Chapter 8). Modulo $n$ this says $xa\equiv1$, and $x$ is the inverse. Euclid's algorithm finds it. For $a=17$ and $n=60$ it gives $53$, and $17\cdot53=901=15\cdot60+1$. The other way round, let $ab-1$ be a multiple of $n$. Then a common divisor of $a$ and $n$ also divides $1$.

**The letters in general.** Let $r_1,r_2,\dots,r_k$ be the $k=\varphi(n)$ hours with an inverse. No prime divides both $n$ and $a\cdot r_i$, for by Euclid's lemma it would divide $a$ or $r_i$. So each $a\cdot r_i$ stands at one of these hours again. No two of them stand at the same hour, since $a$ may be cancelled. They are the same $k$ hours in another order, and

$$a^k\cdot r_1r_2\cdots r_k\equiv r_1r_2\cdots r_k\pmod n,$$

and the product $r_1r_2\cdots r_k$ may be cancelled too.

**Large powers.** One need not turn a hundred times. By squaring one gets $3^2\equiv2$, $3^4\equiv4$, $3^8\equiv2$, $3^{16}\equiv4$, $3^{32}\equiv2$ and $3^{64}\equiv4$ modulo $7$. And $100=64+32+4$, so $3^{100}\equiv4\cdot2\cdot4=32\equiv4$. That is eight multiplications in place of 99.

**A warning.** The converse of Fermat's theorem is false. We have $2^{340}\equiv1\pmod{341}$, and $341$ is composite.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Home after $p-1$ turns | The bird that calls for tea | Large powers on a prime clock |
| The same hours in another order | Six letters that change their holes | The reason for the theorem |
| No home by 2 on ten hours | The kettle that stays cold | See where the proof needs a prime |
| Inverse | The 5 takes back what the 3 has done | Divide on a clock |
| Euler's theorem | Only four letters, in 1, 3, 7 and 9 | Clocks that are not prime |

## Think about it

1. Find the inverse of 4 on a clock with nine hours. Has 6 one there too?
2. What is the remainder of $5^{100}$ when it is divided by 13?
3. On a clock with twelve hours 1, 5, 7 and 11 have an inverse. So by Euler the hand is home after four turns. When does it really come home by 5, by 7 and by 11?

::: {.answers}
**Answers.** 1. $4\cdot7=28=3\cdot9+1$, so the inverse is 7. The 6 has none, because 3 goes into 6 and into 9, and a multiple of 6 can never be 1 more than a multiple of 9. 2. After 12 turns the hand is home. $100=8\cdot12+4$, so $5^4$ is enough. $5^2=25$ stands at 12, which is one step before 13, so at $-1$. Then $5^4$ stands at $(-1)\cdot(-1)=1$. The remainder is 1. 3. After two turns already, since $25$, $49$ and $121$ all leave 1 when divided by 12. Euler's theorem names a turn at which the hand is surely home, but it need not be the first.
:::

## History notes

**Two, then three, then all.** The theorem has Fermat's name, but the first proof that was printed came from Leonhard Euler. He wrote it in 1736, and it appeared in 1741. He did not take the way with the letters. First he proved the theorem for powers of 2, then for powers of 3, and then he showed that it passes from each number to the next. So he climbed by induction, as in Chapter 7.

*Source: The Euler Archive, "Theorematum quorundam ad numeros primos spectantium demonstratio" (E54).*
