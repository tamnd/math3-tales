---
title: Mỗi năm một gương mặt mới
form: 2
quote: "Tôi chỉ tin những gì mình thấy, nên tôi chẳng bao giờ nhìn lại lần thứ hai."
by: "Ông Pirrakarr, người treo chân dung ở chiếu nghỉ thứ tư"
---

Ở chiếu nghỉ thứ tư, một năm trôi qua rất nhanh. Ông già Pirrakarr bện xong một sợi thừng là hết năm, và đến giờ đón khách. Năm thứ $n$, các ước nguyên tố của $2^n-1$ đến ăn tối. Ai đến lần đầu thì được treo chân dung lên tường. Ông Pirrakarr đang đóng đinh cho năm thứ sáu, và trên khung tranh ông đã viết sẵn: *Người mới*.

Chiếu nghỉ này cũng có một cánh cửa, trên cửa là một câu hỏi: *Những năm nào vị khách số 3 ngồi ăn một mình?* "Năm thứ hai," ông Pirrakarr nói. "Hôm ấy tôi có mặt. Từ đó đến giờ năm nào cũng có người mới. Còn sau này số 3 có lại phải ăn một mình hay không thì cứ chờ rồi biết."

Alice nhìn bức tường, rồi nhìn lên cầu thang, nơi còn chỗ cho rất nhiều khung tranh. Câu hỏi nói về mọi năm thì chờ đến bao giờ? Và có thật năm nào cũng có gương mặt mới không?

![Hình 1. Bức tường sau năm thứ năm. Khung tranh cho năm thứ sáu đã treo sẵn.](figs/01-vi.svg)

## Bốn bức chân dung và một cái đinh

Chuyện từ trước đến giờ là thế này. Năm thứ nhất $2^1-1=1$, mà 1 không có ước nguyên tố nào, nên chẳng ai đến và bếp cũng không đỏ lửa.

| Năm $n$ | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| $2^n-1$ | 3 | 7 | 15 | 31 |
| Khách | 3 | 7 | 3, 5 | 31 |
| Gương mặt mới | 3 | 7 | 5 | 31 |

"Bốn năm, bốn gương mặt mới," Oliver nói. "Thế là thành quy luật rồi." Ông Pirrakarr gật đầu. Ông bện, thắt đầu dây, và năm thứ sáu trôi qua. $2^6-1=63=3\cdot3\cdot7$. Có tiếng gõ cửa, và số 7 bước vào, ai cũng biết mặt. Sau số 7 là số 3, và sau số 3 lại là số 3, đội một chiếc mũ khác.

Không có ai mới. Ông Pirrakarr đứng một lúc trước khung tranh trống. "Thế là hết," ông nói. "Từ nay chẳng còn ai mới nữa." Ông cất búa và đem cho hết đinh. Con mèo Euclid chui vào khung tranh, thấy vừa khít, và nằm luôn ở đó.

::: {.verse}
**Khung tranh trống**

| Khung treo dành đón người chưa gặp,
| Cửa vọng ba lần tiếng gõ thưa.
| Bảy tới, ba theo, ba lại tới,
| Ba sau đổi mũ, vẫn người xưa.
|
| Khung chờ mãi chẳng ai vào ở,
| Mèo nhảy vào nằm, thấy thật vừa.
| Nghệ thuật ở đời hay đến thế:
| Tối nào cũng ngủ, vẫn người ưa!
:::

![Hình 2. Năm thứ sáu. Có ba lượt khách mà không có gương mặt mới, vì một vị đến hai lần.](figs/02-vi.svg)

Vậy mà ngay tối hôm sau có người phải cúi đầu mới qua được khung cửa. Đó là 127, bản thân là số nguyên tố, và chưa ai thấy mặt bao giờ. "Vẫn còn!" ông Pirrakarr reo lên. "Từ nay năm nào cũng có!" Chỉ trong hai buổi tối, lúc đầu ông tin *năm nào cũng có*, sau lại tin *chẳng năm nào có*, rồi lại tin *năm nào cũng có*. Chỉ nhìn bằng mắt thì ai cũng nghĩ vậy thôi.

## Bao giờ khách trở lại?

