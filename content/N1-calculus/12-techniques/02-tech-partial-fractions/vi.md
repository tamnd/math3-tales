---
title: Chiếc bình từng được dán
form: 2
quote: "Tôi vẫn còn nguyên cho đến lúc có người khen tôi đẹp."
by: "Chiếc bình, nói từ dưới sàn"
---

Chiếc bình nằm sâu ba mét dưới đất, nay đứng trong cái xô mà lên, dáng điệu như vị khách vừa gọi thang máy. Bình màu nâu, tròn trịa, không một vết xước, và đã nằm dưới đất từ hồi bên trên còn chưa có làng. Bác đào giếng đặt bình lên bàn. Giáo sư Abel nâng bằng cả hai tay để tìm dấu của người thợ gốm. Ông tìm thấy thật, mừng quá, bèn giơ một tay lên gọi hai bạn nhỏ.

Chiếc bình rơi xuống, tách làm hai mảnh gọn gàng, theo một đường cong mượt như vẽ, và ở cả hai mép còn dính lớp keo cũ màu nâu. Từ xa xưa đã có người làm vỡ chiếc bình này, rồi dán lại khéo đến mức chẳng ai nhìn ra. Cô bé Alice và cậu Oliver nín thở chờ bác đào giếng nổi giận. Bác ngả cái mũ cắm nến, cảm ơn giáo sư rất nồng nhiệt. Giờ thì mới thấy bình được ghép ra sao, bác bảo.

Rồi bác đặt cạnh hai mảnh bình một tờ phiếu. Đó là hóa đơn cho cái giếng sắp tới, từ $2$ đến $4$ mét, ghi rằng ở độ sâu $x$ thì một mét tốn bấy nhiêu giờ:

$$\frac{5x+1}{(x-1)(x+2)}.$$

Alice lục ngăn trên cùng, nơi để dụng cụ cho các hàm quen thuộc. Không món nào hợp. Tờ phiếu này cũng là một chiếc bình từng được dán.

## Dán thì dễ

Muốn dán các phân số, ta quy đồng mẫu. Lấy $\frac2{x-1}$ và $\frac3{x+2}$:

$$\frac2{x-1}+\frac3{x+2}=\frac{2(x+2)+3(x-1)}{(x-1)(x+2)}=\frac{5x+1}{(x-1)(x+2)}.$$

Đúng là tờ phiếu. Ở độ sâu $3$, phiếu ghi $\frac{16}{2\cdot5}=1{,}6$, còn hai mảnh cho $\frac22+\frac35=1+0{,}6$. Tách ra mảnh thì được gì? Mảnh nào trong ngăn cũng có dụng cụ. Với $\frac1x$ đã có $\ln x$, còn phần bên trong $ax+b$ thì chỉ đòi ta chia cho $a$, mà ở đây $a$ bằng $1$. Vậy $\frac2{x-1}$ mở bằng $2\ln(x-1)$, $\frac3{x+2}$ mở bằng $3\ln(x+2)$, và cái giếng tốn

$$2(\ln3-\ln1)+3(\ln6-\ln4)\approx2{,}20+1{,}22 .$$

Cộng lại được chừng $3{,}41$ giờ, vì $2{,}197+1{,}216=3{,}413$.

![Hình 1. Hóa đơn cho một mét là tổng của hai hóa đơn. Phần màu cam chồng lên phần màu xám, và cả hai lấp đầy diện tích dưới đường cong của tờ phiếu.](figs/01-vi.svg)

Nhưng ta vừa đi ngược chiều. Ta biết trước hai mảnh rồi mới dán thành bình. Tờ phiếu thì đưa ra chiếc bình đã dán, còn số $2$ và số $3$ đã lẫn mất vào trong $5x+1$. Làm sao tìm lại được chúng?

## Ngón cái trên vết dán

Trước hết, vết dán ở đâu? Bác đào giếng giơ tờ phiếu lên trước ngọn nến và chỉ vào những chỗ mà mẫu bằng $0$: tại $x=1$ và tại $x=-2$. Không cái giếng nào đi qua đó, nhưng công thức thì đâu có biết.

