---
title: Hóa đơn của nhà hàng xóm
form: 2
quote: "Tối nào họ cũng sang xem hóa đơn của tôi. Chưa ai hỏi tôi có khỏe không."
by: "Ông hàng xóm bán bánh mì của bác Dolsemm"
---

Trong túi Oliver có hai đồng xu, trong đó một đồng đúng là của cậu. Cậu muốn mua đá lát sân, mà bác Dolsemm, một nữ thợ nề, thì bán theo diện tích. Phiến vuông cạnh $1$ mét giá $1$ đồng. Phiến tiếp theo cạnh $\frac12$ mét, nên giá $\frac14$ đồng. Phiến sau nữa cạnh $\frac13$ mét, giá $\frac19$ đồng. Oliver muốn mua hết, mỗi cỡ một phiến, không thiếu cỡ nào.

Bác Dolsemm viết hóa đơn: $1$, $\frac14$, $\frac19$, $\frac1{16}$, rồi viết tiếp. Tờ giấy rủ từ mặt bàn xuống đất, băng qua sân, ra khỏi cổng. Trên đầu tờ, bác đã ghi: "Trả ngay một lần." Không ai đọc được tổng số tiền, vì tờ giấy không có dòng cuối.

![Hình 1. Những phiến đá cạnh 1, 1/2, 1/3, ... mét và giá của từng phiến.](figs/01-vi.svg)

Hai đồng có đủ trả một hóa đơn không bao giờ hết không?

## Một tổng không ai gọi được tên

Alice cộng dần những dòng đầu, được các tổng riêng.

| Số dòng đã trả | Tổng riêng (đồng) |
|---:|---:|
| 1 | 1,000 |
| 2 | 1,250 |
| 3 | 1,361 |
| 4 | 1,424 |
| 10 | 1,550 |
| 100 | 1,635 |
| 1000 | 1,644 |

"Gần như đứng yên rồi còn gì," Oliver nói, và đặt hai đồng xu lên bàn. Alice đẩy trả lại. Cô đã xem những phiến đá xây cầu với các bậc $1,\frac12,\frac13,\ldots$. Các tổng riêng của chúng trông cũng như sắp đứng yên, thế mà vượt qua mọi con số trên đời. Bảng số không biết chuyện gì sẽ đến sau.

"Phải biết tổng là bao nhiêu trước đã," cô nói. "Rồi mới xem có dưới hai đồng hay không."

Nghe rất có lý, nhưng quanh bàn không ai làm nổi. May thay, chẳng cần ai phải làm.

## Cầu thang chỉ đi lên

Hãy nhìn lại các tổng riêng. Hóa đơn này không có dòng nào âm, nên tổng riêng không bao giờ giảm, giống một người khách leo cầu thang mà chỉ biết đi lên. Bây giờ có hai trường hợp. Hoặc có một cái trần, tức là một số mà không tổng riêng nào vượt qua. Hoặc không có trần, và khi đó các tổng riêng vượt qua mọi số bạn kể ra.

Nếu có trần thì các tổng riêng buộc phải lắng về một số. Vì sao? Trong tất cả các trần, lấy cái thấp nhất và gọi là $S$. Bây giờ bạn đòi sai lệch không quá $\frac1{100}$. Số $S-\frac1{100}$ thấp hơn cái trần thấp nhất, nên không phải là trần. Vậy có một tổng riêng nằm trên số đó. Từ đấy về sau các tổng riêng không đi xuống nữa, mà cũng không vượt qua $S$. Thế là tất cả nằm dưới $S$ hoặc đúng tại $S$, và cách $S$ không quá $\frac1{100}$. Bạn đòi mức nào khác thì cũng lý luận y như vậy. Do đó các tổng riêng tiến về $S$, và $S$ là tổng của cả hóa đơn. (Vì sao có cái trần thấp nhất? Đó là một tính chất của các số thực đã gặp ở chương trước.)

![Hình 2. Hai mươi tổng riêng đầu tiên. Chúng chỉ đi lên. Nếu về sau cũng không tổng riêng nào vượt vạch 2, chúng phải lắng về một số, dưới vạch hoặc đúng tại vạch. Hai mươi chấm chưa chứng minh được điều đó. Tờ hóa đơn nhà bên sẽ làm giúp.](figs/02-vi.svg)

Vậy một hóa đơn không có dòng âm thì có tổng khi và chỉ khi có trần. Ta không cần biết các tổng riêng tìm về số nào. Ta chỉ cần tìm ra một cái trần, và trần nào cũng được.

