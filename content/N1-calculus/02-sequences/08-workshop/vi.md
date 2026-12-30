---
title: Tấm bưu thiếp chưa khô mực
form: 2
quote: "Bà chủ quán thân mến, tôi đã ngửi thấy mùi món hầm rồi. Nhưng tôi chưa tới nơi."
by: "Người Đi Bộ, trên tấm bưu thiếp thứ hai tuần này"
---

Bưu thiếp còn ướt thì chưa cất vào ngăn kéo được. Bà chủ quán bèn dựng tấm thiếp vào ấm trà, cấm mọi người thở gần đó, rồi đi tìm cái thước. Bà Palsev lấy những tấm cũ trong ngăn kéo ra, xếp thành một hàng. Trong lúc chờ mực khô, gian bếp để không, trong bếp có hai cái bình, nửa khay bánh mận và tấm thẻ đánh cược trên tường. Ai tay sạch thì cứ vào thử.

## Phòng thí nghiệm

### 1. Đánh cược với trang sách

Trong chương này bà chủ quán nói gần bao nhiêu, còn bà Palsev nói ngày. Bây giờ trang sách ngồi vào ghế của bà chủ quán, còn bạn là Người Đi Bộ. Có ba hàng đèn, và với mỗi hàng, người ta bảo rằng hàng ấy đi về một mốc nào đó, tính bằng mét. Trang sách nêu một độ gần. Bạn nêu một ngày, và từ ngày ấy trở đi, đèn **nào** cũng phải ở gần mốc hơn thế.

