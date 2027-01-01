---
title: Điểm cao nhất trên vành
form: 2
quote: "Xin đừng đánh thức dụng cụ đo."
by: "Một tấm bìa nhỏ, dựng cạnh một con mèo"
---

Chẳng ai hỏi ý kiến con mèo. Euclid lông đen, không thuộc bộ phận nào của Xưởng Tối, và nó vào căn phòng có tiếng vọng chỉ vì ở đó có một cái trống cũ, rộng bằng cái bàn con và ấm hơi đèn.

Trống đã mất mặt da, chỉ còn cái vành. Vành trống lại nhấp nhô như vành mũ vừa bị ai ngồi lên. Giáo sư Abel già bảo người ta cố ý làm như vậy. Tính từ tâm trống, ở mỗi hướng cái vành cao đúng bằng con số mà một tấm biển quy định. Cô bé Alice muốn biết vì sao lại là những độ cao ấy, nên xin xem tấm biển. Oliver thì muốn đo xong trước, nên xin mượn cái thước dây có chia theo gang tay.

## Mỗi hướng một độ cao

Tấm biển là một ma trận. Nó nhận một cú đẩy, ở đây là một cặp số, và trả lời bằng một cú đẩy khác:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

Lấy một cú đẩy dài $1$, tức là một mũi tên đi từ tâm trống ra đến vành. Cho tấm biển trả lời, rồi hỏi câu trả lời đi cùng hướng với cú đẩy được bao nhiêu. Đó là tích vô hướng của cú đẩy và câu trả lời: nhân hai số đầu với nhau, nhân hai số sau với nhau, rồi cộng lại. Với cú đẩy $(0{,}6;\ 0{,}8)$, câu trả lời là $(2;\ 2{,}2)$, và $0{,}6\cdot2+0{,}8\cdot2{,}2=2{,}96$. Vậy ở chỗ ấy vành trống cách sàn $2{,}96$ gang. Với $\mathbf x=(x;y)$, độ cao là

$$\mathbf x^{\mathsf T}A\,\mathbf x=2x^2+2xy+2y^2$$

Oliver đo ở bốn chỗ mà thợ mộc nào cũng sẽ chọn: bên phải, phía sau, bên trái, phía trước. Ở $(1;0)$ cậu đọc được $2$, ở $(0;1)$ cũng $2$, hai chỗ đối diện lại $2$ và $2$. Cậu tuyên bố vành trống phẳng, và độ cao chính là số trên đường chéo chính. Cậu ghi câu ấy vào một tấm bìa.

Đúng lúc đó Euclid nhảy lên vành và đi một vòng. Giữa chỗ đo thứ nhất và chỗ đo thứ hai, nó phải leo lên rồi lại xuống. Giữa chỗ thứ hai và chỗ thứ ba, nó xuống thấp hơn mọi chỗ đo rồi lại lên. Đi hết một vòng, nó quay lại chỗ nằm chính giữa bên phải và phía sau, xoay mình ba lượt, nằm xuống rồi ngủ.

![Hình 1. Vành trống nhìn từ bên cạnh. Ở bốn chỗ đo nó cao 2. Con mèo nằm ở độ cao 3.](figs/01-vi.svg)

| Cú đẩy tới vành | Câu trả lời của tấm biển | Độ cao |
|---|---|---:|
| $(1;\ 0)$ | $(2;\ 1)$ | 2 |
| $(0{,}6;\ 0{,}8)$ | $(2;\ 2{,}2)$ | 2,96 |
| $(0;\ 1)$ | $(1;\ 2)$ | 2 |
| $(-0{,}6;\ 0{,}8)$ | $(-0{,}4;\ 1)$ | 1,04 |
| $(-0{,}8;\ 0{,}6)$ | $(-1;\ 0{,}4)$ | 1,04 |

![Hình 2. Độ cao suốt một vòng, tính theo góc của cú đẩy. Các chấm là các dòng của bảng.](figs/02-vi.svg)

Hình vẽ có hai điều cần giải thích. Vì sao chỗ cao nhất lại ở góc $45$ độ, nơi chẳng ai đo? Và vì sao nó cao đúng $3$, còn chỗ thấp nhất đúng $1$?

## Độ cao là một trung bình

Có hai cú đẩy mà tấm biển không làm đổi phương. Nó biến $(1;1)$ thành $(3;3)$ và để $(1;-1)$ nguyên là $(1;-1)$. Vậy đó là hai vector riêng, với trị riêng $3$ và $1$. Hai vector ấy vuông góc với nhau, và không phải do tình cờ. Tấm biển này đối xứng, nghĩa là đọc hàng thứ $i$ từ trái sang hay đọc cột thứ $i$ từ trên xuống thì cũng ra đúng một dãy số. Với mọi tấm biển đối xứng gồm các số thực, luôn có đủ vector riêng vuông góc với nhau để làm trục tọa độ. Đó là định lý phổ ở Chương 9.

