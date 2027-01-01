---
title: Thiếu một nhịp
form: 2
quote: "Hộp ù im thì dọn trà. Gần như im vẫn là một tiếng kêu."
by: "Nội quy phòng vẽ"
---

Ở phòng vẽ, hễ hộp ù im tiếng là dọn trà, nên Oliver rất quan tâm đến sự im lặng. Hộp ù là cái hộp gỗ có dây nối tới từng mặt số. Hễ còn một mặt số chưa về 0 là hộp còn kêu.

Chiều hôm ấy có hai cỗ máy đặt cạnh nhau, máy nào cũng ba mặt số. Oliver nghiêng đầu đọc các số trên đường chéo chính của hai tấm biển. Bên trái là 2, 2, 3. Bên phải cũng 2, 2, 3. Thế là cậu đi đặt ấm nước lên bếp.

$$D=\begin{pmatrix}2&0&0\\0&2&0\\0&0&3\end{pmatrix}\qquad J=\begin{pmatrix}2&1&0\\0&2&0\\0&0&3\end{pmatrix}$$

![Hình 1. Hai cỗ máy có cùng các số trên đường chéo chính. Máy bên phải còn có số 1 ở phía trên, và Oliver đang cầm chuông gọi mọi người uống trà.](figs/01-vi.svg)

## Chuông reo

Việc phải làm với hai máy giống nhau: tìm một công thức theo $x$ sao cho khi thả máy vào chỗ $x$ thì được ma trận 0. Oliver nghĩ ra ngay. Phải khử số 2, vậy có $x-2$. Phải khử số 3, vậy có $x-3$. Ghép lại thành $(x-2)(x-3)$, một tấm thẻ dùng cho cả hai máy.

Với máy bên trái thì được thật. Trên đường chéo chính, $D-2I$ có $0,0,1$, còn $D-3I$ có $-1,-1,0$. Nhân vào nhau, chỗ nào cũng gặp số 0 ít nhất một lần. Hộp ù im bặt, và Oliver rung chuông.

Nhưng máy bên phải vẫn kêu. Alice ngồi tính tấm biển của máy ấy:

$$\begin{gathered}(J-2I)(J-3I)=\begin{pmatrix}0&1&0\\0&0&0\\0&0&1\end{pmatrix}\begin{pmatrix}-1&1&0\\0&-1&0\\0&0&0\end{pmatrix}\\=\begin{pmatrix}0&-1&0\\0&0&0\\0&0&0\end{pmatrix}\end{gathered}$$

Trong chín ô vẫn còn một ô khác 0. "Có một ô, coi như không có," Oliver nói, tay vẫn cầm ấm trà. Nhưng chừng ấy cũng đủ cho hộp ù kêu.

Alice theo dõi ba cú đẩy đơn giản nhất đi qua từng nhân tử. Cô bé viết $e_1$, $e_2$, $e_3$ cho ba cú đẩy có đúng một số 1, lần lượt ở mặt số thứ nhất, thứ hai và thứ ba.

| Cú đẩy vào $J$ | sau $x-2$ | sau $x-3$ | sau $x-2$ lần nữa |
| --- | --- | --- | --- |
| $e_1$ | $0$ | $0$ | $0$ |
| $e_2$ | $e_1$ | $-e_1$ | $0$ |
| $e_3$ | $e_3$ | $0$ | $0$ |

Tại con số 1 nằm phía trên đường chéo chính cả. $J-2I$ không dập được $e_2$ mà chỉ dời sang $e_1$, phải thêm một lần nữa mới xong với $e_1$. Vì thế nhân tử $x-2$ phải dùng hai lần. Công thức $(x-2)^2(x-3)$ làm $J$ im lặng, còn trà thì đã nguội.

![Hình 2. Ba cú đẩy trong hai cỗ máy. Bên trái, sau hai nhân tử thì cả ba đều im. Bên phải, cú đẩy thứ hai cần đến x − 2 hai lần.](figs/02-vi.svg)

::: {.verse}
**Trà pha sớm**

| Máy này im bặt từ lâu,
| Máy kia số 1 trên đầu vẫn vang.
| Trà pha sớm, bánh dọn sang,
| Hộp còn kêu mãi, trà đang nguội dần.
:::

## Lúc nào cũng có im lặng ư?

Cỗ máy nào cũng có một công thức như vậy, hay bà họa viên đã chọn sẵn hai cỗ máy dễ chịu?

