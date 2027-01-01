---
title: Lối tắt trên bảng đen
form: 2
quote: "Xin đừng treo gì ở đây. Thứ treo lần trước đã sai, lại còn để lại một cái lỗ."
by: "Mẩu giấy dán cạnh chiếc đinh trên tường phòng vẽ"
---

Chứng minh của Oliver gói gọn trong một dòng trên bảng đen, thế nên cậu đóng hẳn cho cái bảng một chiếc khung mạ vàng. Cậu cắp cả bảng lẫn khung xuống phòng vẽ, hỏi mượn búa và một cái đinh.

Hôm trước cậu còn băn khoăn không biết có công thức im lặng nào chỉ cần nhìn tấm biển là đọc ra được không. Giờ cậu đã có. Đó là một người quen cũ từ tập A1: đa thức đặc trưng, thứ mà chương 8 của tập ấy dùng để tìm trị riêng. Cỗ máy trên bàn có hai mặt số, với tấm biển

$$A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$$

Ma trận $xI$ có hai chữ $x$ trên đường chéo chính, ngoài ra là 0. Đem trừ đi $A$:

$$xI-A=\begin{pmatrix}x-1&-2\\-3&x-4\end{pmatrix}$$

Công thức cần tìm là định thức của ma trận này. Với hai mặt số, đó là tích trên đường chéo này trừ đi tích trên đường chéo kia:

$$\det(xI-A)=(x-1)(x-4)-(-2)(-3)=x^2-5x-2$$

Alice thả máy vào. Hai nhịp là $A^2$. Nếu công thức im lặng thì $A^2$ phải bằng $5A+2I$. Cô bé tính cả hai bên, từng ô một trong bốn ô.

| Ô | $A^2$ | $5A+2I$ |
| --- | --- | --- |
| hàng 1, cột 1 | $1\cdot1+2\cdot3=7$ | $5\cdot1+2=7$ |
| hàng 1, cột 2 | $1\cdot2+2\cdot4=10$ | $5\cdot2=10$ |
| hàng 2, cột 1 | $3\cdot1+4\cdot3=15$ | $5\cdot3=15$ |
| hàng 2, cột 2 | $3\cdot2+4\cdot4=22$ | $5\cdot4+2=22$ |

Hộp ù im. Chẳng ai phải xếp năm ma trận ra mà tìm tổ hợp, cũng chẳng ai phải đẩy cú nào. Còn Oliver thì tin chắc rằng với ma trận nào cũng thế, vì chứng minh đã nằm trên bảng.

![Hình 1. Oliver với dòng chứng minh đóng khung, và bà họa viên cầm chiếc đinh. Cỗ máy trên bàn chính là cỗ máy mà chứng minh nói tới.](figs/01-vi.svg)

## Dòng chữ trong khung

Trên bảng viết: trong $\det(xI-A)$, thế $A$ vào chỗ $x$. Ta được $\det(AI-A)=\det 0=0$.

Bà họa viên cầm đinh. Giáo sư Abel giơ tấm bảng ra xa hết tầm tay mà ngắm. "Số 0 ở cuối dòng," ông hỏi, "là một con số hay một ma trận?"

Là một con số. Định thức của cả một ma trận chỉ là một con số. Trong khi đó, thả máy vào công thức thì được $A^2-5A-2I$, một ma trận có bốn ô. Về bốn ô ấy, dòng chữ trong khung chẳng nói gì.

![Hình 2. Dòng chữ trên bảng cho ra một con số. Hộp ù thì nghe một ma trận bốn ô.](figs/02-vi.svg)

Oliver thấy chuyện ấy nhỏ thôi, bên nào thì cũng là 0 cả. Giáo sư bèn cầm phấn viết thêm một dòng bên dưới, dùng đúng mẹo ấy. Thay cho định thức, ông lấy vết, tức là tổng các số trên đường chéo chính:

$$\operatorname{tr}(xI-A)=(x-1)+(x-4)=2x-5$$

Thế $A$ vào chỗ $x$ thì vế trái là vết của ma trận 0, bằng 0. Theo lối ấy, công thức $2x-5$ cũng phải làm $A$ im lặng. Nhưng thử mà xem:

$$2A-5I=\begin{pmatrix}2-5&4\\6&8-5\end{pmatrix}=\begin{pmatrix}-3&4\\6&3\end{pmatrix}$$

