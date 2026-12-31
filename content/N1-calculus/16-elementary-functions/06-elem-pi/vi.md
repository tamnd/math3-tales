---
title: Lần đầu xuống đến vạch
form: 2
quote: "Món súp thì cũng có góc cạnh gì đâu, nhưng chỗ này tôi châm chước."
by: "Bác thợ ống nước, trong bữa trưa"
---

Mấy cái đĩa ra trước, rồi đến tiền xu, cái xô, nắp lỗ thoát nước và một tảng pho mát to.

Mọi thứ hình tròn đều phải ra khỏi phòng. Bác thợ ống nước đứng ở cửa để kiểm tra. Oliver ngần ngừ một lát rồi cũng nộp hòn bi. Mèo Euclid thì được ở lại vì đang nằm duỗi thẳng. Cái hồ không khiêng ra được, nên bác lấy một cánh cửa cũ đậy lên.

Mọi sự là tại Alice. Cô đã hỏi bao giờ thì nước trong bể 3 xuống đến vạch đỏ lần đầu tiên. Bác thợ úp mở rằng con số ấy có họ với một số rất nổi tiếng, ai từng đo đồ vật tròn đều đã gặp. "Để sau này đừng ai nói là ta đo trộm trên cái đĩa," bác bảo. "Trong phòng này chỉ có hai chuỗi vô hạn, ngoài ra không có gì hết."

Giáo sư Abel là bạn già của hai cô cậu, hôm nay đến ăn trưa. Ông đành múc súp từ một cái ngăn kéo.

## Giữa một và hai

Sau $x$ phút, mực nước bể 3 là

$$
\cos x=1-\frac{x^2}{2}+\frac{x^4}{24}-\frac{x^6}{720}+\cdots
$$

Ở phút 0 mức ấy là 1. Ở phút 2, ba ống đầu cho $1-2+\frac23=-\frac13$. Cho đến phút 2, từ số hạng thứ hai trở đi các số hạng nhỏ dần, còn dấu thì đổi luân phiên, nên mỗi tổng mới lại nằm về phía bên kia của tổng cả chuỗi (Chương 4). Sau ống số 4 thì tổng đang quá cao. Vậy $\cos2$ nhỏ hơn $-\frac13$.

Lúc đầu ở trên vạch, về sau ở dưới vạch. Mực nước thay đổi liên tục, không nhảy bậc, nên theo định lý ở Chương 6, có một lúc nào đó ở giữa mà mức ấy bằng đúng 0.

Có thể có nhiều lúc như thế không? Chừng nào bể 4 còn ở trên vạch thì bể 3 còn tụt, luật cãi nhau là vậy. Mà cho đến phút 2 bể 4 vẫn ở trên vạch, vì

$$
\sin x>x-\frac{x^3}{6}=x\left(1-\frac{x^2}{6}\right)\ge x\left(1-\frac46\right)=\frac x3\qquad\text{với } 0<x\le2 .
$$

Vậy từ phút 0 đến phút 2 bể 3 tụt suốt, mà đã tụt suốt thì chỉ qua số 0 một lần. Vậy có đúng một lúc như thế.

![Hình 1. Mực nước bể 3 kẹp giữa hai tổng ngắn đầu tiên. Hai tổng ngắn bằng 0 tại 1,4142 và 1,5925. Nghiệm thật nằm ở giữa, tại 1,5708.](figs/01-vi.svg)

Giờ thì có thể đi tìm lúc ấy, mỗi lần cộng đủ số ống cho những chữ số cần đến. Mức còn dương là ta đến sớm, mức đã âm là ta đến muộn.

| Phút $x$ | Mức $\cos x$ | Vậy lúc ấy |
|---:|---:|:---|
| 1,5 | 0,0707 | muộn hơn |
| 1,6 | −0,0292 | sớm hơn |
| 1,57 | 0,0008 | muộn hơn |
| 1,571 | −0,0002 | sớm hơn |
| 1,5707 | 0,0001 | muộn hơn |
| 1,5708 | −0,000004 | sớm hơn |

Ở giữa 1,5707 và 1,5708. Thêm vài dòng nữa thì được 1,570796. Alice nhìn con số ấy một lúc, rồi nhân đôi.

Giáo sư đặt cái thìa xuống ngăn kéo. Kết quả là 3,141592.

