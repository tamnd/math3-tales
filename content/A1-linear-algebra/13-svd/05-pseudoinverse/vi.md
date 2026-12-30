---
title: Một cái đĩa, ba người nhận
form: 2
quote: "Về mình thì cái gì tôi cũng nhớ, chỉ quên mất ngày trước mình cao bao nhiêu."
by: "Cái đĩa đất sét trên kệ của Oliver"
---

Ba người cùng đến nhận một cái đĩa đất sét, ai cũng chứng minh được đó là của mình.

Đó là buổi sáng đầu tiên ở văn phòng mới của Oliver. Hội chợ vừa tan, cậu chuyển quầy trò chơi vào nhà kho gạch đỏ rồi treo lên một tấm bảng: TRẢ LẠI MỌI THỨ NHƯ CŨ. Trong góc kho có một cái máy ép cũ với bánh quay to tướng, ngày trước mua về để ép hoa khô. Cả kho chỉ có mỗi cỗ máy này là chưa từng bị ai phàn nàn. Đêm qua có người đem một khối đất sét ra ép. Sáng ra chỉ còn một cái đĩa tròn dẹt, và Oliver đặt lên kệ.

Thầy giáo làng bảo đó là quả cầu của thầy. Bác thợ mộc bảo đó là khối trụ của bác, rộng bằng quả cầu nhưng cao gấp đôi. Một em gái bảo đó là con quay của em, có cái chân nhọn. Ai cũng mang theo bản vẽ nhìn từ trên xuống, và đặt lên đĩa thì cả ba bản vẽ đều vừa khít.

## Cái mà máy ép quên mất

Mỗi điểm trong khối đất có ba con số. Hai số cho biết điểm ấy nằm ở đâu trên mặt bàn, số thứ ba là độ cao. Máy ép giữ hai số đầu và quên số thứ ba. Máy ép thật thì đẩy đất lan ra hai bên. Máy này chỉ lấy chiều cao đi, đến khi không còn gì. Tấm biển trên máy ghi

$$P=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$$

và máy biến $(x;y;z)$ thành $(x;y)$. Hướng thẳng đứng là không gian nghiệm của máy này, giống như gian đã nuốt chiếc ô bữa nọ.

![Hình 1. Quả cầu, khối trụ hay con quay, cho cái nào vào máy ép cũng ra cùng một cái đĩa.](figs/01-vi.svg)

Oliver hứa sẽ làm một cỗ máy cho đường quay về. Nhưng máy ấy phải làm gì với cái đĩa? Trả ra quả cầu thì có thể sai, vì biết đâu trước đó là khối trụ. Trả ra khối trụ thì cũng có thể sai, vì biết đâu trước đó là con quay. Một cái đĩa đưa vào chỉ cho một câu trả lời, mà cả ba trường hợp đều là cùng một cái đĩa. Thay bánh răng tốt hơn cũng vô ích. Trong cái đĩa không còn độ cao nữa.

::: {.verse}
**Lời cái đĩa**

| Vốn tôi là quả cầu tròn,
| Máy đi một nhát, chẳng còn chiều cao.
| Hỏi tôi cao thấp ra sao,
| Tôi đâu biết được, máy nào biết cho!
| Xin đừng đoán nhỏ đoán to,
| Điều không ai biết, ghi cho số không.
:::

## Không biết thì ghi số 0

Oliver định trả cho mỗi người một vật cao vừa vừa. Giáo sư hỏi cái chiều cao vừa vừa ấy cậu lấy ở đâu ra. Oliver đành nhận là chẳng lấy ở đâu cả.

Cỗ máy thật thà chỉ quay về đến chỗ còn nhìn thấy. Hãy nhớ lại ba cỗ máy trên bánh xe. Phép xoay thì lúc nào cũng xoay ngược lại được. Ở máy giữa, hướng nào bị kéo giãn gấp $5$ thì đem chia cho $5$, hướng nào bị kéo giãn gấp $2$ thì đem chia cho $2$. Riêng hướng bị nhân với $0$ thì không chia cho $0$ được, vì số nào nhân với $0$ cũng thành $0$, chọn số nào cũng có lý như nhau. Ở hướng ấy, máy thật thà gửi về số $0$. Không ai tính ra số $0$ này. Người ta chọn như thế để nói rằng từ hướng ấy không mang về được gì.

