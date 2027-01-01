---
title: Cắt nhầm chỗ
form: 2
quote: "Kéo này để cắt giấy. Xin đừng cắt cửa, cắt tay áo, hay cắt ma trận nào có một số 1 và một số 2."
by: "Nhãn buộc trên một cây kéo"
---

Không biết ai đã cho Oliver mượn cây kéo tốt. Mới mười giờ sáng mà cậu đã cắt xong một tấm thẻ treo cửa, một cái cổ áo giấy cho Euclid và cả ma trận của một cỗ máy. Riêng nhát cuối thì cắt rất trúng.

$$\begin{pmatrix}2&1\\0&2\end{pmatrix}=\begin{pmatrix}2&0\\0&2\end{pmatrix}+\begin{pmatrix}0&1\\0&0\end{pmatrix}$$

Ma trận $B$ này không đạt phép thử ở mục 5.6, vì trong công thức, nhân tử $x-2$ đứng hai lần. Hỏng là tại một con số 1. Giờ con số 1 đã nằm riêng trên một mảnh giấy. Mảnh kia là $2I$, tức là nhân đôi, và chẳng có gì dễ dùng hơn thế.

![Hình 1. Oliver và cây kéo tốt. Ma trận rời ra thành một phép nhân đôi và một phần chỉ có một số 1.](figs/01-vi.svg)

## Mười nhịp cho bác thợ lò

Bác thợ lò đang cần biết máy chạy mười nhịp thì ra sao, nên hỏi cắt thế có được việc gì không. Alice gọi mảnh bên phải là $N$. Mảnh này chuyển số thứ hai sang chỗ thứ nhất, rồi để lại số 0 ở chỗ thứ hai. Làm hai lần thì chẳng còn gì: $(a,b)$ thành $(b,0)$, rồi thành $(0,0)$. Vậy $N^2=0$.

Giờ $B^{10}=(2I+N)^{10}$ là tích của mười dấu ngoặc. Ở mỗi dấu ngoặc ta chọn $2I$ hoặc chọn $N$. Chọn $N$ từ hai lần trở lên thì tích bằng 0. Vậy chỉ còn tích không có $N$ nào, bằng $2^{10}I$, và mười tích có đúng một $N$, mỗi tích bằng $2^9N$:

$$B^{10}=1024\,I+10\cdot512\,N=\begin{pmatrix}1024&5120\\0&1024\end{pmatrix}$$

| Số nhịp | Trên đường chéo chính | Ở góc trên bên phải |
| --- | --- | --- |
| 1 | $2$ | $1$ |
| 2 | $4$ | $2\cdot2=4$ |
| 3 | $8$ | $3\cdot4=12$ |
| 10 | $1024$ | $10\cdot512=5120$ |

Bác thợ lò hài lòng, cầm luôn tờ giấy đi. Toán tử như $N$, có một lũy thừa nào đó bằng 0, gọi là **lũy linh**. Cho cú đẩy nào vào cũng thế, sau vài nhịp là tắt.

## Lại đường cắt ấy

Trên bàn còn một ma trận nữa, mà kéo thì vẫn trong tay Oliver.

$$C=\begin{pmatrix}1&1\\0&2\end{pmatrix}=\begin{pmatrix}1&0\\0&2\end{pmatrix}+\begin{pmatrix}0&1\\0&0\end{pmatrix}=D+N$$

Bên trái là đường chéo chính, bên phải là số 1. Cậu tính hai nhịp theo quy tắc vừa dùng được: $D^2$, cộng hai lần $DN$, còn $N^2=0$. Kết quả là $\begin{pmatrix}1&2\\0&4\end{pmatrix}$. Nhưng bác thợ lò bấm nút hai lần rồi đọc được số khác:

$$C^2=\begin{pmatrix}1&1\\0&2\end{pmatrix}\begin{pmatrix}1&1\\0&2\end{pmatrix}=\begin{pmatrix}1&3\\0&4\end{pmatrix}$$

Là 3 chứ không phải 2. Số 3 ở đâu ra? Nhân $(D+N)(D+N)$ ra thì được một lần $DN$ và một lần $ND$. Alice cho cú đẩy $(0,1)$ đi qua theo cả hai thứ tự.

