---
title: Đồng xu không buộc phải dừng
form: 2
quote: "Xin đừng giục đồng xu. Nó thong thả lắm, còn quý khách thì sắp trễ tàu."
by: "Tấm thẻ trong túi người khuân hành lý khách sạn"
---

Người khuân hành lý của khách sạn chưa bao giờ từ chối xách va li. Ông chỉ hỏi ý kiến đồng xu trước đã. Ra mặt ngửa thì ông xách, ra mặt sấp thì ông tung lại, và đã có những vị khách vội quá, lẳng lặng tự xách lấy hành lý mà đi, mắt không nhìn ai.

Lúc này ông đang đứng bên quầy của trạm hải quan, trước mặt là tờ khai. *Có thể xảy ra những gì?* Mỗi dòng ông ghi một số, tức là lần tung đầu tiên ra mặt ngửa: $1$, $2$, $3$, $4$. Ông đã viết đến $41$. Ông hải quan nhìn tờ giấy, nhìn đồng hồ, rồi nhìn cái tủ đựng chỗ giấy còn lại.

"Bác cứ tung đi ạ," cô bé Alice bảo người khuân hành lý. "Vừa tung vừa nghĩ cũng được."

Ông tung. Mặt sấp.

## Một nửa, rồi một nửa của phần còn lại

Tờ khai cần có các phần nặng, mà phần nặng thì phải có lý do. Alice ghi lý do trước: *đồng xu cân đối, và không lần tung nào nhớ lần trước.* Như vậy mọi dãy gồm ba lần tung đều nặng như nhau. Có tám dãy như thế, viết N cho mặt ngửa và S cho mặt sấp, nên chỉ việc đếm.

| Mặt ngửa đầu tiên | Các dãy ba lần tung | Số dãy | Phần nặng |
|---|---|---:|---:|
| ở lần 1 | NNN, NNS, NSN, NSS | 4 | 1/2 |
| ở lần 2 | SNN, SNS | 2 | 1/4 |
| ở lần 3 | SSN | 1 | 1/8 |
| chưa thấy | SSS | 1 | 1/8 |

Cứ tung thêm một lần thì phần *chưa thấy* bị chia đôi, một nửa tách ra thành dòng mới của tờ khai. Vậy dòng $n$ nặng $\tfrac1{2^n}$. Ai muốn biết dòng $41$ nặng bao nhiêu thì lấy dòng $40$ chia đôi thêm lần nữa, khỏi cần mở tủ lấy giấy.

Cậu Oliver vẫn chưa yên tâm. Có vô hạn dòng, dòng nào cũng nặng hơn $0$. Gộp lại chẳng phải sẽ nặng vô hạn sao?

Alice cắt một dải giấy dài đúng $1$. Cô chia cho dòng $1$ một nửa. Phần còn lại, cô chia một nửa cho dòng $2$. Phần còn lại nữa, cô lại chia một nửa cho dòng $3$.

![Hình 1. Mỗi dòng lấy một nửa phần còn lại. Dải giấy đầy dần mà không bao giờ tràn.](figs/01-vi.svg)

Sau $n$ dòng, dải giấy còn thừa $\tfrac1{2^n}$. Không dòng nào lấy quá phần còn lại, nên tất cả các dòng cộng lại không bao giờ vượt quá $1$. Mà phần còn lại thì nhỏ dần: bạn chọn mẩu giấy nhỏ đến đâu, rồi cũng có lúc phần còn lại nhỏ hơn. Nói một tổng vô hạn bằng $1$ là nói như thế: cứ cộng thêm từng dòng một, muốn gần $1$ bao nhiêu cũng được, và đã gần thì không xa ra nữa.

Ông hải quan rê ngón tay đọc tờ khai. "Nhỡ đồng xu ra mặt sấp suốt buổi tối, suốt đêm, rồi không bao giờ ra mặt khác thì sao? Danh sách này chẳng có dòng nào giơ tay cả."

