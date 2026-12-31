---
title: Mỗi đêm thêm một chút
form: 2
quote: "Mặt này hướng lên trên. Không hôm nay thì hôm khác."
by: "Nhãn dán trên cái rương của ông thẩm phán về hưu"
---

Cái rương của ông thẩm phán về hưu đã đuổi theo chủ suốt mười một năm, và một buổi tối, ngay trước tiếng cồng, nó đến nơi. Khắp mặt rương dán đầy nhãn của các bến cảng. Bên trong là bốn mươi quyển luật. Người khuân hành lý đi vòng quanh cái rương hai lượt. Ông luồn một tay xuống dưới thử, rồi rút tay ra.

Với va li thì ông tung đồng xu cho đến khi ra mặt ngửa. Còn cái rương cỡ này, ông giải thích, phải để qua đêm mà nghĩ. Vậy mỗi tối ông chỉ tung một lần, lúc tiếng cồng vang lên. Ra mặt ngửa thì ông vác rương lên phòng số $3$. Ra mặt sấp thì ai về giường nấy.

Ông thẩm phán muốn có giấy trắng mực đen. Ông đặt lên quầy một tờ giấy: *Sẽ có một đêm cái rương được đưa lên.* Nhưng ở thị trấn này chẳng ai ký dưới một câu như thế mà không ghi con số bên cạnh, và người khuân hành lý ngồi cắn bút. Ông phải ghi số mấy?

## Đêm này qua đêm khác

Cô bé Alice bắt đầu từ những gì đã biết. Đồng xu cân đối, và lần tung sau không nhớ lần tung trước. Ba đêm thì có tám dãy ngửa sấp nặng bằng nhau, và chỉ một dãy SSS để cái rương nằm lại ở sảnh. Vậy sau ba đêm, rương đã ở trên phòng với xác suất $\tfrac78$. Bao nhiêu đêm cũng tính được như thế, vì lúc nào cũng chỉ có một dãy không có mặt ngửa.

| Số đêm | Rương còn ở sảnh | Rương đã lên phòng | Đêm ấy góp thêm |
|---:|---:|---:|---:|
| 1 | 1/2 | 1/2 | 1/2 |
| 2 | 1/4 | 3/4 | 1/4 |
| 3 | 1/8 | 7/8 | 1/8 |
| 4 | 1/16 | 15/16 | 1/16 |
| 10 | 1/1024 | 1023/1024 | 1/1024 |

Xác suất mỗi đêm một lớn, nhưng không đêm nào bằng $1$.

"Thế thì tôi không đòi được số $1$ rồi," ông thẩm phán nói, vì ông biết đọc bảng. "Cứ chọn một đêm bất kỳ xem. Đêm ấy vẫn còn điều phải ngờ."

![Hình 1. Xác suất cái rương đã lên phòng. Mỗi đêm góp thêm một mảnh, và không đêm nào chạm tới vạch trên.](figs/01-vi.svg)

Nói về từng đêm thì ông đúng. Nhưng tờ giấy của ông đâu có ghi ngày. *Đến đêm thứ mười thì rương đã lên* là một biến cố, còn *rốt cuộc rương cũng lên* là một biến cố khác, lớn hơn mọi biến cố có ghi ngày. Nếu đến đêm thứ ba rương đã lên, thì đến đêm thứ tư, thứ năm, thứ mười rương cũng đã lên. Các biến cố ấy lớn dần, biến cố trước nằm trong biến cố sau. Gộp tất cả lại thì được *rốt cuộc rương cũng lên*.

Vậy biến cố lớn có xác suất bao nhiêu? Nó chứa mọi biến cố kia, nên ít nhất là $\tfrac12$, ít nhất là $\tfrac78$, ít nhất là $\tfrac{1023}{1024}$. Có số nào nhỏ hơn $1$ mà vẫn lớn hơn mọi số ấy không? Không có, vì phần còn ngờ cứ qua một đêm lại giảm một nửa, nên khoảng cách tới $1$ rồi sẽ nhỏ hơn mọi khoảng cách cho trước. Mà xác suất thì không vượt quá $1$. Người khuân hành lý cứ việc ghi số $1$.

## Có gì đến vào phút chót không?