| Thứ tự | Sau bước đầu | Sau bước hai |
| --- | --- | --- |
| $N$ trước, $D$ sau | $(1,0)$ | $(1,0)$ |
| $D$ trước, $N$ sau | $(0,2)$ | $(2,0)$ |

$N$ chuyển cú đẩy từ mặt số 2 sang mặt số 1. Ở mặt số 1, đường chéo chính nhân với 1. Ở mặt số 2, đường chéo chính nhân với 2. Vì thế nhân trước khi chuyển hay sau khi chuyển là hai chuyện khác nhau. Trong $B$ thì chỗ nào cũng là số 2, nên trước hay sau cũng vậy. "Số 1 mà cháu cắt ra nằm giữa một số 1 và một số 2," bà họa viên nói. "Thế thì làm gì trước là chuyện đáng kể đấy."

![Hình 2. Cú đẩy (0, 1) đi qua D và N theo hai thứ tự. Hai kết quả khác nhau.](figs/02-vi.svg)

Mà thật ra chẳng cần đến kéo. Ma trận $C$ có đa thức đặc trưng $(x-1)(x-2)$, hai nhân tử khác nhau, nên theo mục 5.6 là chéo hóa được. Trên đường thẳng của $(1,0)$, máy nhân với 1. Trên đường thẳng của $(1,1)$, máy nhân với 2, vì $(1,1)$ thành $(2,2)$. Không có phần nào tắt đi cả. Cắt cho đúng thì phải là $C=C+0$.

![Hình 3. Ma trận C giữ hai đường thẳng, nhân với 1 trên một đường và nhân với 2 trên đường kia. Trong máy không có gì tắt đi.](figs/03-vi.svg)

::: {.verse}
**Nhát kéo**

| Kéo đi giữa một cặp hai,
| Phần rồi sẽ tắt nằm ngoài một bên.
| Một, hai cũng cắt như trên:
| Máy đang lành lặn, cắt nên hỏng rồi.
:::

## Hỏi từng phòng

Vậy nhìn đường chéo chính thì không biết phải cắt ở đâu. Phải hỏi các phòng ở mục 5.5. Mỗi phòng có một con số. Phần thứ nhất, gọi là $S$, trong mỗi phòng chỉ nhân với con số của phòng ấy. Phần còn lại là phần sẽ tắt.

Bà họa viên lấy ra một ma trận có đủ cả hai loại số 1:

$$A=\begin{pmatrix}2&1&1\\0&2&0\\0&0&3\end{pmatrix}$$

Trước hết phải tìm các phòng. Lấy một cú đẩy $(a,b,c)$ rồi cho $A-2I$ tác động. Lần đầu còn lại $(b+c,0,c)$, lần thứ hai còn lại $(c,0,c)$. Kết quả này chỉ bằng 0 khi $c=0$. Vậy phòng của số 2 gồm các cú đẩy $(a,b,0)$. Ở đó một lần thì chưa đủ, vì $(0,1,0)$ còn để lại $(1,0,0)$. Sau hai lần, cái còn lại là một bội của $(1,0,1)$, mà $A$ biến $(1,0,1)$ thành $(3,0,3)$. Vậy đường thẳng này là phòng của số 3, và công thức là $(x-2)^2(x-3)$.

Ta cần một ma trận $S$ nhân với 2 trong phòng thứ nhất và nhân với 3 trong phòng thứ hai. Vậy $S$ nhân đôi cả cú đẩy, rồi cộng thêm một lần nữa phần nằm trong phòng thứ hai, vì $2+1=3$.

Làm sao lấy được phần ấy? Bằng một công thức, như ở mục 5.5. Nhân tử $(x-2)^2$ làm im phòng thứ nhất. Trong phòng thứ hai, nhân tử này nhân với $(3-2)^2=1$. Vậy đó chính là phần phải tìm:

$$(A-2I)^2=\begin{pmatrix}0&0&1\\0&0&0\\0&0&1\end{pmatrix}\qquad S=2I+(A-2I)^2=\begin{pmatrix}2&0&1\\0&2&0\\0&0&3\end{pmatrix}$$

Phần còn lại là $N=A-S$, chỉ có một số 1 ở giữa hàng trên cùng. Trong hai số 1 phía trên đường chéo chính, một số thuộc $N$, số kia thuộc $S$. Để Oliver cắt thì cậu đã bỏ cả hai.