Vậy ta hãy đo mỗi cú đẩy theo hai trục ấy. Cú đẩy dài $1$ có phần $a$ dọc theo trục thứ nhất, phần $b$ dọc theo trục thứ hai, và $a^2+b^2=1$ theo định lý Pythagoras. Tấm biển làm phần thứ nhất lớn gấp $3$ và giữ nguyên phần thứ hai. Hai trục vuông góc nên trong tích vô hướng, hai phần không lẫn vào nhau. Độ cao là

$$3a^2+1b^2\qquad\text{với}\quad a^2+b^2=1$$

Đây là trung bình của hai trị riêng, trong đó $3$ có trọng số $a^2$ và $1$ có trọng số $b^2$. Hãy lấy $(0{,}6;\ 0{,}8)$. Phần của nó dọc theo trục thứ nhất là tích vô hướng với mũi tên dài $1$ trên trục ấy, tức là $(1;1)$ chia cho $\sqrt2$. Ta được $a=\frac{0{,}6+0{,}8}{\sqrt2}$ và $a^2=\frac{1{,}96}2=0{,}98$. Vậy $b^2=0{,}02$, và $3\cdot0{,}98+1\cdot0{,}02=2{,}96$, khớp với thước dây.

![Hình 3. Cái trống nhìn từ trên xuống. Hai trục mới đi qua những chỗ cao nhất và thấp nhất, và cú đẩy (0,6; 0,8) được chia thành hai phần dọc theo chúng.](figs/03-vi.svg)

Trung bình thì không bao giờ vượt quá số lớn nhất và không bao giờ kém số nhỏ nhất. Nó chỉ chạm tới $3$ khi toàn bộ trọng số dồn vào đó, tức là chỉ ở vector riêng. Độ cao tại một cú đẩy gọi là **thương Rayleigh**. Nếu cú đẩy không dài $1$ thì lấy $\mathbf x^{\mathsf T}A\mathbf x$ chia cho $\mathbf x^{\mathsf T}\mathbf x$. Với mọi tấm biển đối xứng, giá trị lớn nhất của nó là trị riêng lớn nhất, giá trị nhỏ nhất của nó là trị riêng nhỏ nhất. Con mèo đã đo được một trị riêng, rồi ngủ luôn trên đó.

Điều này dùng được ngay. Mỗi cú đẩy cho ta một con số mà trị riêng lớn nhất không thể nhỏ hơn. Nhờ $(0{,}6;\ 0{,}8)$, ta biết $2{,}96\le\lambda_1$ mà chẳng cần phương trình nào. Ta còn leo lên được nữa: lấy câu trả lời của tấm biển làm cú đẩy tiếp theo. Từ $(1;0)$ cao $2$, ta đến $(2;1)$, cao $\frac{2\cdot4+2\cdot2+2\cdot1}{5}=2{,}8$. Cú đẩy tiếp theo là $(5;4)$, cao $\frac{122}{41}$, chừng $2{,}98$. Mỗi bước làm phần dọc theo trục thứ nhất lớn gấp $3$ và để nguyên phần kia. Với tấm biển một triệu hàng, người ta leo dần như thế mà không viết ra đa thức nào cả.

Tấm biển không đối xứng thì hỏng cả. Tấm biển có hai hàng $0$, $1$ và $0$, $0$ cho độ cao $xy$, ở góc $45$ độ thì bằng $\frac12$. Thế mà trị riêng duy nhất của nó là $0$. Mọi vector riêng của nó nằm trên một đường thẳng, nên không có đủ trục để mà lấy trung bình.

## Trị riêng ở giữa

Alice muốn xem một tấm biển có ba mặt số, và giáo sư viết ra một tấm:

$$B=\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}$$

Các trị riêng của nó là $2+\sqrt2$, $2$ và $2-\sqrt2$, tức là chừng $3{,}41$, $2$ và $0{,}59$. Bây giờ các cú đẩy dài $1$ tạo thành một mặt cầu, và mỗi điểm của mặt cầu có một độ cao. Cao nhất là $3{,}41$, thấp nhất là $0{,}59$, cũng nhờ lý lẽ về trung bình. Nhưng làm sao nhìn ra số $2$? Nó chẳng phải là lớn nhất, cũng chẳng phải nhỏ nhất.

