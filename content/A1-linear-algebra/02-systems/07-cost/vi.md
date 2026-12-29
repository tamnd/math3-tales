---
title: Cuộc thi giữa hai người tính toán
form: 2
---

Oliver nghĩ rằng việc nhiều gấp đôi thì làm lâu gấp đôi, mà cậu vốn hào phóng, nên cậu cho Alice đúng gấp đôi thời gian.

Giáo sư đã soạn sẵn hai chồng phương trình. Chồng của Oliver có mười phương trình với mười ẩn. Chồng của Alice có hai mươi phương trình với hai mươi ẩn. Chỗ nào cũng có một con số, và chẳng con số nào dễ chịu. Ngày ấy chưa có máy tính, muốn tính thì phải có **người tính toán**. Mỗi người được phát một cây bút chì nhọn và một đĩa bánh quy.

Luật chơi đặt ra rất nhanh. Một **bước** là một phép cộng, trừ, nhân hoặc chia. Mỗi người làm mười bước một phút. Khi Oliver xong thì xem đồng hồ. Alice thắng nếu cô không dùng quá gấp đôi thời gian ấy.

Ai cũng thấy thế là công bằng, chỉ trừ cái đồng hồ.

## Đếm trước khi tính

Alice chưa tính ngay. Cô đếm đã, và bắt đầu với một chồng thật nhỏ: hai phương trình hai ẩn.

Muốn tạo ra một số không, cô cần một phép chia để có số nhân. Tiếp đó là một phép nhân và một phép trừ cho số kế bên trong hàng, rồi thêm một nhân một trừ nữa cho vế phải. Cả thảy $5$ bước. Thế ngược cần thêm $4$ bước. Tổng cộng là $9$.

Với ba phương trình thì thành $28$. Riêng ẩn thứ nhất đã phải khử ở hai hàng, mà hàng nào cũng dài hơn trước. Số phương trình còn chưa gấp đôi mà công việc đã gấp ba.

| Số phương trình | Khử | Thế ngược | Tổng cộng | Mười bước một phút thì mất |
|---:|---:|---:|---:|---|
| 2 | 5 | 4 | 9 | gần một phút |
| 3 | 19 | 9 | 28 | chừng 3 phút |
| 10 | 705 | 100 | 805 | 80 phút rưỡi |
| 20 | 5.510 | 400 | 5.910 | 9 giờ 51 phút |

![Hình 1. Số bước với 10 và với 20 phương trình. Đoạn ngắn ở cuối mỗi thanh là phần thế ngược.](figs/01-vi.svg)

Alice nhìn hàng cuối, rồi nhìn đĩa bánh quy. Gấp đôi thời gian của Oliver là $161$ phút. Cô thì cần gần mười tiếng.

## Tòa tháp gạch

Vì sao số bước tăng nhanh đến thế? Giáo sư không mang theo bảng, nhưng trong bếp có một thùng gạch lát.

Với mười phương trình, phần tử trụ đầu tiên làm thay đổi mọi hàng bên dưới, và trong mỗi hàng là mọi số ở bên phải nó. Đó là một hình vuông chín nhân chín con số. Thế là ông xếp một hình vuông $9\times9$ viên gạch. Phần tử trụ thứ hai bớt được một hàng và một cột, nên ông xếp chồng lên một hình vuông $8\times8$. Rồi đến $7\times7$, cứ thế cho đến khi chỉ còn một viên. Công việc khử là một tòa tháp.

![Hình 2. Mỗi phần tử trụ làm thay đổi một hình vuông các con số, hình sau nhỏ hơn hình trước. Chồng lại thì thành tòa tháp.](figs/02-vi.svg)

Khi tháp đủ lớn và ta bỏ qua những bậc nhỏ, nó là một hình chóp. Thể tích hình chóp bằng một phần ba cái hộp có cùng đáy và cùng chiều cao. Hộp ấy dài $n$, rộng $n$, cao $n$, chứa $n^3=n\cdot n\cdot n$ viên gạch, nên tháp có khoảng $\tfrac13n^3$ viên. Mỗi viên tốn hai bước, một nhân và một trừ. Vậy phép khử cần khoảng

