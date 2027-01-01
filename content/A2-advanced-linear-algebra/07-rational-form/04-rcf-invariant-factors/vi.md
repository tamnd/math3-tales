---
title: Cánh cửa vẫn đóng
form: 2
quote: "Tôi đã bảy lần tự nhốt mình ngoài cửa, hai lần tự nhốt mình trong nhà. Trong nhà tệ hơn."
by: "Một bác thợ khóa vào ngày nghỉ"
---

Euclid ngồi trên tấm thảm chùi chân trước cánh cửa sắt và không chịu nhúc nhích, dù có tới ba người lên tiếng nhờ. Đành nói chuyện qua đầu chú vậy. Cánh cửa nằm tít cuối kho khuôn. Trên cửa có một ổ khóa và hai cái móc, mỗi móc treo một tấm biển đồng bốn hàng bốn cột. Bà thợ khuôn muốn mỗi cỗ máy chỉ chiếm một chỗ trên kệ. Nếu hai tấm biển này là một máy thì bỏ bớt được một tấm. Cánh cửa biết đấy, bà bảo. Chìa nào dịch được tấm bên trái sang tấm bên phải thì mở được cửa. Rồi bà đưa cho Oliver chiếc chìa bạc có mười sáu răng, răng nào cũng chỉnh được thành một con số.

Phải chỉnh mười sáu con số ấy thế nào đây?

![Hình 1. Cánh cửa sắt với hai tấm biển, một ổ khóa và một con mèo.](figs/01-vi.svg)

## Hai tấm biển, hai đa thức

Mỗi tấm biển là một cỗ máy bốn mặt số.

| | Biển trái $A$ | Biển phải $B$ |
|---|---|---|
| Sau một nhịp, $(a,b,c,d)$ thành | $(b,0,d,0)$ | $(b,0,0,0)$ |
| Sau hai nhịp | $\mathbf 0$ | $\mathbf 0$ |
| Công thức ngắn nhất làm rỗng mọi gói hàng | $x^2$ | $x^2$ |
| Đa thức đặc trưng | $x^4$ | $x^4$ |
| Cầu thang | 2 nấc và 2 nấc | 2 nấc, 1 nấc, 1 nấc |

Bên trái, con số thứ hai sang mặt số 1, con số thứ tư sang mặt số 3. Bên phải chỉ có con số thứ hai được đi, mấy số kia sau một nhịp là mất. Hai tấm biển có chung cả hai đa thức của Chương 5, đa thức tối tiểu và đa thức đặc trưng. Khớp hai trên hai, Oliver nói. Ở lớp cậu thế là điểm mười.

![Hình 2. Việc của một nhịp. Bên trái còn lại hai con số, bên phải còn một.](figs/02-vi.svg)

## Mười sáu cái răng

Chìa khóa là một bảng vuông $S$, đổi số đọc trên máy trái thành số đọc trên máy phải. Chìa đúng phải đạt hai điều. Một là chạy một nhịp bên trái rồi dịch cũng bằng dịch rồi chạy một nhịp bên phải. Viết bằng ký hiệu, đó là $SA=BS$. Hai là dọc đường không được đánh rơi gì, vì từ số bên phải người ta còn muốn lấy lại số bên trái. Vậy $S$ phải khả nghịch. Hai tấm biển có một chìa như thế gọi là **đồng dạng**, ta đã gặp ở mục 7.1. Chúng là một cỗ máy đọc trên hai bộ mặt số.

Oliver chỉnh mọi răng về $0$. Chìa xoay ngay, vì $0$ thì bằng $0$. Cửa vẫn đóng. Chìa biến mọi thứ thành $\mathbf 0$ là chìa đánh mất mọi thứ, bà thợ khuôn bảo, phiên dịch kiểu ấy thì ai dám thuê.

Một tiếng sau cậu có một chiếc trông khá hơn. Chiếc này giữ nguyên mặt số 1 và 2, đưa mặt số 4 sang mặt số 3, còn mặt số 3 thì cho nghỉ luôn. Chìa xoay êm ru. Cửa vẫn đóng. Cậu tra dầu vào ổ khóa, vào cả bản lề, rồi nhìn sang Euclid. Chú mèo đứng dậy một lát, rồi ngồi xuống, lần này quay lưng về phía cậu.

![Hình 3. Chiếc chìa khá nhất của Oliver. Chìa đi đúng nhịp, nhưng bỏ quên con số ở mặt số 3.](figs/03-vi.svg)

## Không phải tại dầu

