---
title: Cuốn nhật ký có hai chiếc đồng hồ
form: 2
quote: "Thưa ông, tôi xin gửi trả cuốn sách. Trang đầu thì có, nhưng sau trang nào cũng có tới hai trang kế tiếp."
by: "Người thợ đóng sách, gửi ông Moore, lần thứ ba"
---

"Trang nào tôi viết lúc nào thì tôi nói được," ông Moore bảo, "nhưng viết trước hay sau những trang kia thì tôi chịu." Rồi ông mở cuốn nhật ký mà trang nào cũng mang hai số.

Ông đang trên đường tới một cái hồ chưa ai từng thấy. Ông mang theo hai dụng cụ, một chiếc la bàn và một ống ngắm sao, mỗi thứ treo kèm một chiếc đồng hồ. Đồng hồ thứ nhất điểm một tiếng mỗi lần ông xem la bàn. Đồng hồ thứ hai điểm một tiếng mỗi lần ông ngắm được một ngôi sao. Tuần nào trời đầy mây thì chỉ đồng hồ thứ nhất kêu. Tuần nào băng giá, kim la bàn đông cứng, thì chỉ đồng hồ thứ hai kêu. Vậy trang mang số $(m,n)$ ghi những gì ông biết sau $m$ lần xem la bàn và $n$ ngôi sao. Cứ hai số là có một trang như thế, nên chưa người thợ đóng sách nào chịu nhận lại cuốn này.

Oliver không chịu nổi một cuốn sách không có thứ tự. Cậu gỡ các trang ra, bắt đầu xếp thành một chồng, đúng như người ta vẫn xếp trang sách: $(1,1)$, $(1,2)$, $(1,3)$, $(1,4)$. Cậu định xong hàng thứ nhất thì sang ngay hàng thứ hai. Đến bữa tối cậu xếp tới trang $(1,212)$, và cô bé Alice hỏi một câu khiến cậu ăn súp mất cả ngon. Làm sao đọc hết được một cuốn sách khi không ai nói được trang nào kế tiếp trang nào? Và vì sao một cuốn sách như thế lại tới được nơi mà không danh sách nào tới?

## Trang nào sau trang nào

Ông Moore bảo một trang đứng **sau** một trang khác nếu không chiếc đồng hồ nào của ông chạy lùi. Vậy $(3,3)$, $(2,4)$ và $(5,7)$ đều đứng sau $(2,3)$. Trang nào cũng được tính là đứng sau chính nó, quy ước thế cho đỡ dài lời.

Đến hai trang $(2,5)$ và $(5,2)$ thì cách so ấy bó tay. Ở trang này ông biết nhiều sao hơn, ở trang kia ông rành la bàn hơn. Chẳng trang nào đứng sau trang nào. Nhưng trang $(5,5)$ thì đứng sau cả hai, và ở đó ông dùng được mọi điều mà hai trang kia biết.

![Hình 1. Số thứ nhất m tính từ dưới lên, số thứ hai n tính từ trái sang. Bên trái, các trang đứng sau (2, 3) được tô xám. Bên phải, hai trang (2, 5) và (5, 2) không so được với nhau. Trang xám nhạt chỉ đứng sau một trong hai, còn góc đậm bắt đầu từ (5, 5) thì đứng sau cả hai.](figs/01-vi.svg)

Oliver hỏi vậy có phải muốn gọi cái gì là "sau" cũng được không. Không được. Phải giữ đúng ba luật, và luật nào cũng có việc của mình.

| Luật của chữ "sau" | Trong cuốn nhật ký | Để làm gì |
|---|---|---|
| Trang nào cũng đứng sau chính nó | $(2,3)$ và $(2,3)$ | "Kể từ trang này" là kể cả trang này |
| Đứng sau một trang sau thì vẫn là đứng sau | $(2,3)$, $(3,3)$, $(5,7)$ | Cứ đi tiếp thì không bao giờ tụt lại |
| Hai trang nào cũng có một trang chung đứng sau | $(5,5)$ cho $(2,5)$ và $(5,2)$ | Gộp được điều trang này biết với điều trang kia biết |

Một tập hợp khác rỗng có chữ "sau" như thế gọi là **tập định hướng**. Các số $1,2,3,\ldots$ là một ví dụ. Ở đó hai trang bất kỳ còn so được với nhau, nhưng luật đâu có đòi đến mức ấy.

