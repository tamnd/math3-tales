---
title: Điểm danh theo số bước
form: 2
quote: "Cháu chỉ ăn có một miếng thôi, nhưng là loại miếng người ta gọi là một phần tư."
by: "Oliver khai với bà bếp, dù bà có hỏi tên nó đâu"
---

Bà bếp nướng một chiếc bánh cho mười hai vũ công, cắt thành mười hai miếng bằng nhau, thế mà vừa quay đi đã mất ba miếng. Oliver không chối. Cậu bảo mình chỉ ăn một thôi, trên lá cờ ghi rành rành như vậy.

Nói thế cũng có phần đúng. Trên mỗi miếng bánh, bà bếp cắm một lá cờ giấy cho biết ăn đến đó là được bao nhiêu phần của chiếc bánh: $\frac1{12}$, $\frac2{12}$, $\frac3{12}$, cứ thế cho đến $\frac{12}{12}$ là hết cả bánh. Sau đó giáo sư Abel đi ngang, trong tay có cây bút chì. Giáo sư hiền lắm, chỉ có tật hễ thấy phân số nào rút gọn được là phải rút gọn đến hết mức, thành phân số tối giản. Khi giáo sư đi khỏi, lá cờ thứ ba không còn ghi $\frac3{12}$ nữa mà ghi $\frac14$. Oliver ăn tới đấy thì dừng, vì cậu chỉ tính ăn một thôi.

![Hình 1. Chiếc bánh sau khi giáo sư Abel và Oliver ghé qua. Lá cờ nào cũng đã rút gọn, và ba miếng đầu tiên không còn.](figs/01-vi.svg)

Bà bếp rút cờ ra lau kem. Để khỏi lẫn, bà xếp chúng theo số ở dưới, tức là mẫu số. Một lá có số 1 ở dưới. Một lá có số 2. Hai lá có số 3, hai lá có số 4, hai lá có số 6, và bốn lá có số 12.

Xếp xong, bà tái mặt. Dãy số ấy đã nằm sẵn trên tấm bảng nhà bếp của bà từ trước.

## Một dãy số, hai lần gặp

Dãy trên tấm bảng thì ta đã biết. Trên mặt số mười ba phiến đá, cứ mỗi nhịp trống vũ công lại nhân số dưới chân với số trên lưng mình, và số bước cho đến khi về phiến số 1 là **cấp** của số ấy. Bà bếp đếm bát súp rồi ghi: một người cần một bước, một người cần hai, hai người cần ba, hai người cần bốn, hai người cần sáu, bốn người cần mười hai.

| Số $d$ | Những lá cờ có $d$ ở dưới | Bao nhiêu lá | Vũ công cần $d$ bước |
|---:|---|---:|---|
| 1 | $\frac11$ | 1 | 1 |
| 2 | $\frac12$ | 1 | 12 |
| 3 | $\frac13,\ \frac23$ | 2 | 3 và 9 |
| 4 | $\frac14,\ \frac34$ | 2 | 5 và 8 |
| 6 | $\frac16,\ \frac56$ | 2 | 4 và 10 |
| 12 | $\frac1{12},\ \frac5{12},\ \frac7{12},\ \frac{11}{12}$ | 4 | 2, 6, 7 và 11 |

Bánh với nhảy múa thì liên quan gì đến nhau? Oliver đoán rằng ai đó đã kể cho các vũ công nghe về chiếc bánh. Nhưng dãy số bát súp đã nằm trên bảng từ tuần trước, khi bà bếp còn chưa nướng bánh.

