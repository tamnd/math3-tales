---
title: Vũ công ghé đủ mọi phiến đá
form: 2
quote: "Chỗ nào tôi cũng đã qua, và qua chỗ nào tôi cũng quét."
by: "Cây chổi, nói với cây phất trần cả đời mới phủi có mỗi chiếc đàn"
---

Cứ thứ bảy, trường dạy nhảy quét sân bằng cách khiêu vũ. Một vũ công cầm chổi, xuất phát từ phiến đá số 1, bước đến phiến nào thì quét phiến ấy. Về đến nhà là xong việc và có súp.

Sáng nay vũ công số 3 nhanh tay giành được chổi trước. Mỗi nhịp anh nhân với 3 như mọi ngày, bỏ đi các vòng mười ba. Anh quét phiến 1, phiến 3, phiến 9. Rồi $9\cdot3=27$, mà 27 trên mặt số này là 1, thế là anh cúi chào, dựa chổi vào cửa bếp. Cả buổi quét sân kéo dài ba nhịp trống. Chín phiến đá vẫn bẩn y như cũ.

Thứ bảy tuần sau đến lượt vũ công số 2. Anh quét 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10 và 7, xong hết mới về đến nhà. Mười hai phiến đá không còn một chiếc lá. Còn trên phiến 0 thì mèo Euclid nằm ngủ, và mèo thì không ai quét.

![Hình 1. Bên trái là sân sau khi vũ công số 3 quét, bên phải là sau khi vũ công số 2 quét. Phiến xanh đã sạch, phiến xám còn bẩn.](figs/01-vi.svg)

Số bước cho đến khi một vũ công về nhà là **cấp** của người ấy. Vũ công số 2 cần mười hai bước, và trước lúc về không giẫm lại phiến nào. Mười hai phiến khác nhau tức là tất cả rồi. Còn phiến 0 thì không ai tới được: 13 là số nguyên tố, nên tích của hai số từ 1 đến 12 không bao giờ là bội của 13. Vậy ai có cấp lớn nhất có thể thì quét hết sân. Một số như thế có tên riêng: 2 là một **căn nguyên thủy** modulo 13. Trên mặt số $n$ phiến đá, các phần tử khả nghịch, tức là những số gỡ lại được, có tất cả $\varphi(n)$ số, và

$$g\text{ là căn nguyên thủy modulo }n\text{ khi và chỉ khi }\operatorname{ord}_n(g)=\varphi(n).$$

Hai chữ "nguyên thủy" làm Oliver hiểu nhầm ngay. Cậu tưởng đó là thứ thô sơ nhất, đơn giản nhất, bèn cho gọi vũ công số 1. Nhưng số 1 chỉ quét được một phiến. Phải hiểu "nguyên thủy" là cái có trước, từ đó mọi cái khác sinh ra: các phần tử khả nghịch còn lại đều là lũy thừa của $g$, như cành mọc ra từ gốc. Số 11 trông rắc rối hơn số 3, vậy mà số 11 quét hết sân, còn số 3 thì không.

::: {.verse}
**Anh số Ba cầm chổi**

| Anh số Ba giành chổi:
| "Việc này cứ để tôi!"
| Quét Một, Ba, rồi Chín,
| Súp vẫn còn bốc hơi.
|
| Lá vàng nằm khắp chỗ,
| Phiến Bốn rồi phiến Hai.
| Anh dựa chổi, bưng súp:
| "Còn lại để ngày mai!"
:::

## Bốn mươi phiến đá, hai lần ngó

Mặt số nào cũng có một vũ công như thế chăng? Nếu số phiến đá là một số nguyên tố $p$ thì có. Ta đã đếm điều này trong phòng treo áo: có đúng $\varphi(p-1)$ vũ công cần đủ $p-1$ bước, và con số ấy không bao giờ bằng 0. Nhưng phòng treo áo không cho biết đó là ai.

