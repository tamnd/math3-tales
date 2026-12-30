---
title: Hỏi bằng cách tung đồng xu
form: 2
quote: "Hai chúng tôi làm việc với nhau rất hợp. Tôi ghi kết quả vào phiếu của tôi, bên kia ghi vào phiếu bên kia, khỏi ai phải nhìn mặt ai."
by: "Chiếc máy bên trái, nói về chiếc máy bên phải"
---

Trên bàn của bác gác cửa, phía trong ô cửa sổ, có hai chiếc máy tính đứng quay lưng vào nhau. Chúng cãi nhau từ nhiều năm trước. Máy bên trái biết tính lũy thừa. Máy bên phải biết lật ngược, còn lật ngược cái gì thì máy không nói.

Bác gác cửa phải nhờ đến cả hai là vì số $561$. Với câu hỏi cũ của bác, con số ấy đã nói $1$ ở mọi cơ số không có ước chung với nó, rồi vỡ ra làm ba mảnh. Nay nó đã tự dán mình lại và lại đứng trong hàng. Bác mời Alice và Oliver vào trong.

Có câu hỏi nào mà một số giả nguyên tố, dù xoay xở cách gì, cũng không học thuộc trước được không?

![Hình 1. Hai chiếc máy quay lưng vào nhau. Mỗi máy ghi kết quả lên phiếu của mình mà không nhìn sang máy kia.](figs/01-vi.svg)

## Nửa số mũ thôi

Câu hỏi cũ là lũy thừa $a^{n-1}$, và số nguyên tố trả lời $1$. Chiếc máy bên trái thì chỉ lấy nửa số mũ. Với số nguyên tố $13$, máy không tính $a^{12}$ mà tính $a^6$. Ta đưa cả mười hai cơ số vào máy. Trong bảng, $-1$ nghĩa là chỗ ngồi ngay trước chỗ $0$, ở đây là chỗ $12$.

| $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $a^6$ modulo $13$ | 1 | −1 | 1 | 1 | −1 | −1 | −1 | −1 | 1 | 1 | −1 | 1 |

Sao chỉ thấy $1$ và $-1$? Gọi kết quả là $x$. Bình phương của $x$ là $a^{12}$, mà $a^{12}$ là $1$. Vậy $x^2-1=(x-1)(x+1)$ chia hết cho $13$. Khi một tích chia hết cho một số nguyên tố thì một trong hai thừa số phải chia hết cho số ấy. Thế nên $x$ là $1$ hoặc là $-1$.

Vậy ai được số $1$? Hãy nhìn $1,3,4,9,10,12$. Đó là các **chỗ chính phương** ở bàn $13$ chỗ, tức là những chỗ mà một bình phương rơi vào: $1^2=1$, $2^2=4$, $3^2=9$, $4^2=16\equiv3$, $5^2=25\equiv12$ và $6^2=36\equiv10$. Vậy ở bàn này $3$ cũng là chỗ chính phương, dù ở trường $3$ không phải là số chính phương. Nếu $a=s^2$ thì $a^6=s^{12}\equiv1$, đúng như ta thấy. Cơ số khác có được số $1$ nữa không? Không. Ở bàn có số chỗ là số nguyên tố, phương trình $x^6=1$, với $x^6$ là lũy thừa cao nhất, có nhiều nhất sáu nghiệm. Điều này ở phần trước của cuốn sách, ở đây ta tạm tin. Sáu chỗ chính phương đã là sáu nghiệm, nên sáu cơ số còn lại đành nhận $-1$.

![Hình 2. Bàn 13 chỗ. Chỗ màu xanh là chỗ chính phương, ở đó lũy thừa với nửa số mũ bằng 1. Ở chỗ màu cam, lũy thừa ấy bằng −1.](figs/02-vi.svg)

Vậy lũy thừa với nửa số mũ cho biết $a$ có rơi vào chỗ chính phương hay không. Ký hiệu cho chuyện ấy là $\left(\frac ap\right)$, gọi là **ký hiệu Legendre**: bằng $1$ nếu $a$ ở chỗ chính phương của bàn $p$ chỗ, bằng $-1$ nếu không, và bằng $0$ nếu $a$ chia hết cho $p$. Trông giống phân số, nhưng không phải phân số.

## Chiếc máy biết lật ngược

Chiếc máy bên phải cũng tìm được ký hiệu này mà không cần lũy thừa. Máy viết hai số chồng lên nhau và làm theo ba quy tắc. Khi ở trên chỉ còn số $1$ thì máy dừng. Lúc ấy kết quả là $1$, vì $1=1^2$ ở bàn nào cũng là chỗ chính phương.

