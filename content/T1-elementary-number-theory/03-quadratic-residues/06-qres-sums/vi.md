---
title: Phải vác giường đi bao xa?
form: 2
quote: "Tôi nằm nghe sự im lặng suốt một tiếng đồng hồ. Nó chẳng to thêm chút nào."
by: "Oliver, sau đêm đầu tiên ngủ trong hang"
---

Ban đêm trong hang có gió lùa, và cổng nào mở thì cổng ấy huýt sáo. Cổng đóng thì không kêu. Bác Gunnakarr chăn dê vốn khó ngủ, nên buổi tối sau chuyện mấy cái bát, bác vác cái giường lên lưng đi tìm một cánh cổng im lặng.

Ở gian nào bác cũng bắt đầu từ cổng 1, vì cửa vào nằm ở đó. Cổng 1 huýt sáo, gian nào cũng thế cả. Ở gian 23, cổng 2 cũng huýt, rồi cổng 3, rồi cổng 4. Đến cổng 5 thì im, và bác đặt giường xuống. Ở gian 71, bác phải vác đến tận cổng 7. Cái giường mỗi lúc một nặng thêm sau mỗi cổng, dù chẳng nhà vật lý nào chịu công nhận điều đó. Liệu có gian nào mà bác phải vác đến cổng cuối cùng không?

![Hình 1. Gian 23. Bốn cổng mở huýt sáo, cổng im lặng đầu tiên là cổng 5.](figs/01-vi.svg)

::: {.verse}
**Cái giường trên lưng**

| Vác giường tìm chỗ ngủ ngon,
|     Cổng đầu đã huýt, véo von rộn ràng.
| Cổng hai réo, cổng ba vang,
|     Cổng tư thổi sáo mơ màng bên tai.
|
| Giường ơi, ta vác mày hoài,
|     Cầu xin một cổng đứng ngoài cuộc vui.
| Cổng năm im bặt, bác cười:
|     Đặt giường, kéo chiếu, ngủ vùi tới trưa.
:::

## Hàng cổng trông như đồng xu

Oliver cho rằng đây là chuyện may rủi. Trong gian của một số nguyên tố, một nửa số cổng mở, và nhìn vào hàng cổng chẳng ai thấy quy luật gì. Vậy mỗi cổng giống như một lần tung đồng xu, và chiếc giường chỉ phải đi xa khi đồng xu ra cùng một mặt nhiều lần liền.

Cậu lấy gian 101 và ghi lại cả hàng 100 cánh cổng. Bên dưới, cậu ghi 100 lần tung một đồng xu do máy tính tung hộ.

![Hình 2. Hàng trên là các cổng từ 1 đến 100 của gian 101, màu xanh là cổng mở. Hàng dưới là 100 lần tung đồng xu, màu xanh là mặt ngửa.](figs/02-vi.svg)

| | Cổng của gian 101 | Đồng xu |
|---|---|---|
| Số cổng mở, hoặc số lần ngửa | 50 | 54 |
| Đoạn xanh dài nhất | 7 (cổng 19 đến 25, và lần nữa ở cổng 76 đến 82) | 5 |
| Số cặp liền nhau cùng xanh | 24 | 27 |

Nếu không ai nói cho bạn biết hàng nào là hàng nào, bạn có nhận ra không? Khó lắm. Nhưng đồng xu thì quên, còn các cánh cổng thì nhớ. Trong gian 101, cổng 4 và cổng 5 mở, nên cổng 20 buộc phải mở, vì mở nhân mở là mở. Đồng xu tung đến lần thứ 20 thì cần gì nhớ lần thứ 4 với lần thứ 5.

Còn một chuyện lạ nữa. Nếu bạn tung lại đồng xu, các số trong bảng sẽ khác đi. Còn ở gian 101, con số $24$ tính ra được trước khi ta nhìn vào bất cứ cánh cổng nào. Ta hãy tìm hiểu vì sao làm được như thế. Cái giường phải chờ một lát, mà bác Gunnakarr thì đang nằm trên đó rồi.

## Hai người cùng gọi

Cho hai con dê gọi cùng một lúc. Gian hang bình phương cả hai số rồi cộng lại. Trong gian 7, dê $2$ và dê $5$ cho $4+25=29$, chia cho $7$ dư $1$. Thế là cổng 1 mở. Có bao nhiêu cặp $(x,y)$ như vậy mở được cổng 1? Ta đếm mọi cặp số từ $0$ đến $p-1$. Số $0$ cũng được gọi, dù không con dê nào đeo số ấy. Một số được gọi hai lần. Còn $(2,5)$ và $(5,2)$ thì tính là hai cặp.

