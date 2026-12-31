---
title: Thủ phạm nhỏ nhất
form: 2
quote: "Thủ phạm thường là người đang đứng ở đó. Nếu chẳng có ai đứng ở đó thì vụ án khó hơn."
by: "Cẩm nang dành cho cảnh sát làng, trang 1"
---

Oliver dựng cổ áo lên và lấy chiếc kính lúp trong ngăn kéo bếp ra, vì bây giờ đã có một vụ án. Lá thư không ghi người gửi, mà lời buộc tội thì nặng: *Có một ngọn đèn của ông không bao giờ cháy.* Cậu muốn bắt đầu từ chân vách đá và hỏi cung từng ngọn đèn một.

Ông giữ đèn đã làm đúng việc ấy suốt ba mươi năm. Ông biết người ta đi được bao xa.

Alice vẫn ngồi bên bàn. "Giả sử lá thư nói đúng đi," cô bé nói. Vậy thì có những ngọn đèn không bao giờ cháy, có thể là một ngọn, có thể là một nghìn ngọn, có thể là tất cả kể từ một bậc nào đó trở lên. Trong số ấy có một ngọn đứng thấp hơn các ngọn kia. Ta biết gì về ngọn thấp nhất này?

*Bạn hãy dừng một lát và tự mình làm thám tử.* Có ba điều tìm ra được mà không cần rời khỏi ghế.

Ngọn ấy không phải đèn số $0$, vì đèn này do chính tay Oliver thắp. Vậy bên dưới còn một bậc. Ngọn đèn ở bậc dưới không phải thủ phạm, vì thủ phạm của ta là ngọn *thấp nhất*. Vậy ngọn dưới có ngày sẽ cháy, và ba phút sau cánh tay đồng của ngọn dưới thắp ngọn kế. Mà ngọn kế chính là thủ phạm, ngọn đèn không bao giờ cháy.

![Hình 1. Thủ phạm thấp nhất, nếu có. Ngọn đèn ngay bên dưới có ngày sẽ cháy, và cánh tay của ngọn ấy vẫn tốt.](figs/01-vi.svg)

Vậy thủ phạm không bao giờ cháy, mà thủ phạm lại được thắp. Hai điều ấy không thể cùng đúng, nên không có thủ phạm thấp nhất. Mà không có thủ phạm thấp nhất thì cũng không có thủ phạm nào. Lá thư nói sai, và không ai phải đứng dậy khỏi bàn.

::: {.verse}
**Kẻ thấp nhất**

| Giả như có kẻ tối hoài,
| Kẻ nào thấp nhất, ra ngoài khai ngay!
| Đèn kề dưới cháy có ngày,
| Cánh tay vươn tới, lửa bay sang liền.
| Kẻ không cháy hóa cháy lên:
| Làm gì có kẻ ấy trên đời này!
:::

## Có phải lúc nào cũng có ngọn thấp nhất?

Oliver không chịu cất kính. Cậu nghi ngờ hai chữ "thấp nhất". Đèn thì nhiều vô hạn, làm sao Alice biết là có một ngọn thấp nhất?

Đó là một câu hỏi hay. Alice đã dùng ở đây một tính chất của các số tự nhiên, và tính chất ấy có tên, **nguyên lý sắp thứ tự tốt**: tập hợp số tự nhiên nào có ít nhất một số thì cũng có số nhỏ nhất.

*Bạn hãy lấy tay che cột cuối của bảng. Ở những dòng nào không có số nhỏ nhất?*

| Tập hợp | Số nhỏ nhất |
|---|---|
| $14$, $9$, $3$, $10$, $6$, $5$ | $3$ |
| các số tự nhiên $n$ có $n\cdot n$ lớn hơn $50$ | $8$, vì $49$ còn nhỏ quá mà $64$ thì không |
| các số chẵn $0,2,4,6,\dots$ | $0$ |
| các ngọn đèn không bao giờ cháy | không có, vì tập hợp này rỗng |
| các phân số $\frac12,\frac13,\frac14,\frac15,\dots$ | không có, sau mỗi số lại có một số nhỏ hơn |
| các số âm $-1,-2,-3,\dots$ | không có, lúc nào cũng xuống thấp hơn được |

