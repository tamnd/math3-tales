---
title: Cỗ máy có hai khe
form: 2
---

Suốt bốn mươi năm, cỗ máy lớn nhất thư viện đã nuốt mười một nghìn con số, hai cây bút chì và một chiếc bánh mì kẹp. Các con số là món ăn đúng của nó. Những món còn lại thì ông Ascoli đổ tại khách tham quan.

Máy có hai khe. Khe bên hông hẹp, dành cho một con số. Khe trên nóc rộng đến mức cậu bé Oliver thò cả cánh tay vào được, và khe này dành cho một cỗ máy. Cậu nhấc máy bình phương thả vào khe rộng rồi bỏ số $3$ vào khe hẹp. Bên trong lạch cạch một hồi, và ô cửa hiện ra $9$. Cậu lấy máy bình phương ra, thả máy nhân đôi vào, rồi bỏ một số $3$ nữa. Ô cửa hiện ra $6$.

Vậy tự cỗ máy lớn chẳng làm gì mấy. Nó nhận một cỗ máy và một con số, để cỗ máy kia xử lý con số, rồi cho xem kết quả. Nhưng bây giờ có hai thứ cùng thay đổi được: con số, và cả cỗ máy trong khe rộng. Nếu cả hai chỉ thay đổi chút ít, câu trả lời có chỉ thay đổi chút ít không?

![Hình 1. Cỗ máy có hai khe. Máy bình phương vào ở phía trên, số 3 vào ở bên hông.](figs/01-vi.svg)

::: {.verse}
**Cỗ máy háu ăn**

| Khe to nuốt máy cả con,
| Khe con nuốt số, miệng tròn nhai nhanh.
| Bút chì, lược gãy, bánh canh,
| Nuốt xong nhả lược, để dành bánh thôi.
|
| Bình phương với số ba ơi,
| Vào đi, ta đáp chín rồi, mời ra.
| Đút nhầm hai thứ vào ta,
| Kẹt răng, kẹt bánh, đấy là tại ai?
:::

## Hai khe và một câu trả lời

Việc mà cỗ máy lớn làm gọi là **phép đánh giá**. Người ta viết nó là $\operatorname{ev}$, và quy tắc rất ngắn: $\operatorname{ev}(f,x)=f(x)$. Thứ đưa vào thứ nhất, $f$, là một hàm số, tức là một điểm của thư viện $C(X,Y)$. Thứ đưa vào thứ hai, $x$, là một điểm của $X$.

Oliver thử những thay đổi nhỏ. Cậu lấy một máy cho bình phương cộng thêm $0{,}01$. Máy này ở sát ngay máy bình phương.

| Khe rộng | Khe hẹp | Câu trả lời |
|---|---:|---:|
| bình phương | 3 | 9 |
| bình phương | 3,01 | 9,0601 |
| bình phương cộng 0,01 | 3 | 9,01 |
| bình phương cộng 0,01 | 3,01 | 9,0701 |

Cậu hài lòng. Đẩy nhẹ ở khe này thì câu trả lời nhúc nhích một chút, đẩy nhẹ ở khe kia cũng thế, vậy đẩy cả hai khe cùng lúc thì cũng chẳng có gì xảy ra. Cậu tin như vậy cho đến bữa trưa.

## Cưỡi trên đỉnh núi

Sau bữa trưa, cô bé Alice thả ngọn núi biết đi vào khe rộng. Ta đã gặp ngọn núi ấy trong bảng thủy triều của nhà vua. Lần này số đưa vào chạy từ $0$ đến $1$. Máy số $n$ có một ngọn núi cao $1$ với đỉnh ở $\frac1n$, và từ $\frac2n$ trở đi máy đáp $0$. Tại từng số riêng lẻ, câu trả lời rốt cuộc luôn bằng $0$. Vậy theo những tờ phiếu của truyện 12.1, vốn chỉ thử từng số một, dãy máy này đi đến cỗ máy luôn đáp $0$.

Cùng lúc ấy cô cho con số trong khe hẹp tiến về $0$: đầu tiên là $1$, rồi $\frac12$, $\frac13$ và cứ thế tiếp tục.

| $n$ | $f_n(0)$ | $f_n(0{,}1)$ | $f_n(\frac1n)$ |
|---:|---:|---:|---:|
| 1 | 0 | 0,1 | 1 |
| 2 | 0 | 0,2 | 1 |
| 5 | 0 | 0,5 | 1 |
| 10 | 0 | 1 | 1 |
| 20 | 0 | 0 | 1 |
| 100 | 0 | 0 | 1 |

