---
title: Cầu thang bên cạnh cầu trượt
form: 2
quote: "Tôi có ăn trộm đâu. Tôi chỉ đẩy sang trái một chút, thế rồi chẳng thấy đâu nữa."
by: "Euclid, một con mèo, tự bào chữa"
---

Oliver đem phần bánh tráng miệng của mình ra đánh cược, mà bánh hôm ấy lại ngon. Chuyện bắt đầu từ ông thủ quỹ làng Thượng, người muốn trả tiền theo từng mét. Cái giếng không đáy của ông có giá $\frac4{x^2}$ và tốn cả thảy bốn đồng, kể từ độ sâu $1$ trở đi. Có điều giá ấy thay đổi ở từng điểm. Ông thủ quỹ thì muốn mỗi mét chỉ có một giá, là giá ở chỗ mét ấy bắt đầu. Đó cũng là giá cao nhất trong mét ấy, vì càng xuống sâu giá càng giảm. Cho số nhỏ dễ tính, tạm thời ta chia tất cả cho $4$. Khi đó cái giếng với giá $\frac1{x^2}$ tốn cả thảy một đồng, còn từng mét tốn $1$ đồng, $\frac14$, $\frac19$, và tiếp tục mãi không dừng. Bác đào giếng nghĩ một lúc, xin một tảng pho mát to với một con dao, rồi làm mô hình.

Bác gọt pho mát thành cầu thang, mỗi mét một bậc. Sau đó bác đặt đường cong của giá thật lên trên và cắt theo đường cong ấy. Thế là có một cái cầu trượt nằm cạnh cầu thang, còn trên bàn là những mẩu góc, phần cầu thang nhô ra khỏi cầu trượt. Hình dưới đây vẽ cho giá $\frac1x$ của làng Hạ, vì ở đó các mẩu góc to hơn, dễ thấy hơn.

![Hình 1. Cầu thang trên chạm cầu trượt ở đầu trái mỗi bậc, cầu thang dưới chạm ở đầu phải. Hình vẽ cho giá 1/x.](figs/01-vi.svg)

"Có vô hạn mẩu góc," Oliver nói, "nên cầu thang phải đắt hơn cầu trượt, mà đắt hơn đến vô hạn." Cậu cược phần bánh vào câu đó. Alice cược ngược lại, dù cô bé chưa nói được vì sao.

## Giữa hai cầu thang

Cầu trượt đi xuống từ trái sang phải, và ta chỉ cần có thế. Trên đoạn từ $k$ đến $k+1$, chỗ cao nhất là tại $k$, chỗ thấp nhất là tại $k+1$. Vì vậy phần diện tích ở đó nằm giữa hai hình chữ nhật có bề rộng $1$: bậc trên cao bằng giá tại $k$, bậc dưới cao bằng giá tại $k+1$. Với giá $\frac1x$ trong hình, mấy đoạn đầu như sau.

| Đoạn | Bậc trên | Cầu trượt | Bậc dưới |
|---|---:|---:|---:|
| từ $1$ đến $2$ | 1 | 0,693 | 0,5 |
| từ $2$ đến $3$ | 0,5 | 0,405 | 0,333 |
| từ $3$ đến $4$ | 0,333 | 0,288 | 0,25 |

Để ý một chút sẽ thấy các bậc dưới chính là các bậc trên dời đi một chỗ. Những số $\frac12,\frac13,\frac14$ có mặt ở cả hai cột. Nhờ vậy, một cầu thang làm được việc ở cả hai phía. Giá nào chỉ đi xuống cũng thế. Giờ ta cộng lại, mỗi làng một lần.

**Trước hết là các bậc dưới.** Với $\frac1{x^2}$, đó là $\frac14+\frac19+\frac1{16}+\cdots$, và chúng nằm dưới cầu trượt, mà cả cầu trượt chỉ tốn $1$ đồng. Do đó tổng của ông thủ quỹ, $1+\frac14+\frac19+\cdots$, không bao giờ vượt quá $1+1=2$. Tổng này tăng theo từng số hạng và bị chặn trên, nên có giới hạn. Vậy cầu thang có tổng hữu hạn.

