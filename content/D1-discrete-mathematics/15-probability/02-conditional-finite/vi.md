---
title: Phong vũ biểu đã tụt
form: 2
quote: "Mười buổi sáng mưa thì tôi báo trước chín. Tôi còn báo trước nhiều buổi khác nữa."
by: "Phong vũ biểu, chỗ thân tình"
---

Phong vũ biểu của trạm thời tiết chưa bao giờ sai. Cả thành phố đều biết vậy, vì bên dưới có gắn tấm biển đồng: *Cứ 10 buổi sáng mưa thì dụng cụ này tụt trước 9 buổi.* Tối thứ Hai kim đã tụt, nên theo lệ, bác giữ trạm phải kéo quả cầu đen lên cột cho cả thành phố nhìn thấy.

Thứ Ba, trời nắng chang chang. Dưới cái nắng ấy, cả thành phố xách ô đi làm. Ở chợ, hai chiếc ô mắc vào nhau, và hai người chủ cùng lỡ chuyến tàu điện duy nhất. Đến mười giờ, trên tấm thảm chùi chân của trạm đã có mười một lá thư. Thư nào cũng đề gửi tấm biển đồng, và một lá còn kèm chiếc ô khô làm bằng chứng.

"Tấm biển có lỗi gì đâu," Oliver nói. "Nó ghi chín phần mười. Tức là xác suất mưa bằng chín phần mười, chẳng qua thành phố xui thôi."

Alice đọc lại tấm biển, thong thả từng chữ. "Chín phần mười của những buổi sáng mưa," cô bé nói. "Nhưng tối qua có ai biết hôm nay là buổi sáng mưa hay không."

## Đếm các buổi sáng

Tối thứ Hai mọi người biết gì? Chỉ biết là kim đã tụt. Vậy phải hỏi thế này: trong những buổi sáng đến sau một tối như thế, bao nhiêu buổi có mưa? Tấm biển không trả lời câu ấy. Cuốn sổ của bác giữ trạm thì có, vì hễ kim tụt vào tối hôm trước, bác lại vẽ thêm một mũi tên nhỏ bên cạnh chữ của buổi sáng.

| | Kim đã tụt | Kim vẫn cao | Tất cả |
|---|---:|---:|---:|
| Mưa | 90 | 10 | 100 |
| Không mưa | 180 | 720 | 900 |
| **Tất cả** | **270** | **730** | **1000** |

Dòng đầu là điều tấm biển kể: trong $100$ buổi sáng mưa, kim đã tụt trước $90$ buổi. Bây giờ hãy đi dọc theo cột đầu. Có $270$ buổi sáng đến sau khi kim tụt, và $90$ buổi trong đó có mưa:

$$\frac{90}{270}=\frac13$$

Một phần ba. Khi chiếc phong vũ biểu này hứa là mưa, số lần trời không mưa gấp đôi số lần trời mưa. Vậy mà trên tấm biển không có chữ nào sai.

![Hình 1. Một nghìn buổi sáng, mỗi ô mười buổi. Ô có khung cam là những buổi mà kim đã tụt từ tối trước: 9 ô mưa và 18 ô không mưa.](figs/01-vi.svg)

Sao một dụng cụ tốt đến thế mà làm việc chính của mình lại dở vậy? Hãy nhìn các ô. Buổi sáng mưa thì ít, và kim báo trước gần hết. Buổi sáng không mưa thì nhiều, và kim cũng tụt trước một phần năm số đó. Ở đây, một phần năm của số nhiều vẫn hơn chín phần mười của số ít.

Nói vậy không có nghĩa là cây kim vô dụng. Khi chưa có tin gì, xác suất mưa là một phần mười. Sau khi kim tụt, nó là một phần ba, tức là hơn gấp ba. Còn khi kim vẫn cao thì trong $730$ buổi chỉ có $10$ buổi mưa, khoảng $0{,}014$. Đó là những phép đếm chính xác trong sổ. Với một buổi sáng mới, chúng là ước lượng, cũng như hôm qua.

