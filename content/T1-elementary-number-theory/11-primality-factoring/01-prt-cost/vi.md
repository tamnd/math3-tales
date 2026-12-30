---
title: Một phép nhân giá bao nhiêu
form: 2
quote: "Bước đầu tiên tôi không lấy tiền. Tôi chỉ tính tiền mười nghìn bước đi theo sau thôi."
by: "Bác gác cửa, nói về bảng giá của mình"
---

Trên sườn đồi có một cánh cửa. Chỗ người ta vẫn khoét lỗ khóa thì cửa này mang một con số: $2\,021\,027$. Bên dưới gắn tấm biển đồng: *Nếu ta là số nguyên tố, hãy gõ cửa. Nếu không, hãy nói cho ta nghe phần nhỏ hơn trong hai phần của ta. Mỗi tối ta chỉ nghe một câu trả lời.* Cạnh cửa, một bác gác cửa ngồi trên chiếc ghế bếp. Bác bảo trong lòng đồi là xưởng làm khóa, mà cửa xưởng khóa lại dùng lỗ khóa thường thì khác nào đem hàng nhà ra khoe.

Cô bé Alice và cậu Oliver nhìn con số, còn con số chẳng nhìn ai. Số nguyên tố là số lớn hơn $1$ và chỉ chia hết cho $1$ và cho chính số đó. Con số này có thể là số nguyên tố, cũng có thể là tích của hai số nhỏ hơn mà giấu không nói. Trả lời sai thì mất đứt một buổi tối. Mà chọn phải cách tính chậm thì cũng mất toi mấy buổi. Vậy nên trước khi bắt tay vào việc, hai bạn muốn hỏi giá từng cách.

Làm sao biết một phép tính tốn bao nhiêu công khi ta còn chưa tính?

![Hình 1. Cánh cửa, con số trên cửa và bác gác cửa. Tấm biển cho trả lời mỗi tối một lần.](figs/01-vi.svg)

## Bảng giá tính theo bước nhỏ

Cái gì bác gác cửa cũng có bảng giá, nên chuyện này bác cũng có. Đơn vị duy nhất trong bảng là **bước nhỏ**: nhân hoặc cộng hai chữ số, và nhớ phần phải nhớ. Việc ấy ai cũng làm được. Máy cũng làm được, chỉ khác là máy không thở dài.

Cộng hai số có $7$ chữ số thì đi dọc hàng số một lượt, tốn chừng $7$ bước nhỏ. Còn khi nhân, mỗi chữ số của số này phải gặp đủ mọi chữ số của số kia. Cứ mỗi lần gặp lát một viên gạch, ta được một cái sân vuông gồm $7\times7=49$ viên.

Oliver hỏi giá cho những số dài gấp đôi. Cậu bảo dài gấp đôi thì công gấp đôi chứ gì. Với phép cộng thì cậu đúng. Nhưng cái sân kia dài gấp đôi, mà cũng rộng gấp đôi.

![Hình 2. Mỗi viên gạch là một lần hai chữ số gặp nhau. Cái sân cho 14 chữ số chứa vừa bốn cái sân cho 7 chữ số.](figs/02-vi.svg)

Nhìn mấy viên gạch là hiểu vì sao giá tùy vào **độ dài** của số chứ không tùy vào độ lớn. Số có $14$ chữ số lớn gấp chục triệu lần số có $7$ chữ số, vậy mà sân chỉ rộng gấp bốn. Vùng đồi này có hẳn một quy định về chuyện đó, bác gác cửa treo ngay phía trên ghế: *ở đây số to đến mấy cũng chẳng dọa được ai*.

## Chiếc thang bình phương

Ở vùng này người ta hay cần đến lũy thừa, chẳng hạn $3^{13}$, nhưng chỉ cần phần còn lại khi đem chia cho một số $n$. Ta viết $a\equiv b\pmod n$, đọc là "a đồng dư với b modulo n", khi $a$ và $b$ có cùng số dư. Các số dư ngồi quanh một chiếc bàn tròn có $n$ chỗ. Nhân xong, ta đưa ngay tích về đúng chỗ, khỏi phải kéo cả con số dài lê thê đi theo.

