---
title: Bản đồ của con đường vô tận
form: 2
quote: "Việc của tôi là đứng ở chỗ bản đồ sai một độ. Nhờ thế mà tôi được đi ngắm gần khắp nước."
by: "Lá cờ đỏ, trên xe đạp của Oliver"
---

Đơn đặt hàng viết trên một dải giấy, dài đến mức phải gửi làm mười hai bưu kiện. Mười một kiện đã đến, kiện cuối còn trên đường. Người gửi là một xứ sở chỉ có đúng một con đường. Con đường bắt đầu ở dặm số $0$, chạy thẳng mãi và không có điểm cuối. Dân ở đó không thích tốn giấy cho thứ gì ngắn ngủi.

Họ muốn có một cỗ máy cho biết nhiệt độ ở từng dặm đường. Ông Ascoli làm một cỗ, rồi một cỗ tốt hơn, cứ thế mãi. Sai số của các máy thì dễ tả. Ở dặm $x$, bản đồ số $n$ sai $\frac xn$ độ. Chẳng hạn, bản đồ số $10$ đúng hoàn toàn ở đầu đường, sai nửa độ ở dặm $5$ và sai tròn một độ ở dặm $10$.

"Sai đến một độ thì nhiều quá", ông Ascoli nói, rồi cử cậu bé Oliver đạp xe đi tìm chỗ bản đồ sai một độ để cắm vào đó một lá cờ đỏ. Mỗi ngày Oliver đạp được $20$ dặm. Mỗi ngày ông Ascoli làm được $30$ bản đồ và gửi hết theo cho cậu. Chỗ mà Oliver đang tìm nằm ở dặm $10$ theo bản đồ số $10$, ở dặm $30$ theo bản đồ số $30$, và ở dặm $60$ theo bản đồ số $60$. Ông Ascoli làm càng nhanh thì chỗ ấy chạy càng nhanh.

Nếu trên đường lúc nào cũng có một chỗ bản đồ sai nhiều, ta có phải vứt hết những bản đồ này không?

![Hình 1. Oliver vào chiều tối ngày thứ hai, sắp tới dặm 40. Lúc này bản đồ số 60 đã tới, nên lá cờ đỏ phải cắm ở dặm 60.](figs/01-vi.svg)

::: {.verse}
**Oliver đuổi theo chỗ sai**

| Đạp từ mờ sáng đến trưa,
| Tìm nơi sai một độ, chưa thấy đâu.
| Đến nơi gặp bác chăn trâu
| Bảo rằng chỗ ấy từ lâu dời rồi.
|
| Bản đồ mới đến tay tôi,
| Chỗ sai lại chạy xa xôi dặm dài.
| Gặp dê, gặp vịt, gặp nai,
| Gặp bà thổi sáo, gặp hai ông già.
|
| Gặp ai cũng hỏi gần xa:
| Chỗ sai một độ vừa qua lối nào?
:::

## Chẳng ai đi hết con đường

Ông Ascoli xét theo chiếu chỉ thứ hai của nhà vua trong truyện 12.2: một con số chung cho mọi số đưa vào, không thì thôi. Ông tìm sai số lớn nhất trên cả con đường và không thấy, vì $\frac xn$ cứ lớn mãi, mức nào rồi cũng vượt. Thế là ông vớ lấy một cái thùng và bắt đầu ném bản đồ vào.

Đến chiều tối hôm thứ ba, sau ba ngày đạp xe, Oliver về tới, mũi cháy nắng, và ngăn ông lại. Dọc đường cậu đã gặp rất nhiều người, và không ai trong số họ đi đến cuối đường. Bác bán bánh mì đánh xe từ dặm $2$ đến dặm $9$. Một người bán hàng rong đi bộ đến dặm $100$ rồi quay về. Ai cũng chỉ cần bản đồ cho một đoạn đường có dặm đầu và dặm cuối. Cô bé Alice tính thử cho hai đoạn như thế.

| Bản đồ | Sai một độ ở | Sai số lớn nhất đến dặm 10 | Sai số lớn nhất đến dặm 100 | Sai số lớn nhất trên cả con đường |
|---:|---:|---:|---:|---|
| 10 | dặm 10 | 1 độ | 10 độ | không có mức nào chặn |
| 100 | dặm 100 | 0,1 độ | 1 độ | không có mức nào chặn |
| 1000 | dặm 1000 | 0,01 độ | 0,1 độ | không có mức nào chặn |

