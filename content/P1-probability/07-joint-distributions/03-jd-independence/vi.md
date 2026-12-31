---
title: Khi cái bảng là một tích
form: 2
quote: "Tháng Năm: mười sáu ngày đồi lặng, mười lăm ngày có gió. Biển thế nào tôi không biết. Tôi không hỏi."
by: "Người chăn cừu, trong cuốn sổ của mình"
---

Mỗi năm thị trấn có một ngày hội diều, và phải có người chọn ngày trước cả năm. Ngày hội diều khó chiều lắm. Gió biển phải vừa, vì biển lặng thì chẳng con diều nào lên, còn biển động thì đứt dây. Gió đồi thì phải nghỉ hẳn, vì gió đồi thổi mọi thứ xuống nước, kể cả bánh ngọt.

Về gió biển đã có một cuốn sổ, bến cảng ghi suốt ba mươi năm. Về gió đồi cũng có một cuốn, do một người chăn cừu ghi. Hai bên có chung một thói quen: cuối mỗi tháng mới ghi lại tháng ấy có bao nhiêu ngày mỗi loại, chứ không ghi là những ngày nào. Bác thợ diều đặt hai cuốn sổ cạnh nhau và nhớ đến cuốn nâu, cuốn xanh của mình.

"Lại hai danh sách," cậu Oliver nói. "Mà ta biết là hai danh sách thì không đủ."

Với đàn diều thì đúng là không đủ. Có lý do nào để lần này lại đủ không?

![Hình 1. Con diều giữa hai ngọn gió. Ngày hội cần gió biển vừa phải và gió đồi nằm yên.](figs/01-vi.svg)

## Điều người chăn cừu không hỏi

Trước hết là hai cuốn sổ, cho ba tháng có bánh ngọt:

| Tháng | Số ngày gió biển vừa | Số ngày đồi lặng gió |
|---|---:|---:|
| Tháng Năm | 55 trên 100 | 50 trên 100 |
| Tháng Sáu | 70 trên 100 | 30 trên 100 |
| Tháng Chín | 30 trên 100 | 60 trên 100 |

Về gió biển thì tháng Sáu tốt nhất, về gió đồi thì tháng Chín. Ngày hội cần cả hai điều trong cùng một ngày. Giá sổ ghi rõ từng ngày thì chỉ việc đặt hai cuốn cạnh nhau mà đếm những ngày cả hai ngọn gió đều tốt. Nhưng trong sổ chỉ có tổng của từng tháng.

Cô bé Alice nghĩ đến một nghìn ngày tháng Năm. Trong đó 550 ngày có gió biển vừa phải. Bao nhiêu ngày trong số này đồi lặng gió? Bác thợ diều quen cả hai ngọn gió. Gió biển nổi lên khi đất liền ấm dần trước buổi trưa. Gió đồi đến từ vùng tuyết sau dãy núi. Theo bác biết thì ngọn gió này không ảnh hưởng gì đến ngọn gió kia. Nếu đúng thế thì đồi lặng gió trong một nửa của 550 ngày này, cũng như trong một nửa của mọi ngày. Được 275 ngày.

Đây là sự độc lập ở Chương 2: biết tin về thứ này không làm đổi xác suất của thứ kia, và khi ấy xác suất của cả hai là một tích. Tháng Sáu cho $0{,}7\cdot0{,}3=0{,}21$, tháng Chín cho $0{,}3\cdot0{,}6=0{,}18$, còn tháng Năm cho $0{,}55\cdot0{,}5=0{,}275$. Tháng tốt nhất là tháng Năm, tháng không đứng đầu trong cuốn sổ nào.

## Mọi ô cùng một lúc

Ngày hội chỉ hỏi đến một ô của bảng. Các ô khác cũng tìm được. Gọi gió biển là $X$, gió đồi là $Y$, mỗi biến nhận giá trị 0 khi lặng, 1 khi vừa và 2 khi mạnh. Theo hai cuốn sổ, trong tháng Năm $X$ nhận các giá trị ấy với xác suất $0{,}12$, $0{,}55$ và $0{,}33$, còn $Y$ với $0{,}5$, $0{,}4$ và $0{,}1$. Nếu hai ngọn gió không ảnh hưởng đến nhau thì mỗi ô trong bảng chung đều tìm được theo cùng một cách. Tính cho một nghìn ngày:

| Tháng Năm | Biển lặng | Biển vừa | Biển mạnh | Tổng |
|---|---:|---:|---:|---:|
| **Đồi mạnh** | 12 | 55 | 33 | 100 |
| **Đồi vừa** | 48 | 220 | 132 | 400 |
| **Đồi lặng** | 60 | 275 | 165 | 500 |
| **Tổng** | 120 | 550 | 330 | 1000 |

Ở đây ta được phép điền các ô từ mép bảng. Hai biến ngẫu nhiên $X$ và $Y$ có bảng như thế, mỗi ô là tích của hai xác suất ở mép, gọi là **độc lập**.

Có các ô rồi thì mọi câu hỏi khác cũng nhân được. Lấy những ngày biển không lặng và đồi không mạnh. Đó là bốn ô, $220+132+275+165=792$. Tính từ mép thì được $0{,}88\cdot0{,}9=0{,}792$. Hai kết quả giống nhau, vì khi nhân $(0{,}55+0{,}33)\cdot(0{,}5+0{,}4)$ ra, ta được tổng của đúng bốn tích ấy. Vì vậy một biến cố chỉ nói về $X$ và một biến cố chỉ nói về $Y$ luôn độc lập với nhau.

Điều này nhìn thấy được. Cắt một hình vuông từ trên xuống dưới, bề rộng các dải là xác suất của gió biển. Rồi cắt ngang từng dải theo các phần của gió đồi. Mỗi viên gạch có diện tích bằng xác suất của ô tương ứng.

![Hình 2. Tháng Năm thành một hình vuông lát gạch. Các vết cắt của gió đồi chạy thẳng suốt, vì dải nào cũng chia phần như nhau.](figs/02-vi.svg)

Ở dải nào vết cắt cũng nằm cùng độ cao, nên chúng nối thành đường thẳng. Hình lát gạch của đàn diều, với độ cao tính theo chiều ngang và sức kéo tính lên trên, thì khác.

![Hình 3. Hình lát gạch của một trăm con diều. Vết cắt nhảy bậc từ dải này sang dải kia. Ai biết độ cao thì biết thêm được về sức kéo.](figs/03-vi.svg)

Ở đây cũng thấy được Oliver đã làm gì trong câu chuyện đầu tiên. Cậu lấy 36 phần trăm của 70 và được 25 con diều. Đó là một tích, và nó đúng cho một gác diều mà sức kéo không để ý đến độ cao. Trong gác của bác thợ diều thì số ấy là 15.

::: {.verse}
**Hai ngọn gió**

| Gió đồi rung mấy chuông cừu,
| Gió ngoài biển thổi những chiều buồm căng.
| Biển chia dải dọc thẳng hàng,
| Đồi theo phần cắt vạch ngang mỗi hình.
| Gió nào lo việc gió mình,
| Vạch ngang thẳng suốt, không chênh bậc nào.
:::

## Ngày có dông

Một người ở bến cảng đến lấy lại cuốn sổ và lắc đầu. Có những năm, cứ đến tháng Năm là hay có dông, bác ấy bảo, và khi ấy thì hướng nào cũng nổi gió cùng lúc. Bác vẽ một bảng khác.

| Tháng Năm có dông | Biển lặng | Biển vừa | Biển mạnh | Tổng |
|---|---:|---:|---:|---:|
| **Đồi mạnh** | 0 | 55 | 45 | 100 |
| **Đồi vừa** | 48 | 220 | 132 | 400 |
| **Đồi lặng** | 72 | 275 | 153 | 500 |
| **Tổng** | 120 | 550 | 330 | 1000 |

Các tổng ở mép vẫn như cũ, nên hai cuốn sổ không phân biệt được tháng Năm này với tháng Năm kia. Ở cột giữa, ô nào cũng vẫn là tích, $0{,}55\cdot0{,}5$ và các ô còn lại cũng vậy. Nhưng ở góc trên bên trái có số 0. Gió đồi mạnh là chuyện có thể, biển lặng cũng là chuyện có thể, mà cả hai cùng lúc thì không bao giờ xảy ra. Phép nhân thì bảo 12 ngày. Chỉ một ô như thế là đủ biết hai ngọn gió không độc lập. Còn muốn biết chúng độc lập thì phải xem hết các ô.

![Hình 4. Tháng Năm có dông. Năm ô là tích, bốn ô thì không.](figs/04-vi.svg)