## Tờ hóa đơn nhà bên

Cạnh nhà bác Dolsemm có ông hàng xóm bán bánh mì, và ông cũng có một hóa đơn không dòng cuối. Dòng đầu là $1$. Sau đó là $\frac1{1\cdot2}$, $\frac1{2\cdot3}$, $\frac1{3\cdot4}$ và tiếp tục như thế. Tờ này thì cộng được, vì $\frac1{2\cdot3}=\frac12-\frac13$ và $\frac1{3\cdot4}=\frac13-\frac14$. Dòng này bớt đi bao nhiêu, dòng sau trả lại bấy nhiêu. Sau $n$ dòng chỉ còn hai đầu, và tổng riêng là $1+1-\frac1n=2-\frac1n$. Không bao giờ quá $2$.

Alice và Oliver trải hai tờ hóa đơn cạnh nhau trên sàn nhà ông hàng xóm.

| Dòng | Bác Dolsemm | Ông hàng xóm | Tổng riêng, bác Dolsemm | Tổng riêng, ông hàng xóm |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1,000 | 1,000 |
| 2 | 1/4 | 1/2 | 1,250 | 1,500 |
| 3 | 1/9 | 1/6 | 1,361 | 1,667 |
| 4 | 1/16 | 1/12 | 1,424 | 1,750 |
| 10 | 1/100 | 1/90 | 1,550 | 1,900 |

Dòng đầu của hai tờ bằng nhau. Ở mỗi dòng $n$ sau đó, bác Dolsemm đòi $\frac1{n\cdot n}$, ông hàng xóm đòi $\frac1{(n-1)\cdot n}$. Ông chia cho số bé hơn nên đòi nhiều hơn, kể cả ở những dòng không có trong bảng. Vì thế, tổng riêng của bác Dolsemm lúc nào cũng không quá tổng riêng của ông hàng xóm ở cùng dòng, mà của ông thì dưới $2$.

![Hình 3. Sáu dòng đầu của hai hóa đơn. Không cột nào của bác Dolsemm cao hơn cột của ông hàng xóm.](figs/03-vi.svg)

Vậy hai đồng là đủ. Tờ hóa đơn có tổng, tuy ta chưa hề trông thấy cái tổng ấy. Đó là **tiêu chuẩn so sánh**: nếu mỗi khoản đều không âm và không lớn hơn khoản ở cùng dòng trên một hóa đơn có tổng, thì hóa đơn của bạn cũng có tổng.

Lại còn được thối tiền nữa. Oliver còn dư khoảng $0{,}355$ đồng, vì tổng là $\frac{\pi^2}6$, khoảng $1{,}645$. Leonhard Euler là người tìm ra số này, và ở đây ta tạm tin lời ông. Hóa đơn của ông hàng xóm không cho ta biết con số ấy, chỉ cho biết là có tổng.

::: {.verse}
**Gửi ông hàng xóm**

| Ông ơi, cho mượn hóa đơn,
| Xem thôi, cháu chẳng trả hơn đồng nào.
| So dòng thấp với dòng cao,
| Ông hơn, hoặc cháu chỉ vào bằng vai.
| Tổng ông dù có kéo dài,
| Cũng chưa chạm mốc là hai đồng tròn.
| Cháu chưa biết tổng, nhưng còn
| Hai đồng là đủ, ngủ ngon một lèo.
:::

## So theo chiều nào?

Tiêu chuẩn này cũng dùng được theo chiều đi lên. Nếu các khoản của bạn ít nhất bằng các khoản của một hóa đơn có tổng riêng vượt mọi con số, thì tổng riêng của bạn cũng vượt mọi con số. Nhưng tiêu chuẩn này có một mặt trái, và Oliver tìm ra ngay lập tức. Cậu lý luận: $\frac1{n^2}$ nhỏ hơn $\frac1n$, những phiến đá xây cầu với $\frac1n$ không có tổng, vậy đá lát sân cũng không có tổng.

| Bạn biết gì | Suy ra được gì |
|---|---|
| Hóa đơn của tôi nằm dưới một tờ có tổng | Tờ của tôi có tổng |
| Hóa đơn của tôi nằm trên một tờ không có tổng | Tờ của tôi không có tổng |
| Hóa đơn của tôi nằm dưới một tờ không có tổng | Chưa biết gì |
| Hóa đơn của tôi nằm trên một tờ có tổng | Chưa biết gì |

