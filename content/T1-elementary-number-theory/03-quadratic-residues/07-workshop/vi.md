---
title: Buổi thực hành trong hang
form: 2
quote: "Xin đừng cho tiếng vọng ăn. Cho một lần là nó về hoài."
by: "Tấm biển ở cửa hang"
---

Bác Gunnakarr phải xuống thung lũng mua muối, vì giờ bác có tới 76 cái bát. Bác giao cho Alice chìa khóa của hang, một túi đậu và một lời dặn: đừng hét lên điều gì mà cô không muốn nghe hai lần.

Thế là tối nay hang vắng. Đàn dê nằm trên bãi cỏ sau cánh cổng cuối, và chẳng ai đếm gì cả. Ba thí nghiệm và mười câu đố đang chờ ở đây. Với hai trong ba thí nghiệm, bạn không cần có hang, chỉ cần một gian bếp.

![Hình 1. Chìa khóa, túi đậu và cửa hang. Ai cũng vào được.](figs/01-vi.svg)

## Phòng thí nghiệm

### Gian hang do bạn chọn cỡ

Trong sáu câu chuyện vừa rồi, cỡ của gian do người khác chọn. Bây giờ đến lượt bạn. Một con dê gọi, số của nó được bình phương, cánh cổng mang số dư mở ra, và tất cả những con gọi được cổng này cùng ngẩng đầu lên.

