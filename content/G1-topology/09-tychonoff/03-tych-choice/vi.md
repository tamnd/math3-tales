---
title: Mỗi đôi tất lấy một chiếc
form: 2
quote: "Chiếc nào là chiếc bên trái ạ? Thưa bà, chúng tôi cũng đang chờ bà bảo cho biết."
by: "Một đôi tất, lúc hai rưỡi sáng"
---

Để biết ai sẽ chọn cho vô hạn căn phòng sương mù, ông Bernard đặt quà cho cả cung điện. Quà chở đến trên hai chiếc xe trượt tuyết, mỗi cửa một gói. Bà cụ được nhờ đi nhận: mỗi gói giữ lại một món, phần còn lại gửi trả.

Gói quà trên chiếc xe thứ nhất đựng giày, sau mỗi cửa một đôi. Bà cụ dậy từ sớm, vì vẫn còn ngóng đôi dép đi trong nhà. Bà bảo cửa nào bà cũng lấy chiếc bên trái, rồi vào ngủ tiếp. Chỉ một câu ngắn mà bà đã chọn xong vô hạn lần.

Gói quà trên chiếc xe thứ hai đựng tất, cũng sau mỗi cửa một đôi. Hai chiếc tất cùng màu, cùng thứ len, dài bằng nhau, chỉ khác ở chỗ chiếc này không phải là chiếc kia. Bây giờ bà cụ có nói "chiếc bên trái" bao nhiêu lần cũng vô ích, người hầu chẳng biết đường nào mà lấy, vì tất làm gì có trái với phải. Bà đành tự đi. Đến cửa 1, bà cầm đại một chiếc. Đến cửa 2, lại cầm đại một chiếc. Đến cửa 19 thì đã hai rưỡi sáng, mà hành lang chẳng ngắn đi được cửa nào.

![Hình 1. Với giày thì một quy tắc là đủ. Với tất thì không ai có quy tắc nào.](figs/01-vi.svg)

::: {.verse}
**Trái và phải**

| Bà rằng: "Cứ chiếc trái thôi,
| Cửa nào cũng vậy, mang rồi để đây."
| Nói xong bà ngáp, ngủ ngay,
| Giày chưa kịp đến, trăng gầy đã lên.
| Tất thì chẳng có hai bên,
| Nửa đêm bà vẫn đứng nguyên một mình.
| Cầm lên hai chiếc cùng hình,
| Chiếc nào là trái? Làm thinh cả đôi.
:::

## Mỗi địa chỉ là một lần chọn

Bà cụ muốn gì? Bà muốn mỗi gói một món, ghi hết vào một danh sách: cửa 1 lấy chiếc này, cửa 2 lấy chiếc kia, cứ thế cho mọi cửa. Danh sách như vậy gọi là một **hàm chọn**. Ta đã biết thứ này rồi, chỉ là dưới tên khác. Gọi $X_i$ là những món trong gói quà ở cửa $i$. Một danh sách lấy ở mỗi $X_i$ một chỗ $x_i$ chính là một địa chỉ, và mọi địa chỉ gộp lại là cung điện $\prod_iX_i$. Chọn được ở mỗi đôi tất một chiếc, hay tìm được một người đang ở nhà trong cung điện toàn tất, thì cũng là một việc. (Hai chiếc ghế bành trong sương mù cũng là một đôi như thế.)

Truyện đầu tiên cho thấy: chỉ cần một phòng trống không là cả cung điện vắng tanh. Còn ngược lại thì sao? Nếu không phòng nào trống thì có ai ở nhà không? Nghe qua thì chẳng ai nghi ngờ. Nhưng *trong mỗi gói đều có gì đó* là câu nói về từng gói riêng rẽ, còn *có một danh sách cho tất cả các gói* là câu nói về mọi gói cùng một lúc. Bước từ câu thứ nhất sang câu thứ hai là một tiên đề, tức là một câu người ta chấp nhận chứ không chứng minh:

$$\text{nếu mọi }X_i\text{ đều khác rỗng thì }\prod_iX_i\text{ khác rỗng.}$$

Đó là **tiên đề chọn**. Những tiên đề khác mà người ta thường dùng để dựng nên toán học không chứng minh được câu ấy, cũng không bác bỏ được.

![Hình 2. Mỗi gói lấy một món thì được một lần chọn. Đó cũng là một địa chỉ trong cung điện của các gói quà.](figs/02-vi.svg)

Cũng nên biết khi nào thì khỏi cần đến tiên đề.