Oliver định nhân với $3$ hết lần này đến lần khác, mất $12$ phép nhân. Alice thì bình phương. Mỗi lần bình phương, số mũ tăng gấp đôi: từ $3^1$ lên $3^2$, lên $3^4$, lên $3^8$. Rồi cô chọn những bậc cần dùng, vì $13=8+4+1$.

| Bậc thang | $3^1$ | $3^2$ | $3^4$ | $3^8$ |
|---|---:|---:|---:|---:|
| Số dư modulo $101$ | 3 | 9 | 81 | 97 |
| Có cần cho $13$ không? | có | không | có | có |

$$97\cdot81\equiv80,\qquad 80\cdot3=240\equiv38\pmod{101}$$

Vậy $3^{13}$ chia cho $101$ dư $38$. Alice bình phương ba lần, nhân thêm hai lần, tất cả là năm phép nhân. Bản thân $3^{13}$ bằng $1\,594\,323$, nhưng số ấy chưa hề phải ló mặt ra. Cô đưa từng tích về chỗ rồi mới nhân tiếp, nên số dư nào cũng nhỏ hơn $101$. Cách leo thang này tên là **bình phương liên tiếp**.

![Hình 3. Hai cách đi tới số mũ 13. Hàng dưới đi từng bước đều nhau. Hàng trên, mỗi mũi tên làm số mũ gấp đôi, và những bậc màu cam là những bậc Alice cần.](figs/03-vi.svg)

Số mũ càng lớn thì càng lời. Mỗi bậc mới đưa ta đi xa gấp đôi, nên lên hai mươi bậc là đã qua mốc một triệu. Lấy số mũ $2\,021\,026$, tức con số trên cửa bớt đi một. Ta cần $20$ lần bình phương và nhiều nhất chừng ấy phép nhân thêm. Ở đây phải nhân thêm $11$ lần, vậy cả thảy $31$ phép nhân. Mỗi phép nhân lát $49$ viên gạch, tìm số dư tốn thêm khoảng $49$ bước nữa, thành ra $31\cdot98=3038$ bước nhỏ. Mỗi bước ba giây, mỗi tối ba tiếng, thì trước giờ đi ngủ Alice làm được $3600$ bước. Một lũy thừa vừa gọn trong một buổi tối.

Lũy thừa ấy cho biết điều gì về cánh cửa thì chưa ai nói. Nhưng giá của nó thì hai bạn biết rồi.

## Cách tìm thật thà

Cách thứ hai chẳng cần mưu mẹo. Cứ đem số ấy chia cho $2$, cho $3$, cho $5$, cho $7$, cứ thế mà chia xem lần nào hết. Đó là **phép chia thử**. Cách này ít ra cũng có điểm dừng: nếu $n=a\cdot b$ thì phần nhỏ hơn không vượt quá $\sqrt n$. Bởi nếu cả hai phần cùng lớn hơn $\sqrt n$ thì tích của chúng đã lớn hơn $n$ mất rồi.

![Hình 4. Các ước của 36 đi thành từng cặp, hai số trong một cặp nắm tay nhau qua số 6. Vì vậy đi tìm từ bên trái thì tới căn bậc hai là dừng được.](figs/04-vi.svg)

Căn bậc hai của số trên cửa lớn hơn $1421$ một chút. Số ấy lẻ nên chỉ có thể chia hết cho số lẻ, mà từ $3$ đến $1421$ có $710$ số lẻ. Mỗi phép chia tốn nhiều nhất $16$ bước nhỏ, vậy tìm hết cũng chỉ tới $710\cdot16=11\,360$ bước, hơn ba buổi tối một chút. Giá ấy chán thật, nhưng còn trả nổi.

Chính Oliver hỏi xem cánh cửa lớn hơn thì có tệ hơn nhiều không. Bác gác cửa bèn xoay lưng ghế lại. Trên lưng ghế có người sơn một số $30$ chữ số, số của một cánh cửa cũ chưa ai mở được. Oliver ngẫm nghĩ. Chỉ phải tìm tới căn bậc hai, mà căn của số $30$ chữ số thì có $15$ chữ số thôi. Số chữ số còn một nửa thì công cũng còn một nửa, cậu bảo, mà mười lăm thì có là bao. Cậu đi lấy ghế, lấy phích trà, rồi bắt đầu từ số $3$.

