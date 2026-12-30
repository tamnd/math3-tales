---
title: Bản hòa tấu của những phương vuông góc
form: 2
quote: "Tôi cũng muốn theo nhịp cái thìa lắm, nhưng tôi đang phải theo hai nhịp cùng một lúc rồi."
by: "Ấm trà nâu, thưa với nhạc trưởng"
---

Suốt sáng thứ tư, Oliver cầm chiếc thìa gỗ chỉ huy hai ấm trà, còn hai ấm trà thì chẳng thèm để ý đến cậu. Ông Frederick đã thả cho chúng chạy trên đường ray trong xưởng gốm: ấm nâu được kéo sang phải một bước, ấm xanh đứng đúng vạch. Từ lúc ấy chúng chạy tới chạy lui không nghỉ. Ấm nâu lắc thật rộng, rồi hẹp dần. Lúc nó gần như đứng im thì ấm xanh lại chạy hăng nhất, và lát sau thì ngược lại.

Alice ngồi bên đường ray, ghi vị trí của hai ấm. Cô ghi kín ba trang mà không có dòng nào lặp lại.

![Hình 1. Hai ấm trà sau khi xuất phát từ (1; 0). Đường kẻ giữa mỗi dải là vạch. Không đoạn nào của hai đường cong lặp lại y nguyên.](figs/01-vi.svg)

Oliver nghĩ mình gặp phải hai nhạc công tồi: ấm nâu chơi một khúc, ấm xanh chơi một khúc khác, và cả hai đều không biết giữ nhịp. Cậu chỉ huy mỗi ấm bằng một chiếc thìa riêng. Vẫn không ăn thua. Trong mớ lộn xộn này có trật tự nào không, và phải nhìn vào đâu mới thấy?

## Hai cách xuất phát dễ theo dõi

Ở truyện trước, có hai cú đẩy được lò xo trả lời thẳng. Cú đẩy $(1;1)$ được đáp bằng $1$ lần chính nó, cú đẩy $(1;-1)$ được đáp bằng $3$ lần chính nó. Ma trận của lò xo vẫn là

$$K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$$

Alice giữ hai ấm lại, kéo cả hai sang phải một bước rồi buông tay. Chúng cùng chạy sang trái, cùng chạy về, như hai người khiêng chung một chiếc thang. Lần sau cô kéo chúng lại gần nhau, mỗi ấm một bước. Lần này chúng tách ra rồi lại nhập vào, ấm này là ảnh trong gương của ấm kia, và chạy nhanh hơn lần trước.

Vì sao hai cách xuất phát này gọn gàng như vậy? Hai chiếc xe nặng bằng nhau, và trong truyện này không có ma sát. Lời đáp nằm trên cùng đường thẳng với cú đẩy, nên lò xo kéo hai ấm về dọc theo chính đường ấy. Không có gì lôi chúng ra khỏi đường, và chúng ở lại đó. Nếu một xe nặng, một xe nhẹ thì cùng một lực lại làm xe này chạy nhiều hơn xe kia, và $(1;1)$ hết gọn gàng. Lò xo kéo mạnh gấp ba thì chuyển động nhanh hơn, nhưng không nhanh gấp ba. Hai ấm đi cùng nhau lắc một lượt thì hai ấm đi ngược nhau đã lắc $\sqrt3\approx1{,}73$ lượt. Muốn hiểu vì sao, hãy tưởng tượng một đoạn phim quay lần lắc chậm, rồi chiếu nhanh gấp $\sqrt3$ lần. Tốc độ nào cũng lớn gấp $\sqrt3$, mà thời gian để đổi tốc độ lại ngắn đi $\sqrt3$ lần. Muốn vậy phải có lực lớn gấp $\sqrt3\cdot\sqrt3=3$ lần.

| Xuất phát | Hai ấm trà làm gì | Trị riêng $\lambda$ | Số lượt lắc trong cùng thời gian, $\sqrt\lambda$ |
|---|---|---|---|
| $(1;1)$ | Đi cùng nhau | $1$ | $1$ |
| $(1;-1)$ | Một ấm sang phải, một ấm sang trái | $3$ | $1{,}73$ |

Vậy là có hai khúc nhạc thật. Có điều không phải ấm nâu giữ một khúc và ấm xanh giữ khúc kia. Khúc nào cũng cần cả hai ấm mới chơi được.

