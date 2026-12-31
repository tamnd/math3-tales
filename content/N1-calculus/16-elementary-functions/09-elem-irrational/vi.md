---
title: Hai con số không có phân số
form: 2
quote: "Chắc chắn là ngăn kế tiếp đấy, mời mở thử xem."
by: "Cái tủ, với bất cứ ai đi ngang"
---

Trong ngăn số 71, Oliver tìm được một ống nối bằng đồng gần như vừa khít.

Đơn đặt hàng ghi: một ống dài $e$ và một ống dài $\pi$, tính bằng đềximét. Trong ngăn số 7 của cái tủ cao có các ống dài một phần bảy, hai phần bảy, ba phần bảy, cứ thế mãi, trong ngăn 71 cũng vậy, nhưng là phần bảy mươi mốt. Ở mỗi ngăn, cậu chọn ống gần đúng nhất rồi đo bằng cây thước chính xác nhất của bác thợ. Đây là những ống khá nhất:

| Ngăn | Gần $e$ nhất | Sai số | Ngăn | Gần $\pi$ nhất | Sai số |
|---:|---:|---:|---:|---:|---:|
| 7 | $\frac{19}7$ | ngắn 0,0040 | 7 | $\frac{22}7$ | dài 0,0013 |
| 32 | $\frac{87}{32}$ | dài 0,0005 | 106 | $\frac{333}{106}$ | ngắn 0,00008 |
| 71 | $\frac{193}{71}$ | dài 0,00003 | 113 | $\frac{355}{113}$ | dài 0,0000003 |

Lắp vào đường ống thật thì ngăn 113 đã quá tốt rồi. Nhưng trong đơn có chữ *đúng*, gạch chân hai lần.

![Hình 1. Cái tủ. Ngăn q đựng các độ dài có mẫu số q. Những ống khá nhất càng lúc càng gần e, mà không ống nào vừa.](figs/01-vi.svg)

"Vậy tớ sang ngăn 114," Oliver nói. Alice nắm tay áo cậu giữ lại. Số nằm trong một ngăn nào đó gọi là **số hữu tỉ**, số không nằm trong ngăn nào gọi là **số vô tỉ**. Nếu $e$ là số vô tỉ thì Oliver có đi dọc cái tủ đến lúc già cũng chỉ báo về được mỗi câu "vẫn chưa". Mở từng ngăn thì không bao giờ biết được rằng mọi ngăn còn lại cũng sai. Phải nói được điều gì đó về một ngăn kéo mà không cần mở ra.

## Ngăn số 6, vẫn đóng

Ta lấy một ngăn chưa ai ngó vào, số 6 chẳng hạn, và giả sử $e$ nằm trong đó. Khi ấy $e=\frac p6$ với $p$ là số nguyên. Nhân với $6!=720$ thì $720\,e=120\,p$ là số nguyên.

Nhưng ta còn biết $e$ từ vòi thứ nhất nữa. Hãy nhân từng ống với 720:

| Ống | $\frac1{0!}$ | $\frac1{1!}$ | $\frac1{2!}$ | $\frac1{3!}$ | $\frac1{4!}$ | $\frac1{5!}$ | $\frac1{6!}$ | phần còn lại |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| nhân 720 | 720 | 720 | 360 | 120 | 30 | 6 | 1 | $R$ |

Đến ống số 6 thì tất cả đều nguyên, cộng lại là 1957. Vậy $R=720\,e-1957$ cũng phải là số nguyên. Số này lớn bao nhiêu? Phần còn lại bắt đầu từ ống số 7:

$$
R=\frac17+\frac1{7\cdot8}+\frac1{7\cdot8\cdot9}+\cdots<\frac17+\frac1{7^2}+\frac1{7^3}+\cdots=\frac16 .
$$