Luật thứ ba trông hiền lành, cho đến khi có người phạm. Món súp của hội quán do một ủy ban chọn. Ủy ban có ba ủy viên 1, 2 và 3, nhưng bàn họp chỉ có hai chiếc ghế. Vậy nhóm nào họp được thì cũng chỉ có nhiều nhất hai người, và một nhóm đứng sau nhóm khác nếu nó chứa nhóm kia. Thế thì $\{1,2\}$ và $\{3\}$ không có nhóm chung nào đứng sau, vì ba người không ngồi vừa bàn. Biên bản ghi: kể từ nhóm $\{1,2\}$ trở đi là súp đậu. Biên bản cũng ghi: kể từ nhóm $\{3\}$ trở đi là súp bí. Câu nào cũng đúng, còn người đầu bếp thì ôm đầu.

![Hình 2. Mũi tên đi từ mỗi nhóm đến nhóm đứng sau nó. Có ba ghế thì mọi nhóm gặp nhau ở trên cùng. Chỉ có hai ghế thì {1, 2} và {3} không bao giờ gặp lại nhau.](figs/02-vi.svg)

## Thế nào là tới được cái hồ

Trên trang $(m,n)$ có ghi một chỗ trên bản đồ, và ông Moore biết chỗ ấy có thể sai đến đâu: nhiều nhất là $\frac1m+\frac1n$ dặm. Ông vẽ quanh hồ một vòng bán kính $\frac1{10}$ dặm. Kể từ trang nào thì mọi chỗ ông ghi đều nằm trong vòng?

| Trang | Có thể sai | Nằm trong vòng? |
|---|---:|---|
| $(1,1)$ | $2$ dặm | chưa chắc |
| $(1,212)$ | hơn $1$ dặm | chưa chắc |
| $(20,20)$ | $\frac1{10}$ | có thể ở ngay mép |
| $(21,21)$ | $\frac2{21}$, khoảng $0{,}095$ | có, và mọi trang đứng sau cũng vậy |

Vòng nào, dù nhỏ đến mấy, cũng có một trang như thế. Ta chỉ cần có vậy. Nhưng còn khối trang không đứng sau $(21,21)$. Trong số đó có trọn hàng thứ nhất, mà ở hàng ấy lúc nào ông cũng có thể sai hơn một dặm. Với dãy, "kể từ một số nào đó" nghĩa là "mọi số, trừ hữu hạn số". Ở đây có thể còn vô số trang nằm ngoài, mà chẳng hại gì. Chuyện của Oliver là thế đấy. Cậu tưởng một hàng dài vô tận là cả cuốn sách. Đồng hồ thứ hai của cậu vẫn chạy, còn đồng hồ thứ nhất đứng im.

![Hình 3. Mỗi ô vuông là một trang. Ở những trang màu cam, ông chỉ có thể sai chưa tới 1/10. Mọi trang đứng sau (21, 21) đều màu cam. Hàng thứ nhất, hàng Oliver đọc, thì đi xa đến đâu cũng không có trang cam nào.](figs/03-vi.svg)

Cuốn nhật ký kiểu này gọi là một **lưới**: một tập định hướng gồm các trang, và trên mỗi trang $\alpha$ ghi một điểm $x_\alpha$ của không gian. Lưới **hội tụ** đến $p$ nếu với mỗi lân cận $U$ của $p$ có một trang mà kể từ đó mọi điểm được ghi đều nằm trong $U$. Dãy nào cũng là lưới, với số trang là $1,2,3,\ldots$

::: {.verse}
**Hai chiếc đồng hồ**

| Một kêu khi ngó la bàn,
| Một kêu mỗi tối mây tan, sao bày.
| Trang kia đứng cạnh trang này,
| Hỏi trang nào trước, chau mày lặng thinh.
|
| Cứ đi, rồi sẽ thình lình
| Gặp trang biết hết phần mình, phần kia.
| Hai trang dù ngả chia lìa,
| Vẫn còn trang nữa sớm khuya đứng chờ.
:::

## Số trang cho tấm thẻ đỏ

Với cái hồ của ông Moore, vẫn còn cách cứu các danh sách cũ, bằng những trang $(1,1),(2,2),(3,3)$, cứ thế. Với chiếc hộp trong phòng hút thuốc thì không. Từ hộp ấy, được lấy ra nhiều thẻ bằng cả một danh sách, và không dãy thẻ trắng nào hội tụ đến thẻ đỏ. Một cuốn nhật ký đánh số $1,2,3,\ldots$ thì ít trang quá, vì mọi thẻ ghi trong đó gộp lại cũng chỉ thành một danh sách nữa. Alice ngồi nghĩ xem còn đánh số trang bằng gì được, rồi tìm ra câu trả lời ngay trên nắp hộp. Đánh số bằng chính các danh sách.