Muốn thấy nó thì phải chơi một trò chơi. Hãy cắt mặt cầu bằng một mặt phẳng đi qua tâm. Ta được một đường tròn, một cái vành như vành trống của Euclid. Một đối thủ không ưa gì bạn sẽ chọn điểm thấp nhất trên vành ấy. Bạn thì được chọn mặt phẳng. Bạn nâng điểm thấp nhất ấy lên cao được đến đâu?

| Mặt phẳng đi qua tâm | Thấp nhất | Cao nhất |
|---|---:|---:|
| Chỉ dùng mặt số thứ nhất và thứ hai | 1 | 3 |
| Chỉ dùng mặt số thứ nhất và thứ ba | 2 | 2 |
| Chứa các vector riêng ứng với $3{,}41$ và $2$ | 2 | 3,41 |
| Chứa các vector riêng ứng với $2$ và $0{,}59$ | 0,59 | 2 |

Nhiều nhất là $2$. Hai dòng trong bảng đạt được số ấy, và không mặt phẳng nào cho hơn. Hãy nhìn mặt phẳng ở dòng cuối. Trên đường tròn của nó, độ cao là trung bình của $2$ và $0{,}59$, nên không chỗ nào vượt quá $2$. Mà hai mặt phẳng cùng đi qua tâm một quả cầu thì luôn gặp nhau, ít nhất là theo một đường thẳng. Vậy mặt phẳng của bạn, dù là mặt phẳng nào, cũng có một điểm trên đường tròn ấy, và ở đó độ cao nhiều nhất là $2$.

![Hình 4. Hai mặt phẳng đi qua tâm cắt mặt cầu theo hai đường tròn. Hai đường tròn luôn gặp nhau, ở đây là tại hai chấm.](figs/04-vi.svg)

Đổi vai cho nhau thì cũng vậy. Nếu bạn được chọn điểm cao nhất, còn đối thủ chọn mặt phẳng, thì đối thủ không ép được nó xuống dưới $2$. Vậy trị riêng ở giữa là số lớn nhất trong các độ cao thấp nhất, và cũng là số nhỏ nhất trong các độ cao cao nhất. Đó là **định lý Courant và Fischer**, đúng với tấm biển đối xứng cỡ nào cũng được.

Với bốn mặt số và trị riêng thứ hai, bạn cũng chọn một mặt phẳng. Các vector riêng thứ $2$, $3$ và $4$ sinh ra một không gian $3$ chiều, và trong đó không độ cao nào vượt quá $\lambda_2$. Trong không gian $4$ chiều, mặt phẳng của bạn và không gian ấy có chung một đường thẳng, vì $2+3$ lớn hơn $4$. Với trị riêng thứ $k$ trong $n$ trị riêng, ta chọn một không gian con $k$ chiều. Nó gặp không gian con sinh bởi các vector riêng từ thứ $k$ đến thứ $n$, vì $k+(n-k+1)$ lớn hơn $n$.

![Hình 5. Độ cao trên bốn đường tròn, từ thấp nhất đến cao nhất. Thanh nào cũng chạm tới vạch số 2, từ trên xuống hoặc từ dưới lên.](figs/05-vi.svg)

## Lần này Oliver đúng

Định lý ấy để làm gì? Nó không nhắc gì đến vector riêng. Nó chỉ nói về độ cao, mà độ cao thì dễ so sánh.

Oliver lại dám lên tiếng. Ở truyện 13.4, một hạt bụi nặng một phần nghìn rơi lên cầu thang và xô các trị riêng của nó đi một phần mười. Khi ấy cậu bảo chút bụi thì nhằm nhò gì. Bây giờ cậu nói lại câu đó, nhưng là về một tấm biển đối xứng, khi đám bụi cũng đối xứng. Lần này cậu đúng, và lý do như sau.

Đem đám bụi $E$ cộng vào tấm biển $A$ thì các độ cao cũng cộng lại: vành mới bằng vành cũ cộng với độ cao của $E$. Độ cao của $E$ là trung bình của các trị riêng của chính nó. Nếu không trị riêng nào của $E$ có cỡ vượt quá $e$ thì không điểm nào trên vành xê dịch quá $e$. Khi ấy điểm thấp nhất của đường tròn nào cũng không xê dịch quá $e$, và điểm cao nhất trong số đó cũng thế. Vậy không trị riêng nào đi xa hơn $e$. Đó là **bất đẳng thức Weyl**.

