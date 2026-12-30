---
title: Trốn tìm trên tấm bản đồ giăng đầy sợi chỉ
form: 2
quote: "Tôi đi trúng ngay giữa ông ấy, thế mà lại chẳng có ông ấy ở đấy."
by: "Sợi chỉ số 1, đến giờ vẫn chưa hiểu"
---

Các nhà địa lý của lâu đài làm việc theo một quy tắc duy nhất: bản đồ nào còn chỗ trắng thì bản đồ ấy chưa xong. Họ không tô màu. Họ giăng những sợi chỉ tơ đen ngang tờ giấy, vì tấm bản đồ trước đã tô màu và đến giờ vẫn còn mùi. Một sợi dọc đi qua chính giữa, một sợi ngang cắt nó, rồi hai sợi ở một phần ba, hai sợi ở hai phần ba, và cứ thế, phân số nào cũng có phần. Các cuộn chỉ được giao tới trong một cái thùng, kèm một danh sách, và danh sách ấy không có dòng cuối.

Tấm bản đồ rộng một mét, cao một mét, vẽ cả lâu đài cùng tất cả những ai sống trong đó. Ông Baire ngắm nó rất lâu. Chính ông cũng đã thất lạc suốt mười một năm, nên ông biết đôi điều về những chỗ không ai tìm ra. Ông bảo rằng trên tấm bản đồ này lúc nào ông cũng trốn được, và họ cứ việc giăng bao nhiêu sợi chỉ tùy thích.

## Thế nào là mảnh?

Các nhà địa lý tự tin lắm. Từng sợi chỉ thì mảnh thật, nhưng họ có bao nhiêu là sợi. Muốn đánh cuộc chuyện này thì trước hết phải biết mảnh nghĩa là gì, và mảnh không có nghĩa là ngắn. Một sợi chỉ có thể chạy từ mép này sang mép kia, hay ngoằn ngoèo như một con suối.

Bạn hãy đặt lên bản đồ một hình tròn, nhỏ bao nhiêu cũng được. Nếu trong mỗi hình tròn đều có một hình tròn nhỏ hơn không chứa điểm nào của một tập thì tập ấy gọi là **không đâu trù mật**. Đó là cách ta nói cho chính xác chữ "mảnh". Một dấu chấm là không đâu trù mật, vì bên cạnh dấu chấm vẫn còn chỗ. Một sợi chỉ cũng vậy. Một vết mực thì không, dù nhỏ đến đâu. Cứ đặt hình tròn vào giữa vết mực là chẳng còn chỗ trắng nào trong đó.

![Hình 1. Một dấu chấm, một sợi chỉ và một vết mực. Trong mỗi hình tròn có dấu chấm hay sợi chỉ đều có một hình tròn nhỏ hơn còn trống. Trong hình tròn nằm giữa vết mực thì không. Nét liền nghĩa là đường viền thuộc về hình tròn.](figs/01-vi.svg)

Bây giờ hãy gom nhiều vật mảnh lại. Hai sợi chỉ vẫn mảnh, một trăm sợi cũng vẫn mảnh. Sợi thứ nhất chừa lại một hình tròn trống, trong đó sợi thứ hai chừa lại một hình tròn nhỏ hơn, và sau một trăm lượt vẫn còn một hình tròn không vướng sợi nào. Với một danh sách không có dòng cuối thì cách này hết dùng được. Mọi sợi chỉ trong thùng gộp lại đi qua mọi hình tròn trên bản đồ, vì ở đâu cũng có phân số. Chẳng còn hình tròn nào trống. Vậy một danh sách những tập mảnh gộp lại có thể thành một tập không mảnh chút nào. Ta cần một tên gọi thứ hai: tập nào gộp được từ một danh sách các tập không đâu trù mật thì gọi là tập **thuộc phạm trù thứ nhất**.

| Trên bản đồ | Hình tròn nào cũng chứa một hình tròn trống? | Tên gọi |
|---|---|---|
| một dấu chấm, một sợi chỉ, một trăm sợi chỉ | đúng | không đâu trù mật |
| mọi sợi chỉ trong thùng gộp lại | sai | thuộc phạm trù thứ nhất, nhưng không phải là không đâu trù mật |
| một vết mực | sai | không phải là không đâu trù mật, còn có thuộc phạm trù thứ nhất hay không? |

