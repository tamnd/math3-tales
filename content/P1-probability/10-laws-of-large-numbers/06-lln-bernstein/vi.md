---
title: Đường cong từ những đồng xu
form: 2
quote: "Đồng xu của tôi chưa từng thấy biển. Vì thế tôi tin nét vẽ của nó: nó không biết nịnh."
by: "Ông Arthur, nói với cô thư ký phòng quản lý cảng"
---

"Vẽ bằng cách tung đồng xu," cô thư ký phòng quản lý cảng nói. Cô nói thật chậm, như người ta nhắc lại một địa chỉ không thể nào đúng được.

Cô đã lên đò, cắp theo tấm bản đồ của vịnh, rộng đúng một tờ giấy. Cô đã đo đường bờ ở năm cây cọc, từ mép trái đến mép phải của tờ giấy, còn giữa hai cọc liền nhau thì đường bờ chạy thẳng. Vị trí trên mép dưới là một số $x$ từ $0$ đến $1$. Chiều cao của đường bờ tại đó là $f(x)$.

![Hình 1. Đường bờ trên bản đồ với năm cây cọc. Ở một phần tư quãng đường có một mũi đất nhọn cao 0,8.](figs/01-vi.svg)

"Các cảng khác không có bản đồ này," cô nói. "Tôi gửi thư cho họ được, trong thư viết một quy tắc: chỉ có nhân và cộng, ngoài ra không có gì khác." Thế là cả đường bờ, với mọi góc nhọn của nó, phải trở thành một tổng các lũy thừa của $x$ có hệ số đứng trước. Với một đường lượn sóng thì còn mong được. Nhưng một tổng các lũy thừa thì chẳng có góc nhọn nào. Độ dốc của $x$, $x^2$, $x^3$ và các lũy thừa tiếp theo chỉ thay đổi từ từ, nên độ dốc của tổng cũng vậy. Còn ở góc nhọn thì độ dốc đổi đột ngột.

## Một vị trí, một đồng xu

Ông Arthur bắt đầu với một vị trí duy nhất, $x=\frac14$. Cho vị trí này ông cần một đồng xu ra ngửa với xác suất $\frac14$. Trận mưa đã chỉ cho ông cách làm. Ông chìa ra ngoài mưa một cây thước dài đúng bằng bề rộng bản đồ. Giọt mưa rơi xuống mọi chỗ trên thước với khả năng như nhau. Mỗi giọt trên thước tính là một lần tung: rơi bên trái $x$ là ngửa, rơi bên phải là sấp. Phần thước ở bên trái $\frac14$ chiếm một phần tư cây thước, nên xác suất ngửa là $\frac14$.

Ông tung bốn lần và được một lần ngửa. Tỉ lệ ngửa là $\frac14$, nên ông tra chiều cao tại $\frac14$ rồi ghi $0{,}8$. Ông lại tung bốn lần và được hai lần ngửa. Tỉ lệ là $\frac24$, nên ông tra chiều cao tại $\frac12$ rồi ghi $0{,}3$. Cứ thế ông làm tiếp, rồi lấy trung bình cộng của mọi số đã ghi.

"Ông muốn biết chiều cao ở một phần tư," cậu bé Oliver nói, "mà ông lại tra ở những chỗ sai."

Đúng là chỗ sai, nhưng phần lớn là chỗ ở gần. Tỉ lệ ngửa thường ở gần xác suất ngửa. Đó là luật của cả chương này. Nếu tung đủ nhiều thì tỉ lệ ấy gần như chắc chắn ở sát $x$, và nếu đường bờ không nhảy bậc thì chiều cao ở đó cũng sát $f(x)$.

## Chẳng ai phải tung

Cô bé Alice nhận ra rằng không cần chờ trung bình cộng ấy lặng xuống. Nó lặng dần về một kỳ vọng, mà kỳ vọng thì tính được. Với bốn lần tung và xác suất ngửa $\frac14$, đây là các xác suất đã gặp ở Chương 5, tất cả đều có mẫu số $256$:

