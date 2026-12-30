---
title: Phân số đi thành vòng
form: 2
quote: "Chúng tôi chơi nhạc lấy bữa ăn, lấy tiền, hoặc chơi mãi mãi. Xin chọn trước khi mở màn."
by: "Bảy nhạc công, trên tấm danh thiếp chung"
---

Một đồng tiền vàng không chia đều được cho bảy nhạc công, nhưng ngồi chia thì có thể ngồi rất lâu.

Giáo sư Abel chia thử trên một dải giấy. Một đồng vàng đổi được một trăm xu. Mỗi người 14 xu là 98 xu, còn thừa 2 xu. Người chơi kẻng tam giác bảo như thế là không công bằng, ông muốn nhận đúng phần mình, không sai một li. Thế là phải chia tiếp ra sau dấu phẩy, và Oliver nhận lấy cây bút chì.

Chia 1 cho 7 thì đi từng bước nhỏ. Viết thêm chữ số 0 vào sau số dư, xem trong đó có mấy lần 7, ghi chữ số ấy ra, rồi giữ lại phần dư mới. Số 1 thành 10, có một lần 7, dư 3. Số 3 thành 30, có bốn lần 7, dư 2. Sau sáu chữ số thì số dư lại là 1 như lúc đầu. Từ đó trở đi, mọi việc phải lặp lại y như cũ, vì phép chia chỉ nhìn vào số dư mà thôi.

$$1:7=0{,}142857\,142857\,142857\ldots$$

Oliver không nhận ra, vì cậu đang tập trung. Dải giấy ra khỏi cửa bếp, băng qua sân, vòng quanh cây lê, và các nhạc công ôm nhạc cụ đi theo sau, vừa đi vừa đọc.

::: {.verse}
**Tiền công cho dàn nhạc**

| Một đồng mà bảy người chia,
| Viết từ cửa bếp sang rìa vườn lê.
| Nhạc công ôm sáo đi kề,
| Đọc từng con số, chẳng hề nghỉ ngơi.
| Viết xong sáu số đây rồi,
| Đằng sau, sáu số lại ngồi y nguyên.
| Nhạc công hỏi nhỏ: "Có nên
| Đi thêm vòng nữa, hay lên nhà nằm?"
:::

## Ai về đến nhà trên dải giấy?

Khối chữ số cứ lặp đi lặp lại gọi là chu kỳ, và số chữ số trong đó gọi là **độ dài chu kỳ** của $\tfrac17$. Ở đây là sáu. Nhưng giáo sư Abel không nhìn các chữ số. Ông nhìn các số dư: 1, 3, 2, 6, 4, 5, rồi lại 1.

![Hình 1. Dải giấy của phép chia. Mỗi số dư được thêm chữ số 0, bớt đi các bội của 7, rồi còn lại số dư tiếp theo.](figs/01-vi.svg)

Viết thêm chữ số 0 ở cuối là nhân với 10. Bớt đi các bội của 7 là bỏ đi những vòng trọn vẹn trên mặt số bảy phiến đá. Vậy đây chính là điệu nhảy của trường, chỉ khác là nhảy trên giấy. Vũ công đeo số 10 trên lưng, xuất phát từ phiến 1, và về đến nhà khi số dư lại là 1. Các chữ số chỉ đếm xem đã bỏ đi bao nhiêu vòng: 1 vòng, 4 vòng, 2 vòng, 8, 5, rồi 7 vòng.

Con số sáu từ đó mà ra. Số bước cho đến khi một vũ công về nhà là **cấp** của người ấy, và trên mặt số bảy phiến, vũ công số 10 có cấp 6. Với mẫu số $n$ nào không có thừa số 2, cũng không có thừa số 5 thì cũng như vậy:

$$\text{độ dài chu kỳ của }\tfrac1n=\operatorname{ord}_n(10).$$

Những phần chia khác cũng nằm trên vòng này. Nếu có ba đồng vàng thì ta bắt đầu từ số dư 3 và được $3:7=0{,}428571\ldots$, vẫn những chữ số ấy, chỉ bắt đầu muộn hơn một chỗ. Sáu phân số từ $\tfrac17$ đến $\tfrac67$ là sáu cách bước vào cùng một vòng nhảy.