Câu hỏi ở hàng cuối chính là điều họ đánh cuộc. Nếu một danh sách những sợi chỉ gộp lại được thành một vết mực thì biết đâu cũng phủ được cả tấm bản đồ.

## Ông Baire chỉ lấy một phần tư

Hai bên thỏa thuận một trò chơi. Ông Baire đặt lên bản đồ một miếng bìa tròn, tính cả đường viền, và nói rằng mình đang ở đâu đó bên dưới. Các nhà địa lý giăng một sợi chỉ. Khi ấy ông Baire được lấy một miếng bìa nhỏ hơn, nằm trong miếng trước, rồi tới lượt sợi chỉ tiếp theo. Các nhà địa lý còn được chọn bất cứ sợi nào trong thùng, theo thứ tự nào cũng được. Sợi nào đã giăng thì mới tính, nên nếu muốn dùng cả thùng thì sớm muộn sợi nào cũng phải tới lượt. Alice thấy thế là công bằng. Nếu ông Baire thắng được những người nhìn thấy ông đang ở đâu thì ông càng thắng được một danh sách viết sẵn từ trước.

Miếng bìa đầu tiên có tâm ở chính giữa bản đồ và bán kính $40$ xăng-ti-mét. Các nhà địa lý làm điều mà ai cũng sẽ làm: giăng sợi chỉ qua đúng tâm.

Lượt nào ông Baire cũng đáp lại bằng một cách. Ông bước ra xa sợi chỉ một quãng bằng nửa bán kính, rồi lấy miếng bìa có bán kính bằng một phần tư bán kính cũ.

![Hình 2. Một lượt chơi. Tâm mới cách tâm cũ nửa bán kính, về phía xa sợi chỉ, và bán kính mới bằng một phần tư bán kính cũ.](figs/02-vi.svg)

Hai phép tính ngắn cho thấy lượt nào cũng đi được như vậy. Tâm mới cách sợi chỉ ít nhất $\frac r2$, mà miếng bìa mới chỉ vươn ra $\frac r4$, nên nó không chạm sợi chỉ. Còn từ tâm cũ tới điểm xa nhất của miếng bìa mới thì không quá $\frac r2+\frac r4=\frac34r$. Vậy miếng mới nằm lọt trong miếng cũ, và không tới gần viền của miếng cũ.

| Sợi chỉ | đi qua | Tâm mới của ông Baire (cm từ mép trái; cm từ mép dưới) | bán kính mới (cm) |
|---:|---|---|---:|
| 1 | 50 cm, dọc | 70; 50 | 10 |
| 2 | 50 cm, ngang | 70; 55 | 2,5 |
| 3 | 70 cm, dọc | 68,75; 55 | 0,625 |
| 4 | 55 cm, ngang | 68,75; 54,6875 | 0,156 |
| 5 | 68,75 cm, dọc | 68,828; 54,6875 | 0,039 |

![Hình 3. Bốn sợi chỉ đầu tiên. Mỗi hình phóng miếng bìa trước đó lên gấp bốn, cùng sợi chỉ được giăng qua và miếng bìa tiếp theo.](figs/03-vi.svg)

Sau sợi chỉ thứ mười, bán kính chưa tới một phần hai nghìn mi-li-mét, và Oliver soi kính lúp cũng không thấy miếng bìa đâu. Cậu đề nghị xử hòa. Các nhà địa lý chẳng bao giờ dùng hết số sợi trong thùng, ông Baire cũng chẳng bao giờ có miếng bìa cuối cùng, vậy thì ai thắng?

Muốn trả lời, không cần giăng hết các sợi. Các nhà địa lý muốn chọn sợi nào thì chọn, quy tắc vẫn cho ta biết miếng bìa ở mỗi lượt. Hãy nhìn tâm của tất cả các miếng bìa ấy. Kể từ lượt thứ $n$, mọi tâm đều nằm trong miếng bìa thứ $n$, mà các miếng bìa thì nhỏ dần, muốn nhỏ bao nhiêu cũng có. Vậy các tâm làm thành một dãy Cauchy. Tấm bản đồ đầy đủ, nên dãy Cauchy ấy tới một chỗ $p$ trên bản đồ. Kể từ một lượt nào đó, cả chuyến đi nằm trong miếng bìa thứ $n$, mà miếng bìa thì tính cả đường viền, nên đến phút chót chuyến đi cũng không lọt ra ngoài được: $p$ cũng nằm trong miếng bìa thứ $n$. Điều này đúng với mọi $n$. Mà miếng bìa thứ $n$ không chạm sợi chỉ thứ $n$. Vậy $p$ không nằm trên sợi thứ nhất, không nằm trên sợi thứ hai, và không nằm trên bất cứ sợi nào từng được giăng. Nếu sợi nào trong thùng cũng tới lượt thì $p$ tránh được tất cả.

