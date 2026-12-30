---
title: Những con số bằng chính tổng của mình
form: 2
quote: "Từ ngày mở phòng hồ sơ, sáng nào tôi cũng được lau bóng loáng. Giá có ai tựa vào tôi, dù chỉ một lần."
by: "Một ô cửa ở cuối hành lang"
---

Cuối hành lang có một ô cửa chưa từng ai dùng đến, và đó là ô cửa sạch nhất của cả phòng hồ sơ. Sáng nào bà trưởng phòng cũng tự tay lau kính bằng một miếng vải mềm. Trên mặt kính gắn tấm biển nhỏ: SỐ HOÀN HẢO LẺ.

Alice hỏi ai hay đến ô cửa này. Chẳng ai cả, bà trưởng phòng thì thầm. Hôm qua cũng chẳng có ai. Nhưng biết đâu đấy, và nếu có khách đến thật mà kính lại đầy bụi thì xấu hổ lắm.

![Hình 1. Ô cửa ở cuối hành lang. Tấm biển cho biết ô ấy dành cho ai.](figs/01-vi.svg)

Hai bạn đến đây vì số 28. Các ước nhỏ hơn của 28 cộng lại thành đúng 28, và Alice muốn biết còn ai làm được như vậy.

## Chiếc cân hai đĩa

Người thư ký ở quầy thứ hai cho hai bạn mượn chiếc cân. Vị khách ngồi vào đĩa bên trái. Đĩa bên phải để dành cho **các ước nhỏ hơn**, tức là mọi ước trừ chính số ấy. Rồi xem bên nào chìm xuống.

![Hình 2. Ba vị khách trên cân. Bên trái là con số, bên phải là các ước nhỏ hơn của số ấy.](figs/02-vi.svg)

| Vị khách | Các ước nhỏ hơn | Cộng lại | Tên gọi |
|---:|---|---:|---|
| 10 | 1, 2, 5 | 8 | thiếu hụt |
| 12 | 1, 2, 3, 4, 6 | 16 | phong phú |
| 6 | 1, 2, 3 | 6 | **hoàn hảo** |
| 28 | 1, 2, 4, 7, 14 | 28 | **hoàn hảo** |

Đĩa phải nhẹ hơn thì đó là **số thiếu hụt**. Đĩa phải nặng hơn thì đó là **số phong phú**. Hai đĩa ngang nhau thì đó là **số hoàn hảo**. Quầy thứ hai vốn cộng tất cả các ước, kể cả chính số ấy, nên nói theo tiếng của quầy này thì $n$ hoàn hảo khi $\sigma(n)=2n$.

## Bốn cái tên trên tường

Đến chiều, Oliver đã cân được vô số con số. Chiếc máy tính trong góc cân nốt những số còn lại cho đến mười nghìn, và chỉ có đúng bốn số hoàn hảo: 6, 28, 496 và 8128. Cậu viết chúng lên tường, số này dưới số kia, lùi lại một bước, và nhìn ra một quy luật.

Số thứ nhất có một chữ số, số thứ hai có hai, số thứ ba có ba, số thứ tư có bốn. Còn chữ số tận cùng là 6, 8, 6, 8, đều như hai bàn chân đang bước. Thế thì số hoàn hảo thứ năm phải có năm chữ số và tận cùng là 6. Oliver không đợi khách đến. Cậu đóng luôn một chiếc ghế.

::: {.verse}
**Chiếc ghế cho vị thứ năm**

| Cậu đóng xong chiếc ghế
| Dành cho khách thứ năm,
| Rồi ngồi bên bậc cửa
| Nghe tiếng bước xa xăm.
|
| "Ông đầu có một chữ,
| Ông thứ nhì có hai,
| Cứ thế mà đếm tới,
| Năm chữ, chẳng thể sai!"
|
| Tối mịt, khách mới đến,
| Chùi giày trước bậc thềm.
| Không năm mà tám chữ,
| Ghế nào ngồi cho êm?
|
| Khách bảo: "Ông em họ
| Mười chữ, đuôi giống tôi."
| Oliver nghe vậy
| Kéo ghế ra mà ngồi.
:::