| Máy giữa kéo | Trên đường về nhân với | Vì sao |
|---|---|---|
| 5 | 1/5 | kéo bao nhiêu thì chia bấy nhiêu |
| 2 | 1/2 | kéo bao nhiêu thì chia bấy nhiêu |
| 0 | 0 | không biết gì nên không thêm gì |

Máy giữa mới này được ký hiệu là $\Sigma^+$, có một dấu cộng nhỏ. Nếu $\Sigma$ nhận ba số và trả hai số thì $\Sigma^+$ nhận hai số và trả ba số. Lắp hai phép xoay vào chỗ cũ, vẫn theo thứ tự ngược lại như mọi khi, ta được **giả nghịch đảo**

$$A^+=V\,\Sigma^+\,U^{\mathsf T}$$

Chữ "giả" ở đây không có nghĩa là lừa dối. Chữ ấy nhắc rằng đây chưa hẳn là ma trận nghịch đảo, chỉ là thứ thay thế tốt nhất. Còn nếu bảng số vuông và không giá trị kỳ dị nào bằng $0$ thì chẳng có gì bị mất, và $A^+$ chính là nghịch đảo thông thường.

![Hình 2. Một máy giữa nhận ba số, trả hai số, và máy làm đường quay về thật thà.](figs/02-vi.svg)

Bây giờ Oliver trả được món nợ ở hội chợ. Cỗ máy có tấm biển $\begin{pmatrix}3&0\\4&0\end{pmatrix}$ đã cho ra $(3;4)$. Dọc theo cánh đi ra, mũi tên ấy dài $5$, chia cho $5$ còn $1$, đặt dọc theo cánh đi vào thì được $(1;0)$. Người khách sau rèm đã cho vào $(1;3)$. Vậy câu trả lời không phải mũi tên của khách. Nhưng đó là phần đã đi lọt qua máy, còn hơn nữa thì không ai biết được. Oliver đền nửa chiếc bánh gừng.

![Hình 3. Mọi mũi tên có đầu nằm trên đường nét đứt đều cho ra (3; 4). Câu trả lời thật thà là mũi tên ngắn nhất.](figs/03-vi.svg)

## Sáu quả táo trong hai cái giỏ

Nhìn lại hình vừa rồi. Trong mọi mũi tên có thể đã được cho vào, máy chọn mũi tên ngắn nhất. Đây không phải chuyện tình cờ, và lấy táo ra xem thì rõ nhất.

Có sáu quả táo trong hai cái giỏ. Mỗi giỏ có mấy quả? Cỗ máy chỉ biết cộng có tấm biển 1 1, và máy đã trả lời là $6$. Trên đường về có cả một đường thẳng những khả năng. Nếu cho phép ghi nợ thì $(10;-4)$ cũng là một.

| Giỏ thứ nhất | Giỏ thứ hai | Tổng | Độ dài mũi tên |
|---|---|---|---|
| 6 | 0 | 6 | 6 |
| 5 | 1 | 6 | 5,10 |
| 3 | 3 | 6 | 4,24 |
| 10 | −4 | 6 | 10,77 |

Giả nghịch đảo trả lời $(3;3)$. Mọi nghiệm khác đều là $(3;3)$ cộng thêm một đoạn theo hướng bị mất, hướng mà giỏ này thêm bao nhiêu thì giỏ kia bớt bấy nhiêu. Chẳng hạn $(5;1)$ là $(3;3)$ cộng $(2;-2)$. Hai phần ấy vuông góc với nhau, nên theo định lý Pythagoras, cả mũi tên phải dài hơn riêng phần $(3;3)$. Nghiệm ngắn nhất là nghiệm không thêm thắt gì theo cái hướng mà chẳng ai nhìn thấy.

