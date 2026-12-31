---
title: Cả bảng xác suất trên một móc áo
form: 2
quote: "Điều gì tôi biết tôi cũng treo lên cả rồi. Ở bên trái ấy, sau chiếc khăn len."
by: "Ông giữ kho lưu trữ, trả lời một người đến hỏi hồ sơ"
---

Kho lưu trữ của thị trấn có bốn nghìn ngăn kéo và đúng một chiếc đinh móc còn trống. Trong ngăn kéo toàn là bảng. Ở thị trấn này, chẳng ai nói con gà mái sẽ đẻ mấy quả trứng. Với mỗi số trứng, người ta chỉ nói mình tin được mấy phần, thành ra một bảng, mà bảng thì phải có ngăn kéo để cất. Ngăn cuối cùng đã đầy từ mùa xuân. Từ đó đến nay, ông giữ kho, một người gầy gò, mỗi ngày trong tuần dùng một chiếc chìa khóa riêng, cứ trằn trọc mãi.

Sáng thứ Hai, hội đồng thị trấn lại gửi tới một bảng nữa. Bảng này cho biết mỗi ngày người ta bỏ quên mấy chiếc ô trong kho. Ông giữ kho nhìn hết bốn bức tường, rồi nhìn chiếc đinh cạnh cửa. Ông nhấc áo khoác của mình khỏi đinh, vắt lên cánh tay.

"Một chiếc đinh," ông bảo Alice và Oliver, hai người vừa từ ngoài sương bước vào. "Một cái bảng. Và không được để mất gì hết."

Nhưng một chiếc đinh chỉ treo được một thứ, còn bảng thì có nhiều con số. Làm sao treo cả một cái bảng lên một chiếc đinh?

![Hình 1. Kho lưu trữ sáng thứ Hai. Chiếc tủ bên phải đang khóa, lát nữa ta sẽ cần đến.](figs/01-vi.svg)

## Bốn tấm thẻ

Bảng rất ngắn. Ông giữ kho đã đếm ô suốt mười năm, và hội đồng đã đổi sổ ghi chép của ông thành xác suất. Từ đây trở đi, các xác suất ấy là mô hình của chúng ta, ta không bàn cãi về chúng nữa. Gọi $X$ là số ô bị bỏ lại trong một ngày.

| Số ô trong một ngày | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Xác suất | 0,2 | 0,4 | 0,1 | 0,3 |

Ba chiếc lại dễ gặp hơn hai chiếc, và chuyện này có lý do. Ba chị em nhà Drizzle bao giờ cũng đến cùng nhau, và bao giờ cũng quên cùng nhau. Suốt mười năm chưa ngày nào có quá ba chiếc ô.

Ông giữ kho chép mỗi xác suất ra một tấm thẻ giấy nhỏ. Vậy là ông có bốn tấm thẻ và một chiếc đinh.

![Hình 2. Bảng số ô vẽ thành cột. Mỗi cột là một tấm thẻ.](figs/02-vi.svg)

## Oliver chỉ cần một con số

Một chiếc đinh, một thứ, vậy Oliver đi tìm một con số. Cậu cộng bốn tấm thẻ lại, $0{,}2+0{,}4+0{,}1+0{,}3=1$, viết kết quả lên một mảnh bìa rồi treo lên. Mất có nửa phút. Cậu khoái quá, bèn dốc luôn mười chín ngăn kéo nữa và làm y như vậy với các bảng về gà mái, về tàu hỏa, về găng tay bị mất. Đến trưa, trên sợi dây đã có hai mươi mảnh bìa.

Ông giữ kho đi dọc sợi dây và hỏi mảnh nào là gà mái.

![Hình 3. Hai mươi bảng đã thành hai mươi mảnh bìa. Ở đây vẽ bốn mảnh.](figs/03-vi.svg)

Không ai trả lời được. Bảng nào cũng vậy, xác suất của mọi giá trị cộng lại bằng $1$, như ta đã thấy ở chương 1. Cộng thẳng thì các tấm thẻ trộn vào nhau, và chẳng lấy lại được tấm nào. Ta cần một phép cộng biết giữ chúng tách rời.

## Mỗi số một chiếc mấu