$$x^2+y^2\equiv1\pmod p$$

Trên giấy với hai trục $x$ và $y$, đó là phương trình của một đường tròn. Ở đây ta cũng gọi như vậy, dù hình dạng khác hẳn. Trong gian 7 có $8$ cặp: $(0,1)$, $(0,6)$, $(1,0)$, $(6,0)$, $(2,2)$, $(2,5)$, $(5,2)$ và $(5,5)$. Trong gian 13 có $12$ cặp.

![Hình 3. Mọi cặp người gọi trong gian 13. Mười hai chấm là những cặp mở được cổng 1. Trong hang, đường tròn trông như thế này.](figs/03-vi.svg)

Có thể bạn nghĩ những con số ấy là ngẫu nhiên, chỗ nhiều chỗ ít. Nhưng chúng luôn bằng $p-1$ hoặc $p+1$. Lý do bắt đầu từ một phép trừ. Những cặp nào có hai tiếng vọng hơn kém nhau $1$, tức là $y^2-x^2\equiv1$? Vế trái là một tích:

$$(y-x)(y+x)\equiv1.$$

Gọi hai thừa số là $u=y-x$ và $v=y+x$. Trong gian 7, mỗi số $u$ từ $1$ đến $6$ có đúng một bạn $v$ sao cho $uv\equiv1$: đó là $1\cdot1$, $2\cdot4$, $3\cdot5$, $4\cdot2$, $5\cdot3$ và $6\cdot6$. Số $0$ không có bạn nào. Từ $u$ và $v$ ta tìm lại được $x$ và $y$. Tổng của chúng là $2y$, hiệu $v-u$ là $2x$, mà trong một gian cỡ lẻ thì ta chia được cho $2$: số lẻ cộng thêm $p$ thành số chẵn. Vậy có đúng $6$ cặp, và trong gian $p$ có đúng $p-1$ cặp. Với hiệu $a$ bất kỳ khác $0$ thì cũng như thế.

## Tính tổng mà không cần nhìn

Bây giờ ta đếm lại đúng những cặp ấy theo cách khác, lần lượt từng $x$. Với mỗi $x$ cho trước, ta cần $y^2\equiv x^2+1$. Nếu cổng $x^2+1$ mở thì có hai $y$. Nếu cổng đóng thì không có $y$ nào. Nếu số ấy là $0$ thì có một $y$. Trong câu chuyện thứ hai, ký hiệu Legendre bằng $1$ với cổng mở, bằng $-1$ với cổng đóng và bằng $0$ với số $0$. Ở đây ta gọi tắt là **ký hiệu** của cổng. Khi đó số các $y$ luôn bằng ký hiệu cộng thêm một.

| $x$ trong gian 7 | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $x^2+1$ | 1 | 2 | 5 | 3 | 3 | 5 | 2 |
| Ký hiệu của cổng ấy | 1 | 1 | −1 | −1 | −1 | −1 | 1 |
| Số các $y$ | 2 | 2 | 0 | 0 | 0 | 0 | 2 |

Hàng cuối có tổng $6$, đúng như ta đã biết. Hàng ấy chính là hàng ký hiệu, cộng thêm $1$ ở cả $7$ chỗ. Vậy tổng các ký hiệu là $6-7=-1$. Trong gian nào cũng làm được như vậy: $p-1$ cặp, $p$ chỗ, và **tổng các ký hiệu luôn bằng $-1$**. Với các ký hiệu của $x^2+a$, trong đó $a$ là một số khác bất kỳ khác $0$, thì cũng vậy, vì hiệu $a$ cũng cho $p-1$ cặp. Đồng xu mà lần nào cũng thế thì người ta đã đem trả ngân hàng.

Còn đường tròn? Ở đó $y^2\equiv1-x^2$. Ta bắt đầu với $x^2-1$. Đó là $x^2+a$ với $a=-1$, nên các ký hiệu có tổng $-1$. Mà $1-x^2$ là $x^2-1$ nhân với $-1$. Nếu cổng cuối, cổng $-1$, mở thì thừa số này không làm ký hiệu nào thay đổi. Tổng vẫn là $-1$, và ta được $p-1$ cặp. Nếu cổng cuối đóng thì mỗi số $1$ thành $-1$, mỗi số $-1$ thành $1$. Khi ấy tổng là $1$, và ta được $p+1$ cặp. Theo câu chuyện thứ ba, cổng $-1$ mở trong gian 13 và đóng trong gian 7. Vì thế ở gian 13 có $12$ cặp, ở gian 7 có $8$ cặp.

