---
title: Cây đàn ống có vô số thanh kéo
form: 2
quote: "Tôi đã xem năm thanh, còn lại tôi tin cả. Chỗ còn lại hơi nhiều."
by: "Ông thanh tra dễ tính, bốn giờ đã về"
---

Người làm cây đàn ống trong nhà nguyện được trả công theo số thanh kéo, mà trong giao kèo lại quên ghi làm đến bao nhiêu thì thôi. Thế là dãy thanh kéo chạy dọc bức tường, chui ra ngoài qua một cái lỗ đục riêng, băng qua khu vườn, đến tận chân trời vẫn chưa hết. Mỗi thanh kéo lên hay đẩy xuống được đến độ cao tùy ý, và tiếng đàn đổi theo. Nhà vua ngồi trên ghế đàn, chơi bằng hai tay và một khuỷu tay. Cô bé Alice thấy hay, còn lũ bồ câu thì không.

Đến giờ ngài đã hiểu là không cắt đôi được một vương quốc. Nhưng đàn có phải vương quốc đâu. Ngài muốn xếp mỗi cách đặt các thanh vào một trong hai mục, Nhạc hoặc Tiếng ồn, sao cho mục nào cũng có, và lỡ tay một chút thì Nhạc không bao giờ hóa thành Tiếng ồn hay ngược lại. Ngài công nhận rằng với hai thanh thì e là khó. Nhưng ở đây có vô số thanh, chỗ rộng mênh mông như thế, chẳng lẽ không cắt được ở đâu cả?

## Một thế đàn là một điểm

Ta ghi độ cao của mỗi thanh bằng một số: $0$ là ở giữa, kéo lên thì số lớn hơn, đẩy xuống thì số nhỏ hơn. Độ cao của tất cả các thanh vào một lúc nào đó gọi là một **thế đàn**. Đàn có hai thanh thì mỗi thế đàn là một cặp số như $(1;2)$, và một cặp số là một điểm trên mặt phẳng. Vậy tất cả các thế đàn hợp thành một không gian, và khi nhà vua kéo các thanh thì bàn tay ngài đang đi dạo trong không gian ấy.

![Hình 1. Một thế đàn của cây đàn có dãy thanh kéo không bao giờ hết. Số ghi dưới mỗi thanh là độ cao của thanh.](figs/01-vi.svg)

| Số thanh | Một thế đàn | Không gian các thế đàn |
|---|---|---|
| $1$ | $x_1$ | đường thẳng $\mathbb R$ |
| $2$ | $(x_1;x_2)$ | mặt phẳng $\mathbb R\times\mathbb R$ |
| $3$ | $(x_1;x_2;x_3)$ | không gian như trong một căn phòng |
| một dãy vô tận | $(x_1;x_2;x_3;\dots)$ | chưa ai vẽ được |

Có nhiều không gian, lấy ở mỗi không gian một chỗ rồi ghép lại, ta được một chỗ của không gian mới. Không gian mới ấy gọi là **tích** của các không gian kia, còn mỗi không gian đem ghép gọi là một nhân tử. Ở đây mỗi nhân tử là một đường thẳng, nhưng đem không gian khác ra ghép cũng được.

Hai mục của nhà vua chính là những lá cờ trong phòng bản đồ. Hồi ấy mỗi cư dân cầm một lá cờ đỏ hoặc xanh, và quanh mỗi cư dân có một vùng nhỏ mà mọi lá cờ trong đó đều cùng màu với cờ của người ấy. Xứ nào theo quy tắc ấy mà chỉ có thể có một màu cờ thì gọi là **liên thông**, tức là liền một mảnh. Bây giờ cư dân là các thế đàn, cờ xanh là Nhạc, cờ đỏ là Tiếng ồn. Câu hỏi trở thành: tích này có liên thông không?

## Mỗi lần một thanh