Ông thẩm phán vẫn chưa chịu cầm bút. Lần này, ông bảo, là nhờ có mức trần. Các con số chạy tới $1$, mà không xác suất nào vượt quá $1$, nên biến cố lớn không còn cách nào khác. Nhưng nếu các con số chạy tới một số nhỏ hơn $1$ thì bên trên vẫn còn chỗ trống, và lý lẽ ấy không nói được gì.

Ông có ngay một trường hợp như thế. Đêm chẵn ông đánh bài và không thích ai làm phiền. Xác suất để rốt cuộc rương cũng lên, mà lại lên vào đêm lẻ, là bao nhiêu? Alice chỉ cộng mảnh của các đêm lẻ. Sau một đêm cô được $\tfrac12$, sau ba đêm $\tfrac58$, sau năm đêm $\tfrac{21}{32}$, và cứ thế chạy tới $\tfrac23$. Xác suất có đúng là $\tfrac23$ không? Hay là sau tất cả các đêm, vào phút chót, còn được cộng thêm chút gì nữa?

Ông thẩm phán đã gặp một chuyện như thế, với chính chiếc dép của mình. Ta còn nhớ lời tuyên án của ông: tập hợp nào chỉ có hữu hạn phòng thì xác suất $0$. Bây giờ thử lục khách sạn, hết phòng này đến phòng khác. *Dép ở một trong mười phòng đầu* có xác suất $0$, *ở một trong nghìn phòng đầu* có xác suất $0$. Các biến cố này cũng lớn dần. Gộp tất cả lại là cả khách sạn, nơi chắc chắn có chiếc dép, với xác suất $1$.

![Hình 2. Lời tuyên án về n phòng đầu tiên và về tất cả các phòng. Các số cứ là 0, rồi số cuối cùng là 1.](figs/02-vi.svg)

Đó là một bước nhảy. Các con số đứng yên ở $0$, nên chúng chỉ chạy tới $0$, vậy mà biến cố lớn lại có số $1$. Vậy các biến cố lớn dần thì xác suất chạy tới xác suất của tất cả gộp lại: điều đó không hề đương nhiên. Phải có gì đó cấm bước nhảy ấy.

## Từng vành một

Điều cấm ấy treo trên tường, ở câu thứ ba. Alice vẽ các biến cố lớn dần như những cái sân, sân sau bao quanh sân trước. Rồi cô thôi không nhìn các sân nữa mà nhìn phần mới của mỗi sân.

![Hình 3. Các biến cố lớn dần. Sân 1 và các vành bao quanh không đè lên nhau, và gộp lại thì được tất cả.](figs/03-vi.svg)

Sân $1$ là *đêm thứ $1$ rương đã lên*. Vành $2$ là phần mà sân $2$ có thêm, *đến đêm thứ $2$ mới lên*. Vành $3$ là *đến đêm thứ $3$ mới lên*, và cứ thế. Không kết quả nào nằm trong hai vành, vì rương chỉ được vác lên một lần. Sân $1$ cùng tất cả các vành là *rốt cuộc rương cũng lên*. Các mảnh ấy xung khắc từng đôi và xếp thành một danh sách vô hạn. Điều luật dài được viết ra cho những lúc như thế này:

$$\mathbb P(\text{rốt cuộc rương cũng lên})=\mathbb P(\text{sân }1)+\mathbb P(\text{vành }2)+\mathbb P(\text{vành }3)+\cdots$$

Mà tổng vô hạn là gì? Là cộng từng mảnh một và nhìn xem kết quả chạy tới đâu. Cộng mảnh đầu thì được xác suất của sân $1$, cộng hai mảnh thì được xác suất của sân $2$, cộng mười mảnh thì được của sân $10$. Tổng vô hạn đi qua đúng những con số trong bảng. Không gì có thể đến vào phút chót, vì mỗi phần nặng đều nằm trong một vành, và vành nào cũng có đêm của mình.

Về cái rương, ta chỉ dùng đúng một điều: biến cố trước nằm trong biến cố sau. Vậy lập luận này dùng được cho mọi dãy biến cố lớn dần. **Nếu các biến cố lớn dần thì xác suất của chúng chạy tới xác suất để ít nhất một trong số đó xảy ra.** Người ta nói xác suất có **tính liên tục**, vì nó không nhảy. Các đêm lẻ được đúng $\tfrac23$. Còn các lời tuyên án về chiếc dép có bước nhảy, vậy chúng phải phạm điều luật thứ ba.

