---
title: Ngọn tháp có chiếc bàn tròn
form: 2
quote: "Cháu có giành ghế của bạn ấy đâu. Cháu đi tới đó, bạn ấy cũng đi tới đó, chỉ là cháu đi đường ngắn hơn."
by: "Alice, thưa với một bà khách hỏi sao lại có hai cái thìa"
---

Ở cổng ngọn tháp cổ vùng Bell Hills, không ai hỏi tên khách. Khách được phát một tấm vé có ghi con số, và đến bữa tối, con số ấy sẽ tìm ra chỗ ngồi. Cô bé Alice vào thẳng và nhận vé số $6$. Oliver mải ngắm mấy cái bản lề cổng, quả là đẹp thật, nên cứ nhường hết người này đến người khác. Vé của cậu là số $83$.

Phòng ăn nằm ở tầng dưới cùng, trong phòng có chiếc bàn tròn với bảy chiếc ghế. Bà bếp tên là Domgrun đã sơn số lên lưng ghế. Bà bắt đầu từ $0$, vì nồi nào mới bắc lên mà chẳng rỗng, thành ra chiếc ghế cuối cùng mang số $6$. Nội quy treo trên tường: *Đứng sau ghế 0. Vé ghi bao nhiêu thì đi tiếp bấy nhiêu ghế. Ngồi xuống.*

Alice đi sáu ghế rồi ngồi. Oliver đi tám mươi ba ghế. Cậu đi ngang nồi súp mười một lần, lần sau súp lại nguội hơn lần trước. Bước xong bước cuối cùng, cậu thấy mình đứng sau ghế số $6$, mà trên ghế ấy Alice đã ngồi sẵn, tay cầm thìa.

Cả hai đều làm đúng nội quy. Sao hai con số khác nhau đến thế lại cùng có quyền ngồi một chiếc ghế? Và ghế biết ít thế về người ngồi, liệu có đem ghế ra mà tính được không?

## Mười một vòng không tính

Bà Domgrun hễ thấy một con số là phải đem ra chia. Bà liếc tấm vé của Oliver và thấy ngay $83=11\cdot7+6$. Đi mười một vòng thì mười một lần cậu về lại đúng chỗ xuất phát. Chỉ có sáu bước cuối là thật sự đưa cậu tới một nơi khác. Bà đặt thêm một chiếc thìa bên cạnh thìa của Alice.

![Hình 1. Đường đi của tấm vé 83. Mười một vòng trọn không làm thay đổi gì, còn dư lại sáu bước.](figs/01-vi.svg)

| Vé | Số vòng trọn, mỗi vòng 7 ghế | Còn dư, cũng là số ghế |
|---:|---:|---:|
| 6 | 0 | 6 |
| 13 | 1 | 6 |
| 47 | 6 | 5 |
| 83 | 11 | 6 |
| 84 | 12 | 0 |
| 100 | 14 | 2 |

Phần còn lại ấy gọi là **số dư**, trong sách cũ còn gọi là *thặng dư*. Alice viết các số nguyên thành từng hàng bảy số. Khách của cùng một chiếc ghế khi ấy đứng thẳng một cột.

![Hình 2. Các số nguyên xếp thành từng hàng bảy số. Cột tô màu gồm những số ngồi ghế 6.](figs/02-vi.svg)

Trong bảng của cô có cả những số nhỏ hơn $0$. Vị khách cầm vé $-1$ đi lùi một ghế từ ghế $0$, thế là tới ghế $6$. Tất cả các số trong một cột họp lại gọi là một **lớp đồng dư**. Bàn bảy ghế thì có bảy lớp, và số nguyên nào cũng thuộc đúng một lớp.

Muốn biết hai vị khách có chung ghế hay không, chẳng cần ai phải đi vòng quanh. Hai số nằm cùng một cột khi chúng hơn kém nhau những vòng trọn, mà $83-6=77$ đúng là mười một vòng. Người ta viết $83\equiv6\pmod7$ và đọc là $83$ và $6$ **đồng dư modulo** $7$. Số ghế, ở đây là $7$, gọi là **môđun**.

::: {.verse}
**Vé số một trăm**

| Vé tôi đúng số một trăm,
| Cứ vòng quanh mãi, ghé thăm mọi người.
| Nồi canh, lọ muối cùng cười:
| "Vòng này chắc đã là mười mấy phen?"
| Hết mười bốn bận đã quen,
| Ghế hai đứng đợi, bèn chen vào ngồi.
| Trăm hay là chính hai thôi,
| Cùng về ghế ấy, chung nồi cơm thơm.
:::