**Rồi đến các bậc trên.** Với $\frac1x$, tổng $1+\frac12+\cdots+\frac1n$ nằm trên cầu trượt từ $1$ đến $n+1$, tức là lớn hơn $\ln(n+1)$. Ta đã biết số này lớn lên không giới hạn, nên cầu thang cũng lớn lên không giới hạn.

Hai lý lẽ ấy dùng được cho mọi giá chỉ đi xuống và không bao giờ âm. Cầu trượt có tổng hữu hạn thì cầu thang cũng thế, cầu trượt không có thì cầu thang cũng không. Đó là **tiêu chuẩn tích phân**. Tính một tổng thường khó, trong khi tích phân nằm bên cạnh lại hay có sẵn dụng cụ trong ngăn. Ta được ngay ranh giới cho mọi tổng $1+\frac1{2^p}+\frac1{3^p}+\cdots$: tổng hữu hạn đúng khi $p$ lớn hơn $1$, giống hệt các giếng.

## Con mèo dồn các mẩu góc

Cầu thang của ông thủ quỹ tốn nhiều nhất là $2$, còn cầu trượt tốn $1$. Vậy các mẩu góc tuy nhiều vô hạn, gộp lại vẫn không quá $1$. Oliver đã thua. Nhưng cả đống ấy là bao nhiêu pho mát? Còn ở làng bên, nơi cả cầu trượt lẫn cầu thang đều vô hạn, các mẩu góc biết đâu lớn bao nhiêu cũng được.

Câu trả lời đến từ Euclid, con mèo của giáo sư. Từ nãy mèo ta vẫn nhìn chằm chằm vào mấy mẩu pho mát. Euclid đặt chân lên mẩu thứ hai, đẩy thẳng sang trái, không nâng lên cũng không hạ xuống, cho tới khi mẩu ấy nằm ngay dưới mẩu thứ nhất. Rồi mẩu thứ ba, thành ra nằm dưới mẩu thứ hai. Alice hiểu ra ngay. Tất cả các mẩu góc nằm gọn trong cột đầu tiên, một cái hộp rộng $1$ và cao $1$!

Mẩu góc của bậc thứ $k$ nằm giữa hai độ cao: độ cao của bậc ấy và độ cao của bậc kế tiếp. Từ đó trở xuống là chỗ của mẩu sau. Cho nên trong hộp, các mẩu xếp dưới nhau mà không chồng lên nhau. Mỗi mẩu chỉ chiếm một phần của tầng mình, vì cầu trượt đã cắt mất một miếng. Cộng cả lại, diện tích của chúng nhỏ hơn cái hộp.

![Hình 2. Mọi mẩu góc được đẩy sang trái, vào cột đầu tiên. Chúng nằm dưới nhau và không chồng lên nhau.](figs/02-vi.svg)

Euclid chén sạch các mẩu góc, còn phần bánh về tay Alice, và cô chia lại cho Oliver một nửa. Với một giá bắt đầu từ độ cao $f(1)$, cái hộp có diện tích $f(1)$. Vậy cầu thang trên đắt hơn cầu trượt nhiều nhất là bằng bậc đầu tiên.

::: {.verse}
**Pho mát**

| Góc này nối tiếp góc kia,
| Đếm hoài không hết, biết chia mấy phần?
| Mèo ta khẽ đẩy bằng chân,
| Góc sau chui xuống nằm gần góc trên.
| Tầng trên tầng dưới kề bên,
| Vừa trong cái hộp, nằm yên cả bầy.
:::

## Mười bậc bắt được một tổng vô hạn

