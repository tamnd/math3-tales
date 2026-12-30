---
title: Cái bóng của ngọn tháp
form: 2
---

Người trông tháp đồng hồ không được rời cái đồng hồ nửa bước, thành ra súp phải tự tìm đến với ông. Nó đi trên con đường cũ, trong cái liễn xanh quấn khăn, nhờ xe của bác hàng bánh. Con đường thẳng tắp nhưng không chạy qua tháp. Đến một chỗ nào đó xe phải dừng, rồi phải có người bưng liễn súp băng qua cánh đồng.

Cánh đồng ấy mọc đầy tầm ma, thứ cây lá có lông, chạm vào là rát. Tuần này người bưng súp là Oliver, mà cái quần dài cuối cùng của Oliver đã ngắn cũn từ hồi tháng ba.

Vì thế, lần đầu tiên trong đời, cậu tán thành việc đo trước khi làm. Dọc đường có những cột đá đánh số. Xe nên dừng ở cột nào để hai đầu gối gặp ít tầm ma nhất? Mấy câu trả lời đầu tiên cậu phải trả bằng chính hai đầu gối. Hôm thứ Hai cậu đi từ cột $1$, hôm thứ Ba từ cột $3$, hôm thứ Tư từ cột $2$. Cô bé Alice cầm một cây sào trồng đậu đi sau, đo từng quãng. Mọi độ dài trong truyện này đều tính bằng cây sào ấy, vì cô chỉ có cái đó để đo.

| Xe dừng ở | Quãng đường qua đám tầm ma | Hai đầu gối |
|---|---:|---|
| cột 1 | 2,83 | thảm |
| cột 2 | 1 | còn chịu được |
| cột 3 | 2 | rát cả trước lẫn sau |

![Hình 1. Con đường cũ với các cột đá, ngọn tháp, và ba lối đi qua đám tầm ma.](figs/01-vi.svg)

"Cột số hai," Oliver tuyên bố, và vẽ lên cột một cái liễn nhỏ. Nhưng đường đâu phải chỉ có mấy cái cột. Trước cột $2$ có chỗ, sau cột $2$ cũng có chỗ, và chỗ nào xe cũng dừng được. Không ai thử hết được, dù có thay đầu gối mới.

## Mỗi giờ một cái bóng

Alice bèn nghĩ đến chuyện hỏi ngay ngọn tháp. Hễ trời nắng, bóng tháp lại vắt qua cánh đồng, qua cả mặt đường, trông như đang chỉ vào cái gì. Cô ngồi lên thành cầu cùng mèo Euclid, xem bóng chỉ đi đâu.

Bóng chỉ khắp nơi. Buổi sáng bóng cắt đường ở cột $3$, giữa trưa ở cột $2$, đến chiều thì ở cột $1$. Cái bóng cho biết mặt trời đang ở đâu, chứ chẳng để ý gì đến súp.

![Hình 2. Bóng tháp ở bốn thời điểm. Mỗi ngày chỉ một lần bóng nằm vuông góc với con đường. Trên bản đồ này, phía bắc ở dưới.](figs/02-vi.svg)

Nhưng giữa buổi sáng và buổi trưa có một lúc bóng tháp nằm vuông góc với con đường. Lúc ấy bóng cắt đường ở quá cột $2$ một chút, một chỗ không có số. Alice đặt vào đó một viên sỏi trắng. Cô ngờ ngợ điều gì về chỗ này, và cần làm rõ ba việc: viên sỏi nằm chính xác ở đâu, đó có phải là chỗ gần tháp nhất không, và vì sao.

## Viên sỏi nằm ở đâu

Trên bản đồ của Alice, con đường bắt đầu từ $(0;0)$ và chạy theo hướng $\mathbf a=(2;1)$. Cột $1$ ở $(2;1)$, cột $2$ ở $(4;2)$, và chỗ nào trên đường cũng là $c\,\mathbf a$ với một số $c$ nào đó. Ngọn tháp ở $\mathbf b=(4;3)$. Ta tìm số $c$ của viên sỏi.

Về viên sỏi, ta biết một điều: lối đi từ đó đến tháp, tức là $\mathbf b-c\,\mathbf a$, vuông góc với con đường. Vậy tích của lối đi ấy với $\mathbf a$ bằng $0$, và chỉ riêng điều kiện ấy đã cho ra $c$:

$$\langle\mathbf a,\ \mathbf b-c\,\mathbf a\rangle=0\qquad\Longrightarrow\qquad c=\frac{\langle\mathbf a,\mathbf b\rangle}{\langle\mathbf a,\mathbf a\rangle}=\frac{2\cdot4+1\cdot3}{2\cdot2+1\cdot1}=\frac{11}{5}=2{,}2$$

Viên sỏi nằm ở $2{,}2\cdot(2;1)=(4{,}4;\ 2{,}2)$. Từ đó đến tháp phải đi $(4;3)-(4{,}4;\ 2{,}2)=(-0{,}4;\ 0{,}8)$. Thử lại với hướng con đường: $-0{,}8+0{,}8=0$, đúng là vuông góc. Quãng này dài $\sqrt{0{,}8}\approx0{,}89$ sào, vậy cột $2$ đã khá gần, nhưng chưa phải chỗ tốt nhất.

![Hình 3. Đường tới tháp gồm một phần dọc theo con đường và một phần vuông góc với con đường. Chân của phần vuông góc là viên sỏi.](figs/03-vi.svg)

Chỗ $\mathbf p=c\,\mathbf a$ được gọi là **hình chiếu trực giao** của $\mathbf b$ lên con đường, hay **hình chiếu vuông góc** như ở trường phổ thông. "Chiếu" là chiếu bóng, còn "trực giao" cho biết phải chiếu bằng ánh sáng nào: thứ ánh sáng rọi vuông góc với con đường. Với nắng chiều thì công thức trên không còn đúng. Phần còn lại $\mathbf e=\mathbf b-\mathbf p$ gọi là **sai số**, dù chẳng có ai làm sai cả.

## Vì sao không chỗ nào gần hơn

Bây giờ cho xe dừng ở một chỗ khác, chẳng hạn cột $3$. Ngọn tháp, viên sỏi và cột $3$ làm thành một tam giác vuông tại viên sỏi. Lối đi qua đám tầm ma là cạnh huyền, và theo định lý Pythagoras, bình phương cạnh huyền tách làm hai phần. Một phần là $0{,}8$, của quãng từ viên sỏi đến tháp. Phần kia là của đoạn đường giữa viên sỏi và chỗ xe dừng.

| Xe dừng ở | Bình phương lối đi | Từ viên sỏi đến tháp | Từ viên sỏi đến chỗ dừng |
|---|---:|---:|---:|
| cột 1 | 8 | 0,8 | 7,2 |
| cột 2 | 1 | 0,8 | 0,2 |
| viên sỏi | 0,8 | 0,8 | 0 |
| cột 3 | 4 | 0,8 | 3,2 |

![Hình 4. Ai xuống xe ở cột 3 thì phải trả cho lối đi của viên sỏi, và trả thêm cho cả đoạn đường nữa.](figs/04-vi.svg)

Hàng nào cũng có $0{,}8$, không cách gì bớt được. Phần thứ hai là một bình phương nên không bao giờ âm, và chỉ bằng $0$ ở đúng viên sỏi. Vậy viên sỏi là chỗ gần tháp nhất trên cả con đường, kể cả so với những chỗ chưa ai thử, và không có chỗ thứ hai nào gần được bằng nó.

::: {.verse}
**Lời dặn người mặc quần đùi**

| Qua đồng đầy những tầm ma,
| Đi xiên một bước rát da mấy phần.
| Tìm nơi đường với bước chân
| Gặp nhau vuông góc, ấy gần nhất thôi.
| Dừng xe chệch một chút rồi,
| Đường dài thêm đó, lại ngồi xuýt xoa.
:::

## Cỗ máy làm ra bóng

Hôm thứ Năm, người trông tháp muốn ăn súp ngoài vườn. Hôm thứ Sáu, ông muốn ăn trên nóc chuồng gà. Mỗi chỗ lại phải tính từ đầu ư? Alice chỉ tìm hình chiếu của hai mũi tên $(1;0)$ và $(0;1)$. Đó là $\tfrac25(2;1)$ và $\tfrac15(2;1)$. Chỗ nào cũng pha được từ hai mũi tên ấy, mà tích thì tuyến tính, nên hình chiếu của chỗ ấy cũng pha y như vậy từ hai hình chiếu. Cô viết chúng thành hai cột của một ma trận:

$$P=\frac15\begin{pmatrix}4&2\\2&1\end{pmatrix},\qquad P\begin{pmatrix}4\\3\end{pmatrix}=\begin{pmatrix}4{,}4\\2{,}2\end{pmatrix}$$