Ta xem quanh số $1$. Ở đó $x-1$ bé tí, nên mảnh có mẫu $x-1$ rất lớn. Còn mảnh kia, ở gần $1$, chỉ là một con số bình thường. Vậy ở sát vết dán, một mảnh gánh gần hết phần việc, và muốn hỏi con số của mảnh thì hỏi ngay tại đó. Có điều phải gỡ bỏ cái đã làm nó lớn lên. Bác đào giếng gỡ bằng ngón tay cái. Bác đè ngón cái lên thừa số $x-1$ rồi đọc phần còn lại: $\frac{5x+1}{x+2}$.

| $x$ | $1{,}1$ | $1{,}01$ | $1{,}001$ | $1$ |
|---|---:|---:|---:|---:|
| phần ngón cái chừa lại | 2,0968 | 2,0100 | 2,0010 | 2 |

Sao mảnh thứ hai không làm hỏng kết quả? Che thừa số $x-1$ nghĩa là nhân với $x-1$. Ta nhân cả hai mảnh:

$$\frac{5x+1}{x+2}=2+\frac{3(x-1)}{x+2}.$$

Mảnh thứ nhất mất mẫu, chỉ còn trơ số $2$. Mảnh thứ hai bị nhân với $x-1$, mà tại $1$ thì thừa số này bằng $0$, nên mảnh ấy im bặt. Thậm chí chẳng cần lập bảng. Che thừa số lại, thay vào chỗ làm nó bằng $0$, rồi đọc: $\frac{5\cdot1+1}{1+2}=2$. Với vết dán kia, che $x+2$ và thay $-2$: $\frac{5\cdot(-2)+1}{-2-1}=\frac{-9}{-3}=3$.

![Hình 2. Ngón cái che một thừa số. Tại 1, phần còn lại tiến đến 2, và đó là con số của mảnh.](figs/02-vi.svg)

::: {.verse}
**Ngón tay cái**

| Hai bên cùng hát một bài,
| Tôi nghe chẳng rõ giọng ai giọng nào.
| Tìm nơi một giọng vút cao,
| Tôi đưa ngón cái ấn vào là thôi.
| Giọng kia đã tắt hẳn rồi,
| Còn nghe con số thốt lời rất trong.
:::

## Vì sao bao giờ cũng có mảnh

Đến đây ta tìm ra các con số chỉ nhờ đã biết trước là có mảnh. Oliver chưa chịu. Biết đâu có những chiếc bình chưa hề bị dán, khi ấy ngón cái đọc ra một con số chẳng thuộc về cái gì.

Bác đào giếng cầm tờ phiếu, nhấc ra mảnh mà ngón cái vừa tìm được:

$$\frac{5x+1}{(x-1)(x+2)}-\frac2{x-1}=\frac{5x+1-2(x+2)}{(x-1)(x+2)}=\frac{3(x-1)}{(x-1)(x+2)}.$$

Trên tử là $5x+1-2(x+2)=3x-3$, bằng $0$ tại $x=1$, vì ngón cái đã chọn số $2$ đúng theo cách ấy. Vậy $x-1$ có ở cả tử lẫn mẫu và được rút gọn. Còn lại $\frac3{x+2}$, mẫu bớt đi một thừa số.

Ở đây ta nhìn thấy ngay thừa số $x-1$ trong $3x-3$. Với một tử dài hơn thì có chắc không? Tử là một đa thức, tức là tổng các lũy thừa của $x$ nhân với các con số. Ta chia tử cho $x-1$. Khi ấy tử bằng $(x-1)$ nhân với một đa thức khác, cộng một con số còn dư. Giờ thay $x=1$. Tử bằng $0$, mà $x-1$ cũng bằng $0$, nên số dư phải bằng $0$. Vậy bao giờ cũng có thừa số $x-1$. Đó là định lý Bézout.

Cần một điều kiện. **Bậc** của đa thức là số mũ cao nhất của $x$, và bậc của tử phải nhỏ hơn bậc của mẫu, như ở đây là $1$ và $2$. Khi ấy, với mọi mẫu là tích của các thừa số bậc nhất khác nhau, cách làm vẫn thế. Nhấc ra một mảnh thì mẫu mất một thừa số, và bậc của tử vẫn nhỏ hơn. Rồi nhấc mảnh tiếp theo. Cuối cùng còn lại một thừa số, trên tử là một con số, và đó là mảnh sau chót.

