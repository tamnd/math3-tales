---
title: Những con số chẳng có gì chung
form: 2
quote: "Tôi được rút gọn, và bây giờ tôi là lá thứ nhất trong số một lá."
by: "Lá thư thứ 360 trong số 360 lá"
---

Oliver là người viết chữ đẹp nhất phòng, nên cũng là người có mực dính đầy cổ tay áo.

Tối hôm ấy có $360$ lá thư. Mỗi lá sẽ được dán một nhãn, từ "lá thứ 1 trong số 360 lá" đến "lá thứ 360 trong số 360 lá", để từ nay mất lá nào là dãy số hở ra ngay chỗ ấy. Nhưng mực sắp cạn. Bác phân thư ca đêm soi lọ mực lên đèn rồi bảo còn đủ viết chừng một trăm nhãn dài như thế, không hơn.

Thế là Oliver nảy ra một ý. Lá thứ $90$ trong $360$ là một phân số, mà phân số thì rút gọn được. "Lá thứ 1 trong số 4 lá" cũng nói đúng điều ấy mà chẳng tốn mấy mực. Lá $75$ thành $5$ trong $24$. Làm thế cũng không sợ hai lá trùng nhãn, vì hai phân số có mẫu $360$ mà khác tử thì không bao giờ bằng nhau.

Nhãn ngắn thì viết bút chì cũng được. Mực chỉ để dành cho những nhãn không chịu ngắn lại, vẫn phải viết đủ "trong số 360 lá". Lá $7$ trong $360$ là một nhãn như thế, lá $89$ cũng vậy. Có bao nhiêu nhãn bướng bỉnh như vậy, mọi chuyện bây giờ tùy cả vào đấy.

![Hình 1. Oliver, 360 chiếc nhãn và chẳng còn bao nhiêu mực.](figs/01-vi.svg)

Lọ mực có đủ không? Bạn đoán thử đã nhé. Trong $360$ nhãn, có bao nhiêu nhãn không rút gọn được?

## Một tá nhãn

Oliver thử với mười hai lá thư. Lá $2$ trong $12$ thành $1$ trong $6$, lá $3$ thành $1$ trong $4$, còn lá $12$ trong $12$ thành $1$ trong $1$.

![Hình 2. Mười hai nhãn, trước và sau khi rút gọn. Bốn nhãn đành phải giữ nguyên.](figs/02-vi.svg)

Nhãn $k$ trong $n$ rút gọn được khi có một số lớn hơn $1$ mà cả $k$ và $n$ đều chia hết cho số ấy. Nếu không có số nào như vậy thì $k$ và $n$ chẳng có gì chung ngoài số $1$, và ta gọi hai số ấy là **nguyên tố cùng nhau**. Ta đếm các số $k$ từ $1$ đến $n$ nguyên tố cùng nhau với $n$. Có bao nhiêu số như thế thì ta viết là $\varphi(n)$, và $\varphi$ gọi là **hàm phi Euler**. Dấu $\varphi$ là một chữ cái Hy Lạp, đọc là "phi". Vậy $\varphi(12)=4$, ứng với bốn nhãn $1$, $5$, $7$ và $11$.

Điều ta muốn biết là $\varphi(360)$.

## Mười hai nhãn, gạch mất mười sáu

Giờ phải tìm một quy tắc. Các ước của $12$, không kể $1$, là $2$, $3$, $4$, $6$ và $12$. Bội của những số ấy đều rút gọn được. Oliver bèn đếm xem mình phải gạch bao nhiêu nhãn:

| Ước của 12 | Các bội cho đến 12 | Bao nhiêu |
|---:|---|---:|
| 2 | 2, 4, 6, 8, 10, 12 | 6 |
| 3 | 3, 6, 9, 12 | 4 |
| 4 | 4, 8, 12 | 3 |
| 6 | 6, 12 | 2 |
| 12 | 12 | 1 |

Có $12$ nhãn mà gạch mất $16$. "Thế thì lọ mực này dùng cả đời không hết," Oliver nói.

