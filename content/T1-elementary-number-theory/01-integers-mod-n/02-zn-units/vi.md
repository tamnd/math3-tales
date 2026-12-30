---
title: Ai quay lại được
form: 2
quote: "Đúng áo của tôi rồi. Tôi nhận ra nhờ cái cúc không còn ở đó."
by: "một ông khách, nói với đống bốn chiếc áo khoác"
---

Bác Karrdom trông coi dây thừng của tất cả các quả chuông, và người bác rộng bằng hai chiếc áo khoác. Mỗi khi bác từ gác dây bước xuống, tiền sảnh ngọn tháp tối hẳn đi. Tối hôm ấy có mười hai vị khách ướt sũng đứng đợi, cầm vé từ $0$ đến $11$. Giữa sảnh là chiếc giá treo áo hình tròn có mười hai cái móc, cũng đánh số từ $0$ đến $11$.

Hai người đến liền nhau thì không nên giằng co tay áo ở cùng một chỗ. Vì thế bác Karrdom có một quy tắc cho áo khoác: *Lấy số vé nhân với 5 rồi treo áo vào móc ấy. Hết móc 11 thì quay lại móc 0.* Khách số $1$ tới móc $5$, khách số $2$ tới móc $10$. Khách số $3$ tính ra $15$, tức là móc $3$. Ai cũng có chỗ, và cuối cùng mỗi móc treo đúng một chiếc áo.

Rồi một bà khách chỉ lên móc $8$, hỏi áo của ai đang nhỏ nước xuống giày bà. Bác Karrdom đặt tay lên chiếc thắt lưng có mười một nút thắt của mình và chậm rãi suy nghĩ. Quy tắc dẫn từ khách tới móc. Liệu có một quy tắc dẫn ngược từ móc về khách không?

## Đường về từ móc số tám

"Thì chia cho năm," Oliver nói. Nhưng tám phần năm thì đâu phải là một cái móc. Alice thử với mấy bước đã biết. Móc $5$ là của khách số $1$. Lấy $5$ nhân với $5$ lần nữa, cô được $25=2\cdot12+1$, tức là chỗ số $1$. Lần nhân thứ hai đã gỡ được lần nhân thứ nhất. Cô làm y như thế với móc $8$: $5\cdot8=40=3\cdot12+4$. Chiếc áo ấy của khách số $4$.

Đây không phải chuyện may rủi của riêng số $8$. Nhân với $5$ hai lần liền là nhân với $25$, mà $25\equiv1\pmod{12}$. Bởi thế vị khách nào cũng về lại đúng số vé của mình. Hai số $a$ và $b$ có $ab\equiv1\pmod n$ thì gọi là **nghịch đảo** của nhau. Số nào có nghịch đảo thì gọi là **khả nghịch** modulo $n$. Nhân với một số khả nghịch là một phép nhân gỡ lại được, và muốn gỡ thì ta nhân thêm một lần nữa.

Số để gỡ không nhất thiết là chính số cũ. Với bảy móc thì $3\cdot5=15\equiv1$, nên ở đó $5$ gỡ được $3$. Không thể có hai số khác nhau cùng gỡ một số. Giả sử cả $b$ lẫn $c$ đều gỡ được $a$, ta hãy nhìn vào tích $b\cdot a\cdot c$. Tính $b\cdot a$ trước thì được $1$, còn lại $c$. Tính $a\cdot c$ trước thì cũng được $1$, còn lại $b$. Vẫn chỉ là một tích ấy, vậy $b\equiv c$.

## Ba đống áo

Oliver thấy nhân với $5$ mệt quá. Cậu đề nghị tối hôm sau nhân với $4$, vì $4$ nhỏ hơn, đỡ phải đi xa.

![Hình 1. Chiếc giá treo áo theo hai quy tắc. Số móc ghi trong vòng tròn, số vé của các áo ghi bên ngoài.](figs/01-vi.svg)

