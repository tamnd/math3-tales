---
title: Cái giếng không đáy
form: 2
quote: "Tiền đặt cọc: một cái thìa. Phần còn lại, đào tới đáy sẽ tính."
by: "Điều chín của một bản hợp đồng, in chữ nhỏ"
---

Hợp đồng nào cũng nên có trang cuối. Bản mà giáo sư Abel vừa mở thì có, nhưng cái giếng ghi trong đó thì không có chỗ cuối. Làng Thượng muốn có cái giếng sâu nhất thế gian, và để khỏi ai qua mặt, họ đặt hẳn một cái không đáy. Bác đào giếng đọc xong chẳng sợ. Khách nào ở lâu với bác thì được bớt giá. Mét đầu tiên đã đào sẵn. Từ đó trở đi, ở độ sâu $x$ mét, giá là $\frac4{x^2}$ đồng cho một mét.

Làng Hạ không chịu kém. Họ cũng đặt một cái giếng không đáy, lại còn tự hào vì cách tính giá của mình gọn hơn: $\frac4x$ đồng cho một mét. Ngay ở mét đầu, hai giá bằng nhau, và cả hai đều giảm dần về $0$.

Ông thủ quỹ làng Thượng khóc, còn ông thủ quỹ làng Hạ xoa tay. Ông này nói đào mãi thì tốn mãi, tiền nào cho đủ. Ông kia nói giá làng mình cũng giảm về $0$ như họ, chắc chẳng đến nỗi nào. Ông nào cũng nhầm về chính làng mình.

![Hình 1. Giá một mét ở hai làng. Cả hai đều tiến về 0. Diện tích dưới mỗi đường cong là hóa đơn cho tất cả các mét.](figs/01-vi.svg)

## Dừng lại trước, rồi hãy hỏi

Ở đây có hai từ phải phân biệt. **Giá** là số tiền cho một mét, còn **tổng tiền** là số tiền cho cả cái giếng. Nhưng tổng tiền nghĩa là gì, khi công việc không bao giờ xong? Chẳng ai cộng nổi một hóa đơn dài vô tận. Nhưng ta có thể dừng ở độ sâu $b$ nào đó và cộng đến đấy. Đó là một tích phân bình thường, và ngăn trên cùng mở được, vì $-\frac1x$ là một nguyên hàm của $\frac1{x^2}$:

$$\int_1^b\frac4{x^2}\,dx=4\Bigl(1-\frac1b\Bigr).$$

| Dừng ở $b$ mét | $2$ | $4$ | $10$ | $100$ | $1000$ |
|---|---:|---:|---:|---:|---:|
| Làng Thượng, đồng | 2 | 3 | 3,6 | 3,96 | 3,996 |
| Làng Hạ, đồng | 2,8 | 5,5 | 9,2 | 18,4 | 27,6 |

Xem dòng đầu. Cứ thêm một mét, hóa đơn lại tăng, và tiến gần $4$ đến mức nào cũng được, nhưng không chạm $4$. "Bao giờ thì chỉ còn thiếu $0{,}01$ đồng?" ông thủ quỹ hỏi. Từ độ sâu $400$ mét. "Còn $0{,}001$ đồng?" Từ $4000$ mét. Vậy $4$ là giới hạn của các hóa đơn, và tổng tiền của cái giếng không đáy được hiểu chính là giới hạn này:

$$\int_1^\infty\frac4{x^2}\,dx=\lim_{b\to\infty}\int_1^b\frac4{x^2}\,dx=4 .$$

Ký hiệu $\infty$ ở đây không phải một độ sâu. Nó chỉ dặn ta cho $b$ lớn lên không ngừng. Tích phân như thế gọi là **tích phân suy rộng**. Giới hạn là một con số thì ta nói tích phân **hội tụ**, không có thì ta nói **phân kỳ**.