Dạo ấy trường mới mua thêm một cái sân lớn có 41 phiến đá. Phải quét bốn mươi phiến. Muốn thử một vũ công thì phải chạy theo người ấy đến bốn mươi nhịp, mà trời đã sẩm tối.

Alice nghĩ theo lối khác. Trên mặt số nguyên tố, cấp của mỗi vũ công là một ước của $p-1$, ở đây là 40. Vậy cấp chỉ có thể là 1, 2, 4, 5, 8, 10, 20 hoặc 40. Ai không quét hết sân thì có một trong bảy cấp đầu. Mà người ấy đâu chỉ về nhà một lần, người ấy ở nhà vào mọi nhịp là bội của cấp. Thế thì có thể bắt quả tang muộn hơn cũng được.

Oliver hiểu ngay phải làm gì, hay đúng hơn là hiểu gần hết. Cậu bảo ai về nhà quá sớm thì đến nửa buổi cũng đang ở nhà, nên cứ đợi nhịp 20 rồi ra ngó một lần là đủ.

Đến nhịp 20, họ ra ngó. Vũ công số 2 đứng trên phiến 1, thế là lộ. Vũ công số 3 đứng trên phiến 40, chưa về nhà, nên Oliver trao chổi cho anh. Đến tối, sân sạch được tám phiến.

| Vũ công | Phiến đá ở nhịp 8 | Phiến đá ở nhịp 20 | Ta biết được gì |
|---:|---:|---:|---|
| 2 | 10 | **1** | về nhà quá sớm |
| 3 | **1** | 40 | về nhà quá sớm |
| 4 | 18 | **1** | về nhà quá sớm |
| 5 | 18 | **1** | về nhà quá sớm |
| 6 | 10 | 40 | quét hết sân |

Vũ công số 3 đi 1, 3, 9, 27, 40, 38, 32, 14, rồi $14\cdot3=42$ là 1. Cấp của anh là 8. Anh ở nhà vào các nhịp 8, 16, 24, 32 và 40, nhưng không ở nhà vào nhịp 20. Ngó lúc nửa buổi thì không bắt được anh. Vậy phải ngó những lúc nào mới đủ?

Trong bốn mươi nhịp, vũ công số 3 đi được $40:8=5$ vòng. Một phần năm của bốn mươi nhịp là đúng một vòng, nên anh ở nhà vào nhịp $40:5=8$. Vũ công số 4 có cấp 10, đi được $40:10=4$ vòng. Một nửa của bốn mươi nhịp là đúng hai vòng, nên anh ở nhà vào nhịp $40:2=20$.

Ai về nhà quá sớm thì cũng như vậy. Trong bốn mươi nhịp, người ấy đi được nhiều hơn một vòng, chẳng hạn $r$ vòng, và $r$ là ước của 40. Trong $40=2\cdot2\cdot2\cdot5$ chỉ có hai số nguyên tố là 2 và 5, nên $r$ chia hết cho 2 hoặc cho 5. Nếu $r$ chia hết cho 2 thì một nửa số nhịp cũng là những vòng trọn vẹn, và người ấy ở nhà vào nhịp 20. Nếu $r$ chia hết cho 5 thì một phần năm số nhịp cũng là những vòng trọn vẹn, và người ấy ở nhà vào nhịp 8. Không còn trường hợp thứ ba. Ai vắng nhà ở cả hai nhịp ấy thì chỉ đi có một vòng, tức là có cấp 40.

![Hình 2. Tám ước của 40. Ai ở nhà vào nhịp 20 thì nằm trong vùng xanh, ai ở nhà vào nhịp 8 thì nằm trong vùng cam. Chỉ có 40 nằm ngoài cả hai.](figs/02-vi.svg)

Với số phần tử khả nghịch nào cũng làm được như vậy: mỗi số nguyên tố là ước của $\varphi(n)$ thì cần một lần ngó. Với 40, ta ngó hai lần thay vì chạy theo bốn mươi nhịp.