Thế là cô làm một cuốn nhật ký mà số trang là một danh sách thẻ trắng. Trang này đứng sau trang kia nếu danh sách của nó chứa mọi thẻ của danh sách kia. Hai danh sách nào cũng có một trang chung đứng sau, vì trộn được hai danh sách thành một. Còn trên trang mang danh sách $L$, cô ghi một tấm thẻ trắng *không có* trong $L$. Lúc nào cũng còn một tấm như vậy.

Bây giờ bạn cứ rào thẻ đỏ lại tùy ý. Bạn lấy ra một danh sách $L_0$, phần còn lại trong hộp là lân cận của bạn. Kể từ trang $L_0$, tấm thẻ nào được ghi cũng không có trong $L_0$, tức là vẫn còn trong hộp. Cuốn nhật ký hội tụ đến thẻ đỏ. Vẫn là chiếc hộp ấy, chỉ khác là bây giờ đã đủ trang.

![Hình 4. Ba trang nhật ký của Alice. Số trang là một danh sách, trên trang ghi một tấm thẻ trắng không có trong danh sách ấy. Trang bên dưới đứng sau cả hai trang bên trên.](figs/04-vi.svg)

Với điểm $p$ nào, trong không gian nào, cũng làm được như thế. Nếu $p$ nằm trong bao đóng của $A$ thì lân cận $U$ nào của $p$ cũng chứa một điểm của $A$. Ta lấy chính các lân cận làm số trang, nhỏ hơn thì đứng sau, và trên trang $U$ ghi một điểm nào đó của $A$ nằm trong $U$. (Hai lân cận thì lấy phần chung của chúng, tức là giao, làm trang chung đứng sau.) Lưới ấy hội tụ đến $p$. Còn nếu một lưới gồm các điểm của $A$ hội tụ đến $p$ thì lân cận nào của $p$ cũng có điểm được ghi, nên $p$ nằm trong bao đóng. Trong mọi không gian, lưới đều tìm ra bao đóng.

Nhưng phải nói cho sòng phẳng: làm thế là đã mượn đến một điều. Trên mỗi trang ấy phải chọn một điểm, mà không có quy tắc nào bảo chọn điểm nào. Điều cho phép ta chọn ở mọi trang cùng một lúc là **tiên đề chọn**. Với cánh cổng ở cuối con đường dài thì không cần. Ở đó số trang là các cột mốc, và trên trang của cột mốc nào ta ghi chính cột mốc ấy.

## Cỗ máy và hai giới hạn

Cỗ máy hai ngọn đèn đã qua được mọi lần thử bằng dãy. Bây giờ Alice lần lượt cho các thẻ trong nhật ký vào máy. Các thẻ đều trắng, nên đèn trắng cứ sáng hết trang này đến trang khác. Nhưng cuốn nhật ký hội tụ đến thẻ đỏ, mà với thẻ đỏ thì đèn đỏ sáng. Cô đã bắt quả tang nó. Máy không liên tục ở $p$ thì thế nào cũng có một lưới làm lộ chuyện. Bởi không liên tục ở $p$ nghĩa là có một lân cận $V$ của $f(p)$ sao cho trong lân cận $U$ nào của $p$ cũng có một điểm mà $f$ không đưa vào $V$. Cứ ghi điểm ấy lên trang $U$, thế là các kết quả không bao giờ tới gần $f(p)$.

Một cuốn nhật ký có thể có hai giới hạn không? Trong **không gian Hausdorff**, nơi hai điểm khác nhau luôn có hai lân cận không chung điểm nào, thì không thể. Kể từ một trang, mọi điểm được ghi nằm trong lân cận thứ nhất. Kể từ một trang khác, chúng nằm trong lân cận thứ hai. Vậy ở trang chung đứng sau, chúng phải nằm trong cả hai. Đây là lúc luật thứ ba làm việc. Trong hộp thì khác. Lấy thẻ $3$ và thẻ $8$. Dù đã lấy ra hai danh sách nào, vẫn còn những thẻ thuộc cả hai lân cận. Vậy ta dùng cặp lân cận làm số trang, và trên mỗi trang ghi một thẻ thuộc cả hai. Lưới ấy hội tụ đến $3$ và hội tụ cả đến $8$. Nói chung, một không gian là Hausdorff khi và chỉ khi không lưới nào có hai giới hạn. Dãy thì không thấy được điều này: trong hộp không dãy nào có hai giới hạn, thế mà chiếc hộp vẫn không phải là không gian Hausdorff.

