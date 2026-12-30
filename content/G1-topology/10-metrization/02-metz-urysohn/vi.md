---
title: Chiếc thước treo trên tường
form: 2
quote: "Đã giao: tranh, vô hạn bức. Tổng cộng: một ki-lô-gam. Đề nghị quý khách đếm lại cho đủ."
by: "Phiếu giao hàng của anh bốc vác"
---

Trong cửa hàng của ông Nagata, cái ngăn kéo cổ nhất chỉ mở được nếu kéo ngăn bên dưới trước, mà ngăn bên dưới thì đã mất tay cầm. Ba chục năm nay ông biết thế và không thấy có gì phải sửa. Ngăn nào kéo cái mở ngay, ông bảo, thì trong đó toàn đồ dùng hằng ngày, chẳng ai cất của quý vào đấy.

Trong ngăn kéo là một bản vẽ đề *Thước kiểu Urysohn*. Bên dưới có bảng kê vật liệu. Không có gỗ, không có đồng, không có vạch chia nào. Chiếc thước này làm bằng tranh, mỗi số $1, 2, 3,\dots$ một bức, kèm theo mỗi bức một cái đinh.

Oliver đã đánh cuộc chiếc thước học trò của mình rằng cậu sẽ có thứ để bỏ vào chiếc hộp rỗng mang nhãn *Thước dùng cho mọi thế giới*, và cậu cứ mong một thứ bỏ lọt hộp. Còn thành phố đang chờ thước thì xưa nay chưa ai đo. Nó chỉ có các tập mở, tức là những tập mà trong đó quanh cư dân nào cũng còn một ít chỗ trống. Làm sao nhìn vào tranh mà biết từ lò bánh đến cối xay là bao xa?

## Khoảng cách làm bằng sắc độ

Một **bức tranh** ở Topolia cho mỗi nơi $x$ trong thành phố $X$ một sắc độ $f(x)$ từ $0$ đến $1$. Trắng là $0$, đen là $1$. Màu không được nhảy bậc: quanh mỗi nơi đều có một tập mở mà trong đó sắc độ hầu như không đổi, dù ta hiểu chữ "hầu như" khắt khe đến đâu. Nhà toán học gọi đó là một **hàm liên tục** $f\colon X\to[0;\ 1]$, và muốn nói câu ấy thì không cần đến khoảng cách.

Bức thứ nhất vẽ thành phố dưới mắt một người mê sông. Chỗ nào ở bờ sông thì đen, phố càng xa sông thì càng xám rồi trắng. Bức thứ hai mê quảng trường, bức thứ ba mê ngọn đồi. Ba bức treo cạnh nhau. Ông Nagata bảo Oliver tìm lò bánh và cối xay trên từng bức, rồi cho biết sắc độ hai nơi lệch nhau bao nhiêu.

Nhưng cộng vô hạn độ lệch thì tổng có thể vô hạn. Vì vậy mỗi bức tranh có một **trọng số**: bức thứ nhất tính một nửa, bức thứ hai một phần tư, bức thứ ba một phần tám, cứ bức sau tính bằng nửa bức trước.

$$d(x,y)=\tfrac12\,|f_1(x)-f_1(y)|+\tfrac14\,|f_2(x)-f_2(y)|+\tfrac18\,|f_3(x)-f_3(y)|+\cdots$$

Hai vạch đứng nghĩa là lấy hiệu mà bỏ dấu.

| Bức tranh | Lò bánh | Cối xay | Độ lệch | Trọng số | Góp vào khoảng cách |
|---|---:|---:|---:|---:|---:|
| 1, sông | 0,2 | 1 | 0,8 | 1/2 | 0,4 |
| 2, quảng trường | 1 | 0,4 | 0,6 | 1/4 | 0,15 |
| 3, ngọn đồi | 0,4 | 0 | 0,4 | 1/8 | 0,05 |
| 4, chợ | 0,5 | 0,5 | 0 | 1/16 | 0 |
| 5, cây cầu | 1 | 0 | 1 | 1/32 | 0,03125 |
| 6, cổng thành | 0,36 | 1 | 0,64 | 1/64 | 0,01 |

