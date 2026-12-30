---
title: Chiếc máy thè lưỡi
form: 2
quote: "Khi máy thè lưỡi, xin quý khách xem lại câu hỏi. Máy thì đã xem rồi."
by: "Sách hướng dẫn dùng máy đồng, mục Bệnh thường gặp"
---

Chiếc máy đã thè lưỡi với bác Henry vài lần, nhưng vì một cái cây thì đây là lần đầu. Máy bằng đồng, có một tay quay, một cái núm và bốn ô cửa nhỏ. Bốn ô cửa hiện bốn chữ số đầu của một số, còn cái núm cho biết số ấy dài bao nhiêu chữ số. Từ chữ số thứ năm trở đi thì máy làm tròn hết. Gặp phép tính không sao làm nổi, máy đẩy ra một dải giấy trắng rồi đứng im chờ.

Lần này bác Henry chỉ hỏi độ dốc của một đường thẳng. Vẫn là cái cây hôm trước, vẫn các chiều cao $2;3;5;5;8$. Có điều bác chép năm chủ nhật theo cuốn sổ lớn của đài thiên văn, nơi tuần được đếm từ đêm đầu tiên, nên chúng mang số từ $1560$ đến $1564$. Độ dốc là $1{,}4$, ta biết rồi. Oliver quay máy thêm lần nữa, thật chậm, vừa quay vừa đọc to từng số, phòng khi máy nghe nhầm. Cái lưỡi lại thò ra, lần này dài hơn.

![Hình 1. Máy bị hỏi 100 chia cho 0, và trả lời bằng cái lưỡi.](figs/01-vi.svg)

Nó đã nuốt phải thứ gì vậy?

## Hai ổ bánh và một mẩu vụn

Tính tuần theo cuốn sổ lớn thì phương trình chuẩn thành ra thế này:

$$\begin{aligned}5a+7810\,b&=23\\7810\,a+12\,199\,230\,b&=35\,940\end{aligned}$$

Muốn khử $a$, lấy năm lần phương trình thứ hai trừ đi $7810$ lần phương trình thứ nhất. Máy đã làm đúng như vậy. Đây là bài làm của nó, đặt cạnh bài làm trên giấy, nơi viết bao nhiêu chữ số cũng được.

| | Trên giấy | Qua bốn ô cửa |
|---|---:|---:|
| $5\cdot35\,940$ | $179\,700$ | $179\,700$ |
| $7810\cdot23$ | $179\,630$ | $179\,600$ |
| Hiệu: vế phải | **70** | **100** |
| $5\cdot12\,199\,230$ | $60\,996\,150$ | $61\,000\,000$ |
| $7810\cdot7810$ | $60\,996\,100$ | $61\,000\,000$ |
| Hiệu: số đứng cạnh $b$ | **50** | **0** |

Trên giấy, $50b=70$ nên $b=1{,}4$. Còn máy thì đọc được $0\cdot b=100$, mà chẳng có số $b$ nào như thế. Máy không hỏng, và lần làm tròn nào của nó cũng đúng.

Giáo sư Abel kể chuyện một bác thợ làm bánh muốn biết một mẩu vụn nặng bao nhiêu. Bác cân ổ bánh có mẩu vụn, cân ổ bánh không có mẩu vụn, rồi trừ. Trên chiếc cân dùng để cân bánh, hai lần cân ra y như nhau. Ở đây mẩu vụn là $50$, mỗi ổ bánh là $61$ triệu, và mẩu vụn nằm khuất phía sau ô cửa cuối cùng.

![Hình 2. Hai tích chỉ bắt đầu khác nhau ở chữ số thứ bảy. Làm tròn xong, cả hai lần ô cửa đều hiện 6100.](figs/02-vi.svg)

Oliver đòi một chiếc máy tám ô cửa. Với cái cây này thì đủ dùng. Nhưng ở một đài thiên văn già gấp trăm lần, hai tích ấy sẽ dài mười hai chữ số, mà vẫn chỉ hơn kém nhau $50$. Nên hỏi hai ổ bánh ấy ở đâu ra thì hơn.