## Phần còn lại

Alice vừa làm gì vậy? Cô bé nhận tin "kim đã tụt" và gạch đi mọi buổi sáng không khớp với tin ấy. Thế là mất $730$ buổi. Trong những buổi còn lại, cô bé mới đi tìm mưa. Tin mới nào cũng làm đúng một việc như thế: loại bớt kết quả. Những kết quả ở lại vẫn giữ tỉ lệ với nhau: trong cột kim đã tụt, trước cũng như sau, cứ một buổi mưa thì có hai buổi không mưa.

Chỉ còn một chỗ phải sửa. Tính theo trọng lượng, những buổi sáng sau khi kim tụt chỉ nặng $0{,}27$, mà trọng lượng trong một không gian xác suất phải cộng lại bằng $1$. Vậy hãy chia mỗi trọng lượng còn lại cho tổng $0{,}27$. Khi ấy tất cả cùng tăng lên bấy nhiêu lần, và cộng lại đúng bằng $1$:

$$P(\text{mưa, khi kim đã tụt})=\frac{0{,}09}{0{,}27}=\frac13$$

![Hình 2. Những buổi sáng khớp với tin mới nặng 0,27. Kéo giãn chúng ra cho đầy cả thanh, thì mưa vẫn giữ một phần ba.](figs/02-vi.svg)

Con số mới gọi là **xác suất có điều kiện** của mưa, khi biết kim đã tụt. Với hai biến cố $A$ và $B$ bất kỳ, đó là phần trọng lượng của $A$ nằm trong $B$, chia cho toàn bộ trọng lượng của $B$. Người ta viết nó với một gạch đứng, và điều đã biết đứng sau gạch:

$$P(A\mid B)=\frac{P(A\text{ và }B)}{P(B)}$$

Có một trường hợp phép chia này hỏng. Nếu $B$ có trọng lượng $0$ thì chẳng còn lại gì, và cũng chẳng có gì để chia. Sau khi cây kim biến thành cái thìa thì trời hay mưa đến mức nào? Trong sổ không có buổi sáng nào như thế, nên sổ không có câu trả lời.

## Con mèo và những chiếc ghế

Tấm biển và thành phố đã hỏi hai câu khác nhau. *Trong những buổi sáng mưa, bao nhiêu buổi có kim tụt từ tối trước?* Đó là $90$ trên $100$. *Trong những buổi sáng sau khi kim tụt, bao nhiêu buổi có mưa?* Đó là $90$ trên $270$. Vẫn là chín mươi buổi ấy. Câu trước đem so với $100$ buổi, câu sau đem so với $270$ buổi.

![Hình 3. Cùng 90 buổi sáng ấy, một lần đứng giữa mọi buổi có mưa, một lần đứng giữa mọi buổi sau khi kim tụt.](figs/03-vi.svg)

Nếu là chuyện bàn ghế thì chẳng ai nhầm hai câu ấy. Euclid, con mèo đi đâu cũng theo Alice, đang ngủ trên chiếc ghế thứ ba. Nó có bốn chân, và gần như con mèo nào cũng vậy. Nhưng trong những thứ có bốn chân ở căn bếp này, một thứ là mèo, một thứ là cái bàn, còn sáu thứ là ghế. Biết rằng mèo hầu hết có bốn chân thì chưa thể kết luận một thứ bốn chân là mèo.

::: {.verse}
**Tấm biển đồng**

| Mười ngày mưa, biển ghi rằng
| Chín ngày kim đã tụt phăng trước rồi.
| Cả thành đọc vội mà thôi,
| Mang ô ra phố giữa trời nắng chang.
| Ba lần kim tụt, rõ ràng
| Hai lần chẳng thấy mưa sang chút nào.
| Bốn chân thì chắc mèo sao?
| Cái bàn cũng bốn, có gào meo đâu.
| Câu xuôi, câu ngược khác nhau,
| Đếm riêng mỗi loại, trước sau mới tường.
:::

