---
title: Một câu hỏi có vô số câu trả lời
form: 2
---

Bà bán bánh chưa bao giờ ghi giá lên bất cứ thứ gì, vì theo bà, ai còn phải hỏi giá tức là chưa đủ đói. Quầy của bà nằm ở góc chợ, một bên là hàng ô, một bên là con ngỗng. Muốn ăn bánh nào thì cứ chỉ. Bà gói lại, đọc tổng số tiền, rồi ghi tổng ấy vào hóa đơn.

Sáng hôm ấy Oliver đã chỉ hai lần. Trong túi cậu có hai tờ hóa đơn và một ít vụn bánh.

| Hóa đơn | Trong hộp có | Tổng tiền |
|---|---|---:|
| Thứ nhất | 1 bánh táo, 1 bánh lê | 10 đồng |
| Thứ hai | 2 bánh táo, 2 bánh lê | 20 đồng |

Cậu muốn biết một chiếc bánh táo giá bao nhiêu, một chiếc bánh lê giá bao nhiêu, mà không phải hỏi. Cậu tin chắc mình tìm ra được, vì tuần ấy cậu vừa khử xong một bao gừng. Có hai ẩn, và có hai hóa đơn. Hai hóa đơn này cho biết gì về giá bánh?

![Hình 1. Hai hóa đơn. T là bánh táo, L là bánh lê.](figs/01-vi.svg)

## Không bằng không

Gọi $x$ là giá một chiếc bánh táo, $y$ là giá một chiếc bánh lê. Oliver lấy hóa đơn thứ hai trừ hai lần hóa đơn thứ nhất. Bánh táo biến mất, đúng như ý cậu. Bánh lê cũng biến mất, cái này thì không đúng ý. Tiền cũng biến mất nốt.

$$\left[\begin{array}{cc|c}1&1&10\\2&2&20\end{array}\right]\;\longrightarrow\;\left[\begin{array}{cc|c}1&1&10\\0&0&0\end{array}\right]$$

Hàng thứ hai bây giờ là $0=0$. Oliver đi tìm chỗ tính sai, tìm trên giấy rồi tìm cả dưới gầm bàn. Nhưng cậu không sai ở đâu cả. Câu $0=0$ là một câu đúng. Nó chỉ không cho biết gì về bánh. Hộp thứ hai chẳng qua là hộp thứ nhất gói hai lần, nên hóa đơn của nó cũng chỉ là hóa đơn thứ nhất nói to hơn một chút.

Oliver không chịu thua. Hai hóa đơn chưa đủ thì cậu sẽ gom thêm. Cậu mua một hộp nữa, một bánh táo và một bánh lê, ăn cả hai rồi ghi: $10$ đồng. Cậu làm thế bốn lần. Sau tám chiếc bánh, cậu có thêm bốn hóa đơn giống hệt nhau, và phải ngồi xuống nghỉ.

![Hình 2. Mỗi hóa đơn mới của cùng cặp bánh ấy đều thành một hàng số 0. Hạng vẫn là 1.](figs/02-vi.svg)

Có thêm một trăm hóa đơn như thế cũng vậy thôi. Đếm số hóa đơn thì không ích gì. Phải xem hạng, tức là số hóa đơn nói được điều mới. Ở đây hạng bằng $1$.

::: {.verse}
**Công trình nghiên cứu của Oliver**

| Bánh táo và bánh lê,
| Cả hai mười đồng chẵn.
| Ăn xong lại mua thêm,
| Vẫn mười đồng, chắc chắn.
|
| Lại mua, rồi lại ghi,
| Sổ dày, bụng tròn quay.
| Chưa nhà khoa học nào
| No như cậu hôm nay.
|
| Tám chiếc bánh hết veo,
| Giá từng chiếc chưa tỏ.
| Một điều nghe bốn lần
| Vẫn là một điều đó.
:::

## Viết ra mọi đáp số cùng một lúc

Vậy là chỉ còn một phương trình, $x+y=10$. Nếu bánh lê giá $3$ đồng thì bánh táo giá $7$ đồng. Nếu bánh lê giá $5$ đồng thì bánh táo cũng $5$ đồng. Giá bánh lê ta chọn thế nào cũng được, chọn xong thì giá bánh táo không đổi được nữa. Ẩn mà ta được tùy ý chọn gọi là **ẩn tự do**.

Để nhớ rằng đó là số do ta chọn, ta đặt cho nó một chữ mới là $t$. Chữ $t$ có thể là bất kỳ số nào, và được gọi là **tham số**. Khi ấy đáp số nào cũng có dạng

$$y=t,\qquad x=10-t.$$