Chúng từ các cột mà ra. Một cột là $(1;1;1;1;1)$, cột kia là $(1560;\dots;1564)$, và cột sau gần bằng $1562$ lần cột trước. Vẽ thành mũi tên thì hai cột chỉ gần như cùng một hướng. Góc giữa chúng chỉ bằng một phần hai mươi độ, cỡ góc giữa kim giờ và kim phút đúng nửa giây sau mười hai giờ trưa. Nhìn thẳng vào cột thì vẫn còn thấy khác, vì $1560$ và $1562$ khác nhau ở chữ số thứ tư. Nhưng $A^{\mathsf T}A$ đem cột nhân với cột, và nhân xong, chỗ khác nhau lùi ra tận chữ số thứ bảy. Muốn ghi đủ các tích, phải có gần gấp đôi số chữ số so với các cột.

![Hình 3. Bên trái là hai cột gần như song song (góc vẽ lớn hơn thật rất nhiều). Bên phải vẫn là năm chủ nhật ấy, nhưng đếm từ tuần ở giữa.](figs/03-vi.svg)

## Đếm từ giữa ra

Cô bé Alice gạch hết các số tuần to tướng và đếm lại từ chủ nhật ở giữa. Hai tuần trước đó là $-2$, hai tuần sau đó là $2$. Gọi tên các tuần thế nào thì cái cây cũng lớn như vậy, còn các phương trình thì gọn hẳn đi.

| Đếm tuần từ | Tên các tuần | Phương trình chuẩn |
|---|---|---|
| đêm đầu tiên | $1560;\dots;1564$ | $5a+7810b=23$ và $7810a+12\,199\,230b=35\,940$ |
| chủ nhật đầu tiên | $0;1;2;3;4$ | $5a+10b=23$ và $10a+30b=60$ |
| chủ nhật ở giữa | $-2;-1;0;1;2$ | $5a=23$ và $10b=14$ |

Ở hàng cuối, hai ẩn đã buông tay nhau ra. $a=4{,}6$ là chiều cao ở tuần giữa, $b=1{,}4$ là độ dốc, và chẳng phải lấy số lớn nào trừ số lớn nào. Lý do nằm ở tích vô hướng. Trong $A^{\mathsf T}A$, những số nằm ngoài đường chéo chính là tích vô hướng của cột này với cột khác, mà hai cột vuông góc thì tích vô hướng bằng $0$. **Nếu các cột đôi một vuông góc thì ẩn nào tìm riêng ẩn ấy.**

Nhưng không phải bảng nào cũng có một điểm giữa cứu được. Muốn khớp một đường cong thì phải thêm cột thứ ba, gồm các bình phương $t^2$ của số tuần. Tích vô hướng của cột này với cột toàn số $1$ là tổng các bình phương ấy, mà tổng đó thì đếm từ đâu cũng khác $0$. Cần một cách làm dùng được cho mọi bộ cột độc lập tuyến tính.

## Bớt cái bóng đi

Gram và Schmidt, hai người ta đã gặp ở chương 10, có một cách như vậy, và cách ấy ngắn thôi. Lần lượt xét từng cột. Với mỗi cột, bớt đi cái bóng của nó trên những cột đã làm xong, tức là hình chiếu vuông góc của nó. Phần còn lại vuông góc với những cột ấy. Rồi chia phần còn lại cho độ dài của chính nó, để được độ dài $1$.

Tìm cái bóng thì làm như lúc cân mèo, có điều chỉ còn một ẩn. Bóng của cột tuần trên cột toàn số $1$ là $s$ lần cột toàn số $1$, và phần còn lại phải vuông góc với cột ấy: $\text{toàn số 1}\cdot(\text{tuần}-s\,\text{toàn số 1})=0$. Tích vô hướng của cột toàn số $1$ với cột tuần là tổng các tuần, $7810$; với chính nó là $5$. Vậy $7810-5s=0$ và $s=1562$. Nói chung, lấy tích vô hướng của hai cột, chia cho tích vô hướng của cột làm trước với chính nó.

