---
title: Chiếc bàn không có mép
form: 2
quote: "Oliver đang trả tiền hàng gạch đầu tiên. Hàng này không có viên cuối. Làm ơn giữ trà nóng cho cậu ấy."
by: "Mẩu giấy dán trên cửa bếp nhà bác Dolsemm"
---

Ông trưởng làng đặt một mặt sàn $2$ mét nhân $2$ mét cho nhà thu phí, và ông lại thích rắc rối. Ông muốn các dải đá hẹp dần: dải đầu rộng $1$ mét, dải sau $\frac12$, rồi $\frac14$, và cứ thế, theo cả hai chiều. Thế là mặt sàn gồm toàn những phiến đá lát, mà không có phiến cuối cùng.

Mỗi mét vuông bác Dolsemm tính $1$ đồng, và bác muốn được trả từng phiến một. Bác lấy phấn ghi giá lên mặt bàn bếp, nhưng mới được bốn cột thì bàn đã hết mép, còn giá thì chưa hết. "Bắt đầu từ góc trên bên trái nhé," bác bảo Oliver rồi đi đun nước pha trà.

![Hình 1. Mặt sàn. Các dải rộng 1, 1/2, 1/4, ... mét theo cả hai chiều. Phiến đá bao nhiêu mét vuông thì giá bấy nhiêu đồng.](figs/01-vi.svg)

Cả mặt sàn rộng $4$ mét vuông. Nhưng phải trả theo thứ tự nào để phiến đá nào cũng tới lượt và tiền cộng lại đúng $4$ đồng?

## Không kịp về uống trà

Đánh số các dải từ $0$. Dải số $i$ rộng $\frac1{2^i}$ mét. Vậy phiến đá ở hàng $i$, cột $k$ có giá $\frac1{2^i}\cdot\frac1{2^k}$.

| | Cột 0 | Cột 1 | Cột 2 | Cột 3 |
|---|---:|---:|---:|---:|
| Hàng 0 | 1 | 1/2 | 1/4 | 1/8 |
| Hàng 1 | 1/2 | 1/4 | 1/8 | 1/16 |
| Hàng 2 | 1/4 | 1/8 | 1/16 | 1/32 |
| Hàng 3 | 1/8 | 1/16 | 1/32 | 1/64 |

Oliver bắt đầu từ hàng $0$, như người ta đọc một trang sách. Cậu trả $1$, $\frac12$, $\frac14$, $\frac18$. Tiền của hàng này càng lúc càng gần $2$ đồng, nhưng hàng này làm gì có phiến cuối. Cậu không bao giờ xuống tới hàng $1$. Trà đã nguội mà phần lớn mặt sàn vẫn chưa trả.

Kế hoạch thứ hai của cậu ngắn hơn. Cậu nhân số đầu với số đầu, số thứ hai với số thứ hai, số thứ ba với số thứ ba: $1+\frac14+\frac1{16}+\cdots$. Được $\frac43$, đâu phải $4$. Alice chỉ cho cậu thấy trên bàn những phiến cậu đã trả: chỉ có mấy phiến nằm trên cái cầu thang đi xuống từ góc. Muốn nhân hai tổng thì mỗi số của tổng này phải gặp mọi số của tổng kia. Với $(1+2)(3+4)$ là thế, ở đây cũng thế.

## Đi theo đường xiên

Alice đặt cây thước lên bàn, không đặt ngang mà đặt xiên. Thước đi qua hàng $0$ cột $2$, hàng $1$ cột $1$, rồi hàng $2$ cột $0$. "Đi lối này thì đường nào cũng có chỗ hết," cô nói.

Trên một đường xiên như thế, số hàng cộng số cột luôn được cùng một số, ở đây là $0+2=1+1=2+0=2$. Vậy gọi đó là đường số $2$. Đường này có ba phiến đá, đường số $3$ có bốn, đường số $n$ có $n+1$. Không đường nào vô tận. Và không phiến nào bị quên: phiến ở hàng $20$, cột $30$ tới lượt ở đường số $50$, một lần rồi thôi.

![Hình 2. Các đường xiên. Trên đường số n, số hàng cộng số cột bằng n. Đường nào cũng có chỗ hết.](figs/02-vi.svg)