| Trong gói có | Có bao nhiêu gói | Chọn thế nào | Có cần tiên đề không? |
|---|---|---|---|
| giày | vô hạn | lấy chiếc bên trái | không cần |
| những tấm bìa ghi số $1,2,3,\dots$ | vô hạn | lấy số nhỏ nhất | không cần |
| những đoạn dây có cả hai đầu | vô hạn | lấy điểm chính giữa | không cần |
| tất | mười | lấy bằng tay, hết gói này đến gói kia | không cần |
| tất | vô hạn | chẳng ai có quy tắc | cần, hoặc cần một dạng yếu hơn |

Vậy nhiều gói chưa chắc đã cần đến tiên đề, cứ xem đôi giày thì biết. Cần tiên đề khi phải chọn vô hạn lần mà không có quy tắc nào chọn giúp. Oliver nói đôi tất nào của cậu cũng có một chiếc thủng. Thế thì tất của cậu có quy tắc, cậu thật may mắn. Chuyện đôi tất chỉ cho thấy là thiếu một quy tắc. Chuyện ấy không cho thấy rằng không thể có danh sách.

## Mảnh giấy ghim trên cửa

Trong chứng minh với giọng nói, có hai lần phải có người chọn. Biết đâu có chứng minh nào rẻ hơn? Ông Alexander đã lên núi từ năm giờ sáng, và trước khi đi ông ghim lên cửa một mảnh giấy. Trên giấy viết: *Chỉ cần thử những tấm thảm nêu tên đúng một cửa.*

Một tấm thảm nêu tên đúng một cửa có dạng *ở cửa $i$ thì trong mảnh này, còn ở mọi cửa khác đâu cũng được.* Mảnh giấy ấy chính là **bổ đề tiền cơ sở của Alexander**. Bổ đề nói: nếu mỗi cách phủ bằng những tấm thảm đơn giản như vậy đều có một phần hữu hạn phủ kín thì cung điện đã compact rồi, khỏi phải thử những cách phủ khác. Chứng minh bổ đề dài một trang, và dùng thêm một công cụ cùng họ với tiên đề chọn. Ta không kể ở đây, và tạm tin lời người giữ khóa.

Cầm mảnh giấy trong tay, Oliver trải bốn tấm thảm, mỗi tấm nêu tên đúng một cửa.

| Cửa | Căn phòng | Các tấm thảm ở cửa này cho phép | Một chỗ bị bỏ sót |
|---:|---|---|---|
| 1 | sợi dây từ $0$ đến $1$ | dưới $0{,}4$, và trên $0{,}6$ | $\frac12$ |
| 2 | ngọn đèn | tắt | sáng |
| 3 | ghế và giường | cái ghế | cái giường |
| từ 4 trở đi | gì cũng được | không tấm nào nêu các cửa này | chỗ nào cũng được |

Không ở cửa nào mà các mảnh phủ kín được căn phòng, nên cửa nào ta cũng ghi được một chỗ bị bỏ sót: $(\frac12,\text{sáng},\text{giường},\dots)$. Đó là một địa chỉ. Người ở địa chỉ ấy có đứng trên tấm thảm nào không? Tấm thảm nào cũng chỉ hỏi ở một cửa, mà đúng ở cửa ấy thì người này lại đứng sai chỗ. Vậy là người ấy phải đi chân trần.

![Hình 3. Một cung điện khác, chỉ có hai cửa, sau mỗi cửa một sợi dây, nhìn từ trên xuống. Tấm thảm nêu tên một cửa là một dải. Nếu theo mỗi chiều các dải đều để hở một khe thì hai khe cắt nhau, và ở đó có người đi chân trần.](figs/03-vi.svg)

Đọc ngược lại thì ta được một chứng minh. Giả sử những tấm thảm loại này phủ được *tất cả mọi người*. Khi ấy phải có một cửa mà các mảnh ở đó phủ kín cả căn phòng, vì nếu phòng nào cũng có chỗ bị bỏ sót thì gộp các chỗ ấy lại sẽ ra địa chỉ của một người đi chân trần. Căn phòng sau cửa ấy compact, nên chỉ cần hữu hạn mảnh trong số đó. Mà những tấm thảm ứng với các mảnh này thì phủ kín cả cung điện, vì ai cũng có một chỗ trong căn phòng ấy. Với Oliver thì chỉ cần thêm một tấm, *ở cửa 3 trên giường*. Tấm này cùng với tấm *ở cửa 3 trên ghế* phủ được mọi người, và ba tấm kia cất vào tủ.

