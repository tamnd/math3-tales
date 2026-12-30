---
title: Mỗi ngôi nhà một danh sách màu xám
form: 2
quote: "Đồng nghiệp của tôi được cử đến tận cuối đường bên kia. Chúng tôi gặp nhau trước cùng một cửa nhà. Chuyện này xin miễn bàn."
by: "Một người đưa thư, trong báo cáo cuối ngày"
---

Trả lại người gửi cũng không được, vì phong bì chẳng ghi ai gửi. Ông Edmund đặt lá thư lên bàn bác Victor rồi lau trán. Một trăm linh bốn bậc thang! Mà làm trưởng bưu cục ba mươi năm, ông chưa gặp chuyện nào như thế. Ba ô vuông tô màu: đen, xám vừa, trắng. Ngoài ra không một chữ.

Giáo sư Abel ngắm lá thư, có vẻ rất thích thú. Ông nói ở Topolia có hai bức tranh vẽ đường Ven Hồ, cả hai đều của bác Victor, và cả hai đang treo ở bưu cục. Có lẽ nên bắt đầu từ đó.

Chỉ biết sắc độ của một ngôi nhà trong vài bức tranh thì có tìm ra ngôi nhà ấy được không?

## Hai bức tranh, một con đường

Đường Ven Hồ bắt đầu ở nhà gác cổng, chạy một vòng quanh hồ rồi dừng trước một bức tường cao. Sau bức tường lại chính là nhà gác cổng, nhưng không ai trèo qua tường được, nên hai đầu đường cách nhau xa đến hết mức. Ta cho mỗi ngôi nhà một số $t$: nhà gác cổng là $0$, giữa đường là $\frac12$, rồi các số cứ lớn dần đến bức tường, chỗ đáng lẽ là số $1$. Riêng chỗ $1$ thì không thuộc con đường.

Ở đây, **bức tranh** bao giờ cũng là tranh không có chỗ gợn. Mỗi chỗ có một **sắc độ** từ $0$ là đen đến $1$ là trắng, và những chỗ gần nhau trên đường thì có sắc độ gần nhau. Trong bức thứ nhất của bác Victor, nhà gác cổng màu trắng. Từ đó con đường sẫm dần, đến giữa đường thì đen, rồi trắng trở lại. Trong bức thứ hai, con đường bắt đầu ở màu xám vừa, sáng lên đến trắng, tối xuống đến đen, rồi về lại màu xám. Các số trong bảng được làm tròn đến hai chữ số.

| Nhà | 0 | 1/8 | 1/4 | 3/8 | 1/2 | 5/8 | 3/4 | 7/8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bức 1 | 1 | 0,85 | 0,5 | 0,15 | 0 | 0,15 | 0,5 | 0,85 |
| Bức 2 | 0,5 | 0,85 | 1 | 0,85 | 0,5 | 0,15 | 0 | 0,15 |

Chỉ có bức thứ nhất thì chưa tìm được nhà. Nhà $\frac18$ và nhà $\frac78$ đều có sắc độ $0{,}85$. Nhưng bức thứ hai phân biệt được hai nhà ấy, và cặp nào bức thứ nhất còn để lẫn thì bức thứ hai cũng tách ra như vậy. Thế là mỗi nhà có một danh sách gồm hai sắc độ, và không có hai nhà nào chung danh sách. Ta gọi danh sách ấy là **địa chỉ** của ngôi nhà.

![Hình 1. Đường Ven Hồ kéo thẳng ra, trong hai bức tranh. Vòng tròn ở đầu bên phải để rỗng, vì bức tường không thuộc con đường.](figs/01-vi.svg)

Oliver thấy thế là xong. Nhà khác nhau, danh sách khác nhau, bưu cục được cứu. Ô vuông thứ ba trên phong bì chắc là vẽ nhầm, hoặc vẽ cho đẹp.

## Hai người đưa thư trước một cửa nhà

Ông Edmund tính cẩn thận, ông muốn thử đã. Ông viết hai lá thư. Lá thứ nhất có địa chỉ $1$ và $0{,}5$, tức là nhà gác cổng. Lá thứ hai có địa chỉ $0{,}999$ và $0{,}469$, tức là một ngôi nhà sát bức tường, ở $t=0{,}99$. Hai người đưa thư cùng xuất phát, tay này cầm thư, tay kia cầm bản sao nhỏ của hai bức tranh. Mười lăm phút sau, cả hai cùng đứng trước cửa nhà gác cổng và ngả mũ chào nhau.