Kém tiền một ông nhà giàu thì chưa chắc đã nghèo. Cả $\frac1{n^2}$ lẫn $\frac1{2n}$ đều nằm dưới $\frac1n$. Tờ thứ nhất có tổng, tờ thứ hai thì không, vì bằng đúng một nửa của các bậc đá xây cầu.

![Hình 4. Tổng riêng của ba hóa đơn. Hai tờ nằm dưới tờ 1/n. Một tờ lắng về một số, tờ kia thì không.](figs/04-vi.svg)

Điều kiện không có khoản âm cũng cần thiết. Một hóa đơn mỗi dòng bớt cho khách $1$ đồng có các khoản $-1,-1,-1,\ldots$. Khoản nào cũng nhỏ hơn $\frac14$, $\frac19$, vân vân, vậy mà tổng riêng cứ tụt xuống không có đáy.

## Đá xếp trong phòng

Từ nãy đến giờ bác Dolsemm không nói gì. Bây giờ bác đem đá xếp xuống sàn một căn phòng dài $2$ mét, rộng $1$ mét. Phiến đầu chiếm nửa phòng. Hai phiến $\frac12$ và $\frac13$ xếp thành một cột rộng $\frac12$. Bốn phiến tiếp theo, từ $\frac14$ đến $\frac17$, thành một cột rộng $\frac14$, và tám phiến sau nữa thành cột rộng $\frac18$. Cột nào có số phiến gấp đôi thì hẹp đi một nửa.

![Hình 5. Tất cả các phiến nằm gọn trong căn phòng 2 mét nhân 1 mét. Cột sau chứa số phiến gấp đôi cột trước và hẹp bằng một nửa.](figs/05-vi.svg)

Xếp chồng lên như thế có đụng tường không? Cột bắt đầu bằng $\frac14$ có bốn phiến, không phiến nào cao quá $\frac14$. Vậy cả cột cao không quá $1$. Cột nào cũng lý luận như thế. Còn các bề rộng $1+\frac12+\frac14+\cdots$ cộng lại là $2$. Vậy tất cả các phiến giá không quá $2$ đồng. Đây là chứng minh thứ hai, và chứng minh này thì cầm chổi quét được.

Cách gom thành cột cũng dùng được cho các lũy thừa khác. Cho các khoản là $\frac1{n^3}$. Dòng $4$ đến dòng $7$ là bốn khoản, không khoản nào lớn hơn $\frac1{4^3}=\frac1{64}$, nên cộng lại không quá $\frac4{64}=\frac1{16}$. Dòng $8$ đến dòng $15$ là tám khoản, không khoản nào lớn hơn $\frac1{8^3}=\frac1{512}$, nên cộng lại không quá $\frac8{512}=\frac1{64}$. Số khoản gấp đôi, còn khoản lớn nhất thì nhỏ đi tám lần. Vậy mức chặn của bó sau bằng $\frac28=\frac14$ mức chặn của bó trước, mà $1+\frac14+\frac1{16}+\cdots$ là $\frac43$. Thế là có trần.

Bây giờ cho các khoản là $\frac1{n^p}$, với $p$ là một số cố định. Đá lát sân có $p=2$, đá xây cầu có $p=1$. Số $p$ không cần nguyên: $n^{1/2}$ là $\sqrt n$, còn $n^{1{,}1}$ là $n$ nhân với căn bậc mười của $n$. Chẳng hạn, căn bậc mười của $1024$ là $2$, nên $1024^{1{,}1}$ là $2048$. Trường hợp nào cũng thế, $n$ gấp đôi thì $n^p$ gấp $2^p$ lần. Vậy từ bó này sang bó sau, số khoản gấp đôi, khoản lớn nhất phải chia cho $2^p$, và mức chặn được nhân với $\frac2{2^p}$.

| $p$ | Số nhân $2/2^p$, khoảng | Có tổng không? |
|---:|---:|---|
| 3 | 0,250 | Có |
| 2 | 0,500 | Có |
| 1,1 | 0,933 | Có, không quá khoảng 15 |
| 1 | 1,000 | Không, đây là đá xây cầu |
| 0,5 | 1,414 | Không, khoản nào cũng ít nhất bằng của đá xây cầu |

Nếu $p$ lớn hơn $1$ thì số nhân nhỏ hơn $1$. Các mức chặn khi ấy là một chuỗi hình học có tổng, nên hóa đơn cũng có tổng. Nếu $p$ bằng $1$ hoặc nhỏ hơn thì $\frac1{n^p}$ ít nhất bằng $\frac1n$, và không có tổng. Biên giới chạy đúng dọc theo những phiến đá xây cầu.