## Mớ lộn xộn là một tổng

Lần xuất phát gây ra mọi rắc rối là $(1;0)$. Alice viết lại như sau:

$$(1;0)=\left(\tfrac12;\tfrac12\right)+\left(\tfrac12;-\tfrac12\right)$$

Trong đó có nửa bước của khúc chậm và nửa bước của khúc nhanh. Ma trận nào cũng vậy: đẩy bằng một tổng thì lời đáp là tổng của hai lời đáp. Vì thế mỗi khúc cứ chơi tiếp như thể không có khúc kia, còn mắt ta thì thấy cả hai cùng lúc. Khi hai khúc cùng đưa một ấm về một phía, ấm ấy lắc rất rộng. Khi hai khúc đưa nó về hai phía ngược nhau, nó gần như đứng im.

![Hình 2. Khúc chậm đưa hai ấm về cùng một phía, khúc nhanh đưa hai ấm về hai phía ngược nhau. Ấm nâu là tổng của hai đường cong, ấm xanh là hiệu của chúng.](figs/02-vi.svg)

Không phân số nào bằng $\sqrt3$. Vì vậy hai khúc nhạc không bao giờ cùng trở về đúng chỗ xuất phát vào một lúc, và ba trang giấy của Alice không có dòng nào lặp lại. Oliver cất hai chiếc thìa đi rồi làm một bài thơ về sự nghiệp của mình.

::: {.verse}
**Nhạc trưởng**

| Tay thìa gỗ vung cao,
| Tôi chào rồi bắt nhịp.
| Hai ấm chạy ào ào,
| Có ai mà theo kịp.
|
| Lúc xô về một phía,
| Lúc mỗi đứa một phương.
| Nghe như rơi cả rổ
| Thìa nĩa xuống mặt đường.
|
| Cất thìa đi mà lắng,
| Hai khúc nhạc hiện ra:
| Khúc chậm khi cùng bước,
| Khúc nhanh: gần, lại xa.
:::

## Chỉ cần hai cái bóng

Xuất phát từ chỗ khác thì cũng phải hỏi như vậy: trong đó có bao nhiêu phần của mỗi khúc? Lấy cú đẩy $\mathbf x=(3;1)$. Vẽ đường thẳng của hai vector riêng, rồi cho mũi tên đổ **bóng** vuông góc xuống từng đường. Sách giáo khoa gọi cái bóng này là hình chiếu vuông góc. Để tìm một cái bóng, ta nhân vô hướng $\mathbf x$ với phương của đường, rồi chia cho tích của phương ấy với chính nó, như trong truyện 10.4, *Cái bóng của ngọn tháp*:

| Đường | $\mathbf x$ nhân với phương | Phương nhân với chính nó | Cái bóng |
|---|---|---|---|
| $(1;1)$ | $3\cdot1+1\cdot1=4$ | $2$ | $\tfrac42\cdot(1;1)=(2;2)$ |
| $(1;-1)$ | $3\cdot1-1\cdot1=2$ | $2$ | $\tfrac22\cdot(1;-1)=(1;-1)$ |

Đặt hai cái bóng nối đuôi nhau, ta về lại đúng $(3;1)$.

![Hình 3. Mũi tên (3; 1) và hai cái bóng trên hai đường. Ghép hai cái bóng lại thì được cả mũi tên.](figs/03-vi.svg)

Ta không phải giải hệ phương trình nào. Nhưng làm được vậy là nhờ hai đường vuông góc. Khi đó một bước đi dọc đường này không đổ bóng lên đường kia, nên không có gì bị tính hai lần. Oliver thử với ma trận $B$ ở truyện trước, có hai đường cắt nhau $45$ độ. Bóng của $(3;1)$ trên hai đường ấy là $(3;0)$ và $(1;-1)$, cộng lại thành $(4;0)$. Đó đã là một mũi tên khác.

![Hình 4. Vẫn mũi tên ấy trên hai đường cắt nhau 45 độ. Hai cái bóng cộng lại thành (4; 0), không phải mũi tên ban đầu.](figs/04-vi.svg)

