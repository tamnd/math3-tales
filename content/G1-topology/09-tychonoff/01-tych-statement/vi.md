---
title: Địa chỉ viết mãi không xong
form: 2
quote: "Cho tôi đặt một đôi dép, giao về địa chỉ sau đây, xem tiếp tờ sau."
by: "Bà cụ trong cung điện, tờ thứ 412 của đơn đặt hàng"
---

Bà cụ ngồi viết địa chỉ của mình từ hôm thứ Hai, đến thứ Năm vẫn chưa tới chỗ dán tem. Mà bà chỉ muốn đặt mua một đôi dép đi trong nhà.

Bà sống trong tòa cung điện giữa thung lũng tuyết, ở miền bắc Topolia. Cung điện có một hành lang, dọc hành lang là một dãy cửa gỗ sồi: 1, 2, 3, cứ thế mãi, không có cửa cuối cùng. Người trong cung điện cũng không ở như người thường, kẻ phòng này người phòng kia. Ai cũng có một chỗ trong mọi căn phòng, và lúc nào cũng đang ở nhà trong tất cả các phòng ấy.

| Cửa | Sau cửa có gì | Chỗ của bà cụ |
|---:|---|---|
| 1 | một sợi dây từ 0 đến 1, có cả hai đầu | $\frac12$, ngay chính giữa |
| 2 | mép một chiếc bàn tròn | hướng ba giờ |
| 3 | một cái ghế và một cái giường, ở giữa không có gì | cái giường |
| 4 | mặt ngoài một quả bóng lớn | đúng đỉnh bóng |
| 5 | lại một sợi dây từ 0 đến 1 | đầu 0 |

Vậy địa chỉ của bà là $x=(\frac12,\text{ba giờ},\text{giường},\text{đỉnh},0,\dots)$, và chính ba dấu chấm ở cuối làm bà bận đến tận hôm nay. Chỉ cần sửa một mục thôi là thành địa chỉ của người khác.

![Hình 1. Một cư dân có một chỗ sau mỗi cánh cửa. Gộp tất cả những chỗ ấy lại thì được địa chỉ của bà cụ.](figs/01-vi.svg)

Gom hết mọi địa chỉ có thể có, ta được **tích** của các căn phòng. Nếu gọi $X_i$ là căn phòng sau cửa $i$ thì tích được viết là $\prod_i X_i$. Mỗi địa chỉ lấy ở mỗi phòng $X_i$ đúng một chỗ $x_i$. (Cửa cũng chẳng cần đánh số. Có những cung điện mà mỗi điểm của một đường thẳng ứng với một cánh cửa, không hành lang nào dài cho đủ. Những điều kể dưới đây vẫn đúng cho cả những cung điện ấy.)

Ông Bernard, người thủ thư già của Topolia, đứng giữa sảnh với chiếc vali da. Đi cùng ông có Oliver, cậu bé luôn muốn luật lệ phải thật chính xác, và Alice, cô bé hay đi tìm xem luật hỏng ở chỗ nào. Cư dân cung điện muốn ra biển ở cho hết mùa đông. Họ không thấy có lý do gì phải bỏ nhà lại, nên đã mời ông đến.

Vali của ông Bernard chỉ chứa được những thế giới **compact**. Đó là những thế giới mà hễ đem thảm mở phủ kín, dù dùng bao nhiêu tấm, thì chỉ cần giữ lại một số hữu hạn tấm trong đó là vẫn kín. Không phải phòng nào cũng qua được phép thử này. Bạn hãy lấy một sợi dây bị mất đầu $0$. Một tấm thảm phủ hết phần dây trên $\frac12$, tấm sau phủ hết phần trên $\frac13$, tấm sau nữa phủ hết phần trên $\frac14$, cứ thế mãi. Tất cả gộp lại thì kín dây, nhưng giữ lại hữu hạn tấm thì bao giờ cũng hở một mẩu ở cạnh cái đầu đã mất.