## Hàng xóm na ná

Nhiều hóa đơn trông rối rắm mà về lâu về dài lại giống một ông hàng xóm quen. Lấy $\frac{2n+1}{n^3+n}$ chẳng hạn. Khi $n$ lớn, số $1$ ở trên và chữ $n$ đứng lẻ ở dưới hầu như không đáng kể so với $2n$ và $n^3$, nên phân số này xấp xỉ $\frac{2n}{n^3}=\frac2{n^2}$. Chia cho $\frac1{n^2}$, ba dòng đầu cho $1{,}5$, $2$, $2{,}1$, dòng $10$ cho $2{,}079$, dòng $100$ cho $2{,}010$. Tỉ số tiến về $2$. Vậy từ một dòng nào đó, tỉ số luôn nằm giữa $1$ và $3$. Điều này được việc theo cả hai chiều. Mỗi khoản khi ấy rẻ hơn $3$ phiến đá lát cùng dòng, mà ba lần hóa đơn đá lát sân thì có tổng, nên tờ hóa đơn rối cũng có tổng. Những dòng trước đó chỉ có hữu hạn, chúng chỉ góp thêm một số tiền cố định. Mặt khác, mỗi khoản khi ấy đắt hơn $1$ phiến. Nên giả sử đá lát sân không có tổng thì tờ hóa đơn rối cũng không có.

![Hình 6. Khoản của tờ hóa đơn rối chia cho khoản của đá lát sân. Tỉ số tiến về 2, nên từ một dòng nào đó luôn nằm dưới 3 và trên 1.](figs/06-vi.svg)

Nói chung, cho hai hóa đơn gồm toàn khoản dương. Nếu tỉ số các khoản tiến về một số $c$ lớn hơn $0$, thì từ một dòng nào đó tỉ số nằm giữa $\frac c2$ và $2c$, nên hoặc cả hai có tổng, hoặc cả hai không. Đó là **tiêu chuẩn so sánh giới hạn**, và nhờ có tiêu chuẩn này, bạn khỏi phải mò những bất đẳng thức khéo léo.

Bạn dùng phép so sánh mỗi khi viết một số có vô số chữ số. Nếu ai đó bốc thăm để chọn từng chữ số, thì $0{,}d_1d_2d_3\ldots$ nghĩa là gì? Đó là hóa đơn $\frac{d_1}{10}+\frac{d_2}{100}+\frac{d_3}{1000}+\cdots$. Không chữ số nào lớn hơn $9$, nên tờ này nằm dưới $\frac9{10}+\frac9{100}+\frac9{1000}+\cdots=1$. Vậy dãy chữ số nào cũng là một số, có quy luật hay không cũng thế.

## Con đường đã đi

![Hình 7. Làm sao biết có tổng mà không cần biết tổng.](figs/07-vi.svg)

Khi Oliver trả tiền xong, Alice viết lên giấy gói:

::: {.verse}
**Dưới cái trần**

| Tổng leo, chẳng xuống bao giờ,
| Có trần thì cũng lững lờ rồi yên.
| Không trần thì vượt mái hiên,
| Vượt cây, vượt núi, vượt miền trăng sao.
| Tờ kia có tổng, lẽ nào
| Tờ nằm bên dưới leo vào bao la?
| Còn tờ leo tít, leo xa,
| Tờ trên tờ ấy cũng là leo theo.
:::

Nhưng bác Dolsemm đã viết sang tờ khác. Nước sông đang lên, mỗi ngày bác cần thêm người: ngày đầu một thợ, ngày thứ hai hai thợ, ngày thứ ba ba thợ. Ngày thứ $n$ có $n$ thợ, và mỗi người được trả $\frac1{2^n}$ đồng. Alice đi gõ cửa từng nhà, cả làng không ai có hóa đơn nào như vậy. Không có hàng xóm thì biết làm thế nào?

## Bí mật toán học

