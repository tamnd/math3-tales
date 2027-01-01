---
title: Cộng hai ngọn gió
form: 2
quote: "Tôi từng treo cái đèn, cái áo ướt, tảng thịt muối. Chưa bao giờ treo cả ba. Xin đừng thử."
by: "Cái móc trên tường bến cảng"
---

Cái móc trên tường bến cảng còn nhiều tuổi hơn ông trưởng bến cảng. Bên dưới có một tấm biển nhỏ ghi *3 kilôgam*. Ngày hội, hai con diều sẽ buộc vào đó: con đỏ đứng trong gió biển, con xanh đứng cao hơn, trong gió đồi.

Ngày thì đã in rồi, còn gió thì không ai đặt trước được. Nếu thị trấn được như ý thì hôm ấy đồi lặng gió, và con xanh chỉ treo ở đó thôi. Nhưng cái móc phải chuẩn bị cho mọi kiểu ngày tháng Năm.

Với 4 kilôgam thì cái móc thấy thế nào, chưa ai biết. Có thể thử, nhưng chỉ thử được một lần, mà cái móc như thế cũng chỉ có một.

Bác thợ diều đã cho từng con diều kéo cái cân của mình trong nhiều ngày, con đỏ trong gió biển, con xanh trong gió đồi. Bác làm tròn đến kilôgam.

| Sức kéo | 0 kg | 1 kg | 2 kg | 3 kg |
|---|---:|---:|---:|---:|
| **Diều đỏ** | 0,1 | 0,2 | 0,4 | 0,3 |
| **Diều xanh** | 0,5 | 0,3 | 0,2 | 0 |

Cậu Oliver tính nhanh lắm. Con đỏ thường kéo 2 kilôgam nhất, còn con xanh thường chẳng kéo chút nào. Vậy cả hai cộng lại thường kéo 2 kilôgam nhất, cậu bảo, và cái móc còn dư một kilôgam. Cộng hai ngọn gió có phải làm như thế không?

![Hình 1. Hai con diều, hai ngọn gió, một cái móc. Tấm biển ghi cái móc chịu được bao nhiêu.](figs/01-vi.svg)

## Đi dọc các đường chéo

Gọi sức kéo của con đỏ là $X$, của con xanh là $Y$. Như ở câu chuyện trước, hai ngọn gió không ảnh hưởng gì đến nhau, và đây là một tháng Năm không có dông. Vậy $X$ và $Y$ độc lập, mỗi ô trong bảng chung của chúng là một tích. Cái móc chỉ cảm thấy một con số, là **tổng** $S=X+Y$.

Khi nào cái móc cảm thấy đúng 3 kilôgam? Có ba cách: 3 và 0, hoặc 2 và 1, hoặc 1 và 2. Xác suất của chúng là $0{,}3\cdot0{,}5=0{,}15$, rồi $0{,}4\cdot0{,}3=0{,}12$, và $0{,}2\cdot0{,}2=0{,}04$. Hai cách khác nhau không thể xảy ra trong cùng một ngày, nên ta cộng lại: $0{,}31$.

![Hình 2. Các ô có cùng tổng nằm trên một đường chéo. Đường được đánh dấu ứng với 3 kilôgam.](figs/02-vi.svg)

Trong bảng, ba ô ấy nằm trên một đường nghiêng. Mỗi giá trị của tổng có một đường nghiêng của riêng mình, và ta đi dọc đường ấy mà cộng.

| Tổng | Đỏ và xanh | Xác suất |
|---:|---|---:|
| 0 | 0 và 0 | 0,05 |
| 1 | 1 và 0, 0 và 1 | 0,10 + 0,03 = 0,13 |
| 2 | 2 và 0, 1 và 1, 0 và 2 | 0,20 + 0,06 + 0,02 = 0,28 |
| 3 | 3 và 0, 2 và 1, 1 và 2 | 0,15 + 0,12 + 0,04 = 0,31 |
| 4 | 3 và 1, 2 và 2 | 0,09 + 0,08 = 0,17 |
| 5 | 3 và 2 | 0,06 |

