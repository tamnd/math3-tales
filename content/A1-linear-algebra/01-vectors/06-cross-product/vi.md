---
title: Chiếc đinh vít bí ẩn
form: 2
quote: "Người ta xoay tôi sang trái nên tôi đi lên. Thế các bạn tưởng tôi đi đâu, sang trái à?"
by: "Chiếc đinh vít dài ở chân bàn"
---

Bốn giờ hai mươi, chú mèo Euclid đang nằm trên bàn trong phòng làm việc của giáo sư thì đứng dậy, vươn vai rồi chuyển sang cửa sổ. Chẳng ai hỏi vì sao. Dưới gầm bàn, giáo sư Abel đang nằm giữ cái chân bàn lung lay. Trên mặt bàn, Oliver quỳ gối, tay cầm tuốc nơ vít. Chân bàn lung lay từ lễ Phục sinh, và một chiếc đinh vít dài xuyên qua mặt bàn, bắt xuống chân bàn.

Oliver xoay tuốc nơ vít rất cẩn thận. Đinh vít xoay theo, rồi nhúc nhích, và cậu hài lòng lắm. Sau vòng thứ chín, chiếc đinh vít nằm gọn trong tay cậu. Chân bàn đổ sang một bên, cái bàn đổ theo, rồi đến Oliver, hai lọ mực và ấm trà.

![Hình 1. Cái bàn, một lát trước lúc bốn giờ hai mươi mốt.](figs/01-vi.svg)

::: {.verse}
**Con mèo xuống kịp lúc**

| Mèo nhìn cậu, nhìn bàn,
| Nghĩ đúng một giây thôi,
| Vươn vai rồi nhảy xuống,
| Tìm cửa sổ mà ngồi.
|
| Đinh vít xoay ngược chiều,
| Cứ thế trồi lên dần.
| Hai lọ mực lăn xuống,
| Thảm loang xanh dưới chân.
|
| Xoay thuận thì vít xuống,
| Xoay ngược thì vít lên.
| Tay cứ đi vòng mãi,
| Vít nhớ, chẳng hề quên.
:::

Từ gầm bàn vọng ra một giọng khô khan: "Ta vẫn đang giữ cái chân bàn đây."

Đinh vít lạ ở chỗ ấy. Bàn tay cứ xoay vòng, lúc nào cũng trong một vòng tròn phẳng. Thế mà đinh vít lại đi lên hoặc đi xuống, trong khi lên và xuống chẳng hề nằm trong vòng tròn ấy. Làm sao một vòng xoay trong mặt phẳng lại cho biết một hướng nằm ngoài mặt phẳng ấy?

## Vòng xoay và hướng thứ ba

Đinh vít thường đều có ren cùng một kiểu. Hãy nhìn đinh vít từ trên xuống. Xoay theo chiều kim đồng hồ thì vít ăn xuống gỗ. Xoay ngược chiều kim đồng hồ thì vít trồi lên. Oliver đã xoay ngược chiều kim đồng hồ.

Không có đinh vít, ta vẫn mang theo được quy tắc này. Hãy nắm bàn tay phải lại như đang cầm một cây gậy rồi duỗi ngón cái ra. Nếu các ngón tay cuộn theo chiều xoay thì ngón cái chỉ hướng đinh vít đi. Đó là **quy tắc bàn tay phải**. Bàn tay trái thì chỉ ngược. Oliver thử ngay bằng tay trái, vì tay phải còn cầm chiếc đinh vít.

| Chiều xoay, nhìn từ trên xuống | Đinh vít | Ngón cái tay phải |
|---|---|---|
| Ngược chiều kim đồng hồ | Trồi lên khỏi gỗ | Chỉ lên |
| Theo chiều kim đồng hồ | Ăn xuống gỗ | Chỉ xuống |

![Hình 2. Bàn tay phải, chiếc đinh vít đi ra và chiếc đinh vít đi vào.](figs/02-vi.svg)

