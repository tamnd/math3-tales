---
title: Xe gạch không chịu nằm yên
form: 2
quote: "Tôi chưa trách viên gạch nào bao giờ. Tôi từng trách hồ dán, trách đầu gối, và có một lần trách con ngỗng."
by: "Bác Rennagrun, khi được hỏi về những lần làm hỏng"
---

Bác Rennagrun xin lỗi viên gạch, lật ngửa lên, rồi đọc cái tên ở mặt dưới. Hóa ra là ông chủ lò bánh mì.

Ở Đồi Chuông, mỗi năm mỗi làng mở hội nhảy một lần, mà muốn nhảy thì phải có sàn. Vậy là mỗi người trong làng góp một viên gạch vuông, mặt dưới ghi tên mình, rồi bác Rennagrun đem lát. Bác là thợ lát sàn, chừng sáu mươi tuổi, hai đầu gối quần vá da, gặp ai cũng xin lỗi: xin lỗi người, xin lỗi gạch, xin lỗi cả con mèo. Lệ làng thì nghiêm lắm. Phải có hai sàn, cả hai đều vuông, một sàn cho người nhảy và một sàn cho ban nhạc. Không được cắt viên nào, cũng không được bỏ viên nào lại trên xe, vì mỗi viên là một con người.

Làng mười ba người thì dễ chịu: chín viên cho người nhảy, bốn viên cho ban nhạc. Nhưng gạch của làng mười một người đã nằm ngổn ngang trên bãi cỏ từ sáu giờ sáng. Lát chín viên và một viên thì ông chủ lò bánh phải ngồi lại trên xe. Lát bốn viên và bốn viên thì ba người phải ngồi lại, trong đó có cả ông trưởng làng.

"Hồi xưa xe nào cha bác cũng lát được," bác Rennagrun kể với Alice và Oliver. "Ông có bàn tay trời cho. Chắc bác không có."

Có cách nào lát mười một viên mà bác chưa nghĩ ra chăng? Hay là chẳng có cách nào hết, và nếu thế thì làm sao biết được?

## Chín và bốn

Một sàn vuông mỗi cạnh ba viên cần $3\times3=9$ viên gạch. Nếu mỗi cạnh có $x$ viên thì cần $x\times x=x^2$ viên. Số $x^2$ gọi là **bình phương** của $x$, và những số như $0$, $1$, $4$, $9$, $16$ gọi là **số chính phương**. Hai sàn cộng lại cần $x^2+y^2$ viên. Xe mười ba viên là xe tốt, vì $13=3^2+2^2$. Ta nói $13$ là **tổng của hai bình phương**.

![Hình 1. Mười ba viên gạch lát được hai sàn vuông. Với mười một viên, khéo nhất cũng còn thừa một.](figs/01-vi.svg)

Một trong hai cạnh có thể bằng $0$. Có năm làng chín người chỉ lát một sàn ba nhân ba, còn ban nhạc đứng chơi dưới cỏ và than phiền về lũ kiến. Vì thế $9=3^2+0^2$ cũng được tính là tổng của hai bình phương.

Alice mượn cuốn sổ ghi các xe gạch của bác Rennagrun. Cột cuối cho biết vào ngày bác khéo tay nhất, trên xe còn lại mấy viên.

| Xe gạch | Người nhảy | Ban nhạc | Còn trên xe |
|---:|---:|---:|---:|
| 5 | 4 | 1 | 0 |
| 7 | 4 | 1 | 2 |
| 10 | 9 | 1 | 0 |
| 11 | 9 | 1 | 1 |
| 13 | 9 | 4 | 0 |
| 15 | 9 | 4 | 2 |
| 17 | 16 | 1 | 0 |

Bác Rennagrun vẫn tin rằng gặp xe gạch bướng thì phải kiên nhẫn hơn. Alice thì ngồi đếm. Có mười một viên thì cạnh $4$ là quá dài, vì cần tới $16$ viên. Vậy cạnh nào cũng chỉ có thể là $0$, $1$, $2$ hoặc $3$. Nếu một sàn lấy $9$, $4$, $1$ hoặc $0$ viên thì phần cho sàn kia là $2$, $7$, $10$ hoặc $11$ viên, mà trong bốn số này không có số nào là số chính phương. Mười một viên thì bác chịu, mà cha bác cũng chịu.

