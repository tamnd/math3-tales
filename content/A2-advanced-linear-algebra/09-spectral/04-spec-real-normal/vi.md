---
title: Mũ, ê ke và cốc trà
form: 2
quote: "Nhà có ba anh em thì lúc nào cũng có hai người khiêu vũ với nhau. Tôi giữ áo khoác."
by: "Thanh thứ nhất, khi được hỏi buổi tối thường làm gì"
---

Chín giờ mười lăm, bác thợ tiện đội một cốc trà lên đầu.

Trên tường có ba cái đinh, bác chẳng bao giờ phải ngó tới. Đinh thứ nhất treo mũ, đinh thứ hai treo cây ê ke, đinh thứ ba treo cốc. Sáng hôm ấy Oliver buộc cần của một cái phôi vào ba cái đinh để xem cỗ máy làm gì. Ngay nhịp đầu, nó chuyển mỗi thứ sang đinh kế tiếp, còn thứ ở đinh cuối thì về đinh đầu. Bác thợ tiện đưa tay lên đinh thứ nhất như bác vẫn làm suốt ba mươi năm nay. Trà chỉ còn âm ấm, và bác coi đó là điểm cộng cho Oliver.

![Hình 1. Ba cái đinh trước nhịp đầu tiên, rồi sau nhịp thứ nhất, thứ hai và thứ ba.](figs/01-vi.svg)

Đó chính là cỗ máy còn thiếu hai đường mà chưa ai tìm ra. Nó có ba mặt số, và một nhịp, tức một lần dùng máy, biến cú đẩy $(a,b,c)$ thành $(c,a,b)$.

$$S=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}$$

Nó có dấu phấn, nên nó chuẩn tắc, và theo định lý phổ ở truyện trước thì nó có một bộ gá gồm những đường máy giữ nguyên, vuông góc với nhau. Nhưng định lý ấy cần đến số phức, mà các mặt số ở đây chỉ hiện số thực.

## Khi mọi thứ đều dời chỗ, còn gì ở lại

Oliver bảo ở đây chẳng có gì ở lại được, vì mọi thứ đều dời chỗ.

| Cú đẩy | Sau 1 nhịp | Sau 2 nhịp | Sau 3 nhịp | Tổng ba số |
|---|---|---|---|---:|
| (5, 3, 1) | (1, 5, 3) | (3, 1, 5) | (5, 3, 1) | 9 |
| (1, 1, 1) | (1, 1, 1) | (1, 1, 1) | (1, 1, 1) | 3 |
| (2, −1, −1) | (−1, 2, −1) | (−1, −1, 2) | (2, −1, −1) | 0 |

Nếu trên ba cái đinh là ba chiếc mũ giống hệt nhau thì chẳng ai biết chúng vừa đổi chỗ. Cú đẩy $(1,1,1)$ giữ nguyên, với số $1$. Và ngoài nó ra không còn đường thực nào khác. Giả sử máy giữ nguyên đường của một cú đẩy. Mỗi nhịp nhân cú đẩy ấy với cùng một số, mà sau ba nhịp nó đã trở về như cũ. Lũy thừa bậc ba của số ấy phải bằng $1$, và trong các số thực chỉ có số $1$ làm được thế. Số $1$ để nguyên cú đẩy, nên $c=a$, $a=b$, $b=c$, và ta lại ở trên đường của $(1,1,1)$.

Bảng còn cho thấy một thứ nữa không đổi. Trong mỗi hàng, tổng ba số lúc nào cũng như nhau. Nếu ban đầu tổng bằng $0$ thì mãi mãi nó bằng $0$. Những cú đẩy có tổng bằng $0$ làm thành một mặt phẳng. Tổng ấy lại chính là tích vô hướng với $(1,1,1)$, nên đây là mặt phẳng vuông góc với đường nói trên. Cỗ máy giữ nguyên mặt phẳng này, tuy các cú đẩy nằm trong đó vẫn dời chỗ.

![Hình 2. Đường của (1, 1, 1), máy giữ nguyên, và mặt phẳng vuông góc với nó. Ba cú đẩy trong mặt phẳng lấy từ hàng cuối của bảng. Các mũi tên mảnh 1, 2, 3 là hướng của ba mặt số.](figs/02-vi.svg)

