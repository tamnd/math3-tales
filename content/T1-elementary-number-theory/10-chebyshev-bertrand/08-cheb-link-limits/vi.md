---
title: Chừng ấy, hơn kém đôi chút
form: 2
quote: "Tôi có hứa là khoảng bốn mươi phút. Cứ thong thả, tôi vẫn đang nhừ dần đây."
by: "Nồi canh"
---

Trên thiệp của Oliver ghi "khoảng bảy giờ", và đúng bảy giờ thì có đúng một người khách. Những chiếc ghế còn lại suốt buổi tối mới lần lượt có người ngồi. Ai cũng cam đoan mình đến vào khoảng bảy giờ, và không ai nói dối.

::: {.verse}
**Khoảng bảy giờ**

| Bảy giờ, canh nóng, nến ngời,
| Alice ngồi đợi, chẳng người nào sang.
| Thắp đèn cho hết cả làng,
| Bà vào, chín rưỡi, vội vàng dựng thang.
|
| Mười giờ, chủ tiệc nghênh ngang:
| "Một năm, ba tiếng, muộn màng gì đâu!"
| Riêng mèo đúng hẹn, ngồi chầu.
| Trên bàn, đĩa cá còn đầu với xương.
:::

Oliver nói có lý, dù cậu chẳng còn cá mà ăn. Ba giờ là một phần tám của một ngày. So với một năm thì ba giờ chỉ là chừng 1/3000. Một thứ có đúng "khoảng" ấy hay không còn tùy ta lấy gì mà đo. Cả chương này kết thúc ở chữ "khoảng", mà đến giờ vẫn chưa ai nói chữ ấy nghĩa là gì.

![Hình 1. Ba giờ, đo bằng một ngày và bằng một năm. Trên thanh của một năm cũng có khúc ấy, nhưng mỏng quá không vẽ nổi.](figs/01-vi.svg)

## Hai cách gần bằng nhau

Muốn so hai số, ta có thể trừ hoặc chia. Với hai số cứ lớn mãi, chọn cách nào thì kết quả khác hẳn nhau. Lấy $x^2$, rồi đặt cạnh đó $x^2+x$:

| $x$ | $x^2$ | $x^2+x$ | Hiệu | Thương |
|---:|---:|---:|---:|---:|
| 10 | 100 | 110 | 10 | 1,1 |
| 100 | 10 000 | 10 100 | 100 | 1,01 |
| 1000 | 1 000 000 | 1 001 000 | 1000 | 1,001 |

Hiệu lớn lên mãi, thế mà thương cứ gần 1 thêm. Đặt cạnh một triệu thì 1000 chẳng nặng là bao.

Vì thế với những thứ lớn lên không giới hạn, người ta hỏi về thương. Hai hàm số $f$ và $g$ gọi là **tương đương tiệm cận**, viết $f(x)\sim g(x)$, nếu $f(x)/g(x)$ dần tới 1 khi $x$ lớn lên. "Dần tới 1" là một lời hứa có nghĩa chính xác. Bạn cứ nêu một sai số nhỏ tùy ý, một phần trăm hay một phần triệu. Sẽ có một mốc mà từ đó trở đi thương không bao giờ ra khỏi sai số ấy nữa. Lời hứa không cho biết mốc ấy ở đâu. Lời hứa cũng không nói gì về hiệu, và hiệu có thể lớn lên mãi.

## Hàng rào thì hứa ít hơn

Có một cách nói yếu hơn, và ta đã dùng mà chưa gọi tên. Ở truyện 10.4 có hai hàng rào: số nhà đến mốc $x$ nhiều nhất là một hằng số nhân với $x/\log x$, và ít nhất là một hằng số nhỏ hơn nhân với $x/\log x$. Người ta viết $f(x)=O(g(x))$ nếu từ một mốc nào đó trở đi, $f(x)$ không vượt quá một bội cố định của $g(x)$. Đó là chữ O lớn, đọc là "$f$ là ô lớn của $g$". (Dấu $=$ ở đây chỉ là thói quen.) Vậy một hàng rào nói rằng $\pi(x)=O(x/\log x)$. Hàng rào kia nói đúng câu ấy, với hai bên đổi chỗ cho nhau.