| Cột | Bóng trên các cột trước | Phần còn lại | Độ dài | Mũi tên dài 1 |
|---|---|---|---:|---|
| toàn số $1$ | chưa có, vì là cột đầu | $(1;1;1;1;1)$ | $\sqrt5=2{,}236$ | $\mathbf q_1$ |
| tuần | $7810/5=1562$ lần cột toàn số $1$ | $(-2;-1;0;1;2)$ | $\sqrt{10}=3{,}162$ | $\mathbf q_2$ |

Hàng thứ hai tự tìm ra tuần ở giữa, dù chẳng ai bảo phải đi tìm.

![Hình 4. Bớt cái bóng đi. Phần còn lại vuông góc với cột toàn số 1.](figs/04-vi.svg)

Alice chưa yên tâm. Bác Henry đo cây ở các tuần từ $1560$ đến $1564$, mà giờ các tuần ấy biến đâu mất. Có phải mọi người đã lén đổi đề bài không? Không, vì bớt đi bao nhiêu đều được ghi vào một ma trận nhỏ thứ hai. Ma trận ấy cho biết pha các cột cũ từ hai mũi tên mới ra sao: cột toàn số $1$ là $\sqrt5$ lần $\mathbf q_1$, cột tuần là $1562\sqrt5$ lần $\mathbf q_1$ cộng với $\sqrt{10}$ lần $\mathbf q_2$.

$$\begin{bmatrix}1&1560\\1&1561\\1&1562\\1&1563\\1&1564\end{bmatrix}=\begin{bmatrix}\mathbf q_1&\mathbf q_2\end{bmatrix}\begin{bmatrix}\sqrt5&1562\sqrt5\\0&\sqrt{10}\end{bmatrix}$$

Đó là **phân rã QR**, viết gọn là $A=QR$. $Q$ chứa các mũi tên dài $1$ và đôi một vuông góc. $R$ là người giữ sổ: các độ dài ghi trên đường chéo chính, các cái bóng ghi ở phía trên. Góc dưới bên trái của $R$ là số $0$, vì cột đầu đã xong từ lúc chưa có $\mathbf q_2$.

![Hình 5. A = QR cho năm chủ nhật, viết với bốn chữ số. Q giữ các góc vuông, R giữ các độ dài và các cái bóng.](figs/05-vi.svg)

## Đi từ bậc dưới cùng

::: {.verse}
**Chiếc máy phân trần**

| Tôi có bốn ô cửa,
| Chỉ nhìn được bốn thôi.
| Hai số to đùng ấy
| Trông y hệt, ông ơi.
|
| Ông hỏi chút vụn bánh
| Chênh giữa hai ổ này.
| Tôi dòm hoài chẳng thấy,
| Nên thè lưỡi ra đây.
|
| Xin cất hai ổ lớn,
| Đem vụn bánh ra bàn.
| Tôi đếm từng mẩu một,
| Đủ cả, chẳng kêu van.
:::

Giờ có thể tìm đường thẳng tốt nhất mà không cần tới $A^{\mathsf T}A$. Giá trị khớp được pha từ $\mathbf q_1$ và $\mathbf q_2$. Cần bao nhiêu phần $\mathbf q_1$, bao nhiêu phần $\mathbf q_2$? Các chiều cao $\mathbf y$ gồm ba thứ cộng lại: một ít $\mathbf q_1$, một ít $\mathbf q_2$ và phần dư. Đem tất cả nhân vô hướng với $\mathbf q_1$. Phần $\mathbf q_2$ cho $0$, phần dư cũng cho $0$, vì cả hai đều vuông góc với $\mathbf q_1$. Chỉ còn lại đúng lượng $\mathbf q_1$, bởi $\mathbf q_1\cdot\mathbf q_1=1$. Vậy hai lượng cần tìm là

