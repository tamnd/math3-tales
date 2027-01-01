---
title: Kéo một nửa
form: 2
quote: "Ai làm cùng một việc hai lần thì liệu sao cho khỏi phải xin lỗi ở quãng giữa."
by: "Bác gác cổng Xưởng Tối, nói về chuyện mở cửa"
---

Cái dây đai của máy tiện già hơn cả bác thợ tiện, và từ lâu nó đã giành được quyền từ chối.

Đó là một sợi đai da, kéo cho trục máy quay. Việc nhẹ thì nó làm rất tốt. Gặp phép kéo giãn gấp chín, nó rít lên, tuột ra rồi chui xuống gầm bàn thợ nằm, không ai nói gì được nữa. Nhưng tờ đơn đặt hàng vẫn còn đó, và đơn ghi rõ gấp chín:

$$P=\begin{pmatrix}5&4\\4&5\end{pmatrix}$$

Cỗ máy này biến $(1,1)$ thành $(9,9)$ và để yên $(1,-1)$. "Hai lượt," bác thợ tiện nói. "Cùng một phôi, chạy hai lần. Nhưng phôi nào?"

## Không phải bốn rưỡi

Họ cần một cỗ máy mà dùng hai lần thì được $P$. Có thể gọi là nửa cỗ máy. Alice lấy một nửa của mỗi số, tức $2{,}5$ và $2$, rồi thử trên $(1,1)$. Sau lượt thứ nhất được $(4{,}5;\,4{,}5)$, sau lượt thứ hai được $(20{,}25;\,20{,}25)$. Thế là hơn gấp đôi số người ta đặt.

Kéo giãn là nhân. Ai muốn nhân hai lần với cùng một số để được $9$ thì phải lấy $3$. Một nửa của phép kéo gấp chín là phép kéo gấp ba. Với các số, việc ấy gọi là lấy căn bậc hai, và với các cỗ máy cũng vậy: một **căn bậc hai** của $P$ là một cỗ máy $R$ có $R\cdot R=P$.

![Hình 1. Cú đẩy (1, 1) sau hai lượt. Mỗi lượt 4,5 thì vượt quá số 9, mỗi lượt 3 thì vừa đúng.](figs/01-vi.svg)

## Một câu hỏi, hai câu trả lời

Từ đó mỗi người làm một nơi, Alice bên bàn thợ, Oliver dưới sàn. Alice muốn có số $3$ trên đường của $(1,1)$ và số $1$ trên đường của $(1,-1)$, mà tấm biển như thế thì cô biết rồi. Nó nằm trong cái hộp ở truyện trước. Oliver thì thử những số nguyên nhỏ cho đến khi khớp.

$$\text{Alice: }\begin{pmatrix}2&1\\1&2\end{pmatrix}\qquad\text{Oliver: }\begin{pmatrix}1&2\\2&1\end{pmatrix}$$

| Lúc đầu | Alice, 1 lượt | Alice, 2 lượt | Oliver, 1 lượt | Oliver, 2 lượt |
|---|---|---|---|---|
| (1, 0) | (2, 1) | (5, 4) | (1, 2) | (5, 4) |
| (0, 1) | (1, 2) | (4, 5) | (2, 1) | (4, 5) |

Oliver nhìn tờ giấy của mình và hỏi sai ở chỗ nào. Cậu hỏi thân tình như hỏi thăm một người bạn cũ. Bác thợ tiện tính lại lần nữa, rồi nói một câu mà cả tuần nay bác chưa nói với cậu.

"Chẳng sai ở đâu cả, cháu ạ."

![Hình 2. Từ (1, 0) đến (5, 4) trong hai lượt. Hai cỗ máy gặp nhau ở cuối đường, còn nửa đường thì không.](figs/02-vi.svg)

Sao cả hai cùng đúng được? Trên $(1,1)$, hai cỗ máy đều có số $3$. Nhưng trên $(1,-1)$, Alice có số $1$ còn Oliver có số $-1$, vì máy của cậu biến nó thành $(-1,1)$. Qua hai lượt ta được $1\cdot1$ hoặc $(-1)\cdot(-1)$, và hai tích ấy bằng nhau.

Vậy trên mỗi đường trong hai đường, ta được chọn dấu, và như thế có bốn căn bậc hai. Ngoài ra không còn cái nào khác. Một căn $R$ luôn đổi chỗ được với $P$, vì cả $R\,P$ lẫn $P\,R$ đều là dùng $R$ ba lần. Khi ấy, theo truyện trước, $R$ giữ lại các phòng của $P$, mà các phòng ấy là hai đường thẳng. Trên hai đường ấy, $R$ có một số với bình phương $9$ và một số với bình phương $1$.

