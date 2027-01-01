---
title: Lấy miếng to nhất trước
form: 2
quote: "Tôi còn nợ bác một phần một trăm hai mươi ổ bánh. Của bác đây. Xin bác đừng hắt hơi."
by: "Bác thợ bánh ở Phố Thách Đố, hôm phát lương"
---

Thứ bảy nào Phố Thách Đố cũng trả công bằng bánh mì. Bác thợ bánh mang đến một ổ bánh, một con dao dài và một hộp cờ giấy. Trên cả cầu tàu không ai kỹ tính bằng bác.

Tuần này bác Nolbren được lĩnh $\frac{7}{15}$ ổ bánh. "Thế thì cắt thành mười lăm lát rồi lấy bảy lát," Oliver nói. Nhưng bác thợ bánh không cắt như vậy. Miếng nào rời bàn của bác cũng phải cắm một lá cờ, và lá cờ cho biết miếng ấy là mấy phần của cả ổ. Cờ chỉ có loại mang số $1$ ở trên: $\frac12$, $\frac13$, $\frac14$, $\frac15$, và cứ thế, đếm được đến đâu có đến đấy. Mỗi loại trong hộp chỉ có đúng một lá, vì tối đến bác phải kiểm cờ, mà thấy hai lá $\frac15$ là bác rối ngay.

Vậy không thể lấy bảy miếng $\frac1{15}$. Suất của bác Nolbren phải ghép từ những miếng mang cờ khác nhau, và cộng lại phải đúng bằng $\frac{7}{15}$, không thừa không thiếu một mẩu vụn.

![Hình 1. Ổ bánh nặng 1200 gam, chỗ tô màu là suất của bác Nolbren. Trong hộp, mỗi loại cờ có một lá.](figs/01-vi.svg)

Ổ bánh nặng $1200$ gam. Một phần mười lăm là $80$ gam, nên bảy phần mười lăm là $560$ gam. Bạn có ghép được không? Hãy lấy một băng giấy dài mười lăm ô, tô màu bảy ô, rồi thử lấp kín bảy ô ấy bằng một phần hai, một phần ba, một phần tư của cả băng, mỗi thứ dùng nhiều nhất một lần.

## Một nửa, rồi lại một nửa

Oliver thích chia đôi, vì chia đôi thì khỏi cần thước. Nửa ổ bánh là $600$ gam, nhiều quá. Một phần tư là $300$ gam, được. Nửa của miếng ấy là một phần tám, $150$ gam, cũng được. Rồi đến một phần mười sáu, $75$ gam. Trên đĩa đã có $525$ gam, còn thiếu $35$ gam.

Cậu cầm lá cờ $\frac1{32}$ lên rồi lại cất đi, vì miếng ấy nặng $37{,}5$ gam, và cậu ngẩn ra. "Ba mươi lăm," cậu nói. "Mà lúc đầu là năm trăm sáu mươi." Cậu làm phép chia. Lúc đầu nhiều gấp đúng mười sáu lần.

![Hình 2. Chia đôi ba lần thì lấp được gần hết, còn thiếu 35 gam. Phóng to phần còn thiếu lên mười sáu lần, ta gặp lại đúng bài toán ban đầu.](figs/02-vi.svg)

Vậy là sau ba nhát dao, cậu lại đứng trước bài toán ban đầu, chỉ nhỏ đi mười sáu lần. Ba nhát sau sẽ lại để lại đúng bài toán ấy, nhỏ thêm mười sáu lần nữa, và cứ thế mãi. Phần thiếu cứ ít dần mà không bao giờ hết.

Vậy thấy "mỗi lần một ít hơn" thì chưa đủ để nói rằng việc sẽ kết thúc. Ở đây cũng mỗi lần một ít hơn, mà cắt mãi không xong.

## Miếng to nhất còn vừa

Bên bàn thợ, bác Nolbren có thói quen của mình. Khi phải lấp một khe hở bằng những mẩu ván, bác lấy mẩu dài nhất đặt vừa vào khe, rồi nhìn xem khe còn hở bao nhiêu. Bác không tính xa hơn thế. Cách làm như vậy gọi là **thuật toán tham lam**.

