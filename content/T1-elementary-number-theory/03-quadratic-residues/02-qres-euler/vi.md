---
title: Phép thử trước cơn mưa
form: 2
quote: "Mỗi ngày gọi mười lần. Dê muốn được gọi thì phải lấy số thứ tự."
by: "Bác sĩ dưới thung lũng"
---

Việc đầu tiên bác sĩ phải làm là gỡ chiếc khăn quàng. Gỡ xong mất một khắc đồng hồ. Rồi ông soi cổ họng bác Gunnakarr và viết lên một mảnh giấy: mỗi ngày gọi mười lần, không thêm một lần nào. Bác Gunnakarr, người chăn dê của Đồi Chuông, nhét mảnh giấy vào mũ rồi leo trở lại hang.

Trên ấy, trong gian 101, đàn dê đang đứng trước cổng 5, và trên đỉnh đồi có một đám mây. Ta đã biết luật của hang này: gian lấy bình phương của số bạn gọi, và tiếng vọng là số dư khi chia cho $101$. Tiếng vọng là $5$ thì cổng 5 mở. Nếu không số nào có tiếng vọng $5$ thì cổng ấy đóng mãi mãi, và đàn dê phải xuống làng ngay bây giờ, trước khi mưa. Nhưng có thể phải thử đến năm mươi số, mà bác sĩ chỉ cho gọi mười lần. Làm sao biết một cánh cổng có bao giờ mở, khi ta chưa tìm ra người gọi được nó?

![Hình 1. Đàn dê đợi trước cổng 5 trong gian 101. Đám mây thì không đợi.](figs/01-vi.svg)

::: {.verse}
**Lời dặn của thầy thuốc**

| Khăn quàng gỡ mãi mới xong,
|     Thầy soi cổ họng, ngó trong một hồi.
| "Mười lần gọi một ngày thôi,
|     Thêm thìa mật ấm, nghỉ rồi sẽ lành."
|
| Bác than: "Năm chục số, nhanh
|     Cũng năm ngày chẵn, trời đành đổ mưa!"
| Dê rằng: "Mây chẳng đợi trưa,
|     Làm sao biết trước khi mưa tới nơi?"
:::

## Nửa vòng

Để nghĩ cho dễ, cô bé Alice chọn một gian nhỏ, gian 11, có các cổng từ 1 đến 10. Có một điều đã biết từ lâu giúp được ta ở đây. Nếu cứ nhân mãi với cùng một số $a$ modulo một số nguyên tố $p$ thì sau $p-1$ bước ta trở về $1$. Đó là **định lý nhỏ Fermat**: nếu số nguyên tố $p$ không là ước của $a$ thì $a^{p-1}\equiv1\pmod p$. (Dấu $\equiv$ cùng với chữ $\pmod p$ nói rằng hai vế có cùng số dư khi chia cho $p$.) Ta mượn định lý này, còn chứng minh thì không kể ở đây. Trong gian 11, một vòng như thế có mười bước.

Vậy sau năm bước, ở giữa đường, ta đứng ở đâu? Lấy $3$. Lũy thừa $3^5$ là $243=22\cdot11+1$, nên lúc ấy $3$ đã đứng ở $1$. Lấy $2$. Lũy thừa $2^5$ là $32=2\cdot11+10$, nên $2$ đứng ở $10$. Alice tính cho cả mười số.

| Cổng $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $a^5$ modulo 11 | 1 | 10 | 1 | 1 | 1 | 10 | 10 | 10 | 1 | 10 |
| Có mở không? | có | không | có | có | có | không | không | không | có | không |

![Hình 2. Các lũy thừa của 3 và của 2 modulo 11. Sau mười bước cả hai ở 1. Sau năm bước, một số ở 1, số kia ở 10.](figs/02-vi.svg)

