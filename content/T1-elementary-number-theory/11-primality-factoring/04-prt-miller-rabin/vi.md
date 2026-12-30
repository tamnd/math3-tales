---
title: Ba trên bốn
form: 2
quote: "Một! Dư một! Giờ thì cho em xin câu hỏi ạ. Em chưa ôn tới đoạn có câu hỏi."
by: "Số 2047, trước ô cửa sổ"
---

Dải giấy nhặt từ giỏ rác dài đến nỗi Alice phải mang ra bậc thềm trên sườn đồi mới trải hết được, mỗi bậc một con số. Chiếc máy bên trái in nó ra từ hồi còn dùng câu hỏi cũ với cả số mũ, đúng hôm $561$ được phát huy hiệu. Bậc trên cùng là $263$, bậc dưới là $166$, rồi $67$, rồi $1$, và bậc cuối lại là $1$.

Số nào cũng là bình phương của số ở bậc trên, lấy số dư modulo $561$. Từ trước tới giờ bác gác cửa chỉ đọc bậc dưới cùng. Ở đó ghi $1$, và với bác thế là đủ. Oliver hỏi mấy bậc kia thì có gì mà xem. Chẳng qua là đường đi thôi.

Một con số tới nơi thì nói đúng, nhưng dọc đường nó để lộ điều gì?

![Hình 1. Dải giấy của 561 trên bậc thềm. Mỗi số dư là bình phương của số dư ở bậc trên.](figs/01-vi.svg)

## Đi xuống từng bậc

Câu hỏi cũ là $2^{560}$. Số $560$ chia đôi được nhiều lần: $560$, $280$, $140$, $70$, $35$. Số $35$ lẻ nên phải dừng. Giờ đọc ngược lại. Trước hết tính $2^{35}$, rồi bình phương bốn lần: mỗi lần bình phương thì số mũ gấp đôi, từ $35$ lên $70$, $140$, $280$ rồi $560$. Thứ tự này khác thứ tự của Alice hôm đầu tiên, nhưng giá thì như nhau.

| Số mũ | 35 | 70 | 140 | 280 | 560 |
|---|---:|---:|---:|---:|---:|
| Số $561$ nói | 263 | 166 | **67** | 1 | 1 |

Sau số $1$ đầu tiên thì không còn chuyện gì xảy ra nữa, vì $1\cdot1=1$. Bậc đáng xem là bậc ngay trước đó. Ở đấy có số $67$, và bình phương của $67$ là $1$. Số nguyên tố có làm thế được không?

## Bình phương của ai bằng 1?

Ta hỏi chuyện này ở một chiếc bàn nhỏ hơn trước. Chỗ $x$ mà $x^2\equiv1$ gọi là một **căn bậc hai của 1**. Trong các số thường ngày thì chỉ có hai căn là $1$ và $-1$. Ở bàn có $p$ chỗ với $p$ là số nguyên tố lẻ cũng chỉ có thế. Tích $x^2-1=(x-1)(x+1)$ chia hết cho $p$ nên một trong hai thừa số chia hết cho $p$, vậy $x$ là $1$ hoặc $-1$.

Nhưng thử bàn $15$ chỗ xem. $4\cdot4=16$ dư $1$. $11\cdot11=121=8\cdot15+1$ cũng dư $1$. Vậy ở đây số $1$ có bốn căn: $1$, $4$, $11$ và $14$. Hai căn dôi ra từ đâu tới? Hãy nhìn hai ước nguyên tố $3$ và $5$, mỗi ước một chiếc bàn nhỏ. Ở mỗi bàn, căn của $1$ chỉ được đứng ở $1$ hoặc ở $-1$. Vậy là bên trái có hai cách chọn, bên phải cũng hai cách.

![Hình 2. Bốn căn bậc hai của 1 modulo 15. Mỗi căn chọn 1 hoặc −1 ở bàn 3 chỗ, rồi chọn 1 hoặc −1 ở bàn 5 chỗ.](figs/02-vi.svg)

