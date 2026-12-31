---
title: Chẳng ai biết bao nhiêu giỏ
form: 2
quote: "Họ tính sức tôi vừa cho một cây táo, thế mà bà ấy đã liếc sang mấy hũ mứt mận."
by: "Cái kệ trong hầm nhà bếp"
---

Bà bếp muốn có một cái kệ, mỗi cây một tầng. Táo của cây bốc được sẽ nằm ở tầng riêng cho đến khi khách ra về. Bà đã hỏi tầng kệ phải chắc đến mức nào mà không ai nói được. Một cây cho bao nhiêu giỏ còn tùy tấm thẻ gỗ. Cân nặng cũng chưa biết trước. Giỏ mới của bà đan giỏ chỉ dùng để hái. Xuống hầm, táo được trút sang giỏ cũ của bà bếp, mà giỏ cũ thì có hai kiểu. Giỏ mây xếp đầy nặng $17$ ki-lô-gam, giỏ đai sắt xếp đầy nặng $23$, tuy số táo bên trong bằng nhau. Alice bao giờ cũng lấy giỏ mây. Oliver bao giờ cũng lấy giỏ đai sắt, vì cậu thấy trông thế mới ra dáng làm việc. Trước mỗi giỏ, hai bạn tung đồng xu xem ai xếp.

![Hình 1. Một tầng kệ, chưa biết bao nhiêu giỏ, và chưa biết mỗi giỏ nặng bao nhiêu.](figs/01-vi.svg)

Thế là may rủi xen vào hai lần, một lần ở số giỏ, một lần ở cân nặng. Nói được gì về cân nặng tổng cộng?

## Bốn lần hai mươi

Một giỏ nặng $17$ hoặc $23$ ki-lô-gam, mỗi khả năng có xác suất $1/2$, nên trung bình là $20$. Một cây trung bình cho $4$ giỏ. Oliver nhân lại được $80$. Nhưng ở câu chuyện thứ ba, lúc tính tiền bán táo, nhân kiểu này đã ra sai. Giá trung bình nhân số giỏ trung bình được $18$, mà đáp số đúng là $14{,}5$. Hôm ấy những cây ít giỏ lại có giá cao. Giá và số giỏ dính với nhau.

Còn ở đây, đồng xu quyết định từng giỏ, và đồng xu không biết gì về cái cây. Khi đã biết số giỏ, chẳng hạn là $6$, thì cân nặng trung bình là $6\cdot20=120$. Trung bình của một tổng là tổng các trung bình, điều này ta biết từ Chương 4. Alice xếp hai mươi cây theo số giỏ.

| Số giỏ | 1 | 2 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Số cây | 2 | 7 | 3 | 2 | 3 | 1 | 1 | 1 |
| Cân nặng trung bình (kg) | 20 | 40 | 80 | 100 | 120 | 140 | 160 | 180 |

![Hình 2. Với mỗi số giỏ, các chấm là những cân nặng có thể có, vạch xanh là trung bình của chúng. Các vạch xanh nằm trên cùng một đường thẳng.](figs/02-vi.svg)

Gọi $N$ là số giỏ, $S$ là cân nặng trên tầng kệ. Tấm thẻ cho $S$ ghi $E[S\mid N]=20N$. Theo quy tắc tháp, trung bình của tấm thẻ là trung bình của $S$, nên

$$E[S]=E[20N]=20\cdot4=80$$

Oliver đúng. Lý do là cân nặng của một giỏ không phụ thuộc vào việc có bao nhiêu giỏ.

## Độ phân tán từ đâu ra?

Làm kệ vừa sức $80$ ki-lô-gam có được không? Táo có thể nặng hơn trung bình. Oliver lo nhất mấy giỏ đai sắt. Ta xem chúng làm được gì. Nếu cây nào cũng cho đúng bốn giỏ thì mỗi giỏ có phương sai $9$, vì $17$ và $23$ đều cách $20$ là $3$. Các lần tung đồng xu độc lập, nên phương sai cộng lại được $4\cdot9=36$. Độ lệch chuẩn là $6$ ki-lô-gam, và cả bốn giỏ đều đai sắt cũng chỉ nặng $92$.

