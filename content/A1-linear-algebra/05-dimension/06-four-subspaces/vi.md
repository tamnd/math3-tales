---
title: Một cỗ máy, bốn căn phòng
form: 2
quote: "Chúng tôi có ba cần gạt mà cả bọn chỉ nghĩ ra được đúng một ý."
by: "Cần gạt thứ ba, nói nhỏ với giáo sư"
---

Ba cần gạt, hai mặt đồng hồ, không có giấy hướng dẫn. Tấm ván cuối cùng của thùng gỗ được tháo ra, và trên bàn của trường chỉ có thế. Giáo sư Abel bới đống rơm tìm tờ hướng dẫn, không thấy, và mừng lắm.

Hội đồng nhà trường thì khó tính hơn. Thứ Sáu này ông thanh tra sẽ đến, mang theo một tờ mẫu. Trong mẫu in sẵn câu "Cả hai mặt đồng hồ đều chỉ số 1", bên cạnh là một ô vuông nhỏ để đánh dấu. Oliver được giao việc chỉnh sẵn cho máy chỉ 1 và 1.

Ăn sáng xong cậu ngồi vào máy. Cậu đẩy cần thứ nhất lên một nấc, hai kim nhảy tới 1 và 2. Cậu đẩy cần thứ hai, hai kim nhảy tới 2 và 4. Đến giờ uống trà, cậu đã ghi kín ba trang, mà vẫn chưa thấy 1 và 1 ở đâu. Cậu bèn lấy ngón tay cái giữ chiếc kim thứ hai lại. Cỗ máy rền lên một tiếng làm ai cũng khó chịu. Vì sao có đến ba cần gạt, mà cặp số hai chiếc kim chỉ ra lúc nào cũng nằm trên một đường thẳng?

## Máy có thể cho ra những gì

Trên nắp máy có một bảng số hai hàng ba cột.

$$A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}$$

Mỗi cột ứng với một cần gạt, mỗi hàng ứng với một mặt đồng hồ. Cột đầu cho biết đẩy cần thứ nhất một nấc thì chuyện gì xảy ra: kim thứ nhất đi thêm 1, kim thứ hai đi thêm 2. Cần gạt kéo lui được, và mặt đồng hồ có cả số âm.

![Hình 1. Cỗ máy. Đẩy một cần lên một nấc thì các số trong cột của nó được cộng vào hai mặt đồng hồ.](figs/01-vi.svg)

Khi ba cần ở nấc $x_1$, $x_2$ và $x_3$, mặt đồng hồ chỉ tổng phần góp của ba cần. Đó là tích của bảng số với bộ số, viết là $A\mathbf x$:

$$A\mathbf x=x_1\begin{pmatrix}1\\2\end{pmatrix}+x_2\begin{pmatrix}2\\4\end{pmatrix}+x_3\begin{pmatrix}3\\6\end{pmatrix}=(x_1+2x_2+3x_3)\begin{pmatrix}1\\2\end{pmatrix}$$

Vậy là bảng số nhận vào một bộ số rồi dùng bộ ấy làm hệ số cho các cột của mình. Ở đây cả ba cột cùng nằm theo hướng $(1,2)$, mà ba chiếc chìa cùng một hướng thì không làm được gì hơn một chiếc. Mặt đồng hồ thứ hai lúc nào cũng chỉ gấp đôi mặt thứ nhất. Cặp $(1,1)$ không nằm trên đường thẳng này, có kiên nhẫn đến mấy cũng không đưa kim tới đó được.

![Hình 2. Tất cả những gì hai mặt đồng hồ có thể cùng chỉ. Các chấm cam là số chỉ của máy. Vòng tròn nằm ở 1 và 1.](figs/02-vi.svg)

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
| Gạt nhiều ít mặc lòng,
| Kim vẫn nằm một chỗ,
| Có gọi cũng như không.
:::

Ai chỉ nhìn thấy mặt đồng hồ thì phải để ý chuyện này. Số chỉ $(6,12)$ có thể do cách gạt $(1,1,1)$, mà cũng có thể do $(6,0,0)$ hay $(0,3,0)$. Hai cách gạt cho cùng một số chỉ khi và chỉ khi hiệu của chúng nằm trong không gian nghiệm, vì khi ấy hiệu của hai số chỉ bằng $\mathbf 0$. Chỉ khi không gian nghiệm không có gì ngoài $\mathbf 0$ thì nhìn mặt đồng hồ mới đoán được các cần đang ở đâu.