![Hình 1. Sáu bức tranh đầu tiên, có đánh dấu lò bánh B và cối xay C. Dưới mỗi bức là phần góp vào khoảng cách.](figs/01-vi.svg)

Sáu phần cộng lại được $0{,}64125$. Oliver đòi xem bức số bảy, còn Alice bảo cậu ngồi xuống. Không bức tranh nào cho độ lệch lớn hơn $1$. Vậy từ bức thứ bảy trở đi, tất cả gộp lại chỉ thêm được nhiều nhất là $\frac1{128}+\frac1{256}+\cdots=\frac1{64}$, chưa đến $0{,}016$. Khoảng cách nằm giữa $0{,}641$ và $0{,}657$, mang ổ bánh mì đi thì biết thế là đủ. Ai muốn chính xác hơn thì xem thêm vài bức nữa, và chẳng bao giờ phải xem hết.

## Anh bốc vác

Buổi chiều, tranh được chở đến. Một anh bốc vác mang tất cả, cắp gọn dưới một cánh tay. Trên bản vẽ, trọng số chỉ là một thừa số trong tổng, nhưng thợ đóng khung lại hiểu thành trọng lượng thật: bức thứ nhất nặng nửa ki-lô-gam, bức thứ hai nặng một phần tư, và cả dãy tranh không có bức cuối cùng ấy cộng lại nặng một ki-lô-gam. Từ sau bức thứ mười, phần còn lại chưa nặng đến một gam.

::: {.verse}
**Anh bốc vác**

| Tranh xếp hàng dằng dặc,
| Chẳng bức nào sau cùng.
| Anh cắp nách tất cả,
| Huýt sáo bước ung dung.
|
| "Bức đầu nặng một nửa,
| Bức sau nửa phần còn.
| Qua bức mười, tất cả
| Nhẹ như chiếc lông non.
|
| "Chỉ khổ phần ký nhận,
| Bức nào cũng một tờ.
| Bức cuối thì không có.
| Ông cứ ký, tôi chờ."
:::

![Hình 2. Mọi bức tranh xếp nối nhau thành một thanh. Bức nào cũng lấp nửa phần còn thiếu, nên không bao giờ quá một ki-lô-gam.](figs/02-vi.svg)

Trong lúc ông Nagata ngồi ký, Oliver đem chiếc thước ra thử với hai cái ghế đá trong công viên, ghế trên và ghế dưới. Trên ba bức đầu, hai cái ghế có sắc độ y hệt nhau: $0{,}6$, $0{,}3$ và $0$. Cứ theo ba bức ấy thì hai cái ghế khác nhau cách nhau $0$, mà thế là phạm lời hứa. Ba lời hứa kia thì khỏi lo: từng độ lệch đã giữ thì tổng cũng giữ. Riêng chuyện hai nơi khác nhau phải có khoảng cách lớn hơn $0$ thì chỉ đúng khi có ít nhất một bức tranh cho chúng hai sắc độ khác nhau.

Vậy cần những bức tranh nào? Tranh cũng không được nhiều quá, cân nặng có luật của cân nặng. Nếu tất cả nặng một ki-lô-gam, thì nhiều nhất hai bức nặng từ nửa ki-lô-gam trở lên, nhiều nhất bốn bức nặng từ một phần tư trở lên, nhiều nhất tám bức từ một phần tám trở lên, và cứ thế. Đánh số vài bức đầu, rồi vài bức kế tiếp, rồi vài bức nữa, thì bức nào có chút trọng lượng cũng đến lượt. Một đống tranh nhiều đến mức không đánh số nổi thì không treo được lên bức tường này.

## Cần những bức tranh nào

Người vẽ là Victor, họa sĩ của Topolia. Đưa cho anh hai tập đóng không chạm nhau, trong một thành phố mà hai tập như thế bao giờ cũng tách được bằng hai tập mở, tức là một thành phố *chuẩn tắc*. Anh sẽ vẽ một bức tranh đen trên tập thứ nhất, trắng trên tập kia, và không nhảy bậc ở đâu cả. Đó là bổ đề Urysohn ở Chương 7. Anh chỉ cần có người bảo phải tô đen chỗ nào.

