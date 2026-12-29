---
title: Một cỗ máy, bốn căn phòng
form: 2
---

Ba cần gạt, hai mặt đồng hồ, không có giấy hướng dẫn. Tấm ván cuối cùng của thùng gỗ được tháo ra, và trên bàn của trường chỉ có thế. Giáo sư Abel bới đống rơm tìm tờ hướng dẫn, không thấy, và mừng lắm.

Hội đồng nhà trường thì khó tính hơn. Thứ Sáu này ông thanh tra sẽ đến, mang theo một tờ mẫu. Trong mẫu có dòng: đã thấy cả hai mặt đồng hồ chỉ số 1, bên cạnh là một ô vuông nhỏ để đánh dấu. Oliver được giao việc chỉnh sẵn cho máy chỉ 1 và 1.

Ăn sáng xong cậu ngồi vào máy. Cậu đẩy cần thứ nhất lên một nấc, hai kim nhảy tới 1 và 2. Cậu đẩy cần thứ hai, hai kim nhảy tới 2 và 4. Đến giờ uống trà, cậu đã ghi kín ba trang, mà vẫn chưa thấy 1 và 1 ở đâu. Cậu bèn lấy ngón tay cái giữ chiếc kim thứ hai lại. Cỗ máy rền lên một tiếng làm ai cũng khó chịu. Vì sao ba cần gạt mà chỉ đẩy được hai chiếc kim đi trên một đường thẳng?

## Máy có thể cho ra những gì

Trên nắp máy có một bảng số hai hàng ba cột.

$$A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}$$

Mỗi cột ứng với một cần gạt, mỗi hàng ứng với một mặt đồng hồ. Cột đầu cho biết đẩy cần thứ nhất một nấc thì chuyện gì xảy ra: kim thứ nhất đi thêm 1, kim thứ hai đi thêm 2. Cần gạt kéo lui được, và mặt đồng hồ có cả số âm.

![Hình 1. Cỗ máy. Đẩy một cần lên một nấc thì các số trong cột của nó được cộng vào hai mặt đồng hồ.](figs/01-vi.svg)

Khi ba cần ở nấc $x_1$, $x_2$ và $x_3$, mặt đồng hồ chỉ tổng của những gì cả ba cần đã làm. Đó là tích của bảng số với dãy số, viết là $A\mathbf x$:

$$A\mathbf x=x_1\begin{pmatrix}1\\2\end{pmatrix}+x_2\begin{pmatrix}2\\4\end{pmatrix}+x_3\begin{pmatrix}3\\6\end{pmatrix}=(x_1+2x_2+3x_3)\begin{pmatrix}1\\2\end{pmatrix}$$

Vậy là bảng số nhận vào một dãy số rồi dùng dãy ấy làm hệ số cho các cột của mình. Ở đây cả ba cột cùng nằm theo hướng $(1,2)$, mà ba chiếc chìa cùng một hướng thì không làm được gì hơn một chiếc. Mặt đồng hồ thứ hai lúc nào cũng chỉ gấp đôi mặt thứ nhất. Cặp $(1,1)$ không nằm trên đường thẳng này, có kiên nhẫn đến mấy cũng không đưa kim tới đó được.

![Hình 2. Tất cả những gì hai mặt đồng hồ có thể cùng chỉ. Các chấm cam là số đọc được trên máy. Vòng tròn nằm ở 1 và 1.](figs/02-vi.svg)

Tất cả những gì $A$ có thể cho ra họp thành **không gian cột**, viết là $C(A)$. Đó là một không gian con trong không gian các cặp số, và số chiều của nó gọi là **hạng** của $A$. Cỗ máy này có hạng $1$, dù nó có ba cần gạt và hai mặt đồng hồ.

## Khi kim nằm im

Buổi chiều Oliver gặp một chuyện xem ra còn tệ hơn. Cậu đẩy cần thứ hai lên một nấc rồi kéo cần thứ nhất lui hai nấc. Hai cần đều đã chuyển, tay cậu cảm thấy rõ ràng, thế mà cả hai kim vẫn nằm ở số 0. Cậu đi báo là máy hỏng.