![Hình 3. Nhấc một mảnh ra. Tại vết dán tử bằng 0, thừa số được rút gọn, mẫu ngắn lại.](figs/03-vi.svg)

## Vết dán hai lần

Tờ phiếu tiếp theo ghi $\frac1{x(x+1)^2}$. Mẫu bằng $0$ tại $0$ và tại $-1$, nhưng thừa số thứ hai lặp lại hai lần. Oliver chia cho mỗi vết dán một mảnh: một mảnh có mẫu $x$ và một mảnh có mẫu $(x+1)^2$, trên tử chỉ là con số. Ngón cái đặt lên $x$ đọc ra $1$. Cậu nhấc mảnh ấy ra. Tử thành $1-(x+1)^2=-x^2-2x=-x(x+2)$, nên một chữ $x$ được rút gọn:

$$\frac1{x(x+1)^2}-\frac1x=\frac{1-(x+1)^2}{x(x+1)^2}=-\frac{x+2}{(x+1)^2}.$$

Đáng lẽ trên tử phải là một con số trơn, thế mà lại là $x+2$. Nhưng $x+2$ chính là $(x+1)+1$, nên phần còn lại vỡ thêm một lần nữa:

$$\frac1{x(x+1)^2}=\frac1x-\frac1{x+1}-\frac1{(x+1)^2}.$$

Tại $x=1$ ta được $\frac14=1-\frac12-\frac14$, đúng rồi. Chỗ dán hai lần có thể để lại hai mảnh, một mảnh có mẫu $x+1$ và một mảnh có mẫu $(x+1)^2$. Chỗ dán ba lần thì có thể có ba. Cả hai loại đều mở được bằng dụng cụ cũ: $\frac1{x+1}$ cho $\ln(x+1)$, còn $\frac1{(x+1)^2}$ cho $-\frac1{x+1}$. Từ $1$ đến $2$ mét, hóa đơn là $\ln\frac43-\frac16\approx0{,}121$.

![Hình 4. Ba mảnh tại 1. Bắt đầu từ 1, lùi một phần hai, lùi tiếp một phần tư, dừng ở một phần tư.](figs/04-vi.svg)

## Mảnh không có vết dán

Tờ phiếu thứ ba ghi $\frac1{x(x^2+1)}$. Bác đào giếng rà ngón cái khắp thừa số $x^2+1$ mà không thấy chỗ nào để ấn. Bình phương không bao giờ âm, nên $x^2+1$ ít nhất cũng bằng $1$, và không số nào làm nó bằng $0$. (So với $x^2-1$, bằng $0$ tại $1$ và tại $-1$.) Thừa số như thế được để nguyên. Tử chỉ cần có bậc nhỏ hơn mẫu, mà mẫu ở đây là bậc hai. Vậy tử có thể không chỉ là một con số, mà có cả $x$. Ta nhấc mảnh ở $0$ ra, vẫn là $\frac1x$:

$$\frac1{x(x^2+1)}-\frac1x=\frac{1-(x^2+1)}{x(x^2+1)}=-\frac x{x^2+1}.$$

Lại gặp người quen: $x$ là một nửa đạo hàm của $x^2+1$, nên dụng cụ là $\frac12\ln(x^2+1)$. Từ $1$ đến $2$ mét, hóa đơn là $\ln2-\frac12\ln\frac52\approx0{,}235$. Còn nếu trên tử là một con số trơn thì $\frac1{x^2+1}$ mở bằng $\arctan x$. Với bên trong là $\frac{x+1}2$, món ấy mở được cả $\frac2{(x+1)^2+4}$ và cho ra $\arctan\frac{x+1}2$.

![Hình 5. Đường cong x² − 1 đi qua 0 ở hai chỗ, và tách được ở đó. Đường cong x² + 1 nằm hẳn phía trên 0.](figs/05-vi.svg)