Áo khoác trên tay ông giữ kho vẫn còn nguyên trên móc, mà chiếc móc áo này khá đặc biệt. Thanh ngang của nó có mấy chiếc mấu nhỏ để treo khăn, mũ và túi, cho chúng khỏi tuột dồn vào nhau. Alice cầm lấy móc áo và ghi số dưới các mấu, bắt đầu từ $0$. Thẻ "không có ô nào" treo ở mấu $0$, thẻ "một ô" treo ở mấu $1$, cứ thế mà tiếp.

Nhưng phép cộng thì biết gì về mấu? Trước khi cộng, ta nhân mỗi tấm thẻ với một thừa số, và mấu nào có thừa số riêng của mấu ấy. Lấy chữ $s$ để chỉ một số mà ta được tùy ý chọn. Mấu $k$ có thừa số $s^k$. Vậy mấu $0$ có $s^0=1$, mấu $1$ có $s$, mấu $2$ có $s^2$, mấu $3$ có $s^3$:

$$G(s)=0{,}2+0{,}4\,s+0{,}1\,s^2+0{,}3\,s^3$$

Đừng hỏi $s$ là vật gì trong kho. Việc duy nhất của chữ $s$ là giữ cho các tấm thẻ tách rời nhau.

![Hình 4. Móc áo của những chiếc ô. Số của mấu chính là số mũ.](figs/04-vi.svg)

Có được việc không? Alice chọn $s=0{,}1$ rồi tính:

$$0{,}2+0{,}04+0{,}001+0{,}0003=0{,}2413$$

Oliver đọc to từng chữ số: hai, bốn, một, ba. Đó chính là bốn tấm thẻ, đúng thứ tự. Một con số trên một chiếc đinh đã giữ được cả bảng.

![Hình 5. Khi s = 0,1, mỗi mấu ghi vào một chữ số thập phân của riêng mình.](figs/05-vi.svg)

Các chữ số gọn gàng như thế chỉ vì trong bảng này, mỗi xác suất có đúng một chữ số sau dấu phẩy. Gặp xác suất như $0{,}25$ thì chúng sẽ chồng lên nhau. Nhưng có một cách dùng được cho mọi bảng. Cho $s=0$. Khi ấy trừ mấu $0$ ra, mấu nào cũng có thừa số $0$, và còn lại đúng tấm thẻ đầu tiên, $0{,}2$. Gỡ tấm thẻ này ra rồi chia phần còn lại cho $s$:

$$\frac{G(s)-0{,}2}{s}=0{,}4+0{,}1\,s+0{,}3\,s^2$$

Bây giờ mỗi tấm thẻ đã lùi về một mấu. Lại cho $s=0$ ở vế phải, ta đọc được $0{,}4$. Cứ làm tiếp, ta đọc được $0{,}1$ rồi $0{,}3$. Vậy là hàm số này trả lại đủ mọi tấm thẻ. Hai bảng mà có cùng một hàm thì là cùng một bảng.

Viết bốn con số thành một hàng lên mảnh bìa thì cũng giữ được cả bảng. Nhưng một hàng số thì chẳng làm được gì nhiều. Còn hàm số thì nhân được với nhau, và có độ dốc. Lát nữa một độ dốc sẽ cho ta kỳ vọng, và ngày mai ta sẽ nhân hai chiếc móc áo.

Hàm số này có một cái tên dài và chính xác. Đó là **hàm sinh xác suất** của $X$, viết là $G_X(s)$, hoặc chỉ viết $G(s)$ khi trong phòng có mỗi một bảng. Còn một cách đọc thứ hai. Ngày nào có $k$ chiếc ô thì ta ghi số $s^k$. Kỳ vọng của số ghi được là từng giá trị nhân với xác suất của nó rồi cộng hết lại (chương 4), và đó đúng là tổng của chúng ta. Vậy $G_X(s)$ là kỳ vọng của $s^X$.

::: {.verse}
**Ba chị em**

| Ba cô cùng bước vào kho,
| Đọc xong giấy cũ lại lo pha trà.
| Sương tan, nắng đến hiên nhà,
| Ba cô về mất, quên ba ô rồi.
| Ba ô chẳng nói một lời,
| Đứng im nhỏ nước xuống nơi góc phòng.
:::