Bây giờ thay vòng xoay bằng hai mũi tên trên mặt bàn. Từ cùng một điểm vẽ $\mathbf u=(2;0;0)$ và $\mathbf v=(1;3;0)$. Thành phần thứ ba là độ cao so với mặt bàn, ở đây bằng 0. Đi theo góc nhỏ từ $\mathbf u$ sang $\mathbf v$ là một vòng xoay ngược chiều kim đồng hồ. Vậy cặp mũi tên này có một hướng thứ ba, và hướng ấy đi lên.

Ta tìm một mũi tên $\mathbf w=(w_1;w_2;w_3)$ vuông góc với cả hai. Hai mũi tên vuông góc khi tích vô hướng của chúng bằng 0. Với $\mathbf u$, ta được $2w_1=0$, nên $w_1=0$. Với $\mathbf v$, ta được $w_1+3w_2=0$, nên $w_2=0$. Chỉ còn lại $(0;0;w_3)$. Mũi tên ấy đứng thẳng trên mặt bàn. Nhưng mũi tên vẫn có thể dài hay ngắn, chỉ lên hay chỉ xuống.

## Hai điều phải chọn

Vậy còn hai điều chưa định, và các nhà toán học đã quy ước như sau. Bàn tay phải chọn phía. Còn độ dài thì bằng diện tích hình bình hành do hai mũi tên tạo thành, giống như tấm thảm căng giữa chúng. Mũi tên này gọi là **tích có hướng** của $\mathbf u$ và $\mathbf v$, ký hiệu là $\mathbf u\times\mathbf v$.

Tấm thảm của ta có đáy 2 và chiều cao 3, nên diện tích bằng 6. Tích có hướng chỉ lên:

$$\mathbf u\times\mathbf v=(0;0;6),\qquad \mathbf v\times\mathbf u=(0;0;-6)$$

Nếu đi từ $\mathbf v$ sang $\mathbf u$, các ngón tay cuộn theo chiều ngược lại và ngón cái chỉ xuống. Vậy thứ tự rất quan trọng: $\mathbf v\times\mathbf u=-(\mathbf u\times\mathbf v)$. Với các con số, ta đổi chỗ hai thừa số thoải mái. Ở đây đổi chỗ thì được mũi tên ngược lại, y như đinh vít bị xoay nhầm chiều.

![Hình 3. Tấm thảm của hai mũi tên. u × v chỉ lên, còn v × u chỉ xuống. Cả hai chỉ vẽ dài bằng một nửa.](figs/03-vi.svg)

## Cách tính

Với những mũi tên không nằm phẳng trên bàn, ta có một công thức. Người ta lập công thức này để có đủ cả hai góc vuông:

$$\mathbf u\times\mathbf v=(u_2v_3-u_3v_2;\ \ u_3v_1-u_1v_3;\ \ u_1v_2-u_2v_1)$$

Muốn tính thành phần nào của kết quả, hãy che thành phần ấy ở cả hai mũi tên, nhân chéo bốn số còn lại rồi trừ. Riêng thành phần giữa thì trừ theo thứ tự ngược lại, như trong bảng. Cô bé Alice thử với $(1;1;2)\times(2;0;0)$:

| Thành phần | Che đi | Phép tính | Kết quả |
|---|---|---|---:|
| Thứ nhất | 1 và 2 | $1\cdot0-2\cdot0$ | 0 |
| Thứ hai | 1 và 0 | $2\cdot2-1\cdot0$ | 4 |
| Thứ ba | 2 và 0 | $1\cdot0-1\cdot2$ | −2 |

Vậy tích là $(0;4;-2)$. Phép tính nào kiểu này cũng thử lại được. Tích vô hướng với $(1;1;2)$ là $4-4=0$, với $(2;0;0)$ cũng bằng 0. Lúc nào cũng vậy. Khai triển $\mathbf u\cdot(\mathbf u\times\mathbf v)$, ta được sáu số hạng, mỗi thành phần cho hai số. Thành phần thứ nhất cho $+u_1u_2v_3$, thành phần thứ hai cho $-u_2u_1v_3$, và hai số này triệt tiêu. Bốn số còn lại cũng triệt tiêu từng cặp như thế.