Ở cột thứ ba, sai số tiến về $0$, ở cột thứ tư cũng vậy. Người bán hàng rong phải chờ bản đồ có số lớn hơn so với bác bán bánh mì, nhưng rồi cũng có. Oliver nói đúng, và ông Ascoli lại nhặt các bản đồ ra khỏi thùng.

![Hình 2. Sai số của các bản đồ 10, 20, 50 và 100. Đường nào sớm muộn cũng chạm mức một độ. Còn trên đoạn màu xám đến dặm 10 thì tất cả cùng hạ xuống 0.](figs/02-vi.svg)

## Ba viên thanh tra

Thế là có ba cách kiểm tra một dãy máy. Viên thanh tra thứ nhất chọn từng số đưa vào riêng lẻ, như các tờ phiếu trong truyện 12.1. Viên thứ ba đòi một con số chung cho toàn bộ kho số đưa vào. Đứng giữa hai người là một viên thanh tra mới. Ông này chọn một đoạn và đòi một con số chung cho cả đoạn ấy.

Nếu các thứ đưa vào không nằm trên một con đường thì đoạn là gì? Chương 5 đã có sẵn từ để gọi. Một tập là compact nếu hễ phủ nó bằng những tấm thảm mở thì luôn chọn ra được hữu hạn tấm mà vẫn phủ kín. Trên một con đường, khúc nào kể cả hai đầu mút cũng compact. Con đường vô tận thì không. Cứ trải một tấm thảm từ đầu đường đến dặm $1$, một tấm đến dặm $2$, một tấm đến dặm $3$, cứ thế mãi. Tất cả các tấm phủ kín con đường, nhưng hữu hạn tấm thì đến một chỗ nào đó là hết. Vậy viên thanh tra thứ hai được chọn một tập compact $K$ tùy ý gồm các số đưa vào. Một dãy hàm số **hội tụ compact** đến $f$ nếu trên mỗi tập compact $K$, độ lệch lớn nhất giữa $f_n$ và $f$ tiến về $0$.

![Hình 3. Mỗi viên thanh tra nhìn vào đâu: từng số riêng lẻ, trọn một đoạn, hoặc tất cả.](figs/03-vi.svg)

| Dãy máy | Giới hạn | Ở từng số riêng lẻ | Trên mỗi đoạn compact | Trên toàn bộ |
|---|---|:---:|:---:|:---:|
| ngọn núi ở truyện 12.2 | 0 | có | không | không |
| $\frac xn$ trên con đường vô tận | 0 | có | có | không |
| $\frac{\sin x}n$ trên con đường vô tận | 0 | có | có | có |

Ở hàng cuối, $\sin x$ lên xuống giữa $-1$ và $1$ suốt dọc đường, nên máy số $n$ không ở đâu sai quá $\frac1n$. Ngọn núi thì không qua nổi viên thanh tra thứ hai, vì ông ta có thể chọn trọn một ngày từ nửa đêm đến nửa đêm, mà trong cả ngày ấy thì núi vẫn cao đúng $1$. Dãy nào qua được viên thứ ba thì cũng qua được viên thứ hai, và dãy nào qua được viên thứ hai thì cũng qua được viên thứ nhất, vì một số đưa vào riêng lẻ cũng là một tập compact. Nếu toàn bộ các số đưa vào làm thành một tập compact, viên thứ hai có thể chọn luôn tất cả, và khi ấy ông ta nghiêm ngang viên thứ ba.

Viên thanh tra thứ hai vẫn giữ được tính liên tục. Trên mỗi đoạn, dãy hội tụ đều, nên theo cách đi qua ba tấm ván, giới hạn không nhảy ở đó. Chỗ nào trên đường cũng nằm lọt bên trong một đoạn, hai phía vẫn còn đất, nên giới hạn không nhảy ở đâu cả.

## Cánh cổng thay cho chiếc thước

Đến giờ viên thanh tra nào cũng mang theo thước, vì "sai một độ" là khoảng cách giữa hai câu trả lời. Nhưng đây là Topolia. Có những cỗ máy mà câu trả lời nằm ở một vùng đất chẳng ai có thước, chỉ có danh sách các tập mở. Liệu ta còn nói được rằng hai cỗ máy như thế ở gần nhau không?

