---
title: Vòi nước biết lớn lên
form: 2
quote: "Nước tắm đã sẵn sàng. Xin quý khách ra bằng lối cửa sổ."
by: "Tờ giấy dán trên cửa phòng lớn"
---

Tay vặn của vòi thứ nhất có treo một tấm thẻ viết hai chữ. Chữ thứ hai là *thôi*. Chữ thứ nhất đã bị nước xóa mất.

Đây là nhà tắm cũ bên Dòng Sông Dài, đóng cửa nhiều năm, nay sắp mở lại. Người ta mời một bác thợ ống nước đến xem. Bác là một phụ nữ nhỏ nhắn, hai bên tai giắt hai cây bút chì, một cây để tính, một cây để sửa. Bác không tin vòi nào khi chưa thấy đường ống ở phía sau. Trên bức tường lát gạch của phòng lớn có bốn cái vòi xếp thành hàng. Tên vòi vốn khắc trên bốn tấm biển đồng, nhưng bác đã tháo hết xuống, ném vào cái xô. "Tên thì gắn sau cùng," bác bảo.

Oliver thấy tay vặn là phải vặn. Cậu mở vòi thứ nhất.

## Mười phút

Dưới vòi có một cái bồn, trong bồn đọng sẵn một lít nước từ bao nhiêu năm nay. Oliver nhìn đồng hồ, còn Alice thì ghi lại những gì cô bé thấy. Ba phút đầu, vòi chảy hiền lành. Đến phút thứ năm, Alice kéo ghế ra xa. Đến phút thứ mười, bác thợ phải lội qua phòng để khóa vòi, trong lúc một cái ghế đẩu lững lờ trôi ngang. Nước ngập quá đầu gối Oliver, và cậu tin rằng giờ thì cậu biết chữ thứ nhất trên tấm thẻ là chữ gì.

| Số phút từ lúc mở | Số lít trong bồn | Lưu lượng lúc ấy (lít mỗi phút) |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 2,72 | 2,72 |
| 2 | 7,39 | 7,39 |
| 3 | 20,09 | 20,09 |
| 5 | 148,41 | 148,41 |
| 10 | 22 026 | 22 026 |

Vòi bình thường thì phút nào cũng chảy như phút nào. Vòi này càng lúc càng chảy mạnh, và mạnh thêm bao nhiêu thì cứ nhìn hai cột cuối của Alice: hai cột giống hệt nhau. *Ở mỗi thời điểm, trong bồn có bao nhiêu lít thì vòi chảy bấy nhiêu lít mỗi phút.* Cái vòi như thể ngó vào bồn rồi mới quyết định rót. Nếu để đến phút thứ hai mươi thì sẽ có 485 triệu lít, bằng cả một cái hồ.

![Hình 1. Số lít nước trong bồn. Đường thẳng chạm vào đường cong cho biết lưu lượng lúc ấy. Trong một phút, lưu lượng ấy rót được đúng bằng số nước đang có, nên kéo ngược đường thẳng nào về cũng gặp mức 0 đúng một phút trước đó.](figs/01-vi.svg)

Làm sao tính được số nước ấy? Muốn biết trong bồn có bao nhiêu thì phải biết lưu lượng. Muốn biết lưu lượng thì phải biết trong bồn có bao nhiêu. Bên nào cũng chờ bên kia. Oliver đề nghị vặn vòi thêm lần nữa để xem. Bác thợ thì lấy búa, đục tường.

## Phía sau bức tường

Sau lớp gạch là một hàng ống, và hàng ống không có điểm cuối. Bác đánh số từng ống, bắt đầu từ số 0, rồi giảng lần lượt.

*Ống số 0* là một lít có sẵn lúc đầu. Lít nước này đã đòi hỏi rồi: chừng nào còn nằm trong bồn thì vòi còn phải chảy 1 lít mỗi phút.

*Ống số 1* lo việc trả món nợ đó. Ống chảy 1 lít mỗi phút, nên sau $x$ phút góp được $x$ lít. Nhưng $x$ lít mới này cũng nằm trong bồn, và cũng đòi vòi chảy thêm $x$ lít mỗi phút.

