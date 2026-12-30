---
title: Mỗi phân số một cánh cửa
form: 2
quote: "Bao giờ dỡ xong cánh cửa cuối cùng thì cậu ký vào đây cho tôi. Không vội, tôi chờ được."
by: "Bác chở hàng, trong ngày đầu tiên"
---

Oliver mua mớ cửa ấy trong một buổi thanh lý, và mãi tới khi chuyến xe đầu tiên đỗ giữa sân mới có người hỏi tất cả có mấy cánh. Phiếu giao hàng bắt đầu bằng cửa số 1, cửa số 2, cửa số 3. Phiếu ấy không có dòng cuối.

Mớ cửa ấy là để dựng nhà cho ông Baire. Lữ khách đã mất ngôi nhà của mình, và theo Oliver, thứ ông cần bây giờ là một tòa lâu đài mà chủ nhà được chọn ai vào ai không. Lâu đài sẽ dựng trên con đường gồm mọi số thực từ $0$ đến $1$, kể cả hai đầu. Với cây thước thường ngày, con đường này đầy đủ, nên ở đó không ai đi lạc. Lâu đài không có tường. Nó chỉ có cửa, cánh này sau cánh kia, mỗi cánh cho một số khách qua và mời những người còn lại quay về. Ai qua được hết mọi cửa thì là cư dân.

Thợ mộc giữ đúng một quy định: mỗi cửa là một tập **mở**. Cửa đã cho một vị khách qua thì cũng cho qua tất cả những ai trên đường đứng đủ gần vị ấy, về cả hai phía. Gần bao nhiêu là đủ thì tùy từng vị khách.

## Nhiều cửa mở mà chỉ một cư dân

Tòa lâu đài đầu tiên dùng những cánh cửa quây quanh điểm giữa của con đường. Cửa số $n$ cho qua những ai cách $\frac12$ chưa tới $\frac1n$. Cửa số $10$ là một khoảng trống rộng một phần năm con đường, cửa số $1000$ chỉ còn là một khe hẹp. Riêng vị khách $\frac12$ cứ thế đi qua tất cả, chẳng cần thóp bụng. Còn vị nào khác thì cũng cách $\frac12$ một khoảng nào đó, và trước sau gì $\frac1n$ cũng nhỏ hơn khoảng ấy. Vậy lâu đài có đúng một cư dân.

![Hình 1. Những cánh cửa quanh 1/2. Cửa nào cũng mở, nên vẽ nét đứt ở hai mép. Chỉ một vị khách qua được cả danh sách.](figs/01-vi.svg)

Chuyện này hơi lạ. Một vị khách đứng một mình không phải là tập mở, vì quanh vị ấy chẳng còn láng giềng nào. Cửa nào cũng mở, thế mà lâu đài phía sau lại không mở. Nếu chỉ có năm cửa thì không bao giờ như vậy. Ở mỗi cửa trong năm cửa, cư dân có một khoảng rộng quanh mình, và khoảng hẹp nhất trong năm khoảng ấy dùng được cho cả năm. Nhưng một danh sách không có điểm dừng thì chưa chắc có khoảng hẹp nhất. Các khoảng $1;\frac12;\frac13;\frac14;\ldots$ co lại tới mức chẳng còn gì.

Phần còn lại phía sau một danh sách cửa mở gọi là một **tập $G_\delta$**, đọc là "gờ đen-ta". Chữ "danh sách" ở đây rất đáng để ý. Nếu Oliver được đặt cho mỗi vị khách cậu không ưa một cánh cửa riêng, cậu sẽ dựng được bất cứ lâu đài nào: cửa chặn vị khách $x$ cho tất cả đi qua, trừ $x$. Nhưng hãng cửa đánh số hàng của mình, mà theo một định lý của Cantor, số thực thì nhiều hơn số chỗ trong một danh sách đánh số. Vì thế, dựng được những lâu đài nào là một câu hỏi thật sự.

| Cửa số $n$ cho qua | Cư dân của lâu đài |
|---|---|
| những ai cách $\frac12$ chưa tới $\frac1n$ | chỉ có $\frac12$ |
| mọi $x$ thỏa $\frac12-\frac1n<x<\frac34$ | các vị từ $\frac12$ đến $\frac34$, có $\frac12$ mà không có $\frac34$ |
| những ai cách một tập đóng $F$ chưa tới $\frac1n$ | đúng tập $F$ |
| tất cả, trừ phân số thứ $n$ | các số vô tỉ |