Trong lúc đó Alice chẳng xoay gì cả. Cô bé tự hỏi: hễ chìa đã xoay được thì các răng phải ra sao?

Gọi $s_1,s_2,s_3,s_4$ là các cột của $S$. Cột $s_1$ cho biết mũi tên của mặt số 1 được dịch thành gì, các cột sau cũng vậy. Bên trái, sau một nhịp, mũi tên của mặt số 2 thành mũi tên của mặt số 1. Dịch tiếp thì được $s_1$. Đi đường kia thì dịch trước, được $s_2$, rồi mới chạy một nhịp bên phải. Nhưng nhịp ấy biến $(a,b,c,d)$ thành $(b,0,0,0)$. Vậy $s_1$ có dạng $(r,0,0,0)$, với $r$ là con số thứ hai của $s_2$. Với mặt số 4 và mặt số 3 cũng y như thế: $s_3$ có dạng $(t,0,0,0)$, với $t$ là con số thứ hai của $s_4$.

![Hình 4. Các răng của mọi chiếc chìa xoay được. Cột 1 và cột 3 chỉ có chỗ ở hàng đầu, mà con số ở đó chép từ cột 2 và cột 4.](figs/04-vi.svg)

Hai cột nằm trên cùng một đường thẳng thì không độc lập. Định thức vì thế bằng $0$, và chìa đánh rơi một thứ gì đó. Chìa nào xoay được cũng vậy, các răng còn lại muốn chỉnh sao thì chỉnh. Oliver có thử bao lâu cũng vậy, không có chiếc chìa nào đúng.

Nói thế này cũng được, khỏi cần nhắc tới răng. Sau một nhịp, các số đọc bên trái lấp đầy một mặt phẳng, đó là $b$ và $d$, còn bên phải chỉ một đường thẳng. Nói bằng hạng: $A$ có hạng $2$, $B$ có hạng $1$. Một phép dịch không đánh rơi gì phải đưa những gì còn lại sau một nhịp bên trái sang những gì còn lại sau một nhịp bên phải, mà mặt phẳng thì không nhét vừa vào đường thẳng.

::: {.verse}
**Chìa mười sáu răng**

| Vặn xuôi vặn ngược kiếm tìm
| Tra dầu mấy giọt, cửa im như tờ
| Cả giờ cậu vẫn ngồi trơ
| Răng này chỉnh lại, răng chờ chỉnh sau
|
| Cô rằng: "Hai cột chung nhau
| Một đường thẳng tắp, tìm đâu ra chìa!"
:::

## Tấm nhãn

Nhưng bà thợ khuôn đâu thể ngồi nghĩ một mẹo hay cho từng cặp biển. Bà cần một tấm nhãn. Nhãn không được phụ thuộc vào cách chọn mặt số, nếu không thì vô dụng, và nhãn phải phân biệt được những máy mà hai đa thức cũ không phân biệt nổi.

Ở mục 7.3, hai bạn đã dọn những cái bảng, và thứ còn lại không phụ thuộc vào đường đi. Alice bèn viết $xI-A$ lên bảng rồi dọn, xong lại dọn $xI-B$. Ở mục 7.3, một cầu thang hai nấc cho số $2$ để lại $1$ và $(x-2)^2$, một nấc lẻ để lại $x-2$. Với số $0$ thì đó là $1$ và $x^2$, rồi $x$. Xếp theo thứ tự, ta có:

$$A:\ \ 1,\ 1,\ x^2,\ x^2\qquad\qquad B:\ \ 1,\ x,\ x,\ x^2$$

Những đa thức khác $1$ được gọi là các **nhân tử bất biến** của cỗ máy, và chúng được ghi lên nhãn. Biển trái có nhãn $x^2,x^2$, biển phải có nhãn $x,x,x^2$. Hai nhãn khác nhau. Một máy có thể mang hai nhãn khác nhau không? Giả sử có một chiếc chìa đúng. Khi đó $xI-B=S\,(xI-A)\,S^{-1}$. Ở A1 ta đã thấy ma trận khả nghịch là một chuỗi các phép trên hàng nối nhau. Vậy cái bảng chỉ được nhân từ bên trái bằng các phép trên hàng, từ bên phải bằng các phép trên cột, và qua những phép ấy thì kết quả dọn dẹp không đổi. Hai tấm biển có chìa thì chung một nhãn. Hai tấm biển khác nhãn thì không có chìa.

![Hình 5. Hai tấm nhãn. Trên mỗi nhãn, đa thức trước là ước của đa thức sau, các bậc cộng lại bằng bốn. Hai nhãn chỉ giống nhau ở đa thức cuối.](figs/05-vi.svg)