| Cú đẩy | $A$ | $S$ | $N$ |
| --- | --- | --- | --- |
| $(1,0,0)$ | $(2,0,0)$ | $(2,0,0)$ | $(0,0,0)$ |
| $(0,1,0)$ | $(1,2,0)$ | $(0,2,0)$ | $(1,0,0)$ |
| $(1,0,1)$ | $(3,0,3)$ | $(3,0,3)$ | $(0,0,0)$ |

Ba cú đẩy này là một cơ sở. Với mỗi cú, $S$ chỉ nhân với một số, nên $S$ chéo hóa được, còn $N^2=0$.

![Hình 4. A là S cộng N. Trong hai số 1, một số thuộc S, một số thuộc N.](figs/04-vi.svg)

Lần này đổi thứ tự thì có sao không? Alice cho $(0,1,0)$ đi qua cả hai phần. Qua $N$ trước, $S$ sau thì được $(1,0,0)$ rồi $(2,0,0)$. Qua $S$ trước, $N$ sau thì được $(0,2,0)$ rồi cũng $(2,0,0)$. Cú đẩy nào cũng vậy. Nhân ra thì $S$ là $A^2-4A+6I$. Vậy $S$ là một công thức theo $A$, mà $N=A-S$ cũng thế. Theo mục 5.2, hai công thức của cùng một cỗ máy thì giao hoán.

Với ma trận nào có đa thức đặc trưng tách được thành các nhân tử $x-c$ thì cũng làm y như thế. $S$ nhân mỗi phòng với con số của phòng. Muốn thế, ta lấy 2 lần phần nằm trong phòng này, 3 lần phần nằm trong phòng kia, cứ thế cộng lại, mà lấy mỗi phần ấy đều có công thức. Trong phòng của $c$, phần còn lại $N=A-S$ chính là $A-cI$, và ở đó có một lũy thừa của nó bằng 0. Vậy mỗi ma trận như thế là một phần chỉ biết nhân cộng với một phần sẽ tắt, và hai phần giao hoán. Cắt kiểu này thì chỉ có một cách.

::: {.verse}
**Hỏi phòng**

| Hỏi phòng, phòng nói: hai, ba.
| Mỗi phòng một số, nhân ra cho đều.
| Phần còn lại, chớ lo nhiều:
| Qua hai nhịp bấm là tiêu mất rồi.
:::

Bác thợ lò hỏi liệu bây giờ tính một trăm nhịp của $A$ có được không. Được chứ. Hai phần giao hoán, nên lại dùng được quy tắc mười dấu ngoặc, và $A^{100}=S^{100}+100\,S^{99}N$. Cú đẩy $(0,1,0)$ thành $(100\cdot2^{99},2^{100},0)$. Hàm mũ của ma trận ở mục 9.5 của A1 cũng nhờ thế mà ngắn lại. Với ma trận $B$ thì $e^{tB}=e^{2t}(I+tN)$, vì chuỗi của $e^{tN}$ chỉ có hai số hạng là hết.

## Con đường đã đi

![Hình 5. Phải cắt ở đâu: trong từng phòng, giữa con số của phòng và phần còn lại.](figs/05-vi.svg)

Ma trận có công thức tách được là tổng của một phần chỉ biết nhân và một phần sẽ tắt. Cả hai đều là công thức theo ma trận ấy, nên chúng giao hoán. Nếu ma trận chỉ có số 0 ở phía dưới đường chéo chính thì có thể cắt dọc theo đường chéo như Oliver, nhưng chỉ khi mỗi số khác 0 ở phía trên nằm giữa hai số bằng nhau của đường chéo. Còn lại thì phải hỏi các phòng.

Gần trưa Oliver trả kéo. Euclid đeo cổ áo giấy đến chiều thì cổ áo thành hai mảnh. Giờ thì ngăn kéo đã gọn gàng, và cả chương này chỉ cần một cái nút, vài tấm thẻ và một cây bút chì. Ở nhà, với hai cái bát và một nắm đậu, ta làm lại được bao nhiêu trong số đó?

![Hình 6. Euclid và cái cổ áo, lúc chiều.](figs/06-vi.svg)

## Bí mật toán học