Máy không hỏng. Cần thứ hai mang $(2,4)$ đến, cần thứ nhất lấy $2\cdot(1,2)$ đi mất. Cách gạt ấy là $(-2,1,0)$, và còn nhiều cách khác giống thế. Tất cả các cách gạt $\mathbf x$ có $A\mathbf x=\mathbf 0$ họp thành **không gian nghiệm** $N(A)$, còn gọi là hạt nhân. Ở đây chúng là các nghiệm của $x_1+2x_2+3x_3=0$. Ta được chọn $x_2$ và $x_3$ tùy ý, chọn xong thì $x_1$ không còn tự do nữa. Chọn $1,0$ rồi chọn $0,1$, ta được cơ sở gồm $(-2,1,0)$ và $(-3,0,1)$. Vậy không gian nghiệm có số chiều $2$.

::: {.verse}
**Hai chiếc kim nằm ngủ**

| Cần hai đẩy một nấc,
| Cần một kéo lui hai.
| Hai chiếc kim nằm ngủ,
| Chẳng buồn liếc nhìn ai.
|
| Cần ba đẩy một nấc,
| Cần một kéo lui ba.
| Kim vẫn im thin thít:
| "Có gì đâu mà la?"
|
| Trộn hai cách ấy lại,
| Nhiều ít cứ thong dong,
| Kim vẫn nằm nguyên chỗ
| Ở đúng vạch số không.
:::

Ai chỉ nhìn thấy mặt đồng hồ thì phải để ý chuyện này. Số đọc $(6,12)$ có thể do cách gạt $(1,1,1)$, mà cũng có thể do $(6,0,0)$ hay $(0,3,0)$. Hai cách gạt cho cùng một số đọc đúng khi hiệu của chúng nằm trong không gian nghiệm, vì khi ấy hiệu của hai số đọc bằng $\mathbf 0$. Chỉ khi không gian nghiệm không có gì ngoài $\mathbf 0$ thì nhìn mặt đồng hồ mới đoán được các cần đang ở đâu.

## Máy nghe thấy gì

Bây giờ giáo sư Abel đọc bảng số theo hàng, không theo cột. Mặt thứ nhất tính $1x_1+2x_2+3x_3$, mặt thứ hai cũng tính y như thế rồi nhân đôi. Vậy là với mỗi cách gạt, cỗ máy không nghe thấy ba điều. Nó chỉ nghe thấy một con số. Các tổ hợp của những hàng họp thành **không gian hàng** của $A$. Đổi hàng thành cột thì được ma trận chuyển vị $A^{\mathsf T}$, và các hàng của $A$ là các cột của $A^{\mathsf T}$, nên không gian này viết là $C(A^{\mathsf T})$. Ở đây nó là đường thẳng đi qua $(1,2,3)$.

Lấy một hàng nhân với một cách gạt, từng chỗ một, rồi cộng lại, ta được đúng con số trên mặt đồng hồ. Với cách gạt nằm trong không gian nghiệm, mặt nào cũng chỉ $0$, mà tích vô hướng bằng $0$ nghĩa là vuông góc. Vậy không gian nghiệm gồm đúng những vector vuông góc với mọi hàng. Chẳng hạn $1\cdot(-2)+2\cdot1+3\cdot0=0$.

Không gian hàng và không gian nghiệm chỉ có chung $\mathbf 0$, vì vector nào nằm trong cả hai thì phải vuông góc với chính mình. Do đó gộp một cơ sở của bên này với một cơ sở của bên kia, ta vẫn có một bộ độc lập. Ở đây bộ ấy có $1+2=3$ vector trong không gian $3$ chiều, nên nó là một cơ sở. Thế thì cách gạt nào cũng là tổng của hai phần, một phần máy nghe thấy và một phần máy không nghe thấy:

$$(3,1,3)=(1,2,3)+(2,-1,0)$$