## Theo chiều đi xuống

"Thế xác suất để cái rương nằm mãi dưới này," ông thẩm phán hỏi, "là bao nhiêu?"

*Sau $n$ đêm rương còn ở sảnh* là những biến cố nhỏ dần. Tất cả chúng có gì chung? Chỉ có những đêm nối nhau không dứt mà lần nào cũng ra mặt sấp. Ở đây dùng lại được lý lẽ vừa rồi. Biến cố đối của các biến cố nhỏ dần thì lớn dần, và hai xác suất đối nhau có tổng bằng $1$. Bên kia không nhảy thì bên này cũng không: **nếu các biến cố nhỏ dần thì xác suất của chúng chạy tới xác suất để tất cả cùng xảy ra.** Vậy cái rương nằm mãi ở sảnh với xác suất $0$.

Cậu Oliver ôm cốc xúc xắc chờ đúng câu này. Còn mặt 6 thì sao, nếu cứ gieo mãi không nghỉ?

| Số lần gieo một con xúc xắc | Chưa có mặt 6 nào |
|---:|---:|
| 1 | 0,83333 |
| 4 | 0,48225 |
| 10 | 0,16151 |
| 25 | 0,01048 |
| 50 | 0,00011 |

Mỗi hàng là $\tfrac56$ nhân với chính nó, gieo bao nhiêu lần thì có bấy nhiêu thừa số. Lúc đầu các số giảm chậm, nhưng chúng chạy tới $0$. *Không bao giờ có mặt 6* có xác suất $0$, và *có lúc ra mặt 6* có xác suất $1$. Không lần gieo nào đưa xác suất lên tới $1$. Số $1$ là xác suất của một biến cố nói về cả vô hạn lần gieo, và bảng trên không có hàng nào cho biến cố ấy.

![Hình 4. Chưa có mặt 6 nào. Các cột chạy tới 0, và đó là xác suất để không bao giờ có mặt 6.](figs/04-vi.svg)

Vậy có chắc chắn không? Chỗ này người ta dùng từ rất cẩn thận. Dãy không có mặt 6 nào là một dãy có thể có, giống như mỗi đêm trong cuốn sổ của ông Bodmur. Dãy ấy chỉ có xác suất $0$ mà thôi. Vì thế người ta không nói *chắc chắn* mà nói **hầu chắc chắn**, và chữ ấy có nghĩa là xác suất bằng $1$.

Ông Bodmur nghe nãy giờ, vẻ mặt băn khoăn. Ông cũng biết những tập hợp nhỏ dần, ông nói, mà của ông thì không chạy tới $0$. Ông đếm phòng: từ phòng $1$ trở đi có vô hạn phòng, từ phòng $2$ trở đi có vô hạn, từ phòng $1000$ trở đi vẫn vô hạn. Phòng nào có mặt trong tất cả các tập hợp ấy? Không phòng nào cả. Chỉ cần đếm từ phòng $1001$ là phòng $1000$ đã bị loại.

![Hình 5. Các phòng từ n trở đi. Hàng nào cũng dài vô hạn, và không phòng nào có mặt ở mọi hàng.](figs/05-vi.svg)

Vậy số phòng nhảy từ vô hạn xuống $0$. Phép đếm phòng giữ điều luật thứ nhất và quy tắc dài. Nhưng nó không giữ điều luật thứ hai: tất cả các phòng gộp lại không phải là $1$ mà là vô hạn. Khi đi xuống ta lại cần số $1$, mỗi lần lấy *$1$ trừ đi xác suất*. Với vô hạn phòng thì phép trừ ấy hỏng. Bỏ các phòng từ số $4$ trở đi thì còn ba phòng. Bỏ các phòng số chẵn thì còn vô hạn phòng. Cả hai lần đều là vô hạn trừ vô hạn. Vậy đi xuống thì lập luận chỉ đứng vững khi toàn thể hữu hạn. Còn đi lên thì phép đếm cũng theo được.

::: {.verse}
**Ông thẩm phán hỏi ngày**