> **Lũy linh.** Toán tử $N$ gọi là lũy linh nếu $N^k=0$ với một $k\ge1$ nào đó.
>
> **Định lý (Jordan và Chevalley).** Cho $T$ là toán tử trên một không gian hữu hạn chiều trên trường $F$, có đa thức đặc trưng tách được trên $F$ thành các nhân tử $x-c$. Khi đó có đúng một cặp $S$, $N$ sao cho
>
> 1. $T=S+N$,
> 2. $S$ chéo hóa được và $N$ lũy linh,
> 3. $SN=NS$.
>
> Cả $S$ và $N$ đều là đa thức của $T$.

Vì sao chỉ có một cặp: giả sử $S'$, $N'$ là cặp thứ hai. Cả hai giao hoán với $T$, nên cũng giao hoán với $S$ và $N$ là các đa thức của $T$. Khi đó $S-S'=N'-N$. Vế trái chéo hóa được, vế phải lũy linh, vì các phần giao hoán với nhau. Bước này ta tạm tin. Chứng minh có trong sách toán, mục 5.7. Một toán tử vừa chéo hóa được vừa lũy linh thì có cơ sở gồm các vector riêng mà trị riêng nào cũng bằng 0, nên bằng 0. Bỏ điều kiện thứ ba thì định lý sai: $C=D+N$ và $C=C+0$ là hai cách cắt khác nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Lũy linh | $(a,b)$, $(b,0)$, $(0,0)$ | Biết tích nào bằng 0 |
| $B=2I+N$ | Mười dấu ngoặc, nhiều nhất một $N$ | Tính lũy thừa mà không phải nhân mười lần |
| Nhát cắt sai | Số 3 chứ không phải số 2 | Nhớ thử xem $SN=NS$ không |
| Nhát cắt đúng | Con số của từng phòng | Tìm $S$ và $N$ |
| $S=A^2-4A+6I$ | Hai nhịp và ba con số | Chắc chắn hai phần giao hoán |

## Thử nghĩ xem

1. Ma trận $\begin{pmatrix}3&1\\-1&1\end{pmatrix}$ có công thức $(x-2)^2$. Hãy cắt thành $S$ và $N$, rồi dùng hai phần ấy để tính bình phương.
2. Oliver cắt $\begin{pmatrix}2&1&0\\0&2&0\\0&0&5\end{pmatrix}$ dọc theo đường chéo chính. Lần này cậu cắt có đúng không?
3. Nếu bản thân cỗ máy đã lũy linh thì $S$ và $N$ là gì? Còn nếu đó là một phép chiếu?

::: {.answers}
**Lời giải.** 1. Chỉ có một phòng, với số 2. Vậy $S=2I$ và $N=\begin{pmatrix}1&1\\-1&-1\end{pmatrix}$, có $N^2=0$. Bình phương là $4I+4N=\begin{pmatrix}8&4\\-4&0\end{pmatrix}$. Hai số 3 và 1 trên đường chéo chính chẳng có vai trò gì. 2. Đúng. Số 1 duy nhất nối mặt số 1 với mặt số 2, mà ở cả hai chỗ đều là số 2. Vì thế thứ tự nào cũng được, $SN=NS=2N$. 3. Nếu $T$ lũy linh thì trị riêng duy nhất là 0, nên $S=0$ và $N=T$. Phép chiếu thì chéo hóa được, nên $S=T$ và $N=0$.
:::

## Ghi chú lịch sử

**Người có nét chữ đẹp.** Năm 1870 Benjamin Peirce viết xong cuốn *Linear Associative Algebra*, nhưng Viện Hàn lâm Khoa học Quốc gia Mỹ không đủ tiền in. Những người làm ở Cục Khảo sát Bờ biển bèn giúp ông. Họ tìm được một phụ nữ không học toán bao giờ nhưng đọc nổi chữ ông, mà chữ ông thì xấu kinh khủng. Bà chép toàn bộ cuốn sách lên đá in, mỗi lượt 12 trang. Sách in được một trăm bản. Trong đó có một từ mới, *nilpotent*, chỉ những thứ có một lũy thừa bằng 0. Tiếng Việt gọi là "lũy linh". Định lý trong truyện này mang tên Camille Jordan và Claude Chevalley, người sinh sau Jordan hơn bảy mươi năm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Benjamin Peirce", MacTutor History of Mathematics Archive.*