Ông nói đúng. Danh sách cần thêm một dòng nữa: *không bao giờ*. Dòng ấy nặng bao nhiêu? Dải giấy trả lời được. Muốn *không bao giờ* xảy ra thì trước hết đồng xu phải ra $n$ mặt sấp liền, nên dòng ấy không thể nặng hơn phần còn thừa sau $n$ dòng. Điều đó đúng với mọi $n$, và chỉ có số $0$ mới nhỏ đến thế. Vậy dòng cuối của tờ khai ghi: *không bao giờ, nặng* $0$.

Trong lúc ấy, đồng xu đã ra mặt sấp lần thứ hai.

## Ván cá của ông hải quan

Ông hải quan thích đánh cá, chuyện này ta biết rồi, và vẫn còn một chồng đĩa lót tách chưa rửa. Mặt ngửa đầu tiên rơi vào lần chẵn, tức là lần thứ hai, thứ tư, thứ sáu và tiếp nữa, thì ông rửa. Rơi vào lần lẻ thì Oliver rửa. Có bao nhiêu số lẻ thì có bấy nhiêu số chẵn, ông bảo. Thế là công bằng.

![Hình 2. Các dòng lẻ màu xanh, các dòng chẵn màu cam.](figs/02-vi.svg)

Alice nhìn dải giấy rồi tô màu. Cạnh mỗi mảnh xanh là một mảnh cam dài bằng một nửa. Trông thì phần cam dài bằng nửa phần xanh, mà cả xanh lẫn cam thì vừa đầy dải giấy. Nếu thế, lần chẵn được $\tfrac13$, lần lẻ được $\tfrac23$. Lúc này đó mới là phỏng đoán theo hình vẽ, vì cô đã gộp vô hạn mảnh lại mà chưa hỏi xem có được phép không. Dù vậy Oliver vẫn treo khăn trở lại lên móc.

Sau đó cô cộng từng mảnh cam một.

| Các lần chẵn, tính đến lần | Tổng các phần nặng | Còn kém 1/3 |
|---|---:|---:|
| 2 | 1/4 | 1/12 |
| 4 | 5/16 | 1/48 |
| 6 | 21/64 | 1/192 |
| 8 | 85/256 | 1/768 |

Các tổng muốn gần $\tfrac13$ bao nhiêu cũng được. Nhưng đến đây Alice dừng lại, cây bút chì còn giơ lên. Lúc nãy cô đã học rằng xác suất của những biến cố xung khắc thì cộng được với nhau. Cô học điều đó cho *hai* biến cố. Với ba biến cố cũng được, vì ta gộp hai biến cố đầu lại rồi cộng thêm biến cố thứ ba. Với bốn, với một nghìn, với bất kỳ con số nào mà ta đi tới được, cách làm vẫn vậy.

Biến cố "một lần chẵn" thì ghép từ vô hạn mảnh. Cộng dần từng đôi thì không bao giờ xong, và quy tắc cho hai biến cố không cho ai biết điều gì xảy ra khi chẳng có mảnh cuối cùng. Vậy chỉ với quy tắc cũ thì phỏng đoán của Alice vẫn là phỏng đoán.

Phải viết ra một quy tắc mới: nếu các biến cố xung khắc từng đôi và xếp được thành một danh sách vô hạn, thì xác suất để một trong số chúng xảy ra bằng tổng vô hạn của các xác suất. Alice viết câu ấy vào mặt sau tờ khai. Cô đánh thêm một dấu hỏi bên cạnh, vì cần đến một quy tắc là một chuyện, được phép dùng nó lại là chuyện khác.

## Cuốn sổ ghi mọi đêm

Đúng lúc ấy cửa mở, một người cao lớn mặt buồn rười rượi bước vào, tay ôm cuốn sổ rất dày. Đó là ông Bodmur, chủ khách sạn. Khách sạn của ông có vô hạn phòng, đánh số $1$, $2$, $3$ và cứ thế mãi. Ông đến xem khách của mình lạc đi đâu. Nghe kể về đồng xu, ông mừng lắm, theo như người ta có thể đoán được qua nét mặt ông.

Số là đã nhiều năm nay ông Bodmur cứ nghĩ về người khuân hành lý của mình. Giả sử ông ấy không dừng lại ở mặt ngửa đầu tiên. Giả sử ông ấy cứ tung mãi, suốt một đêm không bao giờ hết. Khi ấy cả đêm là một kết quả: một dãy vô hạn mặt ngửa và mặt sấp. Ông Bodmur muốn ghi mọi đêm có thể có vào một cuốn sổ, mỗi đêm một dòng, và cuốn sổ của ông có vô hạn dòng.