Hàng thứ ba dùng được ở mọi xứ có thước. Ta lấy một tập đóng, chẳng hạn một cái ao kể cả bờ, và cho cửa số $n$ là vành đai gồm mọi chỗ cách ao chưa tới $\frac1n$. Vị khách nào không thuộc tập đóng thì quanh mình có một khoảng rộng không chứa điểm nào của tập ấy, nên sẽ có vành đai quá hẹp đối với vị ấy.

![Hình 2. Một tập đóng, vẽ nét liền, và ba vành đai của nó, vẽ nét đứt. Phía sau mọi vành đai chỉ còn lại chính tập đóng.](figs/02-vi.svg)

Đến hàng thứ tư thì ông Baire ngẩng đầu lên. Các phân số từ $0$ đến $1$ xếp được thành một danh sách: $0;\ 1;\ \frac12;\ \frac13;\ \frac23;\ \frac14;\ \frac34;\ \frac15$ và cứ thế, xong mẫu số này thì sang mẫu số lớn hơn kế tiếp. Mỗi phân số được một cánh cửa chỉ đóng với riêng mình. Sống trong lâu đài phía sau những cửa ấy là tất cả các số vô tỉ, trong đó có $\sqrt{\frac12}\approx0{,}7071$, đúng một nửa quãng đường tới nhà ông Baire. Cửa số $3$ là cửa chặn $\frac12$. Người gác cửa ở đó có nhiều thì giờ để làm thơ.

::: {.verse}
**Người gác cửa Một Phần Hai**

| Tôi canh cửa Một Phần Hai,
| Áo vàng cúc bạc, vươn vai trước sân.
| Khách vào tấp nập xa gần,
| Chỉ riêng một vị tôi cần chặn thôi.
| Đúng giờ, ông ấy tới nơi,
| Cúi chào một cái rồi rời bước đi.
| Từ hôm ấy chẳng việc gì,
| Lương thì vẫn lĩnh, có khi thấy thừa.
| Nhưng tôi ngủ gật buổi trưa
| Là trong nhà có người chưa được mời.
:::

## Hóa đơn của những người gác cửa

Lâu đài của các số vô tỉ có đầy đủ không? Đo trên mặt đất thì không. Các chỗ $0{,}854$; $0{,}677$; $0{,}588$ và tiếp theo trong bảng dưới đây đều là số vô tỉ, chúng tiến gần mãi tới $\frac12$, mà $\frac12$ thì không có nhà. Ở mỗi phân số đều có một lỗ thủng như vậy. Vì thế truyện trước khép lại bằng một câu hỏi: một cây thước có đủ cột đèn cho chừng ấy lỗ không?

Nếu chỉ có một lỗ, hay chỉ có mép của một phần mở nào đó trong một xứ đầy đủ, thì mẹo cũ vẫn dùng được. Ở mỗi chỗ, ta dựng cột đèn cao bằng $1$ chia cho khoảng cách tới chỗ gần nhất ở bên ngoài. Ta gọi số này là tiền qua cửa. Cây thước mới lấy quãng đường trên mặt đất rồi cộng thêm phần chênh lệch giữa hai khoản tiền. Trong một dãy Cauchy theo thước này, tiền qua cửa không vượt quá một số $M$ nào đó. Chuyến đi vì thế luôn cách bên ngoài ít nhất $\frac1M$, nên nơi nó tới nằm ở bên trong.

![Hình 3. Một bãi cỏ mở có con mương ngoằn ngoèo bao quanh. Tiền qua cửa bằng 1 chia cho khoảng cách tới mương. Càng đi về phía mương, mỗi chặng càng phải trả nhiều.](figs/03-vi.svg)

Oliver bèn bảo mỗi người gác cửa tự thu tiền. Người gác cửa của phân số $q$ thu $\frac1{|x-q|}$ của vị khách ở chỗ $x$, rồi ta cộng các phần chênh lệch ở tất cả các cửa. Ý này đúng, chỉ có điều hóa đơn đầu tiên lớn vô hạn. Gần mỗi vị khách, gần đến mức nào cũng có phân số, và những người gác cửa ở đó đòi một nghìn, một triệu, rồi hơn nữa.

