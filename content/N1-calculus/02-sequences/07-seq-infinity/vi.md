---
title: Ngọn đèn đi mãi
form: 2
quote: "Tôi chỉ bán cho họ bốn mét dây. Thế mà tuần nào họ cũng quay lại mua thêm."
by: "Ông bán dây bên bờ sông"
---

Cái diều làm bằng tấm khăn trải bàn đẹp thứ nhì của bà chủ quán, trên khăn còn nguyên một vết nước xốt, nên đứng xa mấy cũng nhận ra.

Bà Palsev treo vào diều một ngọn đèn. Bà có lý do của bà. Đèn nào trên luồng cũng đi về một chỗ, bà bảo, đèn sinh ra là để thế. Nhưng người hoa tiêu cũng muốn có một người bạn không bao giờ đến chỗ cuối cùng. Tối nào bà cũng thả thêm một ít dây. Tối thứ $n$, ngọn đèn treo cao $\sqrt n$ mét so với bờ: tối đầu một mét, tối thứ tư hai mét, tối thứ chín ba mét.

![Hình 1. Ngọn đèn trên cái diều. Tối thứ n, đèn cao bằng căn bậc hai của n, tính bằng mét.](figs/01-vi.svg)

Bà chủ quán lạnh lùng ngước lên. Hóa đơn cái khăn bà đã gửi thẳng cho cái diều. "Bước ngắn thế kia," bà nói, "chẳng mấy chốc sẽ dừng, và tôi sẽ lấy lại khăn."

Bà chủ quán nói có đúng không? Từ tối 100 sang tối 101, đèn lên thêm 5 xentimét. Từ tối 10 000 sang tối 10 001, đèn lên thêm nửa xentimét. Bước cứ ngắn dần, ngắn đến đâu cũng được. Đàn ngỗng trong sương cũng đi những bước ngày một ngắn, và chúng chưa bao giờ vượt qua mét thứ 20.

## Hãy nói cao bao nhiêu

Tấm thẻ cược vẫn treo trên tường, nhưng với ngọn đèn này thì thẻ vô dụng. Không ai nói được đèn đi về chỗ nào, nên không ai hỏi được gần bao nhiêu. Alice gạch một chữ và viết chữ khác lên trên: *Hãy nói **cao** bao nhiêu, tôi sẽ nói từ ngày nào trở đi tôi luôn ở cao hơn thế.*

Bà chủ quán nói 3 mét. Đèn cao hơn 3 mét khi $\sqrt n$ lớn hơn 3, tức là khi $n$ lớn hơn 9. Từ tối 10 trở đi đèn ở cao hơn, và luôn luôn như vậy, vì đèn không bao giờ xuống nữa.

![Hình 2. Đèn vượt mức 3 vào tối 10, và mọi điểm về sau đều ở trên mức ấy.](figs/02-vi.svg)

Bà chủ quán lại nói 100 mét. Khi đó $n$ phải lớn hơn 10 000, vậy là tối 10 001. Tính ra là hơn 27 năm nữa. Bà chủ quán bảo để bà ghi vào lịch.

| Độ cao được nêu $M$ | 3 | 10 | 100 | 1000 |
|---|---|---|---|---|
| Cao hơn kể từ tối | 10 | 101 | 10 001 | 1 000 001 |

Với mỗi độ cao $M$ đều có câu trả lời: tối nào sau tối $M^2$ cũng được. Vậy không độ cao nào là trần của ngọn đèn. Ta nói rằng dãy **tiến ra vô cực**, và viết

$$a_n\to\infty.$$

Nhiều sách viết đầy đủ là $+\infty$. Trong truyện này, $\infty$ luôn là $+\infty$.

Những bước ngắn quả có làm ngọn đèn chậm lại. Mét đầu tiên mất một tối, mét thứ hai mất thêm 3 tối, mét thứ ba thêm 5, rồi 7, rồi 9. Nhưng mét nào cũng chỉ cần một số hữu hạn buổi tối, mà buổi tối thì không bao giờ thiếu. Đàn ngỗng thì khác. Với chúng có một mức, là 20, mà không ngày nào vượt qua được.