Ông Ascoli rút trong túi ra một loại phiếu mới. Phiếu cũ ghi phép thử ở từng số đưa vào: câu trả lời ở $x$ phải nằm trong tập mở $U$. Phiếu mới ghi phép thử cho cả một tập compact $K$: mọi câu trả lời trên $K$ phải nằm trong $U$. Vẽ ra thì đó là một cánh cổng. Cổng dựng trên đoạn $K$, lòng cổng là $U$, và đồ thị phải chui qua mà không chạm vào thanh trên hay thanh dưới.

![Hình 4. Cánh cổng dựng trên đoạn K với lòng cổng U. Đồ thị màu xanh chui lọt. Đồ thị màu cam nằm trong lòng cổng ở hai đầu K, nhưng ở quãng giữa lại vọt ra ngoài.](figs/04-vi.svg)

Tập mọi cỗ máy liên tục chui lọt cánh cổng này được viết là $V(K,U)$. Một tờ phiếu có thể ghi nhiều cổng, nhưng vẫn chỉ hữu hạn cổng. Tô pô có được theo cách này gọi là **tô pô compact-mở**, vì mỗi cổng có một tập compact nằm dưới và một tập mở nằm bên cạnh. Trong đó không hề nhắc đến khoảng cách.

## Vì sao đoạn dưới cổng phải compact

Xét dãy $\frac1x-\frac1n$ cho các dặm $x$ từ $1$ trở đi. Dãy này hội tụ đến $\frac1x$ theo cách nghiêm ngặt nhất, vì ở dặm nào độ lệch cũng là $\frac1n$. Bây giờ ta dựng một cánh cổng trái luật: "trên cả con đường từ dặm $1$ trở đi, câu trả lời phải lớn hơn $0$". Máy $\frac1x$ chui lọt. Máy số $100$ của dãy thì không, vì ở dặm $200$ máy đáp $\frac1{200}-\frac1{100}=-\frac1{200}$. Máy số $n$ cũng hỏng như vậy ở dặm $2n$. Cánh cổng này đuổi đi một dãy máy mà ngay cả nhà vua cũng hài lòng.

![Hình 5. Đường cong 1/x luôn ở phía trên 0, nhưng khoảng hở bên dưới hẹp dần đến mức không còn gì. Đến dặm 10 thì dải xám cao 1/10 vẫn nằm vừa bên dưới. Máy số 5 của dãy là chính đường cong ấy hạ xuống một phần năm, và sau dặm 5 thì xuống dưới 0.](figs/05-vi.svg)

Trên đoạn từ $1$ đến $10$ thì không thể xảy ra chuyện ấy. Ở đó $\frac1x$ có giá trị nhỏ nhất là $\frac1{10}$. Bên dưới đồ thị có một khoảng hở, và từ máy số $11$ trở đi, cả dãy đều chui lọt.

Đó là chỗ tính compact có ích, và không riêng gì với $\frac1x$. Cho một đồ thị liên tục bất kỳ chui qua cánh cổng dựng trên một tập compact $K$. Ở mỗi số đưa vào, đồ thị cách thanh trên và thanh dưới một khoảng hở. Đồ thị không nhảy, nên trên một tấm thảm nhỏ quanh số ấy vẫn còn ít nhất một nửa khoảng hở. Hữu hạn tấm thảm như thế phủ kín $K$, và khoảng hở nhỏ nhất trong hữu hạn khoảng hở ấy dùng được cho mọi chỗ trên $K$.

## Hai cách mô tả, một tô pô

Bây giờ giả sử các câu trả lời có thước đo. Khi đó ta có hai cách nói thế nào là gần nhau: độ lệch lớn nhất trên $K$, hoặc các cánh cổng. **Hai cách ấy cho cùng những tập mở.** Một nửa thì ta vừa thấy. Đồ thị chui lọt cổng còn thừa một khoảng hở, nên cỗ máy nào lệch ít hơn khoảng hở ấy cũng chui lọt.