Đây là chứng minh thứ hai của định lý Tychonoff, và trong đó không có giọng nói nào. Nhưng có một lúc ta phải lấy ở mỗi phòng một chỗ bị bỏ sót, trong vô hạn phòng cùng một lúc và không có quy tắc. Thế là lại gặp bà cụ ở cửa 19. (Còn chứng minh thứ ba thì dùng lưới, tức là những dãy có kiểu bước đi tổng quát hơn. Giá cũng bằng.)

## Tấm thẻ ghi "hết hàng"

Đến đây giáo sư Abel, người dạy toán ở Topolia, vừa lên theo chiếc xe thứ hai, mượn một cây bút chì. Ông bảo không thể có chứng minh nào rẻ hơn, và ông có thể chỉ ra vì sao. Ai biếu không bạn định lý Tychonoff thì bạn suy ra được luôn tiên đề chọn.

Ông bỏ thêm vào mỗi gói một món, đó là tấm thẻ ghi hai chữ "hết hàng". Gói nào cũng cùng một loại thẻ, nên với thẻ thì có quy tắc. *Cửa nào cũng lấy thẻ* là một địa chỉ, và cung điện mới có ít nhất một cư dân, chưa cần đến tiên đề nào.

Bây giờ mỗi gói trở thành một căn phòng compact. Muốn vậy phải nói rõ tập nào mở: tập rỗng, riêng tấm thẻ, và mọi tập chỉ bỏ ra ngoài hữu hạn món. Căn phòng này có compact không? Hãy phủ phòng bằng những mảnh mở, rồi nhìn vào một mảnh có chứa một món quà chứ không chỉ có tấm thẻ. Mảnh ấy chỉ bỏ ra ngoài hữu hạn món. Mỗi món bị bỏ ra lấy thêm một mảnh, thế là phòng được phủ kín.

![Hình 4. Các tập mở của một gói quà có thêm tấm thẻ. Mảnh nào chứa một món quà thì chỉ bỏ ra ngoài hữu hạn món.](figs/04-vi.svg)

Theo định lý Tychonoff, cung điện gồm những căn phòng ấy compact. Gọi $F_i$ là tập các cư dân có quà thật ở cửa $i$, chứ không phải tấm thẻ. Một tập là đóng nếu phần ở ngoài tập ấy là mở. Ở ngoài $F_i$ là những cư dân lấy thẻ ở cửa $i$. Họ đứng kín một tấm thảm nêu tên đúng một cửa, vì riêng tấm thẻ là một tập mở. Vậy $F_i$ đóng.

Lấy ba tập trong số đó, chẳng hạn $F_1$, $F_3$ và $F_7$. Có cư dân nào thuộc cả ba không? Có: ở cửa 1, 3 và 7 thì chọn bằng tay, còn ở mọi cửa khác thì lấy tấm thẻ. Với bao nhiêu cửa cũng làm được như vậy, miễn là hữu hạn.

Giờ đến một điều về tập đóng mà Chương 5 đã kể. *Trong một thế giới compact, cho một số tập đóng. Nếu cứ lấy hữu hạn tập nào trong đó cũng có điểm chung thì tất cả có một điểm chung.* Chẳng hạn các đoạn dây từ $0$ đến $1$, từ $0$ đến $\frac12$, từ $0$ đến $\frac13$, cứ thế mãi: đầu $0$ thuộc mọi đoạn. Lý do nằm ở cái vali. Nếu không điểm nào thuộc mọi tập đóng thì điểm nào cũng ở ngoài một tập, và các phần ở ngoài ấy là những tấm thảm mở phủ kín mọi người. Chỉ cần hữu hạn tấm là đủ, tức là có hữu hạn tập đóng không có điểm chung.

Vậy có một cư dân thuộc mọi $F_i$. Người này có quà ở mọi cửa, không cửa nào phải nhận thẻ. Đó là một lần chọn từ tất cả các gói, suy ra từ định lý mà không cần đến tiên đề.

![Hình 5. Đường nét đứt lấy quà ở ba cửa và lấy thẻ ở các cửa khác. Tính compact cho ta một đường không có tấm thẻ nào.](figs/05-vi.svg)

Đó là những chiếc tất nào? Định lý không nói, mà tiên đề cũng không nói.

## Hóa đơn của ông Bernard

