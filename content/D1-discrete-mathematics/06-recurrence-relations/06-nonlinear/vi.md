---
title: Quy tắc chạy mất dạng
form: 2
quote: "Tôi chỉ xin một cuốn mẫu nho nhỏ. Ông ấy hỏi lại cửa nhà tôi rộng bao nhiêu."
by: "Vị khách đầu tiên đặt mua cuốn sách mẫu lối đi"
---

Cuốn mẫu nào cũng phải có bìa, và ông thợ lát đường bắt đầu từ cái bìa, vì đó là phần dễ. Ông đã quyết không bao giờ đếm lối đi cho Tòa Thị chính nữa. Từ nay khách cứ mở sách ra, trong sách có đủ mọi lối, thích lối nào thì lấy ngón tay chỉ vào.

Cuốn sách vẽ các lối đi lát bằng viên vuông dài một mét, có viên xám và viên xanh. (Bác thợ sơn lại vừa trèo qua tường.) Ở bìa là những lối chỉ có một viên, có hai lối như thế. Sang mỗi trang, lối đi dài gấp đôi trang trước: trang 1 có các lối hai viên, trang 2 bốn viên, trang 3 tám viên. Ông thợ định làm mười trang cho tròn.

Ông cũng có sẵn một quy tắc để làm. Lấy một lối bất kỳ ở trang mới, cắt ở giữa. Mỗi nửa là một lối của trang trước. Nửa đầu lấy lối nào cũng được, nửa sau cũng lấy lối nào cũng được. Vậy nếu trang trước có $a$ lối thì trang mới có $a\cdot a$ lối. Gọi $a_n$ là số lối ở trang $n$, và coi bìa là trang 0:

$$a_{n+1}=a_n^2,\qquad a_0=2.$$

![Hình 1. Bìa, trang 1, và một lối của trang 2. Hai nửa của lối ấy đều lấy từ trang 1.](figs/01-vi.svg)

Kết quả là 2, 4, 16, 256. Vẽ đến trang 3 thì ông hết mực. Trước khi mua thêm, ông muốn biết những trang sau còn bao nhiêu.

## Ba mẹo đều hỏng

Oliver đoán một lũy thừa. Với các lũy thừa của $r$, đi từ chỗ này sang chỗ kế tiếp lúc nào cũng nhân với cùng một số. Còn ở đây thì nhân với 2, rồi với 4, rồi với 16, nghĩa là lần nào cũng nhân với chính số đang có. Đã bắt đầu như thế thì chẳng số $r$ nào theo kịp.

Cậu bèn thử trộn. Trong hầm nhà bác thợ sơn còn một thùng màu cam. Có ba màu thì bìa có 3 lối, trang 1 có 9 lối, trang 2 có 81 lối. Dãy này cũng thỏa mãn quy tắc ấy. Oliver cộng từng cặp số ở cùng một chỗ, như cậu vẫn làm từ hồi những viên đá sơn màu, và được 5, 13, 97. Nhưng quy tắc đòi bình phương, mà $5^2$ là 25, đâu phải 13. Bình phương của một tổng lớn hơn tổng các bình phương. Ở đây thiếu mất $2\cdot2\cdot3=12$. Trước kia trộn được là vì các số đứng trước chỉ bị nhân với những số cố định rồi cộng lại.

Mẹo thứ ba là khử phần thêm, nhưng ở đây làm gì có phần thêm.

Alice không tìm mẹo thứ tư. Cô đếm một thứ khác. Ông thợ đếm lối, nhưng mỗi lối lại có số viên của mình: ở bìa là 1 viên, rồi 2, 4, 8, 16. Số viên chỉ gấp đôi, nên trang $n$ có những lối dài $2^n$ viên. Mỗi viên có hai cách chọn màu, nên $k$ viên thì có $2^k$ lối. Ghép lại là

$$a_n=2^{2^n}.$$

Trước hết tính $2^n$, đó là số viên, rồi lấy 2 mũ số ấy.