Hai dòng cuối có số trong đó mà vẫn không có số nhỏ nhất. Nhưng hai tập hợp ấy không gồm toàn số tự nhiên. Số tự nhiên chỉ có $0,1,2,3,\dots$, còn số âm thì không phải số tự nhiên. Các phân số cứ nhỏ dần mà vẫn nằm trên $0$, còn các số âm thì chẳng có đáy. Số tự nhiên thì có đáy, là phiến đá phẳng mang số $0$.

Vì sao điều đó giúp được ta? Giả sử có người mang đến một tập hợp số tự nhiên, và ta chỉ biết là trong đó có số $14$. Ta đi lên từ phiến đá, đến bậc nào cũng hỏi số của bậc ấy có trong tập hợp không. Có số $0$ không? Có số $1$ không? Chậm nhất là đến bậc $14$ thì câu trả lời là "có". Câu "có" đầu tiên cho ta số nhỏ nhất của tập hợp, vì mọi bậc bên dưới đã nói "không". Làm vậy chỉ tốn nhiều nhất $15$ câu hỏi, dù tập hợp có vô hạn số đi nữa.

![Hình 2. Những câu hỏi từ bậc 0 đi lên, với tập hợp 14, 9, 3, 10, 6, 5. Số màu cam là số có trong tập hợp, và câu "có" đầu tiên ở bậc 3.](figs/02-vi.svg)

## Cùng một điều, nhìn từ trên và từ dưới

Ở mục 7.1 ta đã đi lên: ngọn đầu cháy, ngọn nào cũng thắp ngọn kế, vậy tất cả đều cháy. Bây giờ ta đã nhìn xuống: nếu không phải tất cả đều cháy thì có một ngọn tối thấp nhất, và ngọn ngay bên dưới sẽ thắp ngọn ấy. Để làm vậy ta có cần thêm điều gì mới không?

Alice đặt hai chứng minh cạnh nhau. Trong cả hai chỉ có ngọn đèn đầu và cánh tay. Cần ngọn đèn đầu để bên dưới thủ phạm còn có một bậc. Cần cánh tay để thủ phạm không thể làm thủ phạm mãi.

![Hình 3. Một cầu thang và hai cách nhìn. Nhìn từ dưới, ánh sáng đi từ ngọn này sang ngọn kia. Nhìn từ trên, ta hỏi ngọn tối thấp nhất ở đâu.](figs/03-vi.svg)

Vậy chứng minh quy nạp nào cũng kể lại được thành truyện trinh thám. Lấy số nhỏ nhất mà khẳng định sai. Số ấy không phải số đầu tiên, vì ở đó ta đã thử rồi. Với số ngay trước đó thì khẳng định đúng, vì nếu không, chính số trước ấy mới là số nhỏ nhất. Khi đó bước quy nạp làm cho khẳng định đúng cả với số của ta, và thủ phạm biến mất.

Theo chiều ngược lại cũng được. Giả sử ta chỉ tin vào quy nạp, và có người mang đến một tập hợp số tự nhiên rồi bảo là nó không có số nhỏ nhất. Vậy số $0$ không nằm trong đó, vì nếu có thì $0$ là số nhỏ nhất. Số $1$ cũng không nằm trong đó, vì bây giờ nếu có thì $1$ là số nhỏ nhất. Cứ thế, nếu không số nào trong $0,1,\dots,n$ nằm trong tập hợp thì $n+1$ cũng không. Theo quy nạp mạnh, chẳng có số nào nằm trong đó, và tập hợp ấy rỗng. Vậy tập hợp nào có ít nhất một số thì có số nhỏ nhất. Từ nguyên lý này suy ra được nguyên lý kia, và ngược lại.

## Hai cái sàn làm thành một

Vậy cần gì đến hai cách kể? Vì có lúc ta chỉ nghĩ ra được một trong hai.

Ông giữ đèn có hai cái sàn vuông to bằng nhau, lát bằng những viên gạch vuông nhỏ. Ông muốn gỡ hết gạch lên rồi lát lại thành *một* cái sàn vuông lớn, không thừa viên nào và không thiếu viên nào. Hai cái sàn ấy phải to bao nhiêu? Oliver bắt đầu thử. Phần lớn đều lệch xa. Hai cái sàn cạnh $3$ có $18$ viên, thừa hai viên so với sàn $4$ nhân $4$, mà thiếu bảy viên so với sàn $5$ nhân $5$. Cậu chỉ ghi lại những lần suýt được.