![Hình 3. Mỗi mét mới mất bao nhiêu buổi tối. Mét sau cần nhiều hơn mét trước hai tối, nhưng không mét nào cần đến vô hạn tối.](figs/03-vi.svg)

::: {.verse}
**Cái diều**

| Hoa tiêu bảo: "Cứ nói ra,
| Cao bao nhiêu mấy, đèn nhà cũng lên."
| Tôi nêu trăm mét. Đáp liền:
| "Còn hăm bảy hạ, đứng yên mà chờ."
|
| Râu dài, mũ rách, mắt mờ,
| Đèn qua trăm mét đúng giờ, lạ ghê.
| Tôi xin nghìn mét. "Chớ về,
| Mang thêm ít bánh, ta kề vai ngồi."
:::

## Cái diều xuống uống trà

Oliver cũng tự làm một cái diều bằng áo gối. Diều này bay nhanh hơn nhiều. Tối 2 diều cao 2 mét, tối 4 cao 4 mét, tối 100 cao 100 mét. Nhưng tối lẻ là tối có trà với bánh mận, và khi ấy diều nằm trên cỏ cạnh cậu:

$$0,\ 2,\ 0,\ 4,\ 0,\ 6,\ 0,\ 8,\ \ldots$$

Dãy này có tiến ra vô cực không? Độ cao nào diều cũng vượt qua. Ai nói 10 mét thì đến tối 12 diều đã cao hơn. Không tấm thảm nào đủ dài cho dãy này, vậy dãy không bị chặn. Nhưng tấm thẻ không viết "có lúc cao hơn". Tấm thẻ viết "từ ngày ấy trở đi luôn cao hơn". Mà tối 13 lại có trà.

![Hình 4. Cái diều của Oliver. Độ cao nào diều cũng vượt qua hết lần này đến lần khác, và lần nào cũng trở về mặt cỏ.](figs/04-vi.svg)

Vậy **không bị chặn** và **tiến ra vô cực** là hai chuyện khác nhau. Dãy tiến ra vô cực thì không bị chặn, nhưng chiều ngược lại thì sai. Sự khác nhau này ta đã gặp ở mấy ngọn đèn nhảy qua nhảy lại.

## Không phải số, cũng không phải chỗ

Oliver bèn hỏi từ đây đến vô cực còn bao xa. Câu ấy không trả lời được. Nếu vô cực là một chỗ cách đây một quãng nào đó thì ngọn đèn phải đến gần được, và ta chơi được trò cược cũ: "gần hơn 1 mét". Nhưng tối 10 000 đèn chẳng gần vô cực hơn tối đầu tiên chút nào. Phía trên đèn vẫn còn chừng ấy bầu trời.

Vậy $\infty$ không phải là một số, và cũng không phải là một chỗ. Khi viết $\lim a_n=\infty$, ta chỉ nói gọn một câu: *với mỗi độ cao đều có một ngày mà kể từ đó dãy luôn ở trên độ cao ấy.* Theo nghĩa của trò cược cũ, dãy vẫn không có giới hạn. Dãy phân kỳ. Nhưng dãy phân kỳ mà vẫn có trật tự, và nhờ thế ta vẫn tính toán được.

## Trông đèn to bằng nào

Từ dưới nhìn lên, ngọn đèn trông mỗi lúc một nhỏ. Xa gấp đôi thì trông nhỏ đi một nửa. Vậy ở độ cao $a_n$, đèn trông chỉ bằng $\frac1{a_n}$ lúc còn cao một mét. (Oliver nằm trên cỏ, ngay bên dưới đèn.)

| Tối thứ | 1 | 4 | 100 | 10 000 |
|---|---|---|---|---|
| Độ cao $\sqrt n$ | 1 | 2 | 10 | 100 |
| Cỡ nhìn thấy $\frac1{\sqrt n}$ | 1 | 0,5 | 0,1 | 0,01 |

Số $\frac1{a_n}$ gọi là **nghịch đảo** của $a_n$. Độ cao tiến ra vô cực thì cỡ nhìn thấy dần tới 0. Hai trò cược thật ra là một: muốn $\frac1{a_n}$ nhỏ hơn $\varepsilon$ thì cứ nêu độ cao $\frac1\varepsilon$.