::: {.play #own-hall}
![Hình 2. Gian 13. Dê số 5 gọi, 25 chia cho 13 dư 12, nên cổng 12 mở. Những người gọi được cổng ấy là 5 và 8.](figs/02-vi.svg)

**Gian hang do bạn chọn cỡ.** Hãy tìm một gian trong đó có cổng với bốn người gọi. Rồi tìm gian có cổng với tám người gọi. Từ 5 đến 30 chỉ có đúng một cỡ như thế. Trên giấy: chọn một cỡ từ 5 đến 30, viết các số của gian thành vòng tròn, bình phương từng số rồi vẽ mũi tên từ số ấy đến số dư của bình phương. Sau đó đếm số mũi tên đi đến mỗi cổng. Số 0 không có cổng.
:::

Trước khi bắt đầu, bạn thử đoán: những cỡ có bốn người gọi có hiếm không? Đây là mọi gian từ 5 đến 30.

| Số người gọi nhiều nhất của một cổng | Cỡ của gian |
|---|---|
| 2 | 5, 6, 7, 9, 10, 11, 13, 14, 17, 19, 22, 23, 25, 26, 29 |
| 3 | 18 |
| 4 | 8, 12, 15, 16, 20, 21, 28, 30 |
| 6 | 27 |
| 8 | 24 |

Mọi số nguyên tố lẻ đều nằm ở hàng đầu, đúng như câu chuyện thứ nhất đã hứa. Gian 24 có cỡ $8\cdot3$, và cổng 1 ở đó có $4\cdot2=8$ người gọi. Còn 18 và 27 thì chưa truyện nào nhắc tới.

Lý do là bảng này xét mọi cổng, kể cả những cổng mang số có ước chung với cỡ của gian. Trong gian 18, cổng đông nhất là cổng 9, với những người gọi là $3$, $9$ và $15$. Hãy tách $18$ thành $2$ và $9$. Trong gian 2, cổng ấy có một người gọi. Trong gian 9, cổng 9 chính là số $0$, mà ở đó bình phương của $0$, $3$ và $6$ đều dư $0$. Vậy có $1\cdot3=3$ người gọi. Câu đố số 9 sẽ cho bạn thấy chuyện tương tự ở gian 27.

### Hạt đậu trên băng giấy

Bạn cần một băng giấy và ít nhất sáu hạt đậu. Viết các số từ 1 đến 12 lên băng giấy, số nọ cạnh số kia, ô nào cũng rộng bằng nhau. Đó là gian 13. Gấp băng giấy ở chính giữa, giữa số 6 và số 7, rồi mở ra.

Chọn một cổng, chẳng hạn cổng 5. Đi quanh gian bằng những bước dài 5 và đặt một hạt đậu vào mỗi chỗ trong sáu chỗ đầu tiên: 5, 10, 2, 7, 12, 4. Giữa 12 và 1 còn có chỗ 0. Trên băng giấy chỗ ấy không có ô, nhưng bạn vẫn phải đếm. Vậy năm bước từ 10 là 11, 12, 0, 1, 2. Đếm số hạt nằm bên kia nếp gấp. Có ba hạt, ba là số lẻ, nên cổng 5 đóng. Đó là bổ đề Gauss trong câu chuyện thứ ba.

![Hình 3. Sáu hạt đậu cho cổng 5. Ba hạt nằm bên kia nếp gấp.](figs/03-vi.svg)

| Cổng | Chỗ của sáu hạt đậu | Số hạt bên kia nếp gấp | Cổng ấy |
|---|---|---|---|
| 2 | 2, 4, 6, 8, 10, 12 | 3 | đóng |
| 3 | 3, 6, 9, 12, 2, 5 | 2 | mở |
| 4 | 4, 8, 12, 3, 7, 11 | 4 | mở |
| 5 | 5, 10, 2, 7, 12, 4 | 3 | đóng |

Bây giờ gấp băng giấy lại thật khéo, để mỗi hạt đậu ở bên kia nếp gấp nằm đè lên số đối xứng với nó ở nửa dưới. Có bao giờ hai hạt đậu chung một chỗ không? Hãy thử với một cổng bất kỳ từ 1 đến 12. Cuối cùng, trên mỗi số từ 1 đến 6 luôn có đúng một hạt. Nếu bạn thấy hai hạt trên cùng một số thì bạn đã đếm nhầm, có lẽ là ở chỗ 0.

### Hàng nào là của đồng xu?

Đây là ba hàng ô. Hai hàng lấy từ các cánh cổng của hai gian, ô đậm là cổng mở, ô trống là cổng đóng. Hàng còn lại ghi kết quả tung một đồng xu. Trong cả ba hàng, khoảng một nửa số ô là ô đậm. Hàng C có 30 ô, hai hàng kia có 28 ô, nhưng điều đó chẳng giúp được gì, vì muốn tung đồng xu bao nhiêu lần cũng được.

![Hình 4. Ba hàng ô. Hàng nào là của đồng xu?](figs/04-vi.svg)

Đừng đếm. Trước hết hãy ghi lại câu trả lời bạn đoán. Sau đó đọc mỗi hàng từ trái sang, rồi từ phải sang, và so hai lần đọc. Câu trả lời nằm ở cuối phần lời giải các câu đố.

Vì sao cách này dùng được? Cổng $a$ và cổng $p-a$ khác nhau một thừa số $-1$. Nếu cổng cuối mở thì hai cổng ấy cùng mở hoặc cùng đóng. Nếu cổng cuối đóng thì một cổng mở, cổng kia đóng. Vậy hàng cổng trong gian của một số nguyên tố luôn thuộc một trong hai loại, còn đồng xu thì chẳng biết gì về chuyện ấy.

Bạn hãy lấy một đồng xu trong bếp, tung 28 lần rồi ghi lại hàng của riêng mình. Liệu hàng ấy có thể tình cờ đọc từ hai đầu đều như nhau không? Có thể, nhưng khi đó 14 cặp ô phải khớp nhau, và xác suất là một phần $2^{14}=16\,384$. Nếu hàng của bạn làm được thế, hãy khoe ngay với ai đó, vì còn lâu bạn mới gặp lại.

## Câu đố

1. Trong gian 13, ai mở được cổng 10?
2. Trong gian 17, cổng 5 có mở không? Chỉ được bình phương ba lần.
3. Gian 29 vừa rộng vừa tối. Trong các cổng $-1$, $2$ và $-2$, cổng nào mở? Bạn được chia 29 cho 8, ngoài ra không được làm gì khác.
4. Gian 11 có cỡ $4\cdot2+3$. Hãy tìm một người gọi được cổng 3 bằng một lũy thừa, rồi tìm người còn lại.
5. Trong gian 105, có bao nhiêu con dê đứng trước cổng 1? Dê số 34 là một trong số đó. Con dê này để lộ những ước nào của 105? (Dê số 1 cũng đứng ở đấy.)
6. Một mảnh giấy ghi $x^2+4x+1\equiv0$ trong gian 13. Ai viết mảnh giấy ấy?
7. Trong gian của một số nguyên tố, cổng 2 và cổng 3 đóng. Còn các cổng 6, 12 và 18 thì sao?
8. Trong gian 97, bác Gunnakarr vác giường đi từ cổng 1. Nếu chỉ biết chặn trên và biết số của cổng là số nguyên tố thì muộn nhất bác dừng ở cổng nào? Và thực ra bác dừng ở đâu?
9. Trong gian 27, có sáu con dê đứng trước cổng 9. Hãy tìm chúng. Có một quy tắc nói rằng với lũy thừa của một số nguyên tố lẻ, mỗi cổng có hai người gọi hoặc không có ai. Vì sao ở đây không có gì trái với quy tắc ấy?
10. Hãy tìm gian nhỏ nhất có cỡ là số nguyên tố mà cổng 2, cổng 3 và cổng cuối đều mở.

::: {.answers}
**Lời giải.**

1. Dê số $6$ và dê số $7$, vì $6^2=36=2\cdot13+10$, và $7=13-6$.
2. Không. $5^2=25\equiv8$, $5^4\equiv64\equiv13$ và $5^8\equiv169\equiv16$, tức là $-1$. Theo tiêu chuẩn Euler, cổng ấy đóng.
3. $29$ chia cho $8$ dư $5$. Vậy $29$ chia cho $4$ dư $1$, nên cổng $-1$ mở. Cổng $2$ đóng, vì chỉ với số dư $1$ và $7$ thì cổng này mới mở. Còn $-2$ là mở nhân đóng, nên đóng.
4. $\frac{11+1}4=3$ và $3^3=27\equiv5$. Những người gọi là $5$ và $6$, vì $5^2=25\equiv3$.
5. $105=3\cdot5\cdot7$, nên có $2\cdot2\cdot2=8$ con dê. Dê $34$ và dê $1$ không đối xứng nhau. $34-1=33$ có ước chung $3$ với $105$, còn $34+1=35$ cho ước $35$.
6. Dê số $2$ hoặc dê số $7$. $D=16-4=12\equiv-1$, và những người gọi được cổng cuối là $5$ và $8$. Từ $2x+4\equiv5$ ta được $x=7$, từ $2x+4\equiv8$ ta được $x=2$.
7. $6=2\cdot3$ là đóng nhân đóng, nên mở. $12=2^2\cdot3$ đóng, và $18=2\cdot3^2$ cũng đóng, vì nhân thêm một bình phương thì không có gì thay đổi. Gian 29 là một ví dụ.
8. $(n-1)n<97$ cho phép $n$ lên đến $10$, và $n$ phải là số nguyên tố. Vậy muộn nhất là cổng 7. Thực ra bác dừng ở cổng 5.
9. $3$, $6$, $12$, $15$, $21$ và $24$. Quy tắc ấy chỉ nói về những cổng mang số không chia hết cho số nguyên tố, mà $9$ thì chia hết cho $3$.
10. Gian 73. Muốn cổng $2$ và cổng $-1$ cùng mở thì cỡ phải chia cho $8$ dư $1$. Những số nguyên tố đầu tiên như thế là $17$, $41$ và $73$. Trong gian 17 và gian 41, cổng 3 đóng. Trong gian 73, dê 32 mở cổng 2, dê 21 mở cổng 3 và dê 27 mở cổng 72.

**Ba hàng ô.** Hàng B là của đồng xu. Hàng A đọc từ hai đầu đều như nhau. Đó là gian 29, nơi cổng cuối mở. Hàng C mà đọc ngược thì ô đậm hóa trống, ô trống hóa đậm. Đó là gian 31, nơi cổng cuối đóng. Hàng B không thuộc loại nào trong hai loại ấy.
:::

## Sổ tay của cả chương

| Câu chuyện | Ý tưởng | Dùng để làm gì |
|---|---|---|
| 1 | $x$ và $-x$ có cùng bình phương, nên một nửa số cổng mở | Đếm các bình phương modulo $p$ |
| 2 | Lũy thừa $\frac{p-1}2$ cho $1$ hoặc $-1$ | Thử một cổng mà không cần tìm người gọi |
| 3 | $p$ modulo $4$ quyết định cổng $-1$, $p$ modulo $8$ quyết định cổng $2$ | Trả lời một lần cho vô số gian |
| 4 | Một cổng đóng vẽ ra mặt đồng hồ nhỏ, và số thử đi thêm một nửa số bước còn thiếu | Tìm ra người gọi |
| 5 | Từng phần của cỡ trả lời riêng | Đếm người gọi trong mọi gian và tìm thừa số |
| 6 | Tổng các ký hiệu Legendre là $-1$, và cổng đóng đầu tiên ở gần | Biết được điều gì đó về cả hàng cổng |

::: {.verse}
**Giờ đóng cửa hang**

| Dê lên bãi cỏ ngủ ngon,
|     Đậu về trong túi, vẫn còn thiếu hai.
| Giường kê chỗ vắng, nằm dài,
|     Bác đi, khăn quấn vòng ngoài vòng trong.
|
| Cửa hang, ai gọi thử không?
|     Hang bình phương số, thoáng xong đáp rồi.
| Âm, dương? Hang chịu, bạn ơi:
|     Hai người đối dấu, một lời vọng ra.
:::

## Cánh cửa tiếp theo

Một buổi tối, Alice đứng trong gian 41 và gọi 13. Cổng 5 mở, vì $169=4\cdot41+5$. Rồi cô sang gian 5 và hỏi cổng 41. Ở đó không có cổng nào mang số ấy, nhưng $41$ chia cho $5$ dư $1$, và cổng 1 mở. Vậy cổng 5 mở trong gian 41, và cổng 41 mở trong gian 5. Cô thử thêm vài cặp số nguyên tố khác.

| Hai số nguyên tố | Cổng của số thứ nhất có mở trong gian của số thứ hai? | Cổng của số thứ hai có mở trong gian của số thứ nhất? |
|---|---|---|
| 5 và 41 | có | có |
| 3 và 13 | có | có |
| 5 và 13 | không | không |
| 3 và 7 | không | có |
| 3 và 11 | có | không |

Ba cặp đầu cho hai câu trả lời giống nhau, hai cặp cuối thì không. Hai gian chẳng liên quan gì đến nhau: cổng khác, dê khác, tiếng vọng cũng khác. Làm sao gian này biết được gian kia trả lời thế nào?

![Hình 5. Hai ngọn đồi, ở giữa là sương mù. Mỗi bên có câu trả lời của mình, và không ai nhìn thấy được từ bên này sang bên kia.](figs/05-vi.svg)

Muốn biết điều đó thì phải ra khỏi hang. Ngoài kia có hai ngọn đồi, ở giữa là sương mù. Trên mỗi ngọn đồi có một người đang chờ câu trả lời từ phía bên kia. Nếu cổng 5 mở trong gian 41 thì cổng 41 có phải mở trong gian 5 không?