| Số lần ngửa | Tỉ lệ | Chiều cao tại đó | Xác suất |
|---:|---:|---:|---:|
| 0 | 0 | 0,2 | 81/256 |
| 1 | 1/4 | 0,8 | 108/256 |
| 2 | 1/2 | 0,3 | 54/256 |
| 3 | 3/4 | 0,6 | 12/256 |
| 4 | 1 | 0,1 | 1/256 |

Nhân chiều cao với xác suất rồi cộng lại thì được $\frac{126{,}1}{256}\approx0{,}493$. Mũi đất cao $0{,}8$. Chỉ với bốn lần tung, đồng xu vẽ còn kém lắm.

![Hình 2. Bốn lần tung cho vị trí một phần tư. Các chấm là năm chiều cao có thể tra được, chấm càng to thì xác suất càng lớn. Dấu chéo là kỳ vọng, 0,493.](figs/02-vi.svg)

Bây giờ làm như thế cho mọi vị trí $x$. Một dãy tung có $k$ lần ngửa và $n-k$ lần sấp có xác suất $x^k(1-x)^{n-k}$, và có $\binom nk$ dãy như vậy. Vì thế chiều cao trung bình sau $n$ lần tung là một tổng, trong đó mỗi giá trị $k$ của số lần ngửa góp một số hạng:

$$f\!\left(\tfrac kn\right)\binom nk\,x^k(1-x)^{n-k},\qquad k=0,1,\dots,n$$

Với $n=4$, $x=\frac14$ và $k=1$ thì chiều cao là $0{,}8$, phần còn lại là $4\cdot\frac14\cdot\left(\frac34\right)^3=\frac{108}{256}$. Đó chính là hàng thứ hai của bảng.

Vậy là đã có bức thư cho các cảng khác. Các chiều cao $f(\frac kn)$ là những số cố định lấy từ bản đồ. Phần còn lại chỉ là nhân và cộng, nên tổng này là một **đa thức** của $x$. Với hai lần tung và một đường có chiều cao $0{,}2$, $0{,}8$ và $0{,}4$ tại $0$, $\frac12$ và $1$, tổng ấy là

$$0{,}2\,(1-x)^2+1{,}6\,x(1-x)+0{,}4\,x^2=0{,}2+1{,}2x-x^2$$

Trong đó không còn đồng xu nào, chỉ còn các con số và $x$.

::: {.verse}
**Người thợ vẽ**

| Hỏi xu đúng chỗ mình cần,
| Xu đưa chỗ cạnh, mấy lần cũng sai:
| Khi thì lệch một, lệch hai,
| Tra xong ghi lại, miệt mài thâu đêm.
|
| Mũi cao gọt thấp cho mềm,
| Vịnh sâu lấp bớt, nét êm lượn vòng.
| Cô thư ký vẫn còn mong:
| "Tung nhiều hơn nữa, nét cong sát dần."
:::

## Tung càng nhiều, vẽ càng sát

Cô thư ký vẽ lên bản đồ những đường cong ứng với nhiều lần tung hơn, tất cả đều từ cùng một đường bờ.

![Hình 3. Đường bờ và ba đường cong do đồng xu vẽ, với 4, 20 và 100 lần tung. Tung càng nhiều, đường cong càng sát.](figs/03-vi.svg)

| Số lần tung | Chiều cao tại mũi đất | Chỗ lệch nhiều nhất trên cả bản đồ |
|---:|---:|---:|
| 4 | 0,493 | 0,307 |
| 20 | 0,634 | 0,166 |
| 100 | 0,724 | 0,076 |
| 1000 | 0,776 | 0,024 |

Lần nào chỗ tệ nhất cũng là mũi đất. Một đường cong trơn có thể đến sát một góc nhọn bao nhiêu tùy ý, nhưng vẫn phải lượn vòng qua góc ấy.