"Họ nhìn nhầm à?" ông Edmund hỏi.

"Họ nhìn đúng," giáo sư nói. "Tại danh sách dở."

Không con mắt nào phân biệt được sắc độ $1$ với sắc độ $0{,}999$, mà trên một phong bì nhỏ thì $0{,}5$ và $0{,}469$ trông cũng như nhau. Các màu xám gần như trùng nhau, còn hai ngôi nhà thì cách nhau cả con đường.

Càng về phía bức tường càng tệ. Hãy xem nhà $0{,}9$, rồi $0{,}99$, rồi $0{,}999$. Đi theo con đường thì chúng xa nhà gác cổng dần, xa đến hết mức. Danh sách của chúng lại càng lúc càng gần danh sách của nhà gác cổng.

| Nhà | Bức 1 | Bức 2 |
|---:|---:|---:|
| 0 | 1 | 0,5 |
| 0,9 | 0,905 | 0,206 |
| 0,99 | 0,999 | 0,469 |
| 0,999 | 1,000 | 0,497 |

Đặt sắc độ thứ nhất lên một trục, sắc độ thứ hai lên trục kia, thì mỗi nhà thành một điểm. Con đường hiện ra thành một cái vòng. Hai bức tranh đã uốn con đường đến mức đuôi gần chạm vào đầu, còn bức tường thì biến mất. Danh sách nào cũng khác nhau, vậy mà chúng vẫn nói sai về chuyện nhà nào gần nhà nào.

![Hình 2. Mỗi nhà là một điểm có hai sắc độ. Cuối đường tiến sát lại nhà gác cổng. Vòng tròn rỗng đánh dấu chỗ bị thiếu.](figs/02-vi.svg)

::: {.verse}
**Hai người đưa thư**

| Hai người đứng trước một nhà,
| Ai cầm thư cũng ngỡ là đúng nơi.
| Đem hai tờ giấy so chơi,
| Xám nào cũng giống, rối bời cả đôi.
| Con đường quanh nước xa xôi,
| Đầu này, đầu nọ, tường ngồi chắn ngang.
:::

## Bức tranh thứ ba

Giáo sư Abel nhờ bác Victor vẽ thêm một bức nữa. Nhà gác cổng phải đen, cả nửa đường phía bức tường phải trắng, và từ đen sang trắng không được có chỗ gợn. Bác Victor vẽ mất năm phút. Nói bằng số: sắc độ của nhà $t$ là $2t$ cho đến giữa đường, và từ đó trở đi là $1$.

Bây giờ nhà gác cổng có số $0$, còn các nhà $0{,}9$; $0{,}99$ và $0{,}999$ đều có số $1$. Ai đọc được sắc độ thứ ba nhỏ hơn $\frac12$ thì chỉ có thể đang ở một phần tư đầu của con đường, dù hai sắc độ kia đọc sai đến đâu. Bức tranh mới đã cắt cái vòng ra.

![Hình 3. Bức tranh thứ ba dọc theo con đường. Chỉ một phần tư đầu có sắc độ nhỏ hơn 1/2.](figs/03-vi.svg)

Còn lá thư? Đen, xám vừa, trắng là danh sách $0$; $0{,}5$; $1$. Trong bức thứ nhất, chỉ chỗ giữa đường mới đen, và hai sắc độ kia cũng khớp. Ông Edmund nhìn ra cửa sổ, nhìn xuống cầu thang, rồi ngồi phịch xuống ghế. Ngôi nhà ở giữa đường Ven Hồ chính là ngôi nhà họ đang ngồi. Ông đã mang thư lên tận nơi, cho đúng người nhận.

Trong phong bì là chiếc chìa khóa của một ngăn kéo. Chìa khóa đã nằm trên bàn này mấy hôm mà không ai buồn lấy, nên giáo sư đem gửi qua bưu điện. "Địa chỉ ghi đúng đấy chứ," ông nói.