Hai đa thức cũ cũng nằm sẵn trong nhãn. Tích của mọi đa thức trên nhãn là đa thức đặc trưng, vì các phép dọn dẹp chỉ có thể nhân định thức với một con số: $x^2\cdot x^2=x^4$ và $x\cdot x\cdot x^2=x^4$. Đa thức cuối trên nhãn là đa thức tối tiểu. Mỗi đa thức trên nhãn ứng với một cú gõ, và chính nó làm rỗng các gói hàng của cú gõ ấy. Mà đa thức nào cũng là ước của đa thức cuối, nên đa thức cuối làm rỗng tất cả. Ngắn hơn thì không được. Các cột đã dọn cho ta mọi đơn rỗng, như ở mục 7.3, nên chỉ các bội của đa thức cuối mới làm rỗng được cú gõ cuối. Ở đây, bên nào cũng là $x^2$. Thế là hai đa thức cũ cho biết tích và đa thức cuối. Chúng không cho biết ở giữa có gì.

## Chuyện hiếm gặp chăng?

Oliver tưởng bà thợ khuôn đã mất nhiều năm lùng cho ra một cặp biển oái oăm như vậy. Đâu có. Chỉ cần bốn mặt số là gặp.

Ta viết $m$ cho đa thức tối tiểu và $\chi$, đọc là "khi", cho đa thức đặc trưng. Với hai mặt số, $m$ có bậc $2$ hoặc $1$. Bậc $2$ thì danh sách chỉ có $m$. Bậc $1$ thì danh sách là $m,m$. Lần nào cũng chỉ có một cách. Trong bảng dưới đây, $p$ là $\chi$ chia cho $m$, còn $q$ là một ước bậc $1$ của $m$.

| Số mặt số | Bậc của $m$ | Các nhãn có thể có |
|---|---|---|
| 2 | 2 | $m$ |
| 2 | 1 | $m,\ m$ |
| 3 | 3 | $m$ |
| 3 | 2 | $p,\ m$ |
| 3 | 1 | $m,\ m,\ m$ |
| 4 | 4 | $m$ |
| 4 | 3 | $p,\ m$ |
| 4 | 2 | $m,\ m$ hoặc $q,\ q,\ m$ |
| 4 | 1 | $m,\ m,\ m,\ m$ |

Vậy từ ba mặt số trở xuống, biết $m$ và $\chi$ là biết cả nhãn. Với bốn mặt số và $m$ bậc $2$, phần còn lại có bậc $2$, và có thể có hai cách lấp vào: một đa thức bậc $2$, hoặc hai đa thức bậc $1$. Với hai tấm biển trên cửa, đó là $x^2$ để nguyên, hoặc $x$ và $x$.

![Hình 6. Mọi kiểu cầu thang hai, ba và bốn nấc cho cùng một con số. Phải tới bốn nấc mới có hai kiểu mà cầu thang dài nhất bằng nhau.](figs/06-vi.svg)

Nhãn không phải muốn ghi gì cũng được. Oliver đề nghị ghi $x$ và $x+1$ cho một máy hai mặt số. Nhưng $x$ không phải ước của $x+1$. Dọn tiếp như với $2$ và $3$ ở mục 7.3 thì ra $1$ và $x\,(x+1)$, vậy nhãn đúng là $x^2+x$.

So với việc thử chìa thì làm nhãn tốn bao nhiêu công? Mỗi tấm biển chỉ phải dọn một lần. Sau đó chỉ còn so hai danh sách. Có biển mới về, bà khỏi phải đem ướm với từng tấm trong kho.

## Con đường đã đi

![Hình 7. Từ một chiếc chìa xoay được tới một tấm nhãn đủ để nói không.](figs/07-vi.svg)

::: {.verse}
**Ghi trên nhãn**

| Hai đa thức giống như in
| Mà là hai máy, chớ tin vội vàng
| Tích kia, món cuối rõ ràng
| Món chen ở giữa thì đang giấu người
|
| Chép cho đủ cả, ai ơi
| Đổi bao mặt số, nhãn thời vẫn nguyên
:::

Oliver trả chiếc chìa vào tay bà thợ khuôn. Euclid vẫn ngồi nguyên trên thảm.

Danh sách khác nhau thì cửa đóng, chuyện ấy xong rồi. Nhưng Alice còn ghi một câu vào mặt sau tờ phiếu, để lần tới hỏi: nếu hai danh sách giống nhau thì có chắc cửa sẽ mở không?