Liệu có mẫu nào khó hơn nữa không? Không. Đa thức nào cũng là tích của các thừa số bậc nhất và các tam thức bậc hai không có nghiệm như trên. Đây là một định lý sâu về đa thức, ở đây ta tạm công nhận. Tam thức không có nghiệm cũng có thể lặp lại hai lần hay nhiều hơn. Khi ấy mỗi lũy thừa có một mảnh, giống như vết dán hai lần, nhưng ở đây ta không mở tờ phiếu nào như thế.

## Khi bậc của tử quá cao

Tờ phiếu cuối cùng trông hiền lành: $\frac{x^2}{x^2-1}$. Alice lần lượt che $x-1$ rồi $x+1$, đọc được $\frac12$ và $-\frac12$. Cô thử lại hai mảnh ấy ở ba chỗ. Chẳng hạn tại $x=3$ ta có $\frac14-\frac18=\frac18$.

| $x$ | hai mảnh | tờ phiếu | còn thiếu |
|---|---:|---:|---:|
| $3$ | $\frac18$ | $\frac98$ | $1$ |
| $10$ | $\frac1{99}$ | $\frac{100}{99}$ | $1$ |
| $-7$ | $\frac1{48}$ | $\frac{49}{48}$ | $1$ |

Vì sao lần nào cũng thiếu đúng số $1$ ấy? Ta đi ra thật xa. Mảnh nào cũng có một con số ở tử và một thứ rất lớn ở mẫu, nên các mảnh tiến về $0$. Vậy mà $\frac{x^2}{x^2-1}$ lại tiến đến $1$. Tổng của những mảnh như thế không thể làm được điều này. Lại là điều kiện lúc nãy: bậc của tử phải nhỏ hơn bậc của mẫu, mà ở đây cả hai cùng bậc hai. Vậy phải chia trước, giống như viết $\frac98=1+\frac18$:

$$\frac{x^2}{x^2-1}=1+\frac1{x^2-1}=1+\frac{1/2}{x-1}-\frac{1/2}{x+1}.$$

Phần nguyên là một đa thức, ngăn kéo mở được ngay.

![Hình 6. Ra xa, các mảnh chìm dần về 0 còn phân thức tiến đến 1. Phần thiếu là số 1 có được khi chia trước.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ tờ phiếu đến dụng cụ. Nhìn mẫu là biết có những mảnh nào.](figs/07-vi.svg)

::: {.verse}
**Cách đập một chiếc bình**

| Chia cho tử thấp trước tiên,
| Rồi tìm chỗ mẫu hóa nên số không.
| Vết đơn một mảnh là xong,
| Vết đôi hai mảnh, đừng mong ít phần.
| Bình phương cộng một, xoay vần
| Tìm không ra vết, thì cần để nguyên.
:::

Giáo sư dán lại chiếc bình nâu, và từ đó trong vết dán có thêm dấu ngón cái của ông. Bác đào giếng đã cầm lên tờ phiếu tiếp theo: $\sqrt{1-x^2}$. Ở đây chẳng có gì để tách, cạnh căn cũng không có bạn nào đi kèm. Bác kéo ngăn thứ ba, và từ dưới đống dụng cụ thẳng bác lôi ra một cái tròn. Dụng cụ tròn thì làm được gì, khi dưới căn là một bình phương?

## Bí mật toán học

> **Tách thành phân thức đơn giản.** Cho $P$ và $Q$ là hai đa thức hệ số thực, bậc của $P$ nhỏ hơn bậc của $Q$. Khi đó $\frac PQ$ là tổng của các mảnh sau, theo một cách duy nhất:
>
> - Ứng với thừa số $(x-r)^m$ của $Q$ có các mảnh $\frac{c_1}{x-r}+\frac{c_2}{(x-r)^2}+\cdots+\frac{c_m}{(x-r)^m}$.
> - Ứng với thừa số $(x^2+px+q)^m$ không có nghiệm thực có các mảnh $\frac{b_1x+c_1}{x^2+px+q}+\cdots+\frac{b_mx+c_m}{(x^2+px+q)^m}$.
>
> **Quy tắc che.** Nếu $x-r$ có mặt trong $Q$ đúng một lần thì con số của mảnh ấy là giá trị của $\frac PQ$ tại $x=r$ sau khi đã che thừa số $x-r$.
>
> Nếu bậc của $P$ không nhỏ hơn thì chia trước. Mảnh nào cũng lấy được tích phân bằng logarit, lũy thừa và hàm $\arctan$.
>
> **Tạm công nhận.** Mọi đa thức hệ số thực đều là tích của các thừa số như trên. Câu chuyện chỉ ra cách tách khi các thừa số bậc nhất khác nhau, và qua ví dụ với hai loại còn lại. Trường hợp tổng quát, cùng dụng cụ cho lũy thừa cao của một tam thức không có nghiệm, ở đây cũng tạm công nhận.

