---
title: Cái giếng không đáy
form: 2
quote: "Tiền đặt cọc: một cái thìa. Phần còn lại, đào tới đáy sẽ tính."
by: "Điều chín của một bản hợp đồng, in chữ nhỏ"
---

Hợp đồng nào cũng nên có trang cuối. Bản mà giáo sư Abel vừa mở thì có, nhưng cái giếng ghi trong đó thì không có chỗ cuối. Làng Thượng muốn có cái giếng sâu nhất thế gian, và để khỏi ai qua mặt, họ đặt hẳn một cái không đáy. Bác đào giếng đọc xong chẳng sợ. Khách càng ở lâu với bác, bác càng tính rẻ: càng xuống sâu, giá càng hạ. Mét đầu tiên đã đào sẵn. Từ đó trở đi, ở độ sâu $x$ mét, giá là $\frac4{x^2}$ đồng cho một mét.

Làng Hạ không chịu kém. Họ cũng đặt một cái giếng không đáy, lại còn tự hào vì cách tính giá của mình gọn hơn: $\frac4x$ đồng cho một mét. Ở những mét đầu, hai giá chẳng hơn kém nhau mấy, và cả hai đều tụt dần về $0$.

Ông thủ quỹ làng Thượng khóc, còn ông thủ quỹ làng Hạ xoa tay. Ông này nói đào mãi thì tốn mãi, tiền nào cho đủ. Ông kia nói giá làng mình có đắt hơn họ bao nhiêu đâu. Cả hai ông đều nhầm.

![Hình 1. Giá một mét ở hai làng. Cả hai đều tiến về 0. Diện tích dưới mỗi đường cong là hóa đơn.](figs/01-vi.svg)

## Dừng lại trước, rồi hãy hỏi

"Tất cả" nghĩa là gì, khi công việc không bao giờ xong? Chẳng ai cộng nổi một hóa đơn dài vô tận. Nhưng ta có thể dừng ở độ sâu $b$ nào đó và cộng đến đấy. Đó là một tích phân bình thường, và ngăn trên cùng mở được, vì $-\frac1x$ là một nguyên hàm của $\frac1{x^2}$:

$$\int_1^b\frac4{x^2}\,dx=4\Bigl(1-\frac1b\Bigr).$$

| Dừng ở $b$ mét | $2$ | $4$ | $10$ | $100$ | $1000$ |
|---|---:|---:|---:|---:|---:|
| Làng Thượng, đồng | 2 | 3 | 3,6 | 3,96 | 3,996 |
| Làng Hạ, đồng | 2,8 | 5,5 | 9,2 | 18,4 | 27,6 |

Xem dòng đầu. Cứ thêm một mét, hóa đơn lại tăng, và tiến gần $4$ đến mức nào cũng được, nhưng không chạm $4$. "Sai không quá một phần trăm đồng chứ?" ông thủ quỹ hỏi. Từ mét thứ $400$ trở đi. "Một phần nghìn?" Từ mét thứ $4000$. Vậy $4$ là giới hạn của các hóa đơn, và giá của cái giếng không đáy được hiểu chính là giới hạn này:

$$\int_1^\infty\frac4{x^2}\,dx=\lim_{b\to\infty}\int_1^b\frac4{x^2}\,dx=4 .$$

Ký hiệu $\infty$ ở đây không phải một độ sâu. Nó chỉ dặn ta cho $b$ lớn lên không ngừng. Tích phân như thế gọi là **tích phân suy rộng**. Giới hạn là một con số thì ta nói tích phân **hội tụ**, không có thì ta nói **phân kỳ**.

Việc không bao giờ xong mà sao giá lại hữu hạn? Hãy tăng gấp đôi độ sâu, rồi gấp đôi nữa. Từ $1$ đến $2$ mét hết $2$ đồng, từ $2$ đến $4$ hết $1$ đồng, từ $4$ đến $8$ hết nửa đồng, lần sau chỉ bằng nửa lần trước. Xếp số tiền ấy vào một cái hộp đựng vừa bốn đồng, thì mỗi lần thêm lại lấp đúng một nửa chỗ còn trống.

## Người láng giềng tự hào

Bây giờ đến dòng thứ hai. Dụng cụ cho $\frac4x$ là $4\ln x$, nên đào tới $b$ thì làng Hạ trả $4\ln b$. Cũng tăng gấp đôi độ sâu xem sao. Từ $1$ đến $2$ hết $4\ln2\approx2{,}77$ đồng. Từ $2$ đến $4$ hết $4\ln4-4\ln2$, lại đúng $2{,}77$, và từ $4$ đến $8$ cũng thế. Mỗi mét rẻ đi, nhưng lần sau số mét nhiều gấp đôi lần trước, thành ra vừa bù lại hết. Hộp to mấy cũng không đựng nổi.