## Bức tranh thứ ba làm được gì

Nhờ đâu mà một bức tranh giúp được ta? Nhờ bức tranh đen ở một chỗ $x$ và trắng ở mọi chỗ ta sợ nhầm với $x$. Gọi tập những chỗ ấy là $F$. Tập $F$ phải **đóng**: chỗ nào mà các điểm của $F$ đến gần bao nhiêu cũng được thì chỗ ấy cũng thuộc $F$. Nếu không, chính $x$ có thể là một chỗ như thế, và bức tranh đành phải nhảy ở đó.

Ta đòi điều này cho cả một thế giới. Xét một thế giới mà mỗi điểm riêng lẻ là một tập đóng, và với mỗi tập đóng $F$, mỗi điểm $x$ ở ngoài $F$, đều có một bức tranh có sắc độ $0$ tại $x$ và sắc độ $1$ trên cả $F$. Thế giới như vậy gọi là **hoàn toàn chính quy**.

Có những thế giới quá ít tranh. Trên con phố của Ann, Ben và Cora, tập mở nào có nhà ở trong thì cũng có nhà Ben, nên bức tranh nào cũng chỉ có một màu xám. Cả ba nhà nhận cùng một địa chỉ. Người đưa thư ở nhà cho khỏe.

Nhưng thế giới **chuẩn tắc** nào, tức là nơi hai tập đóng không có điểm chung luôn nằm trong hai tập mở không có điểm chung, thì cũng có đủ tranh. Một điểm riêng lẻ là một tập đóng, và bổ đề Urysohn cho một bức tranh giữa hai tập đóng. Theo chiều ngược lại, từ một bức tranh ta có các tập mở. Mọi chỗ đậm hơn $\frac13$ làm thành một tập mở quanh $x$, mọi chỗ nhạt hơn $\frac23$ làm thành một tập mở quanh $F$, và không chỗ nào nằm trong cả hai.

![Hình 4. Từ một bức tranh đến hai tập mở: đậm hơn 1/3 và nhạt hơn 2/3.](figs/04-vi.svg)

Vậy ta có một cái thang. Trong thế giới **Hausdorff**, hai điểm bất kỳ luôn nằm trong hai tập mở không có điểm chung. Trong thế giới **chính quy**, điều ấy đúng cho một điểm và một tập đóng. Ở hàng nào mỗi điểm riêng lẻ cũng là tập đóng, và có được một hàng thì có được mọi hàng ở trên.

| Thế giới | Tách cái gì | Bằng cái gì |
|---|---|---|
| Hausdorff | hai điểm | hai tập mở |
| Chính quy | một điểm và một tập đóng | hai tập mở |
| Hoàn toàn chính quy | một điểm và một tập đóng | một bức tranh |
| Chuẩn tắc | hai tập đóng | hai tập mở, và nhờ đó cả một bức tranh |

Ngày trước người ta đánh số các bậc này. Chính quy là $T_3$, chuẩn tắc là $T_4$, rồi người ta tìm ra một bậc nằm ở giữa. Bậc ấy tên là $T_{3\frac12}$ thật.

Các bậc này có khác nhau thật không? Có, nhưng ví dụ là những thế giới kỳ lạ. Có một thế giới chính quy mà bức tranh nào ở đó cũng chỉ có một màu xám, và việc dựng ra khó đến mức ta không làm ở đây. Còn muốn thấy một thế giới hoàn toàn chính quy mà không chuẩn tắc thì hãy đi xuống bãi biển.

## Bãi biển có những vùng thật hẹp

Coi bãi biển là một đường thẳng, còn đất liền nằm phía trên. Với một ngôi nhà trên đất liền, các vùng nhỏ quanh nhà vẫn như thường lệ, là những hình tròn nhỏ có nhà ở giữa. Nhưng một ngôi nhà nằm ngay trên bãi biển thì chỉ có những vùng nhỏ rất lạ: chính ngôi nhà, cùng với phần trong của một hình tròn chạm vào bãi biển đúng ở chỗ ấy. Vì thế, trong vùng của một nhà trên bãi, chỉ có đúng nhà ấy là nhà trên bãi. Thế giới này không chuẩn tắc, nhưng ở đây ta không chứng minh. Tuy vậy, nhà nào trên bãi cũng có bức tranh của mình.