$$\tfrac23\,n^3\ \text{bước}.$$

Ta đã bỏ qua các phép chia, vế phải và phần thế ngược. Những thứ này chỉ là vài lớp phẳng, mỗi lớp cỡ một hình vuông. Khi $n$ lớn, chúng chẳng đáng kể.

Bây giờ ta thấy gấp đôi thì chuyện gì xảy ra. Tháp dài gấp đôi, rộng gấp đôi, và cao cũng gấp đôi. Vậy số gạch không phải gấp đôi mà gấp $2\cdot2\cdot2=8$ lần. Với chồng nhỏ thì hệ số này bé hơn một chút, vì các lớp phẳng còn đáng kể: từ $805$ lên $5.910$ là khoảng $7{,}3$ lần.

![Hình 3. Tăng gấp đôi chiều dài, chiều rộng và chiều cao thì hộp lớn chứa được tám hộp nhỏ.](figs/03-vi.svg)

::: {.verse}
**Gấp đôi**

| Khách đông thêm gấp đôi rồi,
| Nhà ta nấu gấp đôi nồi là xong.
| Ẩn đông cũng gấp đôi, trông
| Tưởng hai lần việc, hóa không phải hai.
| Hàng nào cũng gấp đôi dài,
| Số hàng, số lượt, cả hai gấp cùng.
| Ba lần gấp ấy nhân chung,
| Tám phần công việc, xin đừng nghỉ trưa.
:::

## Chồng thứ hai thì rẻ

Đã tám mươi phút, Oliver vẫn đang tính, còn Alice vẫn đang khử ẩn thứ nhất. Giáo sư mang vào cho cô một tờ mới. Hai mươi phương trình trên đó vẫn y như cũ, chỉ các số ở vế phải là khác. Ông bảo đằng nào cô cũng đang ngồi đấy, hay là làm luôn tờ này.

Cô không ném bánh quy vào ông, vì cô đã hiểu tòa tháp. Tháp là việc của vế trái. Ai đã ghi lại các số nhân thì không phải xây lại tháp. Với một vế phải mới, ta chỉ làm lại những gì xảy ra với *một* cột bên phải, rồi thế ngược. Với $20$ phương trình, việc này tốn $780$ bước chứ không phải $5.910$.

Điều này có ích mỗi khi vẫn cái cân ấy mà phải cân nhiều đơn hàng. Cây cầu vẫn là cây cầu cũ, chỉ có xe tải trên cầu là thay đổi.

## Đừng động đến các số không

Thế còn bà kỹ sư với một trăm nghìn đường ống thì sao? Tính theo tòa tháp thì cần khoảng $667$ triệu triệu bước. Một cái máy làm được một tỷ bước mỗi giây cũng phải chạy hơn bảy ngày.

Nhưng bảng của bà kỹ sư gần như trống trơn. Mỗi quảng trường chỉ gặp vài đường ống. Mọi chỗ khác trong hàng đều là $0$, mà số không nằm dưới phần tử trụ thì chẳng tốn công, vì nó đã là số không rồi. Bảng như thế gọi là **thưa**. Hãy lấy một con phố dài, trong đó mỗi nhà chỉ nối với hai nhà bên cạnh. Mỗi phần tử trụ chỉ gặp đúng một hàng ở dưới, và trong hàng ấy chỉ một con số cùng vế phải thay đổi. Phố có một trăm nghìn nhà thì cần $799.993$ bước. Máy làm xong trong chưa đến một phần nghìn giây.

Có một điều phải coi chừng. Trong lúc khử, một chỗ đang là số không có thể bị lấp bởi một số khác không. Hiện tượng này gọi là **lấp đầy**. Giả sử có một ngôi nhà ở giữa ngôi sao, nối với tất cả các nhà khác. Nếu khử ngôi nhà ấy trước thì hàng của nó bị trừ vào mọi hàng, và cả bảng bị lấp kín. Nếu để nó lại sau cùng thì số không nào vẫn là số không ấy. Hai lần vẫn là những phương trình như nhau, chỉ khác thứ tự.