Alice cầm bút chì sửa hai chỗ. Với quãng đường từ $x$ tới $y$, không ai được ghi vào hóa đơn quá $1$. Và người gác cửa số $n$ chỉ được nhận $\frac1{2^n}$ của số mình ghi. Như thế, tất cả cộng lại nhiều nhất là $\frac12+\frac14+\frac18+\ldots=1$. Gọi $q_n$ là phân số thứ $n$, cây thước mới là

$$\rho(x,y)=|x-y|+\sum_{n\ge1}\frac1{2^n}\min\left(\left|\frac1{|x-q_n|}-\frac1{|y-q_n|}\right|;\,1\right).$$

Ký hiệu $\sum$ bảo ta cộng cho mọi số $n$, còn $\min$ lấy số nhỏ hơn trong hai số. Ta thử với bước từ $0{,}854$ tới $0{,}677$. Người gác cửa của $0$ có hai khoản $1{,}17$ và $1{,}48$, ông ghi $0{,}31$ và nhận một nửa, chừng $0{,}15$. Người gác cửa của $1$ định ghi $3{,}7$, nhưng chỉ được ghi $1$, và nhận $\frac14$. Người gác cửa của $\frac12$ định ghi $2{,}8$, cũng chỉ được ghi $1$, và nhận $\frac18$. Cộng thêm quãng đường $0{,}18$ thì được chừng $0{,}71$, còn tất cả những người gác cửa phía sau đưa con số ấy lên $0{,}82$. Sau đây là hai chuyến đi và số tiền phải trả.

| Đi tới $\frac12$: chặng | bước này dài | cả hóa đơn | Đi tới $\sqrt{\frac12}$: chặng | bước này dài | cả hóa đơn |
|---:|---:|---:|---:|---:|---:|
| 0,854 | | | 0,884 | | |
| 0,677 | 0,177 | 0,822 | 0,795 | 0,088 | 0,567 |
| 0,588 | 0,088 | 0,607 | 0,751 | 0,044 | 0,431 |
| 0,544 | 0,044 | 0,399 | 0,729 | 0,022 | 0,223 |
| 0,522 | 0,022 | 0,289 | 0,718 | 0,011 | 0,131 |
| 0,511 | 0,011 | 0,212 | 0,713 | 0,006 | 0,086 |

Ở bên trái, sau mỗi bước, tiền qua cánh cửa chặn $\frac12$ lại tăng gấp đôi, và lần nào phần chênh lệch cũng lớn hơn $1$. Người gác cửa ấy vì thế lần nào cũng nhận đủ phần của mình, $\frac18=0{,}125$. Hóa đơn mỗi bước không bao giờ xuống dưới $0{,}125$, nên chẳng ai hứa cho chuyến đi này một nơi để tới. Ở bên phải, hóa đơn dần về $0$.

![Hình 4. Hóa đơn từng bước của hai chuyến đi. Bên trái, cửa chặn 1/2 lần nào cũng thu 0,125. Bên phải, cửa ấy thu ít dần.](figs/04-vi.svg)

Cứ lập luận như thế cho mọi chuyến đi là xong chứng minh. Thứ nhất, chuyến nào trước kia tới nơi thì nay vẫn tới nơi. Giả sử trên mặt đất một chuyến đi tiến tới một chỗ vô tỉ. Tất cả những người gác cửa sau cửa số $10$ cộng lại nhận nhiều nhất $\frac1{2^{10}}$, chưa tới một phần nghìn, dù chuyện gì xảy ra. Mười phân số đầu không nằm ở chỗ ấy, nên mười khoản tiền ở đó dần ổn định, và phần của chúng trong hóa đơn dần về $0$. Lấy nhiều cửa hơn mười thì xuống được dưới mọi con số khác. Hóa đơn vì thế dần về $0$, và cây thước mới có cùng các tập mở. Thứ hai, cây thước mới không hẹn hão. Một dãy Cauchy theo thước mới, khi đo trên mặt đất, tới một số thực $x$ nào đó. Ta chỉ nhìn một cửa thôi. Phần của cửa ấy trong hóa đơn trở nên nhỏ tùy ý, nên tiền ở đó ổn định chứ không tăng mãi, và vì vậy $x$ không phải là phân số mà cửa ấy chặn. Với cửa nào cũng lập luận được như vậy. Vậy $x$ là số vô tỉ, và chuyến đi đã tới nơi, ngay trong lâu đài.