::: {.verse}
**Buổi tối của Oliver**

| Mang theo ghế, bút, bình trà,
|     Thêm hai cái bánh thế là đủ no.
| Số ba, số bảy, thử dò,
|     Trăng lên chẳng số nào cho chia đều.
| Trà trong bình chẳng còn nhiều,
|     Bốn mươi triệu tuổi còn liều thử thêm.
:::

Bài thơ nói thế là còn nhẹ. Dưới một số $15$ chữ số có thể có tới $500$ triệu triệu số lẻ. Cứ ba giây chia một lần thì mất hơn bốn mươi bảy triệu năm, mà cái phích lại là phích nhỏ. Một nửa số chữ số không phải là một nửa công việc. Công tìm nhiều hay ít là do căn bậc hai *lớn* cỡ nào, không phải do căn ấy *dài* mấy chữ số. Con số thêm hai chữ số thì căn thêm một chữ số, và số ước phải thử tăng gấp mười.

Chỉ thử các số nguyên tố thôi thì cũng không đỡ được mấy. Với cánh cửa này, từ $2$ đến $1421$ có $223$ số nguyên tố, thay cho $710$ số lẻ, nên ba buổi tối thì bớt được hai. Nhưng chỉ cần con số trên cửa thêm hai chữ số là món lời ấy bay sạch.

## Khi con số dài thêm

Giờ có thể xếp bốn giá vào một bảng. Bảng này trả lời câu hỏi: con số dài gấp đôi, từ $7$ lên $14$ chữ số, thì mỗi giá tăng ra sao?

| Công việc | Số có $7$ chữ số | Số có $14$ chữ số | Tăng khoảng |
|---|---:|---:|---:|
| Một phép cộng | 7 | 14 | 2 lần |
| Một phép nhân | 49 | 196 | 4 lần |
| Một lũy thừa modulo $n$, nhiều nhất | 4704 | 36 848 | 8 lần |
| Chia thử, số ước lẻ | 1580 | 5 000 000 | 3165 lần |

Hàng thứ ba có lý do, và lý do ấy đáng xem lại. Số dài gấp đôi thì cần gấp đôi số phép nhân, mỗi phép nhân lại đắt gấp bốn, mà $2\cdot4=8$. Hàng cuối thì không hiền như thế. Lên $28$ chữ số, hàng ấy còn tăng thêm chục triệu lần nữa.

"Vậy thì phải có cái máy nhanh hơn," Oliver nói. Phích trà của cậu đã cạn.

Thì cho cậu một cái. Máy này mỗi giây làm được một tỉ bước nhỏ. Ta còn rộng rãi quá mức, cho máy làm trọn một phép chia chỉ trong một bước.

| Số chữ số | Một lũy thừa, nhiều nhất | Chia thử, nhiều nhất |
|---|---:|---:|
| 20 | 0,0001 giây | 5 giây |
| 30 | 0,0004 giây | 6 ngày |
| 40 | 0,0009 giây | 1600 năm |
| 50 | 0,0017 giây | 160 triệu năm |
| 600 | 3 giây | số năm viết ra dài 284 chữ số |

![Hình 5. Thời gian của hai cách trên cùng một máy. Lên một vạch là lâu gấp mười. Đường xanh gần như nằm ngang, đường cam leo mãi không nghỉ.](figs/05-vi.svg)

Máy nhanh thêm một nghìn lần thì phép chia thử được lời sáu chữ số: cũng chừng ấy thời gian, trước tới $30$ chữ số thì nay tới $36$. Lũy thừa lời hơn nhiều, vì số dài gấp mười cũng chỉ làm lũy thừa đắt lên khoảng một nghìn lần. Biếu cách chậm một cái máy nhanh thì chẳng mấy chốc nó lại chậm như cũ.

Cũng đừng trách oan phép chia thử. Chỉ khi rủi nhất mới tốn ngần ấy thời gian. Số nào chia hết cho $3$ thì một giây là xong, và người khôn bao giờ cũng thử vài số nguyên tố nhỏ trước đã.