![Hình 4. Cùng một ngôi sao với sáu ẩn. Khử nhà ở giữa trước thì cả 36 ô bị lấp kín. Để nó lại sau cùng thì vẫn chỉ có 16 ô.](figs/04-vi.svg)

## Ba chữ số

Rồi giáo sư muốn xem hai người cẩn thận đến đâu. Ông đưa thêm cho Oliver hai phương trình nhỏ.

$$0{,}0001\,x+y=1,\qquad x+y=2.$$

Oliver đang vội, nên số nào cậu cũng chỉ giữ ba chữ số đầu. Làm thế gọi là **làm tròn**. Máy tính nào cũng làm tròn, chỉ là giữ được nhiều chữ số hơn. Phần tử trụ là $0{,}0001$, nên số nhân là $10.000$. Ở hàng hai cậu được $-9.999\,y=-9.998$. Giữ ba chữ số thì cả hai số đều thành $-10.000$. Vậy $y=1$. Thay vào phương trình đầu, cậu được $0{,}0001\,x=0$, tức là $x=0$.

Cậu thử vào phương trình thứ hai: $0+1=2$. Có vội đến mấy cũng khó mà tin được.

Alice thì đổi hai hàng cho nhau trước. Lúc này phần tử trụ là $1$, số nhân chỉ là $0{,}0001$. Ở hàng hai cô được $0{,}9999\,y=0{,}9998$, giữ ba chữ số thì thành $1{,}00\,y=1{,}00$, nên $y=1$ và $x=1$. Đáp số chính xác là $x=1{,}00010\ldots$ và $y=0{,}99989\ldots$ Tính đến ba chữ số thì cô đúng.

![Hình 5. Phần tử trụ nhỏ cho số nhân lớn, và các số nhỏ ở hàng kia bị mất khi làm tròn.](figs/05-vi.svg)

Hai người làm tròn theo cùng một cách. Nhưng khi Oliver nhân với $10.000$, hàng thứ nhất trở nên lớn đến nỗi các số của hàng thứ hai chìm mất bên cạnh nó. Số $2$ ở vế phải biến đi đâu không còn dấu vết. Cũng như đem cân một lá thư chung với một con ngựa.

Từ đó có quy tắc. Phần tử trụ không được bằng $0$, điều ấy ta đã biết. Nhưng nó cũng không nên quá bé khi bên dưới có số lớn hơn. Trước mỗi bước, ta nhìn dọc xuống cột, chọn số cách $0$ xa nhất, và đổi hàng của nó lên trên. Khi ấy không số nhân nào lớn hơn $1$ hay nhỏ hơn $-1$. Cách làm này gọi là **chọn phần tử trụ**.

## Hai nét bút chì

Không phải chuyện gì cũng chữa được bằng cách ấy. Trên tờ cuối cùng có hai phương trình:

$$x+y=2,\qquad x+1{,}01\,y=2{,}01.$$

Đáp số là $x=1$, $y=1$. Rồi giáo sư sửa số cuối từ $2{,}01$ thành $2{,}02$. Cân nhà bếp thì không ai nhận ra được chênh lệch ấy. Vậy mà đáp số bây giờ là $x=0$, $y=2$.

Không ai tính sai cả. Hai phương trình là hai đường thẳng, và hai đường này gần như chạy sát nhau. Một đường chỉ xê dịch bằng sợi tóc là chỗ chúng cắt nhau đã chạy đi rất xa. Hệ như thế gọi là hệ có **điều kiện xấu**. Đổi hàng không giúp gì, cẩn thận cũng không giúp gì, vì lỗi nằm ở câu hỏi chứ không nằm ở phép tính. Phải hỏi câu khác: xếp vào các bao những lượng hàng thật khác nhau, rồi cân lại.