- Chỉ cần giữ số dư. Trong $\left(\frac{577}5\right)$, số ở trên được phép đổi thành $2$, vì $577=115\cdot5+2$.
- Số $2$ ở trên được phép lấy ra. Khi ấy ta được $1$ nếu số ở dưới chia cho $8$ dư $1$ hoặc $7$, và được $-1$ nếu dư $3$ hoặc $5$.
- Hai số lẻ không có ước chung được phép lật ngược, trên xuống dưới, dưới lên trên. Dấu chỉ đổi khi cả hai chia cho $4$ đều dư $3$.

Quy tắc thứ ba là luật tương hỗ bậc hai. Ở đây ta không chứng minh quy tắc này, cũng không chứng minh quy tắc thứ hai, chỉ tạm tin rồi đem dùng. Lấy $a=5$ và số nguyên tố $577$. Số $5$ chia cho $4$ dư $1$, nên khi lật ngược thì dấu giữ nguyên. Sau đó $577$ đổi thành số dư $2$, và quy tắc thứ hai cho $-1$, vì số ở dưới là $5$:

$$\left(\frac5{577}\right)=\left(\frac{577}5\right)=\left(\frac25\right)=-1$$

Máy bên trái phải tính $5^{288}$ và ra chỗ $576$, cũng là $-1$. Với số nguyên tố thì cơ số nào hai máy cũng phải khớp nhau.

Máy bên phải không hỏi số ở dưới có nguyên tố hay không. Đưa số lẻ nào máy cũng lật. Với một hợp số lẻ $n$, kết quả của máy gọi là **ký hiệu Jacobi**. Kết quả này lúc nào cũng bằng tích các ký hiệu Legendre của mọi ước nguyên tố trong $n$. Máy không hề nhìn thấy các ước, vậy mà ba quy tắc vẫn cho ra đúng tích của chúng. Điều này ta cũng tạm tin. Có một điều phải để ý: với hợp số $n$, số $1$ không còn bảo đảm rằng $a$ ở chỗ chính phương nữa.

## Hai máy nói khác nhau

Số $561$ bước tới ô cửa sổ. Bác gác cửa đưa cơ số $5$ cho cả hai máy.

![Hình 3. Cơ số 5 với số 561. Bên phải là ba bước ngắn, bên trái là một lũy thừa. Hai kết quả không khớp.](figs/03-vi.svg)

Máy bên phải: $\left(\frac5{561}\right)=\left(\frac{561}5\right)=\left(\frac15\right)=1$, vì $561$ chia cho $5$ dư $1$. Máy bên trái: $5^{280}$ dư $67$. Chẳng phải $1$, cũng chẳng phải $-1$, mà số nguyên tố thì không đời nào làm thế. Câu hỏi cũ không nhận ra, vì ở bàn $561$ chỗ, $67^2$ lại là $1$, nên $5^{560}$ bằng $1$. Đây là câu hỏi mới, mang tên **phép kiểm tra Solovay-Strassen**: *hai máy có nói giống nhau không?* Nếu không, $n$ chắc chắn là hợp số.

Với cơ số $2$, máy bên trái nói $1$, máy bên phải cũng nói $1$. Thế là cơ số $2$ vẫn bị lừa, nên bác gác cửa phải hỏi hơn một lần.

Chuyện này Oliver hiểu ngay. Cậu hỏi $561$ với cơ số $2$, hỏi hai mươi lần, và lần nào hai máy cũng khớp nhau. Cậu ghi dưới bảng rằng con số này coi như nguyên tố rồi. Bác gác cửa hỏi cậu đã lấy những cơ số nào. "Số hai ạ," Oliver nói. "Số hai tính nhanh lắm bác."

::: {.verse}
**Hai mươi lần**

| Hỏi câu thứ nhất: hai à?
|     Hỏi lần mười chín vẫn là số hai.
| Hỏi từ sáng sớm tới mai,
|     Câu nào cũng đúng, chẳng sai câu nào.
| Tên tôi, có hỏi ồn ào,
|     Trăm lần cũng chỉ lời chào ấy thôi.
:::

## Không bao giờ quá một nửa

Vậy các cơ số phải khác nhau, và được hay không là tùy có bao nhiêu cơ số bị lừa. Ta xem một hợp số nhỏ là $15$. Có tám cơ số không có ước chung nào với nó ngoài $1$, và đây là câu trả lời của hai máy cho từng cơ số.

| Cơ số $a$ | 1 | 2 | 4 | 7 | 8 | 11 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| Trái: $a^7$ | 1 | 8 | 4 | 13 | 2 | 11 | 7 | −1 |
| Phải: $\left(\frac a{15}\right)$ | 1 | 1 | 1 | −1 | 1 | −1 | −1 | −1 |
| Có khớp không? | **có** | không | không | không | không | không | không | **có** |