Hàng rào nói thật, nhưng hứa rất ít. Khi Oliver viết rằng đến mốc $x$ không có quá $x$ nhà, đó cũng là một chữ $O$: $\pi(x)=O(x)$.

Hay là hai hàng rào gộp lại thì thành một chữ "khoảng"? Đến đây người mộng du ở truyện 10.4 lại bước vào. Gọi $S(x)$ là lũy thừa lớn nhất của 2 không vượt quá $x$. Chẳng hạn $S(64)=64$, rồi $S$ đứng yên ở 64 cho đến mốc 127, và đến mốc 128 thì nhảy lên 128. Thương $S(x)/x$ không bao giờ quá 1 và luôn lớn hơn $\frac12$. Đó là hai hàng rào tốt. Nhưng ở mỗi lũy thừa của 2 thì thương bằng 1, còn ngay trước lũy thừa tiếp theo thì gần bằng $\frac12$. Cứ thế mà đi, không bao giờ ổn định.

![Hình 2. Người mộng du. Thương S(x)/x ở giữa hai hàng rào và không bao giờ dừng lại. Mỗi lần x gấp đôi được vẽ dài bằng nhau.](figs/02-vi.svg)

Vậy chỉ có hàng rào thì chưa có giới hạn. Chebyshev có hai hàng rào sát nhau hơn của ta nhiều, và ông biết rằng nếu thương của số nhà ổn định ở đâu đó thì chỉ có thể là ở 1. Nhưng suốt hơn bốn mươi năm, không ai loại trừ được khả năng thương ấy lắc từ bên này sang bên kia như $S(x)/x$.

## Người mộng du dừng chân

Năm 1896 Jacques Hadamard và Charles-Jean de la Vallée Poussin chứng minh, độc lập với nhau, rằng thương ấy có ổn định:

$$\pi(x)\sim\frac x{\log x}.$$

Đó là **định lý số nguyên tố**. Chứng minh dùng các hàm số của số phức, dài quá sức con đường của ta. Ta tạm tin, và xem định lý nói gì.

| Đến mốc $x$ | Số nhà | $x/\log x$ | Thương | Hiệu |
|---:|---:|---:|---:|---:|
| 1000 | 168 | 145 | 1,161 | 23 |
| 1 000 000 | 78 498 | 72 382 | 1,084 | 6116 |
| 1 000 000 000 | 50 847 534 | 48 254 942 | 1,054 | 2 592 592 |

Lại là cái bảng của $x^2$ và $x^2+x$. Thương dần tới 1, tuy chậm. Hiệu thì cứ lớn lên. Nếu có người chỉ cho bạn xem cột cuối cùng, hẳn bạn sẽ bảo công thức này dở.

![Hình 3. Số nhà chia cho x/log x. Thương đi xuống dần về 1, nhưng đến một tỉ vẫn còn cách năm phần trăm.](figs/03-vi.svg)

## Một chữ "khoảng" tốt hơn

Bà Tullakarr nhìn dòng thứ hai. Nếu bà đặt 72 382 can thì 6116 ngọn đèn sẽ không có dầu. "Định lý của các cháu đúng," bà nói, "còn bà thì thiếu dầu."

Ta thử xem công thức đánh rơi nhà ở chỗ nào. Ở quanh mốc $t$, khoảng cách trung bình giữa hai nhà chừng $\log t$, như ta đã thấy ở truyện 10.1. Vậy gần mốc $t$, mỗi mốc có chừng $1/\log t$ ngôi nhà. Công thức $x/\log x$ lấy giá trị ở mốc cuối cùng, $1/\log x$, mà dùng cho cả con đường. Nhưng ở đầu đường thì nhà đứng dày hơn. Công bằng hơn là hỏi mỗi mốc xem phần của mình là bao nhiêu, rồi cộng tất cả lại. Tổng ấy là một diện tích dưới đường cong, gọi là **tích phân logarit**:

$$\operatorname{li}(x)=\int_2^x\frac{dt}{\log t}.$$

Vế trái đọc là "li của $x$". Dấu dài ở vế phải vốn là một chữ S cổ, viết tắt chữ "tổng" trong tiếng Latinh: hãy cộng phần góp $\frac1{\log t}$ của mọi đoạn đường nhỏ từ 2 đến $x$. Tổng bắt đầu từ 2, nơi có nhà đầu tiên. Bắt đầu từ mốc 1 thì không được, vì $\log1=0$ mà không ai chia được cho 0.

![Hình 4. Đường cong 1/log t đến mốc 100. Cái hộp lấy chiều cao ở mốc cuối cho cả con đường. Diện tích dưới đường cong có thêm phần nằm trên cái hộp.](figs/04-vi.svg)

| Đến mốc $x$ | Số nhà | $\operatorname{li}(x)$ | Thừa ra |
|---:|---:|---:|---:|
| 1000 | 168 | 177 | 9 |
| 1 000 000 | 78 498 | 78 627 | 129 |
| 1 000 000 000 | 50 847 534 | 50 849 234 | 1700 |

Đến một tỉ, $x/\log x$ sai năm phần trăm. Diện tích chỉ sai chừng 1/30 000.

Có một điều nghe như mâu thuẫn: cả hai đều đúng "khoảng" theo cùng một nghĩa. Ta cũng có $\operatorname{li}(x)\sim x/\log x$. Đó là vì logarit lớn lên quá chậm. Trong các mốc đến một tỉ, chín phần mười nằm sau mốc 100 000 000, mà trên cả quãng ấy $\log t$ chỉ đi từ 18,4 đến 20,7. Vậy với hầu hết các mốc, lấy giá trị của chính mốc ấy hay của mốc cuối cũng không khác nhau mấy, và về lâu về dài thì chẳng khác gì. Dấu $\sim$ nói rằng thương dần tới 1. Nhanh hay chậm thì dấu ấy không nói.

## Đèn lồng cần ít dầu hơn

Chiếc đèn lồng cũng được phần của mình. Ở truyện 10.5, đứng ở mốc $n$ thì đèn được rót dầu cho $n$ bước, tức là cho một quãng dài bằng quãng đã đi. Ở mốc nào chừng ấy cũng đủ. Liệu một phần mười có đủ không?

Theo định lý số nguyên tố, đến mốc $n$ có chừng $\frac n{\log n}$ nhà, đến mốc $1{,}1n$ có chừng $\frac{1{,}1n}{\log(1{,}1n)}$ nhà. Trên quãng ngắn ấy logarit hầu như không đổi: với $n$ nào thì logarit cũng chỉ tăng thêm $\log1{,}1$, chưa tới 0,1. Ở một triệu, logarit đi từ 13,8 đến 13,9. Vậy về lâu về dài hai logarit triệt tiêu nhau, và $\pi(1{,}1n)/\pi(n)$ dần tới $1{,}1$. Từ một mốc nào đó trở đi, thương này lớn hơn 1. Khi ấy số nhà đến $1{,}1n$ nhiều hơn số nhà đến $n$, vậy ở giữa phải có một nhà. Thay một phần mười bằng một phần trăm hay một phần nghìn thì lý lẽ vẫn thế. Chỉ có cái mốc mà từ đó ta tin được là lùi ra xa hơn. Alice đã thử mọi mốc đến một triệu:

| Lượng dầu, so với quãng đã đi | Mốc xuất phát cuối cùng mà đèn không tới được nhà sau |
|---|---:|
| cả quãng | không có |
| một phần mười | 115 |
| một phần trăm | 2478 |
| một phần nghìn | 48 682 |

![Hình 5. Bước dài nhất đến nhà kế tiếp, so với quãng đã đi. Cột đầu ứng với khúc đường từ 10 đến 100, cột thứ hai từ 100 đến 1000, cứ thế đến một triệu.](figs/05-vi.svg)

