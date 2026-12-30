---
title: Phương trình bắt mũi tên
form: 2
quote: "Đài không hỏng. Nghe thấy tiếng gì thì xin cứ vặn tiếp."
by: "Mẩu giấy dán trên chiếc đài của giáo sư"
---

Mới mười giờ rưỡi sáng, Oliver đã vạch tám mươi ba đường phấn trên sàn xưởng, mà chẳng đường nào chịu nhận là quen cậu. Cậu đang tìm một vector riêng, tức là một mũi tên đi qua máy thì dài ra hay ngắn lại nhưng không rời đường thẳng của mình. Số lần độ dài của nó thay đổi gọi là trị riêng, ký hiệu $\lambda$. Cỗ máy hôm ấy sơn màu xanh lá, có một tấm biển đồng, trên biển ghi:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

Cậu làm việc như người đánh rơi chìa khóa ngoài đồng. Cậu chia nửa vòng tròn thành tám mươi ba phần bằng nhau, lần theo từng đường phấn mà bỏ mũi tên vào máy, rồi đặt mũi tên chạy ra nằm cạnh đường ấy để so. Đường số 21 suýt đúng, suýt đến mức cậu đã định cảm ơn nó. Nhưng mũi tên vẫn lệch, chừng một phần ba độ.

![Hình 1. Tám mươi ba hướng, không hướng nào được giữ nguyên. Hai đường được giữ nguyên vẽ bằng nét đứt, và chúng chạy vào khe giữa các đường phấn.](figs/01-vi.svg)

Giữa hai đường phấn bao giờ cũng còn chỗ cho một đường nữa. Cậu có thể vạch cho đến hết phấn, còn mũi tên cần tìm thì vẫn nằm trong một khe nào đó. Có cách nào tìm ra *con số* trước, khi chưa biết mũi tên không? Biết con số rồi, may ra mũi tên phải tự chui ra.

## Chiếc đài chỉ biết làm tính trừ

Trên giá có một chiếc đài cũ. Từ ngày được giáo sư sửa, đài không hát nữa. Ông đã tháo phần âm nhạc ra và lắp vào đó một phép trừ, nên bây giờ đài chỉ làm mỗi một việc: lấy mũi tên chạy ra khỏi máy, trừ đi $\lambda$ lần mũi tên đã bỏ vào. Núm xoay dùng để chọn số $\lambda$. Phần còn lại sau phép trừ kêu lên trong loa thành tiếng ồn.

Nếu $\mathbf v$ là vector riêng và núm xoay đặt đúng ở trị riêng tương ứng, thì $A\mathbf v$ và $\lambda\mathbf v$ là cùng một mũi tên. Trừ đi thì chẳng còn gì, và loa im bặt:

$$A\mathbf v-\lambda\mathbf v=\mathbf 0,\qquad\text{tức là}\qquad(A-\lambda I)\mathbf v=\mathbf 0$$

Ở đây $I$ là ma trận không thay đổi gì: trên đường chéo chính toàn số $1$, chỗ khác toàn số $0$. Vậy bản thân chiếc đài cũng là một cỗ máy, cỗ máy $A-\lambda I$. Muốn có ma trận ấy, chỉ cần lấy mỗi số trên đường chéo chính trừ đi $\lambda$, các số khác để yên.

Người ta dò đài thì thường dừng ở chỗ nghe to nhất. Oliver cũng vậy, và có một lúc ai còn tai thì nên ra khỏi xưởng. Với chiếc đài này, chỗ đúng lại là chỗ im lặng.

::: {.verse}
**Chỗ im trên mặt đài**

| Người ta dò tìm nhạc,
| Tìm tin tức, tìm thơ.
| Đài này mê thứ khác:
| Những chỗ lặng như tờ.
|
| Số 0, đài gầm gừ,
| Số hai thì ầm ĩ.
| Số một, số ba ư?
| Bỗng im lìm, lạ nhỉ!
|
| Cậu kêu: "Hỏng rồi à?"
| Gõ giày vào thùng máy.
| Trong chỗ im, hóa ra
| Có mũi tên nằm đấy.
:::

## Hình vuông bị bẹp

Có điều phải bỏ một mũi tên vào thì đài mới im được, mà biết bỏ mũi tên nào bây giờ? Lần sửa thứ hai của giáo sư giúp được chỗ này. Trên mặt kính tròn, chỗ trước kia ghi tên các thành phố, chiếc đài cho thấy cỗ máy $A-\lambda I$ làm gì với cả một hình vuông cạnh $1$ có vẽ chữ R. Mũi tên nào cũng gồm mấy phần $(1;0)$ cộng mấy phần $(0;1)$, nên nhìn hai cạnh của hình vuông là biết chuyện của mọi mũi tên cùng một lúc.