Ta bắt đầu với hai thanh. Thế đàn $(-1;1)$ là Nhạc. Vậy $(2;3)$ là gì? Giữ yên thanh thứ hai, kéo thanh thứ nhất từ $-1$ lên $2$. Những thế đàn ta đi qua là các điểm của một đường nằm ngang trên mặt phẳng, và đường này cũng là một đường thẳng như mọi đường thẳng. Đường thẳng liên thông nên cờ ở cuối giống cờ ở đầu. Giờ giữ yên thanh thứ nhất, kéo thanh thứ hai từ $1$ lên $3$. Lần này ta đi trên một đường thẳng đứng, và cờ cũng không đổi. Vậy $(2;3)$ là Nhạc, và thế đàn nào khác cũng là Nhạc.

![Hình 2. Đi từ một thế đàn của hai thanh đến một thế đàn khác. Đầu tiên chỉ thanh thứ nhất di chuyển, sau đó chỉ thanh thứ hai. Hình chữ nhật viền đứt là một hình chữ nhật mở, tức là một vùng nhỏ quanh một thế đàn.](figs/02-vi.svg)

Ta đã dùng những gì? Nhân tử thứ nhất liền một mảnh, nhân tử thứ hai cũng thế. Còn một điều nữa rất dễ bỏ qua. Đường thẳng liên thông chỉ cho phép một màu cờ khi các lá cờ giữ đúng quy tắc ở trên chính đường ấy. Nhưng cờ của nhà vua giữ quy tắc trong mặt phẳng, nơi mỗi vùng là một mảnh phẳng. Trên đường nằm ngang, quy tắc còn đúng không? Còn, vì vùng nhỏ quanh một thế đàn luôn chứa một hình chữ nhật, và hình chữ nhật ấy cắt đường nằm ngang theo một đoạn. Mọi lá cờ trong hình chữ nhật cùng màu thì mọi lá cờ trên đoạn cũng cùng màu.

Suốt từ đầu, ta không hề cần đến việc thanh kéo chạy trên một đường thẳng. Nếu cả hai nhân tử liên thông, ta đổi chỗ thứ nhất trước, chỗ thứ hai sau, và cả hai lần cờ đều giữ nguyên màu. Vậy tích của hai không gian liên thông bất kỳ thì liên thông.

Với những xứ sở ghi trên giấy cũng vậy. Hãy lấy hai thanh kéo loại rẻ tiền. Mỗi thanh chỉ có hai chỗ $H$ và $C$, là cái sảnh và cái tủ trong phòng bản đồ, với các tập mở là $\varnothing$, $\{H\}$ và $\{H,C\}$. Tích có bốn thế đàn. Trong tích của hai không gian, các tập mở là những cái hộp, tức là một tập mở của không gian thứ nhất nhân với một tập mở của không gian thứ hai, cùng với mọi tập ghép được từ các hộp. Ở đây có năm cái hộp: $\varnothing$, $\{HH\}$, $\{HH,HC\}$, $\{HH,CH\}$ và cả bốn thế đàn. Ghép hộp thứ ba với hộp thứ tư thì được thêm một tập mở nữa, thế là sáu.

| Hai thanh | Số tập mở | Các tập mở | Cắt được không |
|---|---|---|---|
| cả hai là loại $H$, $C$ | $6$ | $\varnothing$, $\{HH\}$, $\{HH,HC\}$, $\{HH,CH\}$, $\{HH,HC,CH\}$, cả bốn | không, vì trừ $\varnothing$ ra, tập nào cũng chứa $HH$ |
| một thanh loại $H$, $C$ và một công tắc | $9$ | trong đó có $\{H0,C0\}$ và $\{H1,C1\}$ | được: tắt và bật |

![Hình 3. Bên trái là hai thanh loại rẻ tiền. Bong bóng đỏ hình chữ L ghép từ hai cái hộp. Bên phải có một thanh là công tắc, và các thế đàn tách thành hai phần mở.](figs/03-vi.svg)