::: {.play #kitchen-bet}
![](figs/01-vi.svg)

**Từ ngày nào trở đi thì bạn thắng?** Hãy chọn một hàng đèn và một độ gần, đặt ngày của bạn, rồi đánh cược. Mỗi lần thua là thêm một cái đĩa phải rửa.

Nếu chỉ có hai người và cây bút chì thì chơi thế này. Một người viết ra một dãy và một độ gần. Người kia viết ra một ngày. Rồi cả hai cùng tính các đèn kể từ ngày ấy, và tìm xem có đèn nào ở quá xa không. Ai đúng thì được ngồi, người còn lại rửa đĩa. Sau ba ván thì đổi ghế.
:::

Dưới đây là những ngày sớm nhất thắng được. Hãy đoán xong rồi mới đọc.

| Dãy | Người ta bảo dãy đi về | Gần hơn 10 m | Gần hơn 1 m | Gần hơn 0,1 m |
|---|---:|---:|---:|---:|
| $20+\frac{20}n$ | 20 | ngày 3 | ngày 21 | ngày 201 |
| $14+\frac{12\cdot(-1)^n}n$ | 14 | ngày 2 | ngày 13 | ngày 121 |
| $12,28,12,28,\ldots$ | 20 | ngày 1 | không có | không có |

Ngày 20, đèn của dãy thứ nhất ở mét 21, tức là cách mốc đúng 1 mét. Đúng 1 thì chưa phải là gần hơn 1, nên ai chọn ngày 20 phải rửa một cái đĩa. Chọn ngày muộn hơn ngày trong bảng thì lúc nào cũng thắng.

Hàng thứ ba là cái bẫy. Với 10 mét bạn thắng ngay, vì cả 12 lẫn 28 đều cách 20 có 8 mét. Với 1 mét thì ngày nào cũng thua, kể cả ngày một triệu. Muốn có giới hạn, phải trả lời được **mọi** độ gần. Chỉ cần một độ gần không có câu trả lời là đủ để nói không.

Làm sao trang sách biết chắc về mọi ngày, khi không thể thử hết? Trang sách không thử. Ở dãy thứ nhất, khoảng cách là $\frac{20}n$, và số này chỉ có nhỏ đi. Ở dãy thứ hai, khoảng cách là $\frac{12}n$. Vì thế sau một ngày tốt thì ngày nào cũng tốt.

### 2. Hai cái bình, một kết cục

Bạn cần hai cái bình có vạch chia, một cái cốc và nước. Đổ 360 mililít vào bình thứ nhất, còn bình thứ hai để rỗng. Rồi làm với cả hai bình cùng một việc, hết lượt này đến lượt khác: **đổ đi một nửa, rồi thêm 100 mililít.** Sau năm lượt, bình thứ nhất còn bao nhiêu? Còn bình thứ hai, cái bình lúc đầu rỗng không?

| Lượt | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Bình thứ nhất, ml | 360 | 280 | 240 | 220 | 210 | 205 |
| Bình thứ hai, ml, làm tròn | 0 | 100 | 150 | 175 | 188 | 194 |

![Hình 1. Bên trái, cả hai bình đều đi về 200, lúc đầu có bao nhiêu nước cũng vậy. Bên phải là quy tắc kia: lệch 200 một chút thì về sau lệch rất nhiều.](figs/02-vi.svg)

Không cần nước cũng tìm ra số 200. Gọi $a_n$ là lượng nước sau lượt $n$, khi đó $a_{n+1}=\frac12a_n+100$. Giả sử lượng nước đi về một số $L$ nào đó. Thế thì lượng nước ở lượt kế tiếp cũng đi về $L$, vì đó vẫn là dãy ấy, chỉ bỏ số hạng đầu. Theo quy tắc cho tổng và cho tích, vế phải đi về $\frac12L+100$. Vậy $L=\frac12L+100$, và ta được $L=200$.

Nhưng hãy để ý hai chữ "giả sử". Phép tính chỉ cho biết dãy đi về đâu **nếu** dãy có đi về một chỗ. Ta thử quy tắc khác: *tăng gấp đôi, rồi múc ra 200 mililít.* Lần này $L=2L-200$, và vẫn được $L=200$. Thế mà bình có 210 thì lượt sau có 220, rồi 240, 280, 360, và chẳng mấy chốc ướt cả bàn. Bình có 190 thì còn 180, 160, 120, 40, rồi không đủ nước để múc ra nữa. Chỉ bình có đúng 200 mới đứng yên.

Vậy quy tắc thứ nhất phải có lý do riêng, và quả là có. Mỗi lượt, khoảng cách đến 200 giảm còn một nửa: 160, 80, 40, 20, 10, 5. Đó lại là cái bánh của bà chủ quán, và khoảng cách ấy dần tới 0. Với quy tắc thứ hai thì mỗi lượt khoảng cách tăng gấp đôi.

### 3. Cái bánh vuông

Lấy giấy kẻ ô, cắt một cái bánh 10 nhân 11 ô. Bạn muốn có một cái bánh hình vuông to bằng thế. Hãy cắt ra một dải rộng một ô, dài 10 ô, rồi cắt dọc dải ấy làm đôi. Đặt một nửa vào bên phải phần còn lại, nửa kia đặt lên phía trên. Bạn được một hình gần như là hình vuông cạnh $10\frac12$. Chỉ thiếu một góc, rộng nửa ô và cao nửa ô.

![Hình 2. Cái bánh n nhân n + 1 biến thành hình vuông cạnh n + ½, nhưng thiếu một góc có diện tích ¼.](figs/03-vi.svg)

Vậy hình vuông thật sự có diện tích $10\cdot11$ thì cạnh phải ngắn hơn $10\frac12$ một chút. Với $n$ nào cũng cắt được như thế. Cạnh hình vuông là $\sqrt{n(n+1)}=\sqrt{n^2+n}$, kém $n+\frac12$ một chút. Ta đoán rằng

$$\sqrt{n^2+n}-n\to\frac12.$$

Đây chính là hai cái diều: cả hai phần đều tiến ra vô cực, nên phải nhìn kỹ hiệu của chúng. Nếu có máy tính, bạn hãy nhìn bằng máy trước. Một chương trình tính với 16 chữ số như thường lệ cho kết quả sau:

| $n$ | 10 | 100 | $10^8$ | $10^{16}$ | $10^{17}$ |
|---|---:|---:|---:|---:|---:|
| Máy trả lời | 0,4881 | 0,4988 | 0,5 | 2 | 0 |

Số nào sai? Hai số cuối. Với $n=10^{16}$, căn bậc hai và $n$ có cùng 17 chữ số trước dấu phẩy, còn phần một nửa mà ta muốn thấy thì nằm sau đó. Máy không giữ nổi ngần ấy chữ số. Với số lớn cỡ này, cứ hai số nguyên máy chỉ biết một, nên trước khi trừ, máy đã làm tròn phần một nửa ấy thành 0 hoặc thành 2. Một cái bảng có thể gợi ý giới hạn, mà cũng có thể làm hỏng giới hạn. Bảng không bao giờ chứng minh được giới hạn.

Cái bánh thì chứng minh được. Gọi cạnh hình vuông là $s$. Góc còn thiếu cho ta $\left(n+\frac12\right)^2-s^2=\frac14$. Vế trái bằng hiệu $n+\frac12-s$ nhân với tổng $n+\frac12+s$, mà tổng này lớn hơn $2n$. Vậy hiệu nhỏ hơn $\frac1{8n}$, và ta có

$$\frac12-\frac1{8n}<\sqrt{n^2+n}-n<\frac12.$$

Hai láng giềng đều dần tới $\frac12$, phần còn lại định lý kẹp lo.

## Câu đố

Mấy câu đầu chỉ mất một phút. Mấy câu cuối thì hết một ấm trà.

1. Tìm giới hạn của $\frac{3n^2-n}{2n^2+5}$ và của $\frac{n+1}{n^2+1}$.
2. Dãy $\frac{2n+3}n$ dần tới 2. Sớm nhất là từ ngày nào trở đi dãy luôn ở gần 2 hơn 0,01?
3. Oliver bảo dãy $\frac1n$ dần tới 0,1, vì $\frac1{10}$ đúng bằng 0,1. Hãy nêu một độ gần mà cậu không tìm được ngày nào.
4. Đèn nhảy qua nhảy lại: $12,28,12,28,\ldots$. Alice viết ra trung bình của $n$ vị trí đầu tiên. Dãy các số trung bình ấy có giới hạn không?
5. Tìm giới hạn của $\sqrt[n]{2^n+3^n}$. Trong hai lũy thừa, cái nào quyết định?
6. Tìm hai dãy cùng tiến ra vô cực mà thương dần tới 0. Rồi tìm hai dãy có thương dần tới 5, và hai dãy có thương tiến ra vô cực.
7. Xét dãy $\frac{10^n}{n!}$, trong đó $n!$ nghĩa là $1\cdot2\cdot3\cdots n$. Mấy số hạng đầu là 10, 50, khoảng 167. Dãy có tiến ra vô cực không? Số hạng lớn nhất là bao nhiêu?
8. Cho $a_n\to L$. Hãy chứng tỏ các số trung bình $\frac{a_1+a_2+\cdots+a_n}n$ cũng dần tới $L$.
9. Cho $a_1=1$ và $a_{n+1}=1+\frac1{a_n}$. Hãy tính sáu số hạng đầu. Nếu dãy có đi về một chỗ thì chỗ ấy là đâu? Hãy chứng tỏ dãy đi về đó thật.

::: {.answers}
**Lời giải.**

1. Chia cả tử và mẫu cho $n^2$. Dãy thứ nhất là $\frac{3-1/n}{2+5/n^2}\to\frac32$. Dãy thứ hai là $\frac{1/n+1/n^2}{1+1/n^2}\to0$.
2. Khoảng cách là $\frac3n$. Khoảng cách ấy nhỏ hơn 0,01 khi $n>300$, vậy ngày sớm nhất là 301.
3. Chẳng hạn 0,05. Từ ngày 20 trở đi $\frac1n$ không quá 0,05, nên cách 0,1 ít nhất 0,05. Trúng một lần ở ngày 10 cũng không giúp được gì.
4. Có, giới hạn là 20. Nếu $n$ chẵn thì trung bình đúng bằng 20. Nếu $n$ lẻ thì thừa ra một số 12, và trung bình là $20-\frac8n$. Vậy các số trung bình có thể đi về một chỗ, dù bản thân dãy thì không.
5. Giới hạn là 3. Vì $3^n<2^n+3^n<2\cdot3^n$, căn nằm giữa 3 và $3\sqrt[n]2$, mà $\sqrt[n]2\to1$. Lũy thừa lớn hơn quyết định.
6. Chẳng hạn $n$ và $n^2$, rồi $5n$ và $n$, rồi $n^2$ và $n$. Vậy $\frac\infty\infty$ cũng là một câu hỏi, giống như $\infty-\infty$.
7. Dãy dần tới 0. Từ một số hạng sang số hạng kế tiếp, ta nhân với $\frac{10}{n+1}$. Thừa số này lớn hơn 1 khi $n\le8$ và đúng bằng 1 khi $n=9$, nên số hạng 9 và số hạng 10 là lớn nhất, khoảng 2756. Từ $n=19$ trở đi thừa số không quá $\frac12$, nên phần còn lại đi như cái bánh.
8. Cho $\varepsilon>0$. Từ một ngày $K$ nào đó trở đi, $\lvert a_k-L\rvert<\frac\varepsilon2$. Các khoảng cách trước ngày $K$ có tổng $S$ cố định. Vậy trung bình cách $L$ chưa tới $\frac Sn+\frac\varepsilon2$, và khi $n>\frac{2S}\varepsilon$ thì số này nhỏ hơn $\varepsilon$.
9. Các số hạng là $1,2,\frac32,\frac53,\frac85,\frac{13}8$. Nếu có giới hạn $L$ thì $L$ không nhỏ hơn 1, và $L=1+\frac1L$ cho $L=\frac{1+\sqrt5}2$, khoảng 1,618. Về khoảng cách, $\lvert a_{n+1}-L\rvert=\left\lvert\frac1{a_n}-\frac1L\right\rvert=\frac{\lvert a_n-L\rvert}{a_nL}$. Mọi số hạng đều ít nhất bằng 1, nên mỗi bước khoảng cách được chia cho ít nhất 1,6. Vậy khoảng cách dần tới 0. Số này gọi là **tỉ số vàng**.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Dãy số là gì? | Một quy tắc cho một số với mỗi $n=1,2,3,\ldots$ | Mấy số hạng đầu không cho biết dãy đi về đâu |
| Khi nào thì $a_n\to L$? | Với mỗi $\varepsilon>0$ có một $N$ sao cho $\lvert a_n-L\rvert<\varepsilon$ với mọi $n\ge N$ | Độ gần nói trước, ngày nói sau |
| Có giới hạn thì được thêm gì? | Giới hạn là duy nhất, và dãy bị chặn | Chỉ bị chặn thôi thì chưa đủ |
| Tính giới hạn thế nào? | Tổng, hiệu, tích, thương: tính từng phần | Chỉ khi mỗi phần đều có giới hạn, và mẫu số không dần tới 0 |
| Nếu từng phần không có giới hạn? | Kẹp giữa hai láng giềng có cùng giới hạn | Qua giới hạn, dấu $<$ có thể thành dấu $=$ |
| Cần những láng giềng nào? | $\frac1{n^k}\to0$, $r^n\to0$ với $\lvert r\rvert<1$, $\sqrt[n]n\to1$, $\frac{n^k}{r^n}\to0$ với $r>1$ | Dãy cuối có thể tăng rất lâu rồi mới giảm |
| $a_n\to\infty$ nghĩa là gì? | Từ một ngày nào đó trở đi luôn ở trên mỗi độ cao đã nêu | $\infty-\infty$, $0\cdot\infty$ và $\frac\infty\infty$ là những câu hỏi |

::: {.verse}
**Còn một bước nữa**

| Thiếp rằng: "Sắp tới nơi rồi,
| Phiền bà hâm lại cho tôi món hầm."
| Lau bàn, bày bát, xếp mâm,
| Ghế kê ngay ngắn, nồi hâm chờ người.
|
| Dặm dài cứ ngắn dần thôi,
| Từ dăm cây số còn mười đốt tay.
| Nồi hầm cạn nước mỗi ngày,
| Thêm rau, thêm nước, thịt này thành canh.
:::

## Cánh cửa tiếp theo

Mực đã khô. Bà chủ quán đã tìm được cái thước, còn Alice thì đã đếm xong bưu thiếp. Có 22 tấm, mỗi thứ hai một tấm, tấm nào cũng gửi từ chỗ chỉ còn cách quán một nửa so với tấm trước.

| Bưu thiếp | 1 | 8 | 15 | 22 |
|---|---|---|---|---|
| Gửi từ chỗ cách | 64 km | 500 m | khoảng 4 m | khoảng 3 cm |

Kể từ tấm đầu, khoảng cách đã giảm một nửa 21 lần. Mà khoảng cách thì tính đến cửa quán. Vậy Người Đi Bộ đã gửi tấm thiếp này từ chỗ cách cánh cửa ba xentimét, ở phía bên kia cửa, và đã dán lên đó một con tem đúng giá.

Oliver chạy ra mở tung cửa. Không có ai. Sương phủ trên sông, và trên bậc cửa có một tấm thiếp nữa. Mực trên tấm này cũng còn ướt.

![Hình 3. Cửa quán sáng thứ hai. Các khoảng cách cuối cùng vẽ theo cùng một tỉ lệ, và khoảng cách sau cùng chỉ rộng hơn nét bút một chút.](figs/04-vi.svg)

*Tôi lại lên đường rồi,* tấm thiếp viết. *Ngày nào tôi cũng ngược sông xa hơn ngày hôm trước, và tôi sẽ không đi quá cây cầu lớn. Tôi quên chưa viết là mình đi đâu.*

Bà chủ quán định cất tấm thiếp vào ngăn kéo cùng những tấm kia, nhưng Alice giữ lại. Với 22 tấm đầu thì còn đánh cược được. Có một mốc là cánh cửa, nên hỏi được gần bao nhiêu. Trò cược nào trong chương này cũng bắt đầu như thế. Trước hết phải có người nêu ra cái mốc, 20 hoặc 14 hoặc 0, sau đó mới đến độ gần và ngày. Ngay cả phép tính với hai cái bình cũng chỉ cho biết nước đi về đâu nếu có đi về một chỗ.

Trên tấm thiếp này không có mốc nào. Chỉ có một người ngày nào cũng đi tới, và một cây cầu mà người ấy sẽ không vượt qua. Nghe thì có vẻ người ấy phải dừng lại ở đâu đó trước cầu. Nhưng ở đâu? Và có thể biết chắc một thứ sẽ đến nơi, khi không biết nơi ấy là đâu không?