Việc không bao giờ xong mà sao tổng tiền lại hữu hạn? Hãy tăng gấp đôi độ sâu, rồi gấp đôi nữa. Từ $1$ đến $2$ mét hết $2$ đồng, từ $2$ đến $4$ hết $1$ đồng, từ $4$ đến $8$ hết nửa đồng, lần sau chỉ bằng nửa lần trước. Bây giờ lấy một cái hộp đựng vừa bốn đồng. Hai đồng đầu chiếm nửa hộp. Đồng tiếp theo chiếm nửa chỗ còn lại, nửa đồng sau đó lại chiếm nửa chỗ còn lại nữa, và cứ thế. Hộp không bao giờ tràn.

## Người láng giềng tự hào

Bây giờ đến dòng thứ hai. Dụng cụ cho $\frac4x$ là $4\ln x$, nên đào tới $b$ thì làng Hạ trả $4\ln b$. Cũng tăng gấp đôi độ sâu xem sao. Từ $1$ đến $2$ hết $4\ln2\approx2{,}77$ đồng. Từ $2$ đến $4$ hết $4\ln4-4\ln2$, lại đúng $2{,}77$, và từ $4$ đến $8$ cũng thế. Mỗi mét rẻ đi, nhưng lần sau số mét nhiều gấp đôi lần trước, nên vừa khéo bù cho nhau. Hộp to mấy cũng không đựng nổi.

Phải công nhận là chậm. Có $100$ đồng, làng Hạ đào được $e^{25}$ mét, tức $72$ triệu kilômét, gần nửa đường đến mặt trời. Nhưng hợp đồng ghi là giếng không đáy, nên sớm muộn hóa đơn cũng vượt qua mọi số tiền. Giá tiến về $0$ thì chưa đủ, nó còn phải tiến về $0$ đủ nhanh.

![Hình 2. Mỗi bậc là một lần tăng gấp đôi độ sâu. Ở làng Thượng, bậc sau tốn bằng nửa bậc trước. Ở làng Hạ, bậc nào cũng tốn như nhau.](figs/02-vi.svg)

::: {.verse}
**Hai cái giếng**

| Giếng này hai, một, nửa đồng,
| Đào đi đào mãi mà không hết tiền.
| Giếng kia sâu gấp đôi lên
| Lại thu chừng ấy, triền miên chẳng ngừng.
| Túi đầy mấy cũng xin đừng
| Theo chân giếng ấy, biết chừng về đâu.
:::

## Ranh giới ở đâu?

Giữa $\frac1{x^2}$ và $\frac1x$ phải có một ranh giới. Ta xét giá $\frac1{x^p}$ cho một mét, với số mũ $p$ tùy ý. Nếu $p$ khác $1$, ngăn kéo cho

$$\int_1^b\frac1{x^p}\,dx=\frac{b^{1-p}-1}{1-p}.$$

Mọi chuyện nằm ở $b^{1-p}$. Nếu $p$ lớn hơn $1$ thì số mũ $1-p$ âm, $b^{1-p}$ tiến về $0$, và tổng tiền là $\frac1{p-1}$. Nếu $p$ nhỏ hơn $1$ thì $b^{1-p}$ lớn lên không ngừng. Tại $p=1$ thì gặp logarit, mà logarit cũng lớn lên không ngừng. Vậy ranh giới nằm ở $1$. Làng Hạ đứng đúng trên ranh giới, và ở đó đã phải trả tiền mãi không thôi. Giá mà số mũ là $1{,}01$ thì làng ấy đã có một tổng tiền, tuy là khá lớn.

| Số mũ $p$ | $2$ | $1{,}5$ | $1{,}1$ | $1{,}01$ | $1$ |
|---|---:|---:|---:|---:|---:|
| Tổng tiền của giếng không đáy | 1 | 2 | 10 | 100 | không có |

## Cái giếng trong ống khói

Có thứ gì vô tận theo chiều cao không? Tờ phiếu tiếp theo là của một ống khói: $\frac1{\sqrt x}$, từ $0$ đến $1$. Tại $0$ hàm này không có giá trị, và gần $0$ thì vọt lên không có điểm dừng. Ta lại dừng trước chỗ rắc rối, ở một số $c$ nhỏ, rồi hỏi đến giới hạn:

$$\int_c^1\frac1{\sqrt x}\,dx=2-2\sqrt c .$$