Ta hãy hỏi từng vị khách xem bao giờ thì họ đến. Ở chiếu nghỉ thứ nhất, ta đã đi vòng trên mặt số bằng cách gấp đôi. Trên mặt số 7 ta đi từ 1 sang 2, sang 4 rồi về 1. Vậy 7 là ước của $2^n-1$ sau 3 bước, sau 6 bước, sau 9 bước, và không vào năm nào khác. Số bước cho đến lần đầu trở về được gọi là cấp của 2. Ở đây, đó là năm vị khách đến lần đầu.

![Hình 3. Sáu vị khách trong hai mươi năm đầu. Ai đến lần đầu vào năm d thì trở lại vào mỗi bội của d. Lần đầu được vẽ to.](figs/03-vi.svg)

Vậy mỗi vị khách có nhịp riêng của mình. Số 3 hai năm đến một lần, số 5 bốn năm một lần, số 31 năm năm một lần. Một số nguyên tố là **gương mặt mới** của năm $n$ nếu cấp của 2 trên mặt số của nó đúng bằng $n$. Năm thứ sáu cần một số nguyên tố có vòng đi sáu bước, mà không có ai như thế cả.

Chiếu nghỉ thứ nhất còn cho biết cấp của 2 là ước của $p-1$. Vậy gương mặt mới của năm $n$ hơn một bội của $n$ đúng một đơn vị. Nhờ thế ta biết tìm ở đâu. Năm thứ mười một, những gương mặt có thể có chỉ nằm trong các số 12, 23, 34, 45, 56, 67, 78, 89 và tiếp nữa, mà trong tám số này chỉ có 23, 67 và 89 là số nguyên tố. Khỏi cần thử 3, 5, 7 hay 13. Quả nhiên $2^{11}-1=2047=23\cdot89$, hai gương mặt mới cùng lúc.

![Hình 4. Tìm gương mặt của năm thứ mười một. Gương mặt mới phải hơn một bội của 11 đúng một đơn vị và phải là số nguyên tố. Trong ba số còn lại có hai số là ước của 2047.](figs/04-vi.svg)

## Chia bỏ khách cũ

Không cần biết gương mặt mới là ai, ta vẫn thấy được chỗ của người ấy. Lấy năm thứ mười. Khách cũ là khách của những năm là ước của 10. Năm 2 gửi đến số 3, năm 5 gửi đến số 31. Ta chia bỏ hai số ấy:

$$1023:3:31=11$$

Còn lại một phần, và ở đây đó là gương mặt mới. Lấy $2^n-1$ chia cho phần riêng của mọi năm trước là ước của $n$, số còn lại gọi là *phần riêng* của năm $n$. Vậy ta tính lần lượt từ năm đầu. Phần riêng của năm 2 là 3, của năm 3 là 7, của năm 4 là $15:3=5$, còn của năm 6 là $63:(3\cdot7)=3$, tức là số 3 thứ hai. Các năm 2, 3, 4 và 6 là ước của 12, nên phần riêng của năm 12 là $4095:(3\cdot7\cdot5\cdot3)=13$.

| Năm $n$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $2^n-1$ | 63 | 127 | 255 | 511 | 1023 | 2047 | 4095 |
| Chia bỏ phần của các năm trước | 3, 7 | không có | 3, 5 | 7 | 3, 31 | không có | 3, 7, 5, 3 |
| Phần riêng của năm | 3 | 127 | 17 | 73 | 11 | 2047 | 13 |
| Gương mặt mới | không có | 127 | 17 | 73 | 11 | 23, 89 | 13 |

![Hình 5. Con số của các năm 6, 10 và 12 xếp thành khối. Khối xám là phần của các năm trước. Khối có màu là phần riêng của chính năm ấy. Khối màu cam khi trong đó có gương mặt mới. Ở năm 6 khối màu xanh, vì trong đó chỉ có một vị khách cũ.](figs/05-vi.svg)

Năm thứ sáu cũng còn lại một phần, đó là 3. Nhưng số 3 là khách cũ. Làm sao khách cũ lại lọt được vào phần riêng của một năm sau? Quy luật của ông Karrdom ở chiếu nghỉ thứ hai có câu trả lời. Trong $2^2-1$ có một thừa số 3. Đi từ năm 2 đến năm $2\cdot3$, số mũ có thêm một thừa số 3, nên độ sâu tăng một. Thừa số 3 thứ hai này không thuộc năm nào trước đó, vì thế rơi vào phần riêng của năm 6.