Qua mỗi chỗ trên đất liền có đúng một đường tròn chạm bãi biển tại ngôi nhà. Sắc độ của chỗ ấy là bán kính $r$ của đường tròn này, nhưng nhiều nhất là $1$. Ngôi nhà nhận số $0$, còn mọi chỗ khác trên bãi biển nhận số $1$, vì không có đường tròn nào như thế đi qua chúng. Với ngôi nhà ở $0$, một chỗ cách sang bên $0{,}3$ và cao hơn bãi biển $0{,}1$ có

$$r=\frac{0{,}3^2+0{,}1^2}{2\cdot0{,}1}=0{,}5.$$

![Hình 5. Các vùng nhỏ của một ngôi nhà trên bãi biển là phần nằm trong các đường viền của bức tranh nhà ấy. Mọi nhà khác trên bãi biển đều trắng.](figs/05-vi.svg)

Vậy mỗi vùng nhỏ của ngôi nhà là phần nằm trong một đường viền của bức tranh. Vì sao không còn chỗ gợn thì xem ở cuối truyện, sau phần đọc ký hiệu.

## Tất cả các bức tranh cùng một lúc

Một địa chỉ tốt cần bao nhiêu bức tranh? Ở đường Ven Hồ, ba bức là đủ. Nói chung thì ta khỏi chọn, cứ lấy hết. Khi ấy địa chỉ của $x$ là danh sách các sắc độ của $x$ trong mọi bức tranh của thế giới này. Danh sách ấy dài vô hạn, vì ngay cả những bức chỉ có một màu xám cũng được tính.

Địa chỉ có một sắc độ là một điểm trên đoạn từ $0$ đến $1$. Có hai sắc độ thì là một điểm trong hình vuông, có ba thì là một điểm trong khối lập phương. Nếu có vô hạn sắc độ, ta vẫn cứ gọi là **khối lập phương**. Hai địa chỉ được coi là gần nhau khi chúng gần nhau ở hữu hạn sắc độ mà ai đó đã chọn, chọn thế nào cũng được.

Trong một thế giới hoàn toàn chính quy, địa chỉ này giữ được tất cả. Hai điểm $x$ và $y$ khác nhau có danh sách khác nhau, vì $\{y\}$ là tập đóng, nên có bức tranh bằng $0$ tại $x$ và bằng $1$ tại $y$. Chuyện gần xa cũng được giữ. Cho $U$ là một tập mở quanh $x$. Phần nằm ngoài $U$ là tập đóng, nên có bức tranh bằng $0$ tại $x$ và bằng $1$ ở ngoài $U$. Ai đọc được số nhỏ hơn $\frac12$ trong riêng bức này thì chắc chắn đang ở trong $U$. Mẹo ở đường Ven Hồ chính là thế. Khi ấy $U$ là nửa đầu của con đường, và sắc độ nhỏ hơn $\frac12$ còn đưa người đưa thư vào hẳn một phần tư đầu.

![Hình 6. Đường Ven Hồ trong khối lập phương có ba sắc độ. Sắc độ thứ ba nhấc cuối đường ra xa nhà gác cổng. Cái vòng xám dưới đáy là con đường khi chỉ có hai sắc độ đầu.](figs/06-vi.svg)

Vậy một thế giới như thế có một bản sao y hệt trong khối lập phương, chỉ có tên các điểm là đổi. Chiều ngược lại cũng đúng: mỗi phần của khối lập phương đều hoàn toàn chính quy. Các sắc độ trong danh sách vốn đã là những bức tranh, và chỉ cần ghép vài bức là được bức tranh ta cần.

Điện thoại tìm đường trong những tòa nhà lớn cũng nhờ ý này. Ở trong nhà khó bắt được tín hiệu vệ tinh, nhưng điện thoại bắt được nhiều máy phát sóng, máy mạnh máy yếu. Điện thoại đem danh sách này so với những danh sách mà trước đó có người đã đi ghi lại ở từng chỗ. Nếu hai chỗ xa nhau có danh sách gần giống nhau thì điện thoại cũng đến nhầm cửa nhà gác cổng. Thêm một máy phát nữa sẽ giúp được, nếu sóng của máy ấy mạnh ở chỗ này mà yếu ở chỗ kia.