## Vì sao chỗ nào cũng sát

Sát ở một vị trí thì chưa đủ. Cô thư ký muốn có một số $n$ dùng được cho cả bản đồ. Alice chia các lần tung thành hai loại.

**Tỉ lệ ở gần.** Chọn một khoảng cách nhỏ $d$. Nếu tỉ lệ ngửa cách $x$ chưa tới $d$ thì ta tra chiều cao ở một chỗ cách $x$ chưa tới $d$. Đường bờ này không chỗ nào dốc quá $2{,}4$, nên chiều cao sai chưa tới $2{,}4\,d$.

**Tỉ lệ ở xa.** Khi ấy chiều cao có thể sai nhiều, nhưng không bao giờ sai quá $1$, vì mọi chiều cao đều nằm giữa $0$ và $1$. Mà chuyện này hiếm khi xảy ra. Theo luật yếu, xác suất của nó không quá $\frac1{4n\,d^2}$, dù $x$ là bao nhiêu.

Gộp cả hai lại, đường cong lệch khỏi đường bờ không quá

$$2{,}4\,d+\frac1{4n\,d^2}$$

Trong biểu thức này không có $x$, nên nó đúng cho cả bản đồ cùng một lúc. Trước hết chọn $d$ để phần thứ nhất nhỏ, chẳng hạn $d=0{,}01$. Sau đó chọn $n$ để phần thứ hai nhỏ. Với $100\,000$ lần tung, tổng là $0{,}024+0{,}025=0{,}049$. Lời hứa này rất dè dặt: theo bảng ở trên, mới 1000 lần tung thì chỗ lệch nhiều nhất đã chỉ còn $0{,}024$.

![Hình 4. Xác suất của các tỉ lệ ngửa cho vị trí một phần tư, với 20 và với 100 lần tung. Các cột màu cam cách vị trí ấy từ 0,1 trở lên. Tổng của chúng là 0,44 ở trên và 0,03 ở dưới.](figs/04-vi.svg)

Độ dốc giúp cho phép tính gọn, nhưng không phải là điều bắt buộc. Với mỗi đường không nhảy bậc trên cả đoạn từ $0$ đến $1$, kể cả hai đầu, và với mỗi sai số mà ta cho phép, đều có một khoảng cách $d$ dùng được cho mọi vị trí cùng lúc. Điều này không hiển nhiên. Đường $\frac1x$ không có khoảng cách nào như thế, vì càng gần $0$ nó càng dốc, dốc mãi không ngừng. Nhưng tại $0$ nó không có chiều cao, nên nó không thuộc loại đường ta đang nói. Ta tạm công nhận điều tổng quát, nó thuộc về tập Giải tích. Vậy với mỗi đường như thế đều có những tổng các lũy thừa ở sát nó bao nhiêu tùy ý, ở khắp nơi cùng một lúc. Định lý này do Weierstrass tìm ra. Cách chứng minh bằng đồng xu là của Bernstein, và các đường cong ấy gọi là **đa thức Bernstein**.

## Những gì đồng xu không làm được

Đường cong bắt đầu đúng ở cọc đầu tiên, vì đồng xu có xác suất ngửa bằng $0$ thì không bao giờ ra ngửa. Cũng vậy, nó kết thúc đúng ở cọc cuối cùng. Nhưng thường thì nó không đi qua các cọc ở giữa.

Nó còn chậm nữa. Tung nhiều gấp mười thì chỗ lệch ở mũi đất chỉ nhỏ đi chừng ba lần. Ai cần nhanh một đường cong tốt thì dùng cách khác. Cách này cho thấy rằng việc ấy làm được, và làm được với những đường nào.