Ma trận 3 hàng 3 cột có chín ô, vậy đó là một bộ chín số. Lấy mười ma trận $I$, $J$, $J^2$, cho đến $J^9$. Mười bộ chín số thì không thể độc lập tuyến tính. Thế nên có một tổ hợp của chúng bằng ma trận 0, mà các hệ số không cùng bằng 0. Các hệ số ấy là hệ số của một công thức, và thả $J$ vào chỗ $x$ thì công thức ấy cho im lặng. Với $n$ mặt số cũng lý luận y như thế, chỉ cần $n^2+1$ ma trận. Truyện sau sẽ cho thấy chẳng cần nhiều đến vậy.

![Hình 3. Chín ô mà có mười ma trận. Phải có một ma trận là tổ hợp của những ma trận đứng trước, và đó là một công thức dẫn tới im lặng.](figs/03-vi.svg)

Đếm kiểu này chỉ được khi máy có hữu hạn mặt số. Trên một cái kệ dài vô tận, có cỗ máy mà ngoài công thức 0 ra, không công thức nào làm im được.

Trong tất cả các công thức làm máy im lặng, hãy lấy một công thức có bậc nhỏ nhất, rồi chia cho hệ số cao nhất để hệ số ấy thành 1. Bà họa viên gọi đó là công thức ngắn nhất. Sách toán gọi là **đa thức tối tiểu** của toán tử $T$, ký hiệu $m_T$.

## Công thức ngắn nhất nằm trong mọi công thức khác

Bác thợ lò sang uống trà, và lục trong túi áo ra một tấm thẻ cũ: $x^3-7x^2+16x-12$. Tấm này cũng làm $D$ im lặng. Hóa ra cỗ máy còn một công thức nữa chăng?

Giáo sư Abel làm đúng như ông đã chỉ ở mục 5.1. Ông đem tấm thẻ cũ chia cho công thức ngắn nhất, $(x-2)(x-3)=x^2-5x+6$:

$$x^3-7x^2+16x-12=(x-2)(x^2-5x+6)+0$$

Không còn dư. Tấm thẻ của bác thợ lò chỉ là công thức ngắn nhất, nhân thêm một nhân tử thừa.

Với tấm thẻ khác cũng vậy. Gọi $k$ là một công thức bất kỳ làm $T$ im lặng, đem chia cho $m_T$. Ta được $k=q\,m_T+r$, trong đó $r$ bằng 0 hoặc có bậc thấp hơn $m_T$. Bây giờ thả máy vào. $k(T)$ im, $q(T)\,m_T(T)$ cũng im vì $m_T(T)$ đã im. Vậy $r(T)$ cũng im. Nhưng $r$ lại quá ngắn: ngoài công thức 0 ra, không công thức nào ngắn hơn $m_T$ mà làm $T$ im được. Vậy $r=0$, tức là $m_T$ là ước của $k$.

![Hình 4. Đem một tấm thẻ đã im chia cho công thức ngắn nhất. Phần dư cũng phải im mà lại ngắn hơn nữa, nên phần dư là 0.](figs/04-vi.svg)

Từ đó suy ra chỉ có một công thức ngắn nhất. Giả sử có hai thì công thức này là ước của công thức kia, và ngược lại. Hai công thức cùng bậc, hệ số cao nhất đều là 1, thế thì phải bằng nhau.

Nhờ vậy Alice kiểm tra được $(x-2)^2(x-3)$ có đúng là công thức ngắn nhất của $J$ hay không. Công thức ngắn nhất phải là ước của công thức này. Có hai ước bậc 2. Ước thứ nhất là $(x-2)(x-3)$, và khi nãy nó còn để sót số $-1$ trong ma trận. Ước thứ hai là $(x-2)^2$, và nó không dập được $e_3$, vì $J-2I$ để nguyên $e_3$. Các ước bậc 1 đều nằm trong hai ước này nên cũng không làm máy im được. Vậy phải đủ ba nhân tử.

::: {.verse}
**Công thức ngắn nhất**

| Thẻ nào dập được tiếng ù
| Chia cho thẻ ngắn, cho dù dài bao.
| Phần dư cũng chẳng xôn xao,
| Đã im lại ngắn, lẽ nào khác 0?
:::

## Công thức ngắn nhất biết những gì

Các nghiệm của $m_T$ chính là các trị riêng của $T$. Nếu $v$ khác vector 0 và $Tv=\lambda v$ thì $m_T(T)v=m_T(\lambda)v$, như ta đã thấy ở mục 5.2. Vế trái là vector 0, vậy $m_T(\lambda)=0$.