![Hình 3. Một cách gạt x tách làm hai phần. Phần nằm trên đường thẳng thì máy nghe thấy, phần nằm trong mặt phẳng thì không. Đường thẳng vuông góc với mặt phẳng.](figs/03-vi.svg)

Gạt theo vế trái, mặt đồng hồ chỉ $(14,28)$. Gạt theo riêng phần thứ nhất, nó cũng chỉ $(14,28)$.

## Cuốn sổ của ông thanh tra

Thứ Sáu ông thanh tra đến. Ông gạt cần suốt một giờ và ghi vào sổ năm lần đọc. Rồi ông hắt hơi, đánh rơi cuốn sổ, và khi nhặt lên thì không dám chắc mình đã chép đúng cả. Các cần gạt đã bị đẩy sang chỗ khác từ lâu. Giáo sư Abel mượn cuốn sổ, và chỉ xem nửa phút.

| Lần đọc | Mặt thứ nhất | Mặt thứ hai | Mặt thứ hai trừ hai lần mặt thứ nhất |
|---|---|---|---|
| 1 | $1$ | $2$ | $0$ |
| 2 | $4$ | $8$ | $0$ |
| 3 | $3$ | $7$ | $1$ |
| 4 | $-2$ | $-4$ | $0$ |
| 5 | $5$ | $10$ | $0$ |

Lần đọc thứ ba không thể là của cỗ máy này. Muốn biết thế chẳng cần nhìn cần gạt, chỉ cần hai hệ số $-2$ và $1$ cho hai mặt đồng hồ. Với hai hệ số ấy, cột nào của $A$ cũng cho $0$, nên tổ hợp nào của các cột cũng cho $0$. Những dãy hệ số như vậy họp thành không gian thứ tư, **không gian nghiệm trái**. Một phép thử $\mathbf y$ thỏa mãn $A^{\mathsf T}\mathbf y=\mathbf 0$, vì vậy không gian này viết là $N(A^{\mathsf T})$. Có chữ "trái" vì phép thử cũng có thể viết ở bên trái bảng số, thành $\mathbf y^{\mathsf T}A=\mathbf 0^{\mathsf T}$.

Số đọc nào qua được phép thử thì máy cho ra được. Các cặp số qua phép thử họp thành một không gian $1$ chiều, trong đó có đường thẳng của không gian cột, mà một đường thẳng thì không còn chỗ cho đường thứ hai. Với máy nào cũng đếm số chiều được như thế: một dãy số là đầu ra của máy đúng khi nó qua được mọi phép thử. Và vì phép thử với số đọc luôn cho tích bằng $0$, hai không gian sau cũng vuông góc với nhau. Người ta kiểm tra những bảng đo dài theo cách ấy, khi không ai đo lại được nữa.

Còn tờ mẫu? Cặp $(1,1)$ cho $1-2=-1$. Bên cạnh ô vuông nhỏ, giáo sư Abel ghi rằng máy tốt, chỉ có tờ mẫu là hỏng.

## Một cỗ máy lớn hơn

Trường vốn đã có một cỗ máy bốn cần gạt, ba mặt đồng hồ, và bác gác cổng muốn biết trong đó có bao nhiêu thứ dùng được.

$$B=\begin{pmatrix}1&3&0&2\\2&6&1&7\\1&3&2&8\end{pmatrix}$$

Bốn cần, ba mặt, vậy tưởng như chỉ còn một lần được chọn tự do, vì $4-3=1$. Nhưng hàng thứ ba bằng hai lần hàng thứ hai trừ ba lần hàng thứ nhất, nghĩa là mặt thứ ba chẳng nói thêm điều gì mà hai mặt kia chưa nói. Chỉ có hai hàng đáng kể. Khi khử Gauss, hai cột có phần tử trụ, cột thứ nhất và cột thứ ba, và hai cột ấy là một cơ sở của không gian cột. Hai cần còn lại được gạt tùy ý, mỗi lần chọn cho một vector của không gian nghiệm. Vậy số chiều của không gian nghiệm là $4-2=2$.

