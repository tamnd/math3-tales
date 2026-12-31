---
title: The Lock That Everyone May Shut
form: 2
quote: "The lock is very good. I have been standing outside since Tuesday."
by: "A customer, in a letter to the locksmith"
---

What can one lock with two numbers that hang on the wall for everybody? One can lock a postcard. In the kingdom people write postcards, because a card costs half as much as a letter, and everybody through whose hands it passes reads it. For lazy writers the post office sells a little book with the hundred sentences that are used most, and one only writes the number. Number 1 is "The weather is fine". Number 65 is "The guards snore".

On Saturday morning Alice wished to send the king exactly this sentence. She had slept under the attic. But 23 guards stood around the counter with nothing to do, and they read every card.

## A lock that needs no key to be shut

The iron box had a padlock, and it hung open. The captain showed how it works. He pressed with his thumb, it clicked, and the box was shut. He had no key. There is only one, and it lies in the castle with the king.

![Figure 1. To shut the padlock a thumb is enough. To open it one needs the key.](figs/01-en.svg)

So shutting and opening are two different acts, and who can do the first cannot always do the second. Anybody could put a letter to the king into this box. But there is one box, and there are thousands of people who write. One would have to send open padlocks to all of them. What was wanted was a padlock that can be printed.

This was the card on the wall, with 3233 and 17. The guards did not have to hide it. They had to see to it that nobody exchanged it for a card of his own. In small letters below stood the rule: *Take a number smaller than 3233. On a clock with 3233 hours set the crank to this number and the hand to 1. Turn 17 times and write down the hour.*

Nobody needs to build such a clock. Alice wanted to know where 17 turns by 65 lead, and she calculated with remainders. She did not go one turn at a time, but doubled the turns by squaring the hour.

| Turns by 65 | Calculation | The hour |
|---:|---|---:|
| 1 | | 65 |
| 2 | 65 · 65 = 4225 | 992 |
| 4 | 992 · 992 = 984,064 | 1232 |
| 8 | 1232 · 1232 = 1,517,824 | 1547 |
| 16 | 1547 · 1547 = 2,393,209 | 789 |
| 17 | 789 · 65 = 51285 | 2790 |

She wrote 2790 on a card and laid it on the counter. The postmistress has read every postcard of the kingdom for thirty years. She stamped this one and for the first time was none the wiser.

::: {.verse}
**A Card for the King**

| I wrote a postcard to the king,
|     One number, black on white.
| The guards came round it in a ring
|     And held it to the light.
|
| They looked at it from front and back
|     And read it upside down.
| They saw four digits, small and black,
|     And let it leave the town.
:::

The guards knew the card, the 3233, the 17 and the rule, and still they did not know the message. Then one of them had a thought. The little book has only a hundred sentences. If one shuts them all, one after the other, then the sentence that becomes 2790 is the message.

It would have kept him busy until evening, but he was right. The captain told him that the card on the wall was only for practice. The real one will have a much longer number. With it one writes a long row of digits, drawn by lot, next to the number of the sentence, and the king strikes them out again when he reads. Then the same sentence gives a different card each time, and there are far too many rows of digits to try them all.

![Figure 2. What everybody on the road can read. How the king gets back to the 65 is the question.](figs/02-en.svg)

## Going on to get back

And the king? If he cannot get back to the 65, the lock is only a way to lose messages.

Oliver first wished to go backwards. Seventeen equal factors have given 2790, so one looks for the number whose 17th power this is. But $1^{17}$ is 1 and $2^{17}$ is already 131,072. No whole number has the 17th power 2790. The clock shows only a remainder. It does not say how many full rounds the hand has made, and so one cannot take the root of what it shows.

Then he remembered the bird. On Friday nobody had ever turned back. The hand had come home because one went on. If one knew after how many turns by 65 the large clock stands at 1 again, then one more turn would bring the 65.

That was the right thought, and two things were missing. Must one know the 65 for it? And when does a hand come home on a clock with 3233 hours?

The first can be seen in a small case. Two turns by 3 lead to 9. Now set the crank to 9. One turn by 9 does the same as two turns by 3, for $9=3\cdot3$. Two turns by 9 do the same as four turns by 3, and three do the same as six. Now to the king. His card shows 2790, the hour after 17 turns by 65. So one turn by 2790 does the same as 17 turns by 65. If he turns $d$ times, that makes $17\cdot d$ turns by 65, and he need not know the 65 for it.

For the second one has to know that $3233=61\cdot53$. These are two primes. So one can look at two small clocks in place of the large one, as with the guards on Friday night.