Chiều ngược lại, hãy nhìn vào con số đã làm hỏng ấm trà. Tấm thẻ $(x-2)(x-3)$ biến $e_2$ thành $-e_1$, khác vector 0. Thêm một nhân tử $x-2$ thì $-e_1$ cũng im, nghĩa là $J(-e_1)=2\,(-e_1)$, và $-e_1$ là một vector riêng ứng với 2.

Với nghiệm $c$ nào cũng làm như vậy. Bớt một nhân tử $x-c$ khỏi $m_T$. Công thức còn lại quá ngắn, không làm $T$ im được, nên có một cú đẩy $v$ mà công thức ấy biến thành một vector khác vector 0. Nhân tử $x-c$ dập được vector này, vậy đó là một vector riêng ứng với $c$.

Nhưng công thức ngắn nhất còn biết nhiều hơn danh sách trị riêng. $D$ và $J$ có cùng các trị riêng 2 và 3, mà công thức ngắn nhất thì một bên là $(x-2)(x-3)$, một bên là $(x-2)^2(x-3)$. Đổi cơ sở kiểu gì cũng không biến được $J$ thành $D$, vì đổi cơ sở chỉ đổi tấm biển chứ không đổi công thức. Thử hai nhịp: trong $P^{-1}JP\,P^{-1}JP$, hai ma trận ở giữa khử nhau, còn lại $P^{-1}J^2P$. Lũy thừa nào cũng vậy, nên $p(P^{-1}JP)=P^{-1}p(J)P$ với mọi công thức $p$. Nếu $p(J)=0$ thì vế phải cũng bằng 0.

## Không cần đến tấm biển

Bà họa viên chẳng bao giờ tính cả tấm biển chín ô. Bà đẩy một cú rồi ghi lại các mặt số. Với $e_2$ trong máy $J$, bà ghi $(0,1,0)$, rồi $(1,2,0)$, rồi $(4,4,0)$. Hai bộ đầu độc lập tuyến tính. Bộ thứ ba là tổ hợp của hai bộ ấy: $(4,4,0)=4\,(1,2,0)-4\,(0,1,0)$. Vậy riêng với cú đẩy này, công thức ngắn nhất là $x^2-4x+4=(x-2)^2$.

| Cú đẩy | Các mặt số lần lượt chỉ | Công thức ngắn nhất của cú ấy |
| --- | --- | --- |
| $e_1$ | $(1,0,0)$, $(2,0,0)$ | $x-2$ |
| $e_2$ | $(0,1,0)$, $(1,2,0)$, $(4,4,0)$ | $(x-2)^2$ |
| $e_3$ | $(0,0,1)$, $(0,0,3)$ | $x-3$ |

Gọi $k$ là một công thức làm cả cỗ máy im lặng. Vậy $k$ cũng làm $e_2$ im. Đem $k$ chia cho $(x-2)^2$ thì phần dư vẫn làm $e_2$ im, mà lại ngắn hơn công thức ngắn nhất của $e_2$, nên phần dư bằng 0. Cứ thế, cả ba công thức trong bảng đều là ước của $k$. Ngược lại, ba cú đẩy của một cơ sở đã im thì mọi tổ hợp của chúng cũng im. Vậy cần tìm công thức ngắn nhất chia hết cho cả ba, tức **bội chung nhỏ nhất** của chúng, là $(x-2)^2(x-3)$. Chỉ bằng vài lần đọc số, bà đã có công thức mà không phải mở máy.

![Hình 5. Cú đẩy vào mặt số thứ hai của J. Lần đọc thứ ba là tổ hợp của hai lần đầu, và tổ hợp ấy chính là công thức (x − 2)².](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Đường tới công thức ngắn nhất.](figs/06-vi.svg)

Trong không gian hữu hạn chiều, mỗi cỗ máy có đúng một công thức ngắn nhất. Công thức ấy là ước của mọi công thức khác làm máy im lặng, và các nghiệm của nó là các trị riêng. Số mũ của một nhân tử cho biết phải dùng nhân tử ấy mấy lần.

Oliver pha ấm trà mới, và lần này cậu đợi hộp ù im hẳn. Trong lúc chờ nước sôi, cậu làm thử một phép tính. Với mười mặt số, chứng minh kia cần đến 101 ma trận, mỗi ma trận 100 ô, mà lại chẳng cho biết nên tìm từ đâu. Có công thức nào nhìn vào tấm biển là đọc ra được ngay không?