![Hình 2. Vòng của phép chia cho 7. Trên các phiến đá là số dư, cạnh các mũi tên là chữ số. Ai chia 3 cho 7 thì bước vào ở phiến 3.](figs/02-vi.svg)

## Số thì to, vòng thì ngắn

Từ đó Oliver đoán rằng mẫu số càng lớn thì chu kỳ càng dài. Cậu trải sẵn một dải giấy thứ hai cho số 101.

| Mẫu số | Phân số | Độ dài chu kỳ | Dài nhất có thể |
|---:|---|---:|---:|
| 7 | $0{,}142857\ldots$ | 6 | 6 |
| 11 | $0{,}09\,09\ldots$ | 2 | 10 |
| 13 | $0{,}076923\ldots$ | 6 | 12 |
| 17 | $0{,}0588235294117647\ldots$ | 16 | 16 |
| 37 | $0{,}027\,027\ldots$ | 3 | 36 |
| 101 | $0{,}0099\,0099\ldots$ | 4 | 100 |

Dải giấy thứ hai hóa ra thừa. Chỉ có $n-1$ số dư khác 0, nên vòng không thể dài hơn thế. Nhưng nó có thể ngắn hơn nhiều. Trên mặt số có $p$ phiến, $p$ nguyên tố, cấp của vũ công số 10 là một ước của $p-1$. Với 101 thì còn lại 1, 2, 4, 5, 10, 20, 25, 50 và 100. Sau một bước, vũ công số 10 đứng trên phiến 10, sau hai bước anh đứng trên phiến 100, nên loại được 1 và 2. Số tiếp theo trong danh sách là 4, và đó chính là cấp cần tìm.

Thế thì điều gì quyết định? Hãy hỏi ngược lại: những số nguyên tố nào có chu kỳ dài 2? Sau hai bước, vũ công số 10 đến 100, và ở nhà khi $100-1=99$ chia hết cho $p$. Với chu kỳ dài 6 thì đó là $10^6-1=999999$. Vậy chỉ cần phân tích những số viết toàn bằng chữ số 9 ra thừa số.

| Số bước | Dãy chữ số 9, phân tích ra thừa số | Ở nhà sau ngần ấy bước | Về nhà lần đầu |
|---:|---|---|---|
| 1 | $9=3\cdot3$ | 3 | 3 |
| 2 | $99=9\cdot11$ | 3, 11 | 11 |
| 3 | $999=27\cdot37$ | 3, 37 | 37 |
| 4 | $9999=9\cdot11\cdot101$ | 3, 11, 101 | 101 |
| 5 | $99999=9\cdot41\cdot271$ | 3, 41, 271 | 41, 271 |
| 6 | $999999=27\cdot7\cdot11\cdot13\cdot37$ | 3, 7, 11, 13, 37 | 7, 13 |

Cột cuối cho biết nhiều hơn mọi dải giấy. Trong tất cả các số nguyên tố, dù đi xa đến đâu, chỉ có 41 và 271 có chu kỳ dài năm chữ số, chỉ có 7 và 13 có chu kỳ dài sáu.

Dãy chữ số 9 còn cho biết cả khối chữ số lặp lại, vì $999999:7=142857$. Một triệu bằng 999999 thêm 1, nên một triệu lần một phần bảy là 142857 đơn vị và thêm một phần bảy nữa:

$$1\,000\,000\cdot\tfrac17=142857+\tfrac17.$$

Nhân với một triệu là dời dấu phẩy đi sáu chỗ. Sau dấu phẩy lúc ấy lại là $\tfrac17$, với đúng những chữ số như lúc đầu. Vì thế khối chữ số phải lặp lại.

## Con đường có một cái đuôi

Giờ Oliver tính thêm cả những người giúp việc: bốn người khiêng đàn dương cầm và một cậu bé lật bản nhạc. Vậy là mười hai người phải trả công. Cậu chia 1 cho 12 và được

$$1:12=0{,}08333\ldots$$