Ông thủ quỹ muốn biết tổng tiền của mình là số nào. Ta tạm giữ các số nhỏ, đã chia cho $4$. Nếu dừng sau mười bậc, ông có $1{,}54977$, và còn thiếu toàn bộ phần sau: $\frac1{11^2}+\frac1{12^2}+\cdots$. Nhưng phần sau cũng là một cầu thang, và có thể đặt nó cạnh cầu trượt theo hai cách. Đặt bậc $11$ lên đoạn từ $10$ đến $11$, bậc $12$ lên đoạn kế tiếp, và cứ thế. Khi ấy các bậc nằm dưới cầu trượt. Vậy phần sau nhỏ hơn cầu trượt từ $10$ trở đi, tức là nhỏ hơn $\frac1{10}$. Bây giờ dời tất cả các bậc sang phải một chỗ, để bậc $11$ nằm trên đoạn từ $11$ đến $12$. Khi ấy chúng nhô lên trên cầu trượt. Vậy phần sau lớn hơn cầu trượt từ $11$ trở đi, tức là lớn hơn $\frac1{11}$. Cả tổng nằm

$$\text{giữa}\quad1{,}54977+\tfrac1{11}\approx1{,}6407\quad\text{và}\quad1{,}54977+\tfrac1{10}\approx1{,}6498 .$$

Sau mười bậc, ta biết tổng với sai số nhỏ hơn $0{,}01$. Nếu chỉ cộng thôi thì phải một trăm bậc mới tới gần được như vậy. Giá trị đúng là $\frac{\pi^2}6\approx1{,}6449$. Euler đã tìm ra số này, ở đây ta tạm công nhận. Giờ ta nhân lại với số $4$ trong hợp đồng. Tính theo đường cong, cái giếng tốn $4$ đồng. Tính theo từng mét, nó tốn từ $6{,}563$ đến $6{,}599$ đồng, và giá trị đúng khoảng $6{,}58$. Khoảng cách giữa hai số cũng rộng gấp bốn, chừng $0{,}036$. Nếu ông thủ quỹ muốn biết tổng tiền của chính mình với sai số nhỏ hơn $0{,}01$ thì phải cộng hai mươi bậc.

![Hình 3. Phần sau bậc mười, đặt bên dưới rồi bên trên cầu trượt. Nhờ vậy tổng bị kẹp giữa hai vạch cách nhau chưa tới 0,01.](figs/03-vi.svg)

## Phần còn lại của làng bên

Còn làng Hạ, với $1+\frac12+\frac13+\cdots$? Cầu thang và cầu trượt đều lớn lên không giới hạn. Nhưng các mẩu góc ở đây cũng nằm gọn trong một hộp. Thêm mỗi bậc, hộp lại có thêm một mẩu. Vậy tổng các mẩu góc chỉ tăng, mà không bao giờ vượt quá $1$. Do đó nó có giới hạn.

| Số bậc $n$ | $10$ | $100$ | $1000$ | $10\,000$ |
|---|---:|---:|---:|---:|
| Cầu thang $1+\frac12+\cdots+\frac1n$ | 2,929 | 5,187 | 7,485 | 9,788 |
| Cầu trượt $\ln n$ | 2,303 | 4,605 | 6,908 | 9,210 |
| Hiệu | 0,626 | 0,582 | 0,578 | 0,577 |

Trong bảng, cầu trượt dừng ở $n$ theo cách viết quen thuộc, tuy cầu thang $n$ bậc kéo tới tận $n+1$. Vì vậy hiệu còn lẫn đoạn cầu trượt cuối cùng. Đoạn ấy nhỏ hơn $\frac1n$ và tiến về $0$, nên giới hạn vẫn thế. Đó là số $0{,}5772\ldots$, đúng bằng diện tích tất cả các mẩu góc trong hộp. Người ta gọi đó là **hằng số Euler** và viết là $\gamma$.

Con số này được việc lắm. Khi nào cầu thang lên tới $10$ đồng? Lúc đó $\ln n$ phải vào khoảng $10-0{,}5772$, tức là $n\approx e^{9{,}4228}\approx12\,367$. Cho máy tính cộng từng phân số một, tổng vượt $10$ đúng ở bậc $12\,367$. Còn muốn tới $100$ đồng thì cần khoảng $1{,}5\cdot10^{43}$ bậc, một số mà không máy tính nào đếm tới nổi.