Nếu bỏ chính viên sỏi vào $P$ thì sao? Viên sỏi đã nằm trên đường rồi, không chỗ nào trên đường gần viên sỏi hơn chính viên sỏi. Chiếu lần thứ hai không thay đổi gì nữa: $P^2=P$.

Ma trận này còn đối xứng: hai số ở hai bên đường chéo chính bằng nhau, nên $P^{\mathsf T}=P$. Đó là dấu hiệu của ánh sáng vuông góc. Số ở hàng thứ nhất, bên phải, là tích của $(1;0)$ với hình chiếu của $(0;1)$. Hãy tách $(1;0)$ thành hình chiếu và phần dư. Phần dư vuông góc với con đường nên không góp gì. Vậy chỉ còn tích của hai hình chiếu với nhau, $\tfrac25\cdot\tfrac15\cdot5=\tfrac25$. Số ở hàng thứ hai, bên trái, cũng là tích của hai hình chiếu ấy, theo thứ tự ngược lại.

Còn nắng trưa, rọi thẳng từ trên xuống dưới bản đồ, thì đưa $(x;y)$ đến $(x;\tfrac x2)$. Ma trận của nắng trưa có hai hàng $(1;0)$ và $(\tfrac12;0)$. Chiếu lần thứ hai cũng không thay đổi gì, nhưng ma trận không đối xứng, và chỗ tìm được, cột $2$, không phải chỗ gần nhất.

Có một việc $P$ chịu thua. Mèo Euclid lúc này đã ra ngồi sau tháp, ở $(3{,}4;\ 4{,}2)$. Hình chiếu của mèo là $(4{,}4;\ 2{,}2)$, trùng với của ngọn tháp. Chỉ nhìn viên sỏi thì không ai biết đó là bóng tháp hay bóng mèo, cho nên $P$ không có nghịch đảo, tức là không ma trận nào gỡ lại được việc của $P$. Cái mà $P$ quên đi là phần vuông góc với con đường. Đây chính là cách tách con ruồi trong thư viện: $P\mathbf b$ là phần nằm trong thế giới $W$, còn $\mathbf b-P\mathbf b$ là phần nằm trong $W^\perp$.

![Hình 5. Ngọn tháp và con mèo có chung một cái bóng. Cái bóng không biết ai đã làm ra mình.](figs/05-vi.svg)

## Con mèo và con chim sẻ

Sau tháp có người đang dựng một cái lán. Mới có hai thanh xà, từ cùng một góc vươn ra theo hai hướng $\mathbf a_1=(1;1;0)$ và $\mathbf a_2=(0;1;1)$, bên trên căng tạm một tấm bạt thay cho mái. Phía trên nữa, trên đầu một sợi dây thép, có con chim sẻ đậu ở $\mathbf b=(2;2;3)$. Mèo Euclid trèo lên tấm bạt rồi ngồi xuống đúng chỗ gần chim sẻ nhất. Làm sao nó tìm ra?

Oliver đề nghị lấy hình chiếu của chim sẻ lên từng thanh xà rồi cộng lại. Trên thanh thứ nhất cậu được $\tfrac42\mathbf a_1$, trên thanh thứ hai được $\tfrac52\mathbf a_2$. Cộng lại là $(2;\ 4{,}5;\ 2{,}5)$, cách chim sẻ $2{,}55$ sào. Mèo thì ngồi chỗ khác, gần hơn. Hai thanh xà không vuông góc với nhau, nên đi dọc thanh này cũng là đi được một phần dọc thanh kia. Phần ấy Oliver đã tính hai lần, giống như hai cây thước xiên bên bờ ao.

Điều kiện thì vẫn như trước. Sai số phải vuông góc với cả tấm bạt, mà từ chuyện cây bút chì ta biết chỉ cần thử hai lần, mỗi thanh xà một lần. Chỗ cần tìm là $\mathbf p=x_1\mathbf a_1+x_2\mathbf a_2$, và hai phép thử là $\langle\mathbf a_1,\mathbf b-\mathbf p\rangle=0$, $\langle\mathbf a_2,\mathbf b-\mathbf p\rangle=0$. Lấy phép thử thứ nhất. Tích của $\mathbf a_1$ với chim sẻ là $4$, với chính $\mathbf a_1$ là $2$, với $\mathbf a_2$ là $1$. Vậy phép thử nói rằng $4-2x_1-1x_2=0$. Phép thử thứ hai cũng thế, với số $5$ của chim sẻ, và ta được cả hai:

$$2x_1+x_2=4,\qquad x_1+2x_2=5$$

Đây gọi là **hệ phương trình chuẩn**, chữ "chuẩn" ở đây có nghĩa là vuông góc. Số $1$ trong mỗi phương trình là tích của hai thanh xà với nhau, đúng cái mà Oliver bỏ sót. Từ phương trình đầu có $x_2=4-2x_1$. Thay vào phương trình sau thì còn $8-3x_1=5$. Vậy $x_1=1$, $x_2=2$, chỗ ấy là $(1;3;2)$, sai số là $(1;-1;1)$, vuông góc với cả hai thanh xà và dài $\sqrt3\approx1{,}73$ sào. Mèo đang ngồi ở đó.

![Hình 6. Con chim sẻ, tấm bạt, và chỗ gần chim sẻ nhất trên tấm bạt.](figs/06-vi.svg)

![Hình 7. Tấm bạt nhìn thẳng từ trên xuống. Cộng hai hình chiếu trên hai thanh xà thì đi quá xa.](figs/07-vi.svg)

Vì sao chỗ ấy gần nhất? Cũng vì lý do của viên sỏi: từ bất cứ chỗ nào khác trên tấm bạt, bình phương quãng đường bằng $3$ cộng thêm một chút nữa. Chỗ gần nhất chỉ có một, và nếu không thanh xà nào là bội của thanh kia thì chỉ có một cách pha hai thanh để tới đó. Khi ấy hai phương trình có đúng một nghiệm. Nếu hai thanh nằm trên cùng một đường thẳng thì chúng chẳng đỡ được mái nào, chỉ phơi quần áo được thôi.

## Con đường đã đi

![Hình 8. Từ ba cột đá đến chỗ gần nhất trong một thế giới bất kỳ.](figs/08-vi.svg)

Bây giờ xe dừng ở viên sỏi trắng. Súp đến nơi nóng hơn trước, còn hai đầu gối của Oliver đang lành dần, tuy ai hỏi cậu cũng vén lên cho xem. Người trông tháp gửi lời cảm ơn, kèm hai cái thìa.

Tất cả chuyện này cần đến cái gì? Một góc vuông, và không phải thử lần nào nữa. Cùng một cách tính ấy tìm ra chỗ gần nhất trên một con đường, trên một mái lán, hay trong một thế giới trăm chiều. Sang chương sau, cách ấy còn tìm ra câu trả lời tốt nhất khi không có câu trả lời nào đúng. Chỉ có hệ phương trình là phiền, mà phiền là tại hai thanh xà ngả vào nhau. Nếu chúng vuông góc thì Oliver cứ việc cộng hai hình chiếu. Liệu có chỉnh được những thanh xà xiên cho vuông góc mà cái mái vẫn y nguyên không?

## Bí mật toán học

> **Trên một đường thẳng** đi qua $\mathbf 0$ theo hướng $\mathbf a\ne\mathbf 0$, hình chiếu của $\mathbf b$ là
>
> $$\mathbf p=\frac{\langle\mathbf a,\mathbf b\rangle}{\langle\mathbf a,\mathbf a\rangle}\,\mathbf a$$
>
> **Trên một không gian con $W$**, hình chiếu là vector $\mathbf p$ thuộc $W$ sao cho $\mathbf b-\mathbf p$ thuộc $W^\perp$. Với mọi $\mathbf w$ thuộc $W$ ta có
>
> $$\|\mathbf b-\mathbf w\|^2=\|\mathbf b-\mathbf p\|^2+\|\mathbf p-\mathbf w\|^2,$$
>
> nên $\mathbf p$ là chỗ gần nhất, và là chỗ duy nhất như thế.
>
> **Hệ phương trình chuẩn:** nếu các cột độc lập tuyến tính của $A$ sinh ra $W$ thì $\mathbf p=A\hat{\mathbf x}$, trong đó $A^{\mathsf T}A\,\hat{\mathbf x}=A^{\mathsf T}\mathbf b$.
>
> **Ma trận chiếu** $P=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ cho $\mathbf p=P\mathbf b$. Ta có $P^2=P$ và $P^{\mathsf T}=P$. Nếu các cột trực chuẩn, viết là $Q$, thì chỉ còn $P=QQ^{\mathsf T}$.