Trong tám cơ số có hai cơ số bị lừa là $1$ và $14$. Cơ số nào khiến hai máy nói khác nhau thì ta gọi là **cơ số thật thà**, vì nó cho ta biết sự thật về $15$. Số $2$ là một cơ số thật thà. Giờ đem các cơ số bị lừa nhân với $2$: $1\cdot2=2$ và $14\cdot2=28\equiv13$. Cả hai kết quả đều thật thà, và chẳng phải tình cờ đâu. Máy nào gặp tích $ab$ cũng cho kết quả của $a$ nhân với kết quả của $b$. Giả sử hai máy khớp nhau ở $a$ và khớp cả ở $ab$. Ở $a$, hai máy cùng ra một kết quả, $1$ hoặc $-1$, và ta được giản ước kết quả ấy. Thế thì chúng cũng khớp ở $b$. Nhưng ở $b=2$ chúng không khớp.

![Hình 4. Mỗi cơ số bị lừa của 15 nắm tay một bạn thật thà, là số gấp đôi của nó. Vì vậy cơ số bị lừa không thể nhiều hơn cơ số thật thà.](figs/04-vi.svg)

Vậy mỗi cơ số bị lừa $a$ có một bạn thật thà là $ab$. Hai cơ số bị lừa không bao giờ chung một bạn: nếu $ab$ và $cb$ ở cùng một chỗ thì ta giản ước được $b$, vì $b$ không có ước chung nào với $n$ ngoài $1$, và $a$ với $c$ hóa ra là một. Thế nên ít nhất một nửa số cơ số là thật thà, miễn là có *một* cơ số thật thà.

Với câu hỏi cũ, $561$ không có cơ số thật thà nào ngoài những số có ước chung với nó. Vậy ta phải chỉ ra rằng bây giờ lúc nào cũng có. Ta dựng một cơ số như thế cho $15$, qua ba bước.

- **Chọn cơ số.** Số $15$ có hai ước nguyên tố $3$ và $5$, mỗi ước một chiếc bàn nhỏ. Ta muốn một số đứng ở chỗ $2$ của bàn $3$ chỗ, vì $2$ không phải chỗ chính phương ở đó, và đứng ở chỗ $1$ của bàn $5$ chỗ. Số $11$ được cả hai, vì $11=3\cdot3+2$ và $11=2\cdot5+1$.
- **Máy bên phải.** Kết quả của máy là tích hai ký hiệu ở hai bàn nhỏ. Với $3$, ký hiệu là $-1$, với $5$ là $1$. Vậy máy bên phải nói $-1$.
- **Máy bên trái.** Máy này có nói $-1$ được không? Nếu được thì $11^7$ đứng ngay trước chỗ $0$ ở bàn $15$ chỗ, và ở cả hai bàn nhỏ cũng thế. Nhưng ở bàn $5$ chỗ, $11$ đứng ở chỗ $1$, mà lũy thừa nào của $1$ cũng là $1$. Vậy máy bên trái không thể nói $-1$. Tính ra thì $11^7$ dư $11$.

![Hình 5. Số 11 ở hai chiếc bàn nhỏ của 15. Ở bàn 5 chỗ nó đứng tại chỗ 1, nên lũy thừa của nó ở đó không bao giờ là −1.](figs/05-vi.svg)

Vậy $11$ là cơ số thật thà. Cách ấy dùng được cho mọi tích của các số nguyên tố lẻ khác nhau, vì một cơ số đứng đúng hai chỗ ta muốn thì lúc nào cũng có (đó là định lý thặng dư Trung Hoa). Với $561$ ta được $188$. Còn nếu một số nguyên tố $p$ có mặt trong $n$ từ hai lần trở lên thì ngay câu hỏi cũ đã có một cơ số thật thà, là $1+\frac np$. Với $9$, đó là số $4$, và $4^8$ dư $7$ chứ không dư $1$. Với các số khác cùng loại, ta tạm tin. Vậy không hợp số lẻ nào học thuộc trước được hết mọi câu.

| $n$ | Số cơ số | Bị lừa ở câu cũ | Bị lừa ở câu mới |
|---|---:|---:|---:|
| 15 | 8 | 4 | 2 |
| 341 | 300 | 100 | 50 |
| 561 | 320 | 320 | 80 |
| 1105 | 768 | 768 | 192 |
| 1729 | 1296 | 1296 | 648 |

Hàng cuối cho thấy với câu hỏi này, mức "một nửa" không thể hạ thấp hơn được nữa: $648$ đúng bằng nửa của $1296$.

## Đồng xu

Từ nay bác gác cửa bốc cơ số ngẫu nhiên, bằng đồng xu hay con xúc xắc, và chỉ bốc khi con số đã đứng trước cửa sổ. Nếu nó là hợp số, nó lọt qua với xác suất nhiều nhất một phần hai, chẳng khác gì phải đoán đồng xu sấp hay ngửa. Lần bốc sau không biết gì về lần bốc trước, nên các xác suất nhân với nhau.