| Thứ tự | Số hoàn hảo | Số chữ số | Chữ số tận cùng |
|---:|---:|---:|---:|
| 1 đến 4 | 6, 28, 496, 8128 | 1, 2, 3, 4 | 6, 8, 6, 8 |
| 5 | 33 550 336 | 8, không phải 5 | 6 |
| 6 | 8 589 869 056 | 10, không phải 6 | 6, không phải 8 |

Cả bốn số đều khớp, mà chẳng chứng tỏ được gì. Alice muốn biết lý do, nên cô bé mở va li ra xem.

## Trong va li hoàn hảo có gì?

| Số | Các khối 2 | Khối còn lại |
|---:|---|---|
| 6 | 2 | $3=4-1$ |
| 28 | 2, 2 | $7=8-1$ |
| 496 | 2, 2, 2, 2 | $31=32-1$ |
| 8128 | sáu khối | $127=128-1$ |

Vài khối 2, và đúng một số nguyên tố khác. Số nguyên tố ấy lần nào cũng kém một số trong dãy 2, 4, 8, 16, 32, ... đúng một đơn vị. Sao điều đó lại làm cân thăng bằng? Alice xếp các ước nhỏ hơn của 28 thành những thanh gỗ. Trước tiên là những ước không chứa 7: 1, 2 và 4. Sau đó là những ước có chứa 7: 7 và 14.

![Hình 3. Các thanh gỗ của 28. Ba thanh đầu dài tổng cộng 7. Mỗi thanh xám gộp tất cả những gì đã xếp trước đó, và ước tiếp theo dài đúng bằng thanh xám.](figs/03-vi.svg)

Ba thanh nhỏ dài tổng cộng $1+2+4=7$. Từ câu chuyện trước ta đã biết vì sao: tổng một hàng như thế luôn kém số kế tiếp của hàng một đơn vị, mà số kế tiếp là 8. Đúng lúc ấy ước 7 bước vào, dài bằng tất cả những gì đã xếp. Gộp lại là 14. Rồi ước 14 bước vào, lại dài bằng tất cả những gì đã xếp, gộp lại là 28. Mỗi ước mới làm độ dài tăng gấp đôi, và lần gấp đôi cuối cùng dừng lại ở chính vị khách.

Với 496 cũng vậy: $1+2+4+8+16=31$, rồi 31 bước vào, và cứ thế thành 62, 124, 248, 496. Số nguyên tố kia phải dài đúng bằng các thanh nhỏ gộp lại. Nếu các thanh nhỏ là $1,2,4,\ldots,2^{k-1}$, tức là $k$ thanh, thì tổng cộng dài $2^k-1$. Euclid, người Hy Lạp, đã viết công thức này hơn hai nghìn năm trước: nếu $2^k-1$ là số nguyên tố thì

$$2^{k-1}\cdot(2^k-1)\quad\text{là số hoàn hảo.}$$

## Chỗ dây chuyền bị đứt

Giữa 7 và 31 có một bước bị bỏ qua. Sau $1+2+4$ là $1+2+4+8=15$, và $8\cdot15=120$. Vậy 120 có hoàn hảo không? Dây chuyền chạy trơn tru: 15, 30, 60, 120. Oliver đặt lên cân, và đĩa bên phải đập đánh rầm xuống bàn.

![Hình 4. Các ước nhỏ hơn của 120. Riêng các thanh xám đã đủ 120. Các thanh cam có mặt chỉ vì 15 không phải số nguyên tố.](figs/04-vi.svg)

Các thanh của dây chuyền có đủ cả. Nhưng 15 là $3\cdot5$, nên từ va li còn xếp được thêm những túi khác: 3, 5, 6, 10 và cứ thế đến 40. Chúng góp thêm 120 nữa, và đĩa phải nặng gấp đôi đĩa trái. Một số nguyên tố thì không có túi nào nhỏ hơn, trừ túi 1. Vì thế khối thứ hai phải là số nguyên tố, không thì công thức hỏng.