## Bí mật toán học

> **Sự tồn tại.** Cho $T$ là toán tử trên không gian $V$ có số chiều hữu hạn $n\geq1$ trên trường $F$. Có một đa thức $p\neq0$ trên $F$ sao cho $p(T)=0$.
>
> **Đa thức tối tiểu.** Trong các đa thức ấy, có đúng một đa thức có bậc nhỏ nhất và hệ số cao nhất bằng 1. Đó là $m_T$.
>
> **Tính chia hết.** Với mọi đa thức $p$ trên $F$: $p(T)=0$ khi và chỉ khi $m_T$ là ước của $p$.
>
> **Nghiệm.** Một số $\lambda$ trong $F$ là nghiệm của $m_T$ khi và chỉ khi $\lambda$ là trị riêng của $T$.
>
> **Ma trận đồng dạng** $A$ và $P^{-1}AP$ có cùng đa thức tối tiểu.

Viết $p(T)=0$ nghĩa là $p(T)$ đưa mọi vector về vector 0. Hai ma trận đồng dạng nếu chúng thuộc về cùng một toán tử trong hai cơ sở.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Sự tồn tại | Mười ma trận, mỗi ma trận chín ô | Yên tâm là tìm sẽ ra |
| $m_T$ | Im lặng rồi mới uống trà | Tả một cỗ máy bằng một tấm thẻ |
| $m_T$ là ước của $p$ | Tấm thẻ cũ của bác thợ lò | Chỉ phải thử vài công thức |
| Phần dư | Vừa im vừa quá ngắn nên bằng 0 | Bước chính của chứng minh |
| Nghiệm | Cú $-e_1$ còn sót là một vector riêng | Tìm trị riêng |
| Số mũ của nhân tử | $e_2$ sang $e_1$ rồi mới về 0 | Nhận ra số 1 ở phía trên đường chéo chính |

## Thử nghĩ xem

1. Công thức ngắn nhất của $\begin{pmatrix}3&0\\0&3\end{pmatrix}$ và của $\begin{pmatrix}3&1\\0&3\end{pmatrix}$ là gì?
2. Ma trận $E$ có 3 hàng 3 cột, ô nào cũng là 1. Hãy tính $E^2$ và tìm công thức ngắn nhất.
3. Phép lấy đạo hàm là một cỗ máy trên cái kệ vô tận gồm mọi đa thức của $x$ trên các phân số. Vì sao ngoài công thức 0 ra, không công thức nào làm máy này im lặng?

::: {.answers}
**Lời giải.** 1. $x-3$ và $(x-3)^2=x^2-6x+9$. Với ma trận thứ hai, $A-3I$ có số 1 ở góc, và bình phương của ma trận ấy bằng 0. 2. Mỗi ô của $E^2$ là $1+1+1=3$, nên $E^2=3E$, và $x^2-3x=x(x-3)$ làm $E$ im lặng. Công thức dạng $x-c$ chưa đủ, vì $E$ không phải là bội của $I$. 3. Gọi $a_jx^j$ là số hạng có số mũ nhỏ nhất thật sự có mặt trong công thức. Cho máy cú đẩy $x^j$. Sau $j$ nhịp ta được $1\cdot2\cdots j$, một số khác 0, còn nhiều nhịp hơn thì được 0. Vậy kết quả là $a_j$ nhân với số ấy, và hộp vẫn kêu.
:::

## Ghi chú lịch sử

**Người đóng tàu đếm dao động.** Aleksei Krylov là kỹ sư hải quân người Nga. Năm 1898, ông được Hội Kỹ sư đóng tàu ở London trao huy chương vàng. Còn trong hải quân nước mình, ông từng bị khiển trách, vì trong một bài diễn văn ông kêu gọi mọi người cùng chống lại lối mòn của ngành đóng tàu. Năm 1931, ông công bố một bài báo về tần số của những dao động nhỏ. Cách quen thuộc là khai triển một định thức có chứa ẩn. Theo ông, khi có hơn năm biến thì không thể làm trực tiếp như vậy, nên phải dùng những phương pháp tránh khai triển cả định thức, và ông đưa ra một phương pháp. Phương pháp ấy bắt đầu từ một cú đẩy, ghi các số đọc được sau từng nhịp rồi tìm tổ hợp bằng 0, đúng như bà họa viên đã làm với $e_2$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Aleksei Nikolaevich Krylov", MacTutor History of Mathematics Archive.*
