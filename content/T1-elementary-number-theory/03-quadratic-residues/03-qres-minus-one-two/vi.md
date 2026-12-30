---
title: Hai cánh cổng đặc biệt
form: 2
quote: "Cổng nào dẫn ra cỏ thì là cổng tốt. Những cổng còn lại chỉ là gỗ đóng khéo."
by: "Con dê già nhất, trả lời bất cứ ai hỏi"
---

Từ tháng Tư, đàn dê đã đứng trong gian 7, trước cổng 6. Chúng không xô đẩy, cũng không kêu ca. Cổng 6 là cổng cuối cùng của gian ấy, mà sau cổng cuối của mỗi gian trong hang này đều có một lối đi ra đồng cỏ. Đứng sát tấm ván là ngửi thấy mùi cỏ.

Sang tháng Năm, bác Gunnakarr chăn dê mới đến xem có làm được gì không. Ta nhớ lại luật của hang: trong gian $p$, người ta gọi một số, tiếng vọng là số dư của bình phương số ấy modulo $p$, và cánh cổng mang số của tiếng vọng sẽ mở. Cổng 6 chưa từng mở cho ai. Ở gian 13, cổng cuối mở cho số $5$, và đàn dê ở đó ra vào thoải mái. Bác đã ghi một danh sách về cổng cuối, và về cả cổng 2, vì đàn dê thích số 2.

| Gian | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cổng cuối | đóng | mở | đóng | đóng | mở | mở | đóng | đóng | mở | đóng |
| Cổng 2 | đóng | đóng | mở | đóng | đóng | mở | đóng | mở | đóng | mở |

Hai hàng này có trật tự nào không? Nếu có thì ai đó nên báo cho đàn dê.

![Hình 1. Đàn dê đợi trong gian 7. Sau cổng cuối là cỏ.](figs/01-vi.svg)

::: {.verse}
**Đàn dê trước cổng sáu**

| Dê đông đợi cổng một tuần,
|     Rồi thêm tháng nữa, mùa xuân lỡ làng.
| Cỏ ngoài thơm phức, gió sang,
|     Chỉ còn tấm ván chắn ngang thôi mà!
|
| Đợi thì giỏi thật đàn ta,
|     Bốn chân đứng vững, râu già vẫn oai.
| Nhưng mà cổng ấy đợi ai?
|     Hỏi dê, dê cứ nhai hoài chẳng thưa.
:::

## Cổng cuối cùng

Cổng cuối của gian $p$ mang số $p-1$, mà trên mặt đồng hồ đó chính là $-1$. Vậy câu hỏi là: $-1$ có phải là số dư của một bình phương không? Câu chuyện trước đã cho ta một phép thử: nâng số ấy lên lũy thừa $\frac{p-1}{2}$, tức là đi nửa vòng, rồi xem kết quả là $1$ hay là $-1$. Với phần lớn các cổng, làm vậy cũng tốn công. Với $-1$ thì chẳng tốn chút nào. Nhân nhiều số $-1$ với nhau, có chẵn thừa số thì được $1$, có lẻ thừa số thì được $-1$.

Thế là chỉ cần hỏi nửa vòng có chẵn không. Ở gian 13, nửa vòng là $6$, và cổng cuối mở. Ở gian 7, nửa vòng là $3$, và cổng cuối đóng. Nói chung, $\frac{p-1}{2}$ chẵn khi $4$ là ước của $p-1$. **Cổng cuối mở khi và chỉ khi cỡ của gian chia cho $4$ dư $1$.** Số nguyên tố lẻ nào không thuộc loại này thì chia cho $4$ dư $3$. Hãy nhìn lại danh sách: các gian có cổng cuối mở là $5$, $13$, $17$ và $29$, ngoài ra không còn gian nào.

![Hình 2. Mười gian, xếp theo số dư khi chia cho 4. Hình tròn tô kín là gian có cổng cuối mở.](figs/02-vi.svg)

Đàn dê có đợi ở gian 7 đến lúc quả đồi mòn hết thì cổng ấy vẫn đóng.

