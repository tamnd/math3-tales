---
title: Về lâu dài ai thắng
form: 2
quote: "Dẫn đầu lúc ăn sáng chỉ chứng tỏ một điều: người ấy đã ăn sáng."
by: "Trọng tài cuộc đua thuyền ở cảng, miệng vẫn còn đầy bánh"
---

Đúng tám giờ sáng, bác hoa tiêu nổ súng, bắn trượt con hải âu, và cuộc đua thuyền bắt đầu. Có năm chiếc dự thi mà không chiếc nào có thủy thủ, vì trong cuộc đua này, kẻ thi với nhau là các cách làm việc. Mỗi chiếc có một quy tắc viết trên cánh buồm. Quy tắc ấy cho biết một cách làm việc tốn bao nhiêu công khi có $n$ thứ phải làm, và sau $n$ phút, chiếc thuyền phải cách vạch xuất phát đúng bấy nhiêu mét.

| Thuyền | Quy tắc trên buồm | Số mét sau $n$ phút |
|---|---|---|
| Bền Bỉ | mỗi phút đi 240 mét | $240n$ |
| Bình Phương | lấy số phút nhân với chính nó | $n^2$ |
| Gấp Đôi | xuất phát trước vạch một mét, cứ một khắc lại xa gấp đôi | $2^{n/15}$ |
| Ốc Sên | mỗi khi số phút tăng gấp đôi thì đi thêm một mét | $\log_2n$ |
| Mệt Lử | phút đầu đi một mét, phút thứ hai nửa mét, phút thứ ba một phần ba mét, cứ thế | $1+\frac12+\frac13+\dots+\frac1n$ |

"Khỏi cần đợi đến cuối," Oliver bảo lúc chín giờ. "Bền Bỉ thắng rồi."

## Một buổi sáng dài

Cậu nói thế cũng có lý. Lúc chín giờ, Bền Bỉ đã đi hơn 14 kilômét, còn Bình Phương chưa được 4. Gấp Đôi mới đi 16 mét. Ốc Sên và Mệt Lử thì đứng trên bến lấy mái chèo với vẫn tới.

| Giờ | Bền Bỉ | Bình Phương | Gấp Đôi |
|---|---:|---:|---:|
| 8 giờ | 0 | 0 | 1 |
| 9 giờ | 14 400 | 3600 | 16 |
| 10 giờ | 28 800 | 14 400 | 256 |
| 11 giờ | 43 200 | 32 400 | 4096 |
| 12 giờ | 57 600 | 57 600 | 65 536 |
| 13 giờ | 72 000 | 90 000 | 1 048 576 |
| 14 giờ | 86 400 | 129 600 | 16 777 216 |

Bền Bỉ dẫn đầu suốt cả buổi sáng. Mười hai giờ kém ba phút, Gấp Đôi vượt qua, và đúng giữa trưa thì Bình Phương đuổi kịp. Một giờ chiều, Bền Bỉ đứng cuối trong ba chiếc, và từ đó không bao giờ lên lại được nữa.

![Hình 1. Ba chiếc thuyền nhanh, từ lúc xuất phát đến quá trưa một chút.](figs/01-vi.svg)

![Hình 2. Vẫn ba chiếc ấy lúc một giờ chiều, vẽ đúng tỉ lệ.](figs/02-vi.svg)

Ba giờ mười lăm phút chiều, Gấp Đôi đã cách bến hơn 536 000 kilômét, xa hơn cả Mặt Trăng. Bác hoa tiêu ghi vào sổ cảng ba chữ "khuất tầm mắt", và nhất định không chịu đi kéo thuyền về.

::: {.verse}
**Bền Bỉ**

| Chín giờ, xa tít tắp,
| Mười giờ, vẫn dẫn đầu.
| Quá trưa ngoảnh nhìn lại,
| Bền Bỉ đã về sau.
|
| Mỗi phút thêm đều đặn,
| Thua kẻ biết nhân lên.
| Chuông trưa còn chưa điểm,
| Xin đừng vội ghi tên.
:::

## Thêm một phút nữa

Đó là may rủi, hay nhất định phải thế? Giữa Bình Phương và Bền Bỉ thì lý do rất ngắn. Bình Phương đi $n$ lần $n$ mét, Bền Bỉ đi 240 lần $n$ mét. Hễ $n$ lớn hơn 240 là Bình Phương ở phía trước.