![Hình 6. Xác suất lớn nhất để một hợp số lọt qua. Thêm một câu hỏi thì xác suất còn một nửa.](figs/06-vi.svg)

Sau $10$ câu, xác suất ấy nhiều nhất là $\frac1{1024}$, sau $20$ câu thì chưa tới một phần triệu.

Nói thế không có nghĩa là một số "nguyên tố chín mươi chín phần trăm". Số $577$ đã nguyên tố từ trước khi ta hỏi, còn $561$ là hợp số. Ngẫu nhiên là ở việc ta bốc câu hỏi. Điều bác gác cửa được phép nói là thế này: nếu đứng đây là một hợp số thì khó lòng nó đi được tới bước này.

Người ta đi tìm số nguyên tố lớn theo cách ấy. Lấy một số lẻ ngẫu nhiên, hỏi độ hai mươi câu, trượt thì lấy số khác. Mỗi câu tốn một lũy thừa, nên máy chỉ làm một loáng là xong. Số nào qua được thì vẫn chưa có chứng minh là nguyên tố. Còn lại một chút ngờ.

## Con đường đã đi

![Hình 7. Từ nửa số mũ đến đồng xu.](figs/07-vi.svg)

::: {.verse}
**Hai chiếc máy**

| Máy này leo, máy kia xoay,
|     Lưng kề lưng đứng bao ngày lặng thinh.
| Ghi lên phiếu kết quả mình,
|     Chẳng nhìn nhau, chẳng tâm tình một câu.
| Số nguyên tố: khớp trước sau.
|     Không thì từ nửa cãi nhau trở lên.
:::

Số $561$ ra về không có huy hiệu. Cạnh chiếc máy bên trái có một dải giấy dài thõng xuống giỏ rác. Trên đó là mọi con số máy đã đi qua trên đường tới lũy thừa, số nọ dưới số kia, số sau là bình phương của số trước. Chẳng ai đọc cái ấy đâu, bác bảo, chỉ có dòng cuối là đáng xem. Alice nhặt dải giấy lên. Hay là câu hỏi tốt nhất lại nằm trong giỏ rác?

## Bí mật toán học

> **Tiêu chuẩn Euler:** nếu $p$ là số nguyên tố lẻ và $a$ không chia hết cho $p$ thì $a^{(p-1)/2}\equiv\left(\frac ap\right)\pmod p$. Ký hiệu này bằng $1$ hoặc $-1$: bằng $1$ khi và chỉ khi $a$ là một thặng dư bậc hai modulo $p$.
>
> **Phép kiểm tra Solovay-Strassen:** cho $n$ lẻ và $1<a<n$. Nếu $\gcd(a,n)>1$ hoặc $a^{(n-1)/2}\not\equiv\left(\frac an\right)\pmod n$ thì $n$ là hợp số.
>
> **Chặn trên:** nếu $n$ là hợp số lẻ thì phép kiểm tra bỏ sót với nhiều nhất một nửa số cơ số $a$ thỏa mãn $\gcd(a,n)=1$. Vì vậy, xác suất để $t$ cơ số ngẫu nhiên độc lập đều bỏ sót không vượt quá $2^{-t}$.

Cách đọc các ký hiệu: $\left(\frac an\right)$ là một ký hiệu, không phải phân số. Khi $n$ nguyên tố, đó là ký hiệu Legendre, còn với $n>1$ lẻ bất kỳ thì là ký hiệu Jacobi. "Thặng dư bậc hai" là tên trong sách của các chỗ chính phương ở bàn $p$ chỗ, trừ chỗ $0$. $2^{-t}$ là tích của $t$ thừa số $\frac12$. "Độc lập" nghĩa là lần bốc này không phụ thuộc vào lần bốc khác. Các cơ số bị lừa có tên là **kẻ nói dối Euler**: chúng bị con số lừa, rồi lại bảo với ta rằng con số ấy nguyên tố.

Chặn trên đứng vững nhờ hai bước trong câu chuyện: khi có một cơ số thật thà $b$, phép nhân đưa $a$ tới $ab$ gửi các kẻ nói dối tới những cơ số thật thà khác nhau, và cơ số thật thà thì lúc nào cũng có. Những điều ta đã tạm tin: quy tắc cho số $2$ và luật tương hỗ bậc hai, việc ba quy tắc vẫn cho ra tích các ký hiệu Legendre khi số ở dưới là hợp số, việc phương trình có lũy thừa cao nhất là $x^k$ có nhiều nhất $k$ nghiệm ở bàn có số chỗ là số nguyên tố, định lý thặng dư Trung Hoa, và cơ số $1+\frac np$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tiêu chuẩn Euler | Chỗ xanh và chỗ cam ở bàn $13$ chỗ | Dùng một lũy thừa để biết $a$ có ở chỗ chính phương không |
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