Tìm được những cái bóng đúng rồi thì lời đáp của lò xo rất đơn giản. Mỗi cái bóng nằm sẵn trên đường của một vector riêng, nên chỉ việc nhân với trị riêng của đường ấy.

| Phần của $(3;1)$ | Nhân với | Phần của lời đáp |
|---|---|---|
| $(2;2)$ | $1$ | $(2;2)$ |
| $(1;-1)$ | $3$ | $(3;-3)$ |
| Tổng $(3;1)$ | | $(5;-1)$ |

Nhân thẳng với ma trận cũng ra như vậy: $2\cdot3-1=5$ và $-3+2\cdot1=-1$.

## Đo, kéo giãn, ghép lại

Mũi tên nào cũng làm được như thế, vậy là ta biết ma trận làm gì rồi. Nó làm ba việc nối tiếp nhau, và mỗi việc có một ma trận riêng.

Lấy hai vector riêng với độ dài bằng $1$, viết thành các cột của ma trận $Q$. Đặt hai trị riêng lên đường chéo chính của ma trận $\Lambda$, các chỗ khác đều là số $0$:

$$Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad \Lambda=\begin{pmatrix}1&0\\0&3\end{pmatrix}$$

Đầu tiên là $Q^{\mathsf T}$. Các hàng của nó là hai phương, nên hai phép nhân vô hướng cho biết mỗi cái bóng dài bao nhiêu. Với $(3;1)$, ta được $\tfrac{4}{\sqrt2}\approx2{,}83$ và $\tfrac{2}{\sqrt2}\approx1{,}41$. Tiếp theo, $\Lambda$ nhân mỗi độ dài với trị riêng tương ứng, được $2{,}83$ và $4{,}24$. Cuối cùng, $Q$ đặt $2{,}83$ lên phương thứ nhất, $4{,}24$ lên phương thứ hai rồi ghép lại: $(2;2)+(3;-3)=(5;-1)$. Hãy đọc tích này từ phải sang trái, vì ma trận đứng bên phải làm việc trước:

$$A=Q\Lambda Q^{\mathsf T}$$

![Hình 5. Ba bước với cú đẩy (3; 1). Chỉ bước ở giữa làm thay đổi độ dài của hai cái bóng. Hai độ dài ghi ở dưới mỗi bước.](figs/05-vi.svg)

Trong tích này, $Q^{\mathsf T}$ xóa đi đúng những gì $Q$ làm. Bình thường, tìm một ma trận xóa được việc của ma trận khác là chuyện vất vả. Ở đây chỉ cần viết hàng thành cột, cũng lại nhờ góc vuông và độ dài $1$. Ma trận có các cột như vậy gọi là **ma trận trực giao**.

## Vì sao lần nào cũng được

Hai ấm trà chẳng chứng minh được gì cho năm mươi ấm. Nhưng đã có **định lý phổ**: mọi ma trận đối xứng gồm các số thực đều viết được thành $Q\Lambda Q^{\mathsf T}$, với $Q$ trực giao và $\Lambda$ gồm các số thực. Danh sách những số trong $\Lambda$ gọi là **phổ** của ma trận.

Vì sao lúc nào cũng có đủ các phương vuông góc? Ma trận vuông nào cũng có ít nhất một trị riêng, nếu ta chấp nhận cả những số có $i$. Điều này ta biết từ truyện 8.6, *Mũi tên bước vào thế giới số ảo*. Với ma trận đối xứng, truyện trước cho biết đó là số thực, nên có ít nhất một vector riêng $\mathbf q$ vẽ được ra giấy. Bây giờ hãy xét căn phòng gồm mọi mũi tên vuông góc với $\mathbf q$. Nếu $\mathbf w$ ở trong căn phòng ấy thì lời đáp cho nó cũng ở trong đó:

$$(A\mathbf w)\cdot\mathbf q=\mathbf w\cdot(A\mathbf q)=\lambda\,(\mathbf w\cdot\mathbf q)=0$$