Ở cung điện này thì ông Bernard đã thử từng phòng, và phòng nào cũng compact, để riêng ra thì phòng nào cũng vào vali được. Nhưng thứ phải xếp vào vali là tập hợp mọi địa chỉ kia. Tập hợp ấy có vào được không?

## Bác đưa thư bị cóng tay

Muốn trải thảm thì trước hết phải biết trong cung điện, tập nào là tập mở. Cung điện có hẳn một điều luật về chuyện này, và điều luật ấy bắt nguồn từ bác đưa thư.

Trong một căn phòng thì dễ thôi. Một tập là mở nếu quanh mỗi chỗ của tập ấy, mọi thứ ở đủ gần cũng thuộc tập ấy, chẳng hạn đoạn dây từ $0{,}4$ đến $0{,}6$ bỏ đi hai mép. Phần dây dưới $\frac12$ cũng mở, dù có chứa đầu $0$, vì phía bên kia đầu dây chẳng còn dây nữa. Cái giường sau cửa 3, đứng riêng một mình, cũng là một tập mở, vì sát cạnh giường chẳng có gì.

Nhưng những ai mới là hàng xóm của bà cụ? Bác đưa thư đọc được ba dòng địa chỉ, có khi ba mươi dòng, ai cho thêm tiền thì bác đọc cả nghìn dòng. Rồi tay bác cóng lại, và bác xỏ găng vào. Thế nên một khu trong cung điện trông như thế này: *ở cửa 1 thì nằm giữa $0{,}4$ và $0{,}6$, ở cửa 3 thì trên giường, ở cửa 7 thì trên nửa trên của quả bóng trong đó, còn ở mọi cửa khác thì đâu cũng được.*

![Hình 2. Một khu nêu ra một tập mở sau hữu hạn cánh cửa. Mép vẽ nét đứt không thuộc tập ấy. Sau các cửa còn lại, chỗ nào cũng được.](figs/02-vi.svg)

Luật chính xác là thế này. Một khu nêu ra một tập mở $U_i\subseteq X_i$ sau hữu hạn cánh cửa $i$, còn sau mọi cửa khác thì lấy cả căn phòng. Một tập mở của cung điện là một khu, hoặc bao nhiêu khu gộp lại cũng được. Điều luật này có tên là **tô pô tích**.

Oliver bảo thế này thì khu gì, thế này là nửa tòa cung điện rồi. Cậu nói cũng có phần đúng. Có ông nọ giống bà cụ ở các cửa 1, 3 và 7, ngoài ra không giống ở một cửa nào nữa, vậy mà vẫn được tính là hàng xóm của bà. Oliver bèn lấy bút chì vẽ một bản thiết kế thứ hai. Vẫn những cánh cửa ấy, vẫn những cư dân ấy, nhưng ở đây một khu được phép nêu ra một tập mở sau tất cả các cửa cùng một lúc. Đó là **tô pô hộp**. Cậu thấy luật của mình chính xác hơn hẳn, và không hiểu người ta có thể chê vào đâu.

::: {.verse}
**Bác đưa thư**

| Đọc xong dòng một, dòng hai,
| Dòng ba, dòng bốn, vẫn dài chưa thôi.
| Dòng năm, dòng sáu vừa rồi,
| Đến dòng thứ bảy, bác ngồi hắt hơi.
| "Còn bao nhiêu cửa, xin mời
| Ở đâu tùy thích, tôi thôi từ đây."
| Nói xong, xỏ lại găng tay,
| Bác về nhấp chén trà ngay bên lò.
:::

## Năm tấm thảm, hay bao nhiêu cũng thiếu

Để so hai bản thiết kế, ông Bernard chọn loại phòng nhỏ nhất mà ông biết. Sau mỗi cánh cửa chỉ có đúng một ngọn đèn, tắt hoặc sáng, ghi là $0$ hoặc $1$. Mỗi cư dân bây giờ là một dãy số 0 và 1 kéo dài vô tận, chẳng hạn $0110010\dots$ Phòng nào cũng chỉ có hai chỗ, nên phòng nào cũng compact.