Phải công nhận là chậm. Có $100$ đồng, làng Hạ đào được $e^{25}$ mét, tức $72$ triệu kilômét, gần nửa đường đến mặt trời. Nhưng hợp đồng ghi là giếng không đáy, nên sớm muộn số tiền nào cũng bị vượt qua. Giá tiến về $0$ là chưa đủ. Giá phải tiến về $0$ đủ nhanh.

![Hình 2. Mỗi bậc là một lần tăng gấp đôi độ sâu. Ở làng Thượng, bậc sau tốn bằng nửa bậc trước. Ở làng Hạ, bậc nào cũng tốn như nhau.](figs/02-vi.svg)

::: {.verse}
**Hai cái giếng**

| Giếng này hai, một, nửa đồng,
| Đào đi đào mãi mà không hết tiền.
| Giếng kia sâu gấp đôi lên
| Lại thu chừng ấy, triền miên chẳng ngừng.
| Túi đầy mấy cũng xin đừng
| Theo chân giếng ấy đi cùng đáy sâu.
:::

## Ranh giới ở đâu?

Giữa $\frac1{x^2}$ và $\frac1x$ phải có một ranh giới. Ta xét giá $\frac1{x^p}$, với số mũ $p$ tùy ý. Nếu $p$ khác $1$, ngăn kéo cho

$$\int_1^b\frac1{x^p}\,dx=\frac{b^{1-p}-1}{1-p}.$$

Mọi chuyện nằm ở $b^{1-p}$. Nếu $p$ lớn hơn $1$ thì số mũ $1-p$ âm, $b^{1-p}$ tiến về $0$, và giá là $\frac1{p-1}$. Nếu $p$ nhỏ hơn $1$ thì $b^{1-p}$ lớn lên không ngừng. Còn đúng tại $p=1$ là người láng giềng với cái logarit của mình. Vậy ranh giới nằm ở $1$, và làng Hạ đứng bên phía không may, chỉ cách có một sợi tóc.

| Số mũ $p$ | $2$ | $1{,}5$ | $1{,}1$ | $1{,}01$ | $1$ |
|---|---:|---:|---:|---:|---:|
| Giá của giếng không đáy | 1 | 2 | 10 | 100 | không có |

## Ống khói là cái giếng nằm nghiêng

Có thứ gì vô tận theo chiều cao không? Tờ phiếu tiếp theo là của một ống khói: $\frac1{\sqrt x}$, từ $0$ đến $1$. Tại $0$ hàm này không có giá trị, và gần $0$ thì vọt lên không có điểm dừng. Ta lại dừng trước chỗ rắc rối, ở một số $c$ nhỏ, rồi hỏi đến giới hạn:

$$\int_c^1\frac1{\sqrt x}\,dx=2-2\sqrt c .$$

Với $c=0{,}04$ ta được $1{,}6$, với $c=0{,}0001$ ta được $1{,}98$, và khi $c$ tiến về $0$ thì kết quả tiến đến $2$. Vậy ống khói cũng có giá. Giáo sư xoay tờ giấy một góc vuông, nhìn từ bên cạnh, và gặp lại người quen. Đường cong $y=\frac1{\sqrt x}$ cũng là đường $x=\frac1{y^2}$. Nhìn từ bên cạnh, ống khói gồm một hình vuông diện tích $1$, chồng lên trên là cái giếng không đáy với giá $\frac1{y^2}$, cũng tốn đúng $1$.

Xoay ngang thì nhanh thành chậm, chậm thành nhanh. Bởi vậy ở gần $0$, ranh giới bị lật ngược: $\frac1{x^p}$ có diện tích hữu hạn từ $0$ đến $1$ khi $p$ nhỏ hơn $1$, và không có khi $p$ bằng $1$ trở lên. Riêng giá $\frac1x$ thì phía nào cũng hỏng.

![Hình 3. Ống khói, và cũng hình ấy xoay nằm ngang. Đó là một hình vuông và một cái giếng không đáy.](figs/03-vi.svg)

## Hóa đơn không ai tính được

Làng thứ ba muốn giá $e^{-x^2}$, tính từ $1$ trở đi. Ta đã biết ngăn trên cùng không có công thức cho hàm này. Vậy có phải từ chối không?