Bước cuối là tổng của chuỗi hình học ở Chương 4. Mọi mảnh đều dương. Vậy $R$ là một số nguyên lớn hơn 0 và nhỏ hơn $\frac16$. Không có số nào như thế. Ngăn số 6 không chứa $e$, và ta chưa hề đụng đến tay nắm.

![Hình 2. Nếu e nằm trong ngăn 6 thì phải có một số nguyên đứng trong mẩu màu cam nhỏ xíu ở giữa 0 và 1/6.](figs/02-vi.svg)

Ta có dùng điều gì riêng của số 6 không? Với ngăn $q$ thì nhân với $q!$. Các ống đến số $q$ trở thành số nguyên, phần còn lại lớn hơn 0 và nhỏ hơn $\frac1q$. Vẫn là chỗ không ai đứng được ấy, với ngăn 7, ngăn 71 và mọi ngăn mà người ta còn đóng thêm. Một lập luận đã khóa tất cả: *$e$ là số vô tỉ.*

Oliver ngồi phịch xuống sàn. Cậu bảo hiếm khi nào cậu mừng vì một phép chứng minh đến thế.

::: {.verse}
**Hết ngăn này đến ngăn khác**

| Đến ngăn số bảy suýt vừa,
| Ba mươi hai, vẫn còn thừa một ly.
| Bảy mươi mốt, lại mở đi:
| Vẫn dư một chút, lấy gì mà đo!
|
| Đi hoài mỏi cẳng, mỏi giò,
| Ngăn sau ngăn trước, vẫn mò tìm thôi.
| Số nguyên mắc kẹt đây rồi:
| Giữa không và một. Về ngồi nghỉ chân.
:::

## Chiếc vòng giữa hai hàng

Còn $\pi$ thì sao? Trước hết phải biết số này cho chắc, mà không dựa vào một bảng số ai đó in sẵn. Khi thời gian còn ngắn, bánh xà phòng ở thấp hơn số phút đã trôi qua, còn vết dây trên cọc thì ở cao hơn:

$$
\sin x<x<\tan x\qquad\text{với }0<x<\tfrac\pi2 .
$$

Tại 0, cả ba đều bằng 0. Độ dốc của $x-\sin x$ là $1-\cos x$, của $\tan x-x$ là $\tan^2x$. Trên quãng này cả hai đều dương, nên hai hiệu ấy cứ lớn lên. Bây giờ thay $x=\frac\pi n$ rồi nhân với $n$:

$$
n\sin\frac\pi n<\pi<n\tan\frac\pi n .
$$

Trong hình, $\pi$ là một nửa chiếc vòng đồng bán kính 1. Bên trong là một hàng $n$ thanh thẳng, bên ngoài là một hàng nữa, và hai số kia là nửa độ dài của hai hàng ấy. (Độ dài của chiếc vòng tròn nằm ở giữa: điều này ta tạm tin cho đến N2. Bất đẳng thức thì không cần đến điều ấy.) Với $n=6$ thì sin bằng $\frac12$, còn đi từ $n$ lên $2n$ thì chỉ cần căn bậc hai, như phần bí mật sẽ cho thấy.

| $n$ | $n\sin\frac\pi n$ | $n\tan\frac\pi n$ | Khoảng hở |
|---:|---:|---:|---:|
| 6 | 3,0000 | 3,4641 | 0,4641 |
| 12 | 3,1058 | 3,2154 | 0,1096 |
| 24 | 3,1326 | 3,1597 | 0,0270 |
| 48 | 3,1394 | 3,1461 | 0,0067 |
| 96 | 3,1410 | 3,1427 | 0,0017 |

![Hình 3. Chiếc vòng ở giữa hàng sáu thanh bên trong và hàng sáu thanh bên ngoài. Với mười hai thanh thì gần như hết chỗ hở.](figs/03-vi.svg)