Chuyện mười một viên thế là xong. Nhưng nếu có thị trấn gửi đến $1003$ viên thì phải thử $32$ cạnh, và sau cả buổi chiều, ta chỉ biết thêm về đúng số $1003$. Alice muốn tìm một lý do.

## Cái khay bốn viên

Trong lúc đó Oliver đang bê những sàn cũ về nhà kho. Cậu có một cái khay chở đúng bốn viên gạch, và cậu ghét nhất là bưng khay vơi. Sàn cạnh $4$ thì đi bốn chuyến. Sàn cạnh $6$ thì chín chuyến. Nhưng sàn cạnh $3$ mất hai chuyến, rồi thêm một chuyến cho đúng một viên. Sàn cạnh $5$ mất sáu chuyến, rồi cũng thêm một chuyến cho đúng một viên.

"Lúc nào cũng thừa một," cậu nói. "Chẳng bao giờ thừa hai hay ba. Cháu nghĩ chúng cố tình đấy."

Một số chia cho $4$ có thể dư $0$, $1$, $2$ hoặc $3$, và ta dễ nghĩ rằng số chính phương cũng có đủ bốn số dư ấy. Có thật chúng chỉ dư $0$ hoặc $1$ không? Alice vẽ một sàn cạnh chẵn và một sàn cạnh lẻ.

![Hình 2. Bên trái, sàn cạnh 6 được chia thành những khay bốn viên. Bên phải, sàn cạnh 7 gồm một viên ở giữa và bốn hình chữ nhật bằng nhau.](figs/02-vi.svg)

Nếu cạnh là số chẵn, sàn tách thành từng ô hai nhân hai, mỗi ô là một khay đầy. Nếu cạnh là số lẻ, hãy đặt ngón tay lên viên chính giữa. Quanh đó có bốn hình chữ nhật, hình này xoay một phần tư vòng thì thành hình kế tiếp. Vậy bốn hình bằng nhau, và cả bốn cộng lại thì vừa đầy các khay. Chỉ còn viên chính giữa ở lại.

Số chẵn viết là $2k$, số lẻ viết là $2k+1$, trong đó $k$ là một số nguyên. Hình vẽ nói điều sau đây cho mọi sàn:

$$(2k)^2=4k^2,\qquad(2k+1)^2=4k(k+1)+1$$

Trong hình thì $k=3$, mỗi hình chữ nhật có $3\times4=12$ viên, và $49=4\times12+1$.

Bây giờ lát hai sàn. Mỗi sàn dư $0$ hoặc $1$. Cộng lại, hai sàn dư $0$, $1$ hoặc $2$.

![Hình 3. Mặt đồng hồ bốn vạch của Chương 2. Số chính phương dừng ở 0 hoặc ở 1, nên hai số chính phương cộng lại không bao giờ dừng ở 3.](figs/03-vi.svg)

Hai bình phương cộng lại không thể dư $3$. Mà $11=4+4+3$ thì dư $3$. Các số $7$ và $15$ cũng thế, số $1003$ cũng thế, và chẳng ai phải thử $32$ cạnh nữa. Một số dư như vậy gọi là một **vật cản**: kiểm tra trong nháy mắt là xong, mà chặn được vô số con số.

Bác Rennagrun nhờ Alice nói lại, rồi nói lại lần nữa. Bác nhìn bàn tay phải của mình một lúc lâu. Rồi bác xin lỗi cái tay.

## Oliver đem chuyện rửa bát ra cược

Oliver suy ra ngay: số dư xấu là $3$, vậy xe nào dư $0$, $1$ hoặc $2$ thì là xe tốt, và cậu đem một tuần rửa bát ra cược điều đó.

Chiếc xe kế tiếp chở $21$ viên, mà $21=5\times4+1$. Cậu lát $16$ viên, còn $5$. Cậu lát $9$ viên, còn $12$. Cậu lát $4$ viên, còn $17$, rồi đi tìm cái tạp dề. Dư $3$ thì chắc chắn không được. Dư $1$ thì chưa chắc đã được.

Thế là Alice viết ra mọi xe gạch từ $5$ đến $61$ có số dư $1$.

![Hình 4. Những xe gạch dư 1. Số nguyên tố có khung đậm, và số nào trong đó cũng lát được. Các xe 21, 33 và 57 thì không.](figs/04-vi.svg)