| *Tối mai rương có lên không?*
| Nói rằng chắc chắn, thật lòng chưa đâu.
| Đêm sau hơn chút đêm đầu,
| Dẫu nhiều đêm nữa, còn lâu mới tròn.
| *Không ghi ngày nữa, được hơn?*
| Thì tôi ghi một, ký luôn tờ này.
| *Nhưng mà đúng tối nào đây?*
| Đồng xu mới biết, hỏi thầy cũng thua.
:::

## Con đường đã đi

![Hình 6. Từ những đêm có ghi ngày đến một đêm không ghi ngày.](figs/06-vi.svg)

Người khuân hành lý ghi số $1$ bên cạnh câu văn rồi ký tên. Tiếng cồng vang lên, ông tung đồng xu. Mặt sấp, và ai về giường nấy. Tối thứ hai lại mặt sấp. Tối thứ ba ra mặt ngửa, ông thở dài, xoa hai bàn tay vào nhau và hỏi xin chìa khóa phòng số $3$.

Ông Bodmur quay lại tấm bảng sau lưng. Trên đó treo vô số chìa khóa, mỗi chiếc đeo một quả cân nhỏ bằng chì. Cả tấm bảng chịu đúng một cân, không hơn không kém. Phải tay Oliver thì cậu làm mọi quả cân nặng bằng nhau cho công bằng. Có làm được không?

## Bí mật toán học

> Cho các biến cố $A_1,A_2,A_3,\dots$
>
> **Từ dưới lên.** Nếu $A_1\subseteq A_2\subseteq A_3\subseteq\cdots$ và $A=A_1\cup A_2\cup\cdots$ thì
>
> $$\lim_{n\to\infty}\mathbb P(A_n)=\mathbb P(A).$$
>
> **Từ trên xuống.** Nếu $A_1\supseteq A_2\supseteq A_3\supseteq\cdots$ và $A=A_1\cap A_2\cap\cdots$ thì cũng có
>
> $$\lim_{n\to\infty}\mathbb P(A_n)=\mathbb P(A).$$
>
> *Vì sao:* gọi $B_1=A_1$ là sân $1$ và $B_k=A_k\setminus A_{k-1}$ là vành $k$. Chúng xung khắc từng đôi. Gộp $n$ mảnh đầu thì được $A_n$, gộp tất cả thì được $A$. Vậy
>
> $$\mathbb P(A)=\mathbb P(B_1)+\mathbb P(B_2)+\cdots=\lim_{n\to\infty}\mathbb P(A_n).$$
>
> Với các biến cố nhỏ dần, ta áp dụng điều này cho các biến cố đối rồi lấy $1$ trừ đi.
>
> **Vẫn điều luật ấy, viết cách khác.** Giả sử đã có $\mathbb P(\Omega)=1$, không xác suất nào dưới $0$, và quy tắc cộng cho hai biến cố xung khắc. Khi đó điều luật thứ ba đúng khi và chỉ khi xác suất của các biến cố lớn dần không bao giờ có bước nhảy. Để thấy chiều ngược lại, ta lấy các biến cố xung khắc từng đôi $B_1,B_2,\dots$ và xét các hợp $B_1$, $B_1\cup B_2$, $B_1\cup B_2\cup B_3$, cứ thế mãi. Chúng lớn dần, và xác suất của chúng là các tổng $\mathbb P(B_1)$, $\mathbb P(B_1)+\mathbb P(B_2)$, cứ thế mãi. Nếu không có bước nhảy thì các tổng này chạy tới xác suất của cả hợp, và đó là điều luật thứ ba.

Cách đọc các ký hiệu: $\lim$ với $n\to\infty$ viết bên dưới là số mà các giá trị chạy tới khi $n$ lớn dần, gọi là giới hạn. $A_1\cup A_2\cup\cdots$ nghĩa là *ít nhất một biến cố xảy ra*, $A_1\cap A_2\cap\cdots$ nghĩa là *tất cả cùng xảy ra*. Biến cố có xác suất $1$ thì xảy ra **hầu chắc chắn**.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Biến cố lớn dần | Đến đêm 1, 2, 3 rương đã lên | Tới được *có một lúc nào đó* qua những đêm có ghi ngày |
| Các vành | Sân 1 và các vành bao quanh | Thấy vì sao không có gì đến vào phút chót |
| Bước nhảy | Chiếc dép, phòng nào cũng 0 rồi bỗng thành 1 | Nhận ra điều luật thứ ba bị phạm |
| Biến cố nhỏ dần | Chưa có mặt 6 nào | Tới được *không bao giờ* qua các dãy hữu hạn |
| Toàn thể phải hữu hạn | Các phòng từ n trở đi | Biết khi nào đường đi xuống bị hỏng |