Thay cổng 1 bằng cổng khác, ta vẫn đếm được y như vậy. Số cặp không bao giờ bằng $0$, nên mọi cánh cổng, kể cả cổng đóng, đều mở nếu hai người cùng gọi.

## Số 24 từ đâu ra

Bây giờ đến các cổng liền nhau trong gian 101. Cho $a$ đi từ $1$ đến $99$ và xét hai cổng $a$ và $a+1$. Lấy ký hiệu của mỗi cổng cộng thêm $1$, rồi nhân hai kết quả với nhau. Nếu cả hai cổng mở, ta được $2\cdot2=4$. Nếu có một cổng đóng, ta được $0$. Vậy tổng của mọi tích ấy bằng $4$ lần số cặp liền nhau cùng mở.

Nhưng tổng ấy còn tính được mà không cần nhìn. Nhân ra thì mỗi tích tách thành bốn phần: số $1$, ký hiệu của $a$, ký hiệu của $a+1$, và tích của hai ký hiệu, tức là ký hiệu của $a(a+1)$. Ta cộng riêng từng loại.

| Phần | Tổng ở 99 chỗ | Vì sao |
|---|---|---|
| 1 | 99 | có 99 chỗ |
| ký hiệu của $a$ | −1 | cả 100 ký hiệu có tổng 0, mà cổng 100, một cổng mở, bị bỏ ra |
| ký hiệu của $a+1$ | −1 | cũng vậy, lần này cổng 1, một cổng mở, bị bỏ ra |
| ký hiệu của $a(a+1)$ | −1 | tổng các ký hiệu ở phần trên |

Dòng cuối cần xem kỹ hơn một chút. Ta có $4a(a+1)=(2a+1)^2-1$, và thừa số $4$ không làm ký hiệu thay đổi, vì cổng 4 mở. Khi $a$ đi khắp gian thì $2a+1$ cũng đi khắp gian. Vậy đây lại là các ký hiệu của $x^2-1$, có tổng $-1$. Hàng của ta thiếu hai chỗ $a=0$ và $a=100$, nhưng ở đó tích $a(a+1)$ là $0$ và có ký hiệu $0$.

Tất cả là $99-1-1-1=96$, và $96:4=24$. Chẳng ai phải đi đến cổng nào. Oliver tung đồng xu thêm 100 lần nữa, và lần này được $39$.

## Cổng im không ở xa

Trở lại với cái giường. Có hai điều về **cổng im lặng đầu tiên** đúng với gian của mọi số nguyên tố lẻ.

Điều thứ nhất nói về số của cổng: đó là một **số nguyên tố**. Liệu có thể là cổng 6 không? Khi ấy cổng 2 và cổng 3 còn huýt sáo, cả hai đều mở, nên $2\cdot3$ cũng mở. Tích của những cổng mở nhỏ hơn thì không thể im lặng.

Điều thứ hai: cổng ấy **không ở xa**. Lấy gian 23 với cổng 5, rồi đi quanh gian bằng những bước nhảy dài $5$: $5$, $10$, $15$, $20$, $25$. Bước thứ năm vượt qua cuối gian, và $25$ chia cho $23$ dư $2$.

![Hình 4. Những bước nhảy dài 5 trong gian 23. Bước thứ năm vượt qua cuối gian và rơi vào cổng 2, nằm trước cổng 5 nên là cổng mở.](figs/04-vi.svg)

Bước nhảy đầu tiên vượt qua cuối gian chỉ vượt quá một đoạn ngắn hơn $5$. Vì thế ta luôn rơi vào chỗ trước cổng 5, nơi mọi cổng đều huýt sáo. Ta cũng không thể rơi đúng vào điểm cuối, vì $23$ là số nguyên tố. Vậy ta rơi vào một cổng mở.

Ta đã nhảy bao nhiêu bước? Ở đây là năm, nhưng ta hãy lập luận như chưa đếm, và gọi số bước là $m$. Sau $m$ bước ta đã đi một quãng $5m$, nên chỗ ta rơi vào là cổng $5m$, và cổng ấy mở. Nếu cổng $m$ cũng mở thì $5m$ là đóng nhân mở, tức là đóng. Vậy cổng $m$ phải đóng. Nhưng mọi cổng trước cổng 5 đều mở. Do đó $m$ ít nhất là $5$: bước đầu tiên vượt qua cuối gian không bao giờ là bước thứ tư hay sớm hơn.