Alice nhặt nhãn $12$ lên. Nhãn này đã bị gạch năm lần, mỗi ước một lần. Chuyện rắc rối kiểu này ta gặp rồi, và quy tắc để gỡ thì ta cũng có rồi. Nhưng trước hết có một chỗ tiết kiệm được. Đã là bội của $4$ thì cũng là bội của $2$, và bội của $6$ hay của $12$ cũng thế. Những gì $4$, $6$ và $12$ gạch thì $2$ và $3$ đã gạch từ trước.

![Hình 3. Những nét gạch của năm ước. Các hàng của 4, 6 và 12 không thêm được gì mới.](figs/03-vi.svg)

Lúc nào cũng vậy. **Số nguyên tố** là số lớn hơn $1$ mà chỉ chia hết cho $1$ và cho chính số ấy, như $2$, $3$, $5$, $7$ và $11$. Số nào lớn hơn $1$ cũng là bội của ít nhất một số nguyên tố. Vậy nếu $k$ và $n$ cùng chia hết cho một số lớn hơn $1$, thì cả hai cùng chia hết cho một số nguyên tố. Chẳng hạn, đã cùng chia hết cho $6$ thì cũng cùng chia hết cho $2$. Thế nên chỉ cần để ý các **ước nguyên tố** của $n$, tức là những ước là số nguyên tố. Với $12$, đó là $2$ và $3$. Ta coi việc $k$ chia hết cho $2$ là một lỗi của $k$, chia hết cho $3$ là một lỗi khác. Trong các số từ $1$ đến $12$, có $6$ số mắc lỗi thứ nhất, $4$ số mắc lỗi thứ hai, còn các bội của $6$ thì mắc cả hai, và có $2$ số như vậy. Vậy số nhãn không có lỗi nào là

$$12-6-4+2=4$$

Có một chi tiết nhỏ làm cho việc đếm dễ hẳn đi. Nếu $d$ là ước của $n$, thì từ $1$ đến $n$ có đúng $\frac nd$ bội của $d$, cuối hàng không thừa ra số nào.

## Ba trăm sáu mươi nhãn

Các ước nguyên tố của $360$ là $2$, $3$ và $5$, vì $360=2\cdot2\cdot2\cdot3\cdot3\cdot5$. Một số là bội của $2$ và của $3$ thì cũng là bội của $6$, và nếu còn chia hết cho $5$ thì là bội của $30$. Nói chung, số nào chia hết cho nhiều số nguyên tố khác nhau thì cũng chia hết cho tích của chúng. Điều này ta mượn từ tập T1. Với những số không nguyên tố thì có khi lại sai: $12$ chia hết cho $4$ và cho $6$, mà đâu có chia hết cho $24$.

| Chia hết cho | Có bao nhiêu số từ 1 đến 360 | Cộng lại |
|---|---|---:|
| 2, 3, 5 | $180$, $120$, $72$ | 372 |
| 6, 10, 15 | $60$, $36$, $24$ | 120 |
| 30 | $12$ | 12 |

Theo quy tắc của mục 5.2 thì

$$\varphi(360)=360-372+120-12=96$$

Có $96$ nhãn bướng bỉnh, mà mực thì đủ cho $100$. Oliver chấm bút. Có viết hỏng bốn nhãn cũng vẫn còn đủ.

## Mỗi số nguyên tố lấy phần của mình

Ta nhìn lại số $96$ lần nữa. Trong $360$ số, số $2$ gạch đi một nửa, còn $180$. Bây giờ đến lượt $3$. Có $120$ bội của $3$, nhưng một nửa trong đó là số chẵn và đã đi từ trước, nên $3$ chỉ còn tìm được $60$ số. Đó là một phần ba của $180$. Còn lại $120$. Thế còn $5$? Trong $72$ bội của $5$ có $36$ số chẵn, $24$ số chia hết cho $3$, và $12$ số vừa chẵn vừa chia hết cho $3$, nên số $5$ tìm được $72-36-24+12=24$ số. Đó là một phần năm của $120$, và còn lại $96$.

