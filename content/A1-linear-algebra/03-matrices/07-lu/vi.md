---
title: Một trăm đơn hàng
form: 2
quote: "Mười một đơn vừa rồi cậu ấy ngủ. Ai khen thì xin khen tôi."
by: "Bàn tay phải của Oliver"
---

Cậu bé Oliver đã gọt sẵn mười cây bút chì, vì trên tấm thảm trước cửa có một trăm tờ phiếu mà cậu thì thích chuẩn bị đâu ra đấy. Tất cả là phiếu đặt hàng gửi ông Edmund. Khách ghi trên phiếu họ muốn bao nhiêu trà, bao nhiêu đường, bao nhiêu nến. Khổ nỗi ông Edmund không gửi hàng lẻ qua bưu điện. Ông có ba loại hộp đóng sẵn, và với mỗi tờ phiếu, ông phải biết cần gửi mấy hộp mỗi loại.

| | Hộp một người | Hộp dã ngoại | Hộp đêm dài |
|---|---:|---:|---:|
| Trà | 1 | 2 | 1 |
| Đường | 2 | 5 | 3 |
| Nến | 1 | 5 | 6 |

Phiếu đầu tiên ghi 7 trà, 17 đường, 20 nến. Thế là có ba phương trình với ba ẩn, và Oliver giải xong. Phiếu thứ hai ghi 3, 7 và 8, và cậu lại giải từ đầu. Còn chín mươi tám tờ nữa, tờ nào cũng dùng chung bảng này. Có cách nào để phần việc dài nhất chỉ phải làm một lần không?

## Hai, một, ba

Oliver dùng phép khử đã học ở Chương 2. Lấy các hàng dưới trừ đi một bội của hàng trên, cho đến khi góc dưới bên trái toàn số 0:

$$\begin{pmatrix}1&2&1\\2&5&3\\1&5&6\end{pmatrix}\to\begin{pmatrix}1&2&1\\0&1&1\\0&3&5\end{pmatrix}\to\begin{pmatrix}1&2&1\\0&1&1\\0&0&2\end{pmatrix}$$

Đầu tiên, hàng 2 bớt đi 2 lần hàng 1. Tiếp theo, hàng 3 bớt đi 1 lần hàng 1. Cuối cùng, hàng 3 vừa tìm được bớt đi 3 lần hàng 2 vừa tìm được. Ở tờ phiếu đầu, bước nào cậu cũng phải nghĩ. Đến tờ thứ năm thì khỏi cần nghĩ. Đến tờ thứ mười thì cậu ngủ gục, còn tay cậu vẫn viết tiếp.

Cô bé Alice ngồi bên cạnh lắng nghe, vì cậu đang nói mơ. "Hai," cậu nói. "Một. Ba." Sang tờ phiếu sau lại đúng như thế: "Hai. Một. Ba."

![Hình 1. Ba bước khử. Các số 2, 1 và 3 lấy từ bảng ba loại hộp. Tờ phiếu ở dưới chỉ bị kéo theo.](figs/01-vi.svg)

::: {.verse}
**Lời Oliver nói mơ**

| "Hàng hai bớt hai lần
| Hàng đầu." Cậu nói mơ.
| Má kề bên lọ mực,
| Tay vẫn viết từng tờ.
|
| "Hàng ba bớt hàng đầu,
| Bớt ba lần hàng hai."
| Cậu ngáy. Tay vẫn viết,
| Tờ ngắn lẫn tờ dài.
|
| Phiếu mỗi tờ một khác,
| Các bước chẳng đổi thay.
| Tỉnh dậy, mười một phiếu
| Xong lúc nào chẳng hay.
:::

Tỉnh hẳn rồi, cậu tự nhận ra: đầu ngủ mà tay vẫn làm được, thì hẳn là lần nào cũng làm y như nhau. Người ta chọn các bước sao cho số 0 hiện ra trong *bảng*, mà tờ phiếu nào cũng dùng chung một bảng. Các số trên phiếu chỉ đứng ở bên cạnh và bị kéo theo.

## Tấm thẻ và phần còn lại

Alice đã chép ba con số ấy lên một tấm thẻ. Số nào tạo ra số 0 ở chỗ nào thì cô viết vào đúng chỗ ấy. Số 2 đã tạo ra số 0 ở hàng 2, cột 1, nên cô viết số 2 vào đó. Hai số kia cũng vậy. Trên đường chéo chính cô viết toàn số 1. Tấm thẻ được gọi là $L$. Phần còn lại của bảng sau khi khử xong được gọi là $U$:

$$L=\begin{pmatrix}1&0&0\\2&1&0\\1&3&1\end{pmatrix}\qquad U=\begin{pmatrix}1&2&1\\0&1&1\\0&0&2\end{pmatrix}$$

Phía trên đường chéo chính của $L$ toàn số 0, phía dưới đường chéo chính của $U$ cũng toàn số 0. Những ma trận như thế gọi là **ma trận tam giác**: $L$ là tam giác dưới, $U$ là tam giác trên. Hai chữ này lấy từ tiếng Anh, lower là dưới và upper là trên.

Oliver nhìn tấm thẻ và muốn thêm dấu trừ vào trước mỗi số, vì các bội ấy đều đã *bị bớt đi*. Nhưng tấm thẻ là để cộng trả lại. Hàng 3 của bảng đã mất 1 lần hàng đầu và 3 lần hàng thứ hai của $U$, phần còn lại chính là hàng thứ ba của $U$. Vậy hàng cũ là

$$1\cdot(1,2,1)+3\cdot(0,1,1)+1\cdot(0,0,2)=(1,5,6)$$

Các số 1, 3, 1 là hàng thứ ba của tấm thẻ. Hai hàng kia cũng đúng như vậy. Trong một tích, mỗi hàng của ma trận bên trái cho biết phải trộn các hàng của ma trận bên phải thế nào. Vì thế tất cả những điều vừa rồi viết gọn được thành một dòng:

$$A=LU$$

Đây là **phân tích LU** của ma trận $A$. Tấm thẻ không tốn thêm công nào. Muốn khử thì đằng nào cũng phải tính các số trên đó. Alice chỉ giữ lại, không vứt đi.

![Hình 2. Hàng thứ ba của tấm thẻ cho biết cần mấy lần mỗi hàng của U để có lại hàng thứ ba của bảng.](figs/02-vi.svg)

## Xuống thang rồi lên thang

Tấm thẻ giúp gì cho tờ phiếu tiếp theo? Ta cần tìm $\mathbf x$ sao cho $LU\mathbf x=\mathbf b$, với $\mathbf b$ là đơn hàng. Hãy đặt tên cho thứ chưa biết ở giữa: $\mathbf c=U\mathbf x$. Khi đó một câu hỏi tách thành hai. Trước hết giải $L\mathbf c=\mathbf b$, sau đó giải $U\mathbf x=\mathbf c$. Ta viết $c_1$, $c_2$, $c_3$ là ba số của $\mathbf c$ kể từ trên xuống, và với $\mathbf x$ cũng viết như thế.

Cả hai đều dễ, vì một tam giác thì giống cái cầu thang. Hàng đầu của $L\mathbf c=\mathbf b$ chỉ có một ẩn. Hàng thứ hai có hai ẩn, nhưng lúc ấy ta đã biết một. Cứ thế ta đi xuống từng bậc:

$$c_1=7,\qquad c_2=17-2\cdot7=3,\qquad c_3=20-1\cdot7-3\cdot3=4$$

Trong $U\mathbf x=\mathbf c$ thì hàng *cuối cùng* mới là hàng chỉ có một ẩn, nên bây giờ ta đi lên:

$$x_3=\tfrac42=2,\qquad x_2=3-1\cdot2=1,\qquad x_1=7-2\cdot1-1\cdot2=3$$

Ba hộp một người, một hộp dã ngoại, hai hộp đêm dài. Lượt đi xuống chính là việc tay Oliver đã làm với các số trên phiếu trong lúc cậu ngủ. Lượt đi lên là đoạn cuối của phép khử nào cũng có. Vậy công việc chia làm hai phần. Các bước khử của bảng chỉ làm một lần, còn hai lượt xuống và lên thì tờ phiếu nào cũng phải làm.

![Hình 3. Xuống cầu thang L rồi lên cầu thang U. Mỗi bậc dùng những số đã tìm được ở các bậc trước.](figs/03-vi.svg)

| Phiếu | Đơn hàng $\mathbf b$ | Xuống hết cầu thang, $\mathbf c$ | Lên hết cầu thang, số hộp $\mathbf x$ |
|---|---|---|---|
| Thứ nhất | $(7,17,20)$ | $(7,3,4)$ | $(3,1,2)$ |
| Thứ hai | $(3,7,8)$ | $(3,1,2)$ | $(2,0,1)$ |
| Một bà ở bên hồ | $(1,1,1)$ | $(1,-1,3)$ | $(\frac92,-\frac52,\frac32)$ |