## Con đường có ngã rẽ

Bác giữ trạm có một ông bạn cùng nghề ở bờ biển. Cuốn sổ của ông rơi vào xô nước, và ông chỉ còn nhớ được ba con số. Ba con số có đủ không? Với trạm trên đồi, ba con số ấy là: tỉ lệ buổi sáng có mưa là $0{,}1$, kim tụt trước $0{,}9$ số buổi mưa, và tụt trước $0{,}2$ số buổi còn lại.

Hãy cho các buổi sáng đi qua một con đường có ngã rẽ. Ở ngã rẽ thứ nhất, một phần mười đi về phía mưa, chín phần mười đi về phía không mưa. Ở ngã rẽ sau, mỗi nhóm lại tách làm hai theo cây kim. (Dĩ nhiên kim động đậy trước khi mưa. Nhưng ở đây bạn đang phân loại những buổi sáng đã qua, và muốn xếp theo thứ tự nào cũng được.) Chín phần mười của một phần mười là $0{,}9\cdot0{,}1=0{,}09$. Vậy là **nhân dọc theo đường đi**.

![Hình 4. Mọi buổi sáng đi qua hai ngã rẽ. Bốn điểm cuối nặng tổng cộng 1, và ở hai điểm trong đó kim đã tụt.](figs/04-vi.svg)

Kim đã tụt ở hai trong bốn điểm cuối, và không buổi sáng nào đứng ở cả hai. Vậy trọng lượng của chúng cộng lại được:

$$P(\text{tụt})=0{,}1\cdot0{,}9+0{,}9\cdot0{,}2=0{,}09+0{,}18=0{,}27$$

Ghép một xác suất từ mọi con đường dẫn đến nó: đó là công thức **xác suất toàn phần**. Bây giờ hãy hỏi phần nào trong đó đã đi qua ngả mưa:

$$P(\text{mưa}\mid\text{tụt})=\frac{0{,}1\cdot0{,}9}{0{,}1\cdot0{,}9+0{,}9\cdot0{,}2}=\frac{0{,}09}{0{,}27}=\frac13$$

Một điểm cuối, chia cho mọi điểm cuối khớp với tin mới. Đó là **công thức Bayes**. Nó đổi "kim tụt, nếu mưa" thành "mưa, nếu kim tụt", và để đổi thì cần hai con số mà tấm biển không nhắc tới. Một là $0{,}2$: kim cũng tụt trước bao nhiêu phần những buổi không mưa. Hai là $0{,}1$: mưa hiếm đến mức nào.

## Một cây kim ở ba nơi

Con số thứ hai ấy quan trọng đến đâu? Ông bạn ở bờ biển có chiếc phong vũ biểu cùng kiểu. Cứ cho rằng ở đó nó vẫn giữ hai số $0{,}9$ và $0{,}2$. Nhưng thị trấn của ông cứ hai buổi sáng thì một buổi ướt. Và cứ cho rằng còn chiếc thứ ba treo ở một sa mạc, nơi một trăm buổi sáng mới có một buổi mưa.

| Nơi | Mưa | Tụt, có mưa | Tụt, không mưa | Mưa, khi kim đã tụt |
|---|---:|---:|---:|---:|
| Sa mạc | 0,01 | 0,009 | 0,198 | 1/23, khoảng 0,04 |
| Thành phố | 0,1 | 0,09 | 0,18 | 1/3, khoảng 0,33 |
| Bờ biển | 0,5 | 0,45 | 0,10 | 9/11, khoảng 0,82 |

![Hình 5. Một kiểu phong vũ biểu ở ba nơi: xác suất mưa khi chưa có tin, và sau khi kim đã tụt.](figs/05-vi.svg)