Muốn vậy thành phố phải có một danh sách. Hãy coi mỗi tập mở là một tấm thảm. Ở một thành phố tử tế, có những tấm thảm $B_1,B_2,B_3,\dots$ đánh số như đánh số ngày, và muốn trải kín tập mở nào thì cũng chỉ cần thảm trong danh sách ấy. Các tấm thảm được chồng lên nhau, nhưng không tấm nào được chìa ra ngoài. Trên một con phố thì những đoạn nằm giữa hai phân số là đủ: thảm từ $0$ đến $1{,}4$, từ $0$ đến $1{,}41$, từ $0$ đến $1{,}414$ và cứ thế sẽ trải kín đoạn từ $0$ đến $\sqrt2$. Một danh sách như vậy gọi là **cơ sở đếm được**.

Lấy trong danh sách hai tấm thảm, tấm nhỏ $B$ và tấm lớn $B'$. Ta gọi chúng là một **cặp tốt** nếu tấm nhỏ, tính cả mép, vẫn nằm gọn trong tấm lớn. Tấm thảm tính cả mép là bao đóng $\overline B$, nên điều này viết là $\overline B\subseteq B'$. Cứ mỗi cặp tốt, Victor vẽ một bức, đen trên $\overline B$ và trắng ở ngoài $B'$.

Trên một con phố dài, nhà cửa nằm ở mọi con số, hãy lấy tấm thảm từ $2$ đến $3$ đặt trên tấm thảm từ $1$ đến $4$. Con phố đen từ $2$ đến $3$, trắng ở trước $1$ và sau $4$, còn tại $1{,}5$ thì xám, sắc độ $0{,}5$.

![Hình 3. Một cặp thảm tốt trên con phố và bức tranh của cặp ấy. Đầu mút đứt nét không thuộc tấm thảm.](figs/03-vi.svg)

Có bao nhiêu cặp tốt? Nhiều nhất là bằng số cặp số tự nhiên, mà những cặp ấy thì đánh số được: đầu tiên là cặp $(1;\ 1)$, rồi $(1;\ 2)$ và $(2;\ 1)$, rồi ba cặp có tổng bằng $4$, và cứ thế. Cứ lần theo danh sách ấy mà bỏ đi những cặp không tốt, ta có bức số $1$, bức số $2$, bức số $3$, và cặp tốt nào cũng có đinh để treo.

![Hình 4. Bốn tấm thảm trên một con phố và các cặp của chúng xếp thành một danh sách. Con số là lượt của mỗi cặp, ô màu cam có đinh là cặp tốt.](figs/04-vi.svg)

Bấy nhiêu tranh đã đủ chưa? Lấy một nơi $x$ bất kỳ và một tập mở $U$ bất kỳ chứa $x$. Trong danh sách có tấm thảm $B'$ chứa $x$ và nằm trong $U$. Giờ thành phố phải có thêm một tính chất nữa, gọi là **chính quy**: trong mỗi tập mở chứa $x$ đều có một tập mở nhỏ hơn chứa $x$ mà tính cả mép vẫn nằm gọn bên trong, và mỗi nơi đứng một mình là một tập đóng. Vậy trong $B'$ còn chỗ cho một tấm thảm $B$ chứa $x$ và làm với $B'$ thành một cặp tốt. Bức tranh của cặp này đen tại $x$ và trắng ở mọi chỗ ngoài $U$. Nói gọn: ai đứng ngoài $U$ thì thế nào cũng có một bức tranh thấy người ấy khác $x$.

Hai cái ghế đá thế là yên tâm. Cho $U$ là cả thành phố bỏ đi ghế dưới. Tập này mở, vì một nơi đứng một mình là tập đóng. Vậy có một bức tranh trên đó ghế trên đen còn ghế dưới trắng.

## Thước có làm hỏng thành phố không?