![Hình 4. Số 2 lấy một nửa, số 3 lấy một phần ba chỗ còn lại, số 5 lấy một phần năm của những gì vẫn còn.](figs/04-vi.svg)

Mỗi số nguyên tố lấy đúng phần của mình trong chỗ còn lại. Ai trước ai sau cũng vậy. Nếu $5$ đến trước thì lấy $72$ trong $360$ số, rồi $3$ lấy $96$ trong $288$, rồi $2$ lấy $96$ trong $192$, và vẫn còn $96$. Muốn biết vì sao, ta nhân hai ngoặc với nhau:

$$\left(1-\frac12\right)\left(1-\frac13\right)=1-\frac12-\frac13+\frac16$$

Vế phải chính là quy tắc của mục 5.2: bớt đi một nửa và một phần ba, trả lại một phần sáu. Giờ thêm ngoặc thứ ba. Mỗi số trong bốn số hạng kia được nhân một lần với $1$, một lần với $-\frac15$, thành ra tám:

$$\left(1-\frac12\right)\left(1-\frac13\right)\left(1-\frac15\right)=1-\frac12-\frac13-\frac15+\frac16+\frac1{10}+\frac1{15}-\frac1{30}$$

Đem nhân với $360$ thì được $360-180-120-72+60+36+24-12$. Đó chính là các số trong bảng của ta, số nào cũng đúng dấu. Vậy là cái tổng dài hóa thành một tích ngắn:

$$\varphi(360)=360\cdot\frac12\cdot\frac23\cdot\frac45=96$$

Với $n$ nào cũng làm như vậy, mỗi ước nguyên tố của $n$ góp một ngoặc. Điều kiện "là ước của $n$" rất quan trọng. Từ $1$ đến $100$ có $33$ bội của $3$, còn lại $67$ số. Số ấy không phải là $100\cdot\frac23$, khoảng $66{,}67$. Vì $100$ không chia hết cho $3$, nên cuối hàng còn thừa ra một số.

::: {.verse}
**Lời lá thư số chín mươi**

| Tôi là lá thứ chín mươi,
| Trong ba trăm sáu chục người xếp hàng.
| Chia đi, chia mãi, gọn gàng,
| Một trong bốn lá, giá ngang lúc đầu.
| Tám mươi chín đứng liền nhau,
| Hai, ba, năm cắt, trước sau vẫn dài.
| Viết cho hết nhãn của ngài,
| Một dòng chưa đủ, phải hai dòng liền.
:::

## Chú mèo ở cột số bảy

Oliver xếp các nhãn đã viết xuống sàn cho khô, mỗi hàng ba mươi chiếc, tất cả mười hai hàng. Lọ mực thì cậu quên đậy. Euclid nhúng một chân vào đó, ngẫm nghĩ một lát, rồi đi thẳng qua đám nhãn, từ hàng đầu đến hàng cuối. Chú để lại mười hai dấu chân. Oliver nhìn lại thì thấy chú đã giẫm lên $7$, $37$, $67$, cứ thế xuống đến $337$, và số nào trong đó cũng không rút gọn được.

"Chú ta thuộc đường đấy," Oliver nói. Nhưng Alice tìm ra lý do. Bước xuống một hàng là cộng thêm $30$. Mà $30$ là bội của $2$, của $3$ và của $5$, nên cộng thêm $30$ thì các lỗi vẫn y nguyên. Trong mỗi cột, hoặc cả mười hai nhãn đều bướng bỉnh, hoặc không nhãn nào cả. Hàng đầu tiên có $\varphi(30)=8$ số bướng bỉnh, và $12\cdot8=96$.

![Hình 5. 360 nhãn xếp thành mười hai hàng, mỗi hàng ba mươi. 96 nhãn bướng bỉnh nằm trong tám cột, và có ai đó đã đi dọc một cột.](figs/05-vi.svg)

Vậy tỉ lệ chỉ phụ thuộc vào việc $n$ chia hết cho những số nguyên tố nào. Chia được mấy lần cũng không quan trọng.