## Tám mươi ba khách, mỗi khách bốn mươi bảy cái bánh

Hôm sau trong tháp có tiệc: $83$ khách, mỗi khách $47$ cái bánh bao nhỏ. Bà Domgrun xếp bánh ra đĩa, mỗi đĩa bảy cái. Bánh lẻ không đầy đĩa thì theo lệ cũ thuộc về người nấu, nên bà muốn biết ngay từ hôm trước sẽ lẻ ra mấy cái.

Oliver bảo trước hết phải biết trọn con số đã. Cậu nhân ra $3901$, đem chia cho $7$, và sau một hồi lâu cùng hai lần tẩy xóa, cậu được $557$ đĩa, lẻ $2$ cái. Alice thì chỉ nhìn ghế. Nếu là số vé thì $83$ ngồi ghế $6$, $47$ ngồi ghế $5$, mà $6\cdot5=30$. Được bốn đĩa, lẻ $2$ cái.

Cô đã vứt đi gần hết những gì có thể biết về hai con số ấy, vậy mà đáp số vẫn y nguyên. Làm thế có được không, hay cô chỉ gặp may? Ta hãy bày bánh ra thành $83$ hàng, mỗi hàng $47$ cái, rồi cắt.

![Hình 3. Toàn bộ bánh của bữa tiệc. Hai phần lớn xếp đầy những đĩa bảy cái, chỉ góc nhỏ 6 nhân 5 mới có thể làm lẻ ra.](figs/03-vi.svg)

$77$ hàng đầu là mười một lần bảy hàng, nên trong đó có bao nhiêu bánh cũng xếp vừa đầy các đĩa. Ở $6$ hàng cuối, $42$ cái đầu của mỗi hàng là sáu lần bảy, cũng xếp vừa đầy các đĩa. Còn lại góc nhỏ: $6$ hàng, mỗi hàng $5$ cái. Mà góc nhỏ ấy chính là tích của hai số ghế. Đổi số khách, số bánh hay số ghế thì vẫn cắt được y như thế. Vì vậy số dư của một tích chỉ phụ thuộc vào số dư của các thừa số. Với tổng thì còn dễ hơn, bởi vòng trọn cộng với vòng trọn vẫn là vòng trọn.

Như thế, mỗi chiếc ghế có thể cử bất kỳ ai trong lớp của mình đi làm thay, không nhất thiết phải là số dư.

| Ghế 6 cử | Ghế 5 cử | Tổng | Ghế của tổng | Tích | Ghế của tích |
|---:|---:|---:|---:|---:|---:|
| 83 | 47 | 130 | 4 | 3901 | 2 |
| 6 | 5 | 11 | 4 | 30 | 2 |
| −1 | −2 | −3 | 4 | 2 | 2 |

Hàng cuối là ngắn nhất. Lùi một ghế nhân với lùi hai ghế ra $2$, chẳng còn gì để chia nữa.

Bà Domgrun dùng cách này để soát hóa đơn, trên một chiếc bàn chín ghế. Ở bàn ấy, $10$ ngồi ghế $1$, thế thì $83=8\cdot10+3$ ngồi cùng ghế với $8\cdot1+3=11$. Các số $100=10\cdot10$ và $1000$ cũng ngồi ghế $1$, bởi vậy số nào cũng ngồi cùng ghế với tổng các chữ số của mình. Với $83$ và $47$, hai tổng đều là $11$, tức là ghế $2$, nên tích phải ngồi ghế $4$. Các chữ số của $3901$ cộng lại được $13$, đúng là ghế $4$. Hóa đơn được cho qua. Nhưng một hóa đơn viết nhầm thành $3910$ cũng lọt. Ghế mà lệch thì chắc chắn hóa đơn sai. Còn ghế khớp thì bà Domgrun vẫn chưa dám chắc điều gì.

Có một con số không được đem đổi. Oliver phải tìm ghế của $2^8$. Cậu biết $8$ ngồi ghế $1$, liền viết $2^1$, và thoáng cái đã xong với ghế $2$. Nhưng $2^8=256=36\cdot7+4$ lại ngồi ghế $4$. Số $8$ ở đây là số mũ. Số mũ cho biết thừa số $2$ có mặt bao nhiêu lần, mà một số $2$ thì sao bằng tám số $2$ được. Mỗi số $2$ thì đổi sang số khác được, nhưng vẫn phải có đủ tám thừa số.

## Bàn đủ khách và bàn có ghế trống