Ở bờ biển, bạn hãy cầm ô theo. Ở sa mạc, kim cứ tụt, vậy mà trong $23$ buổi sáng như thế, $22$ buổi vẫn không mưa.

Các bác sĩ hiểu rõ chuyện này, vì một xét nghiệm cũng là một cây kim. Có thể nó tìm ra chín trong mười người bệnh, và cũng báo động nhầm ở một số người khỏe. Nếu bệnh đủ hiếm thì phần lớn báo động là từ người khỏe. Làm thêm xét nghiệm thứ hai thì có ích, vì chỉ những người đã bị báo động mới phải làm. Trong nhóm ấy bệnh không còn hiếm như trước, nên lần báo động thứ hai đáng tin hơn lần đầu nhiều.

Buổi trưa, bác giữ trạm lấy chiếc búa nhỏ và khắc thêm một dòng lên biển: *Cứ 10 buổi sáng không mưa thì cũng tụt trước 2 buổi.* Còn mưa hiếm đến mức nào thì bác để cuốn sổ lo, vì con số ấy có thể thay đổi. Oliver, từ sáng đến giờ chưa nói trúng điều gì, hỏi rằng một phần ba đã đủ để mang ô chưa. Bác giữ trạm bảo câu ấy cậu phải tự hỏi mình: cậu ngại ướt đến đâu?

## Con đường đã đi

![Hình 6. Một tin mới làm gì với một xác suất.](figs/06-vi.svg)

Còn thứ Bảy thì sao? Cây kim chỉ nói về buổi sáng ngay sau đó, không nói về buổi nào khác, nên lá thư gửi ngài thị trưởng vẫn giữ nguyên. Alice viết lên mặt sau tấm nhãn của chiếc ô khô:

::: {.verse}
**Khi có tin về**

| Tin về, gạch hết những ngày
| Chẳng ăn khớp với tin này, bỏ ra.
| Phần còn cộng lại, thế là
| Lấy làm mẫu số, thật thà đem chia.
| Đường qua mỗi ngã rẽ kia
| Nhân thêm tỉ lệ, tới rìa thì thôi.
| Cuối đường, điểm khớp tin rồi
| Cộng chung vào đó một nồi mà cân.
| Mưa mà trăm sáng một lần,
| Kim dù rất tốt, chín phần báo suông.
:::

Buổi chiều, một bác nông dân gõ cửa. Hôm thứ Hai có gió tây, bác kể, mà ngày trước hễ thứ Hai có gió tây là bà của bác lại chờ gió tây về vào thứ Sáu. Bác giữ trạm ghi lại, vì chuyện gì bác cũng ghi. Alice nhìn mẩu giấy hồi lâu. Một tin mới có thể làm xác suất tăng lên, cũng có thể làm nó giảm đi. Có khi nào tin mới chẳng giúp được chút gì không?

## Bí mật toán học

> Nếu $P(B)>0$ thì **xác suất có điều kiện** của $A$ khi biết $B$ là
>
> $$P(A\mid B)=\frac{P(A\cap B)}{P(B)}$$
>
> **Công thức nhân:** $P(A\cap B)=P(B)\,P(A\mid B)$.
>
> **Công thức xác suất toàn phần:** nếu trong mỗi kết quả có đúng một biến cố trong các biến cố $B_1,\dots,B_n$ xảy ra (sách gọi đó là một hệ biến cố đầy đủ), và mỗi biến cố đều có $P(B_i)>0$, thì
>
> $$P(A)=\sum_{i=1}^{n}P(B_i)\,P(A\mid B_i)$$
>
> **Công thức Bayes:** nếu có thêm $P(A)>0$ thì
>
> $$P(B_k\mid A)=\frac{P(B_k)\,P(A\mid B_k)}{P(A)}$$