![Hình 4. Mọi cặp số có tổng bằng 6 nằm trên một đường thẳng. Mũi tên đến (3; 3) vuông góc với đường ấy.](figs/04-vi.svg)

Như thế không có nghĩa là mỗi giỏ đúng ba quả. Có khi cả sáu quả nằm trong giỏ thứ nhất. Nghiệm ngắn nhất có ích ở những chỗ ta được quyền chọn. Ví dụ một cánh tay máy nhiều khớp có thể với tới cái cốc theo nhiều cách, và ta muốn các khớp cử động ít nhất. Còn nếu bạn biết thêm điều gì về hai cái giỏ thì hãy nói ra trước khi tính.

## Hai cái cân cãi nhau

Cũng có khi ngược lại, chẳng có nghiệm nào. Bác bán rau cân một quả lê nhỏ với hai quả lê to, kim cân dừng ở $3$ kilôgam. Rồi bác lấy đúng gấp đôi, hai quả nhỏ với bốn quả to, đặt lên một cái cân khác, thì kim dừng ở $1$. Gọi $x$ là cân nặng của quả nhỏ, $y$ là cân nặng của quả to, tính bằng kilôgam, thì $x+2y=3$ và $2x+4y=1$. Trên đời không có quả lê nào như vậy.

Tấm biển là $\begin{pmatrix}1&2\\2&4\end{pmatrix}$, và những gì có thể đi ra từ đó đều nằm trên đường thẳng qua $(1;2)$. Hai cái cân lại nói $(3;1)$, một điểm nằm ngoài đường thẳng. Vậy ta đi đến điểm gần nhất trên đường thẳng, như ở chương 10, và đó là $(1;2)$.

| Tin vào | Số chỉ đáng lẽ phải có | Số chỉ của hai cân | Độ lệch |
|---|---|---|---|
| riêng cái cân thứ nhất | (3; 6) | (3; 1) | 5 |
| riêng cái cân thứ hai | (0,5; 1) | (3; 1) | 2,5 |
| mỗi cái một ít | (1; 2) | (3; 1) | 2,24 |

![Hình 5. Số chỉ của hai cái cân nằm ngoài đường thẳng của những kết quả có thể có. Đường ngắn nhất đến đường thẳng ấy là đường vuông góc.](figs/05-vi.svg)

Điểm $(1;2)$ cho $x+2y=1$ và $2x+4y=2$. Hai phương trình này nói cùng một điều, nên lại có cả một đường thẳng nghiệm, và trong số đó giả nghịch đảo lấy nghiệm ngắn nhất, $x=0{,}2$ và $y=0{,}4$. Hai việc này, giả nghịch đảo làm luôn một lượt. Phép xoay $U^{\mathsf T}$ tách số chỉ thành hai phần, một phần dọc theo $(1;2)$ và một phần vuông góc với hướng ấy. Phần vuông góc gặp số $0$ rồi biến mất, và đó chính là bước đi đến điểm gần nhất.

Có thể tính tay để thử lại. Bảng $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ là cột $(1;2)$ nhân với hàng $(1;2)$, nên chỉ có một nhạc công. Cánh đi vào và cánh đi ra đều theo hướng $(1;2)$, mà $(1;2)$ dài $\sqrt5$, nên $\sigma=\sqrt5\cdot\sqrt5=5$ và $A=5\,\mathbf u\mathbf u^{\mathsf T}$. Trên đường về, số $5$ thành $1/5$, và $A^+=\frac15\,\mathbf u\mathbf u^{\mathsf T}$, tức là $A$ chia cho $25$. Tính ra $(1\cdot3+2\cdot1)/25=0{,}2$ và $(2\cdot3+4\cdot1)/25=0{,}4$. Có đường tắt này chỉ vì máy có một nhạc công, và cánh đi vào cũng là cánh đi ra. Với các bảng số khác thì phải dùng $V\Sigma^+U^{\mathsf T}$.

![Hình 6. Phía những quả lê có cả một đường thẳng các cặp cân nặng cùng cho (1; 2). Điểm gần gốc tọa độ nhất là (0,2; 0,4).](figs/06-vi.svg)