Thử đặt $0{,}1$ vào cả hai góc. Đám bụi có trị riêng $0{,}1$ và $-0{,}1$, còn tấm biển thành $2$, $1{,}1$ và $1{,}1$, $2$. Các trị riêng của nó là $3{,}1$ và $0{,}9$. Chúng đi đúng một phần mười, và được phép đi đúng chừng ấy. Nhưng phải đo cỡ của đám bụi như đo một tấm biển. Nếu $0{,}1$ rơi vào cả bốn chỗ thì đám bụi có trị riêng $0{,}2$, và số $3$ thành $3{,}2$.

## Khi một mặt số bị che

Giờ ta được thêm một phép so sánh nữa, chẳng tốn công gì. Hãy che mặt số thứ ba của $B$: số của nó luôn là $0$, và câu trả lời của nó không ai đọc. Còn lại chính là tấm biển $A$ của cái trống, với trị riêng $3$ và $1$. Che thêm một mặt số nữa thì còn tấm biển chỉ có một số $2$.

![Hình 6. Các trị riêng khi có ba, hai và một mặt số. Hàng dưới đứng vào các khoảng trống của hàng trên.](figs/06-vi.svg)

Các số ở mỗi hàng nằm giữa các số của hàng trên: $3{,}41\ge3\ge2\ge1\ge0{,}59$. Các cú đẩy có số thứ ba bằng $0$ tạo thành một trong các đường tròn trên mặt cầu, chính là dòng đầu của bảng. Điểm cao nhất của nó không thể cao hơn điểm cao nhất của mặt cầu, cũng không thấp hơn $2$, vì đường tròn nào cũng có điểm cao nhất từ $2$ trở lên. Tương tự, điểm thấp nhất của nó nằm giữa $0{,}59$ và $2$. Đó là **tính xen kẽ của Cauchy**, đúng với mọi tấm biển đối xứng khi ta bỏ đi một hàng cùng với cột mang cùng số thứ tự.

## Con đường đã đi

![Hình 7. Từ một con mèo đến mọi trị riêng của tấm biển đối xứng.](figs/07-vi.svg)

::: {.verse}
**Con mèo đo trống**

| Bốn nơi thước báo bằng nhau:
|     "Vành này phẳng lắm, đo lâu làm gì?"
| Mèo đen lặng lẽ bước đi,
|     Dạo quanh một lượt, tức thì nằm khoanh.
|
| Nó nằm đúng đỉnh của vành,
|     Cao ba gang chẵn, ngon lành ngủ say.
:::

Oliver gạch câu đã viết trên tấm bìa và viết lại một câu lễ phép hơn. Alice thì nhìn chỗ con mèo đang ngủ. Đó là hướng $(1;1)$, cả hai số đều dương. Chỗ thấp nhất ở hướng $(1;-1)$, có một dấu trừ. Còn trên tấm biển thì không có dấu trừ nào. Đó là tình cờ, hay một tấm biển không có dấu trừ hứa hẹn điều gì?

## Bí mật toán học

> **Thương Rayleigh.** Với ma trận thực đối xứng $A$ cỡ $n\times n$ và $\mathbf x\ne\mathbf 0$, đặt $R_A(\mathbf x)=\frac{\mathbf x^{\mathsf T}A\mathbf x}{\mathbf x^{\mathsf T}\mathbf x}$. Đó là một trung bình có trọng số của các trị riêng $\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_n$.
>
> **Courant và Fischer.** Ở đây $S$ chạy qua mọi không gian con có số chiều đã cho, còn $\mathbf x$ chạy qua mọi vector khác $\mathbf 0$ của $S$:
> $$\lambda_k=\max_{\dim S=k}\ \min_{\mathbf x\in S}R_A(\mathbf x)=\min_{\dim S=n-k+1}\ \max_{\mathbf x\in S}R_A(\mathbf x)$$
>
> **Weyl.** Nếu $E$ cũng đối xứng thì $\lvert\lambda_k(A+E)-\lambda_k(A)\rvert\le\lVert E\rVert_2$ với mỗi $k$.
>
> **Tính xen kẽ của Cauchy.** Cho $B$ là ma trận thực đối xứng cỡ $n\times n$, và $A$ là $B$ bỏ đi hàng $i$ và cột $i$. Khi đó
> $$\lambda_1(B)\ge\lambda_1(A)\ge\lambda_2(B)\ge\cdots\ge\lambda_{n-1}(A)\ge\lambda_n(B)$$

Cách đọc các ký hiệu: $\lambda_k(A)$ là trị riêng thứ $k$ của $A$ tính từ trên xuống, các trị riêng bằng nhau vẫn đếm riêng từng số. "Max" theo $S$ rồi "min" theo $\mathbf x$ nghĩa là: với mỗi $S$ tìm giá trị nhỏ nhất, rồi lấy số lớn nhất trong các giá trị ấy. $\lVert E\rVert_2$ là chuẩn ứng với độ dài. Khi $E$ đối xứng, đó là cỡ lớn nhất của một trị riêng.

