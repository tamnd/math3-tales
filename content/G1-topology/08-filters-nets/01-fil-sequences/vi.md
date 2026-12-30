---
title: Hội quán của những người chưa tới nơi
form: 2
quote: "Từ một phút trước tôi đã bảo là sắp tới. Mỗi giây trôi qua, câu ấy lại đúng thêm một chút."
by: "Con kiến mệt"
---

Hội quán của những người chưa tới nơi chỉ có một điều lệ đáng kể: ai đã tới nơi thì phải trả lại chìa khóa. Hội viên toàn là nhà thám hiểm. Mùa đông họ về đây trú, vì ghế ở đây sâu, súp ở đây nóng, và người nào cũng đang trên đường đến một nơi nào đó. Đã bốn mươi năm, chưa có chiếc chìa khóa nào được trả lại.

Bếp của hội quán ấm đến nỗi kiến sống ở đó suốt mùa đông. Oliver đặt một viên đường lên chiếc bàn đá, và một con kiến lên đường. Con kiến này đã mệt lắm. Mỗi giây nó chỉ đi nổi một nửa quãng đường còn lại. Sau một phút, giữa nó và viên đường không còn lọt nổi một sợi tóc, vậy mà nó vẫn còn đang đi.

Ông Moore, nhà thám hiểm đi lâu nhất trong hội, nhìn con kiến qua vành đĩa súp. Ông muốn biết nó có phải trả chìa khóa hay không. "Coi như nó tới rồi còn gì," Oliver nói. "Nó sẽ chẳng bao giờ chạm được vào viên đường," cô bé Alice đáp. Giáo sư Abel, người đến hội quán vì món súp, bảo rằng trước khi tịch thu chìa khóa của một con kiến, phải nói cho rõ "tới" nghĩa là gì đã.

Thế là trên bàn, cạnh viên đường, có thêm hai câu hỏi. Một chuyến đi không bao giờ tới nơi thì làm sao nói được nó dẫn về đâu? Và có phải nơi nào ta cũng đến gần được theo cách ấy, bước thứ nhất, bước thứ hai, rồi bước thứ ba?

## Những vòng chỉ

Trong túi Oliver vẫn còn chiếc thước mang từ nhà, chiếc thước duy nhất ở Topolia. Con kiến xuất phát cách viên đường một mét. Vậy khoảng cách của nó, cứ mỗi giây một số, là

$$1,\ \tfrac12,\ \tfrac14,\ \tfrac18,\ \tfrac1{16},\ \ldots$$

Alice tìm một cách thử những con số ấy. Cô đặt quanh viên đường những vòng chỉ, vòng sau nhỏ hơn vòng trước, và với vòng nào cũng hỏi: con kiến có vào không, và vào rồi có ở lại không?

| Vòng có bán kính | Kiến ở bên trong từ giây thứ | Lúc đó còn cách |
|---|---:|---:|
| $\frac1{10}$ mét | 4 | $\frac1{16}$ |
| $\frac1{100}$ mét | 7 | $\frac1{128}$ |
| $\frac1{1000}$ mét | 10 | $\frac1{1024}$ |

![Hình 1. Năm vị trí đầu tiên của con kiến mệt. Vòng quanh viên đường có bán kính 1/10. Mép nét đứt không thuộc về vòng.](figs/01-vi.svg)

Vòng nhỏ đến mấy thì cũng có một giây mà từ đó trở đi con kiến ở bên trong. Không vòng nào chặn được nó mãi. Nó không bao giờ tới nơi, nhưng vòng nào rồi nó cũng vào và ở lại. Thế là đủ, chẳng cần giây cuối cùng.

Oliver nghĩ rằng ghé qua một lần là đủ. Nhưng trên bàn còn một con kiến thứ hai, tính hay quên. Nó đi được nửa đường, sực nhớ ra chuyện gì đó, bèn quay về chỗ xuất phát. Lần sau nó đến gần hơn, chỉ còn cách một phần tư mét, rồi lại quay về: $1,\frac12,1,\frac14,1,\frac18,1,\ldots$ Vòng nào nó cũng ghé, nhưng những vòng nhỏ chẳng vòng nào giữ được nó. Không ai bảo chuyến đi ấy dẫn tới viên đường.

