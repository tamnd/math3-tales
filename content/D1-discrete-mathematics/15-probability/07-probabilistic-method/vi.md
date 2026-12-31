---
title: Phải tồn tại, vì xác suất khác 0
form: 2
quote: "Người ta bảo tôi rằng có một sơ đồ tốt. Người ta không cho tôi địa chỉ của nó."
by: "Bà bếp của bữa sáng trên cầu"
---

Sáu giờ sáng thứ Bảy vẫn chưa có sơ đồ cho bàn đầu, nhưng đã có một chứng minh tuyệt vời rằng sơ đồ ấy tồn tại. Bà bếp đọc chứng minh hai lượt. Rồi bà hỏi thế ông thuyền trưởng tàu phà sẽ nói chuyện gì với bà Finch.

Vì trong căn bếp này, sơ đồ chẳng dính gì đến chỗ ngồi. Sơ đồ ở đây là một danh sách ghi rõ từng cặp trong hai mươi ba vị khách sáng nay nói với nhau chuyện gì: hoặc là thời tiết, hoặc là giá cá.

Điều ngài thị trưởng mong thật khiêm tốn. Trên bàn có ba liễn xúp. Quanh mỗi liễn có bảy người đứng, còn hai người nữa đi mời bánh mì, và chẳng ai nói trước được người nào sẽ đứng ở đâu. Nếu mọi cặp quanh một liễn đều được giao chuyện cá thì ai đứng đó cũng phải nghe chuyện cá cho đến khi xúp nguội. Toàn chuyện thời tiết thì cũng chẳng khá hơn. Ngài thị trưởng gọi đó là một nhóm tẻ. Ngài muốn một sơ đồ sao cho bảy người bất kỳ không bao giờ thành một nhóm tẻ.

Trong đêm Oliver đã nghĩ ra mười một sơ đồ. Có cái cho nửa bàn bên trái nói chuyện thời tiết, nửa bàn bên phải nói chuyện cá. Trong cái nào cậu cũng tìm thấy một nhóm tẻ, và sau cái thứ mười một thì cậu bắt đầu tin rằng chẳng có sơ đồ nào tốt.

Làm sao biết được là có một sơ đồ tốt, khi trong nhà chưa ai có nó trong tay?

## Sáu nhạc công và bảy mối bất hòa

Lúc năm giờ rưỡi, giáo sư Abel đã bắt đầu từ dàn kèn đồng, vì dàn kèn nhỏ hơn. Sáu nhạc công ngồi ở hai chiếc bàn bên. Giữa họ có bảy mối bất hòa, và mối bất hòa nào cũng vô hại nếu hai người ngồi khác bàn. Có tách được ít nhất bốn trong bảy mối không?

Hãy tung cho mỗi nhạc công một đồng xu: ngửa thì bàn này, sấp thì bàn kia. Khi đó cả $2^6=64$ cách xếp chỗ nặng bằng nhau. Lấy một mối bất hòa. Cứ bốn trường hợp thì có hai trường hợp hai người ấy ngồi khác bàn, nên xác suất là $\frac12$. Theo quy tắc cộng, số mối bất hòa được tách có trung bình là

$$7\cdot\frac12=3{,}5$$

Các mối bất hòa có chung người với nhau, nhưng phép cộng không để ý chuyện đó. Bây giờ chỉ cần một câu ngắn là xong. **Không thể có chuyện mọi giá trị đều nằm dưới trung bình của chúng.** Nếu cách xếp nào cũng chỉ tách được $3$ mối trở xuống thì trung bình không thể quá $3$. Mà trung bình là $3{,}5$. Vậy có một cách xếp tách được ít nhất bốn mối.

| Số mối bất hòa được tách | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Số cách xếp, trong 64 | 2 | 2 | 12 | 12 | 18 | 18 |

Với sáu nhạc công thì có thể xem hết cả sáu mươi tư cách, và quả đúng như vậy: $36$ cách tách được bốn hoặc năm mối. Còn câu ngắn kia thì chưa cần nhìn cách nào cả.