| Ta chọn $t$ (bánh lê) | Bánh táo $10-t$ | Hộp thứ nhất | Hộp thứ hai |
|---:|---:|---:|---:|
| 0 | 10 | 10 | 20 |
| 3 | 7 | 10 | 20 |
| 5 | 5 | 10 | 20 |
| 10 | 0 | 10 | 20 |

Có vô số đáp số, nhưng không phải số nào cũng được. Tất cả nằm trên một đường thẳng. Bánh lê đắt thêm một đồng thì bánh táo phải rẻ đi một đồng. Một công thức ngắn gọi tên được tất cả, và công thức ấy là **nghiệm tổng quát**. Với một hệ như hệ này, nghiệm tổng quát mới là câu trả lời đầy đủ. Ai chỉ viết "năm và năm" là mới nhặt một điểm trên đường thẳng mà bỏ quên phần còn lại.

![Hình 3. Mỗi điểm trên đường thẳng là một bảng giá khớp cả hai hóa đơn.](figs/03-vi.svg)

## Không có đáp số, hoặc có đúng một

Đứng sau Oliver là một bà khách cũng cầm hai tờ hóa đơn. Tờ đầu giống tờ của cậu. Tờ sau ghi hai bánh táo và hai bánh lê giá $21$ đồng. Bà cũng muốn biết giá từng loại. Alice làm phép trừ giúp bà, và hàng cuối thành $0=1$.

Hàng này khác hẳn $0=0$. Không có giá bánh nào trên đời làm cho không bằng một. Vậy chẳng bảng giá nào khớp cả hai hóa đơn, và hệ **vô nghiệm**. Đó cũng là một câu trả lời, lại là câu trả lời có ích: bà bán bánh đã cộng nhầm, hoặc đã đổi giá giữa hai lần gói bánh. Ta biết được chuyện ấy dù chưa biết giá chiếc bánh nào.

Người khách thứ ba thì mua hộp thứ hai khác hẳn, gồm hai bánh táo và chỉ một bánh lê, giá $16$ đồng. Lần này hàng cuối là $-y=-4$. Ẩn nào cũng có phần tử trụ, chẳng còn gì để chọn, và đáp số duy nhất là bánh táo $6$ đồng, bánh lê $4$ đồng.

| Hộp thứ hai | Hàng cuối sau khi khử | Số nghiệm |
|---|---|---|
| 2 táo, 1 lê, 16 đồng | $-y=-4$ | đúng một |
| 2 táo, 2 lê, 20 đồng | $0=0$ | vô số |
| 2 táo, 2 lê, 21 đồng | $0=1$ | không có |

## Vì sao không bao giờ có đúng hai

Không có, có một, có vô số. Oliver thấy danh sách này còn thiếu. Cậu muốn tìm ra một hệ có đúng hai nghiệm, và mong người ta sẽ lấy tên cậu đặt cho nó.

Cậu lấy lại hai hóa đơn của mình. Alice viết một bảng giá khớp với chúng, bánh táo $7$ đồng, bánh lê $3$ đồng. Cậu viết một bảng khác, $2$ đồng và $8$ đồng. Hai nghiệm rồi nhé! Giờ chỉ cần chắc rằng không có nghiệm thứ ba.

Giáo sư đặt hai bảng giá cạnh nhau rồi lấy mức giá chính giữa: bánh táo $4{,}5$ đồng, bánh lê $5{,}5$ đồng. Bảng này cũng khớp. Nó phải khớp thôi. Theo bảng của Alice thì hộp nào cũng ra đúng số tiền, theo bảng của Oliver cũng ra đúng số tiền ấy. Nếu giá của mỗi loại bánh đều lấy một nửa từ bảng này, một nửa từ bảng kia, thì giá cả hộp cũng gồm một nửa bên này và một nửa bên kia. Mà cả hai bên đều là $10$, và một nửa của mười cộng một nửa của mười vẫn là mười.

![Hình 4. Hai bảng giá đều khớp, và bảng giá ở chính giữa. Nó cũng khớp.](figs/04-vi.svg)

Pha một phần ba với hai phần ba cũng vậy, và pha theo tỉ lệ nào cũng vậy. Thế nên một hệ tuyến tính đã có hai nghiệm thì có luôn cả đường thẳng đi qua hai nghiệm ấy. Hệ mang tên Oliver không tồn tại. Điều này chỉ đúng với phương trình tuyến tính. Phương trình $x^2=9$ có đúng hai nghiệm là $3$ và $-3$.

## Ẩn nào được tự do?

Bà bán bánh đứng nhìn bọn trẻ đã lâu. Bà thương tình gói cho một hộp có thêm loại thứ ba là bánh mận. Một bánh táo, một bánh lê và một bánh mận giá $15$ đồng. Bà gói thêm hộp nữa, một bánh táo, một bánh lê, hai bánh mận, giá $20$ đồng. Gọi $z$ là giá một chiếc bánh mận.