Oliver nhìn hàng thứ hai và ngờ có mẹo gì đó. Sao chỉ có $1$ và $10$? Lũy thừa thì có thể dừng ở bất cứ đâu chứ. Nhưng ta hãy gọi số ở giữa đường là $y$. Bình phương của $y$ là $a^{10}$, tức là $1$. Vậy $y$ là người gọi được cổng 1, mà cổng 1 chỉ có đúng hai người gọi: $1$ và người đối xứng là $10$. Trên mặt đồng hồ $11$ vạch, $10$ nằm đúng ở chỗ của $-1$. Thế là giữa đường chỉ có hai chỗ dừng: $1$ và $-1$.

Hai hàng của bảng lại khớp nhau ở cả mười chỗ. Cổng mở thì ở đó là $1$, cổng không mở thì là $10$, tức là $-1$. Đây chính là phép thử mà ta cần: **nâng số của cổng lên lũy thừa nửa vòng rồi xem lũy thừa ấy dừng ở đâu**. Phép thử này có tên là **tiêu chuẩn Euler**.

## Vì sao phép thử không thể sai

Khớp cả mười chỗ thì đáng để hỏi vì sao. Nhưng khớp chưa phải là chứng minh, vì gian tiếp theo có thể khác.

Nửa đầu của lời giải thích rất ngắn. Giả sử cổng $a$ mở được, và gọi người mở cổng ấy là $b$. Khi ấy $a\equiv b^2$, và

$$a^5\equiv(b^2)^5=b^{10}\equiv1\pmod{11}.$$

Vì $a$ là $b^2$, mỗi bước của $a$ dài bằng hai bước của $b$. Khi cổng đi được nửa vòng thì người gọi đã đi trọn một vòng. Cổng nào mở được thì dừng ở $1$.

Nhưng chừng ấy chưa giúp gì cho đàn dê. Biết đâu số của một cổng đóng cũng tình cờ dừng ở $1$, và ta sẽ đứng dưới mưa mà đợi một người không có thật. Ở đây ta cần thêm một sự thật nữa về số nguyên tố: modulo một số nguyên tố, phương trình bậc $5$ có nhiều nhất $5$ nghiệm. (Bậc là số mũ lớn nhất của ẩn trong phương trình. Với bậc $2$, ta đã thấy ở câu chuyện trước: không cổng nào có quá hai người gọi. Với mọi bậc thì ta mượn kết quả, còn chứng minh không kể ở đây.) Hãy hình dung phương trình $x^5\equiv1\pmod{11}$ là một chiếc ghế dài có năm chỗ. Gian này có năm cổng mở, và cổng nào trong số đó cũng dừng ở $1$. Thế là $1$, $3$, $4$, $5$ và $9$ ngồi xuống, và ghế hết chỗ. Các cổng đóng $2$, $6$, $7$, $8$ và $10$ không còn chỗ ngồi. Các số ấy không thể dừng ở $1$, mà chỗ dừng duy nhất còn lại là $-1$.

![Hình 3. Chiếc ghế của phương trình x⁵ ≡ 1 modulo 11. Năm cổng mở đã ngồi kín.](figs/03-vi.svg)

Sang gian $p$, các con số thay đổi, còn các bước lập luận giữ nguyên. Vòng có $p-1$ bước, nửa vòng là $\frac{p-1}{2}$. Ghế có $\frac{p-1}{2}$ chỗ. Và ở câu chuyện trước ta đã đếm số cổng mở: đúng một nửa, tức là $\frac{p-1}{2}$. Vừa khít đến chỗ cuối cùng, trong mọi gian có cỡ là số nguyên tố lẻ.

## Thử trước cơn mưa

Bây giờ đến gian 101. Nửa vòng là $50$, nên ta cần $5^{50}$. Trông thì phải nhân năm mươi lần. Nhưng hãy xem hang làm gì với một lần gọi: hang bình phương số ấy và trả lại số dư. Hang làm giúp ta phép bình phương, mà cứ bình phương thì chỉ vài bước là đến $50$. Bác Gunnakarr gọi $5$, tiếng vọng là $25$. Bác gọi $25$, tiếng vọng là $19$. Mỗi tiếng vọng nghe được, bác lại gọi trả vào hang:

| Số gọi | 5 | 25 | 19 | 58 | 31 |
|---|---|---|---|---|---|
| Tiếng vọng | 25 | 19 | 58 | 31 | 52 |
| Đó là | $5^2$ | $5^4$ | $5^8$ | $5^{16}$ | $5^{32}$ |

Sau năm lần gọi, bác có $5^{32}$. Giờ phải ghép số $50$ từ các số mũ $1$, $2$, $4$, $8$, $16$ và $32$. Số nào cũng ghép được: bớt đi số lớn nhất còn bớt được, rồi làm tiếp với phần còn lại. Lấy $50$ bớt $32$ còn $18$, bớt $16$ còn $2$. Thế là $50=32+16+2$, và Alice cầm bút chì nhân ba tiếng vọng với nhau và bỏ đi những cụm một trăm lẻ một:

$$5^{50}=5^{32}\cdot5^{16}\cdot5^2\equiv52\cdot31\cdot25\equiv97\cdot25\equiv1\pmod{101}.$$

Ở giữa đường, $5$ đứng ở $1$. Cổng này có người mở được. Đàn dê có thể ở lại.

![Hình 4. Năm lần gọi cho các lũy thừa của 5 với số mũ 2, 4, 8, 16 và 32. Ba ô tô màu cho lũy thừa với số mũ 50.](figs/04-vi.svg)

Cách tính một lũy thừa lớn như vậy gọi là **bình phương liên tiếp**. Mỗi lần gọi, số mũ tăng gấp đôi, nên với một gian lớn gấp một nghìn lần, ta chỉ phải gọi thêm chừng mười lần.

| Cỡ của gian | Nhiều nhất phải thử bao nhiêu số | Số lần gọi của phép thử | Số phép nhân bằng bút chì |
|---|---|---|---|
| 11 | 5 | 2 | 1 |
| 101 | 50 | 5 | 2 |
| 1 000 003 | 500 001 | 18 | 7 |

Với một gian có cỡ dài một trăm chữ số, phép thử cần nhiều nhất 331 lần gọi. Theo lời dặn của bác sĩ, đó là 34 ngày. Còn nếu thử một nửa các số thì từ khi trên đời có bác sĩ đến giờ vẫn chưa xong.

Phép thử còn giấu ta một điều: ai là người gọi được. Đàn dê đã biết có người mở được cổng 5, trời bắt đầu mưa, và chưa ai biết người ấy là số nào. Oliver thì cổ họng khỏe. Cậu gọi từ $1$, đến $45$ thì khản tiếng, vì $45^2=2025=20\cdot101+5$. Lúc ấy cổng 5 mở, và trời tạnh.

## Một tấm biển nhỏ trên mỗi cổng

Bác Gunnakarr không muốn thử một cổng đến hai lần, nên bác xin những tấm biển. Với một số nguyên tố lẻ $p$, ta viết

$$\left(\frac{a}{p}\right)=\begin{cases}1&\text{nếu cổng }a\text{ mở được},\\-1&\text{nếu cổng ấy đóng mãi},\\0&\text{nếu }p\text{ là ước của }a.\end{cases}$$

Đây là **ký hiệu Legendre**, và con số ghi trên tấm biển chính là giá trị của ký hiệu ấy. Trông thì giống một phân số, nhưng đây không phải là phân số. Không có phép chia nào ở đây, và ta không được rút gọn hay lật ngược. Đó là một câu hỏi, bên dưới là một số nguyên tố, bên trên là số của một cánh cổng, và câu trả lời là $1$, $-1$ hoặc $0$.

![Hình 5. Các tấm biển của gian 11. Số 0 không có cổng, và ký hiệu của nó là 0.](figs/05-vi.svg)

Với ký hiệu này, phép thử gói trong một dòng: $\left(\frac{a}{p}\right)\equiv a^{(p-1)/2}\pmod p$. Mà dòng ấy còn cho ta thêm một điều. Lũy thừa của một tích bằng tích các lũy thừa, $(ab)^{(p-1)/2}=a^{(p-1)/2}\cdot b^{(p-1)/2}$, nên