Nhưng số giỏ cũng thay đổi, và câu chuyện thứ tư đã chuẩn bị cho chuyện này. Phương sai bằng trung bình của các phương sai trong từng nhóm cộng với phương sai của các trung bình. Bây giờ mỗi nhóm là những cây có cùng số giỏ $N$. Trong một nhóm, phương sai là $9N$, trung bình là $20N$.

$$\operatorname{Var}(S)=E[9N]+\operatorname{Var}(20N)=9\cdot4+20^2\cdot5{,}5=36+2200$$

Số $5{,}5$ là phương sai của số giỏ ở một cây bốc được, ta đã biết từ trước, còn thừa số $20$ khi vào phương sai thì phải bình phương.

| Cái gì thay đổi? | Phương sai | Độ lệch chuẩn (kg) |
|---|---:|---:|
| chỉ cân nặng, luôn bốn giỏ | 36 | 6 |
| chỉ số giỏ, giỏ nào cũng 20 kg | 2200 | 46,9 |
| cả hai | 2236 | 47,3 |

![Hình 3. Cân nặng trên tầng kệ trong ba trường hợp. Giỏ đai sắt chỉ làm hình đổi một chút, số giỏ thì làm đổi rất nhiều. Thang đo của dòng cuối được kéo cao lên.](figs/03-vi.svg)

Với độ phân tán thì đai sắt gần như chẳng đáng kể. Chỗ không chắc nằm ở cái cây. Tầng kệ chịu được $100$ ki-lô-gam là đủ cho bốn giỏ kiểu gì cũng được, nhưng sáu trong hai mươi cây cho từ sáu giỏ trở lên, mà sáu giỏ thì ít nhất đã nặng $6\cdot17=102$. Muốn chắc chắn với mọi cây trong sổ, bà bếp phải tính đến chín giỏ, mà có thể cả chín đều đai sắt. Lúc này thì đai sắt lại đáng kể, vì khi ấy là $9\cdot23=207$ ki-lô-gam chứ không phải $180$. Bà đặt làm kệ theo số ấy.

Công ty bảo hiểm cũng tính như vậy. Công ty không biết sang năm có bao nhiêu vụ phải bồi thường, cũng không biết mỗi vụ lớn bao nhiêu. Nếu số vụ và độ lớn không dính gì với nhau thì chỉ cần hai trung bình là có trung bình của tổng, còn muốn có phương sai của tổng thì cần thêm hai phương sai. Sau một trận bão lớn thì không còn như thế. Khi ấy số vụ đã nhiều, lại có nhiều vụ lớn.

## Khi các giỏ tự quyết định

Buổi tối, hai bạn xếp thêm ít giỏ nữa từ đống táo rụng ngoài sân, lần này theo một quy tắc khác. Xếp xong một giỏ đai sắt là Oliver phải ngồi nghỉ. Vì thế hễ cậu xếp xong một giỏ thì cả hai dừng, còn không thì đến giỏ thứ ba cũng dừng.

![Hình 4. Bốn dãy có thể xảy ra theo quy tắc này. Giỏ nào cũng do đồng xu quyết định.](figs/04-vi.svg)

Bây giờ số giỏ phụ thuộc vào cân nặng. Từ bốn dãy ấy tính trung bình không khó. Số giỏ trung bình là $\tfrac12\cdot1+\tfrac14\cdot2+\tfrac18\cdot3+\tfrac18\cdot3=1{,}75$. Vậy cân nặng trung bình bằng $20\cdot1{,}75=35$, hay nhiều hơn, hay ít hơn? Bạn hãy đoán trước khi đọc tiếp. Với xác suất $7/8$, giỏ cuối cùng là giỏ đai sắt.

Oliver chắc mẩm là phải nhiều hơn. Nhưng hãy xem bốn dãy:

$$\tfrac12\cdot23+\tfrac14\cdot40+\tfrac18\cdot57+\tfrac18\cdot51=35$$