Oliver biết trước kết cục rồi. Ba ẩn mà chỉ có hai phương trình, thế thì ẩn cuối cùng phải tự do, và cậu viết luôn $z=t$ khi chưa tính gì. Rồi cậu trừ, và hàng hai cho ra $z=5$. Bánh mận chẳng tự do chút nào.

![Hình 5. Phần tử trụ nằm ở cột 1 và cột 3. Cột 2 không có trụ, nên giá bánh lê là ẩn tự do.](figs/05-vi.svg)

Cầu thang ở đây có một bậc dài. Dưới cột thứ hai không có phần tử trụ. Quy tắc như sau. Ẩn nào có phần tử trụ trong cột của mình thì được một hàng định giá, ngay khi ta chọn xong các ẩn tự do. Ẩn nào không có phần tử trụ thì tự do, vì chẳng có hàng nào định giá nó. Vậy ở đây $y=t$ tự do, $z=5$, còn $x=15-t-5=10-t$. Viết gọn thành một dòng:

$$\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}10\\0\\5\end{pmatrix}+t\begin{pmatrix}-1\\1\\0\end{pmatrix}.$$

Cột số đầu là một đáp số, ứng với $t=0$. Cột số sau cho biết cách trượt từ đáp số ấy sang mọi đáp số khác: bánh táo bớt một đồng, bánh lê thêm một đồng, bánh mận giữ nguyên.

Ẩn nào cũng vậy, hoặc có phần tử trụ, hoặc được tự do. Vậy với $n$ ẩn và hạng $r$ thì có $n-r$ ẩn tự do, miễn là hệ có nghiệm. Ở đây là $3-2=1$. Từ đó suy ra một điều có ích. Nếu số phương trình ít hơn số ẩn thì không thể ẩn nào cũng có phần tử trụ, nên hệ không bao giờ có đúng một nghiệm.

## Những gì cuộc đời cắt bớt

Công thức cũng nhận cả $t=12$. Khi ấy bánh lê giá $12$ đồng, bánh táo giá âm $2$ đồng, và bà bán bánh sẽ phải trả tiền cho người lấy bánh táo. Bà bảo chuyện đó thì miễn bàn. Giá không được âm, nên $t$ nằm giữa $0$ và $10$. Đường thẳng vô tận còn lại một đoạn có hai đầu. Nếu lại không có nửa đồng, thì chỉ còn mười một bảng giá.

![Hình 6. Giá không được âm và phải là số nguyên. Còn lại mười một điểm.](figs/06-vi.svg)

Các phương trình không hề ghi những điều kiện này. Ta thêm chúng vào lúc cuối, vì ta biết các chữ cái có nghĩa là gì. Sự tự do ấy cũng có khi rất được việc. Kỹ sư nào thấy trong bản thiết kế có một ẩn tự do thì được chọn nó theo ý mình, chẳng hạn chọn sao cho rẻ hơn hoặc nhẹ hơn.

## Con đường đã đi

![Hình 7. Bậc thang cho ta biết điều gì. Trước hết tìm mâu thuẫn, sau đó đếm phần tử trụ.](figs/07-vi.svg)

::: {.verse}
**Nhìn xuống hàng cuối**

| Không mà bằng một thì thôi,
| Bao nhiêu bảng giá rụng rơi cả rồi.
| Không bằng không, chớ bồi hồi,
| Đếm xem trụ đứng ở nơi cột nào.
| Cột không có trụ thì sao?
| Ẩn kia tùy ý, số nào cũng ghi.
| Ghi xong, cứ thế mà đi,
| Theo hàng tính nốt, khó gì nữa đâu.
:::

Cứ gom hóa đơn của cặp bánh ấy thì Oliver có thể gom đến mùa đông. Cái cậu cần là một hóa đơn *không* suy ra được từ tờ đầu. Chỉ một chiếc bánh táo là đủ. Alice bèn đến quầy hỏi bánh táo giá bao nhiêu. Sáu đồng, bà bán bánh đáp. Bà ngạc nhiên vì từ trước đến giờ chưa ai hỏi bà câu ấy.

Vậy bánh lê giá $4$ đồng, và hóa đơn nào của Oliver cũng đúng. Nhưng Alice cứ nghĩ mãi về cột số thứ hai trong công thức, bớt một đồng và thêm một đồng. Khi trượt như thế, giá bánh thay đổi mà chẳng hộp nào đắt lên hay rẻ đi. Hướng trượt ấy từ đâu ra, và có tìm được nó mà không cần đến hóa đơn không?

## Bí mật toán học