Với những $k$ nào thì $2^k-1$ là số nguyên tố? Nếu $k$ là hợp số thì khỏi hy vọng. Với $k=6$, hàng 32, 16, 8, 4, 2, 1 chia được thành từng nhóm hai số. Mỗi nhóm là 3 nhân với một số nào đó, nên cả hàng cũng là 3 nhân với một số. Chia thành nhóm ba thì được 7 nhân với một số. Nói chung, nếu $k$ chia được thành các nhóm bằng nhau thì tổng của một nhóm là ước của cả hàng.

![Hình 5. Sáu con số chia thành nhóm. Vì 6 bằng 2 · 3 và bằng 3 · 2 nên 63 chia hết cho 3 và cho 7.](figs/05-vi.svg)

Có phải cứ $k$ nguyên tố thì $2^k-1$ cũng nguyên tố không? Oliver đã được chiếc ghế dạy cho một bài, nên lần này cậu thử trước đã.

![Hình 6. Các số k từ 2 đến 13, bên dưới là tích của k số 2 bớt đi 1. Có dấu kiểm là số nguyên tố.](figs/06-vi.svg)

Với 2, 3, 5 và 7 thì được, và đó là bốn cái tên trên tường. Với 11 thì không: $2^{11}-1=2047=23\cdot89$. Với 13 lại được, và cho ta vị khách có tám chữ số đi giày lấm bùn. Các số nguyên tố dạng $2^k-1$ gọi là **số nguyên tố Mersenne**. Mỗi số như thế dắt theo một số hoàn hảo.

## Không còn số chẵn nào khác

Liệu có một công thức khác cho số hoàn hảo chẵn không? Leonhard Euler đã chứng minh là không. Hãy bắt đầu với một trường hợp. Ta tìm số hoàn hảo có đúng hai khối 2 trong va li. Đó là số $4\cdot m$, với $m$ lẻ.

Vì $m$ lẻ nên 4 và $m$ lạ nhau, mà quầy thứ hai cho phép cắt thành hai số lạ nhau. Các ước 1, 2 và 4 có tổng là 7, nên tổng mọi ước của $4m$ là $7\cdot\sigma(m)$. Nếu số ấy hoàn hảo, tổng này phải bằng hai lần $4m$, tức là $7\cdot\sigma(m)=8\cdot m$. Vế trái chia hết cho 7. Mà 7 và 8 không có thừa số nguyên tố chung, nên 8 chẳng giúp được gì, và chính $m$ phải chia hết cho 7. Viết $m=7c$. Khi đó $\sigma(m)=8c$.

![Hình 7. Mọi túi của m gộp lại dài 8c. Riêng túi 7c và túi c đã lấp đầy.](figs/07-vi.svg)

Bây giờ hãy nhìn các túi của $m$. Một túi là chính $m=7c$, một túi khác là $c$. Riêng hai túi ấy đã thành $8c$, tức là hết cả tổng, nên không có túi thứ ba. Nhưng túi 1 thì lúc nào cũng có mặt. Thế nên $c$ phải là 1, và $m$ là 7. Số cần tìm là 28, ngoài ra không còn số nào khác có đúng hai khối 2.

Với ba khối 2 thì 7 và 8 đổi thành 15 và 16. Số 15 không phải số nguyên tố, nhưng 15 và 16 không có thừa số nguyên tố chung, vì hai số liền nhau thì không bao giờ có. Bởi vậy $m$ phải chia hết cho 15, và cũng như trên, hai túi $15c$ và $c$ lấp đầy đĩa cân. Ta được $c=1$ và $m=15$, ngoài túi 1 và túi 15 không còn túi nào. Nhưng thế thì 15 phải là số nguyên tố, mà 15 đâu phải. Vậy không có số hoàn hảo nào có đúng ba khối 2. Với số khối 2 khác thì $2^k-1$ và $2^k$ đứng vào chỗ của 7 và 8. Lần nào $m$ cũng là $2^k-1$ và chỉ có hai túi, nên phải là số nguyên tố. Công thức của Euclid cho ra tất cả các số hoàn hảo chẵn.