Còn chiều ngược lại? Một vật trông nhỏ dần, nhỏ dần về 0, thì có phải đang bay lên cao không? Hãy lấy $b_n=\frac{(-1)^n}n$, dãy này dần tới 0. Lấy một chia cho từng số ấy, ta được

$$-1,\ 2,\ -3,\ 4,\ -5,\ \ldots$$

![Hình 5. Số một chia cho một dãy dần tới 0 mà đổi dấu. Kết quả đi xa theo hai hướng, mỗi lần một hướng. Các số nhỏ ở vạch giữa là n.](figs/05-vi.svg)

Vật ấy tối chẵn thì treo diều, tối lẻ thì buộc mỏ neo. Vậy dãy này không tiến ra $\infty$. Dãy cũng không tiến ra $-\infty$, vì như thế có nghĩa là: với mỗi độ sâu đều có một ngày mà kể từ đó dãy luôn ở dưới độ sâu ấy. Chiều ngược lại chỉ đúng khi mọi $b_n$ đều **dương**. Khi ấy $b_n$ nhỏ mới có nghĩa là $\frac1{b_n}$ lớn.

## Ngọn đèn này chịu được những gì

Muốn chặn một dãy tiến ra vô cực không phải dễ. Có ba chuyện có thể xảy ra với ngọn đèn, và chuyện nào đèn cũng chịu được.

**Gió.** Có những tối gió ghìm đèn xuống, nhưng không bao giờ thấp hơn chỗ $\sqrt n$ của đèn quá 5 mét. Bà chủ quán nêu 100 mét. Khi đó ta lấy tối dành cho 105 mét, tức là tối $105^2+1=11\,026$. Từ tối ấy, chỗ của đèn cao hơn 105, nên dù có gió đèn vẫn cao hơn 100. Với độ cao $M$ thì lấy tối dành cho $M+5$.

**Một thừa số.** Có người đo bằng đơn vị khác, nên mọi độ cao đều bị nhân với một số cố định, chẳng hạn $\frac1{10}$. Khi nào $\frac{\sqrt n}{10}$ lớn hơn 3? Khi $\sqrt n$ lớn hơn 30, tức là từ tối 901. Thừa số ấy thay đổi theo từng tối cũng được. Miễn là nó không bao giờ nhỏ hơn $\frac12$ thì với độ cao 100, ta lấy tối dành cho 200. Nhưng một thừa số tự nó dần tới 0 thì có thể chặn được đèn.

**Một láng giềng.** Định lý kẹp cần đến hai láng giềng. Khi dãy tiến ra vô cực thì chỉ cần một, ở **phía dưới**. Thứ gì luôn ở trên ngọn đèn thì cũng tiến ra vô cực. Hãy lấy

$$\frac{n^2+1}{n+5}.$$

Với $n\ge5$, mẫu số $n+5$ không quá $n+n=2n$, vì 5 không quá $n$. Mẫu số lớn lên thì phân số nhỏ đi. Vậy phân số lớn hơn $\frac{n^2}{2n}=\frac n2$, mà $\frac n2$ thì vượt qua mọi độ cao. Chẳng hạn với $n=10$, phân số là $\frac{101}{15}$, khoảng 6,7, và lớn hơn 5.

![Hình 6. Từ n = 5 trở đi phân số ở trên n/2, mà n/2 tiến ra vô cực. Ở n = 5 hai giá trị rất sát nhau: 2,6 và 2,5.](figs/06-vi.svg)

## Hai cái diều

Bây giờ hai cái diều cùng lên một tối, cái khăn trải bàn và một cái mới không thích uống trà, và cả hai cùng tiến ra vô cực. "Thế thì hiệu của hai độ cao là vô cực trừ vô cực," Oliver nói, "và bằng 0. Cùng một thứ cả mà."

Alice lấy ba cặp diều.