## Bí mật toán học

> Cho $A$ là ma trận cỡ $n\times n$ trên trường $F$. Đưa $xI-A$ về dạng chuẩn Smith $\operatorname{diag}(1,\dots,1,d_1,\dots,d_s)$. Các đa thức $d_1,\dots,d_s$, có hệ số cao nhất bằng $1$ và bậc ít nhất là $1$, gọi là các **nhân tử bất biến** của $A$.
>
> 1. Mỗi $d_i$ là ước của $d_{i+1}$, và các bậc cộng lại bằng $n$.
> 2. $d_1\,d_2\cdots d_s=\chi_A$ là đa thức đặc trưng, và $d_s=m_A$ là đa thức tối tiểu.
> 3. Nếu $SA=BS$ với $S$ khả nghịch thì $A$ và $B$ có cùng các nhân tử bất biến.
>
> **Lý do của 3.** $xI-B=S\,(xI-A)\,S^{-1}$, và $S$, $S^{-1}$ là tích của các ma trận sơ cấp. Nhân như vậy thì dạng Smith không đổi.
>
> **Lưu ý.** $m_A=m_B$ và $\chi_A=\chi_B$ chưa đủ để có chìa khi $n=4$. Với $n\le3$, chúng quyết định cả nhãn, và theo mục 7.5 thì nhãn giống nhau là có chìa.

Cách đọc các ký hiệu: ở đây $d_1$ là đa thức đầu tiên sau các số $1$, nên cách đánh số bắt đầu muộn hơn ở mục 7.3. Số $s$ là số cú gõ ít nhất. $\chi_A$, đọc là "khi của $A$", là $\det(xI-A)$. Ma trận $S$ khả nghịch nếu có ma trận nghịch đảo $S^{-1}$, tức là có đường về. Với hai tấm biển trên cửa, bên trái $s=2$, bên phải $s=3$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chìa $SA=BS$ | Dịch và chạy, thứ tự nào cũng được | Biết khi nào hai tấm biển là một máy |
| Khả nghịch | Răng toàn $0$ vẫn xoay, nhưng chẳng mở được gì | Chìa không được bỏ quên mặt số nào |
| Hạng | Mặt phẳng không nhét vừa vào đường thẳng | Chứng minh nhanh rằng không có chìa |
| Nhân tử bất biến | Tấm nhãn trên ngăn kéo | So hai danh sách thay cho thử chìa |
| Bốn mặt số | Ở giữa là $x^2$ hay $x,x$ | Nhớ rằng hai đa thức là chưa đủ |

## Thử nghĩ xem

1. Một máy bốn mặt số có một cầu thang ba nấc và một cầu thang một nấc, cho số $0$. Nhãn của nó là gì? Có chìa nào từ nó sang biển trái không?
2. Một máy nhân đôi mặt số 1 và 2, nhân mặt số 3 với $5$. Hãy viết nhãn và kiểm tra rằng các bậc cộng lại bằng $3$.
3. $x-1,\ x-2$ có thể là một nhãn không?

::: {.answers}
**Lời giải.** 1. Nhãn là $x,x^3$. Biển trái có $x^2,x^2$, nên không có chìa. Ở đây ngay đa thức tối tiểu đã khác nhau, $x^3$ và $x^2$. 2. $x-2$ và $(x-2)(x-5)$, các bậc là $1+2=3$. 3. Không, vì $x-1$ không phải ước của $x-2$. Máy có $1$ và $2$ trên đường chéo mang nhãn $(x-1)(x-2)$.
:::

## Ghi chú lịch sử

**Năm mươi mốt giờ.** Nhiều năm liền, trong tủ kính của cửa hàng Bramah ở phố Piccadilly có bày một chiếc ổ khóa móc. Tấm nhãn kèm theo hứa thưởng hai trăm đồng guinea cho người thợ nào làm được dụng cụ mở nó. Năm 1851, A. C. Hobbs, một người Mỹ, xin thử. Ổ khóa được bọc trong một khối gỗ rồi bắt vít vào cửa. Ông bắt đầu ngày 24 tháng 7, và ngày 23 tháng 8 thì đưa ra ổ khóa đã mở. Các trọng tài tính ra mười sáu ngày làm việc, năm mươi mốt giờ ở trong phòng, và nhà Bramah phải trả tiền. Hobbs chỉ có một cách là thử.

*Nguồn: A. C. Hobbs và G. Dodd, "Rudimentary Treatise on the Construction of Locks", C. Tomlinson biên tập, Project Gutenberg.*