Đơn của bà ở bên hồ thì đành chịu. Không ai gửi được nửa hộp, cũng không ai lấy về được hai hộp rưỡi chưa hề giao. Ông Edmund viết cho bà một lá thư rất lễ phép.

## Tốn bao nhiêu công

Với ba loại hộp thì chẳng tiết kiệm được mấy. Nhưng các kỹ sư có những bảng một nghìn hàng, và cùng một cây cầu phải tính với một trăm cách xếp tải khác nhau. Ta thử đếm số phép tính. Mỗi phép cộng, trừ, nhân hay chia đều tính là một.

Khi khử, ta phải làm sạch từng cột trong $n$ cột. Với cột đầu tiên, ta phải sửa gần $n$ hàng, mỗi hàng sửa gần $n$ số, mỗi số tốn một phép nhân và một phép trừ. Nếu cột nào cũng thế thì tốn $2\cdot n\cdot n\cdot n$ phép tính. Nhưng sau mỗi cột, ô vuông các số còn phải sửa lại nhỏ đi. Xếp những ô vuông ấy chồng lên nhau thì được một hình chóp chứ không phải một khối lập phương, mà hình chóp chỉ bằng một phần ba khối lập phương. Vậy tổng cộng chỉ tốn khoảng $\frac23n^3$ phép tính, chưa đến $2n^3$.

Phần của tờ phiếu rẻ hơn nhiều. Một tam giác chỉ có khoảng $\frac12n^2$ số, mỗi số dùng một lần, cho một phép nhân và một phép trừ. Hai tam giác tốn khoảng $2n^2$ phép tính.

| Với $n=1000$ và 100 đơn hàng | Phần của bảng | Phần của phiếu | Tổng, tính bằng triệu phép tính |
|---|---|---|---:|
| Lần nào cũng làm lại từ đầu | 100 lần 667 triệu | 100 lần 2 triệu | khoảng $66\,900$ |
| Giữ lại $L$ và $U$ | một lần 667 triệu | 100 lần 2 triệu | khoảng 870 |

![Hình 4. Số phép tính cho 100 đơn hàng. Thanh dài gấp hơn 70 lần thanh ngắn.](figs/04-vi.svg)

Sao không tìm ma trận nghịch đảo $A^{-1}$, cỗ máy chạy ngược cái bảng, rồi nhân với từng đơn hàng? Cách ấy cũng được. Nhưng nghịch đảo có $n$ cột, và mỗi cột là nghiệm của một hệ phương trình riêng, như ta đã thấy ở 3.3. Vậy là chưa nhận đơn nào đã phải giải thêm $n$ tờ phiếu. Dù bỏ qua mọi phép tính với số 0, tổng cộng vẫn tốn khoảng $2n^3$ phép tính, gấp ba lần việc chỉ tìm $L$ và $U$. Sau đó mỗi đơn hàng vẫn tốn khoảng $2n^2$, đúng bằng khi dùng hai tam giác. Giữ hai tam giác thì rẻ hơn.

## Khi ở góc là số 0

Không phải bảng nào cũng cho ta bắt đầu. Trong bảng

$$\begin{pmatrix}0&1\\1&1\end{pmatrix}$$

ở góc trên bên trái là số 0. Không có bội nào của 0 xóa được số 1 ở bên dưới. Số ở góc mà ta dùng để làm sạch một cột gọi là **phần tử trụ**, và phần tử trụ không được bằng 0. Bảng này không có phân tích $LU$ nào cả. Muốn có thì góc của $U$ phải là 0, và số 1 ở dưới phải là một bội của 0, mà bội nào của 0 cũng là 0.

Sửa thì dễ: viết các hàng theo thứ tự khác. Đường đứng trước trà thì cửa hàng vẫn là cửa hàng ấy. Việc này do món đồ nghề thứ nhất ở 3.4, món cho hai hàng đổi chỗ, đảm nhận. Ta gọi ma trận ấy là $P$:

$$PA=\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}0&1\\1&1\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

Bây giờ phần tử trụ là 1, và ở đây tam giác đã xong luôn. Với bảng lớn hơn, có khi nhiều hàng phải đổi chỗ. Khi ấy $P$ ghi lại mọi lần đổi chỗ, và ta có $PA=LU$. Nhưng các số trên mỗi tờ phiếu cũng phải đổi chỗ theo. Có lần Oliver quên, và đơn của một ông khách đặt 3 trà với 10 đường bị cậu giải nhầm thành 10 trà với 3 đường. Đáp số là 10 hộp loại này và âm 7 hộp loại kia, thế là ông Edmund lại phải viết thêm một lá thư lễ phép.