| Không gian | Gồm những | Số chiều | Với $A$ | Với $B$ |
|---|---|---|---|---|
| Không gian hàng $C(A^{\mathsf T})$ | cách gạt | $r$ | $1$ | $2$ |
| Không gian nghiệm $N(A)$ | cách gạt | $n-r$ | $2$ | $2$ |
| Không gian cột $C(A)$ | số đọc | $r$ | $1$ | $2$ |
| Không gian nghiệm trái $N(A^{\mathsf T})$ | số đọc | $m-r$ | $1$ | $1$ |

Ở đây $m$ là số hàng, $n$ là số cột, $r$ là hạng. Bên nào cũng vậy, hai số chiều cộng lại thì đủ: bên cách gạt được $n$, bên số đọc được $m$.

![Hình 4. Các căn phòng của hai cỗ máy, vẽ rộng đúng bằng số chiều. Trong mỗi cỗ máy, hai căn phòng màu xanh bao giờ cũng rộng bằng nhau.](figs/04-vi.svg)

## Vì sao một con số xuất hiện hai lần

Không gian cột có số chiều $r$, đó là định nghĩa. Không gian hàng cũng có số chiều $r$ thì lạ thật, vì hàng và cột dài ngắn khác nhau, lại ở trong hai không gian khác nhau. Lý do nằm trong một phép nhân. Đặt hai cột trụ của $B$ cạnh nhau thành một bảng gầy $C$, rồi ghi công thức làm ra cả bốn cột vào một bảng dẹt $R$.

![Hình 5. Cỗ máy B là tích của một bảng gầy và một bảng dẹt. Ở giữa, cả hai cùng có số 2.](figs/05-vi.svg)

Đọc theo cột, phép nhân này nói rằng mỗi cột của $B$ được làm từ hai cột của $C$. Nhưng cũng phép nhân ấy, ta đọc theo hàng được. Khi đó nó nói rằng mỗi hàng của $B$ được làm từ hai hàng của $R$. Chẳng hạn hàng thứ ba của $C$ là $(1,2)$, và hàng thứ ba của $B$ là $1\cdot(1,3,0,2)+2\cdot(0,0,1,3)=(1,3,2,8)$. Vậy hai hàng đã đủ sinh ra không gian hàng, và số chiều của nó nhiều nhất là $2$, tức là số cột ta đã cần.

Với bảng nào cũng làm được như thế, nên số chiều của không gian hàng không bao giờ lớn hơn số chiều của không gian cột. Bây giờ lật bảng cho hàng thành cột và nói lại y như trên. Số chiều của không gian cột không bao giờ lớn hơn số chiều của không gian hàng. Vậy hai số bằng nhau.

## Con đường đã đi

![Hình 6. Bốn không gian và những câu hỏi mà chúng trả lời.](figs/06-vi.svg)

Bác gác cổng đã sơn bốn tấm biển và treo lên bốn cánh cửa ngoài hành lang. Bác làm mà không vui, vì nghe nói phòng nào cũng rộng vô tận, mà người quét phòng là bác.

::: {.verse}
**Bốn cánh cửa**

| Cửa đầu: số hiện trên kim,
| Cửa hai: gạt mãi vẫn im như tờ.
| Cửa ba: điều máy vẫn chờ,
| Cửa tư: phép thử, hễ ngờ thì soi.
| Phòng ba, phòng một, đo coi:
| Máy nào cũng vậy, hẳn hoi bằng nhau.
:::

Hai căn phòng bên phía cần gạt chỉ chạm nhau ở $\mathbf 0$, nhờ thế mà cộng số chiều dễ dàng. Trên cầu thang của trường có hai ông đại sứ đang ngồi đợi, và chuyện của họ không dễ như vậy. Hai nước của họ nằm cạnh nhau, và có một con đường chạy qua cả hai. Hai không gian có một phần chung thì sao?

## Bí mật toán học

