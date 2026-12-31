---
title: Xếp riêng hai bên
form: 2
quote: "Chẳng ai báo cho tôi cả. Tôi phải tự tính ra đấy."
by: "Giáo sư Abel, khi được hỏi đã nghe tin chưa"
---

Trên cánh cửa nhà giặt treo hai tờ giấy. Phía trên tờ bên trái, giáo sư Abel viết "Phần của tuyết", phía trên tờ bên phải ông viết "Phần của ngày". Trên giấy chưa có gì. Có hai tờ giấy ấy là tại đống tuyết thứ hai, đống ở sườn nam, và tại một bài tính của Oliver, nay đã xé vụn nằm trong lò sưởi.

Đống tuyết này cũng nặng 1000 tấn. Nhưng ở sườn nam, ngày 0 mặt trời mới lần đầu ló qua sống núi, rồi từ đó mỗi ngày một lên cao. Dòng nước dưới chân đống cho biết: đến ngày 5, mức hao mỗi ngày bằng một phần mười đống tuyết, đến ngày 10 thì bằng một phần năm. Tỉ lệ hao mỗi ngày bằng số thứ tự của ngày chia cho 50. Với $t$ tính bằng ngày và $y$ tính bằng tấn, ta có

$$y'=-\frac{t}{50}\,y.$$

Gặp chỉ dẫn kiểu này thì Oliver đã biết cách. Ở truyện 17.2 tỉ lệ là một phần mười, và đường cong là $1000e^{-t/10}$. Cậu bèn lấy tỉ lệ của hôm nay đặt vào đúng chỗ ấy: $1000e^{-\frac{t}{50}\cdot t}$. Đến ngày 10, công thức này cho 135 tấn. Ngoài kia còn những 368 tấn.

| Ngày | Tỉ lệ hao mỗi ngày | Công thức của Oliver | Đống tuyết (tấn) |
|---:|---:|---:|---:|
| 0 | 0 | 1000 | 1000 |
| 5 | 0,1 | 607 | 779 |
| 10 | 0,2 | 135 | 368 |
| 15 | 0,3 | 11 | 105 |

![Hình 1. Đống tuyết ở sườn nam, và nét đứt là công thức của Oliver. Công thức ấy bắt nắng của hôm nay chiếu cả vào những ngày trước.](figs/01-vi.svg)

Vào ngày 10, công thức của cậu tính như thể tuyết đã hao một phần năm mỗi ngày ngay từ ngày 0. Thế nhưng những ngày trước nắng yếu hơn. Nắng ngày nào phải vào phép tính với độ gắt của đúng ngày ấy.

## Hai tờ giấy

Thế là họ bắt đầu xếp. Cái gì thuộc về tuyết thì sang tờ bên trái, cái gì thuộc về ngày thì sang tờ bên phải. Trong chỉ dẫn, $y$ của tuyết đang là một thừa số ở vế phải. Ta chia cho $y$, và được phép chia chừng nào còn tuyết:

$$\frac{y'}{y}=-\frac{t}{50}.$$

Giờ thì tờ bên phải không biết gì về tuyết nữa. Còn tờ bên trái? Theo quy tắc đạo hàm của hàm hợp, $\frac{y'}{y}$ là độ dốc của $\ln y$. Bên phải là độ dốc của $-\frac{t^2}{100}$. Vậy ta có hai hàm số lúc nào cũng cùng độ dốc. Khi đó hiệu của chúng không đổi (Chương 8), và lúc đầu ta biết hiệu ấy bằng bao nhiêu: tại $t=0$, hàm bên trái là $\ln1000$, hàm bên phải là 0. Do đó

$$\ln y=\ln1000-\frac{t^2}{100},\qquad\text{tức là}\qquad y=1000\,e^{-t^2/100}.$$

Đến ngày 10, số này là $1000e^{-1}\approx368$. Cách làm ấy gọi là **tách biến**.

![Hình 2. Hai tờ giấy trên cửa. Mỗi bên là một độ dốc chỉ cần đến chữ của riêng mình.](figs/02-vi.svg)

Giáo sư còn viết gọn hơn, với dấu tích phân đặt trước mỗi vế:

$$\int_{1000}^{368}\frac{dy}{y}=-\int_0^{10}\frac{t}{50}\,dt.$$

Trông cứ như ta đã bê $dy$ và $dt$ từ tờ này sang tờ kia như hai con số. Thật ra đây là cách viết tắt của việc ta vừa làm với hàm hợp. Bên trái ta cộng dồn theo tuyết, bên phải ta cộng dồn theo ngày. Tuyết đi xuống, từ 1000 còn 368, nên mỗi bước nhỏ $dy$ đều âm. Vì thế vế trái bằng $-1$, cũng như vế phải. Hình 3 vẽ hai diện tích, bỏ dấu trừ đi.

![Hình 3. Đến ngày 10, cả hai diện tích đều bằng 1, ở đây vẽ không kèm dấu trừ. Bên trái cộng theo tuyết, bên phải cộng theo ngày.](figs/03-vi.svg)

## Quả cầu tuyết không có ngày mai

Đã có hai tờ giấy sẵn đó, Oliver muốn biết còn xếp được những gì nữa. Cậu chọn một quả cầu tuyết lăn xuống núi. Quả càng to thì càng rộng và lăn càng nhanh, nên càng cuốn thêm nhiều tuyết. Cậu viết $y'=y^2$, với $y$ tính bằng tấn, $t$ tính bằng ngày, và cho quả cầu xuất phát lúc nửa đêm với 1 tấn. Chỉ dẫn này cậu nghĩ ra trên giấy, chưa ai đo được trên núi.

Chia cho $y^2$ thì được $\frac{y'}{y^2}=1$. Vế trái là độ dốc của $-\frac1y$, vế phải là độ dốc của $t$. Lúc đầu $-\frac1y$ bằng $-1$, nên $-\frac1y=t-1$, và

$$y=\frac{1}{1-t}.$$

Đến trưa quả cầu nặng 2 tấn, sáu giờ tối nặng 4 tấn. Lúc 21 giờ 36 phút là 10 tấn, và khoảng 14 phút trước nửa đêm hôm sau thì vượt 100 tấn. Còn đúng nửa đêm ấy, khi $t=1$? Ở đó là $\frac10$. Càng gần giờ ấy, khối lượng càng lớn hơn mọi số cho trước, và nghiệm chấm dứt. Chỉ dẫn $y'=y^2$ chẳng hỏng ở đâu, vậy mà sang ngày hôm sau thì không còn giá trị nào.

![Hình 4. Chưa hết ngày đầu tiên, quả cầu tuyết đã đạt đến mọi khối lượng. Nếu theo y' = y thì đến nửa đêm chỉ có 2,7 tấn. Phía dưới: quả cầu tuyết không ai lăn.](figs/04-vi.svg)

Nếu xuất phát với 2 tấn thì chỉ nửa ngày là hết, và nói chung thời hạn là 1 chia cho khối lượng ban đầu, tính bằng ngày. Trên một ngọn núi thật, tuyết đã cạn từ trước đó, nên chỉ dẫn này sai với núi thật từ lâu trước nửa đêm. Phép tính thì đúng.

Bác Lummane ngồi nghe bên lò sưởi. Bác hỏi thế còn quả cầu tuyết không ai lăn thì sao. Quả ấy nặng 0 tấn và cứ là 0 tấn, nên cũng nghe lời chỉ dẫn $y'=y^2$. Nhưng không công thức nào thuộc loại trên chứa quả ấy. Các chỗ xuất phát khác cho $\frac{1}{C-t}$ với một số $C$ khác, mà phân số có số 1 ở trên thì không bao giờ bằng 0. Ta đã đánh rơi quả cầu ấy lúc chia cho $y^2$, vì khi $y=0$ thì không được chia. Vậy trước khi chia, ta tìm những giá trị làm cho phần của tuyết bằng 0. Mỗi giá trị như thế cho một nghiệm đứng yên, và ta ghi nghiệm ấy ra trước.

## Tin đồn đi khắp làng

Oliver đã dán tờ giấy của mình ra mặt ngoài cánh cửa. Trên đó có dòng chữ to: QUẢ CẦU TUYẾT, NỬA ĐÊM NAY LỚN VÔ CÙNG. Đúng trưa, 50 người đi chợ về ngang qua, đọc xong rồi đi tiếp về làng. Làng có 500 người.

Giáo sư Abel mừng rỡ, vì tin đồn càng nhiều người biết thì lan càng nhanh. Gọi $y$ là phần dân làng đã biết tin. Nếu mỗi giờ mỗi người biết tin kể được cho một người mới thì chỉ dẫn là $y'=y$, và sau ba giờ sẽ có 1004 người biết trong một làng 500 người. Sau một giờ thì có 136 người chứ không phải 100, vì người vừa nghe xong cũng đi kể ngay. Đó là $50\cdot e\approx136$, cùng một lẽ với số 904,8 tấn ở truyện 17.2. Rắc rối là người biết tin hay gặp phải người cũng biết rồi. Nếu người ta gặp nhau ngẫu nhiên thì chỉ có phần $1-y$ các cuộc gặp là mang đến điều gì mới:

$$y'=y\,(1-y).$$

| Số giờ sau buổi trưa | Số người biết theo $y'=y$ | Số người biết theo $y'=y(1-y)$ |
|---:|---:|---:|
| 0 | 50 | 50 |
| 1 | 136 | 116 |
| 2 | 369 | 225 |
| 3 | 1004 | 345 |
| 4 | 2730 | 429 |
| 6 | | 489 |

![Hình 5. Số người đã biết, tức là $500\cdot y$. Nét đứt: tin đồn nếu lần kể nào cũng gặp người chưa biết. Nét liền: trong làng 500 người, đường cong uốn lại rồi phẳng dần.](figs/05-vi.svg)

Có xếp được không? Ta chia cho $y(1-y)$. Tại 0 và 1 thì không được chia, và đó là hai ngôi làng chẳng có gì xảy ra: chưa ai biết, hoặc ai cũng biết rồi. Ở giữa thì phép tách thành phân thức đơn giản giúp được ta (Chương 12), vì $\frac{1}{y(1-y)}=\frac1y+\frac1{1-y}$. Nhân với $y'$, đó là độ dốc của $\ln y-\ln(1-y)$, gộp lại là của $\ln\frac{y}{1-y}$. Còn vế phải là 1.

Trong dấu logarit là một thứ đếm được: cứ một người chưa biết thì có mấy người đã biết. Lúc trưa tỉ số này là 50 trên 450, tức là $\frac19$. Logarit của tỉ số có độ dốc 1, vậy tỉ số là $\frac19e^t$. Tỉ số lớn lên như tiền gửi có lãi và không bao giờ phẳng dần. Để trở lại với $y$, ta nhân với $9(1-y)$ rồi gom những số hạng có $y$:

$$\frac{y}{1-y}=\frac{e^t}{9},\qquad 9y=e^t-y\,e^t,\qquad y=\frac{e^t}{9+e^t}=\frac{1}{1+9e^{-t}}.$$

Ở bước cuối ta chia cả tử và mẫu cho $e^t$.

Đường chữ S này gọi là **đường cong logistic**. Tin đồn chạy nhanh nhất lúc nào? Tốc độ là $y(1-y)$, tích của hai số có tổng bằng 1, và tích lớn nhất khi cả hai đều bằng $\frac12$, vì $(\frac12+d)(\frac12-d)=\frac14-d^2$. Đó là lúc tỉ số bằng 1, sau $\ln9\approx2{,}2$ giờ. Hơn hai giờ chiều một chút, nửa làng đã biết, và tin đồn chạy với tốc độ 125 người mỗi giờ.

![Hình 6. Tốc độ của tin đồn theo phần dân làng đã biết. Ít người biết thì ít người kể, nhiều người biết thì còn ít người nghe.](figs/06-vi.svg)

::: {.verse}
**Tin đồn**

| Trưa đi gõ cửa mười nhà,
| Chín nhà nghe lạ, hỏi ra hỏi vào.
| Hai giờ gõ tiếp xem sao,
| Năm nhà đã biết từ nào, năm chưa.
| Sáu giờ gõ cửa, xin thưa,
| Cả mười nhà ngáp: "Chuyện xưa lắm rồi.
| Anh vào, kéo ghế mà ngồi.
| Chính anh đã kể cho tôi lúc đầu."
:::

Giáo sư ngồi tính cho đến tối. Theo đường cong của ông, lúc 20 giờ 24 phút trong làng còn đúng một người chưa biết tin. Ông vừa bắt đầu tự hỏi người ấy là ai thì cậu bé nhà hàng bánh đẩy tung cửa, hét lên rằng quả cầu tuyết đang lăn tới.

## Con đường đã đi

![Hình 7. Một cách xếp, ba kiểu kết thúc. Những nghiệm đứng yên phải tìm ra trước khi chia.](figs/07-vi.svg)

Quả cầu không tới, dù nửa đêm ai cũng ngước nhìn lên núi. Thứ kéo tới là một đám mây. Từ trước đến giờ tuyết chỉ có hao đi, theo độ lớn của tuyết và theo nắng, và những thứ ấy xếp riêng ra được. Nhưng nếu trời mưa, đống tuyết được thêm một phần, bất kể đống ấy đang to hay nhỏ. Biết treo mưa lên tờ giấy nào đây?

## Bí mật toán học

> **Phương trình tách biến.** Phương trình $y'=g(x)\,h(y)$, với $g$ và $h$ là các hàm số liên tục, gọi là phương trình tách biến.
>
> **Định lý.** Giả sử $h(y_0)\ne0$. Gọi $H$ là nguyên hàm của $\frac1h$ ở gần $y_0$ với $H(y_0)=0$, và $G$ là nguyên hàm của $g$ với $G(x_0)=0$. Chừng nào $h(y)$ còn khác 0, một hàm số $y$ có $y(x_0)=y_0$ là nghiệm khi và chỉ khi
> $$H(y(x))=G(x).$$
> Trên một khoảng quanh $x_0$ có đúng một nghiệm như thế.
>
> **Nghiệm hằng.** Nếu $h(c)=0$ thì $y=c$ là một nghiệm. Công thức trên không cho thấy nghiệm này.
>
> **Phương trình logistic.** Với $r,K>0$ và $0<y_0<K$, phương trình $y'=ry\left(1-\frac yK\right)$ với $y(0)=y_0$ có nghiệm
> $$y=\frac{K}{1+\left(\frac K{y_0}-1\right)e^{-rt}}.$$

Cách đọc các ký hiệu: $g$ thuộc về tờ giấy bên phải, $h$ thuộc về tờ bên trái. Với đống tuyết sườn nam thì $g(t)=-\frac t{50}$ và $h(y)=y$. $K$ là mức mà tại đó sự tăng dừng lại, với ngôi làng thì mức ấy là 1, còn $r$ cho biết lúc đầu tăng nhanh chừng nào.

*Chứng minh.* Quy tắc đạo hàm của hàm hợp cho $\bigl(H(y(x))\bigr)'=\frac{y'(x)}{h(y(x))}$. Với một nghiệm, số này bằng $g(x)=G'(x)$. Vậy $H(y(x))$ và $G(x)$ có cùng đạo hàm và cùng giá trị 0 tại $x_0$, nên chúng bằng nhau. Ở gần $y_0$, hàm $h$ giữ nguyên dấu, nên $H$ đơn điệu nghiêm ngặt và có hàm ngược. Vì thế phương trình xác định $y(x)$ với mỗi $x$ gần $x_0$. Đi theo chiều ngược lại, quy tắc đạo hàm của hàm ngược cho ta một nghiệm.

Công thức của phương trình logistic suy ra giống như trong làng, thay tỉ số $\frac{y}{1-y}$ bằng $\frac{y}{K-y}$. Đường cong dốc nhất tại $y=\frac K2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tách biến | Hai tờ giấy trên cửa | Những phương trình là tích của phần thời gian và phần đại lượng |
| Vì sao tách được | Hai hàm số cùng độ dốc | Đọc $\frac{dy}{y}$ như cách viết tắt của đạo hàm hàm hợp |
| $y'=y^2$ | Quả cầu tuyết hết hạn lúc nửa đêm | Nghiệm có thể chấm dứt dù phương trình không hổng ở đâu |
| Nghiệm bị rơi | Quả cầu tuyết không ai lăn | Tìm các số 0 trước khi chia |
| Đường cong logistic | Tin đồn trong làng 500 người | Tăng trưởng có giới hạn |
| Tỉ số | Số người biết trên mỗi người chưa biết | Đưa chữ S về hàm mũ |

## Thử nghĩ xem

1. Giải $y'=e^{-y}$ với $y(0)=0$. Nghiệm tồn tại với những $x$ nào?
2. Giải $y'=\frac xy$ với $y(0)=1$. Vì sao không được xuất phát từ $y(0)=0$?
3. Một cái ao đủ chỗ cho 100 con cá. Lúc đầu có 10 con, và $r=0{,}5$ mỗi năm. Bao giờ có 50 con? Lúc ấy mỗi năm thêm được bao nhiêu con?

::: {.answers}
**Lời giải.** 1. Tách biến được $e^yy'=1$, nên $e^y=x+1$, vì lúc đầu cả hai vế bằng 1. Vậy $y=\ln(1+x)$, chỉ tồn tại với $x>-1$. 2. Từ $yy'=x$ ta có $\frac{y^2}2=\frac{x^2}2+\frac12$, nên $y=\sqrt{1+x^2}$. Với $y(0)=0$ thì ngay lúc xuất phát phương trình đã chia cho 0, nên không cho biết phải đi hướng nào. 3. Tỉ số $\frac{y}{100-y}$ lúc đầu là $\frac19$ và được nhân với $e^{0{,}5t}$. Tỉ số bằng 1 sau $2\ln9\approx4{,}4$ năm. Tốc độ lúc ấy là $0{,}5\cdot50\cdot\frac12=12{,}5$ con mỗi năm.
:::

## Ghi chú lịch sử

**Một bài toán về vật rơi, tháng 5 năm 1690.** Jacob Bernoulli đi tìm một đường cong dành cho vật rơi, gọi là đường đẳng thời. Tháng 5 năm 1690 ông công bố kết quả trên tờ *Acta Eruditorum*. Ông cho thấy bài toán dẫn đến một phương trình vi phân, và ông giải phương trình ấy bằng cách mà nay ta gọi là tách biến. Từ "tích phân" (integral) cũng xuất hiện lần đầu ở đó theo nghĩa của giải tích. Sáu năm sau, ông giải cả một họ phương trình khác, đến nay vẫn mang tên ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jacob (Jacques) Bernoulli", MacTutor History of Mathematics, Đại học St Andrews.*

**Một cái tên không lời giải thích.** Pierre François Verhulst sinh năm 1804 ở Brussels, công bố phương trình tăng trưởng có giới hạn vào năm 1838. Năm 1844 ông đặt tên cho đường cong là "logistique" mà không nói vì sao. Ông dùng đường cong ấy để tính xem nước Bỉ có thể có nhiều nhất bao nhiêu dân, và ra 9 400 000 người. Năm 1994 nước này có 10 118 000 người, nhiều hơn mức tối đa của ông. Công trình của ông bị quên lãng cho đến khi Raymond Pearl và Lowell Reed gặp lại đường cong ấy vào năm 1920.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pierre François Verhulst", MacTutor History of Mathematics, Đại học St Andrews.*