Với $c=0{,}04$ ta được $1{,}6$, với $c=0{,}0001$ ta được $1{,}98$, và khi $c$ tiến về $0$ thì kết quả tiến đến $2$. Vậy ống khói cũng có tổng tiền. Giáo sư vẽ lại hình, đổi chỗ hai trục cho nhau, và gặp lại người quen. Từ $y=\frac1{\sqrt x}$ suy ra $x=\frac1{y^2}$. Vậy ống khói gồm một hình vuông diện tích $1$ và cái giếng không đáy với giá $\frac1{y^2}$, tổng tiền cũng bằng $1$.

Với số mũ nào cũng đổi chỗ được như thế. Từ $y=\frac1{x^p}$ suy ra $x=\frac1{y^{1/p}}$, và nếu $p$ nhỏ hơn $1$ thì $\frac1p$ lớn hơn $1$. Bởi vậy ở gần $0$, ranh giới bị lật ngược: từ $0$ đến $1$, diện tích dưới $\frac1{x^p}$ hữu hạn khi $p$ nhỏ hơn $1$, và không hữu hạn khi $p$ bằng $1$ trở lên. Riêng $\frac1x$ đổi chỗ hai trục thì vẫn như cũ, nên phía nào cũng không có tổng tiền.

![Hình 3. Ống khói, và cũng hình ấy khi đổi chỗ hai trục. Đó là một hình vuông và một cái giếng không đáy.](figs/03-vi.svg)

## Hóa đơn không ai tính được

Làng thứ ba muốn giá $e^{-x^2}$, tính từ $1$ trở đi. Ta đã biết ngăn trên cùng không có công thức cho hàm này. Vậy có phải từ chối không?

Không cần. Từ $1$ trở đi, $x^2$ không nhỏ hơn $x$, nên $e^{-x^2}$ không lớn hơn $e^{-x}$. Cái giếng đắt hơn này thì có tổng tiền: $\int_1^be^{-x}\,dx=e^{-1}-e^{-b}$, và giới hạn là $e^{-1}\approx0{,}368$. Giờ hãy cho giếng rẻ dừng ở một $b$ bất kỳ. Hóa đơn của nó tăng theo $b$, vì không mét nào có giá âm, và không bao giờ vượt quá $0{,}368$. Một đại lượng chỉ tăng mà bị chặn trên thì có giới hạn. Đó là tính chất của các số thực ở Chương 3. Thế là tổng tiền tồn tại, dù ta không có công thức nào. Cộng các dải mỏng thì được khoảng $0{,}139$.

Phép **so sánh** này còn dùng được theo chiều kia. Làng thứ tư đưa ra giá $\frac{2+\sin x}x$, tờ phiếu này cũng không có công thức. Nhưng $2+\sin x$ ít nhất là $1$, nên giá ấy ít nhất là $\frac1x$. Hóa đơn của $\frac1x$ đã vượt qua mọi số tiền, thì hóa đơn đắt hơn còn vượt sớm hơn. Làng thứ tư không có tổng tiền.

Có điều giá không được âm. Nếu dấu thay đổi, trước hết hãy xét giá trị tuyệt đối. Với $\frac{\sin x}{x^2}$, giá trị tuyệt đối nhiều nhất là $\frac1{x^2}$. Vậy tất cả các mảnh trên trục và dưới trục, tính là số dương hết, có diện tích gộp lại nhiều nhất là $1$. Khi ấy các mảnh bên trên có tổng, các mảnh bên dưới cũng có tổng, và ta được phép lấy tổng trên trừ tổng dưới. Người ta gọi đó là **hội tụ tuyệt đối**.

![Hình 4. Từ 1 trở đi, đường dưới luôn thấp hơn đường trên. Diện tích của đường trên hữu hạn, nên của đường dưới cũng hữu hạn.](figs/04-vi.svg)

## Phải hỏi hai lần