Các ký hiệu $c_1$, $c_2$ chỉ là tên gọi: "số thứ nhất", "số thứ hai". Nghiệm thực là một số trên trục số làm cho đa thức bằng $0$. Khi lấy tích phân của phân thức, ta phải ở yên một phía của mỗi vết dán, chẳng hạn từ $2$ đến $4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Các mảnh | Chiếc bình vỡ theo lớp keo cũ | Mảnh nào cũng có dụng cụ ở ngăn trên cùng |
| Quy tắc che | Ngón cái đè lên thừa số | Đọc con số của một mảnh trong một dòng |
| Nhấc một mảnh ra | Thừa số có ở cả tử lẫn mẫu | Hiểu vì sao bao giờ cũng có mảnh |
| Dán hai lần | $1-\frac12-\frac14=\frac14$ | Mỗi lũy thừa một mảnh |
| Không có nghiệm | Ngón cái không có chỗ ấn | $\ln$ và $\arctan$ của $x^2+1$ |
| Chia trước | Đường cong nằm thấp hơn đúng $1$ | Khi bậc của tử không nhỏ hơn |

## Thử nghĩ xem

1. Hãy tách $\frac1{(x-2)(x-5)}$. Tích phân của nó từ $6$ đến $8$ bằng bao nhiêu?
2. $\frac{x^3}{x^2-1}$ gồm những mảnh nào? Ra thật xa thì nó giống cái gì?
3. Mẫu của $\frac{x+3}{x^2+2x+5}$ là $(x+1)^2+4$ nên không có nghiệm. Hãy tách tử thành $(x+1)+2$ rồi tính tích phân từ $-1$ đến $1$.

::: {.answers}
**Lời giải.** 1. Che rồi thay số, ta được $\frac1{2-5}=-\frac13$ tại $2$ và $\frac1{5-2}=\frac13$ tại $5$. Với $x>5$, một nguyên hàm là $\frac13\ln\frac{x-5}{x-2}$, và tích phân bằng $\frac13(\ln\frac12-\ln\frac14)=\frac13\ln2\approx0{,}231$. 2. Chia trước được $x+\frac x{x^2-1}$, rồi che để tách phần thứ hai thành $\frac{1/2}{x-1}+\frac{1/2}{x+1}$. Ra xa, nó giống đường thẳng $x$. 3. Phần đầu cho $\frac12\ln((x+1)^2+4)$, phần sau cho $\arctan\frac{x+1}2$. Tổng cộng là $\frac12\ln2+\frac\pi4\approx1{,}132$.
:::

## Ghi chú lịch sử

**Đa thức mà Leibniz tưởng không tách được.** Năm 1702, Leibniz khẳng định $x^4+t^4$ không bao giờ viết được thành tích của hai thừa số thực bậc hai. Giả sử ông đúng thì danh sách các mảnh của chúng ta còn thiếu. Ông không nhận ra rằng căn bậc hai của $\sqrt{-1}$ cũng viết được bằng $\sqrt{-1}$ và các số thông thường. Năm 1742, trong thư từ với Nicolaus Bernoulli và Goldbach, Euler chỉ ra rằng ví dụ ấy sai. Năm 1746, d'Alembert là người đầu tiên nghiêm túc thử chứng minh rằng mọi đa thức hệ số thực đều tách được. Còn ví dụ của Leibniz thì tách thành $x^2+\sqrt2\,xt+t^2$ và $x^2-\sqrt2\,xt+t^2$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The fundamental theorem of algebra", MacTutor.*