| Diều thứ nhất | Diều thứ nhì | Hiệu |
|---|---|---|
| $n+3$ | $n$ | luôn bằng 3 |
| $n^2$ | $n$ | $n^2-n\to\infty$ |
| $n$ | $n^2$ | $n-n^2\to-\infty$ |

![Hình 7. Ba cặp diều. Cặp nào cũng cùng lên mãi, nhưng khoảng cách giữa hai diều mỗi cặp một khác. Các số bên dưới là n. Ở cặp thứ hai và thứ ba, khi n = 1 cả hai diều cùng ở độ cao 1, nên hình vuông che mất hình tròn.](figs/07-vi.svg)

Cả hai diều tiến ra vô cực, còn hiệu thì có thể là bất cứ thứ gì. Thay 3 bằng số nào cũng được. Vậy "vô cực trừ vô cực" không có một kết quả cố định. Phải xem chính hai cái diều ấy là diều nào.

Với $0\cdot\infty$ cũng thế. Ta đã gặp dải mép rộng $\frac1n$ và dài $n$, diện tích luôn bằng 1. Nếu dài $n^2$ thì diện tích là $\frac1n\cdot n^2=n$, tiến ra vô cực. Nếu rộng $\frac1{n^2}$ và dài $n$ thì diện tích là $\frac1n$, dần tới 0. Những dạng như thế gọi là **dạng vô định**: giới hạn của từng phần không quyết định được giới hạn của kết quả. Thường thì nên chia, hoặc đặt thừa số chung. Với cặp thứ hai, $n^2-n=n(n-1)$. Từ $n=2$ trở đi, thừa số $n-1$ ít nhất là 1, nên tích ít nhất là $n$, và tiến ra vô cực.

## Con đường đã đi

![Hình 8. Từ một chữ bị gạch đi đến hai cái diều.](figs/08-vi.svg)

Tiến ra vô cực nghĩa là từ một ngày nào đó trở đi luôn ở trên độ cao đã nêu, độ cao nào cũng vậy. Như thế là mạnh hơn không bị chặn. Từ đó có quy tắc cho tổng, cho tích và cho nghịch đảo, nhưng không có quy tắc nào cho $\infty-\infty$ và $0\cdot\infty$.

Sáng hôm sau là thứ hai. Như mọi thứ hai, bà Palsev mang tấm bưu thiếp của Người Đi Bộ đến và đặt lên bàn, cạnh ổ bánh mì. Bà không bỏ tẩu ra khỏi miệng. Mực trên thiếp chưa khô. Một tấm thiếp còn ướt mực thì gửi từ cách đây bao xa?

## Bí mật toán học

> Dãy $(a_n)$ **tiến ra vô cực** khi với mỗi số $M$ có một chỉ số $N$ sao cho
>
> $$a_n>M\quad\text{với mọi }n\ge N.$$
>
> Ta viết $a_n\to\infty$ hoặc $\lim a_n=\infty$. Dãy tiến ra $-\infty$ khi $-a_n\to\infty$.
>
> **Nghịch đảo.** Nếu $a_n\to\infty$ thì $\frac1{a_n}\to0$. Nếu $b_n\to0$ và mọi $b_n>0$ thì $\frac1{b_n}\to\infty$.
>
> **Quy tắc.** Cho $a_n\to\infty$. Khi đó $a_n+b_n\to\infty$ nếu $(b_n)$ bị chặn dưới. Ta cũng có $a_nb_n\to\infty$ nếu $b_n\ge c$ với một số cố định $c>0$. Và $b_n\to\infty$ nếu $b_n\ge a_n$ với mọi $n$.

Cách đọc ký hiệu: $M$ là độ cao được nêu, $N$ là ngày. "Bị chặn dưới" nghĩa là có một số $K$ sao cho $b_n\ge K$ với mọi $n$. Ký hiệu $\infty$ không thay cho số nào, và ta không được làm tính với ký hiệu ấy.

