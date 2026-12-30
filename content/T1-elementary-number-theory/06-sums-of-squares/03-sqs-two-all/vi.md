---
title: Hai xe gạch tốt gộp thành một xe tốt
form: 2
quote: "Xe của tôi không đi xiên. Xe của tôi đi thẳng, chỉ là theo một hướng riêng."
by: "Bác đánh xe, nói với thợ đóng bánh xe"
---

Chưa thấy bác đánh xe đâu, người ta đã nghe tiếng bác cãi nhau với cái bánh xe.

Bánh xe ấy bị vênh. Mỗi lần quay trọn một vòng, xe tiến lên hai viên gạch và lệch sang trái một viên, thành ra đi đâu bác cũng tới bên cạnh nơi mình định tới. Hôm nay bác chở một thùng gạch của hai làng muốn mở hội chung. Trên nắp thùng ghi *5 × 13*, vì bên trong có mười ba gói, mỗi gói năm viên. Cộng lại là bao nhiêu thì bác không nói. Người ta trả tiền cho bác để đánh xe thôi.

Bác Rennagrun xin lỗi cái bánh xe, rồi nhìn nắp thùng. Năm là xe tốt: bốn với một. Mười ba cũng là xe tốt: chín với bốn. Nhưng cả thùng thì không phải số nguyên tố, lại dư $1$, mà từ sau vụ hai mươi mốt viên gạch, trong kho chẳng còn ai tin số dư $1$ nữa.

"Bác phải làm lại từ đầu," bác hỏi, "hay biết trước các thừa số rồi thì có đỡ được chút nào không?"

## Cái bánh xe vênh

Cô bé Alice lấy phấn kẻ lên sân những ô vuông to bằng viên gạch, rồi để bác đánh xe chạy trên đó. Bác xuất phát từ một góc ô. Bánh xe quay ba vòng thì xe tiến lên ba lần hai viên và lệch trái ba lần một viên. Rồi bác quay xe sang trái một góc vuông và đi thêm hai vòng bánh nữa. Xe dừng ở đâu?

![Hình 1. Ba vòng bánh, một góc vuông, rồi hai vòng bánh. Bước đầu tiên là tiến 2, sang trái 1. Quay sang trái rồi thì mỗi bước là lùi 1, sang trái 2, và xe dừng ở điểm 4 và 7. Quay sang phải thì xe dừng ở điểm 8 và 1, phía dưới đường kẻ.](figs/01-vi.svg)

Mỗi bước của bánh xe là tiến $2$, lệch trái $1$. Sau khi quay một góc vuông, hướng "tiến" cũ thành hướng trái, còn hướng trái cũ thành hướng lùi. Vậy mỗi bước trong hai bước sau là lùi $1$, sang trái $2$. Cả năm bước cộng lại là tiến $3\cdot2-2\cdot1=4$ viên và sang trái $3\cdot1+2\cdot2=7$ viên. Bây giờ hãy đo xem xe đã đi xa bao nhiêu, và đo theo hai cách.

Cách thứ nhất dựa vào các ô phấn. Theo định lý Pythagoras, bình phương của khoảng cách là $4^2+7^2$.

Cách kia dựa vào bánh xe. Một vòng bánh cho một đoạn đường xiên, và bình phương độ dài của đoạn ấy là $2^2+1^2=5$. Bác đánh xe đi $3$ đoạn như thế, rồi thêm $2$ đoạn như thế theo hướng vuông góc. Vậy bình phương của khoảng cách gấp $3^2+2^2=13$ lần so với một đoạn, tức là $13\times5=65$.

Vẫn là một quãng đường, nên hai đáp số phải bằng nhau:

$$(2^2+1^2)\,(3^2+2^2)=65=4^2+7^2$$

Thế là có hai sàn cho thùng gạch: mười sáu viên và bốn mươi chín viên. Bác đánh xe bảo bác biết ngay là cái bánh xe này thế nào cũng có ích. Bác quay về góc cũ và đi lại từ đầu, nhưng lần này quay sang phải, và dừng ở $8$ viên phía trước, $1$ viên bên phải. Vậy $65=64+1$ nữa. Thùng gạch có hai cặp sàn khác nhau, mỗi cách quay cho một cặp.