![Hình 6. Bên trái, hai đường cắt nhau dốc: xê dịch một chút, điểm cắt chỉ nhích một chút. Bên phải, hai đường gần song song: cũng xê dịch chừng ấy, điểm cắt chạy đi xa.](figs/06-vi.svg)

| Chuyện không hay | Nhận ra bằng cách nào | Cách chữa |
|---|---|---|
| Quá nhiều bước | Tháp quá cao | Giữ lại các số nhân, tận dụng số không |
| Phần tử trụ bé | Số nhân lớn | Đổi hàng |
| Hai đường gần song song | Đổi một chút mà đáp số đổi nhiều | Đo lại cho tốt hơn |

## Con đường đã đi

![Hình 7. Những điều cần nghĩ đến trước một phép tính lớn.](figs/07-vi.svg)

::: {.verse}
**Dặn dò người chọn trụ**

| Trụ mà bé tí teo
| Thì số nhân khổng lồ,
| Mấy số nhỏ bên cạnh
| Chìm nghỉm, chẳng ai ngờ.
|
| Nhìn xuống cột mà tìm
| Số nào to hơn cả,
| Đổi hàng ấy lên đầu,
| Đổi thì đâu vất vả.
|
| Hai đường gần song song,
| Đổi hàng chẳng ăn thua.
| Phải hỏi thêm câu khác,
| Tính kỹ mấy cũng thừa.
:::

Sau $80$ phút rưỡi, Oliver đặt bút xuống. Cả mười ẩn đều bằng $1$. Cậu cúi chào, lấy nốt chiếc bánh quy cuối cùng, rồi kê ghế mời Alice ngồi cho hết chín tiếng còn lại.

Alice nhìn mười con số một của cậu hồi lâu. Người nào nghĩ ra mười phương trình có đáp số $1;1;1;\dots$ để dò lại cho nhàn thì rất có thể cũng nghĩ ra hai mươi phương trình theo kiểu ấy. Tìm đáp số thì phải xây cả tòa tháp. Thử đáp số thì chỉ là một hình vuông phẳng. Cô đặt số $1$ vào chỗ mỗi ẩn. Thế là chẳng phải nhân gì nữa, mỗi hàng chỉ việc cộng hai mươi con số rồi so với vế phải. Mất $38$ phút. Cả hai mươi tổng đều khớp. Giáo sư xác nhận rằng ẩn nào cũng có phần tử trụ, nên không có đáp số thứ hai.

"Nhưng bạn ấy có tính đâu!" Oliver kêu lên. "Bạn ấy chỉ đoán thôi."

"Cô ấy đoán trong một giây và thử trong ba mươi tám phút," giáo sư nói. "Tôi từng gặp những người làm ngược lại."

Lúc ra về, họ đi ngang phòng thí nghiệm. Cửa để ngỏ, trên bàn có một cái cân nhà bếp, và trên cân chưa có gì.

## Bí mật toán học

> **Số bước.** Khử một hệ $n$ phương trình $n$ ẩn, chỗ nào cũng có số khác không, cần khoảng $\tfrac23n^3$ bước. Tính cả vế phải và phần thế ngược thì đúng bằng
>
> $$\frac{(n-1)\,n\,(4n+7)}{6}+n^2.$$
>
> **Gấp đôi.** Khi $n$ lớn, số ẩn gấp đôi thì số bước gấp khoảng $8$ lần.
>
> **Vế phải mới.** Nếu giữ lại các số nhân thì mỗi vế phải thêm vào chỉ cần $2n^2-n$ bước.
>
> **Hệ thưa** cần ít bước hơn nhiều, nếu thứ tự các ẩn giữ được những số không.
>
> **Chọn phần tử trụ.** Trong mỗi cột, lấy số cách $0$ xa nhất làm phần tử trụ. Trong phần lớn trường hợp, cách này giữ cho sai số làm tròn nhỏ.
>
> **Điều kiện xấu.** Nếu đổi các số một chút mà nghiệm đổi nhiều thì không cách tính nào chữa được.