> **Bốn không gian con.** Cho $A$ là ma trận có $m$ hàng, $n$ cột và hạng $r$.
>
> **Không gian cột** $C(A)$ trong $\mathbb R^m$ gồm mọi $A\mathbf x$. Số chiều của nó là $r$.
>
> **Không gian nghiệm** $N(A)$ trong $\mathbb R^n$ gồm mọi $\mathbf x$ có $A\mathbf x=\mathbf 0$. Số chiều của nó là $n-r$.
>
> **Không gian hàng** $C(A^{\mathsf T})$ trong $\mathbb R^n$ gồm mọi tổ hợp của các hàng. Số chiều của nó là $r$.
>
> **Không gian nghiệm trái** $N(A^{\mathsf T})$ trong $\mathbb R^m$ gồm mọi $\mathbf y$ có $A^{\mathsf T}\mathbf y=\mathbf 0$. Số chiều của nó là $m-r$.
>
> **Góc vuông.** Mỗi vector của $N(A)$ vuông góc với mọi vector của $C(A^{\mathsf T})$, và mỗi vector của $N(A^{\mathsf T})$ vuông góc với mọi vector của $C(A)$.
>
> **Định lý.** Hạng theo hàng bằng hạng theo cột.

Ở đây $\mathbb R^m$ là không gian mọi dãy $m$ số, còn $A^{\mathsf T}$ là bảng $A$ đã đổi hàng thành cột. Chữ $C$ đứng trước một bảng số nghĩa là "tất cả những gì các cột làm ra được", chữ $N$ nghĩa là "tất cả những gì bị bảng số biến thành không".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian cột | Đường thẳng mà hai chiếc kim không rời ra được | Biết máy cho ra được những gì |
| Không gian nghiệm | Cần gạt chuyển, kim nằm ngủ | Biết những cách gạt nào trông như nhau |
| Không gian hàng | Con số duy nhất mà máy nghe thấy | Tìm phần có tác dụng trong một cách gạt |
| Không gian nghiệm trái | Mặt thứ hai trừ hai lần mặt thứ nhất | Kiểm tra số đọc mà không cần đến máy |
| Hạng | Bề rộng chung của bảng gầy và bảng dẹt | Từ một con số suy ra cả bốn số chiều |

## Thử nghĩ xem

1. Một cỗ máy có $5$ mặt đồng hồ, $7$ cần gạt và hạng $3$. Bốn không gian của nó có số chiều bao nhiêu?
2. Trong mỗi không gian của ma trận $\begin{pmatrix}1&1\\1&1\end{pmatrix}$, hãy tìm một vector khác $\mathbf 0$.
3. Có người bán một cỗ máy $3$ cần gạt, $5$ mặt đồng hồ, và hứa rằng chỉnh cho các mặt chỉ năm số nào cũng được. Bạn có mua không?

::: {.answers}
**Lời giải.** 1. Không gian hàng $3$, không gian nghiệm $7-3=4$, không gian cột $3$, không gian nghiệm trái $5-3=2$. 2. Không gian cột $(1,1)$, không gian nghiệm $(1,-1)$, không gian hàng $(1,1)$, không gian nghiệm trái $(1,-1)$. 3. Không. Ba cột chỉ sinh ra một không gian có số chiều nhiều nhất là $3$, mà các dãy năm số thì có số chiều $5$. Có ít nhất hai phép thử độc lập mà số đọc nào của máy cũng qua.
:::

## Ghi chú lịch sử

**Ba người đặt tên.** Chữ "hạng" xuất hiện trước tiên trong tiếng Đức. Georg Frobenius viết *Rang* năm 1879, trong một bài về phương trình vi phân, và khi ấy ông nói về hạng của một định thức. Năm 1884, James Joseph Sylvester viết bằng tiếng Anh về "nullity" của ma trận, tức là số chiều $n-r$ của căn phòng yên lặng. Cũng năm ấy Arthur Buchheim đặt tên cho chính căn phòng. Ông chứng minh một định luật của Sylvester, gom tất cả những điểm bị ma trận đưa về không, rồi viết: "I call this α-point the null space of A." Ông dùng chữ "α-point" để chỉ cái mà nay ta gọi là không gian có số chiều α. Vậy là hai chiếc kim đã ngủ từ lâu rồi mới có người treo biển lên cửa.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục N và R.*
