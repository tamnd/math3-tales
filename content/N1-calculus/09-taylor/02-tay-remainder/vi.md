---
title: Có thể sai tới đâu?
form: 2
quote: "Tôi có lạc thì cũng chỉ lạc trong vòng hai con phố. Thế nên chẳng ai phải đi tìm."
by: "Người đưa thư ca đêm"
---

Phía trên bàn làm việc của người sao chép có treo một câu đóng khung. *Muốn biết mình sai bao nhiêu, trước hết phải biết thế nào là đúng.* Chữ viết rất đẹp, nhưng ai đó đã gạch ngang một nét mực đỏ. Người gạch chính là bà.

Hôm ấy bể bơi thành phố đặt một con sóng. Sóng cưa từ ván gỗ, treo trên cửa vào, nhô cao một mét so với đường giữa và chạy dài ba mét về bên phải cây đinh. Bản vẽ cũ đã vào bụng chuột. Ông quản lý viết rằng con sóng phải lắp vừa cái khung có sẵn trên tường, và cái khung ấy chỉ châm chước được một xentimét. Vậy xin bà ghi rõ trên giấy: bản chép này sai bao nhiêu?

Oliver thấy đòi hỏi ấy thật vô lý. Nếu bà biết mình sai bao nhiêu thì bà đã sửa rồi, còn sai gì nữa. Chưa biết đường cong đúng thì làm sao nói được bản chép sai bao nhiêu?

## Bác lái xe không nhớ đường

Nói được, chỉ cần thêm hai chữ "nhiều nhất". Ở Chương 8 có một bác lái xe như thế. Bác không nhớ mình đã rẽ những đâu, nhưng chưa lúc nào bác chạy quá $60$ kilômét một giờ, và bác chạy nửa tiếng. Vậy bác chỉ ở cách đây nhiều nhất $30$ kilômét. Không cần biết bác đang ở đâu. Tốc độ có giới hạn thì quãng đường cũng có giới hạn.

::: {.verse}
**Bác lái xe đêm**

| Đêm qua chẳng nhớ đường đi,
| Chỉ hay sáu chục là khi chạy mau.
| Nửa giờ, dù rẽ về đâu,
| Vẫn trong ba chục trước sau quanh nhà.
|
| Hỏi rằng bác ở gần, xa?
| Xin thưa chưa biết. Chỉ là không hơn.
:::

![Hình 1. Đường đi của bác lái xe. Bác có thể ở bất cứ đâu giữa hai vạch, và sau nửa giờ thì cách chỗ xuất phát nhiều nhất 30 kilômét.](figs/01-vi.svg)

Với con sóng cũng cần một giới hạn như vậy. Đường cong là $\sin x$, một đơn vị là một mét. Độ dốc của nó là $\cos x$, độ uốn là $-\sin x$, và cứ sau bốn lần lại quay về đầu. (Các quy tắc này được chứng minh ở Chương 16, ở đây ta tạm tin.) Sin hay cosin thì không bao giờ vượt quá $1$ hay xuống dưới $-1$. Nhờ đó, chưa nhìn thấy con sóng bà đã biết một điều về nó: *đạo hàm nào của nó cũng nằm giữa $-1$ và $1$, tại mọi chỗ.* Một giới hạn như thế ta gọi là một cái **trần**.

## Xuống cầu thang

Bản chép đầu tiên bà làm từ các số $0$, $1$, $0$, $-1$, $0$ ở chỗ cây đinh:

$$T_4(x)=x-\frac{x^3}{6}.$$

Bà không nhìn con sóng, cũng không nhìn bản chép. Bà nhìn hiệu $d$, tức con sóng trừ bản chép. Đó chính là phần sai, và nó có hai điểm tốt. Một là ở chỗ cây đinh, độ cao, độ dốc, độ uốn, số thứ ba và số thứ tư của $d$ đều bằng $0$, vì ở đó bản chép có cùng các số ấy với con sóng. Hai là đạo hàm cấp năm của $d$ cũng chính là đạo hàm cấp năm của con sóng, vì $x^3$ lần lượt thành $3x^2$, $6x$, $6$, rồi từ đó bằng $0$. Vậy đạo hàm cấp năm của $d$ có trần là $1$.

