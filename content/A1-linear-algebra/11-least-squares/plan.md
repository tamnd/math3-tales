# Plan: The Art of the Nearly Right Answer

A1, Chapter 11, sections 11.1 to 11.6 and the workshop. This page is for writers. The place is the small observatory of Henry on the north hill. The only guest is Henry. The first question comes from Chapter 10: if the witnesses disagree, which answer is the shadow of the truth?

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 11.1 | A system with more equations than unknowns has in general no solution, and each equation is still useful | No solution means that the question is wrong | Three rulers give 10, 12 and 11 for one brass rod |
| 11.1 | All that $Ax$ can say is a small space: here a line in the space of three measurements | The best answer is one of the three that we heard | Oliver holds a trial and looks for the liar |
| 11.1 | The residual is what was measured minus what the answer says. Plain residuals cancel, so we square them | The sum of the errors shows how good an answer is | A guess of 11 and a mad set of rulers both have the sum 0 |
| 11.1 | A least squares solution makes $\lVert\mathbf b-A\mathbf x\rVert$ as small as it can be. For one unknown it is the mean | The mean is only a habit | The table of squares: 5, 2, 5 |
| 11.1 | It is the point of the column space that is nearest to $\mathbf b$. There is always one such point, but there can be many $\mathbf x$ that lead to it | One best fit means one best $\mathbf x$ | The rod and its cap are only measured together |
| 11.1 | Squares are a choice. Other measures give the median or the middle, and one wild number pulls the mean far away | The least squares answer is the truth | A fourth ruler says 100 |
| 11.1 | An equation that is multiplied by 2 counts four times. This is a trap, and with purpose it is a weight | $2x=24$ says the same as $x=12$ to everybody | William writes in half centimetres |
| 11.2 | The nearest point of a plane is the foot of the perpendicular, because each other way is the long side of a right triangle | One must try all answers | A lamp cord above a table |
| 11.2 | It is enough that the residual is at a right angle to each column, because each point of the plane is made from the columns | One must test each direction of the plane | Two tests for the cat and the basket |
| 11.2 | The normal equations $A^{\mathsf T}A\hat{\mathbf x}=A^{\mathsf T}\mathbf b$ are these tests in one line. There are as many of them as unknowns | A thousand measurements need a thousand equations | Cat 3, basket 4, both 10 |
| 11.2 | For the rod they give the mean | The normal equations are a new trick for hard cases | $3\hat x=33$ |
| 11.2 | $A^{\mathsf T}A$ has an inverse exactly when the columns are independent. If not, only the fit is certain | The formula always works | The cat never leaves the basket |
| 11.2 | $P=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ takes each measurement to its fit. It cannot be made shorter, because $A$ is not square | The inverse of a product can always be opened | A table that no machine can turn back into a room |
| 11.3 | For a straight line the unknowns are $a$ and $b$. The times and the heights are known | $t$ is the unknown, as at school | The sapling in front of the telescope |
| 11.3 | The errors are upright distances, and we make the sum of the squares small | The best line goes through the most points | Squares of paper on the threads |
| 11.3 | The line goes through the mean point and its residuals add up to 0 | This is luck | The column of ones |
| 11.3 | If all measurements are from the same moment there is no best line | Two unknowns need only two measurements | Oliver measures five times in one afternoon |
| 11.3 | A curve is also a linear problem, if the unknown amounts stand alone | Linear means straight | The column of $t^2$ |
| 11.3 | More powers never make the squares larger, and four powers go through all points. This is not a better forecast | Error 0 is the best model | The bent curve says 27 cm for the week after |
| 11.3 | A line is good near the measurements | The rule goes on for ever | Oliver finds the date on which the tree reaches the moon |
| 11.4 | If the columns stand at right angles, each unknown is found alone | A system must always be solved together | Weeks counted from the middle one |
| 11.4 | Gram and Schmidt make such columns out of all independent columns: $A=QR$ | We changed the problem | $R$ remembers what was taken away |
| 11.4 | $R\hat{\mathbf x}=Q^{\mathsf T}\mathbf b$, and it is solved from the bottom step | A new method gives a new answer | The stairs |
| 11.4 | The squared length splits: 127 = 105.8 + 19.6 + 1.6. The last part cannot be changed by any answer | A better method makes the error smaller | A ribbon that is cut in three |
| 11.4 | Rounding makes $A^{\mathsf T}A$ lose what the columns still know | Equal formulas give equal numbers on a machine | Henry's brass machine with four windows is asked for 100 : 0 |
| 11.4 | It costs about two times the work. Programs use mirrors for it | The better way is always the shorter way | The two roads down the hill |
| 11.5 | A curve that is measured at some places is a vector, and the building blocks are the columns | A formula is needed for the curve | The dome of the observatory in a telegram |
| 11.5 | Linear means linear in the amounts | $x^2$ makes the problem not linear | Three numbers for a parabola |
| 11.5 | Near depends on where we measure. For the whole curve the sum becomes an integral | Good at five places is good between them | Two parabolas for one dome |
| 11.5 | Waves that are measured at equal steps of a full turn stand at right angles, so each amount is one dot product | All blocks must be calculated again when a new one comes | The battlement |
| 11.5 | Each wave takes a part of the error away, and old amounts stay | For powers this is true too | 1, 3 and 5 waves |
| 11.5 | At a jump the overshoot stays | Enough waves repair each corner | The horns on the wall |
| 11.5 | Two samples in each turn are not enough: a quick wave looks like a slow one | Measured is measured | The wheel that turns back |
| 11.6 | A small change in the data can make a large change in the answer, with no mistake in the calculation | A small error has a small effect | A letter with a digit that is corrected, and a hole in the wrong field |
| 11.6 | The cause is that two lines, or two columns, are nearly parallel | Large numbers are the cause | Two sight lines from two hills |
| 11.6 | A matrix makes an ellipse out of a circle. $\kappa=\sigma_{\max}/\sigma_{\min}$ says how flat it is | The determinant shows it | A pancake that must be made round again |
| 11.6 | $\kappa$ is the largest factor from a relative error of the data to a relative error of the answer, and about $\log_{10}\kappa$ digits can be lost | It is the factor that always happens | The table with the digits |
| 11.6 | $\kappa(A^{\mathsf T}A)=\kappa(A)^2$, so the normal equations lose two times as many digits and QR does not | QR heals a bad problem | The machine of 11.4 |
| 11.6 | A small residual does not prove that the answer is near the truth | Put it in and see that it fits | $(0,2)$ misses the first letter by one thousandth |
| 11.6 | The cure is a better measurement: lines that cross at a large angle, and units that suit each other | More digits in the calculation | A bearing from the side |