Máy chuẩn tắc nào cũng thế, không riêng gì máy này. Nếu một máy chuẩn tắc $T$ giữ nguyên đường của cú đẩy $\mathbf u$ thì máy bạn $T^{*}$ của nó cũng vậy, như ta đã thấy ở truyện có khúc bánh mì. Bây giờ lấy một cú đẩy $\mathbf w$ bất kỳ vuông góc với $\mathbf u$. Khi ấy $\langle\mathbf u,T\mathbf w\rangle=\langle T^{*}\mathbf u,\mathbf w\rangle$, mà $T^{*}\mathbf u$ chỉ là một bội của $\mathbf u$. Số này bằng $0$, nên câu trả lời cũng vuông góc với $\mathbf u$.

## Nhìn từ đầu thanh

"Thế thì ra đầu thanh mà đứng," bác thợ tiện bảo, tóc đã gần khô.

Ý bác là hãy nhìn dọc theo đường của $(1,1,1)$, thẳng xuống mặt phẳng. Từ đó, cú đẩy $(2,-1,-1)$ và hai câu trả lời của nó là ba mũi tên dài bằng nhau, cùng có bình phương độ dài $4+1+1=6$. Tích vô hướng của hai mũi tên bất kỳ trong ba là $-3$, chẳng hạn $2\cdot(-1)+(-1)\cdot2+(-1)\cdot(-1)=-3$. Lấy tích vô hướng chia cho hai độ dài thì được cosin của góc (A1, Chương 1), và ở đây nó bằng $-\frac36=-\frac12$. Đó là góc $120$ độ, một phần ba vòng tròn.

![Hình 3. Mặt phẳng nhìn từ đầu thanh thứ nhất. Mỗi nhịp quay nó đi một phần ba vòng.](figs/03-vi.svg)

Thì ra cỗ máy chuyển mũ là một phép quay. Nó để yên một đường và quay mặt phẳng quanh đường ấy. Để dựng bộ gá, bác thợ tiện đặt thanh thứ nhất lên $(1,1,1)$, còn hai thanh kia nằm trong mặt phẳng, dọc theo $(2,-1,-1)$ và $(0,1,-1)$. Ba thanh vuông góc với nhau từng đôi một. Bác cắt thanh nào cũng dài $1$, và tấm biển khi ấy là

$$\begin{pmatrix}1&0&0\\0&-\tfrac12&-\tfrac{\sqrt3}2\\0&\tfrac{\sqrt3}2&-\tfrac12\end{pmatrix}.$$

Ô góc trên là phần của đường $(1,1,1)$, một khối cỡ $1$. Bên dưới là một khối cỡ $2$, phép quay $120$ độ, có cosin $-\frac12$ và sin $\frac{\sqrt3}2$. Các chỗ khác bằng $0$. Tấm biển chưa phải ma trận đường chéo, nhưng nó đã rời ra đến mức các thanh thực có thể làm được.

![Hình 4. Cùng một cỗ máy, lấy ba cái đinh làm mặt số và đặt trên ba thanh của bác thợ tiện. Các số đã làm tròn.](figs/04-vi.svg)

## Hai đường kia đã đi đâu

Nhưng định lý hứa có ba đường, và Alice muốn thấy đủ ba. Trong các số phức có ba số mà lũy thừa bậc ba bằng $1$. Đó là $1$ và hai số $-\frac12+\frac{\sqrt3}2i$, $-\frac12-\frac{\sqrt3}2i$. Trong hai số sau có sẵn cosin và sin của phép quay.

Một cú đẩy phức có phần thực và phần ảo, mỗi phần là một cú đẩy thực. Cô viết một dãy bắt đầu bằng $2$, rồi hai lần nhân với $-\frac12+\frac{\sqrt3}2i$. Sau đó cô đưa dãy ấy vào máy:

$$\mathbf z=(2,\,-1+\sqrt3i,\,-1-\sqrt3i),\qquad S\mathbf z=(-1-\sqrt3i,\,2,\,-1+\sqrt3i).$$

Câu trả lời bằng $-\frac12-\frac{\sqrt3}2i$ lần cú đẩy. Thế là $\mathbf z$ nằm trên một trong hai đường còn thiếu. Cô tách nó ra:

$$\mathbf z=\mathbf x+i\,\mathbf y,\qquad \mathbf x=(2,-1,-1),\quad \mathbf y=\sqrt3\,(0,1,-1).$$

Đây chính là hướng của hai thanh trong mặt phẳng. Chúng vuông góc với nhau, còn $\mathbf x$ và $\mathbf y$ dài bằng nhau, vì $\mathbf y$ cũng có bình phương độ dài $3\cdot2=6$. Bây giờ cô nhân $S\mathbf z=\left(-\frac12-\frac{\sqrt3}2i\right)(\mathbf x+i\,\mathbf y)$ ra, rồi viết riêng phần thực và phần ảo:

$$S\mathbf x=-\tfrac12\,\mathbf x+\tfrac{\sqrt3}2\,\mathbf y,\qquad S\mathbf y=-\tfrac{\sqrt3}2\,\mathbf x-\tfrac12\,\mathbf y.$$

Các số ở đây chính là hai cột của khối cỡ $2$ trên tấm biển của bác thợ tiện. Cả mặt phẳng thực cùng phép quay của nó gấp lại thì thành một đường phức. Đường còn thiếu kia là đường của $\mathbf x-i\,\mathbf y$, và nó cũng ứng với mặt phẳng ấy.

Hai thanh có phải lúc nào cũng vuông góc và dài bằng nhau không? Với một tấm biển thực thì có, nếu nó chuẩn tắc. Đã giữ nguyên đường của $\mathbf z$ thì máy cũng giữ nguyên đường của $\overline{\mathbf z}=\mathbf x-i\,\mathbf y$, với số phức liên hợp. Hai số ấy khác nhau, nên hai cú đẩy vuông góc, như ta đã thấy ở truyện trước:

$$0=\langle\overline{\mathbf z},\mathbf z\rangle=\|\mathbf x\|^2-\|\mathbf y\|^2+2i\,\langle\mathbf x,\mathbf y\rangle.$$

Một số phức chỉ bằng $0$ khi cả hai phần của nó bằng $0$. Phần thực nói rằng hai độ dài bằng nhau, phần kia nói rằng góc là góc vuông.

Nếu số của $\mathbf z$ là $a-ib$ thì hai dòng trên thành $T\mathbf x=a\mathbf x+b\mathbf y$ và $T\mathbf y=-b\mathbf x+a\mathbf y$. Do đó khối ấy là $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$. Nó vừa quay mặt phẳng vừa kéo giãn đều theo mọi hướng, và hai số phức của nó là $a+ib$ và $a-ib$.

Phần vuông góc với một mặt phẳng như thế cũng được máy giữ nguyên. Máy bạn giữ nguyên đường của $\mathbf z$ và của $\overline{\mathbf z}$, nên nó giữ nguyên mặt phẳng, và phần còn lại lý luận y như với một đường. Phần vuông góc ấy là một máy chuẩn tắc nhỏ hơn, và ta cứ thế làm tiếp. Cuối cùng, máy chuẩn tắc thực nào cũng rời ra thành những đường thẳng và những mặt phẳng. Trên mỗi đường thẳng, nó nhân với một số thực, số này có thể âm hoặc bằng $0$.

![Hình 5. Trong một bộ gá tốt, một máy chuẩn tắc năm mặt số có thể trông như thế này: một đường thẳng và hai mặt phẳng.](figs/05-vi.svg)

::: {.verse}
**Thanh thứ nhất**

| Còi vang chín giờ sáng,
| Hai em tôi nắm tay.
| Nhịp quay một phần ba,
| Ba nhịp lại về đây.
|
| Tôi đứng thẳng ở giữa,
| Hai em lượn hai bên.
| Cả phôi đều chuyển động,
| Riêng đường tôi đứng yên.
:::

## Quả trứng mang số của đường tròn

Bấy giờ Oliver gom hết những phôi có hai số $1+i$ và $1-i$ vào một thùng, vì chúng cùng số thì là một thứ. Có hai cái.

$$N=\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad E=\begin{pmatrix}2&-2\\1&0\end{pmatrix}.$$