## Con đường đã đi

![Hình 7. Con đường từ hai bức tranh đến một thế giới nằm trong khối lập phương.](figs/07-vi.svg)

::: {.verse}
**Địa chỉ**

| Nhà tôi không số, không tên,
| Treo tranh đủ bức, nhìn lên từng màu.
| Bức này đen tựa đêm sâu,
| Bức kia trắng tựa tuyết đầu mùa đông.
| Ghép thêm màu xám là xong,
| Cầm danh sách ấy, thong dong tới nhà.
:::

Bác Victor tra chìa vào ngăn kéo. Cây thước của Oliver nằm trong đó, sạch bong. Bác cầm lên, ngắm một lúc, rồi dùng thước khuấy tách trà. Xong bác dồn hết mọi thứ lại trên chiếc bàn lớn: chồng phim trong, các lớp màu của bức tranh núi, sáu cây cọ, chiếc phong bì. Alice kéo ghế lại gần. Sau năm câu chuyện, nếu được sờ vào mọi thứ trên bàn, ta sẽ tìm thấy gì?

## Bí mật toán học

> **Không gian hoàn toàn chính quy.** Không gian $X$ gọi là hoàn toàn chính quy nếu mỗi tập $\{x\}$ là tập đóng, và nếu với mỗi tập đóng $F$ và mỗi điểm $x\notin F$ có một hàm liên tục $f:X\to[0,1]$ sao cho
>
> $$f(x)=0\qquad\text{và}\qquad f(y)=1\ \text{ với mọi }y\in F.$$
>
> Mọi không gian chuẩn tắc đều hoàn toàn chính quy, và mọi không gian hoàn toàn chính quy đều chính quy.
>
> **Nhúng vào khối lập phương.** Một không gian là hoàn toàn chính quy khi và chỉ khi không gian ấy đồng phôi với một không gian con của một khối lập phương $[0,1]^J$.

Cách đọc các ký hiệu. $x\notin F$ nghĩa là điểm $x$ không nằm trong tập $F$, còn $y\in F$ nghĩa là $y$ nằm trong $F$. $f:X\to[0,1]$ là một hàm cho mỗi điểm của $X$ một số từ $0$ đến $1$, tức là một bức tranh. $J$ là một tập tên gọi, mỗi sắc độ trong danh sách có một tên, và $[0,1]^J$ là tập mọi danh sách có một số từ $0$ đến $1$ cho mỗi tên trong $J$. Khi chứng minh, ta lấy $J$ là tập tất cả các bức tranh của $X$. "Đồng phôi" nghĩa là ghép được các điểm từng đôi một, sao cho tập mở ứng với tập mở theo cả hai chiều. Không gian con là một phần của không gian. Tập mở của không gian con là phần chung của phần ấy với các tập mở của cả không gian.

*Bãi biển.* Một chỗ lệch sang bên $u$ và cao hơn bãi biển $v$. Tâm đường tròn của chỗ ấy cao hơn ngôi nhà đúng $r$, nên $u^2+(v-r)^2=r^2$, từ đó $r=\frac{u^2+v^2}{2v}$. Trên đất liền, công thức này không nhảy ở đâu cả. Trong vùng bán kính $\frac1{100}$ của ngôi nhà, mọi sắc độ đều nhỏ hơn $\frac1{100}$, và đòi hỏi khắt khe hơn thì cứ lấy vùng nhỏ hơn. Còn một ngôi nhà khác trên bãi thì sao? Nếu vùng của nhà ấy thật nhỏ, mọi chỗ trong vùng đều thấp và lệch xa sang bên, đến mức đường tròn của chúng có bán kính lớn hơn $1$. Vậy sắc độ bằng $1$ trong cả vùng ấy. Nếu muốn có số $1$ ngay khi ra khỏi vùng bán kính $0{,}1$ của ngôi nhà thì chia $r$ cho $0{,}1$ trước đã.