Độ dài thì phải bằng diện tích tấm thảm. Hãy nhìn lại tấm thảm đầu tiên, với $\mathbf u=(2;0;0)$ và $\mathbf v=(1;3;0)$. Bóng của $\mathbf v$ trên $\mathbf u$ dài 1, vì $\mathbf u\cdot\mathbf v=2$, đem chia cho độ dài 2 của $\mathbf u$. Bình phương độ dài của $\mathbf v$ là 10. Chiều cao vuông góc với cái bóng, nên theo định lý Pythagoras, bình phương chiều cao là $10-1=9$. Bình phương của đáy là 4, và $4\cdot9=36=6^2$. Với hai mũi tên bất kỳ, cũng những bước ấy cho ta

$$(\text{diện tích})^2=\|\mathbf u\|^2\left(\|\mathbf v\|^2-\frac{(\mathbf u\cdot\mathbf v)^2}{\|\mathbf u\|^2}\right)=\|\mathbf u\|^2\|\mathbf v\|^2-(\mathbf u\cdot\mathbf v)^2$$

Bình phương ba thành phần trong công thức, cộng lại rồi sắp xếp các số hạng, ta được đúng vế phải này. Phần sắp xếp thì xin bỏ qua, vì dài mà không có mẹo gì.

Diện tích còn viết được theo góc $\theta$ giữa hai mũi tên. Trong tam giác vuông, cạnh đối của một góc chia cho cạnh huyền gọi là **sin** của góc ấy. Ở đây đó là chiều cao chia cho $\|\mathbf v\|$. Vậy chiều cao bằng $\|\mathbf v\|\sin\theta$, và diện tích bằng $\|\mathbf u\|\,\|\mathbf v\|\sin\theta$. Khi góc lớn hơn 90°, mũi tên $\mathbf v$ ngả sang phía bên kia, và ta lấy sin của góc bù $180^\circ-\theta$ ở phía ấy.

Công thức có chọn đúng phía của bàn tay phải không? Với hai mũi tên của ta, công thức cho $(0;0;2\cdot3-0\cdot1)=(0;0;6)$, tức là chỉ lên, đúng như mong đợi. Bây giờ hãy xoay và kéo giãn từ từ hai mũi tên ấy thành một cặp bất kỳ khác, sao cho dọc đường chúng không lúc nào cùng phương. Tích cũng thay đổi từ từ, và không lúc nào bằng $\mathbf 0$, vì tấm thảm lúc nào cũng có diện tích. Vậy tích không thể nhảy sang phía bên kia, mà luôn ở cùng phía với ngón cái.

Nếu hai mũi tên cùng phương, tấm thảm không còn bề ngang và tích là $\mathbf 0$. Phải như vậy thôi, vì hai mũi tên cùng phương không cho biết xoay về phía nào, và có rất nhiều hướng vuông góc với cả hai.

![Hình 4. Diện tích bằng đáy nhân chiều cao. Với hai mũi tên cùng phương, tấm thảm chẳng còn gì.](figs/04-vi.svg)

Còn một cái bẫy nữa, và Oliver là người sập bẫy. Cậu dời dấu ngoặc trong tích của ba mũi tên, như vẫn làm với các con số. Cho $\mathbf f=(1;0;0)$ chỉ ra phía trước và $\mathbf l=(0;1;0)$ chỉ sang trái. Khi đó $\mathbf f\times\mathbf l$ chỉ lên, còn $\mathbf f\times(\mathbf f\times\mathbf l)=(0;-1;0)$ chỉ sang phải. Nhưng $(\mathbf f\times\mathbf f)\times\mathbf l=\mathbf 0$, vì $\mathbf f$ cùng phương với chính nó. Dấu ngoặc phải ở nguyên chỗ của mình.