| Vé | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Móc, nhân 5 | 0 | 5 | 10 | 3 | 8 | 1 | 6 | 11 | 4 | 9 | 2 | 7 |
| Móc, nhân 4 | 0 | 4 | 8 | 0 | 4 | 8 | 0 | 4 | 8 | 0 | 4 | 8 |

Kết quả là ba đống, mỗi đống bốn chiếc áo, và chín cái móc bỏ trống. Bác Karrdom "hừm" một tiếng, mà riêng tiếng "hừm" ấy cũng mất một lúc mới xong. Trên móc $8$ có áo của các khách $2$, $5$, $8$ và $11$. Có quy tắc nào đi nữa, chỉ thấy số $8$ thì cũng chịu, chẳng biết là ai trong bốn người ấy. Phép nhân với $4$ đã làm mất điều đó rồi. Một ông khách nhận ra áo mình nhờ thiếu một cái cúc. Ba người kia vẫn còn đang tìm.

::: {.verse}
**Chiếc áo lạc**

| Áo treo theo số bốn,
| Trên chiếc giá hình tròn.
| Quay về tôi tìm lại,
| Nhìn mãi, mắt muốn mòn.
|
| Số bốn gom thành đống,
| Bốn chiếc giống hệt nhau.
| Số năm chia mỗi móc
| Một chiếc, tìm ra mau.
:::

## Bước chân chạm tới móc số một

Vì sao $5$ được mà $4$ không? Bác Karrdom lấy sợi dây buộc từ móc này sang móc kia, lần nào cũng đi tiếp cùng một số móc, cho đến khi về lại móc $0$.

![Hình 2. Sợi dây đi qua mười hai cái móc. Mỗi bước 5 móc thì dây chạm đủ mười hai móc. Mỗi bước 4 hay 3 móc thì dây khép lại sớm và bỏ qua móc 1.](figs/02-vi.svg)

Nghịch đảo của $a$ chính là số bước, mỗi bước dài $a$ móc, để dừng ở móc $1$. Vậy tất cả chỉ còn là chuyện sợi dây có chạm móc $1$ hay không. Bước dài $4$ thì đi từ bội của bốn sang bội của bốn, mà một vòng $12$ móc cũng là bội của bốn. Sợi dây không bao giờ rời khỏi các móc $0,4,8$. Tương tự, nếu $a$ và $n$ có một ước chung $d$ lớn hơn $1$ thì mọi bước đều dừng ở bội của $d$, mà móc $1$ không phải là bội của $d$.

Còn $5$ và $12$ không có ước chung nào ngoài $1$. Nếu hai vị khách $j$ và $k$ gặp nhau ở một móc thì $12$ chia hết $5\cdot(j-k)$. Theo quy tắc lần về đầu tiên, bên chiếc bàn tròn ở truyện trước, thì $12$ phải chia hết $j-k$, và hai người ấy hóa ra là một. Vì thế cả mười hai móc đều có áo, kể cả móc $1$. Lập luận này chỉ cần một điều: $a$ và $n$ không có ước chung nào ngoài $1$, tức là hai số **nguyên tố cùng nhau**. Khi ấy $a$ khả nghịch, còn ngoài ra thì không.

Số to hay nhỏ chẳng quan trọng. Với mười hai móc, các số $2$, $3$ và $4$ đều hỏng, còn $11$ thì khả nghịch: đó là lùi một móc, và $11\cdot11=121\equiv1$.

## Có số 1 hoặc có số 0

Alice đi tìm các số khả nghịch trong bảng nhân của mười hai cái móc. Cô đánh dấu mọi số $1$ và mọi số $0$.

![Hình 3. Các tích với mười hai móc. Các hàng 1, 5, 7 và 11 có một số 1 và không có số 0. Mọi hàng khác có số 0 và không có số 1.](figs/03-vi.svg)