## Máy nghe thấy gì

Bây giờ giáo sư Abel đọc bảng số theo hàng, không theo cột. Mặt thứ nhất tính $1x_1+2x_2+3x_3$, mặt thứ hai cũng tính y như thế rồi nhân đôi. Vậy là cỗ máy không nghe riêng từng số trong ba số của cách gạt. Cỗ máy chỉ nghe một con số gộp từ cả ba. Các tổ hợp của những hàng họp thành **không gian hàng** của $A$. Đổi hàng thành cột thì được ma trận chuyển vị $A^{\mathsf T}$, và các hàng của $A$ là các cột của $A^{\mathsf T}$, nên không gian này viết là $C(A^{\mathsf T})$. Ở đây nó là đường thẳng đi qua $(1,2,3)$.

Lấy một hàng nhân với một cách gạt theo từng cặp số tương ứng, rồi cộng lại, ta được đúng con số trên mặt đồng hồ. Đó là tích vô hướng ở Chương 1, và tích ấy bằng $0$ khi hai mũi tên vuông góc với nhau. Chẳng hạn $(2,1)$ và $(-1,2)$ vuông góc, và $2\cdot(-1)+1\cdot2=0$. Với cách gạt nằm trong không gian nghiệm, mặt nào cũng chỉ $0$. Vậy không gian nghiệm gồm đúng những vector vuông góc với mọi hàng. Thử một vector: $1\cdot(-2)+2\cdot1+3\cdot0=0$.

Không gian hàng và không gian nghiệm chỉ có chung vector $\mathbf 0$. Một vector $\mathbf x$ nằm trong cả hai thì vuông góc với chính mình, nghĩa là $x_1^2+x_2^2+x_3^2=0$. Bình phương không bao giờ âm, nên cả ba số đều bằng $0$. Bây giờ gộp một cơ sở của bên này với một cơ sở của bên kia. Nếu cả bộ có một chuyến đi vòng thì phần của bên này phải triệt tiêu phần của bên kia. Khi ấy phần này nằm trong cả hai không gian, nên bằng $\mathbf 0$. Vậy cả bộ độc lập. Ở đây bộ ấy có $1+2=3$ vector trong không gian $3$ chiều, nên nó là một cơ sở. Thế thì cách gạt nào cũng là tổng của hai phần, một phần máy nghe thấy và một phần máy không nghe thấy:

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

Số chỉ ở lần thứ ba không thể là của cỗ máy này. Muốn biết thế chẳng cần nhìn cần gạt, chỉ cần hai hệ số $-2$ và $1$ cho hai mặt đồng hồ. Với hai hệ số ấy, cột nào của $A$ cũng cho $0$, nên tổ hợp nào của các cột cũng cho $0$. Những bộ hệ số như vậy họp thành không gian thứ tư, **không gian nghiệm trái**. Một phép thử $\mathbf y$ thỏa mãn $A^{\mathsf T}\mathbf y=\mathbf 0$, vì vậy không gian này viết là $N(A^{\mathsf T})$. Có chữ "trái" vì phép thử cũng có thể viết ở bên trái bảng số.

Số chỉ nào qua được phép thử thì máy cho ra được, vì số thứ hai gấp đôi số thứ nhất, mà mọi cặp như thế đều nằm trên đường thẳng của ta. Máy có nhiều mặt đồng hồ hơn thì cũng vậy. Các số chỉ của máy nằm trong không gian gồm mọi bộ số qua được phép thử. Hai không gian ấy cùng số chiều, cái này nằm trong cái kia, nên chúng là một. Vậy máy cho ra được một bộ số khi và chỉ khi bộ ấy qua được mọi phép thử. Nhưng cho ra được chưa chắc đã là chép đúng. Giả sử ông thanh tra ghi $3$ và $6$ thay cho $4$ và $8$ thì chẳng phép thử nào biết. Và vì phép thử với số chỉ luôn cho tích bằng $0$, hai không gian sau cũng vuông góc với nhau. Người ta kiểm tra theo cách ấy những bảng đo dài mà không ai đo lại được nữa.

Còn tờ mẫu? Cặp $(1,1)$ cho $1-2=-1$. Bên cạnh ô vuông nhỏ, giáo sư Abel ghi rằng máy tốt, chỉ có tờ mẫu là hỏng.