Tổng dễ gặp nhất là 3. Ô của Oliver, 2 và 0, đúng là ô lớn nhất trong cả bảng với $0{,}20$. Nhưng cặp nào có tổng 3 thì cái móc cũng cảm thấy như nhau, và cả đường chéo của số 3 cộng lại thì nhiều hơn.

Cái móc bị kéo quá sức khi tổng là 4 hoặc 5. Xác suất là $0{,}17+0{,}06=0{,}23$, tức là gần một phần tư số ngày tháng Năm. Trung bình không nói gì về mối nguy này. Trung bình là $1{,}9+0{,}7=2{,}6$ kilôgam, và với số ấy thì cái móc hài lòng.

## Hai băng giấy

Bác thợ diều không muốn mỗi cặp diều lại kẻ một cái bảng. Vì vậy bác viết phân phối của con đỏ lên một băng giấy, phân phối của con xanh lên một băng khác, nhưng viết ngược. Rồi bác đặt băng thứ hai dưới băng thứ nhất, sao cho trượt được.

![Hình 3. Băng của con xanh viết ngược. Đặt ở chỗ này thì cặp nào đứng thẳng hàng cũng có tổng là 3.](figs/03-vi.svg)

Khi số 0 của băng xanh nằm dưới số 3 của băng đỏ thì số 1 nằm dưới số 2, và số 2 nằm dưới số 1. Cặp nào đứng thẳng hàng cũng có tổng là 3. Nhân hai xác suất đứng thẳng hàng rồi cộng tất cả lại. Muốn có tổng 4, đẩy băng dưới sang phải một bước. Muốn có tổng 2, đẩy sang trái một bước.

Viết $p(j)$ cho xác suất con đỏ kéo $j$, và $q(j)$ cho xác suất con xanh kéo $j$. Khi ấy với mỗi $k$

$$P(S=k)=\sum_jp(j)\,q(k-j).$$

Con đỏ góp $j$, con xanh phải góp phần còn thiếu là $k-j$. Nếu con xanh không kéo nổi chừng ấy, hoặc nếu $k-j$ âm, tức là con xanh phải đẩy chứ không kéo, thì xác suất là 0. Cách làm ra một phân phối từ hai phân phối như thế gọi là **tích chập** của $p$ và $q$. Ta viết $p*q$ và đọc là "p sao q".

::: {.verse}
**Cái móc**

| Diều xanh một, đỏ kéo hai,
| Móc mang tất cả trên vai một lần.
| Cặp nào đủ số ba cân
| Thì hai xác suất đem nhân với nhau.
| Bao nhiêu tích, cộng cho mau,
| Ra ngay xác suất móc đau ba cân.
:::

## Phẳng cộng phẳng thành mái nhà

Còn có hai con diều rất bé do trẻ con làm. Sức kéo của mỗi con có phân phối đều từ 0 đến 1 kilôgam. Vậy hàm mật độ của mỗi con bằng 1 trên cả đoạn từ 0 đến 1, tức là phẳng. Cả hai treo chung một cái móc, trong hai ngọn gió riêng. "Phẳng cộng phẳng là phẳng," Oliver nói. "Tổng nằm đâu đó từ 0 đến 2, độ dày là một nửa." Nếu thế thì xác suất để cả hai cùng kéo nhiều nhất nửa kilôgam phải là $\frac12\cdot\frac12=\frac14$.

Hãy vẽ cặp số thành một điểm $(x;\ y)$. Vì độc lập nên độ dày là $1\cdot1=1$ trên cả hình vuông, như trên bãi cỏ ở câu chuyện đầu. Tổng nhiều nhất là $\frac12$ ở đâu? Ở góc, phía dưới đường nối $(0;\ \frac12)$ với $(\frac12;\ 0)$. Đó là một tam giác nhỏ có diện tích $\frac12\cdot\frac12\cdot\frac12=\frac18$. Số của Oliver lớn gấp đôi.