| Cạnh mỗi sàn nhỏ | Số gạch của cả hai | Cạnh sàn lớn | Số gạch sàn lớn cần | Kết quả |
|---:|---:|---:|---:|---|
| $1$ | $2$ | $1$ | $1$ | thừa một viên |
| $2$ | $8$ | $3$ | $9$ | thiếu một viên |
| $5$ | $50$ | $7$ | $49$ | thừa một viên |
| $12$ | $288$ | $17$ | $289$ | thiếu một viên |
| $29$ | $1682$ | $41$ | $1681$ | thừa một viên |

"Chỉ một viên! Lần sau thế nào cũng được," Oliver nói, rồi lại cắm cúi tính.

Alice đặt hai cái sàn $5$ nhân $5$ *vào trong* sàn lớn, ở hai góc đối nhau. Chúng chồng lên nhau ở giữa, còn ở hai góc kia thì nền để trống.

![Hình 4. Hai cái sàn 5 nhân 5 nằm trong sàn 7 nhân 7. Hình vuông đậm được phủ hai lần, hai hình vuông trắng còn trống.](figs/04-vi.svg)

Phần chồng nhau có cạnh $5+5-7=3$, vậy có $9$ ô được phủ hai lần. Mỗi góc trống có cạnh $7-5=2$, và cả hai góc là $8$ ô. Nếu gỡ lớp gạch trên ở giữa rồi đem lấp hai góc thì thừa một viên. Đó chính là viên thừa trong bảng.

Bây giờ giả sử ở đâu đó có những cái sàn mà làm như vậy thì vừa khít. Hãy lấy bộ sàn *nhỏ nhất* trong số ấy. Khi đó số gạch nằm chồng phải lấp vừa khít hai góc trống. Nhưng như thế nghĩa là hai hình vuông nhỏ ghép lại thành một hình vuông lớn hơn, không thừa và không thiếu. Đó là những cái sàn thật, không phải sàn rỗng: sàn lớn to hơn sàn nhỏ, nên mỗi góc trống có cạnh ít nhất là $1$. Vậy có bộ sàn còn nhỏ hơn mà cũng vừa khít, trong khi ta đã lấy bộ nhỏ nhất.

![Hình 5. Nếu hình lớn vừa khít thì hình vuông ở giữa phải to bằng hai hình vuông ở góc cộng lại. Đó vẫn là bài toán cũ với những cái sàn nhỏ hơn.](figs/05-vi.svg)

Thủ phạm lại bị bắt: từ bộ nhỏ nhất, ta làm ra một bộ nhỏ hơn. Vậy không có những cái sàn như thế, và Oliver được nghỉ. Cậu mừng lắm, vì cậu đã tính đến $169$.

Mấy cái sàn thì liên quan gì đến phân số? Gọi cạnh sàn nhỏ là $b$ và cạnh sàn lớn là $a$. Vừa khít nghĩa là $a\cdot a=2\cdot b\cdot b$. Chia cả hai vế cho $b\cdot b$, ta được $\frac ab\cdot\frac ab=2$. Với hai cạnh $5$ và $7$ thì $\frac75\cdot\frac75=\frac{49}{25}$, gần bằng $2$. Vì không bao giờ có sàn vừa khít nên không có phân số nào nhân với chính nó mà được $2$. Số dương làm được điều đó gọi là $\sqrt2$. Vậy $\sqrt2$ không viết được thành phân số, và người ta nói nó không phải *số hữu tỉ*. Máy tính bỏ túi hiện $1{,}41421356$. Đó là một phân số, nên chỉ có thể gần đúng.

::: {.verse}
**Hai cái sàn**

| Hai sàn đặt lọt sàn to,
| Còn hai góc trống, đem so chỗ chồng.
| Nếu mà vừa khít như mong,
| Lại ra sàn nhỏ nằm trong đó rồi.
| Nhỏ thêm, nhỏ nữa, một hồi
| Số nào cũng đến đáy thôi, hết đường.
:::