*Ống số 2* trả nợ thay cho ống số 1. Lượng nước nào tăng với tốc độ $x$? Ở Chương 7, đạo hàm của $x^2$ là $2x$, vậy một nửa của $x^2$ có đạo hàm là $x$. Sau $x$ phút, ống số 2 góp $\frac{x^2}{2}$ lít. Chỗ nước ấy lại đòi thêm.

*Ống số 3* trả nợ thay cho ống số 2, nên phải tăng với tốc độ $\frac{x^2}{2}$. Đạo hàm của $x^3$ là $3x^2$, vậy lấy một phần sáu là vừa: $\frac{x^3}{6}$.

Các ống sau cũng thế. Ống số 4 góp $\frac{x^4}{24}$, ống số $n$ góp $\frac{x^n}{n!}$, trong đó $n!$ là cách viết gọn của $1\cdot2\cdot3\cdots n$, còn $0!$ thì quy ước bằng 1. Ống nào cũng trả nợ cho ống đứng ngay trước. Tất cả gộp lại:

$$
\exp x=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\cdots
$$

Tổng vô hạn này chính là **hàm mũ**, và $\exp x$ đọc là "exp của x". Bảng sau ghi số lít mỗi ống đã góp sau 1 phút và sau 3 phút:

| Ống | 0 | 1 | 2 | 3 | 4 | 5 | 6 | các ống còn lại | tất cả |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 phút | 1 | 1 | 0,5 | 0,167 | 0,042 | 0,008 | 0,001 | 0,0002 | 2,718 |
| 3 phút | 1 | 3 | 4,5 | 4,5 | 3,375 | 2,025 | 1,013 | 0,673 | 20,086 |

![Hình 2. Các ống sau 3 phút. Mấy ống đầu góp mỗi lúc một nhiều, nhưng từ ống số 6 trở đi, mỗi ống chỉ góp nhiều nhất bằng nửa ống đứng trước.](figs/02-vi.svg)

::: {.verse}
**Hàng ống**

| Ống đầu góp một lít thôi,
| Thế mà đã réo đòi rồi, lạ thay.
| Ống sau trả nợ ống này,
| Góp vừa xong đã nợ ngay thêm lần.
| Ống nào cũng trả chuyên cần,
| Rồi sinh nợ mới, xoay vần không ngơi.
:::

## Hai nỗi lo về một hàng không dứt

Nhiều ống như thế, cộng lại có ra một số hữu hạn không? Sau 3 phút, ống số 2 và ống số 3 còn góp nhiều hơn ống số 1 kia mà. Ta hãy xem ống sau bằng mấy phần ống trước: ống số $n+1$ góp bằng $\frac{x}{n+1}$ lần ống số $n$. Với $x=3$, từ ống số 5 sang ống số 6 tỉ số ấy là $\frac36$, về sau còn nhỏ hơn. Vậy mọi ống sau ống số 5 cộng lại còn ít hơn $\frac12+\frac14+\frac18+\cdots$ của ống số 5, tức là chưa bằng một ống số 5. Ở phút 100, phần góp của các ống còn tăng một hồi lâu, nhưng qua ống số 199 thì ống sau cũng không quá nửa ống trước. *Ở phút nào thì cả hàng cũng có tổng hữu hạn*, vì sớm muộn gì $n$ cũng lớn hơn $2x$. Đây chính là tiêu chuẩn tỉ số ở Chương 4.

Nỗi lo thứ hai: cả cái tổng ấy có theo đúng luật của vòi không? Chương 15 cho phép ta lấy đạo hàm của một tổng như thế theo từng số hạng. Đạo hàm của ống số 0 là 0, vì lít nước ấy đứng yên. Đạo hàm của ống số 1 là ống số 0, của ống số 2 là ống số 1, và các ống sau cũng thế. Xếp các đạo hàm ấy thành hàng thì lại được đúng hàng ống cũ. Vì hàng không có điểm cuối nên chẳng thiếu ống nào:

$$
\exp' x=\exp x .
$$

Giả sử có người khóa hết các ống sau ống số 5. Khi ấy đạo hàm chỉ còn các ống từ 0 đến 4. Một hàng bắt đầu bằng một lít mà dừng lại ở đâu đó thì không bao giờ bằng đạo hàm của chính mình.