*Số **pi**, viết là $\pi$, bằng hai lần nghiệm dương đầu tiên của phương trình $\cos x=0$.* Vậy $\cos\frac\pi2=0$. Đó là định nghĩa của ta. Ở trường, $\pi$ gắn với đường tròn, nhưng muốn nói đến độ dài đường tròn thì phải có độ dài của một đường cong, mà đến giờ sách này chưa dựng được cái đó. Định nghĩa của ta chỉ cần hai chuỗi.

## Một phần tư vòng

Đúng lúc ấy bánh xà phòng ở đâu? Bể 3 ở mức 0. Vì $\cos^2x+\sin^2x=1$ nên bể 4 phải ở 1 hoặc −1, mà ta vừa thấy bể 4 đang ở trên vạch. Vậy $\sin\frac\pi2=1$, và bánh xà phòng ở trên cùng của bản vẽ, thẳng phía trên lỗ thoát nước.

Rồi sao nữa? Công thức cộng cho biết sau $\frac\pi2$ phút nữa xà phòng ở đâu, dù trước đó ở chỗ nào:

$$
\begin{aligned}
\cos\left(x+\frac\pi2\right)&=\cos x\cdot0-\sin x\cdot1=-\sin x,\\
\sin\left(x+\frac\pi2\right)&=\sin x\cdot0+\cos x\cdot1=\cos x .
\end{aligned}
$$

Vị trí $(a;b)$ thành vị trí $(-b;a)$. Đó là quay một phần tư vòng quanh lỗ thoát nước, sang trái. *Cứ $\frac\pi2$ phút thì cả bản vẽ quay một phần tư vòng.* Mọi chuyện về sau chỉ là phần tư đầu lặp lại, xoay đi một góc.

| Thời gian | $0$ | $\frac\pi2$ | $\pi$ | $\frac{3\pi}2$ | $2\pi$ |
|:---|---:|---:|---:|---:|---:|
| Tính bằng phút, khoảng | 0 | 1,571 | 3,142 | 4,712 | 6,283 |
| $\cos$ | 1 | 0 | −1 | 0 | 1 |
| $\sin$ | 0 | 1 | 0 | −1 | 0 |
| Xà phòng ở | phải | trên | trái | dưới | phải |

![Hình 2. Bốn lần quay một phần tư vòng. Phần tư đầu của đường bơi trở lại bốn lần, mỗi lần xoay thêm một góc.](figs/02-vi.svg)

Sau $2\pi$ phút, khoảng 6,28, bánh xà phòng về lại chỗ xuất phát. Vì thế ở phút thứ 6 xà phòng còn thiếu một chút. Bây giờ luật vẫn thế, chỗ xuất phát cũng vẫn thế, nên mọi chuyện diễn lại từ đầu:

$$
\cos(x+2\pi)=\cos x,\qquad \sin(x+2\pi)=\sin x .
$$

Người ta nói cả hai có **chu kì** $2\pi$. Hai làn sóng ở hình vẽ truyện trước trông cũng như lặp lại. Nhưng hình vẽ mười phút không chứng minh được gì cho phút thứ mười một. Phép quay một phần tư vòng thì đúng với mọi $x$.

Bánh xà phòng có thể về sớm hơn không? Trong phần tư đầu, bể 3 tụt suốt từ 1 xuống 0, nên trên cung ấy bánh xà phòng qua mỗi điểm một lần. Ba phần tư còn lại là chính đường ấy xoay đi. Vậy trong một vòng, mỗi điểm được qua đúng một lần, và phải đến cuối vòng thì mới lại ở chỗ xuất phát.

![Hình 3. Hai vòng. Sin bằng 0 ở các bội của π, cosin bằng 0 ở chính giữa các bội ấy.](figs/03-vi.svg)

::: {.verse}
**Bốn phần tư vòng**

| Khởi hành từ bên phải,
| Lên cao rồi vòng quay.
| Đến pi sang bên trái,
| Hai pi về lại đây.
|
| Cúi chào, bơi lượt nữa,
| Vẫn đúng một đường này.
| Phần tư sau lại giống
| Phần tư trước, chỉ xoay.
:::

## Phút thứ mười, chỉ với số nhỏ

Hôm qua, đến phút thứ 10 có ống đem về tới 2755 mét, để rồi kết thúc ở −0,544. Hôm nay thì nhẹ hơn nhiều. Sáu lần quay một phần tư vòng mất $6\cdot1{,}5708=9{,}4248$ phút. Còn lại 0,5752 phút. Sáu phần tư vòng là một vòng rưỡi, mà nửa vòng thì đổi cả hai dấu. Vậy