Trong túi bác đào giếng vẫn còn một tờ phiếu cũ. Ở độ sâu $0$ có một vỉa đá mỏng, và gần đó mỗi mét mất $\frac1{x^2}$ giờ. Oliver đã thay hai đầu $-1$ và $1$ vào $-\frac1x$ rồi được $-2$ giờ, vì cậu bước ngang qua chỗ đứt ở $0$. Vậy thật ra mất bao lâu? Bây giờ thì trả lời được. Ta dừng lại ở cả hai phía của vỉa đá và hỏi hai lần. Từ $c$ đến $1$ mất $\frac1c-1$ giờ, số này lớn lên không ngừng khi $c$ tiến về $0$. Vậy không có tổng nào cả, và chẳng ai đào qua nổi vỉa đá này.

Tích phân nào bỏ ngỏ cả hai đầu thì phải hỏi hai lần, và đầu nào cũng phải có giới hạn riêng. Lấy hàm $x$ trên cả trục số. Từ $-10$ đến $10$, tích phân bằng $0$, và từ $-b$ đến $b$ cũng thế. Nhưng từ $-10$ đến $20$ lại được $150$. Vậy số $0$ kia chẳng nói lên điều gì về cả trục số. Ta gặp nó chỉ vì đã đi về hai phía xa như nhau. Còn với $\frac1{1+x^2}$, bên nào cũng có giới hạn $\frac\pi2$, nên cả trục số có diện tích $\pi$, dù ta đi bên trái xa hơn hay bên phải xa hơn.

![Hình 5. Đường cong 1/x² vọt lên không ngừng ở cả hai phía của 0. Số −2 sinh ra từ một bước nhảy qua chỗ đứt.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Ba kiểu vô tận, và các cách tìm câu trả lời.](figs/06-vi.svg)

::: {.verse}
**Dòng chữ nhỏ**

| Giếng không có đáy thì sao?
| Cứ dừng một chỗ, xem vào tiền công.
| Cho sâu thêm mãi mà trông:
| Tiền gần một số, hay không có bờ.
| Hai đầu bỏ ngỏ, đừng mơ
| Hỏi chung một lượt, phải chờ từng bên.
| Hàm nào khó tính, chớ quên
| Tìm hàm đắt giá đứng trên mà so.
:::

Làng Thượng trả trước bốn đồng rồi mời mọi người ăn tối. Đang húp canh, ông thủ quỹ nảy ra một ý. Ông thích trả theo từng mét chẵn hơn: mỗi mét một giá cố định, lấy giá ở chỗ mét ấy bắt đầu. Giá mà chỗ nào cũng đổi thì làm ông chóng mặt. Tức là thay cái cầu trượt bằng một cầu thang. Tính vậy có tốn như nhau không, và ít nhất thì tổng tiền có còn hữu hạn không?

## Bí mật toán học

> **Tích phân suy rộng.** Cho $f$ liên tục trên $[a;+\infty)$. Khi đó
>
> $$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^bf(x)\,dx ,$$
>
> nếu giới hạn này là một số. Nếu $f$ liên tục trên $(a;b]$ và không bị chặn gần $a$, ta lấy giới hạn của $\int_c^bf(x)\,dx$ khi $c$ tiến đến $a$ từ bên phải. Có nhiều đầu bỏ ngỏ thì mỗi đầu một giới hạn riêng, và mọi giới hạn ấy đều phải tồn tại.
>
> **Các lũy thừa.** $\int_1^\infty\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p>1$, với giá trị $\frac1{p-1}$. $\int_0^1\frac{dx}{x^p}$ hội tụ khi và chỉ khi $p<1$, với giá trị $\frac1{1-p}$.
>
> **Tiêu chuẩn so sánh.** Cho $f$ và $g$ liên tục với $0\le f(x)\le g(x)$. Nếu $\int g$ hội tụ thì $\int f$ hội tụ. Nếu $\int f$ phân kỳ thì $\int g$ phân kỳ.
>
> **Hội tụ tuyệt đối.** Nếu $\int|f|$ hội tụ thì $\int f$ hội tụ. Chiều ngược lại không đúng: $\int f$ có thể hội tụ trong khi $\int|f|$ thì không.