| Đường | Các phiến đá | Giá cả đường | Đã trả tất cả |
|---:|---|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 1/2 + 1/2 | 1 | 2 |
| 2 | 1/4 + 1/4 + 1/4 | 3/4 | 2,75 |
| 3 | 4 lần 1/8 | 1/2 | 3,25 |
| 4 | 5 lần 1/16 | 5/16 | 3,5625 |
| 5 | 6 lần 1/32 | 3/16 | 3,75 |

Bây giờ viết lại bằng chữ. Gọi một tổng là $a_0+a_1+a_2+\cdots$, tổng kia là $b_0+b_1+b_2+\cdots$. Giá của đường số $n$ là

$$c_n=a_0b_n+a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0.$$

Chuỗi mới $c_0+c_1+c_2+\cdots$ gọi là **tích Cauchy** của hai chuỗi.

::: {.verse}
**Đi xiên**

| Đi theo hàng một mà xem,
| Trà chiều nguội ngắt, đến đêm chưa xơi.
| Đường xiên có điểm nghỉ ngơi,
| Trả xong đường ấy, ta dời sang bên.
| Viên nào rồi cũng có tên,
| Không viên nào sót, chẳng viên nào thừa.
:::

## Hai hình vuông và một hình tam giác

Cột cuối của bảng tăng dần, nhưng có tiến về $4$ không? Ai đã trả hết các đường từ số $0$ đến số $8$ thì đã trả một hình tam giác gồm các phiến đá. Trong tam giác ấy có hình vuông gồm các hàng $0$ đến $4$ và các cột $0$ đến $4$, vì $4+4=8$. Hình vuông này có cạnh $1+\frac12+\frac14+\frac18+\frac1{16}=\frac{31}{16}$ mét, nên giá khoảng $3{,}754$ đồng. Mặt khác, tam giác nằm trong cả mặt sàn, giá $4$ đồng. Vậy tiền của tam giác bị kẹp giữa $3{,}754$ và $4$. (Số đúng là khoảng $3{,}957$.)

![Hình 3. Tam giác gồm các đường số 0 đến 8 chứa hình vuông 5 hàng 5 cột, và nằm trong cả mặt sàn. Các phiến đá được vẽ to bằng nhau.](figs/03-vi.svg)

Lấy thêm đường xiên thì hình vuông trong tam giác cũng lớn theo. Cạnh hình vuông tiến về $2$, giá tiến về $2\cdot2=4$, và tam giác kẹt ở giữa thì chẳng còn lối nào khác. Toàn bộ lý do là vậy, và lý do này không cần con số đặc biệt nào. Nếu mọi $a_i$ và $b_k$ đều dương, hai tổng là $A$ và $B$, thì tích Cauchy có tổng $A\cdot B$.

Còn nếu có dấu trừ? Khi đó hãy nhìn phần còn thiếu bên ngoài tam giác. Mỗi phiến còn thiếu nằm ở một hàng hoặc một cột có số lớn. Nếu cả hai chuỗi hội tụ tuyệt đối, nghĩa là bỏ hết dấu đi vẫn hội tụ, thì tất cả các phiến còn thiếu cộng lại nhỏ bao nhiêu cũng được, dù chẳng phiến nào bù trừ cho phiến nào. Vậy đáp số vẫn là $A\cdot B$.

## Bạn đã từng làm thế này

Bạn đã dùng đường xiên từ ngày học phép nhân. Trong $23\cdot14$, các chữ số làm thành một bảng nhỏ $2$ hàng $2$ cột. Các đường xiên của bảng là hàng trăm, hàng chục và hàng đơn vị: $2\cdot1=2$, rồi $2\cdot4+3\cdot1=11$, rồi $3\cdot4=12$. Vậy được $200+110+12=322$. Hàng chục là một đường xiên vì chục nhân đơn vị hay đơn vị nhân chục cũng cùng một loại.

Hai con xúc xắc cũng vậy. Ghi số chấm của con này ở bên cạnh, của con kia ở phía trên. Mọi lần gieo có tổng $7$ nằm trên một đường xiên, và đó là đường dài nhất: $6$ ô trong $36$ ô. Vì vậy $7$ là tổng hay gặp nhất.