Giữa một phép gấp đôi và một lũy thừa thì không đơn giản như vậy. Hãy cho $2^n$ đua với $n^3$: một thuyền mỗi phút xa gấp đôi, một thuyền đi theo lập phương. Sau chín phút, lập phương còn dẫn khá xa, 729 mét so với 512. Sau mười phút là 1000 so với 1024. Để thấy lập phương không bao giờ quay lại phía trước được, Alice hỏi thêm một phút nữa thì mỗi bên ra sao. Phép gấp đôi thì lúc nào cũng nhân quãng đường với 2. Còn lập phương đi từ $n^3$ đến $(n+1)^3$, nên quãng đường được nhân với

$$\left(\frac{n+1}n\right)^3=\left(1+\frac1n\right)^3$$

Từ phút 3 sang phút 4, hệ số này khoảng 2,37. Từ phút 10 sang phút 11, hệ số là $1{,}1^3=1{,}331$, rồi cứ nhỏ dần, vì $\frac1n$ nhỏ dần. Vậy từ phút thứ mười trở đi, mỗi phút phép gấp đôi lại lợi thêm so với lập phương, ít nhất $2:1{,}331$ lần, tức là hơn 1,5 lần. Khoảng dẫn trước mà cứ được nhân với 1,5 mãi thì muốn lớn bao nhiêu cũng có.

![Hình 3. Hệ số của thêm một phút. Với phép gấp đôi thì luôn là 2, với lập phương thì giảm dần về 1.](figs/03-vi.svg)

Lý do ấy không cần đến số 3. Lũy thừa bậc mười $n^{10}$ dẫn trước $2^n$ rất lâu, nhưng hệ số $\left(1+\frac1n\right)^{10}$ cũng giảm dần về 1. Hệ số ấy vừa xuống dưới 2 là khoảng cách bắt đầu tan, đến $n=59$ thì hết. Số 2 cũng không cần. Một chiếc thuyền mỗi phút chỉ thêm được một phần trăm quãng đường thì có hệ số 1,01, và về lâu dài vẫn thắng mọi lũy thừa.

Nếu thương của $f(n)$ và $g(n)$ xuống dưới mọi số dương, dù nhỏ đến đâu, và từ một chỗ nào đó thì ở hẳn bên dưới, ta nói $g$ **lớn nhanh hơn** $f$. Nhân thêm một hệ số thật to vào $f$ chỉ làm cho trận thua đến muộn hơn, chứ không tránh được.

## Còn ai nhanh hơn nữa?

Cơ số cố định cũng có kẻ thắng được. Tích $n!=1\cdot2\cdot3\cdots n$ đến phút thứ $n$ thì được nhân với $n$. Ở phút 3, số ấy đã hơn 2, ở phút 101 đã hơn 100, nên cuối cùng $n!$ bỏ lại cả $2^n$ lẫn $100^n$. Còn $n^n$ thì nhanh hơn nữa, vì trong $n!$ các thừa số là $1,2,\dots,n$, còn trong $n^n$ thừa số nào cũng là $n$. Chỉ riêng thừa số đầu tiên đã làm cho thương $\frac{n!}{n^n}$ không quá $\frac1n$.

![Hình 4. Với $n=100$, mỗi loại có bao nhiêu chữ số.](figs/04-vi.svg)

Đối với công việc thì điều đó có nghĩa gì? Hãy lấy một máy tính mỗi giây làm được một tỉ bước. Trong bảng, "ns" là một phần tỉ giây.

| Số bước | $n=10$ | $n=100$ | $n=1000$ | $n=1\,000\,000$ |
|---|---:|---:|---:|---:|
| $\log_2n$ | 3 ns | 7 ns | 10 ns | 20 ns |
| $n\log_2n$ | 33 ns | 664 ns | 10 000 ns | 0,02 giây |
| $n^2$ | 100 ns | 10 000 ns | 0,001 giây | 17 phút |
| $n^3$ | 1000 ns | 0,001 giây | 1 giây | 32 năm |
| $2^n$ | 1000 ns | $4\cdot10^{13}$ năm | lâu hơn nhiều | lâu hơn nhiều |

Với mười thứ, cách nào cũng xong trước khi bạn kịp chớp mắt. Với một trăm thứ thì dù máy tính nhanh gấp một nghìn lần, $2^n$ bước vẫn mất $4\cdot10^{10}$ năm.