Bà Domgrun thích bàn đủ khách, mỗi ghế đúng một người. Bảy con số ngồi được như thế, các nhà toán học gọi là một **hệ thặng dư đầy đủ** modulo $7$. Các vé từ $0$ đến $6$ là một hệ như vậy. Các vé từ $-3$ đến $3$ cũng là một hệ, rất hợp với ai thích số nhỏ.

Đến món tráng miệng thì có thêm một nội quy nữa treo trên tường, để không ai phải ngồi nói chuyện suốt buổi với cùng một người: *Nhân số vé với 3 rồi tìm lại ghế.* Bà Domgrun đặt trước mỗi ghế một chén bánh ngọt, và bà muốn biết trước liệu có hai người nào phải tranh nhau một chén hay không. Ở bàn lớn thì không. Khách ghế $0$ ngồi yên, những người khác đổi chỗ, và bàn lại đủ khách như cũ. Ở phòng nhỏ bên cạnh, bàn chỉ có sáu ghế, nội quy ghi *nhân với 2*. Thế là ba ghế có hai người, còn ba chén bánh không có ai ăn.

![Hình 4. Bên trái: bảy ghế, mỗi vé nhân 3. Bên phải: sáu ghế, mỗi vé nhân 2. Số nhỏ là vé cũ.](figs/04-vi.svg)

Khác nhau ở đâu? Giả sử sau khi đổi chỗ, hai vị khách $a$ và $b$ của bàn lớn gặp nhau trên một ghế. Khi ấy $3a$ và $3b$ hơn kém nhau những vòng trọn, tức là $3\cdot(a-b)$ là bội của $7$. Bao giờ thì có chuyện ấy? Ta hãy cho một người đi quanh bàn từ ghế $0$, mỗi sải ba ghế, và gọi $m$ là số sải cho tới lần đầu tiên về lại ghế $0$. Từ đó mọi thứ lặp lại, nên người ấy về đến nhà sau $m$, $2m$, $3m$ sải và cứ thế, chứ không về vào lúc nào khác. Sau $7$ sải thì chắc chắn về, vì đã đi đúng $3$ vòng. Vậy $7=m\cdot q$, với $q$ là một số nguyên.

Mà $m$ sải đầu tiên cũng là một số vòng trọn, gọi là $c$ vòng: $3m=7c=m\cdot q\cdot c$. Bỏ $m$ đi, còn lại $3=q\cdot c$. Thế là $q$ vừa chia hết $7$ vừa chia hết $3$. Hai số này không có ước chung nào ngoài $1$. Vậy $q=1$, $m=7$, và chỉ khi số sải là bội của $7$ thì mới về được ghế $0$. Số $a-b$ là bội của $7$, nghĩa là hai người ấy vốn đã chung ghế từ trước. Mà trước đó họ có chung ghế đâu. Cho nên không ai gặp ai, và bảy người ngồi bảy ghế mà không ai gặp ai thì kín bàn.

Điều này đáng có một cái tên, vì trong ngọn tháp ta sẽ còn gặp lại nhiều lần. Ta gọi là **quy tắc lần về đầu tiên**: *nếu $a$ và $n$ không có ước chung nào ngoài $1$ mà $n$ chia hết $a\cdot k$, thì $n$ chia hết $k$.* Lý do chính là chuyến đi vừa rồi, thay $3$ bằng $a$ và thay $7$ bằng $n$.

Sang phòng nhỏ, đi mỗi sải hai ghế thì sau ba sải đã về, chẳng cần đến sáu. Ở đây $q=2$, và đúng là $2$ chia hết cả $2$ lẫn $6$. Vì thế khách $0$ và khách $3$ gặp nhau, và sinh chuyện vì một chén bánh.

## Hai số khác 0 mà nhân ra 0

Trên tầng một có chiếc bàn mười hai ghế. Oliver cầm vé $3$, nhân với $4$, và thấy mình về lại ghế $0$. Từ trước tới giờ, trong mọi phép tính của cậu, một tích chỉ bằng $0$ khi có thừa số bằng $0$. Còn ở đây, hai vị khách chẳng ai ngồi ghế $0$ mà tích của họ lại ngồi đó.

![Hình 5. Các tích trên bàn bảy ghế và bàn mười hai ghế. Mỗi ô tô đậm là một tích ngồi ghế 0.](figs/05-vi.svg)