Chiếc thước nào cũng có các tập mở riêng, đó là những tập mà quanh mỗi nơi trong tập đều có một quả cầu nằm gọn bên trong. Thước *vừa* nếu đó đúng là các tập mở thành phố đã có từ trước. Ông Nagata có hai phép thử, chưa qua đủ thì ông không bán.

*Phép thử thứ nhất: trong mỗi tập mở của thành phố, quanh mỗi nơi có quả cầu nào không?* Lấy $x$ trong tập mở $U$. Có một bức tranh đen tại $x$ và trắng ở ngoài $U$, chẳng hạn bức số $5$. Khi ấy nơi nào ngoài $U$ cũng lệch $1$ ngay trên riêng bức này, nên cách $x$ ít nhất $\frac1{32}$. Vậy quả cầu tâm $x$ bán kính $\frac1{32}$ không ra khỏi $U$. Chỉ một bức tranh là đủ.

*Phép thử thứ hai: quả cầu nào của thước cũng là tập mở của thành phố chứ?* Lấy quả cầu tâm $x$ bán kính $\frac14$. Từ bức thứ tư trở đi, các bức tranh gộp lại chỉ nặng $\frac18$, nên dù vẽ gì chúng cũng không góp được hơn thế. Ba bức đầu thì không nhảy bậc. Vậy có ba tập mở chứa $x$, mỗi tập dành cho một bức, trong đó bức ấy thay đổi chưa đến $\frac18$. Trong phần chung của ba tập, ba bức đầu gộp lại góp chưa đến $\frac12\cdot\frac18+\frac14\cdot\frac18+\frac18\cdot\frac18$, tức là cũng chưa đến $\frac18$. Thế nên cả phần chung ấy cách $x$ chưa đến $\frac18+\frac18=\frac14$. Bán kính nhỏ hơn thì cần nhiều bức hơn, nhưng bao giờ cũng chỉ hữu hạn bức, mà phần chung của hữu hạn tập mở là tập mở. Một nơi $y$ khác trong quả cầu cách $x$ một khoảng $s$ nhỏ hơn $\frac14$. Quanh $y$ ta làm y như vậy với $\frac14-s$ thay cho $\frac14$, và nhờ lời hứa về đường vòng, không ai ở đó ra khỏi quả cầu tâm $x$.

![Hình 5. Hai phép thử. Bên trái, chỉ một bức tranh đã giữ mọi người lạ ở ngoài quả cầu. Bên phải, ba tập mở có một phần chung, trong đó ba bức đầu hầu như không đổi.](figs/05-vi.svg)

Vậy trọng số làm hai việc. Trọng số giữ cho tổng hữu hạn, và khiến cho chỉ vài bức đầu tiên quyết định thế nào là gần.

## Bản vẽ dừng ở đâu

Đó là **định lý Urysohn**, nói theo cách ngày nay: thành phố chính quy có cơ sở đếm được thì có thước vừa. (Người họa sĩ cần một thành phố chuẩn tắc, mà thành phố chính quy có cơ sở đếm được thì bao giờ cũng chuẩn tắc. Điều này ta lấy từ Chương 6.) Bỏ điều kiện nào cũng hỏng.

| Thành phố | Thiếu gì | Hỏng ở đâu |
|---|---|---|
| Hai viên đá có chung mọi tập mở | Không chính quy | Bức tranh nào không nhảy bậc cũng cho hai viên cùng một sắc độ, nên $d=0$ |
| Phố Mũi Tên, nơi cửa sổ nào cũng nhìn sang phải và các tập mở ghép từ những đoạn phố $[a;\ b)$ | Không có cơ sở đếm được | Tranh thì đủ, nhưng nhiều đến mức không đánh số nổi, và chẳng có thước nào vừa |
| Thành phố đông đến mức không đánh số nổi cư dân, mỗi người ở một mình trong một tập mở | Không có cơ sở đếm được | Bản vẽ chịu thua, vậy mà vẫn có thước vừa: thước nói $1$ cho mọi cặp nơi khác nhau |