![Hình 5. Một lân cận của thẻ 3 và một lân cận của thẻ 8, cái nào cũng là chiếc hộp đã bớt một danh sách. Chúng luôn có thẻ chung, và một lưới gồm những thẻ chung đi tới cả hai.](figs/05-vi.svg)

## Cuốn nhật ký chép lại

Con kiến hay quên trong bếp cứ quay về chỗ xuất phát, và lần nào ra đi nó cũng đến gần viên đường hơn. Nó không có giới hạn. Nhưng sau giây nào cũng còn một giây về sau mà lúc ấy nó ở trong cái vòng bạn vừa đặt. Một điểm $p$ có tính chất đó, với mọi lân cận, gọi là một **điểm tụ** của cuốn nhật ký. Con kiến có hai điểm tụ, là viên đường và chỗ xuất phát.

Với một điểm tụ, ta làm được một cuốn nhật ký mới đi hẳn tới đó. Oliver chép nhật ký của con kiến hay quên, bỏ hết những giây nó đứng ở chỗ xuất phát. Từ $1,\frac12,1,\frac14,1,\frac18,\ldots$ cậu còn lại $\frac12,\frac14,\frac18,\ldots$, và bản chép đi tới viên đường. Bản chép có trang riêng và có chữ "sau" riêng, trên mỗi trang mới có một mũi tên chỉ tới trang cũ đã chép. Nó gọi là một **lưới con** nếu rồi nó vượt hẳn qua mọi trang cũ: bạn gọi tên một trang cũ nào, cũng có một trang mới mà kể từ đó mọi mũi tên đều chỉ tới những trang đứng sau trang bạn gọi. Mũi tên được chỉ lại một trang đã chỉ, và được lùi lại một chút như trong hình.

![Hình 6. Bản chép của Oliver chỉ tới các trang cũ 3, 1, 7, 5, 11, 9, 15, 13. Cứ một lần tiến lại một lần lùi, nhưng kể từ trang mới số 7 thì mọi mũi tên đều vượt quá 10. Các khoảng cách chép lại tiến về 0.](figs/06-vi.svg)

::: {.verse}
**Oliver chép nhật ký**

| Chép trang ba, trang một,
| Trang bảy rồi trang năm.
| "Cậu đi lùi rồi đó!"
| "Lùi, mà tớ rất chăm.
|
| Cứ gọi trang nào đó,
| Xa mấy tớ cũng qua.
| Qua rồi là đi miết,
| Không về lại trang ba."
:::

Một điểm là điểm tụ của lưới khi và chỉ khi có một lưới con hội tụ đến nó. Từ điểm tụ làm ra lưới con thì phải chọn số trang cho khéo. Mỗi trang mới là một cặp $(\alpha,U)$: một trang cũ $\alpha$, và một lân cận $U$ của $p$ chứa điểm ghi trên trang $\alpha$. Mũi tên chỉ tới $\alpha$. Cặp này đứng sau cặp kia nếu trang cũ của nó đứng sau, và lân cận của nó nằm trong lân cận kia. Hai cặp có cặp chung nào đứng sau không? Lấy phần chung của hai lân cận. Vì $p$ là điểm tụ nên có một trang đứng sau cả hai trang cũ mà điểm ghi ở đó nằm trong phần chung ấy. Vậy các cặp làm thành một tập định hướng, và cứ đi tiếp thì vừa vượt qua mọi trang cũ, vừa lọt vào mọi lân cận. Nếu chỉ cho phép dãy con thì định lý này sai. Sách cẩm nang có một dãy có điểm tụ mà không dãy con nào đi tới đó.

## Túi hóa đơn

Nếu không đi tìm hồ thì những cuốn nhật ký ấy dùng để làm gì? Ông Moore dốc ra bàn một túi hóa đơn của chuyến đi, chẳng theo thứ tự nào, mà ông thì phải cộng lại. Ở đây số trang là một xấp gồm hữu hạn tờ hóa đơn, xấp này đứng sau xấp kia nếu nó chứa xấp kia, và trên trang ghi tổng của xấp. Nếu các hóa đơn là $\frac12,\frac14,\frac18,\ldots$ thì kể từ xấp gồm bốn tờ đầu, tổng nào cũng nằm giữa $\frac{15}{16}$ và $1$. Lưới hội tụ đến $1$, và chưa ai phải nói tờ nào đứng trước.

