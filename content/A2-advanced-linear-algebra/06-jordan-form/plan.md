# Plan: A Set of Small Stairs

A2, Chapter 6, sections 6.1 to 6.7 and the workshop. This page is for writers. The place is the attic of Edmund & Sons, right under the roof of the Dark Works: many small wooden stairs, a stove, a basket, a corridor with two doors, and a catalogue. The guest is Edmund of the attic. He weighs each thing twice, sends postcards, and complains about the post.

The question of the chapter: what does a machine do when it has too few arrows that keep their direction? The answer: take the stretching away, and the rest is a set of stairs on which each beat lets everything fall one step. The ranks of the powers name the set.

The file `stairs.py` has the exact sums with matrices and the drawing of a stair. All tales and the workshop use it. A stair goes up to the right, and step 1 is the lowest one.

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 6.1 Generalized eigenvectors | Subtract the stretching: $S=T-\lambda I$. The eigenvectors are what $S$ sends to 0 | A thing that turned has nothing more to tell | The basket beside the stove, and a jar of jam that is weighed full and empty |
| 6.1 | A generalized eigenvector goes to 0 after some uses of $S$. The last arrow before 0 is an eigenvector, so no new $\lambda$ appears | The basket holds rubbish | (0, 1) falls to (1, 0) and then to 0 |
| 6.1 | The kernels of the powers grow, and when two neighbours are equal they stay equal. After $n$ steps all is said | One must weigh for ever | Oliver is ready to weigh a hundred times |
| 6.1 | $G_\lambda$ is a room that the machine does not leave. Vectors of another number never go to 0 | Each arrow goes at last | The plate $B$ with 3, 3, 2, and (0, 0, 1) that only changes its sign |
| 6.1 | Use: $A^m(0,1)=(m2^{m-1},2^m)$ | One must run the machine | A table of the beats, and ten beats in one line |
| 6.2 Decomposition | Most vectors lie in no room, but each is a sum of one vector from each room, in one way only | A push must belong to one door | Parcels in the corridor, cut in two |
| 6.2 | The eigenvectors do not fill the space, the generalized ones do, if $\chi$ splits | There must be a third door | Oliver finds a broom cupboard |
| 6.2 | The reason: $(t-2)^2-(t-1)(t-3)=1$, so a polynomial in the plate cuts each push | The cut is luck | A knife that is made of the plate itself |
| 6.2 | $\dim G_\lambda$ is the multiplicity in $\chi$, and the exponent in $m$ is the first power at which the kernels stop. Diagonalizable if and only if $G_\lambda=E_\lambda$ for each $\lambda$ | The two multiplicities are the same thing | The new plate with two blocks |
| 6.2 | The quarter turn has no real root, so it has no door over the real numbers | There is always a door | An empty corridor |
| 6.3 Nilpotent maps | $N$ is nilpotent if a power of it is 0. A plate without any zero can do this | Only a plate with many zeros can die | The plate 1 -1 over 1 -1 |
| 6.3 | A chain $v, Nv, \ldots$ is a stair. Its vectors are independent | Two steps could hide the same thing | The top step tells on all others |
| 6.3 | A set of stairs has a list: what is left after each beat | All sets with four steps are the same goods | Edmund's catalogue with five sets |
| 6.3 | The dot diagram: columns are stairs, and each beat removes a row. The kernel counts the stairs, and the longest stair says when all is 0 | One must follow each ball | Rows and columns of dots |
| 6.4 Existence | From below one can start on a step with nothing above it. From above one cannot go wrong | A stair is built from the ground | Oliver builds from the ground, Alice from the top |
| 6.4 | Each nilpotent map has a basis of chains. The proof looks at the image, which has the same stairs without their top steps | One finds chains by luck | Edmund takes off the top steps |
| 6.4 | A Jordan block $J_k(\lambda)$, the Jordan form, and existence when $\chi$ splits, so for each complex matrix | The form is a new machine | The plate of 6.2 in its own basis |
| 6.4 | The basis is not unique. The number of blocks for $\lambda$ is $\dim E_\lambda$, and the largest block is the exponent in $m$ | One stair for each number | Two builders with two sets of steps |
| 6.5 Uniqueness | The falls of the ranks count the stairs with at least $k$ steps, so $r_{k-1}-2r_k+r_{k+1}$ stairs have exactly $k$ | One must see the stairs | Edmund with a cloth over his eyes |
| 6.5 | One count is not enough. 3 and 1, and 2 and 2, agree after one beat | The first fall says all | Oliver guesses after one beat |
| 6.5 | Two matrices over a field in which $\chi$ splits are similar if and only if the ranks agree for each root | $\chi$ and $m$ are enough | Two catalogues with 2 and 2, and 2 and 1 and 1 |
| 6.5 | Blocks for other numbers never lose rank. Number Eight: 8, 6, 5, 4, 4 | All eight dials take part in the count | Four numbers that stay |
| 6.6 Computing | A change of the size $\varepsilon$ in the plate moves the number for a stair of $n$ steps by $\varepsilon^{1/n}$ | A small fault stays small | The two weighings disagree for the first time |
| 6.6 | The Jordan form is not continuous. For measured or rounded numbers it cannot be decided | One needs more digits | A dial that shows 0.0000 |
| 6.6 | Exact plates and proofs use the Jordan form. Programs with rounding use the Schur form and singular values with a tolerance | The Jordan form is useless | Two drawers |
| 6.7 Functions | $J_k(\lambda)^m$ has the entries $\binom mj\lambda^{m-j}$ | A power of a block has only powers in it | A letter from the neighbour below |
| 6.7 | $m\cdot0.9^{m-1}$ grows up to 9 and 10 beats and then goes to 0 | Below 1 means quieter at each beat | The noise that first grows |
| 6.7 | All powers go to 0 if and only if all $\lvert\lambda\rvert<1$. With $\lvert\lambda\rvert=1$ the size of the stairs decides if they stay bounded | Only the size of $\lambda$ matters | A stair for the number 1 |
| 6.7 | $e^{tJ}$ has $e^{\lambda t}t^j/j!$, and the real form uses blocks of a turn and a stretch | Time in front of a power is a mistake | A short table |
| Workshop | Coins on stairs made of books, hidden stairs named by counting, beans with halves | | A kitchen and two plays |