![Hình 2. Khoảng cách từ hai con kiến đến viên đường qua từng giây. Dải xám là vòng có bán kính 1/10. Một con ở lại trong dải, con kia lần nào cũng đi ra.](figs/02-vi.svg)

Muốn có vòng thì phải có thước, mà ở Topolia trừ Oliver ra không ai có thước. Nhưng ở đó ai cũng biết thế nào là lân cận của một chỗ. **Lân cận** của $p$ là một tập hợp mà trong đó $p$ còn chỗ trống ở mọi phía, nghĩa là nó chứa một tập mở có $p$ bên trong. Vậy điều vừa nói về con kiến có thể nói lại mà không cần thước. Một danh sách $x_1,x_2,x_3,\ldots$, mỗi số thứ tự một chỗ, gọi là một **dãy**. Dãy **hội tụ** đến $p$ nếu với mỗi lân cận $U$ của $p$ có một số $N$ sao cho $x_n$ nằm trong $U$ với mọi $n\ge N$. Khi ấy $p$ là một **giới hạn** của dãy.

::: {.verse}
**Con kiến mệt**

| Mỗi giây một nửa đường dài,
| Nửa kia còn đó, miệt mài chưa xong.
| Tối nay chưa tới, đừng mong,
| Sang năm hỏi lại, vẫn không khác gì.
| Nhưng mà cứ đặt vòng đi,
| Vòng dù bé tí, lo chi chẳng vào.
| Vào rồi, chẳng có khi nào
| Vì thìa bạc sáng mà chào bước ra.
:::

## Mỗi vòng một mẩu vụn

Bây giờ ta hỏi ngược lại. Trên bàn có một chỗ $p$ và một tập hợp $A$ gồm những mẩu vụn bánh. Giả sử lân cận nào của $p$, dù nhỏ đến mấy, cũng có một mẩu vụn của $A$. Nghĩa là không thể rào $p$ lại để tách nó khỏi đám vụn. Tiếng Topolia nói rằng $p$ nằm trong **bao đóng** của $A$, viết là $\overline A$. Khi ấy có phải lúc nào cũng tìm được một dãy mẩu vụn hội tụ đến $p$ không?

Oliver bảo có, và cậu có cách làm hẳn hoi. Cậu đặt quanh $p$ các vòng bán kính $1,\frac12,\frac13,\ldots$ rồi nhặt trong mỗi vòng một mẩu. Mẩu nhặt ở vòng $n$ và mọi mẩu về sau đều nằm trong vòng $n$. Vậy các mẩu của cậu làm thành một dãy, và dãy ấy hội tụ đến $p$.

![Hình 3. Các chấm là vụn bánh của A. Số màu xám là số của vòng. Oliver nhặt mẩu 1 trong vòng lớn nhất, mẩu 2 trong vòng kế tiếp, cứ thế. Các mẩu ấy dẫn tới p.](figs/03-vi.svg)

Cách này hay. Nhưng nhờ đâu mà nó dùng được? Nhờ các vòng đứng thành một danh sách, vòng 1, vòng 2, vòng 3, và danh sách ấy đã đủ: bạn nêu ra lân cận nào của $p$ thì cũng có một vòng trong danh sách nằm gọn trong đó. Không gian mà điểm nào cũng có một danh sách lân cận như thế gọi là **thỏa tiên đề đếm được thứ nhất**. (Đếm được nghĩa là xếp được vào một danh sách với các số thứ tự $1,2,3,\ldots$) Thế giới nào có thước cũng thỏa tiên đề ấy. Oliver tin chắc những thế giới khác cũng vậy. Muốn đến một nơi, cậu nói, chỉ cần kiên nhẫn, mà kiên nhẫn thì cậu có thừa.

## Chiếc hộp có một tấm thẻ đỏ