$$
\sin10=-\sin0{,}5752 ,
$$

và với số nhỏ này thì ba ống là đủ: $0{,}5752-0{,}0317+0{,}0005=0{,}5440$.

Ở phút thứ 1000, ống lớn nhất đem về một số mét dài 433 chữ số. Nhưng 1000 phút chỉ là 636,6 lần phần tư vòng. Ta bớt đi 637 lần, tức là bớt lố một chút, vì như thế số còn lại nhỏ nhất: 1000 phút là 637 phần tư vòng trừ đi khoảng 0,6 phút, mà số còn lại âm thì cũng không sao. Các chương trình tính sin làm đúng như vậy: quay lùi trước, rồi cộng vài số hạng. Muốn thế thì phải biết $\pi$ với rất nhiều chữ số, vì sai một chút ở phần tư vòng là sai gấp 637 lần.

![Hình 4. Phút thứ 10 gồm sáu phần tư vòng và phần còn lại 0,5752. Đường bơi vẽ thành đường xoắn chỉ để các vòng khỏi đè lên nhau, còn bánh xà phòng vẫn ở trên đường tròn.](figs/04-vi.svg)

## Mấy cái đĩa trở về

Thế còn mấy cái đĩa? Hãy xem bánh xà phòng bơi nhanh chậm thế nào. Sang phải với vận tốc $-\sin x$, lên trên với vận tốc $\cos x$. Theo Pythagoras, tốc độ là $\sqrt{\sin^2x+\cos^2x}=1$. Lúc nào cũng một mét mỗi phút. Một vòng mất $2\pi$ phút, vậy hẳn là dài $2\pi$ mét. Đường kính của vòng là 2 mét. Thế thì chu vi gấp $\pi$ lần đường kính, đúng như trường học vẫn nói.

![Hình 5. Vận tốc của bánh xà phòng tại một lúc. Phần hướng lên là mực nước bể 3. Phần kia là mực nước bể 4 đổi dấu, nên ở đây hướng sang trái.](figs/05-vi.svg)

Đây chưa phải là chứng minh. Độ dài của đường cong là gì, và vì sao tính được từ tốc độ như thế, thì phải sang quyển sau của bộ truyện, quyển N2, Dãy núi đổi thay, mới chứng minh. Từ giờ đến lúc đó ta tạm tin: *số $x$ trong $\cos x$ cũng là độ dài cung mà bánh xà phòng đã bơi*, và người ta đo góc theo cách ấy. Khi đó con số của ta và con số trên mấy cái đĩa là một. Trước lúc ấy, ta sẽ không dùng điều này để chứng minh gì cả.

Bác thợ mở cửa, và mọi thứ hình tròn lại lăn vào.

## Con đường đã đi

![Hình 6. Từ một nghiệm có được phần tư vòng. Từ đó một con đường đã chứng minh, một con đường còn tạm tin.](figs/06-vi.svg)

::: {.verse}
**Bữa trưa**

| Bát không, đĩa cũng chẳng còn,
| Giáo sư múc súp, ngăn con đựng đầy.
| Số pi vẫn tới phòng này,
| Chẳng đi qua cửa, chẳng bày ra mâm.
:::

Oliver đang vui. Cậu vừa mua chịu của bác thợ thêm một bánh xà phòng, giá đúng $\pi$ đồng xu, không thừa không thiếu một mẩu. Bác thợ rút một cây bút chì ra ghi nợ. Một số tiền như thế thì trả kiểu gì?

## Bí mật toán học

> **Định lý và định nghĩa.** Phương trình $\cos x=0$ có đúng một nghiệm $z$ ở giữa 0 và 2. Số $\pi$ là $2z$, vậy $\cos\frac\pi2=0$ và $\sin\frac\pi2=1$.
>
> **Phần tư vòng và chu kì.** Với mỗi số thực $x$:
>
> $$
> \begin{aligned}
> \cos\left(x+\tfrac\pi2\right)&=-\sin x,&\sin\left(x+\tfrac\pi2\right)&=\cos x,\\
> \cos(x+2\pi)&=\cos x,&\sin(x+2\pi)&=\sin x .
> \end{aligned}
> $$
>
> Không số dương nào nhỏ hơn $2\pi$ là chu kì.
>
> **Đường tròn.** Với mỗi điểm $(a;b)$ có $a^2+b^2=1$ thì có đúng một $t$ thỏa mãn $0\le t<2\pi$ và $(\cos t;\sin t)=(a;b)$.