Hàng nào cũng có số này hoặc số kia, nhưng không hàng nào có cả hai. Trong truyện trước, bên chiếc bàn tròn, một số khác $0$ nhân với một số khác $0$ mà ra $0$ được gọi là ước của 0. Vậy là trừ móc $0$ ra, mỗi móc hoặc khả nghịch, hoặc là ước của 0, và không bao giờ là cả hai. Nếu $ab\equiv0$ mà $a$ gỡ được, ta gỡ $a$ đi, và còn lại $b\equiv0$. Nếu $a$ không khả nghịch thì $a$ và $n$ có ước chung $d>1$. Khi ấy đi $n/d$ bước dài $a$ là vừa trọn một số vòng, như ba bước dài $4$ ở đây.

Số các số khả nghịch modulo $n$ được viết là $\varphi(n)$, đọc là "phi của $n$". Oliver đoán giá treo càng lớn thì hầu như bước nào cũng dùng được. Cậu ngồi đếm.

| Số móc $n$ | 7 | 8 | 10 | 12 | 20 | 29 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số khả nghịch $\varphi(n)$ | 6 | 4 | 4 | 4 | 8 | 28 | 8 |

Với số nguyên tố $29$, trừ $0$ ra thì bước nào cũng tốt. Thêm một cái móc nữa, chỉ còn lại tám, vì $30$ chia hết cho $2$, $3$ và $5$ nên mất đi các bội của cả ba số ấy.

## Bốn chiếc áo đổi chỗ

Các số khả nghịch chỉ quanh quẩn với nhau. Nhân với một số khả nghịch rồi nhân tiếp với một số khả nghịch nữa thì vẫn quay về được, chỉ cần gỡ số sau trước, như cởi áo khoác rồi mới cởi áo trong. Vậy tích của các số khả nghịch cũng khả nghịch. Bác Karrdom chỉ treo bốn chiếc áo $1,5,7,11$ vào đúng móc mang số của chúng, rồi chuyển từng chiếc theo quy tắc nhân $5$.

![Hình 4. Bốn số khả nghịch với mười hai móc, và nơi quy tắc nhân 5 đưa chúng tới. Vẫn là bốn cái móc ấy.](figs/04-vi.svg)

Bốn chiếc áo chuyển sang các móc $5,1,11,7$. Vẫn là bốn cái móc cũ, chỉ khác thứ tự. Vì thế tích của bốn số trước và sau khi chuyển là như nhau:

$$(5\cdot1)\cdot(5\cdot5)\cdot(5\cdot7)\cdot(5\cdot11)\equiv1\cdot5\cdot7\cdot11\pmod{12}$$

Vế trái thừa ra bốn số $5$. Tích $1\cdot5\cdot7\cdot11$ khả nghịch, nên ta gỡ được nó ở cả hai vế, và còn lại $5^4\equiv1$. Với môđun khác và số khả nghịch $a$ khác, chuyện y như vậy xảy ra với $\varphi(n)$ chiếc áo. Đó là **định lý Euler**: $a^{\varphi(n)}\equiv1\pmod n$ với mọi số $a$ khả nghịch. Khi số móc là một số nguyên tố $p$ thì cả $p-1$ móc khác $0$ đều khả nghịch, và định lý cho $a^{p-1}\equiv1\pmod p$. Trường hợp này có tên riêng là **định lý Fermat nhỏ**.

Bác Karrdom có việc dùng ngay. Trên gác dây có một bánh xe ba mươi nấc do máy đồng hồ xoay, và bác phải ghi số nấc vào sổ. Hồi bác mới nhận việc, bánh xe chỉ nấc $1$, và từ đó cứ mỗi tối máy lại xoay tới nấc bằng bảy lần nấc hôm trước. Đã $2026$ tối trôi qua. Gần suốt thời gian ấy có một thanh xà che mất các con số, nên cuốn sổ vẫn trắng. Mà $\varphi(30)=8$, nên cứ tám tối thì đâu lại vào đấy. Vì $2026=8\cdot253+2$, chỉ còn phải tính hai tối, và $7^2=49\equiv19$. Oliver cầm nến chui xuống dưới xà. Đúng là nấc $19$.