Từ đó bà đi xuống, mỗi lần một bậc. Gọi $s$ là quãng đi tính từ cây đinh.

- Đạo hàm cấp bốn của $d$ xuất phát từ $0$, có độ dốc nhiều nhất là $1$. Giống bác lái xe, đi hết quãng $s$ thì nó nhiều nhất là $s$.
- Đạo hàm cấp ba xuất phát từ $0$, có độ dốc nhiều nhất là $s$. Mà $\frac{s^2}2$ cũng xuất phát từ $0$ và có độ dốc đúng bằng $s$. Hai người khởi hành ở cùng độ cao, người này không lúc nào leo nhanh hơn người kia thì không thể ở cao hơn người kia. Vậy đạo hàm cấp ba nhiều nhất là $\frac{s^2}2$.
- Cũng thế, độ uốn của $d$ nhiều nhất là $\frac{s^3}6$, vì biểu thức này có độ dốc $\frac{s^2}2$.
- Độ dốc của $d$ nhiều nhất là $\frac{s^4}{24}$.
- Và bản thân $d$ nhiều nhất là $\frac{s^5}{120}$.

Đạo hàm cấp năm cũng không bao giờ xuống dưới $-1$. Vẫn những bậc ấy cho thấy $d$ không bao giờ xuống dưới $-\frac{s^5}{120}$. Bên trái cây đinh, ta đi theo chiều ngược lại và gặp đúng những số ấy. Ở cuối con sóng, tại $s=3$, các bậc thang cao thế này:

| Bậc | Đạo hàm cấp bốn | Cấp ba | Độ uốn | Độ dốc | Phần sai $d$ |
|---|---:|---:|---:|---:|---:|
| Nhiều nhất | $s$ | $\frac{s^2}{2}$ | $\frac{s^3}{6}$ | $\frac{s^4}{24}$ | $\frac{s^5}{120}$ |
| Tại $s=1$ | 1 | 0,5 | 0,167 | 0,042 | 0,008 |
| Tại $s=3$ | 3 | 4,5 | 4,5 | 3,4 | 2,0 |

![Hình 2. Cầu thang. Đường nào cũng là độ dốc của đường kế tiếp, và cũng xuất phát từ 0. Đường cuối cùng là giới hạn cho phần sai.](figs/02-vi.svg)

Cách cây đinh một mét, bản chép sai nhiều nhất $8$ milimét. Muốn nói vậy chẳng cần biết con sóng. Cách ba mét thì nó có thể sai tới hai mét, và một con sóng như thế đủ làm khách bơi bỏ chạy. Bà cần thêm số. Trong cầu thang không có gì phụ thuộc vào số $4$. Nếu bản chép dùng $n$ đạo hàm, và $M$ là trần của đạo hàm kế tiếp trên suốt quãng đi, thì vẫn những bậc ấy dẫn tới

$$|f(x)-T_n(x)|\le M\cdot\frac{s^{n+1}}{(n+1)!},\qquad s=|x-a|.$$

Ta gọi đây là lời hứa của bản chép. Với con sóng thì lúc nào cũng lấy được $M=1$.

| Bản chép dừng ở | Độ cao tại 3 mét | Lời hứa: sai nhiều nhất | Sai thật |
|---|---:|---:|---:|
| $x^3$ | −1,5000 | 2,0250 | 1,6411 |
| $x^5$ | 0,5250 | 0,4339 | 0,3839 |
| $x^7$ | 0,0911 | 0,0542 | 0,0500 |
| $x^9$ | 0,1453 | 0,0044 | 0,0042 |
| $x^{11}$ | 0,1409 | 0,0003 | 0,0002 |

Lúc ấy bà chỉ có ba cột đầu. Cột cuối mãi về sau mới đo được, khi có người tìm thấy con sóng cũ dưới hầm. Bà chọn hàng có $x^9$, ghi vào góc tờ giấy *sai nhiều nhất 5 milimét*, rồi ký tên.

![Hình 3. Con sóng màu xám và bốn bản chép. Tại ba mét, mắt thường không còn phân biệt được bản có lũy thừa chín với con sóng.](figs/03-vi.svg)