Ta hãy theo dõi khách số 7. Số 7 đến lần đầu vào năm 3, với một thừa số 7.

1. Số 7 trở lại vào các năm 6, 9, 12, 15 và 18. Ở những năm này số mũ $n$ không có thừa số 7, nên độ sâu vẫn là một. Thừa số 7 duy nhất ấy đã thuộc phần riêng của năm 3, không còn dư ra gì.
2. Đến năm $3\cdot7=21$, số mũ có một thừa số 7, và độ sâu tăng lên hai. Thừa số 7 thứ hai không thuộc năm nào trước đó. Vậy nó rơi vào phần riêng của năm 21.
3. Phép tính khớp với điều đó: $2^{21}-1=7\cdot7\cdot127\cdot337$. Chia bỏ số 7 của năm 3 và số 127 của năm 7 thì còn phần riêng $7\cdot337$. Khách cũ có mặt trong đó một lần, còn 337 là người mới.

Mọi vị khách cũ $p$ đến lần đầu vào năm $d$ đều như thế. Khách ấy chỉ lọt vào được ở các năm $d\cdot p$, $d\cdot p\cdot p$ và cứ thế tiếp, mỗi lần chỉ góp đúng một thừa số $p$. Lại vì $d$ là ước của $p-1$ nên mọi ước nguyên tố của $d$ đều nhỏ hơn $p$. Thế thì $p$ là ước nguyên tố *lớn nhất* của số năm. Mỗi số chỉ có một ước nguyên tố lớn nhất, nên nhiều nhất chỉ một khách cũ lọt vào được.

## Quá lớn so với một khách cũ

Bây giờ ta biết một năm không có gương mặt mới phải trông ra sao. Phần riêng của năm ấy phải là đúng một khách cũ, tức là ước nguyên tố lớn nhất của $n$. Năm thứ sáu xảy ra đúng chuyện này: phần riêng là 3, và ước nguyên tố lớn nhất của 6 cũng là 3. Nếu phần riêng lớn hơn số ấy thì trong đó phải có thêm gì khác, và cái khác ấy chỉ có thể là gương mặt mới.

![Hình 6. Phần riêng của mỗi năm đặt cạnh ước nguyên tố lớn nhất của số năm, đến năm 30. Trên thang dọc, lên một nấc là gấp đôi, nên lên năm nấc là gấp 32 lần. Chỉ ở năm 6 hai số bằng nhau.](figs/06-vi.svg)

Các phần riêng lúc lên lúc xuống, nhưng nhìn chung vọt lên cao, còn ước nguyên tố lớn nhất của $n$ thì không bao giờ vượt quá chính $n$. Phần riêng của năm 7 là 127, so với 7. Phần riêng của năm 29 hơn năm trăm triệu, so với 29. Sau năm 6, phần riêng nhỏ nhất là số 11 của năm 10, mà khách cũ ở đó chỉ có thể là 5. Hình vẽ cho thấy điều ấy đến năm 30. Còn việc phần riêng thắng ở *mọi* năm về sau thì nhà toán học Đan Mạch Bang đã chứng minh năm 1886. Phép ước lượng của ông khá dài, và ta tin lời ông ở chỗ này. Còn một điều nữa ta cũng tạm tin: năm nào phép chia bỏ các phần cũ cũng hết, không dư. Đến năm 30 thì máy tính đã thử cả hai điều.

Vậy bức tường có một quy luật, và quy luật có một ngoại lệ: từ năm thứ hai trở đi, năm nào cũng có gương mặt mới, trừ năm thứ sáu.

Bây giờ trả lời được cánh cửa mà không ai phải chờ. Sau năm thứ hai, số 3 không còn là người mới. Mỗi năm về sau, trừ năm thứ sáu, đều có người mới ngồi vào bàn, nên số 3 không ngồi một mình. Năm thứ sáu thì có số 7. Khách số 3 chỉ ăn một mình vào năm 2. Viết bằng ký hiệu: $2^n-1=3^k$ với $k\ge1$ chỉ xảy ra ở $2^2-1=3$. Alice viết số *2* lên cửa, và cửa mở. Ta còn được tặng thêm một món quà: các số nguyên tố không bao giờ hết, vì nếu hết thì sẽ có ngày chẳng còn ai để làm người mới.

## Nhà khác, ngoại lệ khác