Trong phòng hút thuốc của hội quán có một chiếc hộp đựng thẻ, mỗi số thực một tấm. Nhiều đến nỗi không danh sách nào ghi hết. Cantor đã chứng minh rằng ai ngồi viết các số thực, số này đến số khác, viết mãi mãi, thì vẫn bỏ sót. Tấm thẻ mang số $0$ màu đỏ, những tấm khác đều trắng.

Trên nắp hộp ghi rõ ở đây thế nào là lân cận. *Được lấy thẻ ra, nhiều bằng cả một danh sách cũng được, nhưng không được nhiều hơn. Phần còn lại trong hộp là một tập mở.* (Tập rỗng cũng là tập mở.) Như thế là đúng luật của tập mở. Hai người lần lượt lấy ra hai danh sách thì có thể trộn hai danh sách ấy thành một, nên phần chung của hai tập mở vẫn mở.

Có rào được tấm thẻ đỏ để tách nó khỏi các thẻ trắng không? Bạn cứ lấy ra một danh sách tùy thích. Thẻ trắng nhiều hơn mọi danh sách, nên trong hộp vẫn còn thẻ trắng. Lân cận nào của thẻ đỏ cũng có thẻ trắng, vậy thẻ đỏ nằm trong bao đóng của đám thẻ trắng.

Oliver giở sổ, kiên nhẫn viết ra một danh sách thẻ trắng để đi tới tấm thẻ đỏ: $1,\frac12,\frac14,\frac18,\ldots$, đúng những con số của con kiến. Cậu viết xong, giáo sư bèn lấy ra khỏi hộp đúng những tấm thẻ có trong danh sách ấy. Luật cho phép, vì đó là một danh sách. Phần còn lại trong hộp là một lân cận của thẻ đỏ, và chuyến đi của Oliver không vào được trong đó. Đến bước thứ mười không, bước thứ một triệu cũng không. Chẳng có bước nào ở bên trong cả.

![Hình 4. Bên trái: đã lấy ra một danh sách, quanh thẻ đỏ vẫn còn thẻ trắng. Bên phải: lấy ra đúng danh sách của Oliver, và lân cận này không còn tấm nào của cậu.](figs/04-vi.svg)

Cậu viết danh sách mới, giáo sư lấy ra danh sách mới. Đến đây Oliver cất bút chì. Kiên nhẫn chẳng giúp được gì, vì danh sách thẻ trắng *nào* cũng lấy ra được. Vậy không dãy thẻ trắng nào hội tụ đến thẻ đỏ. Chỉ những dãy cuối cùng đứng hẳn ở thẻ đỏ mới tới đó, chẳng hạn $5,3,0,0,0,\ldots$ Với mọi tấm thẻ $p$ khác cũng thế. Dãy nào đi tới $p$ thì bạn cứ lấy ra tất cả những thẻ của dãy mà không phải là $p$. Phần còn lại là một lân cận của $p$, nên từ một bước nào đó dãy phải ở trong ấy, mà ở trong ấy thì nó chỉ còn có thể đứng tại chính $p$.

| | Thế giới có thước | Chiếc hộp |
|---|---|---|
| Lân cận nào của $p$ cũng gặp $A$? | đúng | đúng, lúc nào cũng còn thẻ trắng |
| Một danh sách lân cận có đủ cho $p$? | đủ, các vòng $1,\frac12,\frac13,\ldots$ | thiếu, vì nếu đủ thì cách của Oliver đã dùng được |
| Có dãy nào trong $A$ tới $p$? | có, mỗi vòng một mẩu vụn | không, vì lấy ra được cả dãy |

## Con đường có cánh cổng

Oliver bảo chuyện như thế chỉ có trong một chiếc hộp do ai đó cố ý bày ra. Ông Moore lắc đầu. "Tôi đi trên một con đường như thế đã bốn mươi năm rồi," ông nói.