| Số trên (1, 1) | Số trên (1, −1) | Tấm biển |
|---:|---:|---|
| 3 | 1 | $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ |
| 3 | −1 | $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ |
| −3 | 1 | $\begin{pmatrix}-1&-2\\-2&-1\end{pmatrix}$ |
| −3 | −1 | $\begin{pmatrix}-2&-1\\-1&-2\end{pmatrix}$ |

## Quay ngược lại chính mình

Có bốn phôi mà bác thợ tiện chỉ cần một. "Hãy lấy cái mà bác có thể dừng giữa chừng," giáo sư Abel bảo.

Bác thợ tiện hiểu ngay. Nếu dây đai tuột sau lượt thứ nhất thì việc đang làm dở nằm lại trên máy. Với máy của Alice, cú đẩy $(1,-1)$ lúc ấy vẫn nằm chỗ cũ. Với máy của Oliver, nó chỉ về phía ngược lại, và ai không biết điều đó sẽ đưa nó đâm thẳng vào lưỡi dao.

Nhìn đồng hồ đo thì thấy được điều này. Với cú đẩy $\mathbf v$ và cỗ máy $T$, đồng hồ chỉ $\langle\mathbf v,T\mathbf v\rangle$, tích vô hướng của cú đẩy với câu trả lời của chính nó. Nếu số chỉ âm thì góc giữa hai bên lớn hơn góc vuông. Khi ấy cỗ máy quay cú đẩy ngược lại chính nó.

| Cú đẩy | Số chỉ, Alice | Số chỉ, Oliver |
|---|---:|---:|
| (1, 1) | 6 | 6 |
| (1, 0) | 2 | 1 |
| (1, −1) | 2 | −2 |
| (2, −1) | 6 | −3 |

![Hình 3. Cú đẩy (1, −1) sau lượt thứ nhất. Ở máy của Alice nó đứng yên, ở máy của Oliver nó bị quay ngược lại.](figs/03-vi.svg)

Ở máy của Alice, số chỉ không bao giờ âm, và chẳng cần thử mọi cú đẩy mới biết. Hãy tách một cú đẩy thành hai mảnh trên hai thanh, và gọi bình phương độ dài của hai mảnh là $p$ và $q$. Vì hai thanh vuông góc nên số chỉ là $3p+1q$. Ở máy của Oliver, nó là $3p-1q$. Bình phương độ dài thì không âm. Vậy các số trên các thanh quyết định tất cả: không số nào âm thì số chỉ cũng không bao giờ âm.

Một cỗ máy tự liên hợp có số chỉ không bao giờ âm gọi là **không âm**. Tên ấy không có nghĩa là các số trên tấm biển không âm. Cả bốn số trên tấm biển của Oliver đều dương mà cỗ máy thì không thuộc loại này. Còn $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ lại thuộc loại này, vì trên hai thanh ấy nó có hai số $1$ và $3$. Số $0$ cũng được phép. Một cỗ máy ép mọi thứ bẹp xuống một đường thẳng thì không quay cú đẩy nào ngược lại chính nó.

::: {.verse}
**Lời dây đai**

| Da đã ngoài năm chục,
| Sức có được bao nhiêu.
| Bắt kéo ngay gấp chín
| Thì tôi trượt, tôi kêu.
|
| Cứ ba rồi lại ba,
| Hai lượt là ra chín.
| Bốn rưỡi, hai lần liền,
| Quá hai mươi, xin nhịn!
|
| Nửa đường chớ quay ngược
| Rồi lượt sau quay về.
| Vẫn đến đúng nơi ấy,
| Nhưng kiểu ấy tôi chê.
:::

## Chỉ có một

Trong bốn căn bậc hai của $P$, đúng một cái không âm, là cái của Alice, vì chỉ nó không có số âm nào trên các thanh. $P$ chỉ có một căn như vậy, và đó không phải chuyện ngẫu nhiên.

Nhưng có phải lúc nào cũng thế không? Oliver vừa nếm mùi được đúng nên đi tìm một cỗ máy có nhiều căn hơn, và tìm ra cỗ máy chẳng làm gì cả. Gương nào cũng là một căn bậc hai của nó, vì soi gương hai lần thì lại như cũ. Ví dụ

$$\begin{pmatrix}\tfrac35&\tfrac45\\\tfrac45&-\tfrac35\end{pmatrix}\begin{pmatrix}\tfrac35&\tfrac45\\\tfrac45&-\tfrac35\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}.$$