Nếu danh sách khách lấy từ $3^n-1$, hay từ $5^n-3^n$, thì có như vậy không? Lấy hai số $a>b$ không có ước nguyên tố chung, rồi mời các ước nguyên tố của $a^n-b^n$. Karl Zsigmondy tìm ra câu trả lời năm 1892. Từ năm thứ hai trở đi năm nào cũng có gương mặt mới, chỉ có hai loại ngoại lệ. Một là số $2^6-1$ của ta. Loại kia chỉ có thể xảy ra ở năm thứ hai.

| Năm thứ hai | Tách thành | Gương mặt mới |
|---|---|---|
| $4^2-1=15$ | $3\cdot5$ | 5 |
| $5^2-2^2=21$ | $3\cdot7$ | 7 |
| $3^2-1=8$ | $2\cdot4$ | không có |
| $5^2-3^2=16$ | $2\cdot8$ | không có |
| $7^2-1=48$ | $6\cdot8$ | không có |

Lý do nằm ở cột giữa. Ta có $a^2-b^2=(a-b)(a+b)$, và $a-b$ là con số của năm thứ nhất. Gương mặt mới chỉ có thể đến từ $a+b$. Nếu $a+b$ là một lũy thừa của 2, như 4 hay 8, thì nó chỉ mời được một mình số 2. Khi ấy $a$ và $b$ cùng lẻ, hiệu của chúng chẵn, và số 2 đã có mặt từ năm thứ nhất. Còn nếu $a+b$ có một ước nguyên tố lẻ thì đó là người mới, vì nếu số ấy cũng là ước của $a-b$ thì nó phải là ước của cả $a$ lẫn $b$.

"Vậy là tôi đúng," ông Pirrakarr nói. "Năm nào cũng có người mới." "Chỉ trừ," Alice nhắc. "Chỉ trừ," ông thừa nhận, rồi viết hai chữ ấy lên khung tranh, ngay dưới con mèo.

## Con đường đã đi

![Hình 7. Từ khung tranh trống đến quy luật có một ngoại lệ.](figs/07-vi.svg)

::: {.verse}
**Phần còn lại**

| Phần của năm xưa chia bỏ hết,
| Trên bàn còn lại, hãy nhìn qua.
| Nếu lớn hơn người quen cũ ấy
| Thì ngoài thềm có khách phương xa.
|
| Khách cao hay thấp chưa ai thấy,
| Chẳng biết tên thì cứ rót trà.
| Riêng cái khung năm thứ sáu đó
| Mèo nằm rồi, chớ gọi mèo ra.
:::

Ông Pirrakarr đi xin lại số đinh đã cho. Bên kia cánh cửa thoảng mùi dầu và mùi đồng thau. "Thừa ba," một giọng trầm nói. "Lại thừa ba." Alice dừng bước. Ở đây cô đã học được rằng có người nhất định phải đến. Liệu có cách nào thấy được rằng một điều *không bao giờ* đến, dù ta thử bao lâu đi nữa?

## Bí mật toán học

> **Gương mặt mới.** Cho các số nguyên $a>b\ge1$ với $\gcd(a,b)=1$. Số nguyên tố $p$ là **ước nguyên tố nguyên thủy** của $a^n-b^n$ nếu $p\mid a^n-b^n$ nhưng $p\nmid a^k-b^k$ với mọi $k$ thỏa mãn $1\le k<n$.
>
> **Khi nào thì đến.** Với $b=1$, điều đó nói rằng cấp của $a$ modulo $p$ đúng bằng $n$. Khi đó $n\mid p-1$, tức là $p\equiv1\pmod n$. Số nguyên tố $p$ là ước của $a^m-1$ khi và chỉ khi $n\mid m$.
>
> **Định lý Zsigmondy.** Với $n\ge2$, số $a^n-b^n$ có ước nguyên tố nguyên thủy, trừ các trường hợp sau:
>
> $$\begin{gathered}
> a=2,\quad b=1,\quad n=6\\
> n=2\ \text{ và }\ a+b\ \text{ là một lũy thừa của }2
> \end{gathered}$$

Cách đọc ký hiệu: $\gcd(a,b)=1$ nói rằng $a$ và $b$ nguyên tố cùng nhau, tức là không có ước nguyên tố chung. $p\nmid N$ nói rằng $p$ không phải ước của $N$. Trong tên "ước nguyên tố nguyên thủy", chữ *nguyên thủy* có nghĩa là "có mặt lần đầu".