Ở đây chữ số 0 và chữ số 8 không bao giờ trở lại. Các số dư là 1, 10, 4, 4, 4, ... Vũ công ra khỏi nhà, đến 10, đến 4, rồi ở lại đó, không về phiến 1 nữa. Sao lại thế? Trên sân của trường, vũ công nào có bước đi gỡ lại được thì đều về đến nhà, vì không phiến đá nào có hai mũi tên cùng đi tới. Nhưng 10 và 12 có ước chung là 2. Trên mặt số mười hai, bước của vũ công số 10 không gỡ lại được, và phiến 4 có hai mũi tên đi tới, một từ phiến 10 và một từ chính nó.

![Hình 3. Bên trái là các số dư khi chia cho 12: một cái đuôi hai bước rồi một vòng chỉ có một phiến. Bên phải là khi chia cho 7: chỉ có vòng, không có đuôi.](figs/03-vi.svg)

Đuôi dài bao nhiêu? Ta bắt đầu với $1:6=0{,}1666\ldots$. Vì $6=2\cdot3$, vũ công đặt một chân trên mặt số 2 và một chân trên mặt số 3. Sau một bước, anh đến 10. Đó là số chẵn, nên chân trên mặt số 2 đứng ở phiến 0, mà đã đứng ở phiến 0 thì không ai đi đâu được nữa. Từ đó chỉ còn chân kia nhảy, và nó làm thành vòng. Đuôi có một chữ số.

Với 12, hai chân ở trên mặt số 4 và mặt số 3. Chân thứ nhất đi từ 1 đến 10, tức là phiến 2, rồi đến 100, tức là phiến 0. Nó cần hai bước, nên đuôi có hai chữ số. Với $40=8\cdot5$ thì ta xem các số 10, 100 và 1000. Cả ba đều chia hết cho 5, nhưng chỉ có 1000 chia hết cho 8. Đuôi có ba chữ số, rồi cả hai chân đứng ở phiến 0. Lúc ấy không có vòng, phép chia dừng lại: $1:40=0{,}025$.

Vậy hãy tách các thừa số 2 và 5 ra khỏi $n$. Mỗi bước đem đến $10=2\cdot5$, tức là mỗi loại một thừa số. Vì thế, đuôi dài bằng số lớn hơn trong hai số mũ: $40=2^3\cdot5^1$ cần 3 bước. Còn vòng là vòng của phần còn lại của $n$.

Vậy phân số nào cũng kết thúc bằng một vòng hoặc dừng hẳn, vì chỉ có hữu hạn số dư. Một số như $\pi$ thì không phải là phân số của hai số nguyên, điều ấy người ta chứng minh được bằng cách khác. Mà có vòng thì bao giờ cũng là phân số, như ta đã thấy với dãy chữ số 9: vòng 142857 là $\tfrac{142857}{999999}$. Vì thế các chữ số của $\pi$ không bao giờ đi vào vòng nào.

## Có bao nhiêu mặt số tốt?

Với 7 và 17, chu kỳ dài hết mức có thể. Ở đó, vũ công số 10 ghé mọi phiến đá trừ phiến 0. Người ấy là một **căn nguyên thủy**, cái tên ta đã dùng cho vũ công quét hết sân. Đến 100, có chín số nguyên tố như vậy: 7, 17, 19, 23, 29, 47, 59, 61 và 97.

![Hình 4. Các số nguyên tố từ 3 đến 97, trừ số 5. Cột trắng là $p-1$, phần tô màu là độ dài chu kỳ. Chín cột màu cam đầy đến đỉnh.](figs/04-vi.svg)

Danh sách ấy có kéo dài vô tận không? Máy tính cứ tìm là thấy thêm. Trong 9592 số nguyên tố dưới 100 000, vũ công số 10 ghé đủ trên khoảng 37,7 phần trăm, vũ công số 2 trên khoảng 37,6 phần trăm. Tỉ lệ ấy gần như không nhúc nhích nữa.

![Hình 5. Tỉ lệ những số nguyên tố mà trên mặt số của chúng vũ công số 10 ghé đủ, tính đến từng chỗ. Thang đo bắt đầu từ 30 phần trăm. Đường đứt là con số Artin dự đoán.](figs/05-vi.svg)