Đúng $20$ cho mỗi giỏ. Dãy dài thì cuối dãy có giỏ đai sắt, nhưng muốn dài thì đầu dãy phải toàn giỏ mây. Muốn thấy lý do, ta đếm theo từng giỏ. Giỏ thứ nhất thì lúc nào cũng được xếp. Giỏ thứ hai được xếp nếu giỏ thứ nhất là giỏ mây, xác suất $1/2$, giỏ thứ ba với xác suất $1/4$. Vào lúc quyết định sẽ xếp một giỏ, đồng xu của chính giỏ ấy còn chưa tung. Cho nên giỏ nào được xếp cũng có trung bình $20$. Cộng lại là $20\cdot(1+\tfrac12+\tfrac14)=20\cdot1{,}75$.

## Xem trước đồng xu

Tối thứ hai, Oliver khôn ra. Cậu tung đồng xu trước đã, và nếu đến lượt mình thì cậu mệt ngay từ khi chưa đụng vào giỏ đai sắt.

![Hình 5. Quy tắc xem trước. Không giỏ đai sắt nào được xếp, và một nửa số buổi tối chẳng xếp được giỏ nào.](figs/05-vi.svg)

| Quy tắc | Số giỏ trung bình | Nhân với 20 | Cân nặng trung bình |
|---|---:|---:|---:|
| dừng sau giỏ đai sắt đầu tiên | 1,75 | 35 | 35 |
| dừng trước giỏ đai sắt đầu tiên | 0,875 | 17,5 | 14,875 |

Dòng thứ hai là $\tfrac14\cdot17+\tfrac18\cdot34+\tfrac18\cdot51=14{,}875$. Lần này lấy số giỏ nhân $20$ thì sai, vì giỏ nào được xếp cũng nặng $17$.

Hai quy tắc khác nhau ở đâu? Giả sử hai giỏ mây đã đầy. Có xếp giỏ thứ ba không? Theo quy tắc đầu thì đã biết ngay là có. Theo quy tắc sau thì phải tung đồng xu thứ ba rồi mới trả lời được, và thế là xem trước. Nói như câu chuyện thứ sáu, "Có xếp giỏ thứ ba không?" phải là câu hỏi mà chỉ cần nhìn hai giỏ đầu là trả lời được.

## Một quy tắc phải kiên nhẫn

Tối hôm sau, Alice muốn được nhiều hơn mức trung bình mà không xem trước. Quy tắc của cô là cứ xếp cho đến khi tổng cân nặng hơn $20$ lần số giỏ đúng ba ki-lô-gam. Nếu giỏ đầu là giỏ đai sắt thì tổng là $23=20+3$, và cô dừng ngay. Nếu là giỏ mây thì cô mới có $17$ và phải chờ vận may. Tiếp theo mà được hai giỏ đai sắt thì tổng là $17+23+23=63=3\cdot20+3$, và cô được dừng.

Việc sớm muộn gì cô cũng dừng được, với xác suất $1$, thì ta công nhận. Khi dừng, tổng luôn bằng $20N+3$, nên trung bình của nó là $20\cdot E[N]+3$. Nhưng đếm theo từng giỏ thì nó phải bằng $20\cdot E[N]$. Nếu $E[N]$ là một số hữu hạn thì hai điều ấy không thể cùng đúng. Hóa ra với quy tắc này, trung bình của $N$ là vô cực. Phần lớn các buổi tối cô xong sớm, nhưng có những buổi dài đến mức không trung bình hữu hạn nào gánh nổi. Vậy "mỗi giỏ $20$" còn cần một điều kiện nữa: số giỏ trung bình phải hữu hạn.

## Con đường đã đi

![Hình 6. Táo của hai người khách. Bên này thiếu hai giỏ, bên kia thừa hai giỏ.](figs/06-vi.svg)