## Một cỗ máy lớn hơn

Trường vốn đã có một cỗ máy bốn cần gạt, ba mặt đồng hồ, và bác gác cổng muốn biết trong đó có bao nhiêu thứ dùng được.

$$B=\begin{pmatrix}1&3&0&2\\2&6&1&7\\1&3&2&8\end{pmatrix}$$

Bốn cần, ba mặt, vậy tưởng như chỉ còn một số được tự do chọn, vì $4-3=1$. Nhưng hàng thứ ba bằng hai lần hàng thứ hai trừ ba lần hàng thứ nhất, nghĩa là mặt thứ ba chẳng nói thêm điều gì mà hai mặt kia chưa nói. Phép khử Gauss cũng cho thấy điều ấy. Hàng thứ hai trừ hai lần hàng thứ nhất còn $(0,0,1,3)$, hàng thứ ba trừ hàng thứ nhất còn $(0,0,2,6)$, chỉ là gấp đôi hàng vừa rồi. Vậy cột thứ nhất và cột thứ ba có phần tử trụ, và hai cột ấy của $B$ là một cơ sở của không gian cột. Hai cần còn lại được gạt tùy ý, mỗi cần cho một vector của không gian nghiệm. Vậy số chiều của không gian nghiệm là $4-2=2$.

| Không gian | Gồm những | Số chiều | Với $A$ | Với $B$ |
|---|---|---|---|---|
| Không gian hàng $C(A^{\mathsf T})$ | cách gạt | $r$ | $1$ | $2$ |
| Không gian nghiệm $N(A)$ | cách gạt | $n-r$ | $2$ | $2$ |
| Không gian cột $C(A)$ | số chỉ | $r$ | $1$ | $2$ |
| Không gian nghiệm trái $N(A^{\mathsf T})$ | số chỉ | $m-r$ | $1$ | $1$ |

Ở đây $m$ là số hàng, $n$ là số cột, $r$ là hạng. Dòng cuối chính là dòng thứ hai áp dụng cho ma trận chuyển vị, vì ma trận ấy có $m$ cột và, như ta sắp thấy, cũng có hạng $r$. Bên nào cũng vậy, hai số chiều cộng lại thì đủ: bên cách gạt được $n$, bên số chỉ được $m$.

![Hình 4. Các căn phòng của hai cỗ máy, vẽ rộng đúng bằng số chiều. Vạch ngắn chia đôi căn phòng rộng 2. Trong mỗi cỗ máy, hai căn phòng màu xanh bao giờ cũng rộng bằng nhau.](figs/04-vi.svg)

## Vì sao một con số xuất hiện hai lần

Không gian cột có số chiều $r$, đó là định nghĩa. Không gian hàng cũng có số chiều $r$ thì lạ thật, vì hàng và cột dài ngắn khác nhau, lại ở trong hai không gian khác nhau. Lý do nằm trong một phép nhân hai bảng số, như ở Chương 3. Đặt hai cột trụ của $B$ cạnh nhau thành một bảng gầy $C$, rồi ghi công thức làm ra cả bốn cột vào một bảng dẹt $R$.

![Hình 5. Cỗ máy B là tích của một bảng gầy và một bảng dẹt. Ở giữa, cả hai cùng có số 2.](figs/05-vi.svg)

Đọc theo cột, phép nhân này nói rằng mỗi cột của $B$ được làm từ hai cột của $C$. Cột thứ tư là $2(1,2,1)+3(0,1,2)=(2,7,8)$, và hai hệ số $2$, $3$ nằm ở cột thứ tư của $R$. Nhưng cũng phép nhân ấy, ta đọc theo hàng được. Khi đó nó nói rằng mỗi hàng của $B$ được làm từ hai hàng của $R$. Chẳng hạn hàng thứ ba của $C$ là $(1,2)$, và hàng thứ ba của $B$ là $1\cdot(1,3,0,2)+2\cdot(0,0,1,3)=(1,3,2,8)$. Vậy hai hàng đã đủ sinh ra không gian hàng, và số chiều của nó nhiều nhất là $2$, tức là số cột ta đã cần.

Với bảng nào cũng làm được như thế, nên số chiều của không gian hàng không bao giờ lớn hơn số chiều của không gian cột. Bây giờ lật bảng cho hàng thành cột và nói lại y như trên. Số chiều của không gian cột không bao giờ lớn hơn số chiều của không gian hàng. Vậy hai số bằng nhau.