::: {.verse}
**Bên cạnh sợi chỉ**

| Bạn giăng, tôi bước ra xa,
| Vẽ vòng tròn nhỏ gọi là nhà tôi.
| Sợi sau căng sát bên rồi,
| Vẫn không chạm được, tôi ngồi xích ra.
| Sợi nào cũng sượt qua nhà,
| Xích hoài, tôi vẫn chẳng xa sợi nào.
| Thùng tơ trút hết ào ào,
| Quanh tôi thì có, trúng vào thì không.
:::

Ông Baire rút cuốn sổ trong túi ra. Lần đầu tiên trong đời, ông biết mình sẽ tới nơi từ trước khi bước bước đầu tiên.

## Trò chơi chứng minh điều gì

Trong trò chơi, sợi chỉ thẳng hay cong không hề quan trọng. Tập nào mảnh thì trong mỗi hình tròn cũng chừa lại một hình tròn trống, và ông Baire lấy một miếng nhỏ hơn chút nữa nằm bên trong. Ông cũng không bắt buộc phải khởi đầu ở giữa bản đồ. Bạn chỉ vào hình tròn nào, ông bắt đầu từ hình tròn ấy. Đó là **định lý phạm trù Baire**: trong một xứ đầy đủ, một danh sách các tập không đâu trù mật không bao giờ phủ kín được một hình tròn, kể cả hình tròn nhỏ nhất. Vùng nào cũng có một người không bị sợi chỉ nào chạm tới. Vậy vết mực không thuộc phạm trù thứ nhất, và ở mỗi vùng của bản đồ, bao giờ cũng còn chỗ trắng.

Chỗ trốn cũng không chỉ có một. Giả sử có người lập được danh sách mọi chỗ trốn trên bản đồ. Khi ấy ta chấm lên mỗi chỗ một dấu chấm. Sợi chỉ và dấu chấm gộp chung vẫn là một danh sách những tập mảnh, thế là ông Baire lại trốn được, ở một chỗ không có trong danh sách kia. Vậy số chỗ trốn là không đếm được.

Cũng có thể nói định lý này bằng những cánh cửa. Phần mà một tập đóng và mảnh chừa ra là một cánh cửa mở, và ở vùng nào của xứ cửa ấy cũng cho một ai đó đi qua. Một tập mở mà vùng nào cũng có điểm của nó thì gọi là mở và **trù mật**. Định lý nói rằng sau một danh sách những cửa mở và trù mật, vùng nào cũng có cư dân. Xứ nào mà điều này đúng với mọi danh sách như thế thì gọi là **không gian Baire**. (Sách vở dùng đúng mấy chữ ấy để gọi cây vé ở truyện trước. Cây vé là một xứ cụ thể. Còn ở đây, đó là một tính chất mà nhiều xứ có.)

Trong trò chơi, quy định nào cũng có việc của nó.

| Ta đã dùng | Nhờ đó có | Nếu thiếu điều kiện ấy thì |
|---|---|---|
| tập nào cũng mảnh | một hình tròn trống cho lượt sau | một vết mực phủ kín tất cả |
| các tập xếp thành danh sách | tập nào cũng tới lượt | mỗi chỗ một dấu chấm là phủ kín bản đồ |
| miếng bìa tính cả đường viền | điểm cuối của chuyến đi vẫn ở bên trong | các khoảng $0<x<\frac1n$ lồng nhau, mà không có chỗ nào nằm trong tất cả |
| miếng bìa nhỏ dần và xứ đầy đủ | một chỗ để chuyến đi tới | trò chơi ở xứ phân số |

## Cũng trò chơi ấy, ở xứ phân số