Lập luận này chẳng dùng gì riêng của số 5 và số 23. Ta làm y như vậy với cổng im lặng đầu tiên $n$ trong gian $p$. Muốn vượt qua cuối gian phải nhảy ít nhất $n$ bước, mỗi bước dài $n$. Vậy $n-1$ bước thì chưa vượt, tức là $(n-1)\cdot n<p$. Suy ra $n-1$ nhỏ hơn căn bậc hai của $p$:

$$n<\sqrt p+1.$$

Một số như thế, mà chiếc giường không bao giờ phải đi quá, gọi là **chặn trên**. Trong gian 1009, chiếc giường dừng muộn nhất là ở cổng 31. Bác không phải vác đến cổng cuối cùng, trừ ở gian 3, nơi cổng cuối cùng là cổng 2.

![Hình 5. Cổng im lặng đầu tiên trong mọi gian cỡ nguyên tố lẻ nhỏ hơn 500. Đường cong là chặn trên. Mọi chấm đều nằm dưới đường ấy, phần lớn nằm rất thấp.](figs/05-vi.svg)

## Điều chưa ai biết

Hình vẽ cho thấy chặn trên này quá cẩn thận. Với các gian nhỏ hơn $1000$, cổng im lặng đầu tiên không bao giờ xa hơn cổng 13, và chuyện ấy chỉ xảy ra một lần, ở gian 479. Trong hơn một nửa số gian đó, chiếc giường dừng ở cổng 2. Nhưng nếu gặp đúng gian, chiếc giường phải đi xa mãi. Bảng này ghi gian đầu tiên mà chiếc giường phải đến từng cổng:

| Cổng | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|
| Gian | 23 | 71 | 311 | 479 | 1559 | 5711 | $10\,559$ | $18\,191$ | $31\,391$ |

Chẳng có quãng nào là xa nhất. Bạn chọn khoảng cách nào thì cũng có một gian mà chiếc giường phải đi xa hơn thế. Lúc này ta tạm tin điều ấy, vì chứng minh cần đến chương sau và thêm một sự thật nữa về số nguyên tố.

Vậy chặn trên đúng là bao nhiêu? Năm 1957, David Burgess chứng minh rằng với $p$ lớn, cổng im lặng đầu tiên nằm trước một lũy thừa của $p$ có số mũ chỉ nhỉnh hơn $0{,}152$ một chút. Căn bậc hai là lũy thừa có số mũ $0{,}5$. Số mũ cho ta biết điều gì? Nó cho biết còn lại bao nhiêu phần số chữ số. Nếu $p$ dài $100$ chữ số thì căn bậc hai dài $50$ chữ số, còn lũy thừa với số mũ $0{,}152$ chỉ dài $16$ chữ số. Tính đến tháng 12 năm 2026, chưa ai có số mũ tốt hơn với một chứng minh đã được phản biện. Các nhà toán học tin rằng con số thật nhỏ hơn nhiều. Nếu một giả thuyết nổi tiếng chưa được chứng minh là đúng, giả thuyết Riemann tổng quát, thì cổng ấy nằm dưới $2(\ln p)^2$, trong đó $\ln$ là logarit tự nhiên, bằng khoảng $2{,}3$ lần số chữ số. Với một số nguyên tố dài 100 chữ số, con số này vào khoảng $106\,000$. Máy tính coi thế là ít, và đó là tin vui cho đường về từ tiếng vọng, vì muốn bắt đầu thì phải có một cánh cổng đóng.

Ở gian 479, bác Gunnakarr vác giường đến cổng 13. Con dê già nhất, con đeo chuông số 13, đã nằm sẵn ở đấy. Bà dê già đi thẳng một mạch đến nơi, chẳng cần giường mà cũng chẳng cần định lý.

## Con đường đã đi

![Hình 6. Các bước của câu chuyện.](figs/06-vi.svg)

::: {.verse}
**Đồng xu thì quên**

| Đồng xu tung là quên,
| Hàng cổng thì nhớ hết:
| Ba mở, năm mở, nên
| Mười lăm mở, khỏi xét.
|
| Cổng im đầu tiên ấy
| Luôn là số nguyên tố,
| Nhảy vài bước là thấy,
| Xa đâu mà phải cố.
|
| Xa nhất là bao xa
| Chưa có ai biết rõ.
| Trước khi vác khỏi nhà
| Nhớ chọn giường thật nhỏ.
:::

