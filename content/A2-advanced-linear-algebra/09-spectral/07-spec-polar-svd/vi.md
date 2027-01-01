---
title: Thùng hàng từ hành lang những cánh cổng
form: 2
quote: "Người ta bảo tôi đóng vào đây là đóng suốt đời. Ai ngờ cả đời chỉ có từ thứ Ba đến thứ Năm."
by: "Cái đinh thứ hai mươi sáu, kể về sự nghiệp của mình"
---

Dưới cái phôi còn một lớp nắp nữa, đóng bằng hai mươi sáu cái đinh.

Bác thợ tiện đi lấy kìm, ngồi xuống bên thùng và bắt đầu nhổ. "Một," bác nói, rồi thả cái đinh vào chiếc mũ. Bên dưới có vật gì nặng lắm. Trong lúc chờ bác nhổ xong, hai đứa trẻ được nghịch cái phôi.

$$T=\begin{pmatrix}-1&-2\\2&1\end{pmatrix}$$

Phôi này không có dấu phấn. Chạy máy trước rồi đến máy bạn thì được $\begin{pmatrix}5&4\\4&5\end{pmatrix}$, còn theo thứ tự kia thì được $\begin{pmatrix}5&-4\\-4&5\end{pmatrix}$. Hai bên khác nhau, nên cỗ máy không chuẩn tắc và không thể có bộ gá tốt. Nó cũng chẳng giữ nguyên đường thực nào. Muốn thế, cú đẩy $(x,y)$ phải có $x^2+xy+y^2=0$, mà chỉ vector $0$ làm được.

Oliver khép lại hồ sơ. "Thế thì trong nó chẳng có góc vuông nào hết," cậu nói, rồi lấy cỗ máy chặn cửa cho khỏi sập.

## Đi tìm một chữ thập

Cậu còn chứng minh được hẳn hoi. Cậu gõ dọc theo hai thanh vuông góc $(1,0)$ và $(0,1)$, được hai câu trả lời $(-1,2)$ và $(-2,1)$. Tích vô hướng của chúng là $2+2=4$ chứ không phải $0$, nên chữ thập đi ra bị méo. Cậu xoay hai thanh đi một chút thì còn tệ hơn.

Alice ngồi ở bậc cửa, xoay chúng thêm chút nữa.

| Chữ thập đi vào | Chữ thập đi ra | Tích vô hướng |
|---|---|---:|
| (1, 0) và (0, 1) | (−1, 2) và (−2, 1) | 4 |
| (2, 1) và (−1, 2) | (−4, 5) và (−3, 0) | 12 |
| (1, 2) và (−2, 1) | (−5, 4) và (0, −3) | −12 |

Lúc trước $12$, lúc sau $-12$. Nếu xoay hai thanh thật chậm từ vị trí trước đến vị trí sau thì tích vô hướng không nhảy cóc, nên giữa đường thế nào cũng có lúc bằng $0$. Ở chính giữa là $(1,1)$ và $(-1,1)$. Câu trả lời của chúng là $(-3,3)$ và $(-1,-1)$, mà $3-3=0$. Góc vuông đi vào, góc vuông đi ra.

![Hình 1. Ba chữ thập đi vào, bên dưới là những gì đi ra. Ở cột giữa, góc vuông vẫn còn.](figs/01-vi.svg)

Phôi nào có hai mặt số cũng thế, không phải riêng cái này gặp may. Hãy xoay chữ thập đi một góc vuông. Ta lại được chính chữ thập ấy, chỉ có một cánh quay sang phía ngược lại, vì thế tích vô hướng đổi dấu. Mà đã đổi dấu, lại không nhảy cóc, thì phải đi qua số $0$.

Có nhiều mặt số hơn thì không thể cứ xoay rồi chờ như vậy, nhưng có một cách khác, lại cho biết ngay phải tìm ở đâu. Với hai cú đẩy $\mathbf u$ và $\mathbf v$, máy bạn cho phép ta chuyển cỗ máy sang phía bên kia:

$$\langle T\mathbf u,T\mathbf v\rangle=\langle\mathbf u,T^{*}T\,\mathbf v\rangle$$

Mà $T^{*}T$ là một cỗ máy không âm, dù $T$ có ra sao đi nữa. Nó có một bộ gá tốt. Nếu $\mathbf u$ và $\mathbf v$ là hai thanh của bộ gá ấy thì $T^{*}T\,\mathbf v$ nằm trên đường của $\mathbf v$, và vế phải bằng $0$. Ở đây, đó là hai thanh $(1,1)$ và $(1,-1)$ đã nằm trên bàn thợ suốt cả tuần.