## Hai chiếc gần như đứng yên

Chiều tối, Ốc Sên vẫn còn trong cảng. Sau 240 phút, chiếc thuyền ấy đi được 7,9 mét, và phải đến phút 256 mới đủ 8 mét. Đem nhật ký của Ốc Sên đọc ngược lại thì gặp đúng cuộc đua ban sáng. Khi số phút là $n=2^m$, Ốc Sên đã đi $m$ mét. Vậy số phút so với số mét chính là một phép gấp đôi so với $m$, và ta đã biết ai thắng. Lấy lũy thừa của Ốc Sên cũng thế: $m^k$ thua $2^m$, nên $(\log_2n)^k$ lớn chậm hơn $n$, với mọi $k$.

![Hình 5. Mỗi khi số phút tăng gấp đôi, Ốc Sên đi thêm một mét.](figs/05-vi.svg)

Nếu mỗi khi số phút tăng gấp mười Ốc Sên mới đi thêm một mét thì đó là logarit cơ số 10. Muốn một số lớn gấp mười thì lúc nào cũng cần khoảng 3,32 lần gấp đôi. Vậy hai con ốc sên chỉ khác nhau ở hệ số 3,32, ngoài ra không khác gì, và trong $O(\log n)$ người ta bỏ luôn cơ số.

Thế còn Mệt Lử? Mỗi phút chiếc này nhích ít dần, muốn ít bao nhiêu cũng có, và Oliver tin chắc đến một lúc nào đó thì thôi hẳn. Alice gom những quãng ấy thành từng bó.

$$1+\frac12+\underbrace{\frac13+\frac14}_{2\text{ phần}}+\underbrace{\frac15+\frac16+\frac17+\frac18}_{4\text{ phần}}+\dots$$

Trong bó đầu, mỗi phần ít nhất là $\frac14$, và có 2 phần. Trong bó sau, mỗi phần ít nhất là $\frac18$, và có 4 phần. Vậy bó nào cũng được ít nhất nửa mét, và mỗi khi số phút tăng gấp đôi lại đầy thêm một bó. Mệt Lử không bao giờ dừng. Nhưng cũng không bó nào được quá một mét, vì chẳng hạn trong bó 4 phần, mỗi phần không quá $\frac14$. Vậy Mệt Lử luôn đi được ít nhất nửa quãng đường của Ốc Sên, và không bao giờ xa hơn Ốc Sên quá một mét. Đó là $\Theta(\log n)$.

![Hình 6. Những bó quãng đường của Mệt Lử. Mỗi bó được ít nhất nửa mét và không quá một mét.](figs/06-vi.svg)

## Giải thưởng

Oliver đã đánh bóng chiếc cúp để trao cho Gấp Đôi. Bác hoa tiêu cầm lấy cúp từ tay cậu rồi chèo bốn nhịp, đến chỗ Ốc Sên. Chẳng lẽ không ai đọc trang đầu của thể lệ? Một mét là một bước công việc. Ai đến trưa mà đã đi xa là người có nhiều việc phải làm.

Thế là chiếc thuyền thắng cuộc gần như chưa rời bến. Mệt Lử được huy chương bạc, vì nếu không kể hệ số thì cũng giỏi ngang như thế.

## Con đường đã đi

![Hình 7. Từ buổi sáng dài đến giải thưởng.](figs/07-vi.svg)

::: {.verse}
**Theo thứ tự**

| Logarit chậm nhất đoàn,
| Rồi $n$, rồi đến lan man lũy thừa.
| Gấp đôi thong thả, đến trưa
| Vượt qua tất cả, chẳng chừa một ai.
| Thuyền xa là việc còn dài,
| Ốc Sên sát bến, cúp cài trên khoang.
:::

Trên đường về, Alice nghĩ đến cuốn sổ thứ hai trong ngăn kéo dưới cùng. Có cuốn sổ ấy thì mỗi lần tìm chỉ mất mười lần nhìn thay vì một nghìn. Nhưng trước đó phải có người xếp một nghìn chiếc thuyền vào thứ tự. Việc ấy tốn bao nhiêu?

## Bí mật toán học