Giờ thì các cánh cổng trong hang đã được đếm và thử hết, đến cả sự im lặng cũng có chặn trên. Trước khi ra về, ta còn một buổi thực hành với dải giấy, mấy hạt đậu và một gian hang do chính bạn chọn cỡ.

## Bí mật toán học

> **Tổng các ký hiệu Legendre.** Cho $p$ là số nguyên tố lẻ, $a$ không chia hết cho $p$. Khi ấy
> $$\sum_{x=0}^{p-1}\left(\frac{x^2+a}{p}\right)=-1.$$
>
> **Đường tròn.** Nếu $a$ không chia hết cho $p$ thì $x^2+y^2\equiv a\pmod p$ có đúng $p-\left(\frac{-1}{p}\right)$ nghiệm. Vậy modulo $p$, mọi số đều là tổng của hai bình phương.
>
> **Hai số liền nhau.** Trong các số $1,\dots,p-1$ có đúng $\frac14\left(p-4-\left(\frac{-1}{p}\right)\right)$ cặp $a$, $a+1$ mà cả hai đều là thặng dư bậc hai.
>
> **Phi thặng dư nhỏ nhất.** Số dương nhỏ nhất $n$ là phi thặng dư bậc hai modulo một số nguyên tố lẻ $p$ là số nguyên tố, và $(n-1)n<p$. Vậy $n<\sqrt p+1$.

Dấu $\sum$ có nghĩa là: thay lần lượt $x=0$, $x=1$ cho đến $x=p-1$ rồi cộng tất cả lại. Ký hiệu Legendre $\left(\frac ap\right)$ bằng $1$, $-1$ hoặc $0$, và không phải là phân số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàng cổng giống đồng xu | 100 cổng nằm trên 100 lần tung | Nhận ra điều trông như ngẫu nhiên mà không phải |
| Hai người cùng gọi | Mười hai chấm trong gian 13 | Mở được cả cổng đóng |
| Tổng các ký hiệu | Đếm số cặp theo hai cách | Tìm ra số 24 mà không cần nhìn cổng nào |
| Cổng im lặng đầu tiên | Cái giường trên lưng | Tìm nhanh một cổng đóng |
| Nhảy qua cuối gian | 25 rơi vào 2 trong gian 23 | Chứng minh rằng im lặng ở gần |

## Thử nghĩ xem

1. Vì sao cổng 1 không bao giờ là cổng im lặng, dù ở gian nào?
2. Trong gian 11, có bao nhiêu cặp $(x,y)$ cùng gọi thì mở được cổng 3? Hãy đếm như trong truyện, kể cả số $0$ và hai số bằng nhau.
3. Nếu có người nói cổng im lặng đầu tiên trong gian của mình là cổng 15 thì sao?

::: {.answers}
**Lời giải.** 1. $1^2=1$, nên dê số 1 mở được cổng 1 trong mọi gian. 2. $11$ chia cho $4$ dư $3$, nên ở đó cổng cuối đóng, và số cặp là $11+1=12$. 3. Người ấy đã nhầm, hoặc cỡ gian không phải là số nguyên tố. Trong gian của một số nguyên tố, cổng 3 và cổng 5 khi ấy còn huýt sáo, nên $15=3\cdot5$ cũng huýt.
:::

## Ghi chú lịch sử

**Một câu hỏi từ Saint Petersburg.** Ivan Vinogradov tốt nghiệp đại học ở Saint Petersburg năm 1914. Công trình của ông về thặng dư và phi thặng dư bậc hai xuất sắc đến mức ông được khuyến khích học tiếp. Cánh cổng đóng đầu tiên còn theo ông mãi. Ông nêu giả thuyết rằng nó nằm dưới mọi lũy thừa của $p$, dù số mũ nhỏ đến đâu, miễn là $p$ đủ lớn. Hơn một trăm năm sau, nhà toán học Efthymios Sofos mô tả tình hình của câu hỏi ấy. Năm 2022, ông viết rằng nếu không dựa vào những giả thiết chưa chứng minh thì bài toán vẫn hoàn toàn để ngỏ, và kết quả tốt nhất vẫn là của Burgess. Vậy là mỗi tối vác giường đi mà không biết phải đi bao xa, bác Gunnakarr cũng có bạn đồng hành.

*Nguồn: Efthymios Sofos, "Statistics of small prime quadratic non-residues", arXiv 2212.14816, 2022; "Ivan Matveevich Vinogradov", MacTutor History of Mathematics.*