Và đường ấy không được nhảy bậc. Cô thư ký có một tờ thứ hai, trên đó vẽ một bờ kè, bức tường đá dựng thẳng đứng từ $0{,}2$ lên $0{,}8$. Ngay tại bức tường, chừng một nửa số lần đồng xu tra phải bên thấp, nửa kia tra phải bên cao. Đường cong đi qua chính giữa, ở $0{,}5$, và có tung thêm cũng không thay đổi được điều đó. Với số lần tung lẻ thì đúng hẳn $0{,}5$. Với số lần tung chẵn, tỉ lệ còn có thể rơi đúng vào bức tường, khi ấy đường cong ở đó lệch khỏi $0{,}5$ một chút, và tung càng nhiều thì lệch càng ít.

![Hình 5. Bờ kè có một bậc nhảy. Các đường cong với 5, 21 và 101 lần tung dốc dần lên, nhưng tại bức tường đường nào cũng cao 0,5.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ một vị trí trên bản đồ đến một đa thức cho cả đường bờ. Mỗi điều kiện trong hai điều kiện được ghi cạnh bước cần đến nó.](figs/06-vi.svg)

::: {.verse}
**Thư gửi các cảng**

| Đường đi chẳng nhảy, chẳng nhào
| Thì dù góc nhọn thế nào cũng xong.
| Mỗi nơi lấy một xu đong,
| Tung ra tỉ lệ nằm trong khoảng gần.
|
| Bên này, bên ấy, cân phân,
| Lấy trung bình lại, lệch dần nhỏ đi.
| Gửi thư chẳng vẽ nét gì,
| Cứ theo hệ số mà ghi lũy thừa.
:::

Cô thư ký gấp bức thư lại và đóng dấu. Rồi cô cầm lấy đồng xu của ông Arthur và đóng dấu luôn cả nó, cả hai mặt, để không ai nói được rằng nó chưa đăng ký.

Sáng ra, Alice lên bờ, trong túi có một đồng xu của riêng mình. Cô bé về nhà, nơi có căn bếp với cái bàn, một túi gạo và một chiếc đĩa tròn. Trong những chuyện vừa rồi, có chuyện nào tự tay mình thử được ở đó không?

## Bí mật toán học

> **Đa thức Bernstein.** Với hàm $f$ trên $[0;1]$ và $n\ge1$, đặt
>
> $$B_nf(x)=\sum_{k=0}^n f\!\left(\frac kn\right)\binom nk x^k(1-x)^{n-k} .$$
>
> Nếu $S_n$ là số lần ngửa trong $n$ lần tung độc lập với xác suất ngửa $x$ thì $B_nf(x)=\mathbb E\bigl[f(S_n/n)\bigr]$.
>
> **Định lý.** Nếu $f$ liên tục trên $[0;1]$ thì
>
> $$\max_{0\le x\le1}|B_nf(x)-f(x)|\longrightarrow0 .$$
>
> **Cận.** Nếu $|f|\le M$ và $|f(s)-f(t)|\le\varepsilon$ mỗi khi $|s-t|<\delta$, thì với mọi $x$
>
> $$|B_nf(x)-f(x)|\le\varepsilon+\frac{M}{2n\delta^2} .$$

Cách đọc các ký hiệu: $\binom nk$, "tổ hợp chập k của n", là số cách để có $k$ lần ngửa trong $n$ lần tung. $B_nf$ là đường cong mà đồng xu vẽ ra từ $f$ với $n$ lần tung. Hai chữ cái Hy Lạp là $\delta$, đọc là đenta, cho biết thế nào thì coi là gần (số $d$ của ta), và $\varepsilon$, đọc là epsilon, cho sai số của những lần tung ở gần (với đường bờ của ta là $2{,}4\,d$).