Alice xin xem sáu dòng đầu.

![Hình 3. Sáu đêm đầu tiên trong cuốn sổ. Alice đọc các ô trên đường chéo và lật ngược từng ô. Đêm ở bên dưới không nằm trên dòng nào.](figs/03-vi.svg)

Cô không xem hết cả đêm nào. Ở dòng $1$ cô chỉ đọc lần tung $1$, ở dòng $2$ chỉ đọc lần tung $2$, và cứ thế đi xuống theo đường chéo. Trên đó ghi S, S, N, S, S, N. Rồi cô lật ngược từng chữ và viết N, N, S, N, N, S, và tiếp tục như vậy cho cả cuốn sổ.

Đêm này có trong sổ không? Không ở dòng $1$, vì khác dòng $1$ ở lần tung $1$. Không ở dòng $2$, vì khác dòng $2$ ở lần tung $2$. Cũng không thể ở dòng $578$, vì ở đó lần tung $578$ bị lệch. Một đêm có thể xảy ra hẳn hoi, mà cuốn sổ không có.

Ông Bodmur chậm rãi gật đầu và ghi đêm còn thiếu lên đầu trang nhất. Mọi đêm khác lùi xuống một dòng. Rồi ông nhìn Alice, còn Alice nhìn vào đường chéo của cuốn sổ mới.

Chuyện này không phải do ông Bodmur xếp vụng hay ghi ẩu. Ai lập danh sách vô hạn kiểu gì đi nữa thì vẫn có một đêm nằm ngoài danh sách. Vậy là có ít nhất hai kiểu vô hạn. Các dòng của người khuân hành lý đếm lần lượt được, thứ nhất, thứ nhì, thứ ba, dòng nào rồi cũng tới lượt. Các đêm thì không.

## Một đêm nặng bao nhiêu

Không danh sách nào chứa hết các đêm thì cũng không thể ghi phần nặng bên cạnh từng đêm. Nhưng vẫn có thể hỏi một đêm nặng bao nhiêu, chẳng hạn đêm mà Alice vừa tìm ra.

Mười lần tung có $2^{10}=1024$ dãy, nặng như nhau. Đêm của Alice bắt đầu bằng một trong các dãy ấy, nên nặng nhiều nhất là $\tfrac1{1024}$. Xét hai mươi lần tung, đêm ấy nặng nhiều nhất là một phần triệu. Cứ xét tiếp như với dòng *không bao giờ*, ta thấy xác suất của đêm ấy là $0$. Đêm nào khác cũng vậy.

![Hình 4. Những đêm mở đầu giống đêm của Alice. Thêm một lần tung thì chỉ còn lại một nửa, và đêm của cô nằm trong mọi thanh màu xanh. Trong mỗi thanh, nửa trái dành cho mặt ngửa, nửa phải dành cho mặt sấp.](figs/04-vi.svg)

Oliver phản đối. Thế nào chẳng phải có một đêm nào đó đến! Vậy là một việc có xác suất $0$ đã xảy ra rồi.

Đúng thế, và chẳng có gì sai cả. **Xác suất $0$ và không thể xảy ra là hai chuyện khác nhau.** Biến cố không thể chẳng chứa kết quả nào, nên không đến được, và xác suất của nó là $0$. Nhưng một biến cố có xác suất $0$ vẫn có thể chứa kết quả hẳn hoi. Mỗi đêm là một biến cố như thế. Dòng *không bao giờ* cũng vậy: đồng xu có thể ra mặt sấp mãi, dãy ấy cũng có thể có như mọi dãy khác, và nó cũng nặng $0$. Xác suất $0$ chỉ nói chừng này: biến cố ấy nhẹ hơn mọi mẩu giấy ta cắt được từ dải giấy.

::: {.verse}
**Đêm đến ngồi nhờ**