![Hình 1. Cả 64 cách xếp, chia theo số mối bất hòa được tách. Trung bình là 3,5, nên phải có gì đó nằm bên phải nó.](figs/01-vi.svg)

![Hình 2. Một trong 18 cách xếp tách được năm mối bất hòa. Hai nét đứt là hai mối còn ngồi chung bàn.](figs/02-vi.svg)

## Mỗi cặp một đồng xu

Giờ đến các đề tài. Trước khi làm với hai mươi ba khách, hãy lấy sáu khách, mỗi liễn bốn người. Họ tạo thành $15$ cặp. Hãy tung cho mỗi cặp một đồng xu: ngửa là thời tiết, sấp là cá. Được $2^{15}=32768$ sơ đồ, nặng bằng nhau cả.

Một nhóm bốn người có $6$ cặp. Các đồng xu của họ có thể rơi theo $2^6=64$ kiểu, trong đó hai kiểu là tẻ: toàn ngửa và toàn sấp. Vậy một nhóm đã chọn là nhóm tẻ với xác suất $\frac2{64}=\frac1{32}$. Có $15$ nhóm bốn người, và quy tắc cộng cho số nhóm tẻ trung bình:

$$15\cdot\frac1{32}=\frac{15}{32}\approx0{,}47$$

Các nhóm có thể có chung cặp, nhưng quy tắc cộng chẳng phiền lòng. Mà $0{,}47$ nhóm tẻ là cái gì? Làm gì có thứ ấy. Sơ đồ nào cũng có số nhóm tẻ là số nguyên, $0$ hoặc $1$ hoặc $2$, cứ thế. Nếu sơ đồ nào cũng có ít nhất một nhóm thì trung bình phải ít nhất là một. Nó lại nhỏ hơn. Vậy **có sơ đồ không có nhóm tẻ nào.**

![Hình 3. Cả 32768 sơ đồ cho sáu khách, chia theo số nhóm tẻ bốn người. Trung bình nhỏ hơn 1, nên cột ở số 0 không thể rỗng.](figs/03-vi.svg)

Ở đây kiểm tra lại cũng khớp: trong $32768$ sơ đồ có $22484$ cái không có nhóm tẻ. Có một cái còn dễ tả nữa. Hai bộ ba: trong mỗi bộ ba thì nói chuyện cá, còn giữa hai bộ ba thì nói chuyện thời tiết.

![Hình 4. Bên trái: một sơ đồ có nhóm tẻ, bốn người phía trên. Bên phải: hai bộ ba. Nhóm bốn người nào cũng có cả hai loại nét.](figs/04-vi.svg)

Còn hai mươi ba khách? Phép tính vẫn thế, chỉ có các con số là lên cân. Một nhóm bảy người có $21$ cặp, nên nó là nhóm tẻ với xác suất $\frac2{2^{21}}=\frac1{1048576}$. Có $245157$ nhóm bảy người.

$$\frac{245157}{1048576}\approx0{,}234$$

Số ấy nhỏ hơn $1$. Vậy có sơ đồ không có nhóm tẻ bảy người nào. Đó chính là chứng minh tuyệt vời kia, và nó đã xong trước khi ấm nước kịp sôi.

## Có chứng minh, chưa có sơ đồ

"Thế còn bà Finch?" bà bếp hỏi.

Chứng minh không nói. Nó cho biết có một sơ đồ tốt, nhưng không đưa sơ đồ ấy ra. Dù vậy, nó cho nhiều hơn nó hứa.

Hãy nhớ lại cái chuông và cái chiêng ở mục 15.1. Xác suất để ít nhất một trong hai thứ kêu không vượt quá tổng hai xác suất. Bây giờ có $245157$ cái chuông, mỗi nhóm bảy người một cái, và chuông kêu nếu nhóm của nó là nhóm tẻ. Xác suất để ít nhất một chuông kêu không vượt quá tổng xác suất của tất cả các chuông. Tổng ấy là $0{,}234$, và đó là một chặn trên.