Mỗi lần gấp đôi số thanh, khoảng hở còn chừng một phần tư. Hàng cuối của bảng đã chứng minh được một điều: $\frac{22}7=3{,}14286$ lớn hơn 3,14272, vậy $\frac{22}7$ *không phải* là $\pi$. Nhưng $\frac{355}{113}$ vẫn ngồi trong khoảng hở, và nếu ta khép hẹp nữa thì lại có phân số khác ngồi vào đó. Cái bẫy kiểu này khóa hết ngăn này đến ngăn khác, nhưng không bao giờ khóa được tất cả.

## Ngăn cuối cùng

Có dùng giai thừa được như với $e$ không? Đem tổng chậm chạp của buổi tối cưa xu nhân với một giai thừa thì phần còn lại chẳng hề nhỏ đi, mà lớn lên khủng khiếp. Mẹo ấy cần một tổng thu nhỏ nhanh hơn giai thừa lớn lên, và với $\pi$ thì ta không có tổng nào như vậy.

Dù thế, ý tưởng vẫn cứu được. Ta cần một số mà nếu $\pi$ nằm trong một ngăn thì bắt buộc phải nguyên, nhưng lại nằm giữa 0 và 1. Với sợi dây trên cọc, ta đã gặp $\pi$ trong một diện tích, vậy hãy tìm số ấy trong các diện tích. Giả sử $\pi=\frac ab$. Với mỗi $n$, ta lấy diện tích từ 0 đến $\pi$ dưới đường cong

$$
\frac{x^n(a-bx)^n}{n!}\,\sin x .
$$

Với $n=1$, diện tích này là $4b$. Với $n=2$ là $24b^2-2a^2$. Cả hai đều nguyên, và cứ thế tiếp tục: nếu $\pi$ bằng $\frac ab$ thì diện tích nào cũng nguyên. Lí do được tính kĩ trong phần bí mật, ở đây ta cứ mang theo đã. Mặt khác, đường cong nằm trên trục, nên diện tích là số dương. Vậy diện tích lớn bao nhiêu? Bảng dưới đây dùng đường cong thật với $b=7$, như thể ngăn 7 là ngăn đúng:

| $n$ | 1 | 2 | 10 | 30 | 40 | 45 |
|---|---:|---:|---:|---:|---:|---:|
| diện tích | 28 | 208,8 | 523 843 | 24 476 | 16,4 | 0,16 |

Ngay số 208,8 đã tố cáo ngăn 7, vì số này không nguyên. Nhưng ta muốn khóa mọi ngăn, mà chẳng ai kiểm tra nổi các chữ số thập phân cho tất cả. Vậy hãy nhìn xa hơn về bên phải. Lúc đầu diện tích lớn lên đến phát hoảng. Đi từ một $n$ đến số tiếp theo, ta nhân với một số có trần rồi chia cho $n$, và rốt cuộc $n!$ thắng. Đến $n=45$ thì diện tích là 0,16. Một lần nữa phải có một số nguyên đứng giữa 0 và 1! Với ngăn khác thì có thể phải đi xa hơn, nhưng luôn có một $n$ mà ở đó diện tích đã tụt xuống dưới 1. Vậy *$\pi$ là số vô tỉ.*

![Hình 4. Các đường cong với n = 1, 2, 4, 6, vẽ với b = 1. Lúc đầu chúng cao lên, rồi giai thừa ép chúng xuống.](figs/04-vi.svg)

Bác thợ giở trang ghi món nợ. Cầm cưa thì chỉ cắt được đồng xu thành từng mảnh, mà một số hữu hạn mảnh như thế cộng lại luôn là phân số. Vậy không ai trả được đúng $\pi$ đồng bằng những mảnh ấy. Bác gạch dấu hỏi, viết bên cạnh chữ "không bao giờ", rồi đưa Oliver một tờ biên nhận cho số tiền cậu đã trả.