$$\mathbf q_1\cdot\mathbf y=\frac{23}{\sqrt5}=10{,}29,\qquad \mathbf q_2\cdot\mathbf y=\frac{14}{\sqrt{10}}=4{,}427$$

Còn cặp số $(a;b)$ thì pha hai cột cũ, và nhìn vào $R$ là biết pha như thế thành ra bao nhiêu phần của mỗi mũi tên. Hai bên phải bằng nhau, $R\hat{\mathbf x}=Q^{\mathsf T}\mathbf y$, viết bằng số là

$$\begin{aligned}2{,}236\,a+3493\,b&=10{,}29\\3{,}162\,b&=4{,}427\end{aligned}$$

Đây là một cầu thang, và phải bắt đầu từ bậc dưới cùng. Phương trình cuối chỉ có một ẩn, nên $b=4{,}427/3{,}162=1{,}400$. Có $b$ rồi thì bước lên một bậc: $a=(10{,}29-3493\cdot1{,}4)/2{,}236=-2182$. Bước nào cũng làm được trong bốn ô cửa. Bác Henry quay máy, máy kêu ù ù, và cái lưỡi nằm yên trong miệng.

![Hình 6. Cầu thang được giải từ dưới lên. Mỗi bậc chỉ thêm một ẩn mới.](figs/06-vi.svg)

Số $-2182$ làm Oliver nhìn xuống bãi cỏ với vẻ kính nể. Đó là chiều cao mà đường thẳng nói về tuần $0$, đêm đầu tiên của đài thiên văn: khi ấy cái cây nằm sâu gần $22$ mét dưới lòng đất. Không ai nên hỏi đường thẳng về một đêm xa như thế, nhưng xét như một con số thì nó đúng. Để dự đoán tuần tới, Alice dùng đường thẳng tính từ tuần giữa, với $4{,}6$ và $1{,}4$, vì một số như $-2182$ đã chiếm hết bốn ô cửa, chẳng còn ô nào cho mi-li-mét.

## Dải ruy băng cắt làm ba

Oliver mong rằng cách làm kỹ hơn thì cho đường thẳng tốt hơn, với tổng bình phương nhỏ hơn. Không phải vậy. Nếu tính không làm tròn, cả hai lối đều dẫn tới cùng một chân đường vuông góc. Cứ lấy một dải ruy băng mà xem, dài bằng bình phương độ dài của $\mathbf y$, tức là $4+9+25+25+64=127$. Các chiều cao là tổng của ba mũi tên đôi một vuông góc, nên định lý Pythagoras cắt dải ấy làm ba:

$$127=10{,}29^2+4{,}427^2+1{,}6=105{,}8+19{,}6+1{,}6$$

![Hình 7. Bình phương độ dài của các chiều cao, cắt làm ba khúc. Chọn a và b thế nào cũng chỉ với tới hai khúc đầu.](figs/07-vi.svg)

Khúc đầu thuộc về chiều cao trung bình, khúc giữa thuộc về độ lớn lên, khúc cuối thuộc về cỏ ướt và những chiếc lá mệt. Chọn $a$ và $b$ thế nào cũng chỉ với tới hai khúc đầu. Khúc $1{,}6$ vuông góc với mọi điều một đường thẳng nói được, nên không cách nào làm nó ngắn đi.

Cũng có khi cách này chịu thua. Năm lần đo trong một buổi chiều của Oliver mang các tuần $(2;2;2;2;2)$. Bớt bóng đi thì chẳng còn gì. Độ dài bằng $0$, số $0$ ấy rơi đúng vào đường chéo chính của $R$, và không ai chia cho $0$ được. Lần này cái lưỡi là câu trả lời đúng, vì những số đo ấy không biết gì về độ dốc.