## Cùng độ dài với hôm qua

Cái phôi hôm qua cũng còn nằm đó. Nó là căn bậc hai không âm của tấm biển thứ nhất ở trên, tức là $P=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, nên $P\cdot P=T^{*}T$. Alice cho cả hai máy nhận cùng những cú đẩy.

| Cú đẩy | Câu trả lời của $P$ | Câu trả lời của $T$ | Bình phương độ dài, $P$ | Bình phương độ dài, $T$ |
|---|---|---|---:|---:|
| (1, 0) | (2, 1) | (−1, 2) | 5 | 5 |
| (0, 1) | (1, 2) | (−2, 1) | 5 | 5 |
| (1, 1) | (3, 3) | (−3, 3) | 18 | 18 |
| (1, −1) | (1, −1) | (1, 1) | 2 | 2 |
| (2, −1) | (3, 0) | (0, 3) | 9 | 9 |

Dòng nào hai độ dài cũng bằng nhau, và với mọi cú đẩy đều như thế:

$$\|T\mathbf v\|^2=\langle\mathbf v,T^{*}T\mathbf v\rangle=\langle\mathbf v,P\,P\,\mathbf v\rangle=\|P\mathbf v\|^2$$

Muốn đi từ câu trả lời của $P$ đến câu trả lời của $T$ thì không phải kéo gì nữa. Nhưng có một cỗ máy nào làm được việc ấy cho mọi cú đẩy không? Alice nhìn vào hai thanh. Trên $(1,1)$, hai câu trả lời là $(3,3)$ và $(-3,3)$. Trên $(1,-1)$, đó là $(1,-1)$ và $(1,1)$. Cô cần một cỗ máy $U$ có

$$U\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}-1\\1\end{pmatrix},\qquad U\begin{pmatrix}1\\-1\end{pmatrix}=\begin{pmatrix}1\\1\end{pmatrix}.$$

Cỗ máy ấy có thật, là phép quay góc vuông sang trái. Trên hai thanh, $T$ làm đúng như $P$ trước, $U$ sau. Cú đẩy nào cũng là tổng của một mảnh dọc theo thanh này và một mảnh dọc theo thanh kia, mà máy thì biến tổng thành tổng. Thế nên với cú đẩy nào cũng vậy:

$$\begin{pmatrix}-1&-2\\2&1\end{pmatrix}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

![Hình 2. Câu trả lời của P (xanh) và của T (cam) cho ba cú đẩy. Mỗi cặp nằm trên một đường tròn, cách nhau một góc vuông.](figs/02-vi.svg)

Thì ra cái phôi là phép kéo giãn hôm qua, kéo xong thì có ai đó quay đi. Dấu trừ nằm sai chỗ là do phép quay mà ra.

Với cỗ máy $T$ nào cũng làm được như vậy. Lấy các thanh $\mathbf q_1,\mathbf q_2,\dots$ dài $1$ mà trên đó $P$ có các số $s_1,s_2,\dots$. Ta đã thấy các câu trả lời $T\mathbf q_k$ vuông góc với nhau, và $T\mathbf q_k$ dài $s_k$, đúng bằng $P\mathbf q_k$. Hãy chia mỗi câu trả lời cho con số của nó. Ta được bộ thanh thứ hai, cũng dài $1$ và vuông góc với nhau, và $U$ là cỗ máy đưa bộ thứ nhất đến bộ thứ hai. Nếu có $s_k$ bằng $0$ thì câu trả lời cũng bằng $0$, khi ấy ta lấy một thanh bất kỳ vuông góc với các thanh kia. Theo Pythagoras, $U$ giữ nguyên mọi độ dài, và $T$ là $P$ trước, $U$ sau.

Với số thực, $U$ không nhất thiết là phép quay. Nó cũng có thể là gương: phép kéo giãn của $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ chẳng làm gì cả, và đứng sau nó là chính tấm gương ấy. Giáo sư Abel so sánh chuyện này với các số biết quay, vì số nào cũng gồm một độ lớn rồi đến một góc. Ông gọi đây là **phân tích cực**, $T=U\,P$.

![Hình 3. Một cái đĩa tròn đi qua phép kéo giãn rồi qua phép quay. Hai thanh lúc nào cũng vuông góc.](figs/03-vi.svg)

## Ai đi trước

::: {.verse}
**Kéo và Quay**