Với những gian mở được, ta còn chỉ ra được cả một người gọi. Trong gian 13, hãy nhân tất cả mười hai số với nhau. Mỗi số có một bạn để cùng nhân ra $1$: mười hai bội của $2$ đều khác nhau modulo $13$, nên có một bội chia cho $13$ dư $1$, đó là $2\cdot7=14$. Với số nào cũng thế. Số nào tự làm bạn với chính mình thì gọi được cổng 1, mà cổng 1 chỉ có hai người gọi là $1$ và $12$. Các số còn lại đứng thành từng đôi. Vậy cả tích là $1\cdot12\equiv-1$. Bây giờ viết nửa trên bằng dấu trừ: viết $12$ thành $-1$, $11$ thành $-2$, cứ thế đến $7$ thành $-6$. Sáu dấu trừ triệt tiêu từng đôi một, và ta được

$$-1\equiv(1\cdot2\cdot3\cdot4\cdot5\cdot6)^2\pmod{13}.$$

Người gọi đây rồi: $1\cdot2\cdot3\cdot4\cdot5\cdot6=720$, và số này chia cho $13$ dư $5$. Nếu nửa vòng là lẻ, như ở gian 7, thì thừa ra một dấu trừ, và mẹo này chịu thua. Mà thua là phải, vì ở đó làm gì có người gọi.

![Hình 3. Mười hai số của gian 13 trong hai hàng. Mỗi số ở hàng dưới bằng số ngay phía trên nó đổi dấu.](figs/03-vi.svg)

## Những số nguyên tố không bao giờ hết

Quy tắc về cổng cuối còn dùng được ở một nơi rất xa đàn dê. Các số nguyên tố chia cho $4$ dư $1$ có lúc nào hết không? Hãy lấy những số bạn đã biết, chẳng hạn $5$ và $13$, rồi lập số $N=(2\cdot5\cdot13)^2+1=16901$. Gọi $q$ là một ước nguyên tố bất kỳ của $N$. Trong gian $q$, bình phương của $130$ là $-1$, nên cổng cuối mở, và do đó $q$ chia cho $4$ dư $1$. Nhưng $q$ không phải là $5$, cũng không phải là $13$, vì $N$ chia cho hai số ấy đều dư $1$. Vậy $q$ là một số mới. (Vì sao trong tích có số $2$? Nhờ nó mà $N$ lẻ. Khi ấy $q$ cũng lẻ, và quy tắc về cổng cuối dùng được cho gian $q$.) Với một danh sách dài hơn, ta vẫn làm như vậy được, nên loại số nguyên tố này không có số cuối cùng.

## Cổng 2 và một nếp gấp

Với cổng 2, Oliver tưởng sẽ gặp lại đúng quy tắc cũ. Cậu lấy số dư khi chia cho $4$ rồi nhìn vào danh sách. Gian 3 và gian 7 đều dư $3$. Thế mà ở gian 3 cổng 2 đóng, còn ở gian 7 cổng 2 mở. Vậy với cổng 2, số dư khi chia cho $4$ chưa đủ để quyết định.

Phép thử cần đến $2^{(p-1)/2}$. Trong gian 13 đó là $2^6$, và có một cách tìm ra số này mà không cần tính lũy thừa. Lấy nửa dưới của các số, từ $1$ đến $6$, rồi nhân đôi từng số:

$$2,\;4,\;6,\;8,\;10,\;12.$$

Ba số đã rơi vào nửa trên. Bây giờ ta gấp đôi băng giấy ở chính giữa, tức là giữa $6$ và $7$, để mỗi số $x$ ở nửa trên nằm đè lên $13-x$. Số $8$ đè lên $5$, số $10$ đè lên $3$, số $12$ đè lên $1$. Gấp xong, ta có $2$, $4$, $6$, $5$, $3$, $1$. Đó lại là các số từ $1$ đến $6$, mỗi số đúng một lần. Mỗi số phải đổi chỗ tính là một lần gấp, và ở đây có ba lần.