Trên con đường ấy, các cột mốc mang số $0,1,2,3,\ldots$, và sau tất cả chúng lại có một cột mốc nữa. Nó tên là $\omega$, đọc là "ô-mê-ga". Rồi đến $\omega+1$, $\omega+2$, cứ thế, và sau tất cả những cột ấy lại có một cột. Quả có một con đường như vậy, đó cũng là điều Cantor tìm ra, và ở đây ta đành tin ông. Con đường có hai tính chất. Chọn cột nào thì các cột đứng trước nó cũng xếp vừa một danh sách. Nhưng tất cả cột mốc của con đường gộp lại thì không danh sách nào chứa hết.

Cuối đường là một cánh cổng, tên là $\omega_1$. Lân cận của cổng chứa cánh cổng và mọi thứ kể từ sau một cột mốc nào đó. Vậy không thể rào cánh cổng để tách nó khỏi con đường, vì sau cột mốc nào cũng còn những cột mốc khác.

Ông Moore đã dựng một trại ở cột $\alpha_1$, rồi một trại ở $\alpha_2$, rồi một trại ở $\alpha_3$, cứ thế. Trước mỗi trại chỉ có một danh sách cột mốc, mà nhiều danh sách vô tận vẫn trộn được thành một: lấy mục đầu của danh sách 1, rồi mục hai của danh sách 1 và mục đầu của danh sách 2, rồi mục ba của danh sách 1, mục hai của danh sách 2, mục đầu của danh sách 3, cứ thế. Nhưng cả con đường thì không vừa một danh sách, nên phải có một cột $\gamma$ đứng sau mọi trại của ông. Lân cận của cổng bắt đầu từ sau $\gamma$ không chứa trại nào.

![Hình 5. Con đường dài. Trước mỗi cột mốc chỉ có một danh sách cột mốc. Sau mọi trại có một cột γ, và lân cận của cổng bắt đầu từ sau γ không chứa trại nào.](figs/05-vi.svg)

Cánh cổng nằm trong bao đóng của con đường, vậy mà không dãy cột mốc nào hội tụ đến nó. Chính vì thế ông Moore vẫn còn giữ chìa khóa.

## Cỗ máy qua được mọi lần thử

Có người sẽ nhún vai rồi ở nhà cho khỏe. Nhưng ai chế tạo máy móc thì phải để tâm. Một cỗ máy $f$ là **liên tục** nếu nó không xé rách gì cả: với mỗi tập mở các kết quả, tập hợp mọi đầu vào dẫn tới đó cũng mở. Nói bằng tập đóng cũng được. Một tập là **đóng** nếu mọi thứ ở ngoài nó làm thành một tập mở, hay cũng vậy, nếu nó chứa bao đóng của chính mình. Vậy với mỗi tập đóng các kết quả, các đầu vào dẫn tới đó làm thành một tập đóng: cứ nhìn phần ở ngoài là thấy. Người quen dùng thước sẽ thử máy bằng dãy. Nếu $x_n$ hội tụ đến $p$ thì $f(x_n)$ phải hội tụ đến $f(p)$.

Đây là một cỗ máy có hai ngọn đèn, một đỏ, một trắng. Cho thẻ đỏ vào thì đèn đỏ sáng. Cho bất cứ thẻ nào khác vào thì đèn trắng sáng. Mỗi ngọn đèn đứng riêng là một tập mở các kết quả. Bây giờ thử bằng dãy. Trong hộp, dãy nào hội tụ thì cuối cùng cũng đứng hẳn ở một tấm thẻ, nên đèn cuối cùng cũng thôi đổi. Thử bằng dãy nào, máy cũng qua được.

Vậy mà nó vẫn làm rách. Một mình ngọn đèn đỏ là tập mở. Dẫn tới đèn đỏ chỉ có tấm thẻ đỏ, và một mình thẻ đỏ thì không phải tập mở, vì muốn chỉ còn lại nó, bạn phải lấy ra tất cả thẻ trắng, mà thẻ trắng thì không vừa một danh sách.

![Hình 6. Cỗ máy có hai ngọn đèn. Dãy nào đi tới một tấm thẻ thì cũng đi tới đúng ngọn đèn. Nhưng một mình đèn đỏ thì mở, một mình thẻ đỏ thì không mở.](figs/06-vi.svg)