Quy tắc có hai bước: trước hết là gần nhất, sau đó là ngắn nhất. Như thế là công bằng khi hai cái cân tốt như nhau. Nếu bạn biết một cái từng bị đem ra chặn cửa thì đừng chia đều lòng tin như vậy.

::: {.verse}
**Hai cái cân**

| Hai cái cân cãi nhau,
| Cãi từ sáng đến trưa.
| Không nghiệm nào là đúng,
| Chỗ gần nhất thì vừa.
|
| Nghiệm ở đấy nhiều lắm,
| Nằm trên một đường dài.
| Hãy chọn nghiệm ngắn nhất,
| Đừng lấy thừa của ai.
:::

## Đi rồi về

Thầy giáo hỏi: nếu đem cái đĩa vừa nhận về ép thêm lần nữa thì sao? Vẫn ra một cái đĩa, và đường về lại cho một cái đĩa. Độ cao đã mất rồi thì chẳng còn gì để mất thêm. Đi rồi về có thể làm đồ vật thay đổi, nhưng chỉ ở lần đầu. Ở chương 10, cỗ máy kiểu này gọi là phép chiếu. $A^+A$ chiếu vuông góc mọi mũi tên xuống không gian hàng, còn $AA^+$ chiếu vuông góc mọi số đo xuống không gian cột.

![Hình 7. Đi rồi về một lần, quả cầu thành cái đĩa. Đi rồi về lần nữa thì không có gì khác.](figs/07-vi.svg)

Có ai làm được một cỗ máy thật thà khác không? Không, nếu máy ấy phải theo đủ bốn luật. Đi, về rồi lại đi thì giống như đi một lần: $AA^+A=A$. Về, đi rồi lại về thì giống như về một lần: $A^+AA^+=A^+$. Và cả hai chuyến khứ hồi, $AA^+$ và $A^+A$, đều chiếu vuông góc, không chiếu xiên. Vì sao theo đủ bốn luật thì chỉ còn một máy, hãy đọc phần giải thích sau khung bên dưới.

## Một hạt bụi

Buổi chiều, máy ép bị kẹt. Một hạt bụi chui vào dưới tấm ép, và từ lúc đó độ cao không còn bị nhân với $0$ mà bị nhân với $0{,}000001$. Oliver mừng lắm. Nói cho chặt chẽ thì không có gì bị mất nữa, chia được rồi.

Cậu đo xem cái đĩa tiếp theo dày bao nhiêu, và cái thước lệch mất $0{,}01$. Trên đường về, độ lệch ấy bị chia cho $0{,}000001$. Quả cầu trả cho thầy giáo đáng lẽ rộng hai, cao hai, thì lại rộng hai, cao mười nghìn. Cả ngọn núi ấy chỉ do một lần đo lệch.

![Hình 8. Hệ số nhân trên đường về, ứng với từng lực kéo. Lực kéo càng gần 0 thì hệ số càng vọt lên không giới hạn, còn ở đúng số 0 thì hệ số bằng 0. Trong hình, ngưỡng được vẽ lớn hơn thật rất nhiều để nhìn cho rõ.](figs/08-vi.svg)

Vậy lực kéo gần bằng $0$ còn gây hại hơn lực kéo bằng $0$. Vì thế, trước khi tính, người ta đặt một cái **ngưỡng**, lực nào không vượt ngưỡng thì coi như bằng $0$. Ngưỡng cao bao nhiêu? Phải so với độ lệch khi đo. Thước chỉ đúng đến một phần nghìn thì đừng tin một lực kéo yếu hơn lực mạnh nhất cả nghìn lần, vì trên đường về độ lệch sẽ lớn bằng chính mũi tên. Ở máy ép, lực mạnh nhất là $1$, ngưỡng là $0{,}001$, và $0{,}000001$ còn thấp hơn ngưỡng nhiều. Làm thế ta mất một chút sự thật, tức là phần ít ỏi đã lọt qua được. Bù lại, ngọn núi biến mất.

## Con đường đã đi

![Hình 9. Đường đến một câu trả lời thật thà.](figs/09-vi.svg)