Với nửa còn lại, Alice phải dựng những cánh cổng buộc độ lệch phải nhỏ. Cô lấy mười dặm đường và muốn rằng máy nào lọt hết các cổng thì sai chưa đến một độ so với nhiệt độ thật. Cô cắt đoạn đường thành những khúc ngắn sao cho trên mỗi khúc, nhiệt độ nằm gọn trong một ô cửa cao một độ, rồi biến mỗi ô cửa thành một cánh cổng.

![Hình 6. Mười dặm chia thành sáu khúc, mỗi khúc có một ô cửa cao một độ. Đồ thị nào chui lọt cả sáu cổng thì không ở đâu sai đến một độ.](figs/06-vi.svg)

Nếu một cỗ máy lọt hết các cổng thì ở mỗi dặm, câu trả lời của máy và nhiệt độ thật cùng nằm trong một ô cửa. Thế thì chúng lệch nhau chưa đến một độ. Ở đây sáu cổng là đủ, còn với nhiệt độ liên tục bất kỳ trên tập compact bất kỳ thì hữu hạn cổng là đủ. Vẫn là quy tắc về những tấm thảm: quanh mỗi dặm có một tấm thảm mà trên đó nhiệt độ nằm gọn trong một ô cửa, và hữu hạn tấm phủ kín $K$.

Định lý này còn cho thêm một điều bất ngờ. Các cánh cổng không biết ta đang dùng thước nào. Ở Chương 10, người ta cắt một chiếc thước dài ở mức $1$, và thước ngắn vẫn cho cùng những tập mở như thước dài. Khi ấy các cánh cổng cũng y hệt nhau. Vì thế, theo thước này một dãy máy tới đích trên mọi đoạn compact thì theo thước kia cũng vậy.

## Thư viện có ba cỗ máy

Cánh cổng được làm ra cho những vùng đất không có thước, vậy mà đến giờ ta chưa dùng ở vùng nào như thế. Vùng đất nhỏ nhất thuộc loại ấy có một thư viện viết vừa trên tấm bưu thiếp. Ở đó chỉ có hai điểm $a$ và $b$, với các tập mở là $\varnothing$, $\{a\}$ và $\{a,b\}$. Nếu có thước, $a$ và $b$ sẽ cách nhau một khoảng, và mỗi điểm sẽ có một lân cận nhỏ không chứa điểm kia. Nhưng ở đây, lân cận nào của $b$ cũng chứa $a$.

Một cỗ máy nhận $a$ hoặc $b$, và đáp $a$ hoặc $b$. Máy A luôn đáp $a$, máy B luôn đáp $b$, còn máy I trả lại đúng thứ vừa nhận. Khi nào thì một máy như thế liên tục? Không có thước, ta dùng phép thử của truyện 2.1: với mỗi tập mở gồm các câu trả lời, những điểm được đáp vào trong đó phải họp thành một tập mở. Với $\varnothing$ và $\{a,b\}$ thì lúc nào cũng đúng. Chỉ còn phải xét tập mở $\{a\}$.

| Máy | Đáp cho $a$ | Đáp cho $b$ | Những điểm được đáp $a$ | Liên tục? |
|---|:---:|:---:|:---:|---|
| A | $a$ | $a$ | $\{a,b\}$, mở | có |
| I | $a$ | $b$ | $\{a\}$, mở | có |
| B | $b$ | $b$ | $\varnothing$, mở | có |
| máy đổi chỗ | $b$ | $a$ | $\{b\}$, không mở | không |

Thư viện có ba cỗ máy. Cổng "$a$ phải được đáp $a$" cho A và I đi qua. Cổng "$b$ phải được đáp $a$" chỉ cho A đi qua, cổng đòi cả hai điều ấy cũng vậy. Cổng có lòng cổng $\{a,b\}$ cho tất cả đi qua, còn cổng có lòng cổng $\varnothing$ thì không cho máy nào. Ngoài ra không còn cổng nào khác, và các tập mở của thư viện là $\varnothing$, $\{A\}$, $\{A,I\}$ và $\{A,I,B\}$.

![Hình 7. Toàn bộ thư viện của vùng đất có hai điểm. Mỗi khung là một tập mở. Tập rỗng cũng mở, nhưng trong đó không có gì để vẽ. Tập mở duy nhất có B thì chứa cả ba máy.](figs/07-vi.svg)