Vậy con số 275 ngày dựa vào hai cuốn sổ và một giả thiết: hai ngọn gió độc lập. Hai cuốn sổ không kiểm tra được giả thiết ấy, vì không ghi từng ngày. Bác thợ diều có lý do để tin, người ở bến cảng có lý do để ngờ. (Với ngày hội thì tình cờ không khác gì, vì cột gió biển vừa giống nhau trong cả hai bảng.)

Có lúc tin nhầm vào giả thiết này thì phải trả giá đắt. Ngọn đèn ở cầu tàu tắt một đêm trong một trăm đêm, ngọn đèn dự phòng bên cạnh cũng vậy. Nếu hai ngọn đèn độc lập thì cả hai cùng tắt với xác suất $\frac1{100}\cdot\frac1{100}$, một đêm trong mười nghìn đêm. Nhưng nếu lần nào cũng là cùng một con sóng cao dập tắt cả hai, thì cứ một trăm đêm có một đêm tối đen. Ai cần hai ngọn đèn an toàn thì đừng đặt chúng trên cùng một tảng đá.

## Một tam giác phẳng

Khi thay các ô bằng độ dày, quy tắc vẫn thế: $X$ và $Y$ độc lập nếu hàm mật độ đồng thời viết được thành tích của hai hàm mật độ biên, $f(x;\ y)=f_X(x)\,f_Y(y)$. Con diều rơi xuống bãi cỏ hình vuông trong câu chuyện đầu là một trường hợp như thế. Cả hai hàm mật độ bằng 1 giữa 0 và 1, và $1\cdot1=1$ là độ dày trên cả bãi cỏ.

Oliver nghĩ đến hai dải ruy băng trên sợi dây. Hàm mật độ đồng thời của chúng là 2. Trong số 2 chẳng có $x$ cũng chẳng có $y$, cậu nói, nên hai dải không thể dính dáng gì đến nhau.

Nhưng nó chỉ bằng 2 trên tam giác có $x<y$. Giả sử dải bên trái nằm ở nửa phải của sợi dây. Khi ấy dải kia cũng nằm ở đó, tức là cả hai nút đều rơi vào nửa này, xác suất là $\frac12\cdot\frac12=\frac14$. Cũng như vậy, dải bên phải nằm ở nửa trái với xác suất $\frac14$. Tích của chúng là $\frac1{16}$, còn sự thật là 0, vì dải bên phải không thể nằm bên trái dải bên trái. Số 2 thì phẳng, nhưng vùng của nó có một cạnh nghiêng, và chính cạnh nghiêng ấy buộc hai dải vào nhau.

![Hình 5. Trên bãi cỏ, lát nào cũng như lát nào. Trên tam giác thì không, nên dải bên trái cho biết đôi điều về dải bên phải.](figs/05-vi.svg)

## Lá cờ và cái chuông

Vào ngày hội, bến cảng kéo cờ khi gió biển vừa phải, còn người chăn cừu rung chuông khi đồi lặng gió. Có phải kiểm tra lại xem lá cờ và cái chuông có độc lập không? Không cần. "Cờ được kéo" chỉ nói về $X$, "chuông reo" chỉ nói về $Y$, mà hai biến cố như thế thì độc lập, như đã thấy ở trên. Vậy nếu $X$ và $Y$ độc lập thì cái gì tính từ riêng $X$ cũng độc lập với cái gì tính từ riêng $Y$.

Lý lẽ này dừng lại khi có người dùng cả hai. Sức của hai ngọn gió cộng lại được tính từ $X$ và $Y$, nên có thể phụ thuộc vào $X$.

## Con đường đã đi

![Hình 6. Từ hai cuốn sổ đến một ngày.](figs/06-vi.svg)

Ở thị trấn này, người ta nói luôn mình chắc đến mức nào. Vì vậy giấy mời in thế này: *Hội diều ngày 14 tháng Năm, xác suất 0,275. Bánh ngọt, xác suất 1.*

Ngày đã in, hôm ấy gió thế nào thì cũng chịu. Còn một việc. Một con diều đỏ và một con diều xanh sẽ treo cùng một cái móc, mỗi con kéo theo kiểu của mình, mà chưa ai hỏi cái móc. Cả hai cùng kéo thì mạnh bao nhiêu?

## Bí mật toán học

