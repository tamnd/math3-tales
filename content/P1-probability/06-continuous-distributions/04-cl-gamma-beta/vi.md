---
title: Đến người khách thứ năm
form: 2
quote: "Bốn vị đầu, xin kính chào. Vị thứ năm tới thì có nước sôi."
by: "Tấm biển cạnh chiếc ấm lớn"
---

Chiếc ấm lớn của quán trà có quy tắc riêng: sáng nào người khách thứ năm ngồi xuống thì ấm mới được đặt lên bếp. Alice, Oliver và giáo sư Abel không được tính là khách, vì mấy hôm nay họ trả tiền trà bằng cách rửa bát. Thế là họ đứng cạnh cái bếp nguội, nhìn năm chiếc ghế trống.

Buổi sáng, trung bình mỗi giờ có mười người khách, tức là sáu phút một người. Oliver bấm đốt ngón tay. Năm lần sáu là ba mươi, vậy ba mươi phút thì người thứ năm đến, và tám giờ hai mươi lăm là có thể cho củi vào bếp.

![Hình 1. Năm chiếc ghế cho năm người khách, và chiếc ấm đợi người cuối cùng.](figs/01-vi.svg)

## Đếm khách, đừng đếm phút

Ta giả định những gì? Khách đến từng người một, tình cờ, người này không biết người kia, và không phút nào được chuộng hơn phút nào. Vậy thời gian đợi người đầu tiên có phân phối của ngọn đèn, với tốc độ $\frac16$ mỗi phút: xác suất để sau $t$ phút vẫn chưa có ai là $e^{-t/6}$. Từ mỗi người đến người kế tiếp cũng là một lần đợi cùng kiểu ấy, và các lần đợi độc lập với nhau.

Người thứ năm thì khó hơn, vì phải theo dõi năm lần đợi cùng lúc. Nhưng có một mẹo. Đừng nhìn cửa, hãy đếm ghế. Người thứ năm đến sau tám rưỡi, nghĩa là lúc tám rưỡi mới có không quá bốn ghế có người. Quán mở cửa lúc tám giờ, vậy là sau 30 phút. Trong quãng ấy trung bình có 5 người đến, và đếm những lượt đến tình cờ thì đã có phân phối Poisson của Chương 5:

$$\mathbb P(k\text{ người})=e^{-5}\,\frac{5^k}{k!}.$$

Ở đây $k!$ là tích $1\cdot2\cdots k$, còn $0!=1$.

| Số khách sau 30 phút | 0 | 1 | 2 | 3 | 4 | tất cả |
|---|---:|---:|---:|---:|---:|---:|
| Xác suất | 0,007 | 0,034 | 0,084 | 0,140 | 0,175 | 0,440 |

Vậy trong 1000 buổi sáng, có 440 buổi sau nửa tiếng ấm vẫn nguội, còn 560 buổi kia ấm đã ở trên bếp. Với những thời điểm khác, ta thay số 5 bằng $\frac t6$ rồi lại cộng năm số.

| Số phút | 0 | 12 | 24 | 30 | 42 | 48 | 60 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số buổi sáng ấm còn nguội, trong 1000 | 1000 | 947 | 629 | 440 | 173 | 100 | 29 |

Tổng của $r$ thời gian đợi độc lập, cùng có phân phối mũ với tốc độ $\lambda$, được đặt một cái tên riêng là **phân phối gamma**, viết là $\mathrm{Gamma}(r;\ \lambda)$. Lần đợi $T_5$ của ta là $\mathrm{Gamma}(5;\ \frac16)$. Khi $r=1$ thì đó là ngọn đèn.

::: {.verse}
**Năm chiếc ghế**

| Ghế đầu ngồi đợi một người,
| Ghế sau cũng đợi, chẳng cười chẳng than.
| Năm lần đợi nối thành hàng,
| Lần lâu, lần chóng, chẳng bằng được nhau.
| Chờ người đến trước, đến sau,
| Đủ năm ghế ấm, lửa mau đỏ hồng.
:::

## Đường cong có bụng