![Hình 5. Hai hàng đổi chỗ, trong bảng và cả trên tờ phiếu.](figs/05-vi.svg)

Phần tử trụ gần bằng 0 còn tệ hơn, vì máy vẫn chạy và chẳng ai báo lỗi. Máy tính bỏ túi của Oliver chỉ giữ được ba chữ số của mỗi số. Số 9999 máy ghi thành $10\,000$, số 9998 cũng thành $10\,000$, còn 0,9999 thành 1. Cậu thử hai phương trình sau, mà nghiệm đúng rất gần với $x=1$, $y=1$:

$$0{,}0001x+y=1,\qquad x+y=2$$

| | Phần tử trụ 0,0001 | Phần tử trụ 1, sau khi hai hàng đổi chỗ |
|---|---|---|
| Bớt đi | $10\,000$ lần hàng đầu | 0,0001 lần hàng đầu |
| Hàng hai phải là | $-9999y=-9998$ | $0{,}9999y=0{,}9998$ |
| Máy tính chỉ giữ được | $-10\,000y=-10\,000$ | $1y=1$ |
| Máy tính tìm ra | $y=1$, $x=0$ | $y=1$, $x=1$ |

Trong cột giữa, số $10\,000$ lớn đến nỗi số 1 và số 2 của hàng hai rơi mất khỏi màn hình. Mọi điều hàng ấy nói về $x$ cũng mất theo. Vì vậy các chương trình máy tính thường dò cả cột trước rồi chọn số có giá trị tuyệt đối lớn nhất làm phần tử trụ. Khi ấy không bội nào lớn hơn 1. Nếu bảng có nghịch đảo thì trong cột luôn có một số khác 0 để chọn. Giả sử chẳng có số nào thì cột ấy thiếu phần tử trụ, và đến cuối sẽ còn lại một hàng toàn số 0. Ở 3.4 ta đã thấy bảng như thế chẳng có nghịch đảo.

![Hình 6. Cùng một bài toán, cùng một máy tính bỏ túi. Nghiệm đúng ở gần (1, 1). Dùng phần tử trụ quá nhỏ thì máy sai hẳn một đơn vị.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ tờ phiếu đến tấm thẻ và hai cầu thang.](figs/07-vi.svg)

Phần việc dài chỉ làm một lần rồi cất trong hai tam giác. Sau đó mỗi tờ phiếu chỉ cần một lượt đi xuống và một lượt đi lên.

::: {.verse}
**Xuống rồi lên**

| Bậc đầu chỉ một ẩn,
| Tìm ra, bỏ túi ngay.
| Bậc sau có hai ẩn,
| Một đã nằm trong tay.
|
| Xuống đến chân cầu thang
| Thì quay đầu đi lên.
| Bậc cuối chỉ một ẩn,
| Tính ra, mang lên trên.
|
| Mỗi bậc tìm một số,
| Không phải tìm cả ba.
| Lên hết thang thì thấy
| Có người đã pha trà.
:::

Sáu giờ chiều, một trăm tờ phiếu đã xong, Oliver mới dùng hết hai trong mười cây bút chì. Mặt sau tờ cuối cùng còn có mấy dòng chữ của bác đưa thư Thomas, người đã mang cả chồng phiếu lên đồi. Bác hỏi từ làng đến lâu đài có bao nhiêu cách đi, vì bác muốn mỗi ngày đi một cách mới. Trong câu hỏi ấy không có hộp nào, cũng không có giá tiền. Ma trận có đếm được cách đi không?

## Bí mật toán học

> Một ma trận là **tam giác dưới** nếu phía trên đường chéo chính toàn số 0, và là **tam giác trên** nếu phía dưới đường chéo chính toàn số 0.
>
> **Phân tích LU:** nếu khi khử một ma trận vuông $A$ ta không gặp phần tử trụ nào bằng 0 thì $A=LU$. $U$ là phần còn lại sau khi khử. $L$ có đường chéo chính toàn số 1, và ở hàng $i$, cột $j$ bên dưới đường chéo ấy là số lần hàng $j$ mà ta đã bớt đi ở hàng $i$.
>
> **Giải phương trình:** $A\mathbf x=\mathbf b$ trở thành $L\mathbf c=\mathbf b$, giải từ trên xuống, rồi $U\mathbf x=\mathbf c$, giải từ dưới lên. Muốn vậy, trên đường chéo chính của $U$ không được có số 0.
>
> **Công việc:** khoảng $\frac23n^3$ phép tính, một lần, để có $L$ và $U$, rồi khoảng $2n^2$ cho mỗi $\mathbf b$ mới.
>
> **Đổi chỗ các hàng:** ma trận khả nghịch nào cũng có $PA=LU$, trong đó $P$ chỉ xếp lại thứ tự các hàng. Khi ấy ta giải $LU\mathbf x=P\mathbf b$.