![Hình 2. Hình vuông có chữ R, nhìn qua mặt đài ở sáu vị trí của núm xoay. Ở số 1 và số 3, hình bẹp dí, chữ R chỉ còn là một vạch. Ở số 2, chữ R bị lật ngược.](figs/02-vi.svg)

Cô bé Alice ghi lại diện tích của từng hình. **Định thức** của ma trận chính là diện tích ấy, kèm dấu trừ nếu hình bị lật (xem mục 7.1).

| Núm $\lambda$ | $A-\lambda I$ | Diện tích có dấu | Trên mặt kính |
|---:|:---:|---:|---|
| 0 | $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 3 | Chính cỗ máy |
| 1 | $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | 0 | Bẹp |
| 2 | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | −1 | Bị lật |
| 3 | $\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$ | 0 | Bẹp |
| 4 | $\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ | 3 | Rộng như ở số 0 |

Những chỗ bị bẹp là những chỗ ta cần, và lý do thì đơn giản. Chừng nào hình vuông còn diện tích, cỗ máy còn làm ngược lại được (xem mục 7.6), nên hai mũi tên khác nhau không bao giờ cho cùng một kết quả. Vector $\mathbf 0$ qua máy vẫn là vector $\mathbf 0$, vậy không mũi tên nào khác thành vector $\mathbf 0$ được, và đài chẳng có dịp nào để im.

Khi hình vuông bẹp xuống, các mũi tên bắt đầu rơi trùng lên nhau. Ở $\lambda=1$, hai cạnh của hình vuông là $(1;0)$ và $(0;1)$ đều thành $(1;1)$. Hai mũi tên cho cùng một kết quả thì hiệu của chúng thành vector $\mathbf 0$. Hiệu ấy là $(1;-1)$. Ở số $1$, đài im lặng với mũi tên này, vậy đây là vector riêng với $\lambda=1$. Ở $\lambda=3$, hai cạnh thành hai mũi tên đối nhau là $(-1;1)$ và $(1;-1)$, nên lần này tổng của chúng thành vector $\mathbf 0$. Tổng ấy là $(1;1)$, với $\lambda=3$.

Lần nào cũng như vậy. Hình vuông bị bẹp nghĩa là hai cạnh của nó rơi vào cùng một đường thẳng. Khi ấy có một bội của cạnh này khử hết một bội của cạnh kia, tức là có một mũi tên $a(1;0)+b(0;1)$ khác vector $\mathbf 0$ mà qua máy thì thành vector $\mathbf 0$. Vậy $\lambda$ là trị riêng khi và chỉ khi $\det(A-\lambda I)=0$. Phương trình này không còn mũi tên, chỉ còn con số $\lambda$.

## Đường cong cắt trục

Với ma trận hai hàng, định thức bằng tích hai số trên đường chéo chính trừ đi tích hai số còn lại. Khi núm xoay ở vị trí $\lambda$, định thức bằng:

$$(2-\lambda)(2-\lambda)-1\cdot1=\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3)$$

![Hình 3. Diện tích trên mặt kính ứng với mỗi vị trí của núm xoay. Đường cong gặp trục ở số 1 và số 3.](figs/03-vi.svg)

Đường cong chỉ bằng $0$ ở số $1$ và số $3$. Vậy cỗ máy này không có trị riêng thứ ba, có tìm bao lâu cũng thế. Điều ấy thì có vẽ hết phấn Oliver cũng không biết. Tám mươi ba lần hỏng chỉ chứng tỏ rằng tám mươi ba đường ấy không đúng.

Biểu thức vừa rồi gọi là **đa thức đặc trưng** của $A$. Đa thức là một tổng những lũy thừa, trước mỗi lũy thừa có một số, và bậc của nó là số mũ lớn nhất (xem mục 4.2). Nhiều sách viết đa thức này như sau:

$$p_A(\lambda)=\det(\lambda I-A)$$

Phép trừ ở đây đổi chiều, để đa thức luôn bắt đầu bằng $\lambda^n$, với $n$ là số hàng. Với ba hàng, cách viết này làm mọi dấu đều đổi, nhưng các nghiệm vẫn như cũ, mà ta chỉ cần nghiệm.