Oliver hạ tấm bảng cũ xuống, viết tấm mới: TRẢ LẠI NHỮNG GÌ CÒN BIẾT. Cậu trả cái đĩa vẫn là cái đĩa, kèm một mẩu giấy ghi "chưa rõ chiều cao". Chẳng ai nói được đĩa ấy là của ai, nên thầy giáo và bác thợ mộc nhường cho em gái, vì chỉ mình em dùng được. Em xuyên một cái que qua giữa đĩa, thế là có con quay.

Cô bé Alice vẫn nghĩ về cái ngưỡng. Họ đã vứt đi một lực kéo vì thấy quá nhỏ. Nhưng số $1$ đứng cạnh số $20$ thì đâu phải hạt bụi, thế mà vẫn có lúc người ta muốn bỏ. Nếu được phép bỏ những thứ nhỏ thì bỏ đến đâu là vừa?

## Bí mật toán học

> Cho $A=U\Sigma V^{\mathsf T}$ có $m$ hàng, $n$ cột và hạng $r$. Bảng $\Sigma^+$ có $n$ hàng, $m$ cột. Trên đường chéo chính là $1/\sigma_1,\dots,1/\sigma_r$, mọi chỗ khác là $0$.
>
> **Giả nghịch đảo:** $A^+=V\Sigma^+U^{\mathsf T}=\dfrac{1}{\sigma_1}\mathbf v_1\mathbf u_1^{\mathsf T}+\dots+\dfrac{1}{\sigma_r}\mathbf v_r\mathbf u_r^{\mathsf T}$.
>
> **Tìm ra được gì:** $\mathbf x^+=A^+\mathbf b$ làm cho $\lVert A\mathbf x-\mathbf b\rVert$ nhỏ nhất. Trong mọi $\mathbf x$ làm được điều đó, đó là vector duy nhất có độ dài $\lVert\mathbf x\rVert$ nhỏ nhất.
>
> **Bốn luật:** $AA^+A=A$, $\;A^+AA^+=A^+$, $\;(AA^+)^{\mathsf T}=AA^+$, $\;(A^+A)^{\mathsf T}=A^+A$. Chỉ có một ma trận tuân theo cả bốn.
>
> **Khi có ngưỡng** $\tau>0$: mỗi $\sigma_i\le\tau$ được coi là $0$.

Ở đây $\mathbf b$ là số chỉ, $A\mathbf x$ là số chỉ đáng lẽ phải có nếu $\mathbf x$ đúng, và hai vạch đứng đo độ lệch giữa hai thứ ấy. Ký hiệu $\tau$ là chữ tau trong tiếng Hy Lạp. Luật thứ ba và thứ tư nói rằng chuyến khứ hồi vẫn như cũ khi đổi hàng thành cột. Với một phép chiếu, điều đó cũng có nghĩa là chiếu vuông góc.

Vì sao chỉ có một ma trận như thế? Cứ thử với hai cái cân. Số chỉ $(3;1)$ đi về rồi lại đi. Theo luật thứ nhất và luật thứ ba, số chỉ ấy phải rơi đúng vào hình chiếu vuông góc là $(1;2)$. Theo luật thứ hai, đường về từ $(3;1)$ khi ấy cũng giống như đường về từ $(1;2)$. Vậy chỉ cần biết câu trả lời cho $(1;2)$. Cặp cân nặng $(1;0)$ cho ra $(1;2)$, cặp $(0{,}2;0{,}4)$ và mọi cặp khác trên đường thẳng ở Hình 6 cũng thế. Bây giờ cho các cặp ấy đi rồi về. Theo luật thứ tư, cặp nào cũng được chiếu vuông góc xuống đường thẳng qua gốc tọa độ và $(1;2)$ phía những quả lê, và chúng gặp nhau tại $(0{,}2;0{,}4)$. Vậy bốn luật không để lại lựa chọn nào khác. Với các bảng số khác, lý do cũng như vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hướng bị mất | Quả cầu, khối trụ, con quay cùng ra một cái đĩa | Biết khi nào không có đường về thật sự |
| Giả nghịch đảo | Đã kéo bao nhiêu thì chia bấy nhiêu, còn lại gửi số 0 | Quay về đến chỗ còn nhìn thấy |
| Nghiệm ngắn nhất | Góc vuông ở (3; 3) | Chọn giữa nhiều nghiệm |
| Điểm gần nhất | Từ (3; 1) đi thẳng góc đến đường thẳng | Trả lời khi các số chỉ không khớp nhau |
| Đi rồi về | Cái đĩa vẫn là cái đĩa | Nhận ra một phép chiếu |
| Ngưỡng | Đường cong bị cắt trước khi vọt lên | Không để một độ lệch nhỏ thành ngọn núi |