Quanh thời điểm $t$, xác suất dày bao nhiêu? Người thứ năm đến trong một lát thời gian mỏng ngay sau $t$ khi có đủ hai điều: trước $t$ đã có đúng bốn người, và có một người đến trong lát ấy. Điều thứ nhất có xác suất $e^{-t/6}\,\frac{(t/6)^4}{4!}$. Điều thứ hai có mật độ $\frac16$ cho mỗi phút, bất kể trước đó ra sao. Vậy mật độ của $T_5$ là

$$\frac16\cdot\frac{(t/6)^4}{4!}\,e^{-t/6}.$$

Với ngọn đèn, mật độ lớn nhất ở lúc đầu. Ở đây lúc đầu mật độ bằng 0, vì chưa có bốn người trước thì chẳng ai làm người thứ năm được. Sau đó lũy thừa $t^4$ đẩy đường cong lên, rồi về sau $e^{-t/6}$ kéo xuống mạnh hơn. Ở giữa, đường cong phình ra một cái bụng.

Chỗ cao nhất nằm ở đâu? Trong một phút ngắn ngủi, $t^4$ tăng thêm chừng $\frac4t$ của chính nó, còn $e^{-t/6}$ mất đi chừng $\frac16$ của chính nó. Lúc $t=12$, phần tăng là $\frac4{12}$, lớn hơn $\frac16$, nên đường cong đi lên. Lúc $t=48$, phần tăng chỉ còn $\frac4{48}$, nên đường cong đi xuống. Tăng và giảm bằng nhau khi $t$ bằng bốn lần sáu. Vậy chỗ cao nhất ở phút 24, không phải phút 30.

![Hình 2. Thời gian đợi người thứ nhất, thứ hai, thứ năm và thứ mười. Đường đầu tiên là ngọn đèn, chỗ bắt đầu của đường này cao vượt khỏi hình. Các đường khác đi lên từ 0 và có bụng.](figs/02-vi.svg)

Càng đợi nhiều người, cái bụng càng cân hai bên và càng giống ngọn đồi của những tách trà. Vì sao thì Chương 11 sẽ nói.

## Năm lần đợi nối nhau

Ba mươi phút của Oliver là kỳ vọng, và nếu hiểu là kỳ vọng thì cậu đúng: năm lần đợi, mỗi lần trung bình sáu phút, cộng lại là 30. Nhưng thường thì người thứ năm đến lệch con số ấy bao nhiêu? Một lần đợi có độ lệch chuẩn 6, bằng đúng kỳ vọng của nó. Năm lần thì có phải là 30 không?

Ít hơn thế. Với các lần đợi độc lập, cái cộng lại với nhau là phương sai, không phải độ lệch chuẩn. Một lần đợi có phương sai $6^2=36$, năm lần có $5\cdot36=180$, lấy căn được chừng $13{,}4$ phút. Lần đợi lâu và lần đợi chóng bù cho nhau một phần. Nói chung, kỳ vọng là $\frac r\lambda$ và phương sai là $\frac r{\lambda^2}$.

Lần đợi này có quên như ngọn đèn không? Nó gồm năm phần, phần nào cũng quên. Giả sử ta nghe nói sau 30 phút ấm vẫn nguội. Xác suất để ấm được đặt lên bếp trong 12 phút tới là bao nhiêu? Theo bảng, trong 440 buổi sáng như thế, sau 42 phút còn 173 buổi ấm vẫn nguội, vậy là 267 trên 440, chừng $0{,}61$. Còn trong 12 phút đầu của buổi sáng, xác suất chỉ là $0{,}05$.

Vậy lần đợi này có nhớ. Trí nhớ không nằm ở cánh cửa, cửa chẳng biết gì cả. Trí nhớ nằm ở những chiếc ghế. Sau 30 phút, có lẽ đã có vài ghế có người. Nếu ta ngó vào phòng và thấy bốn người khách thì quá khứ không còn quan trọng nữa, chỉ còn một lần đợi cuối cùng, và lần đợi ấy hay quên. Nó kết thúc trong vòng 12 phút với xác suất $1-e^{-2}\approx0{,}86$.