## Một viên gạch miễn phí

Còn cái sân vuông kia, đó có phải là giá thấp nhất của phép nhân không? Trông thì chữ số nào cũng phải gặp đủ mọi chữ số bên kia. Nhưng hãy xem $23\cdot14$. Bốn góc là $2\cdot1$, $2\cdot4$, $3\cdot1$ và $3\cdot4$. Hai góc ở giữa thì ta chỉ cần tổng của chúng, $8+3=11$.

![Hình 6. Tích 23 · 14 với bốn viên gạch. Hai viên màu cam chỉ cần dùng dưới dạng tổng, và một phép nhân cho luôn cả hai.](figs/06-vi.svg)

Mà tổng ấy chỉ tốn một phép nhân. Tính $(2+3)\cdot(1+4)=25$. Trong đó có đủ cả bốn góc. Bỏ đi hai góc đã biết là $2$ và $12$, còn lại $11$. Vậy $23\cdot14=200+110+12=322$, dùng ba phép nhân thay cho bốn, bù lại phải cộng trừ thêm mấy lần. Một viên gạch được miễn phí. Nếu mỗi phần không phải là một chữ số mà là cả một số dài, ta lại tiết kiệm được lần nữa bên trong từng phần, rồi lần nữa. Với số $1024$ chữ số, $1\,048\,576$ viên gạch rút còn $59\,049$. Với số ngắn thì các phép cộng thêm ăn hết phần tiết kiệm, nên bảng giá của bác gác cửa vẫn để như cũ.

## Con đường đã đi

![Hình 7. Từ một bước nhỏ đến việc chọn cách làm.](figs/07-vi.svg)

::: {.verse}
**Bảng giá**

| Cộng thì một lượt là xong,
|     Nhân thì lát gạch kín phòng hai bên.
| Gấp đôi số mũ mà lên,
|     Lên hai mươi bậc đã trên đỉnh rồi.
| Dò từng ước số ai ơi,
|     Thêm hai chữ số, than ôi, gấp mười.
:::

Vậy là hai bạn đã có kế hoạch cho mấy buổi tối tới. $710$ phép chia kia cứ để đó, mai hay mốt chúng vẫn còn. Tối nay thì mua một lũy thừa, giá $31$ phép nhân. Bác gác cửa gấp bảng giá lại rồi nói một câu lạ tai: ngày nào bác cũng làm việc ấy, và chỉ nhìn một lũy thừa là bác biết khối chuyện về một con số, tuy cả đời bác chưa tìm ra một ước nào. Một lũy thừa thì biết được gì về con số mà lũy thừa ấy không chia hết?

## Bí mật toán học

> Ta đếm **phép toán trên chữ số**: một lần nhân hoặc cộng hai chữ số, kể cả phần nhớ. Giả sử $n$ có $k$ chữ số, còn $a$ và $b$ nhỏ hơn $n$. Theo các cách tính thông thường, số bước
>
> của một phép cộng tỉ lệ với $k$, còn của việc tìm số dư của $a\cdot b$ modulo $n$ thì tỉ lệ với $k^2$.
>
> **Bình phương liên tiếp** tìm số dư của $a^e$ modulo $n$ bằng nhiều nhất $2\log_2e$ phép nhân. Khi $e<n$, số bước tỉ lệ với $k^3$.
>
> **Phép chia thử:** hợp số $n$ có một ước nguyên tố $p\le\sqrt n$. Trong trường hợp xấu nhất phải chia khoảng $\frac12\sqrt n\approx\frac12\cdot10^{k/2}$ lần cho các số lẻ.

Cách đọc các ký hiệu: $\log_2e$ là số lần phải nhân đôi, bắt đầu từ $1$, để tới được $e$. "Tỉ lệ với $k^3$" ở đây nghĩa là không quá một số cố định nhân với $k^3$; số cố định ấy tùy cách ta đếm chứ không phụ thuộc vào $n$. Giá kiểu $k^3$, với số mũ cố định, gọi là **đa thức**. Giá kiểu $10^{k/2}$, với độ dài nằm trên số mũ, gọi là **hàm mũ**. Khi số đủ dài, giá kiểu thứ hai vượt mọi giá kiểu thứ nhất.