> Đưa $[A\mid\mathbf b]$ về dạng bậc thang. Gọi $n$ là số ẩn, $r$ là hạng của $A$.
>
> **Vô nghiệm:** có một hàng $0=c$ với $c\ne0$.
>
> **Đúng một nghiệm:** không có hàng nào như thế, và $r=n$.
>
> **Vô số nghiệm:** không có hàng nào như thế, và $r<n$. Có $n-r$ ẩn mà cột không chứa phần tử trụ, đó là các **ẩn tự do**. Các ẩn còn lại được tính theo chúng, và ta được **nghiệm tổng quát**.
>
> **Không bao giờ có đúng hai nghiệm:** nếu $A\mathbf p=\mathbf b$ và $A\mathbf q=\mathbf b$ thì với mọi số $t$
>
> $$A\big((1-t)\mathbf p+t\mathbf q\big)=(1-t)\mathbf b+t\mathbf b=\mathbf b.$$

Dấu $<$ đọc là "nhỏ hơn". Ở đây $\mathbf p$ và $\mathbf q$ là hai bảng giá. Với $t=0$ ta được $\mathbf p$, với $t=1$ ta được $\mathbf q$, còn với $t=\tfrac12$ ta được bảng giá ở chính giữa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàng $0=0$ | Một hộp bánh gói hai lần | Nhận ra một điều chỉ được nhắc lại |
| Hàng $0=1$ | Cùng một hộp mà giá 20 đồng và 21 đồng | Tìm ra mâu thuẫn trước khi tính tiếp |
| Ẩn tự do | Cột không có phần tử trụ | Biết mình được chọn cái gì |
| Nghiệm tổng quát | Một bảng giá, rồi trượt dọc đường thẳng | Gọi tên vô số đáp số bằng một dòng |
| Không, một, hoặc vô số | Pha hai bảng giá đúng, được bảng giá đúng | Biết trước những khả năng có thể xảy ra |
| Điều kiện ngoài đời | Mười một điểm nguyên trên một đoạn thẳng | Bỏ đi các đáp số vô lý |

## Thử nghĩ xem

1. Tìm nghiệm tổng quát của hệ $x+2y=8$, $3x+6y=24$. Nghiệm nào có $y=3$?
2. Một hệ bốn ẩn có dạng bậc thang gồm $x_1+2x_2+x_4=4$ và $x_3+3x_4=5$. Ẩn nào tự do, và các ẩn còn lại bằng bao nhiêu?
3. Một bạn nói hệ tuyến tính của bạn ấy có đúng bảy nghiệm. Bạn sẽ trả lời thế nào?

::: {.answers}
**Lời giải.** 1. Hàng hai thành $0=0$. Đặt $y=t$ thì $x=8-2t$. Với $y=3$ ta được $x=2$. 2. Phần tử trụ nằm ở cột 1 và cột 3, nên $x_2=s$ và $x_4=t$ tự do. Khi đó $x_3=5-3t$ và $x_1=4-2s-t$. 3. Bạn ấy nên xem lại. Chỉ cần hai nghiệm là đã có cả đường thẳng đi qua chúng, nên không thể có vỏn vẹn bảy nghiệm. Có lẽ bạn ấy chỉ đếm những nghiệm là số nguyên.
:::

## Ghi chú lịch sử

**Trăm đồng mua trăm con gà.** Vào thế kỷ thứ năm, ở Trung Hoa, Trương Khưu Kiện ra bài toán này. Gà trống năm đồng một con, gà mái ba đồng một con, gà con một đồng ba con. Có đúng trăm đồng, mua đúng trăm con, hỏi mỗi loại mấy con? Bài có ba ẩn mà chỉ có hai phương trình, nên một ẩn được tự do. Nhưng gà thì phải nguyên con, và chỉ có ba đáp số đủ cả ba loại: 4 trống, 18 mái, 78 gà con; hoặc 8, 11 và 81; hoặc 12, 4 và 84. Cuốn sách ghi đủ ba đáp số. Ta không biết ông có phương pháp nào không.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Zhang Qiujian", MacTutor.*

**Hai phương trình mà là một.** Đã có thời người ta tin rằng $n$ ẩn thì chỉ cần $n$ phương trình là đủ. Trong một bài in năm 1748, Leonhard Euler đưa ra ví dụ ngắn cho thấy không phải vậy: $3x-2y=5$ và $4y=6x-10$. Phương trình sau chỉ là phương trình trước nhân đôi rồi xếp lại. Ông cần đến ví dụ ấy để gỡ một câu đố về các đường cong, gọi là nghịch lý Cramer. Còn Oliver thì cần đến tám chiếc bánh.

*Nguồn: E. Sandifer, "Cramer's Paradox", How Euler Did It, Mathematical Association of America, tháng 8 năm 2004.*