Trong khe rộng, các cỗ máy tiến đến máy $0$. Trong khe hẹp, các con số tiến đến $0$. Máy $0$ nhận số $0$ thì đáp $0$. Vậy mà ô cửa cứ hiện $1$, rồi $1$, rồi $1$. Con số trong khe hẹp lúc nào cũng ngồi đúng trên đỉnh núi và cưỡi núi đi theo.

![Hình 2. Đỉnh núi và con số trong khe hẹp cùng tiến về 0. Người cưỡi núi thì không hề hạ thấp xuống.](figs/02-vi.svg)

Vậy nếu gần nhau hiểu theo từng điểm thì cỗ máy lớn bị rách. Giữ yên một khe thì khe kia hoạt động tốt, nhưng cả hai khe cùng chạy thì lại sinh ra cú nhảy. Oliver bảo chọn con số như thế là chơi không đẹp. Nhưng một cỗ máy liên tục phải chịu được mọi cách chọn, kể cả những cách không đẹp.

## Một cánh cổng giữ được cả hai khe

Bây giờ ta dùng cách hiểu gần nhau của truyện 12.3. Ở đó cỗ máy được thử bằng những cánh cổng, và mỗi cổng dựng trên trọn một đoạn compact.

Giả sử máy bình phương nằm trong khe rộng, số $3$ nằm trong khe hẹp. Có người đòi câu trả lời phải ở giữa $8$ và $10$. Ta tìm một đoạn quanh $3$ mà bình phương của các số trong đoạn đều nằm giữa hai mức ấy. Đoạn từ $2{,}9$ đến $3{,}1$ là được, vì $2{,}9^2=8{,}41$ và $3{,}1^2=9{,}61$. Trên đoạn này ta dựng một cánh cổng có khoảng trống từ $8$ đến $10$. Giờ hãy đổi máy sang bất kỳ máy nào chui lọt cổng, và đổi con số sang bất kỳ số nào nằm bên trong đoạn, cả hai cùng một lúc. Câu trả lời vẫn ở giữa $8$ và $10$. Cánh cổng đã bảo đảm điều đó cho cả đoạn, nên con số nằm ở đâu trong đoạn cũng được.

![Hình 3. Một cánh cổng giữ cả hai khe. Đồ thị nào chui lọt, ở số nào trong đoạn, cũng cho câu trả lời giữa 8 và 10.](figs/03-vi.svg)

Những ngọn núi hết đường giở trò. Trên đoạn từ $0$ đến $0{,}1$, ta dựng một cánh cổng chỉ cho các câu trả lời giữa $-\frac12$ và $\frac12$ đi qua. Từ máy số $10$ trở đi, đỉnh núi nào cũng nằm trong đoạn này, và không máy nào chui lọt.

Ta đã cần những gì? Cần một đoạn quanh $3$ vừa compact để được phép mang cổng, vừa còn chỗ ở cả hai phía của $3$ để con số nhúc nhích được. Một nơi mà quanh điểm nào cũng có một vùng compact như thế gọi là **compact địa phương**, như ta đã biết ở Chương 5. Ta còn muốn hai điểm khác nhau có hai lân cận rời nhau, tức là tính chất Hausdorff ở Chương 6. **Nếu $X$ compact địa phương và Hausdorff thì phép đánh giá liên tục theo cả hai khe cùng một lúc.**

## Nơi mà cổng cũng không giúp được

Phải chăng điều kiện ấy chỉ để chứng minh cho dễ? Oliver đòi một nơi mà điều kiện không đúng, và Alice nhớ đến Vương quốc Hữu Tỉ ở Chương 11. Ở đó số đưa vào chỉ gồm các phân số. Căn bậc hai của $2$ vắng mặt, và giữa hai phân số bất kỳ đều có một lỗ thủng kiểu ấy.

Trong vương quốc này, một tập compact không thể chứa mọi phân số của một đoạn nào cả. Sát một lỗ thủng, ta có thể trải những tấm thảm tiến ngày càng gần lỗ mà không bao giờ chạm tới, và hữu hạn tấm thì không bao giờ đủ. Vậy lấy một tờ phiếu bất kỳ có hữu hạn cổng mà máy $0$ đi qua được. Gộp tất cả các tập compact nằm dưới cổng lại thì vẫn được một tập compact. Dù ta nhìn sát $0$ đến đâu cũng có một phân số $q$ không bị cổng nào canh.