Cả hai bàn nhỏ cùng nói $1$ thì đó là số $1$. Cả hai cùng nói $-1$ thì đó là $14$, tức là $-1$. Ở hai căn kia thì bàn này nói một đằng, bàn kia nói một nẻo: $4$ là $1$ ở bàn trái và $-1$ ở bàn phải, còn $11$ thì ngược lại. Căn như $4$ hay $11$, không phải $1$ cũng không phải $-1$, ta gọi là **căn giả**. Số nguyên tố thì không có căn giả nào.

Căn giả còn để lộ nhiều hơn. Vì $4$ đứng ở chỗ $1$ của bàn $3$ chỗ nên $4-1$ chia hết cho $3$. Vì $4$ đứng ở chỗ $-1$ của bàn $5$ chỗ nên $4+1$ chia hết cho $5$. Thế là $\gcd(3,15)=3$ và $\gcd(5,15)=5$ chính là hai ước nguyên tố của $15$.

Giờ quay lại bậc thềm. Số $67$ không phải $1$, cũng không phải $560$, vậy mà bình phương lại là $1$. Vậy $561$ không phải số nguyên tố. Hơn nữa

$$66\cdot68=4488=8\cdot561$$

Tích này chia hết cho $561$, mà cả $66$ lẫn $68$ đều không chia hết cho $561$. Vậy các ước nguyên tố của $561$ nằm rải ở cả hai bên. Tìm ước chung lớn nhất thì nhanh, cứ chia lấy dư: $561=8\cdot66+33$, mà $66$ chia hết cho $33$. Vậy $\gcd(66,561)=33$, và tương tự $\gcd(68,561)=17$. Mà $33\cdot17=561$. Số $67$ trên dải giấy cho thấy $561$ là hợp số, và chỉ cần tính thêm hai ước chung lớn nhất là ta có hai ước của nó.

![Hình 3. Bình phương của 67 là 1 nên 66 · 68 chia hết cho 561. Ước 33 của 561 nằm trong 66, ước 17 nằm trong 68.](figs/03-vi.svg)

## Dải giấy của một số nguyên tố

Vậy dải giấy của số nguyên tố phải theo một quy tắc nghiêm ngặt. Bậc cuối là $1$, như Fermat đã nói. Còn ngay trước số $1$ đầu tiên phải là $-1$, trừ khi dải giấy vừa mở ra đã là $1$. Ta xem số nguyên tố $577$. Ở đây $576=2^6\cdot9$ nên có bảy bậc.

| Số mũ | 9 | 18 | 36 | 72 | 144 | 288 | 576 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số $577$ nói | 512 | 186 | 553 | **576** | 1 | 1 | 1 |

$576$ là chỗ ngay trước chỗ $0$, tức là $-1$. Mọi thứ đâu vào đấy. Đó là **phép kiểm tra Miller-Rabin**: lấy phần lẻ của $n-1$, tính một lũy thừa, bình phương cho tới bậc cuối, rồi nhìn chỗ ngay trước số $1$ đầu tiên. Một số vượt qua được nếu dải giấy mở đầu bằng $1$, hoặc nếu ở đâu đó phía trên bậc cuối có $-1$. Không thì là hợp số.

Giá không đắt hơn phép kiểm tra Fermat. Theo thứ tự này thì đằng nào cũng phải tính các bình phương ấy, chỉ là lâu nay tính xong thì vứt. Chiếc máy thứ hai cũng không cần nữa, bác gác cửa cho nó nghỉ phép. Nghe nói chiếc máy bên trái chẳng hay biết gì.

Dải giấy của cánh cửa chỉ có hai bậc, vì $2\,021\,026=2\cdot1\,010\,513$ mà $1\,010\,513$ là số lẻ. Trên đó ghi $504\,366$ và $414\,493$. Tới cuối cũng không thấy số $1$ nào. Vậy số trên cửa là hợp số, nhưng lần này ta không được biếu ước nào. Chỉ khi dải giấy tới được $1$ qua một căn giả thì mới có quà.