## Con đường đã đi

![Hình 6. Bốn không gian và những câu hỏi mà chúng trả lời.](figs/06-vi.svg)

Bác gác cổng đã sơn bốn tấm biển và treo lên bốn cánh cửa ngoài hành lang. Bác làm mà không vui, vì nghe nói phòng nào cũng rộng vô tận, mà người quét phòng là bác.

::: {.verse}
**Bốn cánh cửa**

| Cửa đầu: số hiện trên kim,
| Cửa hai: gạt mãi im lìm ngủ khì.
| Cửa ba: phần máy khắc ghi,
| Cửa tư: phép thử, nghi thì đem soi.
| Phòng ba, phòng một, đo coi:
| Máy nào cũng vậy, một đôi bằng nhau.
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
> **Quan hệ vuông góc.** Mỗi vector của $N(A)$ vuông góc với mọi vector của $C(A^{\mathsf T})$, và mỗi vector của $N(A^{\mathsf T})$ vuông góc với mọi vector của $C(A)$.
>
> **Định lý.** Hạng theo hàng bằng hạng theo cột.

Ở đây $\mathbb R^m$ là không gian mọi bộ $m$ số, còn $A^{\mathsf T}$ là bảng $A$ đã đổi hàng thành cột. Chữ $C$ đứng trước một bảng số nghĩa là "tất cả những gì các cột làm ra được", chữ $N$ nghĩa là "tất cả những gì bảng số đưa về $\mathbf 0$".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian cột | Đường thẳng mà hai chiếc kim không rời ra được | Biết máy cho ra được những gì |
| Không gian nghiệm | Cần gạt chuyển, kim nằm ngủ | Biết những cách gạt nào trông như nhau |
| Không gian hàng | Con số duy nhất mà máy nghe thấy | Tìm phần có tác dụng trong một cách gạt |
| Không gian nghiệm trái | Mặt thứ hai trừ hai lần mặt thứ nhất | Kiểm tra số chỉ mà không cần đến máy |
| Hạng | Bề rộng chung của bảng gầy và bảng dẹt | Từ một con số suy ra cả bốn số chiều |

## Thử nghĩ xem

1. Một cỗ máy có $5$ mặt đồng hồ, $7$ cần gạt và hạng $3$. Bốn không gian của nó có số chiều bao nhiêu?
2. Trong mỗi không gian của ma trận $\begin{pmatrix}1&1\\1&1\end{pmatrix}$, hãy tìm một vector khác $\mathbf 0$.
3. Có người bán một cỗ máy $3$ cần gạt, $5$ mặt đồng hồ, và hứa rằng chỉnh cho các mặt chỉ năm số nào cũng được. Bạn có mua không?

::: {.answers}
**Lời giải.** 1. Không gian hàng $3$, không gian nghiệm $7-3=4$, không gian cột $3$, không gian nghiệm trái $5-3=2$. 2. Không gian cột $(1,1)$, không gian nghiệm $(1,-1)$, không gian hàng $(1,1)$, không gian nghiệm trái $(1,-1)$. 3. Không. Ba cột chỉ sinh ra một không gian có số chiều nhiều nhất là $3$, mà các bộ năm số thì có số chiều $5$. Có ít nhất hai phép thử độc lập mà số chỉ nào của máy cũng qua.
:::

## Ghi chú lịch sử

**Ba người đặt tên.** Chữ "hạng" xuất hiện trước tiên trong tiếng Đức. Georg Frobenius viết *Rang* năm 1879, trong một bài về phương trình vi phân, và khi ấy ông nói về hạng của một định thức. Năm 1884, James Joseph Sylvester viết bằng tiếng Anh về "nullity", số khuyết của ma trận, tức là số chiều $n-r$ của căn phòng yên lặng. Cũng năm ấy Arthur Buchheim đặt tên cho chính căn phòng. Ông chứng minh một định luật của Sylvester, gom tất cả những điểm mà ma trận đưa về $\mathbf 0$, rồi viết: "I call this α-point the null space of A", nghĩa là "tôi gọi α-điểm này là không gian nghiệm của A". Ông dùng chữ "α-point" để chỉ cái mà nay ta gọi là không gian có số chiều α. Vậy là hai chiếc kim đã ngủ từ lâu rồi mới có người treo biển lên cửa.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục N và R.*