Một cây thước là đủ cho tất cả các lỗ. Suốt dọc đường, ta chưa hề dùng tới chuyện các lỗ là phân số. Hóa đơn ấy dùng được phía sau mọi danh sách cửa mở trong một xứ đầy đủ.

## Cây thước biết dựng cửa

Bây giờ ta có sẵn thước và đi tìm cửa. Giả sử một phần của một xứ có thước lại có thêm cây thước đầy đủ của riêng mình, với cùng các tập mở. Cửa số $n$ cho một vị khách qua nếu quanh vị ấy có một vùng mở, bề ngang chưa tới $\frac1n$, mà trong đó hai cư dân bất kỳ cách nhau chưa tới $\frac1n$ khi đo bằng thước riêng. Cư dân nào cũng qua được.

Ta lấy con đường giữa hai hàng rào với thước leo làm ví dụ. Vị khách $\frac12$ qua được cửa số $5$, vì trong vùng từ $0{,}45$ đến $0{,}55$, hai cư dân bất kỳ cách nhau chưa tới $0{,}15$. Vị khách $0$ bị mời về ngay ở cửa số $1$. Vùng nào quanh vị ấy, nhỏ đến mấy, cũng có những cư dân mà ngọn đèn cách nhau hơn một ki-lô-mét.

Vị khách nào ở xa mọi cư dân thì sẽ lọt qua, vì trong vùng của mình không có cư dân nào để so. Vì thế ta dựng thêm các vành đai quanh phần ấy cùng với biên của nó. Chúng chỉ giữ lại những vị khách mà gần đến mức nào cũng có cư dân.

Bây giờ có một người lạ qua được hết mọi cửa. Ta chọn một cư dân ở trong vùng của người ấy tại cửa số $1$, rồi một cư dân ở trong cả hai vùng tại cửa số $1$ và số $2$, và cứ thế. Theo thước riêng, các cư dân này làm thành một dãy Cauchy. Cây thước ấy đầy đủ, nên dãy tới một cư dân. Nhưng dãy cũng tới chính người lạ, vì các vùng co lại quanh người ấy. Một chuyến đi chỉ có một nơi để tới. Vậy người lạ vốn là cư dân từ đầu.

| Trong một xứ đầy đủ | |
|---|---|
| có một danh sách cửa mở | thì có thước đầy đủ: tờ hóa đơn |
| có thước đầy đủ | thì có danh sách cửa mở: các vùng nhỏ |

## Chỉ dành cho phân số

Ông Baire cầm mũ trong tay, nghe từ đầu tới giờ. Nếu vậy, ông nói, cây thước ông đang tìm có thật khi và chỉ khi dựng được một lâu đài chỉ cho phân số vào. Oliver đã vác cửa đi rồi.

Cậu lấy danh sách các phân số. Ở cửa số $n$, phân số thứ nhất được một khoảng mở vươn ra mỗi bên $\frac1n$, phân số thứ hai được một nửa chừng ấy, phân số thứ ba một phần tư, và cứ thế. Không phân số nào bị mời về. Tổng độ dài các khoảng nhiều nhất là $\frac2n+\frac1n+\frac1{2n}+\ldots=\frac4n$. Ở cửa số $400$, mọi chỗ trống cộng lại không dài quá một phần trăm con đường, và các cửa về sau muốn hẹp đến đâu cũng được.

![Hình 5. Cửa số 2, số 8 và số 32 của lâu đài dành cho phân số. Cửa nào cũng có một khoảng quanh mỗi phân số, nhưng phần lớn quá hẹp nên không vẽ được.](figs/05-vi.svg)

Để thử lâu đài, Alice gọi đích danh vài vị khách vô tỉ.

| Khách | Chỗ ở | Bị mời về ở cửa số |
|---|---:|---:|
| $\sqrt{\frac12}$ | 0,7071 | 2 |
| $\frac{\sqrt5-1}2$ | 0,6180 | 3 |
| $\sqrt{\frac13}$ | 0,5774 | 4 |
| $\pi-3$ | 0,1416 | 8 |