Ở đây $\mathbf b$ là đơn hàng, $\mathbf x$ là đáp số, còn $\mathbf c$ là kết quả ở giữa đường. Chữ $n$ là số hàng của ma trận. Mỗi phép cộng, trừ, nhân hay chia hai số tính là một phép tính.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Các bước khử thuộc về $A$ | Bàn tay ngủ gật: hai, một, ba | Làm việc dài chỉ một lần |
| $L$ | Tấm thẻ ghi mọi thứ đã bớt đi | Trả lại, và lặp lại các bước cho đơn hàng mới |
| $U$ | Phần còn lại của bảng | Lượt đi lên |
| $L\mathbf c=\mathbf b$, $U\mathbf x=\mathbf c$ | Xuống thang rồi lên thang | Mỗi lúc chỉ giải một ẩn |
| $\frac23n^3$ và $2n^2$ | Một thanh dài và một trăm lát mỏng | Biết cách nào đỡ tốn công |
| Phần tử trụ và $PA=LU$ | Viết đường trước trà | Tránh góc bằng 0 hoặc gần bằng 0 |

## Thử nghĩ xem

1. Tìm $L$ và $U$ của $\begin{pmatrix}2&3\\4&7\end{pmatrix}$, rồi giải hệ phương trình với $\mathbf b=(3,7)$.
2. Trong ma trận $U$ của chúng ta, số ở góc dưới bên phải là 2. Nếu số ấy bằng 0 thì sao?
3. Ông Edmund đổi một số trong bảng ba loại hộp. Trong một trăm tờ phiếu, những tờ nào phải tính lại? Còn tấm thẻ thì sao?

::: {.answers}
**Đáp án.** 1. Hàng 2 bớt đi 2 lần hàng 1. Vậy $L=\begin{pmatrix}1&0\\2&1\end{pmatrix}$ và $U=\begin{pmatrix}2&3\\0&1\end{pmatrix}$. Đi xuống: $c_1=3$, $c_2=7-6=1$. Đi lên: $x_2=1$, $x_1=\frac{3-3}2=0$. 2. Hàng thứ ba của $U$ sẽ toàn số 0, nên $A$ không có nghịch đảo. Bậc đầu tiên của lượt đi lên đòi $0\cdot x_3=c_3$. Với hầu hết đơn hàng thì không có nghiệm, còn khi $c_3=0$ thì có vô số nghiệm. 3. Phải tính lại tất cả, vì đáp số nào cũng lấy từ bảng ra. $U$ thì thế nào cũng đổi. Nếu số ấy nằm ở cột thứ nhất hoặc cột thứ hai thì tấm thẻ cũng đổi. Nhưng ba số 2, 1 và 3 chỉ lấy từ hai cột ấy. Vậy nếu số bị đổi nằm ở cột cuối thì tấm thẻ giữ nguyên, và mọi lượt đi xuống cũng giữ nguyên.
:::

## Ghi chú lịch sử

**Bốn mươi mốt phương trình trong một tuần.** Myrick Hascall Doolittle làm nghề tính thuê, thời ấy có hẳn một nghề như vậy. Từ năm 1873 đến năm 1911 ông làm việc cho Cục Trắc địa và Bờ biển Hoa Kỳ. Năm 1878 ông cho biết mình đã giải 41 phương trình trong một tuần, bằng giấy và bút chì. Năm 1946, bốn nhà toán học, trong đó có Alan Turing, cần khoảng hai tuần cho 18 phương trình, dù có máy tính cơ đặt trên bàn. Doolittle dùng mỗi bội cho cả một hàng số, nên chỉ phải mở bảng nhân in sẵn một lần cho bội ấy. Những số còn dùng nhiều lần thì ông chép riêng ra một bảng. Tấm thẻ của Alice cũng làm đúng việc đó.

*Nguồn: J. F. Grcar, "How ordinary elimination became Gaussian elimination", arXiv 0907.2397.*