Hộp kêu to đến mức ngoài hành lang cũng nghe thấy. Cùng một dòng chữ mà vừa chứng minh được điều đúng, vừa chứng minh được điều sai, thì chẳng chứng minh được điều nào.

Chỗ hỏng nằm ở góc ma trận. Ô đầu tiên của $xI-A$ là $x-1$, chỉ đủ chỗ cho một con số, không nhét vừa cả một ma trận bốn ô. Trong $\det(xI-A)$, chữ $x$ đứng thay cho một con số, và phải cứ như thế cho đến khi tính xong định thức.

::: {.verse}
**Trong khung**

| Trong khung một số 0 tròn,
| Biển kia bốn số vẫn còn chưa tra.
| Khung vàng có đẹp như hoa,
| Một con số vẫn không là bốn con.
:::

## Ba dòng khử nhau

Oliver nhìn chiếc đinh. Nhưng công thức vẫn làm máy im lặng đấy thôi, vậy phải có một lý do tử tế. Lý do ấy có thật, và cũng không dài hơn bao nhiêu.

Trước hết ta cần một ma trận thứ hai. Chương 7 của tập A1 đã dùng nó và gọi là **ma trận phụ hợp**. Với hai mặt số, hãy đổi chỗ hai ô trên đường chéo chính và đổi dấu hai ô còn lại. Một ma trận nhân với ma trận phụ hợp của nó thì bằng định thức nhân với $I$. Ma trận phụ hợp của $xI-A$ là

$$B(x)=\begin{pmatrix}x-4&2\\3&x-1\end{pmatrix}=xI+B_0,\qquad B_0=\begin{pmatrix}-4&2\\3&-1\end{pmatrix}$$

Ta nhân hai ma trận và cứ để $x$ là một chữ. Ô góc đầu tiên là $(x-1)(x-4)-2\cdot3$, ô bên cạnh là $(x-1)\cdot2-2\,(x-1)=0$. Hai ô kia cũng tính như thế, và ta được

$$(xI-A)(xI+B_0)=(x^2-5x-2)\,I$$

Khai triển vế trái thì được $x^2I+x\,(B_0-A)-AB_0$. Từ đầu đến giờ chưa ai thay số nào vào $x$, nó vẫn là một chữ. Vậy ở mỗi ô trong bốn ô, hai vế là cùng một công thức theo $x$, mà cùng một công thức thì các hệ số phải giống nhau. Với mỗi lũy thừa, ta gom bốn hệ số ở bốn ô thành một ma trận. Thế là mỗi lũy thừa cho ta một dòng, và không dòng nào còn chữ $x$.

Mỗi dòng bây giờ là một đẳng thức giữa các ma trận, nên hai vế cùng nhân với một ma trận thì vẫn bằng nhau. Ta nhân dòng của $x^2$ với $A^2$, dòng của $x$ với $A$, dòng cuối với $I$, lần nào cũng nhân từ bên trái.

| Lũy thừa | Dòng | Nhân với | Vế trái | Vế phải |
| --- | --- | --- | --- | --- |
| $x^2$ | $I=I$ | $A^2$ | $A^2$ | $A^2$ |
| $x$ | $B_0-A=-5I$ | $A$ | $AB_0-A^2$ | $-5A$ |
| $1$ | $-AB_0=-2I$ | $I$ | $-AB_0$ | $-2I$ |
| cộng lại | | | $0$ | $A^2-5A-2I$ |

Ở vế trái, $A^2$ xuất hiện một lần với dấu cộng, một lần với dấu trừ. $AB_0$ cũng thế. Không còn lại gì. Vậy vế phải cũng không còn lại gì, mà vế phải chính là công thức đã thả máy vào.

![Hình 3. Vế trái của ba dòng. Ma trận nào cũng có mặt một lần với dấu cộng, một lần với dấu trừ.](figs/03-vi.svg)

::: {.verse}
**Ba dòng**

| Dòng trên vừa mới cộng vào,
| Dòng sau trừ hết, làm sao còn thừa.
| Vế bên trái trống như chưa
| Viết gì, vế phải cũng vừa bằng 0.
:::

Với $n$ mặt số, bảng có $n+1$ dòng, và ở vế trái, thứ gì dòng trên cộng vào thì dòng ngay dưới lại trừ đi. Khi ấy ma trận phụ hợp được ghép từ những định thức nhỏ hơn. Cỡ nào nó cũng làm được việc như ở cỡ hai, điều này ở đây ta tạm tin. Chứng minh nằm ở mục 5.4 của sách toán. Cả lý luận chỉ dùng phép cộng và phép nhân, nên đúng trên mọi trường, kể cả trên các đồng hồ.