| $n$ | Các ước nguyên tố | Các ngoặc | $\varphi(n)$ |
|---:|---|---|---:|
| 30 | 2, 3, 5 | $\frac12\cdot\frac23\cdot\frac45$ | 8 |
| 360 | 2, 3, 5 | $\frac12\cdot\frac23\cdot\frac45$ | 96 |
| 100 | 2, 5 | $\frac12\cdot\frac45$ | 40 |
| 101 | 101 | $\frac{100}{101}$ | 100 |

## Thêm một lá nữa

$96$ nhãn dài đã viết xong. Mực trong lọ chỉ còn cao bằng bề ngang một ngón tay. Đúng lúc ấy nắp thùng thư kêu lạch cạch, và một lá nữa rơi vào.

Bây giờ có $361$ lá. Thêm một lá thì có là bao, Oliver nghĩ, một hai nhãn chứ mấy. Rồi cậu đi tìm các ước nguyên tố của $361$. Số này không chia hết cho $2$, cho $3$, cho $5$, cũng không chia hết cho $7$, $11$, $13$ hay $17$. Nhưng $361=19\cdot19$. Chỉ có mỗi ước nguyên tố $19$, mà $19$ thì cứ mười chín số mới gạch được một:

$$\varphi(361)=361\cdot\frac{18}{19}=342$$

Giờ thì phải viết đủ chữ cho $342$ nhãn, trong khi mực chỉ còn đủ cho bốn. Bác phân thư ngắm lá thư đến muộn một lúc lâu. Rồi bác mở nắp thùng, thả lá ấy ra ngoài, để dành cho chuyến sau.

![Hình 6. 361 nhãn trong một hình vuông 19 nhân 19. Chỉ có cột cuối cùng là rút gọn được.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ mười hai chiếc nhãn đến một lá thư thừa.](figs/07-vi.svg)

Oliver giặt cổ tay áo, vừa giặt vừa đặt mấy câu vần để khỏi quên:

::: {.verse}
**Phần của các số nguyên tố**

| Hai vào, lấy một nửa.
| Ba lấy một phần ba
| Chỗ nhãn hai để lại,
| Rồi thong thả bước ra.
|
| Năm lấy một phần năm
| Chỗ hai, ba chừa lại.
| Đổi ai trước ai sau,
| Chín mươi sáu còn mãi.
|
| Chín mươi sáu nhãn dài,
| Mực thừa bốn nhãn thôi.
| Mèo ký mười hai chiếc,
| Ký xong là chuồn rồi.
:::

Chuyến thư sau là một bao có một nghìn lá, và người ta lỡ đưa xuống tàu khi chưa ai kịp ngó qua. Bác phân thư vẫn có thể hỏi vọng qua mặt nước bằng ánh đèn. Nhưng câu trả lời nào cũng phải chờ, mà sáu giờ thì tàu chạy. Một phép tính cứ bớt đi rồi trả lại mà không ai làm kịp đến cuối, liệu có đáng giá gì không?

## Bí mật toán học

> Hai số nguyên dương gọi là **nguyên tố cùng nhau** nếu chúng không cùng chia hết cho số nào lớn hơn $1$. **Hàm phi Euler** cho ta $\varphi(n)$ là số các số từ $1$ đến $n$ nguyên tố cùng nhau với $n$.
>
> **Chỉ cần các số nguyên tố:** $k$ và $n$ nguyên tố cùng nhau khi và chỉ khi chúng không cùng chia hết cho một số nguyên tố nào.
>
> **Công thức tích:** $\varphi(n)=n\left(1-\dfrac1p\right)\left(1-\dfrac1q\right)\cdots$, mỗi ngoặc ứng với một trong các ước nguyên tố khác nhau $p$, $q$, v.v. của $n$.
>
> **Chỉ có một số nguyên tố:** $\varphi(p)=p-1$ nếu $p$ là số nguyên tố. Các lũy thừa của một số nguyên tố có cùng tỉ lệ ấy, chẳng hạn $\varphi(361)=361-19$.