Ở hàng dưới của bảng, ta chọn một tập mở của thanh kéo cho lúc "tắt" và một tập mở nữa cho lúc "bật". Mỗi lần có ba cách chọn, vậy có $3\cdot3=9$ tập. Hàng này cũng là một lời nhắc. Công tắc có hai chỗ $0$ và $1$, và mỗi chỗ đứng riêng đã là một tập mở. Công tắc gồm hai mảnh, và chỉ một cái công tắc cũng đủ cắt đôi cả cây đàn: "tắt" là Nhạc, "bật" là Tiếng ồn. Có trộn cái công tắc vào giữa bao nhiêu thanh tử tế thì cũng không giấu được. Nếu tích liên thông và có ít nhất một thế đàn, thì mỗi nhân tử đều liên thông. Hãy nhìn riêng một thanh mà xem. Ánh xạ đưa mỗi thế đàn đến độ cao của thanh ấy là ánh xạ liên tục. Vị trí nào của thanh ấy cũng gặp ở một thế đàn nào đó: cứ lấy thế đàn đang có rồi kéo thanh ấy đến đúng vị trí cần tìm. Vậy nhân tử là ảnh của cả tích, mà ảnh của không gian liên thông thì liên thông.

::: {.verse}
**Mỗi lần một thanh**

| Thanh đầu kéo, cả dãy chờ,
| Nhìn lên vẫn thấy lá cờ như xưa.
| Thanh hai rồi cũng kéo vừa,
| Cờ xanh vẫn đứng nắng mưa một màu.
| Mười thanh, trà nguội chưa lâu,
| Chín mươi, kéo mãi sang đầu tháng Ba.
| Trăm năm, kéo đến tuổi già,
| Dãy thanh vẫn cứ trải xa tít mù.
:::

## Những thanh không bao giờ tới lượt

Ba thanh hay một nghìn thanh thì cách làm vẫn vậy, chỉ lâu hơn. Với dãy vô tận thì cách làm này có một lỗ hổng, và Alice là người thấy. Ta bắt đầu từ lúc đàn im, thanh nào cũng ở $0$. Sau mười bước có mười thanh được kéo, sau một nghìn bước có một nghìn thanh. Vào mỗi lúc chỉ có hữu hạn thanh rời khỏi số $0$. Còn thế đàn $(1;1;1;\dots)$, trong đó tất cả các thanh ở $1$, thì kéo từng thanh như thế không bao giờ tới. Gọi $D$ là tập các thế đàn chỉ có hữu hạn thanh rời khỏi số $0$. Mọi thế đàn trong $D$ đều cùng màu cờ với lúc đàn im. Về những thế đàn khác, ta chưa biết gì.

Oliver bảo nhà vua sẽ cắt được ở chính chỗ ấy. Nhưng liệu $D$ có thể xanh trong khi một thế đàn ngoài $D$ lại đỏ không? Quanh thế đàn $(1;1;1;\dots)$ có một vùng nhỏ chỉ một màu cờ. Vậy tất cả tùy vào câu hỏi này: trong vùng nhỏ ấy có ai thuộc $D$ không?

Ta phải nói rõ thế nào là một vùng nhỏ khi có vô số thanh. Trong **tô pô tích**, vùng nhỏ do một ông thanh tra quy định, và ông có một danh sách ngắn. Ông ghi ra hữu hạn thanh, và với mỗi thanh ấy ghi luôn thanh được lệch bao nhiêu so với chỗ cần đứng. Các thanh còn lại ông không ngó tới. Danh sách có thể gồm ba thanh hay ba triệu thanh, nhưng thế nào cũng có chỗ hết.

![Hình 4. Ông thanh tra chỉ nhìn các thanh 1, 3 và 6, ở đó ông đặt những cái cổng mở quanh độ cao 1. Alice kéo ba thanh ấy, còn các thanh khác để ở 0.](figs/04-vi.svg)