Các cột của $A$ là các thanh xà. Vì thế $A^{\mathsf T}A$ là bảng tích của chúng với nhau, còn $A^{\mathsf T}\mathbf b$ là các tích của chúng với con chim sẻ. Số $-1$ nhỏ chỉ nghịch đảo, tức là ma trận gỡ lại việc của $A^{\mathsf T}A$ (chương 3). Có ma trận ấy là vì khi các cột độc lập tuyến tính, hệ phương trình chuẩn có đúng một nghiệm. Cái mũ trên $\hat{\mathbf x}$ có nghĩa là "những con số tốt nhất ta có thể có". Chúng không nhất thiết đưa ta tới đúng $\mathbf b$.

## Sổ tay của Alice

| Ý chính | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hình chiếu lên đường thẳng | Viên sỏi trắng trên đường | Tìm chỗ gần nhất bằng một phép chia |
| Sai số | Lối đi qua đám tầm ma, vuông góc với đường | Biết mình còn cách bao xa |
| Chỗ gần nhất | Tam giác vuông tại viên sỏi | Tin chắc không có chỗ nào hơn |
| $P^2=P$ | Viên sỏi là hình chiếu của chính nó | Nhận ra một phép chiếu |
| Không có nghịch đảo | Tháp và mèo chung một cái bóng | Biết điều gì đã mất |
| Hệ phương trình chuẩn | Mèo trên tấm bạt, sai số vuông góc với cả tấm bạt | Tìm chỗ gần nhất trong một thế giới rộng hơn |

## Thử nghĩ xem

1. Tìm hình chiếu của $(1;2;6)$ lên đường thẳng theo hướng $(1;1;1)$, rồi thử lại xem sai số có vuông góc với đường thẳng không.
2. Một chỗ đã nằm sẵn trong $W$ thì hình chiếu lên $W$ là gì? Còn hình chiếu của một mũi tên vuông góc với cả $W$?
3. Hai thanh xà vuông góc với nhau, theo hai hướng $(1;1)$ và $(1;-1)$. Bây giờ cộng hai hình chiếu của $(3;1)$ lên chúng thì có đúng không? Hãy thử.

::: {.answers}
**Lời giải.** 1. Hai tích là $9$ và $3$, nên $c=3$ và hình chiếu là $(3;3;3)$. Sai số $(-2;-1;3)$ có tích với hướng ấy là $-2-1+3=0$. 2. Vẫn là chỗ ấy, vì không chỗ nào trong $W$ gần hơn. Mũi tên vuông góc với cả $W$ có hình chiếu là $\mathbf 0$. 3. Đúng. Hai hình chiếu là $2\cdot(1;1)$ và $1\cdot(1;-1)$, cộng lại được đúng $(3;1)$. Hai thanh xà ấy sinh ra cả mặt phẳng, nên chỗ gần nhất chính là chỗ đã cho.
:::

## Ghi chú lịch sử

**Chiếu rồi lại chiếu.** Năm 1937, nhà toán học Ba Lan Stefan Kaczmarz công bố một cách giải những hệ phương trình lớn. Xuất phát từ đâu cũng được, chiếu lên phương trình thứ nhất, rồi lên phương trình thứ hai, cứ thế hết lượt này đến lượt khác, và ta tiến gần dần tới nghiệm. Những cách tính kiểu này nay rất có ích khi máy phải dựng hình từ nhiều phép đo. Kaczmarz không được thấy điều đó. Tháng 9 năm 1939 ông mặc quân phục, lên tàu rời Lwów, tối hôm sau gửi cho vợ một tấm bưu thiếp từ thị trấn Nisko, rồi bặt tin. Đồng nghiệp nhớ ông là người cao gầy, ít nói, mê đi bộ trên núi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Stefan Marian Kaczmarz", MacTutor, Đại học St Andrews.*

**Tìm một chữ cho cái bóng.** Năm 1932, nhà toán học Mỹ Marshall Stone viết một cuốn sách về các phép biến đổi tuyến tính trong những không gian vô số chiều. Ông cần một chữ tiếng Anh cho loại phép biến đổi mà làm lần thứ hai thì không thay đổi gì nữa. Hilbert và các học trò dùng chữ "Einzeltransformation", dịch cách nào nghe cũng không ổn. Stone bèn chọn chữ "projection", phép chiếu. Thế là chữ dùng cho cái bóng trên tường được mang sang cả những không gian không có tường, không có mặt trời, và ở đó chiếu lần thứ hai vẫn không thay đổi gì.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ cái P, MacTutor, Đại học St Andrews.*