Dấu bằng đầu tiên là quy tắc đổi bên, chỉ ma trận đối xứng mới có. Vậy ma trận không thể đưa mũi tên nào ra khỏi phòng. Căn phòng này kém không gian ban đầu một chiều. Hãy chọn trong phòng những mũi tên dài $1$ vuông góc với nhau làm trục, rồi ghi lại xem ma trận làm gì với chúng. Ta được một ma trận nhỏ hơn. Ma trận ấy lại đối xứng, vì quy tắc đổi bên vẫn đúng với mọi mũi tên trong phòng. Thế là trong phòng lại có một vector riêng nữa, và phía sau là một căn phòng nhỏ hơn. Không gian có bao nhiêu chiều thì sau bấy nhiêu bước, ta tìm đủ các phương.

![Hình 6. Vector riêng q và căn phòng vuông góc với nó. Mũi tên w ở trong phòng thì lời đáp cũng ở trong phòng.](figs/06-vi.svg)

Các ma trận khác thì không được. Phép chuyển vị đảo thứ tự các thừa số trong một tích, như ta đã thấy ở truyện 3.5. Vì thế chuyển vị của $Q\Lambda Q^{\mathsf T}$ lại chính là $Q\Lambda Q^{\mathsf T}$. Thứ gì có dạng này thì phải đối xứng. Ma trận $B$ không đối xứng, nên nó không có cặp vector riêng nào vuông góc.

## Khi hai trị riêng bằng nhau

Bây giờ ông Frederick xếp ba ấm trà thành một vòng tròn. Cứ hai ấm thì có một lò xo nối nhau, và mỗi ấm còn một lò xo nữa buộc vào chiếc cọc của mình. Ma trận của chúng là

$$\begin{pmatrix}3&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}$$

Khi cả ba cùng xoay một chiều, chỉ những lò xo buộc vào cọc bị kéo: phương $(1;1;1)$ có trị riêng $1$. Trị riêng còn lại là $4$, và nó xuất hiện hai lần. Ta thiếu mất một phương chăng? Không, ta có quá nhiều. Lấy một cú đẩy $(a;b;c)$. Số thứ nhất của lời đáp là $3a-b-c$, tức là $4a-(a+b+c)$. Hai số kia cũng vậy. Thế nên cú đẩy nào có ba số cộng lại bằng $0$ cũng được đáp bằng $4$ lần chính nó, và những cú đẩy ấy lấp đầy cả một mặt phẳng.

Giờ thì phải chọn. Hai vector riêng $(1;-1;0)$ và $(1;0;-1)$ có cùng trị riêng, nên chẳng có gì buộc chúng phải vuông góc, và quả thật chúng tạo với nhau một góc $60$ độ. Nhưng trong mặt phẳng này, mũi tên nào cũng là vector riêng. Cứ giữ mũi tên thứ nhất, rồi lấy $(1;1;-2)$ vuông góc với nó làm mũi tên thứ hai. Định lý phổ không hứa rằng hai vector riêng bạn gặp đầu tiên sẽ vuông góc. Nó chỉ hứa rằng bạn chọn được hai vector vuông góc. Người khác chọn cặp khác thì cũng đúng.

![Hình 7. Bên trái: ba ấm trà xếp thành vòng. Bên phải: mặt phẳng của trị riêng 4, nhìn từ trên xuống. Cặp nét đứt không vuông góc, cặp nét liền thì vuông góc.](figs/07-vi.svg)

## Một ma trận, hai cái bóng

Còn một cách nói cuối cùng, và là cách ngắn nhất. Việc "lấy bóng trên đường $(1;1)$" cũng là một ma trận, việc lấy bóng trên đường $(1;-1)$ cũng vậy. Ma trận của lò xo gồm một lần bóng thứ nhất cộng ba lần bóng thứ hai:

$$\begin{pmatrix}2&-1\\-1&2\end{pmatrix}=1\cdot\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&\tfrac12\end{pmatrix}+3\cdot\begin{pmatrix}\tfrac12&-\tfrac12\\-\tfrac12&\tfrac12\end{pmatrix}$$

![Hình 8. Ma trận của lò xo bằng một lần cái bóng thứ nhất cộng ba lần cái bóng thứ hai.](figs/08-vi.svg)

Bóng của một cái bóng vẫn là chính nó. Còn cái bóng nằm trên đường này thì không đổ bóng lên đường kia. Vì thế, cho ma trận của lò xo tác động bao nhiêu lần thì cũng chỉ hai con số thay đổi. Mười lần liên tiếp cho $1^{10}=1$ và $3^{10}=59\,049$. Đặt hai số này vào chỗ của $1$ và $3$ trong tổng ở trên. Góc trên bên trái thành $1\cdot\tfrac12+59\,049\cdot\tfrac12=29\,525$, và ô bên cạnh thành $1\cdot\tfrac12-59\,049\cdot\tfrac12=-29\,524$:

$$K^{10}=\begin{pmatrix}29\,525&-29\,524\\-29\,524&29\,525\end{pmatrix}$$

| Bạn cần gì | Làm gì với mỗi trị riêng |
|---|---|
| Ma trận tác động mười lần liên tiếp | Thay $\lambda$ bằng $\lambda^{10}$ |
| Từ lời đáp tìm lại cú đẩy | Thay $\lambda$ bằng $1/\lambda$, nếu không có $\lambda$ nào bằng $0$ |
| Mỗi khúc nhạc nhanh bao nhiêu | Tính $\sqrt\lambda$ |

Các kỹ sư làm như vậy với cầu và nhà cửa. Dầm cầu, dầm nhà thật ra cũng là những chiếc lò xo rất cứng. Các phần của cây cầu không nặng bằng nhau, nên trước hết người ta đưa khối lượng vào ma trận, và ma trận vẫn đối xứng. Sau đó các trị riêng cho biết những khúc nhạc của cây cầu, để xem gió hay một đoàn người đi đều bước có chạm phải khúc nào không.

## Con đường đã đi

![Hình 9. Từ ma trận đối xứng đến tổng của những cái bóng. Dòng đầu mỗi ô là sự vật, dòng sau là điều ta biết về nó.](figs/09-vi.svg)

Vậy là trong mớ lộn xộn có trật tự. Nhìn từng ấm một thì không thấy, phải nhìn dọc theo hai đường vuông góc mới thấy. Oliver làm thêm một bài thơ, đề tặng ban nhạc.

::: {.verse}
**Cách tách một mũi tên**

| Hai đường vuông góc cắt ngang,
| Mũi tên ngả bóng, đôi đàng một lần.
| Trị riêng co giãn từng phần,
| Bóng ai nấy kéo, chẳng cần hỏi ai.
| Rồi đem ghép lại cả hai,
| Thành lời đáp đủ, không sai chút nào.
| Mười lần nhân có là bao:
| Lũy thừa hai số, ghép vào là xong.
:::

Tiết mục cuối, Alice cho hai ấm xuất phát từ $(1;1)$. Chúng cùng lướt sang trái, cùng lướt sang phải, đúng theo chiếc thìa, và Oliver cúi chào khắp bốn phía. Ông Frederick không vỗ tay. Ông đã gỡ tờ giấy ghi ma trận ra khỏi đường ray, xoay tới xoay lui, soi lên cửa sổ, rồi miết ngón cái dọc mép giấy, như vẫn làm với một chiếc bát mới gặp lần đầu. Ông đang tìm hình dáng của nó. Một bảng số thì có hình dáng không?

## Bí mật toán học

> **Định lý phổ.** Cho $A$ là ma trận cỡ $n\times n$ gồm các số thực. $A$ đối xứng khi và chỉ khi có một ma trận trực giao $Q$ và một ma trận chéo $\Lambda$ gồm các số thực sao cho
> $$A=Q\Lambda Q^{\mathsf T}$$
> Các cột $\mathbf q_1,\dots,\mathbf q_n$ của $Q$ là những vector riêng có độ dài $1$, đôi một vuông góc. Trên đường chéo chính của $\Lambda$ là các trị riêng $\lambda_1,\dots,\lambda_n$ theo cùng thứ tự.
>
> **Viết thành tổng các hình chiếu.** $A=\lambda_1\,\mathbf q_1\mathbf q_1^{\mathsf T}+\dots+\lambda_n\,\mathbf q_n\mathbf q_n^{\mathsf T}$, trong đó $\mathbf q_i\mathbf q_i^{\mathsf T}\mathbf x$ là hình chiếu (cái bóng) của $\mathbf x$ trên đường thẳng của $\mathbf q_i$.
>
> **Lũy thừa.** $A^k=Q\Lambda^kQ^{\mathsf T}$ với $k=1,2,3,\dots$