Vậy ở những thế giới nào ta tin được phép thử bằng dãy? Một không gian gọi là **không gian dãy** nếu ở đó, tập nào mà dãy của nó không bao giờ hội tụ đến một điểm nằm ngoài thì tập ấy đóng. Trong không gian như thế, phép thử máy bằng dãy là đáng tin. (Lấy một tập đóng $C$ các kết quả, và một dãy đầu vào $x_n$ đều dẫn tới $C$. Nếu dãy hội tụ đến $p$ thì $f(x_n)$ hội tụ đến $f(p)$, và $f(p)$ nằm trong $C$ vì $C$ đóng. Vậy $p$ cũng dẫn tới $C$. Không giới hạn nào rơi ra ngoài tập các đầu vào ấy, nên tập ấy đóng.) Cách nhặt vụn bánh của Oliver cho thấy: không gian nào thỏa tiên đề đếm được thứ nhất cũng là không gian dãy. Chiều ngược lại thì sai, sách cẩm nang có nêu một không gian dãy không thỏa tiên đề ấy. Trong chiếc hộp, đám thẻ trắng không đóng, vì thẻ đỏ nằm trong bao đóng của chúng, thế mà không dãy thẻ trắng nào có giới hạn ở ngoài đám ấy. Vậy chiếc hộp không phải là không gian dãy. Con đường dài với cánh cổng cũng không, và vì cùng một lẽ: cổng nằm trong bao đóng của các cột mốc, mà không danh sách cột mốc nào tới đó.

![Hình 7. Ba loại không gian, loại này nằm trong loại kia, mỗi loại một ví dụ.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ con kiến đến cánh cổng.](figs/08-vi.svg)

Oliver xé tờ danh sách ra khỏi sổ, và Alice viết mấy dòng vào mặt sau.

::: {.verse}
**Tấm thẻ đỏ**

| Cậu viết một danh sách,
| Viết suốt cả mùa đông.
| Tớ lấy đi bằng sạch,
| Hộp vẫn trắng như bông.
|
| Viết thêm nghìn trang nữa,
| Tớ lại lấy ra liền.
| Chẳng dãy nào tới đỏ,
| Mà trắng vẫn kề bên.
:::

Con kiến mệt được giữ chìa khóa, nhưng hội quán ghi địa chỉ mới của nó vào sổ, vì bây giờ ai cũng biết nó đang đi về đâu. Ông Moore ăn xong súp, đi lấy cuốn nhật ký của mình và đặt xuống cạnh viên đường. Cuốn sổ dày như một ổ bánh mì, và các trang không đánh số $1,2,3$. Trang nào cũng mang hai số. Phải đánh số kiểu gì thì mới đủ cho một nơi mà không danh sách nào tới được?

## Bí mật toán học

> **Hội tụ.** Dãy $(x_n)$ trong không gian $X$ hội tụ đến $p$ nếu với mỗi lân cận $U$ của $p$ có số $N$ sao cho $x_n\in U$ với mọi $n\ge N$.
>
> **Dãy và bao đóng.** Nếu một dãy trong $A$ hội tụ đến $p$ thì $p\in\overline A$. Nếu $X$ thỏa tiên đề đếm được thứ nhất thì chiều ngược lại cũng đúng: mỗi $p\in\overline A$ là giới hạn của một dãy trong $A$.
>
> **Khi chiều ngược lại sai.** Cho tập các số thực với các tập mở là tập rỗng và mọi tập có phần bù đếm được. Khi đó chỉ những dãy không đổi kể từ một số thứ tự nào đó mới hội tụ, nhưng $0$ nằm trong bao đóng của tập mọi số khác. Trong $[0,\omega_1]$, điểm $\omega_1$ nằm trong bao đóng của $[0,\omega_1)$, và không dãy nào trong $[0,\omega_1)$ hội tụ đến nó.
>
> **Liên tục.** Ánh xạ liên tục đưa dãy có giới hạn $p$ thành dãy có giới hạn $f(p)$. Nếu $X$ là không gian dãy thì ánh xạ nào có tính chất này cũng liên tục. Không gian nào thỏa tiên đề đếm được thứ nhất cũng là không gian dãy.