Phần $\frac M{2n\delta^2}$ từ đâu ra? Tỉ lệ ngửa có phương sai $\frac{x(1-x)}n\le\frac1{4n}$. Theo Chebyshev, xác suất để nó ở xa không quá $\frac1{4n\delta^2}$, và khi ấy hai chiều cao nằm giữa $-M$ và $M$ khác nhau không quá $2M$. Trên bản đồ, mọi chiều cao nằm giữa $0$ và $1$. Hai chiều cao khác nhau không quá $1$, nên ở đó ta viết $1$ vào chỗ của $2M$ trong cận tổng quát.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mỗi vị trí một đồng xu | Cây thước ngoài mưa | Đổi một vị trí thành một xác suất |
| Tra ở chỗ của tỉ lệ | Đúng bản đồ, gần đúng chỗ | Đọc $f(x)$ nhờ những lần tung |
| Lấy kỳ vọng | Năm cái chấm và một dấu chéo | Những lần tung thành một đa thức |
| Gần và xa | Cột xanh và cột cam | Một chứng minh cho mọi vị trí cùng lúc |
| Không nhảy bậc | Bờ kè ở chiều cao 0,5 | Biết đường nào viết được như thế |

## Thử nghĩ xem

1. Cho đường bờ là đường thẳng $f(x)=x$. Đồng xu vẽ nó thành đường gì? (Kỳ vọng của tỉ lệ ngửa là bao nhiêu?)
2. Một đường bờ có mọi chiều cao nằm giữa $0{,}4$ và $0{,}6$. Đường cong do đồng xu vẽ có thể lên tới chiều cao $0{,}7$ ở đâu đó không?
3. Với $f(x)=x^2$, đường cong là $x^2+\frac{x(1-x)}n$. Khi $n=10$, nó cách $f$ nhiều nhất là bao nhiêu? Phải tung bao nhiêu lần để số ấy nhỏ đi mười lần?

::: {.answers}
**Lời giải.** 1. Vẫn đúng đường thẳng ấy, với mọi $n$, vì kỳ vọng của tỉ lệ ngửa là $x$. 2. Không. Đường cong là một trung bình của các chiều cao, mà trung bình thì nằm giữa chiều cao nhỏ nhất và chiều cao lớn nhất. 3. Tích $x(1-x)$ lớn nhất là $\frac14$, nên chỗ lệch không quá $\frac1{40}$, đạt được tại $x=\frac12$. Tung một trăm lần thì số ấy nhỏ đi mười lần. Với đường trơn này, giá phải trả rẻ hơn ở mũi đất.
:::

## Ghi chú lịch sử

**Weierstrass và đồng xu.** Năm 1885 Karl Weierstrass công bố định lý nói rằng mọi đường liên tục trên một đoạn đều có những đa thức ở sát nó bao nhiêu tùy ý. Năm 1912 Sergei Bernstein đưa ra một chứng minh bằng xác suất, chỉ dài hai trang. Chứng minh ấy còn chỉ rõ các đa thức đó là gì. Đa thức nào cũng viết ra được ngay, chỉ cần biết một số chiều cao của đường ấy.

*Nguồn: Encyclopedia of Mathematics, "Weierstrass theorem" và "Bernstein polynomials"; T. Cui và F. Pillichshammer, "Bernstein approximation and beyond: proofs by means of elementary probability theory", arXiv 2307.11533.*

**Những đường cong ấy trong chữ in và xe hơi.** Suốt một thời gian dài người ta cho rằng đa thức Bernstein quá chậm nên không có ích. Khoảng năm 1960, hai kỹ sư của các hãng xe hơi Pháp dùng chúng để vẽ. Paul de Casteljau làm việc này ở Citroën từ năm 1959, còn Pierre Bézier công bố các đường cong của mình năm 1962 khi làm cho Renault. Họ không tung nhiều lần mà dùng ít cọc, ba hay bốn cọc cho mỗi mảnh, rồi nối nhiều mảnh lại với nhau. Ở đây, việc đường cong không đi qua các cọc giữa chẳng phải là khuyết điểm. Kéo một cây cọc thì đường cong nhẹ nhàng đi theo. Các chữ trên trang này có lẽ cũng được vẽ bằng những mảnh như thế.

*Nguồn: M. Kamermans, "A Primer on Bézier Curves", pomax.github.io/bezierinfo.*