Đến ngày hái táo, bác làm vườn đọc số trên các thẻ gỗ. Cây của Alice là cây cạnh giếng. Cây ấy cho bốn giỏ táo, mà ở chỗ bà đan giỏ chỉ có hai chiếc đang đợi cô. Cây của Oliver đứng ở cuối bờ tường, cho năm giỏ. Bà đã đan cho cậu bảy chiếc. Cả hai đều đặt theo đúng tấm thẻ, và cả hai đều sai hai giỏ. Oliver nhìn hai chiếc giỏ còn trống của mình, nhìn hai đống táo của Alice trên cỏ, rồi xách giỏ sang cho cô.

![Hình 7. Từ hai con số chưa biết đến ngày hái táo.](figs/07-vi.svg)

::: {.verse}
**Tầng kệ trong hầm**

| Bao nhiêu giỏ? Hỏi thẻ ngay.
| Nặng hay là nhẹ, xu quay sẽ tường.
| Trung bình tìm chẳng lạc đường:
| Bốn lần hai chục, giỏ thường, giỏ đai.
|
| Sắt làm lệch sáu, chưa tài,
| Cái cây sai quả oằn vai kệ này.
| Đóng cho chín giỏ thật dày,
| Hai trăm lẻ bảy, chất đầy chẳng sao.
|
| Nghỉ khi vừa xếp giỏ vào,
| Hai mươi mỗi giỏ, thế nào cũng nguyên.
| Ai nhìn trộm trước đồng tiền,
| Phép nhân hụt mất, đừng phiền trách xu.
:::

Bà bếp khen cái kệ rồi hỏi một thứ mà chưa ai có sẵn. Để vẽ hình 3, Alice đã phải gom năm mươi cân nặng khác nhau, mỗi cân nặng kèm xác suất của nó. "Thế tôi treo thêm tầng thứ hai thì sao?", bà hỏi. "Không có cách nào ngắn hơn để biết hết các xác suất của một tổng à?"

## Bí mật toán học

> **Tổng ngẫu nhiên.** Đây là tổng mà có bao nhiêu số hạng cũng là ngẫu nhiên. Cho $W_1,W_2,\dots$ độc lập, cùng phân phối, có trung bình $\mu$ và phương sai hữu hạn $\sigma^2$. Cho $N$ nhận các giá trị $0,1,2,\dots$, độc lập với các $W_i$, và $E[N^2]<\infty$. Với $S=W_1+\dots+W_N$ thì
> $$\begin{aligned}E[S]&=\mu\,E[N]\\ \operatorname{Var}(S)&=\sigma^2E[N]+\mu^2\operatorname{Var}(N)\end{aligned}$$
>
> **Đồng nhất thức Wald.** Dòng thứ nhất vẫn đúng khi $N$ phụ thuộc vào các $W_i$, miễn là $E[N]<\infty$ và với mỗi $i$, câu hỏi "$N\ge i$?" trả lời được từ $W_1,\dots,W_{i-1}$.

Ở đây $\mu$ đọc là muy, $\sigma^2$ đọc là xích-ma bình phương. Trong hầm nhà bếp, $W_i$ là cân nặng của giỏ thứ $i$, với $\mu=20$ và $\sigma^2=9$. Nếu $N=0$ thì tổng bằng $0$. Phần đầu suy từ quy tắc tháp và công thức phương sai toàn phần, với $E[S\mid N]=\mu N$ và $\operatorname{Var}(S\mid N)=\sigma^2N$.

Với đồng nhất thức Wald, ta đếm theo từng giỏ như trong truyện. "$N\ge i$" nghĩa là giỏ thứ $i$ được xếp. Lấy $W_i$ nhân với $1$ nếu giỏ ấy được xếp, với $0$ nếu không. Cộng tất cả lại thì được $S$. Giỏ thứ $i$ có được xếp hay không thì đã biết trước khi tung đồng xu của nó. Vì vậy thừa số ấy độc lập với $W_i$, và số hạng có trung bình $\mu P(N\ge i)$. Các xác suất $P(N\ge1)$, $P(N\ge2)$ và cứ thế cộng lại bằng $E[N]$ (Chương 4), giống như $1+\tfrac12+\tfrac14=1{,}75$ ở trên. Vì phải cộng vô hạn trung bình nên mới cần $E[N]<\infty$.