![Hình 4. Trong Vương quốc Hữu Tỉ, đoạn nào cũng có những phân số không bị cổng nào canh. Một ngọn núi chen vừa vào đó.](figs/04-vi.svg)

Trên phân số ấy, ta dựng một ngọn núi hẹp đến mức dưới mọi cổng nó đều bằng $0$. Cỗ máy này qua được cả tờ phiếu, số đưa vào $q$ gần $0$ bao nhiêu tùy ý, mà câu trả lời lại là $1$. Phép đánh giá lại rách. Vậy điều kiện kia thật sự cần.

## Cỗ máy làm ra cỗ máy

Cái khe hẹp khiến Alice nhớ đến chiếc cân điện tử trong bếp. Đặt một cái bát không lên cân rồi bấm nút, cân sẽ quên cái bát đi. Từ lúc đó nó là một chiếc cân mới, chỉ báo khối lượng của bột. Thứ đưa vào đầu tiên đã biến chiếc cân thành một cỗ máy khác.

Lấy một cỗ máy có hai khe nhận số, $F(x,y)=x^2+y$. Bỏ số $3$ vào khe thứ nhất và để trống khe thứ hai. Thứ bạn đang có không phải là một con số. Đó là một cỗ máy đang chờ $y$ để cộng thêm $9$.

| Bỏ vào khe thứ nhất | Thứ đi ra |
|---:|---|
| 0 | máy "cộng 0" |
| 1 | máy "cộng 1" |
| 2 | máy "cộng 4" |
| 3 | máy "cộng 9" |

Vậy cỗ máy hai khe cũng là một nhà máy. Nó nhận một con số và giao ra một cỗ máy. Ta viết $\hat F(x)$ cho cỗ máy mà nhà máy giao ra khi nhận $x$, và khi ấy $\hat F(x)(y)=F(x,y)$.

![Hình 5. Bên trên là cỗ máy hai khe. Bên dưới là nhà máy: số 3 đi vào, máy "cộng 9" đi ra, rồi máy này nhận số 5.](figs/05-vi.svg)

Đi từ cách này sang cách kia, ta không mất mát gì. Để thử một trường hợp nhỏ, cho khe thứ nhất nhận $2$ thứ khác nhau, khe thứ hai nhận $3$ thứ, và có $2$ câu trả lời khả dĩ. Có $6$ cặp đưa vào, nên có $2^6=64$ cỗ máy hai khe. Còn một nhà máy thì với mỗi thứ trong $2$ thứ đưa vào, chọn một trong $2^3=8$ cỗ máy nhận ba thứ, và cũng được $8\cdot8=64$. Viết bằng ký hiệu thì $2^{3\cdot2}=(2^3)^2$, một quy tắc lũy thừa có lẽ bạn đã học ở trường, vì thế quy luật này có tên là **luật lũy thừa**.

Quy luật này giữ được cả tính liên tục. Nếu cỗ máy hai khe liên tục thì nhà máy cũng liên tục, theo tô pô của những cánh cổng. Muốn đi ngược lại, khe thứ hai phải thuộc về một không gian Hausdorff compact địa phương. Khi ấy ta bỏ cỗ máy vừa được giao vào cỗ máy lớn của ông Ascoli, và phép đánh giá lo nốt phần còn lại.

Những người viết chương trình máy tính dùng nhà máy này hằng ngày. Một cửa hàng có quy tắc nhận vào một khách hàng cùng một mức giá rồi cho ra hóa đơn. Khi đã biết khách là ai, chương trình giữ lại một quy tắc nhỏ hơn, chỉ còn chờ giá tiền.

## Cuốn phim về sợi dây

Từ nhà máy này còn ra thêm một điều nữa. Đặt một sợi dây khép kín xuống đất. Sợi dây là một hàm số: với mỗi điểm trên một đường tròn, nó cho biết điểm ấy của sợi dây nằm ở đâu trên mặt đất. Bây giờ kéo từ từ sợi dây sang một hình khác trong khi thời gian $t$ chạy từ $0$ đến $1$. Ta được một cỗ máy có hai khe, $H(x,t)$, một khe cho điểm $x$ của sợi dây và một khe cho thời gian.

![Hình 6. Năm bức ảnh của cuốn phim từ đường tròn đến đường elip, vào các lúc 0, 1/4, 1/2, 3/4 và 1. Lúc 1/2, sợi dây ở nửa đường: tính từ tâm, nó rộng 1,25 và cao 0,75.](figs/06-vi.svg)