## Đầu bên phải của đường cong

Hàm số thì có đồ thị. Từ $s=0$ đến $s=1$, đồ thị của những chiếc ô leo từ $0{,}2$ lên $1$. Trên đoạn ấy nó không có chỗ nào đi xuống, vì không tấm thẻ nào mang số âm.

Tại $s=1$, mấu nào cũng có thừa số $1$, nên $G(1)$ chính là phép cộng thẳng của Oliver. Cậu đã nhìn đúng vào nơi duy nhất mọi đường cong đều cao bằng nhau.

Nhưng mỗi đường tới đó dốc một kiểu. Đạo hàm của $s^k$ là $k\,s^{k-1}$: số mũ $k$, tức số của mấu, hạ xuống thành một thừa số của tấm thẻ. Vậy

$$G'(s)=1\cdot0{,}4+2\cdot0{,}1\,s+3\cdot0{,}3\,s^2$$

Tại $s=1$ ta được $0{,}4+0{,}2+0{,}9=1{,}5$. Thử so với kỳ vọng ở chương 4, nơi mỗi giá trị nhân với xác suất của nó: $0\cdot0{,}2+1\cdot0{,}4+2\cdot0{,}1+3\cdot0{,}3=1{,}5$. Vẫn là những tích ấy. Độ dốc tại $1$ chính là kỳ vọng: trung bình mỗi ngày một chiếc ô rưỡi.

![Hình 6. Đường cong của những chiếc ô. Đường màu cam tiếp xúc với nó ở đầu bên phải, và độ dốc của đường màu cam là kỳ vọng.](figs/06-vi.svg)

Lấy đạo hàm thêm lần nữa. Bây giờ từ $s^k$ có hai thừa số hạ xuống, trước là $k$, sau là $k-1$:

$$G''(1)=2\cdot1\cdot0{,}1+3\cdot2\cdot0{,}3=2$$

Ngày nào có $k$ chiếc ô thì số $X(X-1)$ là $k(k-1)$, và ở đây mỗi số như thế đi kèm xác suất của nó. Vậy đây là kỳ vọng của $X(X-1)$, tức là kỳ vọng của $X^2$ trừ đi kỳ vọng của $X$. Vậy kỳ vọng của $X^2$ là $2+1{,}5=3{,}5$. Phương sai, con số đo độ phân tán, bằng kỳ vọng của bình phương trừ bình phương của kỳ vọng (chương 4): $3{,}5-1{,}5^2=1{,}25$.

| Đọc gì | Ở đâu | Kết quả | Cho biết |
|---|---|---:|---|
| Độ cao | $s=0$ | 0,2 | Xác suất không có ô nào |
| Độ cao | $s=1$ | 1 | Mọi xác suất gộp lại |
| Độ dốc | $s=1$ | 1,5 | Kỳ vọng |
| Đạo hàm cấp hai | $s=1$ | 2 | Kỳ vọng của $X(X-1)$ |

## Cái bảng không có hàng cuối

Trong góc phòng là chiếc tủ khóa. Bên trong cánh tủ có hai con xúc xắc mà không ai nhìn thấy. Kéo tay nắm một cái, hai con xúc xắc lăn, và một mặt đồng hồ chỉ tổng của chúng. Tủ chỉ mở khi tổng là $7$. Ông giữ kho cất trong đó những giấy tờ không nên đọc lúc đang giận, và ông thấy cái tay nắm này cho người ta đủ thời gian để nguôi.

Đủ là bao lâu? Mỗi lần kéo, tủ mở với xác suất $\frac16$, và lần kéo này không ảnh hưởng đến lần kéo kia. (Đến truyện 9.2 ta sẽ tự tính số $\frac16$ này. Hôm nay ta tạm tin lời ông giữ kho.) Muốn phải kéo đúng $k$ lần thì $k-1$ lần đầu phải hỏng, rồi một lần được. Vậy tấm thẻ ở mấu $k$ là $\left(\frac56\right)^{k-1}\cdot\frac16$, với $k=1$, $2$, $3$ và cứ thế mãi không dứt. Bảng này sẽ chật hết các ngăn kéo rồi tràn ra tận ngoài phố.