| Trang | Số viên trong một lối | Số lối |
|---:|---:|---:|
| 0 | 1 | 2 |
| 1 | 2 | 4 |
| 2 | 4 | 16 |
| 3 | 8 | 256 |
| 4 | 16 | 65 536 |
| 5 | 32 | 4 294 967 296 |

Quy tắc vẫn là quy tắc cũ, chỉ tên gọi của các số là khác. Bình phương số $2^k$ thì được $2^k\cdot2^k=2^{2k}$. Vậy bình phương ở tầng trên cũng là gấp đôi ở tầng dưới.

![Hình 2. Bìa và ba trang đầu, đếm theo hai cách. Tầng dưới, số viên gấp đôi. Tầng trên, số lối bình phương lên.](figs/02-vi.svg)

## Con số trên tường

Ông thợ bỏ ý định vẽ. Không cho khách xem được các lối thì ít ra cũng cho họ thấy có bao nhiêu lối. Ông định lấy phấn viết lên tường sân, mỗi chữ số rộng mười xăng-ti-mét. Tường dài hai mươi lăm mét, thế là thừa thãi. Con số của trang 5 chỉ chiếm một mét.

Oliver lo việc nhân. Trang 8 có 78 chữ số, trang 9 có 155. Phép nhân cuối cùng mất của cậu hai ngày, và cậu không thích ai hỏi đến chuyện ấy. Kết quả là một số có 309 chữ số. Ông thợ viết từ trưa thứ bảy cho đến lúc trời tối, lưng quay ra phố, cứ ba chữ số lại dịch chân sang phải một lần. Khi ngẩng lên thì ông đang đứng trước cửa bếp nhà bác thợ sơn. 59 chữ số cuối nằm trên tường nhà bên cạnh, viết ngang qua cả cửa sổ lẫn cửa ra vào, và bác thợ sơn đã bắt đầu tô màu cho chúng.

![Hình 3. Số lối của các trang từ 8 đến 11, viết bằng phấn, mỗi chữ số rộng mười xăng-ti-mét. Tường sân hết ở mét thứ 25.](figs/03-vi.svg)

::: {.verse}
**Vị khách ở trang bìa**

| Con hai ngồi ở trang bìa,
| Hiền như cục đất, ngày kia nhân mình.
| Mười lần như thế, thình lình
| Ra đường, qua cửa, lại rình nhà bên.
| Cửa nhà, cửa sổ, leo lên:
| Thôi đừng nhân nữa, kẻo phiền láng giềng!
:::

## Thêm hai cái tên mới

Bác thợ sơn cũng có một dãy số riêng. Bác không nỡ đổ sơn đi, nhưng pha loãng thì được. Trong thùng lúc đầu có một lít sơn cam nguyên chất, và tối nào bác cũng đổ thêm một lít nước. Bác ghi vào sổ độ đậm, tức là số lít sơn nguyên chất trong một lít hỗn hợp. Xem sổ, bác tìm ra một quy tắc. Cộng 1 vào độ đậm, rồi lấy độ đậm chia cho tổng ấy thì được độ đậm của tối hôm sau:

$$x_{n+1}=\frac{x_n}{1+x_n},\qquad x_0=1.$$

Chẳng ai muốn đoán lũy thừa cho quy tắc này. Alice hỏi trong thùng có những gì. Lúc nào trong đó cũng có đúng một lít sơn. Một lít ấy hòa trong 3 lít thì độ đậm là $\frac13$. Vậy khi độ đậm là $x$ thì cả thùng có $\frac1x$ lít, và mỗi tối lại thêm một lít:

$$\frac1{x_{n+1}}=\frac1{x_n}+1=\frac{1+x_n}{x_n}$$

Lộn ngược phân số đầu và phân số cuối, tức là lấy **nghịch đảo**, thì được đúng quy tắc của bác thợ sơn. Nhưng đếm số lít thì dễ hơn.

| Tối thứ | Độ đậm | Số lít trong thùng |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | $\frac12$ | 2 |
| 2 | $\frac13$ | 3 |
| 3 | $\frac14$ | 4 |