Cách đọc các ký hiệu: $\varphi(n)$ đọc là "phi của $n$". Mỗi ước nguyên tố chỉ góp một ngoặc, dù $n$ chia hết cho số ấy nhiều lần. Ba dấu chấm thay cho ngoặc của các số nguyên tố khác. Với $n=1$ thì không có số nguyên tố nào, không có ngoặc nào, và $\varphi(1)=1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nguyên tố cùng nhau | Chiếc nhãn không rút gọn được | Nhận ra phân số tối giản |
| Chỉ cần các số nguyên tố | Nhãn 12 bị gạch năm lần | Giữ cho danh sách lỗi thật ngắn |
| $\varphi(360)=96$ | Lọ mực đủ cho một trăm nhãn | Biết việc lớn cỡ nào trước khi bắt tay vào |
| Tổng là một tích | Mỗi số nguyên tố lấy phần của mình trong chỗ còn lại | Tính trong một dòng |
| Ước nguyên tố nào, không kể mấy lần | Chú mèo đi dọc cột số bảy | Đi từ 30 đến 360 |

## Thử nghĩ xem

1. Trong các nhãn từ "lá thứ 1 trong số 210 lá" đến "lá thứ 210 trong số 210 lá", có bao nhiêu nhãn không rút gọn được? Hãy dùng $210=2\cdot3\cdot5\cdot7$.
2. Phòng phân thư nào thừa mực thì muốn mọi nhãn đều phải viết đủ, trừ nhãn cuối cùng. Với những số thư nào thì được như thế?
3. Có người nói: "Từ $1$ đến $50$, một phần ba là bội của $3$, vậy có $50\cdot\frac12\cdot\frac23$ số không chẵn mà cũng không chia hết cho $3$." Thực ra có bao nhiêu số, và sai ở đâu?

::: {.answers}
**Lời giải.** 1. $210\cdot\frac12\cdot\frac23\cdot\frac45\cdot\frac67=48$. 2. Với các số nguyên tố. Nếu $n$ là số nguyên tố thì không số nào từ $1$ đến $n-1$ có ước chung lớn hơn $1$ với $n$, nên $\varphi(n)=n-1$. Nếu $n$ lớn hơn $1$ mà không phải số nguyên tố thì có một ước nằm giữa $1$ và $n$, và nhãn mang số ấy cũng rút gọn được. 3. Có $25$ số chẵn, $16$ bội của $3$ và $8$ bội của $6$, nên còn lại $50-25-16+8=17$ số. Tích kia khoảng $16{,}67$, mà số nhãn thì không thể lẻ như vậy. Chỗ sai là $50$ không chia hết cho $3$, nên các bội của $3$ không chiếm đúng một phần ba.
:::

## Ghi chú lịch sử

**Cái tên đến muộn.** Tiếng Anh có một tên riêng cho $\varphi(n)$ là "totient". Từ này do James Joseph Sylvester đặt, một người thích đặt tên mới cho mọi thứ. Năm 1879, ông viết trên tạp chí American Journal of Mathematics rằng cái mà người ta quen gọi là hàm phi, từ nay ông sẽ gọi là totient. Ông còn muốn dùng một chữ Hy Lạp khác để viết, là chữ tau. Cái tên thì ở lại trong tiếng Anh, chữ tau thì không. Công thức với các ngoặc đến nay vẫn được viết bằng chữ phi.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor.*

**Một câu hỏi năm 1932.** Nếu $n$ là số nguyên tố thì $\varphi(n)=n-1$. Khi ấy $n-1$ chia hết cho $\varphi(n)$, vì hai số ấy là một. Năm 1932, Derrick Henry Lehmer hỏi liệu điều này có thể xảy ra với một số $n$ lớn hơn $1$ mà không phải số nguyên tố hay không. Ông chứng minh rằng một số như vậy phải lẻ và không thể chia hết hai lần cho cùng một số nguyên tố. Thế là số $361$ bị loại. Chưa ai tìm được một số như vậy, và cũng chưa ai chứng minh được là không có.

*Nguồn: "Lehmer's Totient Problem", Wolfram MathWorld.*