Biết con số rồi thì tìm mũi tên rất nhanh. Thay $\lambda=3$ vào $(A-\lambda I)\mathbf v=\mathbf 0$. Hai hàng cho $-x+y=0$ và $x-y=0$, cả hai đều là $y=x$, và đó là đường thẳng chứa $(1;1)$. Thừa ra một hàng như thế không phải chuyện tình cờ. Nếu hàng nào cũng nói thêm được điều mới thì chỉ còn lại vector $\mathbf 0$, và $3$ đã không phải là trị riêng.

## Hai con số trên tấm biển đồng

Làm đến cỗ máy thứ ba thì Alice nhận ra rằng nhìn tấm biển là đọc được phương trình. Hãy lấy một tấm biển hai hàng bất kỳ. Tích thứ nhất cho $\lambda^2$, và giữa chừng ta cộng hai số trên đường chéo chính:

$$\det\begin{pmatrix}\lambda-a&-b\\-c&\lambda-d\end{pmatrix}=\lambda^2-(a+d)\lambda+(ad-bc)$$

Tổng các số trên đường chéo chính, ở đây là $a+d$, gọi là **vết** của ma trận, còn $ad-bc$ là định thức. Bây giờ hãy so với một đa thức có hai nghiệm là $\lambda_1$ và $\lambda_2$:

$$(\lambda-\lambda_1)(\lambda-\lambda_2)=\lambda^2-(\lambda_1+\lambda_2)\lambda+\lambda_1\lambda_2$$

Hai đa thức ấy là một. Vậy tổng các trị riêng bằng vết, và tích các trị riêng bằng định thức.

![Hình 4. Tấm biển đồng cho biết điều gì. Vết là tổng các trị riêng, định thức là tích của chúng.](figs/04-vi.svg)

Riêng chuyện cái tích thì có thể nhìn tận mắt. Cỗ máy này kéo mọi thứ dài gấp $3$ dọc theo một đường thẳng và để yên đường thẳng kia, nên diện tích nào cũng lớn gấp $3\times1$ lần. Còn cái tổng thì rất hợp để bắt lỗi: hai nghiệm tính ra mà cộng lại không bằng vết thì phải làm lại từ đầu.

Oliver đọc tấm biển còn nhanh hơn nữa. Trên đường chéo chính ghi $2$ và $2$, thế là cậu tuyên bố trị riêng là $2$ và $2$. Tổng thì đúng, nhưng tích là $4$ chứ không phải $3$. Nói chung, các số trên đường chéo chính không phải là trị riêng. Chúng chỉ có cùng tổng mà thôi.

## Hai, một, hoặc không có

Với hai hàng, ta có một phương trình bậc hai. Viết $\operatorname{tr}$ cho vết thì hai nghiệm là $\tfrac12\bigl(\operatorname{tr}\pm\sqrt{\operatorname{tr}^2-4\det}\bigr)$, nên số nghiệm tùy thuộc vào biệt thức, tức là số nằm dưới dấu căn. Giáo sư đem ra thêm hai cỗ máy nữa. Một cỗ xô nghiêng chồng giấy, một cỗ quay mọi thứ một phần tư vòng.

| Cỗ máy | Đa thức | Dưới dấu căn | Trị riêng thực |
|---|:---:|---:|---|
| Cỗ máy xanh | $\lambda^2-4\lambda+3$ | 4 | 3 và 1 |
| Máy xô nghiêng $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | $\lambda^2-2\lambda+1$ | 0 | chỉ có 1 |
| Máy quay một phần tư vòng $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | $\lambda^2+1$ | −4 | không có |

![Hình 5. Ba cỗ máy và ba đường cong. Một đường cắt trục hai lần, một đường chạm trục, một đường nằm hẳn bên trên.](figs/05-vi.svg)

Đường cong thứ hai chỉ chạm trục vì nghiệm của nó là nghiệm kép: $\lambda^2-2\lambda+1=(\lambda-1)(\lambda-1)$. Trong tổng và trong tích, một số như thế phải tính hai lần, và khi ấy tấm biển lại đúng: $1+1=2$ và $1\cdot1=1$. Đường cong thứ ba không bao giờ chạm tới trục. Phép quay một phần tư vòng không có đường nào được giữ nguyên, nên chẳng có số nào để cộng. Những con số còn thiếu ở đâu, đó là chuyện của mục 8.6.

## Những cỗ máy ba hàng