Hàng cuối của bảng nói về Vương quốc Phân số. Ta hãy chơi trên con đường từ $0$ đến $1$ của vương quốc. Lần này các nhà địa lý có những lá cờ nhỏ, mỗi nhà một lá: $0;1;\frac12;\frac13;\frac23$ và cứ thế. Ở đó một ngôi nhà là một tập mảnh, vì sát bên nhà nào cũng có những nhà khác. Ông Baire bắt đầu với khoảng từ $\frac18$ đến $\frac78$, nên hai lá cờ đầu tiên cắm bên ngoài. Từ đó ông vẫn đi như trước. Lá cờ nào cắm trong khoảng của ông thì ông bước ra xa một quãng bằng nửa bán kính, rồi lấy một phần tư. Lá nào cắm bên ngoài thì ông chẳng cần nhúc nhích. Lượt nào cũng đi được, các khoảng lồng vào nhau, và tâm của chúng là một dãy Cauchy. Vậy mà rốt cuộc chẳng có ai ở nhà. Mà làm sao có ai được, khi nhà nào của vương quốc cũng đã có một lá cờ.

![Hình 4. Trò chơi ở xứ phân số, chỉ vẽ những lá cờ cắm trúng khoảng của ông Baire. Mỗi băng phóng to khoảng trước đó, hai đầu ghi số đã làm tròn. Chuyến đi vẫn suôn sẻ, nhưng nơi nó dẫn tới không có ngôi nhà nào.](figs/04-vi.svg)

Vậy Vương quốc Phân số không phải là không gian Baire. Đây cũng là lời đáp cho câu hỏi đã làm ông Baire mòn hết mấy đôi giày. Bạn đọc lại định lý mà xem: định lý nói về cửa, về mở và trù mật, chẳng nhắc gì đến thước. Ta chỉ cần cây thước đầy đủ lúc chứng minh. Giả sử có một cây thước đầy đủ nào đó hợp với các tập mở của vương quốc, dù cong queo hay tinh quái đến đâu, thì định lý phải đúng ở đó. Mà ở đó định lý sai. Vậy không có cây thước nào như thế, và từ nay chẳng ai phải đi tìm nữa.

Oliver lí nhí hỏi: thế còn tòa lâu đài treo biển *Chỉ dành cho phân số* của cậu thì sao? Truyện 11.2 cho mỗi danh sách cửa mở một cây thước đầy đủ, vậy không thể có lâu đài nào chỉ dành cho phân số. Nhưng ta còn có thể gặp tận mặt những người lạ trong đó. Hãy gom tất cả những ai bị cửa $n$ mời về. Họ làm thành một tập đóng. Khoảng nào trên đường cũng có phân số, mà phân số thì cửa này cho vào hết. Vậy tập đóng ấy không chứa trọn khoảng nào, và nó mảnh. Hãy lấy các tập mảnh đó, mỗi cửa một tập, rồi thêm vào từng phân số, mỗi phân số một dấu chấm. Tất cả vẫn là một danh sách. Theo định lý, trên đường có người không bị danh sách này chạm tới. Người ấy qua được mọi cửa của Oliver, mà lại không phải là phân số. Thật ra số người như vậy là không đếm được.

::: {.verse}
**Điểm danh**

| Gọi tên từng phân số,
| Ai cũng dạ, có nhà.
| Giữa hai tên, nghe rõ
| Tiếng chân người bước qua.
|
| Cậu giơ cao ngọn đèn:
| "Trong này còn ai lạ?"
| Trăm người lạ chen lên:
| "Toàn phân số thôi ạ!"
:::

Những người lạ này có một điều kỳ quặc. Các khe của cửa $n$ dài tổng cộng không quá $\frac4n$, mà mọi cư dân của lâu đài đều ở trong những khe ấy. Điều này đúng với mọi $n$, nên họ nằm gọn trong những khe có tổng độ dài nhỏ bao nhiêu tùy ý. Tập nào như thế thì có độ dài $0$. Còn những ai bị mời về thì chiếm trọn chiều dài con đường, vậy mà họ chỉ là một danh sách những tập mảnh. Ngắn và mảnh là hai kiểu nhỏ khác nhau, và một tập có thể lớn theo kiểu này mà nhỏ theo kiểu kia.