Trong túi thứ hai vừa có tiền phải trả vừa có tiền được trả lại: $1,-\frac12,\frac13,-\frac14,\ldots$ Cộng lần lượt thì có giới hạn, khoảng $0{,}693$. Để trong túi thì không. Bạn cứ lấy một xấp bất kỳ, chẳng hạn mười tờ đầu, tổng là $0{,}646$. Thêm vào các tờ $\frac1{11},\frac1{13},\ldots,\frac1{75}$, toàn tiền phải trả, thì tổng tăng hơn $1$. Sau xấp nào cũng làm được như vậy, nên không trang nào đủ muộn. Một tổng không có thứ tự có giới hạn khi và chỉ khi tổng các độ lớn, tức là đổi mọi dấu trừ thành dấu cộng, là hữu hạn.

![Hình 7. Hai chiếc túi. Bên trái, mọi tổng về sau ở yên trong dải hẹp. Bên phải, trong xấp đã có những tờ nào thì vẫn tăng thêm được hơn 1.](figs/07-vi.svg)

| Nhật ký | Số trang | Đứng sau | Trên trang ghi |
|---|---|---|---|
| Con kiến mệt | một giây | số lớn hơn | chỗ con kiến đứng |
| Ông Moore | hai số | không số nào nhỏ đi | vị trí cái hồ |
| Chiếc hộp của Alice | một danh sách thẻ | chứa danh sách kia | một thẻ không có trong đó |
| Cánh cổng | một cột mốc | xa hơn trên đường | chính cột mốc ấy |
| Chiếc túi | một xấp hóa đơn | chứa xấp kia | tổng của xấp |

## Con đường đã đi

![Hình 8. Từ hai chiếc đồng hồ đến túi hóa đơn.](figs/08-vi.svg)

Oliver xếp chồng trang của mình vào lại cuốn sách, trang $(1,212)$ nằm trên cùng. Đúng lúc ấy có người kéo chuông cửa bếp. Đó là họa sĩ Victor, sang hỏi mượn một chiếc rây. Ông ngó qua vai ông Moore, khen cái hồ đẹp. Nhưng ông không hiểu người ta ghi lại mình nghĩ điều gì vào lúc nào để làm chi. Người vẽ tranh chỉ cần biết vật ở đâu. Ông xin một cục tẩy, định tẩy sạch mọi số trang. Nếu quên hết lúc nào và chỉ giữ lại ở đâu, một chuyến đi còn lại những gì?

## Bí mật toán học

> **Tập định hướng.** Một tập $D$ khác rỗng cùng một quan hệ $\preceq$ sao cho $\alpha\preceq\alpha$, sao cho từ $\alpha\preceq\beta$ và $\beta\preceq\gamma$ suy ra $\alpha\preceq\gamma$, và sao cho với mọi $\alpha,\beta\in D$ có $\gamma\in D$ thỏa $\alpha\preceq\gamma$ và $\beta\preceq\gamma$.
>
> **Lưới.** Một lưới trong $X$ là một ánh xạ $D\to X$, viết là $(x_\alpha)_{\alpha\in D}$. Lưới hội tụ đến $p$ nếu với mỗi lân cận $U$ của $p$ có $\alpha_0$ sao cho $x_\alpha\in U$ với mọi $\alpha\succeq\alpha_0$.
>
> **Bao đóng, liên tục, giới hạn.** Trong mọi không gian: $p\in\overline A$ khi và chỉ khi có một lưới trong $A$ hội tụ đến $p$. Ánh xạ $f$ liên tục tại $p$ khi và chỉ khi từ $x_\alpha\to p$ luôn suy ra $f(x_\alpha)\to f(p)$. Một không gian là Hausdorff khi và chỉ khi không lưới nào có hai giới hạn khác nhau.
>
> **Lưới con và điểm tụ.** Điểm $p$ là điểm tụ nếu với mỗi lân cận $U$ của $p$ và mỗi $\alpha_0$ có $\alpha\succeq\alpha_0$ với $x_\alpha\in U$. Lưới con là $y_\beta=x_{\varphi(\beta)}$ với $\varphi\colon E\to D$, trong đó $E$ là tập định hướng và với mỗi $\alpha_0$ có $\beta_0$ sao cho $\varphi(\beta)\succeq\alpha_0$ với mọi $\beta\succeq\beta_0$. Một điểm là điểm tụ khi và chỉ khi có một lưới con hội tụ đến nó.