Họ đem cách ấy áp dụng cho bánh mì. Một phần hai là $600$ gam, quá nhiều. Một phần ba là $400$ gam, được, và còn thiếu $160$ gam. Một phần tư thì quá to, một phần năm, một phần sáu, một phần bảy cũng vậy, vì một phần bảy ổ bánh nặng hơn $171$ gam. Một phần tám là $150$ gam, được. Giờ còn thiếu $10$ gam, mà $10$ đúng bằng $1200$ chia cho $120$. Trong hộp có lá cờ ấy.

![Hình 3. Suất bánh ghép từ ba miếng mang cờ 1/3, 1/8 và 1/120. Ba miếng vừa khít.](figs/03-vi.svg)

| Cờ | Nặng | Còn thiếu, tính bằng gam | Còn thiếu mấy phần ổ bánh |
|---|---:|---:|---:|
| trước nhát cắt đầu | | $560$ | $\frac{7}{15}$ |
| $\frac13$ | $400$ | $160$ | $\frac{2}{15}$ |
| $\frac18$ | $150$ | $10$ | $\frac{1}{120}$ |
| $\frac1{120}$ | $10$ | $0$ | $0$ |

Miếng cuối chỉ to hơn mẩu vụn một chút, và lá cờ của nó còn to hơn bánh.

::: {.verse}
**Ngày phát lương**

| Một phần ba đã xẻ ra,
| Tám phần lấy một, còn là bao nhiêu?
| Mẩu này bé xíu bé xiu,
| Lá cờ cắm đứng, gió chiều lung lay.
| Cả nhà xúm lại quanh đây,
| Nín hơi mà ngó, sợ bay mất phần.
:::

"Hay là mình gặp may?" Alice hỏi. Thứ bảy sau sẽ là một suất bánh khác. Chia đôi thì không bao giờ xong, còn cách này thì xong. Hai cách khác nhau ở chỗ nào?

## Cái gì giảm, và vì sao

Hãy nhìn lại cột cuối của bảng, và chỉ nhìn số ở trên vạch phân số, tức là **tử số**: $7$, rồi $2$, rồi $1$, rồi $0$. Số nào cũng là số nguyên, và số sau nhỏ hơn số trước. Cân nặng thì có thể giảm mãi. Một số nguyên không âm thì không thể. Bắt đầu từ $7$, nó chỉ giảm được nhiều nhất bảy lần.

Khi chia đôi, sau ba nhát cắt còn thiếu $35$ gam trong $1200$ gam. Đó là $\frac{35}{1200}=\frac{7}{240}$ ổ bánh, nghĩa là tử số lại trở về $7$. Khác nhau là ở đó. Nhưng thuật toán tham lam lần nào cũng làm tử số giảm, hay chỉ trong trường hợp này?

Với nhát cắt đầu, Alice đặt ba suất $\frac{7}{15}$ nối đuôi nhau. Cô bé lấy ba suất vì lá cờ là $\frac13$. Hai suất ngắn hơn cả ổ bánh, vì cờ $\frac12$ quá to. Ba suất thì ít nhất cũng dài bằng cả ổ, vì cờ $\frac13$ đặt vừa.

![Hình 4. Hai suất ngắn hơn ổ bánh, còn ở đây ba suất thì dài hơn. Đoạn thò ra ngắn hơn một suất: 6/15, chứ không phải 7/15.](figs/04-vi.svg)

Ba suất là $\frac{21}{15}$, cả ổ bánh là $\frac{15}{15}$, vậy thò ra $\frac{6}{15}$. Đoạn thò ra ngắn hơn một suất, vì đặt xong hai suất ta vẫn còn ở trong ổ bánh. Cho nên $6$ nhỏ hơn $7$, và toàn bộ lý do chỉ có thế.

Đoạn thò ra thì liên quan gì đến phần còn thiếu? Từ mỗi suất trong ba suất, hãy cắt đi một phần ba ổ bánh. Ba miếng cắt đi gộp lại đúng một ổ, nên ba mẩu còn lại gộp lại chính là đoạn thò ra. Một mẩu là một phần ba của $\frac{6}{15}$:

$$\frac{7}{15}-\frac13=\frac{3\cdot7-15}{3\cdot15}=\frac{6}{45}=\frac{2}{15}.$$