## Tìm pháp tuyến, và một chiếc hộp

Tích có hướng trước hết giúp ích cho hình học. Lấy hai mũi tên không cùng phương trong một mặt phẳng, tích có hướng của chúng là một vector pháp tuyến, tức là mũi tên vuông góc với mặt phẳng ấy. Trong mái kính của đài thiên văn có hai mũi tên $(-3;2;0)$ và $(-3;0;1)$, và tích của chúng là $(2;3;6)$. Thế là phương trình của mái kính bắt đầu bằng $2x+3y+6z$. Từ nay không ai phải đoán vector pháp tuyến nữa.

Tích có hướng còn đo được một chiếc hộp. Dựng mũi tên thứ ba $\mathbf w=(1;1;2)$ nghiêng nghiêng trên tấm thảm. Ba mũi tên tạo thành một chiếc hộp xiên, như chồng sách bị ai đẩy lệch. Thể tích của hộp bằng diện tích tấm thảm nhân chiều cao, mà chiều cao chỉ là phần của $\mathbf w$ theo hướng $\mathbf u\times\mathbf v$. Tích vô hướng nhân diện tích 6 với đúng phần ấy, bằng 2:

$$(\mathbf u\times\mathbf v)\cdot\mathbf w=(0;0;6)\cdot(1;1;2)=12$$

![Hình 5. Chiếc hộp xiên. Thể tích bằng diện tích 6 nhân chiều cao 2.](figs/05-vi.svg)

Đó là **tích hỗn tạp** của ba vector. Nếu $\mathbf w$ nằm ở phía bên kia tấm thảm thì tích mang dấu trừ, và thể tích là con số bỏ dấu đi. Nếu tích bằng 0 thì chiếc hộp bẹp dí, tức là ba mũi tên cùng nằm trong một mặt phẳng.

## Oliver và cánh cửa

Oliver định đi lấy giẻ lau thảm. Cậu chạy ra cửa và đẩy hết sức vào chỗ sát bản lề. Cánh cửa mở ra chậm rì như cửa trong một giấc mơ.

Một lực làm cửa quay dễ hơn khi tác dụng ở xa bản lề. Đại lượng đo tác dụng làm quay ấy gọi là **mômen lực**, và đây cũng là một tích có hướng: $\boldsymbol\tau=\mathbf r\times\mathbf F$. Ký hiệu $\boldsymbol\tau$ là chữ Hy Lạp, đọc là tô. Ở đây $\mathbf r$ đi từ bản lề đến bàn tay, còn $\mathbf F$ là lực của bàn tay. Lực đo bằng niutơn, viết tắt là N, và 10 niutơn xấp xỉ trọng lượng của một lít nước. Đơn vị N·m đọc là niutơn mét, tức là niutơn nhân với mét.

| Tay đẩy ở đâu, theo hướng nào | Khoảng cách | Lực | Mômen lực (N·m) |
|---|---:|---:|---:|
| Ở tay nắm, vuông góc với cánh cửa | 0,8 m | 10 N | 8 |
| Sát bản lề, vuông góc với cánh cửa | 0,1 m | 10 N | 1 |
| Sát bản lề, vuông góc với cánh cửa | 0,1 m | 80 N | 8 |
| Ở tay nắm, hướng về phía bản lề | 0,8 m | 10 N | 0 |

![Hình 6. Cánh cửa nhìn từ trên xuống. Tấm thảm giữa r và F cho biết mômen lực. Tấm thứ hai bé tí, còn tấm thứ ba rộng bằng tấm thứ nhất.](figs/06-vi.svg)