Ở đây $x\in U$ nghĩa là $x$ nằm trong $U$. Phần bù của một tập hợp gồm mọi thứ không nằm trong nó. Ví dụ thứ nhất là chiếc hộp, ví dụ thứ hai là con đường dài với cánh cổng: $[0,\omega_1]$ có cả cổng, $[0,\omega_1)$ là con đường không có cổng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn của dãy | Con kiến mà không vòng nào chặn được mãi | Nói được một chuyến đi không có hồi kết dẫn về đâu |
| Bao đóng | Một chỗ không rào được khỏi đám vụn bánh | Tìm những điểm dính liền với một tập hợp dù không nằm trong đó |
| Thỏa tiên đề đếm được thứ nhất | Mỗi số thứ tự một vòng, thế là đủ | Biết khi nào cách của Oliver dùng được |
| Chiếc hộp | Viết danh sách nào thì cũng bị lấy ra danh sách ấy | Thấy rằng có nơi không danh sách nào dẫn tới |
| Con đường dài | Một cột mốc đứng sau mọi trại | Vẫn chuyện ấy, không cần chiếc hộp |
| Không gian dãy | Không dãy nào có giới hạn ở ngoài tập hợp thì tập hợp đóng | Biết khi nào tin được phép thử bằng dãy |

## Thử nghĩ xem

1. Vì sao dãy $1,\frac12,\frac14,\ldots$ hội tụ đến $0$ ở trên bàn, mà trong hộp thì không? Các con số vẫn là một.
2. Trong hộp, dãy nào hội tụ đến thẻ đỏ: $7,0,7,0,\ldots$ hay $4,2,1,0,0,0,\ldots$?
3. Nếu nắp hộp chỉ cho lấy ra hữu hạn tấm thẻ thì sao? Khi ấy dãy $1,\frac12,\frac14,\ldots$ đi đâu?

::: {.answers}
**Lời giải.** 1. Hội tụ hay không là do các lân cận, đâu chỉ do các con số. Trên bàn, lân cận nào của $0$ cũng chứa một vòng, và dãy vào được trong vòng. Trong hộp có một lân cận mà đúng những số ấy đã bị lấy đi. 2. Chỉ dãy thứ hai. Từ tấm thẻ thứ tư trở đi, dãy ở hẳn tại $0$. Dãy thứ nhất cứ quay lại thẻ $7$, mà thẻ $7$ thì lấy ra được. 3. Khi ấy dãy hội tụ đến thẻ đỏ, vì chỉ lấy ra được hữu hạn tấm của nó, mọi tấm khác còn lại trong hộp. Nhưng cũng vì lẽ ấy dãy hội tụ đến mọi tấm thẻ khác nữa, nên trong chiếc hộp đó, biết giới hạn cũng chẳng biết thêm được bao nhiêu.
:::

## Ghi chú lịch sử

**Những con số sau mọi con số.** Người làm ra con đường dài là Georg Cantor, và cũng chính ông chứng minh rằng các số thực không vừa một danh sách. Vào những năm 1880, ông công bố một bài viết mà người ta thường gọi bằng một chữ trong cái tên rất dài của nó, *Grundlagen*. Trong bài ấy, các con số đi tiếp sau $1,2,3$ và mọi số về sau, thành một hệ thống riêng. Cantor biết nhiều người sẽ không thích. Ông viết ngay trong bài rằng mình đang đứng về phía đối lập với những quan niệm phổ biến về cái vô hạn trong toán học. Ngày nay $\omega_1$ là tập hợp mọi số hữu hạn và đếm được thuộc loại này, và bản thân nó không đếm được. Vì thế ông Moore không có danh sách nào dẫn tới cánh cổng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Ferdinand Ludwig Philipp Cantor", MacTutor History of Mathematics Archive; J. Bagaria, "Set Theory", Stanford Encyclopedia of Philosophy.*
