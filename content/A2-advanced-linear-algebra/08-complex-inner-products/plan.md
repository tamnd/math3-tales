# Plan: A Ruler for Turning Numbers

A2, Chapter 8, sections 8.1 to 8.7 and the workshop. This page is for writers. The place is the measuring bench in the Dark Works. The guest is the ruler maker, who has no name. She has a drawer for arrows of length 0, a plane and a shelf of gauges.

The question of the chapter: how long is an arrow if its entries are complex numbers? The answer: conjugate one factor of each product. Then length, right angle, gauge and partner machine work again.

## The objects

| Object | What it is |
| --- | --- |
| Flat box with dials | A vector with complex entries. Each dial has one hand, and the hand is one complex number. The Works call the box an arrow |
| Ruler | The inner product, conjugate linear on the left and linear on the right |
| Rod | An arrow of length 1. Two rods of one set are orthogonal |
| Shaving | The projection that the plane takes off |
| Gauge | A linear functional |
| Plate, machine | A matrix, a linear operator |

The boxes are drawn as boxes with dials. No figure draws a vector of two complex entries as an arrow in a plane, unless the text says which real plane it is.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 8.1 | Reminder: $i$ is a quarter turn, the conjugate is the mirror image, $\bar z z$ is the square of the size | A number has no direction | A dial with one hand |
| 8.1 | Square and add gives $0$ for $(1,i)$ and $-3$ for $(1,2i)$. Conjugate one factor and the squares of the lengths are $2$ and $5$ | The rule of the real numbers holds for all numbers | A box that does not fit in the drawer for length $0$ |
| 8.1 | $\langle u,v\rangle$ and $\langle v,u\rangle$ are conjugates. Linear on the right, conjugate linear on the left | The order does not matter | $2-6i$ and $2+6i$ |
| 8.1 | The definition with three rules. Weights must be positive real numbers | Each sum of products is a ruler | A ruler with the weights $3$ and $5$ |
| 8.1 | $\langle u,iu\rangle$ is not $0$, although the two lists of real numbers are perpendicular | Four real numbers tell the same as two complex ones | Both hands turn by a quarter |
| 8.1 | $A^{*}$: turn over and conjugate. $\langle u,v\rangle=u^{*}v$, $(AB)^{*}=B^{*}A^{*}$ | The transpose is enough | One row and one column |
| 8.2 | Take off the part along the first arrow. The rest is orthogonal to it | One measures in any order | Oliver asks the ruler the wrong way round, and the fault doubles |
| 8.2 | Pythagoras, Cauchy and Schwarz, triangle inequality | They need a drawing | The rest has a length, and its square is not negative |
| 8.2 | Over the complex numbers the sum of squares does not prove a right angle. Four lengths give the inner product | One length is enough | The numbers $1$ and $i$ |
| 8.2 | An orthonormal basis gives each coordinate with one measurement, and the squares add up | Coordinates need a system of equations | $(3,1)$ and two rods |
| 8.2 | The projection is the nearest point. Bessel | The nearest point must be searched | A point under the lamp |
| 8.3 | Each gauge on a space of finite dimension measures with one hidden vector | A gauge has wheels in it | The ruler maker opens a gauge |
| 8.3 | The hidden vector has the conjugates of the readings as entries | The readings are the entries | $(1,-i)$ and not $(1,i)$ |
| 8.3 | Existence, uniqueness, and the direction of the largest reading | A gauge can hide two vectors | $2x+y$ and its level lines |
| 8.3 | "Value at 0" hides $4-6x$ | This gauge looks at one point only | An area from $0$ to $1$ |
| 8.3 | With all polynomials the theorem fails for "value at 0" | Finite dimension is a detail | $(1-x)^n$ becomes short and keeps the value $1$ |
| 8.4 | $\langle T^{*}w,v\rangle=\langle w,Tv\rangle$. It exists because of 8.3 | A machine is bound to its side | Two sides of one bench |
| 8.4 | In orthonormal bases the matrix is the conjugate transpose. With other rulers it is not | Turning over is always enough | A ruler that counts the second dial twice |
| 8.4 | $(ST)^{*}=T^{*}S^{*}$, $(cT)^{*}=\bar cT^{*}$, $T^{**}=T$ | The order stays | Two machines in a row |
| 8.4 | The kernel of $T^{*}$ is the orthogonal complement of the image of $T$. Equal rank | One must try each output | A plate with one direction, and Number Eight |
| 8.5 | Unitary: keeps lengths, keeps inner products, orthonormal columns, $U^{*}U=I$ | Two good tests prove it | $\frac15$ of 3, 4i over 4i, 3 |
| 8.5 | The eigenvalues have size $1$, and eigenvectors for different eigenvalues are orthogonal. A turn of the plane gets eigenvectors | A turn has none, over any field | $(3\pm4i)/5$ |
| 8.5 | Number Eight: dials 5 and 6 keep the length, dials 7 and 8 do not, although they return | What returns has kept the length on the way | The squares of the lengths at each beat |
| 8.6 | Self-adjoint: $T^{*}=T$. Real eigenvalues in one line | Complex entries give complex eigenvalues | 2, 1 - i over 1 + i, 3 |
| 8.6 | $\langle v,Tv\rangle$ is real. Over the complex numbers this is also a proof of self-adjoint | The same over the real numbers | The quarter turn gives $0$ for all real arrows |
| 8.6 | $T=A+iB$, skew-adjoint, and the dictionary between numbers and operators | The comparison is only a joke | A table with numbers on the left and machines on the right |
| 8.7 | Four pure turns are orthogonal, because a closed ring of hands adds up to $0$ | A noise is one thing | Four strokes 1, 2, 3, 4 |
| 8.7 | The parts are inner products, the squares add up, and the way back is $F^{*}$ | One loses something | $5,-1+i,-1,-1-i$ and the number $30$ |
| 8.7 | For periodic functions there are endlessly many pure turns. The partial sum is the nearest one, and it has an overshoot at a jump | More terms remove the overshoot | The sawtooth |

## Facts that agree in all tales

- The ruler conjugates the left entry. In each tale $\langle u,v\rangle=\bar u_1v_1+\bar u_2v_2$.
- The drawer for length 0 is from 8.1. The rods are from 8.2. The gauge that hides an arrow is from 8.3. The partner is from 8.4.
- Number Eight comes in 8.4 (the stair of dials 1 to 3 runs backwards) and in 8.5 (dials 5 to 8).
- On trust: Parseval for functions in 8.7, and the value $\pi^2/6$ that follows from it. The overshoot of the sawtooth is calculated and not proved. The number of products of the fast Fourier transform in 8.7 is not derived. In 8.6 the mean of many measurements is a law of physics.

## The doors

| From | Question at the end |
| --- | --- |
| 8.1 | Two arrows give $-i$ and not $0$. Can one plane off what they have in common? |
| 8.2 | One rod and the ruler give one number for each arrow. That is what a gauge does. What is in a gauge? |
| 8.3 | The ruler has two sides. What if a machine stands on one of them? |
| 8.4 | Is there a machine that is undone by its partner? |
| 8.5 | Is there a machine that is its own partner? |
| 8.6 | Can one take a noise apart with rods that turn? |
| 8.7 | The workshop |
| 8.8 | Which machines let you choose axes at right angles? |
