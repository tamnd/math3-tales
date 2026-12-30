# Plan: The Bells That Count in Circles

T1, Chapter 1, sections 1.1 to 1.8 and the workshop. This page is for writers. The place is one tower of the Bell Hills, with a dining room, a rope loft, a drum for the great bell, four bells that ring at intervals of 3, 4, 5 and 7 days, a pantry with a lock of seven signs, and a hall with a table of 97 chairs. The guests are Domgrun, the cook, who cannot see a thing without dividing it, and Karrdom, who looks after the ropes, broad and slow. A tale has one of them.

The question of the chapter: how much can one calculate if one knows only the remainder? The answer: nearly everything that uses adding and multiplying. Division is different, and one number, the greatest common divisor, says when it works.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 1.1 Residue classes | $a\equiv b\pmod n$ says that $n$ divides $a-b$. All numbers with one remainder are one residue class | Two different numbers have two different places | Alice has number 6 and Oliver has number 83, and both have a right to chair 6 of 7 |
| 1.1 | Sums and products of classes do not depend on the numbers that one sends | One must know the whole number | The cook finds the chair of 83 times 47 from two chairs. A rectangle is cut into rounds and a corner |
| 1.1 | One may choose the easiest member of a class, also a negative one | A remainder is always the best member | 6 times 5 as (−1)(−2) |
| 1.1 | An exponent is not a member of the class | All numbers in a formula may be reduced | 2 to the 8 against 2 to the 1 |
| 1.1 | A complete residue system has exactly one member of each class. Times 3 keeps it complete at 7, times 2 does not at 6 | Any multiplication keeps the table full | A full table and a table with three empty chairs |
| 1.1 | Zero divisors: 3 · 4 is 0 at 12. At a prime there are none | A product is 0 only if a factor is 0 | Two dishes that together leave nothing |
| 1.1 | One may not cancel a factor without care: 3 · 4 and 3 · 8 | Equal products give equal factors | The same table of 12 |
| 1.2 Units | A step that can be undone has an inverse: $ab\equiv1$ | One goes back with a division | Twelve coats that hang by the rule times 5 |
| 1.2 | $a$ is a unit exactly when $\gcd(a,n)=1$, with the reason in both directions | Small steps are safe | Times 4 makes three heaps. Stars and polygons on a dial |
| 1.2 | Each class except 0 is a unit or a zero divisor, never both | There is a third kind | Rows of the multiplication table with a 1 or with a 0 |
| 1.2 | $\varphi(n)$ counts the units | At a large $n$ nearly all steps are units | A row of counts |
| 1.2 | Multiplication by a unit moves the units among themselves, so $a^{\varphi(n)}\equiv1$ | It is a chance | Four coats change four hooks |
| 1.2 | Euler gives an exponent that works, not the smallest one. It fails without gcd 1 | $\varphi(n)$ is the first return | 7 at 12, and 2 at 12 |
| 1.3 Linear congruences | $ax\equiv b$ has an answer exactly when $d=\gcd(a,n)$ divides $b$ | Each equation has one answer | A drum with 35 notches that turns by 14. Notch 20 never comes up |
| 1.3 | If it has one, it has exactly $d$, with the distance $n/d$ | One answer is all | Notch 21 comes up seven times in a round |
| 1.3 | Divide $a$, $b$ and also the modulus by $d$. Then the step is a unit | One divides only the two sides | Oliver keeps 35 and loses six answers |
| 1.3 | Systems: multiply only by units | One can multiply an equation by anything | Two drums with 11 notches, and a false answer |
| 1.4 Chinese remainder theorem | The place at 3 and the place at 4 give the place at 12 | Two small dials know less than one large dial | Oliver sleeps too long and asks the bells |
| 1.4 | The reason: two days with the same places differ by a multiple of 12, and there are 12 days for 12 cells | One must try all | The walk on a grid of 3 times 4 |
| 1.4 | Two helpers, (1, 0) and (0, 1), build each answer | A new pair needs a new search | Days 4 and 9 |
| 1.4 | It fails if the moduli share a factor. Then the two answers must agree there | Any two dials will do | Dials of 4 and 6 |
| 1.4 | Sums, products, units and equations go dial by dial. So $\varphi(mn)=\varphi(m)\varphi(n)$ | The dials are only a code | Four answers of $x^2\equiv1$ at 15 |
| 1.4 | Four bells give one day of 420. More than 420 days are not told apart | The bells know the year | 280, 105, 336, 120 |
| 1.5 Lagrange and Wilson | At a prime, a polynomial of degree $d$ has at most $d$ roots | Degree 2 means two answers everywhere | Two plates, and four guests at eight chairs |
| 1.5 | The reason: a root takes a factor out, and at a prime a product is 0 only if a factor is 0 | It is a rule about counting | Taking out factors until no letter is left |
| 1.5 | At most, not exactly. The degree is read at the modulus | There are always $d$ | Squares that miss 3, 5 and 6 |
| 1.5 | Two rules of low degree cannot agree often, so a few values fix the rule | More values are always needed | Codes that repair an error |
| 1.5 | Wilson: $(n-1)!\equiv-1$ exactly for a prime $n$ | Such a product has no pattern | Pairs that undo each other. 1 and $p-1$ stay alone |
| 1.5 | As a test for primes it is right and slow | A perfect test is a useful test | A test that needs as many products as the number is large |
| 1.6 Hensel | An answer modulo $p$ can be corrected to an answer modulo $p^2$, $p^3$ and so on | One must begin again at each step | A lock with four wheels and the rule $x^2\equiv2$ |
| 1.6 | The reason: in $(a+h)^2$ the last square is too large to matter, so the correction is a linear equation | The next step is a new quadratic equation | A square with two strips and a corner |
| 1.6 | The number of the strips, $f'(a)$, must be a unit. Then there is exactly one next wheel | Each answer can go on | $x^2\equiv7$ dies, $x^2\equiv0$ has seven children |
| 1.6 | The chain has no end and makes a new kind of number | A number must end on the left | The lock with wheels without end |
| 1.6 | With 1.4: each modulus is made of prime powers, and each prime power starts at its prime | Large moduli are hopeless | An answer at 1000 from 8 and 125 |
| 1.7 Computing | A power by squaring: read the exponent in twos | One must take each step | The salt on the table of 97, evening 1000 |
| 1.7 | The cost is at most two products for each binary digit | A large exponent takes a long time | 14 products in place of 999 |
| 1.7 | The inverse comes from the steps of Euclid | One must try all | Stairs from 20 and 7 down to 1 |
| 1.7 | The Chinese remainder theorem, one dial at a time | One must search 105 numbers | 2, then 8, then 23 |
| 1.8 Groups | The units are a group: closed, with 1, with inverses | A club needs a list of members only | The club of eight at the table of 20 |
| 1.8 | A smaller group fits into the large one without a gap, so its size is a divisor | A group of 5 can sit in a group of 8 | Copies of the small club |
| 1.8 | The order of an element divides $\varphi(n)$. This is Euler again | It is a new law | The salt with 48 chairs out of 96 |
| 1.8 | The product of all members is the product of those that undo themselves. This is Wilson again | Each product must be calculated | Hand in hand at the door |
| 1.8 | Two groups with four members can be built differently | Equal size means equal build | 1, 9, 11, 19 against 1, 3, 7, 9, both at 20 |