## Ô cửa sạch bóng

Còn các số lẻ? Người ta dễ nghĩ rằng số lẻ thì quá nhẹ, vì không có ước lớn $n/2$. Suốt một quãng dài đúng là thế. Mọi số lẻ đến 943 đều thiếu hụt. Rồi đến $945=3\cdot3\cdot3\cdot5\cdot7$, các ước nhỏ hơn nặng tới 975. Số lẻ có thể quá nhẹ, cũng có thể quá nặng. Có số lẻ nào vừa khít hay không thì chưa ai biết. Tính đến năm 2026, chưa ai tìm được một số hoàn hảo lẻ, cũng chưa ai chứng minh được là không có. Nếu có thì số ấy phải dài hơn 2200 chữ số. Nghe kể vậy, bà trưởng phòng gật đầu, rồi hà hơi lên mặt kính.

Cũng chưa ai biết các số hoàn hảo chẵn có bao giờ hết không. Mỗi số nguyên tố Mersenne cho một số, và đến cuối năm 2026 người ta biết 52 số nguyên tố như thế.

Các số nguyên tố Mersenne còn có ích theo cách riêng. Muốn thử xem một số có nguyên tố hay không, thì với các số dạng $2^k-1$ người ta thử nhanh hơn nhiều so với những số khác dài ngang như vậy. Vì thế số nguyên tố lớn nhất mà loài người biết là một trong những số ấy, và cuộc đi tìm số tiếp theo khiến máy tính của hàng nghìn tình nguyện viên thức thâu đêm.

## Con đường đã đi

![Hình 8. Từ chiếc cân đến ô cửa chưa ai từng dùng.](figs/08-vi.svg)

Chiều xuống, người thư ký quầy thứ hai vừa cất các thanh gỗ vừa ngân nga. Đó là một bài hát lao động, và ông hát thật khẽ cho đúng nội quy:

::: {.verse}
**Bài ca của chiếc cân**

| Một, hai, rồi bốn đứng hàng,
|     Bảy vào nằm cạnh, dài ngang cả ba.
| Gấp đôi, gấp nữa, thế là
|     Đòn cân đứng lặng, chẳng sa bên nào.
| Mười lăm hí hửng bước vào,
|     Ba, năm giấu túi, làm sao mà hay?
| Túi con đổ xuống tràn tay,
|     Đĩa cân rơi bịch, bụi bay ngang trời.
| Cuối nhà, ô cửa sáng ngời,
|     Bao năm vẫn đợi một người khách xa.
:::

Rồi ông gấp cuốn sổ của quầy thứ hai lại và mang vào một căn phòng phía sau chiếc cân. Qua khe cửa, Alice thấy những giá sách cao đến tận trần. Cuốn sổ được cắm vào khoảng trống giữa hai cuốn khác, mỏng hơn hẳn, và trông cả ba như người một nhà. Những cuốn sổ ấy từ đâu mà có?

## Bí mật toán học

> **Định nghĩa.** Số nguyên dương $n$ là **số hoàn hảo** nếu $\sigma(n)=2n$, **số phong phú** nếu $\sigma(n)>2n$, và **số thiếu hụt** nếu $\sigma(n)<2n$.
>
> **Định lý (Euclid và Euler).** Số chẵn $n$ là số hoàn hảo khi và chỉ khi
>
> $$n=2^{k-1}(2^k-1)\quad\text{và }2^k-1\text{ là số nguyên tố.}$$
>
> **Số nguyên tố Mersenne.** Nếu $2^k-1$ là số nguyên tố thì $k$ là số nguyên tố. Điều ngược lại sai: $2^{11}-1=23\cdot89$.
>
> **Câu hỏi còn mở (2026).** Có số hoàn hảo lẻ không? Có vô hạn số nguyên tố Mersenne không?