Quả là chúng cùng số. Ở cả hai, đường chéo chính có tổng $2$ và định thức bằng $2$, nên cả hai có chung phương trình $x^2-2x+2=0$. Bác thợ tiện cho qua mỗi máy một cái vòng đệm tròn. Cái thứ nhất ra vẫn tròn, to hơn và xoay đi nửa góc vuông. Cái thứ hai ra vừa dài vừa hẹp. "Quả trứng," Oliver bảo. Nói cho đúng thì đó là một hình elip.

![Hình 6. Đường tròn gồm các cú đẩy dài 1 (nét đứt) và các câu trả lời của N, của E. Các chấm tương ứng với nhau.](figs/06-vi.svg)

| Cú đẩy | Bình phương độ dài của nó | Câu trả lời của $N$, bình phương độ dài | Câu trả lời của $E$, bình phương độ dài |
|---|---:|---:|---:|
| (1, 0) | 1 | 2 | 5 |
| (1, 1) | 2 | 4 | 1 |
| (−1, 1) | 2 | 4 | 17 |

Cỗ máy $N$ làm bình phương nào cũng lớn gấp đôi. Cỗ máy $E$ kéo dài cú đẩy này lại rút ngắn cú đẩy kia, nên dù đặt trên bộ gá vuông góc nào nó cũng không phải là phép quay kèm kéo giãn. Nó chưa bao giờ có dấu phấn: tại $(1,0)$ máy bạn của nó trả lời $(2,-2)$, có bình phương độ dài $8$ chứ không phải $5$. Với máy chuẩn tắc, các con số kể hết máy làm gì. Với những máy khác, chúng chỉ kể một phần.

"Ai lại vặn ê cu vào quả trứng," bác thợ tiện nói rồi cất thùng đi.

## Con đường đã đi

![Hình 7. Một máy chuẩn tắc thực rời ra thành các đường thẳng và các mặt phẳng.](figs/07-vi.svg)

Ba cái đinh còn dạy thêm một điều. Đem ba thứ chia thành từng cặp thì thừa ra một. Cho nên máy chuẩn tắc có ba mặt số bao giờ cũng có ít nhất một đường. Bây giờ lấy một phép quay của không gian. Nó giữ mọi độ dài, và định thức của nó là $1$, vì nó không phải là gương. Trước hết giả sử nó có một mặt phẳng và một đường. Khối của mặt phẳng là một phép quay, có định thức $1$, nên đường kia phải có số $1$. Nếu không thì nó có ba đường. Mỗi đường mang số $1$ hoặc $-1$, mà tích ba số là $1$, nên có hai số $-1$ hoặc không có số nào, và ít nhất một số là $1$. Cả hai trường hợp đều có một đường mà trên đó không gì động đậy. Cứ lăn một quả bóng suốt cả ngày rồi đặt nó về chỗ cũ, thế nào cũng có hai điểm đối nhau nằm đúng nơi chúng nằm lúc sáng.

Bác thợ tiện treo mũ lên. Rồi bác kéo từ gầm bàn thợ ra một cái thùng, trong đó có ba phôi có dấu, cùng một bộ. Trà thì bác chỉ còn đủ cho một lần gá. Một bộ gá có thể hợp với cả ba cỗ máy không?

## Bí mật toán học

> **Dạng khối trên trường số thực:** cho $T$ là toán tử chuẩn tắc trên một không gian tích vô hướng thực hữu hạn chiều. Khi ấy có một cơ sở trực chuẩn mà theo đó ma trận của $T$ chỉ gồm các khối trên đường chéo chính. Mỗi khối là một trị riêng thực, cỡ $1$, hoặc là một khối $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ với $b>0$, cỡ $2$. Các trị riêng của khối này là $a+ib$ và $a-ib$.
>
> **Quay và kéo giãn:** $\begin{pmatrix}a&-b\\b&a\end{pmatrix}=r\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ với $r=\sqrt{a^2+b^2}$.
>
> **Phần còn lại cũng được giữ nguyên:** nếu $T$ chuẩn tắc giữ nguyên đường của $\mathbf u$ thì nó cũng giữ nguyên không gian con gồm mọi vector trực giao với $\mathbf u$. Với một mặt phẳng mà cả $T$ lẫn $T^{*}$ đều giữ nguyên thì cũng vậy.
>
> **Định lý Euler:** mọi ma trận trực giao $3\times3$ có định thức $1$ đều có trị riêng $1$. Vậy nó là phép quay quanh một trục.

