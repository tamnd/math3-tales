---
title: Đường chậm đến vô tận
form: 2
quote: "Nghe nói tôi đang đầy lên. Tôi thì chẳng thấy gì."
by: "Cái bát trên xe"
---

Nửa chén ở nhà 2 với một phần ba chén ở nhà 3 là năm phần sáu chén, thêm một phần năm ở nhà 5 nữa thì chén thứ nhất đã đầy. Oliver mừng lắm. Chiếc đèn đọc sách của cậu cần bốn chén dầu, và cứ đà này, cậu nói, trước bữa tối là đọc được rồi. Cậu ngồi lên xe, cạnh cái bát, tay cầm một chiếc thìa con.

Lệ rất đơn giản: nhà $p$ cho $\frac1p$ chén. Chén thứ hai đầy ở nhà 277. Đó là nhà thứ 59, và bữa tối đã xong. Sau đó dường như chẳng có gì xảy ra nữa. Chén thứ ba đầy ở nhà 5 195 977, và đến lúc ấy đã có 361 139 nhà góp dầu.

![Hình 1. Cái bát, và những nhà mà ở đó mỗi chén vừa đầy.](figs/01-vi.svg)

Chén thứ tư sẽ đầy ở quãng gần mốc $2\cdot10^{18}$. Nếu chiếc xe đi suốt ngày đêm, mỗi giây một mốc, thì sáu mươi ba tỉ năm nữa sẽ tới. Mặt trời khi ấy đã tắt từ lâu.

::: {.verse}
**Chén thứ tư**

| Oliver ngóng mức dầu:
| "Ba đầy rồi đấy, còn lâu gì nào?"
| Giọt rơi, cậu chép, cậu rao:
| "Sắp rồi!" Trăng lặn, trời sao tắt dần.
|
| Núi mòn thành cát đầy sân,
| Cát trôi thành biển, biển gần lại xa.
| Thìa trong tay vẫn chìa ra,
| Ngó vào trong bát: vẫn là chén ba.
:::

Có hai khả năng. Có thể một ngày kia chén thứ tư đầy, rồi chén thứ năm, thứ sáu, và cái bát phải có thành cao vô tận. Hoặc có một mức mà dầu không bao giờ dâng tới, dù xe có đi mãi. Làm sao biết được, khi ta không thể ngồi đợi?

## Góp nhỏ dần, hai kết cục

Phần góp cứ nhỏ dần, và người ta dễ nghĩ rằng thế là xong chuyện. Chưa xong đâu. Hãy nhìn sang hai cái bát khác trước đã.

Ở cái bát thứ nhất, không chỉ các nhà mà mọi mốc từ 2 trở đi đều góp: mốc $m$ cho $\frac1m$ chén. Ta gom các mốc thành từng khúc. Mốc 2 cho một nửa. Mốc 3 và mốc 4 cho $\frac13+\frac14$, nhiều hơn $\frac14+\frac14=\frac12$. Bốn mốc tiếp theo, từ 5 đến 8, mỗi mốc cho ít nhất $\frac18$, vậy cả khúc lại được ít nhất một nửa. Tám mốc sau đó, từ 9 đến 16, cũng thế. Mỗi khúc dài gấp đôi khúc trước, phần góp của mỗi mốc nhỏ đi chừng một nửa, nên khúc nào cũng mang đến ít nhất nửa chén. Mà số khúc là vô hạn. Bát này to đến đâu rồi cũng tràn.

![Hình 2. Phần góp của các mốc từ 2 đến 16. Mỗi khúc cùng màu góp ít nhất nửa chén.](figs/02-vi.svg)

Có thể nói cả tốc độ dâng lên. Nếu mốc 1 cũng góp trọn một chén của mình thì tổng đến mốc $x$ lớn hơn $\log x$. (Lý do là một diện tích dưới đường cong, để dành ở phần sau cái khung cuối truyện.)

Ở cái bát thứ hai, chỉ các mốc chính phương 4, 9, 16, ... góp dầu: $\frac14+\frac19+\frac1{16}+\dots$ Ở đây ta so $\frac1{m^2}$ với một số lớn hơn một chút:

$$\frac1{m^2}<\frac1{m(m-1)}=\frac1{m-1}-\frac1m.$$

Cộng các số này lại từ $m=2$. Ta được $1-\frac12$, rồi $\frac12-\frac13$, rồi $\frac13-\frac14$. Số nào vừa bị lấy đi thì ở bước sau được trả lại. Còn lại là 1 bớt đi một chút. Vậy bát này không bao giờ được nổi một chén, dù chẳng ai ngừng rót.

Thế là có hai loại bát, và chỉ thấy phần góp nhỏ dần thì chưa biết bát thuộc loại nào. Nhà thì ít hơn mốc, nhưng nhiều hơn mốc chính phương. Câu hỏi là các nhà nằm ở bên nào của ranh giới.