Cách đọc các ký hiệu: $P(A\mid B)$ đọc là "xác suất của $A$ khi biết $B$", điều đã biết đứng sau gạch. $A\cap B$ nghĩa là cả hai cùng xảy ra. Các biến cố $B_1,\dots,B_n$ là ngã rẽ thứ nhất của con đường: ở đây $B_1$ là mưa, $B_2$ là không mưa, còn $A$ là việc kim tụt.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Xác suất có điều kiện | Gạch bớt, rồi đo phần còn lại | Tính thêm một tin mới |
| Hai câu hỏi | Con mèo và những chiếc ghế | Để khỏi đọc ngược tấm biển |
| Công thức nhân | Chín phần mười của một phần mười | Trọng lượng của một con đường |
| Xác suất toàn phần | Cộng các điểm cuối | Khi một việc có nhiều đường dẫn đến |
| Công thức Bayes | Một điểm cuối, chia cho mọi điểm cuối khớp với tin | Từ "có dấu hiệu, nếu mưa" sang "mưa, nếu có dấu hiệu" |
| Hiếm đến mức nào | Một cây kim ở ba nơi | Câu phải hỏi trước tiên về mọi xét nghiệm |

## Thử nghĩ xem

1. Kim vẫn cao. Theo các con số trong sổ, xác suất để sáng hôm sau không mưa là bao nhiêu?
2. Gieo hai con xúc xắc, và bạn được báo rằng tổng từ $10$ trở lên. Xác suất có ít nhất một mặt $6$ là bao nhiêu? Còn nếu bạn được báo là có ít nhất một mặt $6$, xác suất để tổng từ $10$ trở lên là bao nhiêu?
3. Một cửa hàng khác bán loại phong vũ biểu có cây kim vẽ sẵn, lúc nào cũng chỉ vào chữ "không mưa". Trong một nghìn buổi sáng, nó đúng bao nhiêu buổi? Phong vũ biểu của bác giữ trạm đúng bao nhiêu buổi, nếu coi kim tụt là "mưa" và kim cao là "không mưa"? Bạn thích có chiếc nào hơn?

::: {.answers}
**Lời giải.** 1. Trong $730$ buổi có $720$ buổi không mưa, nên xác suất là $\frac{72}{73}$, khoảng $0{,}986$. 2. Có sáu ô mang tổng từ $10$ trở lên, và năm ô trong đó có mặt $6$ (chỉ $5+5$ là không có), nên xác suất là $\frac56$. Hỏi ngược lại thì có mười một ô mang mặt $6$, và cũng năm ô ấy có tổng từ $10$ trở lên, nên xác suất là $\frac5{11}$. 3. Chiếc có kim vẽ đúng $900$ buổi, chiếc của bác giữ trạm đúng $90+720=810$ buổi. Nhưng cây kim vẽ chẳng bao giờ báo điều gì mới: nhìn nó xong, xác suất mưa vẫn là $\frac1{10}$. Cây kim của bác giữ trạm đổi con số ấy thành $\frac13$ hoặc $\frac1{73}$, và như thế mới giúp được ta khi phải chọn mang ô hay không.
:::

## Ghi chú lịch sử

**Một bài viết trong đống giấy tờ.** Thomas Bayes là mục sư ở Tunbridge Wells, nước Anh. Khi ông mất, người bạn Richard Price xem lại giấy tờ của ông. "Tôi xin gửi ông một bài luận mà tôi tìm thấy trong giấy tờ của người bạn quá cố của chúng ta, ông Bayes," Price viết, "và theo ý tôi, bài này rất có giá trị." Hội Hoàng gia London in bài ấy năm 1764. Nhan đề hứa sẽ góp phần giải "một bài toán trong lý thuyết về sự may rủi". Đó là một bài toán hỏi ngược: biết một việc đã xảy ra và không xảy ra bao nhiêu lần, hãy hỏi việc ấy dễ xảy ra đến mức nào.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Thomas Bayes", MacTutor History of Mathematics, Đại học St Andrews.*