Ba xe hỏng là $21=3\times7$, $33=3\times11$ và $57=3\times19$. Đó là những hợp số, tức là tích của những số nhỏ hơn. Cũng có hợp số tốt, chẳng hạn $45=36+9$. Còn các số nguyên tố $5$, $13$, $17$, $29$, $37$, $41$, $53$ và $61$ thì tốt cả, không trừ số nào. Từ đó Alice đoán: *số nguyên tố nào chia cho $4$ dư $1$ thì cũng là tổng của hai bình phương.*

Nhưng thử tám số chưa phải là chứng minh, biết đâu số nguyên tố thứ chín lại giở quẻ. Có lý do nào khiến số nguyên tố nào cũng phải tốt không?

## Mười sáu vị khách, mười ba cái ghế

Hãy lấy số $13$, và giả vờ như ta chưa biết đáp án. Ở Chương 3 ta đã thấy: nếu một số nguyên tố chia cho $4$ dư $1$ thì có một số mà bình phương của nó kém một bội của số nguyên tố ấy đúng $1$ đơn vị. Với $13$, số đó là $5$, vì $25=2\times13-1$. Ta mượn đúng một điều này của Chương 3, rồi mời thêm ít khách.

Mỗi vị khách cầm một tấm thẻ ghi hai số $x$ và $y$, cả hai đều từ $0$ đến $3$. Có $4\times4=16$ tấm thẻ như thế, không tấm nào giống tấm nào. Có $13$ cái ghế, đánh số từ $0$ đến $12$. Vị khách cầm thẻ $(x,y)$ tính $5x-y$, chia cho $13$, rồi ngồi vào ghế mang số dư. Khách $(1,0)$ ngồi ghế $5$. Khách $(0,1)$ tính ra $-1$, mà từ $0$ lùi một bước là ghế $12$.

![Hình 5. Ghế của từng vị khách. Có mười sáu khách mà chỉ có mười ba ghế. Hai ô cùng màu là hai khách chung một ghế, và hai ô màu cam cùng ngồi ghế 0.](figs/05-vi.svg)

Mười sáu khách, mười ba ghế. Dù quy tắc thế nào thì cũng phải có người ngồi lên đùi người khác. Đó là **nguyên lý Dirichlet**. Ở đây hai khách $(3,2)$ và $(0,0)$ ngồi chung ghế $0$. Lấy từng số trên thẻ nọ trừ số tương ứng trên thẻ kia, ta được $3$ và $2$, mà $3^2+2^2=13$.

May mắn chăng? Có bốn cái ghế phải chứa hai khách.

| Ghế | Hai vị khách | Hiệu | Tổng các bình phương |
|---:|---|---|---|
| 0 | $(3,2)$ và $(0,0)$ | $3$ và $2$ | $9+4=13$ |
| 2 | $(3,0)$ và $(1,3)$ | $2$ và $-3$ | $4+9=13$ |
| 10 | $(2,0)$ và $(0,3)$ | $2$ và $-3$ | $4+9=13$ |
| 12 | $(3,3)$ và $(0,1)$ | $3$ và $2$ | $9+4=13$ |

Không thể là may mắn được, và lý do như sau. Gọi hai hiệu là $X$ và $Y$. Hai khách ngồi chung ghế, nên $5X-Y$ là bội của $13$. Nói cách khác, $Y$ và $5X$ có cùng số dư. Khi đó bình phương của chúng cũng có cùng số dư, vì $Y^2-25X^2=(Y-5X)(Y+5X)$, mà ngoặc thứ nhất là bội của $13$. Do đó

$$X^2+Y^2\quad\text{có cùng số dư với}\quad X^2+25X^2=26X^2$$

Mà $26X^2$ là bội của $13$. Vậy $X^2+Y^2$ cũng là bội của $13$. Ta cần đến số $5$ chính là vì thế: bình phương của nó cộng thêm $1$ thì được $26$.

Bội này lớn đến đâu? Các số trên thẻ chạy từ $0$ đến $3$, nên hiệu không vượt quá $3$, và $X^2+Y^2$ nhiều nhất là $9+9=18$. Tổng cũng khác $0$, vì hai tấm thẻ khác nhau. Từ $1$ đến $18$ chỉ có một bội của $13$, chính là $13$.

![Hình 6. Tổng là bội của 13, lớn hơn 0 và nhiều nhất là 18. Chỉ còn lại số 13.](figs/06-vi.svg)

