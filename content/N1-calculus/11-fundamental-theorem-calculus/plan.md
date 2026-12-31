# Plan: The Day the Two Books Met

N1, Chapter 11, sections 11.1 to 11.6 and the workshop. This page is for writers. It tells the end.

The place is the archive of the river, near the point where the river joins a larger one. It has two books. The book How Fast lies in the east room and says how fast the river flows at each instant. The book How Much lies in the west room and says how much water has gone by. The only guest is the clerk of the archive. He has no name. He is the head of both rooms, and he has a hat for each. The question of the chapter: can the amount be found without the sum of all the strips? The answer: the two books ask one question from two sides, so a page of How Much answers by one subtraction.

The door into the chapter: is there a way to know how much has gone by without adding up all the strips? The door out: what if no page of the book shows the function that one needs?

## The knowledge list

| Section | Idea | Wrong belief | Scene |
| --- | --- | --- | --- |
| 11.1 | The end of the strip moves, so the amount is a function of its end | "Until now" asks for one number | A letter that nobody can answer in time |
| 11.1 | The letter for the end and the letter for the walk are two different letters | One letter is enough | The clerk walks along the curve and the end stands still |
| 11.1 | A steady climb of the flow gives a curve that bends | Twice the time gives twice the amount | Oliver says six, and the table says eight |
| 11.1 | The amount grows as long as the flow is above 0, also when the flow falls | Less flow means less amount | Four cold days |
| 11.1 | A flow below 0 takes away | | The large river pushes the water back |
| 11.1 | A bounded flow can jump, and the amount cannot | A jump in one book is a jump in the other | The amount of five minutes |
| 11.1 | Another start moves the whole curve up or down | Two starts give two shapes | The lock began to count two days later |
| 11.2 | The amount grows as fast as the river flows at this instant | The whole past has a say | Cocoa on the page of How Fast |
| 11.2 | The reason: a thin strip divided by its width lies between the lowest and the highest flow in it | A table that settles is a proof | The last drop, from both sides |
| 11.2 | The flow must be continuous at the place | It works at each place | The instant when the water turned back |
| 11.2 | One wrong entry leaves no trace in the amount | The other book knows the ink | A clerk's 200 for a 2 |
| 11.2 | Each continuous function is the speed of something | One needs a formula | The square root of $1+t^4$ |
| 11.3 | The last page minus the first page is the amount | One needs each day | Thirty pages became paper boats |
| 11.3 | The reason: in each piece the change is a flow times a time, and the pages between cancel | The cancelling is all | Boards, sheets, and eight at each cut |
| 11.3 | Each function with the right derivative will do, and the number at the start cancels | The counter must start at 0 | A used counter that shows 417 |
| 11.3 | The powers have pages, so a third is one subtraction | | $x^2$ from 0 to 1 |
| 11.3 | The interval must have no gap | A formula is enough | $1/x^2$ from $-1$ to 1, and a counter that was exchanged |
| 11.4 | A rectangle that grows on two sides: the two kinds of strip together are the last rectangle minus the first | The corner pieces spoil the sum | The map on the wall and the quarrel of the two rooms |
| 11.4 | The corner pieces shrink to 0 | One must share them out | Steps of a week, a day, an hour |
| 11.4 | The trade: give away a hard sum and take an easier one | It always helps | $x(1-x)^{40}$, and the trade the wrong way |
| 11.4 | Both sides need a slope at each place | | A strip that is pasted in one instant |
| 11.5 | A clock with other hours changes the widths of the strips | Only the letter changes | A tea break of sixteen minutes |
| 11.5 | The stretch at each instant is the speed of the clock, and the ends are read from the clock | The ends stay | Three answers, and one is right |
| 11.5 | The reason is the chain rule and the page of 11.3 | | One page, read with two clocks |
| 11.5 | One can look for the clock inside a formula | | $t\sqrt{1+t^2}$ |
| 11.5 | The clock may go back, and it must show a time at each instant | It must always go forward | The clock ran back before noon, and $1/t$ |
| 11.6 | The rule for powers has no page for $1/x$ | So $1/x$ has no antiderivative | The empty drawer |
| 11.6 | From 1 to 2, 2 to 4, 4 to 8: equal land, because twice as wide and half as high is equal | The widest field is the largest | The will of a ferryman |
| 11.6 | The land from 1 to $x$ turns a product into a sum | | 6 is 2 times 3 |
| 11.6 | It grows without a bound, but slowly, and it reaches 1 at $e$ | What gets thin comes to an end | Fifteen doublings for 10 |
| 11.6 | This function is the natural logarithm | | On trust until Chapter 16 |