Máy tính cho thấy một quy luật, nhưng không cho biết lý do. Năm 1927, Emil Artin nói ra điều ông tin: mỗi số nguyên $a$ là căn nguyên thủy modulo vô số số nguyên tố, miễn là $a$ khác $-1$ và không phải số chính phương. Ông còn nói được tỉ lệ phải là bao nhiêu, với 10 và với 2 là khoảng 37,4 phần trăm. Vì sao phải trừ hai trường hợp kia thì thấy được ngay. Trên mặt số có $p$ phiến, số $-1$ là phiến $p-1$, và vũ công ấy về nhà sau hai bước, vì $(-1)\cdot(-1)=1$. Còn vũ công số 4 chính là vũ công số 2 bước hai bước một, nên trên mặt số nguyên tố lẻ nào, chậm nhất là nửa chừng người ấy đã ở nhà.

Chứng minh thì khó hơn nhiều. Năm 1967, Christopher Hooley chứng minh được điều Artin nói, nhưng phải dựa vào một giả thuyết khác chưa ai chứng minh, đó là giả thuyết Riemann ở dạng mở rộng. Năm 1986, Roger Heath-Brown không cần giả thiết nào. Ông cho thấy trong các số nguyên tố $a$, nhiều nhất hai số có thể không đúng như Artin nói. Vậy trong các vũ công số 2, 3 và 5, ít nhất một người quét được vô số mặt số nguyên tố, nhưng ông không nói được là người nào.

Tháng 10 năm 2026 có một bản tiền ấn phẩm (preprint) cho rằng đã chứng minh được với mọi số $a$ mà Artin nêu. Còn tỉ lệ là bao nhiêu thì bài ấy không nói. Bản tiền ấn phẩm là bài chưa được tạp chí nào thẩm định. Có những người khác đã viết lại chứng minh ấy cho một chương trình máy tính kiểm tra từng bước, và họ cho biết chương trình chấp nhận nó. Chúng tôi chưa thấy tạp chí nào đăng bài này.

## Con đường đã đi

![Hình 6. Dải giấy, cái vòng, dãy chữ số 9, cái đuôi và câu hỏi còn bỏ ngỏ.](figs/06-vi.svg)

::: {.verse}
**Cây bút chì làm gì**

| Mỗi lần thêm số Không,
| Vũ công Mười bước ra.
| Chữ số vừa viết xuống
| Đếm số vòng bỏ qua.
|
| Bao giờ dư là Một
| Là người ấy về nhà.
| Cả hàng chữ số cũ
| Lại từ đầu hát ca.
:::

Rốt cuộc mỗi nhạc công được 14 xu, còn người chơi kẻng tam giác được thêm 2 xu thừa, vì bè của ông khó chơi nhất. Họ về rồi, nhà lặng hẳn, nghe rõ cả tiếng chiếc đồng hồ trên tường. Kim của nó đi hết một vòng trong mười hai bước, mỗi bước thêm một giờ. Ngoài sân mười ba phiến đá, vũ công số 2 vẫn đang đi, cũng mười hai bước một vòng, mỗi bước lại gấp đôi. Alice nhìn bên này rồi nhìn bên kia. Biết đâu hai điệu nhảy ấy chỉ là một?

## Bí mật toán học

> **Độ dài chu kỳ là một cấp.** Cho $n\ge2$ nguyên tố cùng nhau với 10. Khi đó các chữ số thập phân của $\tfrac1n$ lặp lại ngay từ chữ số đầu tiên, và chu kỳ ngắn nhất có độ dài
>
> $$\operatorname{ord}_n(10),\quad\text{số }k\ge1\text{ nhỏ nhất sao cho }n\mid10^k-1.$$
>
> Nếu $10^k-1=n\cdot c$ thì $c$, viết bằng $k$ chữ số, là khối chữ số lặp lại.
>
> **Chu kỳ dài nhất.** Với số nguyên tố $p\ne2,5$, độ dài chu kỳ là một ước của $p-1$. Nó bằng $p-1$ khi và chỉ khi 10 là căn nguyên thủy modulo $p$.
>
> **Giả thuyết Artin.** Mỗi số nguyên $a$ khác $-1$ và không phải số chính phương là căn nguyên thủy modulo vô số số nguyên tố. Tháng 10 năm 2026 có người công bố một chứng minh. Chúng tôi chưa thấy tạp chí nào đăng chứng minh ấy.