## Lối tắt của Oliver

Oliver xem bảng và cho rằng chẳng cần cầu thang. Sau $x^9$, mảnh kế tiếp là $\frac{x^{11}}{11!}$, tại $x=3$ nó bằng $0{,}0044$. Vậy phần sai nhiều nhất là bằng mảnh đầu tiên bị bỏ lại! Cậu xin ký chiếc loa kèn ở truyện trước theo quy tắc này. Bản chép $T_2=1+x+\frac12x^2$ ở miệng loa, tại $x=1$, có độ cao $2{,}5$. Mảnh kế tiếp là $\frac16x^3$. Một đơn vị là mười xentimét, nên mảnh ấy là $1{,}7$ xentimét.

Nhưng ở đó bán kính chiếc loa là $27{,}2$ xentimét, còn bản chép là $25$. Sai mất $2{,}2$ xentimét.

Quy tắc hỏng ở đâu? Mảnh kế tiếp lấy số thứ ba ở chỗ cây đinh, và ở đó nó bằng $1$. Trên đường ra miệng loa, nó đâu có giữ nguyên là $1$. Đạo hàm cấp ba của chiếc loa cũng chính là chiếc loa, nên nó tăng từ $1$ lên $2{,}72$. Lấy giá trị nhỏ nhất, cầu thang cho $\frac16$. Lấy giá trị lớn nhất, cầu thang cho $\frac{2{,}72}6=0{,}45$. Phần sai thật phải nằm giữa hai số này, và đúng thế: nó là $0{,}218=\frac{1{,}31}6$. Còn $1{,}31$ là một giá trị mà số thứ ba có đi qua, tại $x\approx0{,}27$.

![Hình 4. Đạo hàm cấp ba của chiếc loa trên đường từ cây đinh ra miệng loa. Có một chỗ nó bằng 1,31, và lấy giá trị này thì mảnh kế tiếp cho đúng phần sai.](figs/04-vi.svg)

Lần nào cũng vậy. Phần sai có dạng của mảnh kế tiếp, nhưng đạo hàm thì lấy tại một chỗ $c$ nào đó trên đường đi:

$$f(x)-T_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.$$

Đây là **phần dư Taylor dạng Lagrange**. Lý do chính là điều vừa thấy. Nếu trên đường đi đạo hàm có giá trị nhỏ nhất và giá trị lớn nhất thì phần sai nằm giữa cầu thang dựng bằng giá trị nhỏ nhất và cầu thang dựng bằng giá trị lớn nhất. Vậy nó ứng với một giá trị nào đó ở giữa. Đạo hàm đã bằng $1$ ở chỗ này và $2{,}72$ ở chỗ kia thì ở giữa phải có chỗ bằng $1{,}31$, vì nó không nhảy qua một giá trị nào (Chương 8). Với $n=0$, đó là định lý giá trị trung bình: có một lúc tốc độ đúng bằng tốc độ trung bình. Khi đạo hàm không có giá trị nhỏ nhất và lớn nhất thì công thức vẫn đúng, nhưng điều này ta tạm tin.

$c$ nằm ở đâu? Định lý không nói. Với chiếc loa ta tính ra được chỉ vì đã biết phần sai từ trước. Thế nên người ta dùng cái trần: $c$ ở đâu mặc lòng, đạo hàm ở đó cũng nhiều nhất là $M$. Với con sóng, quy tắc của Oliver đúng là nhờ may, vì số kế tiếp ở cây đinh vừa khéo bằng cái trần.

## Hai trợ thủ và một ngày xui

Có hai thứ làm cho lời hứa nhỏ đi. Thứ nhất là lũy thừa của $s$. Trong lời hứa của $T_2$ có $s^3$. Cách cây đinh một xentimét thay vì mười thì nó nhỏ đi một nghìn lần. Thứ hai là giai thừa ở mẫu số, và nó giúp được cả ở chỗ xa. Với $s=3$, các số $\frac{3^k}{k!}$ là