> **Cái trần.** Cho $a_k\ge0$ với mọi $k$. Chuỗi $\displaystyle\sum_{k=1}^\infty a_k$ hội tụ khi và chỉ khi các tổng riêng $s_n$ bị chặn trên.
>
> **So sánh.** Cho $0\le a_k\le b_k$ với mọi $k\ge K$. Nếu $\sum b_k$ hội tụ thì $\sum a_k$ hội tụ. Nếu $\sum a_k$ phân kỳ thì $\sum b_k$ phân kỳ.
>
> **So sánh giới hạn.** Cho $a_k>0$, $b_k>0$ và $\dfrac{a_k}{b_k}\to c$ với $0<c<\infty$. Khi đó $\sum a_k$ hội tụ khi và chỉ khi $\sum b_k$ hội tụ.
>
> **Lũy thừa.** $\displaystyle\sum_{k=1}^\infty\frac1{k^p}$ hội tụ khi và chỉ khi $p>1$.

"Bị chặn trên" nghĩa là có một cái trần $M$ sao cho $s_n\le M$ với mọi $n$. Số $K$ cho phép bắt đầu so sánh muộn: những dòng đầu làm tổng lớn hay nhỏ đi, nhưng không quyết định việc có tổng. Mũi tên trong $\frac{a_k}{b_k}\to c$ nghĩa là tỉ số tiến về $c$. Cần để ý rằng $c$ khác $0$. Nếu tỉ số tiến về $0$ thì hóa đơn của bạn nằm thấp hơn hẳn tờ kia, và chỉ còn dùng được một chiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng riêng chỉ tăng | Người khách leo cầu thang dưới trần nhà | Biết là có tổng mà không cần biết tổng |
| So sánh | Hai tờ hóa đơn trải cạnh nhau trên sàn | Nhờ một chuỗi đã quen |
| Mặt trái của so sánh | Kém tiền một ông nhà giàu | Ở đây đừng kết luận gì |
| So sánh giới hạn | Tờ hóa đơn rối, mỗi dòng xấp xỉ hai phiến đá | Bỏ đi những phần không đáng kể |
| $\sum\frac1{k^p}$ | Đá xếp trong phòng, cột càng về sau càng hẹp | Có sẵn một dãy hàng xóm cho đủ trường hợp |

## Thử nghĩ xem

1. Hóa đơn với các khoản $\frac1{n^2+5}$ có tổng không? Còn hóa đơn với các khoản $\frac1{\sqrt n}$?
2. Oliver làm mất một triệu dòng đầu của hóa đơn đá lát sân. Phần còn lại có tổng không? Có lớn không?
3. Tỉ số giữa các khoản của bạn và các khoản $\frac1n$ của đá xây cầu tiến về $\frac1{1000}$. Oliver mừng cho bạn vì phải trả ít đến thế. Cậu nói có đúng không?

::: {.answers}
**Lời giải.** 1. Tờ thứ nhất có, vì $\frac1{n^2+5}$ nhỏ hơn $\frac1{n^2}$. Tờ thứ hai không, vì $\frac1{\sqrt n}$ ít nhất bằng $\frac1n$. Ở đây $p$ là một nửa. 2. Có. Bớt đi hữu hạn dòng thì trần vẫn còn. Phần còn lại nhỏ hơn phần còn lại trên hóa đơn của ông hàng xóm, mà phần ấy là $2-(2-\frac1{1\,000\,000})$, tức một phần triệu. 3. Không. Số $\frac1{1000}$ lớn hơn $0$, nên hóa đơn của bạn cũng cùng số phận với đá xây cầu, không có tổng. Các tổng riêng của bạn chỉ bằng khoảng một phần nghìn của đá xây cầu, mà một phần nghìn của thứ không có trần thì vẫn không có trần.
:::

## Ghi chú lịch sử

**Hóa đơn không có số chín.** Hóa đơn $1,\frac12,\frac13,\ldots$ không có tổng. Năm 1914, A. J. Kempner bỏ đi mọi phân số có chữ số $9$ ở mẫu, như $\frac19$, $\frac1{19}$, $\frac1{92}$. Ông chứng minh rằng phần còn lại có tổng, và tổng ấy nhỏ hơn $90$. Giá trị của tổng là khoảng $22{,}92$. Dùng cách gom bó trong truyện này cũng tìm được một cái trần. Có $8\cdot9^{d-1}$ số gồm $d$ chữ số mà không có số chín, và mỗi khoản không quá $\frac1{10^{d-1}}$. Vậy cả bó không quá $8\cdot(\frac9{10})^{d-1}$, và tất cả các bó cộng lại ở dưới $80$. Ở đây cũng thế: ta biết là có tổng trước khi có ai nói được tổng bằng mấy.

*Nguồn: R. Baillie, "Summing the curious series of Kempner and Irwin", arXiv 0806.4410.*