## Cái tủ nhiều ngăn

Các nhà thì liên quan gì đến tất cả các mốc? Muốn trả lời, ta cần một cái tủ. Với mỗi số $m$ chỉ có thừa số nguyên tố 2 và 3, ta cất số $\frac1m$ vào một ngăn tủ. Đi từ hàng này sang hàng khác thì lũy thừa của 2 thay đổi, đi từ cột này sang cột khác thì lũy thừa của 3 thay đổi.

![Hình 3. Góc của cái tủ dành cho 2 và 3. Mỗi ngăn chứa nghịch đảo của một số, và không số nào có hai ngăn.](figs/03-vi.svg)

Cả tủ chứa bao nhiêu? Vô số số cộng lại vẫn có thể chỉ được một tổng nhỏ. Cột đầu tiên là $1+\frac12+\frac14+\frac18+\dots$ Hãy lấy hai chiếc bánh. Ăn hết một chiếc, rồi nửa chiếc kia, rồi nửa phần còn lại, rồi lại nửa phần còn lại. Phần còn lại sẽ nhỏ hơn mọi mẩu vụn, nhưng ta không bao giờ ăn quá hai chiếc bánh. Vậy tổng là 2.

Hàng đầu tiên là $S=1+\frac13+\frac19+\dots$ Sau số 1, tổng ấy lại hiện ra lần nữa, chỉ nhỏ đi ba lần. Vậy $S=1+\frac S3$. Hai phần ba của $S$ bằng 1, nên $S=\frac32$.

Số trong mỗi ngăn bằng số ở đầu hàng nhân với số ở đầu cột. Vậy cả tủ chứa đúng bằng tích, $2\cdot\frac32=3$.

Thêm nhà 5 thì tủ có thêm chiều sâu, và số chứa được nhân với $1+\frac15+\frac1{25}+\dots=\frac54$. Với nhà $p$ nào ta cũng làm được như thế: $S=1+\frac Sp$. Vậy mỗi nhà nhân thêm vào

$$1+\frac1p+\frac1{p^2}+\dots=\frac p{p-1}.$$

Giờ hãy lấy mọi nhà đến mốc $x$. Những số nào có ngăn? Là các số mà mọi thừa số nguyên tố đều không quá $x$. Đặc biệt, mỗi số từ 1 đến $x$ đều có ngăn, vì thừa số của một số không thể lớn hơn chính số ấy. Và mỗi số chỉ có một ngăn, vì một số phân tích ra thừa số nguyên tố theo một cách duy nhất. Vậy tủ chứa đúng tổng các $\frac1m$ theo những số ấy, không quên số nào, cũng không tính số nào hai lần. Suy ra

$$\prod_{p\le x}\frac p{p-1}\ \ge\ \sum_{m\le x}\frac1m\ >\ \log x.$$

Với $x=10$, tích là $2\cdot\frac32\cdot\frac54\cdot\frac76=4{,}375$. Tổng đến $\frac1{10}$ chừng 2,93, còn $\log10$ chừng 2,30.

Leonhard Euler đã tìm ra lối đi này, từ các mốc sang các nhà. Điều ta biết về cái bát thứ nhất, bát của mọi mốc, giờ nói lên một điều về số nguyên tố.

## Từ tích sang tổng

Cái bát trên xe chứa một tổng, còn cái tủ chứa một tích. Logarit biến tích thành tổng. Với $x=10$, tích 4,375 thành tổng của bốn số:

$$\log2+\log\tfrac32+\log\tfrac54+\log\tfrac76\approx1{,}476.$$

Trong bát, ở mốc này, có $\frac12+\frac13+\frac15+\frac17\approx1{,}176$ chén. Hai tổng chênh nhau 0,3. Với $x$ nào cũng thế: nhà $p$ ứng với số $\log\frac p{p-1}$, chỉ nhỉnh hơn phần góp $\frac1p$ một chút.

$$\log\frac p{p-1}<\frac1{p-1}=\frac1p+\frac1{p(p-1)}.$$

(Bước đầu dùng điều này: $\log(1+t)$ nhỏ hơn $t$, với $t=\frac1{p-1}$. Lý do cũng nằm ở phần sau cái khung.) Còn những phần dôi $\frac1{p(p-1)}$ cộng lại được bao nhiêu? Ta đã gặp chúng ở trên, trong cái bát của các số chính phương. Lấy cả mọi mốc thì chúng cũng chưa tới 1. Vậy dầu trong bát kém logarit của tích chưa đầy một chén.

Giờ sang vế kia. Tích lớn hơn $\log x$. Vậy logarit của tích lớn hơn logarit của chính số $\log x$, viết là $\log\log x$. Với $x=10$, đó là $\log2{,}303\approx0{,}834$. Gộp lại:

$$\sum_{p\le x}\frac1p>\log\log x-1.$$

Câu trả lời đây rồi. $\log x$ lớn tùy ý, nên logarit của số ấy cũng vậy. Không có mức nào mà dầu không dâng tới. Chén thứ tư sẽ đầy, và chén thứ bốn mươi cũng sẽ đầy.

| Mốc $x$ | Trong bát | $\log\log x$ | Chênh lệch |
|---:|---:|---:|---:|
| 10 | 1,176 | 0,834 | 0,342 |
| 100 | 1,803 | 1,527 | 0,276 |
| 1 000 000 | 2,887 | 2,626 | 0,262 |

Logarit vốn đã chậm, Alice biết điều đó từ con đường: đi xa gấp mười thì logarit mới tăng 2,3. Logarit của logarit thì chậm đến nỗi người ta tưởng là đứng yên. Ở mốc có một trăm số 0, hàm số này mới bằng 5,44. Nhưng bảng cho thấy hàm số chậm chạp ấy không chỉ là một cận dưới. Dầu trong bát thật sự đi theo đường của hàm số ấy, với một chênh lệch ổn định dần ở gần 0,2615. (Điều cuối này do Franz Mertens chứng minh năm 1874. Ở đây ta tin lời ông.)

![Hình 4. Dầu trong bát ở các mốc 10, 100, 1000, ... Điểm đầu nằm cao hơn đường cong log log x cộng 0,2615 một chút, các điểm sau gần như nằm trên đó. Cận của chứng minh nằm thấp hơn nhiều.](figs/04-vi.svg)

## Cái bát biết gì về các nhà

Nếu chỉ có hữu hạn nhà thì dầu trong bát phải dừng ở một mức. Dầu không dừng. Vậy ta vừa tìm lại được định lý cũ của Euclid: số nguyên tố không bao giờ hết. Nhưng cái bát nói nhiều hơn thế. Các số chính phương cũng không bao giờ hết, mà bát của chúng không đầy nổi một chén. Vậy các nhà không hiếm bằng số chính phương, còn xa mới bằng.

Nhìn trên đường cũng thấy.

| Đến mốc | Số chính phương | Nhà |
|---:|---:|---:|
| 100 | 10 | 25 |
| 10 000 | 100 | 1229 |
| 1 000 000 | 1000 | 78 498 |

Đó mới là một triệu mốc đầu. Nhưng cái bát nói về cả con đường: về sau các nhà cũng không thể thưa như số chính phương rồi cứ thưa mãi như thế. Nếu vậy thì dầu trong bát phải dừng.

![Hình 5. Ba cái bát: mọi mốc, các nhà, các số chính phương. Thành bát vẽ nét đứt thì cao mãi.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ cái bát của mọi mốc đến cái bát của các nhà.](figs/06-vi.svg)

Bà Tullakarr cho Oliver hẳn một can đầy để cậu có đèn mà đọc. Đáp lại, cậu đọc cho bà nghe:

::: {.verse}
**Chậm như mật trong mơ**

| Nếu mốc nào cũng góp,
| Bát tràn, chẳng còn nghi.
| Chỉ số chính phương rót,
| Một chén có đầy chi!
|
| Lấy các nhà dựng tủ,
| Ngăn nào cũng có tên.
| Mỗi số đúng một chỗ,
| Không ai sót, ai chen.
|
| Vậy dầu phải dâng mãi,
| Chậm như mật trong mơ.
| Là log của log đấy,
| Bạn cứ ngồi mà chờ.
|
| Vạch nào khắc lên bát
| Rồi dầu cũng vượt qua.
| Nhưng ngồi chờ chén bốn
| Thì nguội hết ấm trà.
:::

Trong lúc cậu đọc, Alice nhìn ra hai bên đường. Nhà đầu tiên, nhà 2, nằm chắn ngay giữa lối đi, xe phải vòng qua. Các nhà khác đều mang số lẻ. Những nhà bên trái chia cho 4 dư 1: 5, 13, 17, 29. Những nhà bên phải chia cho 4 dư 3: 3, 7, 11, 19. Gộp cả hai bên thì không bao giờ hết nhà, và dầu trong bát không bao giờ dừng. Nhưng nhỡ một bên đến chỗ nào đó thì hết, chỉ còn bên kia đi tiếp thì sao?

## Bí mật toán học