Định lý cho biết sau bao nhiêu bước thì chắc chắn về tới nhà. Có khi ta về sớm hơn. Với bánh xe này, bốn tối đã đủ, vì $7^4\equiv19\cdot19=361\equiv1\pmod{30}$. Còn nếu số ấy không khả nghịch thì chẳng có lời hứa nào. Với mười hai móc, các lũy thừa của $2$ là $2,4,8,4,8$ rồi cứ thế lặp lại, và số $1$ không bao giờ đến.

Làm sao tìm ra số gỡ được một số khác? Đến giờ thì chỉ có cách thử: nhân với $1$, $2$, $3$ và cứ thế cho tới khi gặp số $1$. Với hai mươi móc thì thử một lát là xong. Alice làm sẵn trên tường, để bác Karrdom khỏi phải thử. Trong bản vẽ của cô, $3$ được nối với $7$, vì $3\cdot7=21$, và $13$ được nối với $17$, vì $13\cdot17=221=11\cdot20+1$. Nếu giá có chín mươi bảy móc thì ta sẽ mong có cách nhanh hơn. Cách ấy có thật, và nằm ở truyện thứ bảy.

![Hình 5. Với hai mươi móc thì có tám số khả nghịch. Mỗi đoạn thẳng nối một số với nghịch đảo của số ấy. Số có thêm vòng tròn bên ngoài thì tự gỡ được mình.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ giá treo áo đến định lý Euler.](figs/06-vi.svg)

::: {.verse}
**Đường về**

| Có đường ghé khắp mười hai,
| Gặp ngay móc một, lối quay rõ ràng.
| Có đường bước vội, vượt ngang,
| Móc cần chẳng ghé, lại sang số không.
| Nửa tuần lại nửa tuần trông,
| Móc cần tìm ấy nằm trong mộng thôi.
:::

Oliver không muốn quy tắc của mình thành ra vô ích. Cậu bảo, cứ cho là có người hỏi áo trên móc $8$. Khi ấy có bốn lời đáp. Còn ai hỏi áo trên móc $6$ thì được trả lời ngay là không có. Một bước không gỡ lại được vẫn trả lời được những câu hỏi nào, và mỗi câu có bao nhiêu lời đáp?

## Bí mật toán học

> **Phần tử khả nghịch.** Số nguyên $a$ khả nghịch modulo $n$ nếu có số $b$ sao cho $ab\equiv1\pmod n$. Khi đó $b$ là nghịch đảo của $a$ modulo $n$, ký hiệu là $a^{-1}$, và modulo $n$ thì chỉ có một.
>
> **Số nào khả nghịch.** $a$ khả nghịch modulo $n$ khi và chỉ khi $\gcd(a,n)=1$.
>
> **Khả nghịch hoặc ước của 0.** Với $n\ge2$, mỗi lớp khác lớp $0$ hoặc khả nghịch, hoặc là ước của 0, và không bao giờ là cả hai.
>
> **Đếm.** $\varphi(n)$ là số các phần tử khả nghịch trong $n$ lớp. Tích và nghịch đảo của các phần tử khả nghịch cũng khả nghịch. Một tập hợp chứa đúng một số của mỗi lớp khả nghịch gọi là một hệ thặng dư thu gọn.
>
> **Định lý Euler.** Nếu $\gcd(a,n)=1$ thì $a^{\varphi(n)}\equiv1\pmod n$.
>
> **Định lý Fermat nhỏ.** Nếu $p$ là số nguyên tố và $p$ không chia hết $a$ thì $a^{p-1}\equiv1\pmod p$.