| Kéo rằng: "Việc nặng phần tôi,
| Đến anh thì việc xong rồi còn chi."
| Quay rằng: "Tôi chẳng kéo gì,
| Nhưng tôi chỉ lối anh đi đúng đường."
|
| Hôm sau đổi chỗ, lạ thường,
| Mũi tên nào cũng lạc phương mất rồi.
| Giày ngoài, tất ở trong thôi,
| Tất chưa đi, chớ vội ngồi buộc dây.
:::

Nếu quay trước rồi mới cho qua phép kéo giãn hôm qua thì được $\begin{pmatrix}1&-2\\2&-1\end{pmatrix}$, một cỗ máy khác. Ai muốn quay trước thì phải dùng một phép kéo giãn khác, là $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$. Đó là căn bậc hai không âm của $\begin{pmatrix}5&-4\\-4&5\end{pmatrix}$, tức là của kết quả theo thứ tự kia. Như thế, mỗi cái phôi có một phép kéo giãn cho phía trước và một phép cho phía sau. Hai phép ấy trùng nhau khi hai thứ tự cho cùng kết quả, mà đó chính là nghĩa của dấu phấn. Với máy có dấu, kéo và quay đổi chỗ cho nhau được.

![Hình 4. Cái đĩa sẽ ra sao nếu hai bên đổi chỗ. Không có dấu phấn thì thứ tự là quan trọng.](figs/04-vi.svg)

Ở đây có được chọn lựa gì không? Với phép kéo giãn thì không. Nếu $T=U\,P$ thì $T^{*}T=P\,U^{*}U\,P=P\,P$, nên $P$ là một căn bậc hai không âm, mà căn như thế chỉ có một. Còn phép quay thì đọc được từ $P\mathbf v$ và $T\mathbf v$, miễn là $P$ không ép bẹp thứ gì. Hãy lấy cỗ máy dẹt $\begin{pmatrix}1&0\\0&0\end{pmatrix}$. Phép kéo giãn của nó là chính nó, và không có gì ra khỏi mặt số thứ nhất. Đứng sau nó, ta đặt cỗ máy chẳng làm gì, hay đặt tấm gương lật ngược mặt số thứ hai, thì cũng không ai thấy khác nhau.

## Chỉ lấy trung bình

Bác thợ tiện đặt kìm xuống. Từ vụ dây đai bác đã ngán căn bậc hai lắm rồi, nên bác hỏi có cách nào tìm ra phép quay mà không phải khai căn không.

Có chứ. Hãy viết nghịch đảo của $T$ rồi đổi hàng thành cột. Tạm gọi đó là nghịch đảo lật (tức là chuyển vị của nghịch đảo). Sau đó lấy trung bình của nó với $T$, từng số một:

$$\frac12\left[\begin{pmatrix}-1&-2\\2&1\end{pmatrix}+\begin{pmatrix}\tfrac13&-\tfrac23\\\tfrac23&-\tfrac13\end{pmatrix}\right]=\begin{pmatrix}-\tfrac13&-\tfrac43\\\tfrac43&\tfrac13\end{pmatrix}$$

Làm lại như thế với kết quả, và cứ thế tiếp tục. Vì sao cách này tìm ra phép quay? Nghịch đảo của $U\,P$ quay ngược về trước, rồi kéo giãn $\frac1s$ lần ở chỗ $P$ kéo giãn $s$ lần. Đổi hàng thành cột thì thứ tự đảo lại, và phép quay lại đi theo chiều cũ. Cho nên nghịch đảo lật vẫn có chính $U$ ấy, đứng sau một phép kéo giãn trên cùng những thanh ấy, chỉ khác là $\frac1s$ lần thay cho $s$ lần. Lấy trung bình thì $U$ vẫn còn nguyên, còn số kéo giãn là $\frac12\left(s+\frac1s\right)$. Số $3$ thành $\frac12\left(3+\frac13\right)=\frac53$, số $1$ giữ nguyên.

Một số kéo giãn nhỏ thì lúc đầu nhảy vọt lên: $0{,}2$ thành $2{,}6$. Nhưng từ bước thứ nhất trở đi, không số nào dưới $1$ nữa. Khi $s$ lớn hơn $1$ thì $\frac1s$ nhỏ hơn $1$, nên trung bình cách $1$ chưa đến một nửa khoảng cách của $s$.

| Bước | Kéo giãn trên (1, 1) | Kéo giãn trên (1, −1) |
|---:|---:|---:|
| 0 | 3 | 1 |
| 1 | 1,66667 | 1 |
| 2 | 1,13333 | 1 |
| 3 | 1,00784 | 1 |
| 4 | 1,00003 | 1 |