Một số khác $0$ mà nhân với một số khác $0$ nữa lại ra $0$ thì gọi là **ước của 0**. Ở nửa bên phải của Hình 5, các hàng $2,3,4,6,8,9$ và $10$ có ô tô đậm. Đó là những số có ước chung lớn hơn $1$ với $12$. Chẳng hạn $8$ và $12$ có ước chung là $4$. Đi mỗi sải tám ghế thì chỉ ba sải là về, vì $8\cdot3=24$ là đúng hai vòng. Nửa bên trái không có ô tô đậm nào. Khi số ghế là số nguyên tố, tích chỉ ngồi ghế $0$ nếu một thừa số ngồi ghế $0$, theo quy tắc lần về đầu tiên.

Điều này đáng nhớ với những ai hay gạch thừa số chung ở hai vế, việc mà sách gọi là giản ước. Trên bàn mười hai ghế, $3\cdot4$ và $3\cdot8$ cùng ngồi ghế $0$. Gạch số $3$ ở cả hai bên thì hóa ra $4$ và $8$ chung ghế, mà chúng không hề chung ghế. Kết luận đúng thì khiêm tốn hơn. Nếu $3b$ và $3c$ chung một ghế trên bàn mười hai, thì $3(b-c)$ là bội của $12$, vậy $b-c$ là bội của $4$. Hai vị khách ấy sẽ chung ghế ở một chiếc bàn *bốn* ghế. Còn ở bàn bảy ghế thì cứ yên tâm gạch số $3$.

## Con đường đã đi

![Hình 6. Từ tấm vé đến ước của 0.](figs/06-vi.svg)

Tối hôm có tiệc, $557$ chiếc đĩa đầy ắp được bưng ra, còn hai cái bánh lẻ nằm trên bếp. Bà Domgrun ăn luôn, chẳng buồn ngồi xuống. Alice viết mấy dòng vào mặt sau tấm vé.

::: {.verse}
**Điều chiếc ghế không nhớ**

| Ghế chẳng nhớ đường dài,
| Chẳng đếm vòng đã bước.
| Sáu, mười ba, tám ba:
| Một chỗ, ai sau trước?
|
| Cứ gửi người nhỏ nhất
| Đi cộng hộ, nhân thay.
| Đáp số ngồi đúng ghế,
| Chẳng lệch đi mảy may.
:::

Oliver vẫn chưa chịu rời chiếc bàn mười hai ghế. Cậu nhân số vé của mình hết lần này đến lần khác. Nhân với $5$, cậu sang một ghế mới, và cảm thấy từ đó mình tìm được đường về. Nhân với $4$ thì cậu không chắc nữa. Nếu một phép nhân đã đưa ta đi, có phép nhân nào khác đưa ta về không?

## Bí mật toán học

> **Đồng dư.** Với các số nguyên $a$, $b$ và $n\ge1$, ta viết $a\equiv b\pmod n$ khi $n$ chia hết $a-b$. Điều này xảy ra khi và chỉ khi $a$ và $b$ có cùng số dư trong phép chia cho $n$.
>
> **Lớp đồng dư.** Tất cả các số đồng dư với $a$ modulo $n$ tạo thành lớp đồng dư của $a$. Có $n$ lớp. Tập hợp các lớp ấy được ký hiệu là $\mathbb Z/n\mathbb Z$.
>
> **Tính với các lớp.** Nếu $a\equiv a'$ và $b\equiv b'\pmod n$ thì $a+b\equiv a'+b'$ và $ab\equiv a'b'\pmod n$.
>
> **Hệ thặng dư đầy đủ.** Đó là một bộ gồm $n$ số, mỗi lớp đúng một số. Nếu $\gcd(a,n)=1$ thì $a\cdot0,a\cdot1,\dots,a\cdot(n-1)$ cũng là một hệ thặng dư đầy đủ.
>
> **Quy tắc lần về đầu tiên.** Nếu $\gcd(a,n)=1$ và $n$ chia hết $ak$ thì $n$ chia hết $k$. Sách thường gọi đây là bổ đề Euclid.
>
> **Ước của 0.** Lớp $a\not\equiv0$ là ước của 0 nếu $ab\equiv0$ với một $b\not\equiv0$ nào đó. Điều này xảy ra khi và chỉ khi $\gcd(a,n)>1$. Nếu $n$ là số nguyên tố thì không có ước của 0.
>
> **Giản ước.** Nếu $ab\equiv ac\pmod n$ và $d=\gcd(a,n)$ thì $b\equiv c\pmod{n/d}$. Lý do: $n/d$ chia hết $\frac ad(b-c)$, mà $n/d$ và $\frac ad$ không còn ước chung nào ngoài $1$.