Mà cũng không cần chờ đến nhịp 20. Nếu sau một số nhịp, vũ công đứng trên phiến $s$, thì sau số nhịp gấp đôi người ấy đứng trên phiến $s\cdot s$. Với vũ công số 6, nhịp 2 là phiến 36, nhịp 4 là phiến 25, nhịp 8 là phiến 10, nhịp 16 là phiến 18. Nhịp 20 là nhịp 16 thêm bốn nhịp nữa: $18\cdot25=450$, tức là $410+40$, phiến 40. Tất cả chỉ có năm phép nhân.

![Hình 3. Vũ công số 6 trên mặt số 41 phiến đá. Mỗi mũi tên làm số nhịp tăng gấp đôi, còn nhịp 20 thì ghép từ 16 và 4.](figs/03-vi.svg)

Cách này có một chỗ yếu. Phải biết trong $p-1$ có những số nguyên tố nào. Với bốn mươi thì dễ, nhưng với một số có hàng trăm chữ số thì đó có khi lại là phần khó nhất của cả công việc.

## Biết một người là biết những người kia

Trở về sân mười ba phiến. Vũ công số 2 quét hết sân. Còn bao nhiêu người làm được như anh, và có phải thử lại từng người không?

Không phải thử. Vũ công số 2 đến phiến nào cũng được, nên mỗi vũ công khác chỉ là vũ công số 2 đi một số bước cố định trong mỗi nhịp. Ta viết mười hai phiến đá lên đồng hồ đếm bước của anh, theo thứ tự anh ghé qua. Vũ công số 6 nằm ở giờ thứ 5, vì $2^5=32$, tức là 6. Vậy vũ công số 6 chính là vũ công số 2 đi năm bước mỗi nhịp. Anh có gặp đủ các giờ trên đồng hồ không? Quy tắc bước nhảy ở truyện đầu trả lời là có: trong số 5 không có thừa số 2, cũng không có thừa số 3, nên phải đủ mười hai nhịp thì tổng số bước mới chia hết cho $12=2\cdot2\cdot3$. Còn vũ công số 8 nằm ở giờ thứ 3. Đi mỗi nhịp ba bước, anh chỉ gặp các giờ 3, 6, 9, 0, và sau bốn nhịp đã về đến nhà.

![Hình 4. Đồng hồ đếm bước của vũ công số 2, giờ ghi bên ngoài, phiến đá ghi bên trong. Nhảy năm giờ một thì gặp đủ các phiến, nhảy ba giờ một thì chỉ gặp bốn phiến.](figs/04-vi.svg)

Những kiểu nhảy tốt là 1, 5, 7 và 11, và những người quét hết sân là $2^1=2$, $2^5=6$, $2^7=11$ và $2^{11}=7$. Ở sân lớn, ta bắt đầu từ vũ công số 6 để tìm ra những người khác, chẳng hạn $6^3=216$, ở đó là 11. Tất cả có $\varphi(40)=16$ người quét hết được bốn mươi phiến đá, tức là cứ năm vũ công thì có hai người. Vậy tìm cũng không lâu.

## Ai là người đầu tiên?

Gặp một mặt số mới, bà Lennadom thử số 2, rồi số 3, cứ thế, mỗi người chỉ ngó vài lần. Bà phải thử đến đâu? Cuốn danh mục của trường có đủ các mặt số nguyên tố từ 3 đến 97 phiến đá.

| Người quét hết sân đầu tiên | Các mặt số nguyên tố dưới 100 |
|---:|---|
| 2 | 3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 67, 83 |
| 3 | 7, 17, 31, 43, 79, 89 |
| 5 | 23, 47, 73, 97 |
| 6 | 41 |
| 7 | 71 |

![Hình 5. 24 mặt số nguyên tố từ 3 đến 97 phiến đá, xếp chồng theo người quét hết sân đầu tiên. Không mặt số nào thuộc về số 4, và sẽ không bao giờ có.](figs/05-vi.svg)

