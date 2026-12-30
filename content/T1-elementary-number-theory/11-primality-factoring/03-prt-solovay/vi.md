---
title: Hỏi bằng cách tung đồng xu
form: 2
quote: "Hai chúng tôi làm việc với nhau rất hợp. Tôi ghi kết quả vào phiếu, bên kia ghi kết quả vào phiếu, khỏi ai phải nhìn mặt ai."
by: "Chiếc máy bên trái, nói về chiếc máy bên phải"
---

Trên bàn của bác gác cửa, phía trong ô cửa sổ, có hai chiếc máy tính đứng quay lưng vào nhau. Chúng cãi nhau từ nhiều năm trước, và từ đó đến nay không cái nào thèm nhìn cái nào. Máy bên trái biết tính lũy thừa. Máy bên phải biết lật ngược. Lật ngược cái gì thì máy không nói.

Bác gác cửa phải nhờ đến cả hai là vì số $561$. Con số ấy đã học thuộc lòng mọi câu trả lời cho câu hỏi cũ của bác, rồi rơi ra làm ba mảnh trên sàn nhà bác. Nay nó đã tự dán mình lại và lại đứng trong hàng. Bị lừa một lần thì sắm một cái máy, bác bảo, còn bị lừa hoài thì sắm cái thứ hai. Bác mời Alice và Oliver vào trong, nhớ khép cửa kẻo gió lùa.

Có câu hỏi nào mà một số nguyên tố giả, dù xoay xở cách gì, cũng không học thuộc trước được không?

![Hình 1. Hai chiếc máy quay lưng vào nhau. Mỗi máy ghi kết quả của mình lên phiếu của bác gác cửa mà không nhìn sang máy kia.](figs/01-vi.svg)

## Nửa số mũ thôi

Câu hỏi cũ là lũy thừa $a^{n-1}$, và số nguyên tố trả lời $1$. Chiếc máy bên trái thì dừng ở giữa chừng. Với số nguyên tố $13$, máy không tính $a^{12}$ mà tính $a^6$. Ta đưa cả mười hai cơ số vào máy. Trong bảng, $-1$ nghĩa là chỗ ngồi ngay trước chỗ $0$, ở đây là chỗ $12$.

| $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $a^6$ modulo $13$ | 1 | −1 | 1 | 1 | −1 | −1 | −1 | −1 | 1 | 1 | −1 | 1 |

Chỉ thấy $1$ và $-1$, mỗi thứ sáu lần. Sao không có gì khác? Gọi kết quả là $x$. Bình phương của $x$ là $a^{12}$, mà $a^{12}$ là $1$. Vậy $13$ chia hết $x^2-1=(x-1)(x+1)$. Một số nguyên tố đã chia hết một tích thì phải chia hết một trong hai thừa số. Thế nên $x$ là $1$ hoặc là $-1$, không còn đường thứ ba.

Vậy ai được số $1$? Hãy nhìn $1,3,4,9,10,12$. Đó là các **số chính phương** ở bàn $13$ chỗ, tức là các chỗ viết được thành một bình phương: $1^2=1$, $2^2=4$, $3^2=9$, $4^2=16\equiv3$, $5^2=25\equiv12$ và $6^2=36\equiv10$. Nếu $a=s^2$ thì $a^6=s^{12}\equiv1$, đúng như ta thấy. Sáu số chính phương ấy đã dùng hết số $1$, vì ở bàn có số chỗ là số nguyên tố, một phương trình bậc $6$ như $x^6=1$ có nhiều nhất sáu nghiệm. Sáu cơ số còn lại đành nhận $-1$.

![Hình 2. Bàn 13 chỗ. Chỗ màu xanh là số chính phương, ở đó lũy thừa nửa chừng bằng 1. Ở chỗ màu cam, lũy thừa ấy bằng −1.](figs/02-vi.svg)

Thành ra dừng ở lưng chừng, số nguyên tố lại lộ ra nhiều hơn khi lên tới đỉnh. Nó cho ta biết $a$ có phải số chính phương hay không. Ký hiệu cho chuyện ấy là $\left(\frac ap\right)$, gọi là **ký hiệu Legendre**: bằng $1$ nếu $a$ là số chính phương ở bàn $p$ chỗ, bằng $-1$ nếu không phải, và bằng $0$ nếu $p$ chia hết $a$. Trông giống phân số, nhưng ở đây chẳng chia gì cho gì cả.