Ký hiệu $n^3$ nghĩa là $n\cdot n\cdot n$, một khối lập phương bằng gạch, còn $n^2$ nghĩa là $n\cdot n$, một hình vuông phẳng. Trong công thức đầu, mỗi phép cộng, trừ, nhân, chia đều tính là một bước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\tfrac23n^3$ bước | Tòa tháp gồm những lớp gạch vuông | Biết trước sẽ mất bao lâu |
| Gấp đôi | Tám hộp nhỏ trong một hộp lớn | Đừng hứa với ai chỉ gấp đôi thời gian |
| Vế phải mới | Tháp đứng yên, chỉ một cột thay đổi | Vẫn cái cân ấy, giải nhiều đơn hàng |
| Hệ thưa | Con phố chỉ có nhà cạnh nhau quen nhau | Tính được với một trăm nghìn ẩn |
| Chọn phần tử trụ | Đưa số lớn nhất của cột lên trên | Không làm mất số nhỏ khi làm tròn |
| Điều kiện xấu | Hai nét bút chì gần như sát nhau | Biết là phải đo lại cho tốt hơn |

## Thử nghĩ xem

1. Một cái máy cần $2$ giây cho một hệ lớn, chỗ nào cũng có số khác không. Số ẩn gấp đôi thì cần khoảng bao lâu? Gấp mười thì sao?
2. Giải hệ $0{,}001x+y=2$, $x+y=3$ với ba chữ số, một lần không đổi hàng và một lần có đổi hàng. Đáp số nào khớp cả hai phương trình?
3. Đã khử xong một trăm phương trình một trăm ẩn và giữ lại các số nhân. Thêm một vế phải nữa thì tốn bao nhiêu bước?

::: {.answers}
**Lời giải.** 1. Khoảng $8\cdot2=16$ giây, và khoảng $1.000\cdot2=2.000$ giây, tức là hơn nửa tiếng. 2. Không đổi hàng thì số nhân là $1.000$, và $-999y=-1.997$ thành $-999y=-2.000$, nên $y=2{,}00$ và $x=0$. Đáp số này không khớp, vì $0+2$ không bằng $3$. Có đổi hàng thì $y=2{,}00$ và $x=1{,}00$, khớp cả hai phương trình, nếu kể cả sai số làm tròn. 3. $2\cdot100^2-100=19.900$ bước, thay vì $681.550$.
:::

## Ghi chú lịch sử

**Một người, một tuần, 41 phương trình.** Từ năm 1873 đến năm 1911, Myrick Hascall Doolittle làm công việc tính toán cho Cục Đo đạc Bờ biển và Trắc địa Hoa Kỳ. Năm 1878 ông kể lại rằng mình đã giải một hệ $41$ phương trình trong một tuần, chỉ bằng giấy và bút chì. Để so sánh: năm 1946, bốn nhà toán học, trong đó có Alan Turing, cần chừng hai tuần cho $18$ phương trình, dù có máy tính để bàn thời ấy. Doolittle không phải thần đồng tính nhẩm. Một đồng nghiệp đã làm lại đúng phép tính ấy để kiểm tra, cũng hết chừng ấy thời gian. Theo Grcar, ông nhanh là nhờ cách sắp xếp công việc cho hợp với việc tính tay.

*Nguồn: J. F. Grcar, "How ordinary elimination became Gaussian elimination", Historia Mathematica 38 (2011).*

**Có thể ít bước hơn không?** Suốt một thời gian dài, tòa tháp được coi là ít nhất có thể. Năm 1969, Volker Strassen tìm ra một cách mới để nhân hai bảng số, và nhờ đó chỉ ra rằng phép khử không phải cách tốt nhất. Với những bảng rất lớn và đầy số, có thể làm xong với ít bước hơn. Tòa tháp là một cách tốt, nhưng chưa phải lời cuối cùng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Volker Strassen", MacTutor.*