## The scenes and the endings

| Tale | Way in | Odd event | Last question |
| --- | --- | --- | --- |
| 1.1 The Tower with a Round Table | At supper a number finds the chair | Two guests with one chair | If a step took you away, is there a step that brings you back? |
| 1.2 Who Can Be Undone | A man who is as broad as two coats | Three heaps of coats and nine empty hooks | Which question does a step that cannot be undone still answer? |
| 1.3 The Question with No Answer or with Seven | A drum that squeaks | Oliver pulls all night for a notch that never comes | What do two dials know that one does not? |
| 1.4 Two Small Dials, One Large One | A tower without a calendar | Oliver sleeps and wakes on an unknown day | How many answers can a question have? |
| 1.5 Two Plates for Four Guests | A cook who fears a plate too many | Four guests come for two plates | Can a nearly right answer be made right? |
| 1.6 From Seven to Forty-Nine | A pantry whose key is in the pantry | Professor Abel makes a wheel without end | Must one take each step of a long way? |
| 1.7 Doubling Instead of Walking | A table with 97 chairs and one salt cellar | Oliver has reached step 412 when the tea is ready | Why did the salt visit only half of the chairs? |
| 1.8 The Chairs That Form a Club | A club needs one member who does nothing | Oliver's club of five breaks up | One goes to the kitchen and tries it |

The bridge to Chapter 2 stands at the end of the workshop: if you multiply by the same number again and again, do you visit each place before you come home?

## History notes

Each source was opened on 30 or 31 December 2026: Lewis Carroll in Nature (1887), J. Miller (letters M and T), Music Theory Online, MacTutor on Aryabhata, Sun Zi, Qin Jiushao, Wilson, Ibn al-Haytham, Hensel, Hasse and the development of group theory, arXiv 1209.3436, the page of A. Flammenkamp on addition chains, D. Boneh on RSA, and Plus Magazine on change ringing.