Tử số từ $7$ thành $6$, và khi rút gọn phân số thì còn xuống tới $2$. Rút gọn không bao giờ làm tử số lớn lên.

Ba số $7$, $15$ và $3$ không có vai trò gì riêng ở đây. Nếu $\frac1n$ là lá cờ lớn nhất còn vừa, thì $n-1$ suất ngắn hơn ổ bánh, còn $n$ suất thì chạm tới đầu kia hoặc thò ra. Đoạn thò ra ngắn hơn một suất. Vậy với bất kỳ suất bánh nào nhỏ hơn cả ổ, mỗi nhát cắt tham lam đều làm tử số giảm. Và bao giờ cũng có một lá cờ vừa. Chẳng hạn còn thiếu $\frac{2}{15}$ thì ít nhất cờ $\frac1{15}$ cũng vừa. Việc cắt chỉ dừng khi không còn thiếu gì.

Đây là một suất bánh khác, $\frac{4}{13}$. Các tử số là $4$, $3$, $1$, $0$.

| Cờ lớn nhất còn vừa | Còn thiếu | Tử số |
|---|---:|---:|
| trước nhát cắt đầu | $\frac{4}{13}$ | $4$ |
| $\frac14$ | $\frac{3}{52}$ | $3$ |
| $\frac1{18}$ | $\frac{1}{468}$ | $1$ |
| $\frac1{468}$ | $0$ | $0$ |

![Hình 5. Tử số của hai suất bánh. Số nào cũng nguyên, bước nào cũng đi xuống, nên phải có lúc hết bước.](figs/05-vi.svg)

## Có khi nào cần hai lá cờ giống nhau?

Mải cắt bánh, chẳng ai nhớ đến luật mỗi loại cờ một lá. Luật ấy vẫn được giữ. Có phải do may không?

Nếu $\frac13$ là lá cờ lớn nhất còn vừa thì suất bánh nhỏ hơn $\frac12$. Vậy phần còn thiếu nhỏ hơn khoảng cách từ $\frac13$ đến $\frac12$, mà khoảng cách ấy là $\frac12-\frac13=\frac16$. Chỗ trống chưa đầy $\frac16$ thì không thể nhận thêm một miếng $\frac13$ nữa.

![Hình 6. Các lá cờ cắm dọc mép ổ bánh. Khoảng cách từ một lá cờ đến lá lớn hơn liền kề không bao giờ dài hơn miếng bánh của chính lá cờ ấy.](figs/06-vi.svg)

Cũng như thế, sau cờ $\frac14$ thì còn thiếu chưa đầy $\frac13-\frac14=\frac1{12}$, sau cờ $\frac15$ thì còn thiếu chưa đầy $\frac14-\frac15=\frac1{20}$. Nói chung, phần còn thiếu nhỏ hơn

$$\frac1{n-1}-\frac1n=\frac1{n(n-1)},$$

và số này không bao giờ lớn hơn $\frac1n$. Vậy lá cờ sau luôn nhỏ hơn lá cờ trước, và bác thợ bánh không phải dùng lá nào hai lần.

## Xong rồi, nhưng có tốt không?

Bác thợ bánh nhìn mẩu vụn cắm cờ $\frac1{120}$ mà không vui. Bác có một cách khác: $\frac13+\frac1{10}+\frac1{30}$. Đó là $400$, $120$ và $40$ gam, cũng ba miếng, cũng đúng $560$ gam, và miếng nào cũng ăn được. Thuật toán tham lam không thấy cách này, vì nó không bao giờ nhìn xa.

Với những suất bánh khác thì còn tệ hơn. Với $\frac{5}{121}$, thuật toán tham lam cần năm miếng, và một chương trình đã tính ra cả năm. Lá cờ cuối có số $1$ ở trên và một số có $25$ chữ số ở dưới. Miếng bánh ấy nhẹ hơn hai phân tử đường. Trong khi đó, ba miếng cũng đủ:

$$\frac{5}{121}=\frac1{33}+\frac1{121}+\frac1{363}.$$

Với đồng xu thì nhìn là thấy ngay. Trong một trò chơi ở Phố Thách Đố có những đồng xu gỗ mang giá trị $1$, $3$ và $4$, và người chơi phải trả $6$ bằng càng ít đồng càng tốt. Thuật toán tham lam lấy đồng $4$, rồi đành lấy thêm $1$ và $1$. Thế là ba đồng, trong khi $3+3$ chỉ cần hai. Còn nếu hết sạch đồng $1$, nó lấy đồng $4$ rồi mắc kẹt: còn phải trả $2$ mà không đồng nào vừa.