Công thức phương sai thì không đúng cho loại quy tắc này. Với quy tắc nghỉ sau giỏ đai sắt, bốn dãy cho phương sai $170{,}75$, còn công thức lại ra $290{,}75$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hỏi số giỏ trước | Hai mươi cây xếp theo số giỏ | $E[S\mid N]=20N$ |
| Trung bình của tổng | 4 lần 20 | Dùng được khi cân nặng không phụ thuộc số giỏ |
| Hai độ phân tán | 36 và 2200 | Thấy chỗ không chắc từ đâu ra |
| Nghỉ sau giỏ đai sắt | Bốn dãy, 1,75 và 35 | Số giỏ được phép phụ thuộc vào những gì đã xếp |
| Xem trước | Mệt khi chưa đụng vào giỏ đai sắt | Khi nào "mỗi giỏ $20$" là sai |
| Trung bình hữu hạn | Dừng ở $20N+3$ | Một điều kiện dễ bị quên |

## Thử nghĩ xem

1. Bạn gieo một con xúc xắc, mặt ra mấy thì gieo tiếp bấy nhiêu con. Trung bình và độ lệch chuẩn của tổng ở lượt thứ hai là bao nhiêu? Phương sai của một con xúc xắc là $35/12$.
2. Ở một làng, số con trong một gia đình có trung bình là $2$, và mỗi đứa trẻ là con gái với xác suất $1/2$, độc lập với mọi thứ khác. Trung bình mỗi nhà có mấy con gái? Ở làng bên, nhà nào cũng thôi sinh sau khi có con gái đầu lòng. Trung bình mỗi nhà ở đó có mấy con?
3. Oliver đề nghị: "Ta xếp ba giỏ, nếu giỏ cuối là giỏ đai sắt thì bỏ ra." Với những giỏ còn lại trên kệ, mỗi giỏ trung bình $20$ có đúng không?

::: {.answers}
**Lời giải.** 1. Trung bình là $3{,}5\cdot3{,}5=12{,}25$. Phương sai là $\tfrac{35}{12}\cdot3{,}5+3{,}5^2\cdot\tfrac{35}{12}=\tfrac{735}{16}\approx45{,}9$, độ lệch chuẩn khoảng $6{,}8$. 2. Ở làng đầu là $\tfrac12\cdot2=1$ con gái. Ở làng bên, nhà nào cuối cùng cũng có đúng một con gái. Quy tắc này không xem trước, nên $1=\tfrac12E[N]$. Trung bình mỗi nhà có $2$ con, nếu không ai thôi sớm hơn và trung bình là hữu hạn. 3. Không. Giỏ thứ ba có ở lại hay không là do chính đồng xu của nó. Trên kệ có $2$ hoặc $3$ giỏ, trung bình $2{,}5$, còn cân nặng trung bình là $40+\tfrac12\cdot17=48{,}5$ chứ không phải $50$.
:::

## Ghi chú lịch sử

**Biết đủ thì dừng.** Trong Thế chiến thứ hai, các nhà máy muốn kiểm tra hàng với ít mẫu hơn. Trước đó người ta thường định sẵn số mẫu từ đầu. Abraham Wald, nhà toán học quê ở Kolozsvár, nay là Cluj ở Romania, sang Hoa Kỳ và xây dựng những phép kiểm tra mà sau mỗi món hàng lại quyết định dừng hay đi tiếp. Khi ấy số mẫu là ngẫu nhiên và phụ thuộc vào những gì đã thấy, giống như số giỏ khi phải nghỉ sau giỏ đai sắt. Vì thế ông cần đến trung bình của một tổng mà số lượng số hạng cũng ngẫu nhiên. Năm 1950, Ấn Độ mời ông sang giảng về thống kê. Ông và vợ mất ở đó trong một tai nạn máy bay.

*Nguồn: MacTutor History of Mathematics Archive, "Abraham Wald"; Encyclopedia of Mathematics, "Wald identity".*