Sau $n$ tối, độ đậm là $\frac1{n+1}$. Sau ba mươi tối là $\frac1{31}$, và đó chính là màu bác đang tô lên các chữ số trên tường nhà mình.

![Hình 4. Chiếc thùng trong bốn tối. Sơn vẫn một lít, chỉ có nước tăng lên.](figs/04-vi.svg)

Ông thợ lát đường cũng có một quy tắc kiểu ấy. Ông có tám viên đá mẫu, mặt sau ghi số, vừa đổ tung tóe, lẫn hết thứ tự. Nếu đã có hai dãy đá đúng thứ tự thì ông ghép được chúng lại. Chẳng hạn một dãy là 1, 3, 6, 8, dãy kia là 2, 4, 5, 7. Ông so hai viên đứng đầu, 1 và 2, rồi nhấc viên nhỏ hơn, viên số 1. Bây giờ đứng đầu là 3 và 2, nên tiếp theo là viên số 2, rồi đến viên số 3. Trong mỗi lượt ghép, mỗi viên được nhấc đúng một lần. Muốn xếp $n$ viên, ông xếp nửa này, xếp nửa kia, rồi ghép. Gọi $M(n)$ là số lần nhấc đá. (Ở đây số chỗ viết trong ngoặc, không viết nhỏ ở dưới.) Ta có

$$M(n)=2M\bigl(\tfrac n2\bigr)+n,\qquad M(1)=0.$$

Ở đây ta đi từ một nửa lên cả dãy, và chẳng mẹo cũ nào dùng được. Bây giờ hãy đếm cho riêng một viên. Viên ấy được nhấc một lần khi vào dãy hai viên, một lần khi vào dãy bốn viên và một lần khi vào dãy tám viên. Cả thảy ba lần, và viên nào cũng thế. Vậy tám viên cần $8\cdot3=24$ lần nhấc. Nói chung, dãy có $n=2^k$ viên cần $k\cdot2^k$ lần. (Nếu $n$ không phải lũy thừa của 2 thì có lúc không chia đôi được, và phải xem xét kỹ hơn.)

![Hình 5. Xếp thứ tự tám viên đá. Mỗi lượt, viên nào cũng được nhấc một lần, và có ba lượt. Lượt cuối ghép hai dãy 1, 3, 6, 8 và 2, 4, 5, 7.](figs/05-vi.svg)

## Thêm có một

Đến lúc này thì ai cũng tin rằng bao giờ cũng tìm được một cái tên mới. Đúng lúc ấy bà thợ cắt đá ngó qua tường. Bà có những phiến đá dài 1, 2, 4, 8 và 16 mét. Ở xưởng của bà, một phiến hoặc để nguyên, hoặc cắt ở giữa, rồi mỗi nửa lại được chọn như thế. Riêng phiến một mét thì không cắt nữa. Mỗi phiến có bao nhiêu cách?

Nếu một nửa phiến có $b$ cách thì hai nửa có $b\cdot b$ cách. Thêm vào đó là phiến để nguyên không cắt:

$$b_{n+1}=b_n^2+1,\qquad b_0=1.$$

Kết quả là 1, 2, 5, 26, 677. So với quy tắc của ông thợ thì chỉ thêm có một. Họ đếm số viên, nhưng cùng một phiến đá mà cắt ra lúc được ít viên, lúc được nhiều viên. Họ lộn ngược các số lại. Họ tìm các lũy thừa của 2, mà 5 thì không phải. Như thế chưa chứng tỏ là không có tên mới nào. Nhưng Alice loay hoay đến tối mà vẫn chưa tìm ra. Cuối cùng ông thợ nói ra điều mà người làm nghề chẳng ai thích nói. Ông không biết mẹo nào cho quy tắc này. Giáo sư Abel gật đầu. Ông cũng không biết.

Nhưng có thể dựng cho các số này hai hàng rào, một trên một dưới. Rào trên là trang sách có cùng số thứ tự. Ta khẳng định $b_n+1$ không vượt quá $a_n$. Ở bìa thì đúng, vì $1+1=2$. Và đã đúng ở một trang thì cũng đúng ở trang sau:

$$\begin{aligned}b_{n+1}+1&=b_n^2+2\\&\le b_n^2+2b_n+1\\&=(b_n+1)^2\\&\le a_n^2=a_{n+1}\end{aligned}$$

Ở dòng thứ hai, số 2 được thay bằng $2b_n+1$, mà số này ít nhất bằng 3. Ở dòng cuối ta dùng điều khẳng định cho trang $n$.

Còn rào dưới là trang đứng trước. Số $b_1$ bằng 2, đúng bằng số ở bìa, và từ đó số nào cũng lớn hơn bình phương của số trước. Vậy $b_n$ luôn ít nhất bằng $a_{n-1}$.

| $n$ | Trang $n-1$ | Số cách cắt phiến đá, $b_n$ | Trang $n$ |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 4 |
| 2 | 4 | 5 | 16 |
| 3 | 16 | 26 | 256 |
| 4 | 256 | 677 | 65 536 |
| 5 | 65 536 | 458 330 | 4 294 967 296 |

Như thế ta mới biết cỡ của số, vì hai hàng rào cách nhau rất xa. Trang $n$ là bình phương của trang $n-1$, nên ta biết $b_n$ có ít nhất một nửa số chữ số của trang $n$, và nhiều nhất là bằng.

![Hình 6. Năm cách cho phiến đá bốn mét: để nguyên, hoặc cắt đôi, và mỗi nửa có hai cách.](figs/06-vi.svg)

Ai cần con số chính xác thì cứ leo từng bậc, năm bậc là đến 458 330. Ông thợ lau bức tường, phần tường của mình thôi, rồi ở chỗ con số cũ ông viết cho khách: *Có đủ loại lối đi. Khách chờ một lát, chúng tôi đếm ngay.*

## Con đường đã đi

![Hình 7. Từ trang bìa có hai lối đến một quy tắc không có mẹo.](figs/07-vi.svg)

::: {.verse}
**Một cái tên khác**

| Gặp khi quy tắc bình phương,
| Trộn vào cũng hỏng, hết đường, bạn ơi.
| Thử tìm tên khác mà coi:
| Đếm viên thay lối, được rồi: gấp đôi.
| Sơn pha, đếm lít mà thôi,
| Mỗi đêm thêm một, cứ ngồi mà ghi.
| Tìm hoài chẳng thấy tên gì,
| Thì leo từng bậc, rào thì hai bên.
:::

Trong túi giáo sư Abel còn một dãy số nữa, bắt đầu bằng 1, 2, 4, 8, 16. Oliver biết ngay số tiếp theo, ông thợ cũng biết, và bác thợ sơn thì gọi to con số ấy qua tường. Giáo sư chỉ xin một cái đĩa tròn và ít chỉ khâu. Nhỡ đâu năm con số vẫn chưa đủ để biết một quy tắc thì sao?

## Bí mật toán học

> Một quy tắc là **không tuyến tính** nếu các số đứng trước không chỉ được nhân với số cố định rồi cộng lại, mà chẳng hạn còn bị bình phương. Khi ấy trộn hai dãy nghiệm nói chung không được một dãy nghiệm, và không có cách nào dùng được cho mọi trường hợp. Đôi khi một **tên gọi mới** (một phép đổi biến) làm cho các số mới theo một quy tắc dễ.
>
> $$\begin{aligned}a_{n+1}&=a_n^2,&a_0&=2:&a_n&=2^{2^n}\\x_{n+1}&=\frac{x_n}{1+x_n},&x_0&=1:&x_n&=\frac1{n+1}\\M(n)&=2M\bigl(\tfrac n2\bigr)+n,&M(1)&=0:&M(2^k)&=k\cdot2^k\end{aligned}$$