Take the clock with 61 hours first. By Fermat's theorem (tale 9.5) the hand is home after 60 turns, if the number does not stand at 0. It is home again after 120 turns, after 180, and after each multiple of 60. On the clock with 53 hours it is home after each multiple of 52. Now $60\cdot52=3120$ is a multiple of both. After 3120 turns both small clocks stand at 1, and then the large one stands at 1 too (tale 9.6).

It stands there again after twice 3120, three times 3120, and so on. One turn more gives the message. The king therefore needs a $d$ for which $17\cdot d$ is one more than a multiple of 3120. Go through 3121, 6241, 9361 and so on, always 3120 further. The fifteenth of these numbers is the first that is a multiple of 17:

$$17\cdot2753=46801=15\cdot3120+1.$$

![Figure 3. The king's 2753 turns do the same as 46801 turns by the message. That is 15 times 3120 turns and one more.](figs/03-en.svg)

The number 2753 stands on no wall. It is the king's key.

## Why the 65 comes back

Alice did not want to believe it before she had seen it on the small clocks. There the numbers are not so large.

| | Clock with 61 hours | Clock with 53 hours |
|---|---:|---:|
| The message 65 stands at | 4 | 12 |
| The card 2790 stands at | 45 | 34 |
| 46800 turns by 65 | 780 times home, so 1 | 900 times home, so 1 |
| One turn more | 4 | 12 |

At the end the small clocks show 4 and 12, just as for the 65. Under 3233 there is only one number that they show in this way (tale 9.6). So the king reads 65.

![Figure 4. The message 65 on the two small clocks. The card moves both hands, and the king's turns bring both back.](figs/04-en.svg)

With another message the reason is the same, as long as Fermat's theorem holds for it. The theorem speaks only of numbers that do not stand at 0. What if the message is 122, which is twice 61? On the clock with 61 hours it stands at 0. Now 0 times 0 is 0, so there it stays, at 17 turns and at 46801. It ends where it began. On the clock with 53 hours all goes as before. So the 122 comes back too, by way of the card 1830. **Each** number from 0 to 3232 comes back.

One need not turn 2753 times. The king squares eleven times and multiplies four times, for $2753=2048+512+128+64+1$. A machine has done it, and the result is 65.

## Who can find the key

To calculate the 2753 one needs the 3120. From 17 and 3120 one gets it in a few lines with Euclid's algorithm. And the 3120 comes from 60 and 52, so from the two primes. On the wall there is only their product.

![Figure 5. What everybody knows and what the king keeps secret. The way from left to right leads through the splitting of 3233.](figs/05-en.svg)

Oliver looked at the 3233 for a while. Then he borrowed a pencil and divided by 2, by 3, by 5 and so on along the primes. The sixteenth was 53, and it went. Since a number has only one recipe (tale 9.3), no other pair of primes was to be feared. Before lunch he had 60, 52, 3120 and 2753, and could read every card to the king.

He told the captain, as was proper. The captain was not alarmed. This was the card for practice. The real one will come when the wall has been made wider. For it the king has multiplied two primes of three hundred digits each. The product has about six hundred. Alice thought of the envelope that ran over the cloth and the curtain. There no pencil helps. With the machines that exist, all the known ways to split such a number would take longer than the world is old.

But that is a sentence about the ways that are **known**. Nobody has proved that there is no quick way. Nobody has even proved that one must split the number in order to read the cards. What is proved is that the message comes back to the one who has the key. That the others cannot read it has not been proved. With numbers as long as those of the king nobody is known to have done it.

The professor told them that this is called a lock with a **public key**, and this one is named **RSA** after the three who thought of it. To shut a message in this way is called encrypting it, and to open it is called decrypting. Outside the kingdom, locks which everybody may shut guard letters and payments that are sent from one computer to another.

## The road so far

![Figure 6. What lies on what. The lock needs three things of this week, and these three need two others.](figs/06-en.svg)

::: {.verse}
**What Hangs on the Wall**

| The lock is hanging on the wall
|     For each to read and use.
| To shut it needs no key at all,
|     And there is none to lose.
|
| To open, go on turning round.
|     But when must turning end?
| By two kept primes the king has found
|     How many turns to spend.
|
| Perhaps there is a quicker way
|     To split a printed one.
| Nobody knows it to this day,
|     Or knows that there is none.
:::

Towards evening a card came from the king. It bore the number 12, in the clear. In the little book this is "Kindly shut the window". The guards nodded and shut it.

Oliver was still at his 2753. That is a great many turns for one card. Is it the only number that opens this lock, or is there a smaller one that nobody has told the king? With so many hours one cannot try them all. With a smaller lock one can, and tomorrow is Sunday.

## The mathematical secret

> **The RSA lock.** Choose two different primes $p$ and $q$. Put $n=pq$ and $\varphi(n)=(p-1)(q-1)$. Choose an $e>1$ with $\gcd(e,\varphi(n))=1$ and find $d>0$ with $ed\equiv1\pmod{\varphi(n)}$. The pair $(n,e)$ is public, and $d$, $p$, $q$ stay secret.
>
> A message is a number $m$ with $0\le m<n$. One shuts it by $c\equiv m^e\pmod n$ and opens it by $m\equiv c^d\pmod n$.
>
> **Theorem.** For each integer $m$ one has $(m^e)^d\equiv m\pmod n$.

The letter $e$ is the number of turns for shutting, $d$ the number for opening. In the story $p=61$, $q=53$, $n=3233$, $\varphi(n)=3120$, $e=17$ and $d=2753$.

**Proof.** Since $ed\equiv1\pmod{\varphi(n)}$ and $ed\ge1$, we have $ed=1+k(p-1)(q-1)$ with a natural number $k$. Look at it modulo $p$. If $p\mid m$, both sides are congruent to $0$. If $p\nmid m$, write $m^{ed}$ as a product of $ed$ factors $m$. One factor stands alone. The other $(p-1)\cdot k(q-1)$ factors form $k(q-1)$ groups with $p-1$ factors each. By Fermat's theorem each group is congruent to $1$, so

$$m^{ed}=m\cdot(m^{p-1})^{k(q-1)}\equiv m\cdot1=m\pmod p.$$

In the same way $m^{ed}\equiv m\pmod q$. So $p$ and $q$ both divide $m^{ed}-m$. They are two different primes, so $pq$ divides it. This is $m^{ed}\equiv m\pmod n$. Since $0\le m<n$, the remainder is $m$ itself.

**How to find $d$.** Euclid's algorithm (Chapter 8) for $3120$ and $17$ gives $3120=183\cdot17+9$, $17=9+8$ and $9=8+1$. Backwards this is

$$1=9-8=2\cdot9-17=2\cdot3120-367\cdot17.$$

So $-367\cdot17\equiv1\pmod{3120}$, and $d=3120-367=2753$.

**What is proved and what is not.** It is proved that the lock opens with $d$. Whoever knows $p$ and $q$ can calculate $d$. It is not proved that $n$ is hard to split. The lock of the story is a toy also for the reason that the guard found: the same message always gives the same card. Real locks mix something random into the message first.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Shutting and opening are different | The padlock and the thumb | A lock may be public |
| Going on to get back | Fifteen times home and one more step | Undo a power |
| Two small clocks | 65 is 4 and 12 | The reason why the message comes back |
| The way through the two primes | Oliver's pencil, sixteen divisions | Who can find the key |
| Known is not proved | The wall that must be made wider | What the safety rests on |

## Think about it

1. A small lock has the numbers 55 and 3. Shut the messages 2 and 4. Then check that 27 is a key, and open the card 8 with it.
2. Why did the king not print the number 3 in place of the 17? What goes wrong with 3120?
3. A spy has found out that $\varphi(3233)=3120$, but he does not know the primes. Show how he gets them from $3233-3120+1=114$.

::: {.answers}
**Answers.** 1. $2^3=8$ and $4^3=64\equiv9\pmod{55}$. The primes are 5 and 11, and $4\cdot10=40$. Since $3\cdot27=81=2\cdot40+1$, the 27 is a key. By squaring, $8^2=64\equiv9$, $8^4\equiv81\equiv26$, $8^8\equiv676\equiv16$ and $8^{16}\equiv256\equiv36$. Now $27=16+8+2+1$, and $36\cdot16=576\equiv26$, $26\cdot9=234\equiv14$, $14\cdot8=112\equiv2$. 2. The 3 goes into 3120. So $3\cdot d$ is always a multiple of 3, and one more than a multiple of 3120 never is. There is no key $d$. Different messages would even give the same card. 3. $(p-1)(q-1)=pq-p-q+1$, so $p+q=3233-3120+1=114$. Two numbers with the sum 114 and the product 3233 are $57+x$ and $57-x$ with $57^2-x^2=3233$. Then $x^2=3249-3233=16$ and $x=4$. They are 61 and 53.
:::

## History notes

**All Greek.** In 1978 Ron Rivest, Adi Shamir and Leonard Adleman printed how a lock can be public. In their small example the number on the wall is $2773=47\cdot59$, one shuts with 17 and opens with 157. The message is "ITS ALL GREEK TO ME", two letters to a number, and the first pair 920 becomes 948. In the paper two people write to each other who are called Alice and Bob. The authors say openly that there is no way to prove such a lock safe. One can only see whether anybody finds a way to break it.

*Source: R. L. Rivest, A. Shamir and L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", Communications of the ACM 21 (1978).*