Mà dọc theo đường nào qua tâm cũng đặt được một tấm gương, nên cỗ máy chẳng làm gì có vô hạn căn bậc hai.

![Hình 4. Ba trong số các tấm gương. Ở lượt thứ hai, gương nào cũng đưa chấm về chỗ cũ.](figs/04-vi.svg)

Nhưng gương thì quay cú đẩy vuông góc với nó ngược lại chính mình, với số $-1$. Vậy không tấm gương nào là máy không âm. Một căn bậc hai không âm phải trông thế nào? Trên một bộ gá tốt, nó chỉ có những số không âm, và bình phương của chúng phải là $1$. Vậy tất cả đều là $1$, và chính nó cũng chẳng làm gì. Ở đây cũng chỉ có một căn bậc hai không âm.

Với mỗi cỗ máy không âm $T$, mọi việc cũng diễn ra như thế. Trên mỗi thanh của mình, một căn bậc hai không âm có một số từ $0$ trở lên, và bình phương của số ấy là số của $T$ ở đó. Mỗi số từ $0$ trở lên chỉ có đúng một căn từ $0$ trở lên. Vậy căn bậc hai của $T$ không còn gì để chọn: trong phòng của $T$ dành cho số $9$ nó nhân với $3$, trong phòng dành cho số $4$ nó nhân với $2$, trong phòng dành cho số $0$ nó nhân với $0$. Căn duy nhất ấy viết là $\sqrt T$.

## Bốn hạt đồng

Người khách đặt cỗ máy $P$ đích thân đến xưởng. Ông làm những quả cầu tuyết, và muốn trong cầu có những đám mây nằm xiên. Bác thợ tiện rắc bốn hạt đồng lên bàn, ở $(1,1)$, $(1,-1)$, $(-1,1)$ và $(-1,-1)$. Ở đây trung bình của bình phương số thứ nhất là $1$, của số thứ hai cũng là $1$, còn trung bình của tích hai số là $0$. Đó là một đám mây không có hướng.

Rồi bác cho chúng đi qua phôi của Alice, chỉ một lượt. Chúng ra ở $(3,3)$, $(1,-1)$, $(-1,1)$ và $(-3,-3)$. Bây giờ trung bình của các bình phương là $\frac{9+1+1+9}4=5$ ở cả hai số, còn trung bình của các tích là $\frac{9-1-1+9}4=4$. Đó chính là hai số $5$ và $4$ của $P$. Vậy ai đặt một đám mây có các trung bình như thế thì chỉ cần một lượt qua căn bậc hai.

![Hình 5. Bốn hạt và một đám mây những hạt như vậy, trước và sau một lượt qua căn bậc hai của P.](figs/05-vi.svg)

"Thế còn máy của cháu?" Oliver hỏi. Máy của cậu cũng cho ra đám mây ấy, chỉ có hai hạt đổi chỗ cho nhau. Ông khách không phàn nàn gì.

## Con đường đã đi

![Hình 6. Cách tìm căn bậc hai.](figs/06-vi.svg)

Dây đai đã nằm lại đúng chỗ, kéo máy chạy mà không rít. Buổi chiều có một thùng hàng chở đến, người gửi đề là "Hành lang những cánh cổng". Cái phôi bên trong không có dấu. Bác thợ tiện cho một cú đẩy qua cỗ máy, cho câu trả lời đi tiếp ngay qua máy bạn, rồi đọc tấm biển: $5$ và $4$, $4$ và $5$. Lại là $P$! Nhưng bản thân cỗ máy thì khác hẳn, dấu trừ nằm ở những chỗ không ai muốn, và không giữ lại một đường thực nào. Làm sao một phép kéo giãn ngay ngắn như thế lại chui được vào một cỗ máy lộn xộn đến vậy?

## Bí mật toán học

> **Toán tử không âm:** một toán tử $T$ trên không gian tích vô hướng hữu hạn chiều gọi là không âm nếu $T^{*}=T$ và $\langle\mathbf v,T\mathbf v\rangle\ge0$ với mọi vector $\mathbf v$. Nó gọi là xác định dương nếu hơn nữa $\langle\mathbf v,T\mathbf v\rangle>0$ với mọi $\mathbf v\ne\mathbf 0$.
>
> **Bốn cách nói:** với $T$ tự liên hợp, các điều sau tương đương: $T$ không âm; mọi trị riêng của $T$ đều từ $0$ trở lên; $T$ có một căn bậc hai không âm; $T=R^{*}R$ với một toán tử $R$ nào đó.
>
> **Đúng một:** một toán tử không âm có đúng một căn bậc hai không âm $\sqrt T$. Nếu $T=\lambda_1P_1+\dots+\lambda_mP_m$ là phân tích phổ thì $\sqrt T=\sqrt{\lambda_1}\,P_1+\dots+\sqrt{\lambda_m}\,P_m$.
>
> **Các đám mây:** nếu một đám điểm có trung bình $0$ và các trung bình của tích là $I$ thì sau khi qua $R$, các trung bình của tích là $RR^{*}$. Với $R=\sqrt T$, đó là $T$.