Ký hiệu $n\mid m$ nghĩa là $n$ là ước của $m$. Khối chữ số có thể bắt đầu bằng chữ số 0: với $n=13$ ta có $999999:13=76923$, viết bằng sáu chữ số là 076923. Trong hệ đếm cơ số $b$, độ dài chu kỳ của $\tfrac1n$ là $\operatorname{ord}_n(b)$, nếu $n$ và $b$ nguyên tố cùng nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Các số dư của $1:n$ | Vũ công số 10 trên dải giấy | Vì sao chữ số lặp lại |
| Độ dài chu kỳ $=\operatorname{ord}_n(10)$ | Vòng nhảy vào từ chỗ nào cũng được | Biết độ dài mà không cần chia |
| $10^k-1$ | Dãy chữ số 9 phân tích ra thừa số | Tìm mọi số nguyên tố có chu kỳ cho trước |
| Thừa số 2 và 5 | Con đường có một cái đuôi | Vì sao $\tfrac1{12}$ mở đầu bằng chữ số khác |
| Giả thuyết Artin | Một đường cong gần như đứng yên | Quy luật nhìn thấy chưa phải là chứng minh |

## Thử nghĩ xem

1. $21=3\cdot7$. Chu kỳ của $\tfrac1{21}$ dài bao nhiêu, và vì sao không dài gấp đôi chu kỳ của $\tfrac17$?
2. Các chữ số của $\tfrac1{14}$ trông thế nào: đuôi dài bao nhiêu, vòng dài bao nhiêu?
3. Mười hai phân số từ $\tfrac1{13}$ đến $\tfrac{12}{13}$ có chu kỳ dài 6. Có bao nhiêu vòng khác nhau, và trên vòng của $\tfrac2{13}$ có những số dư nào?

::: {.answers}
**Lời giải.** 1. Đặt một chân trên mặt số 3 thì vũ công số 10 nhịp nào cũng ở nhà, chân kia trên mặt số 7 thì cứ 6 nhịp về nhà một lần. Sau 6 nhịp cả hai chân ở nhà, nên chu kỳ dài 6. Đúng là $\tfrac1{21}=0{,}047619\ldots$. 2. $14=2\cdot7$, nên đuôi có một chữ số và vòng có sáu: $0{,}0\,714285\,714285\ldots$. 3. Có hai vòng, mỗi vòng sáu số dư. Trên vòng của $\tfrac2{13}$ có các số dư 2, 7, 5, 11, 6 và 8, còn các chữ số là 153846.
:::

## Ghi chú lịch sử

**Một giả thuyết trong nhật ký.** Emil Artin kể giả thuyết của mình cho nhà toán học Helmut Hasse vào ngày 27 tháng 9 năm 1927. Ta biết rõ ngày tháng vì Hasse có ghi vào nhật ký. Nếu gặp bảy nhạc công, chắc Artin cũng hợp chuyện: ông chơi sáo, đàn harpsichord và đàn clavichord, và người ta kể rằng ông yêu âm nhạc chẳng kém gì yêu toán.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Emil Artin", MacTutor History of Mathematics Archive. Về các kết quả năm 1967 và 1986: S. Li và C. Pomerance, "Primitive roots: a survey". Về năm 2026: OpenAI, "Primitive roots for every admissible integer base", bản tiền ấn phẩm ngày 4 tháng 10 năm 2026, và "Artin's Second Conjecture", Wolfram MathWorld.*

**Người viết dải số còn dài hơn.** William Shanks sống tại một trường nội trú tư ở miền bắc nước Anh và dành thời gian rảnh để tính các chữ số. Buổi sáng ông tính những chữ số mới, buổi chiều ông kiểm tra lại. Năm 1873, ông công bố $\pi$ với 707 chữ số sau dấu phẩy. Về sau người ta phát hiện ông đã bỏ sót hai số hạng, và chỉ 527 chữ số đầu là đúng. Với $\pi$ thì không có vòng nào giúp ta, nên nhìn những chữ số trước không thể biết chữ số sau có sai hay không. Còn Oliver trên dải giấy của mình thì chỉ cần ngẩng lên một lần, sau sáu chữ số cậu đã thấy ngay chỗ sai.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Shanks", MacTutor History of Mathematics Archive.*
