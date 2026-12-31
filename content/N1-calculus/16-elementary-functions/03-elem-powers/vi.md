---
title: Hai mũ căn hai
form: 2
quote: "Sáng nay tôi có đi ngang qua số ấy, mà chẳng thấy gì lạ."
by: "Đám bọt xà phòng"
---

Oliver đứng cạnh bồn, tay cầm đồng hồ bấm giờ, chờ một thời điểm mà không chiếc đồng hồ nào chỉ được.

Đúng 12 giờ trưa có một xô bọt. Đến 1 giờ sẽ có hai xô, đến 2 giờ có bốn xô, đến 3 giờ có tám xô. Ai xem đồng hồ vào giờ chẵn thì tính quá dễ. Oliver lại muốn biết sau buổi trưa $\sqrt2$ giờ thì có bao nhiêu bọt, mà $\sqrt2$ là 1,41421 và còn nữa. Đồng hồ của nhà tắm đếm theo giờ, bao nhiêu chữ số thập phân cũng có. Cậu định bấm dừng đúng lúc ấy, rồi đếm xô thật nhanh.

## Những chỗ dễ

Trước buổi trưa một giờ có nửa xô bọt, tức là $2^{-1}$. Thế còn lúc 1 giờ rưỡi? Ta coi như trong những khoảng thời gian bằng nhau, bọt tăng lên cùng một số lần, vì bong bóng đâu biết mình đang ở nửa giờ nào. Gọi số lần tăng trong nửa giờ là $f$. Hai nửa giờ là một giờ, nên $f\cdot f=2$, vậy $f=\sqrt2$, khoảng 1,414. Lúc 1 giờ rưỡi có $2\cdot1{,}414=2{,}828$ xô, chứ không phải 3 xô như nhiều người sẽ đoán khi lấy điểm chính giữa của 2 và 4.

Cũng theo cách ấy, phân số nào của giờ cũng có đáp số. Số lần tăng trong một phần trăm giờ là căn bậc một trăm của 2, và với 1,41 giờ thì ta nhân số ấy 141 lần. Ở trường, $2^{1{,}41}$ có nghĩa như thế.

![Hình 1. Bọt, tính bằng xô. Mỗi giờ bọt tăng gấp đôi, mỗi nửa giờ tăng 1,414 lần.](figs/01-vi.svg)

Nhưng $\sqrt2$ không phải là phân số, Chương 1 đã chứng tỏ điều đó. Lấy mẩu nào của một giờ mà đo thì cũng không vừa một số nguyên lần. Còn "nhân 2 với chính mình căn hai lần" thì chẳng ai làm theo nổi. Oliver bấm nút lúc 1,41 giờ: sớm quá. Cậu bấm lúc 1,414: vẫn sớm. Lúc 1,4142 lại sớm, mà đến 1,4143 thì đã qua mất rồi.

| Bấm sớm, lúc (giờ) | Số xô | Bấm muộn, lúc (giờ) | Số xô |
|---:|---:|---:|---:|
| 1,4 | 2,6390 | 1,5 | 2,8284 |
| 1,41 | 2,6574 | 1,42 | 2,6759 |
| 1,414 | 2,6647 | 1,415 | 2,6666 |
| 1,4142 | 2,6651 | 1,4143 | 2,6653 |

![Hình 2. Bảng trên vẽ thành hình. Càng xuống dưới, khoảng hở giữa sớm và muộn càng hẹp.](figs/02-vi.svg)

::: {.verse}
**Chiếc đồng hồ bấm giờ**

| Bấm một phẩy bốn một,
| Sớm quá, bọt chưa sang.
| Bấm một phẩy bốn hai,
| Bọt đã qua, muộn màng.
|
| Bọt leo lên đầu gối,
| Hỏi: "Tìm căn hai à?
| Lúc nãy tôi đi ngang,
| Có ai chào đâu mà!"
:::

Hai phía cùng khép lại quanh một số gần 2,665. Nếu bọt tăng mà không nhảy bậc thì tại $\sqrt2$ chỉ có thể có một lượng bọt: lượng nằm giữa mọi lần bấm sớm và mọi lần bấm muộn. Ta có thể *định nghĩa* lũy thừa theo cách này. Nhưng như vậy gặp số mới nào cũng phải bấm nút mãi không thôi, và quy tắc nào cũng phải chứng minh lại với hai hàng số vô hạn. Bác thợ ống nước có cách ngắn hơn.

## Bộ bánh răng cho vòi thứ nhất