## Chiếc máy biết lật ngược

Chiếc máy bên phải cũng tìm được ký hiệu này mà không cần lũy thừa. Máy viết hai số chồng lên nhau và làm theo ba quy tắc.

- Chỉ số dư là đáng kể. Trong $\left(\frac{577}5\right)$, số ở trên được phép đổi thành $2$, vì $577=115\cdot5+2$.
- Số $2$ ở trên được phép lấy ra. Khi ấy ta được $1$ nếu số ở dưới chia cho $8$ dư $1$ hoặc $7$, và được $-1$ nếu dư $3$ hoặc $5$.
- Hai số lẻ không có ước chung được phép lật ngược, trên xuống dưới, dưới lên trên. Dấu chỉ đổi khi cả hai chia cho $4$ đều dư $3$.

Quy tắc thứ ba là luật tương hỗ bậc hai. Ở đây ta không chứng minh, chỉ nhờ luật ấy làm việc. Lấy $a=5$ và số nguyên tố $577$. Số $5$ chia cho $4$ dư $1$, nên dấu giữ nguyên, và

$$\left(\frac5{577}\right)=\left(\frac{577}5\right)=\left(\frac25\right)=-1$$

Máy bên trái phải tính $5^{288}$ và ra chỗ $576$, tức là $-1$. Hai con đường, một kết quả. Với số nguyên tố thì cơ số nào cũng phải như thế.

Nhưng bác gác cửa thích máy này là vì chuyện khác. Máy bên phải không hỏi số ở dưới có nguyên tố hay không. Đưa số nào máy cũng lật, và chẳng cần biết một ước nào. Với một số lẻ $n$ không nguyên tố, kết quả của máy gọi là **ký hiệu Jacobi**. Đó là tích các ký hiệu Legendre của mọi phần nguyên tố trong $n$. Có một điều phải để ý: khi ấy số $1$ không còn hứa rằng $a$ là số chính phương nữa. Nó chỉ là một kết quả, nhưng là một kết quả rõ ràng, và máy bên trái đáng ra phải nói giống thế.

## Hai máy nói khác nhau

Số $561$ bước tới ô cửa sổ, thẳng thớm, không thấy một vết dán. Bác gác cửa đưa cơ số $5$ cho cả hai máy.

![Hình 3. Cơ số 5 với số 561. Bên phải là ba bước ngắn, bên trái là một lũy thừa. Hai kết quả không khớp.](figs/03-vi.svg)

Máy bên phải: $\left(\frac5{561}\right)=\left(\frac{561}5\right)=\left(\frac15\right)=1$. Máy bên trái: $5^{280}$ dư $67$. Chẳng phải $1$, cũng chẳng phải $-1$, mà số nguyên tố thì không đời nào làm thế. Câu hỏi cũ không nhận ra, vì ở bàn $561$ chỗ, $67^2$ lại là $1$, nên $5^{560}$ ra số $1$ sạch bong. Đây là câu hỏi mới, mang tên **phép kiểm tra Solovay-Strassen**: *hai máy có nói giống nhau không?* Nếu không, $n$ chắc chắn không phải số nguyên tố.

Nhưng $561$ đã chuẩn bị kỹ. Với cơ số $2$, máy bên trái nói $1$, máy bên phải cũng nói $1$. Thế là câu ấy vẫn bị lừa. Vậy nên bác gác cửa không bao giờ chỉ hỏi một lần.

Chuyện này Oliver hiểu ngay. Cậu hỏi $561$ với cơ số $2$, và nó trả lời đúng. Cậu hỏi lại với cơ số $2$, nó lại đúng. Sau hai mươi lần, cậu ghi dưới bảng rằng con số này coi như nguyên tố rồi. Bác gác cửa hỏi cậu đã lấy những cơ số nào. "Số hai ạ," Oliver nói. "Số hai tính nhanh lắm bác."

::: {.verse}
**Hai mươi lần**

| Hỏi câu thứ nhất: hai à?
|     Câu mười chín hỏi vẫn là số hai.
| Hỏi từ sáng sớm tới mai,
|     Câu nào cũng đúng, chẳng sai câu nào.
| Tên tôi, hỏi mấy lượt vào,
|     Trăm lần cũng chỉ biết bao nhiêu thôi.
:::