Cách đọc các ký hiệu: $\equiv$ đọc là "đồng dư với", còn $\pmod n$ cho biết số ghế. Dấu $\not\equiv$ nghĩa là "không đồng dư với". Số $\gcd(a,n)$ là ước chung lớn nhất của $a$ và $n$, ở trường thường viết ƯCLN. Chữ $\mathbb Z$ là tập hợp mọi số nguyên, và $/n\mathbb Z$ cho biết các bội của $n$ được coi như bằng $0$. Một tập hợp mà ta có thể cộng, trừ, nhân theo những quy tắc quen thuộc, như $\mathbb Z/n\mathbb Z$, gọi là một *vành*. Tên ấy không dính dáng gì đến chiếc bàn tròn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lớp đồng dư | Cả một cột cùng ngồi một ghế | Quên đi những vòng trọn |
| Tích của hai lớp | Góc nhỏ của mẻ bánh | Tính với số nhỏ thay cho số lớn |
| Tùy ý chọn người đại diện | Lùi một ghế nhân lùi hai ghế | Lấy con số dễ tính nhất |
| Số mũ | Oliver ngồi nhầm ghế 2 | Biết cái gì không được đổi |
| Hệ thặng dư đầy đủ | Bàn đủ khách sau món tráng miệng | Gọi tên mỗi lớp đúng một lần |
| Ước của 0 | Hai vị khách nhân với nhau ra 0 | Biết khi nào không được gạch bỏ |

## Thử nghĩ xem

1. Hôm nay là thứ tư. Sau $1000$ ngày nữa là thứ mấy?
2. Vé số $8$ ở bàn mười hai ghế: những vé $b$ nào từ $1$ đến $11$ cho $8b\equiv0\pmod{12}$?
3. Bảy vị khách cầm các vé $5,10,15,20,25,30,35$. Bàn bảy ghế có đủ khách không? Nếu ai cũng cộng thêm $1$ thì sao?

::: {.answers}
**Lời giải.** 1. $1000=142\cdot7+6$, nên đó là sáu ngày sau thứ tư, tức là một ngày trước thứ tư: thứ ba. 2. Hai số $8$ và $12$ có ước chung lớn nhất là $4$, nên $8b$ là một số vòng trọn khi và chỉ khi $3$ chia hết $b$: các vé $3$, $6$ và $9$. 3. Đủ. Đó là $5$ nhân với các số từ $1$ đến $7$, mà $5$ và $7$ không có ước chung nào ngoài $1$. Số ghế lần lượt là $5,3,1,6,4,2,0$. Nếu ai cũng cộng thêm $1$ thì ai cũng dịch đi một ghế, và bàn vẫn đủ khách.
:::

## Ghi chú lịch sử

**Dấu ≡ từ đâu ra.** Năm 1801, Carl Friedrich Gauss in cuốn *Disquisitiones arithmeticae*, viết bằng tiếng Latinh. Ngay điều đầu tiên của cuốn sách, ông nói hai số là đồng dư đối với một số thứ ba nếu số thứ ba chia hết hiệu của chúng, và ông gọi số thứ ba ấy là môđun. Mỗi số trong hai số khi đó là một thặng dư của số kia. Sau đó một chút, ông đưa ra dấu $\equiv$ và viết tắt "modulo" thành "mod.". Hai ví dụ đầu tiên của ông là $-16\equiv9$ (mod. 5) và $-7\equiv15$ (mod. 11). Cả hai ví dụ đều có một số nhỏ hơn $0$ chung ghế với một số lớn hơn $0$, y như trong cột số của Alice.

*Nguồn: Jeff Miller và cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (M)", MacTutor History of Mathematics Archive.*

**Hai mươi giây cho một ngày.** Ngày 31 tháng 3 năm 1887, tạp chí Nature đăng một lá thư chỉ cách tính nhẩm xem một ngày bất kỳ là thứ mấy trong tuần. Người viết kể rằng ông tính không nhanh, trung bình mỗi câu mất chừng 20 giây, và ông tin chắc một người tính nhanh sẽ không cần đến 15 giây. Ông dùng chữ "computer", hồi ấy còn là tên gọi người ngồi tính. Lá thư ký tên Lewis Carroll, người cũng từng viết chuyện về một cô bé Alice. Các ngày trong tuần chính là một chiếc bàn bảy ghế, và những tuần trọn thì không tính.

*Nguồn: Lewis Carroll, "To Find the Day of the Week for any Given Date", Nature 35, 31 tháng 3 năm 1887, trang 517.*