Ta đã có khái niệm gần và xa giữa các cỗ máy mà không dùng đến con số nào.

Các kỹ sư làm việc đúng theo lối của viên thanh tra thứ hai. Hàm số $e^x$, dùng để mô tả sự tăng trưởng, hay được thay bằng tổng $1+x+\frac{x^2}2+\frac{x^3}6$, vân vân, cắt ở một chỗ nào đó. Nếu cắt sau $x^{10}$, sai số nhỏ hơn $0{,}00000003$ với mọi $x$ từ $0$ đến $1$. Cũng tổng ấy, ở $x=10$ sai khoảng $9184$. Lấy thêm các số hạng đến $x^{30}$ thì sai số ở $10$ còn khoảng $0{,}002$, nhưng ở $100$ thì vẫn khổng lồ. Đoạn nào cũng có một tổng đủ tốt, và không tổng nào tốt cho cả trục số. Vì vậy một cuốn sổ tay kỹ thuật trung thực luôn ghi cạnh mỗi công thức đoạn mà công thức ấy dùng được.

## Con đường đã đi

![Hình 8. Từ chỗ sai cứ chạy xa đến một tô pô không cần thước.](figs/08-vi.svg)

Ông Ascoli mua một con dấu cao su. Từ hôm đó, bản đồ nào của con đường vô tận cũng mang dòng chữ "Xin cho biết quý khách đi đoạn nào". Xứ sở ấy trả tiền ngay theo chuyến thư sau, tuy tờ tiền cũng đến thành từng khúc.

::: {.verse}
**Ba viên thanh tra**

| Ông đầu xem điểm rồi đi,
| Một hai điểm lẻ, còn gì nữa đâu.
| Ông ba muốn ngắm thật lâu
| Cả con đường ấy, bạc đầu chưa thôi.
|
| Ông hai một khúc đủ rồi,
| Dựng lên cái cổng, ông ngồi ông xem.
| Đường cong lọt cổng êm êm,
| Khỏi đo, khỏi đếm, ai thèm thước chi.
:::

Bây giờ ta nói được rằng cả một cỗ máy nằm trong một tập mở, hệt như nói về một điểm trên đường. Oliver nhìn cỗ máy đang cầm trên tay, rồi nhìn khe của cỗ máy bên cạnh. Nếu một cỗ máy là một điểm, liệu có thể nhét nó vào khe của một cỗ máy khác không?

## Bí mật toán học

> **Định nghĩa.** Cho $X$ và $Y$ là các không gian tô pô. Với $K\subseteq X$ compact và $U\subseteq Y$ mở, đặt $V(K,U)=\{f\in C(X,Y) : f(K)\subseteq U\}$. **Tô pô compact-mở** trên $C(X,Y)$ là tô pô nhận các tập này làm tiền cơ sở.
>
> **Định nghĩa.** Cho $(Y,d)$ là không gian metric. Trong tô pô **hội tụ compact**, các tập $\{g : \sup_{x\in K}d(f(x),g(x))<\varepsilon\}$ với $K$ compact và $\varepsilon>0$ làm thành một cơ sở lân cận của $f$.
>
> **Định lý.** Nếu $Y$ là không gian metric thì hai tô pô này trên $C(X,Y)$ trùng nhau.
>
> **So sánh.** Trên $C(X,Y)$, tô pô hội tụ điểm nằm trong tô pô hội tụ compact, và tô pô này nằm trong tô pô của metric đều. Nếu $X$ compact thì hai tô pô sau trùng nhau. Nếu $X$ rời rạc thì hai tô pô đầu trùng nhau.
>
> **Mệnh đề.** Nếu $Y$ là không gian Hausdorff thì $C(X,Y)$ cũng vậy. Nếu $X$ compact địa phương và các hàm số liên tục $f_n$ hội tụ compact đến $f$ thì $f$ liên tục.