> **Độc lập:** $X$ và $Y$ độc lập nếu với mọi tập số $A$ và $B$ (tập Borel)
>
> $$P(X\in A,\;Y\in B)=P(X\in A)\cdot P(Y\in B).$$
>
> **Cách nhận ra.** Các điều sau đây tương đương với nhau:
>
> - khi $X$ và $Y$ rời rạc (có các ô), $P(X=x,\,Y=y)=P(X=x)\,P(Y=y)$ với mọi $x$ và $y$,
> - khi có hàm mật độ đồng thời, $f(x;\,y)=f_X(x)\,f_Y(y)$ (có thể trừ ra một tập có diện tích 0, chẳng hạn một đường thẳng, vì không xác suất nào thay đổi),
> - trong mọi trường hợp, $F(x;\,y)=P(X\le x)\,P(Y\le y)$ với mọi $x$ và $y$.
>
> **Hàm số:** nếu $X$ và $Y$ độc lập thì $g(X)$ và $h(Y)$ cũng độc lập.

Từ các ô suy ra dòng đầu bằng cách nhân ra, như với 792 ngày. Còn việc chỉ từ $F$ cũng suy ra được thì ta tạm tin, lý do nằm ở tập sách về độ đo (N6). Với ba biến trở lên, tích phải đúng cho tất cả các biến cùng một lúc, với mọi cách chọn các tập.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độc lập | Vết cắt thẳng suốt hình vuông | Điền được bảng từ mép |
| Mọi ô | Cột giữa vẫn đúng trong tháng Năm có dông | Một ô sai là đủ để nói "không", mọi ô đúng mới được nói "có" |
| Một ô trống | Đồi mạnh, biển lặng, không bao giờ cùng lúc | Thấy ngay hai thứ có buộc vào nhau |
| Hàm mật độ là tích | Bãi cỏ và tam giác | Nhìn cả vùng, đừng chỉ nhìn công thức |
| Hàm số | Lá cờ và cái chuông | Không cần kiểm tra lại $g(X)$ và $h(Y)$ |
| Một giả thiết | Hai ngọn đèn trên một tảng đá | Hỏi xem điều gì có thể đánh trúng cả hai |

## Thử nghĩ xem

1. Trong tháng Sáu, sổ của bến cảng ghi gió biển vừa phải 70 trên 100 ngày, sổ của người chăn cừu ghi đồi lặng gió 30 trên 100 ngày. Nếu không giả thiết gì thêm, số ngày có cả hai điều nhỏ nhất và lớn nhất là bao nhiêu?
2. Gieo một con xúc xắc thường. Cho $X$ bằng 1 nếu ra số chẵn và bằng 0 nếu không, cho $Y$ bằng 1 nếu ra số không quá 4 và bằng 0 nếu không. Hai biến này có độc lập không?
3. Một mũi phi tiêu cắm vào tấm bia tròn bán kính 1, không ưu tiên phần nào. Hai tọa độ $X$ và $Y$ của chỗ cắm có độc lập không?

::: {.answers}
**Lời giải.** 1. Vì $70+30=100$ nên có thể không có ngày nào như thế. Số lớn nhất là 30. Nếu độc lập thì là 21. 2. Chẵn và không quá 4 là các số 2 và 4, xác suất $\frac13$. Hai xác suất ở mép là $\frac12$ và $\frac23$, tích cũng là $\frac13$. Ba ô kia cũng khớp như vậy ($\frac16$, $\frac13$, $\frac16$), nên hai biến độc lập, dù cùng một con xúc xắc làm ra cả hai. 3. Không. $X>0{,}9$ là có thể, $Y>0{,}9$ cũng có thể, nhưng cả hai cùng lúc thì nằm ngoài tấm bia. Độ dày thì phẳng, còn vùng không phải hình chữ nhật.
:::

## Ghi chú lịch sử

**Dấu ấn riêng.** Năm 1933, Andrei Kolmogorov xuất bản một cuốn sách mỏng, trong đó ông dựng lý thuyết xác suất từ vài tiên đề. Ở đó xác suất là một độ đo, giống như độ dài hay diện tích. Có thể hỏi: vậy lý thuyết này còn gì của riêng mình, để không chỉ là một phần của lý thuyết độ đo? Câu trả lời nằm ở mục thứ năm. Theo ông, trong lịch sử, chính khái niệm độc lập của các phép thử và các biến ngẫu nhiên đã cho lý thuyết xác suất "dấu ấn riêng" của nó. Ông định nghĩa độc lập bằng các tích, như ta đã làm với các ô của tháng Năm.

*Nguồn: A. N. Kolmogorov, "Foundations of the Theory of Probability", chương một, mục 5, bản dịch tiếng Anh của N. Morrison (Chelsea). Nguyên bản tiếng Đức ra năm 1933.*