Đây là **định lý Cayley-Hamilton**: mọi ma trận vuông cỡ hữu hạn đều im lặng trước đa thức đặc trưng $\det(xI-A)$ của chính mình. Sách toán ký hiệu đa thức ấy là $\chi_A$, bằng chữ Hy Lạp $\chi$, đọc là "khi".

## Được lợi những gì

Máy có $n$ mặt số thì đa thức đặc trưng có bậc $n$. Vậy công thức ngắn nhất có bậc không quá $n$. Ở mục 5.3 ta chỉ biết rằng có $n^2+1$ ma trận thì chắc chắn tìm được một tổ hợp bằng 0. Với mười mặt số, lúc ấy cần 101 ma trận, còn bây giờ 11 là đủ.

![Hình 4. Có bao nhiêu ma trận thì chắc chắn tìm được công thức: theo mục 5.3 và theo mục này.](figs/04-vi.svg)

Công thức ngắn nhất là ước của mọi công thức làm máy im lặng, nên cũng là ước của đa thức đặc trưng. Hai đa thức ấy có cùng các nghiệm, vì nghiệm của bên nào cũng là các trị riêng. Nhưng không nhất thiết phải bằng nhau. Hai cỗ máy hôm trà nguội cho thấy điều đó, và cả một cỗ máy chỉ biết nhân 2 nữa.

| Ma trận ba mặt số | Đa thức đặc trưng | Công thức ngắn nhất |
| --- | --- | --- |
| $D$: đường chéo chính 2, 2, 3, ngoài ra là 0 | $(x-2)^2(x-3)$ | $(x-2)(x-3)$ |
| $J$: như trên, thêm số 1 phía trên đường chéo | $(x-2)^2(x-3)$ | $(x-2)^2(x-3)$ |
| $2I$ | $(x-2)^3$ | $x-2$ |

Mọi nghiệm ở cột giữa đều xuất hiện ở cột cuối, chỉ số mũ là có thể nhỏ hơn. Vì vậy, hễ đa thức đặc trưng đã được tách thành nhân tử thì chỉ còn vài tấm thẻ phải thử.

Bác thợ lò lại thích chuyện khác. Đêm nào bác cũng phải bấm nút một trăm lần. Mà từ $A^2=5A+2I$, ta tính được ba nhịp mà chẳng phải nhân hai ma trận nào với nhau:

$$A^3=5A^2+2A=5\,(5A+2I)+2A=27A+10I$$

Thêm nhịp nữa thì lại làm như thế. Vậy lũy thừa nào của $A$ cũng là mấy lần $A$ cộng với mấy lần $I$. Thậm chí còn lùi được một nhịp. Từ $A^2-5A=2I$ suy ra $A\cdot\tfrac12(A-5I)=I$, do đó

$$A^{-1}=\tfrac12\,(A-5I)=\begin{pmatrix}-2&1\\\tfrac32&-\tfrac12\end{pmatrix}$$

Muốn thế thì số hạng tự do phải khác 0. Cho $x$ bằng 0 thì thấy số hạng ấy là $\det(-A)$, tức là $\det A$ hoặc $-\det A$. Với hai mặt số thì đó là $\det A$, ở đây là $1\cdot4-2\cdot3=-2$. Ma trận $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ có định thức bằng 0 và công thức $x^2-5x$. Chẳng có số nào để mà chia, và ma trận này không có nghịch đảo.

![Hình 5. Lũy thừa nào của A cũng là một tổ hợp của A và I, chỉ cần hai con số là tả được.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Dòng chữ của Oliver đi thẳng tới kết quả rồi gãy giữa chừng. Con đường vòng thì vững.](figs/06-vi.svg)

Nhìn tấm biển là đọc ra được một công thức làm máy im lặng, và công thức ấy chỉ có bậc $n$. Kết quả của Oliver đúng, nhưng dòng chữ của cậu chưa chứng minh được kết quả ấy. Chứng minh là cái bảng ba dòng, ở đó mỗi ma trận bên vế trái có mặt một lần với dấu cộng, một lần với dấu trừ.