Với ba hàng, mặt kính chiếu một khối lập phương, và định thức là thể tích của nó có kèm dấu. Quy tắc vẫn thế: khối lập phương mà bẹp thì có một mũi tên khác vector $\mathbf 0$ bị ép thành vector $\mathbf 0$. Định thức của $\lambda I-A$ là tổng của những tích, mỗi tích lấy ở mỗi hàng một số (xem mục 7.4), mà $\lambda$ chỉ đứng trên đường chéo chính, mỗi hàng một lần. Vậy trong một tích có nhiều nhất ba chữ $\lambda$:

$$A=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix},\qquad p_A(\lambda)=\lambda^3-7\lambda^2+14\lambda-8=(\lambda-1)(\lambda-2)(\lambda-4)$$

![Hình 6. Một cỗ máy có ba hàng. Đường cong cắt trục ở 1, 2 và 4.](figs/06-vi.svg)

Tổng các trị riêng vẫn bằng vết: $1+2+4=2+3+2$. Tích nào chứa hai chữ $\lambda$ thì đã lấy hai số trên đường chéo chính, và số thứ ba cũng buộc phải lấy ở đó. Vì thế con số đứng trước $\lambda^2$ chỉ do đường chéo chính mà ra. Tích các trị riêng cũng lại bằng định thức: $1\cdot2\cdot4=8=2(3\cdot2-1\cdot1)-1(1\cdot2-1\cdot0)$.

Máy có $n$ hàng thì đa thức có bậc $n$. Mỗi nghiệm cho phép tách ra một thừa số, như $(\lambda-4)$ đã được tách ra ở trên, và mỗi thừa số dùng mất một bậc trong $n$ bậc. Vậy có nhiều nhất $n$ trị riêng. Với cỗ máy có một nghìn hàng thì không ai viết đa thức ra cả, vì tính nó rất lâu, và chỉ một sai số tí xíu trong đó cũng có thể đẩy nghiệm đi rất xa. Máy tính làm thế nào, mục 8.8 sẽ kể.

## Đừng khử hàng trước

Có những cỗ máy không bắt ta làm gì cả. Nếu phía dưới đường chéo chính toàn số $0$ thì định thức bằng tích các số trên đường chéo chính (xem mục 7.3). Khi ấy đa thức tự tách thành những thừa số như $(\lambda-2)(\lambda-5)$, và trị riêng nằm ngay trên đường chéo chính, đúng chỗ Oliver mong.

Chuyện đó làm cậu nảy ra một ý. Cậu vốn biết cách tạo ra số $0$ ở dưới đường chéo chính: lấy một hàng trừ đi một bội của hàng khác, như khi giải hệ phương trình. Thế là cậu lấy hàng thứ hai trừ đi một nửa hàng thứ nhất.

| | Trước | Sau |
|---|:---:|:---:|
| Ma trận | $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | $\begin{pmatrix}2&1\\0&1{,}5\end{pmatrix}$ |
| Định thức | 3 | 3 |
| Vết | 4 | 3,5 |
| Trị riêng | 3 và 1 | 2 và 1,5 |

Diện tích còn nguyên, nhưng trị riêng đã là của một cỗ máy khác. Phép biến đổi hàng giữ nguyên nghiệm của hệ phương trình, nhưng làm thay đổi mũi tên chạy ra khỏi máy, mà vector riêng lại phải so với chính mũi tên chạy ra ấy. Vì vậy phải trừ $\lambda$ trước, rồi mới được khử.

## Con đường đã đi

![Hình 7. Từ tấm biển của cỗ máy đến các vector riêng.](figs/07-vi.svg)

Oliver lau sạch tám mươi ba đường phấn. Giáo sư cho cậu viết đúng một thứ lên nền gạch vừa khô:

::: {.verse}
**Viết trên sàn xưởng**

| Dọc đường chéo chính, trừ liền
|     Lam-đa từng nấc, chớ nên hững hờ.
| Ô vuông bẹp dí bất ngờ,
|     Mũi tên thôi hết ỡm ờ, ra đây!
| Cộng vào, vết sẵn trong tay,
|     Nhân vào, định thức nói ngay một lời.
| Đường cong cắt, chạm, hay rời:
|     Được hai, được một, hay ngồi tay không.
| Khử hàng quá sớm, toi công:
|     Bắt nhầm hàng xóm, còn mong nỗi gì!
:::

Alice để đài ở số $3$ rồi bỏ $(1;1)$ vào. Im lặng. Cô bỏ $(2;2)$, rồi $(-5;-5)$, và vẫn im lặng. Một số có bao nhiêu mũi tên tất cả, và có phải lúc nào chúng cũng ở dọc một con đường không?