| | Qua $A^{\mathsf T}A$ | Qua $A=QR$ |
|---|---|---|
| Khối lượng tính toán, khi bảng nhiều hàng | ít hơn, chừng một nửa | nhiều hơn, chừng gấp đôi |
| Số chữ số cần giữ | có khi gấp đôi so với các cột | cỡ bằng các cột là được |
| Nếu tính chính xác | cùng một đường thẳng | cùng một đường thẳng |
| Dùng được khi | các cột không gần song song | kể cả khi các cột gần song song, miễn là máy còn phân biệt được |

Khi một chương trình thống kê kẻ đường thẳng qua số liệu của mười nghìn bệnh nhân, thường thì nó đi lối $QR$. Có điều nó không bớt bóng. Trên một chiếc máy có làm tròn, bớt bóng nhiều lần thì chính các góc vuông cũng méo dần. Vì vậy các chương trình dùng gương. Gương lật từng cột tới đúng chỗ mà $R$ cần, và vì soi gương thì độ dài không đổi, nên sai số nhỏ cũng không bị phóng to lên. Hai chữ $Q$ và $R$ vẫn mang nghĩa như ở đây. Còn nếu chính số đo đã xấu thì cách nào cũng đành chịu, và truyện cuối của chương sẽ kể về chuyện ấy.

## Con đường đã đi

![Hình 8. Từ hai cột gần song song tới một đáp số đáng tin.](figs/08-vi.svg)

::: {.verse}
**Thang trèo từ dưới**

| Bóng đâu ta bớt bóng đi,
| Phần còn vuông góc, sổ thì ghi theo.
| Thang này từ dưới mà trèo,
| Bậc nào cũng dễ, khỏi leo hai lần.
| Lối nào rồi cũng một phần
| Dư ra, chẳng bớt, khỏi cần hỏi thêm.
:::

Bác Henry tra dầu cho tay quay, coi như lời xin lỗi. Alice thì vẫn nghĩ về chủ nhật ở giữa, nơi góc vuông tự đến mà chẳng ai phải làm gì. Có những cột nào khác tự chúng đã vuông góc với nhau, không chỉ hai cột mà muốn bao nhiêu cũng có không? Giáo sư Abel bảo là có, và cô vừa nghe thấy chúng sáng nay, lúc Oliver hát trong nhà tắm.

## Bí mật toán học

> **Phân rã QR.** Cho ma trận $A$ cỡ $m\times n$ có các cột độc lập tuyến tính. Khi đó $A=QR$, trong đó các cột của $Q$ có độ dài $1$ và đôi một vuông góc, tức là $Q^{\mathsf T}Q=I$, còn $R$ là ma trận tam giác trên cỡ $n\times n$ với các số dương trên đường chéo chính.
>
> **Bình phương tối thiểu bằng QR.** Nghiệm bình phương tối thiểu duy nhất của $A\mathbf x=\mathbf b$ chính là nghiệm của
> $$R\,\hat{\mathbf x}=Q^{\mathsf T}\mathbf b,$$
> và ta tìm ra bằng cách giải từ phương trình cuối lên.
>
> **Các bình phương độ dài.** Giá trị khớp là $A\hat{\mathbf x}=QQ^{\mathsf T}\mathbf b$, và $\lVert\mathbf b\rVert^2=\lVert Q^{\mathsf T}\mathbf b\rVert^2+\lVert\mathbf b-A\hat{\mathbf x}\rVert^2$.

"Tam giác trên" nghĩa là phía dưới đường chéo chính chỉ có số $0$. Đó chính là cái cầu thang. $Q^{\mathsf T}Q=I$ nói rằng mỗi mũi tên có tích vô hướng $1$ với chính nó và $0$ với các mũi tên khác. Đừng đổi chỗ: với một bảng dài, $QQ^{\mathsf T}$ không phải là $I$ mà là ma trận chiếu, đưa $\mathbf b$ tới giá trị khớp của nó.