Nói gọn lại, thương của một nhà với nhà ngay trước dần tới 1. Những quãng tối vẫn dài bao nhiêu cũng có. Chúng chỉ ngắn khi đem so với quãng đã đi. Và chẳng giới hạn nào cho bà Tullakarr biết tối nay ngọn đèn tiếp theo còn cách bao xa.

## Con đường đã đi

![Hình 6. Từ một bữa tiệc đến tờ đơn đặt dầu.](figs/06-vi.svg)

Rốt cuộc, với một triệu mốc thì bà không cần chữ "khoảng" nào cả. Bà có quyển sổ của hai bên đường, 39 322 nhà bên phải và 39 175 nhà bên trái. Thêm nhà 2 ở giữa lối đi thì thành 78 498. Bà ghi số ấy lên tờ đơn, vào giữa hai hàng rào, rồi mang ra bưu điện. Với đoạn đường xa hơn nữa, nơi chưa ai thắp đèn, bà viết: "Đến mốc $x$, khoảng $\operatorname{li}(x)$ can." Alice nhờ bà thay chữ "khoảng" bằng dấu $\sim$, để nhà buôn biết đích xác người ta hứa với mình điều gì.

::: {.verse}
**Tờ đơn ra bưu điện**

| Cứ chia rồi cứ bước,
| Thương về một, thật gần,
| Thì nói "khoảng" được đấy,
| Dù hiệu vẫn lớn dần.
|
| Hàng rào thì hứa ít:
| Không vượt quá, thế thôi.
| Người mộng du trong đó
| Có thể lắc suốt đời.
|
| Lấy $x$ chia cho log
| Của $x$, chừng ấy nhà.
| Qua tối, qua sương nữa,
| Ta đã đi cùng bà.
|
| Đơn viết xong, ký gửi,
| Mỗi đèn một can dầu.
| Con mèo về trước nhất,
| Ta chào bà, theo sau.
:::

Nhưng bà cho họ mượn chiếc đèn lồng, một cái chén đong và một cuộn giấy, trong ba buổi tối. Con đường dài như thế thì bày được bao nhiêu lên bàn bếp?

## Bí mật toán học

> **Tương đương tiệm cận:** $f(x)\sim g(x)$ nghĩa là $\displaystyle\lim_{x\to\infty}\frac{f(x)}{g(x)}=1$, với $f$ và $g$ là các hàm số dương.
>
> **Bậc độ lớn:** $f(x)=O(g(x))$ nghĩa là có các hằng số $C$ và $x_0$ sao cho $f(x)\le C\,g(x)$ với mọi $x\ge x_0$.
>
> **Chebyshev:** $\pi(x)=O(x/\log x)$ và $x/\log x=O(\pi(x))$.
>
> **Định lý số nguyên tố (ở đây không chứng minh):** $\displaystyle\pi(x)\sim\frac x{\log x}\sim\operatorname{li}(x)$.
>
> **Suy ra:** $p_{k+1}/p_k\to1$, trong đó $p_k$ là số nguyên tố thứ $k$.

Cách đọc các ký hiệu: $\lim$ là giới hạn, tức là con số mà thương ổn định dần về đó. Dấu $=$ trong $f(x)=O(g(x))$ không phải đẳng thức thật. Không đọc được từ phải sang trái. Nhiều sách viết $\operatorname{Li}(x)$, với chữ L hoa, cho tích phân lấy từ 2. Từ $f\sim g$ suy ra được cả hai hàng rào, nhưng chiều ngược lại thì không, như $S(x)$ cho thấy.