Dòng cuối làm Oliver mừng, còn ông Nagata thì trầm ngâm. Đã có thước thì thành phố chắc chắn chính quy, nhưng chưa chắc có cơ sở đếm được. Vậy định lý không bao giờ hứa hão, chỉ có điều bỏ sót. Nó tìm ra những thành phố có thước thỏa thêm một điều: có một danh sách đánh số các nơi, sao cho tập mở nào cũng chứa một nơi trong danh sách, như các phân số trên con phố. Có những nơi ấy thì các quả cầu bán kính $1,\ \frac12,\ \frac13,\dots$ quanh chúng cho ta một danh sách thảm. Ngược lại, có danh sách thảm thì trên mỗi tấm lấy một nơi là được những nơi ấy.

## Con đường đã đi

![Hình 6. Từ danh sách thảm đến chiếc thước vừa.](figs/06-vi.svg)

Trên tường cửa hàng, giữa bức số $3$ và bức số $4$, có treo tờ hướng dẫn:

::: {.verse}
**Cách dùng**

| Đứng xem hai chỗ trong tranh,
| Bức sau tính nửa, để dành cộng chung.
| Một tranh chặn khách ngoài vùng,
| Mấy tranh đầu dãy đón cùng người thân.
| Không danh sách thảm, dừng chân:
| Victor gác cọ, tần ngần chẳng tô.
:::

Chiếc thước đã xong và đo đúng, nhưng không bỏ vào hộp được. Nó cần một bức tường, mà bức tường thì phải khá dài. Alice nhận ra một chuyện khác. Đứng trước dãy tranh, mỗi nơi biến thành một dãy sắc độ: lò bánh là $(0{,}2;\ 1;\ 0{,}4;\dots)$, cối xay là $(1;\ 0{,}4;\ 0;\dots)$. Đọc lên nghe như địa chỉ trong một cung điện có vô hạn căn phòng, mỗi phòng một con số.

Đúng lúc ấy, một mẩu giấy của ông thủ thư Bernard luồn qua khe cửa. Ông đang trông coi một cung điện y như thế, và phòng nào ở đó cũng có thước riêng. Có thể gộp vô hạn chiếc thước thành một chiếc duy nhất không?

## Bí mật toán học

> **Định lý Urysohn:** không gian chính quy $X$ có cơ sở đếm được $\mathcal B$ thì khả metric. (Ở đây chính quy bao gồm cả điều kiện mỗi điểm là một tập đóng.)
>
> **Chiếc thước:** với mỗi cặp $B,B'\in\mathcal B$ mà $\overline B\subseteq B'$, lấy một hàm liên tục $f\colon X\to[0;\ 1]$ có $f=1$ trên $\overline B$ và $f=0$ ngoài $B'$. Đánh số các hàm này là $f_1,f_2,\dots$ và đặt $d(x,y)=\sum_{n=1}^\infty2^{-n}|f_n(x)-f_n(y)|$.
>
> **Vì sao thước vừa:** với $x\in U$, $U$ mở, có một $n$ sao cho $f_n(x)=1$ và $f_n=0$ ngoài $U$, nên $B(x,2^{-n})\subseteq U$. Theo chiều ngược lại, $\sum_{n>N}2^{-n}=2^{-N}$, nên ở gần $x$ chỉ có hữu hạn $f_n$ quyết định.
>
> **Phép nhúng:** $x\mapsto(f_1(x),f_2(x),\dots)$ biến $X$ thành một không gian con của $[0;\ 1]^{\mathbb N}$. Với không gian chính quy, có cơ sở đếm được cũng là khả metric và có một tập đếm được trù mật.