Oliver sơn tấm bảng *Chỉ dành cho phân số* rồi treo lên cửa số $1$. Ông Baire đọc bảng, vẻ rất kính trọng. Rồi ông hỏi ai đã kiểm tra những vị khách mà Alice không biết tên. Phía sau từng cửa một, lúc nào cũng còn khách vô tỉ, vì khoảng nào cũng có, hẹp đến mấy cũng có. Câu hỏi là trong số đó có ai lọt qua được *hết* mọi cửa hay không.

## Con đường đã đi

![Hình 6. Cửa và thước là cùng một câu chuyện, kể từ hai đầu.](figs/06-vi.svg)

Tờ hóa đơn được đóng lên bức tường mà lâu đài không có, và Alice viết bên dưới:

::: {.verse}
**Tờ hóa đơn**

| Danh sách dài vô tận,
| Cửa nào cũng thu tiền.
| Cộng đi rồi cộng lại,
| Chưa quá một đồng nguyên.
|
| Ai mon men tới lỗ,
| Đừng tưởng cửa ngủ quên.
| Mỗi bước thêm một khoản,
| Cứ thế mà cộng lên.
:::

Đêm ấy Oliver nằm thao thức nghe tiếng chân. Có ai đang đi lại trong đó mà không phải phân số không? Muốn biết thì phải đi tìm, mà người ấy lại không có phân số nào làm địa chỉ. Khách vô tỉ đông đến nỗi không danh sách nào đủ dài. Làm sao tìm được một người giữa chừng ấy người, khi chẳng ai viết nổi danh sách tất cả? Chuyện này phải nhờ tới một thư viện.

## Bí mật toán học

> Cho không gian metric $(X,d)$.
>
> **Tập $G_\delta$:** tập $A=U_1\cap U_2\cap U_3\cap\ldots$ với các $U_n$ là tập mở. Mọi tập đóng $F$ đều là tập $G_\delta$: $F=\bigcap_n\{x:d(x,F)<\frac1n\}$.
>
> **Một cánh cửa:** nếu $X$ đầy đủ và $U$ là tập mở có phần bù $F\ne\varnothing$ thì $d(x,y)+\left|\dfrac1{d(x,F)}-\dfrac1{d(y,F)}\right|$ là một metric đầy đủ trên $U$ với cùng các tập mở.
>
> **Một danh sách cửa (Alexandroff, Hausdorff):** nếu $X$ đầy đủ thì mọi tập $G_\delta$ trong $X$ đều khả metric đầy đủ. Với $g_n(x)=\dfrac1{d(x,X\setminus U_n)}$, một metric đầy đủ là $$d(x,y)+\sum_{n\ge1}2^{-n}\min(|g_n(x)-g_n(y)|;1).$$
>
> **Chiều ngược lại:** nếu một phần $Y$ của một không gian metric là khả metric đầy đủ thì $Y$ là tập $G_\delta$.
>
> **Ví dụ:** tập các số vô tỉ là khả metric đầy đủ.

Cách đọc các ký hiệu: $U_1\cap U_2$ là tập các điểm thuộc cả hai tập, $\bigcap_n$ là tập các điểm thuộc mọi tập trong danh sách, còn $\varnothing$ là tập rỗng. $d(x,F)$ là khoảng cách từ $x$ tới $F$, tức là số lớn nhất không vượt quá khoảng cách từ $x$ tới bất kỳ điểm nào của $F$. $X\setminus U_n$ là phần nằm ngoài cửa số $n$. Cửa nào cho tất cả đi qua thì không thu tiền, và ta bỏ số hạng của cửa ấy khỏi tổng.

Nếu nhìn những vị khách bị mời về, ta thấy loại tập ngược lại: hợp của một danh sách các tập đóng, gọi là tập $F_\sigma$. Tập các phân số là một tập như thế, vì mỗi điểm riêng lẻ là một tập đóng. Nó có đồng thời là tập $G_\delta$ hay không, đó chính là câu hỏi làm Oliver mất ngủ, và truyện 11.4 sẽ trả lời.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Tập $G_\delta$ | Những ai qua hết một danh sách cửa mở | Gọi tên những tập gần như mở |
| Khoảng rộng co lại | Chỉ mình 1/2 qua được | Lời nhắc: một danh sách tập mở có thể để lại một tập không mở |
| Vành đai | Cái ao và các vành đai | Mọi tập đóng trong xứ có thước là tập $G_\delta$ |
| Tiền qua cửa | 1 chia cho khoảng cách tới mương | Làm cho một phần mở trở nên đầy đủ |
| Hóa đơn | Người gác cửa số $n$ nhận nhiều nhất $1/2^n$ | Gộp cả danh sách khoản tiền vào một cây thước |
| Các vùng nhỏ | Người lạ hóa ra là cư dân | Từ thước đầy đủ mà dựng ra cửa |