| Đêm nào đặt xuống bàn cân,
| Kim không nhúc nhích một phân bao giờ.
| Vậy mà giữa lúc sương mờ,
| Một đêm gõ cửa, ngồi nhờ ghế bên.
| Cái cân ngơ ngác hỏi liền:
| "Nhẹ như bác cũng có quyền đến sao?"
| Đêm cười: "Có kém đêm nào?
| Đêm nào cũng nhẹ, tôi vào cũng nên."
:::

Đêm nào cũng nhẹ như vậy thì phần nặng nằm ở đâu? Nằm ở những tập hợp lớn. Biến cố "lần đầu ra mặt ngửa" chứa hẳn một nửa số đêm và nặng $\tfrac12$, tuy từng đêm trong đó chẳng nặng gì.

Ông hải quan lấy cái khay trà ra cho xem một chuyện tương tự. Khay hình vuông, mỗi cạnh dài một gang tay, chính giữa đặt chiếc đĩa tròn có bán kính $0{,}3$ gang. Một vụn bánh rơi xuống khay, không thiên vị chỗ nào. Xác suất để vụn bánh rơi trúng đĩa là bao nhiêu? Ta so diện tích: khay có diện tích $1$, đĩa có diện tích $\pi\cdot0{,}3^2\approx0{,}283$, và đó chính là xác suất.

![Hình 5. Máy tính thả 400 vụn bánh. Các số ngẫu nhiên của máy bắt đầu từ số khởi động 7, nên ai chạy lại cũng ra đúng như thế. Có 105 vụn trên đĩa. Tính theo diện tích thì phải được chừng 113 vụn.](figs/05-vi.svg)

Còn đúng cái điểm nằm dưới vụn bánh thì sao? Vẽ quanh điểm ấy một ô vuông nhỏ, rồi một ô nhỏ hơn nữa. Xác suất của điểm ấy không vượt quá diện tích của ô nào trong số đó, vậy phải bằng $0$.

## Con đường đã đi

![Hình 6. Xác suất rời từng dòng để chuyển sang các tập hợp.](figs/06-vi.svg)

Lần tung thứ năm, người khuân hành lý được mặt ngửa. Ông cất đồng xu, xách cả ba chiếc va li một lượt và đi vào màn sương.

Thế là ông hải quan đính thêm một trang cuối vào tờ khai. Trên trang ấy, xác suất được giao cho các tập hợp kết quả, không ai phải ghi từng kết quả nặng bao nhiêu. Nhưng vậy thì lấy gì bảo đảm các con số ăn khớp với nhau? Ông Bodmur có biết vài điều luật. Chúng treo trên tường khách sạn của ông, ông bảo, mà ông mãi chưa có dịp gỡ xuống. Phải cần bao nhiêu điều luật thì mới đủ cho mọi chuyện?

## Bí mật toán học

> **Mặt ngửa đầu tiên.** Tung một đồng xu cân đối, các lần tung không phụ thuộc vào nhau, và gọi $n$ là số thứ tự của lần đầu tiên ra mặt ngửa. Khi đó
>
> $$\mathbb P(\{n\})=\frac1{2^n},\qquad \sum_{n=1}^{\infty}\frac1{2^n}=1,\qquad \mathbb P(\text{không bao giờ})=0 .$$
>
> Mặt ngửa đầu tiên rơi vào một lần chẵn với xác suất $\dfrac14+\dfrac1{16}+\dfrac1{64}+\cdots=\dfrac13$.
>
> **Điều cần có.** Với một danh sách vô hạn $A_1,A_2,\dots$ gồm các biến cố xung khắc từng đôi, ta muốn
>
> $$\mathbb P(A_1\cup A_2\cup\cdots)=\mathbb P(A_1)+\mathbb P(A_2)+\cdots .$$
>
> Quy tắc cho hai biến cố không cho ta điều này.
>
> **Các dãy vô hạn.** Tập hợp mọi dãy vô hạn mặt ngửa và mặt sấp không thể viết thành một danh sách. Trong mô hình đồng xu cân đối, mỗi dãy riêng lẻ có xác suất $0$, vì $0\le p\le\dfrac1{2^n}$ với mọi $n$ thì chỉ còn $p=0$.
>
> **Hình vuông có diện tích $1$.** Nếu không thiên vị chỗ nào thì $\mathbb P(A)$ là diện tích của $A$, và mỗi điểm riêng lẻ có xác suất $0$.