## Oliver xóa sổ các phân số

Oliver thích cách chứng minh này đến mức đem dùng ngay cho một chuyện khác. *Không có phân số dương nào cả. Vì nếu có thì ta lấy được phân số dương nhỏ nhất. Một nửa của số ấy vẫn là phân số dương, mà lại nhỏ hơn. Mâu thuẫn, vậy không có phân số dương nào.*

Lúc nói câu ấy, trên tay cậu là nửa quả táo. Dòng nào sai?

![Hình 6. Cứ chia đôi mãi, và không bao giờ đến được số 0.](figs/06-vi.svg)

Đó là dòng "ta lấy được phân số dương nhỏ nhất". Với số tự nhiên, hễ trong tập hợp có một số nào đó thì được nói như vậy. Với phân số thì không ai hứa điều ấy. Điều Oliver đã chứng tỏ là không có phân số dương *nhỏ nhất*, và điều này đúng. Từ "không có số nhỏ nhất" chỉ đi được đến "không có số nào" ở nơi mà mỗi tập hợp không rỗng đều có số nhỏ nhất. Vậy trước khi lấy cái nhỏ nhất, phải hỏi: nhỏ nhất trong những gì?

## Con đường đã đi

![Hình 7. Cái gì dựa vào cái gì. Chứng minh bằng thủ phạm nhỏ nhất đứng trên đúng ba điều như ở mục 7.1.](figs/07-vi.svg)

Còn một chuyện phải làm cho rõ. Ai lại viết một lá thư như thế, và vì sao? Đến tối, họ xuống thung lũng rồi ngoái nhìn lại. Các ngọn đèn xếp thành hàng trên vách đá, và có một chỗ khuyết, rõ như một chiếc răng rụng, ở đèn số $9$.

Họ leo lên đến nơi. Đèn số $9$ đang cháy. Ngồi trước đèn, quay lưng về phía thung lũng, là Euclid, con mèo đen thích những chỗ ấm. Người viết thư đã thấy một điều có thật, hết tối này đến tối khác, rồi rút ra từ đó một kết luận sai.

Oliver cất kính lúp vào ngăn kéo. Ở đó, dưới đống tem, cậu tìm thấy một xấp giấy cũ, tờ nào cũng có đánh số. Tờ số $8$ viết: *Trước hết làm theo tờ số $7$. Rồi chuyển cái lớn nhất. Rồi làm theo tờ số $7$ một lần nữa.* Làm sao tuân theo được một tờ giấy chỉ biết bảo ta đi xem tờ giấy khác?

## Bí mật toán học

> **Nguyên lý sắp thứ tự tốt.** Mỗi tập hợp số tự nhiên không rỗng đều có phần tử nhỏ nhất.
>
> **Chứng minh bằng phản ví dụ nhỏ nhất.** Với mỗi số tự nhiên $n\ge m$, cho $P(n)$ là một mệnh đề. Giả sử không phải tất cả đều đúng. Khi đó có số $k\ge m$ nhỏ nhất mà $P(k)$ sai. Nếu từ đó suy ra mâu thuẫn thì $P(n)$ đúng với mọi $n\ge m$.
>
> **Căn bậc hai của hai.** Không có hai số tự nhiên $a$ và $b$ nào với $b\ge1$ và $a^2=2b^2$. Vậy $\sqrt2$ không phải số hữu tỉ.
>
> **Vì sao.** Gọi $b$ là số nhỏ nhất mà có một số $a$ như thế. Khi đó $b<a<2b$, nên $a-b$ ít nhất là $1$ và nhỏ hơn $b$. Nhưng
> $$(2b-a)^2-2(a-b)^2=2b^2-a^2=0,$$
> nên $a-b$ là một số còn nhỏ hơn mà cũng như thế.