## Bí mật toán học

> Cho $A$ là ma trận $n\times n$. Số $\lambda$ là trị riêng của $A$ khi và chỉ khi $\det(A-\lambda I)=0$.
>
> **Đa thức đặc trưng:** $p_A(\lambda)=\det(\lambda I-A)$. Nó bắt đầu bằng $\lambda^n$, và nghiệm của nó là các trị riêng, vậy có nhiều nhất $n$ trị riêng.
>
> **Hai hàng:** $p_A(\lambda)=\lambda^2-\operatorname{tr}(A)\,\lambda+\det A$, trong đó $\operatorname{tr}(A)$ là vết, tức là tổng các số trên đường chéo chính. Nếu hai nghiệm là $\lambda_1$ và $\lambda_2$, nghiệm kép thì viết hai lần, thì $\lambda_1+\lambda_2=\operatorname{tr}A$ và $\lambda_1\lambda_2=\det A$.
>
> **Trị riêng thực khi có hai hàng:** có hai nếu $(\operatorname{tr}A)^2-4\det A$ dương, có một nếu bằng $0$, không có nếu âm.
>
> **Ma trận tam giác:** trị riêng là các số trên đường chéo chính.

Nói bằng lời: lấy đường chéo chính trừ đi $\lambda$, hỏi khi nào diện tích bằng $0$, rồi giải ra $\lambda$. Sau đó thay từng nghiệm vào $(A-\lambda I)\mathbf v=\mathbf 0$ để tìm mũi tên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $A-\lambda I$ | Chiếc đài biết làm tính trừ | Đổi câu hỏi $A\mathbf v=\lambda\mathbf v$ thành $(A-\lambda I)\mathbf v=\mathbf 0$ |
| $\det(A-\lambda I)=0$ | Hình vuông bị bẹp | Tìm con số khi chưa biết mũi tên |
| Đa thức đặc trưng | Đường cong trên núm xoay | Có đủ mọi trị riêng, và biết chắc không còn số nào nữa |
| Vết và định thức | Tấm biển đồng | Kiểm tra kết quả trong một dòng |
| Số dưới dấu căn | Đường cong cắt, chạm hay nằm ngoài | Biết có hai, một hay không có trị riêng thực |
| Không khử trước | 2 và 1,5 là số của một cỗ máy khác | Tránh một lỗi hay gặp |

## Thử nghĩ xem

1. Tấm biển ghi $\begin{pmatrix}4&1\\2&3\end{pmatrix}$. Hãy đọc vết và định thức, rồi đoán các trị riêng.
2. Núm xoay ở số $0$ mà đài im lặng với một mũi tên nào đó. Điều ấy cho biết gì về cỗ máy?
3. Hình trên mặt kính có diện tích $-1$ ở một vị trí của núm xoay và diện tích $3$ ở một vị trí khác. Vì sao ở giữa hai vị trí ấy chắc chắn có một trị riêng?

::: {.answers}
**Lời giải.** 1. Vết là $7$, định thức là $12-2=10$. Hai số có tổng $7$ và tích $10$ là $2$ và $5$. 2. Chính cỗ máy đưa một mũi tên khác vector $\mathbf 0$ về vector $\mathbf 0$. Vậy $0$ là trị riêng, định thức bằng $0$, và cỗ máy không có nghịch đảo. 3. Khi xoay núm, diện tích thay đổi liền mạch, không nhảy cóc. Muốn đi từ số âm sang số dương, nó phải qua số $0$, và ở đó hình vuông bị bẹp.
:::

## Ghi chú lịch sử

**Vết chân của ma trận.** Trong tiếng Đức, vết của ma trận gọi là *Spur*. Chữ này chỉ dấu vết mà con vật để lại trên đường, và có họ với chữ "spoor" trong tiếng Anh. Năm 1922, H. L. Brose dịch sang tiếng Anh một cuốn sách của Hermann Weyl về không gian, thời gian và vật chất. Ông viết "the trace (spur) of a matrix", đặt hai chữ cạnh nhau. Tiếng Việt cũng gọi là vết, và cái tên ấy rất hợp. Người tìm được vết của ma trận chưa có trị riêng trong tay, nhưng đã biết chúng cộng lại bằng bao nhiêu, cũng như người đi rừng thấy một dấu chân thì đã biết đôi điều về con vật chưa ai trông thấy.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", vần T, MacTutor.*