Vậy định lý Tychonoff và tiên đề chọn đáng giá ngang nhau: có cái này thì làm ra được cái kia. Nhưng khi làm thế, ta đã dùng định lý cho những căn phòng thuộc loại đặc biệt. Trong một gói có vô hạn món quà, không cách nào tách được hai món bằng hai mảnh mở không chạm nhau, vì mảnh nào cũng chỉ bỏ ra ngoài hữu hạn món. Căn phòng ấy không Hausdorff. Ai chỉ xếp dây, đèn và bóng thì trả ít hơn. Ở đó giới hạn là duy nhất, như truyện trước đã kể, nên không ai phải chọn trong sương mù. Họ chỉ cần biết rằng một danh sách câu trả lời luôn bổ sung được thành một giọng nói trọn vẹn. Câu ấy gọi là **bổ đề siêu lọc**. Có tiên đề chọn thì có bổ đề siêu lọc, nhưng từ bổ đề siêu lọc thì không suy ra được tiên đề chọn.

| Thứ cần xếp vào vali | Giá |
|---|---|
| hữu hạn căn phòng compact | không mất gì |
| bao nhiêu phòng compact Hausdorff cũng được | bổ đề siêu lọc |
| bao nhiêu phòng compact cũng được, loại nào cũng được | tiên đề chọn |

Không dòng nào bớt được giá: ai xếp được chừng ấy phòng thì từ đó suy ra chính điều đã ghi ở cột giá. Với dòng cuối, ta vừa thấy tận mắt. Dòng giữa cũng đúng như thế, nhưng ở đây ta không chứng minh.

![Hình 6. Ba mức giá. Mũi tên hai chiều nghĩa là từ mỗi bên suy ra được bên kia.](figs/06-vi.svg)

Trong sách, tiên đề này còn mang hai tên khác. Một là **bổ đề Zorn**, ghi trong phần bí mật toán học bên dưới. Hai là **định lý sắp thứ tự tốt**, hứa rằng tập hợp nào cũng xếp được theo một thứ tự mà trong đó mọi phần khác rỗng đều có một phần tử đứng đầu. Nếu mọi chiếc tất trên đời đã xếp hàng như thế, bà cụ chỉ việc nói "chiếc đứng trước" rồi vào ngủ tiếp. Trong ba câu này, từ câu nào cũng suy ra được hai câu kia.

## Con đường đã đi

![Hình 7. Từ đôi giày đến tờ hóa đơn.](figs/07-vi.svg)

::: {.verse}
**Tờ hóa đơn**

| Hành lang cửa nối xa xôi,
| Chọn theo quy tắc, một lời là xong.
| Còn như quy tắc đã không,
| Muốn xin cả dãy, phải trông tiên đề.
| Vài đôi tự chọn, chẳng nề,
| Còn bao cửa khác, thẻ về thay chân.
| Vali đóng được một lần
| Là đôi nào cũng có phần chọn ra.
:::

Bà cụ xỏ một chiếc tất vào chân rồi ngồi nhìn tờ hóa đơn hồi lâu. Giá ấy cho một chiếc vali thì đắt thật. Một định lý đắt như thế thì dùng được vào việc gì?

## Bí mật toán học

> **Tiên đề chọn.** Nếu $X_i\ne\varnothing$ với mọi $i\in I$ thì $\prod_{i\in I}X_i\ne\varnothing$. Mỗi điểm $x$ của tích này là một hàm chọn, $i\mapsto x_i\in X_i$.
>
> **Bổ đề Zorn.** Cho một tập được sắp thứ tự một phần. Xích là một phần của tập mà hai phần tử nào trong đó cũng so sánh được với nhau. Nếu với mỗi xích đều có một phần tử của tập không nhỏ hơn thứ nào trong xích, thì tập có một phần tử mà không phần tử nào lớn hơn.
>
> **Bổ đề tiền cơ sở của Alexander.** Cho $\mathcal S$ là một tiền cơ sở của tô pô trên $X$. Nếu mọi phủ của $X$ bằng các tập thuộc $\mathcal S$ đều có phủ con hữu hạn thì $X$ compact.
>
> **Định lý Kelley.** Nếu mọi tích của các không gian compact đều compact thì tiên đề chọn đúng. Chứng minh dùng $Y_i=X_i\cup\{\infty\}$, với các tập mở là $\varnothing$, $\{\infty\}$ và mọi tập có phần bù hữu hạn.
>
> **Cái giá.** Trong ZF, định lý Tychonoff tương đương với tiên đề chọn. Riêng cho các không gian compact Hausdorff, định lý tương đương với bổ đề siêu lọc, một mệnh đề yếu hơn.