Cách đọc các ký hiệu: các $P_k$ là những phép chiếu trực giao lên các không gian riêng, như trong truyện về cái phôi cứ đảo. $R^{*}R$ không âm với mọi $R$, vì $\langle\mathbf v,R^{*}R\mathbf v\rangle=\langle R\mathbf v,R\mathbf v\rangle=\|R\mathbf v\|^2$ là một bình phương độ dài. Trên trường số thực, phải đòi hỏi thêm $T^{*}=T$. Phép quay góc vuông có số chỉ $0$ ở mọi cú đẩy thực, thế mà không phải là toán tử không âm. Trên trường số phức, điều kiện ấy tự suy ra từ các số chỉ: ở cú đẩy $(1,-i)$, phép quay góc vuông cho số chỉ $2i$, không phải số thực. Trong A1, ma trận loại này gọi là nửa xác định dương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một nửa của kéo gấp 9 là kéo gấp 3 | Lấy 4,5 thì đi quá đích xa | Nhân hai lần thì phải lấy căn |
| Bốn căn, mỗi đường một dấu | Hai tờ giấy cùng đến (5, 4) | Tìm cho đủ mọi căn |
| Không âm | Không cú đẩy nào bị quay ngược lại chính nó | Chọn ra một căn |
| Chỉ có một căn không âm | Gương không phải là căn không âm | Được phép viết $\sqrt T$ |
| Máy rồi đến máy bạn | Bình phương độ dài không bao giờ âm | Từ máy nào cũng làm ra máy không âm |

## Thử nghĩ xem

1. Hãy tìm căn bậc hai không âm của $\begin{pmatrix}10&6\\6&10\end{pmatrix}$ và cho biết cỗ máy này có bao nhiêu căn bậc hai tự liên hợp.
2. Vì sao $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ không có căn bậc hai nào tự liên hợp?
3. Cho $R=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Hãy tính $R^{T}R$ rồi tìm số chỉ của nó ở cú đẩy $(1,-1)$ bằng hai cách.

::: {.answers}
**Lời giải.** 1. Các số là $16$ trên $(1,1)$ và $4$ trên $(1,-1)$. Căn bậc hai có $4$ và $2$ ở đó, tức là $\begin{pmatrix}3&1\\1&3\end{pmatrix}$. Chọn hai dấu thì được bốn căn bậc hai tự liên hợp. 2. Máy tự liên hợp chỉ có số thực trên các thanh của nó, mà bình phương của số thực thì không âm. Nhưng cỗ máy này lại có số $-1$. 3. $R^{T}R=\begin{pmatrix}1&1\\1&2\end{pmatrix}$. Nó biến $(1,-1)$ thành $(0,-1)$, và tích vô hướng là $1$. Cách kia: $R$ cũng biến $(1,-1)$ thành $(0,-1)$, và bình phương độ dài của câu trả lời ấy là $1$.
:::

## Ghi chú lịch sử

**Mỗi tuần một bài.** Năm 1882, khi đang là giáo sư ở Baltimore, James Joseph Sylvester công bố một công thức cho lũy thừa và căn của ma trận. Chính ông đặt cho các trị riêng cái tên "nghiệm ẩn", vì chúng nằm trong ma trận "như hơi nước ẩn trong nước, hay khói ẩn trong lá thuốc". Hồi ấy ông phải dạy theo một cuốn sách mới của Netto. Được khoảng ba buổi thì ông lại nghĩ về ma trận, và bảo rằng mỗi tuần thế nào cũng phải dành một bài cho chúng. "Hai tuần trôi qua," một người nghe giảng kể lại, "Netto bị quên hẳn và không bao giờ được nhắc đến nữa." Muốn tìm căn của một ma trận thì phải biết các nghiệm ẩn ấy.

*Nguồn: N. J. Higham, "Cayley, Sylvester, and Early Matrix Theory", MIMS EPrint 2007.119, Đại học Manchester, trong đó có lời kể của E. W. Davis, trích theo K. H. Parshall.*