Vậy một sơ đồ do đồng xu làm ra thì xấu với xác suất nhiều nhất là $0{,}234$. Nó tốt với xác suất ít nhất là $1-0{,}234$, tức là hơn $0{,}76$. Cứ thế mà tung thôi.

Có $253$ cặp. Oliver dốc hết hộp tiền tiết kiệm của trạm thời tiết ra bàn bếp rồi tung, còn Alice ghi. Một đồng cậu tung vào hũ mật ong, một đồng vào chiếc kèn tuba của dàn kèn, và đến bữa sáng nó mới chịu nhả ra. Bảy giờ kém hai mươi thì xong sơ đồ.

::: {.verse}
**Hai trăm năm mươi ba đồng xu**

| Mỗi đôi một lượt tung, ghi:
| Sấp thì giá cá, ngửa thì trời mây.
| Hai trăm năm chục xu bay,
| Thêm ba đồng nữa lăn quay khắp phòng.
| Tốt chưa? Dễ tốt. Ai mong
| Soi cho kỳ hết, thức ròng ba đêm.
| Mà nay lửa bếp đỏ thêm,
| Xúp đà bốc khói, bánh mềm vừa ra.
:::

Đó có phải là sơ đồ tốt không? Muốn biết thì phải có người xem từng nhóm trong $245157$ nhóm. Mỗi giây một nhóm thì mất hơn $68$ giờ, mà xúp thì tám giờ phải dọn. (Ai khéo hơn thì làm nhanh hơn, nhưng trước bữa sáng trong bếp chẳng có ai khéo hơn.) Vậy là có ba điều phải phân biệt. Có một sơ đồ tốt: chắc chắn. Sơ đồ *này* tốt: nhiều khả năng, với xác suất hơn $0{,}76$. Đã kiểm tra chưa: chưa.

## Trung bình lớn thì không nói gì

"Mỗi liễn bốn người thì xinh hơn," bà bếp nói, "mà năm người cũng được."

Hãy thử xem. Với các nhóm năm người trong $23$ khách, trung bình là khoảng $65{,}7$, còn với nhóm bốn người là khoảng $276{,}7$.

| Cỡ nhóm | Số nhóm | Xác suất một nhóm là tẻ | Số nhóm tẻ trung bình |
|---:|---:|---:|---:|
| 4 | 8855 | 1/32 | 276,7 |
| 5 | 33649 | 1/512 | 65,7 |
| 6 | 100947 | 1/16384 | 6,2 |
| 7 | 245157 | 1/1048576 | 0,234 |
| 8 | 490314 | 1/134217728 | 0,0037 |

Trung bình nhỏ hơn $1$ thì có sơ đồ. Lớn hơn thì câu ngắn kia im lặng, và người ta dễ tưởng im lặng là "không". Với nhóm *bốn* người thì đúng là không có sơ đồ nào: từ $18$ khách trở lên, bao giờ cũng có bốn người chung một đề tài. Với nhóm *năm* người thì có, dù trung bình là $65{,}7$, vì người ta biết một sơ đồ cho tận $42$ khách. Cả hai điều ấy thuộc về các số Ramsey ở Chương 14, và ở đây ta tin mà không chứng minh. Cách làm này chỉ biết nói "có" hoặc không nói gì. Muốn nói "không" thì cần lý lẽ khác.

![Hình 5. Số nhóm tẻ trung bình trong 23 khách. Trên trục bên trái, mỗi nấc gấp mười nấc ngay dưới nó. Dưới vạch 1 thì phải có sơ đồ. Trên vạch ấy, cách làm này không nói gì.](figs/05-vi.svg)

## Bốn tờ giấy

Bà bếp không nghe đến hết. Bà đang nhìn hình vẽ hai bộ ba nằm cạnh ổ bánh mì. Rồi bà lấy bốn tờ giấy và chép tên khách vào đó, sáu, sáu, sáu và năm người.

"Đây là bốn hội," bà nói. "Hai người cùng hội thì nói chuyện cá. Hai người khác hội thì nói chuyện thời tiết."