![Hình 5. Diện tích của ngăn 7, trên thang mà mỗi bậc là một nghìn lần. Chỗ diện tích tụt xuống dưới 1 là chỗ ngăn kéo bị khóa.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Hai con đường khác nhau cùng dẫn đến một số nguyên nằm giữa 0 và 1. Chiếc vòng cho ta các chặn tốt của π, nhưng không nằm trên đường đến chứng minh.](figs/06-vi.svg)

Hai ống nối đành phải đem tiện, và được dành riêng một ngăn không ghi số. Rồi bác thợ rút cây bút chì để làm tính sau tai ra, viết các tên lên tường, vì giờ bác đã thấy tận mắt đường ống sau mỗi cái tên: exp và ln, sin và cos, tan và arctan, cosh và sinh. Bên dưới có một cái xô không. Vẽ một cái vòi có vô số ống thì dễ. Nhưng nếu ai đó cần một xô nước đúng đến một phần trăm lít thì phải mở bao nhiêu ống?

## Bí mật toán học

> **Định lí.** $e$ và $\pi$ là số vô tỉ: không có số nguyên $a$ và $b>0$ nào để $e=\frac ab$ hay $\pi=\frac ab$.
>
> **Các chặn.** Với $n\ge1$:
>
> $$
> \sum_{k=0}^n\frac1{k!}<e<\sum_{k=0}^n\frac1{k!}+\frac1{n!\,n}.
> $$
>
> Với $n\ge3$: $\;n\sin\frac\pi n<\pi<n\tan\frac\pi n$.

Cách đọc các ký hiệu: $n!$ đọc là "$n$ giai thừa", là tích $1\cdot2\cdots n$, với $0!=1$. $f''$ là đạo hàm của đạo hàm của $f$, còn $f^{(4)}$ là đạo hàm thứ tư trong dãy ấy.

**Từ $n$ lên $2n$.** Các quy tắc cộng thời gian cho $\sin3x=3\sin x-4\sin^3x$. Ba lần $\frac\pi6$ là một phần tư vòng, nên $s=\sin\frac\pi6$ thỏa mãn $3s-4s^3=1$, tức là $(2s-1)^2(s+1)=0$. Vì $s$ dương nên $s=\frac12$. Sau đó cũng các quy tắc ấy cho:

$$
\cos\frac x2=\sqrt{\frac{1+\cos x}2},\qquad \sin\frac x2=\frac{\sin x}{2\cos\frac x2}.
$$

**Vì sao các diện tích đều nguyên.** Giả sử $\pi=\frac ab$ và viết $f(x)=\frac{x^n(a-bx)^n}{n!}$.

1. Nhân ra thì $f(x)=\frac1{n!}(c_nx^n+\cdots+c_{2n}x^{2n})$ với các số nguyên $c_k$. Đạo hàm thứ $k$ tại 0 là $\frac{k!}{n!}c_k$ khi $n\le k\le2n$, còn lại đều là 0. Vậy đạo hàm nào cũng nguyên. Vì $f(\pi-x)=f(x)$ nên các đạo hàm tại $\pi$ cũng nguyên.
2. Đặt $F=f-f''+f^{(4)}-\cdots\pm f^{(2n)}$. Khi ấy $F''+F=f$, vì mọi thứ khác triệt tiêu và đạo hàm tiếp theo là 0.
3. Đạo hàm của $F'\sin-F\cos$ là $F''\sin+F\sin=f\sin$. Vậy diện tích là

$$
\int_0^\pi f(x)\sin x\,dx=F(\pi)+F(0),
$$

một tổng của các số nguyên.