Số nguyên tố $p$ nào chia cho $4$ dư $1$ cũng làm được như vậy. Ta cho các số trên thẻ chạy từ $0$ đến $m$, trong đó $m$ là số nguyên lớn nhất có $m^2<p$. Khi đó có $(m+1)^2$ vị khách. Số này không nhỏ hơn $p$, vì $m$ đã là số lớn nhất, và cũng không bằng $p$, vì số nguyên tố không phải là số chính phương. Vậy khách nhiều hơn ghế, và phải có hai người chung ghế. Tổng $X^2+Y^2$ là bội của $p$, và nhiều nhất là $2m^2$, tức là nhỏ hơn $2p$. Vậy tổng ấy bằng $p$. Điều Alice đoán nay đã thành định lý.

Thế vì sao với $11$ thì chứng minh không chạy? Khách ở đó cũng phải ngồi chung ghế. Nhưng không có bình phương nào kém một bội của $11$ đúng $1$ đơn vị, nên không có quy tắc xếp ghế nào làm cho tổng thành bội. Với $21$ cũng không có bình phương như thế: nó sẽ kém một bội của $3$ đúng $1$ đơn vị, tức là chia cho $3$ dư $2$, mà bình phương chia cho $3$ chỉ dư $0$ hoặc $1$.

## Sợi dây ba mươi khoảng

Sàn nhà cần góc vuông, và thợ lát sàn dựng góc vuông bằng một sợi dây. Người thợ thắt nút cách đều nhau, rồi căng dây thành tam giác có các cạnh $3$, $4$ và $5$. Vì $3^2+4^2=5^2$ nên góc đối diện với cạnh $5$ là góc vuông. Hai sàn vuông cho ta thêm những bộ ba như thế. Nếu cạnh dài là $u^2+v^2$ thì hai cạnh ngắn có thể là $u^2-v^2$ và $2uv$:

$$(u^2-v^2)^2+(2uv)^2=(u^2+v^2)^2$$

Từ $5=2^2+1^2$ ta được $3$ và $4$. Từ $13=3^2+2^2$ ta được $5$ và $12$, cùng một sợi dây có $5+12+13=30$ khoảng. (Nhân ra thì hai vế của công thức đều là $u^4+2u^2v^2+v^4$.) Vậy số nguyên tố nào chia cho $4$ dư $1$ cũng là cạnh dài nhất của một tam giác vuông có ba cạnh nguyên.

![Hình 7. Hai sàn 9 và 4 cho ta tam giác có các cạnh 5, 12 và 13.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Dư 3 thì không bao giờ được. Dư 1 thì chưa chắc, nhưng với số nguyên tố, khách và ghế cho ta một chứng minh.](figs/08-vi.svg)

Từ nay bác Rennagrun đếm gạch bằng khay trước khi quỳ xuống. Nếu thừa ba viên, bác còn chẳng buồn lấy miếng đệm gối từ trên xe. Xe mười một viên được chở về, không thiếu một ai, kèm lá thư nói rằng chuyện này không phải lỗi tại ai. Alice viết cho bác một quy tắc lên nắp hộp hồ dán:

::: {.verse}
**Khay bốn viên**

| Cạnh sàn là chẵn, may sao,
| Bê về chẳng sót viên nào lại đây.
| Cạnh sàn là lẻ, mới hay
| Còn viên chính giữa ngồi ngây một mình.
|
| Hai sàn gộp lại phân minh:
| Dư không, dư một, thật tình: tới hai.
| Thấy ba viên đứng thở dài,
| Thì thôi, đứng dậy, trách ai bây giờ?
:::

Bác Rennagrun đã đi theo từng vị khách đến tận ghế, và bác tin họ. Nhưng mấy phép nhân này toàn là nhẩm trong đầu, mà bác chỉ yên tâm với thứ mình đi vòng quanh ngắm được. Chẳng lẽ không có chứng minh nào lát được ra sàn cho người ta nhìn?

## Bí mật toán học

> **Bình phương và số 4.** Với mọi số nguyên $x$, số $x^2$ chia cho $4$ dư $0$ (nếu $x$ chẵn) hoặc dư $1$ (nếu $x$ lẻ). Vì vậy, nếu $n\equiv3\pmod 4$ thì $n\ne x^2+y^2$ với mọi số nguyên $x$ và $y$.
>
> **Định lý (Fermat).** Một số nguyên tố lẻ $p$ là tổng của hai bình phương khi và chỉ khi $p\equiv1\pmod 4$. Ngoài ra $2=1^2+1^2$.
>
> **Chứng minh khi $p\equiv1\pmod 4$.** Lấy $a$ sao cho $a^2\equiv-1\pmod p$, và $m$ sao cho $m^2<p<(m+1)^2$. Trong $(m+1)^2>p$ cặp $(x,y)$ với $0\le x,y\le m$, có hai cặp cho cùng một giá trị $ax-y$ modulo $p$. Gọi $X$ và $Y$ là các hiệu của hai cặp đó. Khi đó $Y\equiv aX$, nên $X^2+Y^2\equiv(1+a^2)X^2\equiv0\pmod p$, và $0<X^2+Y^2\le2m^2<2p$. Vậy $X^2+Y^2=p$.