$\Lambda$ là dạng viết hoa của chữ Hy Lạp $\lambda$, đọc là lam-đa. Số $n$ cho biết ma trận có bao nhiêu hàng và bao nhiêu cột. Ma trận chéo là ma trận mà mọi số ngoài đường chéo chính đều bằng $0$. Một cột nhân với một hàng, như $\mathbf q_1\mathbf q_1^{\mathsf T}$, cho cả một ma trận. Nếu có những trị riêng bằng nhau thì có nhiều cách chọn $Q$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một khúc nhạc | Hai ấm trà đi cùng nhau | Nhìn từng chuyển động đơn giản |
| Tách bằng bóng | Mũi tên trên hai đường vuông góc | Tìm mỗi phần bằng một phép nhân vô hướng |
| $A=Q\Lambda Q^{\mathsf T}$ | Đo, kéo giãn, ghép lại | Hiểu mọi ma trận đối xứng |
| Vì sao luôn làm được | Căn phòng không mũi tên nào ra khỏi | Tìm lần lượt từng phương |
| Trị riêng bằng nhau | Cả một mặt phẳng toàn vector riêng | Chọn một cặp vuông góc |
| Tổng của những cái bóng | Hai bảng nhỏ cộng thành một | Tính lũy thừa và độ nhanh của mỗi khúc |

## Thử nghĩ xem

1. Tách cú đẩy $(4;2)$ thành hai cái bóng trên hai đường $(1;1)$ và $(1;-1)$. Lò xo trả lời ra sao?
2. Phải cho hai ấm xuất phát thế nào để chỉ còn khúc nhanh?
3. Một ma trận cỡ $2\times2$ có vector riêng $(1;0)$ với trị riêng $5$, và vector riêng $(1;2)$ cũng với trị riêng $5$. Ma trận ấy có đối xứng không?

::: {.answers}
**Lời giải.** 1. Hai cái bóng là $(3;3)$ và $(1;-1)$. Lời đáp là $(3;3)+3\cdot(1;-1)=(6;0)$. 2. Kéo hai ấm đi những đoạn dài bằng nhau, một ấm sang phải, một ấm sang trái, chẳng hạn $(1;-1)$. Khi đó lúc xuất phát không có chút nào của khúc chậm. 3. Có. Hai mũi tên khác phương mà cùng trị riêng, nên mọi mũi tên trong mặt phẳng đều được nhân với $5$. Ma trận ấy là $\begin{pmatrix}5&0\\0&5\end{pmatrix}$. Hai mũi tên đã cho không vuông góc, và khi các trị riêng bằng nhau thì chúng không bắt buộc phải vuông góc.
:::

## Ghi chú lịch sử

**Một chữ đến từ ánh sáng.** Newton dùng chữ "spectrum" để gọi dải màu ông thu được từ một tia sáng. Năm 1671 ông viết rằng khi so chiều dài với chiều rộng của dải màu ấy, ông thấy nó dài gấp khoảng năm lần. Năm 1906, David Hilbert dùng chữ "Spektrum" trong một công trình về dạng toàn phương, mà dạng toàn phương chính là đề tài của truyện sau. Trong tiếng Anh, chữ này xuất hiện năm 1911, ở một bài báo của Anna Johnson Pell. Hilbert không nói ông lấy chữ ấy từ đâu. Nhà nghiên cứu lịch sử Jean Dieudonné cho rằng nó đến từ một bài báo của Wilhelm Wirtinger, người đã nghĩ đến quang phổ của các phân tử.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục "Spectrum" do John Aldrich viết, MacTutor, Đại học St Andrews.*

**Âm nhạc trong một tấm kim loại.** Năm 1808, nhà vật lý Ernst Chladni đến Paris và cho mọi người xem những tấm mỏng rung động ra sao. Sau đó Học viện Pháp (Institut de France) treo giải cho ai tìm được lý thuyết toán học về các mặt đàn hồi. Phần lớn các nhà toán học không thử. Sophie Germain theo đuổi bài toán nhiều năm, gửi bài hết lần này đến lần khác, và được giải ở lần thứ ba, trong cuộc thi năm 1815. Phần thưởng là một huy chương bằng một kilôgam vàng. Bà không đến dự lễ trao giải.

*Nguồn: MacTutor, Đại học St Andrews, tiểu sử Sophie Germain.*