Oliver lau dòng chữ đi rồi viết cái bảng ba dòng vào. Viết kín cả mặt bảng, cậu viết lấn sang một phần khung mạ vàng. Trong lúc ấy bà họa viên chép công thức của $D$ lên một tấm thẻ rồi cắt đôi ngay chỗ hai dấu ngoặc, thành $x-2$ và $x-3$. Đứng một mình thì mảnh nào cũng để hộp kêu ù ù. Vậy mỗi mảnh làm gì với các cú đẩy?

## Bí mật toán học

> **Đa thức đặc trưng.** Với ma trận $A$ cỡ $n\times n$ trên trường $F$, đặt $\chi_A(x)=\det(xI-A)$. Đa thức này có bậc $n$ và hệ số cao nhất bằng 1.
>
> **Định lý (Cayley-Hamilton).** $\chi_A(A)=0$. Điều này cũng đúng với toán tử trên không gian hữu hạn chiều.
>
> **Hệ quả.** Đa thức tối tiểu $m_A$ là ước của $\chi_A$, có bậc không quá $n$, và hai đa thức có cùng các nghiệm trong $F$.
>
> **Nghịch đảo.** Nếu $\det A\neq0$ thì $A^{-1}$ là một đa thức của $A$.

Số 0 trong định lý là một ma trận. Khi viết $\chi_A(A)$, ta tính các hệ số với $x$ là một chữ trước, rồi mới thả ma trận vào đa thức đã tính xong.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| $\chi_A(A)=0$ | $A^2$ và $5A+2I$, bốn ô khớp nhau | Nhìn tấm biển mà đọc ra công thức im lặng |
| Dòng chữ sai | Một con số và một ma trận bốn ô | Hỏi xem số 0 này là loại số 0 nào |
| Phép thử bằng vết | $2A-5I$ vẫn kêu ù ù | Xem một chứng minh có chứng minh quá tay không |
| Lý do thật | Ma trận nào cũng một cộng một trừ | Đưa định lý lên mọi cỡ |
| $m_A$ là ước của $\chi_A$ | 2, 2, 3 | Chỉ phải thử vài tấm thẻ |
| Lũy thừa và nghịch đảo | $27A+10I$ | Khỏi phải nhân ma trận |

## Thử nghĩ xem

1. Tìm đa thức đặc trưng của $\begin{pmatrix}2&1\\1&1\end{pmatrix}$, rồi viết nghịch đảo thành tổ hợp của ma trận này và $I$.
2. Phép trượt $S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ có công thức $(x-1)^2$. Hãy chỉ ra rằng $S^{100}=100S-99I$ mà không phải nhân một trăm lần.
3. Trên đồng hồ hai giờ, lấy $G=\begin{pmatrix}1&1\\1&0\end{pmatrix}$. Viết $G^2$ thành tổ hợp của $G$ và $I$. Sau mấy nhịp thì mọi thứ trở lại như cũ?

::: {.answers}
**Lời giải.** 1. $(x-2)(x-1)-1=x^2-3x+1$. Vậy $3A-A^2=I$, và nghịch đảo là $3I-A=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$. 2. Đặt $N=S-I$. Khi đó $N^2=0$, nên mỗi lần nhân thêm $I+N$ chỉ thêm một lần $N$: $S^2=I+2N$, $S^3=I+3N$, và $S^{100}=I+100N=100S-99I=\begin{pmatrix}1&100\\0&1\end{pmatrix}$. 3. Công thức là $x^2-x-1$, mà trên đồng hồ này $-1$ là 1, nên $G^2=G+I$. Suy ra $G^3=G^2+G=2G+I=I$, vì 2 là 0. Sau ba nhịp mọi thứ trở lại như cũ.
:::

## Ghi chú lịch sử

**Công sức của một chứng minh.** Năm 1858, Arthur Cayley công bố một bài khảo cứu về ma trận. Ông chứng minh rằng ma trận hai hàng thỏa mãn phương trình đặc trưng của chính mình, và cho biết đã kiểm tra cả trường hợp ba hàng. Còn trường hợp tổng quát thì ông thấy không cần bỏ công viết một chứng minh đầy đủ. Trước đó vài năm, William Rowan Hamilton đã gặp một trường hợp riêng khi nghiên cứu các quaternion. Người đầu tiên chứng minh cho mọi cỡ là Georg Frobenius, năm 1878, và lúc ấy ông không biết đến bài của Cayley. Về sau đọc được bài ấy, ông vẫn gắn tên Cayley cho định lý.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Matrices and determinants", MacTutor History of Mathematics Archive.*