![Hình 7. Số tiền phải trả là 6. Cách tham lam lấy đồng 4 trước và cần ba đồng. Thật ra hai đồng là đủ. Không có đồng 1 thì cách tham lam mắc kẹt.](figs/07-vi.svg)

Vậy trước một thuật toán tham lam có ba câu phải hỏi, và mỗi câu cần câu trả lời riêng. Có lúc nào nó mắc kẹt không? Nó có kết thúc không? Kết quả có phải tốt nhất không? Với ổ bánh, ba câu trả lời là không, có, không: nó không bao giờ mắc kẹt, nó có kết thúc, và vẫn có thể có cách khác tốt hơn. Với các đồng $1$, $3$ và $4$, ba câu trả lời cũng như vậy. Với các đồng $1$, $2$, $5$ và $10$ thì cách tham lam lúc nào cũng dùng ít đồng nhất. Điều này cần một chứng minh riêng, và ở đây ta tạm tin.

Bác Nolbren mang bánh về nhà, cả thảy ba miếng. Mẩu vụn nằm trong bao diêm, bên dưới lá cờ của mình.

## Con đường đã đi

![Hình 8. Từ cách chia đôi đến một quy tắc chắc chắn kết thúc.](figs/08-vi.svg)

::: {.verse}
**Bảy, hai, một**

| Chia đôi, rồi lại chia đôi,
| Chiều sang, tối xuống, người ngồi cắt thêm.
| Ít dần, ít nữa, suốt đêm,
| Mà không hết hẳn, đã mềm tay rồi.
| Hãy nhìn tử số, bạn ơi:
| Bảy rồi hai, một, xuống nơi tận cùng.
| Số nguyên xuống bậc ung dung,
| Đến không là hết, dao dừng từ đây.
:::

Người thợ tham lam không bao giờ chịu mất thứ gì. Trên kệ của bác Nolbren có bốn chiếc hộp đựng xu, và ai chơi theo kiểu tham lam thì cuối cùng chỉ được $15$ đồng. Có khi nào chịu mất một đồng mà về sau lại được nhiều hơn không?

## Bí mật toán học

> **Thuật toán tham lam.** Cho $0<\frac pq<1$ với $p$ và $q$ là số nguyên dương. Lấy $\frac1n$ lớn nhất thỏa mãn $\frac1n\le\frac pq$, trừ đi, rồi làm tiếp với phần còn lại, tức là phần còn thiếu, cho đến khi hết.
>
> **Chắc chắn kết thúc.** Vì $\frac1{n-1}$ quá lớn nên $(n-1)p<q$, do đó $np-q<p$. Phần còn lại là $\frac pq-\frac1n=\frac{np-q}{nq}$. Tử số của nó là số nguyên không âm và nhỏ hơn $p$. Vậy có nhiều nhất $p$ bước.
>
> **Các lá cờ đều khác nhau.** Phần còn lại nhỏ hơn $\frac1{n-1}-\frac1n=\frac1{n(n-1)}\le\frac1n$. Vậy lá cờ sau luôn nhỏ hơn lá cờ trước.
>
> **Không hứa hẹn gì thêm.** Một thuật toán tham lam có kết thúc thì vẫn chưa chắc cho ít miếng nhất. Với các đồng $1,3,4$, nó trả $6$ bằng $4+1+1$, mà $3+3$ thì ngắn hơn.

Cách đọc các ký hiệu: $\frac pq$ là $p$ phần của một ổ bánh chia thành $q$ phần bằng nhau. Ở đây $p$ là tử số, số nằm trên vạch. Dấu $\le$ nghĩa là "nhỏ hơn hoặc bằng". Vì $\frac pq<1$ nên lá cờ đầu có $n\ge2$, và $n-1$ ít nhất là $1$. Phân số có tử số $1$ gọi là phân số đơn vị. Tổng các phân số đơn vị khác nhau còn gọi là phân số Ai Cập.