"$b<a<2b$" đúng vì $2b^2$ nằm giữa $b^2$ và $(2b)^2=4b^2$. Trong dòng cuối, $2b-a$ là cạnh của hình vuông được phủ hai lần, còn $a-b$ là cạnh của một góc trống. Bạn có thể kiểm tra phép tính bằng cách mở ngoặc: $4b^2-4ab+a^2-2a^2+4ab-2b^2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thủ phạm nhỏ nhất | Ngọn đèn thấp nhất không bao giờ cháy | Mọi khẳng định có chữ "với mỗi số tự nhiên" |
| Có số nhỏ nhất | Câu "có" đầu tiên trên đường đi lên từ $0$ | Nhờ đó ta được phép lấy số ấy |
| Đi lên và đi xuống | Một cầu thang, hai cách nhìn | Quy nạp và thủ phạm nhỏ nhất là cùng một nguyên lý |
| Từ cái nhỏ nhất làm ra cái nhỏ hơn | Hai cái sàn nằm trong một cái sàn lớn | Chứng minh rằng một thứ không tồn tại |
| Hỏi: trong những gì | Nửa quả táo | Với phân số, có khi không có số nhỏ nhất |

## Thử nghĩ xem

1. Lấy một số tự nhiên $n\ge2$ và ước nhỏ nhất lớn hơn $1$ của $n$. Với $91$, ước ấy là $7$. Vì sao ước ấy lúc nào cũng là số nguyên tố?
2. Những cái sàn cạnh $12$ và cạnh $17$ thiếu một viên. Hãy đặt vào nhau như ở Hình 4. Phần chồng nhau và các góc trống có cạnh bao nhiêu?
3. Hãy kể chứng minh của $1+2+\dots+n=\frac{n(n+1)}2$ với $n\ge1$ thành một truyện trinh thám.

::: {.answers}
**Lời giải.** 1. Giả sử ước ấy lại có một ước lớn hơn $1$ và nhỏ hơn chính ước ấy. Ước mới này cũng là ước của $n$, mà lại nhỏ hơn ước nhỏ nhất. Vậy không có ước mới nào, và ước ban đầu là số nguyên tố. 2. Phần chồng nhau có cạnh $12+12-17=7$, mỗi góc trống có cạnh $17-12=5$. Vậy $49$ ô được phủ hai lần, $50$ ô còn trống, và thiếu một viên. Đó chính là dòng ngay trước trong bảng. 3. Gọi $k$ là số nhỏ nhất mà khẳng định sai. Số ấy không phải $1$, vì $1=\frac{1\cdot2}2$. Với $k-1$ thì khẳng định đúng, nên $1+\dots+(k-1)=\frac{(k-1)k}2$. Cộng thêm $k$, ta được $\frac{k(k+1)}2$. Vậy rốt cuộc khẳng định đúng cả với $k$.
:::

## Ghi chú lịch sử

**Tổng của hai số chính phương.** Năm 1659, Pierre de Fermat, một luật sư ở Toulouse, gửi cho Christiaan Huygens một bản kể về những điều ông đã tìm ra về các số. Trong đó ông mô tả một phương pháp mà ông gọi là lùi vô hạn. Nếu một điều nào đó xảy ra được thì từ đó ông làm ra cũng điều ấy với những số tự nhiên nhỏ hơn, rồi nhỏ hơn nữa, mà như vậy thì không thể kéo dài mãi. Ông nói rằng nhờ đó ông còn chứng tỏ được một số loại số nguyên tố lúc nào cũng là tổng của hai số chính phương. Ông không viết những số nhỏ hơn ấy tìm ra bằng cách nào. Về sau Leonhard Euler phải tự làm phần này. Hai cái sàn của ông giữ đèn cũng đi xuống theo lối ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pierre de Fermat", MacTutor History of Mathematics Archive.*

**Không có số nào tẻ nhạt.** Có một chuyện đùa dùng cách chứng minh này, Martin Gardner đã cho in năm 1958. Giả sử có những số tự nhiên không thú vị. Vậy có số nhỏ nhất trong những số không thú vị. Nhưng làm số nhỏ nhất trong những số không thú vị thì thú vị quá đi chứ! Vậy không có số nào không thú vị. Chứng minh này cùng một dạng với chứng minh về các ngọn đèn. Chỗ yếu nằm ở nơi khác: với ngọn đèn nào thì chữ "cháy" cũng có nghĩa rõ ràng, còn chữ "thú vị" thì chưa ai nói chính xác là gì, mà thiếu điều đó thì không có tập hợp nào để lấy ra số nhỏ nhất.

*Nguồn: Eric W. Weisstein, "Interesting Number Paradox", MathWorld.*