Ở dòng đầu, tên mới là số mũ. Ở dòng thứ hai, tên mới là $\frac1{x_n}$. Ở dòng thứ ba, đó là số lần nhấc cho một viên, $M(n):n$. Tên thứ nhất gấp đôi, hai tên kia tăng thêm 1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bình phương là gấp đôi số mũ | Tầng trên là lối, tầng dưới là viên | Trị quy tắc có bình phương |
| Lấy nghịch đảo | Một lít sơn, nước mỗi tối một nhiều | Trị quy tắc $\frac x{1+x}$ |
| Tính cho một viên | Mỗi lượt viên nào cũng được nhấc một lần | Trị quy tắc chia đôi |
| Không trộn được | $5^2$ là 25, không phải 13 | Biết khi nào mẹo cũ hết dùng được |
| Hai hàng rào | Phiến đá nằm giữa hai trang | Biết cỡ của số mà không cần công thức |

## Thử nghĩ xem

1. Một cuốn sách khác có 2 lối ở bìa, và số lối ở mỗi trang mới là lập phương của số trước, $a_{n+1}=a_n^3$. Hỏi $a_n$ bằng bao nhiêu?
2. Mỗi tối bác thợ sơn đổ hai lít nước thay vì một lít. Quy tắc cho độ đậm bây giờ là gì, và sau $n$ tối thì độ đậm là bao nhiêu?
3. Dãy 1, 3, 15, 255 có quy tắc $c_{n+1}=c_n^2+2c_n$. Hãy tìm một tên mới cho các số của dãy. Gợi ý: nhìn lại số lối ở các trang sách.

::: {.answers}
**Lời giải.** 1. Mỗi lần, số mũ được nhân với 3, vì $(2^k)^3=2^{3k}$. Vậy $a_n=2^{3^n}$, tức là 2, 8, 512 và 134 217 728. 2. Khi độ đậm là $x$ thì trong thùng có $\frac1x$ lít, và sau khi đổ nước là $\frac1x+2$ lít. Vậy quy tắc là $x_{n+1}=\frac{x_n}{1+2x_n}$, và sau $n$ tối độ đậm là $\frac1{2n+1}$. 3. Đặt $d_n=c_n+1$. Khi ấy $d_{n+1}=c_n^2+2c_n+1=(c_n+1)^2=d_n^2$, và $d_0=2$. Đó chính là cuốn mẫu, nên $c_n=2^{2^n}-1$. Ở đây phần cộng vào giấu được trong một bình phương. Với quy tắc của phiến đá, $b^2+1$, thì không giấu được như thế.
:::

## Ghi chú lịch sử

**Công thức phải biết trước đáp số.** Thật ra dãy 1, 2, 5, 26, 677 cũng có một thứ gần như công thức. Năm 1973, Alfred Aho và Neil Sloane ở Phòng thí nghiệm Bell chứng minh rằng có một số $k$, xấp xỉ $1{,}502837$, sao cho $b_n$ luôn là phần nguyên của $k^{2^n}$. Nhưng hai ông nói thêm về cách tìm các chữ số của $k$: cách duy nhất mà hai ông biết là phải tính các số của dãy. Vậy là phải leo từng bậc trước đã, rồi mới nhảy được.

*Nguồn: A. V. Aho và N. J. A. Sloane, "Some Doubly Exponential Sequences", The Fibonacci Quarterly 11 (1973).*

**Mười lăm phút.** Số mũ dùng làm tên mới cho một số được gọi là logarit của số ấy. Phải nói rõ là lũy thừa của số nào. Trong truyện này là 2, còn với Briggs là 10. John Napier công bố một bảng logarit vào năm 1614. Mùa hè năm sau, Henry Briggs đi mấy ngày đường từ London đến Edinburgh để gặp ông. Người ta kể rằng khi đứng trước mặt nhau, hai người im lặng ngắm nhau đầy thán phục gần mười lăm phút rồi mới có người mở lời. Sau đó Briggs tính toán nhiều năm liền. Cuốn sách năm 1624 của ông có logarit của 30 000 số, mỗi logarit viết đến 14 chữ số sau dấu phẩy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Henry Briggs", MacTutor History of Mathematics.*