Một nửa số mặt số này chỉ thử một lần là được. Vì sao số 4 không bao giờ có mặt? Vũ công số 4 là vũ công số 2 đi hai bước mỗi nhịp, mà với mọi số nguyên tố từ 3 trở lên, $p-1$ là số chẵn. Số bước và số giờ có ước chung là 2, nên ít nhất nửa sân bị bỏ sót.

Tính đến 1000 phiến đá, lần tìm lâu nhất dừng ở vũ công số 21, trên mặt số 409 phiến. Nhưng bảng này không cho thấy quy luật nào. Chưa ai có công thức cho người đầu tiên. Ai cũng tin rằng người ấy luôn đến sớm, kể cả trên những mặt số khổng lồ. Tính đến tháng 12 năm 2026 vẫn chưa có chứng minh nào đã được thẩm định.

## Con đường đã đi

![Hình 6. Từ cái sân bẩn đến danh sách đầy đủ những người quét hết sân.](figs/06-vi.svg)

::: {.verse}
**Hai lần ngó**

| Chạy theo từng bước làm chi,
| Bốn mươi nhịp ấy, ai đi cho cùng.
| Nhịp hai mươi ngó một vòng,
| Thêm lần nhịp Tám là xong việc rồi.
| Nhà mà có kẻ đứng chơi
| Thì xin lại chổi, mời ngồi nghỉ chân.
| Nhược bằng vắng cả hai lần,
| Yên tâm người ấy quét sân sạch làu.
:::

Sân sạch rồi thì người quét hết sân còn được việc gì? Nhờ có người ấy, phần tử khả nghịch nào cũng thành lũy thừa của một con số duy nhất, và rồi ta sẽ thấy điều này quý hơn cả súp. Oliver muốn mỗi mặt số trong trường phải có một người như thế. Cậu viết tên lên những tấm thẻ nhỏ, một tấm cho mặt số năm phiến, một tấm cho bảy, một tấm cho chín. Đến mặt số tám phiến đá, cậu thử 1, 3, 5 rồi 7, và tấm thẻ vẫn trắng. Mặt số ấy hỏng chăng, hay còn những mặt số khác cũng như vậy?

## Bí mật toán học

> **Căn nguyên thủy.** Cho $g$ và $n$ nguyên tố cùng nhau. Khi đó $g$ là căn nguyên thủy modulo $n$ nếu $\operatorname{ord}_n(g)=\varphi(n)$. Trong trường hợp này, mỗi phần tử khả nghịch modulo $n$ là một trong các số $1,g,g^2,\dots,g^{\varphi(n)-1}$.
>
> **Trên mặt số nguyên tố.** Mỗi số nguyên tố $p$ có đúng $\varphi(p-1)$ căn nguyên thủy. Nếu $g$ là một trong số đó thì tất cả các căn nguyên thủy là $g^k$ với $1\le k\le p-1$ và $\gcd(k,p-1)=1$.
>
> **Phép thử.** $g$ là căn nguyên thủy modulo $n$ khi và chỉ khi
>
> $$g^{\varphi(n)/q}\not\equiv1\pmod n\quad\text{với mọi số nguyên tố }q\mid\varphi(n).$$

Hai số nguyên tố cùng nhau không có ước chung nào ngoài 1, còn gcd là ước chung lớn nhất. Dấu $\not\equiv$ cho biết hai số nằm trên hai phiến đá khác nhau, và $q\mid\varphi(n)$ nghĩa là $q$ là ước của $\varphi(n)$. Phép thử không nói rằng có căn nguyên thủy. Nó chỉ cho biết một số $g$ đã cho có phải là căn nguyên thủy hay không.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Căn nguyên thủy | Vũ công quét mọi phiến đá trừ phiến 0 | Mọi phần tử khả nghịch là lũy thừa của một số |
| Số lượng $\varphi(p-1)$ | Chiếc giá cuối trong phòng treo áo | Biết chắc rằng tìm thì sẽ thấy |
| Phép thử | Hai lần ngó, nhịp 20 và nhịp 8 | Kiểm tra $g$ mà không phải chạy theo |
| Gấp đôi số nhịp | Từ phiến $s$ sang phiến $s\cdot s$ | Đến nhịp 20 bằng năm phép nhân |
| Kiểu nhảy tốt | Mỗi nhịp năm giờ trên đồng hồ mười hai giờ | Một căn nguyên thủy cho ta những căn còn lại |