![Hình 4. Bên trái, 23 nhân 14 với ba đường xiên. Bên phải, 36 kết quả khi gieo hai con xúc xắc. Tổng 7 có đường dài nhất.](figs/04-vi.svg)

Lại có một chuỗi như được đo may cho việc này. Đặt

$$E(x)=1+x+\frac{x^2}{1\cdot2}+\frac{x^3}{1\cdot2\cdot3}+\cdots$$

Hãy nhân $E(x)$ với $E(y)$. Đường số $1$ là $x+y$. Đường số $2$ là $\frac{x^2}2+xy+\frac{y^2}2$, tức là $\frac{(x+y)^2}2$. Cứ thế mà đi, mỗi đường chính là số hạng tiếp theo của chuỗi ứng với $x+y$. Vậy $E(x)\cdot E(y)=E(x+y)$. Chẳng hạn $E(1)=2{,}718\ldots$, và bình phương của số này, $7{,}389\ldots$, là $E(2)$. Một chương sau sẽ cho thấy $E$ này dùng để làm gì: đó là quy luật của tiền gửi sinh lãi, khi lãi được cộng vào từng khoảnh khắc. Lớn lên $x$ năm, rồi thêm $y$ năm, cũng là lớn lên $x+y$ năm.

## Mặt sàn không chịu làm theo

Oliver giờ muốn biết khi nào thì hỏng. Cậu lấy các dải $1,\frac1{\sqrt2},\frac1{\sqrt3},\frac1{2},\ldots$ với dấu cộng và trừ thay phiên:

$$1-\frac1{\sqrt2}+\frac1{\sqrt3}-\frac1{\sqrt4}+\cdots$$

Tổng này có thật. Đó là một cánh cổng đưa ra đưa vào, lần sau ngắn hơn lần trước một chút, và dừng ở khoảng $0{,}605$. Nhưng bỏ dấu đi thì các số cộng lại vượt mọi con số, nên chuỗi không hội tụ tuyệt đối. Bây giờ nhân chuỗi với chính nó theo đường xiên. Trên đường số $n$, mọi phiến cùng một dấu. Có $n+1$ phiến, và không cạnh nào ngắn hơn $\frac1{\sqrt{n+1}}$, nên mỗi phiến ít nhất là $\frac1{n+1}$. Vậy cả đường ít nhất là $1$.

![Hình 5. Độ lớn của các đường số 0 đến 12. Trên mặt sàn của ông trưởng làng, chúng tiến về 0. Trên mặt sàn của Oliver, chúng không bao giờ xuống dưới 1.](figs/05-vi.svg)

Các đường có độ lớn khoảng $1$; $1{,}414$; $1{,}655$; $1{,}816$, dấu cộng trừ thay phiên. Những khoản không tiến về $0$ thì không có tổng. Vậy ở đây hai tổng nhân với nhau như hai con số thì được, còn cộng theo đường xiên thì không. Thế cần những gì mới đủ? Chỉ cần một trong hai chuỗi hội tụ tuyệt đối, chuỗi kia hội tụ là được. Mertens đã chứng minh điều này, còn ở đây ta tạm tin.

## Con đường đã đi

![Hình 6. Cách nhân hai tổng vô tận.](figs/06-vi.svg)

::: {.verse}
**Một trong hai**

| Cột này cộng với hàng kia,
| Ra ngay số hiệu đường chia từng phần.
| Một trong hai sổ chỉ cần
| Bỏ đi mọi dấu, cộng dần vẫn yên:
| Thì nhân hai tổng, đường xiên
| Cộng ra đúng số, vẹn nguyên từng đồng.
:::

Oliver trả hết đường này đến đường khác, và sau đường số $5$ chỉ còn thiếu $\frac14$ đồng. Bác Dolsemm tha cho cậu phần việc vô tận còn lại và nhận luôn bốn đồng. Trà của cậu nguội ngắt, nhưng bù lại có bánh. Bác gạt chồng sách sang bên lấy chỗ, một quyển trượt ra ngoài mép bàn mà không rơi. Cả nhà nhìn quyển sách. Một chồng sách có thể nhô ra khỏi mép bàn bao xa, nếu quyển nọ chỉ nằm hờ trên quyển kia?