Đứng bên kia bàn, Alice đọc ngược được tờ danh sách. Nếu ông nhìn các thanh $1$, $3$ và $6$ thì cô kéo đúng ba thanh ấy lên độ cao $1$, còn lại để ở $0$. Đấy là một thế đàn trong $D$, và thế đàn này lọt qua. Với danh sách khác cô cũng làm như vậy, vì danh sách nào cũng hữu hạn. Thế nghĩa là vùng nào quanh $(1;1;1;\dots)$ cũng có một thế đàn thuộc $D$, mà trong vùng nhỏ một màu thì mọi lá cờ giống nhau. Trong phòng bản đồ ta đã biết: nếu vùng nào quanh một chỗ cũng có người của một tập liên thông, thì cờ ở chỗ ấy cùng màu với cờ của tập. Vậy $(1;1;1;\dots)$ cầm cờ xanh. Với thế đàn khác, cô chép lại độ cao của các thanh trong danh sách, cao thấp thế nào cũng chép, và cũng lọt qua như thế. Vậy cả cây đàn chỉ có một màu cờ. **Tích của các không gian liên thông thì liên thông**, dù có bao nhiêu nhân tử.

## Ông thanh tra khó tính

Nhà vua lấy làm tiếc, và cho ông thanh tra nghỉ việc. Ông mới đến là người có nguyên tắc. Ông xem từng thanh một, đến tận chân trời rồi đi tiếp, và đặt cho mỗi thanh một cái cổng riêng. Bây giờ một vùng nhỏ gồm những thế đàn lọt qua tất cả các cổng. Đây là **tô pô hộp**.

Thế là nhà vua cắt được đàn. Ta gọi một thế đàn là Nhạc nếu thế đàn ấy có trần, nghĩa là có một con số $M$ chung cho mọi thanh, sao cho không thanh nào ở cách chỗ giữa quá $M$, dù lên hay xuống. Thế đàn $(1;1;1;\dots)$ có trần là $1$. Thế đàn $(1;2;3;\dots)$ không có trần, nên là Tiếng ồn. Giả sử các cổng cho mỗi thanh xê dịch chưa đến $1$. Nếu trước đó có trần $M$ thì sau khi xê dịch vẫn có trần, là $M+1$. Nếu trước đó không có trần thì sau vẫn không có: giả sử sau khi xê dịch lại có trần $M$, thì trước đó $M+1$ đã là trần rồi. Vậy quanh mỗi thế đàn đều có một vùng nhỏ chỉ một màu cờ, mà cả hai màu đều có mặt. Cây đàn đã bị cắt đôi.

![Hình 5. Hai thế đàn và các cổng của ông thanh tra khó tính. Thế đàn có trần thì vẫn có trần, thế đàn không có trần thì vẫn không có.](figs/05-vi.svg)

Ngài sung sướng được chừng một phút. Rồi ngài muốn dùng một sợi dây nâng tất cả các thanh lên cùng lúc, thật đều. Giả sử cổng của thanh thứ $n$ mở từ $-\frac1n$ đến $\frac1n$, không kể hai đầu. Khi sợi dây nâng mọi thanh lên độ cao $0{,}15$ thì sáu thanh đầu còn trong cổng, vì $\frac16$ lớn hơn $0{,}15$. Thanh $7$ đã ra ngoài, vì $\frac17$ nhỏ hơn. Ở độ cao $0{,}01$ thì thanh $100$ ở ngoài, vì cổng của thanh ấy hết đúng tại đó. Nâng ít đến đâu cũng có ngay một thanh vượt cổng. Vậy đối với ông thanh tra khó tính, động tác nhẹ nhàng nhất này lại là một cú nhảy, không liên tục. Ông thanh tra dễ tính thì có danh sách hữu hạn, mà trong hữu hạn cái cổng thế nào cũng có cái hẹp nhất. Nâng ít hơn thế là mọi thanh đều ở trong cổng.

![Hình 6. Sợi dây đã nâng mọi thanh lên 0,15. Các cổng hẹp dần, và thanh 7 là thanh đầu tiên ra ngoài.](figs/06-vi.svg)