![Hình 3. Mở dần từng ống. Chỉ với ống 0 và ống 1, tổng là một đường thẳng, chẳng mấy chốc đã rời khỏi vòi. Với các ống từ 0 đến 3, tổng bám sát vòi được chừng một phút. Với các ống từ 0 đến 6 thì được hơn hai phút.](figs/03-vi.svg)

## Cộng hóa thành nhân

Sau 2 phút, trong bồn có 7,389 lít. Ta chờ thêm một phút. Mỗi lít trong bồn đều được vòi đối xử hệt như lít đầu tiên, nghĩa là trong một phút lớn lên thành 2,718 lít. Vậy phải có $7{,}389\cdot2{,}718$ lít, bằng 20,086, đúng là số nước ở phút thứ 3. *Cộng số phút tức là nhân số lít:*

$$
\exp(x+y)=\exp x\cdot\exp y .
$$

"Mỗi lít tự lớn lên" mới chỉ là một hình ảnh, còn bác thợ thì muốn thấy điều đó trong hàng ống. Vậy ta nhân các ống ở phút 2 với các ống ở phút 1, ống nào cũng nhân với ống nào, rồi xếp các tích thành một bảng. (Chương 4 đã chứng tỏ được phép nhân các tổng vô hạn theo cách này.) Hãy lấy những tích mà hai số ống cộng lại bằng 2:

$$
\frac{2^2}{2}\cdot1+2\cdot1+1\cdot\frac{1^2}{2}=2+2+0{,}5=4{,}5 .
$$

Đó đúng là phần của ống số 2 ở phút thứ 3. Viết bằng chữ thì $\frac{x^2}{2}+xy+\frac{y^2}{2}=\frac{(x+y)^2}{2}$. Những tích có hai số ống cộng lại bằng 3 cho $\frac{(x+y)^3}{6}$, và ống nào cũng vậy, theo nhị thức Newton. Xếp lại như thế, các tích của hai hàng chính là hàng ống ở phút $x+y$.

![Hình 4. Bảng các tích của phút 2 và phút 1. Mỗi dải chéo cộng lại thành một ống của phút 3.](figs/04-vi.svg)

## Trước lúc bắt đầu

Vậy bồn cạn lúc nào? Oliver vặn tay vặn về $-1$, tức là một phút trước lúc bắt đầu. Bảng các tích không hề hỏi thời gian là trước hay sau lúc bắt đầu, nên công thức cộng ở đây vẫn đúng và trả lời được ngay: $\exp(-1)\cdot\exp1=\exp0=1$. Vậy trước đó một phút, trong bồn có $\frac1{2{,}718}$, khoảng 0,37 lít. Ở phút $-4$ thì hàng ống trông rất đáng ngại. Các ống số lẻ bây giờ hút nước ra, và các tổng nhảy lên nhảy xuống thế này: 1; −3; 5; −5,67; 5; −3,53; 2,16. Bồn mà còn ít nước hơn cả bồn cạn! Nhưng rồi những bước nhảy nhỏ dần, và cuối cùng tổng là $\frac1{\exp4}$, khoảng 0,018 lít, chưa đầy bốn thìa cà phê.

![Hình 5. Phút −4, cộng từng ống một. Các tổng nhảy lên trên rồi xuống dưới 0, còn tổng cuối cùng là một số dương nhỏ.](figs/05-vi.svg)

Vậy bồn chưa bao giờ cạn. Với mọi $x$, tích $\exp x\cdot\exp(-x)$ bằng 1, nên không thừa số nào bằng 0 được. Với $x$ từ 0 trở lên, ống nào cũng góp nước vào nên $\exp x$ ít nhất là 1, còn trước phút 0 thì đó là 1 chia cho một số như thế. Số lít luôn luôn dương. Mà số lít cũng là lưu lượng, nên nước luôn luôn dâng.

Còn một con số để lại từ phút đầu tiên. Lượng nước tại $x=1$ được gọi là $e$:

$$
e=\exp1=2{,}71828\ldots
$$