Trên móc áo, mỗi số hạng bằng số hạng đứng trước nhân với $\frac56 s$. Đó là tổng của một cấp số nhân vô hạn, và có một cách cộng rất nhanh. Nhân cả tổng $G$ với công bội $\frac56 s$. Mỗi số hạng biến thành số hạng kế tiếp, chỉ thiếu số hạng đầu: $\frac56 s\cdot G=G-\frac16 s$. Vậy $G$ bằng số hạng đầu chia cho một trừ công bội. Sau đó nhân cả tử và mẫu với $6$:

$$G(s)=\frac{\frac16 s}{1-\frac56 s}=\frac{s}{6-5s}$$

Cái bảng vô tận đã nằm gọn trên một tấm thẻ hành lý. Mà tấm thẻ ấy vẫn dùng được việc. Tại $s=1$ ta có $\frac11=1$. Muốn có độ dốc, ta dùng quy tắc đạo hàm của phân số: đạo hàm của tử nhân mẫu, trừ đi tử nhân đạo hàm của mẫu, tất cả chia cho bình phương của mẫu. Tử có đạo hàm $1$, mẫu có đạo hàm $-5$, nên ta được $\frac{(6-5s)+5s}{(6-5s)^2}=\frac{6}{(6-5s)^2}$. Tại $s=1$ số này bằng $6$. Trung bình phải kéo sáu lần.

![Hình 7. Đường cong của chiếc tủ với s từ 0 đến 1,1. Đường này leo tới 1 với độ dốc 6, rồi cao quá trang giấy. Chuỗi chỉ tới s = 1,2.](figs/07-vi.svg)

Chuỗi chỉ có tổng khi công bội $\frac56 s$ nhỏ hơn $1$, nên $s$ phải ở dưới $1{,}2$. Còn giữa $0$ và $1$ thì bảng nào cũng yên ổn. Ở đó mỗi số hạng không lớn hơn tấm thẻ của nó, mà mọi tấm thẻ gộp lại chỉ bằng $1$.

Mỗi mấu mang một số nguyên $0$, $1$, $2$ và cứ thế. Đó là cái giá phải trả. Một tài khoản có thể tụt xuống $-1$, hay một quãng thời gian $2{,}5$ phút, đều không tìm được mấu ở đây. Truyện 9.4 sẽ làm cho chúng một chiếc móc áo khác.

## Con đường đã đi

![Hình 8. Từ cái bảng đến một hàm số, và những gì đọc được từ hàm số ấy.](figs/08-vi.svg)

Đến chiều, ba mươi chiếc móc áo đã xếp hàng trên thanh treo rèm, và ba mươi ngăn kéo trống trơn. Ông giữ kho gấp áo khoác bỏ vào một ngăn. Đêm ấy ông ngủ ngon.

::: {.verse}
**Lời chiếc đinh**

| Thân tôi đinh móc trên tường,
| Xưa treo áo khoác, nay nhường bảng treo.
| Cho 0, còn một thẻ đeo,
| Thay vào số 1, cộng theo tròn đầy.
| Áo nằm ngăn kéo đêm nay,
| Nhớ thì vẫn nhớ, mà may nhẹ người.
:::

Alice vẫn còn nhìn chiếc tủ. Sau cánh tủ có hai con xúc xắc, và mỗi con có một móc áo. Mặt đồng hồ chỉ tổng của chúng. Tổng ấy có cần một chiếc móc áo mới, phải treo lại từng tấm thẻ từ đầu, hay ta có thể làm ra nó từ hai chiếc đã có?

## Bí mật toán học

> Cho $X$ là biến ngẫu nhiên nhận các giá trị nguyên $0,1,2,\dots$, và đặt $p_k=\mathbb P(X=k)$.
>
> **Hàm sinh xác suất:** $G_X(s)=\displaystyle\sum_{k\ge0}p_k\,s^k=\mathbb E\big[s^X\big]$. Tổng này tồn tại với mọi $s$ có $|s|\le1$.
>
> **Hàm này giữ cả bảng:** $p_0=G_X(0)$, và $p_k=\dfrac{G_X^{(k)}(0)}{k!}$. Hai biến loại này có cùng một hàm ở gần $0$ thì có cùng phân phối.
>
> **Tại $s=1$:** $G_X(1)=1$ và $G_X'(1)=\mathbb E[X]$. Nếu kỳ vọng của $X^2$ hữu hạn thì
>
> $$\operatorname{Var}(X)=G_X''(1)+G_X'(1)-G_X'(1)^2.$$