Ta hãy hiểu riêng chiếc bánh đã. Vì sao các lá cờ lại chia nhóm ngay ngắn như vậy? Một phân số tối giản có số trên $j$ và số dưới $d$ không còn ước chung nào ngoài 1. Từ 1 đến $d$ có bao nhiêu số $j$ như thế? Con số này ta đã gặp: đó là $\varphi(d)$, đọc là "phi của $d$". Với $d=1$ thì chỉ có lá cờ $\frac11$, tức là cả chiếc bánh, nên $\varphi(1)=1$. Với $d=4$ thì có 1 và 3, nên $\varphi(4)=2$. Với $d=12$ thì có 1, 5, 7 và 11, nên $\varphi(12)=4$.

Số dưới của mỗi lá cờ là một ước của 12. Và không thiếu phân số nào thuộc loại ấy: $\frac34$ có mặt trên bánh vì $\frac34=\frac9{12}$, mà một phần tư, một phần sáu hay một phần ba thì cũng đổi ra phần mười hai được cả. Vậy các nhóm cờ có $\varphi(1)$, $\varphi(2)$, $\varphi(3)$, $\varphi(4)$, $\varphi(6)$ và $\varphi(12)$ lá, gộp lại đủ mười hai lá. Chiếc bánh cắt thành $n$ miếng cũng cho như vậy, với cùng lý do:

$$\sum_{d\mid n}\varphi(d)=n.$$

Ký hiệu to ở đầu bảo ta cộng $\varphi(d)$ với $d$ là từng ước của $n$. Với bánh mười miếng, các ước là 1, 2, 5 và 10, và tổng là $1+1+4+4=10$.

![Hình 2. Mười hai lá cờ xếp theo số ở dưới. Sáu chồng cờ cao 1, 1, 2, 2, 2 và 4.](figs/02-vi.svg)

::: {.verse}
**Có mỗi một phần tư**

| Oliver đứng khoanh tay
| Khai rằng: "Một miếng mỏng dày gì đâu.
| Cờ ghi số Một trên đầu,
| Cháu ăn có một, bà cau mày gì?"
|
| Bà nhìn đĩa bánh, cười khì:
| "Trống ba ngăn bánh, còn chi để bàn.
| Cờ thì ghi một rõ ràng,
| Bụng thì ba miếng, kêu oan nỗi gì?"
:::

## Chỉ có một vòng

Giờ đến lượt các vũ công. Có hai người cần bốn bước là số 5 và số 8. Vì sao lại là hai, mà không phải năm người, hay chẳng có ai?

Vũ công số 5 đi 1, 5, 12, 8 rồi về 1. Đó là các lũy thừa $5^0$, $5^1$, $5^2$ và $5^3$. Bây giờ lấy số trên một trong bốn phiến đá này khâu lên lưng một người, chẳng hạn số 8. Vì $8=5^3$, một bước của vũ công số 8 bằng ba bước của vũ công số 5. Sau bốn nhịp, anh đã đi $4\cdot3=12$ bước của số 5, tức là ba vòng trọn vẹn. Vậy anh ở nhà. Với số 12, tức là $5^2$, thì được $4\cdot2=8$ bước, hai vòng trọn vẹn. Cứ thế, cả bốn số đều là nghiệm của phương trình

$$x^4\equiv1\pmod{13}.$$

Đến đây ta nhờ một điều đã biết ở chương 1. Bậc của phương trình là số mũ lớn nhất trong đó, ở đây là 4. Khi số phiến đá là số nguyên tố, phương trình bậc $d$ có nhiều nhất $d$ nghiệm. Vì mỗi nghiệm $s$ tách được một thừa số $x-s$ ra khỏi phương trình, bậc $d$ chỉ đủ chỗ cho $d$ thừa số như thế, và trên mặt số nguyên tố, một tích chỉ bằng 0 khi có một thừa số bằng 0.

Ta đã có bốn nghiệm trong tay. Hết chỗ rồi. Ai ở nhà sau bốn nhịp thì phải nằm trên vòng của vũ công số 5, chứ không có vòng thứ hai nào giấu ở góc sân.

Vì thế, muốn tìm hết những người có cấp 4, ta chỉ cần xem một vòng.