Cách đọc các ký hiệu: $a^{-1}$ đọc là "nghịch đảo của $a$". Ở đây đó là một số nguyên, hoặc lớp của số nguyên ấy, chứ không bao giờ là phân số. $\gcd(a,n)$ là ước chung lớn nhất. Chữ cái Hy Lạp $\varphi$ đọc là "phi". Khi $p$ là số nguyên tố thì $\varphi(p)=p-1$, vì thế định lý Fermat nhỏ là một trường hợp của định lý Euler.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phần tử khả nghịch | Mỗi móc một chiếc áo | Biết phép nhân nào gỡ lại được |
| Nghịch đảo | Nhân với 5 lần thứ hai | Quay về mà không cần chia |
| Ước chung lớn nhất là 1 | Sợi dây chạm móc số 1 | Thử xem có khả nghịch không |
| Ước của 0 | Ba đống áo | Biết đã mất đi điều gì |
| $\varphi(n)$ | Tám móc tốt trong ba mươi móc | Đếm các phần tử khả nghịch |
| Định lý Euler | Bốn chiếc áo trên bốn móc cũ | Rút ngắn một lũy thừa rất lớn |

## Thử nghĩ xem

1. Với mười móc, số nào gỡ được phép nhân với $7$? Với chín móc, số nào gỡ được phép nhân với $4$? Còn phép nhân với $6$ khi có chín móc thì sao?
2. Với hai mươi móc, $3^{402}$ ở móc nào?
3. Bức thư viết bằng 26 chữ cái tiếng Anh, mỗi chữ được thay bằng một số từ $0$ đến $25$, rồi mọi số được nhân với $9$ modulo $26$. Người bạn nhận thư đọc bằng cách nào? Vì sao không nên nhân với $13$?

::: {.answers}
**Lời giải.** 1. $7\cdot3=21\equiv1\pmod{10}$, vậy đó là $3$. $4\cdot7=28\equiv1\pmod9$, vậy đó là $7$. Hai số $6$ và $9$ có ước chung là $3$, nên ở đó không số nào gỡ được $6$. 2. $\varphi(20)=8$ và $402=8\cdot50+2$, vậy đó là móc $3^2=9$. 3. $9\cdot3=27\equiv1\pmod{26}$, nên người bạn chỉ việc nhân với $3$. Còn $13$ và $26$ có ước chung là $13$. Khi ấy mọi số chẵn đều thành $0$, mọi số lẻ đều thành $13$, và bức thư chỉ còn hai chữ cái thì không ai đọc nổi.
:::

## Ghi chú lịch sử

**Cái tên đến muộn.** Nếu chỉ có chữ cái $\varphi$ thì con số $\varphi(n)$ thật khó gọi. Năm 1846, E. Prouhet đặt tên là *indicateur* trên một tạp chí tiếng Pháp. Năm 1879, J. J. Sylvester viết rằng từ nay về sau ông sẽ dùng chữ tau thay cho chữ phi, và gọi con số ấy là *totient*. Vậy là ông muốn đổi cả chữ cái lẫn cái tên. Chữ tau không thắng được, và cuốn sách này vẫn viết phi. Nhưng từ totient thì ở lại trong tiếng Anh. Totient của $12$ là $4$: đó là số quy tắc nhân mà bác Karrdom có thể dùng để treo áo mà vẫn tìm lại được.

*Nguồn: Jeff Miller và cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor History of Mathematics Archive.*

**Mười hai nốt nhạc trên một vòng.** Trong nhạc phương Tây, một quãng tám được chia thành mười hai nửa cung bằng nhau. Hết mười hai nửa cung thì tên nốt lại bắt đầu từ đầu, giống như những cái móc. Quãng năm đúng gồm bảy nửa cung. Cứ đi lên từng quãng năm như thế, ta gặp đủ mười hai nốt rồi mới về nốt đầu tiên, và người học nhạc vẽ điều này thành vòng quãng năm. Quãng bốn đúng gồm năm nửa cung, và đi lên từng quãng bốn thì được chính vòng ấy theo chiều ngược lại. Hai bước $7$ và $5$ đều khả nghịch với mười hai. Còn bước bốn nửa cung thì chỉ gặp ba nốt, ứng với ba đống áo của Oliver.

*Nguồn: "Music Theory Online", EarMaster, các chương 4.1, 4.5 và 4.7.*