Không cần. Từ $1$ trở đi, $x^2$ không nhỏ hơn $x$, nên $e^{-x^2}$ không lớn hơn $e^{-x}$. Cái giếng đắt hơn này thì có giá: $\int_1^be^{-x}\,dx=e^{-1}-e^{-b}$, và giới hạn là $e^{-1}\approx0{,}368$. Giờ hãy cho giếng rẻ dừng ở một $b$ bất kỳ. Hóa đơn của nó tăng theo $b$, vì không mét nào có giá âm, và không bao giờ vượt quá $0{,}368$. Một đại lượng chỉ tăng mà bị chặn trên thì có giới hạn. Đó là tính chất của các số thực ở Chương 3. Thế là giá tồn tại, dù ta không có công thức nào. Cộng các dải mỏng thì được khoảng $0{,}139$.

Phép **so sánh** này đòi giá không được âm. Nếu giá đổi dấu, trước hết hãy xét độ lớn của nó. Với $\frac{\sin x}{x^2}$, độ lớn nhiều nhất là $\frac1{x^2}$, nên tổng các độ lớn hữu hạn. Khi ấy phần diện tích trên trục và phần dưới trục, phần nào cũng hữu hạn. Người ta gọi đó là **hội tụ tuyệt đối**.

![Hình 4. Từ 1 trở đi, đường dưới luôn thấp hơn đường trên. Diện tích của đường trên hữu hạn, nên của đường dưới cũng hữu hạn.](figs/04-vi.svg)

## Hóa đơn âm hai đồng

Đến lúc này Oliver viết hóa đơn nhanh như phiếu gửi tới. Có tờ ghi $\frac1{x^2}$, từ $-1$ đến $1$, mặt đất ở $0$. Cậu lấy $-\frac1x$, thay hai đầu vào và được $-1-1=-2$. Thế nghĩa là bác đào giếng nợ làng hai đồng, coi như tiền trả cho cái thú được đào. Bác lộn hết các túi ra tìm. Bác vốn thật thà.

Nhưng $\frac1{x^2}$ ở đâu cũng dương, mà diện tích nằm trên trục thì không thể âm. Oliver đã bước ngang qua chỗ đứt ở $0$. Phải dừng lại ở cả hai phía của chỗ ấy và hỏi hai lần. Từ $c$ đến $1$, hóa đơn là $\frac1c-1$, số này lớn lên không ngừng khi $c$ tiến về $0$. Vậy tờ phiếu này không có giá.

Ai có hai đầu bỏ ngỏ thì phải hỏi hai lần, và đầu nào cũng phải có giới hạn riêng. Lấy giá $x$, đi từ xa tít bên trái sang xa tít bên phải. Từ $-10$ đến $10$, tổng bằng $0$, và từ $-b$ đến $b$ cũng thế. Nhưng từ $-10$ đến $20$ lại được $150$. Có số $0$ chỉ là vì ta đi về hai phía nhanh như nhau, mà điều ấy thì chẳng ai quy định. Còn với $\frac1{1+x^2}$, bên nào cũng có giới hạn $\frac\pi2$, nên cả trục số có giá $\pi$, đi kiểu gì cũng vậy.

![Hình 5. Đường cong 1/x² vọt lên không ngừng ở cả hai phía của 0. Số −2 sinh ra từ một bước nhảy qua chỗ đứt.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Ba kiểu vô tận, và hai cách tìm câu trả lời.](figs/06-vi.svg)

::: {.verse}
**Dòng chữ nhỏ**

| Giếng không có đáy, đừng liều,
| Dừng đâu cũng được, tính theo chỗ dừng.
| Rồi cho chỗ ấy xuống từng
| Bậc sâu, sâu nữa, tiền chừng đến đâu.
| Gặp khi tính chẳng ra câu,
| Tìm hàm đắt hẳn dẫn đầu mà so.
| Hàm kia đã có giá cho,
| Thì hàm rẻ nữa cũng lo xong rồi.
:::

Làng Thượng trả trước bốn đồng rồi mời mọi người ăn tối. Đang húp canh, ông thủ quỹ nảy ra một ý. Ông thích trả theo từng mét chẵn hơn: mỗi mét một giá cố định, lấy giá ở đầu trên của mét ấy. Đường cong chỗ nào cũng đổi làm ông chóng mặt. Tức là thay cái cầu trượt bằng một cầu thang. Tính vậy có tốn như nhau không, và ít nhất có còn hữu hạn không?

## Bí mật toán học