Phép nhân hai số nguyên có thể rẻ hơn $k^2$. Nếu cứ cắt đôi mãi như đã làm với $23\cdot14$ thì số bước tỉ lệ với $k^{1{,}585}$. Số $1{,}585$ là $\log_23$, vì mỗi lần cắt sinh ra ba phép nhân dài bằng một nửa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ dài, không phải độ lớn | Bốn cái sân gạch nằm trong một cái sân lớn | Biết giá nào tăng và tăng nhanh cỡ nào |
| Bình phương liên tiếp | Thang gấp đôi, có vài bậc màu cam | Tìm số dư của một lũy thừa khổng lồ |
| Lấy số dư sau mỗi lần nhân | Một chỗ ngồi bên bàn tròn có $n$ chỗ | Giữ cho các số luôn ngắn |
| Dừng ở căn bậc hai | Hai số nắm tay nhau qua số $6$ | Kết thúc sớm nhất việc chia thử |
| Hai kiểu tăng | Một đường nằm ngang, một đường dốc | Chọn cách làm trước khi chọn máy |
| Ba phép nhân thay bốn | Một viên gạch miễn phí | Nhân các số dài cho đỡ tốn |

## Thử nghĩ xem

1. Muốn tìm $3^{16}$ modulo $101$, Alice cần mấy phép nhân? Còn $3^{15}$ thì sao? Vì sao số mũ nhỏ hơn lại tốn hơn?
2. Xưởng khóa cần một cánh cửa mới có $7$ chữ số, sao cho phép chia thử phải làm lâu nhất. Hai phần nguyên tố của số ấy nên gần bằng nhau, hay nên có một phần thật nhỏ?
3. Máy nhanh thêm một triệu lần. Cùng một thời gian thì phép chia thử tới thêm được mấy chữ số? Nếu máy chỉ nhanh thêm một trăm lần thì sao?

::: {.answers}
**Lời giải.** 1. Với $16$ thì bình phương $4$ lần là xong, vậy $4$ phép nhân. Với $15=8+4+2+1$ phải bình phương $3$ lần rồi nhân thêm $3$ lần, thành $6$. Tốn nhiều hay ít là do cần dùng bao nhiêu bậc thang, không chỉ do số mũ lớn hay nhỏ. 2. Gần bằng nhau. Phép chia thử dừng ở phần nhỏ hơn, và phần ấy lớn nhất khi cả hai phần ở gần căn bậc hai. Cửa nào có một phần là $7$ thì chia ba lần đã mở. 3. Một triệu là căn bậc hai của $10^{12}$, nên được thêm $12$ chữ số. Một trăm là căn bậc hai của $10^4$, nên được thêm $4$ chữ số.
:::

## Ghi chú lịch sử

**Một tuần mùa thu.** Cái sân vuông có phải là giá thấp nhất của phép nhân không? Năm 1956, nhà toán học Andrei Kolmogorov đoán là phải, vì loài người nhân như thế đã hàng nghìn năm, có cách hay hơn thì hẳn đã có người tìm ra. Mùa thu năm 1960 ông nhắc lại điều ấy trong một xê-mi-na ở Đại học Moskva. Anatoly Karatsuba ngồi nghe và muốn chứng minh. Trong vòng một tuần, ông tìm ra điều ngược lại: một cách nhân tốn ít bước hơn, với số mũ khoảng $1{,}585$. Kolmogorov tự mình kể lại cách ấy cho mọi người, và xê-mi-na chấm dứt luôn từ đó. Năm 1962, ông viết một bài ngắn về phương pháp này rồi cho in dưới tên Karatsuba và Yuri Ofman. Đến khi được đưa mấy bản in, Karatsuba mới biết là có bài báo. Cái giá xưa nay ai cũng trả chưa chắc đã là giá thấp nhất.

*Nguồn: A. A. Karatsuba, "The Complexity of Computations", Proceedings of the Steklov Institute of Mathematics 211 (1995), trang 169 đến 183.*