Giờ thì trải thảm. Đứng trên tấm thảm 1 là những cư dân có ngọn đèn sáng đầu tiên ở cửa 1. Trên tấm thảm 2 là những người có ngọn đèn sáng đầu tiên ở cửa 2, cứ thế, mỗi cửa một tấm. Muốn biết mình có thuộc tấm thảm 5 hay không, bạn chỉ phải đọc năm dòng địa chỉ. Vậy những tấm thảm này mở trên cả hai bản thiết kế.

Chỉ còn đúng một người đứng chân trần. Đó là ông cư dân mà đèn trong phòng nào cũng tắt, $0000\dots$ Ta cứ gọi ông là người ngủ. Người ngủ cần thêm một tấm thảm, và đến đây hai bản thiết kế rẽ sang hai ngả.

Theo luật của bác đưa thư, tấm thảm dành cho người ngủ phải chứa trọn một khu quanh ông, chẳng hạn: *đèn ở các cửa 1 đến 4 đều tắt, còn ở mọi cửa khác thế nào cũng được.* Nhưng thế thì ông đâu có đứng một mình. Ai có ngọn đèn sáng đầu tiên từ cửa 5 trở đi cũng đứng cả trên đó. Vậy là tấm thảm 5 cất được vào tủ, tấm 6 cũng thế, tấm 7 cũng thế, và mọi tấm sau nữa.

| Thảm | Ai đứng trên đó | Ví dụ |
|---|---|---|
| 1 | cửa 1 có đèn sáng | $1011\dots$ |
| 2 | tắt, rồi sáng | $0110\dots$ |
| 3 | tắt, tắt, rồi sáng | $0010\dots$ |
| 4 | ba lần tắt, rồi sáng | $0001\dots$ |
| của người ngủ | cửa 1 đến cửa 4 đều tắt | $0000\,1\dots$ và $0000\,0\dots$ |

Còn lại năm tấm, và năm tấm phủ kín mọi người. Nếu bác đưa thư đọc tới nghìn dòng rồi mới xỏ găng thì cần $1001$ tấm. Đống thảm ấy cao lắm, nhưng vẫn hữu hạn, vì rồi bác cũng phải thôi đọc.

![Hình 3. Bản thiết kế của bác đưa thư. Thảm của người ngủ chứa luôn mọi người có bốn ngọn đèn đầu đều tắt, nên từ tấm số 5 trở đi không cần nữa.](figs/03-vi.svg)

Theo luật của Oliver thì được phép nói: *cửa 1 tắt, cửa 2 tắt, cửa 3 tắt, và mọi cửa khác đều tắt.* Đó là một khu hẳn hoi, và trong khu ấy chỉ có mỗi người ngủ. Bây giờ bạn thử bỏ tấm thảm 100 đi. Những ai có ngọn đèn sáng đầu tiên ở cửa 100 lập tức phải đứng trên sàn lạnh, vì không tấm nào khác có họ. Bỏ tấm nào cũng vậy. Không tấm nào thừa, thành ra cần đến vô hạn tấm.

![Hình 4. Bản thiết kế của Oliver. Người ngủ có một tấm thảm riêng, và mọi tấm khác đều phải giữ lại.](figs/04-vi.svg)

Thế là cung điện thứ hai không vào được vali, dù phòng nào của cung điện ấy cũng vào được. Còn với cung điện thứ nhất, ta mới thử có một cách phủ, trong khi compact nghĩa là *mọi* cách phủ đều phải qua được. Và đúng là cách phủ nào cũng qua được. Đó là **định lý Tychonoff**: tích của các căn phòng compact, với tô pô tích, là compact, dù chỉ có hai cánh cửa hay có vô hạn cánh cửa. Vì sao không cách phủ nào làm khó được cung điện thì phải kể thành một truyện riêng, truyện ngay sau đây.

## Luật chính xác quá thì hỏng việc