Theo công thức cộng, $\exp3=e\cdot e\cdot e=e^3$. Còn $\exp\frac12$ nhân với chính số ấy thì ra $e$, nên $\exp\frac12=\sqrt e$. Cứ thế, với số nguyên nào và phân số nào cái vòi cũng cho đúng lũy thừa đã học ở trường. Vì thế người ta viết $e^x$ thay cho $\exp x$. Còn với một số như $\sqrt2$, chẳng ai nói được "nhân với chính mình căn hai lần" nghĩa là gì, nên ở đó hàng ống *quyết định* $e^x$ bằng bao nhiêu.

Bất cứ thứ gì lớn lên theo đúng tỉ lệ với độ lớn của mình cũng đi theo cái vòi này, chỉ khác nhau ở nhịp đồng hồ: món tiền được cộng lãi từng khoảnh khắc, hay men trong khối bột ấm, chừng nào còn đủ đường.

## Con đường đã đi

![Hình 6. Từ luật của vòi ta dựng được hàng ống. Từ hàng ống có hai con đường đi ra: một đường đến đạo hàm, một đường đến công thức cộng.](figs/06-vi.svg)

::: {.verse}
**Cái bồn**

| Bồn than: "Tôi chỉ có
| Một lít nước từ xưa."
| Vòi đáp: "Một phút nữa
| Thêm một lít tôi đưa."
|
| "Giờ tôi nhiều hơn đấy!"
| "Thì tôi rót nhiều hơn."
| Ghế trôi ra ngoài cửa,
| Nước vẫn chảy vào bồn.
|
| Quay ngược đồng hồ lại,
| Nước rút còn vũng con,
| Còn giọt, còn hơi ẩm,
| Có cạn đâu, vẫn còn.
:::

Buổi tối, sàn nhà đã khô, tờ đơn đầu tiên được gửi tới. Một vị khách muốn tắm trong đúng 100 lít nước. Cái vòi thì nói được sau bấy nhiêu phút có bao nhiêu lít. Nhưng vị khách này hỏi ngược lại: sau bao nhiêu phút thì phải khóa vòi?

## Bí mật toán học

> **Định nghĩa.** Với mỗi số thực $x$, chuỗi $\exp x=\sum_{n=0}^{\infty}\dfrac{x^n}{n!}$ hội tụ. Tổng của chuỗi là hàm mũ, và $e=\exp1$.
>
> **Đạo hàm.** $\exp'x=\exp x$ và $\exp0=1$.
>
> **Công thức cộng.** $\exp(x+y)=\exp x\cdot\exp y$ với mọi số thực $x$ và $y$.
>
> **Hệ quả.** $\exp(-x)=\dfrac1{\exp x}$. Hàm mũ dương ở mọi nơi và luôn tăng. Với mỗi phân số $r$ ta có $\exp r=e^r$, còn với những số $x$ khác thì $e^x$ được *định nghĩa* là $\exp x$.

Cách đọc các ký hiệu: $\sum_{n=0}^{\infty}$ nghĩa là "cộng với $n=0,1,2,\ldots$, không dứt". $n!$ đọc là "n giai thừa", và $0!=1$. Dấu phẩy trong $\exp'$ chỉ đạo hàm của Chương 7.

Vì sao chuỗi hội tụ: tỉ số của hai số hạng liền nhau là $\frac{|x|}{n+1}$, và với mỗi $x$ cố định, tỉ số ấy dần về 0. Vậy với $x$ nào thì sớm muộn các ống cũng bắt đầu giảm quá nửa, và không có $x$ nào làm tổng hỏng cả. Nói theo Chương 15, bán kính hội tụ của chuỗi là vô cực.