*Từ khối lập phương trở về.* Cho $x$ là một danh sách trong một phần của khối lập phương, và $F$ là một tập đóng của phần ấy, không chứa $x$. Khi đó có hữu hạn tên và một số $d>0$ sao cho mỗi danh sách trong $F$ khác $x$ ít nhất $d$ ở một trong các tên đó. Với một danh sách $y$, lấy độ lệch lớn nhất trong hữu hạn độ lệch này, chia cho $d$, và nếu được số lớn hơn $1$ thì lấy $1$. Đó là một bức tranh bằng $0$ tại $x$ và bằng $1$ trên $F$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Địa chỉ là danh sách sắc độ | Đen, xám vừa, trắng trên phong bì | Tìm một điểm nhờ các hàm số |
| Danh sách khác nhau vẫn chưa đủ | Hai người đưa thư trước một cửa nhà | Chuyện gần xa có thể bị mất |
| $0$ tại $x$ và $1$ trên $F$ | Bức tranh thứ ba cắt cái vòng ra | Một sắc độ cho biết ta ở đúng vùng |
| Hoàn toàn chính quy nằm giữa chính quy và chuẩn tắc | Cái thang có bậc $T_{3\frac12}$ | Biết mình được dùng gì |
| Thế giới nào như thế cũng là một phần của khối lập phương | Con đường trong khối lập phương | Các thế giới lạ được xem xét ở cùng một nơi |

## Thử nghĩ xem

1. Trong bức tranh thứ ba, những nhà nào đậm hơn $\frac13$ và những nhà nào nhạt hơn $\frac23$? Vì sao không có nhà nào vừa thế này vừa thế kia?
2. Oliver muốn đỡ phải vẽ thêm. Cậu lấy bức thứ ba là màu trộn của hai bức đầu, mỗi bức một nửa. Như thế có giúp được hai người đưa thư không?
3. Một thế giới có hai điểm, và chỉ có hai tập mở là tập rỗng và cả thế giới. Các địa chỉ ở đó trông thế nào? Điều kiện nào trong định nghĩa bị vi phạm?

::: {.answers}
**Lời giải.**

1. Đậm hơn $\frac13$ nghĩa là $2t<\frac13$, tức là $t<\frac16$. Nhạt hơn $\frac23$ nghĩa là $t>\frac13$. Không số nào vừa nhỏ hơn $\frac16$ vừa lớn hơn $\frac13$.
2. Không. Nhà gác cổng có $\frac12(1+0{,}5)=0{,}75$, còn nhà $0{,}99$ có khoảng $0{,}73$. Chỗ nào hai bức đều gần nhau thì màu trộn cũng gần nhau, nên màu trộn không cho biết gì hơn hai bức ấy.
3. Nếu một bức tranh cho hai điểm hai sắc độ khác nhau, thì những chỗ đậm hơn một sắc độ nào đó nằm giữa sẽ làm thành một tập mở chỉ có một điểm. Không có tập nào như vậy. Vậy trong bức tranh nào hai điểm cũng cùng sắc độ, và chúng có chung một địa chỉ. Điều kiện thứ nhất bị vi phạm: ở đây một điểm riêng lẻ không phải là tập đóng, vì điểm còn lại đứng một mình không phải là tập mở.
:::

## Ghi chú lịch sử

**Một đề nghị bị nghi ngờ.** Andrei Tikhonov còn là sinh viên ở Moskva khi ông tìm ra, muộn nhất là năm 1926, rằng với những danh sách vô hạn số thì "gần nhau" nên hiểu thế nào: gần nhau ở hữu hạn số, chọn những số nào cũng được. Nhà tô pô học lớn Pavel Aleksandrov về sau kể rằng hồi ấy chính Aleksandrov cũng khó tin đề nghị này, vì những lân cận đòi hỏi ít như thế trông quá rộng. Tikhonov đã đúng. Trong một bài báo năm 1930, ông dùng các khối lập phương và chỉ ra những thế giới nào nằm vừa trong đó. Đó là các thế giới hoàn toàn chính quy, và nhiều sách gọi chúng là không gian Tikhonov.

*Nguồn: J J O'Connor và E F Robertson, Andrei Nikolaevich Tikhonov, MacTutor History of Mathematics Archive, Đại học St Andrews. A. Tychonoff, Über die topologische Erweiterung von Räumen, Mathematische Annalen 102 (1930), 544-561.*