![Hình 6. Sơ đồ của bà bếp. Hai người cùng hội nói chuyện cá, hai người khác hội nói chuyện thời tiết.](figs/06-vi.svg)

Lấy bảy vị khách bất kỳ. Họ không thể cùng một hội cả, vì chẳng hội nào có đến bảy người. Vậy trong họ có một cặp nói chuyện thời tiết. Họ cũng không thể thuộc bảy hội khác nhau, vì chỉ có bốn hội. Vậy theo nguyên lý chuồng bồ câu ở Chương 4, có hai người cùng hội, và hai người ấy nói chuyện cá. Không bảy người nào thành nhóm tẻ, mà kiểm tra chỉ mất một phút và chẳng tốn đồng xu nào.

Oliver đếm $253$ đồng xu bỏ lại vào hộp. Chứng minh đã nói rằng có một sơ đồ tốt. Nó chưa bao giờ nói rằng sơ đồ tốt thì khó tìm. Điều đó là do cậu tự nghĩ ra, sau mười một sơ đồ hỏng.

Cậu thử làm như thế với nhóm sáu người, và năm hội, mỗi hội nhiều nhất năm người, là đủ. Ở chỗ đó trung bình là $6{,}2$, và cách làm bằng đồng xu chẳng nói được gì.

## Con đường đã đi

![Hình 7. Từ một số trung bình đến một sơ đồ phải tồn tại, rồi đến một sơ đồ mà bà bếp cầm được trong tay.](figs/07-vi.svg)

Ở mặt sau tờ giấy thứ tư, chỗ chỉ bà bếp trông thấy, có mấy dòng:

::: {.verse}
**Ở đâu đó**

| Nếu sơ đồ nào cũng
| Có nhóm tẻ, một, hai,
| Thì trung bình số nhóm
| Phải từ một, không sai.
|
| Mà nay chưa đến một:
| Có sơ đồ tốt rồi.
| Chỉ biết là có đó,
| Ở đâu, chẳng một lời.
|
| Trung bình mà trên một
| Thì lời ấy lặng thinh.
| Có hay là không có,
| Phải tìm, hoặc chứng minh.
:::

Bà bếp mang bốn tờ giấy xuống cầu, nơi sáu trăm chiếc ghế đã xếp sẵn trong ánh sáng mờ xám. Oliver giữ lại sơ đồ của đồng xu, vì cậu vẫn muốn biết nó có tốt không. Bác giữ trạm ở lại. Tối thứ Sáu, khi Oliver đang ở chén thứ chín, kim phong vũ biểu đã tụt, mà sau khi kim tụt thì xác suất mưa là một phần ba, đâu còn một phần mười nữa. Bác chưa nói với ai. Bây giờ là bảy giờ kém một phút, bác cầm bút chì, mang cuốn sổ ra cửa sổ. Có đúng một từ phải viết, và không chứng minh nào trên đời viết hộ bác được. Trời có mưa không?

## Bí mật toán học

> **Trung bình làm chứng:** biến ngẫu nhiên $X$ trên một không gian xác suất hữu hạn nhận một giá trị $\ge E(X)$ nào đó và một giá trị $\le E(X)$ nào đó, tại những kết quả có trọng lượng khác $0$.
>
> **Đếm đến số 0:** nếu $X$ chỉ nhận các giá trị $0,1,2,\dots$ và $E(X)<1$ thì $P(X=0)>0$. Vậy có một kết quả với $X=0$. Hơn nữa, $P(X=0)\ge1-E(X)$.
>
> **Sơ đồ không có nhóm tẻ:** nếu
>
> $$\binom nk\cdot2^{\,1-\binom k2}<1$$
>
> thì có thể giao hai đề tài cho các cặp của $n$ người khách sao cho không có $k$ người nào mà mọi cặp của họ cùng một đề tài.
>
> Từ $E(X)\ge1$ không suy ra được gì, cả rằng có sơ đồ như thế lẫn rằng không có.