Hãy biến cỗ máy ấy thành một nhà máy, lấy thời gian làm thứ đưa vào đầu tiên. Vào mỗi thời điểm, nhà máy giao ra trọn một sợi dây $H_t$. Vậy khi thời gian đi từ $0$ đến $1$, có một điểm duy nhất đi dạo trong không gian của mọi sợi dây. Biến dạng một đường cong không phải là một loại sự vật mới. **Đó là một con đường, và nơi con đường chạy qua là một không gian các hàm số.**

Một phép biến dạng liên tục như vậy gọi là **đồng luân**, và hai hàm số đồng luân với nhau nếu có một đồng luân đưa hàm này đến hàm kia. Trong mặt phẳng thì lúc nào cũng có: mỗi điểm đi thẳng từ $f(x)$ đến $g(x)$, và vào lúc $t$ nó ở $(1-t)f(x)+t\,g(x)$. Máy tính cũng chèn hình vào giữa hai bức vẽ của một bộ phim hoạt hình theo cách ấy.

Nhưng hãy đóng một cây cột xuống đất, bên trong vòng dây, và cấm sợi dây đi xuyên qua cột. Đường thẳng để ra ngoài đâm phải cột. Mọi đường khác cũng không ra được, tuy điều này cần một chứng minh mà ta chưa có. Vậy trong mặt phẳng có cột, không gian các sợi dây gồm những mảnh không được nối với nhau bằng con đường nào.

![Hình 7. Một vòng dây quanh cây cột. Sợi dây nằm bên ngoài thuộc về một mảnh khác của không gian các sợi dây.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ cỗ máy ăn cỗ máy đến cuốn phim là một con đường.](figs/08-vi.svg)

Trước khi ra về, Oliver muốn biết cỗ máy lớn có nuốt được chính nó không. Ông Ascoli giải thích rằng thứ đưa vào cỗ máy này là một cặp gồm một cỗ máy và một con số, nên chỉ có thể thả nó vào một cỗ máy đánh giá làm riêng cho các cặp. Ông sẽ phải đặt một cỗ lớn hơn, và cỗ ấy cũng không chui vừa chính mình. Oliver có vẻ thất vọng, rồi mời cỗ máy nửa chiếc bánh mì của cậu.

::: {.verse}
**Sợi dây và cây cột**

| Một giờ dây mới nằm tròn,
| Hai giờ hơi dẹt, hãy còn dáng xưa.
| Ba giờ nằm bẹp như vừa
| Có con voi đến ngủ trưa lên mình.
|
| Mỗi giây dây một dáng hình,
| Dáng sau kề dáng trước mình chẳng xa.
| Dựng thêm cây cột giữa nhà,
| Đẩy qua kéo lại, vẫn là quấn quanh.
:::

Một điểm đi dạo trong thư viện, thế là thành một cuốn phim. Còn cả một đám đông cỗ máy thì sao? Ở Chương 5, một đám đông vô hạn điểm đôi khi nằm vừa trong một chiếc vali, và khi ấy một phần của đám đông buộc phải chen chúc về một điểm. Những đám đông cỗ máy nào thì xếp được vào vali?

## Bí mật toán học

> **Định nghĩa.** **Ánh xạ đánh giá** là $\operatorname{ev}\colon C(X,Y)\times X\to Y$, $\operatorname{ev}(f,x)=f(x)$. Ở đây $C(X,Y)$ mang tô pô compact-mở.
>
> **Định lý.** Nếu $X$ là không gian Hausdorff compact địa phương thì $\operatorname{ev}$ liên tục.
>
> **Định lý (luật lũy thừa).** Với $F\colon X\times Y\to Z$, đặt $\hat F(x)(y)=F(x,y)$. Nếu $F$ liên tục thì $\hat F\colon X\to C(Y,Z)$ liên tục. Nếu $Y$ là không gian Hausdorff compact địa phương và $\hat F$ liên tục thì $F$ liên tục.
>
> **Định nghĩa.** Cho $f,g\colon X\to Y$ liên tục. Một **đồng luân** từ $f$ đến $g$ là một ánh xạ liên tục $H\colon X\times[0;1]\to Y$ với $H(x,0)=f(x)$ và $H(x,1)=g(x)$ với mọi $x\in X$.
>
> **Mệnh đề.** Cho $X$ là không gian Hausdorff compact địa phương. Khi đó $f$ và $g$ đồng luân khi và chỉ khi có một con đường trong $C(X,Y)$ nối chúng.