Bác quay lại với vòi thứ nhất trên tường. Vòi ấy đạt 2 lít ở phút $\ln2=0{,}693$, tương ứng với một giờ của bọt. Vòi đạt 4 lít ở phút $2\cdot0{,}693$, vì cộng phút là nhân lít, và đó là hai giờ của bọt. Vậy bọt chẳng có gì mới. Đó vẫn là vòi thứ nhất, chỉ khác là đồng hồ chạy chậm hơn. Ta chỉ cần lắp vào tay vặn một bộ bánh răng: *mỗi giờ của bọt làm vòi tiến thêm 0,693 phút.*

![Hình 3. Bên trên là giờ của bọt, bên dưới là phút của vòi thứ nhất. Bánh răng 0,693 đổi thang này sang thang kia, kể cả ở vị trí căn hai.](figs/03-vi.svg)

Mà vòi này thì không ngại $\sqrt2$. Hàng ống nhận bất cứ số nào ta đưa vào:

$$
2^{\sqrt2}=\exp(\sqrt2\cdot\ln2)=\exp(0{,}980258)=2{,}665144 .
$$

Số này nằm đúng chỗ mà hai hàng trong bảng khép lại. Với số dương $a$ nào ta cũng làm được một bộ bánh răng như thế, nên ta *định nghĩa* **lũy thừa** với số mũ thực $x$ bất kì:

$$
a^x=\exp(x\cdot\ln a)\qquad(a>0).
$$

Nhưng $a^x$ đã có nghĩa từ hồi còn đi học, giờ ta đặt nghĩa mới có được không? Chỉ được nếu ở đâu đã có nghĩa cũ thì nghĩa mới phải khớp. Thế là bác thợ lấy cây bút chì để sửa ra kiểm tra. Với $2^3$, vòi cho $\exp(\ln2+\ln2+\ln2)$, tức là $2\cdot2\cdot2$. Với $2^{1/2}$, vòi cho một số mà nhân với chính số ấy thì được $\exp(\ln2)=2$, vậy số đó là $\sqrt2$. Với các số nguyên và phân số khác cũng kiểm tra như thế. Ở những chỗ cũ không có gì thay đổi, ta chỉ có thêm chỗ mới.

Các quy tắc ở trường cũng đúng ở những chỗ mới, và mỗi quy tắc chỉ cần một dòng. Cộng giờ của bọt là cộng phút của vòi, mà cộng phút là nhân lít:

$$
a^{x+y}=a^xa^y,\qquad (a^x)^y=a^{xy},\qquad (ab)^x=a^xb^x .
$$

Chẳng hạn quy tắc thứ hai cho $\left(2^{\sqrt2}\right)^{\sqrt2}=2^{2}=4$. Hai số lạ gặp nhau lại ra một số quen.

## Một vòi cho tất cả

| Cơ số $a$ | Bánh răng $\ln a$ | Sau 1 giờ | Sau $\sqrt2$ giờ |
|:---|---:|---:|---:|
| 10 | 2,303 | 10 | 25,955 |
| $e$ | 1 | 2,718 | 4,113 |
| 2 | 0,693 | 2 | 2,665 |
| 1 | 0 | 1 | 1 |
| $\frac12$ | −0,693 | 0,5 | 0,375 |

Với bánh răng 0, vòi đứng im: $1^x=1$ với mọi $x$. Với bánh răng âm, vòi chạy lùi và bọt xẹp dần. Bánh răng −0,693 làm bọt xẹp đi một nửa sau mỗi giờ.

![Hình 4. Các lũy thừa cơ số 10, e, 2, 1 và một phần hai. Tất cả đều bắt đầu từ một xô. Bánh răng quyết định đường nào dốc hơn.](figs/04-vi.svg)

Bánh răng còn là tốc độ. Lúc 12 giờ trưa, bọt tăng nhanh cỡ nào? Trong một giờ bọt đi từ một xô lên hai xô, nên ta dễ nghĩ là 1 xô mỗi giờ. Thật ra lúc đầu bọt tăng chậm hơn, lúc sau nhanh hơn. Vòi thứ nhất tăng bằng đúng lượng đang có, còn bánh răng truyền lại 0,693 lần chừng ấy. Vậy ở mỗi thời điểm

$$
(a^x)'=\ln a\cdot a^x .
$$

Lúc 12 giờ trưa là 0,693 xô mỗi giờ, đến 1 giờ là 1,386. Chỉ có một cơ số có bánh răng bằng 1, khi ấy đạo hàm chính là lũy thừa. Cơ số ấy là $e$, và vì thế vòi thứ nhất gắn với $e$ chứ không gắn với 2 hay 10.

![Hình 5. Giờ đầu tiên của bọt. Bắt đầu với độ dốc 0,693, kết thúc với độ dốc 1,386. Đường thẳng nối 1 với 2 có độ dốc 1.](figs/05-vi.svg)