Các kết quả khác của chương cũng nói được bằng ngôn ngữ này. Số mũ của $p$ trong $n!$ là $(n-s_p(n))/(p-1)$, mà tổng các chữ số $s_p(n)$ thì rất nhỏ so với $n$. Vậy $v_p(n!)\sim\frac n{p-1}$. Với $p=5$, điều này nói rằng $n!$ tận cùng bằng khoảng $\frac n4$ chữ số 0: $100!$ có 24 chữ số 0 ở cuối, $1000!$ có 249. Ở truyện 10.6 thì cả hiệu cũng ổn định: $\sum_{p\le x}\frac1p-\log\log x$ có giới hạn, gần 0,2615. Nói như thế mạnh hơn dấu $\sim$. Còn vì sao $\operatorname{li}(x)\sim x/\log x$? Bạn nào biết tích phân từng phần thì dùng được ở đây: $\operatorname{li}(x)=\frac x{\log x}-\frac2{\log2}+\int_2^x\frac{dt}{(\log t)^2}$, và tích phân cuối cùng nhỏ so với $x/\log x$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $f\sim g$ | Ba giờ, đo bằng một năm | Nói chính xác chữ "khoảng" hứa điều gì |
| Hiệu và thương | Hai số chạy xa nhau mà vẫn lại gần nhau | Không vội chê một công thức vì sai số lớn dần |
| $f=O(g)$ | Người mộng du giữa hai hàng rào | Biết bậc độ lớn khi chưa có giới hạn |
| Định lý số nguyên tố | Người mộng du dừng chân ở số 1 | Biết về lâu về dài có bao nhiêu nhà |
| $\operatorname{li}(x)$ | Mỗi mốc góp phần của chính mình | Có con số tốt hơn nhiều với cùng một chữ "khoảng" |

## Thử nghĩ xem

1. Có đúng là $x+100\sim x$ không? Còn $2x\sim x$? Hai trường hợp khác nhau ở chỗ nào?
2. Có người nói: "Ở một tỉ thì $x/\log x$ sai hơn hai triệu, vậy định lý số nguyên tố sai." Bạn trả lời thế nào?
3. Thương của hai số nguyên tố liền nhau dần tới 1. Có suy ra được rằng có một quãng tối dài nhất không?

::: {.answers}
**Lời giải.** 1. Điều thứ nhất đúng, vì $\frac{x+100}x=1+\frac{100}x$ dần tới 1. Điều thứ hai sai, vì thương luôn bằng 2. Cộng thêm một số cố định thì về lâu về dài sẽ chìm mất, nhân với một số cố định thì không. Nhưng $2x=O(x)$ là đúng. 2. Định lý nói về thương, mà hai triệu trong năm mươi triệu là năm phần trăm. Định lý hứa rằng tỉ lệ này dần về 0, và không hứa gì về hiệu. 3. Không. Ở truyện 10.1 ta đã thấy có những quãng tối dài bao nhiêu tùy ý. Chỉ suy ra rằng chúng ngắn khi so với số của mốc nơi chúng bắt đầu.
:::

## Ghi chú lịch sử

**Hai người một lúc, rồi một cách khác.** Định lý số nguyên tố được Jacques Hadamard và Charles-Jean de la Vallée Poussin chứng minh năm 1896, mỗi người độc lập với người kia. Cả hai dùng lý thuyết hàm số biến phức. Năm 1949 Atle Selberg và Paul Erdős tìm ra một chứng minh không cần đến những hàm số ấy. Hai ông đã hẹn đăng bài cạnh nhau, mỗi người trình bày phần việc của mình. Cuối cùng chuyện không thành, và MacTutor viết rằng những gì xảy ra sau đó "không hoàn toàn rõ". Định lý thì chẳng hề hấn gì.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Prime numbers", "Atle Selberg" và "Paul Erdős", MacTutor.*

**Nhà phê bình âm nhạc và chữ O.** Chữ O lớn là của Paul Bachmann, sống từ năm 1837 đến năm 1920, người viết những cuốn sách về lý thuyết số. Ông còn là người mê nhạc. Những năm cuối đời ở Weimar, ông soạn nhạc, chơi đàn piano và viết phê bình âm nhạc cho mấy tờ báo.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Paul Gustav Heinrich Bachmann", MacTutor.*