![Hình 3. Cũng mười hai phút ấy, lúc mới mở cửa và sau nửa tiếng. Phần tô màu là xác suất người thứ năm đến trong quãng đó.](figs/03-vi.svg)

## Chín người khách trong một ngày

Mỗi năm có một hôm cả thị trấn sang chợ bên kia sông, và quán trà chỉ mở từ tám giờ sáng đến bốn giờ chiều, giữa ngày là mười hai giờ trưa. Hôm ấy năm nay có chín người khách. Giả sử ai cũng có thể đến vào bất cứ lúc nào trong ngày, lúc nào cũng như lúc nào, và không biết gì về những người kia. Người thứ năm trong chín người đến khi nào?

Người thứ năm đứng giữa, trước có bốn, sau có bốn, nên ta dễ nói ngay là đến lúc mười hai giờ trưa. Nhưng hãy đếm như lần trước. Lúc mười giờ người ấy đã có mặt nếu ít nhất năm trong chín người đến trong một phần tư đầu của ngày, và đó là một tổng các xác suất nhị thức ở Chương 5.

| Giờ | 8 đến 9 | 9 đến 10 | 10 đến 11 | 11 đến 12 | 12 đến 13 | 13 đến 14 | 14 đến 15 | 15 đến 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Người thứ năm đến, trong 1000 ngày | 2 | 46 | 168 | 283 | 283 | 168 | 46 | 2 |

Xác suất để người ấy đến trước mười hai giờ trưa là $\frac12$, vì hai nửa ngày đối xứng nhau qua giữa trưa. Bốn người mỗi bên giữ người ấy ở gần giữa ngày, nhưng giữ không chặt lắm: trong 100 ngày có chừng 43 ngày người ấy cách giữa trưa hơn một tiếng.

Bây giờ hãy đo ngày từ 0 đến 1, giữa trưa là $\frac12$. Mật độ tại điểm $x$ tìm được như lúc nãy. Phải có một người đến trong lát mỏng ở $x$, bốn trong số những người còn lại đến trước và bốn đến sau. Có 9 cách chọn người cho lát ấy. Rồi ta chọn bốn người đến sớm trong 8 người còn lại, và số cách chọn 4 trong 8 là $\binom84=70$. Tất cả là $9\cdot70=630$, và mật độ là

$$630\,x^4(1-x)^4.$$

Đó là **phân phối beta** $\mathrm{Beta}(5;\ 5)$. Hai con số bên trong lớn hơn hai số mũ một đơn vị. Nói chung, trong $n$ người khách như thế, người thứ $k$ có $k-1$ người đến trước và $n-k$ người đến sau, và vị trí trong ngày có phân phối $\mathrm{Beta}(k;\ n+1-k)$.

![Hình 4. Chín người khách trong ngày từ 8 giờ đến 16 giờ, và ba đường cong cho người đầu tiên, người thứ năm và người cuối cùng.](figs/04-vi.svg)

Chín người khách cắt ngày thành mười khúc, và tính trung bình thì mười khúc dài bằng nhau. Muốn thấy vì sao, hãy uốn ngày thành một cái vòng, khâu cuối ngày vào đầu ngày. Đường khâu là điểm thứ mười bên cạnh chín điểm kia, và trong mười điểm chẳng điểm nào khác điểm nào. Vậy trung bình người thứ năm đến lúc đã qua $\frac5{10}$ ngày, người đầu tiên lúc đã qua $\frac1{10}$ ngày, tức 48 phút sau tám giờ. Kỳ vọng của $\mathrm{Beta}(a;\ b)$ là $\frac a{a+b}$.

## Đường cong cho một tỉ lệ

Những đường cong này còn một công dụng nữa. Tỉ lệ khách đến trước mười hai giờ trưa là bao nhiêu? Đó là một số từ 0 đến 1, và mỗi ngày một khác. Ngọn đồi của những tách trà không hợp lắm, vì đồi còn kéo dài xuống dưới 0 và lên trên 1. Các đường cong beta nằm gọn trong đoạn ấy, và hai con số uốn chúng thành nhiều dáng.