Sau bốn bước, số kéo giãn chỉ còn lệch khỏi $1$ có $0{,}00003$, và thứ còn lại gần như đúng là phép quay. Máy dẹt thì không có nghịch đảo, nên với nó cách này chưa bắt đầu đã phải dừng.

![Hình 5. Số kéo giãn trên (1, 1) màu xanh, nghịch đảo của nó màu cam. Trung bình của hai số là số kéo giãn ở hàng dưới.](figs/05-vi.svg)

## Cái đinh thứ hai mươi sáu

Nắp bật ra. Trong rơm có ba cỗ máy nhỏ bằng đồng, có bánh xe, và vết xước nào trên đó Alice cũng nhận ra. Chúng là máy của cô. Ở Chương 13 của A1, cô đã đóng chúng trong cái nhà kho ngoài vườn, và ba máy ấy làm thay việc của một nghìn cỗ máy: một máy để quay, một máy chỉ biết kéo giãn dọc theo các mặt số, và một máy nữa cũng để quay. Trên cùng có một mẩu giấy. *Không dùng nữa. Chúng tôi quên mất thứ tự rồi.*

Thứ tự thì đang ở trên bàn thợ. Phép kéo giãn $P$ kéo dọc theo những thanh nằm xiên, mà cỗ máy bằng đồng chỉ kéo được dọc theo mặt số. Cho nên trước hết phải quay chữ thập $(1,1)$ và $(1,-1)$ về đúng các mặt số, rồi kéo gấp $3$ và gấp $1$, rồi quay đến chỗ nó đi ra. Quay, kéo, quay. Hồi ở trong vườn, cô chỉ biết điều ấy đúng với số thực. Giờ thì cô biết vì sao, và lý do ấy đúng cả với số phức.

Gộp cả ba lại thì chẳng cần đến mặt số nào. Một chữ thập đi vào, một chữ thập khác đi ra:

| Cánh | đi vào dọc theo | đi ra dọc theo | gấp |
|---|---|---|---:|
| 1 | (1, 1) | (−1, 1) | 3 |
| 2 | (1, −1) | (1, 1) | 1 |

Hai số $3$ và $1$ là các **giá trị kỳ dị** của cái phôi, tức là các số của phép kéo giãn $P$. Cú đẩy nào cũng gồm một phần của cánh thứ nhất và một phần của cánh thứ hai. Chẳng hạn $(2,0)$ là $(1,1)+(1,-1)$, nên câu trả lời là $(-3,3)+(1,1)=(-2,4)$, đúng như tấm biển nói.

![Hình 6. Hai chữ thập của cái phôi. Nhìn vào đó, ta biết cánh nào đi đâu và dài ra bao nhiêu.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Những gì nói được về mọi cỗ máy.](figs/07-vi.svg)

Thế là bác thợ tiện đã có câu trả lời cho câu hỏi từ đầu tuần. Với những cỗ máy nào thì chọn được các trục vuông góc? Nếu phía trước và phía sau phải dùng chung một bộ thanh thì chỉ những máy có dấu. Nếu được dùng hai bộ gá, một trước một sau, thì máy nào cũng được. Bác nhấc cái phôi khỏi chỗ chặn cửa, chọn một trong hai mươi sáu cái đinh trong mũ, và treo cây ê ke thứ hai bên cạnh cây thứ nhất.

Bác cho hai đứa trẻ hai cái thanh, lấy dây buộc vuông góc với nhau. Nếu dùng tay xoay chúng thật chậm thì bốn số trên một tấm biển sẽ thay đổi ra sao?

## Bí mật toán học

> **Phân tích cực:** cho $T$ là một toán tử trên không gian tích vô hướng hữu hạn chiều, trên trường số thực hoặc số phức. Khi đó $T=U\,P$, với $P$ không âm và $U$ unita (trên trường số thực: trực giao).
>
> **Tính duy nhất:** luôn có $P=\sqrt{T^{*}T}$. Nếu $T$ khả nghịch thì $U=T\,P^{-1}$ cũng duy nhất. Nếu không, ta được chọn $U$ trên các vector vuông góc với ảnh của $P$, miễn là $U$ vẫn unita.
>
> **Phân tích giá trị kỳ dị:** có các cơ sở trực chuẩn $\mathbf e_1,\dots,\mathbf e_n$ và $\mathbf f_1,\dots,\mathbf f_n$ cùng các số $\sigma_1\ge\dots\ge\sigma_n\ge0$ sao cho
> $$T\mathbf v=\sigma_1\langle\mathbf e_1,\mathbf v\rangle\,\mathbf f_1+\dots+\sigma_n\langle\mathbf e_n,\mathbf v\rangle\,\mathbf f_n.$$
> Các $\sigma_k$ là những trị riêng của $\sqrt{T^{*}T}$.
>
> **Chuẩn tắc:** với một phân tích cực $T=U\,P$, toán tử $T$ chuẩn tắc khi và chỉ khi $U\,P=P\,U$.
>
> **Cách lấy trung bình:** với $T$ khả nghịch, bắt đầu từ $X_0=T$ và đặt $X_{k+1}=\frac12\left(X_k+(X_k^{-1})^{*}\right)$. Khi đó $X_k$ dần đến $U$.