## Con số hét to

Oliver bảo vậy thì cứ dùng cơ số $2$ mãi là xong, vì với số $2$ thì đến $561$ cũng bị bắt. Kế tiếp trong hàng là số $2047$. Bác gác cửa chưa kịp mở miệng nó đã hét lên là một, dư một, một. Oliver khen nó nhanh.

::: {.verse}
**Trò nhanh nhảu**

| Bác chưa kịp hỏi đã thưa:
|     "Một rồi, dư một!" như vừa học qua.
| Bác bèn hỏi đến số ba,
|     Bỗng dưng im bặt, nhìn xa nhìn gần.
| Số hai thuộc đến mười phần,
|     Số ba thì lại bần thần ngó quanh.
:::

Số $2047$ nhanh là có lý do. $2^{11}=2048=2047+1$, nên $2^{11}$ dư $1$. Phần lẻ của $2046$ là $1023$, mà $1023=93\cdot11$. Vậy $2^{1023}$ là $93$ thừa số $2^{11}$ nhân với nhau, và cũng dư $1$. Dải giấy mở đầu ngay bằng $1$, và con số vượt qua. Nhưng $2047=23\cdot89$. Với cơ số $3$, dải giấy là $1565$, $1013$, và thế là hết hét. $2047$ là hợp số lẻ nhỏ nhất vượt qua được với cơ số $2$.

Một hợp số vượt qua được với cơ số $a$ gọi là **số giả nguyên tố mạnh** cơ số $a$. Vậy ở đây bác gác cửa cũng không được dùng mãi một cơ số. Bác bốc thăm khi con số đã đứng trước cửa sổ.

## Còn bao nhiêu cơ số bị lừa?

Đến nay ta đã hỏi $561$ ba câu hỏi khác nhau, câu nào cũng hỏi với đủ $320$ cơ số không có ước chung với nó.

![Hình 4. Số 561 có 320 cơ số không có ước chung với nó. Ở câu hỏi thứ nhất, cả 320 cơ số bị lừa, ở câu thứ hai còn 80, ở câu thứ ba còn 10.](figs/04-vi.svg)

Còn mười. Đó là $1$, $50$, $101$, $103$, $256$ và năm số ấy với dấu trừ: $560$, $511$, $460$, $458$, $305$, vì $560$ là $-1$, $511$ là $-50$, và cứ thế. Với câu hỏi cũ, $561$ là loại khó trị nhất, vì cả $320$ cơ số đều bị lừa. Với câu hỏi mới thì nó lại dễ. Đây là số cơ số bị lừa của vài hợp số. Lần này ta đếm mọi cơ số từ $1$ đến $n-1$.

| $n$ | Cơ số bị lừa | Trong $n-1$ cơ số | Tỉ lệ |
|---:|---:|---:|---|
| 9 | 2 | 8 | đúng một phần tư |
| 15 | 2 | 14 | đúng một phần bảy |
| 49 | 6 | 48 | đúng một phần tám |
| 91 | 18 | 90 | đúng một phần năm |
| 561 | 10 | 560 | chưa tới một phần năm mươi |

Trong bảng, tệ nhất là một phần tư, và không bao giờ tệ hơn. Với mọi hợp số lẻ $n$, nhiều nhất một phần tư số cơ số từ $1$ đến $n-1$ bị lừa. Michael Rabin và Louis Monier đã chứng minh điều này. Ở đây ta không trình bày chứng minh, chỉ tạm tin. Bước đầu là ghép cặp như với hai chiếc máy, và cách ấy cho ta một nửa. Muốn xuống tới một phần tư thì phải đếm rất cẩn thận trên từng chiếc bàn nhỏ.

Vậy ít nhất ba phần tư số cơ số nói thật. Mỗi câu hỏi ngẫu nhiên để lọt một hợp số với xác suất nhiều nhất $\frac14$, và khi các câu hỏi độc lập thì các xác suất nhân với nhau.