![Hình 4. Các số từ 1 đến 6 sau khi nhân đôi trong gian 13. Ba số nằm bên kia nếp gấp, và khi gấp lại chúng vào đúng ba chỗ còn trống 5, 3 và 1.](figs/04-vi.svg)

Mỗi lần gấp là một dấu trừ, vì $13-x\equiv-x$. Vậy ta nhân sáu số ấy theo hai cách. Tính theo cách nhân đôi, tích là $2^6\cdot(1\cdot2\cdot3\cdot4\cdot5\cdot6)$. Tính theo các số đã gấp, tích vẫn là $1\cdot2\cdot3\cdot4\cdot5\cdot6$, kèm thêm ba dấu trừ. Ta bỏ được tích này ở cả hai vế, vì tích không chia hết cho $13$:

$$2^6\equiv(-1)^3=-1\pmod{13}.$$

Trong gian 13, cổng 2 đóng. Sang gian khác, ta chẳng cần nhân gì nữa. Ta chỉ đếm số lần gấp.

Đây là **bổ đề Gauss**. Bổ đề đúng cho mọi cổng $a$ không chia hết cho $p$, trong gian của một số nguyên tố lẻ $p$. Nhân $a$ với các số ở nửa dưới, rồi đếm xem có bao nhiêu số dư rơi vào nửa trên. Nếu số đếm là chẵn thì cổng $a$ mở, nếu lẻ thì cổng ấy đóng. Vì sao khi gấp lại, mỗi số của nửa dưới luôn xuất hiện đúng một lần? Nếu hai số $k$ và $m$ rơi vào cùng một chỗ thì $ka\equiv ma$ hoặc $ka\equiv-ma$. Chia cho $a$: khi ấy $k$ và $m$ bằng nhau, hoặc đối xứng nhau. Nhưng hai số ở nửa dưới không bao giờ đối xứng nhau.

## Đếm theo số tám

Với cổng 2, đếm rất nhanh. Các số được nhân đôi chính là mọi số chẵn từ $2$ đến $p-1$, và có tất cả $\frac{p-1}{2}$ số. Bao nhiêu số ở lại nửa dưới? Số chẵn $2k$ nằm dưới điểm giữa $\frac p2$ khi và chỉ khi $4k$ nhỏ hơn $p$. Vì thế ta đếm các bội của $4$ nhỏ hơn $p$. Ở gian 13 có ba bội là $4$, $8$ và $12$, nên có ba số ở lại, gồm $2$, $4$ và $6$. Còn $6-3=3$ số kia phải gấp.

Bây giờ cho gian lớn thêm $8$. Khi ấy có thêm $4$ số chẵn. Cũng có thêm $2$ bội của $4$, nên thêm $2$ số ở lại nửa dưới, còn $2$ số kia phải gấp. Số lần gấp tăng thêm $2$. Đang chẵn thì vẫn chẵn, đang lẻ thì vẫn lẻ! Các gian 3, 11 và 19 có $1$, $3$ và $5$ lần gấp, và ở cả ba gian cổng 2 đều đóng.

![Hình 5. Các số chẵn trong gian 3, 11 và 19. Những số tô kín nằm quá điểm giữa và phải gấp. Mỗi lần lại thêm hai số.](figs/05-vi.svg)

Thế là chỉ có số dư khi chia cho $8$ là đáng kể, và bốn gian nhỏ quyết định thay cho tất cả các gian khác.

| Số dư khi chia cho 8 | Một gian | Những số phải gấp | Cổng 2 |
|---|---|---|---|
| 1 | 17 | 10, 12, 14, 16 | mở |
| 3 | 3 | 2 | đóng |
| 5 | 5 | 4 | đóng |
| 7 | 7 | 4, 6 | mở |

**Cổng 2 mở khi và chỉ khi cỡ của gian chia cho $8$ dư $1$ hoặc dư $7$.** Trên mặt đồng hồ tám vạch, đó là hai vạch nằm sát vạch $0$.

![Hình 6. Mỗi câu hỏi có một mặt đồng hồ. Với cổng cuối, ta xem số dư khi chia cho 4, với cổng 2 thì xem số dư khi chia cho 8. Vạch 0 và các vạch chẵn khác không dùng đến, vì p lẻ.](figs/06-vi.svg)