**Vì sao chúng nhỏ dần.** Ở giữa 0 và $\pi$, ta có $0<x(a-bx)\le M$ với một số $M$ nào đó. Vậy diện tích là số dương và nhiều nhất là $\frac{\pi M^n}{n!}$. Từ một $n$ sang số tiếp theo, chặn này được nhân với $\frac M{n+1}$, và thừa số ấy nhỏ hơn $\frac12$ ngay khi $n+1>2M$. Vậy chặn dần về 0 và tụt xuống dưới 1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số hữu tỉ | Một ống lấy từ ngăn kéo | Thương của hai số nguyên |
| "Vẫn chưa thấy" | Oliver trên đường đến ngăn 114 | Chẳng chứng minh được gì |
| Nguyên mà ở giữa 0 và 1 | Chỗ không ai đứng được | Khóa mọi ngăn cùng một lúc |
| $n\sin\frac\pi n<\pi<n\tan\frac\pi n$ | Chiếc vòng giữa hai hàng | Những chữ số chắc chắn của $\pi$ |
| Rốt cuộc $n!$ thắng | Đường cong bị ép xuống | Chứng minh cho $\pi$ |

## Thử nghĩ xem

1. Dùng các chặn với $n=6$ để chỉ ra $2{,}71805<e<2{,}71829$.
2. Lập luận dành cho $e$ có dùng được cho số $1+\frac12+\frac14+\frac18+\cdots$, tức là số 2, không? Lập luận gãy ở chỗ nào?
3. Số $e+1$ có vô tỉ không? Còn $e-e$? Có thể nói gì về tổng của hai số vô tỉ?

::: {.answers}
**Lời giải.** 1. Tổng đến $\frac1{6!}$ là $\frac{1957}{720}=2{,}718055\ldots$, còn $\frac1{720\cdot6}$ nhỏ hơn 0,00024. Cộng lại vẫn nhỏ hơn 2,71829. 2. Lập luận buộc phải gãy, vì 2 nằm trong ngăn số 1. Nhân với $2^n$ thì các số hạng đầu trở thành số nguyên, còn phần còn lại đúng bằng 1. Đó là một số nguyên đứng ở chỗ được phép đứng. Các số hạng nhỏ đi không đủ nhanh. 3. Nếu $e+1=\frac pq$ thì $e=\frac{p-q}q$ là phân số, vậy $e+1$ là số vô tỉ. Nhưng $e-e=0$ là số hữu tỉ. Vậy tổng của hai số vô tỉ có thể là số hữu tỉ, cũng có thể là số vô tỉ.
:::

## Ghi chú lịch sử

**Quần áo kì lạ.** Năm 1737, Leonhard Euler chứng minh $e$ là số vô tỉ. Với $\pi$ thì chừng ba mươi năm sau mới có chứng minh chặt chẽ đầu tiên, của Johann Heinrich Lambert ở Berlin. Ông chỉ ra rằng $\tan x$ là số vô tỉ với mỗi số hữu tỉ $x$ khác 0. Vì $\tan\frac\pi4=1$ nên $\frac\pi4$ không thể là số hữu tỉ. Ban đầu vua Frederick II không chịu nhận Lambert vào viện hàn lâm của mình, vì dáng vẻ khác thường, quần áo kì lạ và cách cư xử lập dị của ông. Cuối cùng ông vẫn được nhận, và chính ở đó ông đã trình bày bài viết về $\pi$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Johann Heinrich Lambert", MacTutor History of Mathematics, Đại học St Andrews.*

**Chín mươi sáu cạnh.** Archimedes tính với hàng bên trong và hàng bên ngoài đường tròn đến $n=96$, khi chưa có sin và chưa có số thập phân. Kết quả của ông là $\pi$ nằm giữa $3\frac{10}{71}$ và $3\frac17$. Ông không hề nói $\frac{22}7$ là $\pi$. Số vô tỉ vẫn có thể khá hiền lành: $\sqrt2$ là nghiệm của phương trình $x^2=2$. Năm 1882, Ferdinand von Lindemann chứng minh rằng $\pi$ không thuộc loại ấy. Số này không là nghiệm của phương trình nào chỉ ghép từ các lũy thừa của $x$ và các số nguyên.

*Nguồn: J. J. O'Connor và E. F. Robertson, "A history of Pi" và "Ferdinand von Lindemann", MacTutor History of Mathematics, Đại học St Andrews.*