Kể cũng lạ, luật thô hơn lại là luật tốt hơn. Nhưng thêm một tập mở là thêm một tấm thảm có thể đem ra trải, tức là thêm một cơ hội để rơi vào cảnh cần vô hạn tấm. Tô pô tích có vừa đủ tập mở để nhìn được vào từng căn phòng, không thừa.

Còn một lý do thứ hai. Bạn hãy hình dung một người đi dạo trong tòa cung điện mà sau cửa nào cũng có một sợi dây. Vào thời điểm $t$, người ấy đứng ở vạch $t$ sau tất cả các cửa cùng một lúc: $(t,t,t,\dots)$. Nhìn trong từng phòng thì đó là một cuộc đi bộ êm ả từ $0$ đến $1$, không hề nhảy cóc. Theo luật của bác đưa thư, cả cuộc đi trong cung điện cũng không có cú nhảy nào, vì mỗi khu chỉ hỏi đến hữu hạn phòng, mà trong từng phòng ấy người đi dạo vẫn bước êm.

Theo luật của Oliver, hãy lấy khu này: *ở cửa $n$ thì phải dưới $\frac1n$, với mọi $n$.* Lúc $t=0$ người đi dạo ở trong khu. Lúc $t=0{,}3$ thì đã ra ngoài, vì $0{,}3$ không dưới $\frac14$, và cửa 4 lắc đầu. Lúc $t=0{,}01$ thì cửa 100 lắc đầu. Thời điểm $t$ sát lúc đầu đến mấy thì vẫn có những cửa $n$ xa đến mức $\frac1n$ không vượt quá $t$, và những cửa ấy lắc đầu. Vậy không ai chỉ ra được dù chỉ một thời điểm sau lúc xuất phát mà người ấy còn ở trong vùng quanh điểm xuất phát. Đó là một vết rách, dù trong từng phòng chẳng có gì rách cả.

![Hình 5. Lúc t = 0,3 người đi dạo đứng ở vạch 0,3 sau mỗi cánh cửa. Khu này mỗi cửa một hẹp dần, và từ cửa 4 trở đi thì người ấy ở ngoài.](figs/05-vi.svg)

| | Bản thiết kế của bác đưa thư | Bản thiết kế của Oliver |
|---|---|---|
| Tên | tô pô tích | tô pô hộp |
| Một khu được nêu tập mở sau | hữu hạn cánh cửa | bao nhiêu cánh cửa tùy ý |
| Cuộc đi không nhảy cóc trong từng phòng | cũng không nhảy cóc trong cung điện | có khi bị rách |
| Phòng nào cũng compact | thì cung điện compact | cung điện vẫn có thể không compact |
| Nếu cung điện chỉ có hữu hạn cửa | giống hệt bản kia | giống hệt bản kia |

Còn một cái bẫy, và Alice đã sa vào. Cô chọn cung điện mà sau cửa nào cũng có một sợi dây, rồi gom những cư dân tránh xa cả hai đầu dây ở mọi phòng. Tập này có mở không? Trong từng phòng thì có. Nhưng thử hỏi bác đưa thư xem. Bác đọc địa chỉ đến một dòng nào đó, và ở cánh cửa kế tiếp, khu của bác cho đứng đâu cũng được, kể cả ở đầu $0$. Vậy không khu nào nằm lọt trong tập của Alice, và theo luật của bác thì tập ấy không mở. Theo luật của Oliver thì mở.

## Vì sao không thể xếp từng phòng một

Oliver đề nghị xếp cung điện vào vali dần dần. Hai phòng compact thì có tích compact, Chương 5 đã cho thấy điều ấy nhờ những cái ống. Một cái ống gồm mọi địa chỉ có mục ở cửa 1 nằm gần một chỗ đã chọn. Hữu hạn tấm thảm phủ kín được một cái ống như thế, và hữu hạn cái ống là đủ cho cả phòng thứ nhất. Vậy cứ gộp phòng 1 với phòng 2 coi như một phòng. Rồi thêm phòng 3, thêm phòng 4, cứ thế mà làm.