Trong truyện 3.2, hai quá trình này đã đứng cạnh nhau: chiếc bánh ngọt mỗi lần lấy đi một nửa thì lấy mãi không hết, còn số nguyên mỗi bước một giảm thì chẳng mấy chốc chạm sàn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mỗi lần một ít hơn vẫn chưa đủ | Bài toán cũ, nhỏ đi mười sáu lần | Không vội tin một quá trình sẽ dừng chỉ vì phần còn lại ít dần |
| Thuật toán tham lam | Mẩu ván dài nhất đặt vừa khe | Dựng một thứ mà không phải tính xa |
| Tử số giảm | Ba suất bánh thò ra khỏi một ổ | Chứng minh việc cắt bánh kết thúc |
| Lá cờ sau nhỏ hơn | Khoảng cách giữa các lá cờ | Chứng minh không lá cờ nào dùng hai lần |
| Kết thúc chưa phải là tốt nhất | Hai đồng $3$ để trả $6$ | Hỏi riêng xem kết quả có tốt nhất không |

## Thử nghĩ xem

1. Thuật toán tham lam làm gì với suất bánh $\frac37$? Hãy ghi cả các tử số.
2. Suất của một người là $\frac{4}{q}$, với $q$ là một số lớn hơn $4$. Dùng thuật toán tham lam, người ấy nhận nhiều nhất bao nhiêu miếng?
3. Suất $\frac{7}{15}$ của bác Nolbren có ghép được từ chỉ hai miếng không?

::: {.answers}
**Lời giải.** 1. $\frac37=\frac13+\frac1{11}+\frac1{231}$. Sau $\frac13$ còn thiếu $\frac2{21}$, sau $\frac1{11}$ còn thiếu $\frac1{231}$. Các tử số là $3,2,1,0$. 2. Bốn, vì mỗi nhát cắt đều làm tử số giảm. Có khi đủ cả bốn: $\frac4{17}=\frac15+\frac1{29}+\frac1{1233}+\frac1{3039345}$, các tử số là $4,3,2,1,0$. 3. Không. Trong hai miếng, miếng to hơn phải ít nhất bằng nửa suất bánh. Hai miếng $\frac15$ gộp lại mới là $\frac25=\frac6{15}$, chưa tới $\frac7{15}$, nên miếng to hơn là $\frac13$ hoặc $\frac14$. Khi ấy còn thiếu $\frac2{15}$ hoặc $\frac{13}{60}$, và cả hai đều không có trên lá cờ nào.
:::

## Ghi chú lịch sử

**Những lá cờ trên giấy cói.** Người chép sách Ai Cập cổ đại hầu như chỉ viết các phần của một đơn vị dưới dạng tổng các phân số đơn vị khác nhau. Trên cuộn giấy cói Rhind, do người chép sách Ahmes chép lại khoảng năm 1650 trước Công nguyên, có một bảng dài chỉ cách viết số gấp đôi của một phân số đơn vị. Chẳng hạn gấp đôi của một phần năm được viết là $\frac13+\frac1{15}$. Bảng đi qua các số lẻ cho đến $101$. Gấp đôi của một phần mười bảy ở đó là $\frac1{12}+\frac1{51}+\frac1{68}$, còn thuật toán tham lam thì cho $\frac19+\frac1{153}$. Người xưa chọn các tổng ấy theo cách nào, đến nay các nhà nghiên cứu vẫn còn tranh luận.

*Nguồn: MacTutor History of Mathematics Archive, University of St Andrews, [Egyptian papyri](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_papyri/).*

**Một quy tắc tìm ra hai lần.** Leonardo thành Pisa, còn gọi là Fibonacci, mô tả thuật toán tham lam cho phân số đơn vị trong một cuốn sách năm 1202. Gần bảy trăm năm sau, nhà toán học Anh James Joseph Sylvester tìm lại được quy tắc ấy và viết về nó năm 1880. Nhờ tử số giảm ở mỗi bước, quy tắc này dùng được cho mọi phân số nằm giữa $0$ và $1$. Còn tổng có ít miếng nhất là chuyện khác. Muốn tìm nó, ta phải dò qua một số hữu hạn trường hợp.

*Nguồn: E. W. Weisstein, MathWorld, [Egyptian Fraction](https://mathworld.wolfram.com/EgyptianFraction.html).*