| Vũ công | là vũ công số 5 đi | Đường đi | Cấp |
|---|---|---|---:|
| $5^1=5$ | mỗi nhịp 1 bước | 1, 5, 12, 8 | 4 |
| $5^2=12$ | mỗi nhịp 2 bước | 1, 12 | 2 |
| $5^3=8$ | mỗi nhịp 3 bước | 1, 8, 12, 5 | 4 |
| $5^4=1$ | mỗi nhịp 4 bước | 1 | 1 |

Mỗi nhịp hai bước thì cứ hai phiến lại bỏ sót một, và về nhà quá sớm, vì 2 và 4 có ước chung là 2. Theo quy tắc bước nhảy ở truyện trước, muốn ghé đủ bốn phiến thì mỗi nhịp phải đi 1 bước hoặc 3 bước. Mà 1 và 3 lại chính là số trên của hai lá cờ $\frac14$ và $\frac34$. Chiếc bánh lọt vào điệu nhảy bằng lối ấy: cả hai bên cùng hỏi, từ 1 đến 4 có những số nào không có ước chung với 4 ngoài 1.

![Hình 3. Vòng của vũ công số 5 khi mỗi nhịp đi một, hai hoặc ba bước. Đi hai bước một thì bỏ sót nửa vòng.](figs/03-vi.svg)

Số 4 ở đây chẳng có gì riêng. Hễ có một vũ công cấp $d$ thì vòng của người ấy có $d$ phiến đá, đó là toàn bộ nghiệm của $x^d\equiv1$, và những người có cấp $d$ ứng với các kiểu nhảy có số bước không có ước chung với $d$ ngoài 1. Như vậy là $\varphi(d)$ người. Có một người cấp $d$ thì có đúng $\varphi(d)$ người.

Nhưng phải có một người đã. Điều này ta chưa hề chứng minh. Biết đâu trên một mặt số nguyên tố nào đó, không ai cần bốn bước, hoặc không ai cần mười hai bước?

## Phòng treo áo

Bà Lennadom giải quyết chuyện này bằng áo khoác. Trong phòng treo áo, mỗi số bước có một giá treo riêng: giá "1 bước" có một móc, giá "2 bước" có một móc, giá "3 bước" có hai móc, và nói chung giá $d$ có $\varphi(d)$ móc. Vũ công nào treo áo lên giá ghi cấp của người ấy.

Tất cả có bao nhiêu móc? Chiếc bánh đã trả lời: mười hai. Có bao nhiêu áo? Cũng mười hai, mỗi phiến đá từ 1 đến 12 một chiếc. Áo nào cũng có giá của mình chứ? Có, vì cấp là ước của 12, mà mỗi ước của 12 đều có một giá. Có giá nào nhiều áo hơn móc không? Không, ta vừa thấy giá $d$ hoặc nhận $\varphi(d)$ chiếc áo, hoặc không nhận chiếc nào.

Bây giờ thử cho một giá bỏ trống, chẳng hạn giá "4 bước" với hai móc. Thế thì chỉ còn mười móc cho mười hai chiếc áo. Không móc nào chịu treo hai chiếc, nên hai vũ công phải đứng đó, áo vắt trên tay. Nhưng ai cũng có giá của mình kia mà. Vậy chuyện này không thể xảy ra, và không giá nào bỏ trống.

![Hình 4. Phía trên là phòng treo áo đã đầy. Phía dưới là điều sẽ xảy ra nếu giá "4 bước" bỏ trống: hai chiếc áo không có móc.](figs/04-vi.svg)

Để ý mà xem, bà Lennadom có xem điệu nhảy nào đâu. Bà đếm cùng con số mười hai theo hai cách, và nhờ thế biết rằng với mỗi độ dài đều có người cần đến, dù chưa nói được đó là ai.

Mặt số chưa ai xây thì cũng tính trước được như vậy. Lấy 31 phiến đá. Đó là số nguyên tố, và $30$ có tám ước.