Hãy đọc $\alpha\preceq\beta$ là "$\beta$ đứng sau $\alpha$", và $\beta\succeq\alpha$ cũng nói như vậy. Mũi tên trong $x_\alpha\to p$ nghĩa là "hội tụ đến". $D$ là tập các số trang của cuốn cũ, $E$ là của cuốn mới, còn $\varphi$ là mũi tên chỉ từ trang mới sang trang cũ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tập định hướng | Hai chiếc đồng hồ, và một trang đứng sau cả hai trang | Đi tiếp được mà không cần một thứ tự duy nhất |
| Lưới | Nhật ký, mỗi trang ghi một điểm | Tới những nơi không dãy nào tới |
| Lưới hội tụ | Kể từ một trang nào đó, mọi điểm được ghi ở trong vòng | Nói được cuốn nhật ký dẫn về đâu, dù vô số trang còn ở ngoài |
| Lấy lân cận làm số trang | Danh sách thẻ lấy ra chính là số trang | Tìm mọi điểm của bao đóng, và mọi điểm mà máy làm rách |
| Hausdorff | Súp đậu và súp bí không thể cùng thắng | Biết rằng giới hạn chỉ có một |
| Lưới con | Bản chép có mũi tên chỉ về trang cũ | Đi tới một điểm tụ |
| Tổng không có thứ tự | Một túi hóa đơn | Biết khi nào cộng theo thứ tự nào cũng được |

## Thử nghĩ xem

1. Tìm một trang đứng sau cả $(7,2)$ và $(4,9)$. Trang đầu tiên như vậy là trang nào?
2. Kể từ trang $(m,m)$ nào thì mức ông Moore có thể sai, tức là $\frac1m+\frac1n$, nhỏ hơn $\frac12$ dặm? Ở trang $(3,100)$, mức ấy có nhỏ hơn thế không?
3. Các số $\ldots,-2,-1,0,1,2,\ldots$, với "lớn hơn là đứng sau", làm thành một tập định hướng. Trên trang $n$ ghi số $2^{-n}$, vậy trang $1$ ghi $\frac12$, trang $0$ ghi $1$, trang $-1$ ghi $2$, trang $-2$ ghi $4$. Lưới này có hội tụ không? Lật ngược thật xa về trước thì gặp những số nào?

::: {.answers}
**Lời giải.** 1. Trang đầu tiên là $(7,9)$, mọi trang chung khác đều đứng sau nó. 2. Ở $(4,4)$ mức có thể sai là $\frac14+\frac14=\frac12$, vẫn hơi nhiều. Ở $(5,5)$ mức ấy là $\frac25$, và kể từ đó luôn nhỏ hơn $\frac12$. Ở $(3,100)$ nó là $\frac13+\frac1{100}$, khoảng $0{,}343$, nên cũng nhỏ hơn $\frac12$, dù trang này không đứng sau $(5,5)$. 3. Lưới hội tụ đến $0$, vì kể từ một trang nào đó, mọi số được ghi đều nhỏ tùy ý. Lật ngược về trước thì gặp $2,4,8,16,\ldots$, lớn mãi không dừng, và điều ấy không ảnh hưởng gì đến giới hạn.
:::

## Ghi chú lịch sử

**Cái tên suýt nữa là con đường.** Ông E. H. Moore ngoài đời không phải nhà thám hiểm. Từ năm 1896 đến năm 1931, ông đứng đầu khoa toán ở Chicago. Người ta kể ông hiền lành, nhưng trên lớp đôi khi tỏ ra sốt ruột. Năm 1922, ông cùng H. L. Smith công bố bài "A General Theory of Limits", và đến năm 1952 vẫn còn một bài báo mang mấy chữ "Moore-Smith Limits" trong tên. Tác giả bài ấy, E. J. McShane, đề nghị gọi là "stream", dòng nước, vì cái đứng sau thì nằm xuôi dòng. Cái tên ngắn "net", tức là lưới, do J. L. Kelley đặt. Ông từng nghĩ đến chữ "way", con đường, và nếu thế thì lưới con đã thành "subway", tàu điện ngầm. Mở cuốn sổ có hai chiếc đồng hồ, ta nhớ cả ba cái tên.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Eliakim Hastings Moore", MacTutor History of Mathematics Archive; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)"; E. H. Moore và H. L. Smith, "A General Theory of Limits", American Journal of Mathematics 44 (1922); E. J. McShane, "Partial Orderings and Moore-Smith Limits", American Mathematical Monthly 59 (1952).*