Hỏi một câu hai mươi lần thì cũng chỉ là đã hỏi một câu.

## Không bao giờ quá một nửa

Vậy các cơ số phải khác nhau, và mọi chuyện tùy ở chỗ có bao nhiêu cơ số bị lừa. Ta xem một số nhỏ không nguyên tố là $15$. Có tám cơ số không có ước chung với nó, và đây là câu trả lời của hai máy cho từng cơ số.

| Cơ số $a$ | 1 | 2 | 4 | 7 | 8 | 11 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| Trái: $a^7$ | 1 | 8 | 4 | 13 | 2 | 11 | 7 | −1 |
| Phải: $\left(\frac a{15}\right)$ | 1 | 1 | 1 | −1 | 1 | −1 | −1 | −1 |
| Có khớp không? | **có** | không | không | không | không | không | không | **có** |

Trong tám cơ số có hai cơ số bị lừa là $1$ và $14$. Cơ số nào khiến hai máy nói khác nhau thì ta gọi là **cơ số thật thà**, vì nó cho ta biết sự thật về $15$. Số $2$ là một cơ số thật thà. Giờ đem các cơ số bị lừa nhân với $2$: $1\cdot2=2$ và $14\cdot2=28\equiv13$. Cả hai kết quả đều thật thà. Chẳng phải tình cờ đâu. Qua máy nào thì tích cũng đi qua từng phần: lũy thừa của $ab$ bằng lũy thừa của $a$ nhân lũy thừa của $b$, và ký hiệu cũng vậy. Nếu hai máy khớp nhau ở $a$ và khớp cả ở $ab$ thì chúng phải khớp ở $b$. Nhưng ở $b=2$ chúng không khớp.

![Hình 4. Mỗi cơ số bị lừa của 15 nắm tay một bạn thật thà, là số gấp đôi của nó. Vì vậy cơ số bị lừa không thể nhiều hơn cơ số thật thà.](figs/04-vi.svg)

Vậy mỗi cơ số bị lừa có một bạn thật thà là $ab$, hai cơ số khác nhau thì có hai bạn khác nhau. Ít nhất một nửa số cơ số là thật thà, miễn là có *một* cơ số thật thà.

Miễn là có một. Mà với câu hỏi cũ thì $561$ thiếu đúng cái ấy. Vậy ta phải chỉ ra rằng bây giờ lúc nào cũng có, và ta tự tay dựng lấy. Số $15$ có hai phần $3$ và $5$, mỗi phần một chiếc bàn nhỏ. Ta muốn một số $b$ không phải số chính phương ở bàn $3$ chỗ, tức là ở chỗ $2$, và đứng ở chỗ $1$ của bàn $5$ chỗ. Theo định lý thặng dư Trung Hoa thì có số như thế, và ở đây là $11$. Máy bên phải nhân hai ký hiệu: $-1$ nhân $1$ là $-1$. Vậy máy bên trái cũng phải nói $-1$, mà muốn thế thì ở cả hai bàn nhỏ đều phải là $-1$. Nhưng ở bàn $5$ chỗ, $b$ bằng $1$, và lũy thừa nào của $1$ cũng là $1$.

![Hình 5. Số 11 ở hai chiếc bàn nhỏ của 15. Ở bàn bên phải nó luôn đứng tại chỗ 1, nên lũy thừa của nó ở đó không bao giờ là −1.](figs/05-vi.svg)

Cách ấy dùng được cho mọi tích của các số nguyên tố lẻ khác nhau, kể cả $561$: ở đó ta được $188$. Còn nếu một số nguyên tố $p$ có mặt trong $n$ từ hai lần trở lên thì ngay câu hỏi cũ đã có một cơ số thật thà, là $1+\frac np$. Với $9$, đó là số $4$, và $4^8$ dư $7$ chứ không dư $1$. Vậy không hợp số lẻ nào học thuộc trước được hết mọi câu.

| $n$ | Số cơ số | Lừa được câu cũ | Lừa được câu mới |
|---|---:|---:|---:|
| 15 | 8 | 4 | 2 |
| 341 | 300 | 100 | 50 |
| 561 | 320 | 320 | 80 |
| 1105 | 768 | 768 | 192 |
| 1729 | 1296 | 1296 | 648 |