| Số bước | 1 | 2 | 3 | 5 | 6 | 10 | 15 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Số vũ công | 1 | 1 | 2 | 4 | 2 | 4 | 8 | 8 |

Ba mươi người chưa ai đến, bà bếp đã dọn bàn được rồi. Trong số đó sẽ có tám người mãi nhịp 30 mới về nhà, sau khi đã ghé đủ các phiến từ 1 đến 30.

## Ba chiếc áo một cái móc

Ở sân nhỏ có một mặt số tám phiến đá. Các phần tử khả nghịch ở đó, tức là những số gỡ lại được, là 1, 3, 5 và 7. Có bốn vũ công, nên bà Lennadom đóng các giá cho những ước của 4: một móc cho một bước, một móc cho hai bước, hai móc cho bốn bước.

Rồi áo được mang tới. Vũ công số 1 cần một bước. Còn $3\cdot3=9$, $5\cdot5=25$ và $7\cdot7=49$ thì trên mặt số này đều là 1. Ba chiếc áo dồn lên một cái móc, hai móc kia chẳng có gì, và cái giá rơi khỏi tường.

![Hình 5. Các giá treo của mặt số tám phiến đá. Móc có bốn, áo cũng có bốn, vậy mà vẫn hỏng.](figs/05-vi.svg)

Hỏng ở đâu? Phía chiếc bánh vẫn đúng: $1+1+2=4$. Lỗi nằm ở nửa còn lại. Phương trình $x^2\equiv1$ có bậc 2, nhưng ở đây có tới bốn nghiệm là 1, 3, 5 và 7. Số 8 không phải số nguyên tố. Với $x=3$, tích $(x-1)(x+1)$ là $2\cdot4=8$, tức là 0 trên mặt số này, dù 2 và 4 đều khác 0. Nếu số phiến đá là số nguyên tố, một tích chỉ bằng 0 khi có một thừa số bằng 0, và chính vì thế phương trình mới có ít nghiệm.

Cho nên chỉ với mặt số nguyên tố, ta mới tin chắc vào các giá treo. Ở mặt số khác thì phải xem tận nơi. Với chín phiến đá, phép đếm tình cờ vẫn đúng: sáu phần tử khả nghịch ở đó cần 1, 2, 3, 3, 6 và 6 bước.

## Con đường đã đi

![Hình 6. Hai cách đếm cùng một con số mười hai, và điều ta nhận được từ đó.](figs/06-vi.svg)

::: {.verse}
**Mười hai cái móc**

| Trên tường mười hai móc,
| Ngoài cửa mười hai người.
| Mỗi móc treo một áo,
| Chật rồi thì xin thôi.
|
| Nếu một móc bỏ trống
| Thì một áo phải rơi.
| Áo nào cũng có chỗ,
| Vậy móc kín cả rồi.
:::

Tối ấy, bà Lennadom đứng rất lâu trước chiếc giá cuối cùng. Giá ấy dành cho đường đi dài nhất, và trên mặt số nguyên tố nào cũng có ít nhất một chiếc áo treo ở đó. Chủ của nó là người ghé đủ các phiến đá, chỉ trừ phiến 0, rồi mới về nhà. Bà đã biết chắc là có người như vậy. Nhưng giá treo áo không ghi tên ai. Làm sao tìm ra người ấy mà không phải chạy theo từng vũ công khắp sân?

## Bí mật toán học