![Hình 4. Bên trái, hai sức kéo là một điểm trong hình vuông. Các đường nghiêng dài ở giữa và ngắn ở hai góc, nên hàm mật độ của tổng là một mái nhà.](figs/04-vi.svg)

Muốn tổng gần 0 thì cần hai số nhỏ. Còn tổng gần 1 thì có nhiều cách tạo ra, từ $0{,}1$ và $0{,}9$ cũng được, từ $0{,}5$ và $0{,}5$ cũng được. Nhìn các đường nghiêng $x+y=s$ thì thấy, đó lại là các đường chéo. Bây giờ mỗi số $s$ có một đường, nên trên từng đường ta phải cộng bằng tích phân:

$$g(s)=\int f_X(x)\,f_Y(s-x)\,dx.$$

Đây là tích chập của hai hàm mật độ, và hình ảnh của nó vẫn là một băng giấy trượt. Trong trường hợp này hai thừa số chỉ bằng 1 hoặc 0, nên tích phân chính là độ dài của đoạn mà $x$ được phép nằm. Lấy tổng $0{,}6$. Con thứ nhất kéo bao nhiêu cũng được, từ 0 đến $0{,}6$, con thứ hai góp phần còn lại. Đoạn này dài $0{,}6$, nên $g(0{,}6)=0{,}6$. Bây giờ lấy tổng $1{,}4$. Con thứ hai kéo nhiều nhất là 1, nên con thứ nhất phải kéo ít nhất $0{,}4$. Con thứ nhất được kéo từ $0{,}4$ đến 1, và đoạn này cũng dài $0{,}6$.

Nói chung, với tổng $s$ không quá 1 thì độ dài là $s$. Sau đó đoạn chạy từ $s-1$ đến 1, dài $2-s$. Vậy hàm mật độ đi lên từ 0 đến 1 rồi đi xuống. Đồ thị là một **mái nhà**.

## Vẫn hai con diều ấy, trong gió khác

Bây giờ treo hai con diều bé trong cùng một ngọn gió, gần nhau đến mức lúc nào cũng kéo như nhau, $Y=X$. Khi ấy $S=2X$, và tổng này đúng là phẳng từ 0 đến 2. Ở đây số $\frac14$ của Oliver đúng.

Hoặc cho con này mạnh đúng lúc con kia yếu, $Y=1-X$. Mỗi con vẫn phẳng từ 0 đến 1, còn tổng thì lúc nào cũng đúng bằng 1. Cái móc có một ngày buồn tẻ.

![Hình 5. Ba cách treo cùng hai con diều ấy. Xét riêng từng con thì cách nào cũng cùng một phân phối, còn tổng thì có ba phân phối khác nhau.](figs/05-vi.svg)

Vậy chuyện của tổng cũng giống chuyện của các ô. Hai phân phối ở mép là chưa đủ, và chỉ được trượt băng giấy khi hai con số độc lập. Trung bình thì không cần điều đó. Cả ba trường hợp đều cho $\frac12+\frac12=1$, như với tiền xu trả cho độ cao và sức kéo.

## Gió giật từ hai phía

Còn có gió giật, từng cơn ngắn làm cái móc kêu leng keng. Trung bình mỗi giờ có 2 cơn từ biển và 3 cơn từ đồi. Trong một giây bất kỳ thì gió giật là chuyện hiếm, và cơn này không kéo theo cũng không cản cơn kia, nên ở Chương 5 chúng có phân phối Poisson: xác suất để có đúng $j$ cơn từ biển là $e^{-2}\,\frac{2^j}{j!}$. Cái móc kêu mà không biết gió đến từ phía nào. Xác suất để trong một giờ có đúng hai tiếng kêu là bao nhiêu?

Ta trượt băng giấy. Từ biển có 0, 1 hoặc 2 cơn, phần còn lại từ đồi:

$$\begin{aligned}&e^{-2}e^{-3}\Bigl(\tfrac{3^2}{2}+2\cdot3+\tfrac{2^2}{2}\Bigr)\\&\qquad=\tfrac{e^{-5}}{2}\,(9+12+4)=\tfrac{e^{-5}}{2}\cdot25.\end{aligned}$$

Mà $25$ là $(2+3)^2$, và $9+12+4$ là bình phương ấy nhân ra. Vậy xác suất có hai cơn là $e^{-5}\,\frac{5^2}{2!}$. Với ba cơn thì có bốn tích, và đó là bốn phần của $(2+3)^3$ nhân với cùng một thừa số. Với $k$ cơn, làm như vậy ta được $e^{-5}\,\frac{5^k}{k!}$, nhờ công thức nhị thức. Thế là tiếng leng keng của cái móc có phân phối Poisson với trung bình 5, y như khi chỉ có một ngọn gió.

Phần lớn các phân phối cộng vào thì ra khỏi họ của mình. Đây là ba loại vẫn ở lại. Ở dòng nào hai phần cũng phải độc lập.

| Phần thứ nhất | Phần thứ hai | Tổng |
|---|---|---|
| nhị thức, $n$ phép thử | nhị thức, $m$ phép thử, cùng xác suất | nhị thức, $n+m$ phép thử |
| Poisson, trung bình $\lambda$ | Poisson, trung bình $\mu$ | Poisson, trung bình $\lambda+\mu$ |
| phân phối chuẩn, phương sai $a$ | phân phối chuẩn, phương sai $b$ | phân phối chuẩn, phương sai $a+b$ |

Dòng đầu không cần tính: ta làm $n$ phép thử, rồi làm thêm $m$ phép thử nữa. Dòng thứ ba thì tạm tin cho đến câu chuyện cuối của chương. Còn phân phối đều thì không ở lại, như ta vừa thấy.

## Con đường đã đi

![Hình 6. Từ hai con diều đến một cái móc.](figs/06-vi.svg)

Bác thợ diều mua một cái móc chịu được 5 kilôgam. Cái cũ vẫn ở trên tường bên cạnh và được giao cho một chiếc đèn.

Hai con diều bé đã treo ba lần: trong cùng một ngọn gió, trong hai ngọn gió ngược nhau, và trong hai ngọn gió riêng. Lần nào trung bình của tổng cũng là 1, vậy mà có ngày cái móc rung bần bật, có ngày lại buồn tẻ. Phải có một con số cho chuyện này, Alice nghĩ, con số cho biết hai thứ cùng lên cùng xuống đến mức nào. Đó là số nào?

## Bí mật toán học

> **Tích chập:** nếu $X$ và $Y$ rời rạc, độc lập và nhận các số nguyên với xác suất $p(k)$ và $q(k)$ thì
>
> $$P(X+Y=k)=\sum_jp(j)\,q(k-j).$$
>
> Nếu chúng liên tục, độc lập và có hàm mật độ $f_X$, $f_Y$ thì $X+Y$ có hàm mật độ
>
> $$g(s)=\int f_X(x)\,f_Y(s-x)\,dx.$$
>
> **Các họ phân phối:** với $X$ và $Y$ độc lập,
>
> - nhị thức $(n;\ p)$ và nhị thức $(m;\ p)$ cho nhị thức $(n+m;\ p)$,
> - Poisson $\lambda$ và Poisson $\mu$ cho Poisson $\lambda+\mu$,
> - phân phối chuẩn $(\mu_1;\ \sigma_1^2)$ và phân phối chuẩn $(\mu_2;\ \sigma_2^2)$ cho phân phối chuẩn $(\mu_1+\mu_2;\ \sigma_1^2+\sigma_2^2)$.