$$3;\quad4{,}5;\quad4{,}5;\quad3{,}4;\quad2{,}0;\quad1{,}0;\quad0{,}4;\quad0{,}16;\quad0{,}05;\quad\ldots$$

Mỗi số bằng số đứng trước nhân với $3$ rồi chia cho $k$. Khi $k$ còn nhỏ hơn $3$ thì chúng tăng. Từ $k=6$ trở đi, mỗi số nhiều nhất bằng một nửa số đứng trước. Với $s=100$ thì phải tới $k=200$ mới được như thế, và trước đó các số lớn lên khủng khiếp. Nhưng rốt cuộc giai thừa vẫn thắng.

![Hình 5. Các số 3^k/k!. Ban đầu chúng tăng, về sau giai thừa thắng.](figs/05-vi.svg)

Vậy với trần là $1$, lời hứa cho con sóng giảm dần về $0$ tại mọi chỗ, nếu ta dùng ngày càng nhiều số. Tổng vô hạn cho ra chính con sóng:

$$\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}+\cdots$$

Trên quãng từ $0$ đến $x$, chiếc loa cũng có một cái trần chung cho mọi đạo hàm, đó là độ cao lớn nhất của nó trên quãng ấy. Vì thế $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$ với mọi $x$. Một tổng vô hạn như vậy gọi là **chuỗi Taylor**.

Nhưng tất cả đều treo trên cái trần, mà cái trần có thể tăng theo $n$. Chiếc cầu trượt $\frac1{1-x}$ có độ uốn $\frac2{(1-x)^3}$. Từ cây đinh tới $x=\frac12$, số này nhiều nhất là $2\cdot2^3=16$. Vậy lời hứa của $T_1$ là $\frac{16}2\cdot\frac14=2$. Đạo hàm cấp ba là $\frac6{(1-x)^4}$, trên quãng ấy nhiều nhất là $6\cdot2^4=96$, nên lời hứa của $T_2$ là $\frac{96}6\cdot\frac18=2$. Phần kia nhỏ đi bao nhiêu thì cái trần cao lên bấy nhiêu, và cứ thế mãi: với $n$ nào lời hứa cũng bằng $2$. Trong khi đó, mỗi lần thêm số, phần sai thật lại giảm một nửa. Vậy có lời hứa đúng mà vẫn chẳng dùng được vào việc gì.

## Con đường đã đi

![Hình 6. Đường đi của truyện này. Một ý, cái cầu thang, dẫn tới hai kết quả.](figs/06-vi.svg)

::: {.verse}
**Chữ ký**

| Ký là "đúng đấy": lời suông.
| Ghi "sai một tấc là cùng": ngủ yên.
| Tấc mà hóa dặm, chẳng phiền,
| Lời ghi vẫn đúng, còn nguyên trên tường.
|
| Thật thà, lễ độ, khiêm nhường,
| Chỉ là chẳng ích cho phường thợ cưa.
:::

Ở đầu cuối, con sóng cao hơn bản gốc bốn milimét, đúng trong mức ghi ở góc tờ giấy, và cái khung châm chước được. Ông quản lý gửi biếu một tấm vé bơi cả mùa. Oliver xin câu cũ, và bà cho cậu luôn, cả khung lẫn nét gạch đỏ.

Tối hôm đó có người nhét một đơn hàng qua khe cửa. Đơn này không đặt đường cong nào. Người ta đặt một con số, mười chữ số sau dấu phẩy phải đúng cả, trước nửa đêm. Bản chép có hứa được tới từng chữ số không?

## Bí mật toán học

> **Định lý Taylor, dạng Lagrange:** cho $f$ có $n+1$ đạo hàm trên một khoảng chứa $a$ và $x$, với $x\ne a$. Khi đó có một số $c$ nằm thực sự giữa $a$ và $x$ sao cho $f(x)=T_n(x)+\dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$.
>
> **Dạng Cauchy:** cũng có một số $c$ nằm thực sự giữa $a$ và $x$ sao cho $f(x)-T_n(x)=\dfrac{f^{(n+1)}(c)}{n!}(x-c)^n(x-a)$. Nói chung đây là một số $c$ khác.
>
> **Lời hứa:** nếu $|f^{(n+1)}(t)|\le M$ với mọi $t$ giữa $a$ và $x$ thì $|f(x)-T_n(x)|\le\dfrac{M}{(n+1)!}|x-a|^{n+1}$.
>
> **Chuỗi:** nếu có một số $M$ làm trần cho mọi đạo hàm giữa $a$ và $x$ thì $T_n(x)\to f(x)$ khi $n$ tăng: bản chép tới gần $f(x)$ bao nhiêu cũng được.