## The way in and the end of each tale

| Tale | Way in | Comic event | The question at the end |
| --- | --- | --- | --- |
| 11.1 | Henry needs the length of a rod by the evening | The trial of the three rulers | How do we find the best answer without a search? |
| 11.2 | Euclid must be weighed for a letter to the lift maker | The cat keeps its tail on the table | What if the answer must be a line and not two numbers? |
| 11.3 | A tree grows in front of Saturn | The date on which the tree reaches the moon | Can a machine with four windows do these sums? |
| 11.4 | The calculating machine puts out its paper tongue | The machine is asked for 100 : 0 | Where else do columns stand at right angles? |
| 11.5 | A telegram costs a penny for each number | A round roof by telegram | If a small error always stays small, why does Henry fear his letter? |
| 11.6 | A letter about a buried box | Oliver digs in the wrong field | Why do the longest and the shortest direction stand at a right angle? |

## The numbers that must agree

| What | Numbers |
| --- | --- |
| The rod | 10, 12, 11. The best answer is 11 with the sum of squares 2. With 100 the mean is 33.25, the median 11.5 and the middle 55. With the doubled equation the answer is 11.5 |
| The cat | 3, 4 and 10. The best answer is 4 and 5, with the residual (−1, −1, 1) |
| The sapling | Weeks 0 to 4: 2, 3, 5, 5, 8. The line is 1.8 + 1.4t with the sum of squares 1.6. The curve of degree 4 says 27 for week 5 |
| The sapling in 11.4 | The same heights in the weeks 1560 to 1564 of the observatory |
| The telegram | The dome is a half circle at five places. The battlement has 12 places |
| The letter | x + y = 2 and x + 1.001y = 2.001, corrected to 2.002. The crossing goes from (1, 1) to (0, 2) |
| The workshop | The sapling without its fifth Sunday: the straight line says 6.5, the flat line 3.75, one bend 5.25, two bends 0. Coins at 9, 12, 15, 18, 21 have the mean 15, with the last coin at 26 the mean 16 |