Cách đọc các ký hiệu: $\binom nk$ là số nhóm $k$ người trong $n$ khách, $\binom k2$ là số cặp trong một nhóm. Một nhóm là nhóm tẻ với xác suất $2/2^{\binom k2}$, tức là $2^{1-\binom k2}$. Lý do của dòng thứ nhất: nếu mọi giá trị đều nhỏ hơn $m=E(X)$ thì tổng các $p(\omega)X(\omega)$ nhỏ hơn tổng các $p(\omega)\,m$, mà tổng này bằng $m$. Phần cuối của dòng thứ hai là bất đẳng thức Markov với $t=1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không thể tất cả dưới trung bình | Bảy mối bất hòa, trung bình 3,5 | Có thứ ít ra cũng tốt bằng trung bình |
| Trung bình nhỏ hơn 1 | 0,47 nhóm tẻ | Có thứ không mắc lỗi nào |
| Mỗi cặp một đồng xu | 253 đồng xu trên bàn bếp | Làm ra sơ đồ không theo khuôn mẫu nào |
| Tồn tại, tìm ra, kiểm tra | Bà bếp hỏi về bà Finch | Ba câu hỏi, chứng minh chỉ trả lời câu đầu |
| Trung bình lớn hơn 1 | Liễn bốn người, liễn năm người | Để khỏi tưởng im lặng là "không" |
| Sơ đồ có khuôn mẫu | Bốn hội trên bốn tờ giấy | Một sơ đồ kiểm tra được ngay |

## Thử nghĩ xem

1. Trong một thị trấn có $15$ mối bất hòa. Có phải bao giờ cũng chia được mọi người vào hai hội trường để tách ít nhất $8$ mối không?
2. Mười khách, mỗi liễn năm người. Có sơ đồ nào không có nhóm tẻ năm người không?
3. Oliver nói: "Số mũ đúng trung bình là $1$. Vậy phải có một buổi tối nào đó có đúng một chiếc mũ đúng." Lý lẽ ấy có ổn không?

::: {.answers}
**Lời giải.** 1. Phải. Trung bình là $7{,}5$, có cách chia đạt ít nhất mức trung bình, mà số mối bất hòa là số nguyên, nên ít nhất là $8$. 2. Có $252$ nhóm, mỗi nhóm là tẻ với xác suất $2/2^{10}=\frac1{512}$. Trung bình là $\frac{252}{512}\approx0{,}49$, nhỏ hơn $1$. Vậy có sơ đồ như thế. 3. Không. Chỉ suy ra được rằng có buổi tối được ít nhất một chiếc và có buổi tối được nhiều nhất một chiếc. Với hai chiếc mũ thì số mũ đúng là $0$ hoặc $2$, trung bình là $1$, mà đúng một chiếc thì không bao giờ xảy ra.
:::

## Ghi chú lịch sử

**Một sơ đồ cho 1024 khách.** Năm 1947, Paul Erdős đưa ra một chứng minh ngắn kiểu này. Nếu dùng đồng xu để giao hai đề tài cho các cặp của $1024$ khách thì số nhóm tẻ $20$ người trung bình nhỏ hơn $1$ rất xa, chưa đến một phần triệu triệu. Vậy có những sơ đồ không có nhóm tẻ nào. Đồng xu hầu như lần nào cũng tìm ra. Các hội của bà bếp không với tới đó: $19$ hội, mỗi hội $19$ người, mới được $361$ khách. Muốn có một quy tắc nói rõ ai nói chuyện gì với ai mà lại tốt bằng đồng xu thì khó: bản tổng quan về các bài toán này, lần cập nhật tháng Tư năm 2026, vẫn viết rằng các sơ đồ dựng theo quy tắc rõ ràng thường yếu hơn những gì lập luận bằng xác suất cho được.

*Nguồn: Stanisław Radziszowski, "Small Ramsey Numbers", The Electronic Journal of Combinatorics, Dynamic Survey DS1.18, 2026. Phép tính cho 1024 khách là của chúng tôi.*