Hàng cuối cho thấy với câu hỏi này, hai chữ "một nửa" không thể nói tốt hơn được nữa: $648$ đúng bằng nửa của $1296$.

## Đồng xu

Từ nay bác gác cửa không tự chọn cơ số nữa. Bác bốc ngẫu nhiên, bằng đồng xu hay con xúc xắc, và chỉ bốc khi con số đã đứng trước cửa sổ. Như thế con số không biết trước câu nào sẽ tới. Nếu nó là hợp số, nó lọt qua với xác suất nhiều nhất một phần hai, chẳng khác gì phải đoán đồng xu sấp hay ngửa. Lần bốc sau không biết gì về lần bốc trước, nên các xác suất nhân với nhau.

![Hình 6. Xác suất lớn nhất để một hợp số lọt qua. Thêm một câu hỏi thì xác suất còn một nửa.](figs/06-vi.svg)

Sau $10$ câu, xác suất ấy nhiều nhất là $\frac1{1024}$, sau $20$ câu thì chưa tới một phần triệu. Vì thế bảng của Oliver chẳng đáng giá mấy: các câu hỏi của cậu không do bốc thăm, mà lại cùng là một câu.

Nhưng hãy cẩn thận với câu "vậy là nó nguyên tố chín mươi chín phần trăm". Chẳng số nào nguyên tố chín mươi chín phần trăm cả. Số $577$ đã nguyên tố từ trước khi ta hỏi, còn $561$ là hợp số. Cái ngẫu nhiên nằm ở câu hỏi của ta chứ không nằm trong con số. Điều bác gác cửa được phép nói là thế này: nếu đứng đây là một hợp số thì khó lòng nó đi được tới bước này.

Người ta tìm số nguyên tố lớn đúng theo cách ấy. Lấy một số lẻ ngẫu nhiên, hỏi độ hai mươi câu, trượt thì lấy số khác. Mỗi câu tốn một lũy thừa, nên máy chỉ làm một loáng là xong.

## Con đường đã đi

![Hình 7. Từ nửa số mũ đến đồng xu.](figs/07-vi.svg)

::: {.verse}
**Hai chiếc máy**

| Máy này leo, máy kia xoay,
|     Lưng kề lưng đứng bao ngày lặng thinh.
| Ghi lên phiếu kết quả mình,
|     Chẳng nhìn sang, chẳng tự tình một câu.
| Số nguyên tố: khớp trước sau.
|     Không thì một nửa cãi nhau là thường.
:::

Số $561$ ra về không có huy hiệu. Lần này nó không rơi ra, vì đã dùng loại keo tốt. Alice giúp bác gác cửa dọn bàn. Cạnh chiếc máy bên trái có một dải giấy dài thõng xuống giỏ rác. Trên đó là mọi con số máy đã đi qua trên đường tới lũy thừa, số nọ dưới số kia, số sau là bình phương của số trước. Chẳng ai đọc cái ấy đâu, bác bảo, chỉ có dòng cuối là đáng xem. Alice nhặt dải giấy lên. Hay là câu hỏi tốt nhất nãy giờ vẫn nằm trong giỏ rác?

## Bí mật toán học

> **Tiêu chuẩn Euler:** nếu $p$ là số nguyên tố lẻ và $p$ không chia hết $a$ thì $a^{(p-1)/2}\equiv\left(\frac ap\right)\pmod p$. Ký hiệu này bằng $1$ hoặc $-1$: bằng $1$ khi và chỉ khi $a$ là một thặng dư bậc hai modulo $p$.
>
> **Phép kiểm tra Solovay-Strassen:** cho $n$ lẻ và $1<a<n$. Nếu $\gcd(a,n)>1$ hoặc $a^{(n-1)/2}\not\equiv\left(\frac an\right)\pmod n$ thì $n$ là hợp số.
>
> **Chặn trên:** nếu $n$ là hợp số lẻ thì phép kiểm tra bỏ sót với nhiều nhất một nửa số cơ số $a$ thỏa mãn $\gcd(a,n)=1$. Vì vậy, xác suất để $t$ cơ số ngẫu nhiên độc lập đều bỏ sót không vượt quá $2^{-t}$.