## Thử nghĩ xem

1. Tìm mọi căn nguyên thủy modulo 7. Phải có bao nhiêu số?
2. Mặt số 29 phiến đá có 28 phần tử khả nghịch. Phải ngó vào những nhịp nào? Vũ công số 2 có quét hết sân không? Cho biết $2^{14}$ là phiến 28.
3. Số 3 là một căn nguyên thủy modulo 17. Ở đó những kiểu nhảy nào là tốt, và có bao nhiêu người quét hết sân?

::: {.answers}
**Lời giải.** 1. Phải có $\varphi(6)=2$ số. Vũ công số 3 đi 1, 3, 2, 6, 4, 5 nên là một căn, còn đi năm bước mỗi nhịp thì được $3^5=243$, tức là 5. Vậy đó là 3 và 5. 2. Trong 28 có hai số nguyên tố 2 và 7, nên phải ngó vào nhịp 14 và nhịp 4. Ở nhịp 14 người ấy đứng trên phiến 28, ở nhịp 4 trên phiến 16. Cả hai lần đều vắng nhà, vậy người ấy quét hết sân. 3. Có 16 phần tử khả nghịch, và chỉ có số nguyên tố 2 là ước của 16, nên kiểu nhảy nào có số bước lẻ cũng tốt. Có $\varphi(16)=8$ người quét hết sân.
:::

## Ghi chú lịch sử

**Chỗ nhiều gai.** Cái tên này do Leonhard Euler đặt, và Carl Friedrich Gauss giữ lại trong cuốn "Disquisitiones Arithmeticae" năm 1801. Ở điều 56, Gauss vừa lịch sự vừa nghiêm khắc: trước Euler chưa ai thử chứng minh rằng những số như thế tồn tại, còn chứng minh của chính Euler thì hở hai chỗ. Ở điều 73, ông kể rằng Euler thấy việc tìm ra chúng khó vô cùng và xếp nó vào những chỗ nhiều gai nhất của lý thuyết số. Rồi Gauss chỉ cách tìm bằng cách thử, với số nguyên tố 73 làm ví dụ. Ông bắt đầu từ số 2, và số 2 về nhà sau chín bước.

*Nguồn: C. F. Gauss, "Disquisitiones Arithmeticae", 1801, các điều 56, 57, 73 và 74, bản dịch tiếng Anh trên Wikisource.*

**Khúc nhạc không có gì lặp lại.** Đàn dương cầm có 88 phím, mà 89 là số nguyên tố. Nhà toán học Scott Rickard bèn thả vũ công số 3 lên đàn: bắt đầu từ phím 1, nhân với 3 hết lần này đến lần khác, số lớn quá thì cứ bớt 89 cho đến khi vừa. Phím nào cũng được gõ đúng một lần. Lấy hai nốt bất kỳ, ta đếm được chúng cách nhau mấy nhịp và mấy phím, và không có hai nốt nào khác cách nhau đúng ngần ấy nhịp và ngần ấy phím. Vì thế trong khúc nhạc không có gì lặp lại. Ý tưởng này bắt nguồn từ John Costas, một kỹ sư ở thập niên 1960 cần một mẫu như vậy cho sonar, tức là máy định vị bằng sóng âm của tàu. Michael Linville là người chơi khúc nhạc lần đầu, và Rickard giới thiệu nó là bản nhạc khó nghe nhất thế giới.

*Nguồn: S. Rickard, bài nói chuyện TED về toán học đằng sau bản nhạc khó nghe nhất thế giới, 2012.*