## Own ways in and own endings

| Tale | It starts with | The odd event | It ends with |
| --- | --- | --- | --- |
| 11.1 | A letter of one line | The answer is always late | An envelope with a curve in it |
| 11.2 | Cocoa | The two books meet in the corridor | A handwriting that gives the culprit away |
| 11.3 | Thirty paper boats | The pages that are gone were not needed | A parcel with wet boats |
| 11.4 | A man who is offended by his own letter | One man bargains with himself | A receipt with two signatures, and a kettle that needs more than an hour |
| 11.5 | A tea break of sixteen minutes | The river drives the clock | A second clock with a label, and a petition |
| 11.6 | A drawer with a will in it | Three heirs who do not speak | A pear tree on the line, and a label for the drawer |
| 07 | Spring cleaning in the archive | Two rooms and one door between them | A page that nobody can find |

## Things that must agree

- The flow is in million cubic metres a day, and $t$ and $x$ are days after the first midnight of March. The flow is $1+t/2$ from day 0 to day 4, and $3-(t-4)/2$ from day 4 to day 8. At day 8 it jumps to $-1$ and stays there until day 9. One million a day is about 12 cubic metres a second.
- The amount at the ends of the days 0 to 9 is 0, 1.25, 3, 5.25, 8, 10.75, 13, 14.75, 16, 15. These numbers are in `archive.py`.
- The counter of 11.3 shows 417 at the start of March and 510 at its end. After four days it shows 425. It prints a sheet at each midnight, so March has 32 sheets, and 30 of them became boats. The counter of the lock shows 1,207 and 1,300.
- In 11.5 the afternoon starts at noon, the clock shows $t^2$ after $t$ ordinary hours, and the flow for one hour of this clock is $1+u$, in units of ten thousand cubic metres. Before noon the water ran upstream and the clock ran back from one to twelve.
- In 11.6 the field starts at the place 1, one unit is a hundred steps, and the width at $x$, from the road to the river, is $1/x$ of a unit.
- How Fast is blue and How Much is orange in all pictures. In 11.4 the strips of the width are blue and the strips of the height are orange.
- The first part of the theorem is 11.2, the second part is 11.3. Tales 11.4 and 11.5 take a rule for derivatives and read it with 11.3.
- On trust, and said so: that there are bounded derivatives without an integral, that the product of two integrable functions is integrable (by the criterion of tale 10.8), that $\sqrt{1+t^4}$ has no page made of the usual functions, that $\ell$ is the logarithm of Chapter 16, and that $e$ here is the $e$ of tale 3.2.

## Words of the chapter in Vietnamese

| English | Vietnamese |
| --- | --- |
| the clerk of the archive | ông giữ sổ |
| How Fast, How Much | sổ Nhanh, sổ Nhiều |
| flow | lưu lượng |
| the amount that has gone by | lượng nước đã qua |
| strip | dải |
| counter | máy đếm nước |
| the lock | trạm âu |
| page | trang |
| antiderivative | nguyên hàm |
| the ends of an integral | cận trên, cận dưới, hai cận |
| to change the limits | đổi cận |
| the trade | đổi việc |
| pocket watch | đồng hồ bỏ túi |
| boards and sheets | ván và vải |

## What the chapter leaves out

- The theorem for functions that are not bounded or not integrable. Chapter 14 opens improper integrals.
- The methods for finding pages. That is Chapter 12.