> **Tích phân suy rộng.** Cho $f$ liên tục trên $[a;\infty)$. Khi đó
>
> $$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^bf(x)\,dx ,$$
>
> nếu giới hạn này là một số. Nếu $f$ liên tục trên $(a;b]$ và không bị chặn gần $a$, ta lấy giới hạn của $\int_c^bf(x)\,dx$ khi $c$ tiến đến $a$ từ bên phải. Có nhiều đầu bỏ ngỏ thì mỗi đầu một giới hạn riêng, và mọi giới hạn ấy đều phải tồn tại.
>
> **Các lũy thừa.** $\int_1^\infty\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p>1$, với giá trị $\frac1{p-1}$. $\int_0^1\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p<1$, với giá trị $\frac1{1-p}$.
>
> **Tiêu chuẩn so sánh.** Cho $f$ và $g$ liên tục với $0\le f(x)\le g(x)$. Nếu $\int g$ hội tụ thì $\int f$ hội tụ. Nếu $\int f$ phân kỳ thì $\int g$ phân kỳ.
>
> **Hội tụ tuyệt đối.** Nếu $\int|f|$ hội tụ thì $\int f$ hội tụ. Điều ngược lại không đúng.

Trong $[a;\infty)$, dấu ngoặc vuông cho biết $a$ thuộc khoảng này, dấu ngoặc tròn cho biết không có số cuối cùng. Để hiểu quy tắc sau chót, hãy xét $f+|f|$. Hàm này nằm giữa $0$ và $2|f|$ nên tích phân của nó hội tụ theo tiêu chuẩn so sánh, mà $f$ là $f+|f|$ bớt đi $|f|$. Ví dụ cho điều ngược lại là $\frac{\sin x}x$ từ $1$ trở đi: tích phân của nó hội tụ, còn tích phân của độ lớn thì không. Điều này ở đây ta xin tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích phân suy rộng | Dừng ở $b$ trước, rồi cho $b$ lớn lên | Cho chữ "tất cả" một ý nghĩa |
| $\frac1{x^2}$ | Hộp bốn đồng, mỗi lần lấp nửa chỗ trống | Việc vô tận, giá hữu hạn |
| $\frac1x$ | Lần nào gấp đôi cũng tốn 2,77 đồng | Tiến về $0$ là chưa đủ |
| So $p$ với $1$ | Ống khói là cái giếng nằm nghiêng | Ranh giới, và bản lật ngược gần $0$ |
| So sánh | Một cái giếng đắt hơn mà vẫn có giá | Có câu trả lời dù không có công thức |
| Hai đầu bỏ ngỏ | Hóa đơn $-2$ đồng | Chỗ đứt nào cũng phải hỏi riêng |

## Thử nghĩ xem

1. $\int_0^\infty e^{-3x}\,dx$ bằng bao nhiêu? Còn $\int_0^\infty xe^{-x}\,dx$? Câu sau hãy dùng tích phân từng phần.
2. $\int_1^\infty\frac{dx}{x^2+5x}$ có hội tụ không? Bạn không cần tính giá trị.
3. Nếu hóa đơn vô tận là hữu hạn, giá có bắt buộc phải tiến về $0$ không? Tại mỗi số nguyên $n\ge2$, hãy dựng một tam giác mảnh cao $n$, rộng $\frac2{n^3}$, còn ở các chỗ khác cho giá bằng $0$.

::: {.answers}
**Lời giải.** 1. $\int_0^be^{-3x}\,dx=\frac{1-e^{-3b}}3$, nên giá trị là $\frac13$. Dùng từng phần, $\int_0^bxe^{-x}\,dx=1-(b+1)e^{-b}$, và giới hạn là $1$. 2. Có. Từ $1$ trở đi, hàm này nằm dưới $\frac1{x^2}$, mà tích phân của $\frac1{x^2}$ bằng $1$. 3. Không. Tam giác tại $n$ có diện tích $\frac12\cdot n\cdot\frac2{n^3}=\frac1{n^2}$, và tổng của các số này hữu hạn. Vậy mà các đỉnh cứ cao dần lên. Tuy nhiên, nếu giá không bao giờ tăng thì giá buộc phải tiến về $0$.
:::

## Ghi chú lịch sử

**Cái kèn làm cả thế kỷ ngạc nhiên.** Năm 1644, Evangelista Torricelli công bố một vật thể dài vô tận. Ông lấy đường cong $y=\frac1x$ từ một chỗ nào đó trở đi, cho quay quanh trục, và chứng tỏ rằng phần không gian bên trong là hữu hạn. Kết quả gây nhiều chú ý và thán phục, vì nó trái hẳn với trực giác của các nhà toán học thời đó. Torricelli chưa có nguyên hàm. Ông dùng những lát mỏng của Cavalieri theo một kiểu mới, với các lát cong. Ngày nay chỉ cần một dòng: hình tròn tại $x$ có diện tích $\frac\pi{x^2}$, tức là cùng dạng với giá của làng Thượng, chỉ thay $4$ bằng $\pi$. Nếu bắt đầu từ $x=1$ thì vật thể vô tận ấy có thể tích $\pi$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Evangelista Torricelli", MacTutor.*