Mômen lực là diện tích tấm thảm giữa $\mathbf r$ và $\mathbf F$. Sát bản lề thì tấm thảm hẹp, nên Oliver phải dùng lực gấp tám lần, tức là 80 niutơn. Còn đẩy về phía bản lề thì hai mũi tên cùng phương, chẳng có gì quay cả. Thế bản thân mũi tên $\boldsymbol\tau$ thì sao? Mũi tên ấy nằm dọc theo bản lề, chỉ lên hoặc chỉ xuống, hệt như hướng đi của một chiếc đinh vít cắm trong bản lề và xoay cùng cánh cửa. Cánh cửa quay trong một mặt phẳng, và chỉ một mũi tên vuông góc với mặt phẳng ấy cũng đủ cho biết đó là mặt phẳng nào, quay theo chiều nào và mạnh đến đâu. Người ta tả chuyển động quay của bánh xe, con quay và các hành tinh theo cách này.

## Con đường đã đi

![Hình 7. Từ chiếc đinh vít đến cánh cửa.](figs/07-vi.svg)

Sáu giờ, cái bàn lại đứng trên bốn chân. Người xoay vít lần này là Alice, theo chiều kim đồng hồ. Chú mèo quay về nằm đúng chỗ cũ, và cô đọc:

::: {.verse}
**Mũi tên thứ ba**

| Hai mũi tên nằm phẳng,
| Mũi thứ ba đứng cao.
| Tay phải cuộn theo góc,
| Ngón cái chỉ phía nào.
|
| Muốn biết dài chừng mấy,
| Đo tấm thảm trải ra.
| Hai mũi cùng phương nhé,
| Còn đâu thảm, mèo ta?
|
| Đổi chỗ thì đổi dấu,
| Dời ngoặc là sai ngay.
| Đẩy cửa sát bản lề,
| Mỏi tay rồi mới quay.
:::

Phép nhân này sống trong không gian ba chiều. Trên một mặt giấy phẳng, mũi tên thứ ba không có chỗ đứng. Oliver hỏi ngay điều ngược lại. Nếu có bốn chiều, hay một trăm chiều, thì sao? Giáo sư bảo ngay sáng nay ông vừa bắt tay một sinh vật sống trong một trăm chiều, rồi ông đi tìm một cái ghế khô.

## Bí mật toán học

> **Tích có hướng** của $\mathbf u$ và $\mathbf v$ trong $\mathbb R^3$: $\mathbf u\times\mathbf v=(u_2v_3-u_3v_2;\ u_3v_1-u_1v_3;\ u_1v_2-u_2v_1)$.
>
> **Hướng:** $\mathbf u\times\mathbf v$ vuông góc với cả $\mathbf u$ và $\mathbf v$. Nếu tích khác $\mathbf 0$, bàn tay phải cho biết mũi tên chỉ về phía nào.
>
> **Độ dài:** $\|\mathbf u\times\mathbf v\|=\|\mathbf u\|\,\|\mathbf v\|\sin\theta$ là diện tích hình bình hành, trong đó $\theta$ là góc giữa $\mathbf u\neq\mathbf 0$ và $\mathbf v\neq\mathbf 0$.
>
> **Quy tắc:** $\mathbf v\times\mathbf u=-(\mathbf u\times\mathbf v)$. Tích bằng $\mathbf 0$ khi và chỉ khi một trong hai vector là bội của vector kia. Nói chung, $\mathbf u\times(\mathbf v\times\mathbf w)\neq(\mathbf u\times\mathbf v)\times\mathbf w$.
>
> **Tích hỗn tạp:** $(\mathbf u\times\mathbf v)\cdot\mathbf w$ là thể tích chiếc hộp của ba mũi tên, có kèm dấu.