Cách đọc: $\sigma(n)$ là tổng mọi ước của $n$, kể cả chính $n$, nên phần nằm trên đĩa phải là $\sigma(n)-n$. "Khi và chỉ khi" nói hai điều: số nào có dạng này cũng hoàn hảo, và số hoàn hảo chẵn nào cũng có dạng này. Điều ngược lại của một câu là câu ấy với hai vế đổi chỗ cho nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hoàn hảo, phong phú, thiếu hụt | Ba chiếc cân | Xếp loại các số theo ước |
| Công thức của Euclid | Thanh mới dài bằng mọi thanh trước đó | Tạo ra số hoàn hảo |
| Cần một số nguyên tố | Các thanh cam của 120 | Biết khi nào công thức hỏng |
| $k$ phải là số nguyên tố | Sáu con số chia nhóm đều | Khỏi thử những số vô ích |
| Định lý Euler | Hai túi lấp đầy đĩa cân | Biết rằng không sót số chẵn nào |
| Số hoàn hảo lẻ | Ô cửa sạch bóng | Nhớ điều chưa ai biết |

## Thử nghĩ xem

1. Các số 2, 4, 8, 16, 32 không bao giờ hoàn hảo. Đĩa bên phải còn thiếu bao nhiêu, và vì sao lần nào cũng thiếu chừng ấy?
2. Hãy cân 12, 18, 24 và 30. Đó đều là các bội của 6 lớn hơn 6. Vì sao số nào cũng quá nặng?
3. Với $k=9$, hãy tìm một ước của $2^9-1=511$ mà không phải thử lần lượt từng số.

::: {.answers}
**Lời giải.** 1. Luôn thiếu 1. Các ước nhỏ hơn của 32 có tổng $1+2+4+8+16=31$, và một hàng như thế luôn kém số kế tiếp một đơn vị. 2. Nếu $n=6c$ thì $n/2$, $n/3$ và $n/6$ là các ước nhỏ hơn của $n$, mà $\frac12+\frac13+\frac16=1$, nên riêng ba ước này đã đủ $n$. Vì $c$ lớn hơn 1, ước 1 là một ước khác nữa, và đĩa cân chìm xuống. 3. 9 gồm ba nhóm ba, nên tổng của một nhóm, $4+2+1=7$, là ước của 511. Quả thật $511=7\cdot73$.
:::

## Ghi chú lịch sử

**Mười cái miệng và ba hàm răng.** Vào khoảng năm 100, Nicomachus ở Gerasa viết một cuốn sách về các con số. Với ông, số phong phú giống một con vật có mười cái miệng hoặc chín cái môi và ba hàm răng, còn số thiếu hụt giống con vật một mắt. Các số hoàn hảo đứng ở giữa, nơi ông thấy có đức hạnh và cái đẹp. Ông còn nói, không kèm chứng minh nào, rằng các số hoàn hảo lần lượt tận cùng bằng 6 và 8, và ứng với mỗi số chữ số thì có đúng một số hoàn hảo. Ông biết bốn số. Suốt nhiều thế kỷ, người ta tin lời ông. Khoảng 400 năm trước đó, Euclid đã chứng minh những điều ông viết về số hoàn hảo.

*Nguồn: MacTutor History of Mathematics, J. J. O'Connor và E. F. Robertson, "Perfect numbers".*

**Số nguyên tố có 41 024 320 chữ số.** Ngày 12 tháng 10 năm 2024, một máy tính của dự án tìm kiếm GIMPS tìm ra số nguyên tố $2^{136279841}-1$. Người đứng sau là Luke Durant. Suốt 28 năm trước đó, các số nguyên tố lớn nhất đều do máy tính cá nhân bình thường tìm ra. Số này thì do bộ xử lý đồ họa tìm ra. Đi kèm với số ấy là một số hoàn hảo dài hơn 82 triệu chữ số.

*Nguồn: Great Internet Mersenne Prime Search, "52nd Known Mersenne Prime Discovered", 21 tháng 10 năm 2024, và "List of Known Mersenne Prime Numbers"; P. Ochem, "Odd perfect numbers", LIRMM, về chặn 2200 chữ số.*