**Chứng minh.** Với nghịch đảo thứ nhất, cho $\varepsilon>0$ và lấy ngày của độ cao $\frac1\varepsilon$. Từ đó trở đi $0<\frac1{a_n}<\varepsilon$. Với nghịch đảo thứ hai, cho $M>0$. Từ một ngày nào đó trở đi $0<b_n<\frac1M$, nên $\frac1{b_n}>M$. Với tổng, lấy ngày mà kể từ đó $a_n>M-K$. Với tích, cho $M>0$ và lấy ngày của độ cao $\frac Mc$: khi đó $a_nb_n>\frac Mc\cdot c=M$. Với so sánh, ngày của $(a_n)$ cũng dùng được cho $(b_n)$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $a_n\to\infty$ | Ngọn đèn trên diều và một độ cao được nêu | Nói chính xác thế nào là "đi mãi" |
| Không bị chặn thì yếu hơn | Cái diều xuống uống trà | Kiểm tra câu "từ ngày ấy trở đi luôn" |
| $\infty$ không phải là số | Tối nào phía trên đèn cũng còn chừng ấy bầu trời | Khỏi làm tính với vô cực |
| Nghịch đảo | Ngọn đèn trông nhỏ dần | Đổi qua lại giữa "rất lớn" và "gần 0" |
| Một láng giềng ở dưới | Phân số ở trên $\frac n2$ | Chứng minh $a_n\to\infty$ trong một dòng |
| $\infty-\infty$ và $0\cdot\infty$ | Hai cái diều, một dải mép | Biết khi nào phải nhìn kỹ hơn |

## Thử nghĩ xem

1. Hãy chứng tỏ $n^2-10n$ tiến ra vô cực, mặc dù dãy bắt đầu bằng $-9,-16,-21$.
2. Hãy tìm hai dãy cùng tiến ra vô cực mà hiệu của chúng không có giới hạn, cũng không tiến ra $\infty$ hay $-\infty$.
3. Một dãy tiến ra vô cực có buộc phải tăng ở mỗi bước không?

::: {.answers}
**Lời giải.** 1. Số hạng là $n(n-10)$. Với $n\ge11$, thừa số thứ nhì ít nhất là 1, nên số hạng ít nhất là $n$, mà $n$ thì vượt qua mọi độ cao. 2. Chẳng hạn $n+(-1)^n$ và $n$. Hiệu nhảy giữa $-1$ và 1. 3. Không. Lấy $n+2\cdot(-1)^n$, tức là $-1,4,1,6,3,8,\ldots$. Cứ hai bước thì có một bước đi xuống, nhưng số hạng ít nhất là $n-2$, nên dãy vẫn tiến ra vô cực.
:::

## Ghi chú lịch sử

**Số tám nằm ngang.** Người đưa ký hiệu $\infty$ vào toán học là John Wallis, năm 1655, trong một cuốn sách về các đường conic. Ông cắt một hình phẳng thành vô số dải mỏng và cho mỗi dải $\frac1\infty$ của toàn bộ chiều cao. Ngày nay thầy cô sẽ gạch đỏ chỗ này, vì như thế là làm tính với $\infty$. Nhưng nhờ những dải ấy ông tìm được nhiều kết quả đúng, rất lâu trước khi có người viết ra trò cược với $N$ và $\varepsilon$. Người ta kể rằng ông chọn ký hiệu này vì có thể chạy dọc theo đường cong ấy vô số lần.

*Nguồn: J. Miller, "Earliest Uses of Symbols of Calculus", và J. J. O'Connor và E. F. Robertson, "John Wallis", MacTutor History of Mathematics Archive, University of St Andrews.*

**Lá thư trong bữa tối.** Lúc đầu Wallis không phải là nhà toán học mà là mục sư. Một buổi tối trong thời Nội chiến Anh, đang bữa ăn thì có người đưa cho ông xem một lá thư viết bằng mật mã. Thư nói về việc chiếm thành phố Chichester, ngày 27 tháng 12 năm 1642. Ông giải xong trong hai tiếng đồng hồ, vào thời mà hầu như chưa ai biết nghề này. Từ đó ông đọc thư mật cho phe Nghị viện, và năm 1649 ông trở thành giáo sư hình học ở Oxford. Ông giữ ghế ấy hơn năm mươi năm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Wallis", MacTutor History of Mathematics Archive, University of St Andrews.*