![Hình 4. Cầu thang và cầu trượt đều lên cao không giới hạn. Khoảng cách giữa hai bên tiến tới khoảng 0,577. Mỗi vạch bên dưới ứng với số bậc gấp mười lần vạch trước.](figs/04-vi.svg)

## Khi cầu trượt lại đi lên

Cách của con mèo cần một cầu trượt chỉ có đi xuống. Giáo sư Abel vẽ một cầu trượt lượn sóng: $\sin^2(\pi x)$. Đường này chạm đất tại mỗi số nguyên và lên tới $1$ ở giữa hai số nguyên. Cầu thang chỉ đọc độ cao tại các số nguyên, nên đọc được $0$, rồi lại $0$, và chẳng tốn đồng nào. Trong khi đó mỗi con sóng có diện tích $\frac12$, và tổng của cầu trượt là vô hạn. Ở đây cầu thang không cho biết gì về cầu trượt, vì giữa hai số nguyên cầu trượt có thể đi lên rồi lại đi xuống.

![Hình 5. Một cầu trượt lượn sóng. Tại các số nguyên độ cao là 0 nên cầu thang nằm bẹp, nhưng diện tích thì vô hạn.](figs/05-vi.svg)

Nếu lúc đầu giá có lên có xuống thì cũng không sao, miễn là từ một bậc nào đó giá chỉ đi xuống. Các bậc đầu là một tổng hữu hạn, mà một tổng hữu hạn thì không ảnh hưởng tới việc cả tổng có hữu hạn hay không.

## Con đường đã đi

![Hình 6. Một hình vẽ, hai câu hỏi. Cái hộp chứa mẩu góc trả lời được cả hai.](figs/06-vi.svg)

::: {.verse}
**Cùng có hoặc cùng không**

| Cầu thang kề cầu trượt,
| Cùng xuống dốc dài dài.
| Một bên tổng tính được
| Là tính được cả hai.
|
| Muốn biết tổng bao nhiêu,
| Đếm mười bậc rồi thôi.
| Phần sau chẳng còn nhiều,
| Cầu trượt lo giúp rồi.
:::

Ông thủ quỹ ký vào bản tính theo cầu trượt. Bác đào giếng ăn cái cầu thang, từng bậc một, từ trên xuống, và bảo chắc cũng sắp no. Rồi bác mở ngăn cuối cùng của hộp đồ để cất dao. Trong ngăn không có dụng cụ nào. "Ngăn ấy," bác nói, "để dành cho $e^{-x^2}$." Hóa đơn ở cả hai phía của $0$ là hữu hạn, điều đó đã biết nhờ so sánh. Nhưng nếu không dụng cụ nào vừa, thì hóa đơn ấy là số nào?

## Bí mật toán học

> **Tiêu chuẩn tích phân.** Cho $f$ liên tục, không âm và giảm trên $[1;+\infty)$. Khi đó
>
> $$f(k+1)\le\int_k^{k+1}f(x)\,dx\le f(k),$$
>
> và chuỗi $\sum_{k=1}^\infty f(k)$ hội tụ khi và chỉ khi tích phân suy rộng $\int_1^\infty f(x)\,dx$ hội tụ.
>
> **Phần dư.** Nếu cả hai hội tụ thì phần còn thiếu sau $n$ số hạng thỏa mãn
>
> $$\int_{n+1}^\infty f(x)\,dx\le\sum_{k=n+1}^\infty f(k)\le\int_n^\infty f(x)\,dx .$$
>
> **Các mẩu góc.** Hiệu $\sum_{k=1}^nf(k)-\int_1^nf(x)\,dx$ luôn có giới hạn, nằm giữa $0$ và $f(1)$. Với $f(x)=\frac1x$, giới hạn ấy là hằng số Euler $\gamma\approx0{,}5772$.