Thế khi nào thì có 10 xô? Khi ấy $x\cdot\ln2$ phải bằng $\ln10$, nên $x=\frac{\ln10}{\ln2}$, khoảng 3,32 giờ, tức là lúc 3 giờ 19 phút. Số này viết là $\log_210$. Với cơ số dương nào khác 1 cũng vậy, $\log_ay=\frac{\ln y}{\ln a}$. Riêng cơ số 1 thì chịu: đồng hồ đứng im thì không đọc ngược được.

Máy tính cũng đi con đường này, theo chiều ngược lại. Máy cần tìm $e^{10}$, mà với $x=10$ thì các ống lớn lên một hồi lâu rồi mới nhỏ đi. Vậy máy tách ra được bao nhiêu lần gấp đôi thì tách: 14 lần gấp đôi là $14\cdot0{,}6931$ phút, chỉ còn dư 0,296 phút. Với khoảng ngắn như thế, vài ống là đủ. Khi đó $e^{10}=2^{14}\cdot\exp(0{,}296)$, khoảng 22 026, và với máy tính thì không có việc gì dễ bằng nhân đôi.

## Vì sao âm tám không có bánh răng

Oliver xin một bộ bánh răng cho $-8$. Không có bộ nào, vì trong bồn không bao giờ có $-8$ lít, nên $\ln(-8)$ không tồn tại. Nhưng cậu nhớ rõ $-8$ có căn bậc ba: $(-2)^3=-8$, vậy $(-8)^{1/3}$ phải là $-2$ chứ.

Được thôi. Nhưng $\frac13$ cũng là $\frac26$. Vậy ta có thể tính lũy thừa ấy thế này: trước hết $(-8)^2=64$, rồi lấy căn bậc sáu của 64. Kết quả là 2.

![Hình 6. Một lũy thừa, tính theo hai cách. Khi cơ số âm, hai cách cho hai số khác nhau.](figs/06-vi.svg)

Nếu $-2$ và 2 là một thì gấp cả cuốn sách này lại cho xong. Những quy tắc đúng với mọi cơ số dương đến đây thì gãy. *Vì thế, muốn dùng mọi số mũ thực thì cơ số phải dương.* Với $-8$, ta viết rõ mình muốn căn nào, $\sqrt[3]{-8}=-2$, và cất các quy tắc kia vào ngăn kéo.

## Con đường đã đi

![Hình 7. Các phân số của giờ để lại một chỗ trống. Bộ bánh răng lấp chỗ trống ấy, và từ đó có thêm ba điều.](figs/07-vi.svg)

::: {.verse}
**Một vòi cho tất cả**

| Cùng chung một cái vòi thôi,
| Muốn nhanh muốn chậm, ta ngồi lắp răng.
| Răng âm thì bọt xẹp phăng,
| Giờ nào cũng kém, chẳng bằng giờ qua.
| Còn anh âm tám, mời ra,
| Không răng nào hợp, về nhà đi thôi.
:::

Bốn giờ chiều, bọt được xả ra cửa sau. Oliver đang phấn khởi, vì cậu vừa biết rằng vòi nào loại này cũng khởi đầu chậm. "Tớ biết một tay chạy nhanh hơn tất cả bọn họ," cậu nói, rồi viết $x^{100}$ lên tường. "Tớ cược đĩa bánh pudding của tớ." Rốt cuộc thì ai sẽ dẫn đầu?

## Bí mật toán học

> **Định nghĩa.** Với $a>0$ và mỗi số thực $x$, $a^x=\exp(x\ln a)$. Khi $x$ là số nguyên hay phân số, đây chính là lũy thừa ở trường.
>
> **Các quy tắc.** $a^{x+y}=a^xa^y$, $(a^x)^y=a^{xy}$, $(ab)^x=a^xb^x$ và $\ln(a^x)=x\ln a$, với $a,b>0$ và mọi số thực $x,y$.
>
> **Đạo hàm.** $(a^x)'=\ln a\cdot a^x$. Với $x>0$ và mỗi số thực $r$ cố định: $(x^r)'=r\,x^{r-1}$.
>
> **Đọc ngược.** Với $a>0$, $a\ne1$, phương trình $a^x=y$ có $y>0$ có đúng một nghiệm $x=\log_ay=\dfrac{\ln y}{\ln a}$.

Cách đọc các ký hiệu: $a^x$ đọc là "$a$ mũ $x$". $\log_ay$ đọc là "logarit cơ số $a$ của $y$".