| | Danh sách ngắn (tô pô tích) | Xem mọi thanh (tô pô hộp) |
|---|---|---|
| Vùng nhỏ do đâu mà có | hữu hạn cái cổng | mỗi thanh một cái cổng |
| Các thế đàn của Alice trong $D$ | vào được mọi vùng | chỉ vào được một số vùng |
| Cây đàn | liên thông | bị cắt: có trần, không có trần |
| Nâng đều tất cả các thanh | liên tục | một cú nhảy |

Khi chỉ có hữu hạn thanh thì hai ông chẳng khác gì nhau, vì lúc ấy danh sách nào cũng hữu hạn. Với dãy vô tận, các nhà toán học đã chọn thuê ông dễ tính. Có ông thì cả cây đàn chuyển động liên tục khi và chỉ khi từng thanh chuyển động liên tục, mà chơi đàn thì ai cũng mong thế. Lý do lại là danh sách ngắn. Mỗi thanh trong danh sách phải mất một lúc mới ra khỏi cổng. Chỉ có hữu hạn quãng thời gian như vậy, và chừng nào chưa hết quãng ngắn nhất thì mọi thanh trong danh sách còn ở trong cổng.

Tất cả những điều này dùng để làm gì? Cánh tay robot có từ sáu khớp trở lên, mỗi khớp quay tùy ý giữa hai góc giới hạn. Ta xét cánh tay có sáu khớp. Mỗi tư thế của cánh tay là một điểm trong tích của sáu khoảng. Vậy tất cả các tư thế hợp thành một không gian liên thông, và ta biết điều đó mà không cần vẽ một không gian có sáu hướng. Tính chất nào của cánh tay không đổi khi ta chỉ nhích một chút, thì ở mọi tư thế đều như nhau. Nhưng nếu có cái bàn chắn đường thì một số tư thế bị cấm, và phần còn lại không còn là một tích nữa. Khi ấy có thể có nhiều mảnh, phải xem kỹ mới biết.

## Con đường đã đi

![Hình 7. Từ hai thanh đến một dãy vô tận.](figs/07-vi.svg)

Theo danh sách ngắn thì cả cây đàn chỉ có một màu cờ, và đó là nhờ ba điều. Kéo mỗi lần một thanh thì cờ không đổi. Kéo mỗi lần một thanh thì vào được mọi vùng nhỏ, tuy không tới được mọi thế đàn. Và không lá cờ nào khác màu với những lá cờ trong vùng nhỏ quanh mình.

::: {.verse}
**Ông thanh tra khó tính**

| Thanh nào cũng có cổng canh,
| Càng xa cổng lại càng thành hẹp thêm.
| Nhà vua nhấc cả dãy lên,
| Cao chừng sợi tóc mà nên chuyện rồi.
| Mấy thanh đầu lọt thảnh thơi,
| Đến thanh chín chục hết hơi mới vào.
| Thanh sau mắc lại vì sao?
| Cổng còn hẹp quá, tóc nào cũng to.
:::

Dù sao nhà vua vẫn ký sắc lệnh về cái trần. Rồi để mọi người hiểu Tiếng ồn nghĩa là gì, ngài đặt thanh thứ nhất ở $1$, thanh thứ hai ở $2$, thanh thứ ba ở $3$. Thanh thứ hai mươi chọc thủng mái nhà. Bụi lắng xuống, qua lỗ thủng nhìn thấy biển, và trên biển có rất nhiều đảo. Đất đai ở đấy đã thành nhiều mảnh từ trước rồi. Đếm các mảnh thế nào đây, và thế nào thì gọi là một mảnh?

## Bí mật toán học

> **Tích.** Cho các không gian $X_i$, với $i$ chạy trong tập chỉ số $I$. Tích $\prod_{i\in I}X_i$ là tập mọi họ $(x_i)$ với $x_i\in X_i$. Trong tô pô tích, các tập $\prod U_i$ lập thành một cơ sở, trong đó mỗi $U_i\subseteq X_i$ là mở và chỉ có hữu hạn $i$ mà $U_i\neq X_i$.
>
> **Định lý.** Tích của các không gian liên thông là liên thông với tô pô tích. Nếu một tích khác rỗng là liên thông thì mỗi $X_i$ đều liên thông.
>
> **Tô pô hộp** cho phép $U_i\neq X_i$ với mọi $i$. Với tô pô này, $\mathbb R\times\mathbb R\times\mathbb R\times\cdots$ không liên thông: các dãy bị chặn hợp thành một tập vừa mở vừa đóng.