## Thử nghĩ xem

1. Một vụn bánh rơi xuống cái khay vuông có diện tích $1$. Với mỗi $n$, hãy xét dải bên trái rộng $\tfrac12+\tfrac1{2n}$, kể cả mép. Các dải này lớn dần hay nhỏ dần? Phần chung của tất cả là gì, và có xác suất bao nhiêu?
2. Xác suất để đồng xu cứ lần lượt ngửa rồi sấp mãi mãi, bắt đầu bằng mặt ngửa, là bao nhiêu?
3. Đêm lẻ ông Bodmur hỏi vụn bánh có ở nửa trái của khay không, kể cả đường ở giữa, đêm chẵn ông hỏi vụn bánh có ở nửa phải không. Lần nào xác suất cũng là $\tfrac12$, nên các số chạy tới $\tfrac12$. Xác suất để ít nhất một trong hai điều ấy đúng là bao nhiêu? Vì sao như vậy không trái với câu chuyện?

::: {.answers}
**Lời giải.** 1. Các dải nhỏ dần, vì $\tfrac1{2n}$ nhỏ dần. Phần chung là nửa trái cùng với đường ở giữa: điểm nào nằm bên phải đường ấy cũng bị loại, ngay khi $\tfrac1{2n}$ nhỏ hơn khoảng cách từ điểm đó đến đường. Các xác suất $\tfrac12+\tfrac1{2n}$ chạy tới $\tfrac12$, và đó là xác suất của nửa trái. 2. Đúng $n$ lần tung đầu thì có xác suất $\tfrac1{2^n}$. Các biến cố này nhỏ dần, nên đáp số là $0$. 3. Lúc nào cũng có ít nhất một điều đúng, nên xác suất là $1$. Các biến cố ở đây không lớn dần cũng không nhỏ dần, nên câu chuyện chẳng hứa gì về chúng.
:::

## Ghi chú lịch sử

**Năm trang giấy.** Người ta hay nói rằng lũ khỉ cứ gõ máy chữ mãi thì có lúc sẽ gõ ra trọn bộ tác phẩm của Shakespeare. Trong mô hình thì đúng: nếu mỗi phím có một xác suất cố định lớn hơn $0$ và lần gõ sau không nhớ lần gõ trước, điều ấy hầu chắc chắn xảy ra. Năm 2003, một chiếc máy tính được đặt suốt một tháng trong chuồng của sáu con khỉ macaque ở vườn thú Paignton ở Anh. Elmo, Gum, Heather, Holly, Mistletoe và Rowan làm ra năm trang, phần lớn là chữ s. Về cuối có thêm A, J, L và M. Chúng còn dùng chiếc máy làm nhà vệ sinh. Hai điều kiện của mô hình đều không được giữ, và không từ nào hiện ra.

*Nguồn: "No words to describe monkeys' play", BBC News, 9 tháng 5 năm 2003.*

**Tiên đề thứ sáu.** Trong cuốn sách năm 1933, Andrei Kolmogorov không ghi tổng vô hạn vào danh sách tiên đề. Năm tiên đề đầu của ông chỉ nói đến hữu hạn biến cố. Tiên đề thứ sáu nói: nếu các biến cố nhỏ dần và không có gì chung, thì xác suất của chúng chạy tới $0$. Khi đã có năm tiên đề kia, câu này tương đương với quy tắc cho danh sách vô hạn. Ông cũng nhận xét rằng những trường hợp vô hạn chỉ xuất hiện như mô hình lý tưởng của các hiện tượng thật. Vậy bức tường trong khách sạn của ông Bodmur và cuốn sách của Kolmogorov có cùng một điều luật thứ ba, viết theo hai cách.

*Nguồn: Glenn Shafer và Vladimir Vovk, "The Sources of Kolmogorov's Grundbegriffe", Statistical Science 21 (2006), 70-98, arXiv math/0606533.*