Còn cổng $p-2$, tức là $-2$? Ký hiệu Legendre của $-2$ là tích của hai ký hiệu ta vừa biết. Hai ký hiệu ấy giống nhau nếu $p$ chia cho $8$ dư $1$ (cả hai cùng mở) hoặc dư $3$ (cả hai cùng đóng), và khi đó tích bằng $1$. Vậy cổng $-2$ mở trong những gian này.

Tất cả những điều trên đều cần số nguyên tố, vì phép thử nửa vòng chỉ đúng với số nguyên tố. Số $21$ chia cho $4$ dư $1$, nhưng trong gian 21 không ai mở được cổng cuối. Số $15$ chia cho $8$ dư $7$, nhưng trong gian 15 không ai mở được cổng 2.

## Tìm ra một ước mà không cần đi tìm

Số $2^{11}-1=2047$ có phải là số nguyên tố không? Ta có thể đem chia cho $3$, cho $5$, cho $7$ và lần lượt như thế. Hoặc ta nhìn sang gian 23. Vì $23=2\cdot8+7$ nên ở đó cổng 2 mở. Theo phép thử, $2$ trở về $1$ sau nửa vòng, mà nửa vòng là $11$. Vậy $2^{11}\equiv1\pmod{23}$, tức là $23$ là ước của $2^{11}-1$. Đúng thế, $2047=23\cdot89$. Cũng theo cách ấy, $47$ là ước của $2^{23}-1$, một số có bảy chữ số, và ta biết điều đó khi còn chưa nhìn thấy số ấy.

![Hình 7. Các lũy thừa của 2 trong gian 23. Sau 11 bước, chúng trở về 1, nên 23 là ước của 2047.](figs/07-vi.svg)

Cô bé Alice kể cho đàn dê nghe chuyện của gian 7. Chúng nghĩ thêm một ngày. Rồi chúng kéo nhau sang gian 13, có người gọi $5$ cho chúng, và từ đó không ai thấy chúng đứng đợi nữa.

## Con đường đã đi

![Hình 8. Các bước của câu chuyện.](figs/08-vi.svg)

::: {.verse}
**Chia bốn và chia tám**

| Chia bốn thừa ra một,
| Cổng cuối mở ra ngay.
| Chia bốn thừa ra ba,
| Đừng đợi thêm một ngày.
|
| Muốn hỏi về số hai,
| Bước chẵn đến cuối gian,
| Gấp nửa xa trở lại,
| Đếm chẵn: mở, khỏi bàn.
|
| Chia tám thừa một, bảy,
| Cổng hai mở đón dê.
| Còn thừa ba, thừa năm
| Thì dắt dê đi về.
:::

Bác Gunnakarr tạm hài lòng. Ở gian nào bác cũng nói được cổng cuối có mở không và cổng 2 có mở không. Nhưng ở gian 23, cổng 2 mở, mà bác đứng đó và không biết cổng mở cho ai. Làm sao đi từ một tiếng vọng trở về người gọi?

## Bí mật toán học

> **Số −1.** Với mọi số nguyên tố lẻ $p$, $\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}$. Vậy $-1$ là thặng dư bậc hai modulo $p$ khi và chỉ khi $p\equiv1\pmod4$. Khi ấy $\left(\frac{p-1}{2}\right)!$ là một nghiệm của $x^2\equiv-1\pmod p$.
>
> **Bổ đề Gauss.** Cho $p$ là một số nguyên tố lẻ và $a$ là một số không chia hết cho $p$. Gọi $\mu$ là số các tích trong dãy $a,2a,\dots,\frac{p-1}{2}a$ có số dư modulo $p$ lớn hơn $\frac p2$. Khi ấy $\left(\frac ap\right)=(-1)^\mu$.
>
> **Số 2.** $2$ là thặng dư bậc hai modulo $p$ khi và chỉ khi $p\equiv1$ hoặc $p\equiv7\pmod8$. Số $-2$ là thặng dư bậc hai khi và chỉ khi $p\equiv1$ hoặc $p\equiv3\pmod8$.
>
> **Số nguyên tố.** Có vô số số nguyên tố $p\equiv1\pmod4$.