Công thức đầu suy ra từ phương trình chuẩn. Thay $A=QR$ vào, ta có $R^{\mathsf T}Q^{\mathsf T}QR\hat{\mathbf x}=R^{\mathsf T}Q^{\mathsf T}\mathbf b$. Đoạn giữa là $I$, còn $R^{\mathsf T}$ khả nghịch nên bỏ được ở cả hai vế.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mất chữ số | Mẩu vụn cân chung với cả ổ bánh | Hiểu vì sao $A^{\mathsf T}A$ có thể hỏng trên máy |
| Cột gần song song | Hai kim đồng hồ vừa quá mười hai giờ | Thấy chỗ nguy trước khi tính |
| Cột vuông góc | Đếm tuần từ chủ nhật ở giữa | Tìm riêng từng ẩn |
| Gram và Schmidt | Bớt cái bóng, rồi chia cho độ dài | Tạo góc vuông từ các cột độc lập |
| $A=QR$ | Các mũi tên và người giữ sổ | Thay cột mới mà không mất gì |
| $R\hat{\mathbf x}=Q^{\mathsf T}\mathbf b$ | Cầu thang trèo từ dưới lên | Giải mà không cần $A^{\mathsf T}A$ |
| Ba khúc | Dải ruy băng dài $127$ | Thấy khúc nào không ai với tới |

## Thử nghĩ xem

1. $A$ có hai cột $(1;2;2)$ và $(3;3;0)$. Hãy tìm $Q$ và $R$ bằng cách bớt bóng.
2. Dùng chúng để tìm nghiệm bình phương tối thiểu khi $\mathbf b=(6;3;3)$. Bình phương độ dài của phần dư là bao nhiêu? Hãy tìm từ dải ruy băng trước, rồi từ phần dư sau.
3. Người em họ của bác Henry đếm tuần từ ngày dựng thành Rome. Trong $R$, số nào thay đổi, số nào giữ nguyên?

::: {.answers}
**Lời giải.** 1. Cột đầu dài $3$, nên $\mathbf q_1=(1;2;2)/3$. Tích vô hướng của nó với cột thứ hai là $3$, và cái bóng là $3\mathbf q_1=(1;2;2)$. Còn lại $(2;1;-2)$, cũng dài $3$, nên $\mathbf q_2=(2;1;-2)/3$, và $R$ có hai hàng $(3;3)$ và $(0;3)$. 2. $\mathbf q_1\cdot\mathbf b=6$ và $\mathbf q_2\cdot\mathbf b=3$. Đi từ dưới lên: $3x_2=3$ nên $x_2=1$, rồi $3x_1+3=6$ nên $x_1=1$. Dải ruy băng dài $36+9+9=54$, còn lại $54-36-9=9$. Giá trị khớp là $(4;5;2)$, phần dư là $(2;-2;1)$, và $4+4+1=9$. 3. Riêng con số ở góc trên bên phải thay đổi, vì nó bằng tuần trung bình nhân với $\sqrt5$. Các tuần tính từ trung bình vẫn như cũ, nên hai số trên đường chéo chính cũng vậy.
:::

## Ghi chú lịch sử

**Hai chữ cái.** Vì sao lại là $Q$ và $R$? Cleve Moler, một nhà toán học tính toán, giải thích rằng $Q$ đứng thay cho chữ O trong "orthogonal" (vuông góc), còn $R$ lấy từ "right" (bên phải), một cách gọi khác của "tam giác trên": các số của $R$ nằm về bên phải đường chéo chính. Cách dùng gương là của Alston Householder, người làm việc ở Phòng thí nghiệm Quốc gia Oak Ridge và công bố nó năm 1958 trên tạp chí của hội ACM. Moler cũng nói vì sao những ma trận như thế có lợi cho máy tính: phép tính với ma trận trực giao không làm sai số lớn lên, dù là sai số có sẵn trong số liệu hay sai số do làm tròn.

*Nguồn: Cleve Moler, "Householder Reflections and the QR Decomposition", Cleve's Corner, 3 tháng 10 năm 2016.*