## Thử nghĩ xem

1. Một cỗ máy có tấm biển $\begin{pmatrix}2&0\\0&0\end{pmatrix}$. Có người đưa bạn $(6;4)$ và bảo mũi tên này từ máy ấy đi ra. Giả nghịch đảo trả lời thế nào, và phần nào của $(6;4)$ không thể do máy làm ra?
2. Một quả lê nhỏ và hai quả lê to nặng tất cả là $10$. Tấm biển là 1 2, giả nghịch đảo là một cột gồm $1/5$ và $2/5$. Tính ra được cân nặng nào? Hãy tìm một cặp khác cũng đúng rồi so độ dài.
3. Một máy giữa có ba lực kéo $8$, $2$ và $0{,}0005$. Thước của bạn chỉ đúng đến một phần nghìn. Trên đường về phải nhân với những số nào?

::: {.answers}
**Lời giải.** 1. Câu trả lời là $(3;0)$, và $(3;0)$ cho ra $(6;0)$. Phần $(0;4)$ không thể đi ra từ máy, vì hướng ấy không bao giờ có gì đến. 2. $x=2$ và $y=4$, vì $2+2\cdot4=10$. Cặp $(10;0)$ cũng đúng, nhưng dài $10$, còn $(2;4)$ chỉ dài $\sqrt{20}\approx4{,}47$. 3. Một phần nghìn của $8$ là $0{,}008$, mà $0{,}0005$ còn nhỏ hơn. Vậy các số là $1/8$, $1/2$ và $0$.
:::

## Ghi chú lịch sử

**Bốn đẳng thức và một cầu thang không thể có.** Năm 1955, khi còn ở Cambridge, Roger Penrose công bố bốn đẳng thức này và chứng minh rằng mỗi ma trận có đúng một ma trận đi kèm thỏa mãn cả bốn. Một năm trước đó, nhân đại hội toán học ở Amsterdam, ông xem một triển lãm tranh in của M. C. Escher. Về sau ông cùng cha là Lionel viết về những vật không thể có thật, trong đó có một cầu thang lúc nào cũng đi lên, và Escher đã đưa nó vào một bức tranh. Năm 2020, Penrose nhận giải Nobel Vật lý cho công trình về lỗ đen. Từ lỗ đen cũng không có đường quay về.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Roger Penrose", MacTutor, Đại học St Andrews. Escher in The Palace, "Ascending and Descending", 2018.*

**Hai cái tên và một chỗ nhầm.** Cỗ máy trong truyện này thường được gọi là giả nghịch đảo Moore-Penrose. Trong bài viết về lịch sử các giá trị kỳ dị, G. W. Stewart ghi hai năm bên cạnh cái tên ấy, 1920 cho E. H. Moore và 1955 cho Penrose, rồi giảng trong ba dòng cách tính: chỗ nào giá trị kỳ dị khác $0$ thì chia, chỗ nào bằng $0$ thì để $0$. Nhưng công thức in ngay sau đó lại đặt $U$ ở trước và $V^{\mathsf T}$ ở sau, như lúc đi vào. Trên đường về, hai máy ấy phải đổi chỗ. Vì vậy lần nào cũng nên kiểm tra lại: máy cuối phải làm ngược trước tiên.

*Nguồn: G. W. Stewart, "On the Early History of the Singular Value Decomposition", SIAM Review 35, 1993, trang 563.*