Ký hiệu $\varnothing$ là tập rỗng, còn $\ne$ đọc là "khác". Một tiền cơ sở là một họ tập mở mà lấy giao hữu hạn rồi lấy hợp thì được mọi tập mở. Với một tích, các tập $p_i^{-1}(U)$ làm thành một tiền cơ sở, trong đó $p_i^{-1}(U)$ gồm mọi địa chỉ có dòng $i$ thuộc tập mở $U\subseteq X_i$. Đó là những tấm thảm nêu tên đúng một cửa. Điểm $\infty$ là tấm thẻ. ZF là danh sách tiên đề thông dụng của lý thuyết tập hợp, không kể tiên đề chọn. "Tương đương trong ZF" nghĩa là từ mỗi mệnh đề và các tiên đề ấy chứng minh được mệnh đề kia. Có ba điều ta dùng mà không chứng minh: bổ đề của Alexander, sự tương đương trong trường hợp Hausdorff, và việc bổ đề siêu lọc yếu hơn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tiên đề chọn | Những đôi tất sau vô hạn cánh cửa | Nói rằng có người ở nhà nếu không phòng nào trống |
| Chọn theo quy tắc | Chiếc giày bên trái, trong lúc bà cụ ngủ | Biết khi nào không cần tiên đề |
| Bổ đề tiền cơ sở | Những dải thảm trên sàn, mỗi dải nêu tên một cửa | Thử tính compact chỉ với những phủ đơn giản nhất |
| Tấm thẻ của Kelley | Tấm thẻ "hết hàng" trong mọi gói quà | Lấy tiên đề chọn ra từ định lý Tychonoff |
| Bảng giá | Tờ hóa đơn có ba dòng | Biết một chứng minh đã dùng đến những gì |

## Thử nghĩ xem

1. Sau mỗi cửa có một gói đựng hữu hạn số nguyên dương, và không gói nào rỗng. Muốn lấy ở mỗi gói một số thì có cần tiên đề chọn không?
2. Trong chứng minh của giáo sư Abel, có người chọn bằng tay ở cửa 1, 3 và 7. Vì sao làm thế không phải là dùng tiên đề chọn?
3. Một gói có một đôi tất và tấm thẻ. Theo cách của giáo sư Abel, hãy kể ra các tập mở. Căn phòng này có Hausdorff không?

::: {.answers}
**Lời giải.** 1. Không cần. Gói nào cũng lấy số nhỏ nhất. Đó là một quy tắc.

2. Ở đó chỉ có ba lần chọn, và ba lần chọn thì làm lần lượt được. Với mọi cửa khác đã có quy tắc, đó là lấy tấm thẻ.

3. Phòng có ba món, nên tập nào cũng chỉ bỏ ra ngoài hữu hạn món, và cả $2^3=8$ tập đều mở. Mỗi món có riêng một mảnh mở, nên phòng Hausdorff. Phải là gói có vô hạn món quà thì phòng mới không Hausdorff. (Vì thế, riêng với các đôi tất thì bổ đề siêu lọc là đủ. Đó là "dạng yếu hơn" ghi trong bảng của truyện.)
:::

## Ghi chú lịch sử

**Nhà triệu phú của Russell mua ủng.** Chuyện đôi tất là của Bertrand Russell. Trong cuốn "Introduction to Mathematical Philosophy" năm 1919 có một nhà triệu phú cứ mua một đôi ủng thì mua một đôi tất, đến khi có vô hạn đôi mỗi loại. Russell viết rằng với ủng thì có thể chọn toàn chiếc phải hoặc toàn chiếc trái, còn với tất thì không thấy một nguyên tắc lựa chọn nào như vậy. Ông nói thêm rằng với những chiếc tất có thật thì bao giờ cũng tìm được một nguyên tắc nào đó, như Oliver tìm được ở đây. Ông không gọi là tiên đề chọn. Ông gọi là tiên đề nhân, và đó là thứ bà cụ cần khi đứng trước cửa 19.

*Nguồn: Bertrand Russell, "Introduction to Mathematical Philosophy", Chương 12, Project Gutenberg.*

**Hai trang giấy khép kín một vòng.** Chứng minh nào của định lý Tychonoff trong chương này cũng tốn vài lần chọn. Năm 1950, John L. Kelley chỉ ra con đường ngược lại, trong một bài báo dài hai trang trên tạp chí "Fundamenta Mathematicae". Tên bài đã nói hết: tích Tychonoff kéo theo tiên đề chọn. Bộ bách khoa triết học của Đại học Stanford xếp định lý này vào số những mệnh đề tương đương với tiên đề, và ghi thêm rằng với các không gian compact Hausdorff thì định lý yếu hơn. Tấm thẻ "hết hàng" chính là điểm ông thêm vào, chỉ là truyện này đặt cho cái tên khác.

*Nguồn: Stanford Encyclopedia of Philosophy, "The Axiom of Choice".*