## Thử nghĩ xem

1. Bãi cỏ là phần đường thẳng thực ở bên phải số $0$, còn mương là tất cả phần còn lại. Theo cây thước của một cánh cửa, hai chỗ $\frac12$ và $\frac14$ cách nhau bao nhiêu? Còn $2$ và $4$?
2. Hãy lập một danh sách cửa mở cho các vị khách từ $\frac14$ đến $\frac34$, kể cả hai đầu. Rồi sửa lại để $\frac12$ cũng bị mời về.
3. Một lâu đài có các cửa $U_1;U_2;\ldots$, một lâu đài khác có các cửa $V_1;V_2;\ldots$ Làm sao có một danh sách cửa cho những vị khách được ở cả hai lâu đài?

::: {.answers}
**Lời giải.** 1. Tiền qua cửa ở $x$ là $\frac1x$. Từ $\frac12$ tới $\frac14$ là $\frac14+|2-4|=2{,}25$. Từ $2$ tới $4$ là $2+\left|\frac12-\frac14\right|$, cũng bằng $2{,}25$. 2. Cửa số $n$ cho qua mọi $x$ thỏa $\frac14-\frac1n<x<\frac34+\frac1n$. Sau đó đặt thêm ở đầu một cửa cho tất cả qua trừ $\frac12$, hoặc bỏ $\frac12$ ra khỏi từng cửa. 3. Trộn hai danh sách: $U_1;V_1;U_2;V_2;\ldots$ Cửa nào cũng có số của mình, và ai qua hết các cửa ấy thì đã qua cả hai danh sách.
:::

## Ghi chú lịch sử

**Vì sao là chữ G và chữ delta.** Trong cuốn sách năm 1914, Felix Hausdorff viết $F$ cho các tập đóng và nói rõ chữ ấy lấy từ tiếng Pháp "ensemble fermé", nghĩa là tập đóng. Tập mở thì ông gọi là "Gebiet", tiếng Đức nghĩa là miền, và viết là $G$. Chữ $\delta$ nhỏ là dấu chỉ giao của một danh sách, tiếng Đức là "Durchschnitt", còn $\sigma$ là dấu chỉ hợp, tiếng Đức là "Summe". Ngay trang sau, ông chứng minh rằng trong không gian metric, tập đóng nào cũng là phần còn lại phía sau một danh sách tập mở. Ví dụ của ông là hình tròn kể cả đường viền: nó là giao của những hình tròn mở lớn hơn một chút. Đó chính là các vành đai quanh ao của chúng ta.

*Nguồn: F. Hausdorff, Grundzüge der Mengenlehre, Leipzig, 1914, trang 304 đến 306.*

**Nhà toán học ở rạp hát.** Tờ hóa đơn của những người gác cửa thuộc về một định lý thường được gọi theo tên Pavel Aleksandrov, người cũng ký tên là Alexandroff. Năm 1915 ông có kết quả quan trọng đầu tiên, về những tập có được từ các tập mở bằng cách lấy hợp và giao của các danh sách, hết lần này tới lần khác. Sau đó thầy ông giao cho ông câu hỏi chưa có lời giải nổi tiếng nhất về tập hợp, và ông không giải được. Ông nghĩ mình không đủ sức làm toán, bèn rời Moskva đi dựng kịch cho nhà hát. Ngày nay ta biết rằng từ các tiên đề thông thường của lý thuyết tập hợp, không thể chứng minh mà cũng không thể bác bỏ điều ông được hỏi. Năm 1920 ông trở lại. Hóa ra năm xưa ông bị mời về ở một cánh cửa mà không ai qua nổi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pavel Sergeevich Aleksandrov", MacTutor History of Mathematics.*