Cách đọc các ký hiệu: $C(X,Y)\times X$ là không gian tích ở Chương 3, nên mỗi điểm của nó là một cặp gồm một hàm số và một điểm đưa vào. Chiếc mũ trong $\hat F$ báo rằng khe thứ nhất đã đầy, còn khe thứ hai vẫn để trống.

Chứng minh của định lý thứ nhất chính là Hình 3. Nếu $f(x)$ nằm trong tập mở $W$, ta chọn một tập mở $V$ quanh $x$ có bao đóng $K$ compact và $f(K)\subseteq W$. Khi đó mọi $g\in V(K,W)$ và mọi $y\in V$ đều cho $g(y)\in W$. Nửa đầu của luật lũy thừa không cần điều kiện nào về $Y$. Nó dựa vào bổ đề ống ở Chương 5: một tập mở bao quanh một thớ compact thì chứa trọn một cái ống bao quanh thớ ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép đánh giá | Cỗ máy có khe rộng và khe hẹp | Coi hàm số là thứ đưa vào |
| Hai khe cùng lúc | Người cưỡi trên đỉnh núi | Thấy vì sao hai khe tốt vẫn chưa đủ |
| Compact địa phương | Cánh cổng trên một đoạn còn chỗ quanh số 3 | Làm cho phép đánh giá liên tục |
| Luật lũy thừa | Chiếc cân trong bếp có cái bát ở trên | Đổi giữa hai khe và cỗ máy làm ra cỗ máy |
| Đồng luân | Cuốn phim về sợi dây | Nghiên cứu các biến dạng như những con đường |

## Thử nghĩ xem

1. Ngọn núi đã lừa được cỗ máy lớn. Dãy $x$, $x^2$, $x^3$ có lừa được không, nếu số đưa vào chạy từ $0$ đến sát $1$ nhưng không kể $1$, và sự gần nhau được đo bằng các cánh cổng?
2. Khi đi từ cỗ máy hai khe sang nhà máy, vì sao khe thứ nhất không cần tính compact nào cả?
3. Gọi $\gamma(t)$ là máy nhân với $t$, nhận mọi số trên trục số. Khi $t$ chạy từ $0$ đến $1$, đây có phải là một con đường theo tô pô của những cánh cổng không? Còn theo chiếc thước nghiêm ngặt ở truyện 12.2, vốn nhìn mọi số đưa vào cùng một lúc, thì sao?

::: {.answers}
**Lời giải.** 1. Không. Mỗi số nhỏ hơn $1$ đều nằm trong một đoạn compact còn chỗ ở xung quanh, nên phép đánh giá liên tục ở đó. Nếu các máy tiến đến $0$ theo những cánh cổng và các số $x_n$ tiến đến một số nhỏ hơn $1$ thì $x_n^n$ tiến về $0$. Những số lừa được cỗ máy phải chạy đến $1$, mà $1$ lại không được đưa vào. 2. Phép thử dành cho cỗ máy được giao ra là một cánh cổng trên một tập compact $K$ ở khe thứ hai. Mọi tính compact mà chứng minh dùng đến đều nằm trong $K$ này. Thứ đưa vào đầu tiên chỉ cần nhúc nhích một chút, và một lân cận mở là đủ cho việc đó. 3. Theo các cánh cổng thì phải: trên đoạn từ $-R$ đến $R$, hai máy ứng với $t$ và $s$ lệch nhau nhiều nhất $|t-s|R$, và số này nhỏ khi $t$ gần $s$. Theo chiếc thước nghiêm ngặt thì không. Trên cả trục số, độ lệch $|t-s|\cdot|x|$ không có mức nào chặn được, hễ $t\neq s$.
:::

## Ghi chú lịch sử

**Một nhà logic nhận ra mình không phải người đầu tiên.** Haskell Curry vào Đại học Harvard để học y, rồi chuyển sang toán. Năm học 1927 đến 1928, ông dạy ở Princeton và đang dự định viết luận án về logic. Trong thư viện ở đó, ông tình cờ gặp một bài báo của M. Schönfinkel, in năm 1924, đã dùng những ý tưởng giống của mình. Đồng nghiệp Veblen quả quyết với ông rằng đó là tin vui. Ngày nay, bước đi từ cỗ máy hai khe đến cỗ máy làm ra cỗ máy có tên tiếng Anh là currying, đặt theo tên Curry. Người đặt tên ấy là Christopher Strachey, trong một tập bài giảng viết khoảng năm 1967.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Haskell Brooks Curry", MacTutor History of Mathematics Archive; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)".*