Trong $[a;+\infty)$, dấu ngoặc vuông cho biết $a$ thuộc khoảng này, dấu ngoặc tròn cho biết không có số cuối cùng. Để hiểu quy tắc sau chót, hãy xét $f+|f|$. Hàm này nằm giữa $0$ và $2|f|$ nên tích phân của nó hội tụ theo tiêu chuẩn so sánh, mà $f$ là $f+|f|$ bớt đi $|f|$. Chiều ngược lại hỏng với $\frac{\sin x}x$ từ $1$ trở đi: tích phân của nó hội tụ, còn tích phân của giá trị tuyệt đối thì không. Điều này ở đây ta tạm công nhận.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích phân suy rộng | Dừng ở $b$ trước, rồi cho $b$ lớn lên | Cho "tổng tiền" một ý nghĩa |
| $\frac1{x^2}$ | Hộp bốn đồng, mỗi lần lấp nửa chỗ trống | Việc vô tận, tổng tiền hữu hạn |
| $\frac1x$ | Lần nào gấp đôi cũng tốn 2,77 đồng | Tiến về $0$ là chưa đủ |
| So $p$ với $1$ | Cái giếng trong ống khói | Ranh giới, và bản lật ngược gần $0$ |
| So sánh | Giếng đắt hơn mà có tổng, giếng rẻ hơn mà không có | Có câu trả lời dù không có công thức |
| Hai đầu bỏ ngỏ | Vỉa đá ở $0$ | Đầu nào cũng phải hỏi riêng |

## Thử nghĩ xem

1. $\int_0^\infty e^{-3x}\,dx$ bằng bao nhiêu? Còn $\int_0^\infty xe^{-x}\,dx$? Câu sau hãy dùng quy tắc từng phần ở truyện trước, với $u'=e^{-x}$ và $v=x$.
2. $\int_1^\infty\frac{dx}{x^2+5x}$ có hội tụ không? Bạn không cần tính giá trị.
3. Nếu đào mãi mà tổng tiền vẫn hữu hạn, giá có bắt buộc phải tiến về $0$ không? Tại mỗi số nguyên $n\ge2$, hãy dựng một tam giác mảnh cao $n$, rộng $\frac2{n^3}$, còn ở các chỗ khác cho giá bằng $0$.

::: {.answers}
**Lời giải.** 1. $\int_0^be^{-3x}\,dx=\frac{1-e^{-3b}}3$, nên giới hạn là $\frac13$. Dùng từng phần, $\int_0^bxe^{-x}\,dx=1-(b+1)e^{-b}$, và giới hạn là $1$. 2. Có. Từ $1$ trở đi, hàm này nằm dưới $\frac1{x^2}$, mà tích phân của $\frac1{x^2}$ bằng $1$. 3. Không. Tam giác tại $n$ có diện tích $\frac12\cdot n\cdot\frac2{n^3}=\frac1{n^2}$, và tổng của các số này hữu hạn. Vậy mà các đỉnh cứ cao dần lên. Tuy nhiên, nếu giá không bao giờ tăng thì giá buộc phải tiến về $0$.
:::

## Ghi chú lịch sử

**Cái kèn làm cả thế kỷ ngạc nhiên.** Năm 1644, Evangelista Torricelli công bố một vật thể dài vô tận. Ông lấy đường cong $y=\frac1x$ từ một chỗ nào đó trở đi, cho quay quanh trục, và chứng tỏ rằng phần không gian bên trong là hữu hạn. Kết quả gây nhiều chú ý và thán phục, vì nó trái hẳn với trực giác của các nhà toán học thời đó. Torricelli chưa có nguyên hàm. Ông dùng những lát mỏng của Cavalieri theo một kiểu mới, với các lát cong. Ngày nay chỉ cần một dòng: hình tròn tại $x$ có diện tích $\frac\pi{x^2}$, tức là cùng dạng với giá của làng Thượng, chỉ thay $4$ bằng $\pi$. Nếu bắt đầu từ $x=1$ thì vật thể vô tận ấy có thể tích $\pi$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Evangelista Torricelli", MacTutor.*