Số $e$ từng có mặt trong cuốn sách này. Ở Chương 3, đó là giới hạn của $\left(1+\frac1n\right)^n$, với $n=1000$ thì được khoảng 2,7169. Vẫn là số ấy. Khai triển dấu ngoặc ra, các số hạng đầu là $1+1+\frac12\left(1-\frac1n\right)+\cdots$, và khi $n$ tăng, số hạng thứ nhất, thứ hai, thứ ba lần lượt tiến đến phần góp của ống số 0, số 1, số 2 ở phút 1. Từng số hạng thì như thế, nhưng cả tổng có tiến theo không thì còn phải chứng minh. Chứng minh không khó, nhưng ở đây ta tạm tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\exp'=\exp$ | Cái vòi rót bằng đúng số nước đang có | Mọi thứ lớn lên theo tỉ lệ với độ lớn của mình |
| $\sum\frac{x^n}{n!}$ | Ống nào cũng trả nợ cho ống đứng trước | Tính ra con số, từng số hạng một |
| Hội tụ với mọi $x$ | Phần góp tăng, rồi cứ mỗi bước giảm quá nửa | Phút nào cũng dùng được tổng này |
| $\exp(x+y)=\exp x\exp y$ | Lít nào cũng như lít đầu tiên | Đổi phép cộng thành phép nhân |
| $\exp x>0$ | Cái bồn chưa bao giờ cạn | Lúc nào cũng chia được cho $e^x$ |
| $e^x$ với mọi số thực $x$ | Hàng ống quyết định | Lũy thừa có số mũ $\sqrt2$ |

## Thử nghĩ xem

1. Sau 2 phút có 7,389 lít. Sau 4 phút có bao nhiêu lít, và ở phút $-2$ có bao nhiêu? Bạn không cần đến hàng ống.
2. Một cái bồn khác bắt đầu với 5 lít và có một vòi cùng loại. Sau $x$ phút, bồn có bao nhiêu lít? Ống số 0 của bồn này ra sao?
3. Oliver tìm được một cái vòi lúc nào cũng chảy *gấp đôi* số lít đang có trong bồn, tính theo mỗi phút. Vòi ấy cần các ống số 1, 2, 3 như thế nào?

::: {.answers}
**Lời giải.** 1. Sau 4 phút có $7{,}389\cdot7{,}389$, khoảng 54,6 lít. Ở phút $-2$ có $\frac1{7{,}389}$, khoảng 0,135 lít. 2. Bồn có $5\exp x$ lít, vì cả 5 lít đều được đối xử như lít đầu tiên. Ống số 0 là 5, và các ống khác cũng to gấp 5. Đạo hàm của $5\exp x$ vẫn là $5\exp x$, nên luật được giữ đúng. 3. Ống số 0 đòi 2 lít mỗi phút, nên ống số 1 góp $2x$. Phần này đòi $4x$, nên ống số 2 góp $2x^2$. Phần này lại đòi $4x^2$, nên ống số 3 góp $\frac43x^3$. Đó chính là $\frac{(2x)^n}{n!}$: vòi này là $\exp(2x)$, vẫn cái bồn cũ với chiếc đồng hồ chạy nhanh gấp đôi.
:::

## Ghi chú lịch sử

**Một năm tiền lãi.** Jacob Bernoulli gặp số $e$ vào năm 1683, trong một chuyện tiền nong. Ông hỏi: nếu tiền lãi không cộng mỗi năm một lần mà cộng từng khoảnh khắc thì sao? Thế là ông đi tìm giới hạn của $\left(1+\frac1n\right)^n$. Nhờ nhị thức Newton, ông chỉ ra rằng giới hạn ấy nằm giữa 2 và 3. Nếu ngân hàng trả lãi 100 phần trăm một năm và cộng lãi từng khoảnh khắc thì một đồng thành khoảng 2,72 đồng, không khi nào được 3 đồng. Ông không đặt tên cho con số, cũng không nói số ấy dính dáng gì đến logarit.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor History of Mathematics, Đại học St Andrews.*

**Không phải tên mình.** Năm 1690, trong một bức thư gửi Huygens, Leibniz gọi con số này là $b$. Chữ $e$ xuất hiện lần đầu trong bức thư Euler viết cho Goldbach năm 1731. Có người bảo Euler chọn chữ ấy vì tên ông bắt đầu bằng chữ E, nhưng hai nhà sử học O'Connor và Robertson gọi lời đồn này là lố bịch. Có lẽ đó chỉ là nguyên âm kế tiếp, vì chữ $a$ ông đã dùng cho việc khác. Trong cuốn sách năm 1748, ông đưa ra tổng vô hạn của truyện này và 18 chữ số thập phân của $e$. Muốn được chừng ấy chữ số thì chỉ cần khoảng hai mươi số hạng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The number e", MacTutor History of Mathematics, Đại học St Andrews.*