$$\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\left(\frac{b}{p}\right).$$

Ở câu chuyện trước, ta mất nửa trang giấy để thấy rằng đóng nhân đóng ra mở. Ở đây chỉ còn $(-1)\cdot(-1)=1$. Và những số lớn trở nên nhỏ. Trong gian 13, cổng 12 có mở không? Vì $12=2\cdot2\cdot3$, tấm biển của $2$ xuất hiện hai lần. Ở đây biển ghi $-1$, nhưng hai lần $-1$ nhân nhau được $1$, mà hai lần $1$ thì cũng được $1$. Chỉ còn lại tấm biển của $3$, mà $4^2=16$ có tiếng vọng $3$. Vậy cổng 12 mở.

![Hình 6. Cổng 12 trong gian 13. Hai tấm biển của 2 nhân nhau được 1, chỉ còn tấm biển của 3 quyết định.](figs/06-vi.svg)

Thế là không cần biết hết mọi cổng. Chỉ cần biết ký hiệu của các số nguyên tố và của $-1$ là đủ, vì mọi số nguyên khác $0$ đều do chúng nhân lại mà thành.

## Nếu cỡ của gian không phải là số nguyên tố?

Hãy thử trong gian 15. Nửa vòng sẽ là $7$, và $2^7=128=8\cdot15+8$. Số $2$ dừng ở $8$. Đó không phải là $1$, cũng không phải là $-1$, mà trong gian của một số nguyên tố thì không cổng nào dừng ở đó được.

Ta có thể bực mình, mà cũng có thể lật ngược vấn đề. Phép thử vừa cho ta biết $15$ không phải là số nguyên tố, mà không hề đi tìm một ước nào. Với một số dài hàng trăm chữ số, đó là một món quà lớn, vì ở đó không ai thử từng ước được. Chỉ có chiều ngược lại là cái bẫy. Trong gian 341, số $2$ ngoan ngoãn dừng ở $1$, vậy mà $341=11\cdot31$.

![Hình 7. Chỗ dừng giữa đường của số 2. Trong gian 11, số 2 dừng ở −1. Trong gian 15, số 2 dừng ở 8, và điều đó cho thấy 15 không phải là số nguyên tố.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Các bước của câu chuyện.](figs/08-vi.svg)

::: {.verse}
**Giữa đường**

| Đi nửa vòng Fermat,
| Một hay trừ một đây?
| Năm bình phương, năm chỗ,
| Ngồi xuống là vừa đầy.
|
| Những số còn đứng lại
| Đành đến trừ một thôi.
| Mỗi cổng một tấm biển,
| Khỏi phải gọi hết hơi.
|
| Bình phương rồi bình phương,
| Biết có người gọi được.
| Nhưng người ấy là ai?
| Phép thử không nói trước.
:::

Sang gian mới, ta vẫn phải thử lại từ đầu. Nhưng có hai cánh cổng mà ở gian nào bác Gunnakarr cũng hỏi đến. Một là cổng cuối cùng, vì sau cổng ấy có cỏ. Hai là cổng 2, vì đàn dê thích số này. Có câu trả lời nào dùng được ngay cho mọi gian không?

## Bí mật toán học

> **Tiêu chuẩn Euler.** Cho $p$ là một số nguyên tố lẻ và $a$ là một số không chia hết cho $p$. Nếu $a$ là thặng dư bậc hai modulo $p$ thì $a^{(p-1)/2}\equiv1\pmod p$. Nếu $a$ là phi thặng dư bậc hai thì $a^{(p-1)/2}\equiv-1\pmod p$.
>
> **Ký hiệu Legendre.** $\left(\frac{a}{p}\right)$ bằng $1$ nếu $a$ là thặng dư bậc hai, bằng $-1$ nếu $a$ là phi thặng dư bậc hai và bằng $0$ nếu $p$ là ước của $a$. Ký hiệu này chỉ phụ thuộc vào số dư của $a$ modulo $p$, và $x^2\equiv a\pmod p$ có đúng $1+\left(\frac{a}{p}\right)$ nghiệm.
>
> **Tích.** $\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$ với mọi số nguyên $a$ và $b$.
>
> **Tổng.** Các ký hiệu của $1,2,\dots,p-1$ có tổng bằng $0$.