Trên các số phức, mọi điều trên đúng với ma trận Hermite, tức là ma trận không đổi khi ta đổi hàng thành cột rồi lấy số phức liên hợp. Còn với một ma trận thực $M$ bất kỳ, bình phương độ dài của $M\mathbf x$ là độ cao $\mathbf x^{\mathsf T}M^{\mathsf T}M\mathbf x$. Vì thế câu trả lời dài nhất cho một cú đẩy dài $1$ bằng căn bậc hai của trị riêng lớn nhất của $M^{\mathsf T}M$, như truyện 13.1 đã nói.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thương Rayleigh | Độ cao của vành ở mỗi hướng | Hỏi tấm biển lấy một con số |
| Trung bình có trọng số | Con mèo ở chỗ cao nhất | Tìm trị riêng lớn nhất và nhỏ nhất |
| Courant và Fischer | Bạn chọn mặt phẳng, đối thủ chọn điểm thấp nhất | Với tới các trị riêng ở giữa |
| Weyl | Lớp bụi nâng mỗi điểm lên một chút | Biết trị riêng của tấm biển đối xứng đứng vững |
| Tính xen kẽ | Hàng dưới đứng vào chỗ trống của hàng trên | Biết về cả tấm nhờ một mảnh |
| Không đối xứng | Độ cao $\frac12$, trị riêng 0 | Biết các định lý này dừng ở đâu |

## Thử nghĩ xem

1. Tấm biển có hai hàng $1$, $2$ và $2$, $1$. Cú đẩy $(1;0)$ và $(0{,}6;\ 0{,}8)$ cho độ cao nào? Độ cao lớn nhất và nhỏ nhất là bao nhiêu?
2. Một tấm biển đối xứng có ba mặt số, trị riêng là $5$, $2$ và $-1$. Ta che một mặt số. Hai trị riêng mới có thể nằm ở đâu?
3. Hãy chứng tỏ rằng không số nào trên đường chéo chính của một tấm biển đối xứng lớn hơn trị riêng lớn nhất của nó.

::: {.answers}
**Lời giải.** 1. Ở $(1;0)$ độ cao là $1$. Ở $(0{,}6;\ 0{,}8)$ tấm biển trả lời $(2{,}2;\ 2)$, độ cao là $1{,}32+1{,}6=2{,}92$. Các vector riêng là $(1;1)$ với trị riêng $3$ và $(1;-1)$ với trị riêng $-1$, nên lớn nhất là $3$, nhỏ nhất là $-1$. 2. Số lớn nằm giữa $2$ và $5$, số nhỏ nằm giữa $-1$ và $2$. 3. Số ở vị trí thứ $i$ trên đường chéo chính là độ cao tại cú đẩy có $1$ ở mặt số thứ $i$ và $0$ ở chỗ khác, mà không độ cao nào vượt quá trị riêng lớn nhất.
:::

## Ghi chú lịch sử

**Hai trang giấy từ khách sạn.** Năm 1992, Noam Nisan và Mario Szegedy nêu một giả thuyết về độ nhạy của các hàm Boole, những viên gạch xây nên mạch điện của máy tính. Gần ba mươi năm trời không ai chứng minh được. Năm 2018, Hao Huang nghĩ đến việc dùng định lý xen kẽ của Cauchy. Tháng 6 năm 2019, trong lúc ngồi viết đơn xin tài trợ ở một khách sạn tại Madrid, ông nhận ra rằng chỉ cần đổi dấu vài số trong ma trận của mình. Chứng minh của ông dài hai trang.

*Nguồn: Erica Klarreich, "Decades-Old Computer Science Conjecture Solved in Two Pages", Quanta Magazine, ngày 25 tháng 7 năm 2019.*

**Cuốn sách mang hai cái tên.** Richard Courant nghiên cứu về trị riêng ở Göttingen. Năm 1924 ông xuất bản cuốn "Methoden der mathematischen Physik", đứng tên chung với David Hilbert. Phần viết là của một mình Courant. Hilbert góp các bài giảng của mình, còn lúc ấy ông chỉ thỉnh thoảng để mắt tới cuốn sách đang được viết dưới tên ông. Năm sau, Courant bắt tay vào tập thứ hai, với Friedrichs làm trợ lý.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Richard Courant", MacTutor History of Mathematics, Đại học St Andrews.*