"Nằm thực sự giữa" nghĩa là $c$ khác cả $a$ lẫn $x$. Truyện chưa chỉ ra vì sao $c$ không cần rơi vào một trong hai đầu. Dạng Cauchy ở đây cũng chưa được chứng minh, ta tạm tin. Có khi nó cho lời hứa tốt hơn. Lấy chiếc cầu trượt với $T_1$ tại $x=\frac12$. Dạng Cauchy nói phần sai bằng $\frac{2}{(1-c)^3}\left(\frac12-c\right)\frac12$, và với mọi $c$ từ $0$ đến $\frac12$, số này nhỏ hơn $0{,}6$. Lời hứa kia là $2$, còn phần sai thật là $0{,}5$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lời hứa | Dòng "sai nhiều nhất 5 milimét" ở góc tờ giấy | Nói bản chép có thể sai bao nhiêu khi chưa biết đáp số đúng |
| Cầu thang | Bác lái xe có giới hạn tốc độ, năm lần liền | Hiểu lũy thừa và giai thừa từ đâu ra |
| Dạng Lagrange | Số thứ ba của chiếc loa, ở đâu đó trên đường | Coi phần sai là một mảnh có chỗ lấy chưa biết |
| $\frac{s^k}{k!}\to0$ | Hàng cột cao lên rồi thấp xuống | Tới được chỗ xa nhờ dùng nhiều số |
| Cái trần tăng theo $n$ | Cầu trượt với lời hứa bằng 2 | Nhận ra khi một lời hứa vô dụng |

## Thử nghĩ xem

1. Một đường cong có độ cao $0$ và độ dốc $0$ ở cây đinh, độ uốn luôn nằm giữa $-2$ và $2$. Đi hết quãng $3$ thì nó cách $0$ nhiều nhất bao nhiêu?
2. Nếu $f$ là một đa thức bậc không quá $n$ thì dạng Lagrange nói gì?
3. Với $x>0$, mọi bản chép $T_n$ của chiếc loa đều thấp hơn chiếc loa. Vì sao? Còn tại $x=-1$, vì sao $T_1$ thấp quá mà $T_2$ lại cao quá?

::: {.answers}
**Lời giải.** 1. Độ dốc nhiều nhất là $2s$, nên độ cao nhiều nhất là $s^2$, và sau quãng $3$ thì bằng $9$. 2. Đạo hàm cấp $n+1$ bằng $0$ ở mọi chỗ, nên phần sai bằng $0$ và $T_n=f$. 3. Phần sai là $\frac{e^c}{(n+1)!}x^{n+1}$, trong đó $e^c$ dương. Với $x>0$ thì lũy thừa cũng dương, nên chiếc loa cao hơn bản chép. Với $x=-1$, dấu của phần sai là dấu của $(-1)^{n+1}$. Khi $n=1$ là dấu cộng, bản chép thấp quá. Khi $n=2$ là dấu trừ, bản chép cao quá.
:::

## Ghi chú lịch sử

**Không có giới hạn thì nguy hiểm.** Năm 1797, Joseph-Louis Lagrange cho in ở Paris một cuốn sách về lý thuyết hàm số. Trong đó ông đòi hỏi phải ước lượng được sai số do những số hạng bị bỏ đi gây ra. Ông viết rằng về mặt này, hầu hết các phương pháp tính gần đúng thời ấy còn rất chưa hoàn thiện, và dùng chúng mà thiếu một ước lượng như thế thì thường nguy hiểm. Dạng phần dư mang tên ông chính là dạng nằm trong khung ở trên.

*Nguồn: J.-L. Lagrange, "Théorie des fonctions analytiques", Paris 1797, bản trên Internet Archive.*