Mỗi quy tắc suy ra trong một dòng. Chẳng hạn $(a^x)^y=\exp(y\cdot\ln(a^x))=\exp(yx\ln a)$, vì $\ln$ gỡ $\exp$ ra. Đạo hàm của $x^r$ có được nhờ quy tắc đạo hàm của hàm hợp ở Chương 7: $x^r=\exp(r\ln x)$ có đạo hàm $x^r\cdot\frac rx=r\,x^{r-1}$. Với $r=2$ và $r=3$ thì ta biết quy tắc này từ lâu. Bây giờ quy tắc đúng cả với $r=\sqrt2$.

Hai hàng số của Oliver cũng đúng: hàm $\exp$ và phép nhân với $\ln2$ không nhảy bậc, nên khi phân số $x$ đến gần $\sqrt2$ thì $2^{x}$ đến gần $2^{\sqrt2}$ bao nhiêu tùy ý.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $a^x=\exp(x\ln a)$ | Bộ bánh răng lắp vào vòi thứ nhất | Lũy thừa với mọi số mũ thực |
| Khớp với lũy thừa cũ | Cây bút chì để sửa | Nghĩa mới không được làm hỏng nghĩa cũ |
| $(a^x)'=\ln a\cdot a^x$ | Bánh răng cũng là tốc độ | Tăng và giảm với cơ số bất kì |
| $e$ là cơ số có bánh răng 1 | Cái vòi không cần bánh răng | Đạo hàm gọn nhất |
| $\log_ay=\frac{\ln y}{\ln a}$ | Mấy giờ thì có 10 xô bọt? | Tìm số mũ |
| Cơ số phải dương | $-8$ ra cả $-2$ lẫn 2 | Biết các quy tắc dừng ở đâu |

## Thử nghĩ xem

1. Một đống bọt cứ mỗi giờ xẹp đi một nửa. Sau bao nhiêu giờ thì còn lại một phần mười? Bạn dùng bánh răng nào?
2. Oliver bảo: "Một giờ bọt tăng 100 phần trăm, vậy nửa giờ tăng 50 phần trăm." Cậu quên điều gì, và con số đúng là bao nhiêu?
3. Vì sao $1^x=1$ cả khi $x=\sqrt2$, và vì sao không có logarit cơ số 1?

::: {.answers}
**Lời giải.** 1. Bánh răng là $\ln\frac12=-0{,}693$, còn $\ln\frac1{10}=-2{,}303$. Thời gian là $\frac{-2{,}303}{-0{,}693}$, khoảng 3,32 giờ, đúng bằng thời gian để đống bọt đang tăng đạt 10 xô. 2. Chỗ bọt mới sinh ra cũng tăng tiếp. Hai lần 50 phần trăm cho $1{,}5\cdot1{,}5=2{,}25$ chứ không phải 2. Trong nửa giờ bọt tăng $\sqrt2$ lần, tức là khoảng 41,4 phần trăm. 3. Bánh răng là $\ln1=0$, nên $1^x=\exp(0)=1$. Vòi đứng im ở 1 lít. Vậy không bao giờ có 5 lít, còn hỏi khi nào có 1 lít thì lúc nào cũng đúng.
:::

## Ghi chú lịch sử

**Tám giờ sáng là tận thế.** Michael Stifel là mục sư ở gần Wittenberg và là bạn của Martin Luther. Nghịch với các con số, ông tính ra rằng thế giới sẽ kết thúc lúc 8 giờ sáng ngày 18 tháng 10 năm 1533, rồi báo cho cả giáo xứ. Chẳng có gì xảy ra, và ông mất chức. Về sau ông học toán một cách nghiêm túc. Trong cuốn *Arithmetica integra* năm 1544, ông viết các số 1, 2, 3, 4 bên trên 2, 4, 8, 16, rồi viết tiếp về bên trái: 0 ứng với 1, −1 ứng với một phần hai, −2 ứng với một phần tư. Các nhà sử học coi đây là lần đầu tiên ý tưởng về số mũ được trình bày.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Michael Stifel", MacTutor History of Mathematics, Đại học St Andrews.*

**Nửa lũy thừa.** Học giả người Pháp Nicole Oresme sống ở thế kỷ mười bốn. Trong cuốn *De proportionibus proportionum* của ông lần đầu tiên có lũy thừa với số mũ là phân số, tuy cách viết không giống ngày nay. Ông tự hỏi chu kì của hai thiên thể có tỉ số là phân số hay không. Nếu không phải, ông nói, bầu trời cũng chẳng vì thế mà kém đẹp, và các chuyển động vẫn đều đặn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Nicole Oresme", MacTutor History of Mathematics, Đại học St Andrews.*