| Beta | Dáng | Các ngày sẽ ra sao |
|---|---|---|
| (1; 1) | phẳng | tỉ lệ nào cũng như tỉ lệ nào |
| (5; 5) | bướu | phần lớn các ngày có chừng một nửa số khách |
| (2; 1) | dốc | tỉ lệ lớn hay gặp hơn |
| (½; ½) | lòng bát | phần lớn các ngày hoặc gần như tất cả, hoặc gần như không ai |

![Hình 5. Bốn đường cong beta trên đoạn từ 0 đến 1, đường nào cũng có diện tích bằng 1. Phần sẫm của con dốc là các tỉ lệ lớn hơn một nửa.](figs/05-vi.svg)

Giả sử bà chủ quán thấy tỉ lệ của quán mình theo phân phối $\mathrm{Beta}(2;\ 1)$, với mật độ $2x$. Có bao nhiêu ngày mà hơn một nửa số khách đến trước mười hai giờ trưa? Các tỉ lệ dưới $\frac12$ ứng với một tam giác đáy $\frac12$, cao $1$, và diện tích của tam giác là $\frac14$. Vậy cứ bốn ngày thì ba ngày như thế. Tỉ lệ trung bình là $\frac2{2+1}$, tức hai phần ba.

Đường lòng bát có số mũ là $-\frac12$, và thừa số đứng trước cần đến những con số nằm giữa các giai thừa. Chúng lấy từ hàm gamma $\Gamma$ trong khung ở dưới. Nhờ hàm này, phân phối gamma cũng có nghĩa khi $r=\frac12$, và chuyện sau sẽ cần đến.

## Con đường đã đi

![Hình 6. Từ năm chiếc ghế trống đến một đường cong cho tỉ lệ.](figs/06-vi.svg)

::: {.verse}
**Cánh cửa và những chiếc ghế**

| Cửa quên người vừa bước,
| Ghế nhớ được mấy người.
| Tên khách, ghế chẳng hỏi,
| Đủ năm, ấm reo cười.
|
| Chín khách ngày phiên chợ,
| Người thứ năm ở giữa.
| Phía trước có bốn người,
| Phía sau còn bốn nữa.
:::

Sáng nay mất 34 phút. Người khách thứ năm treo áo khoác, ngồi xuống, và chiếc ấm lớn được đặt lên bếp. Rồi ông rút trong túi ra một cuốn sổ. Ông bảo ông ở Sở Cân Đo đến, vì nghe nói có một quán rót trà bằng mắt.

Sẽ có tiền phạt. Tiền phạt không tăng theo sai số mà tăng theo bình phương của sai số. Ngọn đồi sai số thì bà chủ quán biết rõ. Nhưng nếu đem bình phương lên, ngọn đồi sẽ thành cái gì?

## Bí mật toán học

> **Phân phối gamma:** với $r>0$ và tốc độ $\lambda>0$, phân phối $\mathrm{Gamma}(r;\ \lambda)$ có mật độ $\frac{\lambda^r}{\Gamma(r)}\,t^{r-1}e^{-\lambda t}$ khi $t>0$. Kỳ vọng là $\frac r\lambda$ và phương sai là $\frac r{\lambda^2}$. Khi $r$ là số nguyên, đó là phân phối của tổng $r$ thời gian đợi độc lập, cùng phân phối $\mathrm{Exp}(\lambda)$.
>
> **Phân phối beta:** với $a,b>0$, phân phối $\mathrm{Beta}(a;\ b)$ có mật độ $\frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\,x^{a-1}(1-x)^{b-1}$ khi $0 < x < 1$. Kỳ vọng là $\frac a{a+b}$.
>
> **Thứ tự của khách:** trong $n$ số độc lập, phân phối đều từ 0 đến 1, số nhỏ thứ $k$ có phân phối $\mathrm{Beta}(k;\ n+1-k)$.
>
> **Hàm gamma:** $\Gamma(r)=\int_0^\infty x^{r-1}e^{-x}\,dx$, và $\Gamma(r)=(r-1)!$ với mọi số nguyên $r\ge1$.