| Ma trận thực | Khối cỡ 1 | Khối cỡ 2 |
|---|---|---|
| đối xứng | số thực bất kỳ | không có |
| phản đối xứng, $A^{T}=-A$ | chỉ có $0$ | phép quay góc vuông kèm kéo giãn, $a=0$ |
| trực giao, $A^{T}A=I$ | chỉ có $1$ và $-1$ | phép quay không kéo giãn, $a^2+b^2=1$ |

Cách đọc các ký hiệu: $\theta$ là góc quay và $r$ là hệ số kéo giãn. $A^{T}$ là $A$ với hàng đổi thành cột, và với ma trận thực thì đó chính là ma trận liên hợp. Do đó "phản đối xứng" là tên của máy phản tự liên hợp khi tấm biển chỉ có số thực. Định thức của phép quay là $1$, của phép soi gương là $-1$. Nếu $b$ bằng $0$ thì khối ấy là hai đường có cùng một số, còn nếu $b$ âm thì ta đổi chỗ hai thanh cho nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường máy giữ nguyên | Ba chiếc mũ giống nhau trên ba cái đinh | Thanh thứ nhất |
| Mặt phẳng máy giữ nguyên | Tổng vẫn bằng 0 | Phần còn lại là một cỗ máy nhỏ hơn |
| Một đường phức là hai thanh thực | Hai thanh dài bằng nhau, vuông góc | Đi từ số phức về hình thực |
| Cùng số mà khác máy | Vòng đệm và quả trứng | Phải hỏi dấu phấn trước |
| Thừa ra một | Ba thứ chia thành cặp | Phép quay nào của không gian cũng có trục |

## Thử nghĩ xem

1. Một máy chuẩn tắc thực có ba mặt số và các số $2$, $1+i$, $1-i$. Hãy viết tấm biển của nó theo một bộ gá tốt. Nó đối xứng, phản đối xứng hay trực giao?
2. Vì sao mọi máy phản đối xứng có ba mặt số đều đưa một cú đẩy khác vector 0 nào đó về vector 0?
3. Cỗ máy $\frac13\begin{pmatrix}2&-1&2\\2&2&-1\\-1&2&2\end{pmatrix}$ giữ nguyên $(1,1,1)$ và mọi độ dài. Nó quay mặt phẳng đi một góc bao nhiêu? Hãy đi theo cú đẩy $(2,-1,-1)$. Hai nhịp của nó làm được gì?

::: {.answers}
**Lời giải.** 1. Một khối $2$ và một khối $\begin{pmatrix}1&-1\\1&1\end{pmatrix}$. Nó không thuộc loại nào trong ba loại: có số không thực nên không đối xứng, có khối $2$ nên không phản đối xứng, kéo dài thanh thứ nhất nên không trực giao. 2. Ba là số lẻ nên có ít nhất một khối cỡ $1$, và ở máy phản đối xứng thì khối ấy là $0$. 3. Cú đẩy đến $(1,1,-2)$. Tích vô hướng với $(2,-1,-1)$ là $2-1+2=3$, và $\frac36=\frac12$, nên góc là $60$ độ. Hai nhịp quay $120$ độ. Nhịp thứ hai đưa đến $(-1,2,-1)$, nên hai nhịp của nó bằng một nhịp của cỗ máy buộc vào ba cái đinh.
:::

## Ghi chú lịch sử

**Người ghép hai phép quay.** Leonhard Euler đã chỉ ra rằng mỗi phép quay của không gian đều có một trục. Còn quay một lần rồi quay tiếp quanh một trục khác thì được gì vẫn là câu hỏi khó: hẳn phải có một trục mới và một góc mới, nhưng là trục nào, góc nào? Năm 1840 Olinde Rodrigues công bố công thức trả lời, tìm ra hoàn toàn bằng hình học. Ông vốn làm nghề ngân hàng. Đưa vào công thức của ông hai trục và hai góc thì nó cho ra trục thứ ba và góc thứ ba.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Olinde Rodrigues", MacTutor History of Mathematics.*