Cách đọc các ký hiệu: $\sqrt{T^{*}T}$ là căn bậc hai không âm duy nhất trong truyện về sợi dây đai. Các $\mathbf e_k$ là những vector riêng trực chuẩn của $P$, và $\mathbf f_k=U\mathbf e_k$. Các $\sigma_k$ là giá trị kỳ dị. Trong cách lấy trung bình, mỗi giá trị kỳ dị theo quy tắc biến $s$ thành $\frac12\left(s+\frac1s\right)$, và với mọi $s>0$ thì dãy số này dần đến $1$. Càng về cuối, cứ sau mỗi bước số chữ số đúng lại tăng lên khoảng gấp đôi. Cách này dùng được cả với những tấm biển có các số kéo giãn rất chênh lệch. Cẩm nang nói rõ điều đó, kèm một thay đổi nhỏ để đỡ tốn bước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Có một chữ thập vẫn là chữ thập | 12, rồi 0, rồi −12 | Tìm góc vuông trong máy bất kỳ |
| Độ dài bằng nhau | Xanh và cam nằm trên một đường tròn | Thấy rằng không còn phải kéo gì nữa |
| Kéo trước, quay sau | Chiếc tất và chiếc giày | Hiểu một cỗ máy không có dấu |
| Trung bình với nghịch đảo lật | 3; 1,67; 1,13; 1,01 | Tìm phép quay mà không khai căn |
| Chữ thập này vào, chữ thập kia ra | Hai cây ê ke trên tường | Tháo rời bất kỳ cỗ máy nào |

## Thử nghĩ xem

1. Hãy tách $\begin{pmatrix}0&-2\\1&0\end{pmatrix}$ thành một phép kéo giãn và một phép quay.
2. Cũng làm như thế với $\begin{pmatrix}-2&0\\0&3i\end{pmatrix}$. Hai phần có đổi chỗ cho nhau được không?
3. Hãy làm hai bước với quy tắc $\frac12\left(s+\frac1s\right)$, một lần từ $s=2$, một lần từ $s=\frac12$. Bạn nhận thấy điều gì?

::: {.answers}
**Lời giải.** 1. Cỗ máy rồi đến máy bạn cho $\begin{pmatrix}1&0\\0&4\end{pmatrix}$, nên phép kéo giãn là $\begin{pmatrix}1&0\\0&2\end{pmatrix}$. Phép quay đứng sau là phép quay góc vuông $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. 2. Phép kéo giãn là $\begin{pmatrix}2&0\\0&3\end{pmatrix}$, phần kia là $\begin{pmatrix}-1&0\\0&i\end{pmatrix}$, giữ nguyên mọi độ dài. Cả hai đều là ma trận đường chéo nên đổi chỗ được, và cỗ máy chuẩn tắc. 3. Cả hai lần đều đến $\frac54$, rồi đến $\frac{41}{40}$. Kéo gấp $2$ và kéo gấp $\frac12$ có cùng trung bình với nghịch đảo của mình. Vì thế từ sau bước thứ nhất, không số kéo giãn nào nhỏ hơn $1$.
:::

## Ghi chú lịch sử

**Cái giường của Procrustes.** Trong một truyện cổ Hy Lạp, tên cướp Procrustes trói nạn nhân vào một cái giường sắt. Ai ngắn hơn giường thì bị kéo cho dài ra, ai dài hơn thì bị chặt bớt. Có một bài toán về ma trận mang tên hắn. Cho hai bảng số, hãy tìm cỗ máy không hề kéo giãn mà đưa bảng này đến gần bảng kia nhất. Lời giải là phần $U$ trong phân tích cực của một tích hai bảng ấy. Các nhà hóa học cũng dùng phần $U$ này để nắn những vector xiên cho thành vuông góc. Trong các ma trận có những cột trực chuẩn, không ma trận nào gần ma trận ban đầu hơn nó.

*Nguồn: Nicholas J. Higham, "What Is the Polar Decomposition?", nhigham.com, ngày 28 tháng 7 năm 2020.*