Cách đọc các ký hiệu: $\pi$ đọc là "pi", đó là chữ p của tiếng Hi Lạp. Nghiệm của phương trình $\cos x=0$ là số $x$ mà tại đó cosin bằng 0.

Vì sao không có chu kì nhỏ hơn: nếu $p$ là một chu kì thì ở phút $p$ bánh xà phòng ở đúng chỗ của phút 0, tức là bên phải. Trong vòng đầu tiên, xà phòng chỉ ở đó vào lúc xuất phát. Vậy $p$ ít nhất là $2\pi$.

Bây giờ ta cũng biết mọi nghiệm. $\sin x=0$ đúng khi $x=k\pi$, còn $\cos x=0$ đúng khi $x=\frac\pi2+k\pi$, với $k$ là số nguyên. Các tổng ngắn còn cho ước lượng đầu tiên về $\pi$. Cộng đến ống 2 và đến ống 4 như ở Hình 1 thì nghiệm nằm giữa 1,4142 và 1,5925, nên $2{,}828<\pi<3{,}185$. Cộng đến ống 6 và đến ống 8 thì được $3{,}139<\pi<3{,}142$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\cos\frac\pi2=0$, nghiệm đầu tiên | Bể 3 lần đầu xuống đến vạch | Định nghĩa $\pi$ mà không cần đường tròn |
| Tụt suốt | Qua số 0 một lần | "Đúng một nghiệm" |
| $(a;b)$ thành $(-b;a)$ | Bản vẽ quay một phần tư vòng | Từ phần tư đầu suy ra mọi giá trị |
| Chu kì $2\pi$ | Xà phòng cúi chào rồi bơi lại | Đưa $x$ lớn về $x$ nhỏ |
| $\sin10=-\sin0{,}5752$ | Quay lùi trước, cộng sau | Cách máy tính sin |
| Tốc độ 1 | Mỗi phút một mét | $x$ là độ dài cung: tạm tin đến N2 |

## Thử nghĩ xem

1. Sau $\frac{7\pi}{2}$ phút thì bánh xà phòng ở đâu, và hai mực nước là bao nhiêu?
2. Lúc nào thì hai bể cao bằng nhau lần đầu tiên, và cao bao nhiêu?
3. Oliver bảo: "$\cos x$ bằng 0 tại 1,5708, máy tính của tớ hiện thế mà." Sai ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Bảy phần tư vòng là một vòng và ba phần tư. Bánh xà phòng ở dưới cùng: $\cos\frac{7\pi}2=0$ và $\sin\frac{7\pi}2=-1$. 2. Ở phút $\frac\pi4$. Quy tắc phần tư vòng tại $x=-\frac\pi4$ cho $\sin\frac\pi4=\cos\left(-\frac\pi4\right)$, mà cosin chỉ có lũy thừa chẵn nên số này là $\cos\frac\pi4$. Tổng hai bình phương là 1, vậy mỗi mức là $\frac1{\sqrt2}$, khoảng 0,707. Trước lúc đó bể 3 cao hơn, vì bể 3 đang tụt còn bể 4 đang dâng. 3. Tại 1,5708 thì mức là −0,0000037. Máy tính ít chữ số làm tròn thành 0. Nghiệm thật là $\frac\pi2=1{,}57079632\ldots$, và 1,5708 thì hơi muộn một chút.
:::

## Ghi chú lịch sử

**Một chữ cái và một dự luật.** Người đầu tiên dùng ký hiệu $\pi$ cho con số của chúng ta là William Jones, năm 1706. Ông là người xứ Wales, từng dạy toán trong các quán cà phê ở London, nơi khách trả một xu thì vừa được nghe giảng vừa được uống cà phê. Năm 1737, Euler dùng theo ký hiệu ấy, và từ đó ký hiệu này ở lại luôn. Bản thân con số thì kém may hơn. Năm 1897, Hạ viện bang Indiana thông qua một dự luật về một "chân lý toán học" mới liên quan đến diện tích hình tròn, không một nghị sĩ nào bỏ phiếu chống. Thượng viện hoãn dự luật ấy vô thời hạn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Jones" và "A history of Pi", MacTutor History of Mathematics, Đại học St Andrews.*