## Bí mật toán học

> Cho $\sum a_n=A$ và $\sum b_n=B$ hội tụ tuyệt đối, và đặt
>
> $$c_n=\sum_{k=0}^n a_kb_{n-k}.$$
>
> Khi đó $\sum c_n$ hội tụ tuyệt đối, và có tổng bằng $A\cdot B$.

Mọi tổng ở đây bắt đầu từ số $0$. Trong $c_n$, chữ $k$ chạy từ $0$ đến $n$. Đó là số hàng, còn $n-k$ là số cột. Định lý Mertens đòi ít hơn: một chuỗi phải hội tụ tuyệt đối, chuỗi kia phải hội tụ. Khi đó $\sum c_n$ vẫn có tổng $A\cdot B$, nhưng không nhất thiết hội tụ tuyệt đối.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số nào cũng gặp số nào | Mặt sàn lát đá theo cả hai chiều | Nhân hai tổng |
| Tích Cauchy | Các đường xiên, đường nào cũng có chỗ hết | Trả tiền mặt sàn vô tận theo một thứ tự làm được |
| Bị kẹp ở giữa | Hình vuông trong tam giác trong mặt sàn | Thấy vì sao tổng là $A\cdot B$ |
| $E(x)E(y)=E(x+y)$ | Lớn lên $x$ năm, rồi thêm $y$ năm | Sự tăng trưởng, và sau này là số $e$ |
| Khi nào hỏng | Những đường không bao giờ xuống dưới $1$ | Kiểm tra xem có chuỗi nào hội tụ tuyệt đối |

## Thử nghĩ xem

1. Đường số $6$ trên mặt sàn của ông trưởng làng giá bao nhiêu, và trả xong đường ấy thì đã trả tất cả bao nhiêu?
2. Một mặt sàn khác có các chiều dài $1,\frac12,\frac14,\ldots$ và các chiều rộng $1,\frac13,\frac19,\ldots$. Mặt sàn ấy rộng bao nhiêu? Các đường số $0$, $1$ và $2$ giá bao nhiêu?
3. Với số $x$ nằm giữa $0$ và $1$, ta biết $1+x+x^2+\cdots=\frac1{1-x}$. Hãy nhân chuỗi này với chính nó theo đường xiên. Bạn được gì cho $1+2x+3x^2+4x^3+\cdots$, và với $x=\frac13$ thì bằng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Bảy phiến giá $\frac1{64}$, tức $\frac7{64}$ đồng. Sau đường số $5$ đã trả $3{,}75$, bây giờ là $3{,}75+\frac7{64}$, khoảng $3{,}859$. 2. Chiều dài là $2$, chiều rộng là $\frac32$, nên mặt sàn rộng $3$ mét vuông. Các đường giá $1$, rồi $\frac13+\frac12=\frac56$, rồi $\frac19+\frac16+\frac14=\frac{19}{36}$. 3. Trên đường số $n$ có $n+1$ phiến, mỗi phiến là $x^n$. Vậy tổng là $\frac1{(1-x)^2}$. Với $x=\frac13$ thì được $\frac94$.
:::

## Ghi chú lịch sử

**Phép nhân trên những thanh gỗ.** Năm 1617, John Napier, người Scotland, cho in cuốn Rabdologia. Trong sách ông giải thích một bộ thanh giúp ta làm phép nhân mà chỉ cần cộng. Trên mỗi thanh có ghi các bội của một chữ số. Mỗi ô vuông bị một đường chéo cắt đôi, phía trên ghi hàng chục, phía dưới ghi hàng đơn vị. Đặt các thanh cạnh nhau, bạn cộng theo các đường xiên. Năm 1667, William Leybourne dịch tên sách thành "những thanh biết nói". Ông dịch nhầm: ông tưởng từ Hy Lạp có nghĩa "bộ sưu tập" là từ có nghĩa "lời nói". Nhưng những thanh ấy cũng có nói một điều. Chúng nói rằng tích thì cộng theo đường xiên.

*Nguồn: "Napier's rods", MacTutor, University of St Andrews.*