Dấu nhân chéo × biến hai mũi tên thành một mũi tên, còn dấu chấm cho một con số. Chỉ số nhỏ đếm các thành phần: $u_2$ là thành phần thứ hai của $\mathbf u$. Chữ $\theta$, đọc là têta, là một góc từ 0° đến 180°. Sách phổ thông Việt Nam còn viết tích có hướng là $[\mathbf u,\mathbf v]$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc bàn tay phải | Ngón cái và chiếc đinh vít | Chọn một trong hai phía |
| Tích có hướng | Mũi tên đứng vuông góc trên hai mũi tên khác | Tìm vector pháp tuyến của mặt phẳng |
| Độ dài của tích | Tấm thảm giữa hai mũi tên | Tính diện tích, và xem hai mũi tên có cùng phương không |
| Tích hỗn tạp | Chồng sách bị đẩy lệch | Tính thể tích, và xem ba mũi tên có cùng nằm trong một mặt phẳng không |
| Mômen lực | Bàn tay đặt ở tay nắm cửa | Cho biết lực làm quay mạnh đến đâu và quanh trục nào |

## Thử nghĩ xem

1. Hãy tính $(1;2;0)\times(3;1;0)$. Vì sao mũi tên ấy chỉ xuống?
2. Hai mũi tên có tích có hướng bằng $\mathbf 0$, mà không mũi tên nào là $\mathbf 0$. Bạn biết gì về chúng?
3. Vì sao tay nắm cửa nằm ở phía xa bản lề mà không nằm sát bản lề?

::: {.answers}
**Lời giải.** 1. Đó là $(0;0;1\cdot1-2\cdot3)=(0;0;-5)$. Nhìn từ trên xuống, đi theo góc nhỏ từ $(1;2;0)$ sang $(3;1;0)$ là xoay theo chiều kim đồng hồ, và khi ấy ngón cái tay phải chỉ xuống. 2. Tấm thảm giữa chúng có diện tích bằng 0. Vậy chúng cùng phương, mũi tên này là bội của mũi tên kia. Chúng có thể chỉ về hai hướng ngược nhau. 3. Mômen lực bằng khoảng cách nhân với phần lực vuông góc với cánh cửa. Ở xa bản lề, chỉ cần một lực nhỏ là đủ.
:::

## Ghi chú lịch sử

**Câu hỏi mỗi buổi sáng.** Khoảng năm 1843, sáng nào các con của William Rowan Hamilton cũng hỏi ông một câu: "Bố ơi, bố nhân được các bộ ba chưa?" Ông đành trả lời rằng ông mới chỉ biết cộng và trừ chúng. Ngày 16 tháng 10 năm 1843, khi đi dạo dọc kênh Hoàng Gia ở Dublin, ông lại tìm ra phép nhân cho các bộ bốn số, và khắc công thức lên đá của một cây cầu. Năm 1881, J. Willard Gibbs làm việc với hai phép nhân vector trong không gian. Phép thứ nhất cho một con số, ông gọi là tích thẳng. Phép thứ hai cho một mũi tên, ông gọi là tích lệch và viết bằng dấu nhân chéo. Đó là phép nhân trong truyện này. Phép này quả là nhân được các bộ ba, nhưng không có phép chia đi kèm, vì nhiều mũi tên khác nhau cho cùng một tích.

*Nguồn: MacTutor History of Mathematics, Đại học St Andrews, "Hamilton"; J. Miller, Earliest Uses of Symbols of Matrices and Vectors.*

**Chiếc bàn đạp xoay ngược.** Ở xe đạp thông thường, bàn đạp bên phải có ren thuận, tức là rãnh xoắn như ở đinh vít thường. Bàn đạp bên trái có ren cắt theo chiều ngược lại. Muốn vặn vào, phải xoay ngược chiều kim đồng hồ. Đây không phải chuyện tùy hứng, vì trước kia bàn đạp trái mà dùng ren thuận thì cứ tự tuột ra khi người ta đạp xe. Với bàn đạp trái, phải dùng bàn tay trái: các ngón cuộn theo chiều xoay thì ngón cái chỉ hướng bàn đạp đi. Vậy quy tắc bàn tay phải không phải là quy luật của tự nhiên. Đó là một quy ước, như ren của đinh vít thông thường, và mọi người phải cùng giữ.

*Nguồn: S. Brown và J. Allen, Bicycle Pedals, sheldonbrown.com.*