![Hình 5. Mỗi lần hỏi, hình vuông bị cắt làm bốn. Phần màu cam là phần hi vọng còn lại của một hợp số.](figs/05-vi.svg)

Sau năm câu, xác suất ấy nhiều nhất là $\frac1{1024}$, sau mười câu thì chưa tới một phần triệu. Hai chiếc máy phải hỏi hai mươi câu mới được như vậy. Với những số không dài lắm, còn có cả một danh sách cố định. Số lẻ nào lớn hơn $37$ và dưới $3\cdot10^{23}$ mà vượt qua được với mọi cơ số nguyên tố từ $2$ đến $37$ thì là số nguyên tố. Jonathan Sorenson và Jonathan Webster đã chứng minh điều này, có máy tính giúp. Không thể thử từng số một trong ngần ấy số, nhưng hai ông chỉ ra được rằng chỉ cần thử những số có dạng đặc biệt. Trong phạm vi ấy, phép kiểm tra là một chứng minh. Ra ngoài phạm vi ấy thì vẫn còn một chút ngờ.

## Con đường đã đi

![Hình 6. Từ dải giấy trong giỏ rác đến ba trên bốn.](figs/06-vi.svg)

::: {.verse}
**Trên bậc thềm**

| Xuống thềm nhìn kỹ từng nơi,
|     Trước khi tới một, bạn ơi hãy dừng.
| Gặp ngay trừ một thì mừng,
|     Dấu này tạm đóng, xin đừng vội tin.
| Còn ai lạ mặt đứng nhìn,
|     Hai tay hai mảnh, tự mình khai ra.
:::

Số $577$ đứng ở cửa sổ từ trưa. Nó đã trả lời mười câu hỏi bốc bằng đồng xu, và dải giấy nào của nó cũng đâu vào đấy. Bác gác cửa phát huy hiệu, xếp nó vào một cái hộp lót rơm rồi gửi xuống xưởng khóa. Alice hỏi giờ bác đã chắc chưa. Gần chắc, bác nói. Bác nói nhỏ, và không ghi điều đó lên tờ giấy nào. Ở dưới xưởng, người ta sẽ mở hộp, xoay con số một vòng và tìm chữ ký. Ai dám ký rằng một số là số nguyên tố, khi mọi câu hỏi trên đời chỉ nói được hai chữ "gần chắc"?

## Bí mật toán học

> **Căn bậc hai của 1:** nếu $p$ là số nguyên tố lẻ và $x^2\equiv1\pmod p$ thì $x\equiv1$ hoặc $x\equiv-1\pmod p$.
>
> **Phép kiểm tra Miller-Rabin:** cho $n>1$ lẻ, $n-1=2^sd$ với $d$ lẻ, và $1\le a\le n-1$. Ta nói $n$ vượt qua phép kiểm tra với cơ số $a$ khi và chỉ khi $a^d\equiv1\pmod n$, hoặc $a^{2^rd}\equiv-1\pmod n$ với một $r$ nào đó thỏa mãn $0\le r<s$. Số nguyên tố lẻ vượt qua với mọi cơ số như thế. Nếu $n$ không vượt qua thì $n$ là hợp số.
>
> **Định lý Rabin và Monier:** một hợp số lẻ $n$ vượt qua với nhiều nhất $\frac{n-1}4$ cơ số trong các cơ số $1,\dots,n-1$. Vì vậy, xác suất để $n$ vượt qua $t$ phép kiểm tra ngẫu nhiên độc lập không vượt quá $4^{-t}$.
>
> **Ước số biếu không:** nếu $x^2\equiv1\pmod n$ và $x\not\equiv\pm1\pmod n$ thì $\gcd(x-1,n)$ là một ước của $n$ khác $1$ và khác $n$.

Cách đọc các ký hiệu: $s$ cho biết $n-1$ chia đôi được mấy lần, $d$ là phần lẻ còn lại. Các số mũ $d,2d,4d,\dots,2^sd$ là các bậc thềm từ trên xuống dưới. $\pm1$ nghĩa là "$1$ hoặc $-1$", và $-1$ là chỗ $n-1$.