Cách đọc các ký hiệu: $f(K)\subseteq U$ nói rằng mọi câu trả lời trên $K$ đều nằm trong $U$. Cánh cổng dựng trên một số duy nhất, $V(\{x\},U)$, chính là tờ phiếu cũ với một phép thử. Tiền cơ sở là kho các cánh cổng lẻ, từ đó người ta soạn ra các tờ phiếu. Cơ sở lân cận của $f$ là một họ lân cận của $f$ sao cho lân cận nào của $f$ cũng chứa một lân cận trong họ. Không gian rời rạc là không gian mà mỗi điểm đứng riêng đã là một tập mở. Hausdorff nghĩa là hai điểm khác nhau có hai lân cận không chung điểm nào (Chương 6). Compact địa phương nghĩa là quanh mỗi điểm có một tập compact chứa trọn một lân cận của điểm ấy (Chương 5).

Chứng minh của định lý chính là cách làm trong truyện, chỉ thêm một bước: với mỗi khúc, ta lấy bao đóng của khúc ấy rồi giữ phần nằm trong $K$, để khúc trở thành compact và được phép mang một cánh cổng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hội tụ compact | Đoạn đường nào cũng có bản đồ tốt | Chấp nhận những dãy không bao giờ tốt ở mọi nơi cùng một lúc |
| Cánh cổng $V(K,U)$ | Đồ thị chui qua lòng cổng dựng trên $K$ | So sánh các cỗ máy mà không cần thước |
| Đoạn dưới cổng compact | Có giá trị nhỏ nhất nên có khoảng hở | Bảo đảm máy ở gần cũng chui lọt |
| Hai cách mô tả | Sáu ô cửa dọc mười dặm đường | Đổi qua lại giữa khoảng cách và tập mở |
| Thư viện hữu hạn | Ba cỗ máy, bốn tập mở | Tự tay kiểm tra một định nghĩa |

## Thử nghĩ xem

1. Xứ sở nọ xây một bức tường ở dặm $500$, và con đường kết thúc ở đó. Bây giờ những viên thanh tra nào hài lòng với dãy $\frac xn$?
2. Vì sao trong tô pô compact-mở, mỗi tờ phiếu chỉ được ghi hữu hạn cổng? Hãy thử dãy $\frac xn$ với một cổng cho mỗi dặm $1$, $2$, $3$, vân vân.
3. Trong thư viện có ba cỗ máy, dãy I, I, I, lặp mãi như thế, hội tụ đến I. Dãy ấy có hội tụ đến một cỗ máy nào khác nữa không?

::: {.answers}
**Lời giải.** 1. Cả ba. Sai số lớn nhất trên cả con đường bây giờ là $\frac{500}n$ độ và tiến về $0$. Khi có đủ hai đầu mút, cả con đường là compact, nên viên thứ hai và viên thứ ba đòi hỏi như nhau. 2. Nếu được ghi vô hạn cổng, người ta có thể viết một tờ phiếu mà không máy nào của dãy qua nổi. Chẳng hạn, cổng ở dặm $k$ đòi câu trả lời nằm giữa $-\frac1k$ và $\frac1k$. Máy $0$ đi qua. Máy số $n$ đáp $\frac nn=1$ ở dặm $n$, không nhỏ hơn $\frac1n$. Máy nào cũng hỏng ở một chỗ nào đó, dù trên mỗi đoạn đường các bản đồ vẫn ngày càng tốt. 3. Có, dãy ấy còn hội tụ đến B. Tập mở duy nhất chứa B là cả thư viện, mà I nằm trong đó. Ở đây một dãy có thể có hai giới hạn vì vùng đất $\{a,b\}$ không phải là không gian Hausdorff.
:::

## Ghi chú lịch sử

**Khoảng cách giữa bất cứ thứ gì.** Hồi đi học, Maurice Fréchet có thầy dạy toán là Jacques Hadamard. Về sau thầy vẫn gửi bài toán qua thư và chữa bài nghiêm đến mức cậu học trò lúc nào cũng sợ mình không giải được. Trong luận án nộp ngày 2 tháng 4 năm 1906, Fréchet nghiên cứu những phép toán áp dụng được cho mọi loại đối tượng: điểm, đường thẳng, hàm số, con số, mặt cong. Để làm việc ấy ông đưa ra những không gian mà giữa hai đối tượng bất kỳ đều có khoảng cách. Tên gọi không gian metric thì có sau, do Hausdorff đặt. Trong một không gian như thế, cả một hàm số là một điểm, giống như ở thư viện của ông Ascoli. Truyện này đã đi thêm một bước và cất chiếc thước đi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Maurice René Fréchet", MacTutor History of Mathematics Archive.*