Tổng chạy trên mọi số nguyên $j$, tích phân chạy trên cả đường thẳng. Chữ $p$ trong dòng về phân phối nhị thức là xác suất thành công của một phép thử, chứ không phải phân phối của con diều nào. Công thức thứ hai đến từ một cái bảng có các ô nhỏ dần, nhỏ dần, nên các đường chéo nằm ngày càng sát nhau. Muốn chứng minh thì phải đổi thứ tự hai tích phân, việc ấy thuộc về tập giải tích nhiều biến (N2).

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng | Cái móc chỉ cảm thấy các đường chéo | Từ bảng tìm phân phối của $X+Y$ |
| Tích chập | Hai băng giấy, một băng viết ngược | Cộng mà không phải kẻ bảng |
| Mái nhà | Hai sức kéo phẳng | Nhớ rằng ở giữa có nhiều cách hơn |
| Cùng một ngọn gió | $Y=X$, một số nhân đôi | Thấy rằng chỉ hai phân phối riêng là chưa đủ |
| Poisson cộng Poisson | Cái móc kêu leng keng | Nhập hai dòng những điều hiếm |

## Thử nghĩ xem

1. Giả sử diều đỏ và diều xanh treo trong cùng một ngọn gió, và con xanh kéo mạnh nhất vào những ngày gió mạnh nhất. Cứ mười ngày thì trong năm ngày yếu nhất con xanh kéo 0, ba ngày tiếp theo kéo 1, hai ngày mạnh nhất kéo 2. Con đỏ kéo 0 trong ngày yếu nhất, 1 trong hai ngày tiếp theo, 2 trong bốn ngày tiếp nữa và 3 trong ba ngày cuối. Bây giờ xác suất để tổng lớn hơn 3 là bao nhiêu?
2. Gieo hai con xúc xắc và vẽ phân phối của tổng. Phân phối này liên quan gì đến mái nhà?
3. Hai ngọn đèn cháy nối tiếp nhau. Thời gian cháy của mỗi ngọn có hàm mật độ $\lambda e^{-\lambda x}$, và chúng độc lập. Hàm mật độ của tổng thời gian là gì?

::: {.answers}
**Lời giải.** 1. Ngày mạnh thứ ba có tổng $3+1=4$, hai ngày mạnh nhất có tổng $3+2=5$. Mọi ngày khác có tổng nhiều nhất $2+1=3$. Vậy xác suất là $0{,}3$, còn trước đó là $0{,}23$. 2. Xác suất của 2, 3, ..., 12 là $\frac1{36},\frac2{36}$, lên đến $\frac6{36}$ ở số 7, rồi xuống lại $\frac1{36}$. Đó là một mái nhà có bậc. 3. Với $s\ge0$, ta cộng $\lambda e^{-\lambda x}\cdot\lambda e^{-\lambda(s-x)}$ theo $x$ từ 0 đến $s$. Trong tích ấy $x$ mất đi, còn lại $\lambda^2e^{-\lambda s}$, và đoạn dài $s$. Vậy được $\lambda^2s\,e^{-\lambda s}$, thời gian đợi người khách thứ hai ở Chương 6.
:::

## Ghi chú lịch sử

**Sáu lần ngắm một ngôi sao.** Năm 1755, nhiều người tiếng tăm vẫn tin rằng một lần quan sát cẩn thận cũng tốt bằng trung bình của nhiều lần. Thomas Simpson, một thầy dạy toán, viết bài phản đối. Ông giả thiết mỗi quan sát có thể sai từ $-5$ đến $5$ giây, với xác suất theo tỉ lệ $1:2:3:4:5:6:5:4:3:2:1$. Đó chính là phân phối của tổng hai con xúc xắc, một mái nhà có bậc. Rồi ông cộng sáu sai số như thế. Với một quan sát, tỉ số giữa sai nhiều nhất một giây và sai hơn một giây là 16 trên 20. Với trung bình của sáu quan sát, ông tìm được 788 814 800 trên 299 576 368. Vậy xác suất tăng từ khoảng 0,44 lên khoảng 0,72.

*Nguồn: T. Simpson, bài có nhan đề mở đầu bằng "An Attempt to shew the Advantage arising by Taking the Mean", Miscellaneous Tracts, 1757, trang 64 đến 75, in lần đầu trong Philosophical Transactions 49, 1755.*