Dấu $\int_0^\infty$ chỉ diện tích dưới đường cong, từ 0 kéo dài mãi. Thừa số đứng trước mỗi mật độ là để diện tích bằng 1. Với người thứ năm trong chín người, ta đã tìm ra nó bằng cách đếm, $630=\frac{9!}{4!\,4!}$. Nhờ vậy ta được tặng một tích phân: diện tích dưới $x^4(1-x)^4$ từ 0 đến 1 là $\frac1{630}$. Cũng như với ngọn đèn, có sách viết $\frac1\lambda$ vào chỗ của tốc độ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối gamma | Năm chiếc ghế, hết ghế này đến ghế kia | Thời gian đợi sự kiện thứ $r$ |
| Đếm thay vì đợi | Nhiều nhất bốn ghế đã có người | Biến một lần đợi thành một tổng Poisson |
| Cái bụng | Lúc mới mở cửa chẳng ai là người thứ năm | Nhận ra đường cong từ chỗ bắt đầu và chỗ cao nhất |
| Phương sai cộng lại | Năm lần đợi bù cho nhau một phần | Độ lệch chuẩn của tổng là $\sqrt5\cdot6$, không phải $5\cdot6$ |
| Ghế biết nhớ | Bốn người khách trong phòng | Thấy một lần đợi nhớ điều gì |
| Phân phối beta | Chín người khách, người thứ năm có bốn người mỗi bên | Vị trí theo thứ tự, và tỉ lệ |

## Thử nghĩ xem

1. Sau 6 phút, xác suất để có ít hơn hai người khách đến là bao nhiêu?
2. Bà chủ quán còn một chiếc ấm nữa, dành cho người khách thứ mười. Trung bình bà phải đợi bao lâu, và độ lệch chuẩn là bao nhiêu?
3. Trong ngày phiên chợ, xác suất để người đầu tiên trong chín người đến trước mười giờ là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Trong 6 phút trung bình có một người đến. Xác suất không có ai là $e^{-1}$, có một người cũng là $e^{-1}$, tổng cộng $2e^{-1}\approx0{,}74$. 2. Kỳ vọng là $10\cdot6=60$ phút. Phương sai là $10\cdot36=360$, nên độ lệch chuẩn chừng 19 phút. Số khách gấp đôi thì thời gian đợi gấp đôi, còn độ lệch chuẩn chỉ tăng từ 13 lên 19. 3. Mỗi người đến sau mười giờ với xác suất $\frac34$. Cả chín người đều như thế với xác suất $\left(\frac34\right)^9\approx0{,}08$. Vậy đáp số là chừng $0{,}92$.
:::

## Ghi chú lịch sử

**Người đếm các cuộc gọi.** Năm 1908, Agner Krarup Erlang vào làm ở Công ty Điện thoại Copenhagen. Năm 1909 ông chỉ ra rằng những cuộc gọi đến ngẫu nhiên tuân theo phân phối Poisson. Năm 1917 ông công bố một công thức tính số cuộc gọi bị mất và thời gian chờ, và công ty điện thoại ở nhiều nước đã dùng, trong đó có Bưu điện Anh. Tổng của những thời gian đợi có phân phối mũ, như ở chiếc ấm của ta, thường được gọi theo tên ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Agner Krarup Erlang", MacTutor History of Mathematics.*

**Bài viết tìm thấy sau khi tác giả mất.** Trong giấy tờ Thomas Bayes để lại có một bài viết về may rủi. Richard Price tìm thấy, gửi đến Hội Hoàng gia, và bài được in năm 1764. Bài toán trong đó dẫn đến những diện tích dưới đường cong beta, và Bayes phải tính chúng khi chưa có bảng nào. Tên beta cho phân phối này được Corrado Gini dùng năm 1911.

*Nguồn: "Thomas Bayes", MacTutor History of Mathematics, và J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (B)".*