Dấu $\prod$ có nghĩa là "mỗi chỗ lấy một", như với dãy thanh kéo. Tập chỉ số $I$ gồm số thứ tự của các thanh, và một họ $(x_i)$ là một thế đàn. Cơ sở là một danh sách tập mở mà từ đó ghép được mọi tập mở khác. Những tập mở $U_i\neq X_i$ là các cái cổng, còn "chỉ có hữu hạn" là danh sách ngắn. Dãy bị chặn là thế đàn có trần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích | Cả một thế đàn là một điểm | Coi nhiều con số như một chỗ |
| Hai nhân tử | Kéo thanh này trước, thanh kia sau | Biết mặt phẳng, hình lập phương, cái hộp đều liền một mảnh |
| Tập $D$ | Chỉ hữu hạn thanh được kéo | Vào được mọi vùng nhỏ mà không phải đi mãi |
| Tô pô tích | Ông thanh tra có danh sách ngắn | Từng thanh liên tục thì cả đàn liên tục |
| Tô pô hộp | Ông thanh tra xem mọi thanh | Thấy điều gì hỏng khi danh sách không có chỗ hết |
| Chiều ngược lại | Một công tắc cắt đôi cả cây đàn | Tìm xem nhân tử nào gồm hai mảnh |

## Thử nghĩ xem

1. Một cây đàn có bốn thanh loại thường và một công tắc. Không gian các thế đàn có mấy mảnh? Nếu có hai công tắc thì sao?
2. Ông thanh tra khó tính cho mỗi thanh cách $1$ chưa đến $\frac12$. Có thế đàn nào trong $D$ lọt qua không?
3. Sợi dây nâng mọi thanh lên độ cao $0{,}3$. Cổng của thanh thứ $n$ mở từ $-\frac1n$ đến $\frac1n$. Thanh nào là thanh đầu tiên ra ngoài?

::: {.answers}
**Lời giải.** 1. Hai mảnh, "tắt" và "bật". Ứng với mỗi vị trí của công tắc, bốn thanh kia cho một không gian liên thông. Có hai công tắc thì có bốn mảnh, mỗi cặp vị trí một mảnh. 2. Không có. Với thế đàn trong $D$, trừ hữu hạn thanh ra, các thanh khác đều ở $0$, mà $0$ cách $1$ đúng bằng $1$. Vậy trong tô pô hộp, không phải vùng nào cũng có người của $D$, và lý do của ta hỏng ở chỗ này. 3. Thanh $4$, vì $\frac13$ lớn hơn $0{,}3$ còn $\frac14$ nhỏ hơn.
:::

## Ghi chú lịch sử

**Danh sách ngắn từng bị nghi ngờ.** Andrei Tikhonov sinh năm 1906. Ông công bố bài báo đầu tiên năm 1925, khi còn là sinh viên ở Moskva. Đến năm 1926 ông đã tìm ra tô pô trên tích, ngày nay mang tên ông. Nhà tô pô học Pavel Aleksandrov, lớn tuổi hơn ông, về sau nhớ lại mình đã đón nhận định nghĩa ấy với bao nhiêu nghi ngờ. Ông tự hỏi những lân cận khổng lồ như thế, chỉ khác cả không gian ở hữu hạn tọa độ, thì làm nên trò trống gì. Hóa ra chính nhờ vậy mà dùng được. Lân cận nào chỉ nhìn hữu hạn thanh thì một chuyến đi gồm hữu hạn bước cũng vào được, và cây đàn vẫn liền một mảnh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Andrei Nikolaevich Tikhonov", MacTutor History of Mathematics Archive.*