Cách ấy hoàn toàn đúng, và cho ta định lý với một nghìn cửa, với một triệu cửa. Nhưng đi đến bước nào cũng vẫn chưa xếp xong vô hạn phòng. Còn nếu làm từ đầu kia, coi cung điện là phòng 1 cộng với phần còn lại, thì phần còn lại là một hành lang bắt đầu từ cửa 2 và không có cửa cuối cùng. Hành lang ấy vẫn dài y như trước, và vẫn đặt ra đúng câu hỏi cũ.

![Hình 6. Bớt đi một cánh cửa, phần còn lại vẫn dài bằng cả hành lang. Đi từng bước thì không bao giờ tới cuối.](figs/06-vi.svg)

Chỉ có một trường hợp chẳng phải xếp gì cả. Nếu sau một cánh cửa nào đó không có lấy một chỗ nào thì không ai điền được dòng địa chỉ ấy, không ai có địa chỉ trọn vẹn, và cả tòa cung điện vắng tanh.

## Con đường đã đi

![Hình 7. Từ một địa chỉ dài đến định lý.](figs/07-vi.svg)

Mọi chuyện đều treo trên hai chữ "hữu hạn" trong điều luật của bác đưa thư. Một khu chỉ hỏi đến hữu hạn cánh cửa, nên tấm thảm phủ được một cư dân thì cũng phủ luôn một đám đông quanh người ấy. Vì sao nhờ vậy mà những phòng compact luôn cho một cung điện compact thì truyện sau sẽ kể.

::: {.verse}
**Hai bản thiết kế**

| Cửa nhiều đến mấy cũng xong,
| Mỗi lần chỉ hỏi vài phòng mà thôi.
| Thảm này phủ được bao người,
| Vali khép lại, ta rời tuyết rơi.
| Còn như hỏi khắp mọi nơi,
| Mỗi người một tấm, chẳng ngồi được chung.
| Rút đi một tấm thảm nhung,
| Có người chân lạnh đứng cùng gió đông.
:::

Tối hôm ấy, chiếc ống nói ngoài sảnh bỗng kêu lạch xạch, và một giọng nói chúc cả nhà buổi tối tốt lành. Có ai đó đang ở nhà mà không có tên trong cuốn sổ nào. Làm sao tìm được một cư dân, khi địa chỉ của người ấy chưa ai từng đọc đến cuối?

## Bí mật toán học

> **Tích.** Cho các không gian $X_i$ với $i$ thuộc một tập chỉ số $I$ lớn tùy ý. $\prod_{i\in I}X_i$ là tập hợp mọi họ $x=(x_i)_{i\in I}$ với $x_i\in X_i$.
>
> **Tô pô tích.** Các tập mở cơ sở là những tập $\prod_i U_i$, trong đó mỗi $U_i$ mở trong $X_i$ và $U_i=X_i$ với mọi $i$ trừ ra hữu hạn chỉ số. Trong **tô pô hộp**, điều kiện cuối cùng được bỏ đi. Khi $I$ hữu hạn thì hai tô pô trùng nhau.
>
> **Định lý Tychonoff.** Nếu mọi $X_i$ đều compact thì $\prod_{i\in I}X_i$ với tô pô tích là compact.
>
> **Tô pô hộp thì hỏng.** Tích của vô hạn bản $\{0,1\}$ với tô pô hộp là một không gian rời rạc vô hạn, nên không compact.