Phần riêng của năm $n$ cũng có tên. Đó là $\Phi_n(2)$, giá trị tại 2 của đa thức chia đường tròn thứ $n$, và $2^n-1$ là tích các $\Phi_d(2)$ với $d$ chạy qua mọi ước của $n$, trong đó $\Phi_1(2)=1$. Trong truyện, ta đã chứng tỏ rằng nhiều nhất một số nguyên tố cũ là ước của $\Phi_n(2)$, rằng số ấy chỉ có mặt một lần, và rằng đó là ước nguyên tố lớn nhất của $n$. Ta chưa chứng tỏ rằng $\Phi_n(2)$ lớn hơn số nguyên tố ấy với mọi $n>6$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Gương mặt mới | Chấm to đứng đầu một hàng | Nói về lần đầu một số nguyên tố có mặt |
| Nhịp của khách | Những chấm cách đều nhau | Biết năm $n$ có ai đến |
| Hơn một bội của $n$ đúng một | Các số 23, 67, 89 của năm 11 | Chỉ phải tìm ước nguyên tố ở ít chỗ |
| Phần riêng của một năm | Những khối xám được chia bỏ | Thấy còn lại một phần mới |
| Khách cũ đến hai lần | Số 3 đội chiếc mũ khác | Hiểu ngoại lệ ở năm 6 |
| Danh sách ngoại lệ | Con mèo trong khung tranh | Kể tên chúng mỗi lần dùng định lý |

## Thử nghĩ xem

1. Số nguyên tố nào là mới trong $3^4-1$? Các năm trước là $3^1-1$, $3^2-1$ và $3^3-1$.
2. Khách số 73 đến lần đầu vào năm 9. Đến năm 30 thì vị ấy đến vào những năm nào? 73 có hơn một bội của 9 đúng một đơn vị không?
3. Hãy tìm phần riêng và gương mặt mới của năm 14. Khách của năm 2 và năm 7 thì đã biết.

::: {.answers}
**Lời giải.** 1. $3^4-1=80=2^4\cdot5$. Các số trước đó là 2, 8 và 26, không số nào chia hết cho 5. Vậy 5 là mới. 2. Vào các năm 9, 18 và 27. Có, vì $73=8\cdot9+1$. 3. $2^{14}-1=16\,383$. Chia bỏ 3 và 127 thì còn 43, là số nguyên tố và bằng $3\cdot14+1$.
:::

## Ghi chú lịch sử

**Bang và Zsigmondy.** A. S. Bang công bố định lý của mình năm 1886 trên một tạp chí Đan Mạch: với số mũ lớn hơn 2, lúc nào cũng có một ước nguyên tố chưa từng gặp, ngoại lệ duy nhất là $2^6-1$. Karl Zsigmondy chứng minh định lý cho $a^n-b^n$ năm 1892. Năm 1904, George Birkhoff và Harry Vandiver tìm lại định lý tổng quát, và tên gọi "ước nguyên thủy" là của hai ông. Leonard Dickson đưa ra một chứng minh khác năm 1905. Vậy là trong vòng hai mươi năm, vẫn bức tường ấy mà người ta ngắm bốn lần, và lần nào cũng có một khung tranh không có ai.

*Nguồn: L. E. Dickson, "History of the Theory of Numbers", tập I, 1919, chương XVI; E. W. Weisstein, "Zsigmondy Theorem", MathWorld.*

**Số 47 gõ cửa.** Năm 1603, Pietro Cataldi viết rằng $2^n-1$ là số nguyên tố với $n=17$, $19$, $23$, $29$, $31$ và $37$. Ông đúng ở 17, 19 và 31, sai ở 23, 29 và 37. Năm 1640, Pierre de Fermat tìm ra chỗ sai ở 23 và 37, còn năm 1738 Leonhard Euler tìm ra chỗ sai ở 29. Với 23, quy luật trong truyện này giúp ta tìm ra ngay. Con số ấy là $8\,388\,607$, nhưng gương mặt mới phải hơn một bội của 23 đúng một đơn vị. Những số đầu tiên như thế là 24 và 47, mà 47 là số nguyên tố và là ước của nó. Chỉ cần thử đúng một số.

*Nguồn: C. Caldwell, "Mersenne Primes: History, Theorems and Lists", The PrimePages.*