Với các số khác cũng vậy. Cho mỗi bước là tiến $a$, sang trái $b$. Đi $c$ vòng, quay sang trái một góc vuông, rồi đi thêm $d$ vòng. Quay rồi thì mỗi bước là lùi $b$, sang trái $a$, nên xe dừng ở chỗ tiến $ac-bd$ và sang trái $bc+ad$. Nếu quay sang phải thì ta được dòng thứ hai. Đó là **quy tắc nhân** cho tổng của hai bình phương:

$$\begin{gathered}(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2\\(a^2+b^2)(c^2+d^2)=(ac+bd)^2+(ad-bc)^2\end{gathered}$$

Bạn có thể kiểm tra bằng cách nhân ra: số hạng $2abcd$ xuất hiện một lần với dấu cộng và một lần với dấu trừ. *Xe tốt nhân với xe tốt lại ra xe tốt.* Nhờ thế ta trả lời được cho rất nhiều thùng cùng một lúc. Số nguyên tố $2$ là tốt, và số nguyên tố nào dư $1$ cũng tốt. Vậy mọi tích của những số nguyên tố ấy đều là xe tốt.

## Còn những số xấu thì sao?

Nhưng trong một thùng cũng có thể có những số nguyên tố xấu, như $3$, $7$ hay $11$, tức là những số dư $3$. Oliver nghĩ rằng một số xấu làm hỏng cả thùng, như một quả trứng ung, và hai số xấu thì hỏng gấp đôi. Alice thử vài trường hợp.

| Thùng | Tốt? | Hai sàn |
|---|---|---|
| $3\times7=21$ | không | không có |
| $5\times7=35$ | không | không có |
| $7\times7=49$ | có | $49+0$ |
| $5\times7\times7=245$ | có | $196+49$ |
| $5\times7\times7\times7=1715$ | không | không có |

Một số bảy thì hỏng, hai số bảy thì không, đến ba số bảy lại hỏng.

Hai số bảy làm được gì? Ghép $49$ viên thành một viên gạch lớn, bảy nhân bảy. Khi đó thùng $5\times49$ chứa năm viên gạch lớn, mà $5=2^2+1^2$. Vậy ta lát một sàn hai nhân hai viên lớn và một sàn một viên lớn. Tính bằng viên nhỏ thì hai cạnh là $14$ và $7$.

![Hình 2. Thùng 245 viên cũng là thùng 5 viên, nếu mỗi viên là một viên gạch lớn bảy nhân bảy.](figs/02-vi.svg)

Vậy hai số xấu giống nhau không bao giờ gây hại. Chúng chỉ làm cho viên gạch to ra. Nhưng vì sao một số bảy *lẻ loi* lại tai hại đến thế? Biết đâu có xe nào chứa đúng một số bảy mà vẫn lát được?

## Số bảy không trốn được

Giả sử $7$ là ước của tổng $x^2+y^2$. Alice muốn biết những $x$ và $y$ nào làm được điều đó. Chỉ có số dư khi chia cho $7$ là đáng kể, nên một bảng $7\times7$ ô đã nói lên tất cả. Cô lập thêm một bảng như thế cho số $5$ để so sánh.

![Hình 3. Ô màu cam là những số dư x và y làm cho tổng hai bình phương là bội của 7, hoặc của 5. Với 7 chỉ có một ô như vậy, ở góc. Với 5 có chín ô.](figs/03-vi.svg)

Với $5$ có chín ô như thế, chẳng hạn ô $1$ và $2$, vì $1+4=5$. Với $7$ thì chỉ có ô ở góc, nơi chính $x$ và $y$ là bội của $7$. Vậy nếu $7$ là ước của $x^2+y^2$ thì $7$ là ước của $x$ và cũng là ước của $y$. Số bảy không trốn được trong tổng. Đã có mặt thì phải có mặt ở cả hai cạnh.

Bảng của số $7$ chẳng nói gì về $11$ hay $19$, nên đây là lý do, trước hết với số $7$. Giả sử $7$ là ước của $x^2+y^2$ mà không là ước của $x$, chẳng hạn $x$ dư $3$. Nhân cả hai cạnh với $5$. Tổng mới gấp $25$ lần tổng cũ, nên vẫn là bội của $7$. Nhưng $5\times3=15$ dư $1$, nên bây giờ bình phương thứ nhất dư $1$, và bình phương thứ hai phải dư $6$. Mà không bình phương nào chia cho $7$ dư $6$: chúng chỉ dư $0$, $1$, $2$ hoặc $4$.

Bây giờ cho $q$ là số nguyên tố bất kỳ chia cho $4$ dư $3$, và giả sử $q$ là ước của $x^2+y^2$ mà không là ước của $x$. Ở Chương 1 ta đã thấy có một số $u$ sao cho $ux$ chia cho $q$ dư $1$. Với $q=7$ và $x=3$, đó là số $5$. Nhân tổng với $u^2$, kết quả vẫn là bội của $q$:

$$u^2x^2+u^2y^2\equiv1+(uy)^2\equiv0\pmod q$$

Vậy bình phương của $uy$ kém một bội của $q$ đúng $1$ đơn vị. Nhưng ở Chương 3 ta đã thấy rằng với số nguyên tố dư $3$ thì không có bình phương nào như thế. Vậy $q$ phải là ước của $x$, khi đó $q$ là ước của $y^2$, nên cũng là ước của $y$.

Từ đó suy ra điều gì về thùng gạch? Nếu $x$ và $y$ đều là bội của $7$ thì $x^2+y^2$ là bội của $49$. Vậy xe tốt đã có một số bảy thì phải có số bảy nữa. Lấy cả hai số bảy ra, tức là chia $x$ và $y$ cho $7$. Phần còn lại vẫn là xe tốt, và nếu trong đó còn số bảy thì lại có hai số. Các số nguyên tố xấu rời một xe tốt theo từng đôi, và cuối cùng không còn số nào. Xe có một số lẻ số bảy thì không làm thế được, nên không phải là xe tốt.

## Quy tắc cho mọi xe gạch

Bây giờ hai nửa đã đủ. *Một số là tổng của hai bình phương khi và chỉ khi mỗi ước nguyên tố dư $3$ của số ấy xuất hiện một số chẵn lần.*

![Hình 4. Các thừa số nguyên tố của bốn thùng gạch. Số dư 3 có màu cam. Trong 45 và 245, chúng được nối thành đôi. Trong 63 và 1001 có số đứng lẻ loi.](figs/04-vi.svg)

Từ nay bác Rennagrun xem các thừa số trước đã. Xe $1001=7\times11\times13$ dư $1$, trông rất hiền, nhưng số $7$ lẻ loi mà số $11$ cũng lẻ loi, nên bác không quỳ xuống. Xe $90=2\times3\times3\times5$ có hai số ba nên là xe tốt. Bác tìm ra cả hai sàn: $10=3^2+1^2$, mà lát bằng gạch ba nhân ba thì được $9^2+3^2=90$. Cái khay bốn viên ngày trước không cho bác biết nhiều đến thế. Khay không chặn được số $21$, vì hai số dư $3$ nhân với nhau được $3\times3=9$, lại dư $1$.

Nhưng quy tắc này đòi một cái giá: muốn dùng thì phải biết các thừa số nguyên tố của xe gạch. Với số có vài chữ số thì nhanh thôi. Với số có mấy trăm chữ số thì chưa ai biết cách nào nhanh.

## Một thùng gạch có bao nhiêu cách lát?

Thùng $65$ viên có hai cặp sàn. Có đọc được điều đó từ các thừa số không? Muốn vậy, tốt nhất là đếm mọi chỗ xe có thể dừng. Ta đếm $4$ và $7$, nhưng đếm cả $7$ và $4$, cả $-4$ và $7$, và những chỗ khác nữa: mọi điểm có tọa độ $x$, $y$ nguyên mà bình phương khoảng cách đến góc xuất phát bằng $65$.

![Hình 5. Mười sáu điểm có bình phương khoảng cách bằng 65. Tất cả nằm trên một đường tròn.](figs/05-vi.svg)

Có $16$ điểm. Dưới đây là quy tắc, và hôm nay ta chỉ phát biểu thôi: *viết ra mọi ước của số viên gạch. Lấy số các ước dư $1$ trừ đi số các ước dư $3$. Nhân với $4$.*

| Xe gạch | Ước dư $1$ | Ước dư $3$ | Số điểm |
|---:|---|---|---:|
| 13 | $1$, $13$ | không có | $4\times2=8$ |
| 65 | $1$, $5$, $13$, $65$ | không có | $4\times4=16$ |
| 25 | $1$, $5$, $25$ | không có | $4\times3=12$ |
| 9 | $1$, $9$ | $3$ | $4\times1=4$ |
| 21 | $1$, $21$ | $3$, $7$ | $4\times0=0$ |

Với một số nguyên tố dư $1$ ta được $8$, tức là một cặp sàn ở tám vị trí. Đó chính là điều Fermat viết trong thư: một số nguyên tố chỉ lát được theo một cách.

Các số ở cột cuối nhảy lên nhảy xuống. Trong $100$ xe đầu tiên, $57$ xe không có điểm nào, còn $65$ và $85$ thì có $16$. Vậy trung bình là bao nhiêu? Giáo sư Abel úp một cái đĩa ăn lên tờ giấy kẻ ô của Alice rồi vẽ một vòng quanh đĩa. Các điểm của xe $n$ cách tâm một khoảng $\sqrt n$. Vậy các điểm của mọi xe gạch từ $1$ đến $N$ là những điểm nằm trong hoặc trên đường tròn bán kính $\sqrt N$, không kể tâm, vì tâm là điểm của xe $0$ viên. Mỗi điểm ứng với một ô vuông nhỏ trên giấy. Vậy số điểm xấp xỉ diện tích hình tròn, tức là $\pi N$.

![Hình 6. Mỗi điểm có một ô vuông riêng. Các ô phủ gần bằng hình tròn, nên số điểm gần bằng diện tích của hình tròn.](figs/06-vi.svg)

| Các xe từ 1 đến | Số điểm | Số điểm cho mỗi xe |
|---:|---:|---:|
| 100 | 316 | 3,16 |
| 10 000 | 31 416 | 3,1416 |
| 1 000 000 | 3 141 548 | 3,141548 |

Chỉ những ô ở gần mép mới bị cắt hoặc thò ra ngoài, và đĩa càng lớn thì phần mép càng ít đáng kể. Vậy trung bình mỗi xe gạch có $\pi$ điểm.

## Con đường đã đi

![Hình 7. Thừa số tốt nhân với nhau vẫn là tốt. Các số nguyên tố xấu phải đi thành đôi.](figs/07-vi.svg)

Hai làng nhảy trên bốn mươi chín viên gạch, ban nhạc đứng trên mười sáu viên. Bác đánh xe không cho thợ đóng bánh xe đụng vào bánh xe của mình nữa. Alice viết lên nắp thùng rỗng:

::: {.verse}
**Số bảy cần có bạn**

| Có con số bảy lẻ loi,
| Hai sàn lát mãi, than ôi, chẳng thành.
| Thêm con bảy nữa cho lành,
| Ghép thành gạch lớn, vuông quanh bốn bề.
|
| Bỗng đâu bảy nữa tìm về,
| Không ai kết bạn, đứng lề ngó trông.
| Xe đành quay lại, uổng công,
| Lời hay nói hết, gạch không chịu nằm.
:::

Nhưng còn một điều làm cô không yên lòng. Trên con đường xiên ấy, số $65$ đã tách ra, như thể số $5$ là bước đi của một cái bánh xe. Một bước tiến hai, lệch trái một thì là loại số gì? Và có nhân với nó được không?

## Bí mật toán học

> **Quy tắc nhân (Brahmagupta, Fibonacci).** Với mọi số nguyên $a,b,c,d$:
> $$(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2.$$
>
> **Bổ đề.** Cho $q\equiv3\pmod4$ là số nguyên tố. Nếu $q\mid x^2+y^2$ thì $q\mid x$ và $q\mid y$.
>
> **Định lý (hai bình phương).** Một số nguyên dương $n$ là tổng của hai bình phương khi và chỉ khi mỗi số nguyên tố $q\equiv3\pmod4$ có số mũ chẵn trong dạng phân tích ra thừa số nguyên tố của $n$.
>
> **Số cách biểu diễn.** Gọi $r_2(n)$ là số các cặp số nguyên $(x,y)$, dương, âm hoặc bằng $0$, thỏa mãn $x^2+y^2=n$. Khi đó $r_2(n)=4\,(d_1(n)-d_3(n))$, trong đó $d_1(n)$ và $d_3(n)$ là số các ước dương của $n$ chia cho $4$ dư $1$ và dư $3$. Giá trị trung bình của $r_2$ là $\pi$: $\dfrac1N\displaystyle\sum_{n=1}^N r_2(n)\to\pi$ khi $N$ tăng.

Cách đọc các ký hiệu: $q\mid x$ nghĩa là $q$ là ước của $x$. Số mũ của $7$ trong $245=5\times7^2$ là $2$, còn số nguyên tố không xuất hiện thì có số mũ $0$, cũng là số chẵn. Mũi tên $\to$ nghĩa là trung bình đến gần $\pi$ bao nhiêu cũng được, miễn là $N$ đủ lớn.

Với chiều từ phải sang trái, hãy viết $n=k^2m$, trong đó $m$ không có ước nguyên tố nào dư $3$. Khi đó $m$ tốt nhờ quy tắc nhân, $m=x^2+y^2$, và $n=(kx)^2+(ky)^2$. Với chiều ngược lại, hãy dùng bổ đề cho đến khi không còn số nguyên tố nào như thế. Công thức của $r_2(n)$ chưa được chứng minh trong truyện này. Lý do sẽ có ở truyện 6.4.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc nhân | Chiếc xe có bánh vênh | Dựng hai sàn của cả thùng từ các thừa số |
| Hai số nguyên tố xấu giống nhau | Viên gạch bảy nhân bảy | Chúng chỉ làm viên gạch to ra |
| Bổ đề cho số nguyên tố dư $3$ | Một ô cam trong bảng của số $7$ | Đã có mặt thì có ở cả hai cạnh |
| Định lý cho mọi xe gạch | Những số màu cam nối thành đôi | Quyết định dựa vào các thừa số |
| Số điểm | Mười sáu điểm trên một đường tròn | Đếm số cách |
| Trung bình $\pi$ | Cái đĩa ăn trên giấy kẻ ô | Thấy trật tự trong một dãy số lộn xộn |

## Thử nghĩ xem

1. Tích của hai xe xấu có thể là xe tốt, chẳng hạn $3\times3$. Tích của một xe tốt và một xe xấu có thể là xe tốt không?
2. Hai thùng khác nhau đều tốt, và số này là ước của số kia. Thương của chúng có tốt không?
3. Vì sao $85$ và $65$ có cùng số điểm?

::: {.answers}
**Lời giải.** 1. Không. Trong xe xấu có một số nguyên tố dư $3$ xuất hiện một số lẻ lần. Trong xe tốt, số ấy xuất hiện một số chẵn lần, có thể là $0$. Lẻ cộng chẵn là lẻ, nên trong tích số ấy vẫn lẻ loi. 2. Có. Mỗi số nguyên tố dư $3$ có số mũ chẵn ở cả hai số, mà chẵn trừ chẵn là chẵn. Chẳng hạn $90$ chia cho $10$ được $9$, là xe tốt. 3. Cả hai đều là tích của hai số nguyên tố khác nhau cùng dư $1$: $65=5\times13$ và $85=5\times17$. Vậy mỗi số có bốn ước, ước nào cũng dư $1$, và $4\times4=16$.
:::

## Ghi chú lịch sử

**Một cuốn sách về các số chính phương.** Năm 1225, Leonardo xứ Pisa, còn gọi là Fibonacci, viết xong cuốn *Liber quadratorum*, nghĩa là sách về các số chính phương. Quy tắc nhân hai tổng của hai bình phương thường mang tên ông. Nhưng một quy tắc tổng quát hơn cùng loại thì xưa hơn nhiều. Nhà toán học Ấn Độ Brahmagupta đã dùng nó cho biểu thức $b^2-na^2$, khoảng một nghìn năm trước thời Fermat. Thay $n$ bằng $-1$, ta được tổng của hai bình phương. Đến Chương 8 ta sẽ lại cần đến dạng của ông.

*Nguồn: MacTutor, "Pell's equation" và "Fibonacci".*

**Cặp sàn cho số mười ba.** Diophantus xứ Alexandria muốn viết $13$ thành tổng của hai bình phương mà cả hai đều lớn hơn $6$. Với số nguyên thì chỉ có $9+4$, nên ông cho phép dùng phân số, và tìm được hai cạnh $\tfrac{257}{101}$ và $\tfrac{258}{101}$. Thử lại xem: $257^2+258^2=132\,613$, đúng bằng $13\times101^2$. Nói bằng gạch: cắt mỗi cạnh viên gạch thành $101$ phần, thì mười ba viên trở thành một xe $13\times101^2$ viên nhỏ. Số nguyên tố $101$ dư $1$, nên theo quy tắc đếm điểm, xe lớn này có nhiều cặp sàn hơn xe $13$ viên, và trong đó có một cặp gần bằng nhau.

*Nguồn: MacTutor, "Diophantus".*