Cách đọc các ký hiệu: $n\equiv3\pmod 4$, đọc là "$n$ đồng dư với $3$ modulo $4$", nghĩa là $n$ chia cho $4$ dư $3$. Tương tự, $a^2\equiv-1\pmod p$ nghĩa là $a^2$ kém một bội của $p$ đúng $1$ đơn vị. Cụm từ "khi và chỉ khi" khẳng định cả hai chiều: các số nguyên tố lẻ tốt là những số dư $1$, và ngoài ra không còn số nào khác. Số $p$ không thể bằng $m^2$, vì số nguyên tố không phải là số chính phương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng của hai bình phương | Một sàn cho người nhảy, một sàn cho ban nhạc | Nói rõ thế nào là một xe gạch tốt |
| Số dư của bình phương | Một viên và bốn hình chữ nhật bằng nhau | Bình phương chỉ dư $0$ hoặc $1$ |
| Vật cản | Ba viên gạch trên xe | Loại vô số xe gạch trong một lần |
| Nguyên lý Dirichlet | Mười sáu khách trên mười ba ghế | Biết là có hai thứ trùng nhau mà không cần tìm |
| Định lý Fermat | Những số nguyên tố có khung đậm | Số nguyên tố dư $1$ thì chắc chắn lát được |

## Thử nghĩ xem

1. Một xe gạch chia cho $4$ dư $2$, và đó là xe tốt. Bạn biết gì về cạnh của hai sàn?
2. Nếu lệ làng đòi ba sàn vuông chứ không phải hai, số dư $3$ có còn là vật cản không?
3. Giả sử các số trên thẻ chỉ chạy từ $0$ đến $2$. Bước nào trong chứng minh cho số $13$ bị hỏng?

::: {.answers}
**Lời giải.** 1. Cả hai cạnh đều lẻ. Mỗi sàn phải dư $1$, vì $0+0=0$ và $0+1=1$ đều khác $2$. 2. Không. Ba sàn cạnh lẻ cho số dư $1+1+1=3$. Chẳng hạn $11=9+1+1$. 3. Chỉ có chín khách cho mười ba ghế. Khi đó có thể không ai phải ngồi chung, và ta không có hai tấm thẻ nào để trừ. Với quy tắc $5x-y$, chuyện đó xảy ra thật.
:::

## Ghi chú lịch sử

**Lá thư ngày Giáng sinh.** Ngày 25 tháng 12 năm 1640, Pierre de Fermat viết cho Marin Mersenne rằng số nguyên tố nào chia cho $4$ dư $1$ cũng là tổng của hai bình phương. Ông nói mình có một chứng minh không thể bác bỏ. Nhưng ông không gửi. Khoảng mười lăm năm trước đó, Albert Girard đã mô tả những số là tổng của hai bình phương. Một chứng minh đầy đủ phải chờ đến Leonhard Euler, công bố năm 1760, khi cả người viết lẫn người nhận thư đã mất từ lâu.

*Nguồn: H. L. Chan, "Windmills of the minds", arXiv 2112.02556; R. Bacher, arXiv 2210.07657; Euler Archive, E241.*

**Thừa ra hai sàn.** Một số nguyên tố dư $1$ chỉ lát được theo một cách duy nhất, nếu không kể thứ tự của hai sàn. Truyện này không chứng minh điều đó. Trong một bài báo năm 1758, Euler dùng điều này để thử xem một số có phải là số nguyên tố không. Ông xét số $1\,000\,009$. Cặp sàn thứ nhất thì dễ thấy: $1000^2+3^2$. Nhưng còn cặp thứ hai: $972^2+235^2$. Vậy số này không phải là số nguyên tố. Quả thật nó bằng $293\times3413$. Nhìn hai cặp sàn, ta biết một số có thể tách thành thừa số, dù chưa tìm ra thừa số nào.

*Nguồn: Euler Archive, E228, "On numbers which are the sum of two squares".*