| | Cư dân của lâu đài | Những ai bị mời về |
|---|---|---|
| độ dài | $0$ | cả con đường |
| gộp được từ một danh sách tập mảnh? | không | được |

![Hình 5. Hai kiểu nhỏ và bốn tập trên con đường từ 0 đến 1. Cư dân là vài vạch mảnh, ở đây vẽ dày hơn thật rất nhiều, còn những ai bị mời về là toàn bộ phần còn lại của con đường.](figs/05-vi.svg)

## Những căn phòng có nắp

Không phải xứ nào cũng có thước. Ở những xứ không thước có chơi được không? Ông Baire cần một chỗ ở cuối chuyến đi, và còn một thứ khác cũng cho ta những chỗ như vậy: chiếc va li ở Chương 5, tức là tính compact. Giả sử trong xứ, hai điểm khác nhau bao giờ cũng có hai vùng không chạm nhau, và quanh mỗi điểm có một căn phòng nhỏ mà khi đậy nắp, tức là khi thêm cả biên, thì phòng ấy compact. Xứ như thế gọi là **Hausdorff compact địa phương**.

Khi đó ông Baire dùng phòng có nắp thay cho miếng bìa tròn. Tập mảnh kế tiếp chừa lại trong phòng của ông một vùng trống. Quanh một điểm của vùng ấy, ông lấy một phòng nhỏ đến mức cả nắp cũng nằm lọt trong vùng. (Chỗ này cần đến việc tách được hai điểm khác nhau.) Các phòng lồng vào nhau, và không phòng nào rỗng. Phòng đầu tiên compact, mà trong một phòng compact, những tập đóng khác rỗng lồng vào nhau như thế luôn có điểm chung. Đó là nhờ quy tắc về những tấm thảm ở Chương 5: nếu những tấm thảm mở phủ kín một phòng compact thì chỉ vài tấm trong đó đã đủ. Hãy lấy làm thảm phần nằm ngoài phòng thứ hai, phần nằm ngoài phòng thứ ba, và cứ thế. Nếu các phòng không có điểm chung thì thảm phủ kín phòng đầu tiên, vài tấm đã đủ, và như vậy phải có một phòng rỗng. Thế là lại có người trốn được.

![Hình 6. Những căn phòng có nắp lồng vào nhau, phòng nào cũng tránh sợi chỉ kế tiếp. Không cần bán kính nào cả. Phòng đầu tiên compact, nên có một điểm nằm trong tất cả các phòng.](figs/06-vi.svg)

Các phòng không nhất thiết thu lại còn một điểm, và cũng không ai nói được chúng rộng bao nhiêu. Với trò chơi thì chuyện ấy chẳng sao. Định lý có hai lối vào, và có xứ vào được lối này mà không vào được lối kia.

| Xứ | Có thước đầy đủ? | Hausdorff compact địa phương? | Không gian Baire? |
|---|---|---|---|
| đường thẳng thực | có | phải | phải |
| cây vé | có | không phải | phải |
| tấm bảng có các núm vặn từ $0$ đến $1$, mỗi số thực một núm; mỗi điểm là một cách vặn tất cả các núm | không thước nào hợp | phải, mà còn compact | phải |
| các phân số | không | không phải | không phải |

Từ định lý suy ra một điều nghe như lấy ở cuốn sách khác. Hãy lấy một xứ có nhà, thuộc một trong hai loại tốt ấy, mà ít nhà tới mức xếp được hết vào một danh sách. Khi đó thế nào cũng có một ngôi nhà đứng riêng, quanh nó có một vùng không còn ai khác. Vì nếu không nhà nào đứng riêng thì mỗi nhà là một tập mảnh, và cả xứ là một danh sách những tập mảnh. Các cột ở $1;\frac12;\frac13;\frac14;\ldots$ cùng với $0$ cho ta thấy điều đó. Cột nào cũng đứng một mình trong một khoảng nhỏ. Chỉ riêng $0$ thì không.

![Hình 7. Một xứ compact có các nhà xếp được thành danh sách. Mỗi cột có một khoảng riêng, vẽ nét đứt. Chỉ riêng 0 có láng giềng gần bao nhiêu cũng được.](figs/07-vi.svg)

Giờ hãy đi từ đầu bên kia. Nếu một xứ đầy đủ có nhà, và không nhà nào đứng riêng, thì xứ ấy có nhiều nhà đến mức không danh sách nào ghi xuể. Đường thẳng thực là một xứ như vậy.