Ta đọc $\left(\frac{a}{p}\right)$ là "ký hiệu Legendre của $a$ modulo $p$", hay ngắn hơn là "$a$ trên $p$". Tổng bằng $0$ vì một nửa số ký hiệu là $1$ và một nửa là $-1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nửa vòng | Hai chỗ dừng, 1 và −1 | Thử một cổng khi chưa biết người gọi |
| Chiếc ghế hết chỗ | Năm chỗ cho năm cổng mở | Thấy vì sao cổng đóng không thể dừng ở 1 |
| Bình phương liên tiếp | Gọi trả mỗi tiếng vọng vào hang | Đến một lũy thừa lớn sau vài bước |
| Ký hiệu Legendre | Một tấm biển nhỏ trên mỗi cổng | Nhân các ký hiệu thay vì thử lại |
| Chỗ dừng lạ | Số 2 đứng ở 8 trong gian 15 | Chứng tỏ một số không phải là số nguyên tố |

## Thử nghĩ xem

1. Trong gian 17, nửa vòng là $8$. Hãy tìm $3^8$ bằng ba lần bình phương. Cổng 3 có mở không?
2. Trong gian 19, cổng 2 và cổng 3 đều đóng. Còn cổng 6? Hãy tìm một người gọi được cổng ấy.
3. Ký hiệu của $18$ modulo $11$ cũng là ký hiệu của một số nhỏ hơn $11$. Số nào? Ký hiệu ấy bằng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Các bình phương là $9$, rồi $81\equiv13$, rồi $169\equiv16$. Vậy $3^8\equiv-1$, và cổng 3 đóng. 2. Ký hiệu là $(-1)\cdot(-1)=1$, nên cổng 6 mở được. Một người gọi được là $5$, vì $25=19+6$. 3. $18\equiv7$, và theo bảng trong truyện thì $7^5\equiv10\equiv-1$, nên ký hiệu là $-1$.
:::

## Ghi chú lịch sử

**Nhầm khuôn mặt.** Ký hiệu này mang tên Adrien-Marie Legendre, sống từ 1752 đến 1833. Suốt một thời gian dài, các bài viết về đời ông đều in cùng một bức chân dung. Nhưng đó là chân dung của Louis Legendre, một chính khách từng làm thủy thủ mười năm rồi bán thịt ở Paris. Cuối cùng, người ta tìm thấy nhà toán học trong một tập tranh năm 1820, ở đó Julien-Léopold Boilly đã vẽ 73 bức biếm họa các viện sĩ Học viện Pháp (Institut de France). Ông ở cùng một trang với Fourier. Nhận một khuôn mặt thì chẳng có phép thử nhanh nào. Thử một cánh cổng thì có, và kết quả được ghi bằng ký hiệu mang tên ông.

*Nguồn: Gérard P. Michon, "The True Face of Adrien-Marie Legendre", numericana.com, 2007.*

**Phép thử cho số nguyên tố.** Năm 1977, Robert Solovay và Volker Strassen công bố một cách thử xem một số lớn có phải là số nguyên tố hay không. Họ chọn ngẫu nhiên một số, rồi so chỗ dừng giữa đường của số ấy với ký hiệu của số ấy. Ký hiệu còn tính được bằng một cách khác, và cách ấy dùng được cả khi cỡ không phải là số nguyên tố. Nếu số lớn kia không phải là số nguyên tố thì ít nhất một nửa số lựa chọn làm lộ ra điều đó. Sau nhiều lần chọn mà không thấy gì lạ, ta có thể gần như chắc chắn. Chỗ dừng lạ trong gian 15 cho thấy cùng một điều ấy với một số nhỏ.

*Nguồn: MacTutor History of Mathematics, "Volker Strassen".*