Ký hiệu $\sum_{k=1}^\infty f(k)$ nghĩa là $f(1)+f(2)+f(3)+\cdots$, tức là giới hạn của các **tổng riêng**, những tổng dừng lại sau một số hữu hạn số hạng. "Giảm" ở đây hiểu là không bao giờ đi lên. Giới hạn trong ý thứ ba vẫn tồn tại khi cả chuỗi lẫn tích phân đều phân kỳ. Đến nay chưa ai biết $\gamma$ có phải là số hữu tỉ, tức là một phân số của hai số nguyên, hay không.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tiêu chuẩn tích phân | Cầu thang bên cạnh cầu trượt | Xét một chuỗi bằng dụng cụ có sẵn trong ngăn |
| Các mẩu góc | Con mèo dồn hết vào một hộp | Cầu thang và cầu trượt chênh nhau nhiều nhất bằng bậc đầu |
| Phần dư | Sau mười bậc thì đến lượt cầu trượt | Được giá trị tốt từ ít số hạng |
| $\gamma$ | Phần có pho mát trong hộp, với $\frac1x$ | $1+\frac12+\cdots+\frac1n\approx\ln n+0{,}577$ |
| Giảm | Cầu trượt lượn sóng chạm đất ở các số nguyên | Điều kiện của tiêu chuẩn |

## Thử nghĩ xem

1. Cộng ba số hạng của $1+\frac1{2^3}+\frac1{3^3}+\cdots$ rồi dùng hai cầu trượt để kẹp cả tổng.
2. $\frac1{2\ln2}+\frac1{3\ln3}+\frac1{4\ln4}+\cdots$ có hữu hạn không? Biết rằng hàm $\ln(\ln x)$ có đạo hàm $\frac1{x\ln x}$.
3. Vì sao hiệu trong bảng của làng bên phải giảm khi đi từ $n$ sang $n+1$? Hãy so $\frac1{n+1}$ với cầu trượt từ $n$ đến $n+1$.

::: {.answers}
**Lời giải.** 1. $1+\frac18+\frac1{27}\approx1{,}162$. Phần dư nằm giữa $\int_4^\infty\frac{dx}{x^3}=\frac1{32}$ và $\int_3^\infty\frac{dx}{x^3}=\frac1{18}$. Vậy tổng nằm giữa $1{,}19$ và $1{,}22$. 2. Không. Cầu trượt từ $2$ đến $b$ tốn $\ln(\ln b)-\ln(\ln2)$, và số này lớn lên không giới hạn. Nhưng rất chậm: tại $b=10^{80}$, số hạng đầu mới chỉ khoảng $5{,}2$. 3. Thêm một bậc, cầu thang được thêm $\frac1{n+1}$. Cầu trượt được thêm phần diện tích từ $n$ đến $n+1$, phần này lớn hơn, vì trên đoạn ấy cầu trượt cao hơn đầu phải của đoạn. Do đó hiệu nhỏ đi.
:::

## Ghi chú lịch sử

**Chàng trai mười chín tuổi phân xử chữ số thứ hai mươi.** Euler tính hằng số $\gamma$ đến 15 chữ số. Năm 1790 Lorenzo Mascheroni đưa ra 32 chữ số. Năm 1809 Johann von Soldner lại được kết quả khác, bắt đầu từ chữ số thứ hai mươi. Ai đúng? Gauss quen một người tính rất giỏi là F. G. B. Nicolai, khi ấy mười chín tuổi, và nhờ anh tính lại. Nicolai tính tới 40 chữ số và ra đúng như Soldner. Mascheroni chỉ đúng 19 chữ số đầu.

*Nguồn: J. C. Lagarias, "Euler's constant: Euler's work and modern developments", Bulletin of the American Mathematical Society 50 (2013).*

**Một tiêu chuẩn không mang tên ai.** Nhà toán học Scotland Colin Maclaurin được nhớ đến nhờ chuỗi mang tên ông, dù chính ông ghi công ấy cho Taylor. Còn tiêu chuẩn tích phân, một kết quả quan trọng của chính ông, thì hầu hết sách in ra mà không kèm tên người nào. Một số người gọi là tiêu chuẩn Maclaurin-Cauchy. Sách của Maclaurin ra năm 1742, gần năm mươi năm trước khi Cauchy ra đời. Cho đến nay, cái cầu trượt nằm giữa hai cầu thang vẫn là toàn bộ phép chứng minh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Colin Maclaurin", MacTutor.*