Cách đọc các ký hiệu: $\{n\}$ là tập hợp chỉ có một phần tử là $n$. Dấu $\infty$, đọc là "vô cực", đặt trên $\sum$ cho biết không có dòng cuối cùng. Đó không phải một con số mà ta đi tới được. Ba dấu chấm ở cuối một tổng cũng nói điều đó. Một tập hợp mà các phần tử xếp được thành danh sách, kể cả danh sách vô hạn, gọi là **đếm được**. Các dòng của người khuân hành lý là đếm được, các đêm thì không.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Danh sách vô hạn có tổng 1 | Dải giấy đầy dần mà không tràn | Chia phần nặng khi không có dòng cuối |
| Quy tắc cho danh sách vô hạn | Những mảnh cam không ai cộng xong từng đôi | Hỏi "một lần chẵn" và có câu trả lời |
| Không đếm được | Đường chéo của cuốn sổ bị lật ngược | Biết khi nào đừng lập danh sách |
| Xác suất 0 | Đêm đến ngồi nhờ ghế bên | Đừng lẫn với điều không thể |
| Phần nặng của tập hợp | Vụn bánh rơi trên đĩa | Có xác suất cả khi từng điểm chẳng nặng gì |

## Thử nghĩ xem

1. Mặt ngửa đầu tiên rơi vào lần $3$, $6$, $9$ hoặc một bội khác của $3$. Xác suất là bao nhiêu? Hãy tô màu một dải giấy.
2. Ông Bodmur lập cuốn sổ thứ hai. Ông chỉ muốn ghi những đêm mà từ một lần tung nào đó trở đi toàn là mặt sấp. Cuốn sổ này có thể đầy đủ không?
3. Vụn bánh rơi vào nửa bên trái của khay, tính cả đường chính giữa hoặc không tính. Xác suất có khác đi không?

::: {.answers}
**Lời giải.** 1. Trong mỗi nhóm ba dòng liền nhau, các mảnh tỉ lệ với $4$, $2$, $1$, và dòng thứ ba lấy $1$ trong $7$ phần. Vậy xác suất là $\tfrac17$. 2. Có. Trước hết ghi những đêm toàn mặt sấp kể từ lần tung thứ nhất, rồi những đêm toàn mặt sấp kể từ lần thứ hai, từ lần thứ ba, và tiếp tục. Với mỗi $n$ chỉ có hữu hạn đêm như thế, vì chỉ $n-1$ lần tung đầu là được tự do, nên đêm nào cũng có dòng của mình. 3. Không. Quanh đường chính giữa có một dải hẹp tùy ý, và diện tích của dải nhỏ tùy ý. Vậy đường ấy có xác suất $0$, và nửa khay có xác suất $\tfrac12$ trong cả hai trường hợp.
:::

## Ghi chú lịch sử

**2048 ván.** Năm 1777, Georges-Louis Leclerc, bá tước Buffon, thuật lại $2048$ ván tung đồng xu cho đến mặt ngửa đầu tiên. Chỉ có $6$ ván phải tung đến chín lần, và không ván nào dài hơn. Theo các phần nặng của người khuân hành lý thì dòng $9$ có xác suất $\tfrac1{512}$, tức là khoảng $4$ ván trong $2048$ ván. Nhà sử học Oscar Sheynin gọi đây là nghiên cứu thống kê đầu tiên về một trò may rủi.

*Nguồn: Oscar Sheynin, "Theory of Probability. An Elementary Treatise against a Historical Background", arXiv 1802.03485, viết về "Essai d'arithmétique morale" của Buffon, 1777, mục 18.*

**Tháng 12 năm 1873.** Georg Cantor đã đếm lần lượt được các phân số, và ông muốn biết có đếm như thế được mọi số trên trục số hay không. Ông bàn chuyện này qua thư với Richard Dedekind. Đến tháng 12 năm 1873 ông có một chứng minh rằng không thể, và chứng minh được in năm 1874. Vậy là có những tập hợp vô hạn lớn nhỏ khác nhau, như các dòng của người khuân hành lý và các đêm của ông Bodmur.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Ferdinand Ludwig Philipp Cantor", MacTutor History of Mathematics, Đại học St Andrews.*