> **Tổng của chiếc bánh.** Với mọi $n\ge1$,
>
> $$\sum_{d\mid n}\varphi(d)=n,$$
>
> vì các phân số $\frac1n,\frac2n,\dots,\frac nn$ khi viết ở dạng tối giản có mẫu số là các ước $d$ của $n$, và mỗi ước $d$ xuất hiện $\varphi(d)$ lần.
>
> **Đếm theo cấp.** Cho $p$ là số nguyên tố và $d$ là một ước của $p-1$. Khi đó có đúng $\varphi(d)$ phần tử khả nghịch modulo $p$ có cấp $d$. Nói riêng, có phần tử có cấp $p-1$.
>
> **Vì sao.** Nếu có một phần tử cấp $d$ thì $d$ lũy thừa của nó là tất cả các nghiệm của $x^d\equiv1\pmod p$, và trong đó có $\varphi(d)$ phần tử cấp $d$. Lấy tổng theo $d$ thì cả hai bên cùng bằng $p-1$, nên không thiếu $d$ nào.

Ở đây $\varphi(d)$ là số các số nguyên $j$ từ 1 đến $d$ nguyên tố cùng nhau với $d$, tức là không có ước chung nào với $d$ ngoài 1. Dòng $d\mid n$ dưới dấu tổng nghĩa là $d$ chạy qua mọi ước của $n$. Phần tử khả nghịch là số có nghịch đảo trên mặt số. Khi $p$ không phải số nguyên tố, khẳng định thứ hai có thể sai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng các $\varphi(d)$ | Những lá cờ đã rút gọn trên bánh | Cho một tổng biết trước |
| Mỗi $d$ chỉ có một vòng | Danh sách nghiệm đã kín chỗ | Từ một người tìm ra mọi người cùng cấp |
| Số bước không có ước chung với $d$ | Mỗi nhịp ba bước trên vòng bốn phiến | Đếm họ: có $\varphi(d)$ người |
| Đếm một tổng theo hai cách | Mười hai móc, mười hai áo | Biết là có, trước khi tìm ra |
| Mặt số tám phiến đá | Ba chiếc áo một cái móc | Nhắc rằng phép đếm cần số nguyên tố |

## Thử nghĩ xem

1. Xếp các lá cờ của chiếc bánh cắt 20 miếng theo số ở dưới. Mỗi nhóm có mấy lá?
2. Mặt số 7 phiến đá có sáu vũ công. Bao nhiêu người cần 1, 2, 3 và 6 bước? Thử lại với vũ công số 3.
3. Trên mặt số 15 phiến đá, các vũ công số 4, 11 và 14 đều cần hai bước. Phần nào của lập luận không còn đúng?

::: {.answers}
**Lời giải.** 1. Các ước 1, 2, 4, 5, 10 và 20 có 1, 1, 2, 4, 4 và 8 lá cờ, cộng lại là 20. 2. $\varphi(1)$, $\varphi(2)$, $\varphi(3)$ và $\varphi(6)$ là 1, 1, 2 và 2. Vũ công số 3 đi 1, 3, 2, 6, 4, 5 nên cần sáu bước. Nếu mỗi nhịp đi năm bước thì thành vũ công số 5, người còn lại cũng cần sáu bước. 3. Phương trình $x^2\equiv1$ có bốn nghiệm 1, 4, 11 và 14, chứ không phải nhiều nhất hai. Mười lăm không phải số nguyên tố: với $x=4$ thì tích $(x-1)(x+1)=3\cdot5$ bằng 0 ở đó, dù cả hai thừa số đều khác 0.
:::

## Ghi chú lịch sử

**Đặt tên cho một phép đếm.** Mãi về sau, số $\varphi(n)$ mới có tên riêng trong tiếng Anh. Năm 1879, J. J. Sylvester đề nghị một cái tên trên tập 2 của tạp chí American Journal of Mathematics. Ông viết rằng từ nay ông sẽ ký hiệu hàm ấy của một số bằng chữ $\tau$ và gọi nó là *Totient*. Chữ $\tau$ thì không mấy ai theo, còn cái tên ở lại: đến nay tiếng Anh vẫn gọi $\varphi(n)$ là "totient". Trong tiếng Việt, ta gọi đó là hàm phi Euler.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor History of Mathematics Archive, mục "Totient".*