## Con đường đã đi

![Hình 8. Từ tập mảnh tới trò chơi, và từ trò chơi tới hai loại xứ tốt.](figs/08-vi.svg)

Ông Baire mở trang đầu cuốn sổ và ghi dưới hai chữ *Đã tới*: một lần, trên bản đồ, giữa những sợi chỉ. Các nhà địa lý cuộn tờ giấy lại và gửi trả cả thùng. Riêng Oliver thì chưa vui. Cậu bảo, với những miếng bìa tròn thì lúc nào cũng biết phòng rộng bao nhiêu, ở đây cũng như ở đầu kia bản đồ. Còn với những căn phòng có nắp thì chẳng ai nói được phòng ở đây có nhỏ hơn phòng ở đằng kia không. Cây thước biết mọi khoảng cách, còn các tập mở thì không so được hai chỗ khác nhau. Giữa hai thứ ấy có còn thứ gì không?

## Bí mật toán học

> Cho $X$ là một không gian tô pô.
>
> **Không đâu trù mật:** tập $A$ có bao đóng không chứa tập mở khác rỗng nào, $\operatorname{int}(\overline A)=\varnothing$. **Thuộc phạm trù thứ nhất:** hợp $A_1\cup A_2\cup A_3\cup\ldots$ của những tập không đâu trù mật.
>
> **Không gian Baire:** nếu $U_1;U_2;U_3;\ldots$ là những tập mở và trù mật trong $X$ thì $\bigcap_nU_n$ trù mật trong $X$. Nói cách khác, không tập mở khác rỗng nào của $X$ thuộc phạm trù thứ nhất.
>
> **Định lý (Baire).** $X$ là không gian Baire nếu có một metric đầy đủ sinh ra tô pô của $X$, và cũng vậy nếu $X$ là không gian Hausdorff compact địa phương.
>
> **Hệ quả:** $\mathbb Q$ không phải là không gian Baire, nên không khả metric đầy đủ, không compact địa phương và không phải là tập $G_\delta$ trong $\mathbb R$. Nếu $X$ khác rỗng, đếm được, và thuộc một trong hai loại ở định lý thì $X$ có một điểm cô lập.

Cách đọc các ký hiệu: $\mathbb R$ là đường thẳng thực, $\mathbb Q$ là tập mọi phân số. $\overline A$ là bao đóng, tức là tập $A$ cùng với biên, còn $\operatorname{int}$ là phần trong, tức là tập mở lớn nhất nằm bên trong. Vậy một tập không đâu trù mật thì dù có thêm biên vào cũng không có phần trong. Điểm cô lập là điểm mà chỉ riêng một mình cũng đã là tập mở. "Trù mật" nghĩa là gặp mọi tập mở khác rỗng.

Với một nhóm tô pô, tức là một nhóm có tô pô hợp với phép nhân, câu cuối còn nói được nhiều hơn: nếu nhóm đếm được và là Hausdorff compact địa phương thì mọi điểm đều cô lập, vì phép nhân với một phần tử cố định dời được điểm này tới bất cứ điểm nào ta muốn.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Không đâu trù mật | Sợi chỉ: hình tròn nào cũng chứa một hình tròn trống | Nói chính xác chữ "mảnh" |
| Phạm trù thứ nhất | Một thùng đầy cuộn chỉ, kèm danh sách | "Nhỏ" theo nghĩa tô pô |
| Quy tắc của ông Baire | Ra xa nửa bán kính, lấy một phần tư | Phần chứng minh |
| Định lý phạm trù Baire | Vùng nào cũng có người trốn | Chỉ ra rằng có một vật mà không cần gọi tên nó |
| Các phân số | Mỗi nhà một lá cờ | Xứ ấy không có thước đầy đủ |
| Độ dài 0 mà không thuộc phạm trù thứ nhất | Người lạ trong lâu đài của Oliver | Mảnh và ngắn là hai chuyện |
| Phòng có nắp | Compact thay cho đầy đủ | Những xứ không có thước |

## Thử nghĩ xem