> **Tổng theo mọi số:** $\displaystyle\sum_{m\le x}\frac1m>\log x$, nên không bị chặn trên.
>
> **Tích Euler:** $\displaystyle\prod_{p\le x}\Bigl(1-\frac1p\Bigr)^{-1}\ge\sum_{m\le x}\frac1m$, vì mỗi $m\le x$ là tích các số nguyên tố theo đúng một cách.
>
> **Tổng theo các số nguyên tố:** với $x\ge2$, $\ \displaystyle\sum_{p\le x}\frac1p>\log\log x-1$.
>
> Vậy $\displaystyle\sum_p\frac1p$ phân kỳ, còn $\displaystyle\sum_{m\ge2}\frac1{m^2}$ hội tụ và nhỏ hơn 1.

Cách đọc các ký hiệu: một tổng vô hạn hội tụ nếu ổn định dần tại một số, và phân kỳ nếu không như thế. Ở đây phân kỳ nghĩa là vượt qua mọi mức. Thừa số $(1-\frac1p)^{-1}$ chính là $\frac p{p-1}$. Không thể viết tích Euler này cho mọi số nguyên tố một lúc, vì hai vế đều vô hạn. Vì vậy ở cả hai vế ta dừng lại tại $x$.

Vì sao $\sum\frac1m$ lớn hơn $\log x$? Số $\log x$ là diện tích dưới đường cong $\frac1t$ từ $1$ đến $x$. Từ $m$ đến $m+1$, đường cong không bao giờ cao hơn $\frac1m$, nên một cột cao $\frac1m$, rộng 1 che kín phần diện tích ở khúc này. Các cột ứng với mọi $m\le x$ che kín cả diện tích. Cũng vì lý do ấy mà $\log(1+t)<t$: từ 1 đến $1+t$, đường cong thấp hơn 1, trừ ở điểm đầu tiên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\sum\frac1m$ phân kỳ | Khúc nào cũng mang đến nửa chén | Thấy góp ít vẫn có thể không có mức chặn |
| $\sum\frac1{m^2}$ hội tụ | Vừa lấy đi, bước sau đã trả lại | Thấy rót mãi vẫn có thể chưa đầy một chén |
| Tích Euler | Cái tủ có một ngăn cho mỗi số | Nối các số nguyên tố với mọi số |
| $\sum\frac1p>\log\log x-1$ | Chén thứ tư | Đo xem số nguyên tố đứng dày đến đâu |

## Thử nghĩ xem

1. Cái tủ sẽ ra sao nếu có một số phân tích được ra thừa số nguyên tố theo hai cách? Còn nếu có một số không phân tích được thì sao?
2. Oliver bảo: "Phần góp dần về 0, nên dầu phải dừng." Cái bát nào cho thấy cậu nhầm?
3. Nếu bỏ hết các nhà đến mốc 1000 thì dầu trong bát có còn dâng lên không giới hạn không?

::: {.answers}
**Lời giải.** 1. Có hai cách thì số ấy có hai ngăn. Khi đó tủ chứa nhiều hơn tổng theo các số, nhưng cận dưới vẫn đúng. Không có cách nào thì số ấy không có ngăn. Khi đó tủ có thể chứa quá ít, và chứng minh sụp đổ. 2. Bát của mọi mốc. Phần góp $\frac1m$ dần về 0, thế mà khúc nào cũng mang đến nửa chén. 3. Có. Các nhà đến mốc 1000 góp một lượng cố định, hơn hai chén một chút. Lấy một lượng cố định khỏi một thứ không bị chặn thì phần còn lại vẫn không bị chặn.
:::

## Ghi chú lịch sử

**Vô hạn này nhỏ hơn vô hạn kia.** Trong một bài viết năm 1737, Leonhard Euler viết tổng theo mọi số thành tích theo các số nguyên tố, và định lý cuối cùng của bài nói về chính cái bát của chúng ta. Tổng nghịch đảo của các số nguyên tố, theo ông, "lớn vô hạn nhưng nhỏ hơn tổng của chuỗi điều hòa vô hạn lần", và "như là logarit của tổng thứ hai". Chuỗi điều hòa là cái bát của mọi mốc. Euler làm việc với vô hạn bạo tay hơn ngày nay. Nhưng câu cuối của ông nói đúng điều mà bảng ở trên cho thấy, một logarit của logarit.

*Nguồn: L. Euler, "Variae observationes circa series infinitas" (E72), Định lý 19, bản dịch tiếng Anh trong Euler Archive.*

**Bao giờ chén thứ tư đầy?** Bách khoa toàn thư trực tuyến về dãy số nguyên (OEIS) có câu trả lời. Phải cần 43 922 730 588 128 390 nhà, và mục ấy ghi rằng Tomás Oliveira e Silva tìm ra con số này năm 2005. Chén thứ ba chỉ cần 361 139 nhà. Muốn đầy chén thứ năm thì phải đi đến một mốc có chừng năm mươi chữ số, và ngay ở đó cận trong chứng minh của ta cũng chỉ hứa chưa tới bốn chén.

*Nguồn: The Online Encyclopedia of Integer Sequences, dãy A046024.*