> $g$ **lớn nhanh hơn** $f$ nếu $\dfrac{f(n)}{g(n)}$ gần 0 bao nhiêu cũng được, và với mọi $n$ đủ lớn thì ở luôn gần như thế. Khi đó $f(n)=O(g(n))$, còn $g(n)$ không phải là $O(f(n))$.
>
> **Thứ tự:** mỗi hàm lớn nhanh hơn hàm đứng trước:
> $$\log_2n,\quad n,\quad n\log_2n,\quad n^2,\quad n^3,\quad2^n,\quad3^n,\quad n!,\quad n^n$$
>
> **Gấp đôi thắng lũy thừa:** mọi $c^n$ với $c>1$ lớn nhanh hơn mọi lũy thừa $n^k$. Và $n$ lớn nhanh hơn mọi lũy thừa của $\log_2n$.
>
> **Logarit** theo hai cơ số chỉ khác nhau một hệ số.
>
> **Số điều hòa:** $H_n=1+\frac12+\dots+\frac1n=\Theta(\log n)$.
>
> **Giai thừa:** $\log_2n!=\Theta(n\log n)$.

Cách đọc các ký hiệu: $n!$ đọc là "n giai thừa", tích của mọi số nguyên từ 1 đến $n$. Dòng cuối có một lý do ngắn. Logarit biến tích $n!$ thành tổng của $n$ phần, không phần nào quá $\log_2n$, nên $n\log_2n$ là nắp. Có ít nhất $\frac n2$ thừa số không nhỏ hơn $\frac n2$, nên $\frac n2\log_2\frac n2$ là sàn. Với $H_n$, giải tích cho một kết quả sát hơn mà ở đây ta tạm tin: $H_n$ nằm giữa $\ln(n+1)$ và $1+\ln n$, trong đó $\ln$ là logarit cơ số $e\approx2{,}718$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lớn nhanh hơn | Bền Bỉ lúc một giờ chiều | Đánh giá cách làm khi $n$ lớn |
| Hệ số của thêm một phút | 2 so với 1,331 | Chứng minh ai thắng |
| Logarit | Ốc Sên và số phút gấp đôi | Kiểu lớn lên rẻ nhất ở đây |
| Số điều hòa | Mệt Lử không bao giờ dừng | Cho việc bị chia cho 1, 2, 3 và cứ thế |
| Giai thừa | Mỗi phút thêm một thừa số lớn hơn | Biết lúc nào nên thôi thử mọi thứ tự |

## Thử nghĩ xem

1. Hãy xếp theo thứ tự lớn nhanh dần: $n^2$, $1{,}01^n$, $n^{100}$, $\log_2n$, $n!$.
2. Một máy tính mỗi giây làm được một tỉ bước. Muốn xong $n^2$ bước trong một giây thì $n$ lớn nhất là bao nhiêu? Còn với $2^n$ bước?
3. $2^{\log_2n}$ bằng $n$. Thế $2^{\log_4n}$ bằng bao nhiêu? Ở đây có được bỏ cơ số của logarit không?

::: {.answers}
**Lời giải.** 1. $\log_2n$, $n^2$, $n^{100}$, $1{,}01^n$, $n!$. 2. Đến 31 622, vì $31\,622^2$ chỉ kém một tỉ một chút. Với $2^n$ thì chỉ đến 29, vì $2^{30}$ đã hơn một tỉ. 3. Vì $4=2^2$ nên $\log_4n$ bằng một nửa $\log_2n$, do đó $2^{\log_4n}=\sqrt n$. Ở trên số mũ thì cơ số có ý nghĩa: một hệ số trong số mũ biến $n$ thành một lũy thừa khác.
:::

## Ghi chú lịch sử

**Cuộc đua giữa người và bánh mì.** Năm 1798, Thomas Malthus công bố một cuộc đua thuộc loại này. Ông viết rằng nếu không có gì cản trở thì cứ 25 năm số người lại gấp đôi, trong khi lương thực mỗi lần chỉ tăng thêm một lượng như nhau. Ông lấy nước Anh có 7 triệu người và đủ thức ăn cho ngần ấy người. Sau 25 năm, cả hai đều thành 14 triệu. Sau một trăm năm sẽ có 112 triệu người, mà lương thực chỉ đủ cho 35 triệu, nên 77 triệu người không có gì ăn. Đó là một phép tính bắt đầu bằng chữ "nếu", và Malthus viết tiếp để hỏi xem điều gì đã cản số người lại.

*Nguồn: T. R. Malthus, An Essay on the Principle of Population, London 1798, Project Gutenberg, sách số 4239.*