Cách đọc các ký hiệu: $|s|$ là số $s$ bỏ dấu đi, nên $|s|\le1$ nghĩa là $s$ nằm từ $-1$ đến $1$, kể cả hai đầu. Phân phối của $X$ là bảng gồm các giá trị và xác suất của chúng. $\mathbb P$ là "xác suất để", $\mathbb E$ là "kỳ vọng của". Dấu $\sum$ với $k\ge0$ nghĩa là "cộng với $k=0$, $1$, $2$ và cứ thế". Ta hiểu $s^0$ là $1$, kể cả khi $s=0$. $G^{(k)}$ là đạo hàm cấp $k$, còn $k!$ là $1\cdot2\cdots k$. Nếu hàm không tồn tại ở bên phải số $1$ thì độ dốc tại $1$ là giới hạn của độ dốc khi đi tới từ bên trái. Với một số bảng vô tận, giới hạn này là vô cực, và khi ấy kỳ vọng cũng vô cực.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm sinh xác suất | Móc áo có mỗi số một chiếc mấu | Giữ cả bảng trong một hàm số |
| Chữ $s$ | Thừa số giữ các tấm thẻ tách rời | Cộng mà không bị trộn |
| Giá trị tại $0$ | Tấm thẻ ở mấu đầu tiên | Gỡ lần lượt từng tấm thẻ |
| Độ dốc tại $1$ | Đường màu cam ở đầu bên phải | Tìm kỳ vọng |
| Đạo hàm cấp hai tại $1$ | Hai thừa số hạ xuống | Tìm phương sai |
| Dạng gọn | Bảng vô tận trên tấm thẻ hành lý | Tính với bảng không có hàng cuối |

## Thử nghĩ xem

1. Một móc áo là $\frac18(1+3s+3s^2+s^3)$. Hãy đọc bảng từ đó. Trò chơi nào với đồng xu có bảng này?
2. Vào một ngày khác, xác suất có một chiếc ô là $0{,}5$ và có hai chiếc cũng là $0{,}5$. Bảng này có cùng kỳ vọng với bảng của chúng ta. Nó có cùng hàm sinh không?
3. Oliver viết $G(s)=\frac12(2+s-s^2)$ và bảo đây là một móc áo, vì $G(1)=1$. Cậu nói đúng không?

::: {.answers}
**Lời giải.** 1. Xác suất của $0$, $1$, $2$ và $3$ là $\frac18$, $\frac38$, $\frac38$ và $\frac18$. Đó là số mặt ngửa khi gieo ba đồng xu cân đối. 2. Không. Hàm sinh của nó là $0{,}5\,s+0{,}5\,s^2$. Tại $s=0$ hàm này bằng $0$, còn hàm của ta bằng $0{,}2$. Cả hai đường cong đều có độ dốc $1{,}5$ tại $s=1$, nhưng là hai đường khác nhau. 3. Không. Gỡ các tấm thẻ ra ta được $1$, $\frac12$ và $-\frac12$. Tổng của chúng bằng $1$, nhưng xác suất thì không thể âm.
:::

## Ghi chú lịch sử

**Lời đề tặng không ở lại.** Năm 1812, Pierre-Simon Laplace cho in cuốn sách lớn về xác suất, *Théorie analytique des probabilités*. Phần đầu của sách viết về hàm sinh, tiếng Pháp là *fonctions génératrices*. Bản in đầu tiên đề tặng Hoàng đế Napoléon. Khi Napoléon đã mất ngôi, các bản in sau bỏ lời đề tặng ấy. Phần hàm sinh thì ở lại. Năm 1825, khi Laplace đã 76 tuổi, một phần bổ sung lại quay về với hàm sinh. Ông cùng con trai trình phần này lên Viện Hàn lâm ở Paris.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pierre-Simon Laplace", MacTutor History of Mathematics, Đại học St Andrews.*