Cách đọc các ký hiệu: $\left(\frac an\right)$ là một ký hiệu, không phải phân số. Khi $n$ nguyên tố, đó là ký hiệu Legendre, còn với $n>1$ lẻ bất kỳ thì là ký hiệu Jacobi. "Thặng dư bậc hai" là tên chính thức của số chính phương ở bàn $p$ chỗ, trừ chỗ $0$. $2^{-t}$ là tích của $t$ thừa số $\frac12$. "Độc lập" nghĩa là lần bốc này không phụ thuộc vào lần bốc khác. Các cơ số bị lừa có tên là **kẻ nói dối Euler**.

Chặn trên đứng vững nhờ hai bước trong câu chuyện: khi có một cơ số thật thà $b$, phép nhân đưa $a$ tới $ab$ gửi các kẻ nói dối tới những cơ số thật thà khác nhau, và cơ số thật thà thì lúc nào cũng có. Ta đã tạm tin hai điều từ phần trước của cuốn sách: luật tương hỗ bậc hai, và việc một phương trình bậc $k$ có nhiều nhất $k$ nghiệm ở bàn có số chỗ là số nguyên tố.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tiêu chuẩn Euler | Chỗ xanh và chỗ cam ở bàn $13$ chỗ | Dùng một lũy thừa để biết $a$ có phải số chính phương |
| Ký hiệu Jacobi | Chiếc máy biết lật ngược | Tìm ký hiệu mà không cần biết ước của $n$ |
| Phép kiểm tra Solovay-Strassen | Hai chiếc máy không nói chuyện với nhau | Lật tẩy cả số $561$ |
| Một nửa là thật thà | Mỗi cơ số bị lừa có một bạn thật thà | Biết rằng không số nào học thuộc được hết |
| Cơ số ngẫu nhiên | Đồng xu chỉ rơi khi số đã đứng trước cửa sổ | Mỗi lần hỏi, khả năng sai còn một nửa |

## Thử nghĩ xem

1. Số $341$ lừa được câu hỏi cũ với cơ số $2$, và $2^{170}$ dư $1$. Máy bên phải nói gì về $\left(\frac2{341}\right)$, và từ đó suy ra điều gì?
2. Oliver bốc ngẫu nhiên hai mươi cơ số, chép lại, rồi từ đó số nào cũng hỏi đúng danh sách ấy. Vì sao chặn trên không còn đúng nếu có người biết danh sách?
3. Với $15$, ta ghép cặp bằng $b=2$. Nếu lấy $b=14$ thì sẽ ra sao?

::: {.answers}
**Lời giải.** 1. $341=42\cdot8+5$ nên ký hiệu bằng $-1$. Hai máy không khớp, vậy $341$ là hợp số, lần này chỉ cần cơ số $2$. 2. Chặn trên tính cho cơ số được bốc khi con số đã cố định. Ai biết trước danh sách thì có thể đi tìm một hợp số lừa được đúng hai mươi câu ấy. 3. $1\cdot14=14$ và $14\cdot14=196\equiv1$. Hai cơ số bị lừa chỉ được dắt tới gặp nhau. Bạn ghép phải thật thà thì lập luận mới có chỗ bắt đầu.
:::

## Ghi chú lịch sử

**Nhanh, nhưng có thể sai.** Năm 1977, Robert Solovay và Volker Strassen in một bài ngắn nhan đề "A fast Monte-Carlo test for primality". Monte Carlo là nơi có sòng bạc nổi tiếng, còn trong toán học thì tên ấy chỉ những phép tính có nhờ đến ngẫu nhiên. Hai ông so lũy thừa nửa số mũ với ký hiệu, cho một cơ số ngẫu nhiên. Nếu $n$ là hợp số, xác suất kết luận sai nhiều nhất là một phần hai, làm lại $m$ lần thì nhỏ hơn $2^{-m}$. Trong bài báo về ổ khóa RSA, Ronald Rivest, Adi Shamir và Leonard Adleman phải nói rõ các số nguyên tố lớn lấy ở đâu ra, và họ khuyên dùng chính phép kiểm tra này. Năm 2003, Solovay và Strassen nhận giải Kanellakis của ACM cùng với Gary Miller và Michael Rabin, hai người mà câu hỏi của họ ta sắp gặp trên dải giấy.

*Nguồn: R. Solovay và V. Strassen, "A fast Monte-Carlo test for primality", SIAM Journal on Computing 6 (1977), trang 84 đến 85.*