Ký hiệu Legendre $\left(\frac ap\right)$ bằng $1$ nếu cổng $a$ mở và bằng $-1$ nếu cổng ấy đóng. Ký hiệu này không phải là phân số. Dấu $!$ đọc là "giai thừa", chỉ tích của mọi số nguyên từ $1$ đến số đứng trước nó. Chữ $\mu$ đọc là "muy", ở đây là số lần gấp.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cổng cuối | Cỏ ở những gian chia cho 4 dư 1 | Biết $x^2\equiv-1$ có nghiệm hay không |
| Tích của nửa dưới | 1 · 2 · 3 · 4 · 5 · 6 chia cho 13 dư 5 | Chỉ ra một người gọi được cổng cuối |
| Số nguyên tố mới từ số cũ | 130 nhân 130 rồi thêm một | Thấy các số nguyên tố 4k + 1 không bao giờ hết |
| Bổ đề Gauss | Gấp băng giấy rồi đếm | Tính ký hiệu Legendre bằng cách đếm |
| Cổng 2 | Hai vạch sát vạch 0 trên mặt đồng hồ tám vạch | Biết $x^2\equiv2$ có nghiệm hay không |

## Thử nghĩ xem

1. Trong gian 61, cổng cuối có mở không? Cổng 2 có mở không? Còn gian 71 thì sao?
2. Dùng bổ đề Gauss, hãy tính ký hiệu Legendre của $3$ trong gian 7.
3. Trong gian $p$, cổng 2 và cổng cuối đều mở. Khi ấy $p$ chia cho $8$ dư bao nhiêu? Hãy tìm một gian như thế trong danh sách.

::: {.answers}
**Lời giải.** 1. $61=15\cdot4+1$ nên cổng cuối mở, và $61=7\cdot8+5$ nên cổng 2 đóng. $71=17\cdot4+3=8\cdot8+7$ nên ở đó cổng cuối đóng và cổng 2 mở. 2. Các tích $3$, $6$, $9$ chia cho $7$ dư $3$, $6$, $2$. Chỉ có $6$ lớn hơn $3{,}5$. Vậy có một lần gấp, và ký hiệu là $-1$. 3. Dư $1$, vì $p$ chia cho $4$ dư $1$, còn chia cho $8$ thì dư $1$ hoặc $7$. Gian 17 là một gian như thế.
:::

## Ghi chú lịch sử

**Số 2047.** Những số dạng $2^n-1$ đã làm nhiều người cẩn thận nhầm lẫn. Năm 1536, Hudalricus Regius chỉ ra rằng $2^{11}-1=2047$ không phải là số nguyên tố mà bằng $23\cdot89$. Năm 1603, Pietro Cataldi có kết quả đúng cho các số mũ $17$ và $19$, rồi viết rằng $23$, $29$, $31$ và $37$ cũng cho số nguyên tố. Năm 1640, Fermat chỉ ra ông sai ở $23$ và $37$. Năm 1738, Euler chỉ ra ông sai ở $29$. Với số mũ $23$, chỉ cần nhìn sang gian 47, nơi cổng 2 mở.

*Nguồn: The PrimePages, "Mersenne Primes: History, Theorems and Lists".*

**Cuộc đua của hai loại số nguyên tố.** Trong một lá thư năm 1853, Pafnuty Chebyshev viết rằng các số nguyên tố dạng $4n+3$ nhiều hơn các số nguyên tố dạng $4n+1$. Cả hai loại đều không bao giờ hết, nhưng nếu đếm lần lượt từ nhỏ đến lớn thì loại thứ nhất dẫn trước rất lâu. Loại có cỏ sau cổng cuối vượt lên lần đầu tiên ở số $26\,861$. Số nguyên tố tiếp theo là $26\,863$, thuộc loại kia, và thế là mất luôn vị trí dẫn đầu.

*Nguồn: Andrew Granville và Greg Martin, "Prime Number Races", arXiv math/0408319.*