Ký hiệu $\sum$ nghĩa là cộng lại với $n=1,2,3$ và cứ thế, còn $2^{-n}$ là $\frac1{2^n}$, trọng số của bức tranh thứ $n$. Câu "$f=1$ trên $\overline B$" nói rằng $f$ có giá trị $1$ tại mọi điểm của $\overline B$. Không gian $[0;\ 1]^{\mathbb N}$ có các điểm là mọi dãy $(t_1,t_2,t_3,\dots)$ gồm những số từ $0$ đến $1$. Không gian con là một phần của một không gian, và tập mở của nó là những gì các tập mở của cả không gian để lại trong phần ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\sum2^{-n}\lvert f_n(x)-f_n(y)\rvert$ | Hai nơi đứng trước một dãy tranh | Lấy sắc độ làm ra khoảng cách |
| Trọng số | Anh bốc vác cắp một ki-lô-gam dưới cánh tay | Giữ tổng hữu hạn, và cho những bức tranh ở xa im tiếng |
| Cặp tốt | Tấm thảm nhỏ nằm trên tấm lớn, tính cả mép | Biết cần những bức tranh nào |
| Cơ sở đếm được | Danh sách thảm đánh số như đánh số ngày | Cho mỗi bức tranh một cái đinh |
| Chính quy | Trong tấm thảm nào cũng còn chỗ cho một tấm nhỏ hơn | Tìm được tranh cho mỗi nơi và mỗi tập mở |
| Hai phép thử | Một bức cho người ngoài, ba bức cho người trong | Chứng minh rằng thước vừa |

## Thử nghĩ xem

1. Hai nơi có cùng sắc độ trên mười bức tranh đầu. Có thể nói gì về khoảng cách giữa chúng?
2. Có người treo tranh theo thứ tự khác, ngọn đồi lên đầu còn dòng sông xuống thứ ba. Khoảng cách từ lò bánh đến cối xay có đổi không? Các tập mở có đổi không?
3. Vì sao không ai cho được mọi bức tranh cùng một trọng số, dù trọng số ấy nhỏ đến đâu?

::: {.answers}
**Lời giải.** 1. Nhiều nhất là $\frac1{1024}$, vì tất cả những bức sau gộp lại cũng chỉ nặng chừng ấy. Khoảng cách không nhất thiết bằng $0$. 2. Khoảng cách có đổi: giờ ngọn đồi góp $\frac12\cdot0{,}4=0{,}2$, còn dòng sông góp $\frac18\cdot0{,}8=0{,}1$. Các tập mở thì vẫn thế, vì treo theo thứ tự nào thì cũng qua cả hai phép thử. 3. Nếu có vô hạn bức tranh cho hai nơi độ lệch $1$ thì cộng mãi những phần bằng nhau sẽ ra vô hạn. Hơn nữa, trọng số bằng nhau thì những bức ở xa không bao giờ im tiếng, nên phép thử thứ hai sẽ hỏng.
:::

## Ghi chú lịch sử

**Buổi sáng 17 tháng 8.** Pavel Urysohn sinh năm 1898. Mùa hè năm 1924, ông cùng người bạn Pavel Aleksandrov đi thăm các nhà toán học ở châu Âu. Trong một lá thư đề ngày 11 tháng 8, Felix Hausdorff đã bàn về định lý metric hóa của Urysohn. Sau đó hai người bạn đi nghỉ ở một làng chài vùng Brittany, và ở đó họ vẫn làm việc. Sáng 17 tháng 8, Urysohn bắt đầu viết một bài báo mới. Ngay hôm ấy, ông chết đuối khi bơi ngoài Đại Tây Dương, lúc mới 26 tuổi. Trong hai năm sau, Aleksandrov dành một phần thời gian ở Hà Lan, làm việc với Brouwer để chuẩn bị cho in bài báo của bạn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pavel Samuilovich Urysohn" và "Pavel Sergeevich Aleksandrov", MacTutor.*

**Chuẩn tắc hay chính quy?** Bài báo có định lý được in năm 1925. Theo đó, một không gian Hausdorff có cơ sở đếm được thì khả metric khi và chỉ khi chuẩn tắc. Một năm sau, Andrei Tychonoff chứng minh rằng có thể thay "chuẩn tắc" bằng "chính quy". Vậy định lý như trong truyện này là công của cả hai người.

*Nguồn: D. Rolfsen, "Alternative metrization proofs", Canadian Journal of Mathematics 18 (1966), trang 750 đến 757.*