Dấu $\prod$ là chữ P hoa của tiếng Hy Lạp, viết tắt cho "tích" (product), còn $i\in I$ cho biết $i$ chạy qua tập chỉ số $I$, tức là tập tất cả các cửa. Một họ chính là một địa chỉ: mỗi cửa một mục. "Trừ ra hữu hạn chỉ số" nghĩa là được phép có ngoại lệ, nhưng số ngoại lệ phải đếm được đến hết. Một không gian là rời rạc nếu mỗi điểm đứng riêng đã là một tập mở. Tích hữu hạn của các không gian compact là compact, điều này chứng minh bằng những cái ống trong truyện. Với vô hạn thừa số thì cần một chứng minh mới.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích | Bà cụ có một chỗ trong mọi căn phòng | Gộp nhiều thế giới làm một |
| Tô pô tích | Bác đưa thư thôi đọc giữa chừng | Nói ai là hàng xóm chỉ bằng hữu hạn câu hỏi |
| Định lý Tychonoff | Năm tấm thảm, và một tủ đầy thảm thừa | Biết rằng tích của bao nhiêu phòng compact cũng compact |
| Tô pô hộp | Tấm thảm chỉ có mỗi người ngủ | Nhắc ta rằng thêm tập mở có thể làm hỏng không gian |
| Tích hữu hạn | Hành lang bớt một cửa vẫn dài như cũ | Cho thấy vì sao đi từng bước là chưa đủ |

## Thử nghĩ xem

1. Bác đưa thư chỉ đọc mỗi cửa 4 trong địa chỉ của người ngủ và thấy đèn tắt. Vậy thảm của người ngủ là *cửa 4 tắt, còn lại thế nào cũng được.* Trong các tấm thảm kia, những tấm nào vẫn phải giữ?
2. Sau một cánh cửa của cung điện có một sợi dây bị mất cả hai đầu mút, tức là một phòng không compact. Sau mọi cửa khác đều là đèn. Cung điện ấy có thể compact không?
3. Xét tập các cư dân có đèn sáng sau ít nhất một cánh cửa. Theo luật của bác đưa thư, tập ấy có mở không? Tập ấy có đóng không, tức là những người còn lại có làm thành một tập mở không?

::: {.answers}
**Lời giải.** 1. Ai có đèn sáng ở cửa 4 thì cần một tấm thảm khác. Ngọn đèn sáng đầu tiên của họ ở cửa 1, 2, 3 hoặc 4, nên phải giữ các tấm 1 đến 4, còn lại thì cất đi. Vẫn là năm tấm.

2. Không. Hãy lấy một cách phủ của căn phòng hỏng mà không phần hữu hạn nào đủ kín, rồi biến mỗi mảnh phủ thành tấm thảm *ở cửa hỏng thì nằm trong mảnh này, còn lại thế nào cũng được.* Hữu hạn tấm thảm như thế luôn để hở một chỗ trong căn phòng hỏng, nên cũng để hở vài cư dân.

3. Tập ấy mở, vì chính là các tấm thảm 1, 2, 3 và mọi tấm sau nữa gộp lại. Tập ấy không đóng, vì người còn lại bên ngoài là người ngủ, mà quanh người ngủ khu nào cũng có người có đèn sáng.
:::

## Ghi chú lịch sử

**Một định nghĩa khiến bậc thầy nghi ngờ.** Andrey Tychonoff còn là sinh viên ở Moskva khi tìm ra tô pô này cho các tích, và đến năm 1926 thì ông đã có định nghĩa ấy. Pavel Aleksandrov, bản thân cũng là một nhà tô pô học lớn, về sau kể lại rằng ông đã đón nhận định nghĩa ấy với bao nhiêu ngờ vực. Các lân cận gì mà to khủng khiếp, chỉ khác toàn bộ không gian ở hữu hạn tọa độ, thì tô pô như thế còn nói được điều gì? Đó cũng chính là câu Oliver chê trong truyện này. Nhưng Tychonoff đã chọn đúng, và nhờ vậy ông chứng minh được rằng mọi tích của các không gian compact đều compact. Ông có những kết quả ấy trước khi tốt nghiệp năm 1927, còn bài báo thì được in trong tạp chí *Mathematische Annalen* năm 1930.

*Nguồn: MacTutor History of Mathematics, "Andrey Nikolayevich Tikhonov". Encyclopedia of Mathematics, "Tikhonov theorem".*