Vì sao số nguyên tố phải vượt qua? Theo Fermat, bậc cuối là $1$. Từ đó đi ngược lên. Hễ bậc này là $1$ thì bậc trên là một căn của $1$, tức là $1$ hoặc $-1$. Hoặc ta gặp một số $-1$, hoặc ta lên tới bậc trên cùng mà vẫn thấy $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Căn bậc hai của 1 | Hai chiếc bàn nhỏ nói không giống nhau | Biết vì sao $15$ có bốn căn mà số nguyên tố lẻ chỉ có hai |
| Phép kiểm tra Miller-Rabin | Dải giấy trên bậc thềm | Lật tẩy một số nhờ những bình phương đằng nào cũng phải tính |
| Căn giả | Số $67$ ở bậc ngay trước số $1$ | Được biếu một ước |
| Số giả nguyên tố mạnh | Số $2047$ hét trước khi nghe câu hỏi | Nhớ phải bốc thăm cơ số |
| Nhiều nhất một phần tư | Hình vuông cắt làm bốn, rồi lại làm bốn | Biết hỏi bao nhiêu câu thì mối ngờ đủ nhỏ |

## Thử nghĩ xem

1. Với $1105$ và cơ số $2$, dải giấy ghi $967, 259, 781, 1, 1$. Bậc nào làm nó lộ, và từ đó ta được những ước nào?
2. Modulo $9$ thì $1$ có những căn nào? Số $9$ là hợp số, sao lại không có căn giả?
3. Nếu chỉ tính $a^{n-1}$ rồi bỏ luôn các bậc khác, vì dòng cuối mới là dòng đáng xem, thì chuyện gì xảy ra?

::: {.answers}
**Lời giải.** 1. Bậc $781$, vì bình phương của nó là $1$ mà nó không phải $1$ cũng không phải $1104$. $\gcd(780,1105)=65$ và $\gcd(782,1105)=17$, mà $65\cdot17=1105$. 2. Chỉ có $1$ và $8$. Một số lẻ muốn có căn giả phải có hai chiếc bàn nhỏ khác nhau, mà $9=3\cdot3$ chỉ có ước nguyên tố $3$. Những số như $9$ bị bắt bằng cách khác: với phần lớn cơ số, dải giấy của chúng không kết thúc ở $1$. 3. Ta quay về phép kiểm tra Fermat, và $561$ lọt qua với $320$ cơ số thay vì $10$. Giá thì vẫn thế.
:::

## Ghi chú lịch sử

**Bỏ đi một giả thuyết.** Năm 1975, Gary Miller tìm ra một phép kiểm tra vừa nhanh vừa cho câu trả lời chắc chắn. Nhưng nó dựa vào một phỏng đoán nổi tiếng là giả thuyết Riemann mở rộng, mà đến nay, năm 2026, vẫn chưa ai chứng minh được. Ít lâu sau, Michael Rabin sửa lại: thay cho phỏng đoán, ông dùng cơ số ngẫu nhiên. Bây giờ câu trả lời có thể sai với một xác suất nhỏ mà ta biết trước, nhưng không cần dựa vào điều gì chưa được chứng minh. Phép kiểm tra của Miller chỉ chắc chắn nếu phỏng đoán kia đúng. Chặn trên cho khả năng sai của Rabin thì đã được chứng minh hẳn hoi. Phép kiểm tra mang tên cả hai người, và nó đọc đúng dải giấy mà máy đằng nào cũng in ra.

*Nguồn: M. Agrawal, N. Kayal và N. Saxena, "PRIMES is in P", phần mở đầu. M. O. Rabin, "Probabilistic algorithm for testing primality", Journal of Number Theory 12 (1980), trang 128 đến 138. J. Sorenson và J. Webster, "Strong pseudoprimes to twelve prime bases", Mathematics of Computation 86 (2017), trang 985 đến 1003.*