1. Các nhà địa lý lần nào cũng giăng sợi chỉ qua đúng tâm, một sợi dọc rồi một sợi ngang, còn ông Baire đi sang phải, lên trên, sang trái, xuống dưới, rồi lại sang phải và cứ thế. Ông tới chỗ $p$ nào? Địa chỉ của $p$ gồm hai phân số, nên trong thùng có sợi chỉ đi qua $p$. Vì sao ông vẫn thắng?
2. Có thể phủ kín mặt phẳng bằng một danh sách các đường tròn không (chỉ tính đường, không tính phần bên trong)? Nếu được dùng cả dấu chấm và không cần xếp thành danh sách thì có phủ được không?
3. Lấy con đường từ $0$ đến $1$ rồi cắt bỏ ở chính giữa một khe mở dài $\frac14$. Ở giữa mỗi mảnh trong $2$ mảnh còn lại, cắt bỏ một khe dài $\frac1{16}$, ở giữa mỗi mảnh trong $4$ mảnh mới, cắt bỏ một khe dài $\frac1{64}$, và cứ thế. Tất cả các khe dài bao nhiêu? Phần còn lại có phải là không đâu trù mật không?

::: {.answers}
**Lời giải.** 1. Theo chiều ngang, ông đi sang phải $20$ cm, rồi lùi lại $\frac{20}{16}$, rồi tiến $\frac{20}{256}$ và cứ thế. Kết quả là $50+20\cdot\frac{16}{17}=68{,}82\ldots$, còn theo chiều dọc là $50+5\cdot\frac{16}{17}=54{,}70\ldots$ Trong ván này không ai giăng những sợi chỉ đi qua $p$. Nếu có người giăng thì tới lượt ấy ông đã tránh đi, và đã tới một chỗ khác. Chỗ trốn phụ thuộc vào cả danh sách. 2. Bằng một danh sách thì không, vì đường tròn là không đâu trù mật mà mặt phẳng thì đầy đủ. Không cần danh sách thì được: lấy mọi đường tròn cùng tâm, và lấy tâm ấy làm dấu chấm. 3. Các khe dài $\frac14+\frac2{16}+\frac4{64}+\ldots=\frac14+\frac18+\frac1{16}+\ldots=\frac12$. Phần còn lại là tập đóng, và sau bước $n$, mỗi mảnh của nó ngắn hơn $\frac1{2^n}$, nên nó không chứa khoảng nào. Phần ấy là không đâu trù mật, vậy mà vẫn chiếm một nửa chiều dài con đường.
:::

## Ghi chú lịch sử

**Khoảng nằm trong khoảng.** René Baire là con một người thợ may ở Paris. Ông đang dạy trung học thì viết luận án năm 1899 về những hàm số có bước nhảy. Ở trang 65, ông xét một tập gộp từ một danh sách các tập không đâu trù mật và gọi nó là "thuộc phạm trù thứ nhất". Rồi trong một phần bất kỳ của đoạn thẳng, ông chọn một khoảng không có điểm nào của tập đầu tiên, trong khoảng ấy lại chọn một khoảng không có điểm nào của tập thứ hai, cứ thế mãi, và tìm được một điểm không thuộc tập nào cả. Đó chính là trò chơi với những miếng bìa tròn. Sang trang sau ông nhận xét rằng nếu chỉ đếm số điểm, hay chỉ hỏi xem tập có trù mật không, thì chưa biết được tập thuộc phạm trù nào. Hai chữ "phạm trù" còn lại đến nay trong tên của định lý.

**Ông cần định lý để làm gì.** Luận án nói về những hàm $f$ là giới hạn của các hàm liên tục $f_1;f_2;f_3;\ldots$, nghĩa là tại mỗi chỗ $x$, các giá trị $f_1(x);f_2(x);f_3(x);\ldots$ càng lúc càng gần $f(x)$. Hàm $f$ như thế có thể có bước nhảy, nhưng nhờ định lý, khoảng nào cũng có những chỗ mà $f$ liên tục. Vậy hàm bằng $1$ tại mỗi phân số và bằng $0$ tại mọi chỗ khác không phải là giới hạn kiểu ấy, vì ở đâu nó cũng nhảy.

*Nguồn: R. Baire, "Sur les fonctions de variables réelles", Annali di Matematica (3) 3, 1899, mục 59, trang 65 và 66; J. J. O'Connor và E. F. Robertson, "René-Louis Baire", MacTutor History of Mathematics.*
